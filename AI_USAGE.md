# AI tool usage

Required by the assignment (declaration of AI tools used for the proposal and the code). Each member fills in their own rows.

| Member | Tool | Used for | Files / commits |
|---|---|---|---|
| Eman Ihsan | | | |
| Ali Mazhar | Claude Code (Anthropic); Qwen3-8B via Ollama and Gemini 2.5 Flash at runtime | Claude Code drafted the Flow B code (row builder, alignment cascade, change typing, text-diff baseline, evaluation and report scripts, labelling tool, tests and the alignment dashboard page) and the labelling guideline, which I reviewed and ran. Claude also pre-labelled the Flow B gold sample (alignments and changes, `flow_b/gold/ai_prelabels.md`); I checked every item against the PDF and corrected it, and each gold item records the AI answer and whether I changed it. 34 items first marked unsure and an extra changed-rows sample (99 changes, used for impact typing only) are Claude's labels that I did not check; both are flagged in the data. Blind 20% second-labeller copies (no first labels, no AI answers) are prepared for Umaima or Eman; Cohen's kappa stays pending until they are labelled. Qwen3-8B and Gemini 2.5 Flash are runtime models for the grey-zone tie-break and the impact classifier, with every call logged in `data/flow_b/llm_calls.jsonl` | `flow_b/`, `dashboard/app/alignment`, `dashboard/data/{e2,e3,census,perf_b,errors_b}.json`; branch `flow-b/alignment` |
| Umaima | Claude Code (Anthropic) | Drafting Flow C code (validity model, date resolver, query parser, retrieval, answer generator and citation check, alerts, API router, ask/watch screens, experiment, statistics, dashboard pages) and drafting the parser and QA question sets, which are marked as unchecked drafts until reviewed | `flow_c/`, `api/flow_c.py`, `web/app/ask`, `web/app/watch`, `dashboard/app/qa`, `dashboard/app/experiment`; branches `flow-c/*` |
| Umaima | Manual / labelling tool | Flow B blind second labelling for three pairs (`alfalah_2025h2__2026h1`, `alfalah_2026h1__2026h2`, `meezan_2025h2__2026h1`; 30 alignment items, 30 change units) | `flow_b/gold/alignments/<pair>.second.json`, `flow_b/gold/changes/<pair>.second.json` for the three pairs |
| Umaima | Gemini 2.5 Flash via OpenRouter | Runtime model inside the product: query slot extraction and cited answer generation (logged in `data/flow_c/llm_calls.jsonl`) | `flow_c/llm.py`, `flow_c/query.py`, `flow_c/answer.py` |

Every member can explain the code in their own flow.
