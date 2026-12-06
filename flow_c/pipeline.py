"""The ask pipeline: question -> parse -> resolve dates -> valid versions -> retrieve -> change records -> answer
-> verify. Used by the API (/ask), the experiment and the CLI:

    python -m flow_c.pipeline "What was Meezan's debit card annual fee last half-year?" --condition P

Change records come from Flow B's files data/flow_b/changes/<old>__<new>.<structural|text_diff>[.<variant>].json;
when a pair has no file, the answer says so. Latency is measured per stage; cost is the sum of the LLM calls.
"""
from __future__ import annotations

import argparse
import json
import time
from datetime import date
from pathlib import Path
from typing import Optional

from flow_c.contracts import Answer, CellDoc, ChangeRecord, Condition, ValidSlice
from flow_c.llm import BACKENDS, DEFAULT_BACKEND

ROOT = Path(__file__).resolve().parents[1]
CHANGES_DIR = ROOT / "data" / "flow_b" / "changes"
K = 5
_INDEX: dict[str, tuple[dict[str, CellDoc], object]] = {}


def _index(source: str):
    """Cells by id and the Retriever, built once per source."""
    if source not in _INDEX:
        from flow_c.index import build_cells
        from flow_c.retrieve import Retriever
        cells = build_cells(source=source)
        _INDEX[source] = ({c.cell_id: c for c in cells}, Retriever(cells))
    return _INDEX[source]


PAIRS = ROOT / "flow_b" / "pairs.json"


def new_doc_of(pair: str) -> Optional[str]:
    """Doc id of the newer version of a Flow B pair id. Flow B names pairs '<old doc>__<new period>'
    (e.g. 'alfalah_2026h1__2026h2' -> 'alfalah_2026h2'); flow_b/pairs.json is read when it lists the pair,
    otherwise the bank prefix of the old doc is put in front of the new part. A pair already written as
    '<old doc>__<new doc>' is returned unchanged."""
    if "__" not in pair:
        return None
    if PAIRS.exists():
        for p in json.loads(PAIRS.read_text(encoding="utf-8")).get("pairs", []):
            if p.get("id") == pair:
                return p["new"]
    old, new = pair.split("__", 1)
    prefix = old.split("_", 1)[0] + "_"
    return new if new.startswith(prefix) else prefix + new


def load_changes(docs: set[str], kind: str) -> tuple[Optional[list[ChangeRecord]], list[str]]:
    """Change records of `kind` ("structural" | "text_diff") for every pair whose new version is in `docs`.
    Returns (None, []) when no such file exists. With several structural variants (Flow B writes
    structural.<impact method>.json), the first in alphabetical order is used: api_fewshot, local_fewshot, rules."""
    files: dict[str, Path] = {}
    for f in sorted(CHANGES_DIR.glob(f"*.{kind}*.json")) if CHANGES_DIR.exists() else []:
        pair, rest = f.name.split(".", 1)
        if rest != f"{kind}.json" and not rest.startswith(f"{kind}."):
            continue
        if new_doc_of(pair) in docs:
            files.setdefault(pair, f)
    if not files:
        return None, []
    recs = [ChangeRecord.model_validate(r) for f in files.values() for r in json.loads(f.read_text(encoding="utf-8"))]
    return recs, [f.name for f in files.values()]


def _abstain(question: str, condition: Condition, seed: int, reason: str) -> Answer:
    return Answer(question=question, condition=condition, seed=seed, abstained=True, abstain_reason=reason, text=reason)


def ask(question: str, condition: Condition = "P", today: Optional[date] = None, family: Optional[str] = None,
        backend: str = DEFAULT_BACKEND, seed: int = 0, source: str = "canonical", trace: Optional[dict] = None) -> Answer:
    """`trace`, if given, is filled with the parse, interval, slices, change files and per-stage latency."""
    from flow_c import dates, query, validity
    from flow_c.answer import answer
    from flow_c.llm import available
    from flow_c.verify import verify

    trace = trace if trace is not None else {}
    stages: dict[str, float] = {}
    cost = 0.0
    t0 = t = time.perf_counter()

    def lap(name: str) -> None:
        nonlocal t
        now = time.perf_counter()
        stages[name] = round(now - t, 3)
        t = now

    today = today or date.today()
    llm_ok = available(backend)
    q, plog = query.parse_llm(question, today, backend=backend) if llm_ok else (None, None)
    cost += plog.cost_usd if plog else 0.0
    trace["parser"] = "llm" if q is not None else "regex"
    if q is None:
        q = query.parse_regex(question, today)
    trace["query"] = q.model_dump()
    lap("parse")

    family = family or q.family
    if not family:
        a = _abstain(question, condition, seed, "Which bank? Name the bank in the question or pick a family.")
        return _finish(a, trace, stages, cost, t0)
    interval = dates.resolve_or_today(q.time_expression, today)
    trace["interval"] = interval.model_dump(mode="json")
    lap("dates")

    versions = validity.load_versions()
    slices: list[ValidSlice] = validity.valid_slices(versions, family, interval)
    trace["family"] = family
    trace["slices"] = [s.model_dump(mode="json") for s in slices]
    docs = {d for s in slices for d in s.doc_ids}
    lap("validity")

    cells_by_id, retriever = _index(source)
    text = " ".join(x for x in (q.service, q.account_type, q.customer_type) if x)
    hits = retriever.search(text, k=K, allowed_docs=sorted(docs)) if docs else []
    trace["hits"] = [{"cell_id": h.cell.cell_id, "score": h.score, "value": h.cell.value_text,
                      "row": h.cell.row_path, "column": h.cell.column} for h in hits]
    lap("retrieve")

    changes, files = (None, []) if condition == "B1" else load_changes(
        docs | {u for s in slices for u in s.upcoming}, "text_diff" if condition == "B2" else "structural")
    trace["change_files"] = files
    if condition != "B1" and changes is None:
        trace["change_note"] = "no Flow B change records for these versions"
    lap("changes")

    if not llm_ok:
        a = _abstain(question, condition, seed, f"the answer model ({backend}) is not configured: set GEMINI_API_KEY "
                                                "for the API backend or start Ollama for the local one")
        return _finish(a, trace, stages, cost, t0)
    a = answer(question, q, interval, slices, hits, changes, condition, seed, backend=backend, versions=versions)
    cost += a.cost_usd or 0.0
    lap("answer")
    a = verify(a, cells_by_id, docs)
    lap("verify")
    used = next((v for v in versions if v.doc_id == a.version_used), None)
    trace["date_source"] = used.date_source if used else None
    return _finish(a, trace, stages, cost, t0)


def _finish(a: Answer, trace: dict, stages: dict, cost: float, t0: float) -> Answer:
    trace["stages"] = stages
    return a.model_copy(update={"latency_s": round(time.perf_counter() - t0, 3), "cost_usd": round(cost, 6)})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("question")
    ap.add_argument("--condition", default="P", choices=["B1", "B2", "P"])
    ap.add_argument("--today", type=date.fromisoformat)
    ap.add_argument("--family")
    ap.add_argument("--backend", default=DEFAULT_BACKEND, choices=list(BACKENDS))
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--source", default="canonical", choices=["canonical", "gold"])
    args = ap.parse_args()
    trace: dict = {}
    a = ask(args.question, args.condition, args.today, args.family, args.backend, args.seed, args.source, trace)
    print(json.dumps({"answer": a.model_dump(mode="json"), "trace": trace}, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
