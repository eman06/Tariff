import type { ReactNode } from "react";

export function PageHead({ title, owner, children }: { title: string; owner?: string; children?: ReactNode }) {
  return (
    <header className="pagehead">
      <h1>{title}</h1>
      {owner && <span className="owner">Owner: {owner}</span>}
      {children && <p className="lede">{children}</p>}
    </header>
  );
}

export function Section({ title, children, note }: { title: string; children: ReactNode; note?: ReactNode }) {
  return (
    <section className="card">
      <h2>{title}</h2>
      {note && <p className="muted small">{note}</p>}
      {children}
    </section>
  );
}

export function Stat({ label, value, sub }: { label: string; value: ReactNode; sub?: ReactNode }) {
  return (
    <div className="stat">
      <div className="stat-label">{label}</div>
      <div className="stat-value">{value}</div>
      {sub && <div className="stat-sub">{sub}</div>}
    </div>
  );
}

export function Badge({ kind, children }: { kind: "ok" | "warn" | "todo" | "info"; children: ReactNode }) {
  return <span className={`badge badge-${kind}`}>{children}</span>;
}

export function StatusBadge({ status }: { status?: string | null }) {
  if (!status) return <Badge kind="todo">not submitted</Badge>;
  if (status === "complete") return <Badge kind="ok">complete</Badge>;
  if (status === "partial") return <Badge kind="warn">partial</Badge>;
  return <Badge kind="todo">{status.replace("_", " ")}</Badge>;
}

/** Rows of a table; numbers right-aligned via the `num` column list. */
export function Table({ head, rows, num = [] }: { head: string[]; rows: ReactNode[][]; num?: number[] }) {
  return (
    <div className="tablewrap">
      <table>
        <thead>
          <tr>{head.map((h, i) => <th key={i} className={num.includes(i) ? "num" : ""}>{h}</th>)}</tr>
        </thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i}>{r.map((c, j) => <td key={j} className={num.includes(j) ? "num" : ""}>{c}</td>)}</tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

/** Horizontal stacked bars. Each segment: [value, css-class, label]. */
export function StackedBars({ rows, legend }: { rows: { label: string; parts: [number, string][]; total: number; right?: ReactNode }[]; legend: [string, string][] }) {
  return (
    <div>
      <div className="legend">{legend.map(([cls, l]) => <span key={cls}><i className={`sw ${cls}`} />{l}</span>)}</div>
      {rows.map((r) => (
        <div className="barrow" key={r.label}>
          <div className="barlabel">{r.label}</div>
          <div className="bar">
            {r.parts.filter(([v]) => v > 0).map(([v, cls], i) => (
              <span key={i} className={cls} style={{ width: `${(v / Math.max(r.total, 1)) * 100}%` }} title={`${v}`}>{v}</span>
            ))}
          </div>
          <div className="barright">{r.right}</div>
        </div>
      ))}
    </div>
  );
}

/** Simple bar chart for 0..1 metrics, grouped by method. */
export function MetricBars({ items, max = 1, format }: { items: { label: string; value: number | null; cls?: string }[]; max?: number; format: (v: number) => string }) {
  return (
    <div>
      {items.map((it) => (
        <div className="barrow" key={it.label}>
          <div className="barlabel">{it.label}</div>
          <div className="bar bar-track">
            {it.value != null && <span className={it.cls ?? "c1"} style={{ width: `${(it.value / max) * 100}%` }} />}
          </div>
          <div className="barright">{it.value == null ? "—" : format(it.value)}</div>
        </div>
      ))}
    </div>
  );
}

/** Placeholder shown until the owner commits their results file. */
export function Pending({ owner, files, contract, todo }: { owner: string; files: string[]; contract: string; todo: string[] }) {
  return (
    <section className="card pending">
      <h2>Waiting for {owner}&rsquo;s results</h2>
      <p>
        This page reads <code>{files.join(", ")}</code> from <code>dashboard/data/</code>. Nothing is shown until those files exist,
        so the dashboard never displays numbers that were not produced by a real run.
      </p>
      <p className="small">Contract: <code>{contract}</code> in <code>dashboard/lib/types.ts</code>.</p>
      <ul className="small">{todo.map((t) => <li key={t}>{t}</li>)}</ul>
    </section>
  );
}
