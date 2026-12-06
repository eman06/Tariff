# Flow B guide for Eman

From Ali (Flow B). Flow B is finished and merged into `main`. Two things need you: (1) your share of the blind second
labelling that gives us Cohen's kappa, and (2) a quick review of the small changes I made to shared files you own.

**Your time:** about 40–50 minutes in total. **Deadline:** before the demo (~11 Dec), sooner is better so kappa is on the page.

---

## 1. Where Flow B stands

| Item | Status |
|---|---|
| 7 version pairs (1 dev, 6 test) | done |
| Gold: 293 row-pair items, 169 changes | done (AI pre-labels checked by Ali against the PDFs) |
| E2, E3, RQ1 census, perf_b, errors_b | done, generated from real runs, on `/alignment`, `/performance`, `/errors` |
| **Kappa (20 % labelled a second time, blind)** | **waiting for you and Umaima** |

Headline numbers (test pairs only): alignment row F1 67 % (Hungarian), the local LLM tie-break does not improve it;
change detection F1 27 % text diff vs 19 % structural, 67 % structural on gold alignment (alignment is the bottleneck);
impact macro-F1 47 % Qwen3 few-shot vs 36 % rules; RQ1: 63 % of V/C/A/S changes (95 % CI 48–76 %) are structural or
mis-attributed by the text diff. E2 and E3 are marked `partial` because the Gemini API row was not run (no paid
credit) and there is no column-level gold.

---

## 2. Task 1: second labelling of 3 pairs (about 35 minutes)

| Pair | Alignment items | Change units | Note |
|---|---|---|---|
| `bop_2021h1__2021h2` | 10 | 10 | |
| `nbp_2026h1__2026h2` | 10 | 9 | Docling rows; NBP 2026 H2 is mostly a scan, expect garbled text |
| `meezan_2026h2__2027h1` | 10 | 10 | do **not** look at Meezan's published change list while labelling |

(Umaima does the two Alfalah test pairs and `meezan_2025h2__2026h1`.) You extracted these PDFs, so you know where
extraction goes wrong, which helps on the NBP pair.

### Rules that make the kappa valid
1. **Label blind.** Do not open the main gold files (`flow_b/gold/alignments/<pair>.json`, `flow_b/gold/changes/<pair>.json`),
   `flow_b/gold/ai_prelabels.md`, or Ali's results while labelling. Your copies (`<pair>.second.json`) have no
   first labels and no AI answers in them on purpose.
2. **No AI help.** Do not ask ChatGPT, Claude or any model what the label should be.
3. **Follow the guideline.** Read [`flow_b/gold/GUIDELINES.md`](../gold/GUIDELINES.md) sections 1 and 2 first (10 minutes).
4. Do not discuss your labels with Ali or Umaima until `kappa` has been run.

### Setup (once)
```bash
cd Tariff
git checkout main && git pull
.venv\Scripts\activate
set PYTHONIOENCODING=utf-8        # so the "›" in label paths prints correctly in the Windows terminal
```
The row text is stored in your copies, so no extraction run is needed. Keep the PDFs from `data/raw/` open: check the
page shown for each item when the text is unclear.

### Step A: alignment labels (per pair, about 5 minutes)
```bash
python -m flow_b.gold.tool label --pair bop_2021h1__2021h2 --second --who Eman
```
Each item shows one row (OLD or NEW side) and up to 6 candidate rows from the other version. Type:

| key | meaning |
|---|---|
| `2` | matched to candidate 2 |
| `m <row id>` | matched to a row that is not in the list (paste its id) |
| `r` | removed (OLD row has no successor) |
| `a` | added (NEW row did not exist before) |
| `s 1,3` | split: this OLD row became candidates 1 and 3 |
| `g 2` | merged: this row and others became candidate 2 |
| `u` | unsure after checking the PDF (excluded from kappa) |
| `b` | toggle "bad extraction" (garbled row), then still give a label |
| `q` | save and quit (you can resume later, progress is kept) |

Reminders from the guideline: renumbering or moving to another page is still `matched`; a different card tier,
account type or customer group is a **different** service. For garbled NBP rows: label what the row *mostly*
contains and press `b`; use `u` only if the PDF does not settle it.

