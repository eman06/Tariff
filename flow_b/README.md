# Flow B · Alignment and change typing (owner: Ali Mazhar, 23i-0796)

Input: canonical tables from Flow A (`data/canonical/<doc_id>.<parser>.json`, schema in `common/schema.py`).
Output: change records for Flow C (`data/flow_b/changes/<pair>.structural.<impact>.json` for condition P,
`<pair>.text_diff.json` for B2, same `ChangeRecord` shape), and `dashboard/data/e2.json`, `e3.json`, `census.json`,
`perf_b.json`, `errors_b.json`.

| file | what |
|---|---|
| `pairs.json` | 7 consecutive version pairs: 1 dev (Alfalah 2025 H1→H2), 6 test; `parser` per pair (NBP uses Docling) |
| `rows.py` | headings from the PDF, stitching across pages, label paths, copy-down, sub-item split, index/GL-code filtering |
| `align.py` | table → column → row cascade, Hungarian assignment, grey-zone LLM tie-break; methods `exact`, `hungarian`, `hungarian+llm` |
| `changes.py` | operation + impact (N/V/C/A/S); V and format-only N by rules on `ParsedValue`, the rest by the LLM classifier |
| `textdiff.py` | B2 baseline: one line per row with the header repeated, difflib line diff |
| `models.py` | Gemini 2.5 Flash (API, via OpenRouter when `OPENROUTER_API_KEY` is set) and Qwen3-8B (Ollama) behind one `ask()`; Pydantic-validated JSON, one retry, every real call logged to `data/flow_b/llm_calls.jsonl`; valid answers cached in `data/flow_b/llm_cache.jsonl` so re-runs give the same answers (`FLOW_B_NO_CACHE=1` to bypass) |
| `embed.py` | BGE-small sentence embeddings, or char 3-gram TF-IDF (`FLOW_B_EMBED=tfidf`, used in CI) |
| `gold/` | `GUIDELINES.md`, labelling tool, labelled alignments and changes |
| `eval_e2.py`, `eval_e3.py`, `census.py`, `report_b.py` | dashboard JSON; test split only. E3 also reports `structural_gold_alignment`: the same differ run on the gold links, a diagnostic that separates differ errors from alignment errors |
| `bench.py` | real LLM calls on the dev pair for latency/cost |
| `guides/` | what is left for teammates: [`GUIDE_UMAIMA.md`](guides/GUIDE_UMAIMA.md), [`GUIDE_EMAN.md`](guides/GUIDE_EMAN.md) (blind second labelling for kappa, shared-file review) |

## Run

```bash
python -m flow_a.download && python -m flow_a.run_extraction --parsers pymupdf docling
python -m flow_b.align --all --method hungarian           # data/flow_b/align/
python -m flow_b.changes --all --impact rules             # P records (use local_fewshot / api_fewshot for LLM impact)
python -m flow_b.textdiff --all                           # B2 records
python -m flow_b.census --meezan-check                    # recall vs Meezan's own change list (not labels)

# gold (read gold/GUIDELINES.md first)
python -m flow_b.gold.tool sample --pair <id> --n-old 60 --n-new 30
python -m flow_b.gold.tool label --pair <id>              # alignment labels
python -m flow_b.gold.tool changes --pair <id>            # change labels for the labelled units
python -m flow_b.gold.tool second --pair <id>             # 20% copy for the second labeller, then kappa
python -m flow_b.gold.tool status

# results
python -m flow_b.bench --backend local --n 30             # and --backend api with GEMINI_API_KEY in .env
python -m flow_b.eval_e2 && python -m flow_b.eval_e3 && python -m flow_b.census && python -m flow_b.report_b
```

Status of the gold: main labels are AI pre-labels checked by Ali against the PDFs (see `gold/GUIDELINES.md`). Blind 20%
copies for a second labeller are in `gold/*/<pair>.second.json`; kappa is pending until Umaima or Eman labels them:

```bash
python -m flow_b.gold.tool label   --pair <id> --second --who Umaima
python -m flow_b.gold.tool changes --pair <id> --second --who Umaima
python -m flow_b.gold.tool kappa
```

The local model needs `ollama serve` running with `qwen3:8b` pulled; on a CPU-only laptop one call takes 20–60 s, so the
first full `eval_e2` + `eval_e3` run takes about 3 hours (later runs reuse the cache).

Gold ids are row ids from `rows.py` (`<doc>:p<page>:t<k>:r<row>`). Changing the row builder after labelling can
orphan ids, so freeze `rows.py` before labelling a pair, or resample that pair.
