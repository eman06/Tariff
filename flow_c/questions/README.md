# Flow C question set (E5, RQ2, RQ3)

`qa_test.json` and `qa_dev.json` are lists of `QAQuestion` (`flow_c/contracts.py`). They are **drafts**: every item
has `draft: true` and `annotator: "auto-generated from extracted tables, unchecked"`. Nothing computed on them may be
reported as a result until the checks below are done; the dashboard labels such results "draft labels".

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
