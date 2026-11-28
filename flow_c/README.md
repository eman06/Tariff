# Flow C · Date-aware question answering (owner: Umaima, 23i-0790)

Input: canonical tables (Flow A) and change records (Flow B).
Output: cited answers or abstentions, email alerts, and `dashboard/data/parser.json`, `e4.json`, `e5.json`, `experiment.json`, `perf_c.json`, `errors_c.json`.

Scope for A3 (from the proposal, Sections 8, 13.7, 13.8):
1. Validity model: base versions, addenda as patches, withdrawn and upcoming status; all date arithmetic in code.
2. Question parser (LLM → structured slots) + deterministic date resolver.
3. Hybrid retrieval (BM25 + dense, RRF) over cell-rows, filtered to the valid version.
4. Generator with cell citations and a deterministic citation verifier; conditions B1, B2, P.
5. Evaluation: parser slot accuracy, E4 Recall@5/MRR/correct-version@5, E5 per condition and question type, RQ2 statistics (3 runs, oracle, McNemar, bootstrap, Holm), error attribution.
