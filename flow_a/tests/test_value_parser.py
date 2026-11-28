"""Value-parser cases. Strings are verbatim from Meezan Bank's
"Changes in Upcoming Schedule of Charges (January-June 2027)" (corpus id
meezan_2027h1_changes) unless marked otherwise."""
import pytest

from flow_a.value_parser import annualised, parse_value

CASES = [
    # raw, expected fields
    ("Rs.2,800/-  (Per annum)", dict(kind="amount", amount=2800, currency="PKR", period="per_annum")),
    ("Rs. 250/- (Per month)", dict(kind="amount", amount=250, currency="PKR", period="per_month")),
    ("USD 7.80 or eqv. (Per annum)", dict(kind="amount", amount=7.80, currency="USD", period="per_annum")),
    ("USD 0.70 or eqv. - (Per month)", dict(kind="amount", amount=0.70, currency="USD", period="per_month")),
    ("Rs 1,500/- (Flat)", dict(kind="amount", amount=1500, period="flat")),
    ("Rs 2,000/- per bill", dict(kind="amount", amount=2000, period="per_bill")),
    ("Rs. 75/- per person", dict(kind="amount", amount=75, period="per_person")),
    ("Rs.20/- per session", dict(kind="amount", amount=20, period="per_session")),
    ("0.18%, minimum Rs. 2,500/-", dict(kind="rate_with_bounds", rate_pct=0.18, minimum=2500)),
    ("0.2%, minimum Rs. 2,500/-", dict(kind="rate_with_bounds", rate_pct=0.2, minimum=2500)),
    ("Minimum charges 2,325/-", dict(kind="amount", minimum=2325)),
    ("At actual, minimum Rs. 8,750/- per 500 grams", dict(kind="at_actual", minimum=8750, unit_note="per 500 grams")),
    ("Nil", dict(kind="nil", amount=0)),
    ("Rs. 50,000", dict(kind="amount", amount=50000)),
    # constructed (not from the corpus): the "whichever is higher" pattern
    ("Rs. 300 or 1% whichever is higher", dict(kind="rate_with_bounds", rate_pct=1.0, minimum=300, rule="higher")),
    ("Free", dict(kind="free", amount=0)),
]


@pytest.mark.parametrize("raw,expected", CASES)
def test_parse(raw, expected):
    v = parse_value(raw)
    for k, want in expected.items():
        got = getattr(v, k)
        assert got == pytest.approx(want) if isinstance(want, float) else got == want, (raw, k, got)


def test_sms_alert_is_an_increase_once_annualised():
    old = annualised(parse_value("Rs.2,800/-  (Per annum)"))
    new = annualised(parse_value("Rs. 250/- (Per month)"))
    assert (old, new) == (2800, 3000)
    assert new > old  # the text drops 2,800 -> 250, the yearly cost rises 7.1 %
