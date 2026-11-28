"""Deterministic resolver: raw time expression -> closed date interval [start, end].

    resolve("last half-year", date(2025, 9, 10))       -> 2025-01-01 .. 2025-06-30
    resolve("before the 2025 change", date(2026, 11, 28)) -> 2024-12-31 .. 2024-12-31 (with a note)
    resolve(None, today)                                -> today .. today, assumed_today=True

The language model only copies the expression out of the question (query.py); every date is computed here.
The gold intervals in flow_c/questions/parser_*.json follow these conventions.

  Nothing (None, "", spaces)    [today, today], assumed_today=True, note "No date in the question; answered as of <today>."
  today, now, currently, current, at present, right now, these days, latest, nowadays, at the moment
                                [today, today].
  yesterday                     [today-1, today-1].
  A day                         that single day. 2025-03-01; 01.03.2025, 01/03/2025, 01-03-2025 (day first, as written
                                in Pakistan; a two-digit year means 20yy); 1 March 2025; 1st Mar 2025; March 1, 2025.
                                Without a year ("1 March"): the latest such day on or before today.
  A month                       "March 2025", "Mar 2025", "2025-03", "03/2025": the whole month. "March" alone: the
                                latest March that has started on or before today (possibly the current, unfinished
                                month). "last March": the latest March before the current month.
  A year                        "2025": 1 Jan .. 31 Dec.
  Fiscal year                   "FY2025", "FY25", "FY 2024-25", "fiscal year 2025": 1 Jul 2024 .. 30 Jun 2025
                                (Pakistan's July-June fiscal year, named by the year it ends in).
  Half-year                     "first half of 2025", "1st half 2025", "H1 2025", "2025 H1", "1H 2025", "Jan-Jun 2025",
                                "January to June 2025": 1 Jan .. 30 Jun. Second half / latter half / "last half of
                                2025" / H2 / "July-December": 1 Jul .. 31 Dec. Without a year: the latest such half
                                that has started on or before today.
  Quarter                       "Q1 2025", "2025 Q3", "first quarter of 2025": calendar quarters. Without a year: the
                                latest such quarter that has started on or before today.
  Ranges                        "A - B", "A to B", "between A and B", "from A to B" = [A.start, B.end]. A month without
                                a year takes the year of the other side ("July-December 2026"); a start month later
                                than the end month belongs to the year before ("Nov - Feb 2025" = 1 Nov 2024 ..
                                28 Feb 2025).
  last / previous / prior month, quarter, half-year (or "half"), year, week
                                the previous complete calendar period (weeks run Monday..Sunday). "last half-year" on
                                10 Sep 2025 = 1 Jan .. 30 Jun 2025; on 10 Mar 2025 = 1 Jul .. 31 Dec 2024.
  this / current month, quarter, half-year, year, week; "earlier this year"; "so far this year"
                                start of the current period .. today (later days have not happened yet).
  next month, quarter, half-year, year
                                the whole next calendar period (upcoming schedules).
  N days ago, N weeks ago       that single day.
  N months ago, N years ago     that whole calendar month / year ("2 months ago" in Nov 2026 = September 2026).
  last / past / previous N days, weeks, months, years; "past year", "past month" (N = 1)
                                rolling window ending today: [today - N units + 1 day, today]; "last 6 months" on
                                28 Nov 2026 = 29 May .. 28 Nov 2026. "last year" is the calendar year, "past year"
                                the rolling one. A day that does not exist in the target month is clamped
                                (31 May minus 3 months = 28/29 Feb).
  start / beginning of X, end of X
                                the first / last day of X.
  this year, last year, next year inside a longer expression ("March last year", "first half of this year")
                                stand for that year's number.
  before X, prior to X          the single day before X starts ("before 1 March 2025" = 28 Feb 2025; "before July
                                2025" = 30 Jun 2025): the fee "before" a date is the one in force just before it.
  after X                       the day after X ends .. today (one day if that is after today).
  since X, from X               X.start .. today (one day if X starts after today).
  Events                        "the 2025 change", "the March 2025 changes", "the 2027 revision", "the change in 2025".
                                With events={"2025 change": date(...)}, the date is looked up (keys and references
                                are compared in lower case, without "the", with plurals made singular). Otherwise the
                                change is assumed to take effect at the start of the named period: 1 January of the
                                year (the start of its first half) or the 1st of the named month, and the note says
                                so. "before <event>" = the day before it; "after/since <event>" = the event day ..
                                today; the event alone = that day.
  Ignored words                 leading in, on, during, for, over, as of, as on, at, w.e.f., effective, the; trailing
                                "period", "so far", "to date".

Anything else raises ValueError; resolve_or_today() turns that into "as of today" with a note, which is what the
pipeline and eval_parser.py use.
"""
from __future__ import annotations

