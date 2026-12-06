"""Which test questions can run in oracle mode: are all their gold cells on pages that have gold tables?

    python -m flow_c.oracle_coverage          # prints coverage per qtype; writes flow_c/questions/oracle_coverage.json

Oracle mode (experiment.py --modes oracle) retrieves from gold/pages/*.json (Flow A gold tables). A question is
covered when every page holding one of its gold cells has a gold page, and verified when all those pages are
`verified: true`. Page coverage is necessary but not sufficient: gold tables number their tables/rows independently
of the extracted tables, so citation scoring in oracle mode also needs the gold cell ids mapped (answer accuracy is
scored on the value and does not). The uncovered pages list is what to ask Flow A for (option b).
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QA = ROOT / "flow_c" / "questions" / "qa_test.json"
GOLD = ROOT / "gold" / "pages"
OUT = ROOT / "flow_c" / "questions" / "oracle_coverage.json"


def page_of(cell_id: str) -> tuple[str, int]:
    doc, rest = cell_id.split(":", 1)
    return doc, int(rest.split(":", 1)[0][1:])


def main() -> None:
    pages = {}
    for f in GOLD.glob("*.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        pages[(d["doc_id"], d["page"])] = d
    qs = [q for q in json.loads(QA.read_text(encoding="utf-8")) if q.get("keep", True) is not False]
    per = defaultdict(lambda: {"questions": 0, "covered": 0, "covered_verified": 0, "partly": 0})
    uncovered = Counter()
    covered_qids = []
    for q in qs:
        ps = [page_of(c) for c in q["gold_cells"]]
        r = per[q["qtype"]]
        r["questions"] += 1
        on = [p in pages for p in ps]
        if ps and all(on):
            r["covered"] += 1
            covered_qids.append(q["qid"])
            r["covered_verified"] += all(pages[p].get("verified") for p in ps)
        elif any(on):
            r["partly"] += 1
        uncovered.update(p for p, o in zip(ps, on) if not o)
    res = {"gold_pages": len(pages), "gold_pages_verified": sum(bool(d.get("verified")) for d in pages.values()),
           "per_qtype": dict(per), "covered_qids": covered_qids,
           "uncovered_pages": [{"doc": d, "page": p, "questions": n} for (d, p), n in sorted(uncovered.items())]}
    OUT.write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    print(f"{res['gold_pages']} gold pages ({res['gold_pages_verified']} verified)")
    for qt, r in sorted(per.items()):
        print(f"  {qt:15s} {r['covered']}/{r['questions']} covered ({r['covered_verified']} on verified pages), {r['partly']} partly")
    print(f"  {len(uncovered)} pages hold uncovered gold cells; wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
