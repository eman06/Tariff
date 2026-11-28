# Working in this repository

## Branches and pull requests
- One branch per piece of work: `flow-a/...`, `flow-b/...`, `flow-c/...`, `dashboard/...`.
- Open a pull request into `main`; one other member reviews it. CI must pass (pytest + dashboard build).
- Commit with your own GitHub account so the history shows who built what (graded in C6).

## Who writes which file

| Owner | Code | Dashboard page | Results files in `dashboard/data/` |
|---|---|---|---|
| Eman | `flow_a/`, `common/schema.py`, `dashboard/components`, `dashboard/lib` | `/extraction`, overview, layout | `e1.json`, `perf_a.json`, `errors_a.json` |
| Ali | `flow_b/` | `/alignment` | `e2.json`, `e3.json`, `census.json`, `perf_b.json`, `errors_b.json` |
| Umaima | `flow_c/` | `/qa`, `/experiment` | `parser.json`, `e4.json`, `e5.json`, `experiment.json`, `perf_c.json`, `errors_c.json` |

`/errors` and `/performance` merge everybody's `errors_*.json` and `perf_*.json`, so nobody edits another person's file.

## Contracts
- Pipeline data: `common/schema.py`. Changing it needs agreement from all three; bump `SCHEMA_VERSION`.
- Dashboard data: `dashboard/lib/types.ts`. Your JSON must type-check against your interface; `npm run check` runs `tsc`.
- Shared UI pieces (`Section`, `Table`, `Stat`, `MetricBars`, `StackedBars`, `Pending`) live in `dashboard/components/ui.tsx`.

## Evaluation rules (rubric D1–D6)
- At least 50 labelled test examples per component, kept apart from development examples.
- Compare against at least one baseline and explain the difference on your page.
- Errors: each entry in `errors_*.json` needs a cause and a planned fix; mark it `verified` only if it comes from gold labels.
- Latency and cost: measure on the running system; say what `n` counts.
