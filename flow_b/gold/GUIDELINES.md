# Flow B gold labelling guideline (alignment + changes)

Written before any labelling. If a rule changes during labelling, add it under "Changes to this guideline" with the
date and re-check items labelled before the change.

## 0. What is labelled, and from what
- Unit: a **row** produced by `flow_b/rows.py` from the PyMuPDF canonical tables (`data/canonical/<doc>.pymupdf.json`).
  Every row has a stable id `<doc>:p<page>:t<k>:r<row>` (and `.k` for split sub-items) and a label path
  `section › service › sub-service › condition`.
- Always check the **PDF page**, not only the extracted text. If the extracted row is garbage (two services glued
  together, a fragment), still label what the row *mostly* contains and tick `bad_extraction: true`.
- Labels are made without looking at what any system predicted. The templates list candidates in random order
  and never mark the system's choice.
  Exception (see "Changes to this guideline"): the main labeller checked AI pre-labels; the second labeller did not.
- Dev pair (`alfalah_2025h1__2025h2`) is for tuning prompts and thresholds. Test pairs are everything else in
  `flow_b/pairs.json`. Never copy test examples into prompts or few-shot files.

## 1. Alignment labels (`flow_b/gold/alignments/<pair>.json`)
For each sampled **old** row, decide what it became in the new version:

| label | meaning |
|---|---|
| `matched` | the same service for the same customer group exists in the new version (the charge or wording may differ). Give its `new` id. |
| `removed` | the service is gone from the new version. |
| `split` | the old row became two or more new rows (e.g. one fee now has separate rows per card type). Give all `new` ids. |
| `merged` | this old row and other old rows became one new row. Give the `new` id. |

For each sampled **new** row: `matched` (give `old` id), `added` (did not exist before), `split` / `merged` as above.

Decision rules:
1. *Same service* means a customer would call it the same thing: "SMS Alert Charges" ≈ "SMS Alerts Service".
   A different card tier, account type or customer group is a **different** service (Platinum ≠ Gold).
2. Renumbering ("5.a)" → "6.a)") and moving to another table/page do not matter: still `matched`.
3. A renamed scheme with the same role (e.g. "IERF / ILTFF / IFRE" → "EXIM / SBP refinance") is `matched` only if
   the PDF makes clear it is the successor (same position, same charge structure). Otherwise `removed` + `added`.
4. If the right partner is not among the listed candidates, search the new rows file and paste the id.
5. Unsure after checking the PDF → `unsure: true`; these are excluded from scoring and listed in the report.

## 2. Change labels (`flow_b/gold/changes/<pair>.json`)
For every gold alignment item (row pair, added row, removed row) list **all** changes, or `[]` if nothing changed.
Each change has `operation`, `impact`, optional `secondary`, `column`, `old`, `new`.

### Operation
`cell_edit` · `row_add` · `row_remove` · `row_rename` · `row_move` · `row_split` · `row_merge` · `col_add` ·
`col_remove` · `col_rename` · `col_split` · `footnote_change` · `header_change` · `table_add` · `table_remove`.
`header_change` = a column header or the unit stated in a header changed (e.g. "Charges (Rs.)" → "Charges (Rs., excl. FED)").
`table_add` / `table_remove` = a whole table appeared or disappeared; one change for the table, nothing per row.
A row that is matched and whose charge changed gets one `cell_edit` per changed column.

### Impact (one main label; add `secondary` only when a second effect is clearly present)
| | meaning | real examples |
|---|---|---|
| **N** | no change in meaning: formatting, "Rs." ↔ "PKR", "/-", reordering, synonyms, renumbering | "Rs. 1,000/-" → "PKR 1,000" |
| **V** | the amount or rate changed, or the number in an existing minimum / maximum changed (the customer pays a different number) | "Rs. 500" → "Rs. 750"; "Rs. 500 (flat)" → "Free" |
| **C** | a condition changed: when / under which circumstances it applies (waivers, thresholds, time limits, eligibility tests, a minimum / maximum added or removed, "whichever is higher" ↔ "lower") | "waived for balance ≥ Rs 100k" added |
| **A** | applicability changed: who or what it applies to (customer group, account, product, card type, channel such as branch / internet / mobile), including a charge row for a new group or a whole new service, and a removed one | biometric ATM withdrawal: a new row for **non-cardholders** → `row_add`, **A** |
| **S** | scope or basis changed: period, unit, calculation base, currency, tax inclusion (e.g. "inclusive of FED" ↔ "exclusive of FED"), what one charge covers | Kafalah fee "5% of initial investment" → "5% … divided by the number of years" → **S** |

