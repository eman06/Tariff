"""E3: change detection and impact typing on the test pairs -> dashboard/data/e3.json

    python -m flow_b.eval_e3 [--methods rules local_fewshot api_fewshot]

Detection is scored on the gold units (row pairs, added rows, removed rows from the gold
alignment): a unit counts as "changed" if gold lists at least one change for it. A method
detects a unit when it emits a record with exactly that (old, new) key; records about gold rows
under a different key (e.g. the text diff reporting a matched row as removed + added) are false
positives, which is how mis-attribution shows up.

`structural_gold_alignment` runs the same structural differ on the gold alignment of the sampled units. It is a
diagnostic, not a system: it shows how much of the structural differ's detection error comes from alignment
mistakes (E2) rather than from the differ itself. The text diff has no alignment, so it has no such row.

Impact typing is scored separately and independently of detection: every gold change is given to
each classifier (rules / API few-shot / local few-shot) with its gold operation and old/new text,
so a detection miss does not hide a classification error.
"""
from __future__ import annotations

import argparse

from flow_b.align import Alignment, Link, align_pair, pair_rows
from flow_b.changes import RULES_DEFAULT, llm_impact, records, rule_impact
from flow_b.evalcommon import OWNER, gold_changes, now, prf, test_pairs, write
from flow_b.models import BACKENDS, available
from flow_b.textdiff import diff

LABELS = ["N", "V", "C", "A", "S"]


def classify(method: str, ch: dict, unit: dict, old_rows, new_rows) -> tuple[str, bool]:
    """Main impact for one gold change; returns (label, schema_valid)."""
    o = old_rows.get(unit["old"]) if unit["old"] else None
    n = new_rows.get(unit["new"]) if unit["new"] else None
    old_t = ch.get("old") or (" | ".join(v for v in o.values.values() if v) if o else None)
    new_t = ch.get("new") or (" | ".join(v for v in n.values.values() if v) if n else None)
    op = ch["operation"]
    if op == "cell_edit" and old_t and new_t:
        imp, _, _, _ = rule_impact(old_t, new_t)
        if imp:
            return imp, True                     # V and pure-format N are rules in every method
    if method == "rules":
        return RULES_DEFAULT.get(op, RULES_DEFAULT["text"]), True
    service = (n or o).key if (n or o) else ""
    res, _ = llm_impact(op, service, old_t, new_t, {"api_fewshot": "api", "local_fewshot": "local"}[method])
    return (res.impact, True) if res else (RULES_DEFAULT.get(op, RULES_DEFAULT["text"]), False)


GOLD_KIND = {"matched": "matched", "added": "added", "removed": "removed", "split": "split", "merged": "merged"}


def gold_alignment_of(pair_id: str, units: list[dict]) -> Alignment:
    """An Alignment holding only the gold links of the sampled change units."""
    rows = [Link(old=u["old"], new=u["new"], kind=GOLD_KIND.get(u["align_label"], "matched"), score=1.0, method="gold")
            for u in units]
    return Alignment(pair=pair_id, method="gold", embed_backend="", config={}, tables=[], columns=[], rows=rows, grey=[])


