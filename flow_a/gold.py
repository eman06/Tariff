"""Gold tables for E1: sampling, annotation templates, and cell-level scoring.

    python -m flow_a.gold sample --n 50 --seed 7   # choose 50 test pages (+10 dev)
    python -m flow_a.gold init                     # write editable templates + page images
    python -m flow_a.gold status                   # how many pages are verified

Annotation protocol (fixed before any parser is tuned):
  * Each template is pre-filled from ONE parser, chosen at random per page and
    recorded in "prefilled_from", so the gold set is not biased toward either parser.
  * Open gold/img/<page>.png next to gold/pages/<page>.json and fix every cell
    until the grid matches the printed table exactly (merged cells: put the text in
    the top-left cell and leave the covered cells as "").
  * Set "verified": true and your name in "annotator". Only verified pages are scored.
  * Pages in the "dev" split may be used to tune thresholds; "test" pages never.
"""
from __future__ import annotations

import argparse
import json
import random
import re
from collections import Counter
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / "data" / "canonical"
RAW = ROOT / "data" / "raw"
GOLD = ROOT / "gold"
PARSERS = ("pymupdf", "docling")              # always run
ALL_PARSERS = ("pymupdf", "docling", "docling_vlm")   # docling_vlm = T3, only for docs where it was run


def available_parsers() -> list[str]:
    return [p for p in ALL_PARSERS if any(CANON.glob(f"*.{p}.json"))]


def norm(s: str) -> str:
    s = (s or "").lower().replace("–", "-").replace("—", "-")
    s = re.sub(r"[^\w%./,-]+", " ", s)
    return " ".join(s.split())


def load_canon(doc_id: str, parser: str):
    f = CANON / f"{doc_id}.{parser}.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def grid(table: dict) -> list[list[str]]:
    g = [["" for _ in range(table["n_cols"])] for _ in range(table["n_rows"])]
    for c in table["cells"]:
        if c["row"] < table["n_rows"] and c["col"] < table["n_cols"]:
            g[c["row"]][c["col"]] = c["text"]
    return g


def page_tables(canon: dict | None, page: int) -> list[list[list[str]]]:
    if not canon:
        return []
    return [grid(t) for t in canon["tables"] if t["page"] == page]


def cell_bag(tables: list[list[list[str]]]) -> Counter:
    return Counter(norm(x) for t in tables for row in t for x in row if norm(x))


def bag_prf(pred: Counter, gold: Counter) -> tuple[float, float, float, int, int, int]:
    tp = sum((pred & gold).values())
    np_, ng = sum(pred.values()), sum(gold.values())
    p = tp / np_ if np_ else (1.0 if not ng else 0.0)
    r = tp / ng if ng else (1.0 if not np_ else 0.0)
    f = 2 * p * r / (p + r) if p + r else 0.0
    return p, r, f, tp, np_, ng


# ---------------------------------------------------------------- sampling
def cmd_sample(n: int, n_dev: int, seed: int) -> None:
    rng = random.Random(seed)
    cands = []
    for pages_file in sorted(CANON.glob("*.pages.json")):
        doc_id = pages_file.name.split(".")[0]
        infos = json.loads(pages_file.read_text(encoding="utf-8"))
        with_tables = set()
        for p in PARSERS:
            c = load_canon(doc_id, p)
            if c:
                with_tables |= {t["page"] for t in c["tables"]}
        for info in infos:
            # scanned pages are candidates even when no parser found a table:
            # a missed table is exactly the error E1 must count
            if info["page"] in with_tables or info["text_layer"] != "ok":
                cands.append({"doc_id": doc_id, "page": info["page"], "text_layer": info["text_layer"]})
    by_doc: dict[str, list] = {}
    for c in cands:
        by_doc.setdefault(c["doc_id"], []).append(c)
    for v in by_doc.values():
        rng.shuffle(v)
    picked = []
    while len(picked) < n + n_dev and any(by_doc.values()):   # round-robin keeps banks balanced
        for d in sorted(by_doc):
            if by_doc[d] and len(picked) < n + n_dev:
                picked.append(by_doc[d].pop())
    rng.shuffle(picked)
    for i, p in enumerate(picked):
        p["split"] = "dev" if i < n_dev else "test"
        p["prefill"] = rng.choice(PARSERS)
    GOLD.mkdir(exist_ok=True)
    (GOLD / "sample.json").write_text(json.dumps({"seed": seed, "pages": picked}, indent=1), encoding="utf-8")
    print(f"sampled {len(picked)} pages from {len(cands)} candidates: "
          f"{Counter(p['doc_id'] for p in picked)}")


