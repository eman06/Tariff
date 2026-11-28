"""E4 · Retrieval with and without the date filter.

    python -m flow_c.eval_e4                         # gold cells, hybrid retrieval
    python -m flow_c.eval_e4 --source canonical --parser pymupdf --mode bm25

Reads the labelled test questions (flow_c/questions/qa_test.json, a list of QAQuestion), runs the same
retriever twice per question and writes dashboard/data/e4.json (E4Result in dashboard/lib/types.ts):

  no_date_filter  candidates = every document of the question's family (all versions)
  date_filter     candidates = the documents valid for the question's gold interval (flow_c.validity)

Both use the gold interval and family, so E4 measures retrieval and the version filter alone, not
the question parser. Metrics, over test questions that have at least one gold cell:
  recall_at_5           share of questions with any gold cell in the top 5
  mrr                   mean reciprocal rank of the first gold cell in the top 10 (0 if absent)
  correct_version_at_5  share of the top-5 hits that come from the gold version, averaged over
                        questions with a gold version (0 for a question with no hits)
Status is "partial" while any scored question is still a draft. Every number is computed here.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from flow_c.contracts import QAQuestion
from flow_c.index import build_cells
from flow_c.retrieve import Retriever
from flow_c.validity import load_versions, valid_slices

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS = ROOT / "flow_c" / "questions" / "qa_test.json"
OUT = ROOT / "dashboard" / "data" / "e4.json"
K_RECALL, K_MRR = 5, 10


def load_questions(path: Path) -> list[QAQuestion]:
    if not path.exists():
        raise SystemExit(f"E4: no labelled questions at {path}. Create flow_c/questions/qa_test.json "
                         "(a list of QAQuestion with gold cells and versions) and re-run; nothing was written.")
    data = json.loads(path.read_text(encoding="utf-8"))
    items = data["questions"] if isinstance(data, dict) else data
    return [QAQuestion.model_validate(q) for q in items]


def score(ranked: list[list[str]], gold_cells: list[set[str]], gold_versions: list[str | None]) -> dict:
    """ranked[i] = cell ids returned for question i, best first."""
    recall, rr, cv = [], [], []
    for ids, gold, version in zip(ranked, gold_cells, gold_versions):
        recall.append(any(c in gold for c in ids[:K_RECALL]))
        rr.append(next((1 / (r + 1) for r, c in enumerate(ids[:K_MRR]) if c in gold), 0.0))
        if version is not None:
            top = ids[:K_RECALL]
            cv.append(sum(c.split(":", 1)[0] == version for c in top) / len(top) if top else 0.0)
    mean = lambda xs: round(sum(xs) / len(xs), 4) if xs else 0.0
    return {"recall_at_5": mean(recall), "mrr": mean(rr), "correct_version_at_5": mean(cv)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--questions", type=Path, default=QUESTIONS)
    ap.add_argument("--source", choices=["gold", "canonical"], default="gold")
    ap.add_argument("--parser", default="pymupdf", help="canonical parser output to index (with --source canonical)")
    ap.add_argument("--mode", choices=["bm25", "dense", "hybrid"], default="hybrid")
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()

    questions = [q for q in load_questions(args.questions) if q.split == "test" and q.gold_cells]
    if not questions:
        raise SystemExit(f"E4: {args.questions} has no test questions with gold cells; nothing was written.")
    cells = build_cells(args.source, parser=args.parser)
    retriever = Retriever(cells)
    known = {c.cell_id for c in cells}
    versions = load_versions()
    family_docs: dict[str, list[str]] = {}
    for v in versions:
        family_docs.setdefault(v.family, []).append(v.doc_id)

    runs = {"no_date_filter": [], "date_filter": []}
    for q in questions:
        valid = sorted({d for s in valid_slices(versions, q.family, q.gold_interval) for d in s.doc_ids})
        for name, allowed in (("no_date_filter", family_docs.get(q.family, [])), ("date_filter", valid)):
            hits = retriever.search(q.question, k=K_MRR, allowed_docs=allowed, mode=args.mode)
            runs[name].append([h.cell.cell_id for h in hits])

    gold = [set(q.gold_cells) for q in questions]
    versions_gold = [q.gold_version for q in questions]
    missing = sorted({c for q in questions for c in q.gold_cells} - known)
    status = "partial" if any(q.draft for q in questions) else "complete"
    result = {
        "component": "E4 · Retrieval", "owner": "Umaima (23i-0790)", "flow": "C",
        "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"), "status": status,
        "n_questions": len(questions),
        "methods": [{"name": name, **score(ranked, gold, versions_gold)} for name, ranked in runs.items()],
        "retriever": {"mode": args.mode, "bm25": retriever.bm25_backend, "dense": retriever.dense_backend,
                      "rrf_k": 60, "source": args.source if args.source == "gold" else f"canonical:{args.parser}",
                      "n_cells": len(cells)},
        "n_draft_questions": sum(q.draft for q in questions),
        "gold_cells_not_in_index": len(missing),
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
    for m in result["methods"]:
        print(f"{m['name']:15s} recall@5={m['recall_at_5']:.3f} mrr={m['mrr']:.3f} "
              f"correct_version@5={m['correct_version_at_5']:.3f}")
    print(f"wrote {args.out} (n={len(questions)}, status={status}, {len(missing)} gold cells not in the index)")


if __name__ == "__main__":
    main()
