"""Turn raw experiment runs into the Flow C dashboard files.

    python -m flow_c.report_c

Reads data/flow_c/runs/<mode>__<condition>__s<seed>.json (experiment.py) and data/flow_c/llm_calls.jsonl (llm.py),
re-scores every stored answer against the current qa_test.json (so corrected labels apply without re-running the
model) and writes dashboard/data/e5.json, experiment.json, perf_c.json and errors_c.json. With no runs it writes
nothing. Every number comes from these files.

Aggregation. Per question, accuracy is averaged over the seeds; condition means and their 95% CIs are bootstrapped
over questions (10,000 resamples). McNemar uses one boolean per question: correct in the majority of seeds. The
paired bootstrap uses the per-question mean over seeds. All tests of one run are Holm-corrected together.
"""
from __future__ import annotations

import json
import math
import statistics
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from flow_c.contracts import Answer, QAQuestion
from flow_c.experiment import (CONDITIONS, MODES, QUESTIONS, RUNS, SEEDS, attribute, effective_dates, load_questions,
                               score)
from flow_c.llm import LOG
from flow_c.stats import holm, mcnemar_exact, mean_ci, paired_bootstrap

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dashboard" / "data"
OWNER = "Umaima"
QTYPES = ("structure_only", "text_visible", "control")
COMPARISONS = (("B1", "P"), ("B2", "P"), ("B1", "B2"))
FIXES = {
    "E1": "Re-extract the page with Docling or the vision fallback (T3) and add the page to the gold sample.",
    "E2": "Send the row pair to Flow B's grey-zone LLM check, or add the pattern to the alignment cascade.",
    "E3": "Add the case to Flow B's dev few-shot examples for impact typing.",
    "E4": "Index the column header and the parent label with the cell, and widen k for change questions.",
    "E5": "Tighten the answer prompt (quote the cited cell verbatim, state the change only when a V/C/A/S record says so).",
}


def load_runs(runs: Path = RUNS) -> list[dict]:
    return [json.loads(f.read_text(encoding="utf-8")) for f in sorted(runs.glob("*__*__s*.json"))]


def rescore(runs: list[dict], questions: dict[str, QAQuestion]) -> dict[tuple[str, str, int], dict[str, dict]]:
    """(mode, condition, seed) -> qid -> item with a fresh 'score'."""
    eff = effective_dates()
    out = {}
    for r in runs:
        items = {}
        for it in r["items"]:
            q = questions.get(it["qid"])
            if q is None:
                continue
            a = Answer.model_validate(it["answer"])
            items[it["qid"]] = {**it, "score": score(q, a, eff), "answer_obj": a}
        out[(r["mode"], r["condition"], r["seed"])] = items
    return out


def _mean(xs) -> float:
    xs = list(xs)
    return sum(xs) / len(xs)


def _per_question(scored, mode, cond, seeds, qids, metric) -> list[float]:
    """Mean over seeds of a boolean metric, one value per question (questions missing in a seed are skipped)."""
    vals = []
    for qid in qids:
        xs = [scored[(mode, cond, s)][qid]["score"][metric] for s in seeds if qid in scored.get((mode, cond, s), {})]
        xs = [x for x in xs if x is not None]
        if xs:
            vals.append(_mean(xs))
    return vals


def e5(scored, questions, seeds, updated, status, draft) -> dict:
    rows = []
    for cond in CONDITIONS:
        if not any(("pipeline", cond, s) in scored for s in seeds):
            continue
        for qt in QTYPES + ("all",):
            qids = [q for q, x in questions.items() if qt == "all" or x.qtype == qt]
            if not _per_question(scored, "pipeline", cond, seeds, qids, "answer_correct"):
                continue                          # no answered question of this type: no row, never a 0
            m = lambda k: round(_mean(_per_question(scored, "pipeline", cond, seeds, qids, k)), 4)
            row = {"condition": cond, "qtype": qt, "answer_acc": m("answer_correct"), "correct_version": m("correct_version"),
                   "date_correct": m("date_correct"), "citation_correct": m("citation_correct"),
                   "unsupported_rate": m("unsupported"), "abstain_rate": m("abstain")}
            if qt in ("control", "all"):
                fc = _per_question(scored, "pipeline", cond, seeds, qids, "false_change")
                if fc:
                    row["false_change_rate"] = round(_mean(fc), 4)
            rows.append(row)
    return {"component": "E5 · Answers per condition and question type", "owner": OWNER, "flow": "C",
            "updated": updated, "status": status, "n_questions": len(questions), "rows": rows,
            "draft_labels": draft, "mode": "pipeline", "seeds": list(seeds)}


