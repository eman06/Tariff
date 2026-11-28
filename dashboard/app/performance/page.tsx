// Shared page: merges perf_a.json (Eman), perf_b.json (Ali), perf_c.json (Umaima).
import { PageHead, Section, Table } from "@/components/ui";
import { fmt, loadAll } from "@/lib/data";
import type { PerfFile } from "@/lib/types";

export default function Performance() {
  const rows = loadAll<PerfFile>("perf_").flatMap((f) => f.rows);
  return (
    <>
      <PageHead title="Latency and cost">
        Median and 95th-percentile latency and cost per request for every AI component, measured on the running system.
        API costs use the provider&rsquo;s list price and the token counts logged in Langfuse.
      </PageHead>
      <Section title="Per component" note="Proposal targets: answer p95 ≤ 6 s and cost ≤ $0.005 per question.">
        {rows.length === 0 ? <p className="muted">No measurements yet.</p> : (
          <Table
            head={["Component", "Owner", "Unit", "n", "Median", "p95", "Cost (USD)", "Where", "Note"]}
            num={[3, 4, 5, 6]}
            rows={rows.map((r) => [r.component, r.owner, r.unit, r.n, fmt.num(r.median, 3), fmt.num(r.p95, 3),
              r.cost_usd_per_request != null ? `${fmt.num(r.cost_usd_per_request, 5)} / req` : r.cost_usd_per_page != null ? `${fmt.num(r.cost_usd_per_page, 5)} / page` : "—",
              r.where, r.note ?? ""])}
          />
        )}
      </Section>
    </>
  );
}