### Step B: change labels (per pair, about 5–8 minutes)
```bash
python -m flow_b.gold.tool changes --pair bop_2021h1__2021h2 --second --who Eman
```
Each unit shows the OLD row and the NEW row (or "(none)" for an added/removed row). Enter every change, one per line:
```
<operation> <impact>[+secondary] [column]
```
then an **empty line** to finish the unit. An empty line straight away means "no change".

Examples:
```
cell_edit V c3          the charge in column c3 changed from Rs 500 to Rs 750
cell_edit V+S c3        Rs 2,800 per annum -> Rs 250 per month (yearly cost went up, period changed)
cell_edit C c3          "waived for balance >= Rs 100k" was added
row_add A               a new row for a new customer group
row_remove A            a service row is gone
row_move N              same row, only moved / renumbered
footnote_change N       a note moved, wording unchanged
```
Impact in one line: **N** no meaning change, **V** the number changed, **C** a condition changed, **A** who or what it
applies to changed, **S** period / unit / basis / tax inclusion changed. Ties: V > S > C > A > N.
Kappa compares the **first** change of each unit, so enter the most important change first.

Operations: `cell_edit row_add row_remove row_rename row_move row_split row_merge col_add col_remove col_rename
col_split footnote_change header_change table_add table_remove`.

Repeat steps A and B for `nbp_2026h1__2026h2` and `meezan_2026h2__2027h1`.

### Step C: commit and push (only your three pairs' copies)
```bash
git add flow_b/gold/alignments/bop_2021h1__2021h2.second.json    flow_b/gold/changes/bop_2021h1__2021h2.second.json \
        flow_b/gold/alignments/nbp_2026h1__2026h2.second.json    flow_b/gold/changes/nbp_2026h1__2026h2.second.json \
        flow_b/gold/alignments/meezan_2026h2__2027h1.second.json flow_b/gold/changes/meezan_2026h2__2027h1.second.json
git commit -m "added second labels for bop nbp meezan pairs"
git pull --rebase && git push
```
Commit with your own GitHub account. Then message Ali "second labels pushed". Ali runs
`python -m flow_b.gold.tool kappa` (writes `flow_b/gold/kappa.json`) and puts the number on the dashboard.

---

## 3. Task 2: review my changes to shared files (about 10 minutes)

All are on `main` now. Please look at each and tell me if you want anything changed.

| File | Change | Commit |
|---|---|---|
| `dashboard/lib/types.ts` | `E3Result.detection[].method` also allows `"structural_gold_alignment"`: the structural differ run on the gold alignment, a diagnostic row that shows alignment errors are the bottleneck. One line, no other interface touched. | `c2f97ec` |
| `AI_USAGE.md` | only my own row: corrected the sentence about second labelling (it is prepared, not done yet). | `49511c4` |
| `dashboard/data/{e2,e3,census,perf_b,errors_b}.json` | regenerated from real runs (my files, but they feed your `/performance` and `/errors` pages). | `21f2bfe` |

Checks I ran before pushing: `pytest -q` (249 passed, 5 skipped), `cd dashboard && npm run check && npm run build`
(clean, all pages prerender). If you deploy the dashboard, please rebuild so `/alignment`, `/performance` and
`/errors` show the new numbers.

### For the report / viva (if you write the shared results section)
- Every Flow B number comes from a script in `flow_b/` (`eval_e2`, `eval_e3`, `census`, `report_b`); the LLM calls
  are logged in `data/flow_b/llm_calls.jsonl` (159 tie-breaks, 78 impact calls, all schema-valid).
- Runtime models: Qwen3-8B via Ollama on a laptop CPU (median 52 s per tie-break, 29 s per impact call, cost 0).
- Limits to state: gold main labels are AI pre-labels checked by Ali; 99 extra changes are AI-only and used for
  impact typing only; kappa pending until the second labels are in; no API row; no column-level gold; extraction
  limits on NBP (scan) and Meezan import/export pages carry into alignment recall.

Questions: ask Ali, but after you have finished labelling.
