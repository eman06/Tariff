"""Checks on the draft question files and on how experiment.py scores answers against them."""
import json
import re
from datetime import date
from pathlib import Path

import pytest

from flow_a.value_parser import parse_value
from flow_c.contracts import Answer, QAQuestion
from flow_c.experiment import attribute, effective_dates, score, values_match

ROOT = Path(__file__).resolve().parents[2]
QDIR = ROOT / "flow_c" / "questions"
CELL_ID = re.compile(r"^[a-z0-9_]+:p\d+:t\d+:r\d+:c\d+$")
TEMPLATES = {"fee_on_date", "fee_no_date", "what_changed", "went_up", "condition_applies"}
VALUE_TEMPLATES = {"fee_on_date", "fee_no_date"}
DEV_PAIRS = {"alfalah_2025h1__2025h2"}


def _load(name: str) -> list[QAQuestion]:
    return [QAQuestion.model_validate(q) for q in json.loads((QDIR / name).read_text(encoding="utf-8"))]


@pytest.fixture(scope="module")
def test_qs():
    return _load("qa_test.json")


@pytest.fixture(scope="module")
def dev_qs():
    return _load("qa_dev.json")


@pytest.fixture(scope="module")
def periods():
    docs = json.loads((ROOT / "corpus" / "manifest.json").read_text(encoding="utf-8"))["documents"]
    return {d["id"]: tuple(date.fromisoformat(x) for x in d["period"].split("/")) for d in docs if d.get("period")}


def test_files_parse_and_ids_are_unique(test_qs, dev_qs):
    ids = [q.qid for q in test_qs + dev_qs]
    assert len(ids) == len(set(ids))
    assert all(q.split == "test" for q in test_qs) and all(q.split == "dev" for q in dev_qs)
    assert len(dev_qs) == 30
    assert all(q.qid.startswith(f"{q.split}:") and q.qid.count(":") == 2 for q in test_qs + dev_qs)


GENERATED = {"auto-generated from extracted tables, unchecked",      # build.py
             "auto-generated from Flow B gold changes, unchecked"}   # add_structure.py


def test_drafts_and_checked_items_are_marked(test_qs, dev_qs):
    for q in test_qs + dev_qs:
        if q.draft:
            assert q.annotator in GENERATED and q.rewritten_by_hand is False, q.qid
        else:                                   # set only by a person after checking the PDF
            assert q.annotator.endswith("checked against PDF"), q.qid


def test_dev_and_test_are_separate(test_qs, dev_qs):
    assert {q.qid.split(":")[1] for q in dev_qs} <= DEV_PAIRS
    assert not {q.qid.split(":")[1] for q in test_qs} & DEV_PAIRS
    dev_cells = {c for q in dev_qs for c in q.gold_cells}
    assert not dev_cells & {c for q in test_qs for c in q.gold_cells}


def test_test_split_has_at_most_50_per_type(test_qs):
    counts = {t: sum(q.qtype == t for q in test_qs) for t in ("structure_only", "text_visible", "control")}
    assert all(n <= 50 for n in counts.values())
    dropped = QDIR / "qa_test_dropped.json"
    n_drop_ctrl = sum(q["qtype"] == "control" for q in json.loads(dropped.read_text(encoding="utf-8"))) if dropped.exists() else 0
    assert counts["control"] + n_drop_ctrl == 50          # build.py made 50; checking may drop some (qa_test_dropped.json)


def test_gold_fields_are_consistent(test_qs, dev_qs, periods):
    for q in test_qs + dev_qs:
        assert q.template in TEMPLATES
        assert q.gold_cells and all(CELL_ID.match(c) for c in q.gold_cells), q.qid
        assert q.gold_version in periods, q.qid
        assert q.gold_changed is (q.qtype != "control"), q.qid
        assert q.gold_interval.start <= q.gold_interval.end
        assert q.gold_value_text and parse_value(q.gold_value_text).kind != "text", q.qid
        assert q.family == q.gold_version.split("_")[0] + "_soc"


def test_value_questions_cite_the_version_in_force(test_qs, dev_qs, periods):
    for q in test_qs + dev_qs:
        if q.template not in VALUE_TEMPLATES:
            continue
        start, end = periods[q.gold_version]
        assert start <= q.gold_interval.start <= q.gold_interval.end <= end, q.qid
        assert all(c.split(":")[0] == q.gold_version for c in q.gold_cells), q.qid
        if q.template == "fee_no_date":
            assert q.gold_interval.assumed_today and q.gold_interval.start == q.today, q.qid


