"""E2: alignment quality on the test pairs -> dashboard/data/e2.json

    python -m flow_b.eval_e2 [--backend local|api]

Row level: precision / recall / F1 over gold row links (matched, split, merged pairs and
(old, none) / (none, new) for removed / added), counting only rows that are in the gold sample.
Table level: gold table links are derived from the gold rows (an old table maps to the new table
that most of its gold-matched rows went to; none if all its gold rows were removed).
Column level: flow_b/gold/columns/<pair>.json when it exists ({"links": [[old_tid#col, new_tid#col|null], ...]}).

Grey zone: how many row pairs fell between the thresholds and went to the LLM in the
hungarian+llm run, and how often the LLM's pick agrees with gold (rows in the gold sample only).
Writes nothing if no test pair has gold labels yet.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import asdict

from flow_b import align
from flow_b.evalcommon import GOLD, OWNER, gold_alignment, gold_links, now, pred_links, prf, test_pairs, write
from flow_b.models import available
from flow_b.rows import load_doc, logical_tables

METHODS = ["exact", "hungarian", "hungarian+llm"]


def _table_of(rid: str | None) -> str | None:
    return rid.rsplit(":r", 1)[0] if rid else None


def gold_table_links(glinks: set, old_ltid: dict, new_ltid: dict) -> set:
    votes: dict[str, Counter] = {}
    for o, n in glinks:
        if o:
            votes.setdefault(old_ltid.get(_table_of(o), _table_of(o)), Counter())[new_ltid.get(_table_of(n), _table_of(n)) if n else None] += 1
    return {(t, c.most_common(1)[0][0]) for t, c in votes.items()}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", default="local", choices=["api", "local"])
    args = ap.parse_args()
    allpairs = [(p, gold_alignment(p["id"])) for p in test_pairs()]
    pairs = [(p, g) for p, g in allpairs if g]
    if not pairs:
        print("no test-split gold alignments yet (flow_b/gold/alignments/<pair>.json): writing pairs only, status not_run")
    methods = [m for m in METHODS if m != "hungarian+llm" or available(args.backend)]
    if "hungarian+llm" not in methods:
        print(f"backend {args.backend} not available: hungarian+llm skipped")
    acc = {(m, lvl): [0, 0, 0] for m in methods for lvl in ("table", "column", "row")}
    grey_sent, grey_hit, grey_scored = 0, 0, 0
    version_pairs = [{"family": p["family"], "old": p["old"], "new": p["new"], "gold_row_pairs": len(g["items"]) if g else 0}
                     for p, g in allpairs]
    for p, g in pairs:
        glinks, olds, news = gold_links(g["items"])
        gcol_f = GOLD / "columns" / f"{p['id']}.json"
        gcols = {tuple(x) for x in json.loads(gcol_f.read_text(encoding="utf-8"))["links"]} if gcol_f.exists() else None
        for m in methods:
            al = align.align_pair(p, m, args.backend)
            if al is None:
                continue
            d = asdict(al)
            # row ids -> logical table id (stitched tables have several physical ids)
            lt_old = {part: t.tid for t in logical_tables(load_doc(p["old"], align.parser_of(p))) for part in t.parts}
            lt_new = {part: t.tid for t in logical_tables(load_doc(p["new"], align.parser_of(p))) for part in t.parts}
            pl = pred_links(d["rows"], olds, news)
            tp = len(pl & glinks)
            a = acc[(m, "row")]; a[0] += tp; a[1] += len(pl); a[2] += len(glinks)
            gt = gold_table_links(glinks, lt_old, lt_new)
            gold_old_tables = {t for t, _ in gt}
            pt = {(l["old"], l["new"]) for l in d["tables"] if l["old"] in gold_old_tables}
            a = acc[(m, "table")]; a[0] += len(pt & gt); a[1] += len(pt); a[2] += len(gt)
            if gcols is not None:
                covered = {o for o, _ in gcols if o}
                pc = {(l["old"], l["new"]) for l in d["columns"] if l["old"] in covered}
                a = acc[(m, "column")]; a[0] += len(pc & gcols); a[1] += len(pc); a[2] += len(gcols)
            if m == "hungarian+llm":
                gold_by_old = {}
                for o, n in glinks:
                    if o:
                        gold_by_old.setdefault(o, set()).add(n)
                for x in d["grey"]:
                    if x["how"] in ("llm", "fallback"):
                        grey_sent += 1
                        if x["old"] in gold_by_old:
                            grey_scored += 1
                            grey_hit += x["pick"] in gold_by_old[x["old"]]
    methods_out = []
    for (m, lvl), (tp, npred, ngold) in acc.items():
        if ngold == 0:
            continue
        pr, rc, f1 = prf(tp, npred, ngold)
        methods_out.append({"name": m, "level": lvl, "precision": pr, "recall": rc, "f1": f1, "n": ngold})
    total = sum(v["gold_row_pairs"] for v in version_pairs)
    complete = total >= 300 and len(methods) == 3 and len(pairs) >= 5
    out = {"component": "E2 · Cross-version alignment", "owner": OWNER, "flow": "B", "updated": now(),
           "status": "complete" if complete else "partial" if pairs else "not_run", "version_pairs": version_pairs, "methods": methods_out,
           "grey_zone": {"thresholds": align.CONFIG["grey"], "pairs_sent_to_llm": grey_sent,
                         "llm_accuracy": round(grey_hit / grey_scored, 4) if grey_scored else None}}
    print(f"wrote {write('e2', out)}  ({total} gold items, grey sent={grey_sent}, scored={grey_scored})")


if __name__ == "__main__":
    main()
