// OWNER: Umaima (Flow C). Reads experiment.json (contract: ExperimentResult); Pending until it exists.
import { Badge, MetricBars, PageHead, Pending, Section, StackedBars, Stat, StatusBadge, Table } from "@/components/ui";
import { fmt, load } from "@/lib/data";
import type { ExperimentResult } from "@/lib/types";

// report_c.py adds these fields next to the contract; they are optional so older files still load.
type ExperimentFile = ExperimentResult & {
  draft_labels?: boolean;
  unattributed_wrong_answers?: number;
  n_questions?: number;
  questions_per_type?: Record<string, number>;
};

const QTYPE_LABEL: Record<string, string> = {
  structure_only: "structure-only", text_visible: "text-visible", control: "control", all: "all",
};
const STAGES = [["E1", "c1", "E1 extraction"], ["E2", "c2", "E2 alignment"], ["E3", "c3", "E3 change typing"], ["E4", "c4", "E4 retrieval"], ["E5", "c5", "E5 answer"]] as const;

export default function Experiment() {
  const x = load<ExperimentFile>("experiment");
  return (
    <>
      <PageHead title="RQ2 · B1 vs B2 vs P" owner="Umaima · Flow C">
        Three conditions share the parser output, retriever, generator, prompt and k; only the change information differs.
        Each runs 3 times; each also runs in oracle mode on gold tables and gold changes.
      </PageHead>
      {!x ? (
        <Pending owner="Umaima" files={["experiment.json"]} contract="ExperimentResult" todo={[
          "Mean accuracy with 95% CI per condition × question type, pipeline and oracle",
          "McNemar per question and paired bootstrap (10,000) with Holm correction",
          "Error attribution: wrong answers per first failing stage E1–E5",
          "State clearly that 50 questions per type only detect large effects (A3 is a first result)",
        ]} />
      ) : (
        <ExperimentView x={x} />
      )}
    </>
  );
}

