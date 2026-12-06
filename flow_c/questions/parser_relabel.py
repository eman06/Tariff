"""Independent re-labelling of the parser test set (parser_test.json), in three steps.

    python -m flow_c.questions.parser_relabel make                    # blind sheet parser_test_blind.json
    python -m flow_c.questions.parser_relabel compare                 # blind labels vs the old draft labels
    python -m flow_c.questions.parser_relabel apply --labeller "Ali Mazhar"

Why: the old labels, the questions and the regex baseline were drafted together, so the regex score (0.997 / 1.000)
is inflated. The blind sheet holds only qid, question and today; the labeller fills in the slots and the interval
from the question text and the conventions written at the top of the sheet, without opening parser_test.json,
flow_c/query.py (regex) or flow_c/dates.py.

`compare` lists every slot / interval disagreement in parser_relabel_diff.json and on screen. The labellers settle each
one by writing the agreed value into the blind sheet (and `"settled": true` on that item). `apply` is run by a person
only after that: it copies the blind sheet's labels into parser_test.json and sets `draft: false` and
`annotator: "<labeller>, labelled blind from the question text"`. It refuses while any item is unlabelled or has an
unsettled disagreement. It never changes `question` or `today`.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEST = HERE / "parser_test.json"
BLIND = HERE / "parser_test_blind.json"
DIFF = HERE / "parser_relabel_diff.json"
SLOTS = ["service", "customer_type", "account_type", "time_expression", "family"]

INSTRUCTIONS = [
    "Blind re-labelling of the Flow C parser test set. Fill in `gold` and `gold_interval` for every item from the",
    "question text and `today` ONLY. Do not open parser_test.json, flow_c/query.py, flow_c/dates.py or any earlier labels.",
    "Write your name in `labeller` (top of this file). Use `comment` for anything unclear; do not skip items.",
    "",
    "Slots (exactly as the parser is asked to extract them; write null when the question does not say):",
    "  service          the bank service or charge asked about, short, lower case, without the bank name, without the",
    "                   customer/account type and without the time phrase. Scoring tolerates small wording differences.",
    "  customer_type    one of: individual, corporate, sme, senior citizen, student, non-resident, freelancer; or null.",
    "  account_type     one of: current, savings, asaan, roshan digital, basic banking, foreign currency; or null.",
    "  time_expression  the words of the question that say when, copied exactly, without a leading in / on / during / for /",
    "                   as of / the; null if the question says nothing about time.",
    "  family           meezan_soc (Meezan Bank), alfalah_soc (Bank Alfalah), nbp_soc (NBP), bop_soc (Bank of Punjab), or null.",
    "",
    "gold_interval: the closed date range [start, end] (YYYY-MM-DD) the question asks about, worked out by hand from `today`:",
    "  no time phrase / today / now / currently / as of today      -> today .. today",
    "  a day -> that day (01/03/2025 is day first: 1 March 2025); a day without a year -> the latest such day on or before today",
    "  a month -> the whole month; a month without a year -> the latest such month that has started on or before today;",
    "     'last March' -> the latest March before the current month",
    "  a year -> 1 Jan .. 31 Dec; FY2025 / FY 2024-25 -> 1 Jul 2024 .. 30 Jun 2025 (Pakistan's fiscal year)",
    "  first half / H1 / Jan-Jun -> 1 Jan .. 30 Jun; second half / H2 / Jul-Dec -> 1 Jul .. 31 Dec; quarters are calendar quarters;",
    "     without a year -> the latest such half/quarter that has started on or before today",
    "  ranges 'A to B', 'between A and B', 'A - B' -> A.start .. B.end",
    "  last / previous month, quarter, half-year, year, week -> the previous COMPLETE calendar period (weeks Monday..Sunday)",
    "  this / current month, quarter, half-year, year, week; so far this year -> start of the current period .. today",
    "  next month / quarter / half-year / year -> the whole next calendar period",
    "  N days/weeks ago -> that single day; N months/years ago -> that whole calendar month/year",
    "  last / past N days, weeks, months, years; 'past year' -> rolling window [today - N units + 1 day, today];",
    "     note 'last year' is the calendar year, 'past year' the rolling one",
    "  start / beginning of X -> first day of X; end of X -> last day of X",
    "  before X / prior to X -> the single day before X starts; after X -> day after X ends .. today; since X / from X -> X.start .. today",
    "  'the 2025 change' / 'the March 2025 changes' -> assumed to take effect on 1 Jan of that year / the 1st of that month",
]


def make(force: bool) -> None:
    items = json.loads(TEST.read_text(encoding="utf-8"))
    if BLIND.exists() and not force:
        old = json.loads(BLIND.read_text(encoding="utf-8"))
        if any(any(v is not None for v in it["gold"].values()) or it["gold_interval"]["start"] for it in old["items"]):
            sys.exit(f"{BLIND.name} already has labels; refusing to overwrite (use --force only to start over)")
    sheet = {
        "instructions": INSTRUCTIONS,
        "labeller": "",
        "items": [{"qid": q["qid"], "question": q["question"], "today": q["today"],
                   "gold": {s: None for s in SLOTS}, "gold_interval": {"start": None, "end": None},
                   "comment": "", "settled": False} for q in items],
    }
    BLIND.write_text(json.dumps(sheet, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {BLIND.name}: {len(items)} items, no earlier labels")


def _norm(slot, v):
    from flow_c.eval_parser import norm
    return norm(slot, v)


def _disagreements(old: dict, new: dict) -> list[dict]:
    from flow_c.eval_parser import slot_match
    out = []
    for s in SLOTS:
        if not slot_match(s, new["gold"][s], old["gold"][s]) or (old["gold"][s] is None) != (new["gold"][s] is None):
            out.append({"field": s, "old": old["gold"][s], "new": new["gold"][s]})
    for k in ("start", "end"):
        if old["gold_interval"][k] != new["gold_interval"][k]:
            out.append({"field": f"interval.{k}", "old": old["gold_interval"][k], "new": new["gold_interval"][k]})
    return out


def _unlabelled(it: dict) -> bool:
    return not it["gold_interval"]["start"] or not it["gold_interval"]["end"] or not it["gold"]["service"]


def compare() -> None:
    old = {q["qid"]: q for q in json.loads(TEST.read_text(encoding="utf-8"))}
    sheet = json.loads(BLIND.read_text(encoding="utf-8"))
    todo = [it["qid"] for it in sheet["items"] if _unlabelled(it)]
    if todo:
        print(f"{len(todo)} items not labelled yet: {', '.join(todo[:10])}{' ...' if len(todo) > 10 else ''}")
    rows, n_items, field_counts = [], 0, {}
    for it in sheet["items"]:
        if _unlabelled(it):
            continue
        n_items += 1
        d = _disagreements(old[it["qid"]], it)
        for x in d:
            field_counts[x["field"]] = field_counts.get(x["field"], 0) + 1
        if d:
            rows.append({"qid": it["qid"], "question": it["question"], "today": it["today"], "differences": d,
                         "settled": it.get("settled", False)})
    agree = n_items - len(rows)
    DIFF.write_text(json.dumps({"labeller": sheet.get("labeller"), "items_compared": n_items, "items_agreeing": agree,
                                "by_field": field_counts, "disagreements": rows}, indent=1, ensure_ascii=False) + "\n",
                    encoding="utf-8")
    print(f"{n_items} labelled items compared: {agree} agree fully, {len(rows)} differ; by field {field_counts}")
    for r in rows:
        print(f"  {r['qid']}{' (settled)' if r['settled'] else ''}: {r['question']}  [today {r['today']}]")
        for x in r["differences"]:
            print(f"      {x['field']}: old {x['old']!r} | new {x['new']!r}")
    print(f"wrote {DIFF.name}")


def apply(labeller: str) -> None:
    items = json.loads(TEST.read_text(encoding="utf-8"))
    old = {q["qid"]: q for q in items}
    sheet = json.loads(BLIND.read_text(encoding="utf-8"))
    by = {it["qid"]: it for it in sheet["items"]}
    missing = [q for q in old if q not in by or _unlabelled(by[q])]
    open_ = [q for q, it in by.items() if _disagreements(old[q], it) and not it.get("settled")]
    if missing or open_:
        sys.exit(f"not applied: {len(missing)} unlabelled, {len(open_)} unsettled disagreements "
                 f"({', '.join((missing + open_)[:10])})")
    for q in items:
        it = by[q["qid"]]
        q["gold"] = {s: it["gold"][s] for s in SLOTS}
        q["gold_interval"] = {"start": it["gold_interval"]["start"], "end": it["gold_interval"]["end"]}
        q["draft"] = False
        q["annotator"] = f"{labeller}, labelled blind from the question text"
    TEST.write_text(json.dumps(items, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"applied {len(items)} labels to {TEST.name} (draft: false, annotator '{labeller}')")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make")
    m.add_argument("--force", action="store_true")
    sub.add_parser("compare")
    a = sub.add_parser("apply")
    a.add_argument("--labeller", required=True)
    args = ap.parse_args()
    if args.cmd == "make":
        make(args.force)
    elif args.cmd == "compare":
        compare()
    else:
        apply(args.labeller)


if __name__ == "__main__":
    main()
