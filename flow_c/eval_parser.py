"""Evaluate the question parser and write dashboard/data/parser.json (ParserResult in dashboard/lib/types.ts).

    python -m flow_c.eval_parser                # test split; writes parser.json
    python -m flow_c.eval_parser --split dev    # dev split; prints only (prompt and regex work happen on dev)

Methods: "regex" (query.parse_regex) always; "llm" (query.parse_llm, Gemini 3.5 Flash-Lite; see llm.py) only when
llm.available(llm.DEFAULT_BACKEND). Only methods that actually ran are written.

Metrics, over the n questions of the split:
    slot_exact_match           micro-average over 5 slots x n (service, customer_type, account_type, time_expression,
                               family). Values are compared in lower case without punctuation or extra spaces; a
                               time expression also loses a leading in / on / during / for / over / as of / as on /
                               at / the. The service matches when rapidfuzz token_set_ratio >= 90 (exact match if
                               rapidfuzz is not installed). A failed parse is wrong on every slot.
    date_interval_exact_match  dates.resolve_or_today(parsed.time_expression, today) equals gold_interval exactly.
    schema_valid_rate          share of questions whose output validated as ParsedQuery.
Status is "partial" while any label is still a draft.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import date, datetime, timezone
from pathlib import Path

from flow_c import llm
from flow_c.dates import resolve_or_today
from flow_c.query import parse_llm, parse_regex

try:
    from rapidfuzz import fuzz
except ImportError:
    fuzz = None

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS = ROOT / "flow_c" / "questions"
OUT = ROOT / "dashboard" / "data" / "parser.json"
SLOTS = ["service", "customer_type", "account_type", "time_expression", "family"]
_LEADING = re.compile(r"^(in|on|during|for|over|as of|as on|at|the)\s+")


def norm(slot: str, value: str | None) -> str:
    s = (value or "").lower()
    s = re.sub(r"[‐-―−]", "-", s)
    s = re.sub(r"[?!,;:\"'()]", " ", s)
    s = re.sub(r"\s+", " ", s).strip().rstrip(".")
    if slot == "time_expression":
        prev = None
        while prev != s:
            prev, s = s, _LEADING.sub("", s)
    return s


def slot_match(slot: str, pred: str | None, gold: str | None) -> bool:
    p, g = norm(slot, pred), norm(slot, gold)
    if slot == "service" and fuzz is not None and p and g:
        return fuzz.token_set_ratio(p, g) >= 90
    return p == g


def score(items: list[dict], preds: list) -> dict:
    slots = {s: 0 for s in SLOTS}
    dates_ok = valid = 0
    for q, p in zip(items, preds):
        if p is None:
            continue
        valid += 1
        for s in SLOTS:
            slots[s] += slot_match(s, getattr(p, s), q["gold"][s])
        today = date.fromisoformat(q["today"])
        iv = resolve_or_today(p.time_expression, today)
        dates_ok += (iv.start.isoformat(), iv.end.isoformat()) == (q["gold_interval"]["start"], q["gold_interval"]["end"])
    n = len(items)
    return {"slot_exact_match": round(sum(slots.values()) / (n * len(SLOTS)), 4),
            "date_interval_exact_match": round(dates_ok / n, 4),
            "schema_valid_rate": round(valid / n, 4),
            "per_slot": {s: round(c / n, 4) for s, c in slots.items()}}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=["test", "dev"], default="test")
    args = ap.parse_args()
    items = json.loads((QUESTIONS / f"parser_{args.split}.json").read_text(encoding="utf-8"))
    print(f"{len(items)} {args.split} questions; service match: "
          + ("rapidfuzz token_set_ratio >= 90" if fuzz else "exact (rapidfuzz not installed)"))

    runs = {"regex": [parse_regex(q["question"], date.fromisoformat(q["today"])) for q in items]}
    if llm.available(llm.DEFAULT_BACKEND):
        runs["llm"] = [parse_llm(q["question"], date.fromisoformat(q["today"]))[0] for q in items]
    else:
        print("GEMINI_API_KEY not set: only the regex baseline ran. The LLM method still has to be run "
              "(set GEMINI_API_KEY in .env and re-run python -m flow_c.eval_parser).")

    methods = []
    for name, preds in runs.items():
        r = score(items, preds)
        print(f"{name}: slot {r['slot_exact_match']:.3f}  interval {r['date_interval_exact_match']:.3f}  "
              f"schema {r['schema_valid_rate']:.3f}  per slot {r['per_slot']}")
        for q, p in zip(items, preds):
            wrong = [s for s in SLOTS if p is None or not slot_match(s, getattr(p, s), q["gold"][s])]
            if wrong:
                print(f"  {q['qid']} wrong {wrong}: {p.model_dump() if p else None}")
        methods.append({"name": name, "slot_exact_match": r["slot_exact_match"],
                        "date_interval_exact_match": r["date_interval_exact_match"],
                        "schema_valid_rate": r["schema_valid_rate"]})

    if args.split != "test":
        return
    status = "partial" if any(q["draft"] for q in items) or "llm" not in runs else "complete"
    out = {"owner": "Umaima (23i-0790)", "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "status": status, "n": len(items), "methods": methods}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} (status {status})")


if __name__ == "__main__":
    main()
