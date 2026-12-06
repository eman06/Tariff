# Flow C question set (E5, RQ2, RQ3)

`qa_test.json` and `qa_dev.json` are lists of `QAQuestion` (`flow_c/contracts.py`). **The test set is checked**: every
one of its 71 questions was checked against the PDF by a person (`draft: false`, `annotator: "Umaima, checked against
PDF"`); 27 questions were dropped and are kept, with the reason for each, in `qa_test_dropped.json`. The dev set
(`qa_dev.json`, prompt work only, never reported) is still the generated draft.

## Checking results (December 2026)

| | control | text_visible | structure_only | total |
|---|---|---|---|---|
| generated (`build.py` 96 + `add_structure.py` 2) | 50 | 42 | 6 | 98 |
| dropped after checking | 15 | 12 | 0 | 27 |
| **final test set** | **35** | **30** | **6** | **71** |

(Type corrections made while checking move items between columns: the final column counts are the checked labels.)

- **Kappa (protocol steps 1–3).** 25-question sample (`check_sample.json`: 20% of control and text_visible drawn with
  `random.Random(7)` per qtype, plus all 6 structure_only items), checked independently by Umaima and Ali Mazhar
  (`check_umaima.json`, `check_ali.json`; Ali's sheet had no generator qtype, `gold_changed` or template). Before any
  discussion: **qtype κ = 0.59** (19/25 = 76% agreement, below the 0.7 target); **keep κ = 0.00** with 80% agreement:
  one checker kept every item, so kappa cannot rise above 0 whatever the overlap (`kappa.json`,
  `python -m flow_c.questions.kappa`).
- **Settling (step 4).** The 10 disagreements were settled after kappa (`check_resolutions.json`): 5 new-row questions
  are structure_only under the definition above (Premium Infinite Metal Card ×4, Alfa Pro); 5 were dropped. Three
  agreed items were then revisited: `:097` relabelled structure_only (no matched old cell, same row as `:098`) and the
  two cash-deposit items `:025`/`:041` dropped for the glued row.
- **The rest (step 5).** The other 73 questions were checked by Umaima alone (`check_umaima_rest.json`,
  `check_resolutions_rest.json`); on review two type slips were corrected (`:005`, `:030` → text_visible) and two
  membership-criteria items dropped for consistency with the sample.
- **Why 27 were dropped:** 9 use Alfalah 2025H1's glued cash-deposit-machine row (all slabs in one cell under a wrong
  header), 7 have a garbled or ambiguous row or label, 6 a truncated cell or row label, 4 are membership criteria
  rather than charges, 1 has a wrong column header. Dropping the cash-deposit rows removes **every** question on the
  1 February 2025 Alfalah addendum, so the final set has no addendum questions.
- **Applied by** `python -m flow_c.questions.apply_checks` (run by the checker; it alone sets `draft: false`).
- Evidence pages for checking come from `python -m flow_c.questions.evidence` (the PDF page of every gold cell).

## Parser test set (`parser_test.json`)

