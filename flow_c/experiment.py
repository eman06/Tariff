"""RQ2/RQ3 experiment: conditions B1 / B2 / P x seeds 0, 1, 2 x modes pipeline / oracle over qa_test.json.

    python -m flow_c.experiment                          # everything (needs GEMINI_API_KEY)
    python -m flow_c.experiment --modes oracle --conditions B1 P --limit 10 --backend local

Every question goes through pipeline.ask (the same parser, retriever, generator, prompt and k for every
condition; temperature 0.2 is fixed in answer.py). Only the change information differs between B1, B2 and P.
`pipeline` reads extracted tables and Flow B's predicted change records; `oracle` reads gold tables and gold
changes. One raw file per (mode, condition, seed) goes to data/flow_c/runs/; report_c.py turns them into the
dashboard files. Scoring is automatic and uses parse_value on both sides, never string equality of numbers.

Error attribution (applied by report_c.py to every wrong pipeline answer, first failing stage wins):
    oracle answer for the same (question, condition, seed) is right, pipeline answer is wrong:
        E1  a gold cell is missing from the extracted index, or its extracted value does not parse to the gold value
        E2  B2/P only, the fee changed: no Flow B change record touches the gold rows (alignment missed them)
        E3  P only: a change record touches the gold rows but its impact says the opposite (N on a changed row,
            V/C/A/S on an unchanged one)
    otherwise (oracle also wrong, or none of E1-E3 holds):
        E4  no gold cell among the retrieved cells
        E5  a gold cell was retrieved but the answer is still wrong
    If the pipeline does not expose what it retrieved, E4/E5 cannot be told apart and the answer is counted as
    unattributed (reported, never guessed).
"""
from __future__ import annotations

import argparse
import functools
import json
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Optional

from flow_a.value_parser import parse_value
from flow_c.contracts import Answer, QAQuestion
from flow_c.llm import BACKENDS, DEFAULT_BACKEND

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS = Path(__file__).with_name("questions") / "qa_test.json"
RUNS = ROOT / "data" / "flow_c" / "runs"
MANIFEST = ROOT / "corpus" / "manifest.json"
CHANGES = ROOT / "data" / "flow_b" / "changes"

CONDITIONS = ("B1", "B2", "P")
SEEDS = (0, 1, 2)
MODES = ("pipeline", "oracle")
TEMPERATURE = 0.2
WORKERS = 16                                   # questions answered concurrently (API calls are I/O bound)
VALUE_TEMPLATES = ("fee_on_date", "fee_no_date")
CHANGE_TEMPLATES = ("what_changed", "went_up", "condition_applies")
_COMPARE = ("amount", "rate_pct", "minimum", "maximum", "rule", "unit_note")


def load_questions(path: Path = QUESTIONS) -> list[QAQuestion]:
    return [QAQuestion.model_validate(q) for q in json.loads(path.read_text(encoding="utf-8"))]


def effective_dates(manifest: Path = MANIFEST) -> dict[str, date]:
    docs = json.loads(manifest.read_text(encoding="utf-8"))["documents"]
    return {d["id"]: date.fromisoformat(d["period"].split("/")[0]) for d in docs if d.get("period")}


def values_match(pred: Optional[str], gold: Optional[str]) -> bool:
    """Same charge after parse_value. Free and nil are the same charge; a missing currency or period on one side
    is not held against it (questions are about PKR schedules); free text falls back to normalised words."""
    if pred is None or gold is None:
        return pred is None and gold is None
    p, g = parse_value(pred), parse_value(gold)
    if p.kind == "text" or g.kind == "text":
        return p.kind == g.kind and " ".join(pred.lower().split()) == " ".join(gold.lower().split())
    zero = {"free", "nil"}
    if p.kind in zero or g.kind in zero:
        return p.kind in zero and g.kind in zero
    if p.kind != g.kind or any(getattr(p, f) != getattr(g, f) for f in _COMPARE):
        return False
    if p.currency and g.currency and p.currency != g.currency:
        return False
    return not (p.period and g.period and p.period != g.period)


