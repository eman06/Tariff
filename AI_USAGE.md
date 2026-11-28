# AI tool usage

Required by the assignment (declaration of AI tools used for the proposal and the code). Each member fills in their own rows.

| Member | Tool | Used for | Files / commits |
|---|---|---|---|
| Eman Ihsan | | | |
| Ali Mazhar | | | |
| Umaima | Claude Code (Anthropic) | Drafting Flow C code (validity model, date resolver, query parser, retrieval, answer generator and citation check, alerts, API router, ask/watch screens, experiment, statistics, dashboard pages) and drafting the parser and QA question sets, which are marked as unchecked drafts until reviewed | `flow_c/`, `api/flow_c.py`, `web/app/ask`, `web/app/watch`, `dashboard/app/qa`, `dashboard/app/experiment`; branches `flow-c/*` |
| Umaima | Gemini 2.5 Flash via OpenRouter | Runtime model inside the product: query slot extraction and cited answer generation (logged in `data/flow_c/llm_calls.jsonl`) | `flow_c/llm.py`, `flow_c/query.py`, `flow_c/answer.py` |

Every member can explain the code in their own flow.
