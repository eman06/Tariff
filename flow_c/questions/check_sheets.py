"""Kappa sample and blank check sheets for qa_test.json (labelling protocol steps 1-2, questions/README.md).

    python -m flow_c.questions.check_sheets sample                         # check_sample.json (refuses to redraw)
    python -m flow_c.questions.check_sheets sheet --name ali --checker "Ali Mazhar"
    python -m flow_c.questions.check_sheets sheet --name umaima --checker "Umaima"

Sample: 20% of the test questions per qtype, drawn with random.Random(7) separately for each qtype (qtypes in sorted
order, qids sorted before drawing, so the draw is reproducible). structure_only is rare (6 items), so every
structure_only item is in the sample (the 4 from build.py and those add_structure.py appended).
Draw the sample only after all questions exist, so new items can be included.

Sheet: one entry per sampled qid with the question, today, the pair, the gold cells (doc, page, cell text from the
extracted tables), the gold version and gold value text. It never contains the generator's qtype, gold_changed or
template, nor another checker's answers. Fields to fill: qtype, value_ok, version_ok, cells_ok, keep, comment.
The sheets need the extracted tables (data/canonical, from flow_a.run_extraction) for the cell text.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
QA = HERE / "qa_test.json"
SAMPLE = HERE / "check_sample.json"
SEED, SHARE = 7, 0.20
QTYPES_DEF = {
    "structure_only": "the cell text is unchanged between the two versions but the change shows only in structure: the "
                      "row label's condition changed, a footnote changed, the column header changed, the row was split, "
                      "or a new row appeared under a service present in both versions",
    "text_visible": "the matched cell's parsed charge changed between the two versions (amount, rate, min/max, rule, "
                    "period or unit)",
    "control": "the cell text is identical in both versions (formatting-only differences also count as identical)",
}


def _load() -> list[dict]:
    return json.loads(QA.read_text(encoding="utf-8"))


def sample(force: bool) -> None:
    if SAMPLE.exists() and not force:
        sys.exit(f"{SAMPLE.name} exists; the kappa sample is drawn once (use --force only to start over)")
    qs = [q for q in _load() if q["split"] == "test"]
    by = defaultdict(list)
    for q in qs:
        by[q["qtype"]].append(q)
    picked, per = [], {}
    for qt in sorted(by):
        items = sorted(by[qt], key=lambda q: q["qid"])
        k = max(1, math.ceil(SHARE * len(items))) if items else 0
        must = [q["qid"] for q in items] if qt == "structure_only" else []
        rest = [q["qid"] for q in items if q["qid"] not in must]
        extra = random.Random(SEED).sample(rest, max(0, k - len(must))) if rest else []
        chosen = sorted(must + extra)
        per[qt] = {"available": len(items), "sampled": len(chosen), "all_included": qt == "structure_only"}
        picked += chosen
    SAMPLE.write_text(json.dumps({"seed": SEED, "share": SHARE, "per_qtype": per, "n": len(picked),
                                  "qids": picked}, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {SAMPLE.name}: {len(picked)} qids {per}")


def _cells(ids: set[str]) -> dict:
    from flow_c.index import build_cells
    cells = {c.cell_id: c for c in build_cells(source="canonical")}
    if not cells:
        sys.exit("no extracted cells: run `python -m flow_a.run_extraction --parsers pymupdf` first")
    return cells


def sheet(name: str, checker: str, force: bool, rest: bool = False) -> None:
    out = HERE / f"check_{name}.json"
    if out.exists() and not force:
        cur = json.loads(out.read_text(encoding="utf-8"))
        if any(it.get("qtype") or it.get("keep") is not None for it in cur["items"]):
            sys.exit(f"{out.name} already has answers; refusing to overwrite")
    if not SAMPLE.exists():
        sys.exit(f"draw the sample first: python -m flow_c.questions.check_sheets sample")
    qs = {q["qid"]: q for q in _load()}
    sample = json.loads(SAMPLE.read_text(encoding="utf-8"))["qids"]
    # --rest: protocol step 5, every test question outside the kappa sample that is still a draft (one checker)
    qids = [q for q in qs if q not in sample and qs[q].get("draft", True)] if rest else sample
    cells = _cells({c for q in qids for c in qs[q]["gold_cells"]})
    items = []
    for qid in qids:
        q = qs[qid]
        gc = []
        for cid in q["gold_cells"]:
            c = cells.get(cid)
            gc.append({"cell_id": cid, "doc": cid.split(":", 1)[0], "page": int(cid.split(":p", 1)[1].split(":", 1)[0]),
                       "row": " › ".join(c.row_path) if c else None, "column": c.column if c else None,
                       "cell_text": c.value_text if c else None})
        items.append({"qid": qid, "question": q["question"], "today": q["today"], "pair": qid.split(":")[1],
                      "gold_cells": gc, "gold_version": q.get("gold_version"), "gold_value_text": q.get("gold_value_text"),
                      "qtype": "", "value_ok": None, "version_ok": None, "cells_ok": None, "keep": None, "comment": ""})
    data = {
        "checker": checker,
        "instructions": [
            "Check each question against the PDF page of every gold cell (doc + page below). Work alone: do not look at",
            "anyone else's check sheet or at qa_test.json until Cohen's kappa has been computed.",
            "qtype: the type YOU would give the question, comparing the two versions of the pair. Exactly one of:",
            *[f"  {k}: {v}" for k, v in QTYPES_DEF.items()],
            "value_ok: true if gold_value_text is what the PDF says for the asked date; version_ok: true if gold_version is",
            "the document in force on that date (or the newer document for 'what changed / did it go up' questions);",
            "cells_ok: true if the gold cells are the cells that state the answer.",
            "keep: false if the question should be dropped (garbled row, truncated cell, ambiguous question, wrong pair...).",
            "comment: one line, e.g. 'row label truncated', 'glued row'.",
        ],
        "items": items,
    }
    out.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    missing = sum(g["cell_text"] is None for it in items for g in it["gold_cells"])
    print(f"wrote {out.name}: {len(items)} items for {checker}; {missing} gold cells not found in the extracted tables")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sample")
    s.add_argument("--force", action="store_true")
    h = sub.add_parser("sheet")
    h.add_argument("--name", required=True)
    h.add_argument("--checker", required=True)
    h.add_argument("--force", action="store_true")
    h.add_argument("--rest", action="store_true", help="the questions outside the kappa sample (protocol step 5)")
    a = ap.parse_args()
    sample(a.force) if a.cmd == "sample" else sheet(a.name, a.checker, a.force, a.rest)


if __name__ == "__main__":
    main()
