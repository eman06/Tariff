"use client";
// F2: document viewer. Page image with table boxes on the left; the selected table as a grid on the
// right with label columns, parsed values, row paths and footnotes. Owner: Eman (Flow A).
import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useMemo, useState } from "react";
import { type Cell, type Family, type Job, type PageInfo, type Table, type Version, get, imageUrl } from "@/lib/api";

type VersionInfo = { version: Version; family: Family; job: Job | null; pages: PageInfo[] };
type Tables = { parser: string; parser_version: string; n_pages: number; tables: Table[] };

const LAYER: Record<string, [string, string]> = {
  ok: ["b-ok", "text layer OK"], scanned_ocr: ["b-warn", "scanned (OCR)"], ocr_noisy: ["b-bad", "noisy OCR"], empty: ["b-bad", "no text"],
};

function fmtValue(c: Cell): string {
  const v = c.value;
  if (!v) return "";
  const cur = v.currency ?? "";
  const bits = [v.kind];
  if (v.amount != null) bits.push(`${cur} ${v.amount.toLocaleString()}`);
  if (v.rate_pct != null) bits.push(`${v.rate_pct}%`);
  if (v.minimum != null) bits.push(`min ${v.minimum.toLocaleString()}`);
  if (v.maximum != null) bits.push(`max ${v.maximum.toLocaleString()}`);
  if (v.period) bits.push(v.period.replace("_", " "));
  if (v.unit_note) bits.push(v.unit_note);
  return bits.join(" · ");
}

function grid(t: Table): (Cell | null)[][] {
  const g: (Cell | null)[][] = Array.from({ length: t.n_rows }, () => Array(t.n_cols).fill(null));
  for (const c of t.cells) if (c.row < t.n_rows && c.col < t.n_cols) g[c.row][c.col] = c;
  return g;
}

