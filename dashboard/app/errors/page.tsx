// Shared page: merges errors_a.json (Eman), errors_b.json (Ali), errors_c.json (Umaima).
import { Badge, PageHead, Section, Table } from "@/components/ui";
import { loadAll } from "@/lib/data";
import type { ErrorsFile } from "@/lib/types";

const STAGES = ["E1", "E2", "E3", "parser", "E4", "E5"];

export default function Errors() {
  const files = loadAll<ErrorsFile>("errors_");
  const all = files.flatMap((f) => f.errors);
  const verified = all.filter((e) => e.status === "verified").length;
  const byCause = new Map<string, typeof all>();
  for (const e of all) byCause.set(`${e.stage} · ${e.cause}`, [...(byCause.get(`${e.stage} · ${e.cause}`) ?? []), e]);
  const groups = [...byCause.entries()].sort((a, b) => STAGES.indexOf(a[1][0].stage) - STAGES.indexOf(b[1][0].stage));

  return (
    <>
      <PageHead title="Error analysis">
        Failures grouped by cause and pipeline stage, each with a planned fix. Every wrong final answer is assigned to the
        first stage that failed (parse → align → change → retrieve → generate). The assignment asks for at least ten
        failure examples; <b>{verified}</b> verified and <b>{all.length - verified}</b> observed or candidate cases are listed so far.
      </PageHead>
      {groups.length === 0 && <p className="muted">No error files yet.</p>}
      {groups.map(([k, es]) => (
        <Section key={k} title={`${k} (${es.length})`}>
          <Table
            head={["Item", "Status", "What happened", "Planned fix", "Owner"]}
            rows={es.map((e) => [
              <code key="i">{e.item}</code>,
              <Badge key="s" kind={e.status === "verified" ? "ok" : e.status === "observed" ? "info" : "warn"}>{e.status}</Badge>,
              e.detail, e.planned_fix, e.owner,
            ])}
          />
        </Section>
      ))}
    </>
  );
}
