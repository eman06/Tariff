"""Write checked labels into qa_test.json (labelling protocol steps 4-5). Run by the member who checked the items.

    python -m flow_c.questions.apply_checks --resolutions check_resolutions.json --annotator "Umaima, checked against PDF"
    python -m flow_c.questions.apply_checks --resolutions check_resolutions.json --dry-run

check_resolutions.json holds, per checked qid, the final `qtype` and `keep` (agreed by both checkers, or settled after
kappa was computed) and a `reason`/`source`. For every kept item this sets qtype, `draft: false` and the annotator;
optional `gold_value_text` / `gold_version` / `gold_cells` / `question` corrections are applied too (`question` also
sets `rewritten_by_hand: true`). Dropped items (keep false) are moved out of qa_test.json into qa_test_dropped.json with
their reason, so the experiment and evaluations never see them. It refuses unknown qids and never touches unlisted items.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
QA = HERE / "qa_test.json"
DROPPED = HERE / "qa_test_dropped.json"
QTYPES = {"structure_only", "text_visible", "control"}
FIXES = ("gold_value_text", "gold_version", "gold_cells", "question")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--resolutions", required=True)
    ap.add_argument("--annotator", help='e.g. "Umaima, checked against PDF" (required unless --dry-run)')
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if not a.dry_run and not (a.annotator and a.annotator.endswith("checked against PDF")):
        sys.exit('give --annotator "<name>, checked against PDF"')
    res = json.loads((HERE / a.resolutions).read_text(encoding="utf-8"))["items"]
    qs = json.loads(QA.read_text(encoding="utf-8"))
    by = {q["qid"]: q for q in qs}
    unknown = [q for q in res if q not in by]
    bad = [q for q, r in res.items() if r.get("keep") is not True and r.get("keep") is not False
           or (r.get("keep") and r.get("qtype") not in QTYPES)]
    if unknown or bad:
        sys.exit(f"not applied: unknown qids {unknown}, invalid entries {bad}")
    dropped = json.loads(DROPPED.read_text(encoding="utf-8")) if DROPPED.exists() else []
    kept, out_drop, changes = [], [], []
    for q in qs:
        r = res.get(q["qid"])
        if r is None:
            kept.append(q)
            continue
        if not r["keep"]:
            out_drop.append({**q, "dropped_reason": r.get("reason", ""), "dropped_by": a.annotator or "(dry run)"})
            changes.append(f"DROP  {q['qid']}: {r.get('reason', '')}")
            continue
        if q["qtype"] != r["qtype"]:
            changes.append(f"qtype {q['qid']}: {q['qtype']} -> {r['qtype']}")
        q = {**q, "qtype": r["qtype"]}
        for k in FIXES:
            if k in r:
                changes.append(f"fix   {q['qid']}: {k} -> {r[k]!r}")
                q[k] = r[k]
                if k == "question":
                    q["rewritten_by_hand"] = True
        q["draft"] = False
        q["annotator"] = a.annotator or q["annotator"]
        kept.append(q)
    print("\n".join(changes) or "no label changes")
    print(f"{len(res) - len(out_drop)} items checked and kept, {len(out_drop)} dropped, "
          f"{sum(q.get('draft', True) for q in kept)} still drafts, {len(kept)} questions remain")
    if a.dry_run:
        print("dry run: nothing written")
        return
    QA.write_text(json.dumps(kept, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    DROPPED.write_text(json.dumps(dropped + out_drop, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {QA.name} and {DROPPED.name}")


if __name__ == "__main__":
    main()