def experiment(scored, questions, runs, seeds, updated, status, draft) -> tuple[dict, list[dict]]:
    conditions = []
    for mode in MODES:
        for cond in CONDITIONS:
            if not any((mode, cond, s) in scored for s in seeds):
                continue
            for qt in QTYPES + ("all",):
                qids = [q for q, x in questions.items() if qt == "all" or x.qtype == qt]
                v = _per_question(scored, mode, cond, seeds, qids, "answer_correct")
                if v:
                    m, ci = mean_ci(v)
                    conditions.append({"condition": cond, "mode": mode, "qtype": qt, "mean_acc": round(m, 4),
                                       "ci95": [round(ci[0], 4), round(ci[1], 4)]})
    tests = []
    for qt in QTYPES + ("all",):
        qids = [q for q, x in questions.items() if qt == "all" or x.qtype == qt]
        for a, b in COMPARISONS:
            common = [q for q in qids if all(q in scored.get(("pipeline", c, s), {}) for c in (a, b) for s in seeds)]
            if not common:
                continue
            pa = _per_question(scored, "pipeline", a, seeds, common, "answer_correct")
            pb = _per_question(scored, "pipeline", b, seeds, common, "answer_correct")
            mc = mcnemar_exact([x > 0.5 for x in pa], [x > 0.5 for x in pb])
            bs = paired_bootstrap(pa, pb)
            tests.append({"comparison": f"{b} vs {a}", "qtype": qt, "test": "mcnemar", "statistic": mc["statistic"],
                          "p_value": mc["p_value"], "delta": round(bs["delta"], 4)})
            tests.append({"comparison": f"{b} vs {a}", "qtype": qt, "test": "bootstrap", "statistic": round(bs["delta"], 4),
                          "p_value": bs["p_value"], "delta": round(bs["delta"], 4)})
    # RQ3: false "this changed" claims on controls, P (N changes filtered) vs B2 (text diff)
    ctrl = [q for q, x in questions.items() if x.qtype == "control"
            and all(q in scored.get(("pipeline", c, s), {}) for c in ("B2", "P") for s in seeds)]
    if ctrl:
        fb2 = _per_question(scored, "pipeline", "B2", seeds, ctrl, "false_change")
        fp = _per_question(scored, "pipeline", "P", seeds, ctrl, "false_change")
        if len(fb2) == len(fp) == len(ctrl):
            mc = mcnemar_exact([x > 0.5 for x in fb2], [x > 0.5 for x in fp])
            tests.append({"comparison": "RQ3 false-change P vs B2", "qtype": "control", "test": "mcnemar",
                          "statistic": mc["statistic"], "p_value": mc["p_value"], "delta": round(_mean(fp) - _mean(fb2), 4)})
    for t, p in zip(tests, holm([t["p_value"] for t in tests])):
        t["p_value"] = round(t["p_value"], 6)
        t["p_holm"] = round(p, 6)

    attribution, failures = Counter(), []
    unattributed = 0
    for cond in CONDITIONS:
        for s in seeds:
            pipe = scored.get(("pipeline", cond, s), {})
            orc = scored.get(("oracle", cond, s), {})
            for qid, it in pipe.items():
                if it["score"]["answer_correct"]:
                    continue
                q = questions[qid]
                stage = attribute(q, cond, bool(orc.get(qid, {}).get("score", {}).get("answer_correct")), it.get("diag", {}))
                if stage is None:
                    unattributed += 1
                    continue
                attribution[stage] += 1
                failures.append({"stage": stage, "qid": qid, "condition": cond, "seed": s, "item": it, "q": q})
    temps = {r.get("temperature") for r in runs}
    models = {r.get("model") for r in runs if r.get("model")}
    x = {"owner": OWNER, "updated": updated, "status": status, "runs": len(seeds),
         "temperature": temps.pop() if len(temps) == 1 else None, "model": ", ".join(sorted(models)) or "unknown",
         "conditions": conditions, "tests": tests,
         "attribution": [{"stage": st, "wrong_answers": attribution.get(st, 0)} for st in ("E1", "E2", "E3", "E4", "E5")],
         "unattributed_wrong_answers": unattributed, "draft_labels": draft, "n_questions": len(questions),
         "questions_per_type": {qt: sum(q.qtype == qt for q in questions.values()) for qt in QTYPES}}
    return x, failures


def _pct(xs: list[float], q: float) -> float:
    s = sorted(xs)
    return s[max(0, math.ceil(q * len(s)) - 1)]


