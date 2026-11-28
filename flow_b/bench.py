"""Measure the two LLM steps on the DEV pair (latency, tokens, cost are logged by models.ask).

    python -m flow_b.bench --backend local --n 30
    python -m flow_b.bench --backend api --n 30

Tie-break calls use real grey-zone rows of the dev pair; impact calls use real dev change
records the rules could not decide. Nothing here is scored; perf_b.json is built from the log.
"""
from __future__ import annotations

import argparse
import random

import numpy as np

from flow_b import align
from flow_b.align import load_pairs, row_scores, rows_index, tiebreak
from flow_b.changes import llm_impact, records
from flow_b.models import available


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", default="local", choices=["api", "local"])
    ap.add_argument("--n", type=int, default=30)
    ap.add_argument("--seed", type=int, default=5)
    a = ap.parse_args()
    if not available(a.backend):
        raise SystemExit(f"backend {a.backend} not available")
    dev = next(p for p in load_pairs() if p["split"] == "dev")
    rng = random.Random(a.seed)
    old, new = rows_index(dev["old"]), rows_index(dev["new"])
    al = align.align_pair(dev, "hungarian")
    lo, hi = align.CONFIG["grey"]
    grey = [l for l in al.rows if l.old and l.new and lo <= l.score < hi]
    rng.shuffle(grey)
    news = list(new.values())
    for l in grey[:a.n]:
        o = old[l.old]
        S = row_scores([o], news)[0]
        cands = [news[j] for j in np.argsort(-S)[:3]]
        res, log = tiebreak(o, cands, a.backend)
        print(f"tiebreak {log.seconds:6.1f}s valid={log.valid} -> {res.choice if res else None}")
    recs = [r for r in records(al, old, new) if r.impact is None]
    rng.shuffle(recs)
    for r in recs[:a.n]:
        res, log = llm_impact(r.operation, r.service, r.old_text, r.new_text, a.backend)
        print(f"impact   {log.seconds:6.1f}s valid={log.valid} -> {res.impact if res else None}")


if __name__ == "__main__":
    main()
