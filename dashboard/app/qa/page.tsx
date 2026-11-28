// OWNER: Umaima (Flow C). Reads parser.json, e4.json and e5.json; each section stays Pending until its file exists.
import { Badge, MetricBars, PageHead, Pending, Section, StatusBadge, Table } from "@/components/ui";
import { fmt, load } from "@/lib/data";
import type { E4Result, E5Result, ParserResult } from "@/lib/types";

// report_c.py adds these fields next to the contract; they are optional so older files still load.
type E5File = E5Result & { draft_labels?: boolean };

const CONDITIONS = ["B1", "B2", "P"] as const;
const QTYPES = ["structure_only", "text_visible", "control", "all"] as const;
const QTYPE_LABEL: Record<string, string> = {
  structure_only: "structure-only", text_visible: "text-visible", control: "control", all: "all",
};

export default function QA() {
  const parser = load<ParserResult>("parser"), e4 = load<E4Result>("e4"), e5 = load<E5File>("e5");
  return (
    <>
      <PageHead title="E4–E5 · Retrieval and answers" owner="Umaima · Flow C">
        Does retrieval return the right cell from the version valid on the question&rsquo;s date, and are the answers correct,
        correctly dated and correctly cited under conditions B1, B2 and P?
      </PageHead>

      {!parser ? (
        <Pending owner="Umaima" files={["parser.json"]} contract="ParserResult" todo={[
          "≥50 questions with gold slots (service, customer type, date interval)",
          "Regex date rules vs LLM extraction + code resolver: slot exact match, interval exact match",
        ]} />
      ) : (
        <Section title="Question parsing: LLM + date resolver vs regex baseline"
          note={<>n = {parser.n} labelled questions; last run {fmt.date(parser.updated)}. <StatusBadge status={parser.status} /></>}>
          <Table
            head={["Method", "Slot exact match", "Date interval exact match", "Schema-valid output"]}
            num={[1, 2, 3]}
            rows={parser.methods.map((m) => [m.name, fmt.pct(m.slot_exact_match), <b key="i">{fmt.pct(m.date_interval_exact_match)}</b>, fmt.pct(m.schema_valid_rate)])}
          />
          <MetricBars items={parser.methods.map((m, i) => ({ label: m.name, value: m.date_interval_exact_match, cls: `c${i + 1}` }))} format={(v) => fmt.pct(v)} />
          <p className="small muted">The bars compare how often each method resolves the question to exactly the gold date interval; in both methods
            the interval itself is computed by code, so a gap measures slot extraction, and with {parser.n} questions only large gaps are meaningful.</p>
        </Section>
      )}

      {!e4 ? (
        <Pending owner="Umaima" files={["e4.json"]} contract="E4Result" todo={[
          "Recall@5, MRR and correct-version@5 with and without the date filter",
        ]} />
      ) : (
        <Section title="Retrieval with and without the date filter"
          note={<>n = {e4.n_questions} test questions with gold cells; last run {fmt.date(e4.updated)}. <StatusBadge status={e4.status} /></>}>
          <Table
            head={["Method", "Recall@5", "MRR", "Correct version@5"]}
            num={[1, 2, 3]}
            rows={e4.methods.map((m) => [m.name.replace(/_/g, " "), fmt.pct(m.recall_at_5), fmt.num(m.mrr, 3), <b key="v">{fmt.pct(m.correct_version_at_5)}</b>])}
          />
          <MetricBars items={e4.methods.flatMap((m, i) => [
            { label: `${m.name.replace(/_/g, " ")} · recall@5`, value: m.recall_at_5, cls: `c${i + 1}` },
            { label: `${m.name.replace(/_/g, " ")} · version@5`, value: m.correct_version_at_5, cls: `c${i + 1}` },
          ])} format={(v) => fmt.pct(v)} />
          <p className="small muted">The same hybrid retriever runs twice; only the hard filter to the versions valid on the asked date differs, so the
            difference in correct-version@5 is what the validity model adds; it says nothing about whether the answer built on those cells is right.</p>
        </Section>
      )}

      {!e5 ? (
        <Pending owner="Umaima" files={["e5.json"]} contract="E5Result" todo={[
          "150 test questions (50 structure-only, 50 text-visible, 50 control)",
          "Per condition B1/B2/P and question type: accuracy, correct version, date, citation, unsupported-claim, abstention, false-change rate",
        ]} />
      ) : (
        <>
          <Section title="Answers per condition and question type"
            note={<>n = {e5.n_questions} test questions, pipeline mode, mean over seeds; last run {fmt.date(e5.updated)}.{" "}
              <StatusBadge status={e5.status} />{" "}{e5.draft_labels && <Badge kind="warn">draft labels</Badge>}</>}>
            {e5.draft_labels && (
              <p className="small"><Badge kind="warn">draft labels</Badge> The questions were generated from extracted tables and have not been
                checked against the PDFs yet, so these numbers are indicative only.</p>
            )}
            <Table
              head={["Condition", "Question type", "Answer acc.", "Correct version", "Date correct", "Citation correct", "Unsupported", "Abstained", "False change"]}
              num={[2, 3, 4, 5, 6, 7, 8]}
              rows={CONDITIONS.flatMap((c) => QTYPES.map((q) => e5.rows.find((r) => r.condition === c && r.qtype === q))
                .filter((r) => r != null)
                .map((r) => [r.condition, QTYPE_LABEL[r.qtype], <b key="a">{fmt.pct(r.answer_acc)}</b>, fmt.pct(r.correct_version), fmt.pct(r.date_correct),
                  fmt.pct(r.citation_correct), fmt.pct(r.unsupported_rate), fmt.pct(r.abstain_rate), fmt.pct(r.false_change_rate)]))}
            />
            <MetricBars
              items={QTYPES.filter((q) => q !== "all").flatMap((q) => CONDITIONS.map((c, i) => {
                const r = e5.rows.find((x) => x.condition === c && x.qtype === q);
                return { label: `${QTYPE_LABEL[q]} · ${c}`, value: r ? r.answer_acc : null, cls: `c${i + 1}` };
              }))}
              format={(v) => fmt.pct(v)}
            />
            <p className="small muted">Within a question type the three conditions see the same retrieved cells, so a gap between bars is the effect
              of the change information alone; at most 50 questions per type means only large gaps can be told apart from noise
              (the paired tests are on the experiment page).</p>
          </Section>

          <Section title="RQ3 · False &ldquo;this changed&rdquo; claims on control questions"
            note="Share of answers on unchanged rows that still claim a change. B2 sees every textual difference; P drops formatting-only (N) changes.">
            <MetricBars
              items={CONDITIONS.map((c, i) => {
                const r = e5.rows.find((x) => x.condition === c && x.qtype === "control");
                return { label: c, value: r?.false_change_rate ?? null, cls: `c${i + 1}` };
              })}
              format={(v) => fmt.pct(v)}
            />
            <p className="small muted">A lower bar for P than for B2 is the effect RQ3 asks about; it only covers the control questions in this set, and a
              condition can also lower the rate by abstaining more, so read it next to the abstention column above.</p>
          </Section>
        </>
      )}
    </>
  );
}