function ExperimentView({ x }: { x: ExperimentFile }) {
  const all = x.conditions.filter((c) => c.qtype === "all");
  const wrong = x.attribution.reduce((s, a) => s + a.wrong_answers, 0);
  return (
    <>
      <div className="grid">
        <Stat label="Runs per condition" value={x.runs} sub={`temperature ${x.temperature}`} />
        <Stat label="Model" value={<span style={{ fontSize: 16 }}>{x.model}</span>} />
        {x.n_questions != null && <Stat label="Test questions" value={x.n_questions}
          sub={x.questions_per_type ? Object.entries(x.questions_per_type).map(([k, v]) => `${v} ${QTYPE_LABEL[k] ?? k}`).join(", ") : undefined} />}
        <Stat label="Status" value={<StatusBadge status={x.status} />} sub={`last run ${fmt.date(x.updated)}`} />
        <Stat label="Question-label kappa"
          value={x.question_kappa?.status === "complete" && x.question_kappa.qtype_kappa != null
            ? <span>{fmt.num(x.question_kappa.qtype_kappa, 2)}</span> : <span className="muted">pending</span>}
          sub={x.question_kappa?.status === "complete"
            ? `qtype (agreement ${fmt.pct(x.question_kappa.qtype_agreement)}); keep ${fmt.num(x.question_kappa.keep_kappa, 2)} (agreement ${fmt.pct(x.question_kappa.keep_agreement)}) · n = ${x.question_kappa.n} · ${x.question_kappa.checkers.join(" vs ")}, before discussion`
            : "two checkers, 20% sample, computed before discussion"} />
      </div>

      <Section title="How much this experiment can show">
        <p className="small">
          {x.draft_labels && <><Badge kind="warn">draft labels</Badge>{" "}</>}
          With at most 50 paired questions per type, these tests can only detect large effects; a small real difference between
          conditions will look like noise here. A3 is a first result; A4&rsquo;s 400 questions are the real test.
          {x.draft_labels && " The questions are still drafts generated from extracted tables and not yet checked against the PDFs, so every number on this page is indicative."}
        </p>
      </Section>

      <Section title="Mean answer accuracy with 95% CI (all questions)"
        note="Per question, accuracy is averaged over the seeds; the interval is a bootstrap over questions (10,000 resamples).">
        <Table
          head={["Condition", "Mode", "Mean accuracy", "95% CI"]}
          num={[2, 3]}
          rows={all.map((c) => [c.condition, c.mode, <b key="m">{fmt.pct(c.mean_acc)}</b>, `${fmt.pct(c.ci95[0])} – ${fmt.pct(c.ci95[1])}`])}
        />
        <MetricBars items={all.map((c) => ({ label: `${c.condition} · ${c.mode}`, value: c.mean_acc, cls: c.mode === "oracle" ? "c3" : "c1" }))}
          format={(v) => fmt.pct(v)} />
        <p className="small muted">The gap between pipeline and oracle bars of one condition is what imperfect extraction and alignment cost; overlapping
          intervals between conditions mean this sample cannot separate them.</p>
      </Section>

      <Section title="Accuracy per condition and question type">
        <Table
          head={["Condition", "Mode", "Question type", "Mean accuracy", "95% CI"]}
          num={[3, 4]}
          rows={x.conditions.filter((c) => c.qtype !== "all").map((c) => [c.condition, c.mode, QTYPE_LABEL[c.qtype] ?? c.qtype,
            fmt.pct(c.mean_acc), `${fmt.pct(c.ci95[0])} – ${fmt.pct(c.ci95[1])}`])}
        />
        <p className="small muted">RQ2 predicts the largest gain for P on structure-only questions; a type with only a few questions gives a very wide
          interval, so its difference is not evidence either way.</p>
      </Section>

      <Section title="Paired tests (pipeline mode)"
        note="McNemar uses one outcome per question (correct in most seeds); the bootstrap uses the per-question mean over seeds. Δ = first condition minus second. All tests on this page are Holm-corrected together.">
        <Table
          head={["Comparison", "Question type", "Test", "Statistic", "p", "Holm p", "Δ accuracy"]}
          num={[3, 4, 5, 6]}
          rows={x.tests.map((t) => [t.comparison, QTYPE_LABEL[t.qtype] ?? t.qtype, t.test, fmt.num(t.statistic, 3), fmt.num(t.p_value, 4),
            t.p_holm < 0.05 ? <b key="h">{fmt.num(t.p_holm, 4)}</b> : fmt.num(t.p_holm, 4), fmt.pct(t.delta)])}
        />
        <p className="small muted">A Holm p below 0.05 means the difference is unlikely to be chance even after testing many comparisons; a larger p
          does not show the conditions are equal, only that this sample is too small to tell.</p>
      </Section>

      <Section title="Error attribution: first failing stage of each wrong pipeline answer"
        note="E1–E3 when the oracle answer to the same question, condition and seed is right but the pipeline answer is wrong (missing or misread cell, missing change record, wrong impact type); otherwise E4 if no gold cell was retrieved, else E5.">
        <StackedBars
          legend={STAGES.map(([, cls, l]) => [cls, l] as [string, string])}
          rows={[{ label: "wrong answers", total: wrong, parts: STAGES.map(([s, cls]) => [x.attribution.find((a) => a.stage === s)?.wrong_answers ?? 0, cls] as [number, string]), right: <>{wrong}</> }]}
        />
        {(x.unattributed_wrong_answers ?? 0) > 0 && (
          <p className="small">{x.unattributed_wrong_answers} wrong answers could not be attributed because the run did not record which cells were retrieved.</p>
        )}
        <p className="small muted">The bar shows where to spend effort first; it counts answers over all conditions and seeds, so one hard question
          can appear up to nine times.</p>
      </Section>
    </>
  );
}
