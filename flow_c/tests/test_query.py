"""Question parser: regex baseline cases, parse_llm with a stubbed llm.ask (no network), prompt hygiene."""
import json
from datetime import date
from pathlib import Path

import pytest

from flow_c import llm, query
from flow_c.contracts import ParsedQuery

ROOT = Path(__file__).resolve().parents[2]
TODAY = date(2026, 11, 28)


def _load(name):
    return json.loads((ROOT / "flow_c" / "questions" / name).read_text(encoding="utf-8"))


REGEX_CASES = [
    # question, family, customer, account, time_expression, service
    ("What was Meezan Bank's locker rent on 1 September 2025?", "meezan_soc", None, None, "1 September 2025", "locker rent"),
    ("How much did Bank Alfalah charge for pay orders in March 2025?", "alfalah_soc", None, None, "March 2025", "pay orders"),
    ("What did NBP charge corporate customers for SMS alerts last quarter?", "nbp_soc", "corporate", None, "last quarter", "sms alerts"),
    ("What was BOP's cheque book charge before the 2021 change?", "bop_soc", None, None, "before the 2021 change", "cheque book"),
    ("Charges at the Bank of Punjab for account maintenance on current accounts in H2 2024",
     "bop_soc", None, "current", "H2 2024", "account maintenance"),
    ("What's the debit card fee for freelancers?", None, "freelancer", None, None, "debit card"),
    ("Locker rent at Meezan between August and October 2026?", "meezan_soc", None, None,
     "between August and October 2026", "locker rent"),
    ("Asaan account cheque book fee at Alfalah six months ago", "alfalah_soc", None, "asaan", "six months ago", "cheque book"),
]


@pytest.mark.parametrize("q,family,customer,account,texp,service", REGEX_CASES)
def test_parse_regex(q, family, customer, account, texp, service):
    p = query.parse_regex(q, TODAY)
    assert (p.family, p.customer_type, p.account_type, p.time_expression, p.service) == \
        (family, customer, account, texp, service)


def test_parse_regex_never_drops_may_as_month():
    assert query.parse_regex("May I know Meezan's locker rent?", TODAY).time_expression is None


def test_parse_llm_uses_prompt_and_returns_slots(monkeypatch):
    seen = {}

    def fake_ask(backend, system, user, schema, task, temperature=0.0, seed=None):
        seen.update(backend=backend, system=system, user=user, schema=schema, task=task)
        out = ParsedQuery(service="pay order", time_expression="last half-year", family="meezan_soc")
        log = llm.CallLog(task=task, backend=backend, model="stub", seconds=0.0, prompt_tokens=0,
                          completion_tokens=0, cost_usd=0.0, valid=True, attempts=1)
        return out, log

    monkeypatch.setattr(llm, "ask", fake_ask)
    parsed, log = query.parse_llm("What did Meezan charge for a pay order last half-year?", TODAY)
    assert parsed.time_expression == "last half-year" and parsed.family == "meezan_soc"
    assert log.valid and seen["backend"] == llm.DEFAULT_BACKEND and seen["schema"] is ParsedQuery
    assert seen["task"] == f"parse:{query.PROMPT_VERSION}"
    assert "last half-year?" in seen["user"]
    assert TODAY.isoformat() not in seen["user"] + seen["system"]


def test_parse_llm_passes_through_failure(monkeypatch):
    log = llm.CallLog(task=f"parse:{query.PROMPT_VERSION}", backend="api", model="stub", seconds=0.0, prompt_tokens=0,
                      completion_tokens=0, cost_usd=0.0, valid=False, attempts=2, error="schema: bad")
    monkeypatch.setattr(llm, "ask", lambda *a, **k: (None, log))
    parsed, out = query.parse_llm("anything", TODAY)
    assert parsed is None and out.error == "schema: bad"


def test_prompt_examples_come_only_from_dev():
    prompt = query.PROMPT.read_text(encoding="utf-8")
    examples = [line[len("Question: "):] for line in prompt.splitlines() if line.startswith("Question: ")]
    dev = {q["question"]: q["gold"] for q in _load("parser_dev.json")}
    test = {q["question"] for q in _load("parser_test.json")}
    assert examples
    for ex in examples:
        assert ex in dev and ex not in test
    for line in prompt.splitlines():
        if line.startswith("{"):
            out = json.loads(line)
            assert out in dev.values()


def test_question_sets_are_disjoint_and_well_formed():
    dev, test = _load("parser_dev.json"), _load("parser_test.json")
    assert len(test) >= 60 and len(dev) == 20
    assert not {q["question"] for q in dev} & {q["question"] for q in test}
    assert len({q["qid"] for q in dev + test}) == len(dev) + len(test)
    families = {d["family"] for d in json.loads((ROOT / "corpus" / "manifest.json").read_text(encoding="utf-8"))["documents"]}
    for q in dev + test:
        ParsedQuery(**q["gold"])
        assert q["gold"]["family"] in families | {None}
        assert date.fromisoformat(q["gold_interval"]["start"]) <= date.fromisoformat(q["gold_interval"]["end"])
    assert set(query.FAMILY_PATTERNS) <= families
