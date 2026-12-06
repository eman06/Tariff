# Gold pages — checklist for the human check

All 60 pages in `gold/pages/` are AI drafts (`verified: false`). They become gold only when a team
member checks each page against the image and runs `python -m flow_a.gold verify <key> --who "<name>"`
(GUIDELINES.md rule 11). This list says where to spend that time.

## What has already been checked by machine (AI-assisted re-check)

| Check | Pages | Result |
|---|---|---|
| Every word of every cell appears, in order, in the PDF text layer | 38 digital (Alfalah, Meezan) | 0 wrong words. 7 cells not found, all checked on the image: the text is printed, but the PDF text layer drops it (see "Text the parsers cannot see" below) |
| Every number printed inside a table appears in some gold cell | 38 digital | 0 missed. Uncovered numbers are page numbers, dates, or footnotes outside the ruled area (rule 3) |
| Every number in every cell appears in a fresh OCR (RapidOCR, 200 dpi) or the PDF's own OCR layer | 22 scanned (NBP) | 0 wrong numbers. 3 cells not found, all checked on the image and correct (OCR misread `50,000` and `No.112/2016`) |

So what you need to check is the **structure** (is each row/cell where the table draws it?) and the
judgment calls below, not typing every value.

## Per page

**Quick confirm** = open the page in `gold/review.html`, compare row count and cell boundaries with the
image, then verify. Roughly 1–2 minutes each.

### Look at a specific spot first

| Page | What to check |
|---|---|
| alfalah_2025h2_p038 | GL codes beside a)–d) of "Basic Card Replacement Fee" are offset; the draft assigns them to a), c), d). Is that the right reading? |
| alfalah_2025h2_p017 | GL Account column has no row rules; each code was assigned to the row it sits beside. |
| alfalah_2025h2_p010 | The printed savings table is itself misaligned by one row; the gold follows the print. Agree? |
| alfalah_2025h1_add_feb_p001 | Struck-through old fees are transcribed as printed (rule 8). |
| meezan_2025h2_p006 | 59 slab rows rebuilt from the image (prefill had merged rows). Spot-check 3–4 rows in the 12.5M–17.5M range. |
| meezan_2025h2_p015, p016 | Some multi-label items were split one row per label (rule 4). Agree with the split? |
| nbp_2026h2_p004, p005 | **Team decision:** Urdu description cells are empty (X3). Either an Urdu reader fills them, or score these pages on the English table only. Don't verify until decided. |
| nbp_2026h2_p016, p021, p022 | Very small print. Numbers already match OCR; check the wording of the small cells (17.30/17.31, 17.36/17.37, the nested late/early-payment grids). |
| nbp_2026h2_p031 | (b)/(c) values split one row per label (rule 4). |

### Quick confirm only

alfalah_2025h1_add_mar_p001 · alfalah_2025h2_p003 · p004 · p005 · p006 · p007 · p021 · p025 · p029 · p034 · p037 · p040 · p044 · p053 · p055 · p056 · p066 · p068
meezan_2025h2_p002 · p005 · p012 · p013 · p017 · meezan_2027h1_changes_p001 · p002
nbp_2026h2_p007 · p008 · p013 · p014 · p018 · p020 · p024 · p027 · p028 · p029 · p030 · p032

Dev pages (not scored; verify if time allows): alfalah_2025h2_p015 · p028 · meezan_2025h2_p003 · p008 · p009 · p018 · nbp_2026h2_p010 · p017 · p019 · p034

## Text the parsers cannot see (useful for the E1 error analysis)

These cells are printed on the page but missing from the PDF text layer, so any text-layer parser
will miss them. The gold is right; a parser miss here is a text-layer problem, not a parser bug.

- alfalah_2025h2_p007: the whole "5. Issuance, Retrieval, etc. of Statements/Certificates/Documents" row
- alfalah_2025h2_p017: "Confirmation" in row 1.c)
- alfalah_2025h2_p025: the "P" of "Property Valuation Charges"
- alfalah_2025h2_p034, p037, p040: parts of "will be first converted into US Dollars" in Foreign Transactions
- alfalah_2025h2_p028 (dev): "first" / "fifth" in Termination Charges a) and e)
- Ligatures: many Alfalah words ("ﬂat", "Proﬁt", "Inﬁnite", "Veriﬁcation") are single ligature glyphs in
  the text layer; compare after Unicode NFKC normalisation or they look like misses.

## After checking

```
python -m flow_a.gold verify <page_key> [<page_key> ...] --who "Your Name"
python -m flow_a.eval_e1
```
