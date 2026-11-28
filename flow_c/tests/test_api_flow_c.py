"""Flow C router: /ask with the pipeline stubbed, and the watch-list with dry-run email (no network)."""
import json

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from flow_c.contracts import Answer, ChangeRecord

PAIR = "meezan_2025h2__meezan_2026h1"


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{(tmp_path / 'db.sqlite').as_posix()}")
    monkeypatch.delenv("SUPABASE_JWT_SECRET", raising=False)
    monkeypatch.delenv("RESEND_API_KEY", raising=False)
    import api.db
    import api.flow_c
    from flow_c import alerts, pipeline
    api.db.reset_engine()
    monkeypatch.setattr(alerts, "OUTBOX", tmp_path / "outbox.jsonl")
    monkeypatch.setattr(pipeline, "CHANGES_DIR", tmp_path / "changes")
    app = FastAPI()
    app.include_router(api.flow_c.router)
    yield TestClient(app)
    api.db.reset_engine()


def test_ask_returns_the_answer_and_trace(client, monkeypatch):
    from flow_c import pipeline
    seen = {}

    def fake_ask(question, condition="P", today=None, family=None, trace=None, **kw):
        seen.update(question=question, condition=condition, today=today, family=family)
        trace["stages"] = {"parse": 0.1}
        return Answer(question=question, condition=condition, value_text="Rs. 2,800/-", version_used="meezan_2026h1",
                      cited_cells=["meezan_2026h1:p3:t1:r4:c2"], verified=True, latency_s=1.2, cost_usd=0.001)

    monkeypatch.setattr(pipeline, "ask", fake_ask)
    r = client.post("/ask", json={"question": "Meezan debit card fee?", "today": "2026-03-01", "family": "meezan_soc"})
    assert r.status_code == 200, r.text
    j = r.json()
    assert j["value_text"] == "Rs. 2,800/-" and j["verified"] and j["trace"]["stages"] == {"parse": 0.1}
    assert seen["condition"] == "P" and str(seen["today"]) == "2026-03-01" and seen["family"] == "meezan_soc"
    assert client.post("/ask", json={"question": "  "}).status_code == 422
    assert client.post("/ask", json={"question": "x", "condition": "Q"}).status_code == 422


def test_ask_without_flow_c_modules_is_503(client, monkeypatch):
    from flow_c import pipeline

    def broken(*a, **k):
        raise ImportError("No module named 'flow_c.index'")

    monkeypatch.setattr(pipeline, "ask", broken)
    r = client.post("/ask", json={"question": "fee?"})
    assert r.status_code == 503 and "not set up" in r.json()["detail"]


def test_watch_crud_and_run(client, tmp_path, monkeypatch):
    import api.flow_c
    monkeypatch.setattr(api.flow_c, "_pair_family", lambda pair: "meezan_soc")
    assert client.get("/watch").json() == []
    assert client.post("/watch", json={"email": "nope", "service": "fee"}).status_code == 422
    assert client.post("/watch", json={"email": "a@x.pk", "service": " "}).status_code == 422
    w = client.post("/watch", json={"email": "a@x.pk", "service": "annual fee", "family": "meezan_soc"}).json()
    client.post("/watch", json={"email": "b@x.pk", "service": "locker"})
    assert [x["email"] for x in client.get("/watch").json()] == ["a@x.pk", "b@x.pk"]

    d = tmp_path / "changes"
    d.mkdir()
    rec = ChangeRecord(change_id="c1", pair=PAIR, source="structural", operation="cell_edit", impact="V",
                       service="Cards > Debit card > Annual fee", align_score=0.95, delta_pct=12.0)
    (d / f"{PAIR}.structural.rules.json").write_text(json.dumps([rec.model_dump()]), encoding="utf-8")
    assert client.get("/watch/pairs").json() == [PAIR]
    out = client.post("/watch/run", json={"pair": PAIR}).json()
    assert out["n_changes"] == 1 and out["family"] == "meezan_soc"
    assert [(a["email"], a["status"]) for a in out["alerts"]] == [("a@x.pk", "dry_run")]
    assert client.delete(f"/watch/{w['id']}").json() == {"deleted": w["id"]}
    assert client.delete(f"/watch/{w['id']}").status_code == 404
    assert [x["email"] for x in client.get("/watch").json()] == ["b@x.pk"]
