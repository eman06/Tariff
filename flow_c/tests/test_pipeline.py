"""Pipeline wiring with stub parser/dates/validity/index/retrieve modules and a stub LLM (no network)."""
import json
import sys
import types
from datetime import date

import pytest

import flow_c
import flow_c.llm
from flow_c import pipeline
from flow_c.answer import AnswerOut
from flow_c.contracts import CellDoc, Hit, Interval, ParsedQuery, ValidSlice, VersionInfo
from flow_c.llm import CallLog

OLD, NEW = "meezan_2025h2", "meezan_2026h1"
TID = f"{NEW}:p3:t1"
CELL = CellDoc(cell_id=f"{TID}:r4:c2", doc_id=NEW, family="meezan_soc", page=3, table_id=TID,
               row_path=["Cards", "Annual fee"], column="Charge", value_text="Rs. 2,800/-")


def _mod(name, **attrs):
    m = types.ModuleType(f"flow_c.{name}")
    m.__dict__.update(attrs)
    return m


class _Retriever:
    def __init__(self, cells):
        self.cells = cells
        self.calls = []

    def search(self, text, k=5, allowed_docs=None, mode="hybrid"):
        self.calls.append((text, k, allowed_docs))
        return [Hit(cell=c, score=1.0, rank=i + 1) for i, c in enumerate(self.cells) if c.doc_id in allowed_docs][:k]


@pytest.fixture()
def stubs(monkeypatch, tmp_path):
    seen = {}
    fakes = {
        "query": _mod("query", parse_llm=lambda q, today, backend="api": (None, None),
                      parse_regex=lambda q, today: ParsedQuery(service="card annual fee", family="meezan_soc")),
        "dates": _mod("dates", resolve_or_today=lambda expr, today: Interval(start=today, end=today, assumed_today=True)),
        "validity": _mod("validity",
                         load_versions=lambda manifest=None: [VersionInfo(doc_id=NEW, family="meezan_soc", bank="Meezan", kind="base",
                                                                          status="in_force", effective_from=date(2026, 1, 1),
                                                                          date_source="inferred")],
                         valid_slices=lambda vs, fam, iv: [ValidSlice(start=iv.start, end=iv.end, doc_ids=[NEW])] if fam == "meezan_soc" else []),
        "index": _mod("index", build_cells=lambda source="gold", parser="pymupdf": [CELL]),
        "retrieve": _mod("retrieve", Retriever=_Retriever),
    }
    for name, m in fakes.items():
        monkeypatch.setitem(sys.modules, f"flow_c.{name}", m)
        monkeypatch.setattr(flow_c, name, m, raising=False)
    monkeypatch.setattr(pipeline, "_INDEX", {})
    monkeypatch.setattr(pipeline, "CHANGES_DIR", tmp_path)
    monkeypatch.setattr(flow_c.llm, "available", lambda backend: True)

    def fake_ask(backend, system, user, schema, task, temperature=0.0, seed=None):
        seen["user"] = user
        out = AnswerOut(value_text="Rs. 2,800/-", version_used=NEW, cited_cells=[CELL.cell_id], text="Rs. 2,800")
        return out, CallLog(task, backend, "stub", 0.1, 10, 5, 0.002, True, 1, seed)

    monkeypatch.setattr(flow_c.llm, "ask", fake_ask)
    return seen, tmp_path


def test_ask_runs_every_stage_and_verifies(stubs):
    seen, _ = stubs
    trace = {}
    a = pipeline.ask("Meezan card annual fee?", "P", today=date(2026, 3, 1), trace=trace)
    assert a.verified and not a.abstained and a.effective_date == date(2026, 1, 1)
    assert a.cost_usd == 0.002 and a.latency_s is not None
    assert trace["parser"] == "regex" and trace["date_source"] == "inferred"
    assert trace["change_note"] and "no change records" in seen["user"]
    assert set(trace["stages"]) == {"parse", "dates", "validity", "retrieve", "changes", "answer", "verify"}
    assert pipeline._INDEX["canonical"][1].calls == [("card annual fee", 5, [NEW])]


