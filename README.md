# Tariff — ChargeTrace (AI-4009 Assignment 3, R&D Product)

[![ci](https://github.com/eman06/Tariff/actions/workflows/ci.yml/badge.svg)](https://github.com/eman06/Tariff/actions/workflows/ci.yml) · Dashboard: https://tariff-wheat.vercel.app (redeploys on every push to `main`)

ChargeTrace answers "what did this bank service cost on date D?" from successive versions of Pakistani banks'
Schedules of Charges, and tells you what changed between versions and whether the change matters. The research
method inside it, **Struct-Diff RAG**, tests whether typed structural change records improve version-aware
question answering compared with no change information (B1) or text-diff notes (B2).

| Member | Roll no. | Flow | Owns |
|---|---|---|---|
| Eman Ihsan | 23i-0530 | A · ingest & structure | `flow_a/`, `common/schema.py`, dashboard shell, E1 |
| Ali Mazhar | 23i-0796 | B · alignment & change typing | `flow_b/`, E2, E3, RQ1 census |
| Umaima | 23i-0790 | C · date-aware QA | `flow_c/`, question parser, E4, E5, RQ2 experiment |

## Repository layout

```
common/schema.py        shared Pydantic contract (schema v1, frozen for A3)
corpus/manifest.json    every source PDF: bank, period, kind, URL, sha256
flow_a/                 download, text-layer check, PyMuPDF/Docling extraction, canonical tables (row paths,
                        stitching, footnotes), value parser, vision fallback, gold tables, E1 eval
api/                    FastAPI: families, upload, ingestion job (Celery/thread), tables, page images
web/                    product frontend (Next.js): families, upload, viewer; compare/ask/watch screens
flow_b/                 aligner, change typer, text-diff baseline, E2/E3, census      (Ali)
flow_c/                 date resolver, retrieval, answering, E4/E5, experiment        (Umaima)
gold/                   hand-verified labels (committed); gold/img is regenerated
dashboard/              Next.js results dashboard, deployed on Vercel
dashboard/data/         results JSON, one set of files per owner (see dashboard/lib/types.ts)
```

## Run Flow A (E1)

```bash
python -m venv .venv && . .venv/Scripts/activate      # Windows; use .venv/bin/activate elsewhere
pip install -r requirements.txt
python -m flow_a.download                              # fetch PDFs listed in the manifest, verify sha256
python -m flow_a.run_extraction --parsers pymupdf docling
python -m flow_a.gold sample --n 50 --dev 10 --seed 7  # choose gold pages (once)
python -m flow_a.gold init                             # editable templates + page images
python -m flow_a.eval_e1                               # writes dashboard/data/e1.json, perf_a.json, errors_a.json
pytest -q
```

Bank of Punjab PDFs sit behind a bot-protection page; download them in a browser and save them as
`data/raw/<id>.pdf` using the ids in the manifest, then re-run `python -m flow_a.download --check`.

## Product (Flow A screens: upload F1, viewer F2)

```bash
uvicorn api.main:app --reload --port 8000           # API docs at http://localhost:8000/docs
cd web && npm ci && npm run dev                      # http://localhost:3000 (NEXT_PUBLIC_API_URL, default localhost:8000)
docker compose up --build                            # API + Celery worker + Redis
```

Without Supabase settings the API runs in local dev mode (SQLite in `data/app.db`, files in `data/store`, one
organisation "dev"). With `SUPABASE_JWT_SECRET`, `DATABASE_URL` and `SUPABASE_SERVICE_KEY` set it verifies the
user's token and keeps each organisation's families private. Ingestion uses Docling (`INGEST_PARSER=pymupdf` for
fast local runs) and the vision fallback when `GEMINI_API_KEY` is set.

## Dashboard

Live: https://tariff-wheat.vercel.app

```bash
cd dashboard && npm ci && npm run dev     # http://localhost:3000
npm run build                             # static export in dashboard/out
```

Pages read `dashboard/data/*.json` at build time. A page shows "waiting for results" until its owner commits the
file, so the dashboard never shows numbers that were not produced by a run in this repository.

## Rules for results

- Every number on the dashboard is produced by a script in this repository. No hand-typed metrics.
- Test sets are kept apart from development examples used for prompts and thresholds.
- Each owner writes only their own result files (`*_a.json` Eman, `*_b.json` Ali, `*_c.json` Umaima, plus the stage files listed in `dashboard/lib/types.ts`).