export default function Viewer() {
  const { id } = useParams<{ id: string }>();
  const [info, setInfo] = useState<VersionInfo | null>(null);
  const [tabs, setTabs] = useState<Tables | null>(null);
  const [page, setPage] = useState(1);
  const [img, setImg] = useState<string | null>(null);
  const [size, setSize] = useState<{ width: number; height: number } | null>(null);
  const [sel, setSel] = useState<string | null>(null);
  const [cell, setCell] = useState<Cell | null>(null);
  const [err, setErr] = useState<string | null>(null);

  useEffect(() => {
    get<VersionInfo>(`/versions/${id}`).then(setInfo).catch((e) => setErr(e.message));
    get<Tables>(`/versions/${id}/tables`).then(setTabs).catch((e) => setErr(e.message));
  }, [id]);

  useEffect(() => {
    let url: string | null = null;
    setImg(null);
    imageUrl(`/versions/${id}/pages/${page}.png?dpi=110`).then((u) => { url = u; setImg(u); }).catch((e) => setErr(e.message));
    get<{ width: number; height: number }>(`/versions/${id}/pages/${page}/size`).then(setSize).catch(() => setSize(null));
    return () => { if (url) URL.revokeObjectURL(url); };
  }, [id, page]);

  const onPage = useMemo(() => tabs?.tables.filter((t) => t.page === page) ?? [], [tabs, page]);
  useEffect(() => { setSel(onPage[0]?.table_id ?? null); setCell(null); }, [onPage]);
  const table = onPage.find((t) => t.table_id === sel) ?? null;
  const n = info?.version.n_pages ?? tabs?.n_pages ?? 1;
  const pinfo = info?.pages.find((p) => p.page === page);
  const pagesWithTables = useMemo(() => new Set(tabs?.tables.map((t) => t.page) ?? []), [tabs]);

  if (err) return <div className="err">{err}</div>;
  return (
    <>
      <p className="small">{info && <Link href={`/families/${info.family.id}`}>← {info.family.name}</Link>}</p>
      <h1>{info?.version.period_label ?? info?.version.filename ?? "…"}</h1>
      <p className="muted small">
        {info?.version.kind} · {info?.version.status} · effective {info?.version.effective_from ?? "?"} → {info?.version.effective_to ?? "?"}
        {info?.version.date_source === "inferred" && " (inferred)"} · parsed with {tabs?.parser} {tabs?.parser_version} · {tabs?.tables.length ?? 0} tables
      </p>

      <div className="viewer">
        <div className="pagebox">
          <div className="pager">
            <button className="ghost" disabled={page <= 1} onClick={() => setPage(page - 1)}>‹ Prev</button>
            <span>Page {page} / {n}</span>
            <button className="ghost" disabled={page >= n} onClick={() => setPage(page + 1)}>Next ›</button>
            {pinfo && <span className={`badge ${LAYER[pinfo.text_layer][0]}`}>{LAYER[pinfo.text_layer][1]}</span>}
            {pinfo?.needs_vlm && <span className="badge b-warn">vision fallback</span>}
          </div>
          <div className="chips">
            {Array.from({ length: n }, (_, i) => i + 1).filter((p) => pagesWithTables.has(p)).slice(0, 80).map((p) => (
              <span key={p} className={`chip${p === page ? " on" : ""}`} onClick={() => setPage(p)}>{p}</span>
            ))}
          </div>
          <div className="pageimg">
            {img ? <img src={img} alt={`Page ${page}`} /> : <p className="muted">Rendering page…</p>}
            {img && size && onPage.map((t) => t.bbox && (
              <div key={t.table_id} className={`tbox${t.table_id === sel ? " on" : ""}`} onClick={() => setSel(t.table_id)} title={t.table_id}
                style={{ left: `${(t.bbox[0] / size.width) * 100}%`, top: `${(t.bbox[1] / size.height) * 100}%`,
                  width: `${((t.bbox[2] - t.bbox[0]) / size.width) * 100}%`, height: `${((t.bbox[3] - t.bbox[1]) / size.height) * 100}%` }} />
            ))}
          </div>
        </div>

        <div>
          {onPage.length === 0 && <div className="card"><p className="muted">No table found on this page{pinfo?.needs_vlm ? " — the page is scanned; the vision fallback should recover it." : "."}</p></div>}
          {onPage.length > 1 && (
            <div className="chips">{onPage.map((t, i) => (
              <span key={t.table_id} className={`chip${t.table_id === sel ? " on" : ""}`} onClick={() => setSel(t.table_id)}>Table {i + 1} ({t.n_rows}×{t.n_cols})</span>
            ))}</div>
          )}
          {table && (
            <div className="card">
              <h2>{table.section_heading ?? "Table"} <span className="muted small">{table.table_id}</span></h2>
              {table.continued_from && <p className="small muted">Continues {table.continued_from}</p>}
              <div className="grid"><table><tbody>
                {grid(table).map((row, r) => (
                  <tr key={r}>{row.map((c, k) => {
                    const cls = [r < table.header_rows ? "h" : table.label_cols.includes(k) ? "lab" : "val", cell && c && cell.row === c.row && cell.col === c.col ? "sel" : ""].join(" ");
                    return <td key={k} className={cls} onClick={() => setCell(c)} title={c ? fmtValue(c) : ""}>{c?.text}</td>;
                  })}</tr>
                ))}
              </tbody></table></div>
              {cell && (
                <div className="card kv">
                  <div><b>Cell</b> row {cell.row}, column {cell.col}: “{cell.text}”</div>
                  <div><b>Parsed value</b> {fmtValue(cell) || "— (label or free text)"}</div>
                  <div><b>Row path</b> {table.rows.find((r) => r.row === cell.row)?.path.join(" › ") ?? "— (header row)"}</div>
                </div>
              )}
              {table.footnotes.length > 0 && (
                <div className="small"><b>Footnotes</b><ul>{table.footnotes.map((f, i) => <li key={i}><code>{f.marker}</code> {f.text}{f.cells.length ? ` (${f.cells.length} cells)` : ""}</li>)}</ul></div>
              )}
              <details className="small"><summary>{table.rows.length} row paths (alignment keys used by Compare)</summary>
                <ul>{table.rows.map((r) => <li key={r.row}>{r.path.join(" › ")}</li>)}</ul>
              </details>
            </div>
          )}
        </div>
      </div>
    </>
  );
}