def score(q: QAQuestion, a: Answer, eff: dict[str, date]) -> dict:
    answered = not a.abstained
    if q.template in VALUE_TEMPLATES:
        correct = answered and values_match(a.value_text, q.gold_value_text)
    else:
        correct = answered and q.gold_changed is not None and a.claims_change == q.gold_changed
    gold_eff = eff.get(q.gold_version or "")
    return {
        "answer_correct": correct,
        "correct_version": answered and a.version_used == q.gold_version,
        "date_correct": answered and gold_eff is not None and a.effective_date == gold_eff,
        "citation_correct": answered and any(c in q.gold_cells for c in a.cited_cells),
        "unsupported": answered and (not a.cited_cells or not a.verified),
        "abstain": a.abstained,
        "false_change": (a.claims_change and answered) if q.gold_changed is False else None,
    }


def row_of(cell_id: str) -> str:
    """'<table_id>:r<row>:c<col>' -> '<table_id>:r<row>' (the Flow B row id)."""
    return cell_id.rsplit(":c", 1)[0]


def pair_of(q: QAQuestion) -> str:
    """qids are '<split>:<pair>:<n>' (set by questions/build.py)."""
    return q.qid.split(":")[1]


def attribute(q: QAQuestion, condition: str, oracle_correct: bool, diag: dict) -> Optional[str]:
    """First failing stage for a wrong pipeline answer (rule in the module docstring). None = unattributed."""
    if oracle_correct:
        if not diag.get("gold_cells_in_index") or diag.get("gold_value_extracted_ok") is False:
            return "E1"
        if condition in ("B2", "P") and q.gold_changed and diag.get("gold_rows_have_change") is False:
            return "E2"
        if condition == "P" and diag.get("change_impact_ok") is False:
            return "E3"
    retrieved = diag.get("gold_cell_retrieved")
    if retrieved is None:
        return None
    return "E5" if retrieved else "E4"


# ------------------------------------------------------------------ pipeline-side diagnostics (pipeline mode only)
def _cell_index() -> dict:
    from flow_c import index
    return {c.cell_id: c for c in index.build_cells(source="canonical")}


def _change_records(pair: str, source: str) -> Optional[list]:
    """Flow B records of `source` for one pair; None when Flow B has no file for that pair (then E2/E3 cannot be
    judged and are not attributed, instead of blaming alignment for a pair Flow B never processed)."""
    from flow_c.contracts import ChangeRecord
    out, found = [], False
    for f in sorted(CHANGES.glob(f"{pair}.*.json")):
        recs = [r for r in (ChangeRecord.model_validate(x) for x in json.loads(f.read_text(encoding="utf-8")))
                if r.source == source]
        found = found or bool(recs) or f.name.split(".", 1)[1].startswith(source)
        out += recs
    return out if found else None


def diagnose(q: QAQuestion, condition: str, cells: dict, changes: Optional[list], retrieved: Optional[list[str]]) -> dict:
    in_index = all(c in cells for c in q.gold_cells)
    value_ok = None
    if in_index and q.template in VALUE_TEMPLATES and q.gold_value_text is not None:
        value_ok = any(values_match(cells[c].value_text, q.gold_value_text) for c in q.gold_cells)
    rows = {row_of(c) for c in q.gold_cells}
    judged = condition != "B1" and changes is not None
    touching = [r for r in changes if r.old_rid in rows or r.new_rid in rows] if judged else []
    impact_ok = None
    if condition == "P" and touching and q.gold_changed is not None:
        meaningful = any(r.impact in ("V", "C", "A", "S") for r in touching)
        impact_ok = meaningful == q.gold_changed
    return {
        "gold_cells_in_index": in_index,
        "gold_value_extracted_ok": value_ok,
        "gold_rows_have_change": bool(touching) if judged else None,
        "flow_b_pair_covered": None if condition == "B1" else changes is not None,
        "change_impact_ok": impact_ok,
        "gold_cell_retrieved": None if retrieved is None else any(c in q.gold_cells for c in retrieved),
    }


