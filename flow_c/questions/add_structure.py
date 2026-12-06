"""Append structure_only questions made from Flow B's checked gold changes to qa_test.json (task: more structure-only).

    python -m flow_c.questions.add_structure --dry-run     # show what would be added and why others are not
    python -m flow_c.questions.add_structure               # append (once; refuses if it already ran)

Source (read-only): flow_b/gold/changes/<pair>.json, the main labeller's files (not *.second.json), test pairs only,
units outside Ali's extra "changed_rows" sample (those labels were not checked), and only changes the RQ1 census counts
as structural (flow_b/census.py PATTERNS: new sub-row, removed row, period/unit change, renamed service, footnote moved).

A change becomes a structure_only fact only when it fits the qtype definition in questions/README.md (the cell text is
unchanged, the change shows only in structure):
    row_add / row_split with no old row          -> row_added_under_existing_service
    row_add / row_split / row_rename, same values -> label_condition_changed
    footnote_change / row_move, same values       -> footnote_changed
Everything else is reported with the reason it was not used: a period/unit cell edit changes the cell text
(text_visible under the README rule), a removed row has no cell in the new version, the row is not in the PyMuPDF
index Flow C retrieves from, the pair is outside Flow C (Bank of Punjab, meezan_2025h2), or the label is too garbled for
build.py's own label filter.

Units the gold marks `ai_best_guess: true` (Claude's guesses on items Flow B's labeller left unsure, not checked by
a person) are not used. Flow B's split sub-row ids '<row>.k' are mapped to the extracted row '<row>'.

Questions use build.py's templates (imported, never re-run), seed 4010, at most 2 per fact. New qids continue after
the highest existing number, every new item is `draft: true` with `added_by: "add_structure.py"`, and no gold cell from
the dev pair (alfalah_2025h1__2025h2) or from an existing test question is reused. Writes add_structure_report.json.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

from flow_c.contracts import QAQuestion
from flow_c.questions import build as B

ROOT = B.ROOT
HERE = B.HERE
QA = HERE / "qa_test.json"
DEV = HERE / "qa_dev.json"
GOLD = ROOT / "flow_b" / "gold" / "changes"
PAIRS = ROOT / "flow_b" / "pairs.json"
REPORT = HERE / "add_structure_report.json"
SEED = 4010
ADDED_BY = "add_structure.py"
ANNOTATOR = "auto-generated from Flow B gold changes, unchecked"
MAX_PER_FACT = 2
CENSUS = {  # flow_b/census.py PATTERNS (copied, flow_b is read-only)
    "period/unit change": lambda c: c["operation"] == "cell_edit" and "S" in [c["impact"], *c.get("secondary", [])],
    "new sub-row": lambda c: c["operation"] in ("row_add", "row_split"),
    "removed row": lambda c: c["operation"] in ("row_remove", "row_merge"),
    "renamed service": lambda c: c["operation"] == "row_rename",
    "column added": lambda c: c["operation"] in ("col_add", "col_split"),
    "header scope": lambda c: c["operation"] in ("col_rename", "col_remove"),
    "footnote moved": lambda c: c["operation"] in ("footnote_change", "row_move"),
}


def _pattern(c: dict) -> str | None:
    return next((n for n, f in CENSUS.items() if f(c)), None)


def facts_from_gold(docs, cells_by_doc) -> tuple[list, list[dict]]:
    rows: dict[str, list] = {}
    for cs in cells_by_doc.values():
        for c in cs:
            rows.setdefault(c.row_id, []).append(c)
    pairs = {p["id"]: p for p in json.loads(PAIRS.read_text(encoding="utf-8"))["pairs"]}
    facts, report, seen = [], [], set()
    for f in sorted(GOLD.glob("*.json")):
        if f.name.endswith(".second.json"):
            continue
        g = json.loads(f.read_text(encoding="utf-8"))
        p = pairs.get(g["pair"])
        if not p or p["split"] != "test":
            continue
        for u in g["items"]:
            if u.get("sample") == "changed_rows":
                continue
            for c in u["changes"]:
                pat = _pattern(c)
                if pat is None or c["impact"] not in "VCAS":
                    continue
                entry = {"pair": g["pair"], "pattern": pat, "operation": c["operation"], "old": u["old"], "new": u["new"]}
                report.append(entry)
                # Flow B splits one extracted row into sub-items '<row>.k'; the extracted (indexed) row is '<row>'
                old_rid = u["old"].split(".", 1)[0] if u["old"] else None
                new_rid = u["new"].split(".", 1)[0] if u["new"] else None
                key = (g["pair"], old_rid, new_rid)
                if u.get("ai_best_guess"):
                    entry["used"], entry["reason"] = False, "Claude's best guess on an unsure item, not checked by Flow B's labeller"
                    continue
                if key in seen:
                    entry["used"], entry["reason"] = False, "same row pair as an earlier change (one fact per row pair)"
                    continue
                seen.add(key)
                why = None
                if not (cells_by_doc.get(p["old"]) and cells_by_doc.get(p["new"])):
                    why = "pair outside Flow C (no PyMuPDF cells for one version)"
                elif c["operation"] == "cell_edit":
                    why = "cell text changed: text_visible under the README rule, not structure_only"
                elif c["operation"] in ("row_remove", "row_merge"):
                    why = "removed row: no cell in the new version, no structure_only template"
                elif new_rid not in rows:
                    why = "new row not in the PyMuPDF index Flow C retrieves from"
                elif old_rid and old_rid not in rows:
                    why = "old row not in the PyMuPDF index"
                if why:
                    entry["used"], entry["reason"] = False, why
                    continue
                new_cells = [x for x in rows[new_rid] if B.is_charge(x.text) and B.good_label(x)]
                if not new_cells:
                    entry["used"], entry["reason"] = False, "no value cell passes build.py's charge/label filter (garbled row)"
                    continue
                old, new = docs[p["old"]], docs[p["new"]]
                base = dict(pair=g["pair"], family=old.family, old_doc=old.id, new_doc=new.id,
                            old_date=B._old_date(old, docs), new_date=B._mid(new))
                nc = new_cells[0]
                if not old_rid:
                    fact = B.Fact("structure_only", "row_added_under_existing_service", new=nc, new_cells=[nc.id], **base)
                else:
                    olds = rows[old_rid]
                    same = sorted(B.norm(x.text) for x in olds) == sorted(B.norm(x.text) for x in rows[new_rid])
                    if not same:
                        entry["used"], entry["reason"] = False, "values differ between old and new row: not structure_only"
                        continue
                    oc = next((x for x in olds if B.norm(x.text) == B.norm(nc.text)), olds[0])
                    sub = "footnote_changed" if c["operation"] in ("footnote_change", "row_move") else "label_condition_changed"
                    fact = B.Fact("structure_only", sub, new=nc, old=oc, old_text=oc.text, old_cells=[oc.id],
                                  new_cells=[nc.id], **base)
                entry["used"], entry["subtype"] = True, fact.subtype
                facts.append(fact)
    return facts, report


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    raw = json.loads(QA.read_text(encoding="utf-8"))
    if any(q.get("added_by") == ADDED_BY for q in raw):
        sys.exit(f"{QA.name} already has items from {ADDED_BY}; it only appends once (never regenerates)")
    docs, cells = B.load_docs(), B.load_cells()
    facts, report = facts_from_gold(docs, cells)
    dev_cells = {c for q in json.loads(DEV.read_text(encoding="utf-8")) for c in q["gold_cells"]}
    used = {c for q in raw for c in q["gold_cells"]}
    rng = random.Random(SEED)
    n = max(int(q["qid"].rsplit(":", 1)[1]) for q in raw)
    new_items = []
    for f in facts:
        if f.pair in B.DEV_PAIRS:
            continue
        cands = [c for c in B.candidates(f, docs) if not (set(c["cells"]) & (dev_cells | used))]
        rng.shuffle(cands)
        # change questions first: they are the ones where change information can matter (RQ2/H2)
        cands.sort(key=lambda c: c["template"] not in ("what_changed", "condition_applies"))
        picked, templates = [], set()
        for c in cands:
            if c["template"] in templates:
                continue
            picked.append(c)
            templates.add(c["template"])
            if len(picked) == MAX_PER_FACT:
                break
        for c in picked:
            n += 1
            q = B.to_question(f, c, "test", n, natural=rng.random() < B.NATURAL_SHARE)
            item = q.model_dump(mode="json")
            item["annotator"] = ANNOTATOR
            item["added_by"] = ADDED_BY
            QAQuestion.model_validate(item)
            new_items.append(item)
    REPORT.write_text(json.dumps({"seed": SEED, "considered": len(report), "facts": len(facts),
                                  "questions_added": len(new_items), "changes": report}, indent=1,
                                 ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(report)} census-structural gold changes considered, {len(facts)} usable facts, {len(new_items)} questions")
    for e in report:
        print(f"  {'USED ' if e.get('used') else 'skip '} {e['pair']:24s} {e['pattern']:18s} {e.get('subtype') or e.get('reason')}")
    for it in new_items:
        print(f"  + {it['qid']} [{it['template']}] {it['question']}")
    if args.dry_run:
        print("dry run: qa_test.json unchanged")
        return
    QA.write_text(json.dumps(raw + new_items, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"appended {len(new_items)} items to {QA.name} ({len(raw)} -> {len(raw) + len(new_items)})")


if __name__ == "__main__":
    main()
