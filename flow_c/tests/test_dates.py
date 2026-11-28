"""Date resolver cases. Each expected interval follows a convention written in flow_c/dates.py."""
from datetime import date

import pytest

from flow_c.dates import add_months, resolve, resolve_or_today

NOV = date(2026, 11, 28)     # a Saturday
SEP = date(2025, 9, 10)
MAR = date(2025, 3, 10)

CASES = [
    # expression, today, start, end
    ("today", NOV, "2026-11-28", "2026-11-28"),
    ("currently", NOV, "2026-11-28", "2026-11-28"),
    ("right now", NOV, "2026-11-28", "2026-11-28"),
    ("as of today", NOV, "2026-11-28", "2026-11-28"),
    ("yesterday", NOV, "2026-11-27", "2026-11-27"),
    # explicit days
    ("1 March 2025", NOV, "2025-03-01", "2025-03-01"),
    ("on 1 March 2025", NOV, "2025-03-01", "2025-03-01"),
    ("2025-03-01", NOV, "2025-03-01", "2025-03-01"),
    ("01.03.2025", NOV, "2025-03-01", "2025-03-01"),
    ("01/03/2025", NOV, "2025-03-01", "2025-03-01"),
    ("15-08-24", NOV, "2024-08-15", "2024-08-15"),
    ("1st Mar 2025", NOV, "2025-03-01", "2025-03-01"),
    ("March 1, 2025", NOV, "2025-03-01", "2025-03-01"),
    ("17th of March 2025", NOV, "2025-03-17", "2025-03-17"),
    ("1 December", NOV, "2025-12-01", "2025-12-01"),
    ("1 November", NOV, "2026-11-01", "2026-11-01"),
    # months
    ("in March 2025", NOV, "2025-03-01", "2025-03-31"),
    ("Feb 2024", NOV, "2024-02-01", "2024-02-29"),
    ("2025-03", NOV, "2025-03-01", "2025-03-31"),
    ("03/2025", NOV, "2025-03-01", "2025-03-31"),
    ("March", NOV, "2026-03-01", "2026-03-31"),
    ("December", NOV, "2025-12-01", "2025-12-31"),
    ("November", NOV, "2026-11-01", "2026-11-30"),
    ("last November", NOV, "2025-11-01", "2025-11-30"),
    ("last March", NOV, "2026-03-01", "2026-03-31"),
    ("March last year", NOV, "2025-03-01", "2025-03-31"),
    # years and fiscal years
    ("in 2025", NOV, "2025-01-01", "2025-12-31"),
    ("during 2021", NOV, "2021-01-01", "2021-12-31"),
    ("FY2025", NOV, "2024-07-01", "2025-06-30"),
    ("FY 2024-25", NOV, "2024-07-01", "2025-06-30"),
    ("fy26", NOV, "2025-07-01", "2026-06-30"),
    # half-years
    ("first half of 2025", NOV, "2025-01-01", "2025-06-30"),
    ("the second half of 2026", NOV, "2026-07-01", "2026-12-31"),
    ("H1 2025", NOV, "2025-01-01", "2025-06-30"),
    ("2024 H2", NOV, "2024-07-01", "2024-12-31"),
    ("1H 2021", NOV, "2021-01-01", "2021-06-30"),
    ("Jan–Jun 2025", NOV, "2025-01-01", "2025-06-30"),
    ("January - June 2025", NOV, "2025-01-01", "2025-06-30"),
    ("July-December 2026", NOV, "2026-07-01", "2026-12-31"),
    ("July to December 2024", NOV, "2024-07-01", "2024-12-31"),
    ("last half of 2025", NOV, "2025-07-01", "2025-12-31"),
    ("first half of this year", NOV, "2026-01-01", "2026-06-30"),
    ("second half of last year", NOV, "2025-07-01", "2025-12-31"),
    ("first half", NOV, "2026-01-01", "2026-06-30"),
    ("second half", MAR, "2024-07-01", "2024-12-31"),
    # quarters
    ("Q1 2025", NOV, "2025-01-01", "2025-03-31"),
    ("2025 Q3", NOV, "2025-07-01", "2025-09-30"),
    ("third quarter of 2024", NOV, "2024-07-01", "2024-09-30"),
    ("Q4", MAR, "2024-10-01", "2024-12-31"),
    # ranges
    ("between March and June 2025", NOV, "2025-03-01", "2025-06-30"),
    ("from Jan 2025 to Mar 2025", NOV, "2025-01-01", "2025-03-31"),
    ("Nov - Feb 2025", NOV, "2024-11-01", "2025-02-28"),
    ("1 Feb 2025 to 16 March 2025", NOV, "2025-02-01", "2025-03-16"),
    # previous / current / next calendar periods
    ("last half-year", SEP, "2025-01-01", "2025-06-30"),
    ("last half-year", MAR, "2024-07-01", "2024-12-31"),
    ("last half year", NOV, "2026-01-01", "2026-06-30"),
    ("previous half", NOV, "2026-01-01", "2026-06-30"),
    ("this half-year", SEP, "2025-07-01", "2025-09-10"),
    ("the current half year", NOV, "2026-07-01", "2026-11-28"),
    ("next half-year", NOV, "2027-01-01", "2027-06-30"),
    ("last month", NOV, "2026-10-01", "2026-10-31"),
    ("last month", date(2026, 1, 5), "2025-12-01", "2025-12-31"),
    ("this month", NOV, "2026-11-01", "2026-11-28"),
    ("next month", NOV, "2026-12-01", "2026-12-31"),
    ("last year", NOV, "2025-01-01", "2025-12-31"),
    ("this year", NOV, "2026-01-01", "2026-11-28"),
    ("earlier this year", NOV, "2026-01-01", "2026-11-28"),
    ("this year so far", NOV, "2026-01-01", "2026-11-28"),
    ("next year", NOV, "2027-01-01", "2027-12-31"),
    ("last quarter", NOV, "2026-07-01", "2026-09-30"),
    ("this quarter", NOV, "2026-10-01", "2026-11-28"),
    ("last week", NOV, "2026-11-16", "2026-11-22"),
    # "ago" and rolling windows
    ("2 months ago", NOV, "2026-09-01", "2026-09-30"),
    ("six months ago", NOV, "2026-05-01", "2026-05-31"),
    ("a year ago", NOV, "2025-01-01", "2025-12-31"),
    ("10 days ago", NOV, "2026-11-18", "2026-11-18"),
    ("two weeks ago", NOV, "2026-11-14", "2026-11-14"),
    ("last 6 months", NOV, "2026-05-29", "2026-11-28"),
    ("in the last six months", NOV, "2026-05-29", "2026-11-28"),
    ("past 3 months", date(2025, 5, 31), "2025-03-01", "2025-05-31"),
    ("over the past year", NOV, "2025-11-29", "2026-11-28"),
    ("last 30 days", NOV, "2026-10-30", "2026-11-28"),
    ("last two years", NOV, "2024-11-29", "2026-11-28"),
    # start / end of
    ("end of 2025", NOV, "2025-12-31", "2025-12-31"),
    ("end of June 2025", NOV, "2025-06-30", "2025-06-30"),
    ("beginning of this year", NOV, "2026-01-01", "2026-01-01"),
    ("start of last month", NOV, "2026-10-01", "2026-10-01"),
    # before / after / since
    ("before 1 March 2025", NOV, "2025-02-28", "2025-02-28"),
    ("before July 2025", NOV, "2025-06-30", "2025-06-30"),
    ("prior to 17 March 2025", NOV, "2025-03-16", "2025-03-16"),
    ("after 1 March 2025", NOV, "2025-03-02", "2026-11-28"),
    ("after June 2025", NOV, "2025-07-01", "2026-11-28"),
    ("after 2027", NOV, "2028-01-01", "2028-01-01"),
    ("since January 2025", NOV, "2025-01-01", "2026-11-28"),
    ("since last month", NOV, "2026-10-01", "2026-11-28"),
    ("from 1 July 2025", NOV, "2025-07-01", "2026-11-28"),
    ("since 2027", NOV, "2027-01-01", "2027-01-01"),
    # events without a known date: start of the named year's first half / the named month
    ("before the 2025 change", NOV, "2024-12-31", "2024-12-31"),
    ("after the 2025 change", NOV, "2025-01-01", "2026-11-28"),
    ("before the March 2025 changes", NOV, "2025-02-28", "2025-02-28"),
    ("since the July 2025 revision", NOV, "2025-07-01", "2026-11-28"),
    ("before the change in 2027", NOV, "2026-12-31", "2026-12-31"),
    ("the 2027 change", NOV, "2027-01-01", "2027-01-01"),
]


