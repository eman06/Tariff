"""Where the ask latency goes: p50 / p95 per stage and per condition, from experiment run files.

    python -m flow_c.latency                 # data/flow_c/runs/*.json (reported runs)
    python -m flow_c.latency --smoke         # data/flow_c/runs/smoke/ (never reported; for trying fixes)

Uses `seconds` (wall time per question, measured in experiment.py around pipeline.ask) and `stages` (seconds per stage
from pipeline.ask's trace; run files written before stages were saved have none). Each run file also records `workers`,
the number of questions answered at once: with 16 workers the API calls compete, so compare against a --workers 1
smoke run to see how much of p95 is contention. The parse stage is cached across conditions within one experiment
process (the three conditions share the parser output), so only the first condition pays for it. Prints only;
perf_c.json is written by report_c.py.
"""
from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path

from flow_c.experiment import ROOT, RUNS

STAGES = ("parse", "dates", "validity", "retrieve", "changes", "answer", "verify")


def pct(xs: list[float], q: float) -> float:
    s = sorted(xs)
    return s[max(0, math.ceil(q * len(s)) - 1)] if s else float("nan")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--mode", default="pipeline")
    a = ap.parse_args()
    d = RUNS / "smoke" if a.smoke else RUNS
    runs = [json.loads(f.read_text(encoding="utf-8")) for f in sorted(d.glob("*__*__s*.json"))]
    runs = [r for r in runs if r["mode"] == a.mode]
    if not runs:
        print(f"no {a.mode} runs in {d}")
        return
    by_workers = defaultdict(list)
    for r in runs:
        by_workers[r.get("workers", "16 (not recorded)")].append(r)
    for w, rs in by_workers.items():
        items = [it for r in rs for it in r["items"]]
        secs = [it["seconds"] for it in items]
        print(f"\nworkers={w}: {len(rs)} run files, n={len(items)} requests, "
              f"end to end p50 {pct(secs, .5):.2f}s p95 {pct(secs, .95):.2f}s")
        staged = [it for it in items if it.get("stages")]
        if staged:
            print(f"  per stage over {len(staged)} requests:   p50     p95    share of mean")
            tot = sum(sum(it["stages"].values()) for it in staged)
            for s in STAGES:
                xs = [it["stages"].get(s, 0.0) for it in staged]
                print(f"    {s:9s} {pct(xs, .5):7.3f} {pct(xs, .95):7.3f}   {sum(xs) / tot:6.1%}")
            slow = sorted(staged, key=lambda it: -it["seconds"])[: max(1, len(staged) // 20)]
            print(f"  slowest 5% ({len(slow)}): mean answer {sum(i['stages'].get('answer', 0) for i in slow) / len(slow):.2f}s, "
                  f"mean parse {sum(i['stages'].get('parse', 0) for i in slow) / len(slow):.2f}s")
        else:
            print("  no per-stage timings in these files (written before experiment.py saved them)")
        for cond in ("B1", "B2", "P"):
            xs = [it["seconds"] for r in rs if r["condition"] == cond for it in r["items"]]
            if xs:
                print(f"  {cond}: n={len(xs)} p50 {pct(xs, .5):.2f}s p95 {pct(xs, .95):.2f}s")
    log = d / "llm_calls.jsonl" if a.smoke else ROOT / "data" / "flow_c" / "llm_calls.jsonl"
    if log.exists():
        calls = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines() if x.strip()]
        logged = [c for c in calls if "wait_s" in c]
        waited = [c for c in logged if c["wait_s"] > 0]
        print(f"\nLLM calls in {log.name}: {len(calls)}; rate-limit retries logged for {len(logged)}: "
              f"{len(waited)} calls waited, {sum(c['wait_s'] for c in logged):.0f}s in total")
        if logged:
            model = [c["seconds"] - c["wait_s"] for c in logged]
            print(f"  call time without rate-limit waits: p50 {pct(model, .5):.2f}s p95 {pct(model, .95):.2f}s "
                  f"(with waits: p95 {pct([c['seconds'] for c in logged], .95):.2f}s)")


if __name__ == "__main__":
    main()
