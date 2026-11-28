"""Watch-list matching and dry-run sending (never the network)."""
import json
import urllib.request
from dataclasses import dataclass
from typing import Optional

import pytest

from flow_c import alerts, pipeline
from flow_c.contracts import ChangeRecord

PAIR = "meezan_2025h2__meezan_2026h1"


@dataclass
class W:
    email: str
    service: str
    family: Optional[str] = None


def _c(cid, impact, service="Cards > Debit card > Annual fee", op="cell_edit", score=0.9, source="structural", **kw):
    return ChangeRecord(change_id=cid, pair=PAIR, source=source, operation=op, impact=impact, service=service,
                        align_score=score, **kw)


CHANGES = [_c("v", "V", old_text="Rs. 2,500/-", new_text="Rs. 2,800/-", delta_pct=12.0, note="annual fee <up>"),
           _c("n", "N"), _c("low", "C", score=0.4), _c("add", "A", op="row_add", score=0.3),
           _c("txt", None, source="text_diff"), _c("other", "V", service="Lockers > Small locker")]


@pytest.fixture(autouse=True)
def offline(monkeypatch, tmp_path):
    monkeypatch.delenv("RESEND_API_KEY", raising=False)
    monkeypatch.setattr(alerts, "OUTBOX", tmp_path / "outbox.jsonl")

    def no_network(*a, **k):
        raise AssertionError("network used in a test")

    monkeypatch.setattr(urllib.request, "urlopen", no_network)
    return tmp_path


def test_match_keeps_only_confident_vcas_structural_changes_on_the_service():
    (w, cs), = alerts.match(CHANGES, [W("a@x.pk", "annual fee")], min_confidence=0.7)
    assert w.email == "a@x.pk" and [c.change_id for c in cs] == ["v", "add"]
    assert [c.change_id for c in alerts.match(CHANGES, [W("a@x.pk", "Annual Fee")], 0.3)[0][1]] == ["v", "low", "add"]
    assert alerts.match(CHANGES, [W("a@x.pk", "cheque book")], 0.0) == []
    assert alerts.match(CHANGES, [W("a@x.pk", "   ")], 0.0) == []


def test_match_respects_the_watch_family():
    ws = [W("a@x.pk", "annual fee", "meezan_soc"), W("b@x.pk", "annual fee", "nbp_soc"), W("c@x.pk", "annual fee")]
    assert [w.email for w, _ in alerts.match(CHANGES, ws, 0.7, family="meezan_soc")] == ["a@x.pk", "c@x.pk"]
    assert [w.email for w, _ in alerts.match(CHANGES, ws, 0.7, family=None)] == ["c@x.pk"]


def test_substring_fallback_without_rapidfuzz(monkeypatch):
    monkeypatch.setattr(alerts, "fuzz", None)
    assert alerts.service_matches("Annual  Fee", "Cards > Debit card > Annual fee")
    assert not alerts.service_matches("debit card annual fee", "Cards > Debit card > Annual fee")
    assert not alerts.service_matches("locker", "Cards > Debit card > Annual fee")


def test_render_escapes_document_text_and_shows_delta():
    subject, body = alerts.render(W("a@x.pk", "annual fee"), CHANGES[:1], PAIR)
    assert "1 change to 'annual fee'" in subject and PAIR in subject
    assert "&lt;up&gt;" in body and "<up>" not in body and "+12%" in body and "amount changed" in body


def test_send_without_key_writes_the_outbox(offline):
    r = alerts.send("a@x.pk", "subj", "<p>hi</p>")
    assert r["status"] == "dry_run"
    row = json.loads((offline / "outbox.jsonl").read_text(encoding="utf-8").splitlines()[0])
    assert row["to"] == "a@x.pk" and row["subject"] == "subj" and row["html"] == "<p>hi</p>"


def test_run_matches_a_pair_file_and_dry_runs(offline, monkeypatch):
    d = offline / "changes"
    d.mkdir()
    (d / f"{PAIR}.structural.rules.json").write_text(json.dumps([c.model_dump() for c in CHANGES]), encoding="utf-8")
    monkeypatch.setattr(pipeline, "CHANGES_DIR", d)
    out = alerts.run(PAIR, [W("a@x.pk", "annual fee", "meezan_soc"), W("b@x.pk", "locker")], 0.7, family="meezan_soc")
    assert out["n_changes"] == 6 and out["change_files"] == [f"{PAIR}.structural.rules.json"]
    assert [(a["email"], a["status"], a["changes"]) for a in out["alerts"]] == [
        ("a@x.pk", "dry_run", ["v", "add"]), ("b@x.pk", "dry_run", ["other"])]
    assert len((offline / "outbox.jsonl").read_text(encoding="utf-8").splitlines()) == 2
    assert alerts.run("x__y", [W("a@x.pk", "fee")], 0.7)["n_changes"] == 0


def test_send_with_key_posts_to_resend(monkeypatch):
    seen = {}

    class Resp:
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self):
            return b'{"id": "em_1"}'

    def fake_urlopen(req, timeout=None):
        seen["url"], seen["auth"], seen["body"] = req.full_url, req.get_header("Authorization"), json.loads(req.data)
        return Resp()

    monkeypatch.setenv("RESEND_API_KEY", "re_test")
    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    assert alerts.send("a@x.pk", "subj", "<p>hi</p>") == {"status": "sent", "id": "em_1"}
    assert seen["url"] == alerts.RESEND_URL and seen["auth"] == "Bearer re_test"
    assert seen["body"]["to"] == ["a@x.pk"] and seen["body"]["subject"] == "subj"
