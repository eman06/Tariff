# Flow B · Alignment and change typing (owner: Ali Mazhar, 23i-0796)

Input: canonical tables from Flow A (`data/canonical/<doc_id>.<parser>.json`, schema in `common/schema.py`).
Output: change records for Flow C, and `dashboard/data/e2.json`, `e3.json`, `census.json`, `perf_b.json`, `errors_b.json`.

Scope for A3 (from the proposal, Sections 13.4–13.6):
1. Alignment cascade: stitch → tables → columns → rows (label-path keys, Hungarian assignment, order ignored) → LLM tie-break only for scores in the grey zone → cell comparison on parsed values.
2. Operation typing by rules; impact N/V/C/A/S (V from parsed numbers after unit normalisation, C/A/S by LLM with Pydantic validation).
3. B2 baseline: text diff over Markdown tables with the header repeated in each row.
4. Evaluation: E2 alignment F1 (exact vs Hungarian vs +LLM), E3 change F1 (text diff vs structural) and impact macro-F1 (rules vs API few-shot vs local Qwen3), RQ1 census with Wilson CI.