import calendar
import re
from datetime import date, timedelta
from typing import Callable, Optional

from flow_c.contracts import Interval

MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
               "November", "December"]
MONTHS = {name.lower(): i for i, name in enumerate(MONTH_NAMES, 1)} | {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "sept": 9, "oct": 10,
    "nov": 11, "dec": 12}
_MON = "(" + "|".join(sorted(MONTHS, key=len, reverse=True)) + ")"
_YEAR = r"((?:19|20)\d{2})"
_NUMBERS = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
            "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "eighteen": 18, "twenty four": 24}
_NUM = r"(\d{1,3}|" + "|".join(sorted(_NUMBERS, key=len, reverse=True)) + ")"
_ORD = {"first": 1, "1st": 1, "second": 2, "2nd": 2, "third": 3, "3rd": 3, "fourth": 4, "4th": 4,
        "latter": 2, "last": 2}
_UNIT = r"(day|week|month|quarter|half year|half|year)"
_TODAY = {"today", "now", "currently", "current", "at present", "present", "presently", "right now", "these days",
          "latest", "nowadays", "at the moment", "as of now", "as of today", "this moment", "currently applicable"}
_LEADING = re.compile(r"^(in|on|during|for|over|as of|as on|as at|at|w\.e\.f\.?|wef|effective|the)\s+")
_TRAILING = re.compile(r"\s+(period|so far|to date|till date)$")
_EVENT_WORD = r"(?:(?:fee|price|tariff|schedule|soc|charges?|rate)\s+)?(?:change|revision|amendment|update|increase|hike)s?"

Span = tuple[date, date, str]


def month_end(y: int, m: int) -> date:
    return date(y, m, calendar.monthrange(y, m)[1])


def add_months(d: date, n: int) -> date:
    k = d.year * 12 + d.month - 1 + n
    y, m = divmod(k, 12)
    return date(y, m + 1, min(d.day, calendar.monthrange(y, m + 1)[1]))


def _num(tok: str) -> int:
    return int(tok) if tok.isdigit() else _NUMBERS[tok]


