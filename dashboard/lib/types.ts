/**
 * Data contract for dashboard/data/*.json.
 *
 * Ownership (one file per owner, so nobody edits someone else's file):
 *   Eman    (Flow A)  e1.json, perf_a.json, errors_a.json
 *   Ali     (Flow B)  e2.json, e3.json, census.json, perf_b.json, errors_b.json
 *   Umaima  (Flow C)  parser.json, e4.json, e5.json, experiment.json, perf_c.json, errors_c.json
 *
 * Every file is produced by a script in that owner's flow folder from real
 * runs. Never type numbers in by hand: the viva can ask to regenerate them.
 */

export type Status = "complete" | "partial" | "not_run";

// ---------------------------------------------------------------- shared
export interface PerfRow {
  component: string;
  owner: string;
  unit: string;            // "seconds per page", "seconds per request", ...
  n: number;               // number of measured requests (say what n counts in `note`)
  median: number;
  p95: number;
  cost_usd_per_page?: number;
  cost_usd_per_request?: number;
  where: string;           // "local CPU", "Gemini 2.5 Flash API", ...
  note?: string;
}
export interface PerfFile { owner: string; updated: string; rows: PerfRow[] }

export interface ErrorCase {
  stage: "E1" | "E2" | "E3" | "E4" | "E5" | "parser";
  owner: string;
  status: "verified" | "candidate (unverified)" | "observed";
  item: string;            // page key, row pair, question id ...
  cause: string;           // short cause group, used to group failures
  detail: string;
  planned_fix: string;
}
export interface ErrorsFile { owner: string; updated: string; errors: ErrorCase[] }

// ---------------------------------------------------------------- Flow A (Eman)
export interface E1Result {
  component: string; owner: string; flow: "A"; updated: string; status: Status;
  corpus: { doc_id: string; bank: string | null; kind: string | null; period: string | null; pages: number }[];
  missing_documents: { doc_id: string; bank: string; reason: string }[];
  text_layer: { doc_id: string; pages: number; ok: number; scanned_ocr: number; ocr_noisy: number; empty: number; needs_vlm: number }[];
  text_layer_thresholds: Record<string, number>;
  parsers: {
    name: string; version?: string; status: "ok" | "not_run";
    docs: { doc_id: string; pages: number; tables: number; cells: number; parsed_values: number; pages_with_tables: number; seconds: number; sec_per_page: number }[];
    totals?: { pages: number; tables: number; cells: number; parsed_values: number; seconds: number };
  }[];
  agreement: null | { pages_compared: number; mean_cell_f1: number; median_cell_f1: number; pages_below_0_5: number; histogram: number[] };
  gold: {
    target_pages: number; sampled_test: number; sampled_dev: number; verified_test: number; verified_dev: number;
    metrics: { parser: string; pages: number; gold_cells: number; precision: number; recall: number; cell_f1: number; table_count_acc: number; shape_acc: number | null }[];
    draft_test?: number;
    provisional_metrics?: { parser: string; pages: number; gold_cells: number; precision: number; recall: number; cell_f1: number; table_count_acc: number; shape_acc: number | null }[];
    provisional_by_bank?: { bank: string; parser: string; pages: number; gold_cells: number; precision: number; recall: number; cell_f1: number }[];
    provisional_note?: string;
    protocol: string;
  };
  metric_definitions: Record<string, string>;
}

// ---------------------------------------------------------------- Flow B (Ali)
/** e2.json — alignment of tables/columns/rows between version pairs. */
export interface E2Result {
  component: string; owner: string; flow: "B"; updated: string; status: Status;
  version_pairs: { family: string; old: string; new: string; gold_row_pairs: number }[];
  methods: { name: "exact" | "hungarian" | "hungarian+llm"; level: "table" | "column" | "row"; precision: number; recall: number; f1: number; n: number }[];
  grey_zone: { thresholds: [number, number]; pairs_sent_to_llm: number; llm_accuracy: number | null };
}
/** e3.json — change detection and impact (N/V/C/A/S) classification. */
export interface E3Result {
  component: string; owner: string; flow: "B"; updated: string; status: Status;
  gold_changes: number;
  detection: { method: "text_diff" | "structural" | "structural_gold_alignment"; precision: number; recall: number; f1: number }[];
  operation_accuracy: number | null;
  impact: { method: "rules" | "api_fewshot" | "local_fewshot"; model?: string; macro_f1: number; per_class: Record<"N" | "V" | "C" | "A" | "S", number>; schema_valid_rate: number }[];
  confusion?: { labels: string[]; matrix: number[][]; method: string };
}
/** census.json — RQ1: how often are meaning-changing edits structural / mis-attributed by text diff. */
export interface CensusResult {
  owner: string; updated: string; status: Status;
  pairs: number; vcas_changes: number; structural: number; misattributed_by_text_diff: number;
  share: number; ci95: [number, number];
  by_pattern: { pattern: string; count: number }[];
}

// ---------------------------------------------------------------- Flow C (Umaima)
/** parser.json — question parsing (service, customer type, date interval). */
export interface ParserResult {
  owner: string; updated: string; status: Status; n: number;
  methods: { name: string; slot_exact_match: number; date_interval_exact_match: number; schema_valid_rate: number }[];
}
/** e4.json — retrieval. */
export interface E4Result {
  component: string; owner: string; flow: "C"; updated: string; status: Status; n_questions: number;
  methods: { name: "no_date_filter" | "date_filter"; recall_at_5: number; mrr: number; correct_version_at_5: number }[];
}
/** e5.json — answers per condition and question type. */
export interface E5Result {
  component: string; owner: string; flow: "C"; updated: string; status: Status; n_questions: number;
  rows: { condition: "B1" | "B2" | "P"; qtype: "structure_only" | "text_visible" | "control" | "all"; answer_acc: number; correct_version: number; date_correct: number; citation_correct: number; unsupported_rate: number; abstain_rate: number; false_change_rate?: number }[];
}
/** experiment.json — RQ2/RQ3 statistics, 3 runs, oracle. */
export interface ExperimentResult {
  owner: string; updated: string; status: Status; runs: number; temperature: number; model: string;
  conditions: { condition: "B1" | "B2" | "P"; mode: "pipeline" | "oracle"; qtype: string; mean_acc: number; ci95: [number, number] }[];
  tests: { comparison: string; qtype: string; test: "mcnemar" | "bootstrap"; statistic: number; p_value: number; p_holm: number; delta: number }[];
  attribution: { stage: "E1" | "E2" | "E3" | "E4" | "E5"; wrong_answers: number }[];
  question_kappa?: QuestionKappa;
}
/** Agreement of the two question checkers (flow_c/questions/kappa.py, copied into experiment.json by report_c.py).
 *  Computed before any discussion; "pending" until every sampled item is answered in both check sheets. */
export interface QuestionKappa {
  status: "pending" | "complete"; sample_size: number; checkers: string[]; n: number;
  qtype_kappa: number | null; keep_kappa: number | null; computed: string;
  qtype_agreement?: number; keep_agreement?: number;   // raw share of items labelled the same
}
