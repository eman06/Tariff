"""Cross-version alignment cascade (proposal 13.5).

    stitch (rows.py) -> tables -> columns -> rows -> grey-zone LLM tie-break

Three methods, compared in E2:
    exact          identical normalised heading / header / label path, nothing else
    hungarian      weighted scores + Hungarian assignment; grey-zone pairs accepted if score >= lo
    hungarian+llm  as above, but each grey-zone row is decided by the LLM (1 of top-3 or "none")

Every match carries its score and method ("exact" | "rule" | "llm"). All scores and the
assignment are code; the LLM only picks among candidates the code already ranked.

    python -m flow_b.align --pair alfalah_2025h2__2026h1 --method hungarian+llm --backend api
    python -m flow_b.align --all --method hungarian
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Literal, Optional

import numpy as np
from pydantic import BaseModel
from rapidfuzz import fuzz
from scipy.optimize import linear_sum_assignment

from flow_b import embed
from flow_b.rows import LTable, Row, load_doc, logical_tables, norm, strip_enum

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "flow_b" / "align"
PAIRS = Path(__file__).with_name("pairs.json")

# Starting values from the proposal; tuned on the dev pair only (see flow_b/tune.py).
CONFIG = {
    "table_w": {"heading": 0.35, "header": 0.35, "rowkeys": 0.20, "page": 0.10},
    "table_min": 0.50,
    "col_w": {"header": 0.50, "profile": 0.20, "content": 0.30},
    "col_min": 0.45,
    "row_w": {"fuzzy": 0.50, "embed": 0.40, "values": 0.10},
    "grey": [0.55, 0.80],
    "moved_min": 0.85,
}

Method = Literal["exact", "hungarian", "hungarian+llm"]


@dataclass
class Link:
    old: Optional[str]
    new: Optional[str]
    kind: str                  # matched | added | removed | renamed | moved | split | merged
    score: float = 0.0
    method: str = "rule"       # exact | rule | llm
    extra: dict = field(default_factory=dict)


@dataclass
class Alignment:
    pair: str
    method: str
    embed_backend: str
    config: dict
    tables: list[Link]
    columns: list[Link]
    rows: list[Link]
    grey: list[dict]           # every grey-zone decision with its candidates (scored in E2)


# ------------------------------------------------------------------ helpers
def jaccard(a: set, b: set, empty: float = 0.0) -> float:
    if not a and not b:
        return empty
    return len(a & b) / len(a | b)


def row_label(r: Row, with_heading: bool = False) -> str:
    path = r.path if with_heading or len(r.path) < 2 else r.path[1:]
    return " ".join(strip_enum(p) for p in path)


def _rowkeys(t: LTable) -> set[str]:
    return {norm(strip_enum(r.path[-1]))[:60] for r in t.rows if r.path}


def hungarian(score: np.ndarray, minimum: float) -> list[tuple[int, int, float]]:
    """Maximum-weight one-to-one assignment; pairs below `minimum` are dropped."""
    if score.size == 0:
        return []
    ri, ci = linear_sum_assignment(-score)
    return [(int(i), int(j), float(score[i, j])) for i, j in zip(ri, ci) if score[i, j] >= minimum]


# ------------------------------------------------------------------ tables
def table_score(a: LTable, b: LTable, w=None) -> float:
    w = w or CONFIG["table_w"]
    h = fuzz.token_set_ratio(norm(strip_enum(a.heading)), norm(strip_enum(b.heading))) / 100 if a.heading and b.heading else 0.0
    j = jaccard(a.header_terms(), b.header_terms(), empty=0.5)
    r = jaccard(_rowkeys(a), _rowkeys(b))
    p = 1 - abs(a.page_pos - b.page_pos)
    return w["heading"] * h + w["header"] * j + w["rowkeys"] * r + w["page"] * p


def match_tables(old: list[LTable], new: list[LTable], method: Method) -> list[Link]:
    links: list[Link] = []
    if method == "exact":
        used = set()
        key = lambda t: (norm(t.heading), tuple(norm(h) for h in t.headers))
        idx = {}
        for j, t in enumerate(new):
            idx.setdefault(key(t), []).append(j)
        for i, t in enumerate(old):
            js = [j for j in idx.get(key(t), []) if j not in used]
            if js:
                used.add(js[0])
                links.append(Link(t.tid, new[js[0]].tid, "matched", 1.0, "exact"))
            else:
                links.append(Link(t.tid, None, "removed", 0.0, "exact"))
        links += [Link(None, t.tid, "added", 0.0, "exact") for j, t in enumerate(new) if j not in used]
        return links
    S = np.array([[table_score(a, b) for b in new] for a in old]) if old and new else np.zeros((len(old), len(new)))
    pairs = hungarian(S, CONFIG["table_min"])
    mi, mj = {i for i, _, _ in pairs}, {j for _, j, _ in pairs}
    links += [Link(old[i].tid, new[j].tid, "matched", round(s, 4), "rule") for i, j, s in pairs]
    links += [Link(t.tid, None, "removed", round(float(S[i].max()) if S.size else 0.0, 4)) for i, t in enumerate(old) if i not in mi]
    links += [Link(None, t.tid, "added", round(float(S[:, j].max()) if S.size else 0.0, 4)) for j, t in enumerate(new) if j not in mj]
    return links


# ------------------------------------------------------------------ columns
def _profile(t: LTable, col: str) -> np.ndarray:
    kinds = ["amount", "rate", "rate_with_bounds", "nil", "free", "at_actual", "text"]
    v = np.zeros(len(kinds))
    for r in t.rows:
        if col in r.parsed:
            v[kinds.index(r.parsed[col].kind)] += 1
    return v / v.sum() if v.sum() else v


def match_columns(a: LTable, b: LTable, method: Method) -> list[Link]:
    ca, cb = a.columns, b.columns
    links: list[Link] = []
    if method == "exact":
        for c in ca:
            links.append(Link(f"{a.tid}#{c}", f"{b.tid}#{c}" if c in cb else None, "matched" if c in cb else "removed", 1.0 if c in cb else 0.0, "exact"))
        links += [Link(None, f"{b.tid}#{c}", "added", 0.0, "exact") for c in cb if c not in ca]
        return links
    w = CONFIG["col_w"]
    content = lambda t, c: {norm(r.values.get(c, "")) for r in t.rows if r.values.get(c)}
    S = np.zeros((len(ca), len(cb)))
    H = np.zeros_like(S)
    for i, x in enumerate(ca):
        for j, y in enumerate(cb):
            hx, hy = ("" if x.startswith("c") and x[1:].isdigit() else x), ("" if y.startswith("c") and y[1:].isdigit() else y)
            H[i, j] = fuzz.token_set_ratio(hx, hy) / 100 if hx and hy else (1.0 if not hx and not hy and i == j else 0.3)
            prof = 1 - np.abs(_profile(a, x) - _profile(b, y)).sum() / 2
            S[i, j] = w["header"] * H[i, j] + w["profile"] * prof + w["content"] * jaccard(content(a, x), content(b, y))
    pairs = hungarian(S, CONFIG["col_min"])
    mi, mj = {i for i, _, _ in pairs}, {j for _, j, _ in pairs}
    for i, j, s in pairs:
        kind = "renamed" if H[i, j] < 0.85 and ca[i] != cb[j] else "matched"
        links.append(Link(f"{a.tid}#{ca[i]}", f"{b.tid}#{cb[j]}", kind, round(s, 4), "rule"))
    for j in set(range(len(cb))) - mj:           # split: an added column whose header extends a matched one
        parent = next((i for i, jj, _ in pairs if fuzz.partial_ratio(ca[i], cb[j]) >= 80 and ca[i]), None)
        links.append(Link(f"{a.tid}#{ca[parent]}" if parent is not None else None, f"{b.tid}#{cb[j]}",
                          "split" if parent is not None else "added", 0.0, "rule"))
    links += [Link(f"{a.tid}#{ca[i]}", None, "removed", 0.0, "rule") for i in set(range(len(ca))) - mi]
    return links


# ------------------------------------------------------------------ rows
def row_scores(A: list[Row], B: list[Row], with_heading: bool = False) -> np.ndarray:
    if not A or not B:
        return np.zeros((len(A), len(B)))
    w = CONFIG["row_w"]
    la = [row_label(r, with_heading) for r in A]
    lb = [row_label(r, with_heading) for r in B]
    F = np.array([[fuzz.token_sort_ratio(norm(x), norm(y)) / 100 for y in lb] for x in la])
    E = embed.cosine_matrix(la, lb)
    V = np.zeros_like(F)
    for i, r in enumerate(A):
        for j, s in enumerate(B):
            shared = [k for k in r.values if k in s.values and (r.values[k] or s.values[k])]
            if shared:
                V[i, j] = sum(norm(r.values[k]) == norm(s.values[k]) for k in shared) / len(shared)
    return w["fuzzy"] * F + w["embed"] * E + w["values"] * V


class TieBreak(BaseModel):
    choice: Literal["1", "2", "3", "none"]
    reason: str = ""


TIEBREAK_SYSTEM = (
    "You align rows between two versions of a Pakistani bank's Schedule of Charges. You get one row from the OLD "
    "version and up to three candidate rows from the NEW version. Pick the candidate that is the same service for "
    "the same customer group (its amount or wording may have changed), or \"none\" if no candidate is the same "
    "service. Do not compare numbers to decide; the charge may have changed. Reply with JSON only: "
    "{\"choice\": \"1\" | \"2\" | \"3\" | \"none\", \"reason\": \"<10 words>\"}"
)


def tiebreak(old: Row, cands: list[Row], backend: str):
    from flow_b.models import ask
    lines = [f"OLD: {old.text()[:400]}"] + [f"{k + 1}: {c.text()[:400]}" for k, c in enumerate(cands)]
    return ask(backend, TIEBREAK_SYSTEM, "\n".join(lines), TieBreak, task="tiebreak")


def match_rows(A: list[Row], B: list[Row], method: Method, backend: Optional[str], grey_log: list[dict],
               pair: str) -> tuple[list[Link], set[int], set[int]]:
    """Rows inside one matched table pair. Returns links and the indices left unmatched."""
    lo, hi = CONFIG["grey"]
    S = row_scores(A, B)
    pairs = hungarian(S, lo)
    links: list[Link] = []
    taken_j: set[int] = set()
    done_i: set[int] = set()
    grey_i = []
    for i, j, s in pairs:
        if s >= hi or method == "hungarian":
            if s < hi:                             # grey zone, accepted by threshold (no LLM)
                grey_log.append({"pair": pair, "old": A[i].rid, "candidates": [B[j].rid], "scores": [round(s, 4)],
                                 "hungarian": B[j].rid, "pick": B[j].rid, "how": "threshold", "seconds": None})
            fz = fuzz.token_sort_ratio(norm(row_label(A[i])), norm(row_label(B[j]))) / 100
            links.append(Link(A[i].rid, B[j].rid, "renamed" if fz < 0.8 else "matched", round(s, 4), "rule"))
            taken_j.add(j)
            done_i.add(i)
        else:
            grey_i.append((i, j, s))
    for i, j_h, s in grey_i:                       # hungarian+llm: the LLM decides grey-zone rows
        order = [j for j in np.argsort(-S[i]) if j not in taken_j][:3]
        cands = [B[j] for j in order]
        res, log = tiebreak(A[i], cands, backend) if backend else (None, None)
        if res is None:                            # fallback: keep the Hungarian decision
            pick, how = j_h, "fallback"
        elif res.choice == "none":
            pick, how = None, "llm"
        else:
            k = int(res.choice) - 1
            pick, how = (order[k] if k < len(order) else None), "llm"
        grey_log.append({"pair": pair, "old": A[i].rid, "candidates": [B[j].rid for j in order],
                         "scores": [round(float(S[i, j]), 4) for j in order], "hungarian": B[j_h].rid,
                         "pick": B[pick].rid if pick is not None else None, "how": how,
                         "seconds": log.seconds if log else None})
        if pick is not None and pick not in taken_j:
            links.append(Link(A[i].rid, B[pick].rid, "matched", round(float(S[i, pick]), 4), "llm" if how == "llm" else "rule"))
            taken_j.add(pick)
            done_i.add(i)
    return links, set(range(len(A))) - done_i, set(range(len(B))) - taken_j


def _split_merge(left_a: list[Row], left_b: list[Row]) -> tuple[list[Link], set[str], set[str]]:
    """An unmatched old row whose label is the prefix of >= 2 unmatched new rows was split (and vice versa)."""
    links, used_a, used_b = [], set(), set()
    for src, dst, kind in ((left_a, left_b, "split"), (left_b, left_a, "merged")):
        for r in src:
            if r.rid in used_a | used_b:
                continue
            lab = norm(row_label(r))
            kids = [x for x in dst if x.rid not in used_a | used_b
                    and len(lab) > 6 and norm(row_label(x)).startswith(lab) and norm(row_label(x)) != lab]
            if len(kids) >= 2:
                for k in kids:
                    o, n = (r, k) if kind == "split" else (k, r)
                    links.append(Link(o.rid, n.rid, kind, 0.0, "rule"))
                (used_a if kind == "split" else used_b).add(r.rid)
                (used_b if kind == "split" else used_a).update(k.rid for k in kids)
    return links, used_a, used_b


def parser_of(pair: dict, parser: Optional[str] = None) -> str:
    """Rows of a pair come from one extractor; NBP has no PyMuPDF tables, so pairs.json can say "docling"."""
    return parser or pair.get("parser", "pymupdf")


def pair_rows(pair: dict, parser: Optional[str] = None) -> tuple[dict[str, Row], dict[str, Row]]:
    par = parser_of(pair, parser)
    return rows_index(pair["old"], par), rows_index(pair["new"], par)


def align_pair(pair: dict, method: Method = "hungarian", backend: Optional[str] = None,
               parser: Optional[str] = None) -> Optional[Alignment]:
    parser = parser_of(pair, parser)
    od, nd = load_doc(pair["old"], parser), load_doc(pair["new"], parser)
    if od is None or nd is None or not od.tables or not nd.tables:
        return None
    old_t, new_t = logical_tables(od), logical_tables(nd)
    T = {t.tid: t for t in old_t + new_t}
    tlinks = match_tables(old_t, new_t, method)
    clinks: list[Link] = []
    rlinks: list[Link] = []
    grey: list[dict] = []
    left_a: list[Row] = []
    left_b: list[Row] = []
    for tl in tlinks:
        if tl.kind != "matched":
            t = T[tl.old or tl.new]
            (left_a if tl.old else left_b).extend(t.rows)
            continue
        a, b = T[tl.old], T[tl.new]
        clinks += match_columns(a, b, method)
        if method == "exact":
            continue
        links, ua, ub = match_rows(a.rows, b.rows, method, backend if method == "hungarian+llm" else None, grey, pair["id"])
        rlinks += links
        left_a += [a.rows[i] for i in sorted(ua)]
        left_b += [b.rows[j] for j in sorted(ub)]
    if method == "exact":                           # rows: identical full label path anywhere in the document
        idx: dict[str, list[Row]] = {}
        for r in (r for t in new_t for r in t.rows):
            idx.setdefault(norm(r.key), []).append(r)
        used = set()
        for r in (r for t in old_t for r in t.rows):
            m = next((x for x in idx.get(norm(r.key), []) if x.rid not in used), None)
            if m:
                used.add(m.rid)
                rlinks.append(Link(r.rid, m.rid, "matched", 1.0, "exact"))
            else:
                rlinks.append(Link(r.rid, None, "removed", 0.0, "exact"))
        rlinks += [Link(None, r.rid, "added", 0.0, "exact") for t in new_t for r in t.rows if r.rid not in used]
    else:
        # rows that moved to another table: global pass over the leftovers, strict threshold, heading included
        S = row_scores(left_a, left_b, with_heading=True)
        for i, j, s in hungarian(S, CONFIG["moved_min"]):
            rlinks.append(Link(left_a[i].rid, left_b[j].rid, "moved", round(s, 4), "rule"))
        moved_a = {l.old for l in rlinks if l.kind == "moved"}
        moved_b = {l.new for l in rlinks if l.kind == "moved"}
        la = [r for r in left_a if r.rid not in moved_a]
        lb = [r for r in left_b if r.rid not in moved_b]
        sm, ua, ub = _split_merge(la, lb)
        rlinks += sm
        rlinks += [Link(r.rid, None, "removed") for r in la if r.rid not in ua]
        rlinks += [Link(None, r.rid, "added") for r in lb if r.rid not in ub]
    return Alignment(pair=pair["id"], method=method, embed_backend=embed.backend(), config=CONFIG,
                     tables=tlinks, columns=clinks, rows=rlinks, grey=grey)


def rows_index(doc_id: str, parser: str = "pymupdf") -> dict[str, Row]:
    d = load_doc(doc_id, parser)
    return {r.rid: r for t in logical_tables(d) for r in t.rows} if d else {}


def load_pairs() -> list[dict]:
    return json.loads(PAIRS.read_text(encoding="utf-8"))["pairs"]


def save(al: Alignment, parser: str) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / f"{al.pair}.{al.method}.{parser}.json"
    f.write_text(json.dumps(asdict(al), indent=1, ensure_ascii=False), encoding="utf-8")
    return f


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pair", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--method", default="hungarian", choices=["exact", "hungarian", "hungarian+llm"])
    ap.add_argument("--backend", default="api", choices=["api", "local"])
    ap.add_argument("--parser", default=None, help="override the pair's parser from pairs.json")
    args = ap.parse_args()
    pairs = [p for p in load_pairs() if args.all or p["id"] in (args.pair or [])]
    for p in pairs:
        al = align_pair(p, args.method, args.backend, args.parser)
        if al is None:
            print(f"SKIP {p['id']}: canonical tables missing for {parser_of(p, args.parser)}")
            continue
        kinds: dict[str, int] = {}
        for l in al.rows:
            kinds[l.kind] = kinds.get(l.kind, 0) + 1
        f = save(al, parser_of(p, args.parser))
        print(f"{p['id']:28s} {args.method:14s} tables={sum(l.kind == 'matched' for l in al.tables)}/{len(al.tables)} "
              f"rows={kinds} grey={len(al.grey)} -> {f.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