def f1_per_class(gold: list[str], pred: list[str]) -> dict[str, float]:
    out = {}
    for c in LABELS:
        tp = sum(g == c and p == c for g, p in zip(gold, pred))
        out[c] = prf(tp, sum(p == c for p in pred), sum(g == c for g in gold))[2]
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--methods", nargs="+", default=["rules", "local_fewshot", "api_fewshot"])
    args = ap.parse_args()
    data = [(p, gold_changes(p["id"])) for p in test_pairs()]
    data = [(p, g) for p, g in data if g]
    if not data:
        print("no test-split gold changes yet (flow_b/gold/changes/<pair>.json): writing status not_run")
        write("e3", {"component": "E3 · Change detection and impact typing", "owner": OWNER, "flow": "B", "updated": now(),
                     "status": "not_run", "gold_changes": 0, "detection": [], "operation_accuracy": None, "impact": []})
        return
    methods = [m for m in args.methods if m == "rules" or available({"api_fewshot": "api", "local_fewshot": "local"}[m])]
    det = {"text_diff": [0, 0, 0], "structural": [0, 0, 0], "structural_gold_alignment": [0, 0, 0]}
    op_hit = op_n = 0
    gold_labels: list[str] = []
    preds: dict[str, list[str]] = {m: [] for m in methods}
    valid: dict[str, list[bool]] = {m: [] for m in methods}
    n_changes = 0
    for p, g in data:
        old_rows, new_rows = pair_rows(p)
        units = g["items"]
        # detection uses the random sample only; the changed-rows sample was picked because rows changed
        rnd = [u for u in units if u.get("sample") != "changed_rows"]
        gold_changed = {(u["old"], u["new"]) for u in rnd if u["changes"]}
        olds = {u["old"] for u in rnd if u["old"]}
        news = {u["new"] for u in rnd if u["new"]}
        al = align_pair(p, "hungarian")
        struct = records(al, old_rows, new_rows) if al else []
        text = diff(p) or []
        oracle = records(gold_alignment_of(p["id"], rnd), old_rows, new_rows)
        for name, recs in (("structural", struct), ("text_diff", text), ("structural_gold_alignment", oracle)):
            keys = {(r.old_rid, r.new_rid) for r in recs if (r.old_rid in olds) or (r.new_rid in news)}
            a = det[name]; a[0] += len(keys & gold_changed); a[1] += len(keys); a[2] += len(gold_changed)
        by_key: dict[tuple, list] = {}
        for r in struct:
            by_key.setdefault((r.old_rid, r.new_rid), []).append(r)
        for u in units:
            for ch in u["changes"]:
                n_changes += 1
                cand = by_key.get((u["old"], u["new"]), [])
                if cand:
                    best = next((r for r in cand if ch.get("column") and r.column == ch["column"]), cand[0])
                    op_n += 1
                    op_hit += best.operation == ch["operation"]
                gold_labels.append(ch["impact"])
                for m in methods:
                    lab, ok = classify(m, ch, u, old_rows, new_rows)
                    preds[m].append(lab)
                    if m != "rules":
                        valid[m].append(ok)
    detection = []
    for name, (tp, npred, ngold) in det.items():
        pr, rc, f1 = prf(tp, npred, ngold)
        detection.append({"method": name, "precision": pr, "recall": rc, "f1": f1})
    impact = []
    for m in methods:
        pc = f1_per_class(gold_labels, preds[m])
        present = [c for c in LABELS if c in gold_labels]
        row = {"method": m, "macro_f1": round(sum(pc[c] for c in present) / len(present), 4) if present else 0.0,
               "per_class": pc, "schema_valid_rate": round(sum(valid[m]) / len(valid[m]), 4) if valid[m] else 1.0}
        if m != "rules":
            row["model"] = BACKENDS[{"api_fewshot": "api", "local_fewshot": "local"}[m]]["model"]
        impact.append(row)
    best = max(impact, key=lambda r: r["macro_f1"])["method"]
    matrix = [[sum(g == a and p == b for g, p in zip(gold_labels, preds[best])) for b in LABELS] for a in LABELS]
    complete = n_changes >= 150 and len(methods) == 3
    out = {"component": "E3 · Change detection and impact typing", "owner": OWNER, "flow": "B", "updated": now(),
           "status": "complete" if complete else "partial", "gold_changes": n_changes, "detection": detection,
           "operation_accuracy": round(op_hit / op_n, 4) if op_n else None, "impact": impact,
           "confusion": {"labels": LABELS, "matrix": matrix, "method": best}}
    print(f"wrote {write('e3', out)}  ({n_changes} gold changes, methods={methods})")


if __name__ == "__main__":
    main()
