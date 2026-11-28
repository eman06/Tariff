"""B2 baseline: a line diff over Markdown-style table rows, header repeated in each row.

Each row becomes one line, e.g.
    Section: Credit Cards | Service: Platinum Card › Annual Fee | Charge: Rs. 9,000/-
and difflib compares the two versions' lines. Changed lines are paired (ratio >= 0.6) into
"modified" notes; the rest are "removed" / "added". The notes use the same ChangeRecord shape
as the structural differ so Flow C can switch conditions B2 <-> P by file name.

The text diff knows nothing about tables, columns, periods or units: a change is attributed to
whatever line it lands on. That is the point of the comparison (RQ1).

    python -m flow_b.textdiff --all
"""
from __future__ import annotations

import argparse
import difflib
from pathlib import Path

from rapidfuzz import fuzz

from flow_b.align import load_pairs, parser_of
from flow_b.changes import ChangeRecord, save
from flow_b.rows import SEP, Row, load_doc, logical_tables

ROOT = Path(__file__).resolve().parents[1]
PAIR_MIN = 0.6


def serialise(doc_id: str, parser: str = "pymupdf") -> list[tuple[str, Row]]:
    d = load_doc(doc_id, parser)
    if d is None:
        return []
    lines = []
    for t in logical_tables(d):
        for r in t.rows:
            section = r.path[0] if len(r.path) > 1 else ""
            service = SEP.join(r.path[1:]) if len(r.path) > 1 else SEP.join(r.path)
            cells = " | ".join(f"{(k if not k.startswith('c') or not k[1:].isdigit() else 'Charge')}: {v}"
                               for k, v in r.values.items() if v)
            lines.append((f"Section: {section} | Service: {service} | {cells}", r))
    return lines


def diff(pair: dict, parser: str | None = None) -> list[ChangeRecord] | None:
    parser = parser_of(pair, parser)
    A, B = serialise(pair["old"], parser), serialise(pair["new"], parser)
    if not A or not B:
        return None
    la, lb = [x[0] for x in A], [x[0] for x in B]
    sm = difflib.SequenceMatcher(a=la, b=lb, autojunk=False)
    out: list[ChangeRecord] = []

    def rec(op, i=None, j=None):
        o = A[i][1] if i is not None else None
        n = B[j][1] if j is not None else None
        out.append(ChangeRecord(
            change_id=f"{pair['id']}:t{len(out) + 1}", pair=pair["id"], source="text_diff", operation=op,
            old_rid=o.rid if o else None, new_rid=n.rid if n else None, service=(n or o).key,
            old_text=la[i] if i is not None else None, new_text=lb[j] if j is not None else None,
            note={"line_modified": "changed", "line_removed": "removed", "line_added": "added"}[op]
                 + f": {(lb[j] if j is not None else la[i])[:300]}"))

    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        olds, news = list(range(i1, i2)), list(range(j1, j2))
        used = set()
        for i in olds:
            best, bj = 0.0, None
            for j in news:
                if j in used:
                    continue
                r = fuzz.ratio(la[i], lb[j]) / 100
                if r > best:
                    best, bj = r, j
            if bj is not None and best >= PAIR_MIN:
                used.add(bj)
                rec("line_modified", i, bj)
            else:
                rec("line_removed", i, None)
        for j in news:
            if j not in used:
                rec("line_added", None, j)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pair", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--parser", default=None)
    args = ap.parse_args()
    for p in load_pairs():
        if not (args.all or p["id"] in (args.pair or [])):
            continue
        recs = diff(p, args.parser)
        if recs is None:
            print(f"SKIP {p['id']}: canonical tables missing")
            continue
        f = save(p["id"], "text_diff", recs)
        by: dict[str, int] = {}
        for r in recs:
            by[r.operation] = by.get(r.operation, 0) + 1
        print(f"{p['id']:28s} {len(recs):5d} notes {by} -> {f.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