def _ask(pipeline, q: QAQuestion, condition: str, backend: str, seed: int, source: str) -> tuple[Answer, Optional[list[str]], dict]:
    """pipeline.ask fills `trace["hits"]` with the retrieved cells, so E4 and E5 can be separated, and
    `trace["stages"]` with seconds per stage (parse, dates, validity, retrieve, changes, answer, verify)."""
    trace: dict = {}
    a = pipeline.ask(question=q.question, condition=condition, today=q.today, family=q.family, backend=backend,
                     seed=seed, source=source, trace=trace)
    hits = trace.get("hits")
    return a, None if hits is None else [h["cell_id"] for h in hits], trace.get("stages", {})


def run(questions: list[QAQuestion], modes, conditions, seeds, backend: str, out: Path = RUNS,
        workers: int = WORKERS) -> list[Path]:
    from flow_c import pipeline, query
    # The three conditions must share the parser output: parse each question once (temperature 0) and reuse it.
    query.parse_llm = functools.lru_cache(maxsize=None)(query.parse_llm)
    eff = effective_dates()
    out.mkdir(parents=True, exist_ok=True)
    cells = _cell_index() if "pipeline" in modes else {}
    written = []
    for mode in modes:
        source = "canonical" if mode == "pipeline" else "gold"
        pipeline._index(source)                      # build the retriever once before the worker threads start
        for condition in conditions:
            change_src = {"B2": "text_diff", "P": "structural"}.get(condition)
            changes_by_pair = {p: _change_records(p, change_src) if change_src else [] for p in {pair_of(q) for q in questions}}
            for seed in seeds:
                def one(q: QAQuestion) -> dict:
                    t0 = time.perf_counter()
                    a, retrieved, stages = _ask(pipeline, q, condition, backend, seed, source)
                    item = {"qid": q.qid, "qtype": q.qtype, "template": q.template,
                            "seconds": round(time.perf_counter() - t0, 3), "stages": stages,
                            "answer": a.model_dump(mode="json"), "score": score(q, a, eff),
                            "retrieved": retrieved}
                    if mode == "pipeline":
                        item["diag"] = diagnose(q, condition, cells, changes_by_pair[pair_of(q)], retrieved)
                    return item
                with ThreadPoolExecutor(max_workers=workers) as pool:
                    items = list(pool.map(one, questions))
                f = out / f"{mode}__{condition}__s{seed}.json"
                f.write_text(json.dumps({
                    "mode": mode, "condition": condition, "seed": seed, "backend": backend,
                    "model": next((i["answer"]["model"] for i in items if i["answer"].get("model")), None),
                    "temperature": TEMPERATURE, "workers": workers,
                    "finished": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "questions": len(items), "items": items}, indent=1), encoding="utf-8")
                print(f"{f.name}: {sum(i['score']['answer_correct'] for i in items)}/{len(items)} correct")
                written.append(f)
    return written


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--questions", type=Path, default=QUESTIONS)
    ap.add_argument("--modes", nargs="+", default=list(MODES), choices=MODES)
    ap.add_argument("--conditions", nargs="+", default=list(CONDITIONS), choices=CONDITIONS)
    ap.add_argument("--seeds", nargs="+", type=int, default=list(SEEDS))
    ap.add_argument("--backend", default=DEFAULT_BACKEND, choices=list(BACKENDS))
    ap.add_argument("--limit", type=int, help="first N questions only; written to runs/smoke/, never reported")
    ap.add_argument("--workers", type=int, default=WORKERS,
                    help="questions answered at once (default 16); 1 measures latency without API contention. "
                         "Does not change the answers.")
    args = ap.parse_args()
    from flow_c.llm import available
    if not available(args.backend):
        print(f"backend '{args.backend}' is not available (GEMINI_API_KEY unset or Ollama not running); nothing run")
        return
    qs = load_questions(args.questions)
    if args.limit:
        import flow_c.llm as llm_mod
        llm_mod.LOG = RUNS / "smoke" / "llm_calls.jsonl"      # smoke calls never enter the reported call log
        run(qs[: args.limit], args.modes, args.conditions, args.seeds, args.backend, out=RUNS / "smoke",
            workers=args.workers)
    else:
        run(qs, args.modes, args.conditions, args.seeds, args.backend, workers=args.workers)


if __name__ == "__main__":
    main()