def _period(unit: str, d: date) -> tuple[date, date]:
    """The calendar period of kind `unit` that contains d."""
    if unit == "day":
        return d, d
    if unit == "week":
        s = d - timedelta(days=d.weekday())
        return s, s + timedelta(days=6)
    if unit == "month":
        return d.replace(day=1), month_end(d.year, d.month)
    if unit == "quarter":
        m = 3 * ((d.month - 1) // 3) + 1
        return date(d.year, m, 1), month_end(d.year, m + 2)
    if unit in ("half year", "half"):
        m = 1 if d.month <= 6 else 7
        return date(d.year, m, 1), month_end(d.year, m + 5)
    return date(d.year, 1, 1), date(d.year, 12, 31)


def _latest_started(make: Callable[[int], tuple[date, date]], today: date) -> tuple[date, date]:
    s, e = make(today.year)
    return (s, e) if s <= today else make(today.year - 1)


def _half(y: int, h: int) -> tuple[date, date]:
    return (date(y, 1, 1), date(y, 6, 30)) if h == 1 else (date(y, 7, 1), date(y, 12, 31))


def _quarter(y: int, q: int) -> tuple[date, date]:
    return date(y, 3 * q - 2, 1), month_end(y, 3 * q)


def _normalise(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[‐-―−]", "-", s)
    s = re.sub(r"[?!,;:\"()]|'s\b|'", " ", s)
    s = re.sub(r"\s*-\s*", "-", s)
    s = re.sub(r"(\w)-(day|week|month|year|yearly)\b", r"\1 \2", s)
    s = re.sub(r"\s+", " ", s).strip().rstrip(".")
    prev = None
    while prev != s:
        prev = s
        s = _TRAILING.sub("", _LEADING.sub("", s)).strip()
    return s


def _ymd(y: int, m: int, d: int) -> date:
    if y < 100:
        y += 2000
    return date(y, m, d)


def _atomic(s: str, today: date) -> Optional[Span]:
    """Expressions that name one period, absolute or relative to today."""
    if s in _TODAY:
        return today, today, ""
    if s == "yesterday":
        d = today - timedelta(days=1)
        return d, d, ""
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        d = _ymd(int(m[1]), int(m[2]), int(m[3]))
        return d, d, ""
    if m := re.fullmatch(r"(\d{1,2})[./-](\d{1,2})[./-](\d{4}|\d{2})", s):
        d = _ymd(int(m[3]), int(m[2]), int(m[1]))
        return d, d, ""
    if m := re.fullmatch(rf"(\d{{1,2}})(?:st|nd|rd|th)? (?:of )?{_MON}(?: {_YEAR})?", s):
        return _day(int(m[1]), MONTHS[m[2]], m[3], today)
    if m := re.fullmatch(rf"{_MON} (\d{{1,2}})(?:st|nd|rd|th)?(?: {_YEAR})?", s):
        return _day(int(m[2]), MONTHS[m[1]], m[3], today)
    if m := re.fullmatch(rf"{_MON}(?: of)? {_YEAR}", s):
        y, mo = int(m[2]), MONTHS[m[1]]
        return date(y, mo, 1), month_end(y, mo), ""
    if m := re.fullmatch(rf"{_YEAR}-(\d{{1,2}})|(\d{{1,2}})/{_YEAR}", s):
        y, mo = (int(m[1]), int(m[2])) if m[1] else (int(m[4]), int(m[3]))
        return date(y, mo, 1), month_end(y, mo), ""
    if m := re.fullmatch(_MON, s):
        mo = MONTHS[m[1]]
        a, b = _latest_started(lambda y: (date(y, mo, 1), month_end(y, mo)), today)
        return a, b, f"'{s}' without a year read as the latest {MONTH_NAMES[mo - 1]}: {a:%B %Y}."
    if m := re.fullmatch(rf"(?:last|previous|prior|past) {_MON}", s):
        mo = MONTHS[m[1]]
        y = today.year if mo < today.month else today.year - 1
        return date(y, mo, 1), month_end(y, mo), f"'{s}' read as {MONTH_NAMES[mo - 1]} {y}."
    if m := re.fullmatch(_YEAR, s):
        y = int(m[1])
        return date(y, 1, 1), date(y, 12, 31), ""
    if m := re.fullmatch(r"(?:fy|fiscal year|financial year) ?(?:(\d{4})-(\d{2}|\d{4})|(\d{4})|(\d{2}))", s):
        end_year = int(m[2]) if m[2] else int(m[3] or m[4])
        end_year += 2000 if end_year < 100 else 0
        return date(end_year - 1, 7, 1), date(end_year, 6, 30), f"'{s}' read as Pakistan's fiscal year July-June."
    if m := (re.fullmatch(rf"(first|1st|second|2nd|latter|last) half(?: year)?(?: of)? {_YEAR}", s)
             or re.fullmatch(rf"{_YEAR} (first|second) half", s)):
        word, y = (m[1], m[2]) if not m[1].isdigit() else (m[2], m[1])
        a, b = _half(int(y), _ORD[word])
        return a, b, ""
    if m := re.fullmatch(rf"h([12]) {_YEAR}|{_YEAR} h([12])|([12])h {_YEAR}", s):
        h = int(m[1] or m[4] or m[5])
        y = int(m[2] or m[3] or m[6])
        a, b = _half(y, h)
        return a, b, ""
    if m := re.fullmatch(r"(first|1st|second|2nd|latter) half(?: year)?|h([12])", s):
        h = int(m[2]) if m[2] else _ORD[m[1]]
        a, b = _latest_started(lambda y: _half(y, h), today)
        return a, b, f"'{s}' without a year read as the latest one started: {a} to {b}."
    if m := re.fullmatch(rf"q([1-4]) {_YEAR}|{_YEAR} q([1-4])", s):
        q, y = (int(m[1]), int(m[2])) if m[1] else (int(m[4]), int(m[3]))
        a, b = _quarter(y, q)
        return a, b, ""
    if m := re.fullmatch(rf"(first|1st|second|2nd|third|3rd|fourth|4th) quarter(?: of)? {_YEAR}", s):
        a, b = _quarter(int(m[2]), _ORD[m[1]])
        return a, b, ""
    if m := re.fullmatch(r"(first|1st|second|2nd|third|3rd|fourth|4th) quarter|q([1-4])", s):
        q = int(m[2]) if m[2] else _ORD[m[1]]
        a, b = _latest_started(lambda y: _quarter(y, q), today)
        return a, b, f"'{s}' without a year read as the latest one started: {a} to {b}."
    if m := re.fullmatch(rf"(?:last|previous|prior) {_UNIT}", s):
        unit = m[1]
        if unit == "day":
            return _atomic("yesterday", today)
        a, _ = _period(unit, today)
        a, b = _period(unit, a - timedelta(days=1))
        return a, b, f"'{s}' read as the previous calendar {unit}: {a} to {b}."
    if m := re.fullmatch(rf"(?:this|current|the current|earlier this|so far this) {_UNIT}", s):
        a, _ = _period(m[1], today)
        return a, today, f"'{s}' read as {a} to today ({today})."
    if m := re.fullmatch(rf"next {_UNIT}", s):
        _, b = _period(m[1], today)
        a, b = _period(m[1], b + timedelta(days=1))
        return a, b, f"'{s}' read as the next calendar {m[1]}: {a} to {b}."
    if m := re.fullmatch(rf"{_NUM} (day|week|month|year)s? ago", s):
        n, unit = _num(m[1]), m[2]
        if unit in ("day", "week"):
            d = today - timedelta(days=n * (7 if unit == "week" else 1))
            return d, d, f"'{s}' read as {d}."
        a, b = _period(unit, add_months(today, -n * (12 if unit == "year" else 1)))
        return a, b, f"'{s}' read as the calendar {unit} {a} to {b}."
    if m := (re.fullmatch(rf"(?:last|past|previous|prior) {_NUM} (day|week|month|year)s?", s)
             or re.fullmatch(r"()past (day|week|month|year)", s)):
        n, unit = (_num(m[1]) if m[1] else 1), m[2]
        if unit in ("day", "week"):
            a = today - timedelta(days=n * (7 if unit == "week" else 1)) + timedelta(days=1)
        else:
            a = add_months(today, -n * (12 if unit == "year" else 1)) + timedelta(days=1)
        return a, today, f"'{s}' read as the rolling window {a} to {today}."
    return None


def _day(d: int, mo: int, year: Optional[str], today: date) -> Span:
    if year:
        x = date(int(year), mo, d)
        return x, x, ""
    x, _ = _latest_started(lambda y: (date(y, mo, d), date(y, mo, d)), today)
    return x, x, f"Day without a year read as {x}."


def _event(ref: str, events: dict[str, date]) -> Optional[tuple[date, str]]:
    key = _event_key(ref)
    known = {_event_key(k): v for k, v in events.items()}
    if key in known:
        return known[key], f"'{ref}' looked up as {known[key]}."
    m = (re.fullmatch(rf"(?:{_MON} )?{_YEAR} {_EVENT_WORD}", ref)
         or re.fullmatch(rf"{_EVENT_WORD} (?:in|of|from) (?:{_MON} )?{_YEAR}", ref))
    if not m:
        return None
    mon, y = m[1], int(m[2])
    d = date(y, MONTHS[mon], 1) if mon else date(y, 1, 1)
    where = "the 1st of the named month" if mon else "the start of the year's first half"
    return d, f"No date is known for '{ref}'; assumed it took effect on {d} ({where})."


def _event_key(text: str) -> str:
    s = _normalise(text)
    return re.sub(r"\b(change|revision|amendment|update|increase|hike)s\b", r"\1", s)


def _resolve(s: str, today: date, events: dict[str, date]) -> Span:
    if not s:
        raise ValueError("empty time expression")
    if (hit := _atomic(s, today)) is not None:
        return hit
    if m := re.fullmatch(r"(start|beginning|end) of (.+)", s):
        a, b, note = _resolve(_normalise(m[2]), today, events)
        d = b if m[1] == "end" else a
        return d, d, note
    if m := re.fullmatch(r"(before|prior to|after|since|from|starting) (.+)", s):
        word, ref = m[1], _normalise(m[2])
        if word == "from" and (rng := _range(s[5:], today, events)):
            return rng
        if ev := _event(ref, events):
            d, note = ev
            if word in ("before", "prior to"):
                return d - timedelta(days=1), d - timedelta(days=1), note
            return d, max(d, today), note
        a, b, note = _resolve(ref, today, events)
        if word in ("before", "prior to"):
            d = a - timedelta(days=1)
            return d, d, (note + " " if note else "") + f"'{s}' read as the day before: {d}."
        start = b + timedelta(days=1) if word == "after" else a
        return start, max(start, today), (note + " " if note else "") + f"'{s}' read as {start} to {max(start, today)}."
    if ev := _event(s, events):
        return ev[0], ev[0], ev[1]
    if m := re.fullmatch(r"between (.+)", s):
        if rng := _range(m[1], today, events, words=("and",)):
            return rng
    if rng := _range(s, today, events):
        return rng
    sub = re.sub(r"\b(?:of )?(this|last|previous|next) year\b",
                 lambda m: str(today.year + {"this": 0, "last": -1, "previous": -1, "next": 1}[m[1]]), s)
    if sub != s:
        return _resolve(_normalise(sub), today, events)
    raise ValueError(f"unrecognised time expression: {s!r}")


def _range(s: str, today: date, events: dict[str, date],
           words: tuple[str, ...] = ("-", "to", "until", "till", "through")) -> Optional[Span]:
    """[A.start, B.end] for 'A <sep> B', trying every separator position."""
    pat = "|".join(re.escape(w) if w == "-" else rf"\s{w}\s" for w in words)
    for sep in re.finditer(pat, s):
        left, right = _normalise(s[:sep.start()]), _normalise(s[sep.end():])
        if not left or not right:
            continue
        try:
            b_start, b_end, _ = _resolve(right, today, events)
            if re.fullmatch(_MON, left):
                mo = MONTHS[left]
                y = b_end.year if mo <= b_end.month else b_end.year - 1
                a_start = date(y, mo, 1)
            else:
                a_start, _, _ = _resolve(left, today, events)
        except ValueError:
            continue
        if a_start <= b_end:
            return a_start, b_end, ""
    return None


def resolve(expression: str | None, today: date, events: dict[str, date] | None = None) -> Interval:
    if expression is None or not expression.strip():
        return Interval(start=today, end=today, expression=expression, assumed_today=True,
                        note=f"No date in the question; answered as of {today.isoformat()}.")
    start, end, note = _resolve(_normalise(expression), today, events or {})
    return Interval(start=start, end=end, expression=expression, note=note)


def resolve_or_today(expression: str | None, today: date, events: dict[str, date] | None = None) -> Interval:
    try:
        return resolve(expression, today, events)
    except ValueError:
        return Interval(start=today, end=today, expression=expression, assumed_today=True,
                        note=f"Could not read the date '{expression}'; answered as of {today.isoformat()}.")
