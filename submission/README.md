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

## Flow B results at submission (Ali)

Gold labels are AI pre-labels that Ali checked against the PDFs, and a blind 20% of each pair was labelled again by
Umaima or Eman. E2 and E3 have status `partial` for the two reasons given at the end of this section. The census is
`complete`. Every number comes from the file named in brackets and can be regenerated with the command shown.

- **Gold** (6 test pairs: Alfalah ×2, NBP, BOP, Meezan ×2; dev pair Alfalah 2025 H1 → H2 kept apart for tuning):
  293 gold row pairs (target 300; NBP has 43) and 169 gold changes.
- **Agreement** (`kappa_b.json`, `python -m flow_b.gold.tool kappa`): Cohen's kappa is 0.95 on alignment (n = 57)
  and 0.94 on impact labels (n = 59), against blind second labels on all 6 pairs. It was computed before disagreements
  were discussed. Target ≥ 0.7.
- **Alignment, E2** (`e2.json`, `python -m flow_b.eval_e2`): Hungarian assignment gets row F1 0.670, against 0.554 for
  exact matching, and table F1 0.594 against 0.368. The Qwen3-8B tie-break on the 159 grey-zone pairs picks the gold
  match only 16.7% of the time and gives row F1 0.666, so the scores alone are the better choice.
- **Change detection, E3** (`e3.json`, `python -m flow_b.eval_e3`), on the 169 gold changes:
  - The text diff (B2) gets F1 0.273 (precision 0.175, recall 0.621).
  - The structural differ (P) gets F1 0.186 (precision 0.118, recall 0.448), which is lower than the text diff.
  - Given the gold alignment, the same differ reaches F1 0.667, so most of its error comes from alignment mistakes
    and not from comparing aligned cells.
  - Operation type is right for 77.7% of the gold changes it finds.
- **Impact typing, E3** (N/V/C/A/S): local Qwen3-8B few-shot gets macro-F1 0.470, against 0.360 for rules only.
  100% of its outputs are schema-valid. C (0.18) and S (0.13) stay weak.
- **RQ1 census** (`census.json`, `python -m flow_b.census`): 26 of the 41 gold V/C/A/S changes (63.4%, 95% Wilson CI
  48.1–76.4%) are structural or mis-attributed by a text diff. 16 are structural, and 14 are mis-attributed by the
  text diff (a change can be both).
- **Latency and cost** (`perf_b.json`, `python -m flow_b.report_b`, from `data/flow_b/llm_calls.jsonl`): local
  Qwen3-8B on CPU, $0. The impact classifier takes a median of 28.6 s per call (p95 109 s, n = 78), and the tie-break
  52.4 s (p95 105 s, n = 159).
- **Errors** (`errors_b.json`), largest first:
  - Near-identical rows left unmatched after table matching (for example 83 of 446 removed rows in Alfalah 2025 H2 →
    2026 H1).
  - The extractor cuts the two versions into different tables (Alfalah: 32 of 60 old tables matched; NBP: 15 of 53).
  - NBP has no tables PyMuPDF can read, so it is aligned on Docling output.
  - 2 of the 26 changes in Meezan's own published list for 2027 H1 have no structural record. That list is used only
    as a recall check.
- **Change records for Flow C** are committed in `data/flow_b/changes/`: `text_diff` (B2) and `structural.rules` (P)
  for all 7 pairs.

Not done:
- The API few-shot impact classifier (Gemini 2.5 Flash) was not run, because the free key was refused and no paid
  credit was used.
- Column-level alignment has no gold labels, so E2 is reported at table and row level only.
- 34 items first marked unsure and an extra changed-rows sample (99 changes, used for impact typing only) are AI labels
  that no member checked. Both are flagged in the data.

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
