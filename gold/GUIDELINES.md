# Gold tables: annotation guidelines (E1)

Written before any page was labelled; apply them the same way to every page.

## What counts as a table
1. A table is a block whose cells are separated by ruling lines **or** consistently aligned columns.
2. A table printed inside a cell of another table (e.g. a tenure × rate grid inside "Service Fee") is a
   **separate table**; the outer cell keeps only its own text.
3. Running page headers/footers, page numbers, logos, document titles and section headings printed
   **outside** the ruled area are not cells.

## Cells
4. Rows: if the table draws horizontal rules, each ruled row is one row and items listed inside it stay in
   one cell. If it draws no horizontal rules, each aligned line item (label with its own value) is a row.
5. Merged cells: the text goes in the top-left position; the positions it covers are `""`.
6. Copy text exactly as printed, in reading order, joined with single spaces: keep "Rs.", "/-", "%",
   "p.a", "(Flat)", "+ FED", asterisks and enumeration prefixes ("ii)", "1.a)", "a)") with the label.
7. A word split across lines with a hyphen is joined only when the hyphen is a line-break artefact
   ("Jan-" + "Jun’" → "Jan-Jun’"); printed hyphens stay ("which- ever" stays if printed so).
8. Struck-through text is transcribed as printed and mentioned in `notes`.
9. Empty printed cells are `""`. Unreadable text: `[illegible]`.

## Process
10. Open `gold/img/<page>.png` next to `gold/pages/<page>.json` and correct the pre-filled grid.
11. Labels drafted by an AI assistant carry `"draft": true` and `"annotator": "AI draft: …"`. They are
    **not** gold until a team member checks every cell against the image, then sets
    `"verified": true`, `"draft": false` and their own name in `"annotator"` (keep the draft note in `notes`).
12. Two members independently check the same 20% of pages; report Cohen's kappa on cell agreement.