def page_key(doc_id: str, page: int) -> str:
    return f"{doc_id}_p{page:03d}"


def cmd_init(dpi: int) -> None:
    sample = json.loads((GOLD / "sample.json").read_text(encoding="utf-8"))
    (GOLD / "pages").mkdir(parents=True, exist_ok=True)
    (GOLD / "img").mkdir(parents=True, exist_ok=True)
    made = 0
    for s in sample["pages"]:
        key = page_key(s["doc_id"], s["page"])
        f = GOLD / "pages" / f"{key}.json"
        img = GOLD / "img" / f"{key}.png"
        if not img.exists():
            with pymupdf.open(RAW / f"{s['doc_id']}.pdf") as d:
                d[s["page"] - 1].get_pixmap(dpi=dpi).save(img)
        if f.exists():
            continue   # never overwrite an annotator's work
        tables = page_tables(load_canon(s["doc_id"], s["prefill"]), s["page"])
        f.write_text(json.dumps({"doc_id": s["doc_id"], "page": s["page"], "split": s["split"],
                                 "prefilled_from": s["prefill"], "verified": False, "annotator": None,
                                 "notes": "", "tables": [{"rows": t} for t in tables]},
                                indent=1, ensure_ascii=False), encoding="utf-8")
        made += 1
    print(f"wrote {made} new templates in gold/pages; images in gold/img")


def draft_pages(split: str | None = "test") -> list[dict]:
    """Pages labelled by an AI assistant and not yet checked by a person (provisional only)."""
    out = []
    for f in sorted((GOLD / "pages").glob("*.json")) if (GOLD / "pages").exists() else []:
        g = json.loads(f.read_text(encoding="utf-8"))
        if g.get("draft") and not g.get("verified") and (split is None or g.get("split") == split):
            out.append(g)
    return out


def verified_pages(split: str | None = "test") -> list[dict]:
    out = []
    for f in sorted((GOLD / "pages").glob("*.json")) if (GOLD / "pages").exists() else []:
        g = json.loads(f.read_text(encoding="utf-8"))
        if g.get("verified") and (split is None or g.get("split") == split):
            out.append(g)
    return out


def score(parser: str, pages: list[dict]) -> dict | None:
    """Micro-averaged cell-content P/R/F1 plus table-count and grid-shape accuracy."""
    if not pages:
        return None
    TP = NP = NG = 0
    count_ok = shape_ok = shape_n = 0
    per_page = []
    for g in pages:
        gold_t = [t["rows"] for t in g["tables"]]
        canon = load_canon(g["doc_id"], parser)
        if canon is None and parser == "docling_vlm":      # T3 not run on this doc: it equals T2 there
            canon = load_canon(g["doc_id"], "docling")
        pred_t = page_tables(canon, g["page"])
        p, r, f, tp, np_, ng = bag_prf(cell_bag(pred_t), cell_bag(gold_t))
        TP, NP, NG = TP + tp, NP + np_, NG + ng
        count_ok += len(pred_t) == len(gold_t)
        for gt, pt in zip(gold_t, pred_t):
            shape_n += 1
            shape_ok += (len(gt), len(gt[0]) if gt else 0) == (len(pt), len(pt[0]) if pt else 0)
        per_page.append({"page": page_key(g["doc_id"], g["page"]), "f1": round(f, 4),
                         "gold_cells": ng, "pred_cells": np_})
    P = TP / NP if NP else 0.0
    R = TP / NG if NG else 0.0
    F = 2 * P * R / (P + R) if P + R else 0.0
    return {"parser": parser, "pages": len(pages), "gold_cells": NG, "precision": round(P, 4),
            "recall": round(R, 4), "cell_f1": round(F, 4), "table_count_acc": round(count_ok / len(pages), 4),
            "shape_acc": round(shape_ok / shape_n, 4) if shape_n else None, "per_page": per_page}


