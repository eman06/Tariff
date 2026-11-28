# Flow B gold labels: AI pre-labels to check

Claude wrote the first answer for every item. Check each one against the PDFs in `data/raw/` and
edit the two lines under **your label** where you disagree. Leave the `AI:` line as it is (it is the record of what
the AI said). When you are done run `python -m flow_b.gold.tool apply-review`.

**align** — `3` matched candidate 3 · `2,5` matched two candidates · `s 2,5` split · `g 2,4` merged · `r` removed ·
`a` added · `u` unsure · `m <row id>` matched a row not in the list · put `b ` in front if the row text is garbled.

**changes** — `none`, or changes separated by `;`, each `<op> <impact>[+secondary] [column]`, e.g.
`cell_edit V charge; footnote_change C`. Impacts: N V C A S (main label first: V > S > C > A > N).
For split / merged items, give each partner its own group: `5: row_merge N; cell_edit V c1 | 3: row_merge N`.
Ops: cell_edit row_add row_remove row_rename row_move row_split row_merge col_add col_remove col_rename
col_split footnote_change header_change table_add table_remove.

A `?` anywhere marks low confidence; it is ignored on import. Unsure (`u`) items need no changes line.

## meezan_2026h2__2027h1

### meezan_2026h2__2027h1 #1 · old row · p22
`meezan_2026h2:p22:x0:r5`
> V - Capital Market › (iii) › Note: Charges may be reduced or | charge: waived on case-to-case basis with the approval of Group Head TIBG.

candidates in the new version:
1. p22 `meezan_2027h1:p22:x0:r12` — V - Capital Market › (e) CDC / NCCPL Charges | charge: At actual
2. p22 `meezan_2027h1:p22:x0:r0` — V - Capital Market › (ii) Handling Charges for Registration of shares with the Exchange Policy Department (SBP) in relation to Foreign Direct Investment (FDI) | charge: Rs. 3,000 (Flat) per case
3. p22 `meezan_2027h1:p22:x0:r2` — V - Capital Market › (iii) › Handling Charges for Designation of bank on behalf of applicant in State Bank of Pakistan, pertaining to cases Dividend, IT & Digital Services, Profit and Head Office Expenses, Investment Abroad by Resident and also RFT Agreement R …
4. p22 `meezan_2027h1:p22:x0:r11` — V - Capital Market › (d) Transaction Charges | charge: 0.1% of the market value of shares
5. p22 `meezan_2027h1:p22:x0:r3` — V - Capital Market › (iv) Handling Charges for Corporate Remittances cases required SBP Approval | charge: Rs. 2,000 per case
6. p22 `meezan_2027h1:p22:x0:r5` — V - Capital Market › (iii) › Note: Charges may be reduced or | charge: waived on case-to-case basis with the approval of Group Head TIBG.

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### meezan_2026h2__2027h1 #2 · old row · p15
`meezan_2026h2:p15:x0:r30`
> 1. For Meezan Digital Accounts (MDA) › - No charges on Debit Card issuance: Customer can select any one card from VISA Classic, Mastercard Classic, or PayPak › Card (One | charge: free primary card per account) along with free delivery.

candidates in the new version:
1. p14 `meezan_2027h1:p14:t0:r14` — K - ADC Services › (iv) — Meezan VISA Charge Card — Primary Card | issuance fee free: 12,000 | annual fee free: 12,000
2. p19 `meezan_2027h1:p19:t0:r1` — N – Meezan Plus Account › (ii) — Debit Card Issuance of following Cards will be offered without charges*: Meezan PayPak Debit Card Meezan Visa Silver Debit Card Meezan Master Classic Debit Card Meezan Visa Gold Debit Card | c2: Free Free Free Free
3. p14 `meezan_2027h1:p14:t0:r13` — K - ADC Services › (iii) — Meezan PayPak Debit Card | issuance fee free: 2,500 | annual fee free: 2,500
4. p14 `meezan_2027h1:p14:t0:r9` — K - ADC Services › (ii) — Meezan MasterCard Debit Card — Classic Card | issuance fee free: 3,500 | annual fee free: 3,500
5. p14 `meezan_2027h1:p14:t0:r12` — K - ADC Services › (ii) — Meezan MasterCard Debit Card — FCY Debit Card | issuance fee free: USD 15 | annual fee free: USD 15
6. p16 `meezan_2027h1:p16:x0:r1` — L - Communication Tariff › note | note: - No charges on Debit Card issuance: Customer can select any one card from VISA Classic, VISA Gold, Mastercard Classic, or

AI: align `6` · changes `footnote_change A` · same note moved p15->p16, VISA Gold added (scope); VISA Gold added to the free-card choice; note moved p15->p16

your label:
- align: `6`
- changes: `footnote_change A`

---

### meezan_2026h2__2027h1 #3 · old row · p4
`meezan_2026h2:p4:t0:r41`
> Amount in PKR › 55,000,001 — 57,500,000 | 1st quarter or part thereof: 281,250 | subsequent quarters or part thereof: 140,625

candidates in the new version:
1. p4 `meezan_2027h1:p4:t0:r7` — Amount in PKR › 2,000,001 — 2,500,000 | 1st quarter or part thereof: 11,250 | subsequent quarters or part thereof: 5,625
2. p4 `meezan_2027h1:p4:t0:r57` — Amount in PKR › 95,000,001 — 97,500,000 | 1st quarter or part thereof: 481,250 | subsequent quarters or part thereof: 240,625
3. p4 `meezan_2027h1:p4:t0:r49` — Amount in PKR › 75,000,001 — 77,500,000 | 1st quarter or part thereof: 381,250 | subsequent quarters or part thereof: 190,625
4. p4 `meezan_2027h1:p4:t0:r3` — Amount in PKR › 500,001 — 800,000 | 1st quarter or part thereof: 3,250 | subsequent quarters or part thereof: 1,625
5. p4 `meezan_2027h1:p4:t0:r41` — Amount in PKR › 55,000,001 — 57,500,000 | 1st quarter or part thereof: 281,250 | subsequent quarters or part thereof: 140,625
6. p4 `meezan_2027h1:p4:t0:r11` — Amount in PKR › 4,000,001 — 4,500,000 | 1st quarter or part thereof: 21,250 | subsequent quarters or part thereof: 10,625

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### meezan_2026h2__2027h1 #4 · old row · p8
`meezan_2026h2:p8:t0:r34`
> B - Inland Letter of Credit › From To › 37,500,001 — 40,000,000 | per quarter or part thereof: 310,000 | subsequent quarter or part thereof: 155,000

candidates in the new version:
1. p8 `meezan_2027h1:p8:t0:r34` — B - Inland Letter of Credit › From To › 37,500,001 — 40,000,000 | per quarter or part thereof: 310,000 | subsequent quarter or part thereof: 155,000
2. p8 `meezan_2027h1:p8:t0:r10` — B - Inland Letter of Credit › From To › 3,500,001 — 4,000,000 | per quarter or part thereof: 30,000 | subsequent quarter or part thereof: 15,000
3. p8 `meezan_2027h1:p8:t0:r21` — B - Inland Letter of Credit › From To › 9,000,001 — 9,500,000 | per quarter or part thereof: 74,000 | subsequent quarter or part thereof: 37,000
4. p8 `meezan_2027h1:p8:t0:r30` — B - Inland Letter of Credit › From To › 27,500,001 — 30,000,000 | per quarter or part thereof: 230,000 | subsequent quarter or part thereof: 115,000
5. p8 `meezan_2027h1:p8:t0:r7` — B - Inland Letter of Credit › From To › 2,000,001 — 2,500,000 | per quarter or part thereof: 18,000 | subsequent quarter or part thereof: 9,000
6. p8 `meezan_2027h1:p8:t0:r5` — B - Inland Letter of Credit › From To › 1,000,001 — 1,500,000 | per quarter or part thereof: 10,000 | subsequent quarter or part thereof: 5,000

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2026h2__2027h1 #5 · old row · p11
`meezan_2026h2:p11:t0:r8`
> For SME/Commercial Customers: › 400 — 5,000 | fee pkr actual: 200,000 | fee pkr actual#4: 1,500,000

candidates in the new version:
1. p11 `meezan_2027h1:p11:t0:r3` — For SME/Commercial Customers: › 40 — 200 | fee pkr actual: 20,000 | fee pkr actual#4: 100,000
2. p11 `meezan_2027h1:p11:t0:r8` — For SME/Commercial Customers: › 400 — 5,000 | fee pkr actual: 200,000 | fee pkr actual#4: 1,500,000
3. p11 `meezan_2027h1:p11:t0:r5` — For SME/Commercial Customers: › 100 — 500 | fee pkr actual: 50,000 | fee pkr actual#4: 250,000
4. p11 `meezan_2027h1:p11:t0:r1` — For SME/Commercial Customers: › 10 — 40 | fee pkr actual: 5,000 | fee pkr actual#4: 20,000
5. p11 `meezan_2027h1:p11:t0:r6` — For SME/Commercial Customers: › 150 — 1,000 | fee pkr actual: 75,000 | fee pkr actual#4: 500,000
6. p11 `meezan_2027h1:p11:t0:r10` — For SME/Commercial Customers: › 400 plus — 10,000 plus | fee pkr actual#4: 2,500,000

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### meezan_2026h2__2027h1 #6 · old row · p13
`meezan_2026h2:p13:t0:r17`
> cases › (v) — Issuance of Duplicate Pay order | c2: Rs.300/- (Flat) per instrument

candidates in the new version:
1. p13 `meezan_2027h1:p13:t0:r12` — cases › (iii) — Instrument Cancellation charges | c2: Rs.375/- (Flat) per PO / CDR / DD
2. p9 `meezan_2027h1:p9:x0:r29` — D - Export › (c) Confirmation, Advising & Maximum - case to case basis › (xvi) Issuance of Financial Instrument | charge: Rs. 100/- per Financial Instrument (F.I)
3. p13 `meezan_2027h1:p13:t0:r13` — cases › (iv) — Stop Payment charges: (a) Pay order / CDR (b) Demand Draft (Local) | c2: Rs.375/- (Flat) per instrument Rs.375/- per instrument Plus Courier charges
4. p13 `meezan_2027h1:p13:t0:r14` — cases › (v) — Issuance of Duplicate Pay order | c2: Rs.300/- (Flat) per instrument
5. p6 `meezan_2027h1:p6:x0:r0` — (iii) Airway bill endorsement / Issuance of Shipping Guarantee | charge: Rs. 2,000/- (Flat)
6. p13 `meezan_2027h1:p13:t0:r11` — cases › (ii) — Pay order Issuance | c2: Free

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #7 · old row · p7
`meezan_2026h2:p7:t0:r33`
> B - Inland Letter of Credit › 35,000,001 — 37,500,000 | per quarter or part thereof: 326,250 | subsequent quarter or part thereof: 163,125

candidates in the new version:
1. p7 `meezan_2027h1:p7:t0:r33` — B - Inland Letter of Credit › 35,000,001 — 37,500,000 | per quarter or part thereof: 326,250 | subsequent quarter or part thereof: 163,125
2. p7 `meezan_2027h1:p7:t0:r19` — B - Inland Letter of Credit › 8,000,001 — 8,500,000 | per quarter or part thereof: 74,250 | subsequent quarter or part thereof: 37,125
3. p7 `meezan_2027h1:p7:t0:r29` — B - Inland Letter of Credit › 25,000,001 — 27,500,000 | per quarter or part thereof: 236,250 | subsequent quarter or part thereof: 118,125
4. p7 `meezan_2027h1:p7:t0:r7` — B - Inland Letter of Credit › 2,000,001 — 2,500,000 | per quarter or part thereof: 20,250 | subsequent quarter or part thereof: 10,125
5. p7 `meezan_2027h1:p7:t0:r11` — B - Inland Letter of Credit › 4,000,001 — 4,500,000 | per quarter or part thereof: 38,250 | subsequent quarter or part thereof: 19,125
6. p7 `meezan_2027h1:p7:t0:r15` — B - Inland Letter of Credit › 6,000,001 — 6,500,000 | per quarter or part thereof: 56,250 | subsequent quarter or part thereof: 28,125

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2026h2__2027h1 #8 · old row · p14
`meezan_2026h2:p14:t0:r1`
> K - ADC Services › (i) — Meezan VISA Debit Card — Classic Card | issuance fee: 3,500 | annual fee: 3,500

candidates in the new version:
1. p14 `meezan_2027h1:p14:t0:r10` — K - ADC Services › (ii) — Meezan MasterCard Debit Card — Titanium Card | issuance fee free: 5,000 | annual fee free: 5,000
2. p14 `meezan_2027h1:p14:t0:r9` — K - ADC Services › (ii) — Meezan MasterCard Debit Card — Classic Card | issuance fee free: 3,500 | annual fee free: 3,500
3. p14 `meezan_2027h1:p14:t0:r13` — K - ADC Services › (iii) — Meezan PayPak Debit Card | issuance fee free: 2,500 | annual fee free: 2,500
4. p14 `meezan_2027h1:p14:t0:r4` — K - ADC Services › Classic Card | issuance fee free: 3,500 | annual fee free: 3,500
5. p14 `meezan_2027h1:p14:t0:r3` — K - ADC Services › Women First Card | issuance fee free: 500 | annual fee free: 3,500
6. p14 `meezan_2027h1:p14:t0:r5` — K - ADC Services › Gold Card | issuance fee free: 4,500 | annual fee free: 4,500

AI: align `4` · changes `none` · VISA Classic, parent label lost; same values; parent label lost in extraction

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #9 · old row · p4
`meezan_2026h2:p4:t0:r28`
> Amount in PKR › 22,500,001 — 25,000,000 | 1st quarter or part thereof: 118,750 | subsequent quarters or part thereof: 59,375

candidates in the new version:
1. p4 `meezan_2027h1:p4:t0:r28` — Amount in PKR › 22,500,001 — 25,000,000 | 1st quarter or part thereof: 118,750 | subsequent quarters or part thereof: 59,375
2. p4 `meezan_2027h1:p4:t0:r32` — Amount in PKR › 32,500,001 — 35,000,000 | 1st quarter or part thereof: 168,750 | subsequent quarters or part thereof: 84,375
3. p4 `meezan_2027h1:p4:t0:r14` — Amount in PKR › 5,500,001 — 6,000,000 | 1st quarter or part thereof: 28,750 | subsequent quarters or part thereof: 14,375
4. p4 `meezan_2027h1:p4:t0:r22` — Amount in PKR › 9,500,001 — 10,000,000 | 1st quarter or part thereof: 48,750 | subsequent quarters or part thereof: 24,375
5. p4 `meezan_2027h1:p4:t0:r6` — Amount in PKR › 1,500,001 — 2,000,000 | 1st quarter or part thereof: 8,750 | subsequent quarters or part thereof: 4,375
6. p4 `meezan_2027h1:p4:t0:r10` — Amount in PKR › 3,500,001 — 4,000,000 | 1st quarter or part thereof: 18,750 | subsequent quarters or part thereof: 9,375

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2026h2__2027h1 #10 · old row · p7
`meezan_2026h2:p7:t0:r55`
> B - Inland Letter of Credit › 90,000,001 — 92,500,000 | per quarter or part thereof: 821,250 | subsequent quarter or part thereof: 410,625

candidates in the new version:
1. p7 `meezan_2027h1:p7:t0:r9` — B - Inland Letter of Credit › 3,000,001 — 3,500,000 | per quarter or part thereof: 29,250 | subsequent quarter or part thereof: 14,625
2. p7 `meezan_2027h1:p7:t0:r21` — B - Inland Letter of Credit › 9,000,001 — 9,500,000 | per quarter or part thereof: 83,250 | subsequent quarter or part thereof: 41,625
3. p7 `meezan_2027h1:p7:t0:r5` — B - Inland Letter of Credit › 1,000,001 — 1,500,000 | per quarter or part thereof: 11,250 | subsequent quarter or part thereof: 5,625
4. p7 `meezan_2027h1:p7:t0:r31` — B - Inland Letter of Credit › 30,000,001 — 32,500,000 | per quarter or part thereof: 281,250 | subsequent quarter or part thereof: 140,625
5. p7 `meezan_2027h1:p7:t0:r13` — B - Inland Letter of Credit › 5,000,001 — 5,500,000 | per quarter or part thereof: 47,250 | subsequent quarter or part thereof: 23,625
6. p7 `meezan_2027h1:p7:t0:r55` — B - Inland Letter of Credit › 90,000,001 — 92,500,000 | per quarter or part thereof: 821,250 | subsequent quarter or part thereof: 410,625

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### meezan_2026h2__2027h1 #11 · old row · p12
`meezan_2026h2:p12:t0:r6`
> cases › Saving A/C / Remunerative Current A/C | non premium free: Free | premium free: Rs.7 per leaf | meezan plus not applicable: Rs.7 per leaf

candidates in the new version:
1. p12 `meezan_2027h1:p12:t0:r6` — cases › Saving A/C / Remunerative Current A/C | non premium free: Free | premium free: Rs.7 per leaf | meezan plus not applicable: Rs.7 per leaf
2. p12 `meezan_2027h1:p12:t0:r2` — cases › Saving A/C / Remunerative Current A/C | non premium free: Rs.25 per leaf | premium free: Free | meezan plus not applicable: Free
3. p12 `meezan_2027h1:p12:t0:r5` — cases › Current A/C | non premium free: Rs.7 per leaf | premium free: Rs.7 per leaf | meezan plus not applicable: Not Applicable
4. p13 `meezan_2027h1:p13:t0:r13` — cases › (iv) — Stop Payment charges: (a) Pay order / CDR (b) Demand Draft (Local) | c2: Rs.375/- (Flat) per instrument Rs.375/- per instrument Plus Courier charges
5. p12 `meezan_2027h1:p12:t0:r4` — cases › Acc. Type | non premium free: Non- Premium | premium free: Premium | meezan plus not applicable: Meezan Plus
6. p19 `meezan_2027h1:p19:t1:r0` — average balance of Rs.200,000 or above**: › Meezan Plus Accounts SMS Alert (all transactions) | c1: Free

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2026h2__2027h1 #12 · old row · p7
`meezan_2026h2:p7:t0:r2`
> B - Inland Letter of Credit › 200,001 — 500,000 | per quarter or part thereof: 3,150 | subsequent quarter or part thereof: 1,575

candidates in the new version:
1. p7 `meezan_2027h1:p7:t0:r7` — B - Inland Letter of Credit › 2,000,001 — 2,500,000 | per quarter or part thereof: 20,250 | subsequent quarter or part thereof: 10,125
2. p7 `meezan_2027h1:p7:t0:r6` — B - Inland Letter of Credit › 1,500,001 — 2,000,000 | per quarter or part thereof: 15,750 | subsequent quarter or part thereof: 7,875
3. p7 `meezan_2027h1:p7:t0:r8` — B - Inland Letter of Credit › 2,500,001 — 3,000,000 | per quarter or part thereof: 24,750 | subsequent quarter or part thereof: 12,375
4. p7 `meezan_2027h1:p7:t0:r2` — B - Inland Letter of Credit › 200,001 — 500,000 | per quarter or part thereof: 3,150 | subsequent quarter or part thereof: 1,575
5. p7 `meezan_2027h1:p7:t0:r5` — B - Inland Letter of Credit › 1,000,001 — 1,500,000 | per quarter or part thereof: 11,250 | subsequent quarter or part thereof: 5,625
6. p7 `meezan_2027h1:p7:t0:r9` — B - Inland Letter of Credit › 3,000,001 — 3,500,000 | per quarter or part thereof: 29,250 | subsequent quarter or part thereof: 14,625

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #13 · old row · p18
`meezan_2026h2:p18:x0:r20`
> c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › 2 Applicable on variable pricing rate only › Note: ›  Monthly Fee of card. Page | 16 | charge: Rs. 3,750 on Meezan Visa Infinite Card will be levied if Premium Customer not maintaining eligibility criteria of said debit

candidates in the new version:
1. p18 `meezan_2027h1:p18:x0:r29` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › 2 Applicable on variable pricing rate only › Note: ›  Monthly Fee of criteria of said debit card. Page | 16 | charge: Rs. 4,150 on Meezan Visa Infinite Card will be …
2. p18 `meezan_2027h1:p18:x0:r27` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › 2 Applicable on variable pricing rate only › Note: ›  Monthly Fee of is no longer "Premium". | charge: Rs. 1,000 on Meezan MasterCard Platinum Card will be levied i …
3. p18 `meezan_2027h1:p18:x0:r28` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › 2 Applicable on variable pricing rate only › Note: ›  Monthly Fee of eligibility criteria of said debit card. | charge: Rs. 2,500 on Meezan MasterCard World Card wi …
4. p18 `meezan_2027h1:p18:x0:r14` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › Processing fee is | charge: waived on the following Consumer Banking products
5. p18 `meezan_2027h1:p18:x0:r23` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › 3. Meezan Solar Financing (Customer maintaining Premium Criteria for last 6 months) ›  Preferential Pricing with  Processing charges waiver  Express Application p …
6. p18 `meezan_2027h1:p18:x0:r16` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › 1. Easy Home ›  Preferential Pricing with  Processing charges waiver 1 | charge: 1% discount on rental rates 2

AI: align `1?` · changes `cell_edit V charge` · text cut; looks like Visa Infinite fee; Visa Infinite monthly fee 3,750 -> 4,150

your label:
- align: `1?`
- changes: `cell_edit V charge`

---

### meezan_2026h2__2027h1 #14 · old row · p11
`meezan_2026h2:p11:t0:r3`
> For SME/Commercial Customers: › 40 — 200 | fee pkr actual: 20,000 | fee pkr actual#4: 100,000

candidates in the new version:
1. p11 `meezan_2027h1:p11:t0:r5` — For SME/Commercial Customers: › 100 — 500 | fee pkr actual: 50,000 | fee pkr actual#4: 250,000
2. p11 `meezan_2027h1:p11:t0:r8` — For SME/Commercial Customers: › 400 — 5,000 | fee pkr actual: 200,000 | fee pkr actual#4: 1,500,000
3. p11 `meezan_2027h1:p11:t0:r2` — For SME/Commercial Customers: › 20 — 80 | fee pkr actual: 10,000 | fee pkr actual#4: 40,000
4. p11 `meezan_2027h1:p11:t0:r3` — For SME/Commercial Customers: › 40 — 200 | fee pkr actual: 20,000 | fee pkr actual#4: 100,000
5. p11 `meezan_2027h1:p11:t0:r1` — For SME/Commercial Customers: › 10 — 40 | fee pkr actual: 5,000 | fee pkr actual#4: 20,000
6. p11 `meezan_2027h1:p11:t0:r4` — For SME/Commercial Customers: › 50 — 300 | fee pkr actual: 25,000 | fee pkr actual#4: 150,000

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #15 · old row · p13
`meezan_2026h2:p13:t0:r4`
> cases › (xvii) — LOCKERS: Key Deposit – Refundable Small Locker Rent Medium Locker Rent Large Locker Rent Locker breaking charges | c2: Rs. 5,000/- one time Rs. 6,000/- per annum Rs. 7,500/- per annum Rs. 9,000/- per annum At actual

candidates in the new version:
1. p15 `meezan_2027h1:p15:t0:r13` — K - ADC Services › (xxx) — E-Commerce Acquiring: Merchant Discount Charges One Time Merchant on-boarding fee Annual Charges | c2: Up to 3% (Negotiable) Up to Rs. 50,000 (Negotiable) Up to Rs. 30,000 (Negotiable)
2. p9 `meezan_2027h1:p9:x0:r27` — D - Export › (c) Confirmation, Advising & Maximum - case to case basis › (xiv) International Courier Charges | charge: At actual, minimum Rs. 8,750/- per 500 grams
3. p22 `meezan_2027h1:p22:x0:r10` — V - Capital Market › (c) Physical Shares Deposit actual | charge: Rs. 0.05 per share plus CDC charges/tax at
4. p13 `meezan_2027h1:p13:t0:r1` — cases › (xvii) — LOCKERS: Key Deposit – Refundable Small Locker Rent Medium Locker Rent Large Locker Rent Locker breaking charges | c2: Rs. 5,000/- one time Rs. 6,000/- per annum Rs. 7,500/- per annum Rs. 9,000/- per annum At actual
5. p21 `meezan_2027h1:p21:t0:r3` — S - Meezan Consumer Ease › (iv) — Other Charges* | c2: At actual
6. p13 `meezan_2027h1:p13:t0:r20` — cases › (b) — TakafulFee | c2: At Actual

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #16 · old row · p4
`meezan_2026h2:p4:t0:r7`
> Amount in PKR › 2,000,001 — 2,500,000 | 1st quarter or part thereof: 11,250 | subsequent quarters or part thereof: 5,625

candidates in the new version:
1. p4 `meezan_2027h1:p4:t0:r37` — Amount in PKR › 45,000,001 — 47,500,000 | 1st quarter or part thereof: 231,250 | subsequent quarters or part thereof: 115,625
2. p4 `meezan_2027h1:p4:t0:r7` — Amount in PKR › 2,000,001 — 2,500,000 | 1st quarter or part thereof: 11,250 | subsequent quarters or part thereof: 5,625
3. p4 `meezan_2027h1:p4:t0:r3` — Amount in PKR › 500,001 — 800,000 | 1st quarter or part thereof: 3,250 | subsequent quarters or part thereof: 1,625
4. p4 `meezan_2027h1:p4:t0:r13` — Amount in PKR › 5,000,001 — 5,500,000 | 1st quarter or part thereof: 26,250 | subsequent quarters or part thereof: 13,125
5. p4 `meezan_2027h1:p4:t0:r29` — Amount in PKR › 25,000,001 — 27,500,000 | 1st quarter or part thereof: 131,250 | subsequent quarters or part thereof: 65,625
6. p4 `meezan_2027h1:p4:t0:r11` — Amount in PKR › 4,000,001 — 4,500,000 | 1st quarter or part thereof: 21,250 | subsequent quarters or part thereof: 10,625

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### meezan_2026h2__2027h1 #17 · old row · p4
`meezan_2026h2:p4:t0:r52`
> Amount in PKR › 82,500,001 — 85,000,000 | 1st quarter or part thereof: 418,750 | subsequent quarters or part thereof: 209,375

candidates in the new version:
1. p4 `meezan_2027h1:p4:t0:r36` — Amount in PKR › 42,500,001 — 45,000,000 | 1st quarter or part thereof: 218,750 | subsequent quarters or part thereof: 109,375
2. p4 `meezan_2027h1:p4:t0:r6` — Amount in PKR › 1,500,001 — 2,000,000 | 1st quarter or part thereof: 8,750 | subsequent quarters or part thereof: 4,375
3. p4 `meezan_2027h1:p4:t0:r52` — Amount in PKR › 82,500,001 — 85,000,000 | 1st quarter or part thereof: 418,750 | subsequent quarters or part thereof: 209,375
4. p4 `meezan_2027h1:p4:t0:r44` — Amount in PKR › 62,500,001 — 65,000,000 | 1st quarter or part thereof: 318,750 | subsequent quarters or part thereof: 159,375
5. p4 `meezan_2027h1:p4:t0:r56` — Amount in PKR › 92,500,001 — 95,000,000 | 1st quarter or part thereof: 468,750 | subsequent quarters or part thereof: 234,375
6. p4 `meezan_2027h1:p4:t0:r10` — Amount in PKR › 3,500,001 — 4,000,000 | 1st quarter or part thereof: 18,750 | subsequent quarters or part thereof: 9,375

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### meezan_2026h2__2027h1 #18 · old row · p13
`meezan_2026h2:p13:t0:r15`
> cases › (iii) — Instrument Cancellation charges | c2: Rs.375/- (Flat) per PO / CDR / DD

candidates in the new version:
1. p22 `meezan_2027h1:p22:x0:r2` — V - Capital Market › (iii) › Handling Charges for Designation of bank on behalf of applicant in State Bank of Pakistan, pertaining to cases Dividend, IT & Digital Services, Profit and Head Office Expenses, Investment Abroad by Resident and also RFT Agreement R …
2. p13 `meezan_2027h1:p13:t0:r13` — cases › (iv) — Stop Payment charges: (a) Pay order / CDR (b) Demand Draft (Local) | c2: Rs.375/- (Flat) per instrument Rs.375/- per instrument Plus Courier charges
3. p13 `meezan_2027h1:p13:t0:r12` — cases › (iii) — Instrument Cancellation charges | c2: Rs.375/- (Flat) per PO / CDR / DD
4. p13 `meezan_2027h1:p13:t0:r14` — cases › (v) — Issuance of Duplicate Pay order | c2: Rs.300/- (Flat) per instrument
5. p16 `meezan_2027h1:p16:x0:r20` — L - Communication Tariff › (i) Courier Charges › (iii) Registered Post within Pakistan | charge: Rs. 35/- per 50 grams.
6. p6 `meezan_2027h1:p6:x0:r20` — (xxi) Financial Instrument Handling Charges | charge: Rs. 100/- per request

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### meezan_2026h2__2027h1 #19 · old row · p20
`meezan_2026h2:p20:x0:r15`
> P - Ijarah › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › P - Ijarah › Fee | charge: Free for Women First Segment

candidates in the new version:
1. p20 `meezan_2027h1:p20:x0:r15` — P - Ijarah › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › P - Ijarah › Fee | charge: Free for Women First Segment
2. p20 `meezan_2027h1:p20:x0:r21` — P - Ijarah › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › (vii) Out station verification distance | charge: Rs. 500/- to Rs.1,000/- depending upon
3. p20 `meezan_2027h1:p20:x0:r16` — P - Ijarah › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › (ii) Commercial New Vehicle (below million) – Upfront Processing Fee | charge: Rs.2.0 Rs. 2,500/- per Car Ijarah Case
4. p20 `meezan_2027h1:p20:x0:r18` — P - Ijarah › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › (iv) Commercial Vehicle Ijarah – Upfront Processing Fees Vehicles) | charge: Rs. 4,300/- per case (Irrespective of No. …
5. p20 `meezan_2027h1:p20:x0:r17` — P - Ijarah › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › (iii) Fleet Ijarah – Upfront Processing Fee Cars) | charge: Rs. 10,000/- per case (Irrespective of No. Of
6. p20 `meezan_2027h1:p20:x0:r20` — P - Ijarah › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › (vi) Old Vehicle Valuation Charges | charge: At actual

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2026h2__2027h1 #20 · old row · p13
`meezan_2026h2:p13:t0:r7`
> cases › (xix) Settlement of 3rd Party Fund Transfer through PRISM (RTGS) › Multiple Credit Transfer - MT 102 | c2: Free*

candidates in the new version:
1. p8 `meezan_2027h1:p8:t0:r0` — B - Inland Letter of Credit › 97,500,001 — Guarantee Amount Range | per quarter or part thereof: Per quarter charges or part thereof | subsequent quarter or part thereof: Subsequent quarter or part thereof
2. p20 `meezan_2027h1:p20:x0:r32` — P - Ijarah › (x) Vehicle Transfer - in favor of 3rd Party Page | 18 | charge: Rs. 1,500/- per case
3. p13 `meezan_2027h1:p13:t0:r11` — cases › (ii) — Pay order Issuance | c2: Free
4. p13 `meezan_2027h1:p13:t0:r4` — cases › (xix) Settlement of 3rd Party Fund Transfer through PRISM (RTGS) › Multiple Credit Transfer - MT 102 | c2: Free*
5. p8 `meezan_2027h1:p8:t0:r9` — B - Inland Letter of Credit › From To › 3,000,001 — 3,500,000 | per quarter or part thereof: 26,000 | subsequent quarter or part thereof: 13,000
6. p13 `meezan_2027h1:p13:t0:r5` — cases › (xix) Settlement of 3rd Party Fund Transfer through PRISM (RTGS) › Single Credit Transfer - MT 103 | c2: Free*

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #21 · old row · p7
`meezan_2026h2:p7:t0:r40`
> B - Inland Letter of Credit › 52,500,001 — 55,000,000 | per quarter or part thereof: 483,750 | subsequent quarter or part thereof: 241,875

candidates in the new version:
1. p7 `meezan_2027h1:p7:t0:r6` — B - Inland Letter of Credit › 1,500,001 — 2,000,000 | per quarter or part thereof: 15,750 | subsequent quarter or part thereof: 7,875
2. p7 `meezan_2027h1:p7:t0:r10` — B - Inland Letter of Credit › 3,500,001 — 4,000,000 | per quarter or part thereof: 33,750 | subsequent quarter or part thereof: 16,875
3. p7 `meezan_2027h1:p7:t0:r14` — B - Inland Letter of Credit › 5,500,001 — 6,000,000 | per quarter or part thereof: 51,750 | subsequent quarter or part thereof: 25,875
4. p7 `meezan_2027h1:p7:t0:r40` — B - Inland Letter of Credit › 52,500,001 — 55,000,000 | per quarter or part thereof: 483,750 | subsequent quarter or part thereof: 241,875
5. p7 `meezan_2027h1:p7:t0:r18` — B - Inland Letter of Credit › 7,500,001 — 8,000,000 | per quarter or part thereof: 69,750 | subsequent quarter or part thereof: 34,875
6. p7 `meezan_2027h1:p7:t0:r56` — B - Inland Letter of Credit › 92,500,001 — 95,000,000 | per quarter or part thereof: 843,750 | subsequent quarter or part thereof: 421,875

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #22 · old row · p4
`meezan_2026h2:p4:t0:r55`
> Amount in PKR › 90,000,001 — 92,500,000 | 1st quarter or part thereof: 456,250 | subsequent quarters or part thereof: 228,125

candidates in the new version:
1. p4 `meezan_2027h1:p4:t0:r21` — Amount in PKR › 9,000,001 — 9,500,000 | 1st quarter or part thereof: 46,250 | subsequent quarters or part thereof: 23,125
2. p4 `meezan_2027h1:p4:t0:r5` — Amount in PKR › 1,000,001 — 1,500,000 | 1st quarter or part thereof: 6,250 | subsequent quarters or part thereof: 3,125
3. p4 `meezan_2027h1:p4:t0:r39` — Amount in PKR › 50,000,001 — 52,500,000 | 1st quarter or part thereof: 256,250 | subsequent quarters or part thereof: 128,125
4. p4 `meezan_2027h1:p4:t0:r55` — Amount in PKR › 90,000,001 — 92,500,000 | 1st quarter or part thereof: 456,250 | subsequent quarters or part thereof: 228,125
5. p4 `meezan_2027h1:p4:t0:r13` — Amount in PKR › 5,000,001 — 5,500,000 | 1st quarter or part thereof: 26,250 | subsequent quarters or part thereof: 13,125
6. p4 `meezan_2027h1:p4:t0:r9` — Amount in PKR › 3,000,001 — 3,500,000 | 1st quarter or part thereof: 16,250 | subsequent quarters or part thereof: 8,125

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #23 · old row · p13
`meezan_2026h2:p13:t0:r1`
> cases › Intercity Clearing | c2: Rs. 300/- (Flat) per instrument

candidates in the new version:
1. p13 `meezan_2027h1:p13:t0:r12` — cases › (iii) — Instrument Cancellation charges | c2: Rs.375/- (Flat) per PO / CDR / DD
2. p6 `meezan_2027h1:p6:x0:r20` — (xxi) Financial Instrument Handling Charges | charge: Rs. 100/- per request
3. p13 `meezan_2027h1:p13:t0:r14` — cases › (v) — Issuance of Duplicate Pay order | c2: Rs.300/- (Flat) per instrument
4. p9 `meezan_2027h1:p9:x0:r12` — D - Export › (a) Clean | charge: Rs.100/- (Flat)
5. p13 `meezan_2027h1:p13:t0:r13` — cases › (iv) — Stop Payment charges: (a) Pay order / CDR (b) Demand Draft (Local) | c2: Rs.375/- (Flat) per instrument Rs.375/- per instrument Plus Courier charges
6. p6 `meezan_2027h1:p6:x0:r21` — (xxii) Financial Instrument Transfer | charge: Rs. 500/- per request

AI: align `r` · changes `row_remove A` · no intercity clearing row among candidates

your label:
- align: `r`
- changes: `row_remove A`

---

### meezan_2026h2__2027h1 #24 · old row · p7
`meezan_2026h2:p7:t0:r47`
> B - Inland Letter of Credit › 70,000,001 — 72,500,000 | per quarter or part thereof: 641,250 | subsequent quarter or part thereof: 320,625

candidates in the new version:
1. p7 `meezan_2027h1:p7:t0:r47` — B - Inland Letter of Credit › 70,000,001 — 72,500,000 | per quarter or part thereof: 641,250 | subsequent quarter or part thereof: 320,625
2. p7 `meezan_2027h1:p7:t0:r39` — B - Inland Letter of Credit › 50,000,001 — 52,500,000 | per quarter or part thereof: 461,250 | subsequent quarter or part thereof: 230,625
3. p7 `meezan_2027h1:p7:t0:r5` — B - Inland Letter of Credit › 1,000,001 — 1,500,000 | per quarter or part thereof: 11,250 | subsequent quarter or part thereof: 5,625
4. p7 `meezan_2027h1:p7:t0:r13` — B - Inland Letter of Credit › 5,000,001 — 5,500,000 | per quarter or part thereof: 47,250 | subsequent quarter or part thereof: 23,625
5. p7 `meezan_2027h1:p7:t0:r9` — B - Inland Letter of Credit › 3,000,001 — 3,500,000 | per quarter or part thereof: 29,250 | subsequent quarter or part thereof: 14,625
6. p7 `meezan_2027h1:p7:t0:r17` — B - Inland Letter of Credit › 7,000,001 — 7,500,000 | per quarter or part thereof: 65,250 | subsequent quarter or part thereof: 32,625

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2026h2__2027h1 #25 · old row · p15
`meezan_2026h2:p15:x0:r11`
> (xxiii) Biometric ATM withdrawal / session | charge: Rs.18/- per session

candidates in the new version:
1. p6 `meezan_2027h1:p6:x0:r23` — (xxiv) FOC ( | charge: Free of Cost) F.I Rs. 1,200/- per FOC
2. p15 `meezan_2027h1:p15:t0:r6` — K - ADC Services › (xxiv) — QR based cash withdrawal through ATM | c2: Rs. 20/- per session
3. p6 `meezan_2027h1:p6:x0:r21` — (xxii) Financial Instrument Transfer | charge: Rs. 500/- per request
4. p15 `meezan_2027h1:p15:t0:r7` — K - ADC Services › (xxv) — Receipt Printing - QR based withdrawal | c2: Rs. 4.67/- per receipt
5. p15 `meezan_2027h1:p15:t0:r5` — K - ADC Services › (xxiii) — Biometric ATM Withdrawal Charges Per Session (i) Cardholder MBL Customers (ii) Non-Cardholder MBL Customers | c2: Rs. 20/- per session Rs. 75/- per session
6. p6 `meezan_2027h1:p6:x0:r25` — (xxvi) L/C Amendment by SWIFT | charge: Rs. 1,000/-

AI: align `5` · changes `cell_edit V charge; row_add A charge` · now split cardholder / non-cardholder; cardholder 18 -> 20; new non-cardholder sub-row Rs 75 per person

your label:
- align: `5`
- changes: `cell_edit V charge; row_add A charge`

---

### meezan_2026h2__2027h1 #26 · old row · p19
`meezan_2026h2:p19:t0:r1`
> N – Meezan Plus Account › (ii) — Debit Card Issuance of following Cards will be offered without charges*: Meezan PayPak Debit Card Meezan Visa Silver Debit Card Meezan Master Classic Debit Card Meezan Visa Gold Debit Card | c2: Free Free Free Free

candidates in the new version:
1. p13 `meezan_2027h1:p13:t0:r11` — cases › (ii) — Pay order Issuance | c2: Free
2. p14 `meezan_2027h1:p14:t0:r9` — K - ADC Services › (ii) — Meezan MasterCard Debit Card — Classic Card | issuance fee free: 3,500 | annual fee free: 3,500
3. p14 `meezan_2027h1:p14:t0:r13` — K - ADC Services › (iii) — Meezan PayPak Debit Card | issuance fee free: 2,500 | annual fee free: 2,500
4. p16 `meezan_2027h1:p16:x0:r1` — L - Communication Tariff › note | note: - No charges on Debit Card issuance: Customer can select any one card from VISA Classic, VISA Gold, Mastercard Classic, or
5. p19 `meezan_2027h1:p19:t1:r1` — average balance of Rs.200,000 or above**: › Annual Fee of Debit Cards: Meezan PayPak Debit Card Meezan VISA Silver Debit Card Meezan Master Classic Debit Card Meezan VISA– Gold Debit Card | c1: Free Free Free Free
6. p19 `meezan_2027h1:p19:t0:r1` — N – Meezan Plus Account › (ii) — Debit Card Issuance of following Cards will be offered without charges*: Meezan PayPak Debit Card Meezan Visa Silver Debit Card Meezan Master Classic Debit Card Meezan Visa Gold Debit Card | c2: Free Free Free Free

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### meezan_2026h2__2027h1 #27 · old row · p8
`meezan_2026h2:p8:t0:r24`
> B - Inland Letter of Credit › From To › 12,500,001 — 15,000,000 | per quarter or part thereof: 110,000 | subsequent quarter or part thereof: 55,000

candidates in the new version:
1. p8 `meezan_2027h1:p8:t0:r7` — B - Inland Letter of Credit › From To › 2,000,001 — 2,500,000 | per quarter or part thereof: 18,000 | subsequent quarter or part thereof: 9,000
2. p8 `meezan_2027h1:p8:t0:r5` — B - Inland Letter of Credit › From To › 1,000,001 — 1,500,000 | per quarter or part thereof: 10,000 | subsequent quarter or part thereof: 5,000
3. p8 `meezan_2027h1:p8:t0:r10` — B - Inland Letter of Credit › From To › 3,500,001 — 4,000,000 | per quarter or part thereof: 30,000 | subsequent quarter or part thereof: 15,000
4. p8 `meezan_2027h1:p8:t0:r23` — B - Inland Letter of Credit › From To › 10,000,001 — 12,500,000 | per quarter or part thereof: 90,000 | subsequent quarter or part thereof: 45,000
5. p8 `meezan_2027h1:p8:t0:r24` — B - Inland Letter of Credit › From To › 12,500,001 — 15,000,000 | per quarter or part thereof: 110,000 | subsequent quarter or part thereof: 55,000
6. p8 `meezan_2027h1:p8:t0:r25` — B - Inland Letter of Credit › From To › 15,000,001 — 17,500,000 | per quarter or part thereof: 130,000 | subsequent quarter or part thereof: 65,000

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### meezan_2026h2__2027h1 #28 · old row · p8
`meezan_2026h2:p8:t0:r23`
> B - Inland Letter of Credit › From To › 10,000,001 — 12,500,000 | per quarter or part thereof: 90,000 | subsequent quarter or part thereof: 45,000

candidates in the new version:
1. p8 `meezan_2027h1:p8:t0:r28` — B - Inland Letter of Credit › From To › 22,500,001 — 25,000,000 | per quarter or part thereof: 190,000 | subsequent quarter or part thereof: 95,000
2. p8 `meezan_2027h1:p8:t0:r7` — B - Inland Letter of Credit › From To › 2,000,001 — 2,500,000 | per quarter or part thereof: 18,000 | subsequent quarter or part thereof: 9,000
3. p8 `meezan_2027h1:p8:t0:r24` — B - Inland Letter of Credit › From To › 12,500,001 — 15,000,000 | per quarter or part thereof: 110,000 | subsequent quarter or part thereof: 55,000
4. p8 `meezan_2027h1:p8:t0:r5` — B - Inland Letter of Credit › From To › 1,000,001 — 1,500,000 | per quarter or part thereof: 10,000 | subsequent quarter or part thereof: 5,000
5. p8 `meezan_2027h1:p8:t0:r13` — B - Inland Letter of Credit › From To › 5,000,001 — 5,500,000 | per quarter or part thereof: 42,000 | subsequent quarter or part thereof: 21,000
6. p8 `meezan_2027h1:p8:t0:r23` — B - Inland Letter of Credit › From To › 10,000,001 — 12,500,000 | per quarter or part thereof: 90,000 | subsequent quarter or part thereof: 45,000

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### meezan_2026h2__2027h1 #29 · old row · p13
`meezan_2026h2:p13:t0:r10`
> cases › (xx) — Cash Management Transactions Banking Collection / Disbursement / Electronic Banking | c2: All charges for Cash Management Products (Collection & Payment) will be decided on a case- to-case basis through agreement between the customer and the bank.

candidates in the new version:
1. p13 `meezan_2027h1:p13:t0:r8` — cases › (xxi) — Investor Portfolio Security (IPS) Account Holding Charges (to be recovered on semi-annual basis) | c2: 0.025% of average investment amount for the last six months Min Rs.1,500/- Max Rs.7,500/-
2. p20 `meezan_2027h1:p20:x0:r21` — P - Ijarah › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › (vii) Out station verification distance | charge: Rs. 500/- to Rs.1,000/- depending upon
3. p16 `meezan_2027h1:p16:x0:r12` — L - Communication Tariff › 5. The MasterCard World Debit Card will only be issued to customers who make an initial deposit or maintain an average › In addition to this, Advance Tax on international transactions will be applied as follows: Filer | charge: 5% &  …
4. p13 `meezan_2027h1:p13:t0:r7` — cases › (xx) — Cash Management Transactions Banking Collection / Disbursement / Electronic Banking | c2: All charges for Cash Management Products (Collection & Payment) will be decided on a case- to-case basis through agreement between the customer and the ban …
5. p20 `meezan_2027h1:p20:x0:r20` — P - Ijarah › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › (vi) Old Vehicle Valuation Charges | charge: At actual
6. p20 `meezan_2027h1:p20:x0:r15` — P - Ijarah › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › P - Ijarah › Fee | charge: Free for Women First Segment

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #30 · old row · p7
`meezan_2026h2:p7:t0:r52`
> B - Inland Letter of Credit › 82,500,001 — 85,000,000 | per quarter or part thereof: 753,750 | subsequent quarter or part thereof: 376,875

candidates in the new version:
1. p7 `meezan_2027h1:p7:t0:r52` — B - Inland Letter of Credit › 82,500,001 — 85,000,000 | per quarter or part thereof: 753,750 | subsequent quarter or part thereof: 376,875
2. p7 `meezan_2027h1:p7:t0:r14` — B - Inland Letter of Credit › 5,500,001 — 6,000,000 | per quarter or part thereof: 51,750 | subsequent quarter or part thereof: 25,875
3. p7 `meezan_2027h1:p7:t0:r44` — B - Inland Letter of Credit › 62,500,001 — 65,000,000 | per quarter or part thereof: 573,750 | subsequent quarter or part thereof: 286,875
4. p7 `meezan_2027h1:p7:t0:r6` — B - Inland Letter of Credit › 1,500,001 — 2,000,000 | per quarter or part thereof: 15,750 | subsequent quarter or part thereof: 7,875
5. p7 `meezan_2027h1:p7:t0:r18` — B - Inland Letter of Credit › 7,500,001 — 8,000,000 | per quarter or part thereof: 69,750 | subsequent quarter or part thereof: 34,875
6. p7 `meezan_2027h1:p7:t0:r10` — B - Inland Letter of Credit › 3,500,001 — 4,000,000 | per quarter or part thereof: 33,750 | subsequent quarter or part thereof: 16,875

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2026h2__2027h1 #31 · old row · p7
`meezan_2026h2:p7:t0:r56`
> B - Inland Letter of Credit › 92,500,001 — 95,000,000 | per quarter or part thereof: 843,750 | subsequent quarter or part thereof: 421,875

candidates in the new version:
1. p7 `meezan_2027h1:p7:t0:r6` — B - Inland Letter of Credit › 1,500,001 — 2,000,000 | per quarter or part thereof: 15,750 | subsequent quarter or part thereof: 7,875
2. p7 `meezan_2027h1:p7:t0:r56` — B - Inland Letter of Credit › 92,500,001 — 95,000,000 | per quarter or part thereof: 843,750 | subsequent quarter or part thereof: 421,875
3. p7 `meezan_2027h1:p7:t0:r40` — B - Inland Letter of Credit › 52,500,001 — 55,000,000 | per quarter or part thereof: 483,750 | subsequent quarter or part thereof: 241,875
4. p7 `meezan_2027h1:p7:t0:r10` — B - Inland Letter of Credit › 3,500,001 — 4,000,000 | per quarter or part thereof: 33,750 | subsequent quarter or part thereof: 16,875
5. p7 `meezan_2027h1:p7:t0:r12` — B - Inland Letter of Credit › 4,500,001 — 5,000,000 | per quarter or part thereof: 42,750 | subsequent quarter or part thereof: 21,375
6. p7 `meezan_2027h1:p7:t0:r22` — B - Inland Letter of Credit › 9,500,001 — 10,000,000 | per quarter or part thereof: 87,750 | subsequent quarter or part thereof: 43,875

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### meezan_2026h2__2027h1 #32 · old row · p4
`meezan_2026h2:p4:t0:r42`
> Amount in PKR › 57,500,001 — 60,000,000 | 1st quarter or part thereof: 293,750 | subsequent quarters or part thereof: 146,875

candidates in the new version:
1. p4 `meezan_2027h1:p4:t0:r16` — Amount in PKR › 6,500,001 — 7,000,000 | 1st quarter or part thereof: 33,750 | subsequent quarters or part thereof: 16,875
2. p4 `meezan_2027h1:p4:t0:r8` — Amount in PKR › 2,500,001 — 3,000,000 | 1st quarter or part thereof: 13,750 | subsequent quarters or part thereof: 6,875
3. p4 `meezan_2027h1:p4:t0:r50` — Amount in PKR › 77,500,001 — 80,000,000 | 1st quarter or part thereof: 393,750 | subsequent quarters or part thereof: 196,875
4. p4 `meezan_2027h1:p4:t0:r12` — Amount in PKR › 4,500,001 — 5,000,000 | 1st quarter or part thereof: 23,750 | subsequent quarters or part thereof: 11,875
5. p4 `meezan_2027h1:p4:t0:r38` — Amount in PKR › 47,500,001 — 50,000,000 | 1st quarter or part thereof: 243,750 | subsequent quarters or part thereof: 121,875
6. p4 `meezan_2027h1:p4:t0:r42` — Amount in PKR › 57,500,001 — 60,000,000 | 1st quarter or part thereof: 293,750 | subsequent quarters or part thereof: 146,875

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### meezan_2026h2__2027h1 #33 · old row · p11
`meezan_2026h2:p11:t0:r9`
> For SME/Commercial Customers: › 400 plus — 10,000 | fee pkr actual: 250,000 | fee pkr actual#4: 2,000,000

candidates in the new version:
1. p11 `meezan_2027h1:p11:t0:r5` — For SME/Commercial Customers: › 100 — 500 | fee pkr actual: 50,000 | fee pkr actual#4: 250,000
2. p11 `meezan_2027h1:p11:t0:r3` — For SME/Commercial Customers: › 40 — 200 | fee pkr actual: 20,000 | fee pkr actual#4: 100,000
3. p11 `meezan_2027h1:p11:t0:r2` — For SME/Commercial Customers: › 20 — 80 | fee pkr actual: 10,000 | fee pkr actual#4: 40,000
4. p11 `meezan_2027h1:p11:t0:r10` — For SME/Commercial Customers: › 400 plus — 10,000 plus | fee pkr actual#4: 2,500,000
5. p11 `meezan_2027h1:p11:t0:r9` — For SME/Commercial Customers: › 400 plus — 10,000 | fee pkr actual: 250,000 | fee pkr actual#4: 2,000,000
6. p11 `meezan_2027h1:p11:t0:r1` — For SME/Commercial Customers: › 10 — 40 | fee pkr actual: 5,000 | fee pkr actual#4: 20,000

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### meezan_2026h2__2027h1 #34 · old row · p19
`meezan_2026h2:p19:t0:r0`
> N – Meezan Plus Account › (i) — Meezan Plus Account – SMS Alert (ADC – Digital Alerts Only) | c2: Free

candidates in the new version:
1. p15 `meezan_2027h1:p15:t0:r1` — K - ADC Services › (xix) — Branch Banking SMS Alerts Subscription PKR Accounts | c2: Rs. 250/- Per month Individual & Sole-Prop. A/c Rs. 600/- Per month Company Account Free service for Meezan Senior Citizen & Asaan Student Account
2. p19 `meezan_2027h1:p19:t0:r0` — N – Meezan Plus Account › (i) — Meezan Plus Account – SMS Alert (ADC – Digital Alerts Only) | c2: Free
3. p19 `meezan_2027h1:p19:t0:r1` — N – Meezan Plus Account › (ii) — Debit Card Issuance of following Cards will be offered without charges*: Meezan PayPak Debit Card Meezan Visa Silver Debit Card Meezan Master Classic Debit Card Meezan Visa Gold Debit Card | c2: Free Free Free Free
4. p15 `meezan_2027h1:p15:t0:r14` — K - ADC Services › (xxxi) — CZ-50 Charges (Meezan Digital Saving Account) | c2: At Actual
5. p16 `meezan_2027h1:p16:x0:r2` — L - Communication Tariff › 2. For Meezan Rupee Current Account and Asaan Current Account holders › PayPak Card (One - No charges on SMS Alerts subscription (1st time only). | charge: free primary card per account).
6. p19 `meezan_2027h1:p19:t1:r0` — average balance of Rs.200,000 or above**: › Meezan Plus Accounts SMS Alert (all transactions) | c1: Free

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### meezan_2026h2__2027h1 #35 · new row · p4
`meezan_2027h1:p4:t0:r29`
> Amount in PKR › 25,000,001 — 27,500,000 | 1st quarter or part thereof: 131,250 | subsequent quarters or part thereof: 65,625

candidates in the old version:
1. p4 `meezan_2026h2:p4:t0:r15` — Amount in PKR › 6,000,001 — 6,500,000 | 1st quarter or part thereof: 31,250 | subsequent quarters or part thereof: 15,625
2. p4 `meezan_2026h2:p4:t0:r29` — Amount in PKR › 25,000,001 — 27,500,000 | 1st quarter or part thereof: 131,250 | subsequent quarters or part thereof: 65,625
3. p4 `meezan_2026h2:p4:t0:r19` — Amount in PKR › 8,000,001 — 8,500,000 | 1st quarter or part thereof: 41,250 | subsequent quarters or part thereof: 20,625
4. p4 `meezan_2026h2:p4:t0:r11` — Amount in PKR › 4,000,001 — 4,500,000 | 1st quarter or part thereof: 21,250 | subsequent quarters or part thereof: 10,625
5. p4 `meezan_2026h2:p4:t0:r7` — Amount in PKR › 2,000,001 — 2,500,000 | 1st quarter or part thereof: 11,250 | subsequent quarters or part thereof: 5,625
6. p4 `meezan_2026h2:p4:t0:r3` — Amount in PKR › 500,001 — 800,000 | 1st quarter or part thereof: 3,250 | subsequent quarters or part thereof: 1,625

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### meezan_2026h2__2027h1 #36 · new row · p9
`meezan_2027h1:p9:x0:r27`
> D - Export › (c) Confirmation, Advising & Maximum - case to case basis › (xiv) International Courier Charges | charge: At actual, minimum Rs. 8,750/- per 500 grams

candidates in the old version:
1. p9 `meezan_2026h2:p9:x0:r7` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › Miscellaneous charges Minimum | charge: Rs.250/- per quarter
2. p9 `meezan_2026h2:p9:x0:r19` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (vii) Export Performance Verification | charge: Rs.1,000/- per EE-Form
3. p9 `meezan_2026h2:p9:x0:r24` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xii) Export Advance Payment Paisa 20 per | charge: Rs.100 (Rs.2/- per mile)
4. p9 `meezan_2026h2:p9:x0:r31` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xviii) International Courier Charges Page | 7 | charge: At actual, minimum Rs. 7,000/- per 500 grams
5. p9 `meezan_2026h2:p9:x0:r25` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (iv) Collections › Min | charge: Rs.2,000/-
6. p9 `meezan_2026h2:p9:x0:r30` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xvii) Correspondence / SWIFT charges | charge: Rs. 1,000/-

AI: align `4` · changes `cell_edit V charge; row_move N` · min 7,000 -> 8,750; min 7,000 -> 8,750; (xviii) -> (xiv)

your label:
- align: `4`
- changes: `cell_edit V charge; row_move N`

---

### meezan_2026h2__2027h1 #37 · new row · p10
`meezan_2027h1:p10:x0:r5`
> E - Finances › (i) Arrangement, servicing fee and As per agreed terms › (iii) Issuance of delivery order against pledge discretion of Regional Manager) owned by bank -Within city: | charge: Rs. 600/- per delivery order (upto 50% waiver at

candidates in the old version:
1. p15 `meezan_2026h2:p15:x0:r16` — (xxviii) Express Card Delivery Fee | charge: Rs.200/-
2. p13 `meezan_2026h2:p13:t0:r14` — cases › (ii) — Pay order Issuance | c2: Free
3. p10 `meezan_2026h2:p10:x0:r5` — E - Finances › (i) Arrangement, servicing fee and As per agreed terms › (iii) Issuance of delivery order against pledge discretion of Regional Manager) owned by bank -Within city: | charge: Rs. 600/- per delivery order (upto 50% waiver at
4. p10 `meezan_2026h2:p10:x0:r16` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › (viii) Redemption of property. Fee to be recovered from the party when bank fees) officers are called before Registrar for redemption | charge: Rs. 3,000/- Flat per prope …
5. p10 `meezan_2026h2:p10:x0:r4` — E - Finances › (i) Arrangement, servicing fee and As per agreed terms › (ii) Stamp duty on legal agreements, valuation charges, search report charges & legal charges | charge: At actual
6. p6 `meezan_2026h2:p6:x0:r25` — (xxiv) FOC ( | charge: Free of Cost) F.I Rs. 1,200/- per FOC

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### meezan_2026h2__2027h1 #38 · new row · p21
`meezan_2027h1:p21:t0:r1`
> S - Meezan Consumer Ease › (ii) — Processing Fee – Meezan Solar (Residential) | c2: Rs. 6,000/-

candidates in the old version:
1. p21 `meezan_2026h2:p21:t0:r2` — S - Meezan Consumer Ease › (iii) — Documentation Charges | c2: At actual
2. p21 `meezan_2026h2:p21:t0:r0` — S - Meezan Consumer Ease › (i) — Processing Fee – Consumer Ease | c2: Rs. 2,200/-
3. p14 `meezan_2026h2:p14:t0:r4` — K - ADC Services › (i) — Meezan VISA Debit Card — Infinite Card | issuance fee: Rs. 45,000 | annual fee: Rs. 45,000
4. p21 `meezan_2026h2:p21:t0:r1` — S - Meezan Consumer Ease › (ii) — Processing Fee – Meezan Solar (Residential) | c2: Rs. 6,000/-
5. p21 `meezan_2026h2:p21:t0:r3` — S - Meezan Consumer Ease › (iv) — Other Charges* | c2: At actual
6. p20 `meezan_2026h2:p20:x0:r6` — P - Ijarah › (x) Roshan Apna Ghar Upfront Processing Fees – | charge: Rs. 4,000/-

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #39 · new row · p6
`meezan_2027h1:p6:x0:r7`
> (ix) Credit Information report including Credit Report on Foreign Suppliers/Buyers | charge: At actual

candidates in the old version:
1. p10 `meezan_2026h2:p10:x0:r11` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › Outside city | charge: At actual
2. p16 `meezan_2026h2:p16:x0:r15` — L - Communication Tariff › (i) Courier Charges › Overseas Destinations | charge: At actual, min. Rs. 3,500/- (per 500 grams)
3. p10 `meezan_2026h2:p10:x0:r12` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › Conducted by External Vendor | charge: At actual
4. p6 `meezan_2026h2:p6:x0:r9` — (ix) Credit Information report including Credit Report on Foreign Suppliers/Buyers | charge: At actual
5. p20 `meezan_2026h2:p20:x0:r5` — P - Ijarah › (v) MasterCard Debit Card Fees › (ix) International Courier Charges | charge: Rs. 6,000/-
6. p20 `meezan_2026h2:p20:x0:r19` — P - Ijarah › (v) Documentation Charges | charge: At actual

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #40 · new row · p20
`meezan_2027h1:p20:x0:r3`
> P - Ijarah › (v) MasterCard Debit Card Fees › (vii) Account Maintenance Certificate | charge: Free

candidates in the old version:
1. p20 `meezan_2026h2:p20:x0:r2` — P - Ijarah › (v) MasterCard Debit Card Fees › (vi) Duplicate Statement of Account | charge: Free
2. p20 `meezan_2026h2:p20:x0:r7` — P - Ijarah › (v) MasterCard Debit Card Fees › (xi) Roshan Apni Car Processing Fees – | charge: Free
3. p20 `meezan_2026h2:p20:x0:r1` — P - Ijarah › (v) MasterCard Debit Card Fees › Titanium Card | charge: Free for first year 2
4. p20 `meezan_2026h2:p20:x0:r3` — P - Ijarah › (v) MasterCard Debit Card Fees › (vii) Account Maintenance Certificate | charge: Free
5. p20 `meezan_2026h2:p20:x0:r8` — P - Ijarah › (v) MasterCard Debit Card Fees › (xii) Legal Documentation Charges | charge: At actual
6. p20 `meezan_2026h2:p20:x0:r4` — P - Ijarah › (v) MasterCard Debit Card Fees › (viii) Balance Confirmation Certificate | charge: Free

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #41 · new row · p18
`meezan_2027h1:p18:x0:r14`
> c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › Processing fee is | charge: waived on the following Consumer Banking products

candidates in the old version:
1. p18 `meezan_2026h2:p18:x0:r5` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › Processing fee is | charge: waived on the following Consumer Banking products
2. p18 `meezan_2026h2:p18:x0:r12` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › 2. Car Ijarah ›  Processing charges waiver 1 ›  Express Application processing | charge:  100% waiver on early termination profit
3. p18 `meezan_2026h2:p18:x0:r8` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › 1. Easy Home ›  Express Application processing | charge:  50% waiver on early termination profit
4. p18 `meezan_2026h2:p18:x0:r7` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › 1. Easy Home ›  Preferential Pricing with  Processing charges waiver 1 | charge: 1% discount on rental rates 2
5. p18 `meezan_2026h2:p18:x0:r14` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › 3. Meezan Solar Financing (Customer maintaining Premium Criteria for last 6 months) ›  Preferential Pricing with  Processing charges waiver  Express Application p …
6. p18 `meezan_2026h2:p18:x0:r18` — c. Premium Financing Benefits (For customers maintaining Premium Criteria for last 6 months) › 2 Applicable on variable pricing rate only › Note: ›  Monthly Fee of "Premium". | charge: Rs. 800 on Meezan MasterCard Platinum Card will be levied if the relations …

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2026h2__2027h1 #42 · new row · p8
`meezan_2027h1:p8:t0:r58`
> B - Inland Letter of Credit › From To › 97,500,001 — 100,000,000 | per quarter or part thereof: 790,000 | subsequent quarter or part thereof: 395,000

candidates in the old version:
1. p8 `meezan_2026h2:p8:t0:r7` — B - Inland Letter of Credit › From To › 2,000,001 — 2,500,000 | per quarter or part thereof: 18,000 | subsequent quarter or part thereof: 9,000
2. p8 `meezan_2026h2:p8:t0:r5` — B - Inland Letter of Credit › From To › 1,000,001 — 1,500,000 | per quarter or part thereof: 10,000 | subsequent quarter or part thereof: 5,000
3. p8 `meezan_2026h2:p8:t0:r58` — B - Inland Letter of Credit › From To › 97,500,001 — 100,000,000 | per quarter or part thereof: 790,000 | subsequent quarter or part thereof: 395,000
4. p8 `meezan_2026h2:p8:t0:r11` — B - Inland Letter of Credit › From To › 4,000,001 — 4,500,000 | per quarter or part thereof: 34,000 | subsequent quarter or part thereof: 17,000
5. p8 `meezan_2026h2:p8:t0:r9` — B - Inland Letter of Credit › From To › 3,000,001 — 3,500,000 | per quarter or part thereof: 26,000 | subsequent quarter or part thereof: 13,000
6. p8 `meezan_2026h2:p8:t0:r22` — B - Inland Letter of Credit › From To › 9,500,001 — 10,000,000 | per quarter or part thereof: 78,000 | subsequent quarter or part thereof: 39,000

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### meezan_2026h2__2027h1 #43 · new row · p8
`meezan_2027h1:p8:t0:r17`
> B - Inland Letter of Credit › From To › 7,000,001 — 7,500,000 | per quarter or part thereof: 58,000 | subsequent quarter or part thereof: 29,000

candidates in the old version:
1. p8 `meezan_2026h2:p8:t0:r18` — B - Inland Letter of Credit › From To › 7,500,001 — 8,000,000 | per quarter or part thereof: 62,000 | subsequent quarter or part thereof: 31,000
2. p8 `meezan_2026h2:p8:t0:r6` — B - Inland Letter of Credit › From To › 1,500,001 — 2,000,000 | per quarter or part thereof: 14,000 | subsequent quarter or part thereof: 7,000
3. p8 `meezan_2026h2:p8:t0:r15` — B - Inland Letter of Credit › From To › 6,000,001 — 6,500,000 | per quarter or part thereof: 50,000 | subsequent quarter or part thereof: 25,000
4. p8 `meezan_2026h2:p8:t0:r16` — B - Inland Letter of Credit › From To › 6,500,001 — 7,000,000 | per quarter or part thereof: 54,000 | subsequent quarter or part thereof: 27,000
5. p8 `meezan_2026h2:p8:t0:r17` — B - Inland Letter of Credit › From To › 7,000,001 — 7,500,000 | per quarter or part thereof: 58,000 | subsequent quarter or part thereof: 29,000
6. p8 `meezan_2026h2:p8:t0:r5` — B - Inland Letter of Credit › From To › 1,000,001 — 1,500,000 | per quarter or part thereof: 10,000 | subsequent quarter or part thereof: 5,000

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### meezan_2026h2__2027h1 #44 · new row · p4
`meezan_2027h1:p4:t0:r23`
> Amount in PKR › 10,000,001 — 12,500,000 | 1st quarter or part thereof: 56,250 | subsequent quarters or part thereof: 28,125

candidates in the old version:
1. p4 `meezan_2026h2:p4:t0:r9` — Amount in PKR › 3,000,001 — 3,500,000 | 1st quarter or part thereof: 16,250 | subsequent quarters or part thereof: 8,125
2. p4 `meezan_2026h2:p4:t0:r17` — Amount in PKR › 7,000,001 — 7,500,000 | 1st quarter or part thereof: 36,250 | subsequent quarters or part thereof: 18,125
3. p4 `meezan_2026h2:p4:t0:r13` — Amount in PKR › 5,000,001 — 5,500,000 | 1st quarter or part thereof: 26,250 | subsequent quarters or part thereof: 13,125
4. p4 `meezan_2026h2:p4:t0:r27` — Amount in PKR › 20,000,001 — 22,500,000 | 1st quarter or part thereof: 106,250 | subsequent quarters or part thereof: 53,125
5. p4 `meezan_2026h2:p4:t0:r23` — Amount in PKR › 10,000,001 — 12,500,000 | 1st quarter or part thereof: 56,250 | subsequent quarters or part thereof: 28,125
6. p4 `meezan_2026h2:p4:t0:r5` — Amount in PKR › 1,000,001 — 1,500,000 | 1st quarter or part thereof: 6,250 | subsequent quarters or part thereof: 3,125

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### meezan_2026h2__2027h1 #45 · new row · p6
`meezan_2027h1:p6:x0:r2`
> (v) Registration of contract for Import | charge: 0.2%, minimum Rs. 2,500/- (Consignment basis)

candidates in the old version:
1. p6 `meezan_2026h2:p6:x0:r4` — (v) Registration of contract for Import on consignment basis | charge: 0.18%, minimum Rs. 2,500/-
2. p6 `meezan_2026h2:p6:x0:r5` — (vi) Amendment to Contract registration | charge: Rs.1,200/- (Flat)
3. p9 `meezan_2026h2:p9:x0:r13` — D - Exports › (b) Documentary Local | charge: 0.3%, minimum Rs.1,250/-
4. p6 `meezan_2026h2:p6:x0:r12` — (xii) Remittance against import without opening of L/C / Registration of Contract Plus, Swift / FDD Charges | charge: 0.18%, minimum Rs. 1,875/-
5. p6 `meezan_2026h2:p6:x0:r6` — (vii) Acceptance for Import on consignment (Contract) basis | charge: 0.15%, minimum Rs. 625/-
6. p9 `meezan_2026h2:p9:x0:r16` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (vi) Handling of IERF/ILTFF/IFRE For IERF application application For ILTFF application | charge: Rs. 600/- Rs. 2,000/-

AI: align `1` · changes `cell_edit V charge` · 0.18% -> 0.2%; 0.18% -> 0.2%; 'consignment basis' moved into the charge text

your label:
- align: `1`
- changes: `cell_edit V charge`

---

### meezan_2026h2__2027h1 #46 · new row · p9
`meezan_2027h1:p9:x0:r23`
> D - Export › (c) Confirmation, Advising & Maximum - case to case basis › (xi) › Transfer of export proceeds to other bank where no documents are handled at our end (No FI Transferred) | charge: Rs.1500/- plus Swift charges

candidates in the old version:
1. p9 `meezan_2026h2:p9:x0:r7` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › Miscellaneous charges Minimum | charge: Rs.250/- per quarter
2. p9 `meezan_2026h2:p9:x0:r20` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (viii) Issuance of EE NOC to other banks | charge: Rs.1,000/- per Case
3. p9 `meezan_2026h2:p9:x0:r9` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (ii) Documents sent to other local Banks under restricted Letters of Credit | charge: Rs.1,000/- (Flat)
4. p9 `meezan_2026h2:p9:x0:r27` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xiv) Assignment of Proceeds to Other Banks and upfront document Istisna / Tijarah involved) handling | charge: Rs.1,200/- (Subject charges will not apply where
5. p9 `meezan_2026h2:p9:x0:r30` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xvii) Correspondence / SWIFT charges | charge: Rs. 1,000/-
6. p9 `meezan_2026h2:p9:x0:r25` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (iv) Collections › Min | charge: Rs.2,000/-

AI: align `a` · changes `row_add A`

your label:
- align: `a`
- changes: `row_add A`

---

### meezan_2026h2__2027h1 #47 · new row · p4
`meezan_2027h1:p4:t0:r25`
> Amount in PKR › 15,000,001 — 17,500,000 | 1st quarter or part thereof: 81,250 | subsequent quarters or part thereof: 40,625

candidates in the old version:
1. p4 `meezan_2026h2:p4:t0:r11` — Amount in PKR › 4,000,001 — 4,500,000 | 1st quarter or part thereof: 21,250 | subsequent quarters or part thereof: 10,625
2. p4 `meezan_2026h2:p4:t0:r25` — Amount in PKR › 15,000,001 — 17,500,000 | 1st quarter or part thereof: 81,250 | subsequent quarters or part thereof: 40,625
3. p4 `meezan_2026h2:p4:t0:r7` — Amount in PKR › 2,000,001 — 2,500,000 | 1st quarter or part thereof: 11,250 | subsequent quarters or part thereof: 5,625
4. p4 `meezan_2026h2:p4:t0:r19` — Amount in PKR › 8,000,001 — 8,500,000 | 1st quarter or part thereof: 41,250 | subsequent quarters or part thereof: 20,625
5. p4 `meezan_2026h2:p4:t0:r15` — Amount in PKR › 6,000,001 — 6,500,000 | 1st quarter or part thereof: 31,250 | subsequent quarters or part thereof: 15,625
6. p4 `meezan_2026h2:p4:t0:r3` — Amount in PKR › 500,001 — 800,000 | 1st quarter or part thereof: 3,250 | subsequent quarters or part thereof: 1,625

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### meezan_2026h2__2027h1 #48 · new row · p4
`meezan_2027h1:p4:t0:r32`
> Amount in PKR › 32,500,001 — 35,000,000 | 1st quarter or part thereof: 168,750 | subsequent quarters or part thereof: 84,375

candidates in the old version:
1. p4 `meezan_2026h2:p4:t0:r18` — Amount in PKR › 7,500,001 — 8,000,000 | 1st quarter or part thereof: 38,750 | subsequent quarters or part thereof: 19,375
2. p4 `meezan_2026h2:p4:t0:r10` — Amount in PKR › 3,500,001 — 4,000,000 | 1st quarter or part thereof: 18,750 | subsequent quarters or part thereof: 9,375
3. p4 `meezan_2026h2:p4:t0:r28` — Amount in PKR › 22,500,001 — 25,000,000 | 1st quarter or part thereof: 118,750 | subsequent quarters or part thereof: 59,375
4. p4 `meezan_2026h2:p4:t0:r32` — Amount in PKR › 32,500,001 — 35,000,000 | 1st quarter or part thereof: 168,750 | subsequent quarters or part thereof: 84,375
5. p4 `meezan_2026h2:p4:t0:r6` — Amount in PKR › 1,500,001 — 2,000,000 | 1st quarter or part thereof: 8,750 | subsequent quarters or part thereof: 4,375
6. p4 `meezan_2026h2:p4:t0:r14` — Amount in PKR › 5,500,001 — 6,000,000 | 1st quarter or part thereof: 28,750 | subsequent quarters or part thereof: 14,375

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2026h2__2027h1 #49 · new row · p13
`meezan_2027h1:p13:t0:r20`
> cases › (b) — TakafulFee | c2: At Actual

candidates in the old version:
1. p13 `meezan_2026h2:p13:t0:r19` — cases › (i) — Wakalah Fee* | c2: 5% of first year annual contribution
2. p21 `meezan_2026h2:p21:t0:r3` — S - Meezan Consumer Ease › (iv) — Other Charges* | c2: At actual
3. p13 `meezan_2026h2:p13:t0:r22` — cases › (iv) — Kafalah Multiplier Takaful Fee | c2: At Actual
4. p13 `meezan_2026h2:p13:t0:r20` — cases › (ii) — Takaful Charges | c2: At Actual
5. p21 `meezan_2026h2:p21:t0:r2` — S - Meezan Consumer Ease › (iii) — Documentation Charges | c2: At actual
6. p13 `meezan_2026h2:p13:t0:r4` — cases › (xvii) — LOCKERS: Key Deposit – Refundable Small Locker Rent Medium Locker Rent Large Locker Rent Locker breaking charges | c2: Rs. 5,000/- one time Rs. 6,000/- per annum Rs. 7,500/- per annum Rs. 9,000/- per annum At actual

AI: align `4?` · changes `row_rename N` · 'Takaful Charges' -> 'Takaful Fee', (ii) -> (b)

your label:
- align: `4?`
- changes: `row_rename N`

---

### meezan_2026h2__2027h1 #50 · new row · p19
`meezan_2027h1:p19:t1:r2`
> average balance of Rs.200,000 or above**: › Intercity Clearing through NIFT Stop Payment Request Balance Confirmation / Account Maintenance Certificate Pay Order / Return Cancellation | c1: Free Free Free Free

candidates in the old version:
1. p19 `meezan_2026h2:p19:t1:r3` — average balance of Rs.200,000 or above**: › Duplicate Statement of Account | c1: Free
2. p19 `meezan_2026h2:p19:t0:r2` — N – Meezan Plus Account › note | note: (iii) Following waivers can be availed by Meezan Plus account holders who maintain monthly average balance of Rs.200,000 or above**:
3. p19 `meezan_2026h2:p19:t1:r2` — average balance of Rs.200,000 or above**: › Intercity Clearing through NIFT Stop Payment Request Balance Confirmation / Account Maintenance Certificate Pay Order / Return Cancellation | c1: Free Free Free Free
4. p20 `meezan_2026h2:p20:x0:r4` — P - Ijarah › (v) MasterCard Debit Card Fees › (viii) Balance Confirmation Certificate | charge: Free
5. p20 `meezan_2026h2:p20:x0:r3` — P - Ijarah › (v) MasterCard Debit Card Fees › (vii) Account Maintenance Certificate | charge: Free
6. p19 `meezan_2026h2:p19:t1:r0` — average balance of Rs.200,000 or above**: › Meezan Plus Accounts SMS Alert (all transactions) | c1: Free

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

## meezan_2025h2__2026h1

### meezan_2025h2__2026h1 #1 · old row · p19
`meezan_2025h2:p19:x0:r4`
> N - Meezan Roshan Digital Account › (b) Received via International Money SAR 30/- (Equivalent amount in Transfer Operations / Exchange | charge: PKR)

candidates in the new version:
1. p18 `meezan_2026h1:p18:x0:r10` — N - Meezan Roshan Digital Account › (a) Received via SWIFT › RDA | charge: PKR account Free 1
2. p18 `meezan_2026h1:p18:x0:r16` — N - Meezan Roshan Digital Account › (a) Received via SWIFT › (iii) VISA Debit Card Fees › Platinum Card | charge: Free for first year 2
3. p18 `meezan_2026h1:p18:x0:r17` — N - Meezan Roshan Digital Account › (a) Received via SWIFT › (iv) Cheque Book Issuance Current Account | charge: Free
4. p18 `meezan_2026h1:p18:x0:r9` — N - Meezan Roshan Digital Account › (a) Received via SWIFT › Companies under “ | charge: Free Send Model” in
5. p18 `meezan_2026h1:p18:x0:r24` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › (ix) International Courier Charges | charge: Rs. 6,000/-
6. p18 `meezan_2026h1:p18:x0:r8` — N - Meezan Roshan Digital Account › (b) Received via International Money SAR 30/- (Equivalent amount in Transfer Operations / Exchange | charge: PKR)

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### meezan_2025h2__2026h1 #2 · old row · p14
`meezan_2025h2:p14:t0:r8`
> cases › (xx) — Cash Management Transactions Banking Collection / Disbursement / Electronic Banking | c2: All charges for Cash Management Products (Collection & Payment) will be decided on a case- to-case basis through agreement between the customer and the bank.

candidates in the new version:
1. p13 `meezan_2026h1:p13:t0:r9` — cases › (xxi) — Investor Portfolio Security (IPS) Account Holding Charges (to be recovered on semi-annual basis) | c2: 0.025% of average investment amount for the last six months Min Rs.1,500/- Max Rs.7,500/-
2. p20 `meezan_2026h1:p20:x0:r12` — R - Meezan Consumer Ease › (iii) Handling Charges for Designation of bank on behalf of applicant in State Bank of Pakistan, pertaining to cases Dividend, IT & Digital Services, Profit and Head Office Expenses, Investment Abroad by Resident and also RFT Agreeme …
3. p15 `meezan_2026h1:p15:x0:r32` — 3. For Meezan Senior Citizen Accounts › - For rest of the debit cards, charges will be applicable as per prevailing SOC. › In addition to this, Advance Tax on international transactions will be applied as follows: Filer Page | 13 | charge: 5% & Non-Filer: 10%
4. p9 `meezan_2026h1:p9:x0:r23` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xi) Handling charges on collection of Export Development Surcharge of export proceeds) | charge: Rs.100/- (to be collected at the time of realization
5. p15 `meezan_2026h1:p15:x0:r30` — 3. For Meezan Senior Citizen Accounts › - For rest of the debit cards, charges will be applicable as per prevailing SOC. › Premium customers will be offered one supplementary card be applied as per SOC. - Conversion rate on international transactions will be e …
6. p13 `meezan_2026h1:p13:t0:r8` — cases › (xx) — Cash Management Transactions Banking Collection / Disbursement / Electronic Banking | c2: All charges for Cash Management Products (Collection & Payment) will be decided on a case- to-case basis through agreement between the customer and the ban …

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### meezan_2025h2__2026h1 #3 · old row · p22
`meezan_2025h2:p22:x0:r13`
> V - Capital Market › (c) Physical Shares Deposit actual | charge: Rs. 0.05 per share plus CDC charges/tax at

candidates in the new version:
1. p19 `meezan_2026h1:p19:x0:r6` — O - Ijarah › (v) Documentation Charges | charge: At actual
2. p21 `meezan_2026h1:p21:x0:r4` — U - Communication Tariff › (i) Courier Charges › Overseas Destinations | charge: At actual, min. Rs. 3,500/- (per 500 grams)
3. p21 `meezan_2026h1:p21:x0:r22` — U - Communication Tariff › (e) CDC / NCCPL Charges | charge: At actual
4. p19 `meezan_2026h1:p19:x0:r23` — O - Ijarah › (ii) Legal Documentation Charges | charge: At actual
5. p21 `meezan_2026h1:p21:x0:r20` — U - Communication Tariff › (c) Physical Shares Deposit actual | charge: Rs. 0.05 per share plus CDC charges/tax at
6. p6 `meezan_2026h1:p6:x0:r9` — (xi) Correspondents’ reimbursement charges | charge: At actual

AI: align `5` · changes `none` · section heading differs because of extraction

your label:
- align: `5`
- changes: `none`

---

### meezan_2025h2__2026h1 #4 · old row · p8
`meezan_2025h2:p8:t0:r36`
> B - Inland Letter of Credit › 42,500,001 — 45,000,000 | per quarter or part thereof: 393,750 | subsequent quarter or part thereof: 196,875

candidates in the new version:
1. p7 `meezan_2026h1:p7:t0:r36` — B - Inland Letter of Credit › 42,500,001 — 45,000,000 | per quarter or part thereof: 393,750 | subsequent quarter or part thereof: 196,875
2. p7 `meezan_2026h1:p7:t0:r6` — B - Inland Letter of Credit › 1,500,001 — 2,000,000 | per quarter or part thereof: 15,750 | subsequent quarter or part thereof: 7,875
3. p7 `meezan_2026h1:p7:t0:r10` — B - Inland Letter of Credit › 3,500,001 — 4,000,000 | per quarter or part thereof: 33,750 | subsequent quarter or part thereof: 16,875
4. p7 `meezan_2026h1:p7:t0:r12` — B - Inland Letter of Credit › 4,500,001 — 5,000,000 | per quarter or part thereof: 42,750 | subsequent quarter or part thereof: 21,375
5. p7 `meezan_2026h1:p7:t0:r32` — B - Inland Letter of Credit › 32,500,001 — 35,000,000 | per quarter or part thereof: 303,750 | subsequent quarter or part thereof: 151,875
6. p7 `meezan_2026h1:p7:t0:r28` — B - Inland Letter of Credit › 22,500,001 — 25,000,000 | per quarter or part thereof: 213,750 | subsequent quarter or part thereof: 106,875

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2025h2__2026h1 #5 · old row · p10
`meezan_2025h2:p10:x0:r8`
> D - Exports › (d) Transfer of export L/Cs | charge: Rs.1,500/- (Flat)

candidates in the new version:
1. p9 `meezan_2026h1:p9:x0:r23` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xi) Handling charges on collection of Export Development Surcharge of export proceeds) | charge: Rs.100/- (to be collected at the time of realization
2. p9 `meezan_2026h1:p9:x0:r8` — D - Exports › (d) Transfer of export L/Cs | charge: Rs.1,800/- (Flat)
3. p9 `meezan_2026h1:p9:x0:r12` — D - Exports › (a) Clean | charge: Rs.100/- (Flat)
4. p9 `meezan_2026h1:p9:x0:r28` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xv) Handling of Documents Submission to SBP against Export Advance Istisna / Tijarah involved) Payment | charge: Rs. 500/- (Subject charges will not apply where
5. p9 `meezan_2026h1:p9:x0:r22` — D - Exports › (x) Financial Instrument Transfer to other bank | charge: Rs.500/-
6. p9 `meezan_2026h1:p9:x0:r9` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (ii) Documents sent to other local Banks under restricted Letters of Credit | charge: Rs.1,000/- (Flat)

AI: align `2` · changes `cell_edit V charge` · 1,500 -> 1,800; 1,500 -> 1,800

your label:
- align: `2`
- changes: `cell_edit V charge`

---

### meezan_2025h2__2026h1 #6 · old row · p11
`meezan_2025h2:p11:x0:r29`
> E - Finances › (x) Registration of charge at Registrar's › (xiv) Commercial Property Finance under Processing Fee* Program Based Financing Other Charges (Documentation, Valuation, where applicable) | charge: Rs.6,000/- At actual

candidates in the new version:
1. p10 `meezan_2026h1:p10:x0:r32` — E - Finances › (x) Registration of charge at Registrar's › (xiii) Agri Finance: › Processing charges* on fresh facility Development Finance: › Based Financing where applicable) Page | 8 | charge: At actual
2. p19 `meezan_2026h1:p19:x0:r23` — O - Ijarah › (ii) Legal Documentation Charges | charge: At actual
3. p10 `meezan_2026h1:p10:x0:r31` — E - Finances › (x) Registration of charge at Registrar's › (xv) Commercial Ijarah (Equipment/ Processing Fee* Machinery/Vehicle) under Program Other Charges (Documentation, Valuation, | charge: Rs.3,500/-
4. p10 `meezan_2026h1:p10:x0:r29` — E - Finances › (x) Registration of charge at Registrar's › (xiv) Commercial Property Finance under Processing Fee* Program Based Financing Other Charges (Documentation, Valuation, where applicable) | charge: Rs.6,000/- At actual
5. p10 `meezan_2026h1:p10:x0:r28` — E - Finances › (x) Registration of charge at Registrar's › (xiii) Agri Finance: › Processing charges* on fresh facility Development Finance: | charge: Rs.5,000/- (Flat)
6. p19 `meezan_2026h1:p19:x0:r6` — O - Ijarah › (v) Documentation Charges | charge: At actual

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #7 · old row · p5
`meezan_2025h2:p5:t0:r55`
> Amount in PKR › 90,000,001 — 92,500,000 | 1st quarter or part thereof: 456,250 | subsequent quarters or part thereof: 228,125

candidates in the new version:
1. p4 `meezan_2026h1:p4:t0:r55` — Amount in PKR › 90,000,001 — 92,500,000 | 1st quarter or part thereof: 456,250 | subsequent quarters or part thereof: 228,125
2. p4 `meezan_2026h1:p4:t0:r5` — Amount in PKR › 1,000,001 — 1,500,000 | 1st quarter or part thereof: 6,250 | subsequent quarters or part thereof: 3,125
3. p4 `meezan_2026h1:p4:t0:r13` — Amount in PKR › 5,000,001 — 5,500,000 | 1st quarter or part thereof: 26,250 | subsequent quarters or part thereof: 13,125
4. p4 `meezan_2026h1:p4:t0:r9` — Amount in PKR › 3,000,001 — 3,500,000 | 1st quarter or part thereof: 16,250 | subsequent quarters or part thereof: 8,125
5. p4 `meezan_2026h1:p4:t0:r39` — Amount in PKR › 50,000,001 — 52,500,000 | 1st quarter or part thereof: 256,250 | subsequent quarters or part thereof: 128,125
6. p4 `meezan_2026h1:p4:t0:r21` — Amount in PKR › 9,000,001 — 9,500,000 | 1st quarter or part thereof: 46,250 | subsequent quarters or part thereof: 23,125

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2025h2__2026h1 #8 · old row · p12
`meezan_2025h2:p12:t0:r6`
> For SME/Commercial Customers: › 150 | fee pkr actual: 75,000

candidates in the new version:
1. p11 `meezan_2026h1:p11:t1:r9` — For SME/Commercial Customers: › 10,000 | fee pkr actual: 2,000,000
2. p11 `meezan_2026h1:p11:t0:r1` — For SME/Commercial Customers: › 10 | fee pkr actual: 5,000
3. p11 `meezan_2026h1:p11:t1:r4` — For SME/Commercial Customers: › 300 | fee pkr actual: 150,000
4. p11 `meezan_2026h1:p11:t0:r6` — For SME/Commercial Customers: › 150 | fee pkr actual: 75,000
5. p11 `meezan_2026h1:p11:t0:r5` — For SME/Commercial Customers: › 100 | fee pkr actual: 50,000
6. p11 `meezan_2026h1:p11:t0:r7` — For SME/Commercial Customers: › 300 | fee pkr actual: 150,000

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #9 · old row · p21
`meezan_2025h2:p21:x0:r2`
> S - Meezan Apni Bike › (ii) Documentation Charges | charge: At Actual

candidates in the new version:
1. p20 `meezan_2026h1:p20:x0:r7` — R - Meezan Consumer Ease › (ii) Documentation Charges | charge: At Actual
2. p19 `meezan_2026h1:p19:x0:r23` — O - Ijarah › (ii) Legal Documentation Charges | charge: At actual
3. p20 `meezan_2026h1:p20:x0:r3` — R - Meezan Consumer Ease › (iii) Documentation Charges | charge: At actual
4. p10 `meezan_2026h1:p10:x0:r29` — E - Finances › (x) Registration of charge at Registrar's › (xiv) Commercial Property Finance under Processing Fee* Program Based Financing Other Charges (Documentation, Valuation, where applicable) | charge: Rs.6,000/- At actual
5. p18 `meezan_2026h1:p18:x0:r27` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › (xii) Legal Documentation Charges | charge: At actual
6. p19 `meezan_2026h1:p19:x0:r6` — O - Ijarah › (v) Documentation Charges | charge: At actual

AI: align `1?` · changes `none` · section headings shifted; section headings shifted in extraction

your label:
- align: `1?`
- changes: `none`

---

### meezan_2025h2__2026h1 #10 · old row · p7
`meezan_2025h2:p7:x0:r26`
> (xxvii) Correspondent / Payments through SWIFT charges Page | 4 | charge: Rs. 850/-

candidates in the new version:
1. p6 `meezan_2026h1:p6:x0:r9` — (xi) Correspondents’ reimbursement charges | charge: At actual
2. p9 `meezan_2026h1:p9:x0:r30` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xvii) Correspondence / SWIFT charges | charge: Rs. 850/-
3. p6 `meezan_2026h1:p6:x0:r25` — (xxvi) L/C Amendment by SWIFT | charge: Rs. 850/-
4. p6 `meezan_2026h1:p6:x0:r12` — (xiv) L/C Cancellation | charge: Rs. 2,500/- Plus Rs. 850/- SWIFT charges
5. p21 `meezan_2026h1:p21:x0:r13` — U - Communication Tariff › (v) Fax charges | charge: Rs. 200/- per page (foreign)
6. p6 `meezan_2026h1:p6:x0:r26` — (xxvii) Correspondent / Payments through SWIFT charges Page | 4 | charge: Rs. 850/-

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### meezan_2025h2__2026h1 #11 · old row · p11
`meezan_2025h2:p11:x0:r13`
> E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › (vi) Other incidental expenses like insurance premium / takaful contribution etc. | charge: At actual

candidates in the new version:
1. p10 `meezan_2026h1:p10:x0:r11` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › Outside city | charge: At actual
2. p10 `meezan_2026h1:p10:x0:r12` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › Conducted by External Vendor | charge: At actual
3. p10 `meezan_2026h1:p10:x0:r13` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › (vi) Other incidental expenses like insurance premium / takaful contribution etc. | charge: At actual
4. p10 `meezan_2026h1:p10:x0:r17` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › (ix) Registration with SECP & Lawyer's charges for both Private & Public Ltd. Cos. where charge on current/fixed assets is registered | charge: At actual (Inclusive of le …
5. p10 `meezan_2026h1:p10:x0:r10` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: | charge: Rs. 2,400/- for Corporate Clients
6. p10 `meezan_2026h1:p10:x0:r9` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: | charge: Rs. 1,200/- for SME/Commercial Clients

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### meezan_2025h2__2026h1 #12 · old row · p5
`meezan_2025h2:p5:t0:r41`
> Amount in PKR › 55,000,001 — 57,500,000 | 1st quarter or part thereof: 281,250 | subsequent quarters or part thereof: 140,625

candidates in the new version:
1. p4 `meezan_2026h1:p4:t0:r3` — Amount in PKR › 500,001 — 800,000 | 1st quarter or part thereof: 3,250 | subsequent quarters or part thereof: 1,625
2. p4 `meezan_2026h1:p4:t0:r7` — Amount in PKR › 2,000,001 — 2,500,000 | 1st quarter or part thereof: 11,250 | subsequent quarters or part thereof: 5,625
3. p4 `meezan_2026h1:p4:t0:r11` — Amount in PKR › 4,000,001 — 4,500,000 | 1st quarter or part thereof: 21,250 | subsequent quarters or part thereof: 10,625
4. p4 `meezan_2026h1:p4:t0:r41` — Amount in PKR › 55,000,001 — 57,500,000 | 1st quarter or part thereof: 281,250 | subsequent quarters or part thereof: 140,625
5. p4 `meezan_2026h1:p4:t0:r57` — Amount in PKR › 95,000,001 — 97,500,000 | 1st quarter or part thereof: 481,250 | subsequent quarters or part thereof: 240,625
6. p4 `meezan_2026h1:p4:t0:r49` — Amount in PKR › 75,000,001 — 77,500,000 | 1st quarter or part thereof: 381,250 | subsequent quarters or part thereof: 190,625

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #13 · old row · p16
`meezan_2025h2:p16:x0:r0`
> (xx) Complete SMS Alerts Subscription | charge: Rs.1,800/- Individual & Sole-Proprietorship A/c

candidates in the new version:
1. p15 `meezan_2026h1:p15:x0:r0` — (xx) Complete SMS Alerts Subscription | charge: USD 5 or eqv. - Individual & Sole-Proprietorship A/c
2. p10 `meezan_2026h1:p10:x0:r21` — E - Finances › (x) Registration of charge at Registrar's › office. For Partnership/ Proprietorship firms/ individual finances for mortgage other institutions | charge: At actual
3. p10 `meezan_2026h1:p10:x0:r20` — E - Finances › (x) Registration of charge at Registrar's › office. For Partnership/ Proprietorship firms/ individual finances for mortgage | charge: PKR 1,200/- per case
4. p6 `meezan_2026h1:p6:x0:r18` — (xix) Handling of Import Usance bill under L/C | charge: Rs.1,000/- (Flat)
5. p9 `meezan_2026h1:p9:x0:r5` — D - Exports › (b) Amendment | charge: Rs.1,800/- for non-customer
6. p19 `meezan_2026h1:p19:x0:r1` — O - Ijarah › (i) Domestic Vehicle – Upfront Processing | charge: Rs. 3,800/- per Car Ijarah Case

AI: align `u` · changes `` · only the USD row is shown

your label:
- align: `b 1`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · only the USD sub-row was extracted in new; same service

---

### meezan_2025h2__2026h1 #14 · old row · p10
`meezan_2025h2:p10:x0:r30`
> D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xvii) Correspondence / SWIFT charges | charge: Rs. 850/-

candidates in the new version:
1. p9 `meezan_2026h1:p9:x0:r23` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xi) Handling charges on collection of Export Development Surcharge of export proceeds) | charge: Rs.100/- (to be collected at the time of realization
2. p9 `meezan_2026h1:p9:x0:r26` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xiii) Service Charges for document handling & reporting to SBP for (Subject charges will not apply where Istisna / Overdue Export Bill Tijarah is involved) | charge: Rs.1,000/- per Expo …
3. p9 `meezan_2026h1:p9:x0:r25` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (iv) Collections › Min | charge: Rs.2,000/-
4. p9 `meezan_2026h1:p9:x0:r30` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xvii) Correspondence / SWIFT charges | charge: Rs. 850/-
5. p9 `meezan_2026h1:p9:x0:r7` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › Miscellaneous charges Minimum | charge: Rs.250/- per quarter
6. p9 `meezan_2026h1:p9:x0:r27` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xiv) Assignment of Proceeds to Other Banks and upfront document Istisna / Tijarah involved) handling | charge: Rs.1,200/- (Subject charges will not apply where

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #15 · old row · p12
`meezan_2025h2:p12:t0:r2`
> For SME/Commercial Customers: › 20 | fee pkr actual: 10,000

candidates in the new version:
1. p11 `meezan_2026h1:p11:t1:r3` — For SME/Commercial Customers: › 200 | fee pkr actual: 100,000
2. p11 `meezan_2026h1:p11:t0:r3` — For SME/Commercial Customers: › 40 | fee pkr actual: 20,000
3. p11 `meezan_2026h1:p11:t0:r1` — For SME/Commercial Customers: › 10 | fee pkr actual: 5,000
4. p11 `meezan_2026h1:p11:t0:r2` — For SME/Commercial Customers: › 20 | fee pkr actual: 10,000
5. p11 `meezan_2026h1:p11:t1:r1` — For SME/Commercial Customers: › 40 | fee pkr actual: 20,000
6. p11 `meezan_2026h1:p11:t1:r9` — For SME/Commercial Customers: › 10,000 | fee pkr actual: 2,000,000

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #16 · old row · p2
`meezan_2025h2:p2:t0:r7`
> Charges › L – Premium Banking — Note: Levy of card fees if customer is no longer premium — Revision in Charges | page: 14

candidates in the new version:
1. p19 `meezan_2026h1:p19:x0:r4` — O - Ijarah › (iii) Fleet Ijarah – Upfront Processing Fee Cars) | charge: Rs. 10,000/- per case (Irrespective of No. of
2. p18 `meezan_2026h1:p18:x0:r18` — N - Meezan Roshan Digital Account › (a) Received via SWIFT › (iii) VISA Debit Card Fees › Savings Account (excl. Premium Banking Customers) | charge: Rs. 20/- per leaf
3. p19 `meezan_2026h1:p19:x0:r20` — O - Ijarah › (xi) Re-issuance/ Duplicate NOC in favor of customer or 3rd party | charge: Rs. 3,000/- per case
4. p15 `meezan_2026h1:p15:x0:r13` — (xxvii) E-Commerce Acquiring: › Merchant Discount Charges Up to | charge: 3% (Negotiable)
5. p18 `meezan_2026h1:p18:x0:r31` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › 2 First year Note: Page | 16 | charge: Free issuance is only for those customers who have remitted funds in their PKR Meezan Roshan Digital
6. p15 `meezan_2026h1:p15:x0:r21` — note | note: - No charges on Debit Card issuance: Customer can select any one card from VISA Classic, VISA Gold, Mastercard Classic, or PayPak Card

AI: align `r` · changes `row_remove N` · p2 revision-summary row; revision-summary row, not a service

your label:
- align: `r`
- changes: `row_remove N`

---

### meezan_2025h2__2026h1 #17 · old row · p22
`meezan_2025h2:p22:x0:r5`
> V - Capital Market › (v) Fax charges | charge: Rs. 100/- per page (inland)

candidates in the new version:
1. p21 `meezan_2026h1:p21:x0:r13` — U - Communication Tariff › (v) Fax charges | charge: Rs. 200/- per page (foreign)
2. p6 `meezan_2026h1:p6:x0:r20` — (xxi) Financial Instrument Handling Charges | charge: Rs. 100/- per request
3. p21 `meezan_2026h1:p21:x0:r12` — U - Communication Tariff › (v) Fax charges | charge: Rs. 100/- per page (inland)
4. p15 `meezan_2026h1:p15:x0:r30` — 3. For Meezan Senior Citizen Accounts › - For rest of the debit cards, charges will be applicable as per prevailing SOC. › Premium customers will be offered one supplementary card be applied as per SOC. - Conversion rate on international transactions will be e …
5. p21 `meezan_2026h1:p21:x0:r3` — U - Communication Tariff › (i) Courier Charges › Within Country | charge: Rs. 100/- (per item)
6. p9 `meezan_2026h1:p9:x0:r14` — D - Exports › (v) Service Charges against export Paisa 20 per document handling and proceeds Min realization (whether transferred to (Excluding proceeds received against software exports) another local bank or not) | charge: Rs.100 (Rs.2/- per mile) Rs.2,000/-

AI: align `3` · changes `none` · section heading differs because of extraction

your label:
- align: `3`
- changes: `none`

---

### meezan_2025h2__2026h1 #18 · old row · p11
`meezan_2025h2:p11:x0:r24`
> E - Finances › (x) Registration of charge at Registrar's › (xii) Balance confirmation to Auditors and renewal of short-term facility Non-Farm & Non-Development Finance: | charge: Rs.600/- Flat per Certificate Rs.3,000/- Flat (Per Tractor)

candidates in the new version:
1. p10 `meezan_2026h1:p10:x0:r29` — E - Finances › (x) Registration of charge at Registrar's › (xiv) Commercial Property Finance under Processing Fee* Program Based Financing Other Charges (Documentation, Valuation, where applicable) | charge: Rs.6,000/- At actual
2. p10 `meezan_2026h1:p10:x0:r28` — E - Finances › (x) Registration of charge at Registrar's › (xiii) Agri Finance: › Processing charges* on fresh facility Development Finance: | charge: Rs.5,000/- (Flat)
3. p10 `meezan_2026h1:p10:x0:r24` — E - Finances › (x) Registration of charge at Registrar's › (xii) Balance confirmation to Auditors and renewal of short-term facility Non-Farm & Non-Development Finance: | charge: Rs.600/- Flat per Certificate Rs.3,000/- Flat (Per Tractor)
4. p10 `meezan_2026h1:p10:x0:r32` — E - Finances › (x) Registration of charge at Registrar's › (xiii) Agri Finance: › Processing charges* on fresh facility Development Finance: › Based Financing where applicable) Page | 8 | charge: At actual
5. p10 `meezan_2026h1:p10:x0:r31` — E - Finances › (x) Registration of charge at Registrar's › (xv) Commercial Ijarah (Equipment/ Processing Fee* Machinery/Vehicle) under Program Other Charges (Documentation, Valuation, | charge: Rs.3,500/-
6. p6 `meezan_2026h1:p6:x0:r3` — (vi) Amendment to Contract registration | charge: Rs.1,200/- (Flat)

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### meezan_2025h2__2026h1 #19 · old row · p16
`meezan_2025h2:p16:x0:r3`
> (xxi) SMS Alerts on Digital Transactions | charge: Free

candidates in the new version:
1. p15 `meezan_2026h1:p15:x0:r30` — 3. For Meezan Senior Citizen Accounts › - For rest of the debit cards, charges will be applicable as per prevailing SOC. › Premium customers will be offered one supplementary card be applied as per SOC. - Conversion rate on international transactions will be e …
2. p15 `meezan_2026h1:p15:x0:r32` — 3. For Meezan Senior Citizen Accounts › - For rest of the debit cards, charges will be applicable as per prevailing SOC. › In addition to this, Advance Tax on international transactions will be applied as follows: Filer Page | 13 | charge: 5% & Non-Filer: 10%
3. p15 `meezan_2026h1:p15:x0:r22` — 2. For Meezan Rupee Current Account and Asaan Current Account holders › (One - No charges on SMS Alerts subscription (1st time only). | charge: free primary card per account).
4. p17 `meezan_2026h1:p17:t0:r0` — M – Meezan Plus Account › (i) — Meezan Plus Account – SMS Alert (ADC – Digital Alerts Only) | c2: Free
5. p15 `meezan_2026h1:p15:x0:r7` — (xxiv) Pay anyone | charge: Rs.100/- per transaction
6. p15 `meezan_2026h1:p15:x0:r18` — 1. For Meezan Digital Accounts (MDA) › No charges on Debit Card issuance: Customer can select any one card from VISA Classic, Mastercard Classic, or PayPak Card (One primary card per account) along with | charge: free free delivery.

AI: align `u` · changes ``

your label:
- align: `r`
- changes: `row_remove A`
- source: ai-best-guess (was unsure; not checked against the PDF) · no 'SMS Alerts on Digital Transactions' row in new; Meezan Plus row is a different account

---

### meezan_2025h2__2026h1 #20 · old row · p12
`meezan_2025h2:p12:t0:r4`
> For SME/Commercial Customers: › 50 | fee pkr actual: 25,000

candidates in the new version:
1. p11 `meezan_2026h1:p11:t0:r3` — For SME/Commercial Customers: › 40 | fee pkr actual: 20,000
2. p11 `meezan_2026h1:p11:t0:r5` — For SME/Commercial Customers: › 100 | fee pkr actual: 50,000
3. p11 `meezan_2026h1:p11:t1:r8` — For SME/Commercial Customers: › 5,000 | fee pkr actual: 1,500,000
4. p11 `meezan_2026h1:p11:t0:r4` — For SME/Commercial Customers: › 50 | fee pkr actual: 25,000
5. p11 `meezan_2026h1:p11:t1:r1` — For SME/Commercial Customers: › 40 | fee pkr actual: 20,000
6. p11 `meezan_2026h1:p11:t1:r5` — For SME/Commercial Customers: › 500 | fee pkr actual: 250,000

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #21 · old row · p7
`meezan_2025h2:p7:x0:r0`
> (iii) Airway bill endorsement / Issuance of Shipping Guarantee | charge: Rs. 1,800/- (Flat)

candidates in the new version:
1. p6 `meezan_2026h1:p6:x0:r3` — (vi) Amendment to Contract registration | charge: Rs.1,200/- (Flat)
2. p9 `meezan_2026h1:p9:x0:r8` — D - Exports › (d) Transfer of export L/Cs | charge: Rs.1,800/- (Flat)
3. p6 `meezan_2026h1:p6:x0:r22` — (xxiii) Issuance of Freight Certificate for Imports on FOB | charge: Rs. 1000/-
4. p6 `meezan_2026h1:p6:x0:r0` — (iii) Airway bill endorsement / Issuance of Shipping Guarantee | charge: Rs. 1,800/- (Flat)
5. p13 `meezan_2026h1:p13:t0:r15` — cases › (v) — Issuance of Duplicate Pay order | c2: Rs.300/- (Flat) per instrument
6. p6 `meezan_2026h1:p6:x0:r18` — (xix) Handling of Import Usance bill under L/C | charge: Rs.1,000/- (Flat)

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #22 · old row · p2
`meezan_2025h2:p2:t0:r10`
> Charges › U – Communication Tariff — (vi) SWIFT Charges — Revision in Charges | page: 19

candidates in the new version:
1. p21 `meezan_2026h1:p21:x0:r3` — U - Communication Tariff › (i) Courier Charges › Within Country | charge: Rs. 100/- (per item)
2. p21 `meezan_2026h1:p21:x0:r12` — U - Communication Tariff › (v) Fax charges | charge: Rs. 100/- per page (inland)
3. p21 `meezan_2026h1:p21:x0:r2` — U - Communication Tariff › (i) Courier Charges › Within City | charge: Rs. 50/- (per item)
4. p21 `meezan_2026h1:p21:x0:r15` — U - Communication Tariff › (i) Courier Charges › (vi) SWIFT Charges › SWIFT charges Foreign | charge: Rs. 600/-
5. p21 `meezan_2026h1:p21:x0:r18` — U - Communication Tariff › (a) Account Opening | charge: Rs. 1,000/- (one time)
6. p21 `meezan_2026h1:p21:x0:r13` — U - Communication Tariff › (v) Fax charges | charge: Rs. 200/- per page (foreign)

AI: align `r` · changes `row_remove N` · p2 revision-summary row; revision-summary row, not a service

your label:
- align: `r`
- changes: `row_remove N`

---

### meezan_2025h2__2026h1 #23 · old row · p11
`meezan_2025h2:p11:x0:r16`
> E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › (viii) Redemption of property. Fee to be recovered from the party when bank fees) officers are called before Registrar for redemption | charge: Rs. 2,500/- Flat per property plus legal / vendor

candidates in the new version:
1. p10 `meezan_2026h1:p10:x0:r12` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › Conducted by External Vendor | charge: At actual
2. p10 `meezan_2026h1:p10:x0:r11` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › Outside city | charge: At actual
3. p10 `meezan_2026h1:p10:x0:r16` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › (viii) Redemption of property. Fee to be recovered from the party when bank fees) officers are called before Registrar for redemption | charge: Rs. 2,500/- Flat per prope …
4. p10 `meezan_2026h1:p10:x0:r18` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › (ix) Registration with SECP & Lawyer's charges for both Private & Public Ltd. Cos. where charge on current/fixed assets is registered | charge: At actual (Inclusive of le …
5. p10 `meezan_2026h1:p10:x0:r10` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: | charge: Rs. 2,400/- for Corporate Clients
6. p10 `meezan_2026h1:p10:x0:r9` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: | charge: Rs. 1,200/- for SME/Commercial Clients

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### meezan_2025h2__2026h1 #24 · old row · p7
`meezan_2025h2:p7:x0:r18`
> (xix) Handling of Import Usance bill under L/C | charge: Rs.1,000/- (Flat)

candidates in the new version:
1. p6 `meezan_2026h1:p6:x0:r18` — (xix) Handling of Import Usance bill under L/C | charge: Rs.1,000/- (Flat)
2. p9 `meezan_2026h1:p9:x0:r8` — D - Exports › (d) Transfer of export L/Cs | charge: Rs.1,800/- (Flat)
3. p6 `meezan_2026h1:p6:x0:r19` — (xx) Handling charges on Import Account Payments / Import Collection documents whether under contract or not / Import Advance Payments | charge: Rs.1,500/-
4. p6 `meezan_2026h1:p6:x0:r0` — (iii) Airway bill endorsement / Issuance of Shipping Guarantee | charge: Rs. 1,800/- (Flat)
5. p9 `meezan_2026h1:p9:x0:r26` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xiii) Service Charges for document handling & reporting to SBP for (Subject charges will not apply where Istisna / Overdue Export Bill Tijarah is involved) | charge: Rs.1,000/- per Expo …
6. p9 `meezan_2026h1:p9:x0:r9` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (ii) Documents sent to other local Banks under restricted Letters of Credit | charge: Rs.1,000/- (Flat)

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2025h2__2026h1 #25 · old row · p13
`meezan_2025h2:p13:t0:r4`
> cases › Acc. Type | non premium free: Non- Premium | premium free: Premium | meezan plus not applicable: Meezan Plus

candidates in the new version:
1. p15 `meezan_2026h1:p15:x0:r30` — 3. For Meezan Senior Citizen Accounts › - For rest of the debit cards, charges will be applicable as per prevailing SOC. › Premium customers will be offered one supplementary card be applied as per SOC. - Conversion rate on international transactions will be e …
2. p12 `meezan_2026h1:p12:t0:r2` — cases › Saving A/C / Remunerative Current A/C | non premium free: Rs.25 per leaf | premium free: Free | meezan plus not applicable: Free
3. p12 `meezan_2026h1:p12:t0:r5` — cases › Current A/C | non premium free: Rs.7 per leaf | premium free: Rs.7 per leaf | meezan plus not applicable: Not Applicable
4. p17 `meezan_2026h1:p17:t0:r6` — M – Meezan Plus Account › (ii) — Duplicate Statement of Account | c2: Free
5. p12 `meezan_2026h1:p12:t0:r4` — cases › Acc. Type | non premium free: Non- Premium | premium free: Premium | meezan plus not applicable: Meezan Plus
6. p12 `meezan_2026h1:p12:t0:r6` — cases › Saving A/C / Remunerative Current A/C | non premium free: Free | premium free: Rs.7 per leaf | meezan plus not applicable: Rs.7 per leaf

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### meezan_2025h2__2026h1 #26 · old row · p16
`meezan_2025h2:p16:x0:r14`
> (xxviii) POS Acquiring: › Merchant Discount Charges Up to | charge: 2.5% (Negotiable)

candidates in the new version:
1. p15 `meezan_2026h1:p15:x0:r15` — (xxvii) E-Commerce Acquiring: › Annual Charges Up to | charge: Rs. 30,000 (Negotiable)
2. p15 `meezan_2026h1:p15:x0:r14` — (xxvii) E-Commerce Acquiring: › One Time Merchant on-boarding fee Up to | charge: Rs. 50,000 (Negotiable)
3. p15 `meezan_2026h1:p15:x0:r11` — (xxvi) POS Acquiring: › Rent per POS per month Up to | charge: Rs. 5,000/- (Negotiable)
4. p6 `meezan_2026h1:p6:x0:r20` — (xxi) Financial Instrument Handling Charges | charge: Rs. 100/- per request
5. p15 `meezan_2026h1:p15:x0:r13` — (xxvii) E-Commerce Acquiring: › Merchant Discount Charges Up to | charge: 3% (Negotiable)
6. p15 `meezan_2026h1:p15:x0:r10` — (xxvi) POS Acquiring: › Merchant Discount Charges Up to | charge: 2.5% (Negotiable)

AI: align `6` · changes `row_move N` · (xxviii) -> (xxvi)

your label:
- align: `6`
- changes: `row_move N`

---

### meezan_2025h2__2026h1 #27 · old row · p8
`meezan_2025h2:p8:t0:r26`
> B - Inland Letter of Credit › 17,500,001 — 20,000,000 | per quarter or part thereof: 168,750 | subsequent quarter or part thereof: 84,375

candidates in the new version:
1. p7 `meezan_2026h1:p7:t0:r20` — B - Inland Letter of Credit › 8,500,001 — 9,000,000 | per quarter or part thereof: 78,750 | subsequent quarter or part thereof: 39,375
2. p7 `meezan_2026h1:p7:t0:r16` — B - Inland Letter of Credit › 6,500,001 — 7,000,000 | per quarter or part thereof: 60,750 | subsequent quarter or part thereof: 30,375
3. p7 `meezan_2026h1:p7:t0:r12` — B - Inland Letter of Credit › 4,500,001 — 5,000,000 | per quarter or part thereof: 42,750 | subsequent quarter or part thereof: 21,375
4. p7 `meezan_2026h1:p7:t0:r8` — B - Inland Letter of Credit › 2,500,001 — 3,000,000 | per quarter or part thereof: 24,750 | subsequent quarter or part thereof: 12,375
5. p7 `meezan_2026h1:p7:t0:r26` — B - Inland Letter of Credit › 17,500,001 — 20,000,000 | per quarter or part thereof: 168,750 | subsequent quarter or part thereof: 84,375
6. p7 `meezan_2026h1:p7:t0:r6` — B - Inland Letter of Credit › 1,500,001 — 2,000,000 | per quarter or part thereof: 15,750 | subsequent quarter or part thereof: 7,875

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### meezan_2025h2__2026h1 #28 · old row · p8
`meezan_2025h2:p8:t0:r25`
> B - Inland Letter of Credit › 15,000,001 — 17,500,000 | per quarter or part thereof: 146,250 | subsequent quarter or part thereof: 73,125

candidates in the new version:
1. p7 `meezan_2026h1:p7:t0:r15` — B - Inland Letter of Credit › 6,000,001 — 6,500,000 | per quarter or part thereof: 56,250 | subsequent quarter or part thereof: 28,125
2. p7 `meezan_2026h1:p7:t0:r19` — B - Inland Letter of Credit › 8,000,001 — 8,500,000 | per quarter or part thereof: 74,250 | subsequent quarter or part thereof: 37,125
3. p7 `meezan_2026h1:p7:t0:r11` — B - Inland Letter of Credit › 4,000,001 — 4,500,000 | per quarter or part thereof: 38,250 | subsequent quarter or part thereof: 19,125
4. p7 `meezan_2026h1:p7:t0:r7` — B - Inland Letter of Credit › 2,000,001 — 2,500,000 | per quarter or part thereof: 20,250 | subsequent quarter or part thereof: 10,125
5. p7 `meezan_2026h1:p7:t0:r49` — B - Inland Letter of Credit › 75,000,001 — 77,500,000 | per quarter or part thereof: 686,250 | subsequent quarter or part thereof: 343,125
6. p7 `meezan_2026h1:p7:t0:r25` — B - Inland Letter of Credit › 15,000,001 — 17,500,000 | per quarter or part thereof: 146,250 | subsequent quarter or part thereof: 73,125

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### meezan_2025h2__2026h1 #29 · old row · p11
`meezan_2025h2:p11:x0:r17`
> E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › (ix) Registration with SECP & Lawyer's charges for both Private & Public Ltd. Cos. where charge on current/fixed assets is registered | charge: At actual (Inclusive of legal / vendor fees)

candidates in the new version:
1. p10 `meezan_2026h1:p10:x0:r18` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › (ix) Registration with SECP & Lawyer's charges for both Private & Public Ltd. Cos. where charge on current/fixed assets is registered | charge: At actual (Inclusive of le …
2. p10 `meezan_2026h1:p10:x0:r9` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: | charge: Rs. 1,200/- for SME/Commercial Clients
3. p10 `meezan_2026h1:p10:x0:r11` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › Outside city | charge: At actual
4. p10 `meezan_2026h1:p10:x0:r17` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › (ix) Registration with SECP & Lawyer's charges for both Private & Public Ltd. Cos. where charge on current/fixed assets is registered | charge: At actual (Inclusive of le …
5. p10 `meezan_2026h1:p10:x0:r10` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: | charge: Rs. 2,400/- for Corporate Clients
6. p10 `meezan_2026h1:p10:x0:r12` — E - Finances › (v) Charges on Inspection of Stock, not Conducted by the bank's officer: › Conducted by External Vendor | charge: At actual

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #30 · old row · p7
`meezan_2025h2:p7:x0:r23`
> (xxiv) FOC ( | charge: Free of Cost) F.I Rs. 1,200/- per FOC

candidates in the new version:
1. p6 `meezan_2026h1:p6:x0:r23` — (xxiv) FOC ( | charge: Free of Cost) F.I Rs. 1,200/- per FOC
2. p6 `meezan_2026h1:p6:x0:r22` — (xxiii) Issuance of Freight Certificate for Imports on FOB | charge: Rs. 1000/-
3. p15 `meezan_2026h1:p15:x0:r7` — (xxiv) Pay anyone | charge: Rs.100/- per transaction
4. p18 `meezan_2026h1:p18:x0:r2` — N - Meezan Roshan Digital Account › Debit Card only. › **System will check monthly average balance of For e.g: If annual fee of card is applicable in the month of May '2025, system will check average balance of April '2025 only. In the first month of opening a …
5. p6 `meezan_2026h1:p6:x0:r24` — (xxv) L/C by Full SWIFT | charge: Rs. 2,200/-
6. p21 `meezan_2026h1:p21:x0:r13` — U - Communication Tariff › (v) Fax charges | charge: Rs. 200/- per page (foreign)

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2025h2__2026h1 #31 · old row · p7
`meezan_2025h2:p7:x0:r3`
> (vi) Amendment to Contract registration | charge: Rs.1,200/- (Flat)

candidates in the new version:
1. p10 `meezan_2026h1:p10:x0:r24` — E - Finances › (x) Registration of charge at Registrar's › (xii) Balance confirmation to Auditors and renewal of short-term facility Non-Farm & Non-Development Finance: | charge: Rs.600/- Flat per Certificate Rs.3,000/- Flat (Per Tractor)
2. p6 `meezan_2026h1:p6:x0:r3` — (vi) Amendment to Contract registration | charge: Rs.1,200/- (Flat)
3. p6 `meezan_2026h1:p6:x0:r10` — (xii) Remittance against import without opening of L/C / Registration of Contract Plus, Swift / FDD Charges | charge: 0.18%, minimum Rs. 1,875/-
4. p20 `meezan_2026h1:p20:x0:r12` — R - Meezan Consumer Ease › (iii) Handling Charges for Designation of bank on behalf of applicant in State Bank of Pakistan, pertaining to cases Dividend, IT & Digital Services, Profit and Head Office Expenses, Investment Abroad by Resident and also RFT Agreeme …
5. p20 `meezan_2026h1:p20:x0:r11` — R - Meezan Consumer Ease › (ii) Handling Charges for Registration of shares with the Exchange Policy Department (SBP) in relation to Foreign Direct Investment (FDI) | charge: Rs. 3,000 (Flat) per case
6. p6 `meezan_2026h1:p6:x0:r2` — (v) Registration of contract for Import on consignment basis | charge: 0.18%, minimum Rs. 2,500/-

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### meezan_2025h2__2026h1 #32 · old row · p22
`meezan_2025h2:p22:x0:r14`
> V - Capital Market › (d) Transaction Charges | charge: 0.1% of the market value of shares

candidates in the new version:
1. p21 `meezan_2026h1:p21:x0:r23` — U - Communication Tariff › (i) Meezan Custodial Services –MCS › (ii) Charges for collection of e-dividend whichever is higher (subject to negotiation of rates on MBL discretion) | charge: Rs. 50/- per transaction or Rs. 50,000/-
2. p18 `meezan_2026h1:p18:x0:r2` — N - Meezan Roshan Digital Account › Debit Card only. › **System will check monthly average balance of For e.g: If annual fee of card is applicable in the month of May '2025, system will check average balance of April '2025 only. In the first month of opening a …
3. p15 `meezan_2026h1:p15:x0:r4` — whichever is lower | charge: 0.1% of the transaction amount or Rs. 200,
4. p19 `meezan_2026h1:p19:x0:r6` — O - Ijarah › (v) Documentation Charges | charge: At actual
5. p19 `meezan_2026h1:p19:x0:r12` — O - Ijarah › (ix) Vehicle Repossession Charges › Outside the City charges Actual / upto | charge: Rs. 70,000/-
6. p21 `meezan_2026h1:p21:x0:r21` — U - Communication Tariff › (d) Transaction Charges | charge: 0.1% of the market value of shares

AI: align `6` · changes `none` · section heading differs because of extraction

your label:
- align: `6`
- changes: `none`

---

### meezan_2025h2__2026h1 #33 · old row · p10
`meezan_2025h2:p10:x0:r9`
> D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (ii) Documents sent to other local Banks under restricted Letters of Credit | charge: Rs.1,000/- (Flat)

candidates in the new version:
1. p9 `meezan_2026h1:p9:x0:r30` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xvii) Correspondence / SWIFT charges | charge: Rs. 850/-
2. p9 `meezan_2026h1:p9:x0:r12` — D - Exports › (a) Clean | charge: Rs.100/- (Flat)
3. p9 `meezan_2026h1:p9:x0:r18` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (iv) Collections › For IFRE application | charge: Rs. 2,000/-
4. p9 `meezan_2026h1:p9:x0:r20` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (viii) Issuance of EE NOC to other banks | charge: Rs.1,000/- per Case
5. p9 `meezan_2026h1:p9:x0:r9` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (ii) Documents sent to other local Banks under restricted Letters of Credit | charge: Rs.1,000/- (Flat)
6. p9 `meezan_2026h1:p9:x0:r25` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (iv) Collections › Min | charge: Rs.2,000/-

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### meezan_2025h2__2026h1 #34 · old row · p16
`meezan_2025h2:p16:x0:r12`
> (xxvii) Express Card Delivery Fee | charge: Rs.200/-

candidates in the new version:
1. p10 `meezan_2026h1:p10:x0:r5` — E - Finances › (i) Arrangement, servicing fee and As per agreed terms › (iii) Issuance of delivery order against pledge discretion of Regional Manager) owned by bank -Within city: | charge: Rs. 600/- per delivery order (upto 50% waiver at
2. p15 `meezan_2026h1:p15:x0:r8` — (xxv) Express Card Delivery Fee | charge: Rs.200/-
3. p9 `meezan_2026h1:p9:x0:r12` — D - Exports › (a) Clean | charge: Rs.100/- (Flat)
4. p20 `meezan_2026h1:p20:x0:r1` — R - Meezan Consumer Ease › (i) Processing Fee – Consumer Ease | charge: Rs. 2,200/-
5. p18 `meezan_2026h1:p18:x0:r2` — N - Meezan Roshan Digital Account › Debit Card only. › **System will check monthly average balance of For e.g: If annual fee of card is applicable in the month of May '2025, system will check average balance of April '2025 only. In the first month of opening a …
6. p15 `meezan_2026h1:p15:x0:r18` — 1. For Meezan Digital Accounts (MDA) › No charges on Debit Card issuance: Customer can select any one card from VISA Classic, Mastercard Classic, or PayPak Card (One primary card per account) along with | charge: free free delivery.

AI: align `2` · changes `row_move N` · (xxvii) -> (xxv)

your label:
- align: `2`
- changes: `row_move N`

---

### meezan_2025h2__2026h1 #35 · new row · p4
`meezan_2026h1:p4:t0:r11`
> Amount in PKR › 4,000,001 — 4,500,000 | 1st quarter or part thereof: 21,250 | subsequent quarters or part thereof: 10,625

candidates in the old version:
1. p5 `meezan_2025h2:p5:t0:r37` — Amount in PKR › 45,000,001 — 47,500,000 | 1st quarter or part thereof: 231,250 | subsequent quarters or part thereof: 115,625
2. p5 `meezan_2025h2:p5:t0:r11` — Amount in PKR › 4,000,001 — 4,500,000 | 1st quarter or part thereof: 21,250 | subsequent quarters or part thereof: 10,625
3. p5 `meezan_2025h2:p5:t0:r41` — Amount in PKR › 55,000,001 — 57,500,000 | 1st quarter or part thereof: 281,250 | subsequent quarters or part thereof: 140,625
4. p5 `meezan_2025h2:p5:t0:r19` — Amount in PKR › 8,000,001 — 8,500,000 | 1st quarter or part thereof: 41,250 | subsequent quarters or part thereof: 20,625
5. p5 `meezan_2025h2:p5:t0:r7` — Amount in PKR › 2,000,001 — 2,500,000 | 1st quarter or part thereof: 11,250 | subsequent quarters or part thereof: 5,625
6. p5 `meezan_2025h2:p5:t0:r15` — Amount in PKR › 6,000,001 — 6,500,000 | 1st quarter or part thereof: 31,250 | subsequent quarters or part thereof: 15,625

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### meezan_2025h2__2026h1 #36 · new row · p8
`meezan_2026h1:p8:t0:r8`
> B - Inland Letter of Credit › From To › 2,500,001 — 3,000,000 | per quarter or part thereof: 22,000 | subsequent quarter or part thereof: 11,000

candidates in the old version:
1. p9 `meezan_2025h2:p9:t0:r7` — B - Inland Letter of Credit › From To › 2,000,001 — 2,500,000 | per quarter or part thereof: 18,000 | subsequent quarter or part thereof: 9,000
2. p9 `meezan_2025h2:p9:t0:r28` — B - Inland Letter of Credit › From To › 22,500,001 — 25,000,000 | per quarter or part thereof: 190,000 | subsequent quarter or part thereof: 95,000
3. p9 `meezan_2025h2:p9:t0:r27` — B - Inland Letter of Credit › From To › 20,000,001 — 22,500,000 | per quarter or part thereof: 170,000 | subsequent quarter or part thereof: 85,000
4. p9 `meezan_2025h2:p9:t0:r8` — B - Inland Letter of Credit › From To › 2,500,001 — 3,000,000 | per quarter or part thereof: 22,000 | subsequent quarter or part thereof: 11,000
5. p9 `meezan_2025h2:p9:t0:r30` — B - Inland Letter of Credit › From To › 27,500,001 — 30,000,000 | per quarter or part thereof: 230,000 | subsequent quarter or part thereof: 115,000
6. p9 `meezan_2025h2:p9:t0:r9` — B - Inland Letter of Credit › From To › 3,000,001 — 3,500,000 | per quarter or part thereof: 26,000 | subsequent quarter or part thereof: 13,000

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #37 · new row · p10
`meezan_2026h1:p10:x0:r4`
> E - Finances › (i) Arrangement, servicing fee and As per agreed terms › (ii) Stamp duty on legal agreements, valuation charges, search report charges & legal charges | charge: At actual

candidates in the old version:
1. p22 `meezan_2025h2:p22:x0:r15` — V - Capital Market › (e) CDC / NCCPL Charges | charge: At actual
2. p7 `meezan_2025h2:p7:x0:r9` — (xi) Correspondents’ reimbursement charges | charge: At actual
3. p11 `meezan_2025h2:p11:x0:r4` — E - Finances › (i) Arrangement, servicing fee and As per agreed terms › (ii) Stamp duty on legal agreements, valuation charges, search report charges & legal charges | charge: At actual
4. p11 `meezan_2025h2:p11:x0:r32` — E - Finances › (x) Registration of charge at Registrar's › (xiii) Agri Finance: › Processing charges* on fresh facility Development Finance: › Based Financing where applicable) Page | 8 | charge: At actual
5. p11 `meezan_2025h2:p11:x0:r5` — E - Finances › (i) Arrangement, servicing fee and As per agreed terms › (iii) Issuance of delivery order against pledge discretion of Regional Manager) owned by bank -Within city: | charge: Rs. 600/- per delivery order (upto 50% waiver at
6. p21 `meezan_2025h2:p21:x0:r2` — S - Meezan Apni Bike › (ii) Documentation Charges | charge: At Actual

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### meezan_2025h2__2026h1 #38 · new row · p19
`meezan_2026h1:p19:x0:r8`
> O - Ijarah › (vii) Out station verification distance | charge: Rs. 500/- to Rs.1,000/- depending upon

candidates in the old version:
1. p7 `meezan_2025h2:p7:x0:r4` — (vii) Acceptance for Import on consignment (Contract) basis | charge: 0.15%, minimum Rs. 500/-
2. p10 `meezan_2025h2:p10:x0:r19` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (vii) Export Performance Verification | charge: Rs.1,000/- per EE-Form
3. p7 `meezan_2025h2:p7:x0:r2` — (v) Registration of contract for Import on consignment basis | charge: 0.15%, minimum Rs. 2,000/-
4. p20 `meezan_2025h2:p20:t0:r4` — M – Meezan Plus Account › (vii) — Out station verification | c2: Rs. 500/- to Rs.1,000/- depending upon distance
5. p7 `meezan_2025h2:p7:x0:r3` — (vi) Amendment to Contract registration | charge: Rs.1,200/- (Flat)
6. p10 `meezan_2025h2:p10:x0:r25` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (iv) Collections › Min | charge: Rs.2,000/-

AI: align `4` · changes `none` · section heading differs because of extraction

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #39 · new row · p6
`meezan_2026h1:p6:x0:r12`
> (xiv) L/C Cancellation | charge: Rs. 2,500/- Plus Rs. 850/- SWIFT charges

candidates in the old version:
1. p7 `meezan_2025h2:p7:x0:r10` — (xii) Remittance against import without opening of L/C / Registration of Contract Plus, Swift / FDD Charges | charge: 0.15%, minimum Rs. 1,500/-
2. p7 `meezan_2025h2:p7:x0:r25` — (xxvi) L/C Amendment by SWIFT | charge: Rs. 850/-
3. p2 `meezan_2025h2:p2:t0:r3` — Charges › A – Trade Import - Acceptance of Bills under L/C — (xiv) LC Cancellation -SWIFT Charges (xxvi) LC amendment by SWIFT (xxvii) Correspondence / Payment through SWIFT (xxv) LC by full SWIFT — Revision in Charges | page: 4
4. p7 `meezan_2025h2:p7:x0:r12` — (xiv) L/C Cancellation | charge: Rs. 2,000/- Plus Rs. 850/- SWIFT charges
5. p10 `meezan_2025h2:p10:x0:r30` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (xvii) Correspondence / SWIFT charges | charge: Rs. 850/-
6. p7 `meezan_2025h2:p7:x0:r24` — (xxv) L/C by Full SWIFT | charge: Rs. 2,000/-

AI: align `4` · changes `cell_edit V charge` · 2,000 -> 2,500; L/C cancellation 2,000 -> 2,500

your label:
- align: `4`
- changes: `cell_edit V charge`

---

### meezan_2025h2__2026h1 #40 · new row · p19
`meezan_2026h1:p19:x0:r22`
> O - Ijarah › (i) Upfront Processing Fee | charge: Rs.10,000/-

candidates in the old version:
1. p19 `meezan_2025h2:p19:x0:r29` — N - Meezan Roshan Digital Account › (i) Domestic Vehicle – Upfront Processing | charge: Rs. 3,100/- per Car Ijarah Case
2. p11 `meezan_2025h2:p11:x0:r31` — E - Finances › (x) Registration of charge at Registrar's › (xv) Commercial Ijarah (Equipment/ Processing Fee* Machinery/Vehicle) under Program Other Charges (Documentation, Valuation, | charge: Rs.3,500/-
3. p19 `meezan_2025h2:p19:x0:r21` — N - Meezan Roshan Digital Account › (x) Roshan Apna Ghar Upfront Processing Fees – | charge: Rs. 4,000/-
4. p19 `meezan_2025h2:p19:x0:r32` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › (iii) Fleet Ijarah – Upfront Processing Fee Cars) Page | 16 | charge: Rs. 8,000/- per case (Irr …
5. p20 `meezan_2025h2:p20:t1:r0` — P - Easy Home - Islamic Housing Finance › (i) — Upfront Processing Fee | c2: Rs. 8,000/-
6. p19 `meezan_2025h2:p19:x0:r31` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › (ii) Commercial New Vehicle (below million) – Upfront Processing Fee | charge: Rs.2.0 Rs. 2,500 …

AI: align `5?` · changes `cell_edit V charge` · Easy Home 8,000 -> 10,000; heading wrong; Easy Home processing 8,000 -> 10,000

your label:
- align: `5?`
- changes: `cell_edit V charge`

---

### meezan_2025h2__2026h1 #41 · new row · p17
`meezan_2026h1:p17:t0:r5`
> M – Meezan Plus Account › (ii) — Intercity Clearing through NIFT Stop Payment Request Balance Confirmation / Account Maintenance Certificate Pay Order / Return Cancellation | c2: Free Free Free Free

candidates in the old version:
1. p18 `meezan_2025h2:p18:t0:r4` — M – Meezan Plus Account › (ii) — Annual Fee of Debit Cards: Meezan PayPak Debit Card Meezan VISA Silver Debit Card Meezan Master Classic Debit Card Meezan VISA– Gold Debit Card Intercity Clearing through NIFT Stop Payment Request Balance Confirmation / Account …
2. p18 `meezan_2025h2:p18:t0:r3` — M – Meezan Plus Account › (ii) — Meezan Plus Accounts SMS Alert (all transactions) | c2: Free
3. p14 `meezan_2025h2:p14:t0:r12` — cases › (ii) — Pay order Issuance | c2: Free
4. p19 `meezan_2025h2:p19:x0:r19` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › (viii) Balance Confirmation Certificate | charge: Free
5. p20 `meezan_2025h2:p20:t0:r0` — M – Meezan Plus Account › note | note: _____________________________________________________________________________________________________________________________________________________________________________________________________________
6. p18 `meezan_2025h2:p18:t0:r0` — M – Meezan Plus Account › (i) — Meezan Plus Account – SMS Alert (ADC – Digital Alerts Only) | c2: Free

AI: align `1` · changes `row_split N` · new row is part of a merged old row; debit-card fees separated from this row; values still Free

your label:
- align: `1`
- changes: `row_split N`

---

### meezan_2025h2__2026h1 #42 · new row · p8
`meezan_2026h1:p8:t0:r42`
> B - Inland Letter of Credit › From To › 57,500,001 — 60,000,000 | per quarter or part thereof: 470,000 | subsequent quarter or part thereof: 235,000

candidates in the old version:
1. p9 `meezan_2025h2:p9:t0:r7` — B - Inland Letter of Credit › From To › 2,000,001 — 2,500,000 | per quarter or part thereof: 18,000 | subsequent quarter or part thereof: 9,000
2. p9 `meezan_2025h2:p9:t0:r5` — B - Inland Letter of Credit › From To › 1,000,001 — 1,500,000 | per quarter or part thereof: 10,000 | subsequent quarter or part thereof: 5,000
3. p9 `meezan_2025h2:p9:t0:r42` — B - Inland Letter of Credit › From To › 57,500,001 — 60,000,000 | per quarter or part thereof: 470,000 | subsequent quarter or part thereof: 235,000
4. p9 `meezan_2025h2:p9:t0:r43` — B - Inland Letter of Credit › From To › 60,000,001 — 62,500,000 | per quarter or part thereof: 490,000 | subsequent quarter or part thereof: 245,000
5. p9 `meezan_2025h2:p9:t0:r41` — B - Inland Letter of Credit › From To › 55,000,001 — 57,500,000 | per quarter or part thereof: 450,000 | subsequent quarter or part thereof: 225,000
6. p9 `meezan_2025h2:p9:t0:r14` — B - Inland Letter of Credit › From To › 5,500,001 — 6,000,000 | per quarter or part thereof: 46,000 | subsequent quarter or part thereof: 23,000

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### meezan_2025h2__2026h1 #43 · new row · p7
`meezan_2026h1:p7:t0:r54`
> B - Inland Letter of Credit › 87,500,001 — 90,000,000 | per quarter or part thereof: 798,750 | subsequent quarter or part thereof: 399,375

candidates in the old version:
1. p8 `meezan_2025h2:p8:t0:r46` — B - Inland Letter of Credit › 67,500,001 — 70,000,000 | per quarter or part thereof: 618,750 | subsequent quarter or part thereof: 309,375
2. p8 `meezan_2025h2:p8:t0:r8` — B - Inland Letter of Credit › 2,500,001 — 3,000,000 | per quarter or part thereof: 24,750 | subsequent quarter or part thereof: 12,375
3. p8 `meezan_2025h2:p8:t0:r50` — B - Inland Letter of Credit › 77,500,001 — 80,000,000 | per quarter or part thereof: 708,750 | subsequent quarter or part thereof: 354,375
4. p8 `meezan_2025h2:p8:t0:r20` — B - Inland Letter of Credit › 8,500,001 — 9,000,000 | per quarter or part thereof: 78,750 | subsequent quarter or part thereof: 39,375
5. p8 `meezan_2025h2:p8:t0:r54` — B - Inland Letter of Credit › 87,500,001 — 90,000,000 | per quarter or part thereof: 798,750 | subsequent quarter or part thereof: 399,375
6. p8 `meezan_2025h2:p8:t0:r12` — B - Inland Letter of Credit › 4,500,001 — 5,000,000 | per quarter or part thereof: 42,750 | subsequent quarter or part thereof: 21,375

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### meezan_2025h2__2026h1 #44 · new row · p21
`meezan_2026h1:p21:x0:r4`
> U - Communication Tariff › (i) Courier Charges › Overseas Destinations | charge: At actual, min. Rs. 3,500/- (per 500 grams)

candidates in the old version:
1. p21 `meezan_2025h2:p21:x0:r20` — S - Meezan Apni Bike › (i) Courier Charges › Within Country | charge: Rs. 100/- (per item)
2. p10 `meezan_2025h2:p10:x0:r31` — D - Exports › (c) Confirmation, Advising & Maximum - case to case basis › (iv) Collections › ( xviii ) International Courier Page | 7 | charge: At actual, minimum Rs. 7,000/- per 500 grams
3. p21 `meezan_2025h2:p21:x0:r19` — S - Meezan Apni Bike › (i) Courier Charges › Within City | charge: Rs. 50/- (per item)
4. p21 `meezan_2025h2:p21:x0:r22` — S - Meezan Apni Bike › (i) Courier Charges › (ii) Registered Post Foreign | charge: Rs. 150/- per 50 grams
5. p21 `meezan_2025h2:p21:x0:r21` — S - Meezan Apni Bike › (i) Courier Charges › Overseas Destinations | charge: At actual, min. Rs. 3,500/- (per 500 grams)
6. p2 `meezan_2025h2:p2:t0:r10` — Charges › U – Communication Tariff — (vi) SWIFT Charges — Revision in Charges | page: 19

AI: align `5` · changes `none` · section heading differs because of extraction

your label:
- align: `5`
- changes: `none`

---

### meezan_2025h2__2026h1 #45 · new row · p4
`meezan_2026h1:p4:t0:r53`
> Amount in PKR › 85,000,001 — 87,500,000 | 1st quarter or part thereof: 431,250 | subsequent quarters or part thereof: 215,625

candidates in the old version:
1. p5 `meezan_2025h2:p5:t0:r53` — Amount in PKR › 85,000,001 — 87,500,000 | 1st quarter or part thereof: 431,250 | subsequent quarters or part thereof: 215,625
2. p5 `meezan_2025h2:p5:t0:r45` — Amount in PKR › 65,000,001 — 67,500,000 | 1st quarter or part thereof: 331,250 | subsequent quarters or part thereof: 165,625
3. p5 `meezan_2025h2:p5:t0:r19` — Amount in PKR › 8,000,001 — 8,500,000 | 1st quarter or part thereof: 41,250 | subsequent quarters or part thereof: 20,625
4. p5 `meezan_2025h2:p5:t0:r37` — Amount in PKR › 45,000,001 — 47,500,000 | 1st quarter or part thereof: 231,250 | subsequent quarters or part thereof: 115,625
5. p5 `meezan_2025h2:p5:t0:r7` — Amount in PKR › 2,000,001 — 2,500,000 | 1st quarter or part thereof: 11,250 | subsequent quarters or part thereof: 5,625
6. p5 `meezan_2025h2:p5:t0:r15` — Amount in PKR › 6,000,001 — 6,500,000 | 1st quarter or part thereof: 31,250 | subsequent quarters or part thereof: 15,625

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### meezan_2025h2__2026h1 #46 · new row · p8
`meezan_2026h1:p8:t0:r57`
> B - Inland Letter of Credit › From To › 95,000,001 — 97,500,000 | per quarter or part thereof: 770,000 | subsequent quarter or part thereof: 385,000

candidates in the old version:
1. p9 `meezan_2025h2:p9:t0:r7` — B - Inland Letter of Credit › From To › 2,000,001 — 2,500,000 | per quarter or part thereof: 18,000 | subsequent quarter or part thereof: 9,000
2. p9 `meezan_2025h2:p9:t0:r5` — B - Inland Letter of Credit › From To › 1,000,001 — 1,500,000 | per quarter or part thereof: 10,000 | subsequent quarter or part thereof: 5,000
3. p9 `meezan_2025h2:p9:t0:r37` — B - Inland Letter of Credit › From To › 45,000,001 — 47,500,000 | per quarter or part thereof: 370,000 | subsequent quarter or part thereof: 185,000
4. p9 `meezan_2025h2:p9:t0:r20` — B - Inland Letter of Credit › From To › 8,500,001 — 9,000,000 | per quarter or part thereof: 70,000 | subsequent quarter or part thereof: 35,000
5. p9 `meezan_2025h2:p9:t0:r57` — B - Inland Letter of Credit › From To › 95,000,001 — 97,500,000 | per quarter or part thereof: 770,000 | subsequent quarter or part thereof: 385,000
6. p9 `meezan_2025h2:p9:t0:r56` — B - Inland Letter of Credit › From To › 92,500,001 — 95,000,000 | per quarter or part thereof: 750,000 | subsequent quarter or part thereof: 375,000

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### meezan_2025h2__2026h1 #47 · new row · p21
`meezan_2026h1:p21:x0:r6`
> U - Communication Tariff › (i) Courier Charges › Additional grams or part thereof. | charge: Rs. 50/- for each subsequent 50

candidates in the old version:
1. p21 `meezan_2025h2:p21:x0:r22` — S - Meezan Apni Bike › (i) Courier Charges › (ii) Registered Post Foreign | charge: Rs. 150/- per 50 grams
2. p21 `meezan_2025h2:p21:x0:r23` — S - Meezan Apni Bike › (i) Courier Charges › Additional grams or part thereof. Page | 18 | charge: Rs. 50/- for each subsequent 50
3. p2 `meezan_2025h2:p2:t0:r10` — Charges › U – Communication Tariff — (vi) SWIFT Charges — Revision in Charges | page: 19
4. p21 `meezan_2025h2:p21:x0:r21` — S - Meezan Apni Bike › (i) Courier Charges › Overseas Destinations | charge: At actual, min. Rs. 3,500/- (per 500 grams)
5. p22 `meezan_2025h2:p22:x0:r1` — V - Capital Market › Additional grams or part thereof. | charge: Rs. 25/- for each subsequent 50
6. p22 `meezan_2025h2:p22:x0:r4` — V - Capital Market › (iv) Ordinary Mail › Local | charge: Rs. 25/- per 50 grams or part thereof.

AI: align `2` · changes `none` · section heading differs because of extraction

your label:
- align: `2`
- changes: `none`

---

### meezan_2025h2__2026h1 #48 · new row · p4
`meezan_2026h1:p4:t0:r15`
> Amount in PKR › 6,000,001 — 6,500,000 | 1st quarter or part thereof: 31,250 | subsequent quarters or part thereof: 15,625

candidates in the old version:
1. p5 `meezan_2025h2:p5:t0:r11` — Amount in PKR › 4,000,001 — 4,500,000 | 1st quarter or part thereof: 21,250 | subsequent quarters or part thereof: 10,625
2. p5 `meezan_2025h2:p5:t0:r45` — Amount in PKR › 65,000,001 — 67,500,000 | 1st quarter or part thereof: 331,250 | subsequent quarters or part thereof: 165,625
3. p5 `meezan_2025h2:p5:t0:r13` — Amount in PKR › 5,000,001 — 5,500,000 | 1st quarter or part thereof: 26,250 | subsequent quarters or part thereof: 13,125
4. p5 `meezan_2025h2:p5:t0:r15` — Amount in PKR › 6,000,001 — 6,500,000 | 1st quarter or part thereof: 31,250 | subsequent quarters or part thereof: 15,625
5. p5 `meezan_2025h2:p5:t0:r25` — Amount in PKR › 15,000,001 — 17,500,000 | 1st quarter or part thereof: 81,250 | subsequent quarters or part thereof: 40,625
6. p5 `meezan_2025h2:p5:t0:r3` — Amount in PKR › 500,001 — 800,000 | 1st quarter or part thereof: 3,250 | subsequent quarters or part thereof: 1,625

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #49 · new row · p13
`meezan_2026h1:p13:t0:r1`
> cases › (xvi) — Cheque Stop Payment | c2: Rs. 300/- for one cheque Rs. 600/- more than one cheque

candidates in the old version:
1. p14 `meezan_2025h2:p14:t0:r3` — cases › (xviii) — Retrieval of Old Records: Up to 01-year-old Over 01 year & below 03 years old 03 years old and above | c2: Rs. 200/- per cheque / voucher Rs. 300/- per cheque / voucher Rs. 500/- per cheque / voucher
2. p7 `meezan_2025h2:p7:x0:r22` — (xxiii) Issuance of Freight Certificate for Imports on FOB | charge: Rs. 1000/-
3. p7 `meezan_2025h2:p7:x0:r26` — (xxvii) Correspondent / Payments through SWIFT charges Page | 4 | charge: Rs. 850/-
4. p14 `meezan_2025h2:p14:t0:r1` — cases › (xvi) — Cheque Stop Payment | c2: Rs. 300/- for one cheque Rs. 600/- more than one cheque
5. p22 `meezan_2025h2:p22:x0:r8` — V - Capital Market › (vi) SWIFT Charges › SWIFT charges Foreign | charge: Rs. 600/-
6. p14 `meezan_2025h2:p14:t0:r14` — cases › (iv) — Stop Payment charges: (a) Pay order / CDR (b) Demand Draft (Local) | c2: Rs.300/- (Flat) per instrument Rs.300/- per instrument Plus Courier charges

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### meezan_2025h2__2026h1 #50 · new row · p18
`meezan_2026h1:p18:x0:r24`
> N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › (ix) International Courier Charges | charge: Rs. 6,000/-

candidates in the old version:
1. p19 `meezan_2025h2:p19:x0:r32` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › (iii) Fleet Ijarah – Upfront Processing Fee Cars) Page | 16 | charge: Rs. 8,000/- per case (Irr …
2. p19 `meezan_2025h2:p19:x0:r24` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › (xiii) Other Charges Any other applicable charges, encompassing legal charges, property evaluation, income estimation, government levies, taxes, Mortgage charges etc., will also be Charges ar …
3. p19 `meezan_2025h2:p19:x0:r20` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › (ix) International Courier Charges | charge: Rs. 6,000/-
4. p19 `meezan_2025h2:p19:x0:r31` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › 1 Correspondent banking charges will apply, in case if remittance is being sent through SWIFT › (ii) Commercial New Vehicle (below million) – Upfront Processing Fee | charge: Rs.2.0 Rs. 2,500 …
5. p19 `meezan_2025h2:p19:x0:r22` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › (xi) Roshan Apni Car Processing Fees – | charge: Free
6. p19 `meezan_2025h2:p19:x0:r23` — N - Meezan Roshan Digital Account › (v) MasterCard Debit Card Fees › (xii) Legal Documentation Charges | charge: At actual

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

## bop_2021h1__2021h2

### bop_2021h1__2021h2 #1 · old row · p24
`bop_2021h1:p24:t0:r14`
> II- › AC- Mera Pakistan Mera Ghar (Low Cost Housing) › Early Payment (Unit Purchase Option) | c3: No restrictions on early payment/unit purchase.

candidates in the new version:
1. p25 `bop_2021h2:p25:t0:r19` — II- › AD- Mera Pakistan Mera Ghar (Low Cost Housing) › External agency charges | c3: Charged at actual
2. p25 `bop_2021h2:p25:t0:r21` — II- › AD- Mera Pakistan Mera Ghar (Low Cost Housing) › Pre-Payment (Partial or Full Adjustment) | c3: NIL
3. p3 `bop_2021h2:p3:t0:r7` — AD | women on wheels wow: MERA PAKISTAN MERA GHAR (LOW COST HOUSING)
4. p25 `bop_2021h2:p25:t0:r24` — II- › AD- Mera Pakistan Mera Ghar (Low Cost Housing) › Income Estimation Charges | c3: At Actual
5. p25 `bop_2021h2:p25:t0:r23` — II- › AD- Mera Pakistan Mera Ghar (Low Cost Housing) › Life & Property Insurance Cost | c3: At Actual
6. p25 `bop_2021h2:p25:t0:r20` — II- › AD- Mera Pakistan Mera Ghar (Low Cost Housing) › Early Payment (Unit Purchase Option) | c3: No restrictions on early payment/unit purchase.

AI: align `6` · changes `row_move N` · section letter AC -> AD

your label:
- align: `6`
- changes: `row_move N`

---

### bop_2021h1__2021h2 #2 · old row · p18
`bop_2021h1:p18:t0:r1`
> II- › Medium | c3: Rs.13920/-

candidates in the new version:
1. p17 `bop_2021h2:p17:t0:r4` — II- › Medium | c3: Rs.6960/-
2. p17 `bop_2021h2:p17:t0:r2` — II- › note | note: Late Payment Fee Rs. 250/- for Small, Rs. 300/-for Medium, Rs.350/-for Large, Rs.700/-for Extra Large per month with grace period of one Month. GL: 102060102 Yes
3. p16 `bop_2021h2:p16:t0:r24` — II- › 1 — Medium | c3: Rs.6960/-
4. p16 `bop_2021h2:p16:t0:r23` — II- › 1 — Small | c3: Rs.5220/-
5. p17 `bop_2021h2:p17:t0:r0` — II- › Large | c3: Rs.8120/-
6. p17 `bop_2021h2:p17:t0:r5` — II- › Large | c3: Rs.8120/-

AI: align `u` · changes `` · 13,920 vs 6,960 rows; can't tell which table

your label:
- align: `1`
- changes: `cell_edit V c3`
- source: ai-best-guess (was unsure; not checked against the PDF) · nearest 'Medium' row; 13,920 -> 6,960 (may be a different table)

---

### bop_2021h1__2021h2 #3 · old row · p2
`bop_2021h1:p2:t0:r25`
> Asaan Saving Account — 1st row | page: 26

candidates in the new version:
1. p11 `bop_2021h2:p11:t0:r13` — II- › Universal Cheque a) Issuance of Univeral Cheque — Yes | c0: 1) | c3: i) Through A/c Rs. 300/- (Flat) irrespective of current or saving account. ii) Charges for issuance of Universal Cheque for payment of fee/dues in favour of Educational Institutions, HE …
2. p28 `bop_2021h2:p28:t3:r10` — Asaan Current Account › On maintaining monthly average balance PKR 10,000 › Cheque book | c3: Free 1st 25 leaf cheque book
3. p28 `bop_2021h2:p28:t3:r0` — Asaan Current Account › Asaan Remittance Current Account | c0: 6
4. p28 `bop_2021h2:p28:t3:r2` — Asaan Current Account › Debit Card (PayPak Classic) | c3: apply (deductable on the receipt of 1st remittance in the account)
5. p28 `bop_2021h2:p28:t3:r5` — Asaan Current Account › SMS Alerts | c3: Free
6. p28 `bop_2021h2:p28:t3:r7` — Asaan Current Account › BOP Kissan Dost Current Account | c0: 8

AI: align `r` · changes `row_remove N` · p2 index row; index row

your label:
- align: `r`
- changes: `row_remove N`

---

### bop_2021h1__2021h2 #4 · old row · p13
`bop_2021h1:p13:t0:r1`
> II- › ii) — Issuance of duplicate CDR | c3: Rs. 300/-

candidates in the new version:
1. p12 `bop_2021h2:p12:t0:r1` — II- › ii) — Issuance of duplicate CDR | c3: Rs. 300/-
2. p11 `bop_2021h2:p11:t0:r15` — II- › c) Issuance of Duplicate Univeral Cheque for Account Holder For Non account holders — Yes | c3: Rs.350/- (Flat) per UC Rs.650/- (Flat) per UC
3. p18 `bop_2021h2:p18:t0:r15` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Issuance of Dup …
4. p27 `bop_2021h2:p27:t0:r18` — II- › Duplicate issuance | c2: Free | c3: Free
5. p10 `bop_2021h2:p10:t1:r1` — OUTWARD › a) Issuance of duplicate FDD — Yes | c0: 2 | c3: Rs.500/- plus SWIFT/Courier charges, (if any). Foreign Bank's charges also apply.
6. p11 `bop_2021h2:p11:t0:r13` — II- › Universal Cheque a) Issuance of Univeral Cheque — Yes | c0: 1) | c3: i) Through A/c Rs. 300/- (Flat) irrespective of current or saving account. ii) Charges for issuance of Universal Cheque for payment of fee/dues in favour of Educational Institutions, HE …

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### bop_2021h1__2021h2 #5 · old row · p14
`bop_2021h1:p14:t0:r16`
> II- › note | note: Note: 1. Charges to be recovered after acceptance of offer letter and before issuance of DAC. 2. These charges may be waived/negotiated with approval from relevant committee/authority. 3. No charges on review of long term funded facilities and open end guarantees for interim purposes. 4. Processing Fee for interim review will only be charged on the enhanced account.

candidates in the new version:
1. p14 `bop_2021h2:p14:t0:r16` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Registration Charges — No | c2: N/A | c3: At Actual (To be recovered upfront)
2. p14 `bop_2021h2:p14:t0:r18` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Income estimation charges — No | c2: N/A | c3: At Actual
3. p14 `bop_2021h2:p14:t0:r13` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › TRACTOR | c0: 1
4. p13 `bop_2021h2:p13:t0:r17` — II- › note | note: Note: 1. Charges to be recovered after acceptance of offer letter and before issuance of DAC. 2. These charges may be waived/negotiated with approval from relevant committee/authority. 3. No charges on review of long term funded facilities a …
5. p14 `bop_2021h2:p14:t0:r7` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Muqaddum Charges | c0: e) | c3: At Actual
6. p14 `bop_2021h2:p14:t0:r3` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Godown Rent — No | c0: a) | c2: 102060103 | c3: Actual

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### bop_2021h1__2021h2 #6 · old row · p15
`bop_2021h1:p15:t0:r2`
> II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › For Finance against pledge/ hypothecation the various charges may be levied as follows:- | c0: 5

candidates in the new version:
1. p14 `bop_2021h2:p14:t0:r7` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Muqaddum Charges | c0: e) | c3: At Actual
2. p14 `bop_2021h2:p14:t0:r6` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Stock Inspection Charges (Hypothecation /Pledge) — Yes | c0: d) | c2: 102061001 | c3: i) In case of inspection (Hypothecation or Pledge) by outside surveyors …
3. p14 `bop_2021h2:p14:t0:r5` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › For each delivery Order issued Charges against per FIM/Pledge — Yes | c0: c) | c2: 102061033 | c3: Rs.100/- per delivery or as negotiated / approved
4. p14 `bop_2021h2:p14:t0:r2` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › For Finance against pledge/ hypothecation the various charges may be levied as follows:- | c0: 5
5. p14 `bop_2021h2:p14:t0:r3` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Godown Rent — No | c0: a) | c2: 102060103 | c3: Actual
6. p14 `bop_2021h2:p14:t0:r13` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › TRACTOR | c0: 1

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### bop_2021h1__2021h2 #7 · old row · p26
`bop_2021h1:p26:t1:r0`
> BOP Life Current Account › Salary Plus Account apply | c0: 3

candidates in the new version:
1. p19 `bop_2021h2:p19:t0:r4` — II- › Salary Handling charges — Yes | c0: 22 | c3: Rs.25/- should be recovered from the employer's a/c. (Govt/semi Govt employee's are exempted) However, UC/CDR issuance charges shall apply in case of private, in addition to Salary Handling Charges, in all cas …
2. p28 `bop_2021h2:p28:t2:r6` — Salary Plus Account › Account Maintaining Charges Exempted › Asaan Current Account | c0: 5
3. p28 `bop_2021h2:p28:t3:r0` — Asaan Current Account › Asaan Remittance Current Account | c0: 6
4. p28 `bop_2021h2:p28:t3:r4` — Asaan Current Account › YES Business Account | c0: 7
5. p28 `bop_2021h2:p28:t2:r2` — Salary Plus Account › Collection of Outstation Cheques Free upto 3 Gross Salaries in a Month › Youth Education Account | c0: 4
6. p28 `bop_2021h2:p28:t3:r7` — Asaan Current Account › BOP Kissan Dost Current Account | c0: 8

AI: align `u` · changes `` · b

your label:
- align: `b 2`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · nearest Salary Plus Account row

---

### bop_2021h1__2021h2 #8 · old row · p13
`bop_2021h1:p13:t0:r2`
> II- › iii) — Cancellation of CDR | c3: Free

candidates in the new version:
1. p27 `bop_2021h2:p27:t0:r17` — II- › Cancellation | c2: Free | c3: Free
2. p27 `bop_2021h2:p27:t0:r21` — II- › Cancellation | c2: Free. However Foreign Bank's charges also apply. | c3: Free. However Foreign Bank's charges also apply.
3. p12 `bop_2021h2:p12:t0:r2` — II- › iii) — Cancellation of CDR | c3: Free
4. p10 `bop_2021h2:p10:t1:r2` — OUTWARD › b) Cancellation of FDD/FTT | c3: Rs.500/- plus SWIFT/Courier charges, (if any)
5. p12 `bop_2021h2:p12:t0:r4` — II- › c) — Verification of Payment Instruments (UC, CDR etc) | c3: Free
6. p11 `bop_2021h2:p11:t0:r14` — II- › b) Cancellation of Univeral Cheque for Account Holder For Non account holders — Yes | c3: Rs.350/- (Flat) per UC Rs.600/- (Flat) per UC

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### bop_2021h1__2021h2 #9 · old row · p20
`bop_2021h1:p20:t0:r25`
> II- › note | note: * SMS alerts for all international and domestic digital transactions (such as ATM, POS and Internet/Mobile banking transactions, etc.) are free of cost.

candidates in the new version:
1. p27 `bop_2021h2:p27:t0:r3` — II- › BOP ATM | c2: N/A | c3: Free
2. p2 `bop_2021h2:p2:t0:r18` — O | c1: MOBILE BANKING CHARGES
3. p20 `bop_2021h2:p20:t0:r9` — II- › note | note: * SMS alerts for all international and domestic digital transactions (such as ATM, POS and Internet/Mobile banking transactions, etc.) are free of cost.
4. p27 `bop_2021h2:p27:t0:r6` — II- › SMS alert | c2: Free | c3: Free
5. p20 `bop_2021h2:p20:t0:r4` — II- › Direct Shopping at POS — Yes | c0: 12 | c3: Free local transaction 3% of the Transaction Amount for International Purchases
6. p27 `bop_2021h2:p27:t0:r11` — II- › International Balance inquiry | c2: N/A | c3: Free

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### bop_2021h1__2021h2 #10 · old row · p12
`bop_2021h1:p12:t0:r15`
> II- › c) Issuance of Duplicate Univeral Cheque for Account Holder For Non account holders — Yes | c3: Rs.350/- (Flat) per UC Rs.650/- (Flat) per UC

candidates in the new version:
1. p11 `bop_2021h2:p11:t0:r15` — II- › c) Issuance of Duplicate Univeral Cheque for Account Holder For Non account holders — Yes | c3: Rs.350/- (Flat) per UC Rs.650/- (Flat) per UC
2. p11 `bop_2021h2:p11:t0:r13` — II- › Universal Cheque a) Issuance of Univeral Cheque — Yes | c0: 1) | c3: i) Through A/c Rs. 300/- (Flat) irrespective of current or saving account. ii) Charges for issuance of Universal Cheque for payment of fee/dues in favour of Educational Institutions, HE …
3. p11 `bop_2021h2:p11:t0:r14` — II- › b) Cancellation of Univeral Cheque for Account Holder For Non account holders — Yes | c3: Rs.350/- (Flat) per UC Rs.600/- (Flat) per UC
4. p27 `bop_2021h2:p27:t0:r18` — II- › Duplicate issuance | c2: Free | c3: Free
5. p12 `bop_2021h2:p12:t0:r1` — II- › ii) — Issuance of duplicate CDR | c3: Rs. 300/-
6. p17 `bop_2021h2:p17:t0:r21.0` — II- › II) — | c3: a) Rs.1000/- Flat

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### bop_2021h1__2021h2 #11 · old row · p15
`bop_2021h1:p15:t0:r12`
> II- › note | note: Agri Financing The below are standard charges which may be customized/increased/decreased based on individual approval of a loan or terms of MOU/arrangement agreed with particular organization on case to case basis.

candidates in the new version:
1. p16 `bop_2021h2:p16:t0:r15` — II- › V) — Public Flotation of Shares | c3: Case to case basis
2. p16 `bop_2021h2:p16:t0:r16` — II- › VI) — Issue of Right Shares | c3: Case to case basis
3. p9 `bop_2021h2:p9:t0:r4` — INLAND LETTER OF CREDIT › Foreign Courier — No | c0: 2 | c3: Rs. 3,600/- or actual which ever is higher (Note: Where the party has direct arrangements with the courier company, no charges are to be recovered)
4. p14 `bop_2021h2:p14:t0:r12` — II- › note | note: Agri Financing The below are standard charges which may be customized/increased/decreased based on individual approval of a loan or terms of MOU/arrangement agreed with particular organization on case to case basis.
5. p14 `bop_2021h2:p14:t0:r10` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Other Incidental Expenses Insurance Premium, Legal Charges — No | c0: 3 | c2: 102060404 | c3: Actual/arranged and paid by the customer
6. p21 `bop_2021h2:p21:t0:r25` — II- › note | note: The below are standard charges which may be customized/increased/decreased based on individual approval of a loan or terms of MOU/arrangement agreed with particular organization on case to case basis. S- PERSONAL LOANS

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### bop_2021h1__2021h2 #12 · old row · p4
`bop_2021h1:p4:t0:r6`
> AC | women on wheels wow: MERA PAKISTAN MERA GHAR (LOW COST HOUSING)

candidates in the new version:
1. p25 `bop_2021h2:p25:t0:r17` — II- › AD- Mera Pakistan Mera Ghar (Low Cost Housing) › Processing Fee/Charges (Non-refundable) The bank will not charge separately for eCIB NADRA Verisys. | c3: For all categories: Rs.5,000/- plus FED/PST
2. p25 `bop_2021h2:p25:t0:r18` — II- › AD- Mera Pakistan Mera Ghar (Low Cost Housing) › Valuation Charges, Legal Charges, foreclosure charges. All stamp duties, CVT, and any expenses related to property transfer, mortgage and redemption etc. | c3: At Actual
3. p25 `bop_2021h2:p25:t0:r19` — II- › AD- Mera Pakistan Mera Ghar (Low Cost Housing) › External agency charges | c3: Charged at actual
4. p3 `bop_2021h2:p3:t0:r7` — AD | women on wheels wow: MERA PAKISTAN MERA GHAR (LOW COST HOUSING)
5. p25 `bop_2021h2:p25:t0:r21` — II- › AD- Mera Pakistan Mera Ghar (Low Cost Housing) › Pre-Payment (Partial or Full Adjustment) | c3: NIL
6. p25 `bop_2021h2:p25:t0:r20` — II- › AD- Mera Pakistan Mera Ghar (Low Cost Housing) › Early Payment (Unit Purchase Option) | c3: No restrictions on early payment/unit purchase.

AI: align `4` · changes `row_move N` · index row, letter AC -> AD; index letter AC -> AD

your label:
- align: `4`
- changes: `row_move N`

---

### bop_2021h1__2021h2 #13 · old row · p3
`bop_2021h1:p3:t0:r23`
> T | c1: SMART ADVANCE CASH

candidates in the new version:
1. p2 `bop_2021h2:p2:t0:r18` — O | c1: MOBILE BANKING CHARGES
2. p22 `bop_2021h2:p22:t0:r9` — II- › T- SMART ADVANCE CASH › Processing fee (Non refundable ) Including FED/PST The Bank will not charge separately for ECIB, NADRA Verisys and Cost of Charge Documents i.e. Government Duties/Fee/Revenue Stamps | c2: 102060524 | c3: 2.5% of Amount Availed or  …
3. p2 `bop_2021h2:p2:t0:r11` — H | c1: ADVANCES
4. p2 `bop_2021h2:p2:t0:r23` — T | c1: SMART ADVANCE CASH
5. p2 `bop_2021h2:p2:t0:r22` — S | c1: PERSONAL LOANS
6. p22 `bop_2021h2:p22:t0:r10` — II- › T- SMART ADVANCE CASH › Late Payment Charges — Yes | c2: 102060524 | c3: 2.5% of Loan Availed on Monthly Basis

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### bop_2021h1__2021h2 #14 · old row · p14
`bop_2021h1:p14:t0:r13`
> II- › Charges 1-5 may be wavied/negotiated with the approval from the relvant approving authority/committee. › Finance 100% secured by Deposit with BOP | c0: 7 | c3: As per approval

candidates in the new version:
1. p13 `bop_2021h2:p13:t0:r13` — II- › Charges 1-5 may be wavied/negotiated with the approval from the relvant approving authority/committee. › Over Rs. 50(M) | c0: 6
2. p13 `bop_2021h2:p13:t0:r11` — II- › Charges 1-5 may be wavied/negotiated with the approval from the relvant approving authority/committee. › Over Rs.5(M) to Rs.10(M) | c0: 4
3. p13 `bop_2021h2:p13:t0:r14` — II- › Charges 1-5 may be wavied/negotiated with the approval from the relvant approving authority/committee. › Finance 100% secured by Deposit with BOP | c0: 7
4. p13 `bop_2021h2:p13:t0:r16` — II- › Charges 1-5 may be wavied/negotiated with the approval from the relvant approving authority/committee. › Excess Over Limit | c0: 9
5. p13 `bop_2021h2:p13:t0:r10` — II- › Charges 1-5 may be wavied/negotiated with the approval from the relvant approving authority/committee. › Over Rs.2(M) to Rs.5(M) | c0: 3
6. p13 `bop_2021h2:p13:t0:r12` — II- › Charges 1-5 may be wavied/negotiated with the approval from the relvant approving authority/committee. › Over Rs. 10(M) to Rs.50(M) | c0: 5

AI: align `3` · changes `cell_edit C c3 ?` · 'As per approval' missing in new; check the PDF, may be extraction

your label:
- align: `3`
- changes: `cell_edit C c3 ?`

---

### bop_2021h1__2021h2 #15 · old row · p21
`bop_2021h1:p21:x0:r36`
> O- MOBILE BANKING CHARGES › b) N/A No charges to be recovered including returning charges. No › R- SONEY PE SUHAGA (Financing Against Gold/Gold Ornaments) › Facility Renewal Processing charges 102060501 Yes | charge: Rs. 1,500/-

candidates in the new version:
1. p2 `bop_2021h2:p2:t0:r18` — O | c1: MOBILE BANKING CHARGES
2. p21 `bop_2021h2:p21:t0:r22` — II- › a) IMPORTS › R- SONEY PE SUHAGA (Financing Against Gold/Gold Ornaments) › Facility Renewal Processing charges — Yes | o mobile banking charges#3: Rs. 1,500/- (May be waived by the Business Head)
3. p2 `bop_2021h2:p2:t0:r21` — R | c1: SONEY PE SUHAGA
4. p21 `bop_2021h2:p21:t0:r19` — II- › a) IMPORTS › R- SONEY PE SUHAGA (Financing Against Gold/Gold Ornaments) › Documentation charges — No | o mobile banking charges#3: At Actual
5. p21 `bop_2021h2:p21:t0:r20` — II- › a) IMPORTS › R- SONEY PE SUHAGA (Financing Against Gold/Gold Ornaments) › Insurance charges — No | o mobile banking charges#3: At Actual
6. p21 `bop_2021h2:p21:t0:r23` — II- › a) IMPORTS › R- SONEY PE SUHAGA (Financing Against Gold/Gold Ornaments) › ECIB Charges | o mobile banking charges#3: Rs. 50/- per eCIB report

AI: align `2` · changes `cell_edit C charge` · '(May be waived by the Business Head)' added

your label:
- align: `2`
- changes: `cell_edit C charge`

---

### bop_2021h1__2021h2 #16 · old row · p15
`bop_2021h1:p15:t0:r16`
> II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Registration Charges — No | c2: N/A | c3: At Actual (To be recovered upfront)

candidates in the new version:
1. p22 `bop_2021h2:p22:t0:r6` — II- › Legal Charges — No | c2: N/A | c3: At Actual
2. p14 `bop_2021h2:p14:t0:r7` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Muqaddum Charges | c0: e) | c3: At Actual
3. p14 `bop_2021h2:p14:t0:r13` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › TRACTOR | c0: 1
4. p15 `bop_2021h2:p15:t0:r2` — II- › Registration Charges — No | c2: N/A | c3: At Actual (vary from case to case)
5. p14 `bop_2021h2:p14:t0:r16` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Registration Charges — No | c2: N/A | c3: At Actual (To be recovered upfront)
6. p14 `bop_2021h2:p14:t0:r18` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Income estimation charges — No | c2: N/A | c3: At Actual

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### bop_2021h1__2021h2 #17 · old row · p3
`bop_2021h1:p3:t0:r6`
> E | c1: CHARGES ON MAINTENANCE OF FOREIGN CURRENCY A/Cs

candidates in the new version:
1. p10 `bop_2021h2:p10:t0:r2` — CHARGES ON MAINTENANCE OF FOREIGN CURRENCY A/Cs › b) At the time of withdrawal from account. › Incidental charges, if average monthly balance in any account falls below US$ 500/- or equivalent in other currencies. | c0: 2 | c3: US$ 1/- per month (or equivalent …
2. p10 `bop_2021h2:p10:t0:r4` — CHARGES ON MAINTENANCE OF FOREIGN CURRENCY A/Cs › b. Outward collection drawn on BOP Branches | c3: Collection charges NIL SWIFT / courier (if any) Actual
3. p10 `bop_2021h2:p10:t0:r3` — CHARGES ON MAINTENANCE OF FOREIGN CURRENCY A/Cs › a. Outward collection drawn on other banks (other than exports proceeds) — Yes | c0: 3 | c3: US$ 5 per collection or its equivalent in other currencies plus SWIFT/ Courier charges (if any)
4. p10 `bop_2021h2:p10:t0:r5` — CHARGES ON MAINTENANCE OF FOREIGN CURRENCY A/Cs › c. Inward Collection | c3: US $ 15 plus Swift/ courier charges (if any) (These charges are to be deducted from the proceeds of remittance)
5. p10 `bop_2021h2:p10:t0:r0` — CHARGES ON MAINTENANCE OF FOREIGN CURRENCY A/Cs › Cash Handling Charges a) At the time of cash receipt into account. — Yes | c0: 1 | c3: a) NIL b) No Charges on withdrawls upto USD 5000, GBP 3000 EURO 3000 For amount above these, 0.5% of the cash withdrawals / …
6. p2 `bop_2021h2:p2:t0:r6` — E | c1: CHARGES ON MAINTENANCE OF FOREIGN CURRENCY A/Cs

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### bop_2021h1__2021h2 #18 · old row · p13
`bop_2021h1:p13:t0:r20`
> II- › note | note: Imports volume (Local +foreign) to be considered for Imports Exports volume (Local +foreign) to be considered for Exports Note:- LCs for machinery / Project will not qualify for volume criteria and rate may be negotiated & agreed by the customer and Bank. 1. Postage/Courier Charges are to be recovered on Collection/Realization of each instrument (whether clean or Documentary). However, in case where party has deposited more than one Cheque/instrument on a particular date to be …

candidates in the new version:
1. p13 `bop_2021h2:p13:t0:r1` — II- › Returning charges in case the instruments are returned unpaid for: Documentary Collections Clean collections (Including LBC/OBC) — Yes | c0: IV | 3 telegram trunk call charges will be extra if fate of the instrument is asked by telephone fax#3: Rs.500/-  …
2. p13 `bop_2021h2:p13:t0:r18` — II- › Charges 1-5 may be wavied/negotiated with the approval from the relvant approving authority/committee. › TRANSFER OF LOAN ACCOUNT FROM ONE BRANCH TO OTHER (BOP) BRANCH. | c0: 2-B | 3 telegram trunk call charges will be extra if fate of the instrument is  …
3. p2 `bop_2021h2:p2:t0:r3` — B | c1: EXPORTS
4. p13 `bop_2021h2:p13:t0:r22` — II- › Charges 1-5 may be wavied/negotiated with the approval from the relvant approving authority/committee. › All Other NOCs | c0: b) | 3 telegram trunk call charges will be extra if fate of the instrument is asked by telephone fax#3: NIL Charges
5. p12 `bop_2021h2:p12:t0:r21` — II- › note | note: Imports volume (Local +foreign) to be considered for Imports Exports volume (Local +foreign) to be considered for Exports Note:- LCs for machinery / Project will not qualify for volume criteria and rate may be negotiated & agreed by the cust …
6. p2 `bop_2021h2:p2:t0:r2` — A | c1: IMPORTS

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### bop_2021h1__2021h2 #19 · old row · p16
`bop_2021h1:p16:t0:r8`
> II- › Insurance & Tracker Cost — No | c2: N/A | c3: At Actual, to be paid by lessee

candidates in the new version:
1. p15 `bop_2021h2:p15:t0:r18` — II- › Asset Insurance Cost — No | c2: N/A | c3: At Actual
2. p24 `bop_2021h2:p24:t0:r35` — II- › Z- FLEET FINANCING › Insurance & Tracker Cost — No | w women on wheels wow#2: N/A | w women on wheels wow#3: Actual, to be paid by lessee
3. p14 `bop_2021h2:p14:t0:r22` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Insurance & Tracker Cost — No | c2: N/A | c3: Actual, to be paid by lessee
4. p16 `bop_2021h2:p16:t0:r3` — II- › Insurance — No | c3: At Actual
5. p15 `bop_2021h2:p15:t0:r13` — II- › Asset/ Crop Insurance — No | c2: N/A | c3: At Actual
6. p15 `bop_2021h2:p15:t0:r8` — II- › Insurance & Tracker Cost — No | c2: N/A | c3: At Actual, to be paid by lessee

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### bop_2021h1__2021h2 #20 · old row · p21
`bop_2021h1:p21:x0:r1`
> O- MOBILE BANKING CHARGES › O- MOBILE BANKING CHARGES › Initial Registration fee * (including 1st year subscription) | charge: PKR 400/-

candidates in the new version:
1. p21 `bop_2021h2:p21:t0:r1` — II- › Mobile Banking Service Charges | o mobile banking charges#3: Initial Registration fee Free (including 1st year subscription) Annual Subscription (subsequent renewal) Free
2. p21 `bop_2021h2:p21:t0:r26` — II- › a) IMPORTS › R- SONEY PE SUHAGA (Financing Against Gold/Gold Ornaments) › Processing Fee (Non Refundable) Including FED/PST The Bank shall not charge separately for ECIB, NADRA Verisys and Cost of Charge Documents i.e. Government Duties/Fee/Revenue Stamp …
3. p28 `bop_2021h2:p28:t3:r6` — Asaan Current Account › Mobile Banking subscription | c3: Free
4. p2 `bop_2021h2:p2:t0:r18` — O | c1: MOBILE BANKING CHARGES
5. p2 `bop_2021h2:p2:t0:r19` — P | c1: CHARGES FOR ON LINE BANKING
6. p27 `bop_2021h2:p27:t0:r28` — II- › Mobile Banking Subscription/Annual Charges | c2: N/A | c3: Free

AI: align `1` · changes `cell_edit V charge` · PKR 400 -> Free; registration fee PKR 400 -> Free

your label:
- align: `1`
- changes: `cell_edit V charge`

---

### bop_2021h1__2021h2 #21 · old row · p13
`bop_2021h1:p13:t0:r6`
> II- › G- BILLS › I a) — Collections Documentary — Yes | c3: 0.40% Minimum Rs. 500/- + Postage/Courier Charges Rs.75/- Flat. If BOP branch exists in collecting city, Rs. 1000/- Flat

candidates in the new version:
1. p12 `bop_2021h2:p12:t0:r6` — II- › G- BILLS › I a) — Collections Documentary — Yes | c3: 0.40% Minimum Rs. 500/- + Postage/Courier Charges Rs.75/- Flat. If BOP branch exists in collecting city, Rs. 1000/- Flat 0.25% Minimum Rs. 300/- Maximum Rs.5,000 + Courier Charges Rs.75/- Flat.
2. p27 `bop_2021h2:p27:t0:r23` — II- › SWIFT charges | c2: Free | c3: Free
3. p2 `bop_2021h2:p2:t0:r10` — G | c1: BILLS
4. p17 `bop_2021h2:p17:t0:r21.0` — II- › II) — | c3: a) Rs.1000/- Flat
5. p27 `bop_2021h2:p27:t0:r13` — II- › Courier-Delivery Charges | c2: Free | c3: Free
6. p11 `bop_2021h2:p11:t0:r4` — II- › SWIFT Charges | c0: 5 | c3: PKR 1000

AI: align `1` · changes `none ?` · new text has an extra 0.25% rate; probably the next row glued on

your label:
- align: `1`
- changes: `none ?`

---

### bop_2021h1__2021h2 #22 · old row · p2
`bop_2021h1:p2:t0:r3`
> REMITTANCE - FCY — I- 1 | page: 11

candidates in the new version:
1. p10 `bop_2021h2:p10:t0:r0` — CHARGES ON MAINTENANCE OF FOREIGN CURRENCY A/Cs › Cash Handling Charges a) At the time of cash receipt into account. — Yes | c0: 1 | c3: a) NIL b) No Charges on withdrawls upto USD 5000, GBP 3000 EURO 3000 For amount above these, 0.5% of the cash withdrawals / …
2. p19 `bop_2021h2:p19:t0:r1` — II- › Account maintaining charges on CD A/Cs only where the Average Balance is below Rs.10,000/- during a month | c0: 19 | c3: i) Rs.50/- (inclusive of FED/PST) per month (except staff members, zakat committees, students, mustehqeen-e-zakat, salary A/cs of Gov …
3. p10 `bop_2021h2:p10:t1:r0` — OUTWARD › Outward remittance through Debit of Foreign Currency Account excluding Travelers Cheques. SWIFT Charges | c0: 1 | c3: i) Up to US $ 25,000 (or equivalent): US $ 15 (or equivalent, inclusive of FED/PST). ii) Above US $ 25,000 (or equivalent): US $ 30  …
4. p2 `bop_2021h2:p2:t0:r7` — F | c1: REMITTANCES FOREIGN CURRENCY (FCY) LOCAL CURRENCY (LCY)
5. p18 `bop_2021h2:p18:t0:r16` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Account closing …
6. p6 `bop_2021h2:p6:t0:r0` — 8) — Markup on Import Bills under Letter of Credit. (Mark up is to be charged on Daily Product basis from the date of negotiation till the date of payment /retirement of bill.) — No | c3: a) SIGHT BILLS 1) If retired within 10 days from date of negotiation / r …

AI: align `4?` · changes `row_move N ?` · index row; index row

your label:
- align: `4?`
- changes: `row_move N ?`

---

### bop_2021h1__2021h2 #23 · old row · p13
`bop_2021h1:p13:t0:r10`
> II- › e) — Intercity clearing through NIFT — Yes | c3: Rs.300/-

candidates in the new version:
1. p18 `bop_2021h2:p18:t0:r16` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Account closing …
2. p18 `bop_2021h2:p18:t0:r13` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Issuance of Bal …
3. p18 `bop_2021h2:p18:t0:r11` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Issuance of Bal …
4. p12 `bop_2021h2:p12:t0:r8` — II- › c) — Same day clearing through NIFT — Yes | c3: Rs.500/- per collection
5. p18 `bop_2021h2:p18:t0:r15` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Issuance of Dup …
6. p12 `bop_2021h2:p12:t0:r10` — II- › e) — Intercity clearing through NIFT — Yes | c3: Rs.300/-

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### bop_2021h1__2021h2 #24 · old row · p20
`bop_2021h1:p20:t0:r8`
> II- › BOP Debit Master Card Replacement Charges | c0: 2 | c3: PKR 750 for Classic Card PKR 1200 for Gold Card PKR 1500 for Platinum Card

candidates in the new version:
1. p20 `bop_2021h2:p20:t0:r11` — II- › ADC Charges for staff | c0: 16 | c3: FREE
2. p19 `bop_2021h2:p19:t0:r11` — II- › Platinum Debit Master Card | c3: Issuance & Renewal/Replacement PKR 1700/- per annum Supplementary @ PKR 1500 per annum
3. p27 `bop_2021h2:p27:t0:r7` — II- › Debit Card Issuance-Platinum Card | c2: N/A | c3: Free
4. p11 `bop_2021h2:p11:t0:r4` — II- › SWIFT Charges | c0: 5 | c3: PKR 1000
5. p27 `bop_2021h2:p27:t0:r9` — II- › Replacement | c2: N/A | c3: PKR 1500
6. p19 `bop_2021h2:p19:t0:r9` — II- › Classic Debit Master Card Free for Salary Accounts of Govt, Semi Govt, Corporate employees — Yes | c0: 1 | c3: Issuance & Renewal/Replacement PKR 900 per annum Supplementary @ PKR 550 per annum

AI: align `u` · changes ``

your label:
- align: `5`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · replacement PKR 1,500 (platinum tier unchanged)

---

### bop_2021h1__2021h2 #25 · old row · p12
`bop_2021h1:p12:t0:r9`
> II- › Inward Cheques received from local branches or local banks for payment in Pak rupees (convert the relevant foreign currency at TT buying rate). — Yes | c0: 3 | c3: a) If received from BOP branches ---- Nil charges b) Others --- Rs.300/-plus Cable/Courier charges

candidates in the new version:
1. p11 `bop_2021h2:p11:t0:r10` — II- › Inward Collection received from abroad or local banks and where the payment is demanded in foreign currency. — Yes | c0: 4 | c3: Rs.500/- plus SWIFT/ Courier charges
2. p11 `bop_2021h2:p11:t0:r9` — II- › Inward Cheques received from local branches or local banks for payment in Pak rupees (convert the relevant foreign currency at TT buying rate). — Yes | c0: 3 | c3: a) If received from BOP branches ---- Nil charges b) Others --- Rs.300/-plus Cable/Courier …
3. p11 `bop_2021h2:p11:t0:r7` — II- › Home Remittances a) If proceeds are to be credited to Pak Rupees account maintained with any of our branches. b) Others, where proceeds are to be paid in Pak Rupees to other local banks — Yes | c0: 1 | c3: NIL Charges /Commission on Universal Cheque/Pay  …
4. p27 `bop_2021h2:p27:t0:r13` — II- › Courier-Delivery Charges | c2: Free | c3: Free
5. p11 `bop_2021h2:p11:t0:r8` — II- › If proceeds are to be paid in foreign currency to other local banks. — Yes | c0: 2 | c3: US$ 25+ SWIFT/courier charges(if any)
6. p20 `bop_2021h2:p20:t0:r11` — II- › ADC Charges for staff | c0: 16 | c3: FREE

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### bop_2021h1__2021h2 #26 · old row · p17
`bop_2021h1:p17:t0:r16`
> II- › VI) — Issue of Right Shares | c3: Case to case basis

candidates in the new version:
1. p13 `bop_2021h2:p13:t0:r19` — II- › Charges 1-5 may be wavied/negotiated with the approval from the relvant approving authority/committee. › Charges of CIB report | c0: 3 | 3 telegram trunk call charges will be extra if fate of the instrument is asked by telephone fax#3: Rs.50/- per report …
2. p8 `bop_2021h2:p8:t1:r5` — INLAND LETTER OF CREDIT › Advising/Amendment/Confirmation charges of (inward) Inland LCs. — Yes | c0: 6 | c3: Rs. 1000 (flat) for advising and amendment. Confirmation charges shall be negotiated by FID separately on case to case basis.
3. p17 `bop_2021h2:p17:t0:r24` — II- › V) — Amendment in Guarantee (other than increase in amount or extension of period) | c3: Rs.1000/- Flat For Back to Back guarantee USD 175 PLUS FED AND STAMPS (At Actual) or as negotiated by FID on case to case basis.
4. p16 `bop_2021h2:p16:t0:r15` — II- › V) — Public Flotation of Shares | c3: Case to case basis
5. p16 `bop_2021h2:p16:t0:r16` — II- › VI) — Issue of Right Shares | c3: Case to case basis
6. p13 `bop_2021h2:p13:t0:r5` — II- › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Fee and charges in respect of Project Financing in addition to mark- up/return on investment. — Yes | c0: 1 | 3 telegram trunk call charges will b …

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### bop_2021h1__2021h2 #27 · old row · p23
`bop_2021h1:p23:t0:r18`
> II- › X- SESEUY 1.0 › Warehouse charges for repossessed vehicle — No | w women on wheels wow#2: N/A | w women on wheels wow#3: Actual (Max. Rs.500/- per day)

candidates in the new version:
1. p24 `bop_2021h2:p24:t0:r17` — II- › X- SESEUY 1.0 › Survey charges for repossessed vehicle — No | w women on wheels wow#2: N/A | w women on wheels wow#3: Actual
2. p24 `bop_2021h2:p24:t0:r8` — II- › Survey charges for repossessed vehicle — No | w women on wheels wow#2: N/A | w women on wheels wow#3: At Actual
3. p24 `bop_2021h2:p24:t0:r9` — II- › Warehouse charges for repossessed vehicle — No | w women on wheels wow#2: N/A | w women on wheels wow#3: At actual (Max. Rs 100/- per day)
4. p3 `bop_2021h2:p3:t0:r1` — X | women on wheels wow: SESEUY 1.0
5. p24 `bop_2021h2:p24:t0:r19` — II- › X- SESEUY 1.0 › Legal Charges — No | w women on wheels wow#2: N/A | w women on wheels wow#3: Actual
6. p24 `bop_2021h2:p24:t0:r18` — II- › X- SESEUY 1.0 › Warehouse charges for repossessed vehicle — No | w women on wheels wow#2: N/A | w women on wheels wow#3: Actual (Max. Rs.500/- per day)

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### bop_2021h1__2021h2 #28 · old row · p3
`bop_2021h1:p3:t0:r24`
> U | c1: CONSUMER AUTO LEASE (CARGAR)

candidates in the new version:
1. p22 `bop_2021h2:p22:t0:r15` — II- › U- CONSUMER AUTO LEASE (CarGar) › Repossession charges | c2: N/A | c3: At Actual upto maximum of Rs.100,000/-, whichever is lower
2. p22 `bop_2021h2:p22:t0:r12` — II- › U- CONSUMER AUTO LEASE (CarGar) › Processing Fee (Non Refundable) Including FED/PST The Bank shall not charge separately for ECIB, NADRA Verisys and Cost of Charge Documents i.e. Government Duties/Fee/Revenue Stamps | c2: 102060513 | c3: Rs.6000 per case …
3. p22 `bop_2021h2:p22:t0:r14` — II- › U- CONSUMER AUTO LEASE (CarGar) › Registration charges — No | c2: N/A | c3: At Actual
4. p22 `bop_2021h2:p22:t0:r13` — II- › U- CONSUMER AUTO LEASE (CarGar) › Income Estimation Charges — No | c2: N/A | c3: At Actual
5. p2 `bop_2021h2:p2:t0:r24` — U | c1: CONSUMER AUTO LEASE (CARGAR)
6. p22 `bop_2021h2:p22:t0:r16` — II- › U- CONSUMER AUTO LEASE (CarGar) › Early Termination / Pre Payment Penalty — Yes | c2: 102061022 | c3: 5% of Principal outstanding against lease/loan account. (However, if the customer repays in order to obtain finance for new vehicle no penalty shall be  …

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### bop_2021h1__2021h2 #29 · old row · p17
`bop_2021h1:p17:t0:r28`
> II- › note | note: Late Payment Fee Rs. 250/- for Small, Rs. 300/-for Medium, Rs.350/-for Large, Rs.700/-for Extra Large per month with grace period of one Month. GL: 102060102 Yes

candidates in the new version:
1. p17 `bop_2021h2:p17:t0:r2` — II- › note | note: Late Payment Fee Rs. 250/- for Small, Rs. 300/-for Medium, Rs.350/-for Large, Rs.700/-for Extra Large per month with grace period of one Month. GL: 102060102 Yes
2. p17 `bop_2021h2:p17:t0:r4` — II- › Medium | c3: Rs.6960/-
3. p17 `bop_2021h2:p17:t0:r0` — II- › Large | c3: Rs.8120/-
4. p17 `bop_2021h2:p17:t0:r5` — II- › Large | c3: Rs.8120/-
5. p17 `bop_2021h2:p17:t0:r6` — II- › Extra Large | c3: Rs.11310/-
6. p17 `bop_2021h2:p17:t0:r1` — II- › Extra Large | c3: Rs.11310/-

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### bop_2021h1__2021h2 #30 · old row · p16
`bop_2021h1:p16:t0:r20`
> II- › NON FARM FINANCING Processing Fee/ Renewal/ Enhancement Fee-(Non Refundable) including FED/PST The Bank shall not charge separately for ECIB, NADRA Verisys and cost of charge Documents i.e. Government Duties/Fee/Revenue Stamps. | c0: 5 | c2: 102060501 | c3: Financing Limit upto Rs.5 M = Rs. 5,000 Financing Limit above Rs.5 M upto Rs.10 M = Rs. 10,000 Financing Limit above Rs. 10 M = Rs.20,000

candidates in the new version:
1. p15 `bop_2021h2:p15:t0:r14` — II- › AGRI TERM LOANS Processing Fee (Non Refundable) Including FED The Bank shall not charge separately for ECIB, NADRA Verisys and cost of charge Documents i.e. Government Duties/Fee/Revenue Stamps. | c0: 4 | c2: 102060501 | c3: Financing Limit upto Rs.5 M = …
2. p22 `bop_2021h2:p22:t0:r25` — II- › V- BOP HUMRAHI › Processing Fee (Non Refundable) Including FED/PST The Bank shall not charge separately for ECIB, NADRA Verisys and cost of charge Documents i.e. Government Duties/Fee/Revenue Stamps | c2: 102060511 | c3: Rs. 5,000/- per case
3. p15 `bop_2021h2:p15:t0:r20` — II- › NON FARM FINANCING Processing Fee/ Renewal/ Enhancement Fee-(Non Refundable) including FED/PST The Bank shall not charge separately for ECIB, NADRA Verisys and cost of charge Documents i.e. Government Duties/Fee/Revenue Stamps. | c0: 5 | c2: 102060501 |  …
4. p15 `bop_2021h2:p15:t0:r0` — II- › AGRI VEHICLE LEASE Processing Fee - Non Refundable (includes FED) The Bank shall not charge separately for ECIB, NADRA Verisys and Cost of Charge Documents i.e. Government Duties/Fee/Revenue Stamps. — Yes | c0: 2 | c2: 102060501 | c3: Rs. 5,000 per vehic …
5. p15 `bop_2021h2:p15:t0:r9` — II- › AGRI RUNNING FINANCE Processing Fee/ Renewal/ Enhancement Fee (Non Refundable) including FED/PST The Bank shall not charge separately for ECIB, NADRA Verisys and Cost of Charge Documents i.e. Government Duties/Fee/Revenue Stamps. | c0: 3 | c2: 102060501  …
6. p25 `bop_2021h2:p25:t0:r7` — II- › AB- ASHIANA HOUSING FINANCE › Processing Fee (Non Refundable) Including FED/PST The Bank shall not charge separately for ECIB, NADRA Verisys and cost of charge Documents i.e. Government Duties/Fee/Revenue Stamps. | c2: 102060514 | c3: Rs. 4,000/-

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### bop_2021h1__2021h2 #31 · old row · p23
`bop_2021h1:p23:t0:r4`
> II- › Repossession charges — No | w women on wheels wow#2: N/A | w women on wheels wow#3: At Actual up to maximum of Rs.25,000/-, whichever is lower

candidates in the new version:
1. p24 `bop_2021h2:p24:t0:r4` — II- › Repossession charges — No | w women on wheels wow#2: N/A | w women on wheels wow#3: At Actual up to maximum of Rs.25,000/-, whichever is lower
2. p24 `bop_2021h2:p24:t0:r21` — II- › Y- APNA ROZGAR SCHEME › Repossession charges — No | w women on wheels wow#2: N/A | w women on wheels wow#3: At actual upto maximum of Rs. 100,000/- whichever is lower
3. p24 `bop_2021h2:p24:t0:r12` — II- › X- SESEUY 1.0 › Repossession charges — No | w women on wheels wow#2: N/A | w women on wheels wow#3: At actual upto a maximum of Rs. 100,000/- whichever is lower
4. p24 `bop_2021h2:p24:t0:r10` — II- › Legal Charges — No | w women on wheels wow#2: N/A | w women on wheels wow#3: At actual
5. p24 `bop_2021h2:p24:t0:r33` — II- › Z- FLEET FINANCING › Repossession Charges — No | w women on wheels wow#2: N/A | w women on wheels wow#3: At Actual up to maximum of Rs.100,000/-, whichever is lower
6. p24 `bop_2021h2:p24:t0:r3` — II- › Registration charges — No | w women on wheels wow#2: N/A | w women on wheels wow#3: At actual

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### bop_2021h1__2021h2 #32 · old row · p19
`bop_2021h1:p19:t0:r10`
> II- › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Account closing charges (where the account is being closed at the request of the customer) except PLS deposit accounts, Asaan Accounts and Asaan Remittance Accounts — Yes | c0: 13 | c3: Rs.150/- (Except Govt A/C, Zakat committees, students, Mustehqeen-e- Zakat, Salary A/Cs Of Govt/Semi Govt.employees, Pensioner's account (only for salary/pension purpose) including widows /children of …

candidates in the new version:
1. p20 `bop_2021h2:p20:t0:r7` — II- › * CD Asaan Accounts — Yes | c3: PKR 45/- per month
2. p20 `bop_2021h2:p20:t0:r11` — II- › ADC Charges for staff | c0: 16 | c3: FREE
3. p28 `bop_2021h2:p28:t3:r0` — Asaan Current Account › Asaan Remittance Current Account | c0: 6
4. p22 `bop_2021h2:p22:t0:r6` — II- › Legal Charges — No | c2: N/A | c3: At Actual
5. p18 `bop_2021h2:p18:t0:r16` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Account closing …
6. p19 `bop_2021h2:p19:t0:r1` — II- › Account maintaining charges on CD A/Cs only where the Average Balance is below Rs.10,000/- during a month | c0: 19 | c3: i) Rs.50/- (inclusive of FED/PST) per month (except staff members, zakat committees, students, mustehqeen-e-zakat, salary A/cs of Gov …

AI: align `u` · changes `` · right row not among candidates

your label:
- align: `5`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · same account-closing row, label glued

---

### bop_2021h1__2021h2 #33 · old row · p15
`bop_2021h1:p15:t0:r8`
> II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Deferral/Interim Review (if do not involve any enhancements) charges on Finance — Yes | c0: 1 | c2: 102060501 | c3: NIL or as per approval

candidates in the new version:
1. p14 `bop_2021h2:p14:t0:r8` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Deferral/Interim Review (if do not involve any enhancements) charges on Finance — Yes | c0: 1 | c2: 102060501 | c3: NIL or as per approval
2. p14 `bop_2021h2:p14:t0:r3` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Godown Rent — No | c0: a) | c2: 102060103 | c3: Actual
3. p14 `bop_2021h2:p14:t0:r18` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Income estimation charges — No | c2: N/A | c3: At Actual
4. p14 `bop_2021h2:p14:t0:r16` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Registration Charges — No | c2: N/A | c3: At Actual (To be recovered upfront)
5. p14 `bop_2021h2:p14:t0:r13` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › TRACTOR | c0: 1
6. p14 `bop_2021h2:p14:t0:r7` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Muqaddum Charges | c0: e) | c3: At Actual

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### bop_2021h1__2021h2 #34 · old row · p19
`bop_2021h1:p19:t0:r17`
> II- › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Breach of deposit/withdrawal limits in BBA | c0: 20 | c3: Rs.50/- (inclusive of FED/PST) per month

candidates in the new version:
1. p18 `bop_2021h2:p18:t0:r10` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Photo Copy of t …
2. p18 `bop_2021h2:p18:t0:r12` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Issuance of Cer …
3. p18 `bop_2021h2:p18:t0:r11` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Issuance of Bal …
4. p18 `bop_2021h2:p18:t0:r17` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Cheque Book iss …
5. p19 `bop_2021h2:p19:t0:r2` — II- › Breach of deposit/withdrawal limits in BBA | c0: 20 | c3: Rs.50/- (inclusive of FED/PST) per month
6. p18 `bop_2021h2:p18:t0:r16` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Account closing …

AI: align `5` · changes `none`

your label:
- align: `5`
- changes: `none`

---

### bop_2021h1__2021h2 #35 · new row · p17
`bop_2021h2:p17:t0:r23`
> II- › IV) — Service Charges for handling claims lodged by beneficiary. a) Guarantee on customer request in Pakistan b) Guarantee issued by Banks abroad at our request c) For back to back guarantees — Yes | c3: Rs.1800/- Flat To be negotiated by respective business and FID on case to case basis USD 175 PLUS FED/PST and stamps (at actual) or as negotiated by FID on case to case basis.

candidates in the old version:
1. p18 `bop_2021h1:p18:t0:r29` — II- › *For back to back guarantee minimum USD 175 plus FED/PST and stamps or as negotiated by FID on case to case basis. › Reprocessing of Returned Funds | c0: 3) c | c3: SBP charges
2. p18 `bop_2021h1:p18:t0:r19` — II- › *For back to back guarantee minimum USD 175 plus FED/PST and stamps or as negotiated by FID on case to case basis. › Back to back Guarantee including counter Guarantee — Yes | c0: III) | c3: 0.50% per quarter Minimum USD 175 plus FED/PST and stamps or as …
3. p18 `bop_2021h1:p18:t0:r21` — II- › *For back to back guarantee minimum USD 175 plus FED/PST and stamps or as negotiated by FID on case to case basis. › Amendment in Guarantee (other than increase in amount or extension of period) | c0: V) | c3: Rs.1000/- Flat For Back to Back guarantee US …
4. p22 `bop_2021h1:p22:t0:r6` — II- › Legal Charges — No | c2: N/A | c3: At Actual
5. p3 `bop_2021h1:p3:t0:r15` — L | c1: GUARANTEES
6. p18 `bop_2021h1:p18:t0:r20` — II- › *For back to back guarantee minimum USD 175 plus FED/PST and stamps or as negotiated by FID on case to case basis. › Service Charges for handling claims lodged by beneficiary. a) Guarantee on customer request in Pakistan b) Guarantee issued by Banks abro …

AI: align `6` · changes `none`

your label:
- align: `6`
- changes: `none`

---

### bop_2021h1__2021h2 #36 · new row · p7
`bop_2021h2:p7:t0:r7`
> EXPORTS › Charges on advance payment — Yes | c0: 3 | c3: 0.20% Min. Rs.1,500/- on realization with no documents handling charges. Handling charges of PKR 1,200/- if we handle documents of other banks.

candidates in the old version:
1. p8 `bop_2021h1:p8:t0:r13` — Note: › Charges on advance payment — Yes | c0: 3 | c3: 0.20% Min. Rs.1,500/- on realization with no documents handling charges. Handling charges of PKR 1,200/- if we handle documents of other banks.
2. p7 `bop_2021h1:p7:t1:r3` — Note: › 11) — Fee for registration of contract CAD/DA Basis/Amendments — Yes | handling charges#3: 0.20% Min. Rs.1,500/- (Flat)
3. p9 `bop_2021h1:p9:t0:r5` — EXPORT REFINANCE › Inland handling charges — Yes | c0: 1 | c3: Rs.1000/- flat
4. p7 `bop_2021h1:p7:t1:r4` — Note: › 12) — Import against advance payment to Suppliers/ Import against receipt of documents directly by the importers — Yes No | handling charges#3: Rs.1,400/- Per Collection + service charges @0.12% (Minimum Rs.1,200/-) + telephone/Swift Rs. 1000/-
5. p3 `bop_2021h1:p3:t0:r3` — B | c1: EXPORTS
6. p12 `bop_2021h1:p12:t0:r4` — II- › SWIFT Charges | c0: 5 | c3: PKR 1000

AI: align `1` · changes `none`

your label:
- align: `1`
- changes: `none`

---

### bop_2021h1__2021h2 #37 · new row · p22
`bop_2021h2:p22:t0:r12`
> II- › U- CONSUMER AUTO LEASE (CarGar) › Processing Fee (Non Refundable) Including FED/PST The Bank shall not charge separately for ECIB, NADRA Verisys and Cost of Charge Documents i.e. Government Duties/Fee/Revenue Stamps | c2: 102060513 | c3: Rs.6000 per case Rs.1500 fo motorcycle

candidates in the old version:
1. p22 `bop_2021h1:p22:t0:r12` — II- › U- CONSUMER AUTO LEASE (CarGar) › Processing Fee (Non Refundable) Including FED/PST The Bank shall not charge separately for ECIB, NADRA Verisys and Cost of Charge Documents i.e. Government Duties/Fee/Revenue Stamps | c2: 102060513 | c3: Rs.6000 per case …
2. p16 `bop_2021h1:p16:t0:r0` — II- › AGRI VEHICLE LEASE Processing Fee - Non Refundable (includes FED) The Bank shall not charge separately for ECIB, NADRA Verisys and Cost of Charge Documents i.e. Government Duties/Fee/Revenue Stamps. — Yes | c0: 2 | c2: 102060501 | c3: Rs. 5,000 per vehic …
3. p22 `bop_2021h1:p22:t0:r25` — II- › V- BOP HUMRAHI › Processing Fee (Non Refundable) Including FED/PST The Bank shall not charge separately for ECIB, NADRA Verisys and cost of charge Documents i.e. Government Duties/Fee/Revenue Stamps | c2: 102060511 | c3: Rs. 5,000/- per case
4. p16 `bop_2021h1:p16:t0:r14` — II- › AGRI TERM LOANS Processing Fee (Non Refundable) Including FED The Bank shall not charge separately for ECIB, NADRA Verisys and cost of charge Documents i.e. Government Duties/Fee/Revenue Stamps. | c0: 4 | c2: 102060501 | c3: Financing Limit upto Rs.5 M = …
5. p3 `bop_2021h1:p3:t0:r24` — U | c1: CONSUMER AUTO LEASE (CARGAR)
6. p24 `bop_2021h1:p24:t0:r3` — II- › AB- ASHIANA HOUSING FINANCE › Processing Fee (Non Refundable) Including FED/PST The Bank shall not charge separately for ECIB, NADRA Verisys and cost of charge Documents i.e. Government Duties/Fee/Revenue Stamps. | c3: Rs. 4,000/-

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### bop_2021h1__2021h2 #38 · new row · p15
`bop_2021h2:p15:t0:r17`
> II- › Pre Payment (Partial or Full Adjustment) — Yes | c2: 102061007 | c3: 3% of Principal Amount

candidates in the old version:
1. p24 `bop_2021h1:p24:t0:r0` — II- › Pre Payment (Partial or Full Adjustment) — Yes | c3: 3% of Principal Amount
2. p15 `bop_2021h1:p15:t0:r20` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Pre Payment (Partial or Full Adjustment) — Yes | c2: 102061007 | c3: 3 % of Principal Payment
3. p24 `bop_2021h1:p24:t0:r15` — II- › AC- Mera Pakistan Mera Ghar (Low Cost Housing) › Pre-Payment (Partial or Full Adjustment) | c3: NIL
4. p22 `bop_2021h1:p22:t0:r18` — II- › U- CONSUMER AUTO LEASE (CarGar) › Balloon Payment — Yes | c2: 102061022 | c3: 5% of Principal adjusted against lease/loan account.
5. p16 `bop_2021h1:p16:t0:r6` — II- › Pre Payment (Partial or Full Adjustment) — Yes | c2: 102061007 | c3: 3 % of Principal Payment
6. p16 `bop_2021h1:p16:t0:r17` — II- › Pre Payment (Partial or Full Adjustment) — Yes | c2: 102061007 | c3: 3% of Principal Amount

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### bop_2021h1__2021h2 #39 · new row · p2
`bop_2021h2:p2:t0:r14`
> K | c1: LOCKERS

candidates in the old version:
1. p3 `bop_2021h1:p3:t0:r13` — J | c1: SALE AND PURCHASE OF SECURITIES / SAFE CUSTODY ARTICLES IN SAFE DEPOSIT & SAFE DEPOSIT LOCKERS
2. p3 `bop_2021h1:p3:t0:r3` — B | c1: EXPORTS
3. p3 `bop_2021h1:p3:t0:r2` — A | c1: IMPORTS
4. p2 `bop_2021h1:p2:t0:r9` — Lockers — 1, 2 | page: 17, 18
5. p3 `bop_2021h1:p3:t0:r14` — K | c1: LOCKERS
6. p18 `bop_2021h1:p18:t0:r8` — II- › note | note: Note: Key deposit to be taken from BTA account holders, availing lockers facility, regardless of maintaining Monthly Average Balance of Rs.1,000,000/- and above

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### bop_2021h1__2021h2 #40 · new row · p8
`bop_2021h2:p8:t1:r9`
> INLAND LETTER OF CREDIT › c) At opening end (at the time of retirement) Rates of Mark-up: i) If retired within 3 days from the date of lodgment — No | c3: Ps. 54/1,000 per day or as per approval

candidates in the old version:
1. p14 `bop_2021h1:p14:t0:r2` — II- › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Mark up shall be applied as under on Bills Purchased/ Negotiated including Documentary Bills other than those drawn under Inland LCs If proceeds a …
2. p9 `bop_2021h1:p9:t0:r16` — EXPORT REFINANCE › iii) If retired after 20 days of lodgment — No | c3: Ps. 70/1,000 per day or as per approval
3. p7 `bop_2021h1:p7:t0:r0` — 8) — Markup on Import Bills under Letter of Credit. (Mark up is to be charged on Daily Product basis from the date of negotiation till the date of payment /retirement of bill.) — a) SIGHT BILLS 1) If retired within 10 days from date of negotiation / remittance …
4. p9 `bop_2021h1:p9:t0:r14` — EXPORT REFINANCE › c) At opening end (at the time of retirement) Rates of Mark-up: i) If retired within 3 days from the date of lodgment — No | c3: Ps. 54/1,000 per day or as per approval
5. p3 `bop_2021h1:p3:t0:r4` — C | c1: INLAND LETTER OF CREDIT
6. p9 `bop_2021h1:p9:t0:r15` — EXPORT REFINANCE › ii) If retired after 3 days but within 20 days of lodgment — No | c3: Ps. 56/1,000 per day or as per approval

AI: align `4` · changes `none` · heading wrong in old version; heading wrong in old extraction

your label:
- align: `4`
- changes: `none`

---

### bop_2021h1__2021h2 #41 · new row · p18
`bop_2021h2:p18:t0:r3`
> II- › Issuance of SBP/NBP cheques — Yes | c0: 4 | c3: Rs.500/- per cheque No charges if issued to Banks/DFIs & Corporate Customers

candidates in the old version:
1. p12 `bop_2021h1:p12:t0:r4` — II- › SWIFT Charges | c0: 5 | c3: PKR 1000
2. p14 `bop_2021h1:p14:t0:r19` — II- › Charges 1-5 may be wavied/negotiated with the approval from the relvant approving authority/committee. › MISC. CHARGES NOC Issuance on the request of customers/clients for creating additional/pari-passu charge /second charge on their fixed assets for acq …
3. p13 `bop_2021h1:p13:t0:r1` — II- › ii) — Issuance of duplicate CDR | c3: Rs. 300/-
4. p12 `bop_2021h1:p12:t0:r13` — II- › Universal Cheque a) Issuance of Univeral Cheque — Yes | c0: 1) | c3: i) Through A/c Rs. 300/- (Flat) irrespective of current or saving account. Only for normal CD and PLS A/cs, others will remain the same as per existing charges. ii) Charges for issuance …
5. p19 `bop_2021h1:p19:t0:r11` — II- › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Cheque Book issuance Charges (LCY+FCY) Note: No provincial Sales Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Balti …
6. p18 `bop_2021h1:p18:t0:r30` — II- › *For back to back guarantee minimum USD 175 plus FED/PST and stamps or as negotiated by FID on case to case basis. › Issuance of SBP/NBP cheques — Yes | c0: 4 | c3: Rs.500/- per cheque No charges if issued to Banks/DFIs & Corporate Customers

AI: align `6` · changes `none`

your label:
- align: `6`
- changes: `none`

---

### bop_2021h1__2021h2 #42 · new row · p22
`bop_2021h2:p22:t0:r17`
> II- › U- CONSUMER AUTO LEASE (CarGar) › Late / Non-Payment Penalty — Yes | c2: 102061013 | c3: Re. 1/- per thousand per day of installment amount from due date till actual payment

candidates in the old version:
1. p22 `bop_2021h1:p22:t0:r2` — II- › Late / Non-Payment Penalty — Yes | c2: 102061017 | c3: 1) Rs. 1/- per thousand per day of installment amount from due date till actual payment. (Term Finance) 2) Rs. 1/- per thousand per day of markup amount from due date till actual payment. (Running Fi …
2. p16 `bop_2021h1:p16:t0:r16` — II- › Late / Non-Payment Penalties (including FED/PST) | c2: 102061032 | c3: Re. 1/- per thousand per day of installment amount from due date till actual payment
3. p22 `bop_2021h1:p22:t0:r17` — II- › U- CONSUMER AUTO LEASE (CarGar) › Late / Non-Payment Penalty — Yes | c2: 102061013 | c3: Re. 1/- per thousand per day of installment amount from due date till actual payment
4. p3 `bop_2021h1:p3:t0:r24` — U | c1: CONSUMER AUTO LEASE (CARGAR)
5. p23 `bop_2021h1:p23:t0:r24` — II- › Y- APNA ROZGAR SCHEME › Late/Non-Payment Penalty — Yes | w women on wheels wow#2: 102061045 | w women on wheels wow#3: Re. 1/- per thousand per day of installment amount from due date till actual payment
6. p16 `bop_2021h1:p16:t0:r3` — II- › Late Payment Penalties — Yes | c2: 102061030 | c3: Re. 1/- per thousand per day of installment amount from due date till actual payment

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### bop_2021h1__2021h2 #43 · new row · p18
`bop_2021h2:p18:t0:r20`
> II- › 2 (i) Cheque return unpaid in outward clearing same day intercity › (ii) Cheques received in inward clearing and returned unpaid › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Marking of Lien on securities issued by the Bank for other Banks — Yes | c0: 17 | c3: Rs. 750/-

candidates in the old version:
1. p19 `bop_2021h1:p19:t0:r5` — II- › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Issuance of Balance Confirmation Certificate — Yes | c0: 9 | c3: Rs. 300/- per Certificate
2. p19 `bop_2021h1:p19:t0:r12` — II- › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › NIFT charges for Non-MICR coded instrument — No | c0: 15 | c3: Rs.12.50/-
3. p19 `bop_2021h1:p19:t0:r4` — II- › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Photo Copy of the Paid Cheque(s) Upto one year Above one year upto three years Above three years — Yes | c0: 8 | c3: Rs. 250 per cheque Rs. 750/-  …
4. p19 `bop_2021h1:p19:t0:r13` — II- › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Handling Charges for marking of Lien on Govt. securities. — Yes | c0: 16 | c3: Rs 750/-
5. p19 `bop_2021h1:p19:t0:r1` — II- › 2 (i) Cheque return unpaid in outward clearing same day intercity | c3: Rs. 300/-
6. p19 `bop_2021h1:p19:t0:r14` — II- › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Marking of Lien on securities issued by the Bank for other Banks — Yes | c0: 17 | c3: Rs. 750/-

AI: align `6` · changes `none`

your label:
- align: `6`
- changes: `none`

---

### bop_2021h1__2021h2 #44 · new row · p4
`bop_2021h2:p4:x0:r6`
> · Facilities under specialized products/deposit Schemes shall be applicable. › · In case of Govt/Treasury Collections, Service charges i.e. ATM/Debit Card renewal, SMS banking Service charges, Locker rent, account maintaining charges, etc. cannot be recovered from prohibited Accounts of UNSC, OFAC (US) & 4the scheduled Persons/Entities (proscribed individuals/entities) freezed under advice of C&ICD. | charge: Rs. 15/- (inclusive of taxes) will be charged for printing of duplicate challan form; s …

candidates in the old version:
1. p17 `bop_2021h1:p17:t0:r23` — II- › 1 — Size of Locker | c3: Annual Rent (Inclusive of FED/PST)
2. p5 `bop_2021h1:p5:x0:r6` — · Facilities under specialized products/deposit Schemes shall be applicable. › · In case of Govt/Treasury Collections, Service charges i.e. ATM/Debit Card renewal, SMS banking Service charges, Locker rent, account maintaining charges, etc. cannot be recovered  …
3. p3 `bop_2021h1:p3:t0:r18` — O | c1: MOBILE BANKING CHARGES
4. p20 `bop_2021h1:p20:t0:r22` — II- › * SMS Banking Service Charges — Yes | c0: 15 | c3: PKR 60/- per month Free For BOP YES Business Account
5. p3 `bop_2021h1:p3:t0:r17` — N | c1: CHARGES FOR ATM/DEBIT MASTERCARD
6. p3 `bop_2021h1:p3:t0:r19` — P | c1: CHARGES FOR ON LINE BANKING

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### bop_2021h1__2021h2 #45 · new row · p2
`bop_2021h2:p2:t0:r2`
> A | c1: IMPORTS

candidates in the old version:
1. p3 `bop_2021h1:p3:t0:r2` — A | c1: IMPORTS
2. p3 `bop_2021h1:p3:t0:r14` — K | c1: LOCKERS
3. p21 `bop_2021h1:p21:x0:r29` — O- MOBILE BANKING CHARGES › note | note: Note: The above concessionary rates/Charges will apply only to those letters of Credit which cover imports by the Government routed through SBP. In case L/C
4. p13 `bop_2021h1:p13:t0:r20` — II- › note | note: Imports volume (Local +foreign) to be considered for Imports Exports volume (Local +foreign) to be considered for Exports Note:- LCs for machinery / Project will not qualify for volume criteria and rate may be negotiated & agreed by the cust …
5. p8 `bop_2021h1:p8:t0:r2` — Note: › Issuance of Freight Certificate for Imports on FOB Basis. — Yes | c0: 20) | c3: Rs.1000/- Per certificate
6. p3 `bop_2021h1:p3:t0:r3` — B | c1: EXPORTS

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### bop_2021h1__2021h2 #46 · new row · p27
`bop_2021h2:p27:t0:r2`
> II- › Intra-city(Within) | c2: Free | c3: Free

candidates in the old version:
1. p13 `bop_2021h1:p13:t0:r2` — II- › iii) — Cancellation of CDR | c3: Free
2. p9 `bop_2021h1:p9:t0:r15` — EXPORT REFINANCE › ii) If retired after 3 days but within 20 days of lodgment — No | c3: Ps. 56/1,000 per day or as per approval
3. p20 `bop_2021h1:p20:t0:r14` — II- › Cash Withdrawal at BOP ATM | c0: 7 | c3: Free
4. p13 `bop_2021h1:p13:t0:r14` — II- › G- BILLS › III — a) Instruments cleared/collected within Local Area of NIFT | c3: NIL
5. p13 `bop_2021h1:p13:t0:r4` — II- › c) — Verification of Payment Instruments (UC, CDR etc) | c3: Free
6. p18 `bop_2021h1:p18:t0:r24` — II- › a) Reactivation of Dormant/Unclaimed Account within branch — Yes | c0: 1 | c3: FREE (FOR RELATION STRENGTHENING)

AI: align `u` · changes `` · right row not among candidates

your label:
- align: `3`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · nearest free cash-withdrawal row

---

### bop_2021h1__2021h2 #47 · new row · p3
`bop_2021h2:p3:t0:r2`
> Y | women on wheels wow: APNA ROZGAR SCHEME

candidates in the old version:
1. p4 `bop_2021h1:p4:t0:r2` — Y | women on wheels wow: APNA ROZGAR SCHEME
2. p23 `bop_2021h1:p23:t0:r23` — II- › Y- APNA ROZGAR SCHEME › Pre Payment Penalty — Yes | w women on wheels wow#2: 102061054 | w women on wheels wow#3: 5% on Principal outstanding
3. p23 `bop_2021h1:p23:t0:r22` — II- › Y- APNA ROZGAR SCHEME › Penalty on Repossession of Vehicles (Including FED/PST) | w women on wheels wow#2: 102061055 | w women on wheels wow#3: Rs. 10,000/-
4. p23 `bop_2021h1:p23:t0:r21` — II- › Y- APNA ROZGAR SCHEME › Repossession charges — No | w women on wheels wow#2: N/A | w women on wheels wow#3: At actual upto maximum of Rs. 100,000/- whichever is lower
5. p23 `bop_2021h1:p23:t0:r24` — II- › Y- APNA ROZGAR SCHEME › Late/Non-Payment Penalty — Yes | w women on wheels wow#2: 102061045 | w women on wheels wow#3: Re. 1/- per thousand per day of installment amount from due date till actual payment
6. p23 `bop_2021h1:p23:t0:r25` — II- › Y- APNA ROZGAR SCHEME › Vehicle Insurance & Tracker Cost — No | w women on wheels wow#2: N/A | w women on wheels wow#3: Actual - charged by insurance company

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### bop_2021h1__2021h2 #48 · new row · p21
`bop_2021h2:p21:t0:r1`
> II- › Mobile Banking Service Charges | o mobile banking charges#3: Initial Registration fee Free (including 1st year subscription) Annual Subscription (subsequent renewal) Free

candidates in the old version:
1. p24 `bop_2021h1:p24:t0:r26.1` — II- › b) Annual Renewal Fee — Yes | c3: b) Rs.1,000
2. p3 `bop_2021h1:p3:t0:r19` — P | c1: CHARGES FOR ON LINE BANKING
3. p2 `bop_2021h1:p2:t0:r12` — MOBILE BANKING CHARGES — 1st row | page: 21
4. p3 `bop_2021h1:p3:t0:r18` — O | c1: MOBILE BANKING CHARGES
5. p21 `bop_2021h1:p21:x0:r2` — O- MOBILE BANKING CHARGES › O- MOBILE BANKING CHARGES › Annual Subscription (subsequent renewal) Mobile Banking Service Charges 102061059 * Charges currently removed in lieu of COVID-19. Will be applicale once situation is reverted to normal. | charge: PKR 400 …
6. p21 `bop_2021h1:p21:x0:r1` — O- MOBILE BANKING CHARGES › O- MOBILE BANKING CHARGES › Initial Registration fee * (including 1st year subscription) | charge: PKR 400/-

AI: align `g 5,6` · changes `6: row_merge N; cell_edit V charge | 5: row_merge N; cell_edit V charge` · old had two rows, new has one; registration 400 and annual subscription 400 p.a. merged into one row, both Free

your label:
- align: `g 5,6`
- changes: `6: row_merge N; cell_edit V charge | 5: row_merge N; cell_edit V charge`

---

### bop_2021h1__2021h2 #49 · new row · p27
`bop_2021h2:p27:t0:r4`
> II- › Other ATM | c2: N/A | c3: Free

candidates in the old version:
1. p15 `bop_2021h1:p15:t0:r0` — II- › Commitment Fee (for term loans other than Consortium / project lending) — Yes | c0: d) | c2: 102060501 | c3: 0.50% p.a. to be recovered on actual no. of days from 30 days after issuance of DAC till availment or end of availment or end of availability per …
2. p19 `bop_2021h1:p19:t0:r8` — II- › Note: No Provincial Tax / FED for branches operating in Islamabad, AJK, Tribal Areas and Gilgit-Baltistan › Certificate regarding profit & tax deducted during current or other than current financial year — No | c0: 11 b) | c3: Free
3. p15 `bop_2021h1:p15:t0:r10` — II- › Note: Misc. charges may be waived /negotiated with approval from relevant committee/authority. › Other Incidental Expenses Insurance Premium, Legal Charges — No | c0: 3 | c2: 102060404 | c3: Actual/arranged and paid by the customer
4. p12 `bop_2021h1:p12:t0:r7` — II- › Home Remittances a) If proceeds are to be credited to Pak Rupees account maintained with any of our branches. b) Others, where proceeds are to be paid in Pak Rupees to other local banks — Yes | c0: 1 | c3: NIL Charges /Commission on Universal Cheque/Pay  …
5. p20 `bop_2021h1:p20:t0:r14` — II- › Cash Withdrawal at BOP ATM | c0: 7 | c3: Free
6. p13 `bop_2021h1:p13:t0:r13` — II- › G- BILLS › II — Purchase of Bills, Cheques etc. Documentary Bills other than those Drawn against Letters of Credit and Clean Bills/Trade Cheques — No Yes | c3: Markup rate 6 Months KIBOR + 5% with a minimum of Rs. 500/- (plus charges as applicable w.r.t. …

AI: align `u` · changes `` · right row not among candidates

your label:
- align: `a`
- changes: `row_add A`
- source: ai-best-guess (was unsure; not checked against the PDF) · no 'Other ATM' row in the old extraction

---

### bop_2021h1__2021h2 #50 · new row · p26
`bop_2021h2:p26:t0:r19`
> II- › AJ- PUNJAB ROZGAR SCHEME › Late Payment Charges (LPCs) Clean Business Secured Business Secured Logistics Clean Agri Secured Agri Payment is due on 1st of every month, Grace period of 5 days apply. | c3: Re. 1/- per thousand per day on the principal amount to be calculated from monthly installment due date till actual payment

candidates in the old version:
1. p24 `bop_2021h1:p24:t0:r31` — II- › AH- KAMYAB JAWAN YOUTH ENTREPRENEURSHIP SCHEME (KJ-YES) › Late Payment Charges (LPCs) Payment is due on 1st of every month, Grace (unsecured) period of 5 days apply. (vehicle) LPCs shall be applicable from 6th of each month. (SME) If 5th of any month is  …
2. p25 `bop_2021h1:p25:t0:r11` — II- › AI- PUNJAB ROZGAR SCHEME › Late Payment Charges (LPCs) Clean Business Secured Business Secured Logistics Clean Agri Secured Agri Payment is due on 1st of every month, Grace period of 5 days apply. | c3: Re. 1/- per thousand per day on the principal amoun …
3. p24 `bop_2021h1:p24:t0:r6` — II- › AB- ASHIANA HOUSING FINANCE › Late Payment Penalties — Yes | c3: Re. 1/- per thousand per day of installment amount from due date till actual payment
4. p16 `bop_2021h1:p16:t0:r16` — II- › Late / Non-Payment Penalties (including FED/PST) | c2: 102061032 | c3: Re. 1/- per thousand per day of installment amount from due date till actual payment
5. p16 `bop_2021h1:p16:t0:r3` — II- › Late Payment Penalties — Yes | c2: 102061030 | c3: Re. 1/- per thousand per day of installment amount from due date till actual payment
6. p23 `bop_2021h1:p23:t0:r24` — II- › Y- APNA ROZGAR SCHEME › Late/Non-Payment Penalty — Yes | w women on wheels wow#2: 102061045 | w women on wheels wow#3: Re. 1/- per thousand per day of installment amount from due date till actual payment

AI: align `2` · changes `row_move N` · section letter AI -> AJ; section letter AI -> AJ

your label:
- align: `2`
- changes: `row_move N`

---

## alfalah_2025h2__2026h1

### alfalah_2025h2__2026h1 #1 · old row · p37
`alfalah_2025h2:p37:t0:r29`
> Consumer Banking › x) Cheque Book Issuance Charges | c1: Rs. 300/-

candidates in the new version:
1. p40 `alfalah_2026h1:p40:t0:r29` — Consumer Banking › x) Cheque Book Issuance Charges | c1: Rs. 300/-
2. p58 `alfalah_2026h1:p58:t0:r8` — Miscellaneous Charges › 15. Bank Alfalah Kamyab Karobar Average Monthly Balance (requirement for services) Banker’s Cheque Cheque Book Charges ATM Issuance Fee* ATM Annual Fee* ADC SMS Alerts Online Banking Transactions *Only Classic/Gold/Paypak All charges me …
3. p37 `alfalah_2026h1:p37:t0:r0` — Visa/MasterCard/AMEX Card › xviii) Card Replacement Fee (Except Platinum, and Optimus MasterCard) xix) Card Replacement Fee (Platinum Card, Optimus MasterCard & Signature Card) xx) Cheque Return Charges/Rejected Autopay Service Fee xxi ) Step by Step/Credit on …
4. p60 `alfalah_2026h1:p60:t0:r0` — Miscellaneous Charges › 22. Asaan Digital Remittance Account Applicable for existing customers only. New Customer On-Boarding has been discontinued. Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions  …
5. p59 `alfalah_2026h1:p59:t0:r4` — Miscellaneous Charges › 21. Asaan Digital Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: Rs. 22.5/- per leaf Classic Debit Card - PKR 3,500/- Gold Debit Card - PKR 5,000 …
6. p59 `alfalah_2026h1:p59:t0:r0.1` — Miscellaneous Charges › 17. Bank Alfalah SnaPack (Kids Account) ATM/Debit Card Issuance ATM/Debit Card Annual/Renewal Fee ADC SMS Alerts Internet Banking Safe Deposit Lockers Cheque Book Cash Withdrawal b) Above three withdrawals per month by cheque | c1: Rs.  …

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### alfalah_2025h2__2026h1 #2 · old row · p27
`alfalah_2025h2:p27:t0:r10`
> Advances/Finances › 9. Bank Alfalah Fleet Finance › 2- Late Payment Charges | c1: 0.1% per day of the overdue Instalment.

candidates in the new version:
1. p33 `alfalah_2026h1:p33:t0:r9` — Advances/Finances › D. Other Advances › ii) Bank Alfalah Green Energy a) Processing Fee (Up-front with LAF) b) Late Payment Charges | c2: a) New facility/Enhancement/Renewal with Enhancement 0.2% of loan amount or Rs. 5,000/-, whichever is higher b) Markup@Rs. …
2. p30 `alfalah_2026h1:p30:t0:r2` — Advances/Finances › 2- Late Payment Charges | c1: 0.1% per day of the overdue Instalment.
3. p30 `alfalah_2026h1:p30:t0:r0` — Advances/Finances › note | note: 8. Bank Alfalah Bill and Cash Processing Fee (Up-front with LAF) New facility/enhancement/renewal 55595 with enhancement Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 5,000 From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimu …
4. p29 `alfalah_2026h1:p29:t0:r10` — Advances/Finances › Bank Alfalah Quick Finance | c0: 5.
5. p29 `alfalah_2026h1:p29:t0:r0` — Advances/Finances › Bank Alfalah Milkiat Finance | c0: 4.
6. p29 `alfalah_2026h1:p29:t0:r15` — Advances/Finances › EEZEE Finance | c0: 6.

AI: align `2` · changes `none` · parent label lost

your label:
- align: `2`
- changes: `none`

---

### alfalah_2025h2__2026h1 #3 · old row · p46
`alfalah_2025h2:p46:t0:r5`
> General Banking › 1.c) — Cash Handling Charges on Outward Remittance Payment | c2: 0.5% will be applicable only on cash amount deposited in FCY account, if the differential that is to be remitted is not maintained with the Bank for minimum period of 15 days.

candidates in the new version:
1. p18 `alfalah_2026h1:p18:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
2. p16 `alfalah_2026h1:p16:t0:r0` — Imports › note | note: 1. Letter of Credit Commission 1.a) i) Cash Letter of Credit Based on volumes during a calendar Volume < 10 M 52305 year/currency of limit(s) and 1st Quarter-0.4% Subsequent Quarter-0.25% arrangement with customer/group Volume 10 M-100 M …
3. p75 `alfalah_2026h1:p75:t0:r9` — Roshan Digital Account › Foreign Demand Draft | c0: 33. | c2: USD 15 or equivalent PKR + SWIFT charges. Additional 0.5% will be applicable only on cash amount deposited in FCY account, if the differential amount to be remitted is not maintained with the Bank f …
4. p49 `alfalah_2026h1:p49:t0:r2` — and Cheque Purchase › 1 . c ) C Ra es mh iH tta an nd celin Pg C ymha er ng tes on Outward a | c1: 0.5% will be applicable only on cash amount deposited in FCY account, if the differential that is to be remitted is not maintained with the Bank for minimum peri …
5. p53 `alfalah_2026h1:p53:t0:r0` — D. Miscellaneous Charges › note | note: 2. Statements/Advices 2.a) Statement of Account on request Rs. 35/- per statement 55532 (including duplicate) (inclusive of FED/Sales Tax) Statement of Account for closed Rs. 10/- per page with a maximum 55532 accounts a …
6. p49 `alfalah_2026h1:p49:t0:r3` — and Cheque Purchase › 1.d) Demand Draft through Debit of Account | c1: USD 15 or equivalent PKR + SWIFT charges. Additional 0.5% will be applicable only on cash amount deposited in FCY account, if the differential amount that is to be remitted is not maintaine …

AI: align `4` · changes `none` · b: garbled text in new row; new row garbled

your label:
- align: `4`
- changes: `none`

---

### alfalah_2025h2__2026h1 #4 · old row · p64
`alfalah_2025h2:p64:x0:r43`
> K - Digital Channels/Alternative Delivery Channels › 15. Cash Deposit Machine - Charges › Bank Alfalah Accounts › Up to | charge: Rs. 10,001 to 100,000 - Fee: Rs. 50 + FED

candidates in the new version:
1. p67 `alfalah_2026h1:p67:t0:r17` — Digital Banking › 15. Cash Deposit Machine - Charges Bank Alfalah Accounts Other Bank Accounts 52 | c1: BAFL deposits during off-banking hours* Up to Rs. 10,000 - Fee: Rs. 25 + FED Rs. 10,001 to 100,000 - Fee: Rs. 50 + FED Rs. 100,001 to 250,000 - Fee: Rs. 100 …
2. p36 `alfalah_2026h1:p36:t0:r0` — Visa/MasterCard/AMEX Card › note | note: 1. Credit Card Operations i) Service Fee Visa Classic Credit Card 3.83% per month (46% Annual Percentage Rate) on Cash Advance 3.83% per month (46% Annual Percentage Rate) on Retail Transactions All Other Cards Includin …
3. p30 `alfalah_2026h1:p30:t0:r0` — Advances/Finances › note | note: 8. Bank Alfalah Bill and Cash Processing Fee (Up-front with LAF) New facility/enhancement/renewal 55595 with enhancement Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 5,000 From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimu …
4. p36 `alfalah_2026h1:p36:t0:r4` — Visa/MasterCard/AMEX Card › ii) Platinum Card Annual Fee (New Acquisition) iii) Platinum Supplementary Card Annual Fee (New Acquisition) iv) Visa Ultra Cash Back Credit Card (Issuance Fee) v) Visa Ultra Cash Back Credit Card (Annual Fee) vi) Visa Ultra Cash Ba …
5. p41 `alfalah_2026h1:p41:t0:r21` — Consumer Banking › A. Visa/MasterCard/AMEX Card › 5. Debit Card › iii) Basic Card Replacement Fee: › Roshan Digital Account vi) Debit Card Delivery Fee on Roshan Digital Account | c1: At Actual (Capped at Rs.5,000/-)
6. p60 `alfalah_2026h1:p60:t0:r2` — Miscellaneous Charges › 24. Bank Alfalah Kashtkaar Current Account Cheque Book Debit Card Alfa Internet Banking E-Statements Online Transactions For PKR Current Accounts Loans | c1: First Cheque Book Free (25 leaves) Free Issuance of PayPak Debit Card Free Fre …

AI: align `1` · changes `row_merge N` · new row merges the slabs; slabs merged into one row; Rs 50 + FED unchanged

your label:
- align: `1`
- changes: `row_merge N`

---

### alfalah_2025h2__2026h1 #5 · old row · p16
`alfalah_2025h2:p16:t0:r2`
> Imports › 6.b) Renewal | c1: Renewal at existing/reduced level Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 4,700/- From Rs. 5M to Rs. 9.999M - Up to 0.2% or minimum of PKR 6,500/- From Rs. 10M to Rs. 49.999M - Up to 0.2% or a minimum of PKR 11,500/- From Rs. 50M to Rs. 99.999M - Up to 0.2% or a minimum of PKR 17,500/- Above Rs. 100M - Up to 0.2% or a minimum of PKR 27,500/- Or as per arrangement approved by the Bank's Competent Authority.

candidates in the new version:
1. p30 `alfalah_2026h1:p30:t0:r0` — Advances/Finances › note | note: 8. Bank Alfalah Bill and Cash Processing Fee (Up-front with LAF) New facility/enhancement/renewal 55595 with enhancement Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 5,000 From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimu …
2. p22 `alfalah_2026h1:p22:t0:r1` — Exports › 5.a) Renewal | c1: Renewal at existing/reduced level Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 4,700 From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimum of PKR 6,500 From Rs. 10M to Rs. 49.999M - Up to 0.2% or a minimum of PKR 11,500 From Rs. …
3. p19 `alfalah_2026h1:p19:t0:r1` — Imports › 6.a) New Facility/Enhancement | c1: New facility/enhancement/renewal with enhancement Up to Rs. 4.999M - Up to 0.2% or a minimu of PKR 4,700/- From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimum of PKR 6,500/- From Rs. 10M to Rs. 49.999M - Up to 0.2% …
4. p19 `alfalah_2026h1:p19:t0:r2` — Imports › 6.b) Renewal | c1: Renewal at existing/reduced level Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 4,700/- From Rs. 5M to Rs. 9.999M - Up to 0.2% or minimum of PKR 6,500/- From Rs. 10M to Rs. 49.999M - Up to 0.2% or a minimum of PKR 11,500/- From …
5. p22 `alfalah_2026h1:p22:t0:r2` — Exports › 5.b) EOL/OTT | c1: Up to Rs. 19.999M - Up to 0.2% or a minimum of PKR 4,700 From Rs. 20M to Rs. 49.999M - Up to 0.2% or a minimum of PKR 7,500 Above Rs. 50M - Up to 0.2% or a minimum of PKR 10,000 Or as per arrangement approved by the Bank's Competen …
6. p19 `alfalah_2026h1:p19:t0:r3` — Imports › 6.c) EOL/OTT | c1: Up to Rs. 19.999M - Up to 0.2% or a minimum of PKR 4,700/- From Rs. 20M to Rs. 49.999M - Up to 0.2% or minimum of PKR 7,500/- Above Rs. 50M - Up to 0.2% or a minimum of PKR 10,000/- Or as per arrangement approved by the Bank’s Comp …

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### alfalah_2025h2__2026h1 #6 · old row · p18
`alfalah_2025h2:p18:t0:r16`
> Exports › 4.u) B2C transaction per invoice | c1: Rs. 200/-

candidates in the new version:
1. p21 `alfalah_2026h1:p21:t0:r16` — Exports › 4.u) B2C transaction per invoice | c1: Rs. 250/-
2. p59 `alfalah_2026h1:p59:t0:r4` — Miscellaneous Charges › 21. Asaan Digital Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: Rs. 22.5/- per leaf Classic Debit Card - PKR 3,500/- Gold Debit Card - PKR 5,000 …
3. p39 `alfalah_2026h1:p39:t0:r1` — Visa/MasterCard/AMEX Card › i) Service Fee ii) Late Fee iii) Cash Withdrawal Fee: (a) Cash Advance Fee (b) Acquiring Bank Charges iv) Cheque/Cash Pickup Fee v) Over-limit Fee vi) Card Replacement Fee vii) Cheque Return Charges/Rejected Autopay Service Fee viii …
4. p60 `alfalah_2026h1:p60:t0:r0` — Miscellaneous Charges › 22. Asaan Digital Remittance Account Applicable for existing customers only. New Customer On-Boarding has been discontinued. Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions  …
5. p37 `alfalah_2026h1:p37:t0:r0` — Visa/MasterCard/AMEX Card › xviii) Card Replacement Fee (Except Platinum, and Optimus MasterCard) xix) Card Replacement Fee (Platinum Card, Optimus MasterCard & Signature Card) xx) Cheque Return Charges/Rejected Autopay Service Fee xxi ) Step by Step/Credit on …
6. p17 `alfalah_2026h1:p17:t0:r6` — Imports › 1.j) FI Issuance | c1: Rs. 100/- per transaction

AI: align `1` · changes `cell_edit V c1` · 200 -> 250; B2C per invoice 200 -> 250

your label:
- align: `1`
- changes: `cell_edit V c1`

---

### alfalah_2025h2__2026h1 #7 · old row · p59
`alfalah_2025h2:p59:t0:r15`
> Digital Banking › 2. UnionPay Chip Card › ii) Card Replacement Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-

candidates in the new version:
1. p62 `alfalah_2026h1:p62:t0:r4` — Digital Banking › 1. PayPak Chip Card › ii) Card Replacement Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
2. p64 `alfalah_2026h1:p64:t0:r9` — Digital Banking › 2. UnionPay Chip Card › ii) Card Replacement Fee | note fees will be applicable on all branchless banking carded wallet products#1: Rs. 250/-
3. p63 `alfalah_2026h1:p63:t0:r19` — Digital Banking › 2. UnionPay Chip Card › ii) Card Replacement Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
4. p65 `alfalah_2026h1:p65:t0:r16` — Digital Banking › 2. UnionPay Chip Card › ii) Card Replacement Fee* | note fees will be applicable on all branchless banking carded wallet products#1: Up to Rs. 500/-
5. p63 `alfalah_2026h1:p63:t0:r8` — Digital Banking › 1. PayPak Chip Card › ii) Card Replacement Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
6. p62 `alfalah_2026h1:p62:t0:r15` — Digital Banking › 2. UnionPay Chip Card › ii) Card Replacement Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-

AI: align `6?` · changes `none` · several UnionPay wallets; page offset +3

your label:
- align: `6?`
- changes: `none`

---

### alfalah_2025h2__2026h1 #8 · old row · p20
`alfalah_2025h2:p20:t0:r27`
> Trade Services › D. Inland Letters of Credit › 1.g) Handling of Discrepant Documents | c foreign bills purchased collection#2: Rs. 3,000/- per bill to be deducted from proceeds.

candidates in the new version:
1. p18 `alfalah_2026h1:p18:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
2. p23 `alfalah_2026h1:p23:t0:r11` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.b) i) Amendments — amendment | c1: Rs. 1,800/- (flat) per
3. p23 `alfalah_2026h1:p23:t0:r26` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.g) Handling of Discrepant Documents | c1: Rs. 3,000/- per bill to be deducted from proceeds.
4. p23 `alfalah_2026h1:p23:t0:r34` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.b) Clean (including cheques) | c1: 10,000/- Rs. 1,000/- flat on bill equivalent of
5. p23 `alfalah_2026h1:p23:t0:r7` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.a) Issuance — part thereof. | c1: 0.4% per quarter or
6. p23 `alfalah_2026h1:p23:t0:r25` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.f) Sales Tax FED/Sales Tax Invoice Certificate | c1: Rs. 360/-

AI: align `3` · changes `none`

your label:
- align: `3`
- changes: `none`

---

### alfalah_2025h2__2026h1 #9 · old row · p44
`alfalah_2025h2:p44:t0:r1`
> Visa/MasterCard/AMEX Card › i) Processing Fee Processing Fee (local salaried) Processing Fee (self-employed/businessperson) Processing Fee (expatriate customer) Processing Fee (Bank Alfalah Green Energy / Home Solar Financing) For All Customers and Amounts Bank Alfalah Ghar Asaan, including Low Cost Segment Processing Fee (for all segments) Processing Fee - Roshan Apna Ghar (Home Finance for RDA Customer) ii) Evaluation Charges iii) Documentation Charges iv) Late Payment Charges (For All Home Fi …

candidates in the new version:
1. p30 `alfalah_2026h1:p30:t0:r8` — Advances/Finances › 8- Income Estimation Charges (if applicable) | c1: At actual
2. p45 `alfalah_2026h1:p45:t0:r3.0` — Visa/MasterCard/AMEX Card › i) Processing Fee | c1: Rs. 2,500/-
3. p67 `alfalah_2026h1:p67:t0:r0` — Digital Banking › iv) Early Settlement Charges | c1: NIL
4. p47 `alfalah_2026h1:p47:t0:r1` — Visa/MasterCard/AMEX Card › i) Processing Fee Processing Fee (local salaried) Processing Fee (self-employed/businessperson) Processing Fee (expatriate customer) Processing Fee (Bank Alfalah Green Energy / Home Solar Financing) For All Customers and Amounts Low …
5. p48 `alfalah_2026h1:p48:t0:r10` — Visa/MasterCard/AMEX Card › a) Fixed Fees | c1: NIL
6. p45 `alfalah_2026h1:p45:t0:r3.1` — Visa/MasterCard/AMEX Card › ii) Annual Fee | c1: Rs. 2,000/-

AI: align `4` · changes `row_add A label; row_add A label; row_rename A label ?` · new processing-fee lines for Instant Solar Finance and MGMA; 'Ghar Asaan' dropped from Low Cost Segment

your label:
- align: `4`
- changes: `row_add A label; row_add A label; row_rename A label ?`

---

### alfalah_2025h2__2026h1 #10 · old row · p61
`alfalah_2025h2:p61:t0:r4`
> Digital Banking › ix) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PKR 200/- (whichever is lower) will be charged.

candidates in the new version:
1. p63 `alfalah_2026h1:p63:t0:r2` — Digital Banking › 2. UnionPay Chip Card › ix) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly l …
2. p65 `alfalah_2026h1:p65:t0:r9` — Digital Banking › 2. UnionPay Chip Card › ix) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly l …
3. p64 `alfalah_2026h1:p64:t0:r4` — Digital Banking › 2. UnionPay Chip Card › ix) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly l …
4. p66 `alfalah_2026h1:p66:t0:r1` — Digital Banking › 2. UnionPay Chip Card › ix) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly l …
5. p62 `alfalah_2026h1:p62:t0:r9` — Digital Banking › 1. PayPak Chip Card › vii) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly li …
6. p63 `alfalah_2026h1:p63:t0:r13` — Digital Banking › 1. PayPak Chip Card › vii) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly li …

AI: align `3?` · changes `none` · page offset +3

your label:
- align: `3?`
- changes: `none`

---

### alfalah_2025h2__2026h1 #11 · old row · p17
`alfalah_2025h2:p17:t0:r22`
> Trade Services › B. Exports › 4.c) — Discrepant Documents Charges | c3: Minimum Rs.2,500/- Maximum 0.1% subject to ceiling of Rs.6,000/- plus courier charges or as per arrangement approved by the Credit and Business authorities.

candidates in the new version:
1. p24 `alfalah_2026h1:p24:t0:r0` — Inland Letters of Credit › note | note: 3. Purchase of Bills/Cheques etc. 3.a) i) Documentary Bills other than 0.45% minimum Rs. 200/- plus markup 52330 those drawn against Letter of Credit from the date of purchase to the date of payment and courier charges.  …
2. p23 `alfalah_2026h1:p23:t0:r29` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.a) Documentary minimum Rs. 900/- or as | c1: Inland Export Collection : 0.40% of document value per arrangement approved by the Credit and Business authorities
3. p20 `alfalah_2026h1:p20:t0:r0` — Exports › note | note: 1. Letter of Credit 1.a) i. Advising our customer Rs. 2,500/- (flat) 52316 ii. Advising other customer Rs. 3,500/- (flat) iii. Advising Inland Letter of Credit Rs. 2,000/- (flat) 1.b) Amendment Amendment Advising for customers 52316 Rs.  …
4. p20 `alfalah_2026h1:p20:t0:r3` — Exports › 4.c) Discrepant Documents Charges | c1: Minimum Rs.2,500/- Maximum 0.1% subject to ceiling of Rs.6,000/- plus courier charges or as per arrangement approved by the Credit and Business authorities.
5. p18 `alfalah_2026h1:p18:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
6. p23 `alfalah_2026h1:p23:t0:r8` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.a) Issuance — part thereof. | c1: Minimum Rs. 2,000/- or as per arrangement approved by the Credit and Business authorities.

AI: align `4` · changes `none`

your label:
- align: `4`
- changes: `none`

---

### alfalah_2025h2__2026h1 #12 · old row · p56
`alfalah_2025h2:p56:t0:r1`
> General Banking › Bank Alfalah SnaPack (Kids Account) ATM/Debit Card Issuance | c0: 17. | c2: Free

candidates in the new version:
1. p60 `alfalah_2026h1:p60:t0:r2` — Miscellaneous Charges › 24. Bank Alfalah Kashtkaar Current Account Cheque Book Debit Card Alfa Internet Banking E-Statements Online Transactions For PKR Current Accounts Loans | c1: First Cheque Book Free (25 leaves) Free Issuance of PayPak Debit Card Free Fre …
2. p39 `alfalah_2026h1:p39:t0:r1` — Visa/MasterCard/AMEX Card › i) Service Fee ii) Late Fee iii) Cash Withdrawal Fee: (a) Cash Advance Fee (b) Acquiring Bank Charges iv) Cheque/Cash Pickup Fee v) Over-limit Fee vi) Card Replacement Fee vii) Cheque Return Charges/Rejected Autopay Service Fee viii …
3. p59 `alfalah_2026h1:p59:t0:r1` — Miscellaneous Charges › 18. Bank Alfalah Asaan Remittance Account Cheque Book ATM/Debit Card (Issuance and Annual Fee) ADC SMS Alerts E-Statements WHT Exemption Applicable for existing customers only. New Customer On-Boarding has been discontinued. | c1: First …
4. p59 `alfalah_2026h1:p59:t0:r0.0` — Miscellaneous Charges › 17. Bank Alfalah SnaPack (Kids Account) ATM/Debit Card Issuance ATM/Debit Card Annual/Renewal Fee ADC SMS Alerts Internet Banking Safe Deposit Lockers Cheque Book Cash Withdrawal a) Three withdrawals per month by cheque | c1: PKR 500,00 …
5. p42 `alfalah_2026h1:p42:t0:r0` — Visa/MasterCard/AMEX Card › ix) Bank Alfalah Kamyab Karobar x) Bank Alfalah Asaan Remittance Account Applicable for existing customers only. New Customer On-Boarding has been discontinued. xi) Asaan Digital Account xii) Asaan Digital Remittance Account Applica …
6. p59 `alfalah_2026h1:p59:t0:r0.1` — Miscellaneous Charges › 17. Bank Alfalah SnaPack (Kids Account) ATM/Debit Card Issuance ATM/Debit Card Annual/Renewal Fee ADC SMS Alerts Internet Banking Safe Deposit Lockers Cheque Book Cash Withdrawal b) Above three withdrawals per month by cheque | c1: Rs.  …

AI: align `4` · changes `none ?` · new row merges SnaPack services; new row glues many SnaPack services; card issuance still Free

your label:
- align: `4`
- changes: `none ?`

---

### alfalah_2025h2__2026h1 #13 · old row · p30
`alfalah_2025h2:p30:t0:r5`
> Advances/Finances › i) Processing Fee per application Up to Rs. 10.0 M | c1: Fresh 0.25% of approved limit or min Rs. 10,000/- whichever is higher | c3: Renewal 0.15% of approved limit or min Rs. 7,500/-which- ever is higher

candidates in the new version:
1. p29 `alfalah_2026h1:p29:t0:r16` — Advances/Finances › i) Processing Charges | c2: Rs. 2,000/- | c3: 52041
2. p33 `alfalah_2026h1:p33:t0:r5` — Advances/Finances › i) Processing Fee per application Up to Rs. 10.0 M | c1: Fresh 0.25% of approved limit or min Rs. 10,000/- whichever is higher | c3: Renewal 0.15% of approved limit or min Rs. 7,500/-which- ever is higher
3. p34 `alfalah_2026h1:p34:t0:r0` — Advances/Finances › iv) SME ASAAN Finance Scheme a) Processing Fee (Up-front with LAF) b) Late Payment Charges | c1: a) New facility: Up to Rs. 5.00M 0.25% of facility amount or Rs. 10,000/- whichever is higher Above Rs. 5.00M up to Rs. 10M 0.20% of facility a …
4. p28 `alfalah_2026h1:p28:t0:r0` — Advances/Finances › A. — Advances | c3: GL Account
5. p29 `alfalah_2026h1:p29:t0:r11` — Advances/Finances › i) Processing Charges | c2: Rs. 1,600/- per application | c3: 55567
6. p33 `alfalah_2026h1:p33:t0:r1` — Advances/Finances › i) Processing Fee | c2: 1% of approved limit or Min. Rs. 10,000 whichever is higher - for fresh loans or as approved by Approving authority.

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### alfalah_2025h2__2026h1 #14 · old row · p15
`alfalah_2025h2:p15:t0:r18`
> Trade Services › A. Imports › 5.h) — Temporary financing due to non-payment on maturity date of FATR/FIM/FAPC/FAFB, any other liability arising out of unarranged/ forced situation | c2: Mark-up @ Rs.0.50/- per 1000/- on the bill amount shall be charged or as per arrangement approved by the Credit and Business authorities.

candidates in the new version:
1. p18 `alfalah_2026h1:p18:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
2. p27 `alfalah_2026h1:p27:t0:r2` — Advances › 2.h) Temporary LCY Financing due to non-payment on maturity date of acceptance liability, overdue post import facility STF/FIM/FAPC/- FAFB/STF/TF or any other liability arising out of unarranged/forced situation | c1: Markup@Rs. 0.82/- per 1,000/- d …
3. p18 `alfalah_2026h1:p18:t0:r8` — Imports › 5.h) Temporary financing due to non-payment on maturity date of FATR/FIM/FAPC/FAFB, any other liability arising out of unarranged/ forced situation | c1: Mark-up @ Rs.0.50/- per 1000/- on the bill amount shall be charged or as per arrangement approve …
4. p27 `alfalah_2026h1:p27:t0:r5` — Advances › iii) Temporary financing due to non-payment on maturity date of acceptance liability under FE25 12 | c1: Import: If loan is not settled within due date then penalty subject to the treasury approved rates + 3% (penalty amount)” is to be charged from  …
5. p35 `alfalah_2026h1:p35:t0:r1` — Advances/Finances › 1.e) Issued at other Bank's request in Pakistan | c1: As per arrangement approved by the Credit and Business authorities.
6. p16 `alfalah_2026h1:p16:t0:r2` — Imports › ii) LCs to be issued against 100% cash margin | c1: As per arrangement with the customer approved by the Credit and Business authorities.

AI: align `3` · changes `none`

your label:
- align: `3`
- changes: `none`

---

### alfalah_2025h2__2026h1 #15 · old row · p20
`alfalah_2025h2:p20:t0:r12`
> Trade Services › D. Inland Letters of Credit › 1.b) i) Amendments — amendment | c foreign bills purchased collection#2: Rs. 1,800/- (flat) per

candidates in the new version:
1. p23 `alfalah_2026h1:p23:t0:r19` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.d) Service charges/retirement commission on retirement of Sight/Usance Bills per arrangement | c1: 0.125 % of bill amount (flat) minimum Rs. 900/- or as approved by the Credit and Business …
2. p23 `alfalah_2026h1:p23:t0:r12` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1. Letter of Credit › ii) Amendment involving increase in — amendment plus amount and/or extension in period of dispatch/delivery/negotiation | c1: Rs. 1,400/- per commission as per item num …
3. p23 `alfalah_2026h1:p23:t0:r11` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.b) i) Amendments — amendment | c1: Rs. 1,800/- (flat) per
4. p20 `alfalah_2026h1:p20:t0:r0` — Exports › note | note: 1. Letter of Credit 1.a) i. Advising our customer Rs. 2,500/- (flat) 52316 ii. Advising other customer Rs. 3,500/- (flat) iii. Advising Inland Letter of Credit Rs. 2,000/- (flat) 1.b) Amendment Amendment Advising for customers 52316 Rs.  …
5. p23 `alfalah_2026h1:p23:t0:r34` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.b) Clean (including cheques) | c1: 10,000/- Rs. 1,000/- flat on bill equivalent of
6. p23 `alfalah_2026h1:p23:t0:r14` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.c) Acceptance Commission | c1: a) Rs. 600 (flat) per bill charged at the time of retirement of bills.

AI: align `3` · changes `none`

your label:
- align: `3`
- changes: `none`

---

### alfalah_2025h2__2026h1 #16 · old row · p49
`alfalah_2025h2:p49:t0:r5`
> General Banking › 3.a) Sale/Purchase of Shares | c4: minimum Rs. 75/-.

candidates in the new version:
1. p52 `alfalah_2026h1:p52:t0:r4` — 3. Sale/Purchase of Securities › 3.a) Sale/Purchase of Shares | c4: minimum Rs. 75/-.
2. p52 `alfalah_2026h1:p52:t0:r5` — 3. Sale/Purchase of Securities › 3.b) — of interest/ | c4: 0.5% on the amount
3. p52 `alfalah_2026h1:p52:t0:r1` — 3. Sale/Purchase of Securities › 3.a) Sale/Purchase of Shares on | c4: purchase price or cost thereof. Minimum Rs. 50/- and 0.10%
4. p52 `alfalah_2026h1:p52:t0:r3` — 3. Sale/Purchase of Securities › 3.a) Sale/Purchase of Shares | c4: amount exceeding Rs. 10,000/- or
5. p52 `alfalah_2026h1:p52:t0:r6` — 3. Sale/Purchase of Securities › 3.a) Sale/Purchase of Shares › Dividend renewal/consideration/subdivision of Govt. Securities) | c4: return/dividend collected/paid Government agencies minimum Rs. 50/-. Government agencies.
6. p47 `alfalah_2026h1:p47:t0:r1` — Visa/MasterCard/AMEX Card › i) Processing Fee Processing Fee (local salaried) Processing Fee (self-employed/businessperson) Processing Fee (expatriate customer) Processing Fee (Bank Alfalah Green Energy / Home Solar Financing) For All Customers and Amounts Low …

AI: align `1` · changes `none`

your label:
- align: `1`
- changes: `none`

---

### alfalah_2025h2__2026h1 #17 · old row · p48
`alfalah_2025h2:p48:t0:r1`
> and Safe Deposit Lockers › 1.a) Fee for Safe Deposit Lockers | c1: (To be recovered in advance or at commencement of the period for a year)

candidates in the new version:
1. p51 `alfalah_2026h1:p51:t0:r5` — and Safe Deposit Lockers › note | note: Depositor maintaining deposit monthly average balance of Rs. 2 million or US$ 25,000 in current account, or monthly average balance of Rs. 500,000 in PKR Pehchaan Current Account, or monthly average balance of Rs. 5 mill …
2. p51 `alfalah_2026h1:p51:t0:r10` — and Safe Deposit Lockers › 2. Digital Locker | c1: Rental fee (to be received in advance or at commencement of the period for a year) Small Locker – Rent PKR 30,000/- per Annum Medium Locker - PKR 40,000 /- per Annum Large Locker - PKR 50,000/- per Annum Secur …
3. p69 `alfalah_2026h1:p69:t0:r14` — Digital Banking › v. Wallet to CNIC › M - Over Draft › N - Digital Locker | c2: Rental fee (to be received in advance or at commencement of the period for a year) Small Locker – Rent PKR 30,000/- per Annum Medium Locker - PKR 40,000 /- per Annum Large Locker - …
4. p51 `alfalah_2026h1:p51:t0:r1` — and Safe Deposit Lockers › 1.a) Fee for Safe Deposit Lockers | c1: (To be recovered in advance or at commencement of the period for a year)
5. p51 `alfalah_2026h1:p51:t0:r6` — and Safe Deposit Lockers › 1.b) Key Deposit (in advance to be refunded on termination) | c1: Equivalent to annual rent of one year according to the size of the locker.
6. p51 `alfalah_2026h1:p51:t1:r2` — C. Sale/Purchase of Securities, › 1.a) — Fee for Safe Deposit Lockers | c2: (To be recovered in advance or at commencement of the period for a year)

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### alfalah_2025h2__2026h1 #18 · old row · p18
`alfalah_2025h2:p18:t0:r13`
> Exports › 4.r) Export Performance Verification | c1: Rs. 1,200/- per EE form

candidates in the new version:
1. p21 `alfalah_2026h1:p21:t0:r10` — Exports › 4.o) Export Proceed Transfer | c1: 0.1% or Rs. 1,350/-, whichever is lower
2. p21 `alfalah_2026h1:p21:t0:r7` — Exports › 4.l) NOC issuing charges for each Form 'E' | c1: Rs. 600/- per form
3. p20 `alfalah_2026h1:p20:t0:r2.0` — Exports › 4.b) i) DLTL per Eform | c1: Rs. 1,800/- Per GD/FI 0.125% or
4. p21 `alfalah_2026h1:p21:t0:r13` — Exports › 4.r) Export Performance Verification | c1: Rs. 1,200/- per EE form
5. p46 `alfalah_2026h1:p46:t0:r1` — Visa/MasterCard/AMEX Card › i) Processing & Documentation Charges per application ii) Processing & documentation charges per application Co-borrower case iii) Vehicle Evaluation Charges (if applicable) iv) Registration Service Charges v) Early Payment Charges  …
6. p21 `alfalah_2026h1:p21:t0:r9` — Exports › 4.n) Issuance of business performance certificate of previous years | c1: Rs. 1,000/- per certificate

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### alfalah_2025h2__2026h1 #19 · old row · p33
`alfalah_2025h2:p33:t0:r19`
> Visa/MasterCard/AMEX Card › 1. Credit Card Operations › xv) Cash Withdrawal Fee: a) Cash Advance Fee/Call & Pay Fee | c2: Rs. 1,200/- or 3% of cash advance amount, whichever is higher

candidates in the new version:
1. p42 `alfalah_2026h1:p42:t0:r0` — Visa/MasterCard/AMEX Card › ix) Bank Alfalah Kamyab Karobar x) Bank Alfalah Asaan Remittance Account Applicable for existing customers only. New Customer On-Boarding has been discontinued. xi) Asaan Digital Account xii) Asaan Digital Remittance Account Applica …
2. p36 `alfalah_2026h1:p36:t0:r4` — Visa/MasterCard/AMEX Card › ii) Platinum Card Annual Fee (New Acquisition) iii) Platinum Supplementary Card Annual Fee (New Acquisition) iv) Visa Ultra Cash Back Credit Card (Issuance Fee) v) Visa Ultra Cash Back Credit Card (Annual Fee) vi) Visa Ultra Cash Ba …
3. p37 `alfalah_2026h1:p37:t0:r0` — Visa/MasterCard/AMEX Card › xviii) Card Replacement Fee (Except Platinum, and Optimus MasterCard) xix) Card Replacement Fee (Platinum Card, Optimus MasterCard & Signature Card) xx) Cheque Return Charges/Rejected Autopay Service Fee xxi ) Step by Step/Credit on …
4. p36 `alfalah_2026h1:p36:t0:r0` — Visa/MasterCard/AMEX Card › note | note: 1. Credit Card Operations i) Service Fee Visa Classic Credit Card 3.83% per month (46% Annual Percentage Rate) on Cash Advance 3.83% per month (46% Annual Percentage Rate) on Retail Transactions All Other Cards Includin …
5. p45 `alfalah_2026h1:p45:t0:r3.1` — Visa/MasterCard/AMEX Card › ii) Annual Fee | c1: Rs. 2,000/-
6. p39 `alfalah_2026h1:p39:t0:r1` — Visa/MasterCard/AMEX Card › i) Service Fee ii) Late Fee iii) Cash Withdrawal Fee: (a) Cash Advance Fee (b) Acquiring Bank Charges iv) Cheque/Cash Pickup Fee v) Over-limit Fee vi) Card Replacement Fee vii) Cheque Return Charges/Rejected Autopay Service Fee viii …

AI: align `u` · changes ``

your label:
- align: `b 6`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · glued credit-card block that contains Cash Advance Fee

---

### alfalah_2025h2__2026h1 #20 · old row · p20
`alfalah_2025h2:p20:t0:r2`
> Trade Services › 1.b) FCY Cheques/Drafts/TCs sent on collection equivalent FCY). | c foreign bills purchased collection#2: US$ 25 plus actual courier charges, (correspondent bank charges will be extra-if any, FCY Cheques drawn on foreign Banks should be ≥ US$ 1,000/- or

candidates in the new version:
1. p53 `alfalah_2026h1:p53:t0:r0` — D. Miscellaneous Charges › note | note: 2. Statements/Advices 2.a) Statement of Account on request Rs. 35/- per statement 55532 (including duplicate) (inclusive of FED/Sales Tax) Statement of Account for closed Rs. 10/- per page with a maximum 55532 accounts a …
2. p23 `alfalah_2026h1:p23:t0:r35` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.b) Clean (including cheques) | c1: USD 10,000 and above. No courier charges for cheques sent on collection to banks situated in same tehsil.
3. p23 `alfalah_2026h1:p23:t0:r1` — C. Foreign Bills Purchased/Collection › 1.b) FCY Cheques/Drafts/TCs sent on collection equivalent FCY). | c1: US$ 25 plus actual courier charges, (correspondent bank charges will be extra-if any, FCY Cheques drawn on foreign Banks should be ≥ US$ 1,000/- or
4. p23 `alfalah_2026h1:p23:t0:r4` — C. Foreign Bills Purchased/Collection › 1.c) Registration of student case | c1: US$ 100 first year, every renewal US$ 75 plus applicable remittance charges.
5. p18 `alfalah_2026h1:p18:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
6. p23 `alfalah_2026h1:p23:t0:r34` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.b) Clean (including cheques) | c1: 10,000/- Rs. 1,000/- flat on bill equivalent of

AI: align `3` · changes `none`

your label:
- align: `3`
- changes: `none`

---

### alfalah_2025h2__2026h1 #21 · old row · p60
`alfalah_2025h2:p60:t0:r1`
> Digital Banking › viii)Arbitration Charges | c1: US$ 500

candidates in the new version:
1. p63 `alfalah_2026h1:p63:t0:r1` — Digital Banking › 2. UnionPay Chip Card › viii)Arbitration Charges | note fees will be applicable on all branchless banking carded wallet products#1: US$ 500
2. p65 `alfalah_2026h1:p65:t0:r8` — Digital Banking › 2. UnionPay Chip Card › viii) Arbitration Charges | note fees will be applicable on all branchless banking carded wallet products#1: US$ 500
3. p64 `alfalah_2026h1:p64:t0:r3` — Digital Banking › 2. UnionPay Chip Card › viii) Arbitration Charges | note fees will be applicable on all branchless banking carded wallet products#1: US$ 500/-
4. p64 `alfalah_2026h1:p64:t0:r13` — Digital Banking › 2. UnionPay Chip Card › vi) Arbitration Charges | note fees will be applicable on all branchless banking carded wallet products#1: US$ 500
5. p39 `alfalah_2026h1:p39:t0:r1` — Visa/MasterCard/AMEX Card › i) Service Fee ii) Late Fee iii) Cash Withdrawal Fee: (a) Cash Advance Fee (b) Acquiring Bank Charges iv) Cheque/Cash Pickup Fee v) Over-limit Fee vi) Card Replacement Fee vii) Cheque Return Charges/Rejected Autopay Service Fee viii …
6. p66 `alfalah_2026h1:p66:t0:r0` — Digital Banking › 2. UnionPay Chip Card › viii) Arbitration Charges — 51 | note fees will be applicable on all branchless banking carded wallet products#1: US$ 500

AI: align `1` · changes `none`

your label:
- align: `1`
- changes: `none`

---

### alfalah_2025h2__2026h1 #22 · old row · p48
`alfalah_2025h2:p48:t0:r7`
> and Safe Deposit Lockers › 1.c) Breaking | c1: Actual cost of breaking plus Rs. 1,200/- per locker for all locker sizes.

candidates in the new version:
1. p51 `alfalah_2026h1:p51:t0:r3` — and Safe Deposit Lockers › ii) Medium | c1: *Rent Rs. 9,000/- per annum
2. p51 `alfalah_2026h1:p51:t0:r10` — and Safe Deposit Lockers › 2. Digital Locker | c1: Rental fee (to be received in advance or at commencement of the period for a year) Small Locker – Rent PKR 30,000/- per Annum Medium Locker - PKR 40,000 /- per Annum Large Locker - PKR 50,000/- per Annum Secur …
3. p51 `alfalah_2026h1:p51:t0:r8` — and Safe Deposit Lockers › 1.d) Late Fee (locker rental) | c1: Rs. 375/- per month or part there of for all locker sizes.
4. p69 `alfalah_2026h1:p69:t0:r14` — Digital Banking › v. Wallet to CNIC › M - Over Draft › N - Digital Locker | c2: Rental fee (to be received in advance or at commencement of the period for a year) Small Locker – Rent PKR 30,000/- per Annum Medium Locker - PKR 40,000 /- per Annum Large Locker - …
5. p51 `alfalah_2026h1:p51:t0:r7` — and Safe Deposit Lockers › 1.c) Breaking | c1: Actual cost of breaking plus Rs. 1,200/- per locker for all locker sizes.
6. p51 `alfalah_2026h1:p51:t0:r2` — and Safe Deposit Lockers › i) Small | c1: *Rent Rs. 7,000/- per annum

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### alfalah_2025h2__2026h1 #23 · old row · p17
`alfalah_2025h2:p17:t0:r23`
> Trade Services › B. Exports › 4.d) — Clean Document Charges | c3: Minimum Rs. 2,000/- Maximum 0.05% subject to ceiling of Rs. 4,000/- plus courier charges or as per arrangement approved by the Credit and Business authorities. | c5: 05

candidates in the new version:
1. p24 `alfalah_2026h1:p24:t0:r0` — Inland Letters of Credit › note | note: 3. Purchase of Bills/Cheques etc. 3.a) i) Documentary Bills other than 0.45% minimum Rs. 200/- plus markup 52330 those drawn against Letter of Credit from the date of purchase to the date of payment and courier charges.  …
2. p23 `alfalah_2026h1:p23:t0:r29` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.a) Documentary minimum Rs. 900/- or as | c1: Inland Export Collection : 0.40% of document value per arrangement approved by the Credit and Business authorities
3. p18 `alfalah_2026h1:p18:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
4. p23 `alfalah_2026h1:p23:t0:r8` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.a) Issuance — part thereof. | c1: Minimum Rs. 2,000/- or as per arrangement approved by the Credit and Business authorities.
5. p20 `alfalah_2026h1:p20:t0:r3` — Exports › 4.c) Discrepant Documents Charges | c1: Minimum Rs.2,500/- Maximum 0.1% subject to ceiling of Rs.6,000/- plus courier charges or as per arrangement approved by the Credit and Business authorities.
6. p20 `alfalah_2026h1:p20:t0:r0` — Exports › note | note: 1. Letter of Credit 1.a) i. Advising our customer Rs. 2,500/- (flat) 52316 ii. Advising other customer Rs. 3,500/- (flat) iii. Advising Inland Letter of Credit Rs. 2,000/- (flat) 1.b) Amendment Amendment Advising for customers 52316 Rs.  …

AI: align `u` · changes `` · right row not among candidates

your label:
- align: `b 6`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · Clean Document Charges sit inside the glued Exports note

---

### alfalah_2025h2__2026h1 #24 · old row · p60
`alfalah_2025h2:p60:t0:r7`
> Digital Banking › i) Card Issuance Fee | c1: PKR 1,500/-

candidates in the new version:
1. p41 `alfalah_2026h1:p41:t0:r5` — Consumer Banking › i) Basic Card Issuance/Annual Fee | c1: Rs. 3500/- per Classic / AKK Debit Card Per Year Rs. 5,000/- per Gold / AKF Debit Card Per Year Rs. 2,800/- per Unioun Pay Co-badged Classic Debit Card per Year Rs. 3,500/- per Unioun pay Co-badged Gol …
2. p10 `alfalah_2026h1:p10:t0:r10` — Digital Banking › 1. PayPak Chip Card i) Card Issuance Fee iii) Annual Fee v) Cash Withdrawal b) From 1-Link member bank ATM* vi) Balance Enquiry b) From 1-Link member bank ATM x) Receipt Printing Charges b) From 1-Link member bank ATM | c1: NIL NIL PKR 35/- P …
3. p62 `alfalah_2026h1:p62:t0:r14` — Digital Banking › i) Card Issuance Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
4. p62 `alfalah_2026h1:p62:t0:r3` — Digital Banking › i) Card Issuance Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
5. p59 `alfalah_2026h1:p59:t0:r4` — Miscellaneous Charges › 21. Asaan Digital Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: Rs. 22.5/- per leaf Classic Debit Card - PKR 3,500/- Gold Debit Card - PKR 5,000 …
6. p60 `alfalah_2026h1:p60:t0:r1` — Miscellaneous Charges › 23. Freelancer Digital Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: Rs. 22.5/- per leaf Classic Debit Card - PKR 3,500/- Gold Debit Card - PKR  …

AI: align `3?` · changes `none` · 3 and 4 identical

your label:
- align: `3?`
- changes: `none`

---

### alfalah_2025h2__2026h1 #25 · old row · p25
`alfalah_2025h2:p25:t0:r13`
> Advances/Finances › i) Processing Fee (Up-front with LAF) — New facility/enhancement/renewal with enhancement Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 4,000/- From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimum of PKR 6,500/- From Rs. 10M to Rs. 200M - Up to 0.2% or a minimum of PKR 10,000/- Or as per arrangement approved by the Bank's Competent Authority. | c3: 52023

candidates in the new version:
1. p19 `alfalah_2026h1:p19:t0:r1` — Imports › 6.a) New Facility/Enhancement | c1: New facility/enhancement/renewal with enhancement Up to Rs. 4.999M - Up to 0.2% or a minimu of PKR 4,700/- From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimum of PKR 6,500/- From Rs. 10M to Rs. 49.999M - Up to 0.2% …
2. p28 `alfalah_2026h1:p28:t0:r13` — Advances/Finances › i) Processing Fee (Up-front with LAF) — Renewals at existing/reduced level Up to Rs. 4.999M - PKR 4,000/- From Rs. 5M to Rs. 9.999M - PKR 6,500/- From Rs. 10M to Rs. 200M - PKR 10,000/- | c3: 52023
3. p29 `alfalah_2026h1:p29:t0:r21` — Advances/Finances › i) Processing Fee (Up-front with LAF) | c2: New facility/enhancement/renewal with enhancement Up to Rs. 4.999M - PKR 5500/- From Rs. 5M to Rs. 9.999M – PKR 11500/- From Rs. 10M to Rs. 15M - PKR 17000/ | c3: 52043
4. p30 `alfalah_2026h1:p30:t0:r0` — Advances/Finances › note | note: 8. Bank Alfalah Bill and Cash Processing Fee (Up-front with LAF) New facility/enhancement/renewal 55595 with enhancement Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 5,000 From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimu …
5. p22 `alfalah_2026h1:p22:t0:r0` — Exports › 5) New Facility/Enhancement | c1: New facility/enhancement/renewal with enhancement Upto Rs. 4.999M - Upto 0.2% or a minimum of PKR 4,700 From Rs. 5M to Rs. 9.999M - Upto 0.2% or a minimum of PKR 6,500 From Rs. 10M to Rs. 49.999M - Upto 0.2% or a min …
6. p28 `alfalah_2026h1:p28:t0:r12` — Advances/Finances › i) Processing Fee (Up-front with LAF) — New facility/enhancement/renewal with enhancement Up to Rs. 4.999M - PKR 4,000/- From Rs. 5M to Rs. 9.999M - PKR 6,500/- From Rs. 10M to Rs. 200M - PKR 10,000/- | c3: 52023

AI: align `6?` · changes `cell_edit V+C label` · 'up to 0.2% or minimum PKR 4,000' -> flat PKR 4,000; 'or as per arrangement' removed

your label:
- align: `6?`
- changes: `cell_edit V+C label`

---

### alfalah_2025h2__2026h1 #26 · old row · p31
`alfalah_2025h2:p31:t0:r6`
> Advances/Finances › E. Bank Alfalah Gold Loan › iv) Shroff/Goldsmith Evaluation charges | c1: At Actual

candidates in the new version:
1. p29 `alfalah_2026h1:p29:t0:r10` — Advances/Finances › Bank Alfalah Quick Finance | c0: 5.
2. p47 `alfalah_2026h1:p47:t0:r1` — Visa/MasterCard/AMEX Card › i) Processing Fee Processing Fee (local salaried) Processing Fee (self-employed/businessperson) Processing Fee (expatriate customer) Processing Fee (Bank Alfalah Green Energy / Home Solar Financing) For All Customers and Amounts Low …
3. p30 `alfalah_2026h1:p30:t0:r9` — Advances/Finances › 9- Comprehensive Insurance Charges | c1: At actual
4. p30 `alfalah_2026h1:p30:t0:r6` — Advances/Finances › 6- Legal Documentation Charges | c1: At actual
5. p29 `alfalah_2026h1:p29:t0:r0` — Advances/Finances › Bank Alfalah Milkiat Finance | c0: 4.
6. p29 `alfalah_2026h1:p29:t0:r20` — Advances/Finances › Bank Alfalah Merchant Line | c0: 7.

AI: align `u` · changes `` · right row not among candidates

your label:
- align: `r`
- changes: `row_remove A`
- source: ai-best-guess (was unsure; not checked against the PDF) · no Gold Loan / Shroff row anywhere in the new extraction

---

### alfalah_2025h2__2026h1 #27 · old row · p64
`alfalah_2025h2:p64:x0:r21`
> K - Digital Channels/Alternative Delivery Channels › 0 - 1,000 | charge: Rs. 39.66 Rs. 20/-

candidates in the new version:
1. p67 `alfalah_2026h1:p67:t0:r12` — Digital Banking › 10. Alfa Cash Withdrawal (via IB, Alfa, ATM and CDM) 0 - 1,000 1,001 - 2,500 2,501 - 4,000 4,001 - 6,000 6,001 - 8,000 8,001 - 10,000 10,001 - 13,000 13,001 - 15,000 15,001 - 20,000 20,001 - 25,000 25,001 - 30,000 30,001 - 40,000 40,001 - 50, …
2. p29 `alfalah_2026h1:p29:t0:r17` — Advances/Finances › ii) Renewal/Enhancement Charges | c2: Rs. 1,000/- | c3: 52041
3. p41 `alfalah_2026h1:p41:t0:r21` — Consumer Banking › A. Visa/MasterCard/AMEX Card › 5. Debit Card › iii) Basic Card Replacement Fee: › Roshan Digital Account vi) Debit Card Delivery Fee on Roshan Digital Account | c1: At Actual (Capped at Rs.5,000/-)
4. p74 `alfalah_2026h1:p74:t0:r24` — Roshan Digital Account › Bill Payment | c2: 0 - 1,000 1,001 - 2,500 2,501 - 4,000 4,001 - 6,000 6,001 - 8,000 8,001 - 10,000 10,001 - 13,000 13,001-15,000 15,001 - 20,000 20,001 - 25,000 25,001 - 30,000 30,001 - 40,000 40,001 - 50,000 | c3: Rs. 39.66 Rs. 80.17 …
5. p74 `alfalah_2026h1:p74:t0:r11` — Roshan Digital Account › Cheque Book Delivery Fee (Only Cheque Book Delivery) | c0: 9 | c2: As per actual (Capped at PKR5,000/-) | c3: As per actual (Capped at PKR5,000/-)
6. p53 `alfalah_2026h1:p53:t0:r1` — D. Miscellaneous Charges › Rs. 500/- | c1: Rs. 340/- per certificate

AI: align `u` · changes ``

your label:
- align: `b 1`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · same 0 - 1,000 slab, Rs. 39.66

---

### alfalah_2025h2__2026h1 #28 · old row · p64
`alfalah_2025h2:p64:x0:r15`
> K - Digital Channels/Alternative Delivery Channels › 7. Transfer from Mobile Acount to BAFL Mobile › Account and any other Bank Alfalah Account | charge: Free 55520

candidates in the new version:
1. p75 `alfalah_2026h1:p75:t0:r5` — Roshan Digital Account › Alfa | c0: 29. | c2: Free | c3: Free
2. p67 `alfalah_2026h1:p67:t0:r9` — Digital Banking › 7. Transfer from Mobile Acount to BAFL Mobile Account and any other Bank Alfalah Account. | c1: Free
3. p14 `alfalah_2026h1:p14:t0:r4` — Roshan Digital Account › Inward Remittance Bank does not charge for inward (from abroad) Remittance maintaining account with us. Correspondent bank charges range in between $30 /- to $50/- depending upon the slabs i.e <$5000/- and >$5000/- Cash Withdrawal thro …
4. p74 `alfalah_2026h1:p74:t0:r13` — Roshan Digital Account › Inward Remittance (from abroad) | c0: 11 | c2: Bank does not charge for inward Remittance maintaining account with us. Correspondent bank charges range in between $30 /- to $50/- depending upon the slabs i.e <$5000/- and >$5000/- | c3: …
5. p14 `alfalah_2026h1:p14:t0:r11` — Roshan Digital Account › Wire Transfer Free, However, correspondent bank charges range from $30/- to $50/- depending upon the slabs i.e.< $5,000/- and > $5,000/- | c0: 32. | c2: BAFL does not charge for incoming remittance maintaining account with us.Correspon …
6. p74 `alfalah_2026h1:p74:t0:r16` — Roshan Digital Account › Inter Bank Fund Transfer (local) | c0: 13 | c2: Free | c3: Free

AI: align `2` · changes `none`

your label:
- align: `2`
- changes: `none`

---

### alfalah_2025h2__2026h1 #29 · old row · p17
`alfalah_2025h2:p17:t0:r5`
> Trade Services › B. Exports › 1.d) — Transfer of Export Letter of Credit | c3: Rs.1,500/-

candidates in the new version:
1. p17 `alfalah_2026h1:p17:t0:r8` — Imports › 1.l) Transfer of EiF / FI | c1: Rs. 600/- per transfer
2. p24 `alfalah_2026h1:p24:t0:r0` — Inland Letters of Credit › note | note: 3. Purchase of Bills/Cheques etc. 3.a) i) Documentary Bills other than 0.45% minimum Rs. 200/- plus markup 52330 those drawn against Letter of Credit from the date of purchase to the date of payment and courier charges.  …
3. p21 `alfalah_2026h1:p21:t0:r10` — Exports › 4.o) Export Proceed Transfer | c1: 0.1% or Rs. 1,350/-, whichever is lower
4. p18 `alfalah_2026h1:p18:t0:r3.1` — Imports › 5.c) SWIFT Messages ii) Brief Text of Letters of Credit | c1: Rs. 600/-
5. p18 `alfalah_2026h1:p18:t0:r3.0` — Imports › 5.c) SWIFT Messages i) Full Text of Letters of Credit | c1: Rs. 1,500/-
6. p20 `alfalah_2026h1:p20:t0:r0` — Exports › note | note: 1. Letter of Credit 1.a) i. Advising our customer Rs. 2,500/- (flat) 52316 ii. Advising other customer Rs. 3,500/- (flat) iii. Advising Inland Letter of Credit Rs. 2,000/- (flat) 1.b) Amendment Amendment Advising for customers 52316 Rs.  …

AI: align `u` · changes `` · right row not among candidates

your label:
- align: `b 6`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · Transfer of Export LC Rs. 1,500 sits inside the glued Exports note

---

### alfalah_2025h2__2026h1 #30 · old row · p61
`alfalah_2025h2:p61:t0:r16`
> Digital Banking › ix) Online Collection of Govt Taxes PKR 0 - 50,000* | c1: NIL

candidates in the new version:
1. p60 `alfalah_2026h1:p60:t0:r0` — Miscellaneous Charges › 22. Asaan Digital Remittance Account Applicable for existing customers only. New Customer On-Boarding has been discontinued. Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions  …
2. p43 `alfalah_2026h1:p43:t0:r0` — Visa/MasterCard/AMEX Card › xviii) Balance Enquiry: a) From Bank Alfalah's ATM without receipt b) From Non Bank Alfalah ATM without receipt c) From International ATMs (Visa member banks) d) Paper Receipt Printing Fee xix) Foreign Transactions xx) Arbitration C …
3. p59 `alfalah_2026h1:p59:t0:r4` — Miscellaneous Charges › 21. Asaan Digital Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: Rs. 22.5/- per leaf Classic Debit Card - PKR 3,500/- Gold Debit Card - PKR 5,000 …
4. p65 `alfalah_2026h1:p65:t0:r11` — Digital Banking › 2. UnionPay Chip Card › xi) Online Collection of Govt Taxes PKR 0 - 50,000** | note fees will be applicable on all branchless banking carded wallet products#1: NIL
5. p64 `alfalah_2026h1:p64:t0:r16` — Digital Banking › 2. UnionPay Chip Card › ix) Online Collection of Govt Taxes PKR 0 - 50,000* | note fees will be applicable on all branchless banking carded wallet products#1: NIL
6. p66 `alfalah_2026h1:p66:t0:r2` — Digital Banking › x) Online Collection of Govt Taxes PKR 0 - 50,000** | note fees will be applicable on all branchless banking carded wallet products#1: NIL

AI: align `5` · changes `none`

your label:
- align: `5`
- changes: `none`

---

### alfalah_2025h2__2026h1 #31 · old row · p61
`alfalah_2025h2:p61:t0:r8`
> Digital Banking › i) Card Issuance Fee | c1: NIL

candidates in the new version:
1. p10 `alfalah_2026h1:p10:t0:r12` — Digital Banking › i) Card Issuance Fee iii) Annual Fee | c1: NIL NIL
2. p10 `alfalah_2026h1:p10:t0:r10` — Digital Banking › 1. PayPak Chip Card i) Card Issuance Fee iii) Annual Fee v) Cash Withdrawal b) From 1-Link member bank ATM* vi) Balance Enquiry b) From 1-Link member bank ATM x) Receipt Printing Charges b) From 1-Link member bank ATM | c1: NIL NIL PKR 35/- P …
3. p64 `alfalah_2026h1:p64:t0:r8` — Digital Banking › i) Card Issuance Fee | note fees will be applicable on all branchless banking carded wallet products#1: NIL
4. p63 `alfalah_2026h1:p63:t0:r18` — Digital Banking › i) Card Issuance Fee | note fees will be applicable on all branchless banking carded wallet products#1: NIL
5. p63 `alfalah_2026h1:p63:t0:r7` — Digital Banking › i) Card Issuance Fee | note fees will be applicable on all branchless banking carded wallet products#1: NIL
6. p41 `alfalah_2026h1:p41:t0:r5` — Consumer Banking › i) Basic Card Issuance/Annual Fee | c1: Rs. 3500/- per Classic / AKK Debit Card Per Year Rs. 5,000/- per Gold / AKF Debit Card Per Year Rs. 2,800/- per Unioun Pay Co-badged Classic Debit Card per Year Rs. 3,500/- per Unioun pay Co-badged Gol …

AI: align `3?` · changes `none` · 3/4/5 identical; page offset +3

your label:
- align: `3?`
- changes: `none`

---

### alfalah_2025h2__2026h1 #32 · old row · p46
`alfalah_2025h2:p46:t0:r7`
> General Banking › 1.e) — Issuance of Duplicate FDD | c2: USD 12 or equivalent PKR plus actual SWIFT charges. | c3: 52103 Swift Charges: 55510

candidates in the new version:
1. p56 `alfalah_2026h1:p56:t0:r6` — Miscellaneous Charges › 12.c) i) Standing Instructions | c1: Rs. 250/- per transcation for PKR Accounts USD 2 or equivalent per transcation for FCY Accounts
2. p40 `alfalah_2026h1:p40:t0:r29` — Consumer Banking › x) Cheque Book Issuance Charges | c1: Rs. 300/-
3. p68 `alfalah_2026h1:p68:t0:r7` — Digital Banking › 24.Statement of account via Alfa on request (including duplicate) | c1: PKR 35/- per statement (inclusive of FED) or equivalent FCY
4. p53 `alfalah_2026h1:p53:t0:r0` — D. Miscellaneous Charges › note | note: 2. Statements/Advices 2.a) Statement of Account on request Rs. 35/- per statement 55532 (including duplicate) (inclusive of FED/Sales Tax) Statement of Account for closed Rs. 10/- per page with a maximum 55532 accounts a …
5. p49 `alfalah_2026h1:p49:t0:r4` — and Cheque Purchase › 1.e) Issuance of Duplicate FDD Cancellation of FDD/FTT/FMT Stop Payment of FDD | c1: USD 12 or equivalent PKR plus actual SWIFT charges. USD 7 or equivalent PKR plus actual SWIFT charges. Foreign bank charges may also apply (as per actual …
6. p44 `alfalah_2026h1:p44:t0:r1` — Visa/MasterCard/AMEX Card › i) Processing Fee + Tax / Duties ii) Late Payment Fee iii) Early Settlement Penalty iv) Balloon/Partial Payments v) Cheque Return Charges vi) Pay Order Reissuance vii) Enhancement Fee + Tax / Duties viii) Litigation Charges ix) Cheq …

AI: align `5` · changes `row_merge N` · new row merges three items; duplicate FDD merged with cancellation / stop payment rows; USD 12 unchanged

your label:
- align: `5`
- changes: `row_merge N`

---

### alfalah_2025h2__2026h1 #33 · old row · p16
`alfalah_2025h2:p16:t0:r3`
> Imports › 6.c) EOL/OTT | c1: Up to Rs. 19.999M - Up to 0.2% or a minimum of PKR 4,700/- From Rs. 20M to Rs. 49.999M - Up to 0.2% or minimum of PKR 7,500/- Above Rs. 50M - Up to 0.2% or a minimum of PKR 10,000/- Or as per arrangement approved by the Bank’s Competent Authority.

candidates in the new version:
1. p19 `alfalah_2026h1:p19:t0:r2` — Imports › 6.b) Renewal | c1: Renewal at existing/reduced level Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 4,700/- From Rs. 5M to Rs. 9.999M - Up to 0.2% or minimum of PKR 6,500/- From Rs. 10M to Rs. 49.999M - Up to 0.2% or a minimum of PKR 11,500/- From …
2. p22 `alfalah_2026h1:p22:t0:r1` — Exports › 5.a) Renewal | c1: Renewal at existing/reduced level Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 4,700 From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimum of PKR 6,500 From Rs. 10M to Rs. 49.999M - Up to 0.2% or a minimum of PKR 11,500 From Rs. …
3. p19 `alfalah_2026h1:p19:t0:r1` — Imports › 6.a) New Facility/Enhancement | c1: New facility/enhancement/renewal with enhancement Up to Rs. 4.999M - Up to 0.2% or a minimu of PKR 4,700/- From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimum of PKR 6,500/- From Rs. 10M to Rs. 49.999M - Up to 0.2% …
4. p19 `alfalah_2026h1:p19:t0:r3` — Imports › 6.c) EOL/OTT | c1: Up to Rs. 19.999M - Up to 0.2% or a minimum of PKR 4,700/- From Rs. 20M to Rs. 49.999M - Up to 0.2% or minimum of PKR 7,500/- Above Rs. 50M - Up to 0.2% or a minimum of PKR 10,000/- Or as per arrangement approved by the Bank’s Comp …
5. p22 `alfalah_2026h1:p22:t0:r0` — Exports › 5) New Facility/Enhancement | c1: New facility/enhancement/renewal with enhancement Upto Rs. 4.999M - Upto 0.2% or a minimum of PKR 4,700 From Rs. 5M to Rs. 9.999M - Upto 0.2% or a minimum of PKR 6,500 From Rs. 10M to Rs. 49.999M - Upto 0.2% or a min …
6. p22 `alfalah_2026h1:p22:t0:r2` — Exports › 5.b) EOL/OTT | c1: Up to Rs. 19.999M - Up to 0.2% or a minimum of PKR 4,700 From Rs. 20M to Rs. 49.999M - Up to 0.2% or a minimum of PKR 7,500 Above Rs. 50M - Up to 0.2% or a minimum of PKR 10,000 Or as per arrangement approved by the Bank's Competen …

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### alfalah_2025h2__2026h1 #34 · old row · p31
`alfalah_2025h2:p31:t0:r4`
> Advances/Finances › E. Bank Alfalah Gold Loan › ii) Late Payment Charges | c1: For Bullet (STF) & EMI (Term Loans): 0.1% per day of the overdue installment amount For RF Limit: Rs. 200/- per day after 15 days of becoming due

candidates in the new version:
1. p29 `alfalah_2026h1:p29:t0:r20` — Advances/Finances › Bank Alfalah Merchant Line | c0: 7.
2. p30 `alfalah_2026h1:p30:t0:r2` — Advances/Finances › 2- Late Payment Charges | c1: 0.1% per day of the overdue Instalment.
3. p29 `alfalah_2026h1:p29:t0:r10` — Advances/Finances › Bank Alfalah Quick Finance | c0: 5.
4. p29 `alfalah_2026h1:p29:t0:r13` — Advances/Finances › iii) Late Payment Charges | c2: Rs. 200/- per day after 15 days of becoming due. | c3: 55568
5. p29 `alfalah_2026h1:p29:t0:r25` — Advances/Finances › iv) Late Payment Charges | c2: Rs. 200/- per day after 5 days of becoming due.
6. p29 `alfalah_2026h1:p29:t0:r0` — Advances/Finances › Bank Alfalah Milkiat Finance | c0: 4.

AI: align `u` · changes ``

your label:
- align: `4`
- changes: `cell_edit C c1`
- source: ai-best-guess (was unsure; not checked against the PDF) · nearest late-payment row (Rs 200 per day after 15 days); bullet/EMI clause gone

---

### alfalah_2025h2__2026h1 #35 · new row · p65
`alfalah_2026h1:p65:t0:r16`
> Digital Banking › 2. UnionPay Chip Card › ii) Card Replacement Fee* | note fees will be applicable on all branchless banking carded wallet products#1: Up to Rs. 500/-

candidates in the old version:
1. p59 `alfalah_2025h2:p59:t0:r3` — Digital Banking › i) Card Issuance Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
2. p59 `alfalah_2025h2:p59:t0:r15` — Digital Banking › 2. UnionPay Chip Card › ii) Card Replacement Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
3. p60 `alfalah_2025h2:p60:t0:r19` — Digital Banking › 2. UnionPay Chip Card › ii) Card Replacement Fee* | c1: PKR 1,500/-
4. p59 `alfalah_2025h2:p59:t0:r4` — Digital Banking › 1. PayPak Chip Card › ii) Card Replacement Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
5. p59 `alfalah_2025h2:p59:t0:r14` — Digital Banking › i) Card Issuance Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
6. p59 `alfalah_2025h2:p59:t0:r16` — Digital Banking › 2. UnionPay Chip Card › iii) Annual Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-

AI: align `u` · changes ``

your label:
- align: `2`
- changes: `cell_edit V`
- source: ai-best-guess (was unsure; not checked against the PDF) · UnionPay card replacement PKR 1,500 -> up to Rs. 500

---

### alfalah_2025h2__2026h1 #36 · new row · p68
`alfalah_2026h1:p68:t0:r5.1`
> Digital Banking › 22.Alfa Pro b) Monthly Subscription | c1: PKR 500/- + FED per month

candidates in the old version:
1. p66 `alfalah_2025h2:p66:t0:r14` — Digital Banking › R - Personal Financial Management (Financial Analytics) › Personal Financial Management Monthly subscription Charges | c1: PKR 100/= Per month + FED
2. p57 `alfalah_2025h2:p57:t0:r0` — D. Miscellaneous Charges › 22. Asaan Digital Remittance Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: First cheque book of 25 leaves free, subsqeuent cheque books to be …
3. p60 `alfalah_2025h2:p60:t0:r18` — Digital Banking › i) Card Issuance Fee | c1: PKR 1,500/-
4. p60 `alfalah_2025h2:p60:t0:r7` — Digital Banking › i) Card Issuance Fee | c1: PKR 1,500/-
5. p9 `alfalah_2025h2:p9:t0:r4` — Summary of Revision in Charges Effective › 2. Pay via other Bank Debit and Credit Card 3. SMS Pull Banking Service* (a) Account Based Subscribers (b) Credit Card Based Subscribers 4. Branch Banking SMS Alert Fee* (with multilingual feature) 8. International Ac …
6. p57 `alfalah_2025h2:p57:t0:r1` — D. Miscellaneous Charges › 23. Freelancer Digital Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: Rs. 22.5/- per leaf Classic Debit Card - PKR 3,200/- Gold Debit Card - P …

AI: align `a?` · changes `row_add A` · Alfa Pro monthly subscription

your label:
- align: `a?`
- changes: `row_add A`

---

### alfalah_2025h2__2026h1 #37 · new row · p70
`alfalah_2026h1:p70:t0:r1`
> Digital Banking › P - Earned Wage Financing › Processing Charges | c1: 3% of the Loan Amount or PKR 300, whichever is higher

candidates in the old version:
1. p66 `alfalah_2025h2:p66:t0:r1` — Digital Banking › M - Over Draft › Processing Charges | c1: Free of Cost
2. p34 `alfalah_2025h2:p34:t0:r7` — Consumer Banking › A. Visa/MasterCard/AMEX Card › Processing Charges | c1: amount whichever is higher
3. p66 `alfalah_2025h2:p66:t0:r10` — Digital Banking › P - Earned Wage Financing › Processing Charges | c1: 3% of the Loan Amount or PKR 300, whichever is higher
4. p61 `alfalah_2025h2:p61:t0:r19` — Digital Banking › xii) Proof of Life Charges | c1: NIL
5. p63 `alfalah_2025h2:p63:t0:r14` — Digital Banking › i) Processing Charges | c1: Up to Rs. 2000/-
6. p63 `alfalah_2025h2:p63:t0:r18` — Digital Banking › i) Processing Charges | c1: NIL

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### alfalah_2025h2__2026h1 #38 · new row · p66
`alfalah_2026h1:p66:t0:r22`
> Digital Banking › i) Mark up Rate | note fees will be applicable on all branchless banking carded wallet products#1: NIL

candidates in the old version:
1. p59 `alfalah_2025h2:p59:t0:r3` — Digital Banking › i) Card Issuance Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
2. p59 `alfalah_2025h2:p59:t0:r14` — Digital Banking › i) Card Issuance Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
3. p59 `alfalah_2025h2:p59:t0:r7` — Digital Banking › v) Cash Withdrawal a) From Bank Alfalah's ATM b) From 1-Link member bank ATM* v i) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: NI …
4. p59 `alfalah_2025h2:p59:t0:r9` — Digital Banking › 1. PayPak Chip Card › vii) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly li …
5. p59 `alfalah_2025h2:p59:t0:r18` — Digital Banking › v) Cash Withdrawal a) From Bank Alfalah's ATM b) From 1-Link member bank ATM* c) From CUP member bank International ATM d) From CUP member bank International POS | note fees will be applicable on all branchless banking carded wallet products# …
6. p63 `alfalah_2025h2:p63:t0:r22` — Digital Banking › i) Mark up Rate | c1: NIL

AI: align `6` · changes `none`

your label:
- align: `6`
- changes: `none`

---

### alfalah_2025h2__2026h1 #39 · new row · p68
`alfalah_2026h1:p68:t0:r5.0`
> Digital Banking › 22.Alfa Pro a) Annual Subscription | c1: PKR 5,000/- + FED per annum upto

candidates in the old version:
1. p57 `alfalah_2025h2:p57:t0:r1` — D. Miscellaneous Charges › 23. Freelancer Digital Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: Rs. 22.5/- per leaf Classic Debit Card - PKR 3,200/- Gold Debit Card - P …
2. p57 `alfalah_2025h2:p57:t0:r0` — D. Miscellaneous Charges › 22. Asaan Digital Remittance Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: First cheque book of 25 leaves free, subsqeuent cheque books to be …
3. p64 `alfalah_2025h2:p64:x0:r37` — K - Digital Channels/Alternative Delivery Channels › 10. Alfa Cash Withdrawal Received via Partner Received via Bank Alfalah › (via IB, Alfa, ATM and CDM) (+FED) (+FED) › Annual Subscription: Up to for Annual Subscription | charge: PKR 2500+ FED
4. p60 `alfalah_2025h2:p60:t0:r20` — Digital Banking › 2. UnionPay Chip Card › iii) Annual Fee | c1: PKR 1,500/-
5. p66 `alfalah_2025h2:p66:t0:r5` — Digital Banking › M - Over Draft › N - Digital Locker | c1: Rental fee (to be received in advance or at commencement of the period for a year) Small Locker – Rent PKR 50,000/- per Annum Medium Locker - PKR 75,000 /- per Annum Large Locker - PKR 100,000/- per A …
6. p66 `alfalah_2025h2:p66:t0:r14` — Digital Banking › R - Personal Financial Management (Financial Analytics) › Personal Financial Management Monthly subscription Charges | c1: PKR 100/= Per month + FED

AI: align `a?` · changes `row_add A` · Alfa Pro annual subscription

your label:
- align: `a?`
- changes: `row_add A`

---

### alfalah_2025h2__2026h1 #40 · new row · p40
`alfalah_2026h1:p40:t0:r26`
> Consumer Banking › A. Visa/MasterCard/AMEX Card › 4b. Payroll › viii) Acquiring Bank Charges | c1: 1% of cash advance amount

candidates in the old version:
1. p34 `alfalah_2025h2:p34:t0:r20` — Consumer Banking › A. Visa/MasterCard/AMEX Card › xxxi)Arbitration Charges | c1: US$ 500
2. p44 `alfalah_2025h2:p44:t0:r1` — Visa/MasterCard/AMEX Card › i) Processing Fee Processing Fee (local salaried) Processing Fee (self-employed/businessperson) Processing Fee (expatriate customer) Processing Fee (Bank Alfalah Green Energy / Home Solar Financing) For All Customers and Amounts Ban …
3. p37 `alfalah_2025h2:p37:t0:r8` — Consumer Banking › A. Visa/MasterCard/AMEX Card › 4b. Payroll › ii) Card Replacement Fee | c1: Rs. 200/-
4. p33 `alfalah_2025h2:p33:t0:r21` — Visa/MasterCard/AMEX Card › c) Acquiring Bank Charges d) Counter Fee of other cards | c2: 1% of cash advance amount 1% of cash advance amount or
5. p36 `alfalah_2025h2:p36:t0:r4` — Visa/MasterCard/AMEX Card › 2. Corporate/SME Credit Card › iii) — (b) Acquiring Bank Charges | c2: 1% of cash advance amount
6. p37 `alfalah_2025h2:p37:t0:r26` — Consumer Banking › A. Visa/MasterCard/AMEX Card › 4b. Payroll › viii) Acquiring Bank Charges | c1: 1% of cash advance amount

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### alfalah_2025h2__2026h1 #41 · new row · p69
`alfalah_2026h1:p69:t0:r12`
> Digital Banking › v. Wallet to CNIC › M - Over Draft › Verification Charges | c2: Free of Cost

candidates in the old version:
1. p61 `alfalah_2025h2:p61:t0:r19` — Digital Banking › xii) Proof of Life Charges | c1: NIL
2. p63 `alfalah_2025h2:p63:t0:r20` — Digital Banking › iii) Verification Charges | c1: PKR 1,000/-, if required
3. p66 `alfalah_2025h2:p66:t0:r4` — Digital Banking › M - Over Draft › Late Payment Fees | c1: Free of Cost
4. p66 `alfalah_2025h2:p66:t0:r1` — Digital Banking › M - Over Draft › Processing Charges | c1: Free of Cost
5. p66 `alfalah_2025h2:p66:t0:r3` — Digital Banking › M - Over Draft › Verification Charges | c1: Free of Cost
6. p66 `alfalah_2025h2:p66:t0:r2` — Digital Banking › M - Over Draft › Stamp Duty & Legal Charges | c1: Free of Cost

AI: align `5` · changes `none`

your label:
- align: `5`
- changes: `none`

---

### alfalah_2025h2__2026h1 #42 · new row · p41
`alfalah_2026h1:p41:t0:r11.0`
> Consumer Banking › a) Classic, PayPak, Replacement Fee | c1: Rs. 1,800/-

candidates in the old version:
1. p34 `alfalah_2025h2:p34:t0:r2` — Consumer Banking › A. Visa/MasterCard/AMEX Card › xix) Card Replacement Fee - Platinum, and Optimus Master Card - Basic | c1: Rs. 2,000/-
2. p39 `alfalah_2025h2:p39:t0:r1` — Consumer Banking › viii) Bank Alfalah Kamyab Karobar ix) Bank Alfalah Asaan Remittance Account x) Asaan Digital Account xi) Asaan Digital Remittance Account xii) Freelance Digital Account xiii) Bank Alfalah Kashtkaar Current Account xiii) Bank Alfalah Premier  …
3. p38 `alfalah_2025h2:p38:t0:r3` — Consumer Banking › i) Basic Card Issuance/Annual Fee ii) FCY Debit Card Issuance/Annual Fee a) Foreign Currency Account Debit Card - USD (FCY ATM) Issuance/Annual Fee b) Foreign Currency Account Debit Card - GBP (FCY ATM) Issuance/Annual Fee iii) Basic Card Re …
4. p37 `alfalah_2025h2:p37:t0:r8` — Consumer Banking › A. Visa/MasterCard/AMEX Card › 4b. Payroll › ii) Card Replacement Fee | c1: Rs. 200/-
5. p34 `alfalah_2025h2:p34:t0:r1` — Consumer Banking › A. Visa/MasterCard/AMEX Card › xviii) Card Replacement Fee (Except Platinum, and Optimus MasterCard) | c1: Rs. 1,000/-
6. p34 `alfalah_2025h2:p34:t0:r4` — Consumer Banking › A. Visa/MasterCard/AMEX Card › xx) Card Replacement Fee - Platinum, and Optimus MasterCard Supplementary Card Upgradation Fee | c1: Rs. 1,000/-

AI: align `u` · changes ``

your label:
- align: `b 3`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · old glued debit-card block contains 'Classic, PayPak, Replacement'

---

### alfalah_2025h2__2026h1 #43 · new row · p71
`alfalah_2026h1:p71:t0:r3`
> To qualify as a Premier customer you must maintain quarterly average balance as per the below mentioned grid: › Combination 2: Assets Under Management (AUM) | minimum threshold: PKR 1 Million Bancassurance, or PKR 10 Million AUM* including at least

candidates in the old version:
1. p62 `alfalah_2025h2:p62:t0:r20` — Digital Banking › vi) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM c) From CUP member bank International ATM** | d branchless banking corporate card#1: NIL PKR 6.26/- per enquiry (including receipt charges) Rs. 100/- per enquiry
2. p62 `alfalah_2025h2:p62:t0:r6` — Digital Banking › vi) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM c) From CUP member bank International ATM** | d branchless banking corporate card#1: NIL PKR 6.26/- per enquiry (including receipt charges) Rs. 100/- per enquiry
3. p69 `alfalah_2025h2:p69:t0:r1` — To qualify as a Premier customer you must maintain quarterly average balance as per the below mentioned grid: › Assets Under Management (AUM)* | minimum threshold: 150 Million AUM
4. p68 `alfalah_2025h2:p68:t0:r1` — To qualify as a Premier customer you must maintain quarterly average balance as per the below mentioned grid: › Current Account Savings Account Combination 1: Current Account & Bancassurance Combination 2: Assets Under Management (AUM) | minimum threshold: PKR …
5. p69 `alfalah_2025h2:p69:t0:r0` — To qualify as a Premier customer you must maintain quarterly average balance as per the below mentioned grid: › Type | minimum threshold: Minimum Threshold
6. p65 `alfalah_2025h2:p65:x0:r6` — L - Branchless Banking - Agent Network › 16. CDM Digital Cash Management All charges for CDM Digital Cash › between the customer and the Bank. › receipt is printed (Off-Us ATMs) | charge: PKR 3.13/- Per transaction when

AI: align `4` · changes `row_split N` · new row split from a merged old row; premier combinations split into own rows

your label:
- align: `4`
- changes: `row_split N`

---

### alfalah_2025h2__2026h1 #44 · new row · p33
`alfalah_2026h1:p33:t0:r6`
> Advances/Finances › ii) Other Charges Late payment charges | c1: STF/Medium/Long Term Finance: Penal markup @ Rs. 0.82/- per 1,000/- daily products on the overdue principal amount shall be charged

candidates in the old version:
1. p3 `alfalah_2025h2:p3:t0:r5` — Summary of Revision in Charges Effective › ii) Other Charges Late payment charges | mera kaam meri pehchaan#2: STF/Medium/Long Term Finance: Penal markup @ Rs. 0.82/- per 1,000/- daily products on the bill amount shall be charged as per the arrangement approve …
2. p2 `alfalah_2025h2:p2:t0:r14` — Summary of Revision in Charges Effective › note | note: Page 12 A. Advances GL Account 2.h) Temporary LCY Financing due to Markup@Rs. 0.82/- per 1,000/- daily Relevant non-payment on maturity date of products on the bill/Principal overdue markup acceptance lia …
3. p30 `alfalah_2025h2:p30:t0:r6` — Advances/Finances › ii) Other Charges Late payment charges | c1: STF/Medium/Long Term Finance: Penal markup @ Rs. 0.82/- per 1,000/- daily products on the bill amount shall be charged as per the arrangement approved by the Credit & Business authorities excludi …
4. p30 `alfalah_2025h2:p30:t0:r10` — Advances/Finances › D. Other Advances › iii) SBP Refinance Schemes a) Processing Fee (Up-front with LAF) a) Late Payment Charges | c2: a) New facility/Enhancement/Renewal with Enhancement 0.2% of loan amount or Rs. 5,000/-, whichever is higher b) Markup@Rs. 0. …
5. p30 `alfalah_2025h2:p30:t0:r9` — Advances/Finances › D. Other Advances › ii) Bank Alfalah Green Energy a) Processing Fee (Up-front with LAF) b) Late Payment Charges | c2: a) New facility/Enhancement/Renewal with Enhancement 0.2% of loan amount or Rs. 5,000/-, whichever is higher b) Markup@Rs. …
6. p31 `alfalah_2025h2:p31:t0:r0.1` — Advances/Finances › v) PM Youth Business & Agriculture Loan Scheme (PMYB&ALS) b) Late Payment Charges | c1: Rs. 0.82/- per 1,000/- daily products on the overdue principal amount shall be charged.

AI: align `3` · changes `cell_edit S+C c1` · 'bill amount' -> 'overdue principal amount'; base 'bill amount' -> 'overdue principal amount'; arrangement / NPL clause removed

your label:
- align: `3`
- changes: `cell_edit S+C c1`

---

### alfalah_2025h2__2026h1 #45 · new row · p65
`alfalah_2026h1:p65:t0:r10`
> Digital Banking › x) Raast | note fees will be applicable on all branchless banking carded wallet products#1: Instant Fund Transfers to any bank

candidates in the old version:
1. p62 `alfalah_2025h2:p62:t0:r10` — Digital Banking › x) Raast | d branchless banking corporate card#1: Instant Fund Transfers to any bank
2. p59 `alfalah_2025h2:p59:t0:r14` — Digital Banking › i) Card Issuance Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
3. p59 `alfalah_2025h2:p59:t0:r12.0` — Digital Banking › x) Receipt Printing Charges a) From Bank Alfalah's ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 5/- Per transaction when receipt is printed
4. p59 `alfalah_2025h2:p59:t0:r3` — Digital Banking › i) Card Issuance Fee* | note fees will be applicable on all branchless banking carded wallet products#1: PKR 1,500/-
5. p59 `alfalah_2025h2:p59:t0:r12.1` — Digital Banking › x) Receipt Printing Charges b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 3.13/- Per transaction when receipt is printed
6. p61 `alfalah_2025h2:p61:t0:r15` — Digital Banking › viii) Raast | c1: Instant Fund Transfers to any bank

AI: align `1` · changes `none`

your label:
- align: `1`
- changes: `none`

---

### alfalah_2025h2__2026h1 #46 · new row · p28
`alfalah_2026h1:p28:t0:r14`
> Advances/Finances › 3. Bank Alfalah Karobar Finance › ii) Documentation Charges — Actual cost of revenue and special adhesive stamps. | c3: Relevant Expense Code

candidates in the old version:
1. p28 `alfalah_2025h2:p28:t0:r26` — Advances/Finances › i) Processing Fee › vi) Documentation Charges | c3: Actual cost of revenue and special adhesive stamps.
2. p27 `alfalah_2025h2:p27:t0:r1` — Advances/Finances › ii) Documents Charges | c1: Actual cost of revenue and special adhesive stamps.
3. p26 `alfalah_2025h2:p26:t0:r4` — Advances/Finances › iii) Documentation Charges — Relevant | c2: Actual cost of revenue and special
4. p26 `alfalah_2025h2:p26:t0:r11` — Advances/Finances › Bank Alfalah Quick Finance | c0: 5.
5. p26 `alfalah_2025h2:p26:t0:r5` — Advances/Finances › iii) Documentation Charges — Expense Code | c2: adhesive stamps.
6. p25 `alfalah_2025h2:p25:t0:r14` — Advances/Finances › 3. Bank Alfalah Karobar Finance › ii) Documentation Charges — Actual cost of revenue and special adhesive stamps. | c3: Relevant Expense Code

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### alfalah_2025h2__2026h1 #47 · new row · p63
`alfalah_2026h1:p63:t0:r15`
> Digital Banking › 1. PayPak Chip Card › ix) 1-Link Dispute Charges | note fees will be applicable on all branchless banking carded wallet products#1: Rs. 25/-

candidates in the old version:
1. p59 `alfalah_2025h2:p59:t0:r10` — Digital Banking › 1. PayPak Chip Card › viii) Arbitration Charges | note fees will be applicable on all branchless banking carded wallet products#1: PKR 10,000/-
2. p59 `alfalah_2025h2:p59:t0:r11` — Digital Banking › 1. PayPak Chip Card › ix) 1-Link Dispute Charges | note fees will be applicable on all branchless banking carded wallet products#1: Rs. 25/-
3. p60 `alfalah_2025h2:p60:t0:r15` — Digital Banking › 1. PayPak Chip Card › ix) 1-Link Dispute Charges | c1: Rs. 25/-
4. p61 `alfalah_2025h2:p61:t0:r17` — Digital Banking › x) 1-Link Dispute Charges | c1: Rs. 25/-
5. p63 `alfalah_2025h2:p63:t0:r3` — Digital Banking › xi) 1-Link Dispute Charges | c1: Rs. 25/-
6. p61 `alfalah_2025h2:p61:t0:r5` — Digital Banking › x) 1-Link Dispute Charges | c1: Rs. 25/-

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### alfalah_2025h2__2026h1 #48 · new row · p26
`alfalah_2026h1:p26:t1:r0`
> 2. Charges for Advances Against Pledge/Hypothecation › 2.a) Godown Rent | c1: As per actual

candidates in the old version:
1. p21 `alfalah_2025h2:p21:t0:r0` — Inland Letters of Credit › note | note: 3. Purchase of Bills/Cheques etc. 3.a) i) Documentary Bills other than 0.45% minimum Rs. 200/- plus markup 52330 those drawn against Letter of Credit from the date of purchase to the date of payment and courier charges.  …
2. p21 `alfalah_2025h2:p21:t0:r1` — Inland Letters of Credit › 5.a) Collection Agent Charges | c1: As per actual
3. p26 `alfalah_2025h2:p26:t0:r6` — Advances/Finances › iv) Legal Charges — Relevant | c2: Actual charges of lawyers on the
4. p18 `alfalah_2025h2:p18:t0:r14` — Exports › 4.s) Vendor Charges | c1: At actual
5. p24 `alfalah_2025h2:p24:t0:r0` — Advances › 2.f) Issuance of delivery orders against merchandise, cash credit and all goods under pledge (where applicable) | c1: Up to Rs. 500/-or as per arrangement approved by the Credit and Business authorities.
6. p32 `alfalah_2025h2:p32:t0:r5` — Advances/Finances › F. Guarantees › 1.h) Service charges for handling claim lodgment against LGs by the beneficiary | c1: Rs. 3,000/- plus actual

AI: align `u` · changes `` · right row not among candidates

your label:
- align: `a`
- changes: `row_add A`
- source: ai-best-guess (was unsure; not checked against the PDF) · no Godown Rent row anywhere in the old extraction

---

### alfalah_2025h2__2026h1 #49 · new row · p60
`alfalah_2026h1:p60:t0:r1`
> Miscellaneous Charges › 23. Freelancer Digital Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: Rs. 22.5/- per leaf Classic Debit Card - PKR 3,500/- Gold Debit Card - PKR 5,000/- Paypak Debit Card PKR 2,800/- Free Free Free Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 %  …

candidates in the old version:
1. p60 `alfalah_2025h2:p60:t0:r7` — Digital Banking › i) Card Issuance Fee | c1: PKR 1,500/-
2. p63 `alfalah_2025h2:p63:t0:r1` — Digital Banking › ix) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PK …
3. p61 `alfalah_2025h2:p61:t0:r14` — Digital Banking › vii) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or P …
4. p60 `alfalah_2025h2:p60:t0:r2` — Digital Banking › ix) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PK …
5. p57 `alfalah_2025h2:p57:t0:r1` — D. Miscellaneous Charges › 23. Freelancer Digital Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: Rs. 22.5/- per leaf Classic Debit Card - PKR 3,200/- Gold Debit Card - P …
6. p61 `alfalah_2025h2:p61:t0:r4` — Digital Banking › ix) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PK …

AI: align `5` · changes `cell_edit V c1; cell_edit V c1; cell_edit V c1; cell_edit C c1` · Classic 3,200 -> 3,500, Gold 4,400 -> 5,000, PayPak 2,500 -> 2,800; e-statements 'Half Yearly Free' -> 'Free'

your label:
- align: `5`
- changes: `cell_edit V c1; cell_edit V c1; cell_edit V c1; cell_edit C c1`

---

### alfalah_2025h2__2026h1 #50 · new row · p64
`alfalah_2026h1:p64:t0:r4`
> Digital Banking › 2. UnionPay Chip Card › ix) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PKR 200/- (whichever is lower) will be charged.

candidates in the old version:
1. p60 `alfalah_2025h2:p60:t0:r2` — Digital Banking › ix) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PK …
2. p59 `alfalah_2025h2:p59:t0:r9` — Digital Banking › 1. PayPak Chip Card › vii) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly li …
3. p61 `alfalah_2025h2:p61:t0:r14` — Digital Banking › vii) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or P …
4. p61 `alfalah_2025h2:p61:t0:r4` — Digital Banking › ix) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PK …
5. p63 `alfalah_2025h2:p63:t0:r1` — Digital Banking › ix) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PK …
6. p62 `alfalah_2025h2:p62:t0:r9` — Digital Banking › ix) IBFT Sending | d branchless banking corporate card#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0. …

AI: align `4?` · changes `none` · page offset +3

your label:
- align: `4?`
- changes: `none`

---

## alfalah_2026h1__2026h2

### alfalah_2026h1__2026h2 #1 · old row · p50
`alfalah_2026h1:p50:t0:r7`
> and Cheque Purchase › B. Remittances (Domestic) › 1.b) Cancellation of Pay Order/Demand Draft/Bankers Cheque*** Stop Payment of Pay Order/Demand Draft/Bankers Cheque | c1: Rs. 600/- (flat) Rs. 500/- (flat)

candidates in the new version:
1. p49 `alfalah_2026h2:p49:t0:r3` — and Cheque Purchase › B. Remittances (Domestic) › ii) Medium | c1: *Rent Rs. 10,000/- per annum
2. p48 `alfalah_2026h2:p48:t0:r7` — and Cheque Purchase › B. Remittances (Domestic) › 1.b) Cancellation of Pay Order/Demand Draft/Bankers Cheque*** Stop Payment of Pay Order/Demand Draft/Bankers Cheque | c1: Rs. 600/- (flat) Rs. 500/- (flat)
3. p48 `alfalah_2026h2:p48:t0:r6` — and Cheque Purchase › B. Remittances (Domestic) › 1.a) Banker’s Cheque*** Banker’s Cheque for payment of fees/dues in favour of educational institution, HEC/Board etc.*** | c1: For Non-Account holder: Up to 100k- Rs. 720/- (flat), Above 100k-Rs. 1,200/- (flat) …
4. p49 `alfalah_2026h2:p49:t0:r4` — and Cheque Purchase › B. Remittances (Domestic) › iii) Large | c1: *Rent Rs. 13,000/- per annum
5. p48 `alfalah_2026h2:p48:t0:r8` — and Cheque Purchase › B. Remittances (Domestic) › 1.c) Issuance of Duplicate Bankers Cheque*** | c1: Rs. 375/- (flat)
6. p48 `alfalah_2026h2:p48:t0:r9` — and Cheque Purchase › B. Remittances (Domestic) › 1.d) Issuance/Duplicate of CDR Cancellation/Stop Payment | c1: NIL NIL

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### alfalah_2026h1__2026h2 #2 · old row · p29
`alfalah_2026h1:p29:t0:r18`
> Advances/Finances › iii) Late Payment Charges | c2: Rs. 50/- per day to be recovered from 16th day after due date. | c3: 52042

candidates in the new version:
1. p16 `alfalah_2026h2:p16:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
2. p27 `alfalah_2026h2:p27:t0:r13` — Advance/Finances › iii) Late Payment Charges | c2: Rs. 200/- per day after 15 days of becoming due. | c3: 55568
3. p25 `alfalah_2026h2:p25:t0:r3` — Advances › ii) Penalty for late payment of markup | c1: Fifteen days beyond the due date are given to service markup. Should the markup not been serviced within those ¬fifteen days, then penalties as given are to be charged at the at rate indicated on a per da …
4. p27 `alfalah_2026h2:p27:t0:r25` — Advance/Finances › iv) Late Payment Charges | c2: Rs. 200/- per day after 5 days of becoming due.
5. p28 `alfalah_2026h2:p28:t0:r0` — Advance/Finances › note | note: 8. Bank Alfalah Bill and Cash Processing Fee (Up-front with LAF) New facility/enhancement/renewal 55595 with enhancement Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 5,000 From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimum …
6. p27 `alfalah_2026h2:p27:t0:r18` — Advance/Finances › iii) Late Payment Charges | c2: Rs. 50/- per day to be recovered from 16th day after due date. | c3: 52042

AI: align `6` · changes `none`

your label:
- align: `6`
- changes: `none`

---

### alfalah_2026h1__2026h2 #3 · old row · p62
`alfalah_2026h1:p62:t0:r11`
> Digital Banking › 1. PayPak Chip Card › ix) 1-Link Dispute Charges | note fees will be applicable on all branchless banking carded wallet products#1: Rs. 25/-

candidates in the new version:
1. p57 `alfalah_2026h2:p57:t0:r15` — Digital Banking › 1. PayPak Chip Card › ix) 1-Link Dispute Charges | note fees will be applicable on all branchless banking carded wallet products#1: Rs. 25/-
2. p56 `alfalah_2026h2:p56:t0:r11` — Digital Banking › 1. PayPak Chip Card › ix) 1-Link Dispute Charges | note fees will be applicable on all branchless banking carded wallet products#1: Rs. 25/-
3. p58 `alfalah_2026h2:p58:t0:r17` — Digital Banking › x) 1-Link Dispute Charges | c1: Rs. 25/-
4. p60 `alfalah_2026h2:p60:t0:r3` — Digital Banking › xi) 1-Link Dispute Charges | c1: Rs. 25/-
5. p58 `alfalah_2026h2:p58:t0:r5` — Digital Banking › x) 1-Link Dispute Charges | c1: Rs. 25/-
6. p57 `alfalah_2026h2:p57:t0:r3` — Digital Banking › x) 1-Link Dispute Charges | note fees will be applicable on all branchless banking carded wallet products#1: PKR 25/-

AI: align `2?` · changes `none` · page offset -6

your label:
- align: `2?`
- changes: `none`

---

### alfalah_2026h1__2026h2 #4 · old row · p18
`alfalah_2026h1:p18:t0:r3.2`
> Imports › 5.c) SWIFT Messages iii) Brief Text/Fax amendment of LCs/cancellation | c1: Rs. 500/-

candidates in the new version:
1. p16 `alfalah_2026h2:p16:t0:r3.1` — Imports › 5.c) SWIFT Messages ii) Brief Text of Letters of Credit | c1: Rs. 600/-
2. p16 `alfalah_2026h2:p16:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
3. p15 `alfalah_2026h2:p15:t0:r2` — Imports › 1.f) Letter of Credit cancellation | c1: Rs. 2,400/- plus SWIFT charges.
4. p16 `alfalah_2026h2:p16:t0:r3.0` — Imports › 5.c) SWIFT Messages i) Full Text of Letters of Credit | c1: Rs. 1,500/-
5. p18 `alfalah_2026h2:p18:t0:r0` — Exports › note | note: 1. Letter of Credit 1.a) i. Advising our customer Rs. 2,500/- (flat) 52316 ii. Advising other customer Rs. 3,500/- (flat) iii. Advising Inland Letter of Credit Rs. 2,000/- (flat) 1.b) Amendment Amendment Advising for customers 52316 Rs.  …
6. p16 `alfalah_2026h2:p16:t0:r3.2` — Imports › 5.c) SWIFT Messages iii) Brief Text/Fax amendment of LCs/cancellation | c1: Rs. 500/-

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### alfalah_2026h1__2026h2 #5 · old row · p21
`alfalah_2026h1:p21:t0:r17`
> Exports › 4.v) Guarantee Collection | c1: Rs. 1,600/- (per LG inclusive of all charges)

candidates in the new version:
1. p19 `alfalah_2026h2:p19:t0:r6` — Exports › 4.k) Handling charges in lieu of exchange earnings where an exporter sells foreign exchange to some other bank while documents were sent for collection through BAFL | c1: 0.12%, minimum Rs. 1,200/-
2. p22 `alfalah_2026h2:p22:t0:r0` — Inland Letters of Credit › note | note: 3. Purchase of Bills/Cheques etc. 3.a) i) Documentary Bills other than 0.45% minimum Rs. 200/- plus markup 52330 those drawn against Letter of Credit from the date of purchase to the date of payment and courier charges.  …
3. p19 `alfalah_2026h2:p19:t0:r17` — Exports › 4.v) Guarantee Collection | c1: Rs. 1,600/- (per LG inclusive of all charges)
4. p18 `alfalah_2026h2:p18:t0:r1` — Exports › 4.a) i) Service Charges against export documents sent on collection basis where payment cover is already received in Bank's Foreign Currency Account/Advance Payment | c1: Rs.0.18 Per Rs. 100/-. Minimum Rs. 1,500/-
5. p35 `alfalah_2026h2:p35:t0:r0` — Visa/MasterCard/AMEX Card › xxii) Over-limit Fee xxiii) Cheque Return Charges/Rejected Autopay Service Fee xxiv) Step by Step/Credit on Phone to SBS Processing Charges xxv) Step by Step/Credit on Phone to SBS Premature Settlement Charges xxvi) B TF Processing  …
6. p18 `alfalah_2026h2:p18:t0:r0` — Exports › note | note: 1. Letter of Credit 1.a) i. Advising our customer Rs. 2,500/- (flat) 52316 ii. Advising other customer Rs. 3,500/- (flat) iii. Advising Inland Letter of Credit Rs. 2,000/- (flat) 1.b) Amendment Amendment Advising for customers 52316 Rs.  …

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### alfalah_2026h1__2026h2 #6 · old row · p70
`alfalah_2026h1:p70:t0:r12`
> Digital Banking › S - Alfa Business Accounts Alfa Business Current Account Features › Cheque book charges | c1: Free

candidates in the new version:
1. p65 `alfalah_2026h2:p65:t0:r6` — Digital Banking › S - Alfa Business Accounts Alfa Business Current Account Features › Cheque book charges | c1: Refer to General Banking Section
2. p65 `alfalah_2026h2:p65:t0:r5` — Digital Banking › S - Alfa Business Accounts Alfa Business Current Account Features › Bankers Cheque | c1: Refer to General Banking Section
3. p65 `alfalah_2026h2:p65:t0:r8` — Digital Banking › S - Alfa Business Accounts Alfa Business Current Account Features › SMS Alerts | c1: Free
4. p65 `alfalah_2026h2:p65:t0:r1` — Digital Banking › S - Alfa Business Accounts Alfa Business Current Account Features › Service charges for not maintaining requisite balance requirement | c1: Rs. 43
5. p65 `alfalah_2026h2:p65:t0:r7` — Digital Banking › S - Alfa Business Accounts Alfa Business Current Account Features › ATM/Debit Card (Issuance and Annual Fee)* | c1: Free
6. p65 `alfalah_2026h2:p65:t0:r3` — Digital Banking › S - Alfa Business Accounts Alfa Business Current Account Features › Average Monthly Balance Requirement for free services | c1: Rs 50,000

AI: align `1` · changes `cell_edit V c1 ?` · Free -> refer to General Banking; Free -> 'Refer to General Banking Section' (now charged at the standard rate)

your label:
- align: `1`
- changes: `cell_edit V c1 ?`

---

### alfalah_2026h1__2026h2 #7 · old row · p23
`alfalah_2026h1:p23:t0:r26`
> C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.g) Handling of Discrepant Documents | c1: Rs. 3,000/- per bill to be deducted from proceeds.

candidates in the new version:
1. p16 `alfalah_2026h2:p16:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
2. p21 `alfalah_2026h2:p21:t0:r11` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.b) i) Amendments — amendment | c1: Rs. 1,800/- (flat) per
3. p21 `alfalah_2026h2:p21:t0:r26` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.g) Handling of Discrepant Documents | c1: Rs. 3,000/- per bill to be deducted from proceeds.
4. p21 `alfalah_2026h2:p21:t0:r25` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.f) Sales Tax FED/Sales Tax Invoice Certificate | c1: Rs. 360/-
5. p22 `alfalah_2026h2:p22:t0:r3` — Inland Letters of Credit › 5.c) Telex | c1: Rs. 500/- (full)
6. p21 `alfalah_2026h2:p21:t0:r7` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.a) Issuance — part thereof. | c1: 0.4% per quarter or

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### alfalah_2026h1__2026h2 #8 · old row · p55
`alfalah_2026h1:p55:t0:r4`
> Miscellaneous Charges › 9. Escrow Account/Arrangement | c1: Pricing will be negotiated on case to case basis between the customer and the Bank.

candidates in the new version:
1. p53 `alfalah_2026h2:p53:t0:r3` — Miscellaneous Charges › 8. Cash management transaction banking collection/disbursement/ electronic banking | c1: All charges for transaction banking products (collection, disbursement and electronic banking) will be decided on a case-to-case basis through an a …
2. p53 `alfalah_2026h2:p53:t0:r1` — Miscellaneous Charges › 6. Dormant Account | c1: NIL
3. p54 `alfalah_2026h2:p54:t0:r0` — Miscellaneous Charges › 12. Bank Alfalah At Work-Payroll Accounts* | c1: - No initial Deposit and Minimum Balance Requirement Fees and charges will be levied on payroll accounts and associated services as per arrangement with the client, on case to case basis. …
4. p53 `alfalah_2026h2:p53:t0:r4` — Miscellaneous Charges › 9. Escrow Account/Arrangement | c1: Pricing will be negotiated on case to case basis between the customer and the Bank.
5. p53 `alfalah_2026h2:p53:t0:r10` — Miscellaneous Charges › 11.a) Account Closing | c1: NIL
6. p53 `alfalah_2026h2:p53:t0:r2` — Miscellaneous Charges › 7. Account Opening Charges | c1: NIL

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### alfalah_2026h1__2026h2 #9 · old row · p74
`alfalah_2026h1:p74:t0:r27`
> Roshan Digital Account › Paper Receipt Printing Fee (within Pakistan) | c0: 23 | c2: Not applicable | c3: On BAFL ATM: PKR 5 for BAF customer PKR 4.67 for 1Link customer

candidates in the new version:
1. p68 `alfalah_2026h2:p68:t0:r24` — Roshan Digital Account › Paper Receipt Printing Fee (within Pakistan) | c0: 23 | c2: Not applicable | c3: On BAFL ATM: PKR 5 for BAF customer PKR 4.67 for 1Link customer
2. p68 `alfalah_2026h2:p68:t0:r1` — Roshan Digital Account › Account Opening | c0: 1 | c2: Free | c3: Free
3. p68 `alfalah_2026h2:p68:t0:r16` — Roshan Digital Account › Balance Enquiry Charges (within Pakistan) without paper receipt | c0: 16 | c2: Not applicable | c3: On BAFL ATM, no charges. On other bank ATM, PKR 4.67
4. p68 `alfalah_2026h2:p68:t0:r14` — Roshan Digital Account › Cash Withdrawal through Card (within Pakistan) without paper receipt | c0: 14 | c2: Not applicable | c3: On BAFL ATM, no Charges. On other bank ATM, PKR 35 per transaction
5. p12 `alfalah_2026h2:p12:t0:r0` — Roshan Digital Account › Description | c0: S.No. | c2: Roshan Digital Account - FCY | c3: Roshan Digital Account - PKR
6. p68 `alfalah_2026h2:p68:t0:r0` — Roshan Digital Account › Description | c0: S.No. | c2: Roshan Digital Account - FCY | c3: Roshan Digital Account - PKR

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### alfalah_2026h1__2026h2 #10 · old row · p19
`alfalah_2026h1:p19:t0:r3`
> Imports › 6.c) EOL/OTT | c1: Up to Rs. 19.999M - Up to 0.2% or a minimum of PKR 4,700/- From Rs. 20M to Rs. 49.999M - Up to 0.2% or minimum of PKR 7,500/- Above Rs. 50M - Up to 0.2% or a minimum of PKR 10,000/- Or as per arrangement approved by the Bank’s Competent Authority.

candidates in the new version:
1. p17 `alfalah_2026h2:p17:t0:r2` — Imports › 6.b) Renewal | c1: Renewal at existing/reduced level Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 4,700/- From Rs. 5M to Rs. 9.999M - Up to 0.2% or minimum of PKR 6,500/- From Rs. 10M to Rs. 49.999M - Up to 0.2% or a minimum of PKR 11,500/- From …
2. p20 `alfalah_2026h2:p20:t0:r0` — Exports › 5) New Facility/Enhancement | c1: New facility/enhancement/renewal with enhancement Upto Rs. 4.999M - Upto 0.2% or a minimum of PKR 4,700 From Rs. 5M to Rs. 9.999M - Upto 0.2% or a minimum of PKR 6,500 From Rs. 10M to Rs. 49.999M - Upto 0.2% or a min …
3. p20 `alfalah_2026h2:p20:t0:r2` — Exports › 5.b) EOL/OTT | c1: Up to Rs. 19.999M - Up to 0.2% or a minimum of PKR 4,700 From Rs. 20M to Rs. 49.999M - Up to 0.2% or a minimum of PKR 7,500 Above Rs. 50M - Up to 0.2% or a minimum of PKR 10,000 Or as per arrangement approved by the Bank's Competen …
4. p17 `alfalah_2026h2:p17:t0:r3` — Imports › 6.c) EOL/OTT | c1: Up to Rs. 19.999M - Up to 0.2% or a minimum of PKR 4,700/- From Rs. 20M to Rs. 49.999M - Up to 0.2% or minimum of PKR 7,500/- Above Rs. 50M - Up to 0.2% or a minimum of PKR 10,000/- Or as per arrangement approved by the Bank’s Comp …
5. p17 `alfalah_2026h2:p17:t0:r1` — Imports › 6.a) New Facility/Enhancement | c1: New facility/enhancement/renewal with enhancement Up to Rs. 4.999M - Up to 0.2% or a minimu of PKR 4,700/- From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimum of PKR 6,500/- From Rs. 10M to Rs. 49.999M - Up to 0.2% …
6. p20 `alfalah_2026h2:p20:t0:r1` — Exports › 5.a) Renewal | c1: Renewal at existing/reduced level Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 4,700 From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimum of PKR 6,500 From Rs. 10M to Rs. 49.999M - Up to 0.2% or a minimum of PKR 11,500 From Rs. …

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### alfalah_2026h1__2026h2 #11 · old row · p68
`alfalah_2026h1:p68:t0:r5.0`
> Digital Banking › 22.Alfa Pro a) Annual Subscription | c1: PKR 5,000/- + FED per annum upto

candidates in the new version:
1. p62 `alfalah_2026h2:p62:t0:r12` — Digital Banking › 21. Alfa Supplementary | c1: upto PKR 1,500/- + FED per annum
2. p65 `alfalah_2026h2:p65:t0:r23` — Digital Banking › 1. Per transaction | c1: PKR 50 + FED per transaction
3. p65 `alfalah_2026h2:p65:t0:r20` — Digital Banking › 1. Per Day limit fee | c1: PKR 250 +FED per day
4. p62 `alfalah_2026h2:p62:t0:r11.0` — Digital Banking › 20.Alfa Pro a) Annual Subscription | c1: PKR 5,000/- + FED per annum upto
5. p62 `alfalah_2026h2:p62:t0:r4` — Digital Banking › 12. Bank Alfalah ATM - Biometric Verification | c1: Up to PKR 25+FED per transaction Annual Subscription: Up to PKR 2500+ FED for Annual Subscription
6. p62 `alfalah_2026h2:p62:t0:r11.1` — Digital Banking › 20.Alfa Pro b) Monthly Subscription | c1: PKR 500/- + FED per month

AI: align `4` · changes `row_move N` · 22. -> 20.

your label:
- align: `4`
- changes: `row_move N`

---

### alfalah_2026h1__2026h2 #12 · old row · p35
`alfalah_2026h1:p35:t0:r3`
> Advances/Finances › 1.g) i) Amendments of Guarantees ii) Increase in amount and or extension in period | c1: Rs. 1,250 per amendment Commission

candidates in the new version:
1. p32 `alfalah_2026h2:p32:t0:r6` — Advance/Finances › 1.b) Guarantees issued to Collector of Customs in lieu of payment of export duty, which remains valid for 6 months 1.c) Guarantees secured against Cash/Cash collaterals (Deposits/Government Securities, etc.) | c1: 0.60% per quarter or part t …
2. p33 `alfalah_2026h2:p33:t0:r3` — Advance/Finances › 1.g) i) Amendments of Guarantees ii) Increase in amount and or extension in period | c1: Rs. 1,250 per amendment Commission
3. p15 `alfalah_2026h2:p15:t0:r5.0` — Imports › 1.i) i) Amendments | c1: Rs. 1,800/- per transaction (flat)
4. p33 `alfalah_2026h2:p33:t0:r5` — Advance/Finances › 1.i) Cancellation of Guarantees | c1: Against 25% plus cash margin - its NIL, else Rs. 500/-
5. p15 `alfalah_2026h2:p15:t0:r5.1` — Imports › 1.i) ii) Amendment involving increase in amount and on extension in period of shipment/negotiation | c1: Rs. 1,800/- per transaction plus commission as per item 1.a) 1.b) 1.f) and above.
6. p21 `alfalah_2026h2:p21:t0:r12` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1. Letter of Credit › ii) Amendment involving increase in — amendment plus amount and/or extension in period of dispatch/delivery/negotiation | c1: Rs. 1,400/- per commission as per item num …

AI: align `2` · changes `none`

your label:
- align: `2`
- changes: `none`

---

### alfalah_2026h1__2026h2 #13 · old row · p17
`alfalah_2026h1:p17:t0:r5.1`
> Imports › 1.i) ii) Amendment involving increase in amount and on extension in period of shipment/negotiation | c1: Rs. 1,800/- per transaction plus commission as per item 1.a) 1.b) 1.f) and above.

candidates in the new version:
1. p21 `alfalah_2026h2:p21:t0:r12` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1. Letter of Credit › ii) Amendment involving increase in — amendment plus amount and/or extension in period of dispatch/delivery/negotiation | c1: Rs. 1,400/- per commission as per item num …
2. p15 `alfalah_2026h2:p15:t0:r5.0` — Imports › 1.i) i) Amendments | c1: Rs. 1,800/- per transaction (flat)
3. p15 `alfalah_2026h2:p15:t0:r5.1` — Imports › 1.i) ii) Amendment involving increase in amount and on extension in period of shipment/negotiation | c1: Rs. 1,800/- per transaction plus commission as per item 1.a) 1.b) 1.f) and above.
4. p33 `alfalah_2026h2:p33:t0:r3` — Advance/Finances › 1.g) i) Amendments of Guarantees ii) Increase in amount and or extension in period | c1: Rs. 1,250 per amendment Commission
5. p15 `alfalah_2026h2:p15:t0:r7` — Imports › 1.k) FI BDA | c1: Rs.100/- (Per BDA)
6. p15 `alfalah_2026h2:p15:t0:r6` — Imports › 1.j) FI Issuance | c1: Rs. 100/- per transaction

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### alfalah_2026h1__2026h2 #14 · old row · p23
`alfalah_2026h1:p23:t0:r1`
> C. Foreign Bills Purchased/Collection › 1.b) FCY Cheques/Drafts/TCs sent on collection equivalent FCY). | c1: US$ 25 plus actual courier charges, (correspondent bank charges will be extra-if any, FCY Cheques drawn on foreign Banks should be ≥ US$ 1,000/- or

candidates in the new version:
1. p51 `alfalah_2026h2:p51:t0:r26` — General Banking › D. Miscell a n eo us Charg e s › 4.b) US$ Clearing › • Outward — Clearing Returned | c10: USD 10 per instrument plus actual postage/courier charges. Correspondent bank charges will be extra, if any.
2. p16 `alfalah_2026h2:p16:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
3. p21 `alfalah_2026h2:p21:t0:r1` — C. Foreign Bills Purchased/Collection › 1.b) FCY Cheques/Drafts/TCs sent on collection equivalent FCY). | c1: US$ 25 plus actual courier charges, (correspondent bank charges will be extra-if any, FCY Cheques drawn on foreign Banks should be ≥ US$ 1,000/- or
4. p21 `alfalah_2026h2:p21:t0:r35` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.b) Clean (including cheques) | c1: USD 10,000 and above. No courier charges for cheques sent on collection to banks situated in same tehsil.
5. p51 `alfalah_2026h2:p51:t0:r14` — General Banking › i) Local — Bill — Collection (OBC) | c10: Rs. 600/- flat on bill less than USD 10,000. Rs. 1,000/- flat on bill equivalent of USD 10,000 and above. No courier charges for cheques sent on collection to banks situated in
6. p21 `alfalah_2026h2:p21:t0:r34` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.b) Clean (including cheques) | c1: 10,000/- Rs. 1,000/- flat on bill equivalent of

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### alfalah_2026h1__2026h2 #15 · old row · p64
`alfalah_2026h1:p64:t0:r14`
> Digital Banking › 2. UnionPay Chip Card › vii) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PKR 200/- (whichever is lower) will be charged.

candidates in the new version:
1. p57 `alfalah_2026h2:p57:t0:r2` — Digital Banking › 2. UnionPay Chip Card › ix) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly l …
2. p59 `alfalah_2026h2:p59:t0:r9` — Digital Banking › ix) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PK …
3. p58 `alfalah_2026h2:p58:t0:r14` — Digital Banking › vii) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or P …
4. p57 `alfalah_2026h2:p57:t0:r13` — Digital Banking › 1. PayPak Chip Card › vii) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly li …
5. p56 `alfalah_2026h2:p56:t0:r9` — Digital Banking › 1. PayPak Chip Card › vii) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly li …
6. p58 `alfalah_2026h2:p58:t0:r4` — Digital Banking › ix) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PK …

AI: align `3?` · changes `none` · page offset -6

your label:
- align: `3?`
- changes: `none`

---

### alfalah_2026h1__2026h2 #16 · old row · p63
`alfalah_2026h1:p63:t0:r16.1`
> Digital Banking › x) Receipt Printing Charges b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 4.67/- Per transaction when receipt is printed

candidates in the new version:
1. p57 `alfalah_2026h2:p57:t0:r16.0` — Digital Banking › x) Receipt Printing Charges a) From Bank Alfalah's ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 5/- Per transaction when receipt is printed
2. p57 `alfalah_2026h2:p57:t0:r4` — Digital Banking › 2. UnionPay Chip Card › xi) Receipt Printing Charges a) From Bank Alfalah's ATM b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 5/- Per transaction when receipt is printed  …
3. p56 `alfalah_2026h2:p56:t0:r12.0` — Digital Banking › x) Receipt Printing Charges a) From Bank Alfalah's ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 5/- Per transaction when receipt is printed
4. p56 `alfalah_2026h2:p56:t0:r12.1` — Digital Banking › x) Receipt Printing Charges b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 4.67/- Per transaction when receipt is printed
5. p57 `alfalah_2026h2:p57:t0:r3` — Digital Banking › x) 1-Link Dispute Charges | note fees will be applicable on all branchless banking carded wallet products#1: PKR 25/-
6. p57 `alfalah_2026h2:p57:t0:r16.1` — Digital Banking › x) Receipt Printing Charges b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 4.67/- Per transaction when receipt is printed

AI: align `6?` · changes `none` · page offset -6

your label:
- align: `6?`
- changes: `none`

---

### alfalah_2026h1__2026h2 #17 · old row · p21
`alfalah_2026h1:p21:t0:r14`
> Exports › 4.s) Vendor Charges | c1: At actual

candidates in the new version:
1. p44 `alfalah_2026h2:p44:t0:r1` — (Laptop ﬁnancing & loans to Prospective oversees workers) › i) Processing & Documentation Charges per application ii) Processing & documentation charges per application Co-borrower case iii) Vehicle Evaluation Charges (if applicable) iv) Registration Service C …
2. p16 `alfalah_2026h2:p16:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
3. p45 `alfalah_2026h2:p45:t0:r1` — (Laptop ﬁnancing & loans to Prospective oversees workers) › i) Processing Fee Processing Fee (local salaried) Processing Fee (self-employed/businessperson) Processing Fee (expatriate customer) Processing Fee (Bank Alfalah Green Energy / Home Solar Financing) F …
4. p19 `alfalah_2026h2:p19:t0:r14` — Exports › 4.s) Vendor Charges | c1: At actual
5. p18 `alfalah_2026h2:p18:t0:r1` — Exports › 4.a) i) Service Charges against export documents sent on collection basis where payment cover is already received in Bank's Foreign Currency Account/Advance Payment | c1: Rs.0.18 Per Rs. 100/-. Minimum Rs. 1,500/-
6. p16 `alfalah_2026h2:p16:t0:r10` — Imports › 5.j) Vendor Charges | c1: At actual

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### alfalah_2026h1__2026h2 #18 · old row · p40
`alfalah_2026h1:p40:t0:r19`
> Consumer Banking › c) From Visa member bank ATM | c1: Rs. 25/- per enquiry

candidates in the new version:
1. p59 `alfalah_2026h2:p59:t0:r20` — Digital Banking › vi) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM c) From CUP member bank International ATM** | c1: NIL PKR 9.34/- per enquiry (including receipt charges) Rs. 100/- per enquiry
2. p37 `alfalah_2026h2:p37:t0:r0` — Visa/MasterCard/AMEX Card › ix) SMS Alerts x) SMS Pull Banking Services xi) Merchant Cash Advance Incentive xii) Foreign Transactions xiii) Arbitration Charges xiv) Annual Fee xv) Card Renewal Fee xvi) Card Issuance Fee xvii) CIP Lounge Fee xviii) Balance Enqu …
3. p59 `alfalah_2026h2:p59:t0:r6` — Digital Banking › vi) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM c) From CUP member bank International ATM** | c1: NIL PKR 9.34/- per enquiry (including receipt charges) Rs. 100/- per enquiry
4. p35 `alfalah_2026h2:p35:t0:r0` — Visa/MasterCard/AMEX Card › xxii) Over-limit Fee xxiii) Cheque Return Charges/Rejected Autopay Service Fee xxiv) Step by Step/Credit on Phone to SBS Processing Charges xxv) Step by Step/Credit on Phone to SBS Premature Settlement Charges xxvi) B TF Processing  …
5. p58 `alfalah_2026h2:p58:t0:r1` — Digital Banking › vi) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM c) From CUP member bank International ATM | c1: NIL PKR 9.34/- per enquiry (including receipt charges) PKR 100/- per enquiry
6. p41 `alfalah_2026h2:p41:t0:r0` — Visa/MasterCard/AMEX Card › xxiii) Balance Enquiry: a) From Bank Alfalah's ATM without receipt b) From Non Bank Alfalah ATM without receipt c) From International ATMs (Visa member banks) d) Paper Receipt Printing Fee xxiv) Foreign Transactions xxv) Arbitration …

AI: align `6?` · changes `none ?` · new candidate is a glued balance-enquiry block; check the PDF

your label:
- align: `6?`
- changes: `none ?`

---

### alfalah_2026h1__2026h2 #19 · old row · p23
`alfalah_2026h1:p23:t0:r15`
> C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.c) Acceptance Commission | c1: b) In addition, commission at the rate Up to 0.125% per quarter for any period beyond the validity of Letter of Credit. Minimum Rs. 500/-. (However, no commission to be charged if the maturity/ payment period of the bills falls within the period for which LC opening commission has already been recovered.)

candidates in the new version:
1. p15 `alfalah_2026h2:p15:t0:r4` — Imports › 1.h) Acceptance Commission if bills are to be drawn at usance under Letters of Credits | c1: a) Rs. 1,100/- per bill to be charged at the time of retirement of bills. b) In addition, commission at the rate Up to 0.15% per quarter for any period beyon …
2. p22 `alfalah_2026h2:p22:t0:r3` — Inland Letters of Credit › 5.c) Telex | c1: Rs. 500/- (full)
3. p21 `alfalah_2026h2:p21:t0:r15` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.c) Acceptance Commission | c1: b) In addition, commission at the rate Up to 0.125% per quarter for any period beyond the validity of Letter of Credit. Minimum Rs. 500/-. (However, no commi …
4. p21 `alfalah_2026h2:p21:t0:r11` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.b) i) Amendments — amendment | c1: Rs. 1,800/- (flat) per
5. p21 `alfalah_2026h2:p21:t0:r14` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.c) Acceptance Commission | c1: a) Rs. 600 (flat) per bill charged at the time of retirement of bills.
6. p21 `alfalah_2026h2:p21:t0:r7` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.a) Issuance — part thereof. | c1: 0.4% per quarter or

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### alfalah_2026h1__2026h2 #20 · old row · p70
`alfalah_2026h1:p70:t0:r9`
> Digital Banking › S - Alfa Business Accounts Alfa Business Current Account Features › Average Monthly Balance Requirement for free services | c1: Rs 50,000

candidates in the new version:
1. p65 `alfalah_2026h2:p65:t0:r3` — Digital Banking › S - Alfa Business Accounts Alfa Business Current Account Features › Average Monthly Balance Requirement for free services | c1: Rs 50,000
2. p65 `alfalah_2026h2:p65:t0:r8` — Digital Banking › S - Alfa Business Accounts Alfa Business Current Account Features › SMS Alerts | c1: Free
3. p65 `alfalah_2026h2:p65:t0:r13` — Digital Banking › T - Alfa Business Savings Account Features › Average Monthly Balance Requirement for free services | c1: Free
4. p65 `alfalah_2026h2:p65:t0:r1` — Digital Banking › S - Alfa Business Accounts Alfa Business Current Account Features › Service charges for not maintaining requisite balance requirement | c1: Rs. 43
5. p65 `alfalah_2026h2:p65:t0:r18` — Digital Banking › T - Alfa Business Savings Account Features › SMS Alerts | c1: Free
6. p65 `alfalah_2026h2:p65:t0:r11` — Digital Banking › T - Alfa Business Savings Account Features › Features | c1: Rs. 43

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### alfalah_2026h1__2026h2 #21 · old row · p63
`alfalah_2026h1:p63:t0:r4`
> Digital Banking › 2. UnionPay Chip Card › xi) Receipt Printing Charges a) From Bank Alfalah's ATM b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 5/- Per transaction when receipt is printed PKR 4.67/- Per transaction when receipt is printed

candidates in the new version:
1. p57 `alfalah_2026h2:p57:t0:r16.0` — Digital Banking › x) Receipt Printing Charges a) From Bank Alfalah's ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 5/- Per transaction when receipt is printed
2. p56 `alfalah_2026h2:p56:t0:r12.1` — Digital Banking › x) Receipt Printing Charges b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 4.67/- Per transaction when receipt is printed
3. p57 `alfalah_2026h2:p57:t0:r16.1` — Digital Banking › x) Receipt Printing Charges b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 4.67/- Per transaction when receipt is printed
4. p58 `alfalah_2026h2:p58:t0:r6` — Digital Banking › xi) Receipt Printing Charges a) From Bank Alfalah's ATM b) From 1-Link member bank ATM | c1: PKR 5/- Per transaction when receipt is printed PKR 4.67/- Per transaction when receipt is printed
5. p57 `alfalah_2026h2:p57:t0:r4` — Digital Banking › 2. UnionPay Chip Card › xi) Receipt Printing Charges a) From Bank Alfalah's ATM b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 5/- Per transaction when receipt is printed  …
6. p56 `alfalah_2026h2:p56:t0:r12.0` — Digital Banking › x) Receipt Printing Charges a) From Bank Alfalah's ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 5/- Per transaction when receipt is printed

AI: align `5` · changes `none` · identical

your label:
- align: `5`
- changes: `none`

---

### alfalah_2026h1__2026h2 #22 · old row · p20
`alfalah_2026h1:p20:t0:r0`
> Exports › note | note: 1. Letter of Credit 1.a) i. Advising our customer Rs. 2,500/- (flat) 52316 ii. Advising other customer Rs. 3,500/- (flat) iii. Advising Inland Letter of Credit Rs. 2,000/- (flat) 1.b) Amendment Amendment Advising for customers 52316 Rs. 1,600/- non-customers Rs. 1,800/ 0.30% per quarter minimum Rs. 1,200/- 52315 or as per arrangement approved by the Credit and Business authorities. 1.d) Transfer of Export Letter of Credit Rs.1,500/- 52316 1.e) Export LC Cancellation Rs. 1, …

candidates in the new version:
1. p18 `alfalah_2026h2:p18:t0:r2.1` — Exports › 4.b) ii) DLTL for full financial year ‘Incremental Cases’ | c1: Rs. 7,000/-, whichever is lower of the amount reimbursed by SBP or as per arrangement approved by the Credit and Business authorities.
2. p18 `alfalah_2026h2:p18:t0:r2.0` — Exports › 4.b) i) DLTL per Eform | c1: Rs. 1,800/- Per GD/FI 0.125% or
3. p18 `alfalah_2026h2:p18:t0:r3` — Exports › 4.c) Discrepant Documents Charges | c1: Minimum Rs.2,500/- Maximum 0.1% subject to ceiling of Rs.6,000/- plus courier charges or as per arrangement approved by the Credit and Business authorities.
4. p21 `alfalah_2026h2:p21:t0:r29` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.a) Documentary minimum Rs. 900/- or as | c1: Inland Export Collection : 0.40% of document value per arrangement approved by the Credit and Business authorities
5. p18 `alfalah_2026h2:p18:t0:r1` — Exports › 4.a) i) Service Charges against export documents sent on collection basis where payment cover is already received in Bank's Foreign Currency Account/Advance Payment | c1: Rs.0.18 Per Rs. 100/-. Minimum Rs. 1,500/-
6. p18 `alfalah_2026h2:p18:t0:r0` — Exports › note | note: 1. Letter of Credit 1.a) i. Advising our customer Rs. 2,500/- (flat) 52316 ii. Advising other customer Rs. 3,500/- (flat) iii. Advising Inland Letter of Credit Rs. 2,000/- (flat) 1.b) Amendment Amendment Advising for customers 52316 Rs.  …

AI: align `6` · changes `none` · same wording

your label:
- align: `6`
- changes: `none`

---

### alfalah_2026h1__2026h2 #23 · old row · p74
`alfalah_2026h1:p74:t0:r11`
> Roshan Digital Account › Cheque Book Delivery Fee (Only Cheque Book Delivery) | c0: 9 | c2: As per actual (Capped at PKR5,000/-) | c3: As per actual (Capped at PKR5,000/-)

candidates in the new version:
1. p69 `alfalah_2026h2:p69:t0:r5` — Asaan Roshan Digital Account › Alfa | c0: 29. | c2: Free | c3: Free
2. p68 `alfalah_2026h2:p68:t0:r1` — Roshan Digital Account › Account Opening | c0: 1 | c2: Free | c3: Free
3. p70 `alfalah_2026h2:p70:t0:r5` — Roshan Digital Business Account › Cheque Book Delivery Fee(Only Cheque Book Delivery) | c0: 38. | c2: Flat PKR 10,000/- | c3: Flat PKR 10,000/-
4. p12 `alfalah_2026h2:p12:t2:r5` — Roshan Digital Business Account › Cheque Book Delivery Fee(Only Cheque Book Delivery) | c0: 38. | c2: Flat PKR 10,000/- | c3: Flat PKR 10,000/-
5. p12 `alfalah_2026h2:p12:t0:r5` — Roshan Digital Account › Cheque Book Delivery Fee (Only Cheque Book Delivery) | c0: 9 | c2: Flat PKR 10,000/- | c3: Flat PKR 10,000
6. p68 `alfalah_2026h2:p68:t0:r9` — Roshan Digital Account › Cheque Book Delivery Fee (Only Cheque Book Delivery) | c0: 9 | c2: Flat PKR 10,000/- | c3: Flat PKR 10,000

AI: align `6` · changes `cell_edit V+S c2; cell_edit V+S c3` · capped 5,000 -> flat 10,000; 'as per actual, capped at PKR 5,000' -> 'flat PKR 10,000'

your label:
- align: `6`
- changes: `cell_edit V+S c2; cell_edit V+S c3`

---

### alfalah_2026h1__2026h2 #24 · old row · p26
`alfalah_2026h1:p26:t1:r2`
> 2. Charges for Advances Against Pledge/Hypothecation › 2.c) i) Godown inspection charges when inspection is carried out by Bank’s staff • Within municipality limits or within a radius of 10 km from Branch • Outside municipality limits ii) Godown inspection charges when inspection is carried out by outside agencies (a) Where inspection is carried o ut within the same city (b) F or inspection of godowns/ stocks located outside the city area (over 35 Km) | c1: As per actual As per actual As per act …

candidates in the new version:
1. p24 `alfalah_2026h2:p24:t1:r3` — 2. Charges for Advances Against Pledge/Hypothecation › 2.d) Other incidental expenditure (insurance, legal etc.) | c1: As per actual
2. p19 `alfalah_2026h2:p19:t0:r14` — Exports › 4.s) Vendor Charges | c1: At actual
3. p24 `alfalah_2026h2:p24:t1:r1` — 2. Charges for Advances Against Pledge/Hypothecation › 2.b) Godown Staff Salaries | c1: As per actual
4. p24 `alfalah_2026h2:p24:t1:r0` — 2. Charges for Advances Against Pledge/Hypothecation › 2.a) Godown Rent | c1: As per actual
5. p16 `alfalah_2026h2:p16:t0:r10` — Imports › 5.j) Vendor Charges | c1: At actual
6. p24 `alfalah_2026h2:p24:t1:r2` — 2. Charges for Advances Against Pledge/Hypothecation › 2.c) i) Godown inspection charges when inspection is carried out by Bank’s staff • Within municipality limits or within a radius of 10 km from Branch • Outside municipality limits ii) Godown inspection cha …

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### alfalah_2026h1__2026h2 #25 · old row · p38
`alfalah_2026h1:p38:t0:r0.0`
> Visa/MasterCard/AMEX Card › x xxix)Balance Enquiry: a) From Bank Alfalah’s ATM | c1: a) Up to Rs. 10K - Rs. 12.50/-

candidates in the new version:
1. p37 `alfalah_2026h2:p37:t0:r0` — Visa/MasterCard/AMEX Card › ix) SMS Alerts x) SMS Pull Banking Services xi) Merchant Cash Advance Incentive xii) Foreign Transactions xiii) Arbitration Charges xiv) Annual Fee xv) Card Renewal Fee xvi) Card Issuance Fee xvii) CIP Lounge Fee xviii) Balance Enqu …
2. p5 `alfalah_2026h2:p5:t0:r1` — Visa/MasterCard/AMEX Card › i) VISA Classic Debit Card ii) VISA Gold/Pehchaan Debit Card iii) VISA Platinum Debit Card iv) VISA Signature Debit Card v) UnionPay PayPak Co-badged Classic Debit Card vi) UnionPay PayPak Co-badged Gold Debit Card vii) UnionPay Pay …
3. p36 `alfalah_2026h2:p36:t0:r0` — Visa/MasterCard/AMEX Card › xxxxiii)1-Bill Credit Card Payment Charges xxxxiv)Bank Alfalah Mehfooz Mustaqbil Plan a) Bronze b) Silver c) Gold d) Platinum xxxxv) ase nce ne r re t ii LI Cd xxxxvi) y uees n me na uo ns na ao c ttttt iii lIPF Ed a M LU S ) y m ue …
4. p41 `alfalah_2026h2:p41:t0:r0` — Visa/MasterCard/AMEX Card › xxiii) Balance Enquiry: a) From Bank Alfalah's ATM without receipt b) From Non Bank Alfalah ATM without receipt c) From International ATMs (Visa member banks) d) Paper Receipt Printing Fee xxiv) Foreign Transactions xxv) Arbitration …
5. p40 `alfalah_2026h2:p40:t0:r0` — Visa/MasterCard/AMEX Card › xvii) Asaan Digital Account xviii)Freelance Digital Account xix) Bank Alfalah Kashtkaar Current Account xx) Bank Alfalah Premier xxi) Bank Alfalah Infinite xxii) Cash Withdrawal: a) From Bank Alfalah's ATM without receipt b) From No …
6. p35 `alfalah_2026h2:p35:t0:r0` — Visa/MasterCard/AMEX Card › xxii) Over-limit Fee xxiii) Cheque Return Charges/Rejected Autopay Service Fee xxiv) Step by Step/Credit on Phone to SBS Processing Charges xxv) Step by Step/Credit on Phone to SBS Premature Settlement Charges xxvi) B TF Processing  …

AI: align `u` · changes ``

your label:
- align: `b 4`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · balance enquiry block, From Bank Alfalah's ATM

---

### alfalah_2026h1__2026h2 #26 · old row · p20
`alfalah_2026h1:p20:t0:r2.1`
> Exports › 4.b) ii) DLTL for full financial year ‘Incremental Cases’ | c1: Rs. 7,000/-, whichever is lower of the amount reimbursed by SBP or as per arrangement approved by the Credit and Business authorities.

candidates in the new version:
1. p18 `alfalah_2026h2:p18:t0:r2.1` — Exports › 4.b) ii) DLTL for full financial year ‘Incremental Cases’ | c1: Rs. 7,000/-, whichever is lower of the amount reimbursed by SBP or as per arrangement approved by the Credit and Business authorities.
2. p21 `alfalah_2026h2:p21:t0:r8` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 1.a) Issuance — part thereof. | c1: Minimum Rs. 2,000/- or as per arrangement approved by the Credit and Business authorities.
3. p16 `alfalah_2026h2:p16:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
4. p18 `alfalah_2026h2:p18:t0:r0` — Exports › note | note: 1. Letter of Credit 1.a) i. Advising our customer Rs. 2,500/- (flat) 52316 ii. Advising other customer Rs. 3,500/- (flat) iii. Advising Inland Letter of Credit Rs. 2,000/- (flat) 1.b) Amendment Amendment Advising for customers 52316 Rs.  …
5. p14 `alfalah_2026h2:p14:t0:r0` — Imports › note | note: 1. Letter of Credit Commission 1.a) i) Cash Letter of Credit Based on volumes during a calendar Volume < 10 M 52305 year/currency of limit(s) and 1st Quarter-0.4% Subsequent Quarter-0.25% arrangement with customer/group Volume 10 M-100 M …
6. p22 `alfalah_2026h2:p22:t0:r0` — Inland Letters of Credit › note | note: 3. Purchase of Bills/Cheques etc. 3.a) i) Documentary Bills other than 0.45% minimum Rs. 200/- plus markup 52330 those drawn against Letter of Credit from the date of purchase to the date of payment and courier charges.  …

AI: align `1` · changes `none` · identical

your label:
- align: `1`
- changes: `none`

---

### alfalah_2026h1__2026h2 #27 · old row · p74
`alfalah_2026h1:p74:t0:r21`
> Roshan Digital Account › Application Processing for NPC | c0: 18 | c2: Free | c3: Free

candidates in the new version:
1. p69 `alfalah_2026h2:p69:t0:r5` — Asaan Roshan Digital Account › Alfa | c0: 29. | c2: Free | c3: Free
2. p68 `alfalah_2026h2:p68:t0:r18` — Roshan Digital Account › Application Processing for NPC | c0: 18 | c2: Free | c3: Free
3. p68 `alfalah_2026h2:p68:t0:r19` — Roshan Digital Account › Application Processing for CDC | c0: 19 | c2: Free | c3: Free
4. p12 `alfalah_2026h2:p12:t2:r1` — Roshan Digital Business Account › Account Opening | c0: 34. | c2: Free | c3: Free
5. p68 `alfalah_2026h2:p68:t0:r3` — Roshan Digital Account › Account Balance Inquiry | c0: 3 | c2: Free | c3: Free
6. p68 `alfalah_2026h2:p68:t0:r1` — Roshan Digital Account › Account Opening | c0: 1 | c2: Free | c3: Free

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### alfalah_2026h1__2026h2 #28 · old row · p74
`alfalah_2026h1:p74:t0:r4`
> Roshan Digital Account › Cheque Book Issuance | c0: 4 | c2: First Cheque Book-free (25 leaves) Subsequent Cheque Book - Rs. 22.5/- per leaf | c3: First Cheque Book-free (25 leaves) Subsequent Cheque Book - Rs. 22.5/- per leaf

candidates in the new version:
1. p69 `alfalah_2026h2:p69:t0:r5` — Asaan Roshan Digital Account › Alfa | c0: 29. | c2: Free | c3: Free
2. p70 `alfalah_2026h2:p70:t0:r4` — Roshan Digital Business Account › Cheque Book Issuance | c0: 37. | c2: First Cheque Book-free (25 leaves) Subsequent Cheque Book - Rs. 22.5/- per leaf | c3: First Cheque Book-free (25 leaves) Subsequent Cheque Book - Rs. 22.5/- per leaf
3. p12 `alfalah_2026h2:p12:t2:r4` — Roshan Digital Business Account › Cheque Book Issuance | c0: 37. | c2: First Cheque Book-free (25 leaves) Subsequent Cheque Book - Rs. 22.5/- per leaf | c3: First Cheque Book-free (25 leaves) Subsequent Cheque Book - Rs. 22.5/- per leaf
4. p68 `alfalah_2026h2:p68:t0:r1` — Roshan Digital Account › Account Opening | c0: 1 | c2: Free | c3: Free
5. p69 `alfalah_2026h2:p69:t0:r1` — Asaan Roshan Digital Account › Cheque Book | c0: 25. | c2: First Cheque Book-free (25 leaves) Subsequent Cheque Book - Rs. 22.5/- per leaf | c3: First cheque book of 25 leaves free, subsqeuent cheque books to be issued at Rs. 22.5/- per leaf
6. p68 `alfalah_2026h2:p68:t0:r4` — Roshan Digital Account › Cheque Book Issuance | c0: 4 | c2: First Cheque Book-free (25 leaves) Subsequent Cheque Book - Rs. 22.5/- per leaf | c3: First Cheque Book-free (25 leaves) Subsequent Cheque Book - Rs. 22.5/- per leaf

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### alfalah_2026h1__2026h2 #29 · old row · p62
`alfalah_2026h1:p62:t0:r12.1`
> Digital Banking › x) Receipt Printing Charges b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 4.67/- Per transaction when receipt is printed

candidates in the new version:
1. p57 `alfalah_2026h2:p57:t0:r3` — Digital Banking › x) 1-Link Dispute Charges | note fees will be applicable on all branchless banking carded wallet products#1: PKR 25/-
2. p56 `alfalah_2026h2:p56:t0:r12.0` — Digital Banking › x) Receipt Printing Charges a) From Bank Alfalah's ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 5/- Per transaction when receipt is printed
3. p57 `alfalah_2026h2:p57:t0:r16.0` — Digital Banking › x) Receipt Printing Charges a) From Bank Alfalah's ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 5/- Per transaction when receipt is printed
4. p57 `alfalah_2026h2:p57:t0:r16.1` — Digital Banking › x) Receipt Printing Charges b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 4.67/- Per transaction when receipt is printed
5. p56 `alfalah_2026h2:p56:t0:r12.1` — Digital Banking › x) Receipt Printing Charges b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 4.67/- Per transaction when receipt is printed
6. p57 `alfalah_2026h2:p57:t0:r4` — Digital Banking › 2. UnionPay Chip Card › xi) Receipt Printing Charges a) From Bank Alfalah's ATM b) From 1-Link member bank ATM | note fees will be applicable on all branchless banking carded wallet products#1: PKR 5/- Per transaction when receipt is printed  …

AI: align `5?` · changes `none` · page offset -6

your label:
- align: `5?`
- changes: `none`

---

### alfalah_2026h1__2026h2 #30 · old row · p18
`alfalah_2026h1:p18:t0:r4`
> Imports › 5.d) Obtaining credit reports on supplier from credit rating agency | c1: Rs.5,000 or at actual whichever is higher.

candidates in the new version:
1. p16 `alfalah_2026h2:p16:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …
2. p16 `alfalah_2026h2:p16:t0:r4` — Imports › 5.d) Obtaining credit reports on supplier from credit rating agency | c1: Rs.5,000 or at actual whichever is higher.
3. p16 `alfalah_2026h2:p16:t0:r10` — Imports › 5.j) Vendor Charges | c1: At actual
4. p16 `alfalah_2026h2:p16:t0:r1` — Imports › 5.a) Postage | c1: Rs. 175/- or actual, whichever is higher
5. p19 `alfalah_2026h2:p19:t0:r18` — Exports › 4.w) Obtaining credit reports on supplier from credit rating agency | c1: Rs.5,000 or at actual whichever is higher
6. p48 `alfalah_2026h2:p48:t0:r2` — and Cheque Purchase › 3.d) Courier Service | c1: Rs. 2,000/- or actual, whichever is higher

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### alfalah_2026h1__2026h2 #31 · old row · p36
`alfalah_2026h1:p36:t0:r4`
> Visa/MasterCard/AMEX Card › ii) Platinum Card Annual Fee (New Acquisition) iii) Platinum Supplementary Card Annual Fee (New Acquisition) iv) Visa Ultra Cash Back Credit Card (Issuance Fee) v) Visa Ultra Cash Back Credit Card (Annual Fee) vi) Visa Ultra Cash Back Credit Card Supplementary (Annual Fee) vii) Bank Alfalah Optimus MasterCard Credit Card a) Basic Card Annual Fee b) Supplementary Card Annual Fee viii) Gold Card Annual Fee (New Acquisition) ix) Gold Supplementary Card Annual Fee (New Ac …

candidates in the new version:
1. p3 `alfalah_2026h2:p3:t1:r0` — Visa/MasterCard/AMEX Card › note | note: 1. Credit Card Operations ii) Classic Card Annual Fees Rs. 7,000/- iii) Classic Supplementary Card Annual Fee Rs. 3,500/- iv) Visa Ultra Cash Back Credit Card (Issuance Fee) Rs. 11,000/- v) Visa Ultra Cash Back Credit C …
2. p3 `alfalah_2026h2:p3:t1:r1` — Visa/MasterCard/AMEX Card › ii) Classic Card Annual Fees iii) Classic Supplementary Card Annual Fee iv) Visa Ultra Cash Back Credit Card (Issuance Fee) v) Visa Ultra Cash Back Credit Card (Annual Fee) vi) Visa Ultra Cash Back Credit Card Supplementary (Annual  …
3. p43 `alfalah_2026h2:p43:t0:r3.2` — Visa/MasterCard/AMEX Card › iii) Cancellation Fee | c1: Rs. 2,000/-
4. p34 `alfalah_2026h2:p34:t0:r4` — Visa/MasterCard/AMEX Card › ii) Classic Card Annual Fees iii) Classic Supplementary Card Annual Fee iv) Visa Ultra Cash Back Credit Card (Issuance Fee) v) Visa Ultra Cash Back Credit Card (Annual Fee) vi) Visa Ultra Cash Back Credit Card Supplementary (Annual  …
5. p43 `alfalah_2026h2:p43:t0:r3.1` — Visa/MasterCard/AMEX Card › ii) Annual Fee | c1: Rs. 2,000/-
6. p43 `alfalah_2026h2:p43:t0:r3.0` — Visa/MasterCard/AMEX Card › i) Processing Fee | c1: Rs. 2,500/-

AI: align `4?` · changes `row_move N; cell_edit C label ?` · Platinum -> Classic wording; card lines reordered; '(New Acquisition)' qualifier dropped

your label:
- align: `4?`
- changes: `row_move N; cell_edit C label ?`

---

### alfalah_2026h1__2026h2 #32 · old row · p18
`alfalah_2026h1:p18:t0:r3.0`
> Imports › 5.c) SWIFT Messages i) Full Text of Letters of Credit | c1: Rs. 1,500/-

candidates in the new version:
1. p22 `alfalah_2026h2:p22:t0:r3` — Inland Letters of Credit › 5.c) Telex | c1: Rs. 500/- (full)
2. p22 `alfalah_2026h2:p22:t0:r0` — Inland Letters of Credit › note | note: 3. Purchase of Bills/Cheques etc. 3.a) i) Documentary Bills other than 0.45% minimum Rs. 200/- plus markup 52330 those drawn against Letter of Credit from the date of purchase to the date of payment and courier charges.  …
3. p16 `alfalah_2026h2:p16:t0:r3.1` — Imports › 5.c) SWIFT Messages ii) Brief Text of Letters of Credit | c1: Rs. 600/-
4. p16 `alfalah_2026h2:p16:t0:r3.0` — Imports › 5.c) SWIFT Messages i) Full Text of Letters of Credit | c1: Rs. 1,500/-
5. p16 `alfalah_2026h2:p16:t0:r3.2` — Imports › 5.c) SWIFT Messages iii) Brief Text/Fax amendment of LCs/cancellation | c1: Rs. 500/-
6. p16 `alfalah_2026h2:p16:t0:r0` — Imports › note | note: 3. Import Collection/Contract Bills 3.a) Handling Charges Rs. 1,250/- (flat) in addition to PL52314 correspondent charges as realised. Rs. 1800/- per case in addition to 3.b) Returned Unpaid 55517 correspondent bank charges + Courier Cha …

AI: align `4` · changes `none` · identical

your label:
- align: `4`
- changes: `none`

---

### alfalah_2026h1__2026h2 #33 · old row · p71
`alfalah_2026h1:p71:t0:r2`
> To qualify as a Premier customer you must maintain quarterly average balance as per the below mentioned grid: › Combination 1: Current Account & Bancassurance | minimum threshold: PKR 2 Million Current Account &

candidates in the new version:
1. p11 `alfalah_2026h2:p11:t1:r0` — Bank Alfalah Premier › Type | c1: Minimum Threshold
2. p67 `alfalah_2026h2:p67:t0:r0` — To qualify as a Premier customer you must maintain quarterly average balance as per the below mentioned grid: › Type | minimum threshold: Minimum Threshold
3. p67 `alfalah_2026h2:p67:t0:r1` — To qualify as a Premier customer you must maintain quarterly average balance as per the below mentioned grid: › Assets Under Management (AUM)* | minimum threshold: 150 Million AUM
4. p66 `alfalah_2026h2:p66:t0:r2` — To qualify as a Premier customer you must maintain quarterly average balance as per the below mentioned grid: › Premier Business | minimum threshold: Current Account : PKR 1.5 Million (Mandatory) with PKR 100 Million SME or Commercial or PKR 250 Million Trade  …
5. p66 `alfalah_2026h2:p66:t0:r1` — To qualify as a Premier customer you must maintain quarterly average balance as per the below mentioned grid: › Current Account Savings Account Combination 1: Current Account & Bancassurance Combination 2: Assets Under Management (AUM) Mortgage** Salary Credit …
6. p11 `alfalah_2026h2:p11:t1:r2` — Bank Alfalah Premier › Premier Business | c1: Current Account : PKR 1.5 Million (Mandatory) with PKR 100 Million SME or Commercial or PKR 250 Million Trade or Business Account (other than above) PKR 100 Million

AI: align `5` · changes `row_merge N` · new row merges the combinations; combinations merged into one row

your label:
- align: `5`
- changes: `row_merge N`

---

### alfalah_2026h1__2026h2 #34 · old row · p28
`alfalah_2026h1:p28:t0:r1`
> Advances/Finances › 2.i) — Business Commitment and — If a party fails to pass on committed credit line sanctioned in its favour, the bank reserves the right to recover compensatory commission (every time of renewal/extension) maximum at the rate of 1.00% to the extent of shortfall in business so committed to be routed through us or as per arrangement approved by the Credit and Business authorities. | c3: 52019

candidates in the new version:
1. p26 `alfalah_2026h2:p26:t0:r1` — Advance/Finances › 2.i) — Business Commitment and — If a party fails to pass on committed credit line sanctioned in its favour, the bank reserves the right to recover compensatory commission (every time of renewal/extension) maximum at the rate of 1.00% to the …
2. p33 `alfalah_2026h2:p33:t0:r2` — Advance/Finances › 1.f) Against Foreign Bank's Guarantees | c1: As approved by FID plus or as per arrangement approved by the Credit and Business authorities.
3. p26 `alfalah_2026h2:p26:t0:r0` — Advance/Finances › A. — Advances | c3: GL Account
4. p23 `alfalah_2026h2:p23:t0:r3` — Advances › i) C orporate Borrower | c1: Up to 0.01% of sanctioned amount or as per arrangement approved by the Bank's Competent Authority.
5. p24 `alfalah_2026h2:p24:t0:r0` — Advances › 1.d) Commitment Fee/Up-front Fee | c1: 0.50% - 1.00% (on sanction/renewal) or as per arrangement approved by the Credit and Business authorities (if mentioned in the approval/ sanction advice).
6. p33 `alfalah_2026h2:p33:t0:r1` — Advance/Finances › 1.e) Issued at other Bank's request in Pakistan | c1: As per arrangement approved by the Credit and Business authorities.

AI: align `1` · changes `none`

your label:
- align: `1`
- changes: `none`

---

### alfalah_2026h1__2026h2 #35 · new row · p68
`alfalah_2026h2:p68:t0:r2`
> Roshan Digital Account › Account Maintenance/ Minimum Balance Service Charges | c0: 2 | c2: Free | c3: Free

candidates in the old version:
1. p75 `alfalah_2026h1:p75:t0:r4` — Roshan Digital Account › SMS Alerts | c0: 28. | c2: Free | c3: Free
2. p75 `alfalah_2026h1:p75:t0:r5` — Roshan Digital Account › Alfa | c0: 29. | c2: Free | c3: Free
3. p74 `alfalah_2026h1:p74:t0:r2` — Roshan Digital Account › Account Maintenance/ Minimum Balance Service Charges | c0: 2 | c2: Free | c3: Free
4. p75 `alfalah_2026h1:p75:t0:r7` — Roshan Digital Account › E Statements | c0: 31. | c2: Free | c3: Free
5. p74 `alfalah_2026h1:p74:t0:r3` — Roshan Digital Account › Account Balance Inquiry | c0: 3 | c2: Free | c3: Free
6. p74 `alfalah_2026h1:p74:t0:r1` — Roshan Digital Account › Account Opening | c0: 1 | c2: Free | c3: Free

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### alfalah_2026h1__2026h2 #36 · new row · p46
`alfalah_2026h2:p46:t0:r10`
> (Laptop ﬁnancing & loans to Prospective oversees workers) › a) Fixed Fees | c1: NIL

candidates in the old version:
1. p52 `alfalah_2026h1:p52:t0:r13` — 3. Sale/Purchase of Securities › C. Sale/Purchase of Securities, and Safe Deposit Lockers › 4.a) Balance up to Rs. 1 million | c4: NIL
2. p40 `alfalah_2026h1:p40:t0:r10` — Consumer Banking › a) From Bank Alfalah's ATM | c1: NIL
3. p67 `alfalah_2026h1:p67:t0:r9` — Digital Banking › 7. Transfer from Mobile Acount to BAFL Mobile Account and any other Bank Alfalah Account. | c1: Free
4. p33 `alfalah_2026h1:p33:t0:r2.1` — Advances/Finances › iii) Late payment Charges | c2: ii) AFF (Financing Mode): Late Payment Charges to be charged as per SOC
5. p48 `alfalah_2026h1:p48:t0:r10` — Visa/MasterCard/AMEX Card › a) Fixed Fees | c1: NIL
6. p40 `alfalah_2026h1:p40:t0:r17` — Consumer Banking › a) From Bank Alfalah's ATM | c1: NIL

AI: align `5` · changes `none`

your label:
- align: `5`
- changes: `none`

---

### alfalah_2026h1__2026h2 #37 · new row · p30
`alfalah_2026h2:p30:t0:r7`
> Lease Finance (as per the arrangement with the customer) › C.2 Unsecured Lending/Clean Lending › ii) Late Payment Charges (LPCs) | c1: RF / Revolving Lines: Beyond 30 days grace period LPCs on account of periodical markup / principle amount up to Rs.5.00M: @Rs. 200/- per day till regularization. TF Lines: Markup @Rs. 0.82/- per Rs.1,000/- daily product basis on the overdue principal amount shall be charged. Note: i) 25% rebate in renewal fee shall be available where markup servicing & instalment …

candidates in the old version:
1. p32 `alfalah_2026h1:p32:t0:r1` — Lease Finance (as per the arrangement with the customer) › i) Processing Fee › ix) Late Payment Charges (LPCs) | c1: RF / Revolving Lines: Beyond 30 days grace period, LPCs (except PDDC) on account of periodical markup / principle amount of RF Lines: i) For av …
2. p32 `alfalah_2026h1:p32:t0:r7` — Lease Finance (as per the arrangement with the customer) › C.2 Unsecured Lending/Clean Lending › ii) Late Payment Charges (LPCs) | c1: RF / Revolving Lines: Beyond 30 days grace period LPCs on account of periodical markup / principle amount up to Rs.5.00M: @Rs …
3. p31 `alfalah_2026h1:p31:t0:r6` — Lease Finance (as per the arrangement with the customer) › vi) Cheque Return Charges | c1: Rs. 250/- per cheque
4. p31 `alfalah_2026h1:p31:t0:r11` — Lease Finance (as per the arrangement with the customer) › i) Processing Fee › ii) Project Examination Fee | c1: Maximum 0.5% of the project facility approved.
5. p30 `alfalah_2026h1:p30:t0:r2` — Advances/Finances › 2- Late Payment Charges | c1: 0.1% per day of the overdue Instalment.
6. p31 `alfalah_2026h1:p31:t0:r5` — Lease Finance (as per the arrangement with the customer) › v) Additional Lease Rentals | c1: 0.1% per day of the overdue rental principal amount.

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### alfalah_2026h1__2026h2 #38 · new row · p61
`alfalah_2026h2:p61:t0:r22.0`
> Digital Banking › 3. SMS Pull Banking Service* (a) Account Based Subscribers | c1: PKR 60/- per month

candidates in the old version:
1. p67 `alfalah_2026h1:p67:t0:r5.1` — Digital Banking › 3. SMS Pull Banking Service* (b) Credit Card Based Subscribers | c1: PKR 60/- per month
2. p67 `alfalah_2026h1:p67:t0:r5.0` — Digital Banking › 3. SMS Pull Banking Service* (a) Account Based Subscribers | c1: PKR 60/- per month
3. p60 `alfalah_2026h1:p60:t0:r1` — Miscellaneous Charges › 23. Freelancer Digital Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: Rs. 22.5/- per leaf Classic Debit Card - PKR 3,500/- Gold Debit Card - PKR  …
4. p59 `alfalah_2026h1:p59:t0:r4` — Miscellaneous Charges › 21. Asaan Digital Account Cheque Book ATM/ Debit Card (Issuance and Annual Fee) Internet Banking ADC SMS Alerts Alfa Online Transactions E Statements | c1: Rs. 22.5/- per leaf Classic Debit Card - PKR 3,500/- Gold Debit Card - PKR 5,000 …
5. p39 `alfalah_2026h1:p39:t0:r1` — Visa/MasterCard/AMEX Card › i) Service Fee ii) Late Fee iii) Cash Withdrawal Fee: (a) Cash Advance Fee (b) Acquiring Bank Charges iv) Cheque/Cash Pickup Fee v) Over-limit Fee vi) Card Replacement Fee vii) Cheque Return Charges/Rejected Autopay Service Fee viii …
6. p43 `alfalah_2026h1:p43:t0:r0` — Visa/MasterCard/AMEX Card › xviii) Balance Enquiry: a) From Bank Alfalah's ATM without receipt b) From Non Bank Alfalah ATM without receipt c) From International ATMs (Visa member banks) d) Paper Receipt Printing Fee xix) Foreign Transactions xx) Arbitration C …

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

### alfalah_2026h1__2026h2 #39 · new row · p25
`alfalah_2026h2:p25:t0:r3`
> Advances › ii) Penalty for late payment of markup | c1: Fifteen days beyond the due date are given to service markup. Should the markup not been serviced within those ¬fifteen days, then penalties as given are to be charged at the at rate indicated on a per day basis for the entire period beyond the grace period during which the markup has not been serviced. This period will not include the -fifteen day permissible as grace period. (e.g. in case markup is recovered on 16th Day, no LPC would be a …

candidates in the old version:
1. p29 `alfalah_2026h1:p29:t0:r18` — Advances/Finances › iii) Late Payment Charges | c2: Rs. 50/- per day to be recovered from 16th day after due date. | c3: 52042
2. p29 `alfalah_2026h1:p29:t0:r25` — Advances/Finances › iv) Late Payment Charges | c2: Rs. 200/- per day after 5 days of becoming due.
3. p30 `alfalah_2026h1:p30:t0:r2` — Advances/Finances › 2- Late Payment Charges | c1: 0.1% per day of the overdue Instalment.
4. p29 `alfalah_2026h1:p29:t0:r13` — Advances/Finances › iii) Late Payment Charges | c2: Rs. 200/- per day after 15 days of becoming due. | c3: 55568
5. p33 `alfalah_2026h1:p33:t0:r2.1` — Advances/Finances › iii) Late payment Charges | c2: ii) AFF (Financing Mode): Late Payment Charges to be charged as per SOC
6. p27 `alfalah_2026h1:p27:t0:r3` — Advances › ii) Penalty for late payment of markup | c1: Fifteen days beyond the due date are given to service markup. Should the markup not been serviced within those ¬fifteen days, then penalties as given are to be charged at the at rate indicated on a per da …

AI: align `6` · changes `none` · identical

your label:
- align: `6`
- changes: `none`

---

### alfalah_2026h1__2026h2 #40 · new row · p59
`alfalah_2026h2:p59:t0:r17`
> Digital Banking › iii) Disbursement Fee/Service Fee* | c1: Up to Rs. 100/- per disbursement or 1.5% of the disbursed amount

candidates in the old version:
1. p32 `alfalah_2026h1:p32:t0:r1` — Lease Finance (as per the arrangement with the customer) › i) Processing Fee › ix) Late Payment Charges (LPCs) | c1: RF / Revolving Lines: Beyond 30 days grace period, LPCs (except PDDC) on account of periodical markup / principle amount of RF Lines: i) For av …
2. p43 `alfalah_2026h1:p43:t0:r0` — Visa/MasterCard/AMEX Card › xviii) Balance Enquiry: a) From Bank Alfalah's ATM without receipt b) From Non Bank Alfalah ATM without receipt c) From International ATMs (Visa member banks) d) Paper Receipt Printing Fee xix) Foreign Transactions xx) Arbitration C …
3. p39 `alfalah_2026h1:p39:t0:r1` — Visa/MasterCard/AMEX Card › i) Service Fee ii) Late Fee iii) Cash Withdrawal Fee: (a) Cash Advance Fee (b) Acquiring Bank Charges iv) Cheque/Cash Pickup Fee v) Over-limit Fee vi) Card Replacement Fee vii) Cheque Return Charges/Rejected Autopay Service Fee viii …
4. p65 `alfalah_2026h1:p65:t0:r17` — Digital Banking › 2. UnionPay Chip Card › iii) Disbursement Fee/Service Fee* | note fees will be applicable on all branchless banking carded wallet products#1: Up to Rs. 100/- per disbursement or 1.5% of the disbursed amount
5. p65 `alfalah_2026h1:p65:t0:r3` — Digital Banking › 2. UnionPay Chip Card › iii) Disbursement Fee/Service Fee* | note fees will be applicable on all branchless banking carded wallet products#1: Up to Rs. 100/- per disbursement or 1.5% of the disbursed amount
6. p47 `alfalah_2026h1:p47:t0:r1` — Visa/MasterCard/AMEX Card › i) Processing Fee Processing Fee (local salaried) Processing Fee (self-employed/businessperson) Processing Fee (expatriate customer) Processing Fee (Bank Alfalah Green Energy / Home Solar Financing) For All Customers and Amounts Low …

AI: align `4?` · changes `none` · 4 and 5 identical

your label:
- align: `4?`
- changes: `none`

---

### alfalah_2026h1__2026h2 #41 · new row · p24
`alfalah_2026h2:p24:t0:r0`
> Advances › 1.d) Commitment Fee/Up-front Fee | c1: 0.50% - 1.00% (on sanction/renewal) or as per arrangement approved by the Credit and Business authorities (if mentioned in the approval/ sanction advice).

candidates in the old version:
1. p16 `alfalah_2026h1:p16:t0:r1` — Imports › 1.a) i) Cash Letter of Credit Based on volumes during a calendar year/currency of limit(s) and arrangement with customer/group including allied accounts. In case of revolving LCs, LC, commission should be charged on each shipment | c1: Volume < 10 M  …
2. p28 `alfalah_2026h1:p28:t0:r1` — Advances/Finances › 2.i) — Business Commitment and — If a party fails to pass on committed credit line sanctioned in its favour, the bank reserves the right to recover compensatory commission (every time of renewal/extension) maximum at the rate of 1.00% to th …
3. p26 `alfalah_2026h1:p26:t0:r0` — Advances › 1.d) Commitment Fee/Up-front Fee | c1: 0.50% - 1.00% (on sanction/renewal) or as per arrangement approved by the Credit and Business authorities (if mentioned in the approval/ sanction advice).
4. p35 `alfalah_2026h1:p35:t0:r1` — Advances/Finances › 1.e) Issued at other Bank's request in Pakistan | c1: As per arrangement approved by the Credit and Business authorities.
5. p35 `alfalah_2026h1:p35:t0:r0` — Advances/Finances › 1.d) Other Guarantees | c1: Annual Volume Pricing Up to Rs. 50M 0.40% UptoRs. 150M min0.35% UptoRs. 300M min0.30% Minimum Rs. 1,500/- The above relaxations from 0.40% shall be allowed or as per arrangement approved by the Credit and Busines …
6. p16 `alfalah_2026h1:p16:t0:r0` — Imports › note | note: 1. Letter of Credit Commission 1.a) i) Cash Letter of Credit Based on volumes during a calendar Volume < 10 M 52305 year/currency of limit(s) and 1st Quarter-0.4% Subsequent Quarter-0.25% arrangement with customer/group Volume 10 M-100 M …

AI: align `3` · changes `none` · identical

your label:
- align: `3`
- changes: `none`

---

### alfalah_2026h1__2026h2 #42 · new row · p58
`alfalah_2026h2:p58:t0:r1`
> Digital Banking › vi) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM c) From CUP member bank International ATM | c1: NIL PKR 9.34/- per enquiry (including receipt charges) PKR 100/- per enquiry

candidates in the old version:
1. p65 `alfalah_2026h1:p65:t0:r20` — Digital Banking › 2. UnionPay Chip Card › vi) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM c) From CUP member bank International ATM** | note fees will be applicable on all branchless banking carded wallet products#1: NIL PKR 9.34/ …
2. p65 `alfalah_2026h1:p65:t0:r6` — Digital Banking › 2. UnionPay Chip Card › vi) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM c) From CUP member bank International ATM** | note fees will be applicable on all branchless banking carded wallet products#1: NIL PKR 9.34/ …
3. p62 `alfalah_2026h1:p62:t0:r19` — Digital Banking › 2. UnionPay Chip Card › vi) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM c) From CUP member bank International ATM | note fees will be applicable on all branchless banking carded wallet products#1: NIL PKR 9.34/-  …
4. p10 `alfalah_2026h1:p10:t0:r16` — Digital Banking › v) Balance Enquiry b) From 1-Link member bank ATM | c1: PKR 9.34/- per enquiry (including receipt charges)
5. p64 `alfalah_2026h1:p64:t0:r1` — Digital Banking › 2. UnionPay Chip Card › vi) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM c) From CUP member bank International ATM | note fees will be applicable on all branchless banking carded wallet products#1: NIL PKR 9.34/-  …
6. p10 `alfalah_2026h1:p10:t0:r18` — Digital Banking › v) Cash Withdrawal b) From 1-Link member bank ATM vi) Balance Enquiry a) From Bank Alfalah's ATM b) From 1-Link member bank ATM | c1: Rs. 35/- per transaction NIL PKR 9.34/- per enquiry (including receipt charges)

AI: align `5?` · changes `none`

your label:
- align: `5?`
- changes: `none`

---

### alfalah_2026h1__2026h2 #43 · new row · p61
`alfalah_2026h2:p61:t0:r15`
> Digital Banking › ii) Processing Fee* | c1: 6 Months Tenor: Up to 15% of Loan Value; 12 Months Tenor: Up to 30% of Loan Value

candidates in the old version:
1. p60 `alfalah_2026h1:p60:t0:r2` — Miscellaneous Charges › 24. Bank Alfalah Kashtkaar Current Account Cheque Book Debit Card Alfa Internet Banking E-Statements Online Transactions For PKR Current Accounts Loans | c1: First Cheque Book Free (25 leaves) Free Issuance of PayPak Debit Card Free Fre …
2. p44 `alfalah_2026h1:p44:t0:r5` — Visa/MasterCard/AMEX Card › i) Processing Fee + Tax / Duties ii) Annual Fee iii) Late Payment Charges iv) Enhancement Fee + Tax / Duties v) Debit Card Charges | c1: Loan amount up to 1 million: Rs. 4,300/- Loan amount greater than 1 million: Rs. 6,500/- Loan a …
3. p66 `alfalah_2026h1:p66:t0:r23` — Digital Banking › 2. UnionPay Chip Card › ii) Processing Fee* | note fees will be applicable on all branchless banking carded wallet products#1: 6 Months Tenor: Up to 15% of Loan Value; 12 Months Tenor: Up to 30% of Loan Value
4. p69 `alfalah_2026h1:p69:t0:r4` — Digital Banking › v. Wallet to CNIC › M - Over Draft › Processing Charges | c2: Rs. 1200/-
5. p47 `alfalah_2026h1:p47:t0:r1` — Visa/MasterCard/AMEX Card › i) Processing Fee Processing Fee (local salaried) Processing Fee (self-employed/businessperson) Processing Fee (expatriate customer) Processing Fee (Bank Alfalah Green Energy / Home Solar Financing) For All Customers and Amounts Low …
6. p44 `alfalah_2026h1:p44:t0:r1` — Visa/MasterCard/AMEX Card › i) Processing Fee + Tax / Duties ii) Late Payment Fee iii) Early Settlement Penalty iv) Balloon/Partial Payments v) Cheque Return Charges vi) Pay Order Reissuance vii) Enhancement Fee + Tax / Duties viii) Litigation Charges ix) Cheq …

AI: align `3` · changes `none`

your label:
- align: `3`
- changes: `none`

---

### alfalah_2026h1__2026h2 #44 · new row · p51
`alfalah_2026h2:p51:t0:r14`
> General Banking › i) Local — Bill — Collection (OBC) | c10: Rs. 600/- flat on bill less than USD 10,000. Rs. 1,000/- flat on bill equivalent of USD 10,000 and above. No courier charges for cheques sent on collection to banks situated in

candidates in the old version:
1. p23 `alfalah_2026h1:p23:t0:r35` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.b) Clean (including cheques) | c1: USD 10,000 and above. No courier charges for cheques sent on collection to banks situated in same tehsil.
2. p23 `alfalah_2026h1:p23:t0:r1` — C. Foreign Bills Purchased/Collection › 1.b) FCY Cheques/Drafts/TCs sent on collection equivalent FCY). | c1: US$ 25 plus actual courier charges, (correspondent bank charges will be extra-if any, FCY Cheques drawn on foreign Banks should be ≥ US$ 1,000/- or
3. p23 `alfalah_2026h1:p23:t0:r34` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.b) Clean (including cheques) | c1: 10,000/- Rs. 1,000/- flat on bill equivalent of
4. p20 `alfalah_2026h1:p20:t0:r0` — Exports › note | note: 1. Letter of Credit 1.a) i. Advising our customer Rs. 2,500/- (flat) 52316 ii. Advising other customer Rs. 3,500/- (flat) iii. Advising Inland Letter of Credit Rs. 2,000/- (flat) 1.b) Amendment Amendment Advising for customers 52316 Rs.  …
5. p23 `alfalah_2026h1:p23:t0:r33` — C. Foreign Bills Purchased/Collection › D. Inland Letters of Credit › 2.b) Clean (including cheques) | c1: Rs. 500/- flat on bill less than USD
6. p53 `alfalah_2026h1:p53:t0:r0` — D. Miscellaneous Charges › note | note: 2. Statements/Advices 2.a) Statement of Account on request Rs. 35/- per statement 55532 (including duplicate) (inclusive of FED/Sales Tax) Statement of Account for closed Rs. 10/- per page with a maximum 55532 accounts a …

AI: align `g 5,3,1` · changes `5: row_merge N; cell_edit V c1 | 3: row_merge N | 1: row_merge N` · old clean-bill row was cut in three; 500 -> 600; clean bill < USD 10,000: 500 -> 600

your label:
- align: `g 5,3,1`
- changes: `5: row_merge N; cell_edit V c1 | 3: row_merge N | 1: row_merge N`

---

### alfalah_2026h1__2026h2 #45 · new row · p19
`alfalah_2026h2:p19:t0:r1`
> Exports › 4.f) Export development surcharge - Handling Fee | c1: Rs. 80/- (subject to change by EPB)

candidates in the old version:
1. p20 `alfalah_2026h1:p20:t0:r0` — Exports › note | note: 1. Letter of Credit 1.a) i. Advising our customer Rs. 2,500/- (flat) 52316 ii. Advising other customer Rs. 3,500/- (flat) iii. Advising Inland Letter of Credit Rs. 2,000/- (flat) 1.b) Amendment Amendment Advising for customers 52316 Rs.  …
2. p21 `alfalah_2026h1:p21:t0:r2` — Exports › 4.g) Late realisation negotiation (Sight) handling fee | c1: If proceeds not realized within due date, then Mark-up @ Rs.0.50/- per 1000/- is to be charged for any delayed period or arrangement approved by the Credit and Business authorities.
3. p21 `alfalah_2026h1:p21:t0:r12` — Exports › 4.q) Handling of ERS Application | c1: Rs. 900/-
4. p21 `alfalah_2026h1:p21:t0:r10` — Exports › 4.o) Export Proceed Transfer | c1: 0.1% or Rs. 1,350/-, whichever is lower
5. p21 `alfalah_2026h1:p21:t0:r0` — Exports › 4.e) Handling fee for freight subsidy cases | c1: Rs.245/-
6. p21 `alfalah_2026h1:p21:t0:r1` — Exports › 4.f) Export development surcharge | c1: Rs. 80/- (subject to change by EPB)

AI: align `6` · changes `row_rename N ?` · 'Export development surcharge' -> '... - Handling Fee'

your label:
- align: `6`
- changes: `row_rename N ?`

---

### alfalah_2026h1__2026h2 #46 · new row · p3
`alfalah_2026h2:p3:t1:r0`
> Visa/MasterCard/AMEX Card › note | note: 1. Credit Card Operations ii) Classic Card Annual Fees Rs. 7,000/- iii) Classic Supplementary Card Annual Fee Rs. 3,500/- iv) Visa Ultra Cash Back Credit Card (Issuance Fee) Rs. 11,000/- v) Visa Ultra Cash Back Credit Card (Annual Fee) Rs. 11,000/- vi) Visa Ultra Cash Back Credit Card Rs. 5,500/- Supplementary (Annual Fee) vii) Gold Card Annual Fee Rs. 14,000/- viii)Gold Supplementary Card Annual Fee Rs. 7,000/- ix) Platinum Card Annual Fee Rs. 23,000/- x …

candidates in the old version:
1. p48 `alfalah_2026h1:p48:t0:r10` — Visa/MasterCard/AMEX Card › a) Fixed Fees | c1: NIL
2. p45 `alfalah_2026h1:p45:t0:r3.1` — Visa/MasterCard/AMEX Card › ii) Annual Fee | c1: Rs. 2,000/-
3. p36 `alfalah_2026h1:p36:t0:r0` — Visa/MasterCard/AMEX Card › note | note: 1. Credit Card Operations i) Service Fee Visa Classic Credit Card 3.83% per month (46% Annual Percentage Rate) on Cash Advance 3.83% per month (46% Annual Percentage Rate) on Retail Transactions All Other Cards Includin …
4. p45 `alfalah_2026h1:p45:t0:r3.0` — Visa/MasterCard/AMEX Card › i) Processing Fee | c1: Rs. 2,500/-
5. p36 `alfalah_2026h1:p36:t0:r4` — Visa/MasterCard/AMEX Card › ii) Platinum Card Annual Fee (New Acquisition) iii) Platinum Supplementary Card Annual Fee (New Acquisition) iv) Visa Ultra Cash Back Credit Card (Issuance Fee) v) Visa Ultra Cash Back Credit Card (Annual Fee) vi) Visa Ultra Cash Ba …
6. p45 `alfalah_2026h1:p45:t0:r3.2` — Visa/MasterCard/AMEX Card › iii) Cancellation Fee | c1: Rs. 2,000/-

AI: align `a` · changes `row_add N` · new revision-summary note; revision-summary note

your label:
- align: `a`
- changes: `row_add N`

---

### alfalah_2026h1__2026h2 #47 · new row · p59
`alfalah_2026h2:p59:t0:r9`
> Digital Banking › ix) IBFT Sending | c1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly limit or for amount exceeding aggregate of monthly PKR 25,000/-; 0.1 % of the transaction amount or PKR 200/- (whichever is lower) will be charged.

candidates in the old version:
1. p66 `alfalah_2026h1:p66:t0:r1` — Digital Banking › 2. UnionPay Chip Card › ix) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly l …
2. p65 `alfalah_2026h1:p65:t0:r9` — Digital Banking › 2. UnionPay Chip Card › ix) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly l …
3. p63 `alfalah_2026h1:p63:t0:r13` — Digital Banking › 1. PayPak Chip Card › vii) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly li …
4. p64 `alfalah_2026h1:p64:t0:r4` — Digital Banking › 2. UnionPay Chip Card › ix) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly l …
5. p62 `alfalah_2026h1:p62:t0:r9` — Digital Banking › 1. PayPak Chip Card › vii) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly li …
6. p63 `alfalah_2026h1:p63:t0:r2` — Digital Banking › 2. UnionPay Chip Card › ix) IBFT Sending | note fees will be applicable on all branchless banking carded wallet products#1: Free up to minimum aggregate sending limit of PKR 25,000/- per month per account/wallet. After exhaustion of monthly l …

AI: align `2?` · changes `none`

your label:
- align: `2?`
- changes: `none`

---

### alfalah_2026h1__2026h2 #48 · new row · p31
`alfalah_2026h2:p31:t0:r9`
> Advance/Finances › D. Other Advances › ii) Bank Alfalah Green Energy a) Processing Fee (Up-front with LAF) b) Late Payment Charges | c2: a) New facility/Enhancement/Renewal with Enhancement 0.2% of loan amount or Rs. 5,000/-, whichever is higher b) Markup@Rs. 0.82/- per 1,000/- daily products on the overdue principal amount shall be charged.

candidates in the old version:
1. p33 `alfalah_2026h1:p33:t0:r10` — Advances/Finances › D. Other Advances › iii) SBP Refinance Schemes a) Processing Fee (Up-front with LAF) a) Late Payment Charges | c2: a) New facility/Enhancement/Renewal with Enhancement 0.2% of loan amount or Rs. 5,000/-, whichever is higher b) Existing appl …
2. p33 `alfalah_2026h1:p33:t0:r6` — Advances/Finances › ii) Other Charges Late payment charges | c1: STF/Medium/Long Term Finance: Penal markup @ Rs. 0.82/- per 1,000/- daily products on the overdue principal amount shall be charged
3. p29 `alfalah_2026h1:p29:t0:r16` — Advances/Finances › i) Processing Charges | c2: Rs. 2,000/- | c3: 52041
4. p29 `alfalah_2026h1:p29:t0:r17` — Advances/Finances › ii) Renewal/Enhancement Charges | c2: Rs. 1,000/- | c3: 52041
5. p33 `alfalah_2026h1:p33:t0:r9` — Advances/Finances › D. Other Advances › ii) Bank Alfalah Green Energy a) Processing Fee (Up-front with LAF) b) Late Payment Charges | c2: a) New facility/Enhancement/Renewal with Enhancement 0.2% of loan amount or Rs. 5,000/-, whichever is higher b) Markup@Rs. …
6. p34 `alfalah_2026h1:p34:t0:r0` — Advances/Finances › iv) SME ASAAN Finance Scheme a) Processing Fee (Up-front with LAF) b) Late Payment Charges | c1: a) New facility: Up to Rs. 5.00M 0.25% of facility amount or Rs. 10,000/- whichever is higher Above Rs. 5.00M up to Rs. 10M 0.20% of facility a …

AI: align `5` · changes `none`

your label:
- align: `5`
- changes: `none`

---

### alfalah_2026h1__2026h2 #49 · new row · p49
`alfalah_2026h2:p49:t0:r8`
> and Cheque Purchase › B. Remittances (Domestic) › 1.e) Locker Facility for staff of Bank Alfalah Ltd. | c1: Staff will be allowed one locker free of key deposit while rent will be 50% of the prescribed rate. Late payment fees will, however, be charged at regular rates.

candidates in the old version:
1. p51 `alfalah_2026h1:p51:t0:r9` — and Safe Deposit Lockers › 1.e) Locker Facility for staff of Bank Alfalah Ltd. | c1: Staff will be allowed one locker free of key deposit while rent will be 50% of the prescribed rate. Late payment fees will, however, be charged at regular rates.
2. p50 `alfalah_2026h1:p50:t0:r10.5` — and Cheque Purchase › B. Remittances (Domestic) › 1.e) Issuance of Drafts, MTs and TTs iv) From Rs. 1,000,001/- to Rs. 2,000,000/- v) Over Rs. 2,000,000/- | c1: Rs. 1,000/-
3. p47 `alfalah_2026h1:p47:t0:r1` — Visa/MasterCard/AMEX Card › i) Processing Fee Processing Fee (local salaried) Processing Fee (self-employed/businessperson) Processing Fee (expatriate customer) Processing Fee (Bank Alfalah Green Energy / Home Solar Financing) For All Customers and Amounts Low …
4. p50 `alfalah_2026h1:p50:t0:r9` — and Cheque Purchase › B. Remittances (Domestic) › 1.d) Issuance/Duplicate of CDR Cancellation/Stop Payment | c1: NIL NIL
5. p50 `alfalah_2026h1:p50:t0:r8` — and Cheque Purchase › B. Remittances (Domestic) › 1.c) Issuance of Duplicate Bankers Cheque*** | c1: Rs. 375/- (flat)
6. p57 `alfalah_2026h1:p57:t0:r0` — Miscellaneous Charges › 13. Bank Alfalah At Work-Payroll Accounts* | c1: - No initial Deposit and Minimum Balance Requirement - Free Cheque Books - Free Debit Cards** - Free Banker's Cheque - Free Stop Payment of Cheques - Free Bank Statements and Certificates …

AI: align `1` · changes `none`

your label:
- align: `1`
- changes: `none`

---

### alfalah_2026h1__2026h2 #50 · new row · p24
`alfalah_2026h2:p24:t0:r1`
> Advances › 1.e) Legal & Administration Fee (where legal advise is obtained) | c1: As per actual

candidates in the old version:
1. p26 `alfalah_2026h1:p26:t1:r0` — 2. Charges for Advances Against Pledge/Hypothecation › 2.a) Godown Rent | c1: As per actual
2. p26 `alfalah_2026h1:p26:t0:r1` — Advances › 1.e) Legal & Administration Fee (where legal advise is obtained) | c1: As per actual
3. p26 `alfalah_2026h1:p26:t1:r2` — 2. Charges for Advances Against Pledge/Hypothecation › 2.c) i) Godown inspection charges when inspection is carried out by Bank’s staff • Within municipality limits or within a radius of 10 km from Branch • Outside municipality limits ii) Godown inspection cha …
4. p47 `alfalah_2026h1:p47:t0:r1` — Visa/MasterCard/AMEX Card › i) Processing Fee Processing Fee (local salaried) Processing Fee (self-employed/businessperson) Processing Fee (expatriate customer) Processing Fee (Bank Alfalah Green Energy / Home Solar Financing) For All Customers and Amounts Low …
5. p30 `alfalah_2026h1:p30:t0:r0` — Advances/Finances › note | note: 8. Bank Alfalah Bill and Cash Processing Fee (Up-front with LAF) New facility/enhancement/renewal 55595 with enhancement Up to Rs. 4.999M - Up to 0.2% or a minimum of PKR 5,000 From Rs. 5M to Rs. 9.999M - Up to 0.2% or a minimu …
6. p30 `alfalah_2026h1:p30:t0:r6` — Advances/Finances › 6- Legal Documentation Charges | c1: At actual

AI: align `2` · changes `none` · identical

your label:
- align: `2`
- changes: `none`

---

## nbp_2026h1__2026h2

### nbp_2026h1__2026h2 #1 · old row · p20
`nbp_2026h1:p20:t1:r5`
> January to June 2026 › Mailing charges for Cheque Book Actual. › A number of Commercial Organizations (other than Govt.and Semi Govt. and Autonomous Bodies) disburse salary to their employees through our branches. Where such organizations do not maintain sufficient funds or route sufficient business through our bank to justify workload ofsalary disbursement, bank is justified to claim charges from them for the additional workload.We can not charge individual accounts under Prudential Regulations …

candidates in the new version:
1. p20 `nbp_2026h2:p20:t1:r1` — July te December 2026 › Mailing charges for Cheque Book | c2: Actual.
2. p13 `nbp_2026h2:p13:t0:r3` — July to December 2026 › The above charges is in addition to brokerage. | c0: Note
3. p5 `nbp_2026h2:p5:t0:r13` — Sogn : › Charges from employer on Salary Disbursement Services | c0: 17.16 | c2: | 14
4. p18 `nbp_2026h2:p18:t1:r2` — Jarl: (S174 › BANK CHARGES FOR GOVERNMENT BUSINESS. | c0: 16
5. p20 `nbp_2026h2:p20:t1:r5` — July te December 2026 › A number of Commercial Organizations (other than Govt.and Semi-Govt. and Autonomous Bodies) disburse salary to their employees through our branches. Where such organizations do not maintain sufficient funds or route sufficient business  …
6. p4 `nbp_2026h2:p4:t1:r29` — DOMESTIC BANKING › BANK CHARGES FOR GOVERNMENT BUSINESS. — | 12 | c0: 16

AI: align `5` · changes `none`

your label:
- align: `5`
- changes: `none`

---

### nbp_2026h1__2026h2 #2 · old row · p15
`nbp_2026h1:p15:t1:r38`
> January to June 2026 › Fees on diffident stages may vary rom region to region › Services Charges | ii: 12.4

candidates in the new version:
1. p16 `nbp_2026h2:p16:t0:r24` — July to December 2026 › note | note: Fees on different stages may vary from region to region. All stamp duties, legal charges, documentation, government duties, levies and other applicable charges
2. p20 `nbp_2026h2:p20:t1:r4` — July te December 2026 › Charges from employer on Salary Disbursement Services. | c0: 17.16 | c2: as per arrangements
3. p4 `nbp_2026h2:p4:t1:r12` — DOMESTIC BANKING › Services Charges — 10 | c0: 12.4
4. p16 `nbp_2026h2:p16:t0:r5` — July to December 2026 › Fees on diffrent stages may vary from region to region All Stamp Duties, Legal Charges, Documentation, Govt. Duties, Levies and other applicable charges and duties shall be borne by the customer. | c0: Note
5. p5 `nbp_2026h2:p5:t0:r13` — Sogn : › Charges from employer on Salary Disbursement Services | c0: 17.16 | c2: | 14
6. p16 `nbp_2026h2:p16:t0:r7` — July to December 2026 › Services Charges | c0: | 12.4

AI: align `6` · changes `none`

your label:
- align: `6`
- changes: `none`

---

### nbp_2026h1__2026h2 #3 · old row · p23
`nbp_2026h1:p23:t1:r25`
> January to June 2026 › To 19.1.2 › 15,000,001 — 30,000,000 9,000 | rati: or 0.055o0

candidates in the new version:
1. p15 `nbp_2026h2:p15:t0:r14` — rey › 11.4 | c0: (O)NBP Rs. 20,000/2% ふ-15# -10,000 -/10 -/20,000/10,001 心-/20 253-120.000 点
2. p21 `nbp_2026h2:p21:t1:r24` — July to December 2026 › 17.28 › | n | c0: 30 | c1: 13,00010,001
3. p21 `nbp_2026h2:p21:t1:r25` — July to December 2026 › 17.28 › | | 0 p | c0: [ #352 #418 | c1: 16,00013,001 20,00016,001
4. p21 `nbp_2026h2:p21:t0:r23` — July to December 2026 › 1 — From 6,001 To 8,000 | c2: Rs. 220
5. p23 `nbp_2026h2:p23:t0:r13` — rary › 19 19.1 "Commercial & SME" Processing Charges Fresh, Renewals, Enhancements Proposals › 19.1.2 — From To Min. Rate 1 15,000,000 2,500 or 0.060% 15,000,001 30,000,000 9,000 or 0.055% 30,000,001 45,000,000 16,500 or 0.050% 45,000,001 60,000,000 22,500 or  …
6. p21 `nbp_2026h2:p21:t1:r28` — July to December 2026 › 17.28 › | | r | c0: [ | #552 | c1: 30,00025,001

AI: align `5` · changes `row_merge N` · b; new row merges the whole slab table; slab rows merged into one table row

your label:
- align: `5`
- changes: `row_merge N`

---

### nbp_2026h1__2026h2 #4 · old row · p3
`nbp_2026h1:p3:t1:r20`
> DOMESTIC BANKING › J"~¢¢'lr | 3: 3 | id: 5.4

candidates in the new version:
1. p3 `nbp_2026h2:p3:t1:r0` — DOMESTIC BANKING | c0: 3
2. p3 `nbp_2026h2:p3:t0:r19` — DOMESTIC BANKING › Sight Bills | c0: 5.4 | c2: | 3
3. p3 `nbp_2026h2:p3:t1:r20` — DOMESTIC BANKING › I | c0: 3 | c2: 5.4
4. p3 `nbp_2026h2:p3:t1:r1` — DOMESTIC BANKING | c0: 1 | c2: 1
5. p3 `nbp_2026h2:p3:t1:r21` — DOMESTIC BANKING › 13 | c0: 4 | c2: 5.5
6. p3 `nbp_2026h2:p3:t1:r16` — DOMESTIC BANKING › 次 | c0: 2 | c2: 5

AI: align `2` · changes `none` · b; index row 5.4; index row

your label:
- align: `2`
- changes: `none`

---

### nbp_2026h1__2026h2 #5 · old row · p12
`nbp_2026h1:p12:t1:r0`
> January to June 2026 › To arrange lien on securities issued by other Institutions | c0: (d) | c2: Rs.500/- per trip.

candidates in the new version:
1. p13 `nbp_2026h2:p13:t0:r8` — July to December 2026 › Withdrawal fee on Government Securities. | c0: 9.4 | c2: Rs.10/- per scrip
2. p12 `nbp_2026h2:p12:t0:r0` — rer › Rs.500/- per trip. — To arrange lien on securities issued by other Institutions | c2: (d)
3. p12 `nbp_2026h2:p12:t1:r1` — (©) Haron Bank of Fakes › (d) — To arrange lien on securities issued by other Institutions | july to december 2026#2: Rs.500/- per trip.
4. p12 `nbp_2026h2:p12:t0:r1` — rer › Rs.500/- per trip. — To arrange lien on securities issued by other Institutions ngini 3 bi wg inp ew | EC er a cfd fend" | | c2: 7 (i) (ii)
5. p12 `nbp_2026h2:p12:t1:r14` — (©) Haron Bank of Fakes › 7 GODOWN CHARGES › 7.5 — | Marking of lien on Securities issued by NBP for other banks | july to december 2026#2: Rs.550/- (Flat) per customer
6. p19 `nbp_2026h2:p19:t0:r6` — July to December 2026 › Local Currency (LCY) | c0: 1] | c2: LCY A/c Rs. 500/- + FED Per Instructions

AI: align `3` · changes `none`

your label:
- align: `3`
- changes: `none`

---

### nbp_2026h1__2026h2 #6 · old row · p13
`nbp_2026h1:p13:t0:r7`
> January to June 2026 › Withdrawal fee on shares and securities held in Safe custody (to be recovered at the time of withdrawal.) | c0: 9.3 | c2: a. 0.2500 upto Rs.10,000/ of the paid up or face value, Minlmum Rs.50/ b. 0. 125% on amount exceeding Rs.10,000/

candidates in the new version:
1. p13 `nbp_2026h2:p13:t0:r8` — July to December 2026 › Withdrawal fee on Government Securities. | c0: 9.4 | c2: Rs.10/- per scrip
2. p13 `nbp_2026h2:p13:t0:r1` — July to December 2026 › | Sale and purchase of shares and Securities | c0: 9.1 | c2: a. Rs.0.50% upto Rs.10,000/- of purchase price or cost thereof Minimum Rs.50/- b. Rs.0.10% on amount exceeding Rs.10,000/- - Minimum Rs.75/
3. p3 `nbp_2026h2:p3:t0:r35` — DOMESTIC BANKING › Shares & Securities held in safe custody | c0: 9.2 | c2: 7
4. p13 `nbp_2026h2:p13:t0:r7` — July to December 2026 › | Withdrawal fee on shares and securities held in Safe custody (to be recovered at the time of withdrawal.) | c0: | 9.3 | c2: a. 0.25% upto Rs.10,000/- of the paid up or face value, Minimum Rs.50/- b. 0.125% on amount exceeding Rs.10,00 …
5. p13 `nbp_2026h2:p13:t0:r2` — July to December 2026 › Shares & Securities held in safe custody as a result of order of purchase executed through the bank (To be recovered up front) | c0: 9.2 | c2: Rs.0.50% (Flat) per annum or part thereof of the face value with the minimum of Rs.300/-
6. p3 `nbp_2026h2:p3:t0:r36` — DOMESTIC BANKING › Withdrawal fee on shares and securities. | c0: 9.3 | c2: 7

AI: align `4` · changes `none` · OCR noise only

your label:
- align: `4`
- changes: `none`

---

### nbp_2026h1__2026h2 #7 · old row · p30
`nbp_2026h1:p30:t0:r2`
> January to June 2026 › (RCH/RGH)-W££LUfJ,Y=Z,1,£ '»l.}v./1¢~;l¢_l6s\l./¢=.>.,§,,,,1li/1+¢~.LLI€°IJI/1. FAFB/FAPC/PCF/ERF/LTFF/FATR LOANS J; P.A 25 A=L}>>u;l12.'1J ' , IJJ§j.wsl L 3 V +KIBOR»L1 I3w;»#;6»P | c3: 23.6.4

candidates in the new version:
1. p30 `nbp_2026h2:p30:t0:r2` — July to December 2026 › 623.6.2 › 23.6.4 | c0: bal FAFB/FAPC/PCF/ERF/LTFF/FATR LOANS P.A25% 3%+KIBOR1/3.∠ (RCH/RH)-スとレE6
2. p30 `nbp_2026h2:p30:t1:r2` — July to December 2026 › note | note: 23.6.4 FAFB/FAPC/PCF/ERF/LTFF/FATR LOANS Overdue Loans Overdue Rate of 25% P.A. Or As Per Sanction Advice / 1 Month KIBOR + 3% Or
3. p29 `nbp_2026h2:p29:t1:r16` — July to December 2026 › Fa GAGES GL por A= LEGGE E rgd (1,500)0.12% 23.4.4 › (#FCY)p.a25% 3%+.KBOR (RCH/RH)OEAEE — ein S12 ERT EUAGTEU NOSTRO | c2: 23.6.1
4. p30 `nbp_2026h2:p30:t0:r1` — July to December 2026 › 623.6.2 | c0: (FE-25)23.6.3 FE-2513 (RCH/RGH)
5. p9 `nbp_2026h2:p9:t1:r2` — July to December 2026 › 6 S35 | c3: | (b)
6. p9 `nbp_2026h2:p9:t1:r7` — July to December 2026 › E | c3: | 5.2

AI: align `2` · changes `none` · b; old row garbled

your label:
- align: `2`
- changes: `none`

---

### nbp_2026h1__2026h2 #8 · old row · p14
`nbp_2026h1:p14:t0:r3`
> January to June 2026 › ¢..»300/ .QéW:l25Ln3/ .»=>\6JI — Lev gJI,IJs45@/¢J»5 _J»l,IJG4»*u.=uv&Um}' | c3: (ii) 10.1

candidates in the new version:
1. p9 `nbp_2026h2:p9:t1:r13` — July to December 2026 › 3.6..40693 (1) #501=0>3=5421=(1) E210是SM › R ZldE om 0=100 | c3: 5.4.1
2. p19 `nbp_2026h2:p19:t1:r13` — July to December 2026 › Te rd £ Gite Lily s FELL bf iog › GAIL ag us$ 21=300/- — NE lf fe Fe wll 2} i | c2: 17.12
3. p9 `nbp_2026h2:p9:t1:r14` — July to December 2026 › 3.6..40693 (1) #501=0>3=5421=(1) E210是SM › . Sel ie fE Pr 12001 (U5)= | c3: 5.4.2
4. p9 `nbp_2026h2:p9:t1:r7` — July to December 2026 › E | c3: | 5.2
5. p9 `nbp_2026h2:p9:t1:r15` — July to December 2026 › 3.6..40693 (1) #501=0>3=5421=(1) E210是SM › LL ghrp L LL LE Safi #7001 — N | c3: 5.4.3
6. p10 `nbp_2026h2:p10:t0:r3` — July to December 2026 › 5.5 | c0: 光生

AI: align `u` · changes `` · b

your label:
- align: `b m nbp_2026h2:p14:t1:r4`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · section 10.1 locker fee

---

### nbp_2026h1__2026h2 #9 · old row · p22
`nbp_2026h1:p22:t0:r31`
> January to June 2026 › :sxfl.l,.»5s V I); — -*>Lt?¢fZ | c2: j

candidates in the new version:
1. p13 `nbp_2026h2:p13:t1:r0` — July to December 2026 | c0: LL , " EN YS TES EE | c2: 9
2. p31 `nbp_2026h2:p31:t1:r8` — July to December 2026 › (y)z) — pRJess | c2: 24.2.1
3. p31 `nbp_2026h2:p31:t1:r3` — July to December 2026 › 3501= — . SF Hes | c2: | (f)
4. p13 `nbp_2026h2:p13:t1:r11` — July to December 2026 › Le A za 26 | c0: #201= | c2: 9.6
5. p19 `nbp_2026h2:p19:t1:r0` — July to December 2026 | c2: 17
6. p8 `nbp_2026h2:p8:t0:r11` — July to December 2026 › | — . C | c2: 4.5 i

AI: align `u` · changes `` · b

your label:
- align: `u`
- changes: ``

---

### nbp_2026h1__2026h2 #10 · old row · p32
`nbp_2026h1:p32:t0:r0`
> January to June 2026 › US$ 5/ 4Ji"'.Cus$ 1000/ US$ 15/ 4J9;;us$ 1000/ — S*9'v1~»~@6l3 we | c2: 24.2.5

candidates in the new version:
1. p20 `nbp_2026h2:p20:t0:r15` — July te December 2026 › (63-5)1001- — - a - SEF 55 CCOSE | 17 15 a: 17.24
2. p30 `nbp_2026h2:p30:t0:r14` — July to December 2026 › 623.6.2 › AEs EEA Tr FAAS — 24.1.2 | c0: us$ 1000/=us$ 1%@ us $ 5/=265
3. p32 `nbp_2026h2:p32:t0:r0` — [RAL [8] [1E:4 › US$ 5/=FUS$ 1000/= USS 15/=US$ 1000/= — . oo Heenan | c2: 24.2.5
4. p8 `nbp_2026h2:p8:t0:r0` — July to December 2026 | c2: 3.2
5. p13 `nbp_2026h2:p13:t1:r10` — July to December 2026 › RK , 2p TL pte | c0: 0.30% #201=156 | c2: 9.5
6. p8 `nbp_2026h2:p8:t0:r8` — July to December 2026 › 1000- — . | c2: N rd

AI: align `3` · changes `none` · b

your label:
- align: `3`
- changes: `none`

---

### nbp_2026h1__2026h2 #11 · old row · p12
`nbp_2026h1:p12:t1:r3`
> January to June 2026 › Salaries of Godown Keepers / Chowkidars | c0: (ii) | c2: Actual

candidates in the new version:
1. p12 `nbp_2026h2:p12:t1:r3` — (©) Haron Bank of Fakes › (i) — Godown Rent. | july to december 2026#2: Actual
2. p16 `nbp_2026h2:p16:t0:r3` — July to December 2026 › Valuator's Fee | c0: (iii) | c3: At actual
3. p12 `nbp_2026h2:p12:t1:r4` — (©) Haron Bank of Fakes › 7 GODOWN CHARGES › | (ii) — Salaries of Godown Keepers / Chowkidars | july to december 2026#2: Actual
4. p16 `nbp_2026h2:p16:t0:r2` — July to December 2026 › Lawyer's Fee (including all stages) | c0: (ii) | c3: At actual
5. p10 `nbp_2026h2:p10:t0:r3` — July to December 2026 › 5.5 | c0: 光生
6. p17 `nbp_2026h2:p17:t1:r5` — July to December 2026 › At actual General Terms & Conditions: › EMV Debit Card | c0: 14.5 | c2: (Exclusive of FED)

AI: align `3` · changes `none`

your label:
- align: `3`
- changes: `none`

---

### nbp_2026h1__2026h2 #12 · old row · p29
`nbp_2026h1:p29:t0:r17`
> January to June 2026 › 23.6 Export Proceeds Realizations under Foreign Bills purchased & Negotiated (FBPN) Account. › 23.6.1 — For Sight l Usance exports bills negotiation after 12 days till date of realization in NOSTRO ACCOUNT | c2: overdue rate of2500 p.a (For FCY Financing) Or as per sanction advice / Matching KIBOR + 3% Whichever is higher Or charges negotiable as per arrangement with customer & business. (RH/RCH)

candidates in the new version:
1. p30 `nbp_2026h2:p30:t1:r3` — July to December 2026 › 23.6.5 — charges negotiable as per arrangment with customer & business. (RH/RCH) Charges for Export to Afghanistan against Deposit / Surrender of FCY Notes | for usance export bills negotiation after maturity date till the date of reali …
2. p29 `nbp_2026h2:p29:t0:r18` — ational Bank of Pakistan › 23.5 Local US Dollar Instruments Collection. › 23.6.1 — For Sight / Usance exports bills negotiation after 12 days till date of realization in NOSTRO ACCOUNT | july to december 2026#2: overdue rate of 25% p.a (For FCY Financing) 10 a …
3. p26 `nbp_2026h2:p26:t0:r6` — ® Mean Bank of Pakistan › 22.2.4 — Mark-up in case of Import Bill under Import Letter of Credit (Overdue) | july to december 2026#2: | Overdue Rate of 25% p.a.(Sight / Usance-FPAD, FATR, Overdue Acceptance, Transitory FATR) 1 month KIBOR + 3% Whichever is high …
4. p9 `nbp_2026h2:p9:t0:r17` — July to December 2026 › (a) — Inland Overdue | c2: Overdue Rate of 25% p.a.(Sight / Usance-FPAD, FATR, Overdue Acceptance) or as per Sanction Advice / Matching KIBOR + 3% Whichever is higher OR Charges Negotiable as Per Arrangement with Customer & Business. (R …
5. p30 `nbp_2026h2:p30:t1:r1` — July to December 2026 › note | note: 23.6.3 NOSTRO ACCOUNT Foreign Currency Loan (FE-25)Exports Overdue FE-25 Exports / Imports Loan: Reference / Bench Mark Rate + Spread / overdue rate or as per BCA Charges Negotiable as per arrangement with customer & Busine …
6. p30 `nbp_2026h2:p30:t1:r4` — July to December 2026 › 23.6.6 — Transfer of Export Proceeds to other Banks | for usance export bills negotiation after maturity date till the date of realization in#3: UPTO Rs. 1500/- (Flat) or as per DCA/Charges Negotiable as per arrangement with customer &  …

AI: align `2` · changes `none` · OCR noise only

your label:
- align: `2`
- changes: `none`

---

### nbp_2026h1__2026h2 #13 · old row · p17
`nbp_2026h1:p17:t0:r19`
> January to June 2026 › Jr?" (»/»»id/.e»,¢7) 7/pUb ,TLC =/we /f£Qd»l%4' ,'T. › 4-U750/- — 05; | c4: 2

candidates in the new version:
1. p9 `nbp_2026h2:p9:t1:r7` — July to December 2026 › E | c3: | 5.2
2. p30 `nbp_2026h2:p30:t0:r5` — July to December 2026 › 623.6.2 › I U — 23.6.6 | c0: I UL1500
3. p8 `nbp_2026h2:p8:t0:r6` — July to December 2026 › CCL · ULE15001-3レC 15001-みい — 6271490 z Er . | c2: 4.2 4.3
4. p13 `nbp_2026h2:p13:t1:r8` — July to December 2026 › EAR Pd : | c0: 3#101= 9 mb29.3= | c2: 9.4 I ; =
5. p32 `nbp_2026h2:p32:t1:r8` — July to December 2026 › 25 MISCELLANEOUS CHARGES › 25.3 (b) — Telephonic Charges For T.Ts | c2: Rs. 0/- (Zero)
6. p9 `nbp_2026h2:p9:t1:r5` — July to December 2026 › E ive vip ost We pie hited £md bp 21 | c3: (e)

AI: align `u` · changes `` · b

your label:
- align: `u`
- changes: ``

---

### nbp_2026h1__2026h2 #14 · old row · p11
`nbp_2026h1:p11:t1:r7`
> January to June 2026 › Z.1.u10001 Actual + Rs.1000/- per case. Actual + Rs. 1000/ per case. — I' Jml,il/Lqmffuiv %61»@ivLQ66W v:J1L5?~» Jfz/J6/? | c2: (8) (b) (C)

candidates in the new version:
1. p8 `nbp_2026h2:p8:t0:r4` — July to December 2026 › 8 | c2: 4
2. p22 `nbp_2026h2:p22:t0:r5` — rary › IN — Ea il | c2: b
3. p8 `nbp_2026h2:p8:t0:r8` — July to December 2026 › 1000- — . | c2: N rd
4. p22 `nbp_2026h2:p22:t0:r6` — rary › - 1 | c2: c
5. p8 `nbp_2026h2:p8:t0:r11` — July to December 2026 › | — . C | c2: 4.5 i
6. p19 `nbp_2026h2:p19:t1:r0` — July to December 2026 | c2: 17

AI: align `u` · changes `` · b

your label:
- align: `u`
- changes: ``

---

### nbp_2026h1__2026h2 #15 · old row · p14
`nbp_2026h1:p14:t0:r10`
> January to June 2026 › ¢Jg$(&!)J | c3: 10.2

candidates in the new version:
1. p8 `nbp_2026h2:p8:t0:r8` — July to December 2026 › 1000- — . | c2: N rd
2. p13 `nbp_2026h2:p13:t1:r1` — July to December 2026 › [EN Ar ed rE I R24 LLL Nad SUL Gaiety (5(一79) | c0: 10,000/=0.50% a. 501= 10.000/=10.10% b. #751=21 0.50% #3001= El Een Ce os al Cag RN TE We pA Lape (Ae Ry - ey me FASE a, brbne sd Fess Aas J ALA Bro fons Ay FLAS AEE 5 st Ee dre J ALGA …
3. p16 `nbp_2026h2:p16:t0:r0` — July to December 2026 › Other Costs | c0: 12.2
4. p8 `nbp_2026h2:p8:t0:r1` — July to December 2026 › #7001 — UE | c2: 3.2.1
5. p10 `nbp_2026h2:p10:t0:r10` — July to December 2026 › .Usance — | (c) | c0: 1000/=44@ 60.20%@
6. p9 `nbp_2026h2:p9:t1:r7` — July to December 2026 › E | c3: | 5.2

AI: align `u` · changes `` · b

your label:
- align: `b m nbp_2026h2:p14:t1:r12`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · section 10.2 key deposit

---

### nbp_2026h1__2026h2 #16 · old row · p26
`nbp_2026h1:p26:t0:r2`
> @NBP › LJ1ss_hL6J_1-?»&»f1 »1».5l¢,§v221L_u5¢3 6l~éL¢WU -J;'4:.l}.:lJlr — 22.2.2 to; | j k2: a 6Ji_L}-u1/5,/5001 _!@J£5L:.3»$} b LwU.t6;5J*,J~¢.»;I*;"ls£ o.1o%»¢{ _66 (19.1.1.2d':"3§.Q4ygy°l}¢34_u1200/ LuU:¢t0/iJ.w»L(19.2) saw; -,¢¢',£Luv".=-/,£

candidates in the new version:
1. p31 `nbp_2026h2:p31:t1:r11` — July to December 2026 › 2501=6 US$51=61 hls iti! ERA CN vo Lobe Spe aie 2g Earp $e) N = 行 › Ender 210 3.21.2.256 — Tht 63 LEENS | c2: 24.2.4
2. p27 `nbp_2026h2:p27:t1:r7` — rery Abd 1T:4 › | 10001 — 5001() | c2: 22.2.8
3. p31 `nbp_2026h2:p31:t1:r9` — July to December 2026 › 2501=6 US$51=61 hls iti! ERA CN vo Lobe Spe aie 2g Earp $e) N = 行 › I 1d te id ad ES ga 1 r= ce LE LOU ESTA — rhs | c2: 24.2.2
4. p30 `nbp_2026h2:p30:t0:r17` — July to December 2026 › 623.6.2 › Ee [1] Hts g a Fotis fala) st be us$ 31=26 us$ 6/= — 24.1.4 dalled Bs = - t R 24.1.5 | c0: us$ 3/= us $ 1000/= 15@
5. p30 `nbp_2026h2:p30:t0:r15` — July to December 2026 › 623.6.2 › - dL Lthen As esk = sp N er 2A iL wah 3 210 — 24.1.3 | c0: nga us$25/= 1%21.1.2 us5000/=
6. p29 `nbp_2026h2:p29:t1:r12` — July to December 2026 › Fa GAGES GL por A= LEGGE E rgd (1,500)0.12% 23.4.4 › #300/= — _ " SF 3 Ele] Sl id LL Ale el | c2: 23.5.2

AI: align `u` · changes `` · b

your label:
- align: `b m nbp_2026h2:p26:t0:r3`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · 22.2.2 amendments Rs 1,200

---

### nbp_2026h1__2026h2 #17 · old row · p25
`nbp_2026h1:p25:t0:r5`
> 6/dlI › note | note: Note to be ascertained and got approved by The competent authority commitment letter from customer for paying difference in commission arising out of short fall in business commitment. L/C commission for the increased liability should also be recovered for · un expired L/C period. In case, liability increases (due to exchange rate fluctuation) by virtue of providing forward cover to the customer after opening of L/C.

candidates in the new version:
1. p26 `nbp_2026h2:p26:t0:r1` — ® Mean Bank of Pakistan | july to december 2026#2: In case forward cover is provided against L / C under. Suppliers/Buyers Credit, L/C commission should be recovered at booking rate for which liability voucher is to be passed. This is due to the fact that exch …
2. p25 `nbp_2026h2:p25:t0:r6` — INTERNATIONAL BANKING › 22 IMPORTS › 22.1 | | LETTER OF CREDIT › 22.1.3 — Revalidation Commission. | c2: On expiry of L/C when the same is Commission. revalidated, revalidation commission should be recovered as is applicable for opening of Fresh Letter of Cred …
3. p25 `nbp_2026h2:p25:t0:r5` — INTERNATIONAL BANKING › note | note: Note ● Projected annual volume is to be ascertained and got approved by The competent authority commitment letter from customer for paying difference in commission arising out of short fall in business commitment. ● L/C com …
4. p34 `nbp_2026h2:p34:t1:r0` — July to December 2026 › | 26.6 — | | | In case of L/G under taking to be issued favoring any bank for providing forward cover exchange risk under Suppliers/Buyers credit on behalf of applicant. | c2: L/G commission to be charged @ 1.6% per annum to reducing li …
5. p12 `nbp_2026h2:p12:t1:r15` — (©) Haron Bank of Fakes › note | note: Note While recovering the miscellaneous charges like godown rent, godown staff salary, inspection charges the amount recovered from the borrowers shall not exceed the total rent of godown, salary of the godown staff etc.  …
6. p9 `nbp_2026h2:p9:t0:r11` — July to December 2026 › note | note: | Note * Credit Committe would be the authority to approve all proposals for Customers having aggregate exposure of over Rs. 500/- Million (Both funded and non funded) and in case of all MNCs' L/C Opening, guarantee issuanc …

AI: align `3` · changes `none` · OCR lost words in old

your label:
- align: `3`
- changes: `none`

---

### nbp_2026h1__2026h2 #18 · old row · p13
`nbp_2026h1:p13:t0:r2`
> January to June 2026 › Shares & Securities held in safe custody as a result of order of purchase executed through the bank (To be recovered up front) | c0: 9.2 | c2: Rs.0.50% (Flat) per annum or part thereof of the face value with the minimum of Rs.300/

candidates in the new version:
1. p13 `nbp_2026h2:p13:t0:r1` — July to December 2026 › | Sale and purchase of shares and Securities | c0: 9.1 | c2: a. Rs.0.50% upto Rs.10,000/- of purchase price or cost thereof Minimum Rs.50/- b. Rs.0.10% on amount exceeding Rs.10,000/- - Minimum Rs.75/
2. p3 `nbp_2026h2:p3:t0:r35` — DOMESTIC BANKING › Shares & Securities held in safe custody | c0: 9.2 | c2: 7
3. p13 `nbp_2026h2:p13:t0:r2` — July to December 2026 › Shares & Securities held in safe custody as a result of order of purchase executed through the bank (To be recovered up front) | c0: 9.2 | c2: Rs.0.50% (Flat) per annum or part thereof of the face value with the minimum of Rs.300/-
4. p13 `nbp_2026h2:p13:t0:r7` — July to December 2026 › | Withdrawal fee on shares and securities held in Safe custody (to be recovered at the time of withdrawal.) | c0: | 9.3 | c2: a. 0.25% upto Rs.10,000/- of the paid up or face value, Minimum Rs.50/- b. 0.125% on amount exceeding Rs.10,00 …
5. p14 `nbp_2026h2:p14:t1:r3` — rey › 10 SAFE CUSTODY ARTICLES IN SAFE-DEPOSIT › Safe Deposit fee (to be recovered in advance at the time of deposit or at the commencement of each Quarter) › | (ii) — For Envelopes. (Contents unknown) | c2: Rs.3/- per 25 square inches or any part thereof with …
6. p3 `nbp_2026h2:p3:t0:r34` — DOMESTIC BANKING › Sale and purchase of shares and Securities | c0: 9.1 | c2: 7

AI: align `3` · changes `none`

your label:
- align: `3`
- changes: `none`

---

### nbp_2026h1__2026h2 #19 · old row · p17
`nbp_2026h1:p17:t1:r24`
> January to June 2026 › General Terms & Condition llllllllll › Title Fetch - IBFT | c3: Free

candidates in the new version:
1. p17 `nbp_2026h2:p17:t1:r25` — July to December 2026 › At actual General Terms & Conditions: › Title Fetch - IBFT | c3: Free
2. p17 `nbp_2026h2:p17:t1:r18` — July to December 2026 › At actual General Terms & Conditions: › Voucher Retrieval Request Fee. (per Transaction) | c0: e
3. p17 `nbp_2026h2:p17:t1:r24` — July to December 2026 › At actual General Terms & Conditions: › I IBFT Title Fetch on ADC Channels | c0: 14.8 | c4: ||
4. p17 `nbp_2026h2:p17:t1:r0` — July to December 2026 › At actual General Terms & Conditions: › ATM FACILITY | c0: 14
5. p17 `nbp_2026h2:p17:t1:r20` — July to December 2026 › At actual General Terms & Conditions: › International | c0: 2 | c3: Rs.750/-
6. p17 `nbp_2026h2:p17:t1:r19` — July to December 2026 › At actual General Terms & Conditions: › Domestic | c0: 1 | c3: Rs. 300/-

AI: align `1` · changes `none`

your label:
- align: `1`
- changes: `none`

---

### nbp_2026h1__2026h2 #20 · old row · p14
`nbp_2026h1:p14:t0:r14`
> January to June 2026 › An 8000/ — L5D)LJ | c3: (iv)

candidates in the new version:
1. p21 `nbp_2026h2:p21:t1:r8` — July to December 2026 › 17.28 › =b c | c0: Nil IN Nil | c1: wh I LATED
2. p30 `nbp_2026h2:p30:t0:r21` — July to December 2026 › (a) › # | c0: ス2001=
3. p30 `nbp_2026h2:p30:t0:r12` — July to December 2026 › 31 — 24.1 | c0: 000
4. p8 `nbp_2026h2:p8:t0:r8` — July to December 2026 › 1000- — . | c2: N rd
5. p9 `nbp_2026h2:p9:t1:r2` — July to December 2026 › 6 S35 | c3: | (b)
6. p10 `nbp_2026h2:p10:t0:r5` — July to December 2026 › : Zap iy il — (a) | c0: 00=0.40%

AI: align `u` · changes `` · b

your label:
- align: `b m nbp_2026h2:p14:t0:r15`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · same garbled 8000 (iv) fragment

---

### nbp_2026h1__2026h2 #21 · old row · p30
`nbp_2026h1:p30:t1:r19`
> January to June 2026 › 24 REMITTANCES › 24.1 OUTWARD › 24.1.5 — Inward cheques expressed in foreign currency drawn on foreign currency A/cs received from local /upcountry bank's branches for payment in Pak Rupees after conversion at authorized dealers buying T.T clean rates. | c2: Commission @ Paisas 15 per Rs. 100/ Minimum Rs.200/

candidates in the new version:
1. p31 `nbp_2026h2:p31:t0:r13` — July to December 2026 › 24.2 INWARD › 24.2.3 — Service Charges on payment of Inward Foreign Drafts/Foreign Mail Transfers where payment is made to beneficiaries after payment cover is received to our Foreign Currency Account. These charges are to be recovered  …
2. p19 `nbp_2026h2:p19:t0:r6` — July to December 2026 › Local Currency (LCY) | c0: 1] | c2: LCY A/c Rs. 500/- + FED Per Instructions
3. p3 `nbp_2026h2:p3:t0:r1` — DOMESTIC BANKING › REMITTANCES | c0: 1 | c2: 1
4. p30 `nbp_2026h2:p30:t1:r18` — July to December 2026 › 24 REMITTANCES › 24.1.5 — Inward cheques expressed in foreign currency drawn on foreign currency A/cs received from local /upcountry bank's branches for payment in Pak Rupees after conversion at authorized dealers buying T.T clean rates …
5. p5 `nbp_2026h2:p5:t0:r39` — Sogn : › Stop payment of Cheques | c0: 18.4 | c2: | 16
6. p30 `nbp_2026h2:p30:t1:r17` — July to December 2026 › 24 REMITTANCES › 24.1.4 — Inward Collection received (relating to F.C Account) from abroad or local banks/ branches and where the payment is demanded in Foreign Currency. | for usance export bills negotiation after maturity date till th …

AI: align `4` · changes `none`

your label:
- align: `4`
- changes: `none`

---

### nbp_2026h1__2026h2 #22 · old row · p25
`nbp_2026h1:p25:t1:r1`
> 6/dlI › . 5 of " b , II 5-/ 00 a b c d e 0.20% 0.30% O.20% 0.20% O.10% 0.40% *Qno,/d§'20 0.40% ~.»€d:-)JLj"+50 0.30% .69-g§'100 0.30% ~..5A.,:/J~'2L2OO 0.20% .»@._:/gJ~'il'5OO o of mu; ..s¢», f g 0.05% 0.05% 0.10%..5%'/4.j 1000 0.10% ,.'u@1"1000 ,j/ Rs.2000/ .s .' J I .I | c2: 22.1 22.1.1 22.1.2

candidates in the new version:
1. p25 `nbp_2026h2:p25:t1:r3` — INTERNATIONAL BANKING › 0.20%0.40%20 a 0.30%0.40%50 b 0.20%—0.30%100 c 0.20%—0.30%200 0.10%—0.20%500 e 0.05%—0.10%1000 f — wae STH | c2: 22.1.1
2. p25 `nbp_2026h2:p25:t0:r3` — INTERNATIONAL BANKING › 22 IMPORTS › 22.1 | | LETTER OF CREDIT › 22.1.1 — Opening of cash Letters of Credit. | c2: a Upto Rs.20 (M) 0.40% 0.20% b Upto Rs.50 (M) 0.40% c Upto Rs.100 (M) 0.30% p Upto Rs.200 (M) 0.30% e Upto Rs.500 (M) 0.20% f Upto Rs.1,000 (M) 0 …
3. p8 `nbp_2026h2:p8:t1:r5` — July to December 2026 › Opening of L/C | c0: 4.1 | c2: Upto Rs.50 (M) 0.40% Upto Rs.75(M) 0.35% Upto Rs.100(M) Upto 0.4 % SUB Qtr 0.30 % Above 100 (M) UPTO 0.20% Sub Qtr 0.10 % Upto Minimum Pkr 1800/-
4. p22 `nbp_2026h2:p22:t0:r6` — rary › - 1 | c2: c
5. p25 `nbp_2026h2:p25:t1:r4` — INTERNATIONAL BANKING › 0.05%—0.10%1000g #Rs.2000/- — oi | c2: 22.1.2
6. p8 `nbp_2026h2:p8:t0:r5` — July to December 2026 › Fi Fri nl tS 2 Sl as 0.40% 50 0.35% C75 03040% 100 0.10%0.20%100 #18001-215 — AKG AROL | c2: 4.1

AI: align `s 2,5?` · changes `row_split N` · b; old garbled LC slab row split into 22.1.1 and 22.1.2

your label:
- align: `s 2,5?`
- changes: `row_split N`

---

### nbp_2026h1__2026h2 #23 · old row · p12
`nbp_2026h1:p12:t1:r4`
> January to June 2026 › Godown Inspection Charges. | c0: 7.1 | c2: Actual Treatment

candidates in the new version:
1. p3 `nbp_2026h2:p3:t0:r27` — DOMESTIC BANKING › Godown Inspection Charges. | c0: 7.1 | c2: 6
2. p19 `nbp_2026h2:p19:t0:r17` — July to December 2026 › Account closing charges | c0: - 17.14 | c2: i Nil
3. p12 `nbp_2026h2:p12:t1:r5` — (©) Haron Bank of Fakes › 7 GODOWN CHARGES › 7.1 — Godown Inspection Charges. a Without any municipal limit. b Inspection by PBA's approved outsourced surveyors / evaluators | july to december 2026#2: Actual Treatment · Debit to party account if Godown Inspect …
4. p12 `nbp_2026h2:p12:t1:r3` — (©) Haron Bank of Fakes › (i) — Godown Rent. | july to december 2026#2: Actual
5. p12 `nbp_2026h2:p12:t1:r15` — (©) Haron Bank of Fakes › note | note: Note While recovering the miscellaneous charges like godown rent, godown staff salary, inspection charges the amount recovered from the borrowers shall not exceed the total rent of godown, salary of the godown staff etc.  …
6. p17 `nbp_2026h2:p17:t1:r22` — July to December 2026 › At actual General Terms & Conditions: › Bill Inquiry on ADC Channels | c0: 14.7

AI: align `3` · changes `none ?` · new text has extra treatment notes; old may be cut by extraction

your label:
- align: `3`
- changes: `none ?`

---

### nbp_2026h1__2026h2 #24 · old row · p31
`nbp_2026h1:p31:t0:r4`
> January to June 2026 › (d) — FDD/FTT/ Cancellation Charges for foreign culTency account | remittances abroad other than through foreign currency account#2: Rs.300/ per item plus SWIFT/ postage charges.

candidates in the new version:
1. p31 `nbp_2026h2:p31:t0:r4` — July to December 2026 › | (d) — | FDD/FTT/ Cancellation Charges for foreign currency account | remittances abroad other than through foreign currency account#2: Rs.300/- per item plus SWIFT/ postage charges.
2. p31 `nbp_2026h2:p31:t0:r1` — July to December 2026 › (a) — Students (for education purposes) | remittances abroad other than through foreign currency account#2: Rs.200/- plus SWIFT charges
3. p31 `nbp_2026h2:p31:t0:r5` — July to December 2026 › | (e) — | Issuance of Duplicate FDD. | remittances abroad other than through foreign currency account#2: Rs.500/- plus usual SWIFT/ postage charges.
4. p31 `nbp_2026h2:p31:t0:r7` — July to December 2026 › | (g) — Standing Instruction Charges in Foreign Currency Accounts. | remittances abroad other than through foreign currency account#2: USS 6.00 per instruction
5. p31 `nbp_2026h2:p31:t0:r2` — July to December 2026 › (b) — Other than students. | remittances abroad other than through foreign currency account#2: Rs.50/- per USS 1,000/- Min. Rs.200/- and Max. Rs.500/- plus SWIFT charges for telegraphic transfer or usual postal charges as prescribed.
6. p31 `nbp_2026h2:p31:t0:r6` — July to December 2026 › (f) — | Foreign Bills sent for collections returned unpaid | remittances abroad other than through foreign currency account#2: Rs.350/- (Flat) plus SWIFT charges plus corrospondent Bank's charges if any.

AI: align `1` · changes `none`

your label:
- align: `1`
- changes: `none`

---

### nbp_2026h1__2026h2 #25 · old row · p15
`nbp_2026h1:p15:t0:r33`
> January to June 2026 › 3 aL&lm-J}é T ,»0»»»J»-/,.~#2»>/¢ I5/=-ll£.sl.'}':¢Z7) la › ~=,!/:'2-l/<f-5L€.¢ €MB;§M1s|- .lv1-£J:l,,| › §:¢-§iI:1..!¢l;£.!5,1,l.>'U:'¢_.§,*'6 L ml,/»,I7£.;,=é/.511/.l?,1>»2/\GfG&y_5.,»!wV17 — J" "day l:IJG§9 °ZJl_qJ5/f | c2: 12.3 12.4

candidates in the new version:
1. p8 `nbp_2026h2:p8:t0:r1` — July to December 2026 › #7001 — UE | c2: 3.2.1
2. p8 `nbp_2026h2:p8:t0:r2` — July to December 2026 › #600/ | c2: 3.2.2
3. p8 `nbp_2026h2:p8:t0:r11` — July to December 2026 › | — . C | c2: 4.5 i
4. p8 `nbp_2026h2:p8:t0:r14` — July to December 2026 › 不6001-0.40% | c2: 5.1.1
5. p8 `nbp_2026h2:p8:t0:r0` — July to December 2026 | c2: 3.2
6. p8 `nbp_2026h2:p8:t0:r4` — July to December 2026 › 8 | c2: 4

AI: align `u` · changes `` · b

your label:
- align: `b m nbp_2026h2:p16:t0:r6`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · 12.3 property taxes

---

### nbp_2026h1__2026h2 #26 · old row · p17
`nbp_2026h1:p17:t0:r9`
> January to June 2026 › Jr?" (»/»»id/.e»,¢7) 7/pUb ,TLC =/we /f£Qd»l%4' ,'T. › 1500/- — 3000/- — 600/- — 6/6=¢l6\;!i in E{t~:l l,¢,»4.$j'1. n :,»l}'*l | c4: 3

candidates in the new version:
1. p19 `nbp_2026h2:p19:t1:r13` — July to December 2026 › Te rd £ Gite Lily s FELL bf iog › GAIL ag us$ 21=300/- — NE lf fe Fe wll 2} i | c2: 17.12
2. p29 `nbp_2026h2:p29:t1:r15` — July to December 2026 › Fa GAGES GL por A= LEGGE E rgd (1,500)0.12% 23.4.4 › - N SEA EE Fides e123 AEE | c2: 23.6
3. p8 `nbp_2026h2:p8:t0:r19` — July to December 2026 › (1997)1980 SULE › 130100/=0.15% 5000= え4001=0.40% — Hifi LLG ER AR aida a Hal pokey PEO | c2: | 5.1.3 5.1.4 (i)
4. p31 `nbp_2026h2:p31:t1:r11` — July to December 2026 › 2501=6 US$51=61 hls iti! ERA CN vo Lobe Spe aie 2g Earp $e) N = 行 › Ender 210 3.21.2.256 — Tht 63 LEENS | c2: 24.2.4
5. p29 `nbp_2026h2:p29:t1:r12` — July to December 2026 › Fa GAGES GL por A= LEGGE E rgd (1,500)0.12% 23.4.4 › #300/= — _ " SF 3 Ele] Sl id LL Ale el | c2: 23.5.2
6. p8 `nbp_2026h2:p8:t0:r2` — July to December 2026 › #600/ | c2: 3.2.2

AI: align `u` · changes `` · b

your label:
- align: `u`
- changes: ``

---

### nbp_2026h1__2026h2 #27 · old row · p34
`nbp_2026h1:p34:t0:r8`
> January to June 2026 › U3%%:/5/\g;.J}L,(~€~ _€,¢;,/l.N=Q:l1 — ..:J (i) (ii) | 26: So' fri/Ga...:.->L2:@.l,1»dC°31/:I&J / I -€~JJ»GJv,Jv4uu ~'» ?€'~JJ;5€

candidates in the new version:
1. p30 `nbp_2026h2:p30:t0:r19` — July to December 2026 › 623.6.2 › Ee [1] Hts g a Fotis fala) st be us$ 31=26 us$ 6/= — 24.1.6 | c0: _| 3 ; H Le " Rel nF Aunl aston 200=100= 3U
2. p9 `nbp_2026h2:p9:t1:r6` — July to December 2026 › 上636方17≤=3701= え±1601= — nD - GbE ie oT ius ea 3422 | c3: (f)
3. p30 `nbp_2026h2:p30:t0:r12` — July to December 2026 › 31 — 24.1 | c0: 000
4. p19 `nbp_2026h2:p19:t1:r13` — July to December 2026 › Te rd £ Gite Lily s FELL bf iog › GAIL ag us$ 21=300/- — NE lf fe Fe wll 2} i | c2: 17.12
5. p10 `nbp_2026h2:p10:t0:r3` — July to December 2026 › 5.5 | c0: 光生
6. p8 `nbp_2026h2:p8:t0:r11` — July to December 2026 › | — . C | c2: 4.5 i

AI: align `u` · changes `` · b

your label:
- align: `u`
- changes: ``

---

### nbp_2026h1__2026h2 #28 · old row · p34
`nbp_2026h1:p34:t0:r5`
> January to June 2026 › ;,,»;,n,,@@¢»L .~.,»~;>»iL»L.C,L,.>}9%5u.1? c YEI,§Jlg2.L-ui/'».J — (ii) | 26: 9u15001 l{@L&0.125% .>lJl/0.5°/o ¢¢/.lg US$ 500,000/ .,6us$ 5000 000/ c

candidates in the new version:
1. p29 `nbp_2026h2:p29:t1:r12` — July to December 2026 › Fa GAGES GL por A= LEGGE E rgd (1,500)0.12% 23.4.4 › #300/= — _ " SF 3 Ele] Sl id LL Ale el | c2: 23.5.2
2. p8 `nbp_2026h2:p8:t0:r19` — July to December 2026 › (1997)1980 SULE › 130100/=0.15% 5000= え4001=0.40% — Hifi LLG ER AR aida a Hal pokey PEO | c2: | 5.1.3 5.1.4 (i)
3. p9 `nbp_2026h2:p9:t1:r15` — July to December 2026 › 3.6..40693 (1) #501=0>3=5421=(1) E210是SM › LL ghrp L LL LE Safi #7001 — N | c3: 5.4.3
4. p34 `nbp_2026h2:p34:t0:r7` — Bl Soc › (iii) | rer 0 ed uz: US$5000 000/=
5. p30 `nbp_2026h2:p30:t0:r12` — July to December 2026 › 31 — 24.1 | c0: 000
6. p34 `nbp_2026h2:p34:t0:r6` — Bl Soc › (ii) | rer 0 ed uz: #15001=0.125% US$ 500,000/= %% US$ 5000 000/=

AI: align `6` · changes `none` · b

your label:
- align: `6`
- changes: `none`

---

### nbp_2026h1__2026h2 #29 · old row · p12
`nbp_2026h1:p12:t1:r7`
> January to June 2026 › No such charges will be recovered from the parties if Inspection of Godown by Regional Head Office Auditors / External Auditors and occasional surprise checking by Regional Headquarters etc. as it is a part of normal bank duty. Delivery Charges | c0: Note 7.2

candidates in the new version:
1. p3 `nbp_2026h2:p3:t0:r27` — DOMESTIC BANKING › Godown Inspection Charges. | c0: 7.1 | c2: 6
2. p13 `nbp_2026h2:p13:t0:r3` — July to December 2026 › The above charges is in addition to brokerage. | c0: Note
3. p3 `nbp_2026h2:p3:t0:r28` — DOMESTIC BANKING › Delivery Charges:- | c0: 7.2 | c2: 6
4. p12 `nbp_2026h2:p12:t1:r8` — (©) Haron Bank of Fakes › note | note: Note No such charges will be recovered from the parties if Inspection of Godown by Regional/ Head Office Auditors/ External Auditors and occasional surprise checking by Regional Headquarters etc. as it is a part of normal …
5. p12 `nbp_2026h2:p12:t1:r17` — (©) Haron Bank of Fakes › 7 GODOWN CHARGES › 7.3 Other incidental expenses: › | | 8 STANDING INSTRUCTIONS FEE › | Standing Instructions fee will be recovered in addition to the usual charges on remittances, if any. | july to december 2026#2: Rs.200/- per trans …
6. p12 `nbp_2026h2:p12:t1:r10` — (©) Haron Bank of Fakes › 7 GODOWN CHARGES › 7.2 | Delivery Charges › If a godown keeper is not posted Conveyance Charges will be recovered. | july to december 2026#2: Actual.

AI: align `4` · changes `none`

your label:
- align: `4`
- changes: `none`

---

### nbp_2026h1__2026h2 #30 · old row · p31
`nbp_2026h1:p31:t1:r4`
> January to June 2026 › O ";»&us$ 6/ — a:.~¢J é/1 '11l£L~>l.1J:.?'/ | c2: (g)

candidates in the new version:
1. p19 `nbp_2026h2:p19:t1:r5` — July to December 2026 › 21005001- US$ 7= — Llp or | c2: 17.5
2. p20 `nbp_2026h2:p20:t0:r3` — July te December 2026 › - wg — Tes AEN = 2 | 17 15 a: 17.16
3. p13 `nbp_2026h2:p13:t1:r11` — July to December 2026 › Le A za 26 | c0: #201= | c2: 9.6
4. p19 `nbp_2026h2:p19:t1:r3` — July to December 2026 › 351 — 5 a flan | c2: 17.3
5. p21 `nbp_2026h2:p21:t0:r23` — July to December 2026 › 1 — From 6,001 To 8,000 | c2: Rs. 220
6. p19 `nbp_2026h2:p19:t1:r15` — July to December 2026 › ) Nil — or | c2: BN 17.14

AI: align `u` · changes `` · b

your label:
- align: `u`
- changes: ``

---

### nbp_2026h1__2026h2 #31 · old row · p32
`nbp_2026h1:p32:t0:r11`
> January to June 2026 › ¢,»=',~I/i,! l,fli§; › Q/ 0/ — -5>,3/ii/-5>,)F"~l1»'§/£»Q»111£ | c2: 25.5 (b)

candidates in the new version:
1. p13 `nbp_2026h2:p13:t1:r10` — July to December 2026 › RK , 2p TL pte | c0: 0.30% #201=156 | c2: 9.5
2. p8 `nbp_2026h2:p8:t0:r11` — July to December 2026 › | — . C | c2: 4.5 i
3. p8 `nbp_2026h2:p8:t0:r0` — July to December 2026 | c2: 3.2
4. p8 `nbp_2026h2:p8:t0:r3` — July to December 2026 › 400/- — is Las (For A/c Holder Only) | c2: 3.3
5. p20 `nbp_2026h2:p20:t0:r7` — July te December 2026 › - - . FEA ah Edn 0.80%@元 え3C≤=251= — - To IFTs UGO | 17 15 a: 17.19 (i)
6. p19 `nbp_2026h2:p19:t1:r3` — July to December 2026 › 351 — 5 a flan | c2: 17.3

AI: align `u` · changes `` · b

your label:
- align: `b m nbp_2026h2:p32:t0:r10`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · 25.5 (b)

---

### nbp_2026h1__2026h2 #32 · old row · p23
`nbp_2026h1:p23:t1:r27`
> January to June 2026 › To 19.1.2 › 45,000,001 — 60,000,000 22,500 | rati: OI' 0.045%

candidates in the new version:
1. p21 `nbp_2026h2:p21:t1:r27` — July to December 2026 › 17.28 › | | q | c0: #484 | c1: 25,00020.001
2. p21 `nbp_2026h2:p21:t1:r25` — July to December 2026 › 17.28 › | | 0 p | c0: [ #352 #418 | c1: 16,00013,001 20,00016,001
3. p23 `nbp_2026h2:p23:t0:r12` — rary › note | note: | __ | | | | 1 15,000,000 5,000 or 0.070% 15,000,001 30,000,000 10,500 or 0.065% 30,000,001 45,000,000 19,500 or 0.060% 45,000,001 60,000,000 27,000 or 0.055% 60,000,001 75,000,000 33,000 or 0.050% 75,000,001 100,000,000 37,500 or 0.045% 10 …
4. p15 `nbp_2026h2:p15:t0:r14` — rey › 11.4 | c0: (O)NBP Rs. 20,000/2% ふ-15# -10,000 -/10 -/20,000/10,001 心-/20 253-120.000 点
5. p8 `nbp_2026h2:p8:t0:r16` — July to December 2026 › 4 › 1501-0.25% 10,000たえ — Btaast £4 ET Lo = phen | c2: 5.1.2
6. p23 `nbp_2026h2:p23:t0:r13` — rary › 19 19.1 "Commercial & SME" Processing Charges Fresh, Renewals, Enhancements Proposals › 19.1.2 — From To Min. Rate 1 15,000,000 2,500 or 0.060% 15,000,001 30,000,000 9,000 or 0.055% 30,000,001 45,000,000 16,500 or 0.050% 45,000,001 60,000,000 22,500 or  …

AI: align `6` · changes `row_merge N` · b; merged slab table; slab rows merged into one table row

your label:
- align: `6`
- changes: `row_merge N`

---

### nbp_2026h1__2026h2 #33 · old row · p12
`nbp_2026h1:p12:t1:r1`
> January to June 2026 › GODOWN CHARGES | c0: 7

candidates in the new version:
1. p12 `nbp_2026h2:p12:t1:r14` — (©) Haron Bank of Fakes › 7 GODOWN CHARGES › 7.5 — | Marking of lien on Securities issued by NBP for other banks | july to december 2026#2: Rs.550/- (Flat) per customer
2. p12 `nbp_2026h2:p12:t1:r12` — (©) Haron Bank of Fakes › 7 GODOWN CHARGES › 7.3 Other incidental expenses: › Insurance premia. Legal Charges. | july to december 2026#2: Actual Actual
3. p12 `nbp_2026h2:p12:t1:r13` — (©) Haron Bank of Fakes › 7 GODOWN CHARGES › 7.4 — | Handling charges on marking of lien on Govt. Securities | july to december 2026#2: Rs.600/- (Flat) per customer (to be recovered by the Branch where the loan is applied)
4. p12 `nbp_2026h2:p12:t1:r5` — (©) Haron Bank of Fakes › 7 GODOWN CHARGES › 7.1 — Godown Inspection Charges. a Without any municipal limit. b Inspection by PBA's approved outsourced surveyors / evaluators | july to december 2026#2: Actual Treatment · Debit to party account if Godown Inspect …
5. p12 `nbp_2026h2:p12:t1:r4` — (©) Haron Bank of Fakes › 7 GODOWN CHARGES › | (ii) — Salaries of Godown Keepers / Chowkidars | july to december 2026#2: Actual
6. p12 `nbp_2026h2:p12:t1:r10` — (©) Haron Bank of Fakes › 7 GODOWN CHARGES › 7.2 | Delivery Charges › If a godown keeper is not posted Conveyance Charges will be recovered. | july to december 2026#2: Actual.

AI: align `u` · changes `` · heading-only row

your label:
- align: `b 4`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · section-7 header; nearest is 7.1

---

### nbp_2026h1__2026h2 #34 · old row · p17
`nbp_2026h1:p17:t0:r7`
> January to June 2026 › Jr?" (»/»»id/.e»,¢7) 7/pUb ,TLC =/we /f£Qd»l%4' ,'T. › 900/ — 1800/ — 760/ — u'~L~;~»6/6=é'6».cv< A/l¢l(3l.L»»:.5L.§"1~°' M | c4: 1

candidates in the new version:
1. p9 `nbp_2026h2:p9:t1:r14` — July to December 2026 › 3.6..40693 (1) #501=0>3=5421=(1) E210是SM › . Sel ie fE Pr 12001 (U5)= | c3: 5.4.2
2. p21 `nbp_2026h2:p21:t1:r1` — July to December 2026 › 17.28 › 17.29 | c0: I 6132.5% | c1: ef Ed raat 6ST UE mized EE a Sa ey Soe Lei I Fa)
3. p29 `nbp_2026h2:p29:t1:r15` — July to December 2026 › Fa GAGES GL por A= LEGGE E rgd (1,500)0.12% 23.4.4 › - N SEA EE Fides e123 AEE | c2: 23.6
4. p29 `nbp_2026h2:p29:t1:r12` — July to December 2026 › Fa GAGES GL por A= LEGGE E rgd (1,500)0.12% 23.4.4 › #300/= — _ " SF 3 Ele] Sl id LL Ale el | c2: 23.5.2
5. p29 `nbp_2026h2:p29:t1:r13` — July to December 2026 › Fa GAGES GL por A= LEGGE E rgd (1,500)0.12% 23.4.4 › | unghie | c2: 23.5.3
6. p30 `nbp_2026h2:p30:t0:r14` — July to December 2026 › 623.6.2 › AEs EEA Tr FAAS — 24.1.2 | c0: us$ 1000/=us$ 1%@ us $ 5/=265

AI: align `u` · changes `` · b

your label:
- align: `b m nbp_2026h2:p17:t1:r7`
- changes: `cell_edit V c2; cell_edit V c2`
- source: ai-best-guess (was unsure; not checked against the PDF) · PayPak-Classic debit card 900 -> 1,000 and 1,800 -> 2,000

---

### nbp_2026h1__2026h2 #35 · new row · p23
`nbp_2026h2:p23:t0:r18`
> rary › 19 19.1 "Commercial & SME" Processing Charges Fresh, Renewals, Enhancements Proposals › 19.2 Non Utilization /Commitment Charges for Borrowers not Availing / Under Availing Sanctioned Limit. › 19.2.1 — Unutilized limit up to 100% 0.10% per month Unutilized limit up to 50% | c2: 0.06% per month

candidates in the old version:
1. p23 `nbp_2026h1:p23:t0:r19` — January to June 2026 › 19 1* › 19.2 Availing / Under Availing Sanctioned Limit. › 19.2.1 — ( Fund Limit Amount Charges | c2: Based)
2. p23 `nbp_2026h1:p23:t0:r20` — January to June 2026 › 19 1* › 19.2 Availing / Under Availing Sanctioned Limit. › 19.2.1 — Unutilized limit up to 100% Unutilized limit up to 50% | c2: 0.10% per month 0.06% per month
3. p6 `nbp_2026h1:p6:t0:r3` — DOMESTIC BANKING › Charges for ME Commercial Borrowers exceeding | c0: 19.4 | c2: 18
4. p24 `nbp_2026h1:p24:t1:r3` — January to June 2026 › Unutilized limit up to 500 0 0.030 0 per month › The Non Utilization / Commitment Charges will be recovered once a year along with last quarter's markup / at the time of renewal of existing limit and will be calculated on the average mon …
5. p23 `nbp_2026h1:p23:t0:r13` — January to June 2026 › 19 1* › 19.1 Processing Charges Fresh , Renewals, Enhancements Proposals ( Fund Based) › 19.1.2 — 75,000,001 100,000,000 100,000,001 125,000,000 125,000,001 150,000,000 above 1 00000000 1 (whichever is higher) 2,500 or 0.060% 15,000,000  …
6. p6 `nbp_2026h1:p6:t0:r1` — DOMESTIC BANKING › Non Utilization /Commitment Charges for Borrowers not Availing | c0: 19.2 | c2: 17

AI: align `2` · changes `none`

your label:
- align: `2`
- changes: `none`

---

### nbp_2026h1__2026h2 #36 · new row · p4
`nbp_2026h2:p4:t1:r32`
> DOMESTIC BANKING › Service Charges on Current Accounts — | 13 | c0: 17.1

candidates in the old version:
1. p4 `nbp_2026h1:p4:t0:r16` — DOMESTIC BANKING › J., | 2: 10 | iii: 13.1
2. p3 `nbp_2026h1:p3:t1:r2` — DOMESTIC BANKING › -Q)/Q | 3: 1 | id: 1(2)
3. p6 `nbp_2026h1:p6:t0:r4` — DOMESTIC BANKING › BLA Charges | c0: 21 | c2: 18
4. p19 `nbp_2026h1:p19:t0:r1` — January to June 2026 › Service Charges on Current Accounts (excluding Accounts that have been classified/ marked/ flagged as 'dormant', 'inoperative' or 'unclaimed') with monthly average balance below Rs.5000/- | c0: 17.1 | c2: Rs.50/ per month
5. p5 `nbp_2026h1:p5:t1:r2` — DOMESTIC BANKING › -éwdf | 3: 13 | hj: 17.6
6. p3 `nbp_2026h1:p3:t1:r6` — DOMESTIC BANKING › ..§;P | 3: 1 | id: 2

AI: align `u` · changes `` · b; index row

your label:
- align: `4`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · 17.1 service charges on current accounts

---

### nbp_2026h1__2026h2 #37 · new row · p11
`nbp_2026h2:p11:t0:r5`
> rer Adis › | (b) — Cross Border Credit Reports, Search Reports from Dub and Bradstreet, ICIL / BCIL etc. | c3: The cost will be recovered as per directives contained in .Instruction & 54/2011 dated 13/6/2011 or on Circular No.111/2003 dated 13-12 2003 revision made by respective Group.

candidates in the old version:
1. p12 `nbp_2026h1:p12:t1:r7` — January to June 2026 › No such charges will be recovered from the parties if Inspection of Godown by Regional Head Office Auditors / External Auditors and occasional surprise checking by Regional Headquarters etc. as it is a part of normal bank duty. Delivery  …
2. p9 `nbp_2026h1:p9:t0:r6` — January to June 2026 › (d) (Like dividend Collecting agent's charges if the Collecting bank is other than the Bank will be extra. › (0 — Returning Charges for Documentary & Clean Collections,In case the instruments are returned | c3: Rs.370/ +Courier Charges a …
3. p25 `nbp_2026h1:p25:t0:r6` — 6/dlI › 22.1 LETTER OF CREDIT › 22.1.3 — Revalidation Commlsslon. | c2: On expiry of L/C when the same IS Commission. revalidated, revalidation commission should be recovered as is applicable for opening of Fresh Letter of Credit, as in (l9.l.1) UPTO Rs. 1800/ …
4. p31 `nbp_2026h1:p31:t0:r8` — January to June 2026 › (g) — Charges for Cheques returned unpaid (when fault lies with the customer) to be recovered from the client on Whose behalf the instrument IS being collected and collecting bank will apply these charges. In case bearer cheque returned  …
5. p11 `nbp_2026h1:p11:t0:r3` — January to June 2026 › (b) — Cross Border Credit Reports, Search Reports from Dub and Bradstreet, ICIL / BCIL etc. | c3: The cost will be recovered as per directives contained in .Instruction Circular No.1 l 1/2003 dated 13 12 2003 & 54/2011 dated 13/6/2011 or …
6. p30 `nbp_2026h1:p30:t1:r17` — January to June 2026 › note | note: Note Service Charges @ 1.00 0 to be recovered from the customers in case cash deposited in FC Account is encashed /converted into Pak Rupees within 10 days from the date of such deposit. currencies.

AI: align `5` · changes `none`

your label:
- align: `5`
- changes: `none`

---

### nbp_2026h1__2026h2 #38 · new row · p11
`nbp_2026h2:p11:t0:r4`
> rer Adis › | 6.2 (a) — Directors search / Charge search / Local Credit Report / Independent stocks verification / independent credit report / Assets valuation. | c3: At actual, Minimum Rs.400/-

candidates in the old version:
1. p11 `nbp_2026h1:p11:t0:r2` — January to June 2026 › (3) — Independent stocks verification / independent credit report / Assets valuation. | c3: At actual, Minlmum Rs.400/
2. p16 `nbp_2026h1:p16:t0:r15` — January to June 2026 › General Terms & Conditions: _ › Valuation | c0: C | c3: At Actual
3. p19 `nbp_2026h1:p19:t0:r12` — January to June 2026 › Credit information report including credit report on foreign suppliers/ buyers. | c0: 17.9 | c2: Foreign correspondent/reporting agencies charges at actual + SWIFT Charges.
4. p32 `nbp_2026h1:p32:t1:r3` — January to June 2026 › 25 MISCELLANEOUS CHARGES › Postage/Fax/Courier/Swift | c2: At actual subject to Minimum, as under :-
5. p11 `nbp_2026h1:p11:t0:r1` — January to June 2026 › 6.2 — Directors search / Charge search / Local Credit Report | c3: basis with the approval of Head Office **
6. p16 `nbp_2026h1:p16:t0:r30` — January to June 2026 › General Terms & Condition lllllllllllll › Verification Charges | c0: 13.2 | c2: at actual to verification agency

AI: align `g 5,1` · changes `5: row_merge N | 1: row_merge N` · old had two rows; two old rows merged into 6.2 (a)

your label:
- align: `g 5,1`
- changes: `5: row_merge N | 1: row_merge N`

---

### nbp_2026h1__2026h2 #39 · new row · p5
`nbp_2026h2:p5:t1:r14`
> Sogn : › SUn | c0: 14 | c2: 17.17

candidates in the old version:
1. p17 `nbp_2026h1:p17:t1:r1` — January to June 2026 › General Terms & Condition llllllllll › Cash Withdrawal (Transaction cost for NBP customer using another bank ATM under l-LINK ATM/MNET ATM SWITCH Service ) | c0: 14.1 | c2: Rs.35 on 1 Link ATMs Free on NBP ATMs
2. p17 `nbp_2026h1:p17:t1:r4` — January to June 2026 › General Terms & Condition llllllllll › Receipt on OFF US ATM Cash Withdrawal/Balance Inquiry | c0: 14.4 | c2: Rs.4.67/
3. p6 `nbp_2026h1:p6:t0:r1` — DOMESTIC BANKING › Non Utilization /Commitment Charges for Borrowers not Availing | c0: 19.2 | c2: 17
4. p17 `nbp_2026h1:p17:t1:r3` — January to June 2026 › General Terms & Condition llllllllll › Mini Statement | c0: 14.3 | c2: Rs. 5.00 (NBP ATMs)
5. p17 `nbp_2026h1:p17:t1:r2` — January to June 2026 › General Terms & Condition llllllllll › Balance Inquiry ATM | c0: 14.2 | c2: Free on NBP ATMs Rs. 4.67/011 1 Link ATMs
6. p19 `nbp_2026h1:p19:t0:r17` — January to June 2026 › Account closing charges | c0: 17.14 | c2: Nil

AI: align `u` · changes `` · b

your label:
- align: `b m nbp_2026h1:p5:t1:r14`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · index row 17.17

---

### nbp_2026h1__2026h2 #40 · new row · p20
`nbp_2026h2:p20:t1:r20`
> July te December 2026 › | out of total Rs. 10/- per bill, Rs.5/- is NBP share and Rs.5/- is 1link share. purpose of Visa/Income-Tax,etc Bank Certificate for the Rs. 400/- + FED Flat per Certificate | c0: 17.27

candidates in the old version:
1. p19 `nbp_2026h1:p19:t0:r15` — January to June 2026 › Balance Confirmation Certificate (required by customers other than auditors) | c0: 17.12 | c2: Rs.300/ per certificate USD $2/ or equivalent in other currencies.
2. p12 `nbp_2026h1:p12:t1:r13` — January to June 2026 › Marking of lien on Securities issued by NBP for other banks | c0: 7.5 | c2: Rs.550/- (Flat) per customer
3. p20 `nbp_2026h1:p20:t1:r20` — January to June 2026 › Mailing charges for Cheque Book Actual. › Utility Bills Commision (Gas/Phone/Electricity) Note: These charges are part of the Utility bill amount, therefore customer will not be required to pay any additional charges on bank's counter. — …
4. p32 `nbp_2026h1:p32:t1:r13` — January to June 2026 › 25 MISCELLANEOUS CHARGES › 25.7 — Issuance of Busrness Performance certificate /with holding/Miscellaneous/certificate at customer's request | c2: Rs. 1000/ (Flat) per certificate.
5. p14 `nbp_2026h1:p14:t1:r2` — January to June 2026 › (i) — For Boxes and Packages. | c2: Rs.5/ per 100 cubic inches or any part thereof with a Minimum of Rs.400/ per quarter.
6. p32 `nbp_2026h1:p32:t1:r12` — January to June 2026 › 25 MISCELLANEOUS CHARGES › 25.6 — Issuance of proceeds certificate beyond one Year. | c2: Rs.500/ (Flat) per certificate.

AI: align `u` · changes ``

your label:
- align: `b 3`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · Bank Certificate row is inside the glued old row

---

### nbp_2026h1__2026h2 #41 · new row · p29
`nbp_2026h2:p29:t1:r16`
> July to December 2026 › Fa GAGES GL por A= LEGGE E rgd (1,500)0.12% 23.4.4 › (#FCY)p.a25% 3%+.KBOR (RCH/RH)OEAEE — ein S12 ERT EUAGTEU NOSTRO | c2: 23.6.1

candidates in the old version:
1. p22 `nbp_2026h1:p22:t0:r13` — January to June 2026 › -.¢"4:-'I | c2: 18.4
2. p30 `nbp_2026h1:p30:t0:r6` — January to June 2026 › 0L£¢,»500 | c3: 23.6.7
3. p10 `nbp_2026h1:p10:t0:r2` — January to June 2026 › >~.J'=1 | c2: 5.5
4. p15 `nbp_2026h1:p15:t0:r3` — January to June 2026 › : F '4 | c2: 11.2.1
5. p10 `nbp_2026h1:p10:t0:r12` — January to June 2026 › '1,j',.1l 'L5¢J§>:£ | c2: 6
6. p32 `nbp_2026h1:p32:t0:r2` — January to June 2026 › .. 6° | c2: 25

AI: align `u` · changes `` · b

your label:
- align: `b m nbp_2026h1:p29:t1:r16`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · 23.6.1

---

### nbp_2026h1__2026h2 #42 · new row · p20
`nbp_2026h2:p20:t0:r2`
> July te December 2026 › | ete BIG 2k FU 321- 010$250001= | 17 15 a: 1d

candidates in the old version:
1. p14 `nbp_2026h1:p14:t0:r8` — January to June 2026 › .:tJW.,:/12500/ L/1-l1"..l — (is) — ;)~.f .:[2.50¢;2.01 $3.00¢2.51 | c3: (iv)
2. p27 `nbp_2026h1:p27:t1:r6` — January to June 2026 › ¢»5:@.»1000/- — 2=l-&J»*"'~5¢»Q" '~/¢».}7~1*eJ»/ | c2: 22.2.7
3. p14 `nbp_2026h1:p14:t0:r7` — January to June 2026 › FED -l-;0V,/10000/-(U — (W. ) — 1.75;J 1.36 2.00¢1.76 | c3: (iii)
4. p14 `nbp_2026h1:p14:t0:r15` — January to June 2026 › @/&'£°'L M 6000/ — 7.»15L;5§i u | c3: 10.3 .
5. p19 `nbp_2026h1:p19:t1:r5` — January to June 2026 › Is 0 » 0 »0 o "<3~,§<3€-»500/ ' M 0,u&us$ 7/ — l.;.>»l:»1 | c2: 17.5
6. p10 `nbp_2026h1:p10:t0:r4` — January to June 2026 › .§I,£»/u,JJ~¢,:/6001 WJ~&0.40% — 2/5.623 | c2: (a)

AI: align `u` · changes `` · b

your label:
- align: `u`
- changes: ``

---

### nbp_2026h1__2026h2 #43 · new row · p17
`nbp_2026h2:p17:t1:r2`
> July to December 2026 › At actual General Terms & Conditions: › Balance Inquiry ATM | c0: 14.2 | c2: Free on NBP ATMs Rs. 4.67/on l-Link ATMs

candidates in the old version:
1. p16 `nbp_2026h1:p16:t0:r17` — January to June 2026 › General Terms & Conditions: _ › Property Taxes | c0: 12.6.3 | c3: At Actual
2. p16 `nbp_2026h1:p16:t0:r13` — January to June 2026 › General Terms & Conditions: _ › Income Estimation | c0: a | c3: At Actual
3. p17 `nbp_2026h1:p17:t1:r2` — January to June 2026 › General Terms & Condition llllllllll › Balance Inquiry ATM | c0: 14.2 | c2: Free on NBP ATMs Rs. 4.67/011 1 Link ATMs
4. p16 `nbp_2026h1:p16:t0:r12` — January to June 2026 › General Terms & Conditions: _ › Other Charges | c0: 12.6.2
5. p17 `nbp_2026h1:p17:t1:r4` — January to June 2026 › General Terms & Condition llllllllll › Receipt on OFF US ATM Cash Withdrawal/Balance Inquiry | c0: 14.4 | c2: Rs.4.67/
6. p16 `nbp_2026h1:p16:t0:r15` — January to June 2026 › General Terms & Conditions: _ › Valuation | c0: C | c3: At Actual

AI: align `3` · changes `none`

your label:
- align: `3`
- changes: `none`

---

### nbp_2026h1__2026h2 #44 · new row · p4
`nbp_2026h2:p4:t0:r29`
> DOMESTIC BANKING › 2 | c0: | 12 | yw#2: | 16

candidates in the old version:
1. p4 `nbp_2026h1:p4:t0:r12` — DOMESTIC BANKING › 1":~.W | 2: 10 | iii: 12.4
2. p4 `nbp_2026h1:p4:t0:r9` — DOMESTIC BANKING › <.f-9--6n; u='-Q4<_L5 .=.¢,l}IL | 2: 9 9 | iii: 12.1 12.2
3. p4 `nbp_2026h1:p4:t0:r7` — DOMESTIC BANKING › (W) JuNBP f5~Lfl»uJI,7L/QQ I | 2: g 9 | iii: 11.3 12
4. p4 `nbp_2026h1:p4:t0:r30` — DOMESTIC BANKING › H :.La Le | 2: 12 | iii: 16.1
5. p4 `nbp_2026h1:p4:t0:r29` — DOMESTIC BANKING › -t,',.&4.;.,P1..~.>f,f | 2: 12 | iii: 16
6. p4 `nbp_2026h1:p4:t0:r11` — DOMESTIC BANKING › ~fE'(3<'< | 2: 9 | iii: 12.3

AI: align `u` · changes `` · b

your label:
- align: `b 5`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · index 16

---

### nbp_2026h1__2026h2 #45 · new row · p3
`nbp_2026h2:p3:t0:r19`
> DOMESTIC BANKING › Sight Bills | c0: 5.4 | c2: | 3

candidates in the old version:
1. p3 `nbp_2026h1:p3:t1:r23` — DOMESTIC BANKING › (J)'¢-< | 3: 4 | id: 6.1
2. p3 `nbp_2026h1:p3:t1:r21` — DOMESTIC BANKING › Yljlsg | 3: 4 | id: 5.5
3. p3 `nbp_2026h1:p3:t1:r24` — DOMESTIC BANKING › ¢~;;J? | 3: 5 | id: 6.2
4. p3 `nbp_2026h1:p3:t1:r11` — DOMESTIC BANKING › £/JWf | 3: 2 | id: 4
5. p3 `nbp_2026h1:p3:t1:r16` — DOMESTIC BANKING › A | 3: 2 | id: 5
6. p3 `nbp_2026h1:p3:t1:r20` — DOMESTIC BANKING › J"~¢¢'lr | 3: 3 | id: 5.4

AI: align `6` · changes `none` · b; index row 5.4

your label:
- align: `6`
- changes: `none`

---

### nbp_2026h1__2026h2 #46 · new row · p22
`nbp_2026h2:p22:t0:r8`
> rary › - 1 — 9125= | c2: 18

candidates in the old version:
1. p22 `nbp_2026h1:p22:t0:r10` — January to June 2026 › *{J*fd::l.) /g}§L§§' | c2: 18.1
2. p17 `nbp_2026h1:p17:t0:r0` — January to June 2026 › ¢J,¢1§(.1f}¢_1 | c4: 14
3. p15 `nbp_2026h1:p15:t0:r3` — January to June 2026 › : F '4 | c2: 11.2.1
4. p19 `nbp_2026h1:p19:t1:r0` — January to June 2026 › 15151 -) | c2: 17
5. p22 `nbp_2026h1:p22:t0:r17` — January to June 2026 › .;;:€1 L/71§.¢§¢4.'1 — no»ufu2tu9 ¢ <g,L@fJsJg l§=¢°1»l¢.;J,/¢.r»50.:\,L.;,U"*ISI61¢;)}IL»L uJI9';QLL/:1g$4»50005.»,c» 5fusmf@»wf, | c2: 18.8 ca)
6. p10 `nbp_2026h1:p10:t0:r2` — January to June 2026 › >~.J'=1 | c2: 5.5

AI: align `u` · changes `` · b

your label:
- align: `b m nbp_2026h1:p22:t0:r8`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · same p22 fragment, c2 18

---

### nbp_2026h1__2026h2 #47 · new row · p28
`nbp_2026h2:p28:t1:r2`
> July to December 2026 › 24 — Consignments. | c2: UPTO 0.20% Flat Min PKR 2000/- Irrespective of Annual Import Volumes.***

candidates in the old version:
1. p18 `nbp_2026h1:p18:t1:r3` — January to June 2026 › IMPORT | c0: 16.1
2. p25 `nbp_2026h1:p25:t0:r8` — 6/dlI › 22.1 LETTER OF CREDIT › 22.1.5 — Approval from SBP from re import of consignment back to Pakistan. | c2: Rs.2,000/ (Flat) per case.
3. p31 `nbp_2026h1:p31:t1:r7` — January to June 2026 › SJ; l | c2: 24.2
4. p28 `nbp_2026h1:p28:t1:r3` — January to June 2026 › 22.4.3 — Import against advance payment to suppliers. | c2: + UPTO 0.200, Min PKR 2000/ SWIFT / FDD Charges
5. p28 `nbp_2026h1:p28:t1:r2` — January to June 2026 › 22.4.2 — Consignments. | c2: UPTO 0.20% Flat Min PKR 2000/- Irrespective of Annual Import Volumes.***
6. p25 `nbp_2026h1:p25:t0:r4` — 6/dlI › 22.1 LETTER OF CREDIT › 22.1.2 — Minimum Amount Per LC · Projected annual volume is | c2: UPTO Rs. 2000/

AI: align `5` · changes `none` · number garbled

your label:
- align: `5`
- changes: `none`

---

### nbp_2026h1__2026h2 #48 · new row · p5
`nbp_2026h2:p5:t1:r30`
> Sogn : › =, a EGF | c0: 15 15 | c2: 17.33 17.34

candidates in the old version:
1. p5 `nbp_2026h1:p5:t1:r31` — DOMESTIC BANKING › -iwlt | 3: 15 | hj: 17.34
2. p20 `nbp_2026h1:p20:t1:r0` — January to June 2026 › Issuance of Cheque Book (LCY/FCY) | c0: 17.15 (a) | c2: Rs. 16/- per leaf (plus excise duty if any)
3. p22 `nbp_2026h1:p22:t0:r1` — January to June 2026 › (J3¢.J¥34._»30) ww!,»Jg?»,»u»6/,z_¢/.J(9) » — A (20166u,z29éw88/2016/X/&w) gjbulg;)h;'x',,C€%;;!1§"',»»"** | c2: 17.37 17.38
4. p19 `nbp_2026h1:p19:t1:r0` — January to June 2026 › 15151 -) | c2: 17
5. p19 `nbp_2026h1:p19:t0:r16` — January to June 2026 › Issuance of new cheque book in lieu of lost cheque book (Rupee A/c only). These Charges are in addition to stop payment charges as prescribed above. | c0: 17.13 | c2: Rs.225/ per request plus excise duty if any.US$ 2/ in F.C Account.
6. p5 `nbp_2026h1:p5:t1:r32` — DOMESTIC BANKING › __,#"¥a4¢L7¢53é¢-.&f/,f&q | 3: 15 | hj: 17.35

AI: align `u` · changes `` · b

your label:
- align: `b 1`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · index 17.34

---

### nbp_2026h1__2026h2 #49 · new row · p4
`nbp_2026h2:p4:t1:r25`
> DOMESTIC BANKING › ATM Card Lost / Replacement Charges — [ 10 | c0: 14.4

candidates in the old version:
1. p3 `nbp_2026h1:p3:t1:r23` — DOMESTIC BANKING › (J)'¢-< | 3: 4 | id: 6.1
2. p4 `nbp_2026h1:p4:t0:r21` — DOMESTIC BANKING › .=»y,r¢¢3l | 2: 10 | iii: 14
3. p4 `nbp_2026h1:p4:t0:r12` — DOMESTIC BANKING › 1":~.W | 2: 10 | iii: 12.4
4. p6 `nbp_2026h1:p6:t0:r4` — DOMESTIC BANKING › BLA Charges | c0: 21 | c2: 18
5. p5 `nbp_2026h1:p5:t1:r14` — DOMESTIC BANKING › -*§}£}LF | 3: 14 | hj: 17.17
6. p3 `nbp_2026h1:p3:t1:r11` — DOMESTIC BANKING › £/JWf | 3: 2 | id: 4

AI: align `u` · changes `` · b

your label:
- align: `b m nbp_2026h1:p4:t0:r25`
- changes: `none`
- source: ai-best-guess (was unsure; not checked against the PDF) · index 14.4

---

### nbp_2026h1__2026h2 #50 · new row · p22
`nbp_2026h2:p22:t1:r23`
> rary › (a) The Folowing Free Services Will Be Availabale To NBP Choice Business Current A/C Custumers. › | PO/DD/CD & Bankers Cheque Free Unlimited › b — Free 25-Leaf Cheque Book per c Free ATM / Debit Card Issuance & Renewal * Free e Free Account Statements Free on demand without restriction g h Free Inter City Cheque Clearing (upon availbality) * Allotment of one free locker Free Waiver of annual rent on medium size locker for Business Account Free i Account Maintenance Charges j Free Unlimite …

candidates in the old version:
1. p20 `nbp_2026h1:p20:t1:r15` — January to June 2026 › Mailing charges for Cheque Book Actual. › (Govt of sindh) | c0: (H)
2. p7 `nbp_2026h1:p7:t0:r8` — applicable as per Law of Federal and Provincial Govt.) › (i) Issuance of Bankers Cheque (only for Account Holders) › (iii) Cancellation of Banker's Cheque (BC) › For Account holders only | c2: Rs. 450/
3. p23 `nbp_2026h1:p23:t0:r0` — January to June 2026 › d — Free Online Transactions (IBT/IBFT) e Free Account Statments f SMS Alert facility g Free inter city cheque clearing h Allotment of 1 free locker ( upon availability) * i Account Maintenance Charges j Same day clearing | c2: Free Free …
4. p22 `nbp_2026h1:p22:t1:r24` — January to June 2026 › 18 WAIVER OF CHARGES › 18.9 NBP Choice Business Current A/c & NBP Choice Individual Current A/c › Facility Free Issuance & Cancellation Of Frequency › C d — Issuance & Renewal * Free Online Transactions (Inter Branch e Fund Transfer, 1.e …
5. p23 `nbp_2026h1:p23:t0:r9` — January to June 2026 › note | note: 18.10 Rs.25,000 to qualify for incentives. Waiver of PayPak Debit Card annual fee on NBP Itmenan Current Account for the first year only
6. p22 `nbp_2026h1:p22:t1:r18` — January to June 2026 › (b) — applicable on NBP Asaan Current First cheque book (25 leaves) will be issued free of cost in case ofNBP Asaan Current and NBP Asaan Savings Account ca) The Folowing Free Services Will Be Availabale To NBP Choice Business Current A/ …

AI: align `4?` · changes `none ?`

your label:
- align: `4?`
- changes: `none ?`

---
