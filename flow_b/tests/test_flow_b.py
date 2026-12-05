"""Tests for the alignment score, the Hungarian step, row building and the rule-based impact labels.
Strings are the real ones from Meezan's published 2027 H1 change list and its schedules."""
import numpy as np
import pytest

from common.schema import Cell, Table
from flow_b.align import CONFIG, hungarian, row_scores, table_score
from flow_b.changes import rule_impact
from flow_b.evalcommon import wilson
from flow_b.gold.tool import cohen_kappa
from flow_b.rows import LTable, Row, build_rows, effective_header_rows, enum_level, strip_enum
from flow_b.textdiff import PAIR_MIN


def _lt(tid, heading, headers, labels, page_pos=0.1):
    rows = [Row(rid=f"{tid}:r{i}", table=tid, page=1, order=i, path=[heading, l], values={"charge": "Rs. 100"})
            for i, l in enumerate(labels)]
    return LTable(tid=tid, doc="d", parts=[tid], pages=[1], heading=heading, columns=["charge"], headers=headers,
                  label_cols=[0], rows=rows, page_pos=page_pos)


# ------------------------------------------------------------------ alignment score
def test_weights_sum_to_one():
    assert sum(CONFIG["table_w"].values()) == pytest.approx(1.0)
    assert sum(CONFIG["row_w"].values()) == pytest.approx(1.0)


def test_identical_tables_score_one():
    a = _lt("o:p1:t0", "K - ADC Services (SMS)", ["Charges"], ["SMS Alerts Subscription PKR Accounts"])
    b = _lt("n:p1:t0", "K - ADC Services (SMS)", ["Charges"], ["SMS Alerts Subscription PKR Accounts"])
    assert table_score(a, b) == pytest.approx(1.0)


def test_same_section_beats_other_section():
    old = _lt("o:p5:t0", "K - ADC Services (Cards)", ["Issuance Fee"], ["Meezan VISA Debit Card (Platinum Card)"], 0.5)
    same = _lt("n:p5:t0", "K - ADC Services (Cards)", ["Issuance Fee"], ["Meezan VISA Debit Card (Platinum Card)"], 0.52)
    other = _lt("n:p2:t0", "A - Import Letter of Credit", ["Charges"], ["Minimum charges"], 0.1)
    assert table_score(old, same) > CONFIG["table_min"] > table_score(old, other)


# ------------------------------------------------------------------ Hungarian step
def test_hungarian_ignores_order_and_drops_low_scores():
    S = np.array([[0.1, 0.9, 0.2],
                  [0.8, 0.1, 0.1],
                  [0.2, 0.3, 0.4]])
    got = {(i, j) for i, j, _ in hungarian(S, 0.5)}
    assert got == {(0, 1), (1, 0)}          # row 2's best (0.4) is below the threshold -> removed


def test_hungarian_is_one_to_one():
    S = np.array([[0.9, 0.85], [0.95, 0.6]])
    got = hungarian(S, 0.5)
    assert len({j for _, j, _ in got}) == len(got) == 2
    assert {(i, j) for i, j, _ in got} == {(0, 1), (1, 0)}   # 0.85 + 0.95 > 0.9 + 0.6


def test_rename_candidate_ierf_to_exim_scores_above_unrelated_row():
    old = [Row(rid="o:r0", table="o", page=8, order=0, path=["D - Export", "Handling of IERF/ILTFF/IFRE application"],
               values={"charge": "For IERF application - Rs. 600/-"})]
    new = [Row(rid="n:r0", table="n", page=8, order=0, path=["D - Export", "Handling of EXIM / SBP Applications"],
               values={"charge": "For Export Refinance Rs.600/-"}),
           Row(rid="n:r1", table="n", page=8, order=1, path=["D - Export", "International Courier Charges"],
               values={"charge": "At actual, minimum Rs. 8,750/- per 500 grams"})]
    S = row_scores(old, new)
    assert S[0, 0] > S[0, 1]
    assert S[0, 0] < CONFIG["grey"][1]       # not a confident rule match: a rename candidate


# ------------------------------------------------------------------ rows
def test_enumerators():
    assert strip_enum("5.a) Collection Agent Charges") == "Collection Agent Charges"
    assert strip_enum("(ii) Over 2 years") == "Over 2 years"
    assert enum_level("A. Imports") == 0 and enum_level("1. Letter of Credit") == 1 and enum_level("iv) Fee") == 4