The 65 parser questions, their first labels and the regex patterns were drafted together, so the regex baseline was
suspected of being inflated. Eman re-labelled the set blind from the question text alone (`parser_test_blind.json`,
`python -m flow_c.questions.parser_relabel`): **58/65 agreed fully** with the old labels. Of the 7 differences, 6 kept
the old label (4 service wordings, where the parser's convention is a short noun phrase; 3 date questions where the
blind sheet's instructions had left out two rules of `dates.py`) and pt058 kept Eman's label (1–31 January 2027;
`dates.py` resolves "from January 2027" asked in November 2026 to 1 January only, so every method misses that item).
The labels were therefore confirmed rather than corrected: the regex baseline still scores high because the questions
were written with its patterns, not because of label errors.

## How they were made

```bash
python -m flow_a.download                          # Bank of Punjab is a manual download and is not used
python -m flow_a.run_extraction --parsers pymupdf
python -m flow_c.questions.build                   # writes qa_test.json, qa_dev.json, summary.json
```

`build.py` is deterministic (seed 4009, "today" = 2026-11-28). Cells come from `flow_c.index.build_cells("canonical")`,
so every gold cell id (`<doc>:p<page>:t<k>:r<row>:c<col>`) is a cell the retriever indexes. Two consecutive versions of a
family are compared cell by cell; a cell is matched only when its key (label path without numbering + column header)
occurs exactly once in each version. Values are compared with `parse_value`, never as strings.

| qtype | rule |
|---|---|
| `text_visible` | the matched cell's parsed charge changed (amount, rate, min/max, rule, period, unit) |
| `control` | the cell text is identical in both versions (formatting-only differences also qualify) |
| `structure_only` | the cell text is unchanged but the change shows only in structure: label condition changed, footnote changed, column header changed, row split, or a new row under a service present in both versions |

Date-sensitive items use the real Bank Alfalah addenda (1 Feb and 17 Mar 2025: "existing" vs "proposed" column; the
old-date question is kept only when the base 2025H1 cell states the same amount) and Meezan's published list of changes
for Jan–Jun 2027 (`meezan_2027h1_changes`, upcoming). Undated questions about Meezan's upcoming version are asked on
2026-11-28, so the gold answer is the value still in force (Jul–Dec 2026).

`summary.json` lists the counts actually generated (per split, qtype, template, pair and rule) and which items use the
alternative "natural" phrasing. About 30% of items use it; those phrasings come from a second set of templates chosen
by the seeded generator, **not** from a person, so `rewritten_by_hand` is `false` everywhere.

### Field meanings
- `qid` = `<split>:<pair>:<n>`; the pair (e.g. `alfalah_2025h2__2026h1`) tells experiment.py which change records apply.
- `gold_version`: the document in force on the asked date (value templates) or the newer document (change templates).
  For Meezan's change list the revised value is cited from the list itself, so `gold_version` is `meezan_2027h1_changes`.
- `gold_cells`: the cell(s) that state the answer; for change templates both the old and the new cell.
- `gold_changed`: whether this row's charge differs between the two versions of the pair (always `false` for controls).
  Value questions are scored on the value; `gold_changed` is used there only for the RQ3 false-change rate.

### What the data allowed (honest limits)
- `structure_only` is far below the target of 50: with unambiguous one-to-one matching on PyMuPDF output only a
  handful of real structure-only changes exist (see `summary.json`). Header detection on these PDFs is noisy, so the
  column-header rule found only false positives and was tightened until none remained; no footnote change, row split or
  label-condition change survived the uniqueness filter.
- Flow B's gold added only **2** more (`add_structure.py`, report in `add_structure_report.json`), so the test set has
  **6** structure_only items, not 50, and H2 cannot be tested on it. Of the 16 gold changes the RQ1 census counts as
  structural, one (the new "Alfa Pro" subscription row in Alfalah Jan–Jun 2026) fits the structure_only definition and
  is retrievable. The other 15: 4 repeat a row pair already counted; 4 are Claude's best guesses on items Flow B's
  labeller left unsure and did not check; 3 involve rows not in the PyMuPDF index (Meezan `x0` text rows); 2 are
  period/unit edits that change the cell text (text_visible under the rule above); 1 is a removed row with no cell in
  the new version; 1 (the Home Finance processing-fee row) is too garbled for build.py's label filter. Ali's extra
  "changed_rows" sample was not used (unchecked labels); even with it, about 4 more moved rows would qualify, and
  moved rows are not in the structure_only definition.
- NBP has no tables PyMuPDF can read (scanned), and `meezan_2025h2` is no longer on Meezan's site, so the NBP pair and
  `meezan_2025h2__2026h1` contribute nothing. `meezan_2026h1__2026h2` is used even though it is not one of Flow B's pairs.
- Dev questions come only from the dev pair `alfalah_2025h1__2025h2`; test questions never reuse a dev gold cell.
- Labels and values are copied from the extraction, so glued rows and truncated cells show up in some questions.
  Checking (below) fixes or drops them.

## Labelling protocol (two members, Cohen's kappa)

1. **Sample.** Draw 20% of `qa_test.json` stratified by qtype with a fixed seed, e.g.
   `random.Random(7).sample(...)` per qtype, and the same 20% for both checkers. Record the qids in
   `flow_c/questions/check_sample.json`.
2. **Check independently.** Each member (Umaima and one of Eman/Ali), without seeing the other's answers, opens the PDF
   page of every gold cell and records per item, in `check_<name>.json`:
   - `qtype` they would assign (`structure_only` / `text_visible` / `control`) — this is the label kappa is computed on;
   - `value_ok` (the gold value is what the PDF says for the asked date), `version_ok`, `cells_ok`;
   - `keep` (`true` / `false`) and a one-line `comment` (e.g. "row label truncated", "glued row").
3. **Agreement.** Compute Cohen's kappa on the qtype labels and on `keep`:
   `from flow_c.stats import cohen_kappa; cohen_kappa(labels_a, labels_b)`. Target ≥ 0.7. Report the kappa from
   **before** discussion, with the number of items.
4. **Resolve.** Discuss disagreements, write the agreed label into the main file, and for every checked item set
   `draft: false`, `annotator: "<name>, checked against PDF"`; fix `gold_value_text` / `gold_cells` where needed and
   drop items with `keep: false`. If a question was reworded by a person, set `rewritten_by_hand: true`.
5. **The rest.** One member checks the remaining 80% the same way (no second label). Only then is the set called gold.

Do not regenerate with `build.py` after manual checks: it would overwrite them. Re-run only to start over.