def cmd_status() -> None:
    s = json.loads((GOLD / "sample.json").read_text(encoding="utf-8")) if (GOLD / "sample.json").exists() else {"pages": []}
    test = [p for p in s["pages"] if p["split"] == "test"]
    print(f"test pages sampled: {len(test)}  verified: {len(verified_pages('test'))}  "
          f"AI-drafted awaiting check: {len(draft_pages('test'))}  dev verified: {len(verified_pages('dev'))}")


def cmd_verify(keys: list[str], who: str, undo: bool = False) -> None:
    """Mark pages as checked by a person (or undo it). Cells must already be corrected in the JSON file."""
    for key in keys:
        f = GOLD / "pages" / f"{key.removesuffix('.json')}.json"
        if not f.exists():
            print(f"no such page: {key}")
            continue
        g = json.loads(f.read_text(encoding="utf-8"))
        if undo:
            g["verified"] = False
        else:
            if g.get("draft") and "drafted by" not in (g.get("notes") or ""):
                g["notes"] = ((g.get("notes") or "") + f" [Label drafted by: {g.get('annotator')}; checked by {who}.]").strip()
            g.update(verified=True, draft=False, annotator=who)
        f.write_text(json.dumps(g, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"{f.stem}: {'unverified' if undo else 'verified by ' + who}")
    cmd_status()


def _cell_html(x: str) -> str:
    import html
    return f"<td>{html.escape(x)}</td>" if x else "<td class=e></td>"


def cmd_review() -> None:
    """Write gold/review.html: each page image beside its labelled grid, for fast checking."""
    import html
    pages = sorted((GOLD / "pages").glob("*.json"))
    parts = ["<!doctype html><meta charset=utf-8><title>Gold review</title><style>"
             "body{font:13px system-ui;margin:0}section{display:grid;grid-template-columns:48% 52%;gap:10px;"
             "border-bottom:3px solid #333;padding:10px}img{width:100%;border:1px solid #ccc}"
             "table{border-collapse:collapse;margin:6px 0 14px}td{border:1px solid #bbb;padding:2px 4px;"
             "vertical-align:top;max-width:380px}td.e{background:#f3f3f3}h2{margin:0 0 4px;font-size:15px}"
             ".v{color:#1f7a4d}.d{color:#a15c00}.grid{max-height:95vh;overflow:auto}</style>"
             "<p style='padding:10px'>For each page: compare the grid with the image. If a cell is wrong, fix it in "
             "<code>gold/pages/&lt;page&gt;.json</code>. Then mark the page checked with the command shown under its title. "
             "Re-run <code>python -m flow_a.gold review</code> to refresh this view.</p>"]
    for f in pages:
        g = json.loads(f.read_text(encoding="utf-8"))
        key = f.stem
        state = "<span class=v>verified</span>" if g.get("verified") else "<span class=d>AI draft, not checked</span>"             if g.get("draft") else "not labelled"
        grids = "".join("<table>" + "".join("<tr>" + "".join(_cell_html(c) for c in r) + "</tr>" for r in t["rows"])
                        + "</table>" for t in g["tables"])
        parts.append(f"<section id='{key}'><div><h2>{key} · {g['split']} · {state}</h2>"
                     f"<p><code>python -m flow_a.gold verify {key} --who \"Eman Ihsan\"</code></p>"
                     f"<p>{html.escape(g.get('notes') or '')}</p><img loading=lazy src='img/{key}.png'></div>"
                     f"<div class=grid>{grids or '<p>(no table)</p>'}</div></section>")
    (GOLD / "review.html").write_text("".join(parts), encoding="utf-8")
    print(f"wrote gold/review.html ({len(pages)} pages)")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("sample"); a.add_argument("--n", type=int, default=50); a.add_argument("--dev", type=int, default=10); a.add_argument("--seed", type=int, default=7)
    b = sub.add_parser("init"); b.add_argument("--dpi", type=int, default=110)
    sub.add_parser("status")
    sub.add_parser("review")
    v = sub.add_parser("verify"); v.add_argument("keys", nargs="+"); v.add_argument("--who", required=True); v.add_argument("--undo", action="store_true")
    args = ap.parse_args()
    if args.cmd == "sample":
        cmd_sample(args.n, args.dev, args.seed)
    elif args.cmd == "init":
        cmd_init(args.dpi)
    elif args.cmd == "review":
        cmd_review()
    elif args.cmd == "verify":
        cmd_verify(args.keys, args.who, args.undo)
    else:
        cmd_status()


if __name__ == "__main__":
    main()
