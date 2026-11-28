"""Deterministic parser for charge strings in Schedules of Charges.

    "Rs. 2,800/- (Per annum)"               -> amount 2800 PKR per_annum
    "0.18%, minimum Rs. 2,500/-"            -> rate 0.18 % with minimum 2500
    "Rs. 300 or 1% whichever is higher"     -> rate 1 %, minimum 300, rule higher
    "At actual, minimum Rs. 7,000/- per 500 grams"

No language model is involved: every number the answer generator sees about a
value comes from here.
"""
from __future__ import annotations

import re

from common.schema import ParsedValue

_MONEY = re.compile(r"(rs\.?|pkr|usd|us\$|\$|eur|gbp|aed|sar)\s*(\d[\d,]*(?:\.\d+)?)", re.I)
_PCT = re.compile(r"(\d+(?:\.\d+)?)\s*%")
_MIN = re.compile(r"(?:min(?:imum)?\.?|min\s+of)\s*(?:charges?\s*)?(?:of\s*)?(rs\.?|pkr|usd|us\$|\$)?\s*(\d[\d,]*(?:\.\d+)?)", re.I)
_MAX = re.compile(r"(?:max(?:imum)?\.?)\s*(?:of\s*)?(rs\.?|pkr|usd|us\$|\$)?\s*(\d[\d,]*(?:\.\d+)?)", re.I)
_UNIT = re.compile(r"per\s+(\d[\d,]*)\s*(grams?|gm|kg|pages?|leaves?|leafs?)", re.I)

_PERIODS = [
    (re.compile(r"per\s*annum|p\.?\s*a\.?\b|annual(?:ly)?|per\s*year|yearly", re.I), "per_annum"),
    (re.compile(r"half[\s-]*year(?:ly)?|semi[\s-]*annual", re.I), "per_half_year"),
    (re.compile(r"quarter(?:ly)?", re.I), "per_quarter"),
    (re.compile(r"per\s*month|monthly|p\.?\s*m\.?\b", re.I), "per_month"),
    (re.compile(r"per\s*day|daily", re.I), "per_day"),
    (re.compile(r"per\s*(?:transaction|txn|instance of transaction)", re.I), "per_transaction"),
    (re.compile(r"per\s*session", re.I), "per_session"),
    (re.compile(r"per\s*person", re.I), "per_person"),
    (re.compile(r"per\s*bill", re.I), "per_bill"),
    (re.compile(r"per\s*leaf", re.I), "per_leaf"),
    (re.compile(r"per\s*(?:instance|request|occasion)", re.I), "per_instance"),
    (re.compile(r"\bflat\b", re.I), "flat"),
]

_CUR_MAP = {"rs": "PKR", "rs.": "PKR", "pkr": "PKR", "usd": "USD", "us$": "USD", "$": "USD",
            "eur": "EUR", "gbp": "GBP", "aed": "AED", "sar": "SAR"}


def _num(s: str) -> float:
    return float(s.replace(",", ""))


def _cur(tok: str | None) -> str | None:
    return _CUR_MAP.get(tok.lower()) if tok else None


def _period(text: str):
    for rx, name in _PERIODS:
        if rx.search(text):
            return name
    return None


def parse_value(raw: str) -> ParsedValue:
    text = " ".join((raw or "").split())
    low = text.lower().rstrip(".").strip()
    if not low or low in {"-", "--", "n/a", "na"}:
        return ParsedValue(raw=raw, kind="text")
    if re.fullmatch(r"(nil|none|no charge|not applicable)\.?", low):
        return ParsedValue(raw=raw, kind="nil", amount=0.0)
    if re.fullmatch(r"(free( of cost)?|waived)\.?", low):
        return ParsedValue(raw=raw, kind="free", amount=0.0)

    period = _period(text)
    unit = _UNIT.search(text)
    unit_note = f"per {unit.group(1)} {unit.group(2).lower()}" if unit else None
    rule = "higher" if "whichever is higher" in low else "lower" if "whichever is lower" in low else None

    mn = _MIN.search(text)
    mx = _MAX.search(text)
    pct = _PCT.search(text)
    money = [m for m in _MONEY.finditer(text)
             if not (mn and mn.start() <= m.start() < mn.end()) and not (mx and mx.start() <= m.start() < mx.end())]

    minimum = _num(mn.group(2)) if mn else None
    maximum = _num(mx.group(2)) if mx else None
    currency = _cur(money[0].group(1)) if money else _cur(mn.group(1)) if mn and mn.group(1) else ("PKR" if mn or mx else None)

    if low.startswith("at actual"):
        return ParsedValue(raw=raw, kind="at_actual", minimum=minimum, maximum=maximum,
                           currency=currency, period=period, unit_note=unit_note)

    if pct:
        # "Rs. 300 or 1% whichever is higher": the money term acts as the floor/ceiling
        if rule and money and minimum is None and maximum is None:
            bound = _num(money[0].group(2))
            if rule == "higher":
                minimum = bound
            else:
                maximum = bound
        kind = "rate_with_bounds" if (minimum is not None or maximum is not None) else "rate"
        return ParsedValue(raw=raw, kind=kind, rate_pct=float(pct.group(1)), minimum=minimum,
                           maximum=maximum, rule=rule, currency=currency, period=period, unit_note=unit_note)

    if money:
        return ParsedValue(raw=raw, kind="amount", amount=_num(money[0].group(2)), currency=currency,
                           minimum=minimum, maximum=maximum, period=period, unit_note=unit_note)

    bare = re.fullmatch(r"(\d[\d,]*(?:\.\d+)?)\s*(?:/-)?", low)
    if bare:
        return ParsedValue(raw=raw, kind="amount", amount=_num(bare.group(1)), period=period)

    if minimum is not None or maximum is not None:
        return ParsedValue(raw=raw, kind="amount", minimum=minimum, maximum=maximum,
                           currency=currency, period=period, unit_note=unit_note)
    return ParsedValue(raw=raw, kind="text", period=period, unit_note=unit_note)


_PER_YEAR = {"per_annum": 1, "per_half_year": 2, "per_quarter": 4, "per_month": 12, "per_day": 365}


def annualised(v: ParsedValue) -> float | None:
    """Yearly cost of a recurring flat charge, or None if not comparable."""
    if v.kind not in ("amount", "nil", "free") or v.amount is None or v.period not in _PER_YEAR:
        return None
    return v.amount * _PER_YEAR[v.period]