def test_summary_matches_files(test_qs, dev_qs):
    """summary.json records what build.py generated; add_structure.py's appended items are in its own report."""
    raw = json.loads((QDIR / "qa_test.json").read_text(encoding="utf-8"))
    added = {q["qid"] for q in raw if q.get("added_by") == "add_structure.py"}
    rep = QDIR / "add_structure_report.json"
    assert len(added) == (json.loads(rep.read_text(encoding="utf-8"))["questions_added"] if rep.exists() else 0)
    test_qs = [q for q in test_qs if q.qid not in added]
    dp = QDIR / "qa_test_dropped.json"
    dropped = [QAQuestion.model_validate(q) for q in json.loads(dp.read_text(encoding="utf-8"))] if dp.exists() else []
    assert not {q.qid for q in dropped} & {q.qid for q in test_qs}
    assert all(json.loads(dp.read_text(encoding="utf-8"))[i]["dropped_reason"] for i in range(len(dropped)))
    built = test_qs + [q for q in dropped if q.qid not in added]
    s = json.loads((QDIR / "summary.json").read_text(encoding="utf-8"))["questions"]
    for split, qs in (("test", built), ("dev", dev_qs)):
        assert s[split]["total"] == len(qs)
        # qtype counts are build.py's; a checked item's qtype may since have been corrected by the checkers
        if split == "dev" or not any(not q.draft for q in test_qs):
            for t in ("structure_only", "text_visible", "control"):
                assert s[split]["by_qtype"].get(t, 0) == sum(q.qtype == t for q in qs)
        assert set(s[split]["natural_phrasing"]) <= {q.qid for q in qs}


# ------------------------------------------------------------------ scoring (experiment.py)
def _q(**kw) -> QAQuestion:
    base = dict(qid="test:alfalah_2025h2__2026h1:001", split="test", qtype="text_visible", template="fee_on_date",
                question="?", family="alfalah_soc", today=date(2026, 11, 28),
                gold_interval={"start": "2026-02-15", "end": "2026-02-15"}, gold_value_text="Rs. 4.67/- per enquiry",
                gold_version="alfalah_2026h1", gold_cells=["alfalah_2026h1:p40:t0:r18:c1"], gold_changed=True)
    return QAQuestion.model_validate({**base, **kw})


def test_values_match_uses_parsed_values():
    assert values_match("PKR 4.67", "Rs. 4.67/- per enquiry")
    assert values_match("Free", "NIL")
    assert values_match("0.2%, minimum Rs. 2,500/-", "0.2% min. PKR 2,500")
    assert not values_match("Rs. 3.13/-", "Rs. 4.67/- per enquiry")
    assert not values_match("Rs. 250 per month", "Rs. 250 per annum")
    assert not values_match(None, "Rs. 100")


def test_score_value_and_change_questions():
    eff = effective_dates()
    q = _q()
    a = Answer(question="?", condition="P", value_text="PKR 4.67", version_used="alfalah_2026h1",
               effective_date=date(2026, 1, 1), cited_cells=["alfalah_2026h1:p40:t0:r18:c1"], verified=True)
    s = score(q, a, eff)
    assert s["answer_correct"] and s["correct_version"] and s["date_correct"] and s["citation_correct"]
    assert not s["unsupported"] and not s["abstain"] and s["false_change"] is None
    control = _q(qtype="control", template="what_changed", gold_changed=False)
    claims = a.model_copy(update={"claims_change": True})
    sc = score(control, claims, eff)
    assert not sc["answer_correct"] and sc["false_change"] is True
    abstained = Answer(question="?", condition="B1", abstained=True)
    sa = score(control, abstained, eff)
    assert sa["abstain"] and not sa["answer_correct"] and sa["false_change"] is False


def test_attribution_rule():
    q = _q()
    diag = {"gold_cells_in_index": True, "gold_value_extracted_ok": True, "gold_rows_have_change": True,
            "change_impact_ok": True, "gold_cell_retrieved": True}
    assert attribute(q, "P", True, {**diag, "gold_cells_in_index": False}) == "E1"
    assert attribute(q, "P", True, {**diag, "gold_rows_have_change": False}) == "E2"
    assert attribute(q, "B1", True, {**diag, "gold_rows_have_change": False}) == "E5"
    assert attribute(q, "P", True, {**diag, "change_impact_ok": False}) == "E3"
    assert attribute(q, "P", False, {**diag, "gold_cell_retrieved": False}) == "E4"
    assert attribute(q, "P", False, diag) == "E5"
    assert attribute(q, "P", False, {**diag, "gold_cell_retrieved": None}) is None