Period changes: compare the yearly cost. "Rs 2,800 per annum" → "Rs 250 per month" is 2,800 → 3,000 a year:
main **V** (+7.1 %), secondary **S**. If the yearly cost is the same, the label is **S** only.

Minimum / maximum: "min Rs 500" → "min Rs 600" is **V**; "Rs 500" → "Rs 500, min Rs 200" (a minimum added) is **C**.

Eligibility vs applicability: a new customer group, account type or channel that gets its own charge row is **A**;
a qualifying test on the same row ("salary account holders only", "balance ≥ Rs 100k") is **C**.

Ties: V beats S beats C beats A beats N when choosing the *main* label for one cell; put the other in `secondary`. Scoring uses the main label.
The proposal (Table 19) writes the SMS case as "S + V"; under this rule it is main **V**, secondary **S**.

### What counts as one change
- One changed cell = one change. One added/removed row = one change (not one per cell).
- A column added to a table = one `col_add` change for the table, plus nothing per row.
- Text that only moved from one row to another (a footnote that moved) = `footnote_change`, impact **N** unless the
  wording changed.

## 3. Double labelling and agreement
- 20 % of the alignment items and 20 % of the changes of each test pair are labelled a second time by another member
  (Umaima or Eman), without seeing the first labels: `python -m flow_b.gold.tool second --pair <id>`.
- `python -m flow_b.gold.tool kappa` reports Cohen's kappa for alignment labels and for impact labels. Target ≥ 0.7.
  Disagreements are discussed and the agreed label goes into the main file; the kappa reported is the one **before**
  discussion.

## 4. Size
At least 300 gold row pairs over the pairs, and at least 150 gold changes. Spread the sample over all pairs.

## Changes to this guideline
- 2026-11-29, before labelling (1 Meezan alignment item existed; no change labels): aligned with proposal §13.6 Table 20.
  Min/max split between V and C; eligibility under C vs A; tax inclusion under S; channel under A;
  added `header_change`, `table_add`, `table_remove`; stated that the main label is the one scored.
- 2026-11-29: main labels are AI pre-labels checked by the labeller. Claude (Anthropic) wrote a first answer for every
  sampled item (`flow_b/gold/ai_prelabels.md`); Ali checked each one against the PDF and corrected it in that file;
  `python -m flow_b.gold.tool apply-review` imports the result. Each gold item keeps the AI answer (`ai_prelabel`) and an
  `edited` flag. The pipeline's own models (rules, Qwen3-8B, Gemini) were never shown. Second-labeller copies are blind:
  no AI answer and no first label. Threat: anchoring on the AI answer can inflate agreement with it; the edit rate and the
  blind kappa are reported.
- 2026-11-29: of the 41 items the AI had marked unsure, 34 were given the AI's best guess at the labeller's request
  (found by searching the whole other document where the right row was not among the candidates). These were not checked
  against the PDF; they carry `ai_best_guess: true` and should be reported separately or excluded in a robustness check.
  7 unreadable NBP fragments stay unsure and are excluded from scoring.
- 2026-11-29: extra changed-rows sample, to reach 150 changes. Old rows outside the gold sample whose closest new row
  (plain string similarity, not the aligner) has near-identical text but different values; 91 row pairs with 99 changes,
  labelled by Claude only (not checked by the labeller). Stored in the change files with `sample: changed_rows` and
  `ai_only: true`. Used only for impact typing (E3 impact macro-F1, confusion matrix); excluded from E3 detection and
  from the census, because rows chosen for having changed would inflate recall and prevalence. NBP gave none: its
  candidates were OCR noise. The sample leans towards V changes.
- 2026-12-06: completed blind second labelling for `alfalah_2025h2__2026h1`, `alfalah_2026h1__2026h2`, and `meezan_2025h2__2026h1` from the blind copies.