def perf(scored, runs, updated) -> dict:
    rows = []
    if LOG.exists():
        calls = [json.loads(line) for line in LOG.read_text(encoding="utf-8").splitlines() if line.strip()]
        by = defaultdict(list)
        for c in calls:
            by[(c["task"], c["backend"], c["model"])].append(c)
        for (task, backend, model), cs in sorted(by.items()):
            secs = [c["seconds"] for c in cs]
            note = "n = logged LLM calls in data/flow_c/llm_calls.jsonl"
            logged = [c for c in cs if "wait_s" in c]
            if logged:
                waited = [c for c in logged if c["wait_s"] > 0]
                net = [c["seconds"] - c["wait_s"] for c in logged]
                note += (f"; {len(waited)} of {len(logged)} calls waited on the provider's rate limit "
                         f"({sum(c['wait_s'] for c in logged):.0f} s in total); without those waits median "
                         f"{statistics.median(net):.2f} s, p95 {_pct(net, 0.95):.2f} s")
            rows.append({"component": f"LLM call: {task}", "owner": OWNER, "unit": "seconds per request", "n": len(cs),
                         "median": round(statistics.median(secs), 3), "p95": round(_pct(secs, 0.95), 3),
                         "cost_usd_per_request": round(_mean(c["cost_usd"] for c in cs), 6),
                         "where": f"{model} ({backend})", "note": note})
    for mode in MODES:
        secs = [it["seconds"] for (m, _, _), items in scored.items() if m == mode for it in items.values()]
        costs = [it["answer_obj"].cost_usd for (m, _, _), items in scored.items() if m == mode for it in items.values()
                 if it["answer_obj"].cost_usd is not None]
        if secs:
            row = {"component": f"pipeline.ask end to end ({mode})", "owner": OWNER, "unit": "seconds per request",
                   "n": len(secs), "median": round(statistics.median(secs), 3), "p95": round(_pct(secs, 0.95), 3),
                   "where": "local CPU + " + ", ".join(sorted({f"{r.get('model')} ({r['backend']})"
                                                                for r in runs if r["mode"] == mode})),
                   "note": "n = answered requests in data/flow_c/runs (questions x conditions x seeds); wall time "
                           "includes any waits on the LLM provider's rate limit (see the LLM call rows)"}
            if costs:
                row["cost_usd_per_request"] = round(_mean(costs), 6)
            rows.append(row)
    return {"owner": OWNER, "updated": updated, "rows": rows}


def _cause(f: dict) -> str:
    st, it, q = f["stage"], f["item"], f["q"]
    a: Answer = it["answer_obj"]
    d = it.get("diag", {})
    if st == "E1":
        return "gold cell missing from extracted tables" if not d.get("gold_cells_in_index") else "extracted value differs from gold"
    if st == "E2":
        return "no change record for the changed row"
    if st == "E3":
        return "change record typed with the wrong impact"
    if st == "E4":
        return "gold cell not retrieved"
    if a.abstained:
        return "abstained although the gold cell was retrieved"
    if q.qtype == "control" and a.claims_change:
        return "claimed a change on an unchanged row"
    if a.version_used != q.gold_version:
        return "answered from the wrong version"
    return "wrong value from a retrieved cell"


def errors(failures: list[dict], updated: str, per_cause: int = 5) -> dict:
    groups = defaultdict(list)
    for f in failures:
        groups[(f["stage"], _cause(f))].append(f)
    out = []
    for (stage, cause), fs in sorted(groups.items()):
        for f in fs[:per_cause]:
            a: Answer = f["item"]["answer_obj"]
            q = f["q"]
            got = "abstained (" + (a.abstain_reason or "") + ")" if a.abstained else f"'{a.value_text}' from {a.version_used}"
            out.append({"stage": stage, "owner": OWNER, "status": "observed",
                        "item": f"{f['qid']} [{f['condition']}, seed {f['seed']}]", "cause": cause,
                        "detail": f"{q.question} Gold: '{q.gold_value_text}' ({q.gold_version}); got {got}. "
                                  f"{len(fs)} wrong answers with this cause.",
                        "planned_fix": FIXES[stage]})
    return {"owner": OWNER, "updated": updated, "errors": out}


def kappa_only() -> None:
    """Refresh only `question_kappa` in the existing experiment.json (kappa is computed before any new run)."""
    from flow_c.questions.kappa import compute as question_kappa
    f = OUT / "experiment.json"
    if not f.exists():
        print("no experiment.json yet; question_kappa is added on the next full report")
        return
    x = json.loads(f.read_text(encoding="utf-8"))
    x["question_kappa"] = question_kappa()
    f.write_text(json.dumps(x, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    k = x["question_kappa"]
    print(f"updated question_kappa in dashboard/data/experiment.json: {k['status']}, qtype {k['qtype_kappa']}, "
          f"keep {k['keep_kappa']} (n={k['n']})")


def main() -> None:
    import sys
    if "--kappa-only" in sys.argv[1:]:
        kappa_only()
        return
    runs = load_runs()
    if not runs:
        print(f"no runs in {RUNS.relative_to(ROOT)}; nothing written. "
              "Run `python -m flow_c.experiment` first (needs GEMINI_API_KEY or a local model).")
        return
    qs = {q.qid: q for q in load_questions(QUESTIONS)}
    scored = rescore(runs, qs)
    seeds = sorted({s for _, _, s in scored})
    expected = {(m, c, s) for m in MODES for c in CONDITIONS for s in SEEDS}
    draft = any(q.draft for q in qs.values())
    # complete only with every (mode, condition, seed) run AND every question checked against the PDF
    status = "complete" if expected <= set(scored) and not draft else "partial"
    updated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    OUT.mkdir(parents=True, exist_ok=True)
    x, failures = experiment(scored, qs, runs, seeds, updated, status, draft)
    from flow_c.questions.kappa import compute as question_kappa
    x["question_kappa"] = question_kappa()       # "pending" until both check sheets are answered
    files = {"e5": e5(scored, qs, seeds, updated, status, draft), "experiment": x, "perf_c": perf(scored, runs, updated),
             "errors_c": errors(failures, updated)}
    for name, data in files.items():
        (OUT / f"{name}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote dashboard/data/{name}.json")


if __name__ == "__main__":
    main()
