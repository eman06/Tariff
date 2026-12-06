# Flow B guide for Umaima

From Ali (Flow B). Flow B is finished and merged into `main`. One task is left that I cannot do myself: the blind
second labelling that gives us Cohen's kappa. I have split it between you and Eman. This guide has your share, plus
what changed in Flow B that touches Flow C.

**Your time:** about 30–40 minutes. **Deadline:** before the demo (~11 Dec), sooner is better so kappa is on the page.

---

## 1. Where Flow B stands

| Item | Status |
|---|---|
| 7 version pairs (1 dev, 6 test) | done |
| Gold: 293 row-pair items, 169 changes | done (AI pre-labels checked by Ali against the PDFs) |
| E2, E3, RQ1 census, perf_b, errors_b | done, generated from real runs, on `/alignment` |
| **Kappa (20 % labelled a second time, blind)** | **waiting for you and Eman** |

Headline numbers (test pairs only): alignment row F1 67 % (Hungarian), the local LLM tie-break does not improve it;
change detection F1 27 % text diff vs 19 % structural, 67 % structural on gold alignment (alignment is the bottleneck);
impact macro-F1 47 % Qwen3 few-shot vs 36 % rules; RQ1: 63 % of V/C/A/S changes (95 % CI 48–76 %) are structural or
mis-attributed by the text diff.

---

## 2. Your task: second labelling of 3 pairs

| Pair | Alignment items | Change units |
|---|---|---|
| `alfalah_2025h2__2026h1` | 10 | 10 |
| `alfalah_2026h1__2026h2` | 10 | 10 |
| `meezan_2025h2__2026h1` | 10 | 10 |

(Eman does `bop_2021h1__2021h2`, `nbp_2026h1__2026h2`, `meezan_2026h2__2027h1`.)

### Rules that make the kappa valid
1. **Label blind.** Do not open the main gold files (`flow_b/gold/alignments/<pair>.json`, `flow_b/gold/changes/<pair>.json`),
   `flow_b/gold/ai_prelabels.md`, or Ali's results while labelling. Your copies (`<pair>.second.json`) have no
   first labels and no AI answers in them on purpose.
2. **No AI help.** Do not ask ChatGPT, Claude or any model what the label should be. The point is to measure how
   much two humans agree.
3. **Follow the guideline.** Read [`flow_b/gold/GUIDELINES.md`](../gold/GUIDELINES.md) sections 1 and 2 first (10 minutes).
4. Do not discuss your labels with Ali or Eman until `kappa` has been run.

### Setup (once)
```bash
cd Tariff
git checkout main && git pull
.venv\Scripts\activate            # or: python -m venv .venv && .venv\Scripts\activate && pip install -r requirements.txt
set PYTHONIOENCODING=utf-8        # so the "›" in label paths prints correctly in the Windows terminal
```
You do **not** need to re-run the PDF extraction: the row text is stored in your copies. If you have the PDFs in
`data/raw/`, keep them open: the guideline says to check the PDF page when the text is unclear (each item shows its page).

### Step A: alignment labels (per pair, about 5 minutes)
```bash
python -m flow_b.gold.tool label --pair alfalah_2025h2__2026h1 --second --who Umaima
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
| `u` | unsure after checking (excluded from kappa) |
| `b` | toggle "bad extraction" (garbled row), then still give a label |
| `q` | save and quit (you can resume later, progress is kept) |

Reminders from the guideline: renumbering or moving to another page is still `matched`; a different card tier,
account type or customer group is a **different** service.

### Step B: change labels (per pair, about 5–8 minutes)
```bash
python -m flow_b.gold.tool changes --pair alfalah_2025h2__2026h1 --second --who Umaima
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

Repeat steps A and B for `alfalah_2026h1__2026h2` and `meezan_2025h2__2026h1`.

### Step C: commit and push (only your three pairs' copies)
```bash
git add flow_b/gold/alignments/alfalah_2025h2__2026h1.second.json flow_b/gold/changes/alfalah_2025h2__2026h1.second.json \
        flow_b/gold/alignments/alfalah_2026h1__2026h2.second.json flow_b/gold/changes/alfalah_2026h1__2026h2.second.json \
        flow_b/gold/alignments/meezan_2025h2__2026h1.second.json  flow_b/gold/changes/meezan_2025h2__2026h1.second.json
git commit -m "added second labels for alfalah and meezan pairs"
git pull --rebase && git push
```
Commit with your own GitHub account. Then message Ali "second labels pushed". Ali runs
`python -m flow_b.gold.tool kappa` (writes `flow_b/gold/kappa.json`) and puts the number on the dashboard.

Add one line to your row in `AI_USAGE.md` only if you used any AI tool for this task (you should not have).

---

## 3. What changed in Flow B that touches Flow C

**Nothing you consume changed shape.** `ChangeRecord` (mirrored in `flow_c/contracts.py`) and the file names are the
same, so your experiment results stay valid. For reference:

- Condition P reads `data/flow_b/changes/<pair>.structural.<impact>.json`; B2 reads `<pair>.text_diff.json`.
  `data/` is not in git, so if you need them on a fresh machine, regenerate them:
  ```bash
  python -m flow_b.align --all --method hungarian
  python -m flow_b.changes --all --impact rules            # fast; the variant used so far
  python -m flow_b.textdiff --all
  ```
- Optional, if you want condition P with the better impact labels: `--impact local_fewshot` uses Qwen3-8B
  (47 % vs 36 % macro-F1 on gold changes). It needs `ollama serve` with `qwen3:8b` and takes hours on a laptop CPU,
  because every record the rules cannot decide goes to the model. If you use it, report which variant P used.
- Flow B's LLM client (`flow_b/models.py`) now caches valid answers in `data/flow_b/llm_cache.jsonl`, so re-runs give
  identical answers. Set `FLOW_B_NO_CACHE=1` to force fresh calls.
- If Ollama fails with "memory layout cannot be allocated" on a 16–24 GB laptop: close Chrome / WSL, start Ollama with
  `OLLAMA_CONTEXT_LENGTH=2048`, and preload the model once with `use_mmap`:
  ```bash
  curl http://localhost:11434/api/generate -d "{\"model\":\"qwen3:8b\",\"prompt\":\"hi\",\"stream\":false,\"keep_alive\":\"4h\",\"options\":{\"num_predict\":3,\"use_mmap\":true}}"
  ```

Questions: ask Ali, but after you have finished labelling.