def test_ask_loads_change_records_for_the_pair(stubs):
    seen, d = stubs
    rec = {"change_id": "c1", "pair": f"{OLD}__{NEW}", "source": "structural", "operation": "cell_edit", "impact": "V",
           "new_rid": f"{TID}:r4", "delta_pct": 12.0, "note": "annual fee up"}
    (d / f"{OLD}__{NEW}.structural.rules.json").write_text(json.dumps([rec]), encoding="utf-8")
    (d / f"{OLD}__{NEW}.text_diff.json").write_text("[]", encoding="utf-8")
    (d / f"nbp_a__nbp_b.structural.rules.json").write_text(json.dumps([rec]), encoding="utf-8")
    trace = {}
    pipeline.ask("Meezan card annual fee?", "P", today=date(2026, 3, 1), trace=trace)
    assert trace["change_files"] and trace["change_files"][0].endswith(f"{OLD}__{NEW}.structural.rules.json")
    assert "annual fee up" in seen["user"] and "change_note" not in trace
    recs, files = pipeline.load_changes({NEW}, "text_diff")
    assert recs == [] and len(files) == 1
    assert pipeline.load_changes({"other"}, "structural") == (None, [])


def test_ask_without_a_family_abstains(stubs, monkeypatch):
    monkeypatch.setattr(flow_c.query, "parse_regex", lambda q, today: ParsedQuery(service="fee"))
    a = pipeline.ask("What is the fee?", "B1", today=date(2026, 3, 1))
    assert a.abstained and "Which bank" in a.abstain_reason


def test_ask_without_a_model_abstains_but_still_retrieves(stubs, monkeypatch):
    monkeypatch.setattr(flow_c.llm, "available", lambda backend: False)
    trace = {}
    a = pipeline.ask("Meezan card annual fee?", "P", today=date(2026, 3, 1), trace=trace)
    assert a.abstained and "GEMINI_API_KEY" in a.abstain_reason and trace["hits"][0]["cell_id"] == CELL.cell_id


def test_flow_b_pair_names_map_to_the_new_doc():
    # Flow B names pairs '<old doc>__<new period>' (flow_b/pairs.json); doc ids are '<bank>_<period>'
    assert pipeline.new_doc_of("alfalah_2026h1__2026h2") == "alfalah_2026h2"
    assert pipeline.new_doc_of("meezan_2026h2__2027h1") == "meezan_2027h1"
    assert pipeline.new_doc_of("meezan_2025h2__meezan_2026h1") == "meezan_2026h1"
    assert pipeline.new_doc_of("no_pair_here") is None


def test_ask_finds_change_files_named_the_flow_b_way(stubs):
    seen, d = stubs
    pair = "meezan_2025h2__2026h1"                     # exactly how data/flow_b/changes/ names the committed files
    rec = {"change_id": "c1", "pair": pair, "source": "structural", "operation": "cell_edit", "impact": "V",
           "new_rid": f"{TID}:r4", "delta_pct": 12.0, "note": "annual fee up"}
    (d / f"{pair}.structural.rules.json").write_text(json.dumps([rec]), encoding="utf-8")
    (d / f"{pair}.text_diff.json").write_text(json.dumps([{**rec, "source": "text_diff", "impact": None}]), encoding="utf-8")
    trace = {}
    pipeline.ask("Meezan card annual fee?", "P", today=date(2026, 3, 1), trace=trace)
    assert trace["change_files"] == [f"{pair}.structural.rules.json"] and "change_note" not in trace
    assert "annual fee up" in seen["user"]
    recs, files = pipeline.load_changes({NEW}, "text_diff")
    assert len(recs) == 1 and files == [f"{pair}.text_diff.json"]