def test_spanning_labels_copied_down_and_subitems_split():
    g = [["Biometric ATM Withdrawal Charges", "(i) Cardholder MBL Customers (ii) Non-cardholder MBL Customers",
          "(i) Rs.18/- per session (ii) Rs.25/- per session"],
         ["", "Balance enquiry", "Free"]]
    rows = build_rows(["t"], [g], [12], [0], ["", "", "charge"], [0, 1], "K - ADC Services (ATM)", "t")
    labels = [r.path[-1] for r in rows]
    assert len(rows) == 3
    assert "Non-cardholder" in labels[1] and rows[1].values["charge"].startswith("(ii) Rs.25")
    assert rows[2].path[-1].startswith("Biometric ATM Withdrawal Charges")   # copied down


def test_data_row_misread_as_header_is_demoted():
    g = [["1.a) Issuance", "1% amount of TCs sold minimum Rs. 200/-"], ["1.b) Collection", "US$ 25"]]
    assert effective_header_rows(g, 1) == 0


# ------------------------------------------------------------------ rule-based impact
def test_sms_per_annum_to_per_month_is_value_plus_scope():
    imp, sec, d, _ = rule_impact("Rs.2,800/- (Per annum)", "Rs. 250/- per month")
    assert (imp, sec) == ("V", ["S"]) and d == pytest.approx(7.14, abs=0.01)


def test_kafalah_basis_change_goes_to_llm():
    imp, _, _, why = rule_impact("*5% of initial investment",
                                 "*5% of the investment amount divided by the number of years of the selected plan")
    assert imp is None and "wording" in why


def test_plain_value_change_and_format_only():
    assert rule_impact("Rs. 45,000", "Rs. 50,000")[:3] == ("V", [], pytest.approx(11.11, abs=0.01))
    assert rule_impact("Rs.1,500/- (Flat)", "Rs 1,500 (flat)")[0] == "N"


def test_nil_to_charge_is_value():
    assert rule_impact("Nil", "Rs 2,000/- per bill")[0] == "V"


def test_whichever_higher_to_lower_is_condition():
    assert rule_impact("Rs. 300 or 1% whichever is higher", "Rs. 300 or 1% whichever is lower")[0] == "C"


def test_courier_minimum_change():
    imp, _, d, _ = rule_impact("At actual, minimum Rs. 7,000/- per 500 grams", "At actual, minimum Rs. 8,750/- per 500 grams")
    assert imp == "V" and d == pytest.approx(25.0)


# ------------------------------------------------------------------ statistics
def test_wilson_interval():
    lo, hi = wilson(30, 100)
    assert lo == pytest.approx(0.2189, abs=1e-3) and hi == pytest.approx(0.3958, abs=1e-3)
    assert wilson(0, 0) == (0.0, 0.0)


def test_kappa():
    assert cohen_kappa(["a", "b", "a", "b"], ["a", "b", "a", "b"]) == 1.0
    assert cohen_kappa(["a", "a", "b", "b"], ["a", "b", "a", "b"]) == pytest.approx(0.0)


def test_text_diff_pair_threshold_is_sane():
    assert 0.5 <= PAIR_MIN <= 0.8


def test_text_line_value_split():
    from flow_b.rows import _VALUE_START
    m = _VALUE_START.search("(vi) Amendment to Contract registration Rs.1,500/- (Flat)")
    assert m and m.group().lower() == "rs."
    assert _VALUE_START.search("(ix) Credit Information report At actual").group() == "At actual"
    assert _VALUE_START.search("Freestyle account for nilesh") is None


def test_llm_cache_hit_skips_the_model(tmp_path, monkeypatch):
    from flow_b import models
    from flow_b.align import TieBreak
    monkeypatch.setattr(models, "CACHE", tmp_path / "cache.jsonl")
    monkeypatch.setattr(models, "LOG", tmp_path / "calls.jsonl")
    monkeypatch.setattr(models, "_CACHE", None)
    monkeypatch.delenv("FLOW_B_NO_CACHE", raising=False)
    calls = []

    def fake_post(backend, messages, temperature):
        calls.append(1)
        return '{"choice": "2", "reason": "same service"}', {"prompt_tokens": 10, "completion_tokens": 5}

    monkeypatch.setattr(models, "_post", fake_post)
    first, log1 = models.ask("local", "sys", "user", TieBreak, task="tiebreak")
    second, log2 = models.ask("local", "sys", "user", TieBreak, task="tiebreak")
    assert first == second and len(calls) == 1
    assert log1.attempts == 1 and log2.attempts == 0
    assert len((tmp_path / "calls.jsonl").read_text().splitlines()) == 1     # only the real call is logged
