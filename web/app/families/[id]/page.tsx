"use client";
// F1 (part 2): versions of one family and the upload form. Owner: Eman (Flow A).
import Link from "next/link";
import { useParams } from "next/navigation";
import { useCallback, useEffect, useRef, useState } from "react";
import { type Family, type Job, type Version, get, upload } from "@/lib/api";

type Listing = { family: Family; versions: (Version & { job: Job | null })[] };

function JobBadge({ job }: { job: Job | null }) {
  if (!job) return <span className="badge b-idle">no job</span>;
  if (job.state === "done") return <span className="badge b-ok">ready{job.seconds != null ? ` · ${job.seconds}s` : ""}</span>;
  if (job.state === "failed") return <span className="badge b-bad" title={job.error ?? ""}>failed</span>;
  return <span className="badge b-warn">{job.state}{job.step ? `: ${job.step}` : ""}</span>;
}

export default function FamilyPage() {
  const { id } = useParams<{ id: string }>();
  const [data, setData] = useState<Listing | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const formRef = useRef<HTMLFormElement>(null);

  const load = useCallback(() => get<Listing>(`/families/${id}/versions`).then(setData).catch((e) => setErr(e.message)), [id]);
  useEffect(() => { load(); }, [load]);
  // poll while any job is still running
  useEffect(() => {
    if (!data?.versions.some((v) => v.job && (v.job.state === "queued" || v.job.state === "running"))) return;
    const t = setTimeout(load, 2500);
    return () => clearTimeout(t);
  }, [data, load]);

  async function submit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const fd = new FormData(e.currentTarget);
    for (const k of ["effective_from", "effective_to", "period_label", "base_version_id"]) if (!fd.get(k)) fd.delete(k);
    setBusy(true); setErr(null);
    try { await upload(`/families/${id}/versions`, fd); formRef.current?.reset(); await load(); }
    catch (e: unknown) { setErr(e instanceof Error ? e.message : String(e)); }
    finally { setBusy(false); }
  }

  const bases = data?.versions.filter((v) => v.kind === "base") ?? [];
  return (
    <>
      <p className="small"><Link href="/">← Families</Link></p>
      <h1>{data?.family.name ?? "…"}</h1>
      <p className="muted">{data?.family.bank}</p>

      <form ref={formRef} className="card" onSubmit={submit}>
        <h2>Upload a version</h2>
        <div className="row">
          <label>PDF<input name="file" type="file" accept="application/pdf" required /></label>
          <label>Period as printed<input name="period_label" placeholder="Jul–Dec 2025" /></label>
          <label>Effective from<input name="effective_from" type="date" /></label>
          <label>Effective to<input name="effective_to" type="date" /></label>
          <label>Kind<select name="kind" defaultValue="base">
            <option value="base">Base schedule</option><option value="addendum">Addendum</option><option value="changes_list">Bank&rsquo;s list of changes</option>
          </select></label>
          <label>Status<select name="status" defaultValue="in_force">
            <option value="in_force">In force</option><option value="superseded">Superseded</option><option value="upcoming">Upcoming</option><option value="withdrawn">Withdrawn</option>
          </select></label>
          <label>Addendum to<select name="base_version_id" defaultValue="">
            <option value="">—</option>{bases.map((b) => <option key={b.id} value={b.id}>{b.period_label ?? b.filename}</option>)}
          </select></label>
          <button disabled={busy}>{busy ? "Uploading…" : "Upload"}</button>
        </div>
        <p className="small muted">If you leave the dates empty they are marked as inferred and shown as such in answers.</p>
      </form>
      {err && <div className="err">{err}</div>}

      <div className="card">
        <h2>Versions</h2>
        {data?.versions.length === 0 && <p className="muted">No versions yet.</p>}
        {data && data.versions.length > 0 && (
          <table className="list">
            <thead><tr><th>Period</th><th>Effective</th><th>Kind</th><th>Status</th><th>Pages</th><th>Processing</th><th /></tr></thead>
            <tbody>{data.versions.map((v) => (
              <tr key={v.id}>
                <td>{v.period_label ?? v.filename}</td>
                <td>{v.effective_from ?? "—"} → {v.effective_to ?? "—"}{v.date_source === "inferred" && <span className="badge b-warn" style={{ marginLeft: 6 }}>inferred</span>}</td>
                <td>{v.kind}</td><td>{v.status}</td><td>{v.n_pages ?? "—"}</td>
                <td><JobBadge job={v.job} /></td>
                <td>{v.job?.state === "done" && <Link href={`/versions/${v.id}`}>Open viewer →</Link>}</td>
              </tr>
            ))}</tbody>
          </table>
        )}
      </div>
    </>
  );
}
