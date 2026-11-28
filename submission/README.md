# Assignment 3 submission · Tariff (formerly ChargeTrace)

AI-4009 Generative AI, FAST-NUCES Islamabad. Group: Umaima (23i-0790), Eman Ihsan (23i-0530), Ali Mazhar (23i-0796).

| Item required by Section 9 of the assignment | Where it is |
|---|---|
| Project proposal (Word / PDF) | `Tariff_Proposal_A3.docx` (current), `ChargeTrace_Proposal_A3.pdf` (same proposal before the rename) |
| Evidence of supervisor approval | Supervisor's email of 18 Nov 2026 approving Idea 1 (Struct-Diff RAG) with revisions. The screenshot is attached to the GCR upload only and not committed, because this repository is public. |
| Track declaration | **R&D Product**, declared in the approval request of 18 Nov 2026 that the supervisor approved (proposal, Section 0) |
| GitHub repository | https://github.com/eman06/Tariff |
| Deployed results dashboard | https://tariff-wheat.vercel.app (pages `/extraction`, `/alignment`, `/qa`, `/experiment`, `/errors`, `/performance`) |
| Product (local) | `uvicorn api.main:app --port 8000` and `cd web && npm ci && npm run dev` (see the main README) |
| Slides / dashboard of AI evaluation results | The dashboard above. Every number on it is produced by a script in this repository from `dashboard/data/*.json` |
| AI tool declaration | `AI_USAGE.md` (one row per member) |

## Flow C results at submission (Umaima)

All labels are drafts generated from extracted tables and not yet checked by a member, so every file has status `partial`.
The numbers come from the files named in brackets and can be regenerated with the commands shown.

- **Retrieval, E4** (`e4.json`, `python -m flow_c.eval_e4 --source canonical`), n = 96: the date filter raises Recall@5 from
  0.875 to 0.938, MRR from 0.529 to 0.855, and correct-version@5 from 0.344 to 0.788.
- **Question parser** (`parser.json`, `python -m flow_c.eval_parser`), n = 65: Gemini 2.5 Flash gets 0.991 slot exact match
  and 0.969 date-interval exact match. The regex baseline (0.997 / 1.000) is inflated, because its questions, labels and
  patterns were drafted together; the test set is being re-labelled independently.
- **Answers, RQ2/RQ3** (`e5.json`, `experiment.json`, `python -m flow_c.experiment --modes pipeline` then
  `python -m flow_c.report_c`): 96 questions × B1/B2/P × 3 runs, temperature 0.2. Mean accuracy is B1 0.670
  [0.576, 0.760], B2 0.656 [0.559, 0.747], P 0.660 [0.563, 0.750]. No paired comparison is significant after Holm
  correction, and there were no false "this changed" claims on control questions in any condition. Only 4
  structure-only questions exist so far, so this first result cannot test H2; the A4 set targets 400 questions.
- **Error attribution:** 229 of the 292 wrong answers had the gold cell retrieved (generation, E5), and 63 had it missing
  (retrieval, E4). About 21% of answers abstain. Grouped cases with planned fixes are in `errors_c.json`.
- **Latency and cost** (`perf_c.json`), n = 864 pipeline runs: median 3.56 s, p95 6.32 s, $0.00114 per question
  (target: p95 ≤ 6 s, ≤ $0.005).

Not yet done: oracle runs (the gold tables do not cover these cells yet), the kappa sample, and B2/P change records
committed by Flow B. For this run the change records were produced locally with Flow B's code, using rules for the impact labels.
