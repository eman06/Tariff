"""Typed change records from an alignment (proposal 13.6). This is condition P's input for Flow C.

Operation comes from the alignment (cell edit, row add/remove/rename/move/split/merge, column
add/remove/rename/split, footnote changed). Impact:

    N  no change in meaning (formatting, rewording that says the same thing)
    V  value change (amount, rate, minimum, maximum) — computed from ParsedValue, never from strings
    C  condition change (when / under which circumstances the charge applies, waivers, "whichever is higher")
    A  applicability change (who or what it applies to: customer group, account, product, card type)
    S  scope / basis change (period, unit, calculation base, currency, what one charge covers)

V and pure-format N are decided by rules here. Everything the rules cannot decide (reworded text,
added/removed rows, notes) goes to the LLM classifier (api or local few-shot) or, for the `rules`
baseline, gets a fixed default label.

    python -m flow_b.changes --all --impact rules
    python -m flow_b.changes --pair meezan_2026h2__2027h1 --impact local_fewshot
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path
from typing import Literal, Optional

from pydantic import BaseModel, Field
from rapidfuzz import fuzz

from common.schema import ParsedValue
from flow_a.value_parser import annualised, parse_value
from flow_b.align import Alignment, Link, align_pair, load_pairs, rows_index
from flow_b.rows import Row, norm

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "flow_b" / "changes"
FEWSHOT = Path(__file__).with_name("fewshot.json")

Impact = Literal["N", "V", "C", "A", "S"]
Operation = Literal["cell_edit", "row_add", "row_remove", "row_rename", "row_move", "row_split", "row_merge",
                    "col_add", "col_remove", "col_rename", "col_split", "footnote_change"]
# label given by the `rules` baseline when rules cannot decide (set from the dev split, see tune.py)
RULES_DEFAULT: dict[str, Impact] = {"row_add": "A", "row_remove": "A", "text": "C", "footnote_change": "C",
                                    "row_rename": "N", "col_rename": "S", "col_add": "S", "col_remove": "S"}
_FIELDS = ("kind", "amount", "currency", "rate_pct", "minimum", "maximum", "rule", "period", "unit_note")


class ChangeRecord(BaseModel):
    """One change between two versions. Same shape for the structural differ (P) and the text diff (B2)."""
    change_id: str
    pair: str
    source: Literal["structural", "text_diff"]
    operation: str
    impact: Optional[Impact] = None            # None for the text diff (it does not type impact)
    secondary: list[Impact] = Field(default_factory=list)
    impact_by: Optional[str] = None            # "rule" | "default" | "llm:<model>" | "fallback"
    old_rid: Optional[str] = None
    new_rid: Optional[str] = None
    service: str = ""                          # label path, new version if present
    column: Optional[str] = None
    old_text: Optional[str] = None
    new_text: Optional[str] = None
    old_value: Optional[ParsedValue] = None
    new_value: Optional[ParsedValue] = None
    delta_pct: Optional[float] = None          # relative change in the comparable number (annualised if periods differ)
    align_score: Optional[float] = None
    align_method: Optional[str] = None
    note: str = ""                             # one-line human-readable summary (what Flow C shows)


# ------------------------------------------------------------------ rules on parsed values
def _same_numbers(o: ParsedValue, n: ParsedValue) -> bool:
    return all(getattr(o, f) == getattr(n, f) for f in _FIELDS)


def _main_number(v: ParsedValue) -> Optional[float]:
    for f in ("amount", "rate_pct", "minimum", "maximum"):
        x = getattr(v, f)
        if x is not None:
            return x
    return None


def _pct(a: Optional[float], b: Optional[float]) -> Optional[float]:
    if a is None or b is None or a == 0:
        return None
    return round(100 * (b - a) / a, 2)


def _format_only(a: str, b: str) -> bool:
    strip = lambda s: norm(s.replace("/-", "").replace("rs.", "rs").replace("pkr", "rs"))
    return strip(a) == strip(b) or fuzz.token_set_ratio(strip(a), strip(b)) >= 97


def rule_impact(old_raw: str, new_raw: str) -> tuple[Optional[Impact], list[Impact], Optional[float], str]:
    """(impact, secondary, delta_pct, reason). impact None means the rules cannot decide -> LLM."""
    o, n = parse_value(old_raw), parse_value(new_raw)
    if _format_only(old_raw, new_raw):
        return "N", [], None, "same text after formatting"
    if o.kind == "text" or n.kind == "text":
        return None, [], None, "free text changed"
    if _same_numbers(o, n):
        # numbers, period and unit identical but wording differs: maybe a reworded condition
        if fuzz.token_set_ratio(norm(old_raw), norm(new_raw)) >= 90:
            return "N", [], None, "same parsed value, minor wording"
        return None, [], None, "same numbers, different wording"
    if n.kind in ("free", "nil") or o.kind in ("free", "nil"):
        return "V", [], _pct(_main_number(o), _main_number(n)), "became free / started charging"
    bounds = lambda v: {x for x in (v.minimum, v.maximum) if x is not None}
    if o.rule != n.rule and o.rate_pct == n.rate_pct and bounds(o) == bounds(n) and o.amount == n.amount:
        return "C", [], None, "'whichever is higher/lower' changed"
    sec: list[Impact] = []
    if o.period != n.period or o.unit_note != n.unit_note or o.currency != n.currency and o.currency and n.currency:
        ya, yb = annualised(o), annualised(n)
        if ya is not None and yb is not None:
            d = _pct(ya, yb)
            return ("V", ["S"], d, "period changed; compared per year") if d else ("S", [], 0.0, "period changed, same yearly cost")
        sec = ["S"]
    if o.rule != n.rule:
        sec = sorted(set(sec) | {"C"})
    if o.kind != n.kind and {o.kind, n.kind} & {"rate", "rate_with_bounds"} and {o.kind, n.kind} & {"amount"}:
        return "S", ["V"], None, "flat amount <-> percentage"
    d = None
    for f in ("amount", "rate_pct", "minimum", "maximum"):
        if getattr(o, f) != getattr(n, f):
            d = _pct(getattr(o, f), getattr(n, f))
            break
    if any(getattr(o, f) != getattr(n, f) for f in ("amount", "rate_pct", "minimum", "maximum")):
        return "V", sec, d, "number changed"
    if sec:
        return sec[0], sec[1:], None, "basis/condition changed"
    return None, [], None, "unclear"


# ------------------------------------------------------------------ LLM classifier
class ImpactLabel(BaseModel):
    impact: Impact
    secondary: list[Impact] = Field(default_factory=list)
    reason: str = ""


SYSTEM = """You label changes between two versions of a Pakistani bank's Schedule of Charges.
Choose the main impact of the change:
  N = no change in meaning (formatting, synonyms, reordering words)
  V = the charge amount / rate / minimum / maximum changed
  C = a condition changed: when or under which circumstances the charge applies (waivers, thresholds, "whichever is higher", time limits)
  A = applicability changed: who or what the charge applies to (customer group, account type, card type, product), or a charge for a new/removed group
  S = scope or basis changed: period, unit, calculation base, currency, or what one charge covers
