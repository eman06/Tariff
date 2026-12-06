"""experiment.py change-record lookup and error attribution for pairs Flow B did or did not process."""
from datetime import date
from types import SimpleNamespace

from flow_c import experiment as ex
from flow_c.contracts import Interval, QAQuestion


def _q(pair: str, changed: bool = True) -> QAQuestion:
    return QAQuestion(qid=f"test:{pair}:001", split="test", qtype="text_visible", template="fee_on_date",
                      question="q", family="alfalah_soc", today=date(2026, 11, 28),
                      gold_interval=Interval(start=date(2026, 7, 1), end=date(2026, 7, 1)),
                      gold_value_text="Rs. 100", gold_cells=["x_2026h2:p1:t1:r1:c1"], gold_changed=changed)


CELLS = {"x_2026h2:p1:t1:r1:c1": SimpleNamespace(value_text="Rs. 100")}


def test_change_records_none_when_flow_b_has_no_file(tmp_path, monkeypatch):
    monkeypatch.setattr(ex, "CHANGES", tmp_path)
    (tmp_path / "a_1__2.structural.rules.json").write_text("[]", encoding="utf-8")
    assert ex._change_records("a_1__2", "structural") == []          # file exists, no records: judged, none touch
    assert ex._change_records("a_1__2", "text_diff") is None          # no text_diff file for this pair
    assert ex._change_records("b_1__2", "structural") is None


def test_no_e2_blame_for_a_pair_flow_b_never_processed():
    q = _q("meezan_2026h1__2026h2")
    d = ex.diagnose(q, "P", CELLS, None, ["other"])
    assert d["gold_rows_have_change"] is None and d["flow_b_pair_covered"] is False
    assert ex.attribute(q, "P", True, {**d, "gold_value_extracted_ok": True}) == "E4"
    d2 = ex.diagnose(q, "P", CELLS, [], ["other"])
    assert d2["gold_rows_have_change"] is False
    assert ex.attribute(q, "P", True, {**d2, "gold_value_extracted_ok": True}) == "E2"