@pytest.mark.parametrize("expr,today,start,end", CASES)
def test_resolve(expr, today, start, end):
    iv = resolve(expr, today)
    assert (iv.start.isoformat(), iv.end.isoformat()) == (start, end), iv.note
    assert iv.expression == expr
    assert not iv.assumed_today


@pytest.mark.parametrize("expr", [None, "", "   "])
def test_no_expression_is_today_with_note(expr):
    iv = resolve(expr, NOV)
    assert iv.start == iv.end == NOV
    assert iv.assumed_today
    assert "2026-11-28" in iv.note


def test_relative_expressions_carry_a_note():
    assert "previous calendar half" in resolve("last half-year", SEP).note
    assert "rolling" in resolve("last 6 months", NOV).note
    assert resolve("1 March 2025", NOV).note == ""


def test_event_default_is_stated_in_note():
    note = resolve("before the 2025 change", NOV).note
    assert "2025-01-01" in note and "assumed" in note


def test_events_lookup_overrides_default():
    events = {"2025 change": date(2025, 2, 1), "the March 2025 addendum": date(2025, 3, 17)}
    assert resolve("before the 2025 change", NOV, events).end == date(2025, 1, 31)
    assert resolve("before the 2025 changes", NOV, events).end == date(2025, 1, 31)
    iv = resolve("after the March 2025 addendum", NOV, events)
    assert (iv.start, iv.end) == (date(2025, 3, 17), NOV)
    assert "looked up" in iv.note


@pytest.mark.parametrize("expr", ["recently", "a while back", "soon-ish", "the old schedule", "31 February 2025",
                                  "last few months", "Q5 2025"])
def test_unknown_raises(expr):
    with pytest.raises(ValueError):
        resolve(expr, NOV)


def test_resolve_or_today_falls_back_with_note():
    iv = resolve_or_today("recently", NOV)
    assert iv.start == iv.end == NOV and iv.assumed_today
    assert "recently" in iv.note
    assert resolve_or_today("H1 2025", NOV).start == date(2025, 1, 1)


def test_add_months_clamps_day():
    assert add_months(date(2025, 5, 31), -3) == date(2025, 2, 28)
    assert add_months(date(2024, 3, 31), -1) == date(2024, 2, 29)
    assert add_months(date(2025, 1, 15), -13) == date(2023, 12, 15)