Do not do arithmetic; numbers were compared by code. Reply with JSON only:
{"impact": "N|V|C|A|S", "secondary": [], "reason": "<12 words>"}"""


def _fewshot() -> list[dict]:
    if FEWSHOT.exists():
        return json.loads(FEWSHOT.read_text(encoding="utf-8"))["examples"]
    return []


def _render(op: str, service: str, old: Optional[str], new: Optional[str]) -> str:
    return f"operation: {op}\nservice: {service[:300]}\nold: {(old or '(none)')[:500]}\nnew: {(new or '(none)')[:500]}"


def llm_impact(op: str, service: str, old: Optional[str], new: Optional[str], backend: str):
    from flow_b.models import ask
    shots = "".join(f"\n\nExample\n{_render(e['operation'], e['service'], e['old'], e['new'])}\n"
                    f"answer: {json.dumps({'impact': e['impact'], 'secondary': e.get('secondary', []), 'reason': e['reason']})}"
                    for e in _fewshot())
    return ask(backend, SYSTEM + shots, _render(op, service, old, new), ImpactLabel, task="impact")


# ------------------------------------------------------------------ alignment -> records
def _rowtext(r: Optional[Row]) -> Optional[str]:
    return None if r is None else " | ".join(v for v in r.values.values() if v)


def records(al: Alignment, old_rows: dict[str, Row], new_rows: dict[str, Row]) -> list[ChangeRecord]:
    """Structural change records with operation set and impact filled by rules where they can decide."""
    out: list[ChangeRecord] = []
    k = 0

    def add(**kw):
        nonlocal k
        k += 1
        out.append(ChangeRecord(change_id=f"{al.pair}:s{k}", pair=al.pair, source="structural", **kw))

    for l in al.rows:
        o = old_rows.get(l.old) if l.old else None
        n = new_rows.get(l.new) if l.new else None
        svc = (n or o).key if (n or o) else ""
        common = dict(old_rid=l.old, new_rid=l.new, service=svc, align_score=l.score, align_method=l.method)
        if l.kind in ("added", "removed"):
            r = n or o
            op = "footnote_change" if r.kind == "note" else ("row_add" if l.kind == "added" else "row_remove")
            add(operation=op, old_text=_rowtext(o), new_text=_rowtext(n), note=f"{l.kind}: {svc}", **common)
            continue
        if l.kind in ("split", "merged"):
            add(operation="row_split" if l.kind == "split" else "row_merge", old_text=_rowtext(o), new_text=_rowtext(n),
                note=f"{l.kind}: {o.key} -> {n.key}", **common)
            continue
        if o is None or n is None:
            continue
        if l.kind == "renamed":
            add(operation="row_rename", old_text=o.key, new_text=n.key, note=f"renamed: {o.key} -> {n.key}", **common)
        elif l.kind == "moved":
            add(operation="row_move", old_text=o.key, new_text=n.key, impact="N", impact_by="rule",
                note=f"moved: {o.key} -> {n.key}", **common)
        for col in sorted(set(o.values) | set(n.values)):
            a, b = o.values.get(col, ""), n.values.get(col, "")
            if not a and not b or norm(a) == norm(b):
                continue
            if not a or not b:
                if col in o.values and col in n.values:          # cell emptied / filled
                    pass
                else:
                    continue                                     # column-level change, reported below
            op = "footnote_change" if o.kind == "note" else "cell_edit"
            imp, sec, d, why = rule_impact(a, b) if a and b else (None, [], None, "cell emptied or filled")
            add(operation=op, column=col, old_text=a or None, new_text=b or None,
                old_value=parse_value(a) if a else None, new_value=parse_value(b) if b else None,
                impact=imp, secondary=sec, delta_pct=d, impact_by="rule" if imp else None,
                note=f"{svc} [{col}]: {a or '(empty)'} -> {b or '(empty)'} ({why})", **common)
    for c in al.columns:
        if c.kind in ("added", "removed", "renamed", "split"):
            add(operation={"added": "col_add", "removed": "col_remove", "renamed": "col_rename", "split": "col_split"}[c.kind],
                old_text=c.old.split("#", 1)[1] if c.old else None, new_text=c.new.split("#", 1)[1] if c.new else None,
                service=(c.new or c.old).split("#", 1)[0], note=f"column {c.kind}: {c.old} -> {c.new}",
                align_score=c.score, align_method=c.method)
    return out


def type_impacts(recs: list[ChangeRecord], method: str) -> list[ChangeRecord]:
    """Fill impact for records the rules left open: default label (rules) or LLM (api/local few-shot)."""
    backend = {"api_fewshot": "api", "local_fewshot": "local"}.get(method)
    for r in recs:
        if r.impact is not None:
            continue
        if backend is None:
            r.impact = RULES_DEFAULT.get(r.operation, RULES_DEFAULT["text"])
            r.impact_by = "default"
            continue
        res, log = llm_impact(r.operation, r.service, r.old_text, r.new_text, backend)
        if res is None:
            r.impact, r.impact_by = RULES_DEFAULT.get(r.operation, RULES_DEFAULT["text"]), "fallback"
        else:
            r.impact, r.secondary, r.impact_by = res.impact, [s for s in res.secondary if s != res.impact], f"llm:{log.model}"
    return recs


def save(pair: str, name: str, recs: list[ChangeRecord]) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / f"{pair}.{name}.json"
    f.write_text(json.dumps([r.model_dump() for r in recs], indent=1, ensure_ascii=False), encoding="utf-8")
    return f


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pair", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--align", default="hungarian", choices=["hungarian", "hungarian+llm"])
    ap.add_argument("--backend", default="local", choices=["api", "local"], help="for the alignment tie-break")
    ap.add_argument("--impact", default="rules", choices=["rules", "api_fewshot", "local_fewshot"])
    ap.add_argument("--parser", default="pymupdf")
    args = ap.parse_args()
    for p in load_pairs():
        if not (args.all or p["id"] in (args.pair or [])):
            continue
        al = align_pair(p, args.align, args.backend, args.parser)
        if al is None:
            print(f"SKIP {p['id']}: canonical tables missing")
            continue
        recs = type_impacts(records(al, rows_index(p["old"], args.parser), rows_index(p["new"], args.parser)), args.impact)
        f = save(p["id"], f"structural.{args.impact}", recs)
        by: dict[str, int] = {}
        for r in recs:
            by[r.impact or "-"] = by.get(r.impact or "-", 0) + 1
        print(f"{p['id']:28s} {len(recs):5d} changes  impact={by}  -> {f.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
