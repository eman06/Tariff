"use client";
// F6: watch-list. Follow a service; when Flow B finds a change with impact V, C, A or S in a new version,
// the watcher gets an email (Resend; written to the outbox when no key is set). Owner: Umaima (Flow C).
import { useEffect, useState } from "react";
import { del, get, post } from "@/lib/api";

interface Watch { id: number; email: string; service: string; family: string | null; created_at: string }
interface CorpusFamily { family: string; bank: string; versions: number }
interface RunResult {
  pair: string; family: string | null; change_files: string[]; n_changes: number;
  alerts: { email: string; service: string; changes: string[]; status: "sent" | "dry_run" | "error"; error?: string }[];
}

const STATUS: Record<string, string> = { sent: "b-ok", dry_run: "b-idle", error: "b-bad" };

export default function WatchList() {
  const [watches, setWatches] = useState<Watch[] | null>(null);
  const [fams, setFams] = useState<CorpusFamily[]>([]);
  const [pairs, setPairs] = useState<string[]>([]);
  const [email, setEmail] = useState("");
  const [service, setService] = useState("");
  const [family, setFamily] = useState("");
  const [pair, setPair] = useState("");
  const [minConf, setMinConf] = useState("0.7");
  const [run, setRun] = useState<RunResult | null>(null);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  const load = () => get<Watch[]>("/watch").then(setWatches).catch((e) => setErr(String(e.message ?? e)));
  useEffect(() => {
    load();
    get<CorpusFamily[]>("/ask/families").then(setFams).catch(() => setFams([]));
    get<string[]>("/watch/pairs").then((p) => { setPairs(p); setPair((cur) => cur || p[0] || ""); }).catch(() => setPairs([]));
  }, []);

  async function act(fn: () => Promise<unknown>) {
    setBusy(true); setErr(null);
    try { await fn(); }
    catch (e: unknown) { setErr(e instanceof Error ? e.message : String(e)); }
    finally { setBusy(false); }
  }

  const add = (e: React.FormEvent) => {
    e.preventDefault();
    act(async () => { await post("/watch", { email: email.trim(), service: service.trim(), family: family || null }); setService(""); await load(); });
  };
  const remove = (id: number) => act(async () => { await del(`/watch/${id}`); await load(); });
  const runAlerts = (e: React.FormEvent) => {
    e.preventDefault();
    act(async () => setRun(await post<RunResult>("/watch/run", { pair: pair.trim(), min_confidence: Number(minConf) })));
  };
  const bank = (f: string | null) => (f ? fams.find((x) => x.family === f)?.bank ?? f : "any bank");

  return (
    <>
      <h1>Watch-list</h1>
      <p className="muted">Follow a service and get an email when a new version changes its amount, a condition, who it applies to, or its basis (impact V, C, A or S). Formatting-only changes are never sent.</p>
      <form className="card row" onSubmit={add}>
        <label style={{ flex: "1 1 260px" }}>Service<input required value={service} onChange={(e) => setService(e.target.value)} placeholder="debit card annual fee" /></label>
        <label>Bank<select value={family} onChange={(e) => setFamily(e.target.value)}>
          <option value="">any bank</option>
          {fams.map((f) => <option key={f.family} value={f.family}>{f.bank} ({f.family})</option>)}
        </select></label>
        <label>Email<input required type="email" value={email} onChange={(e) => setEmail(e.target.value)} placeholder="you@example.com" /></label>
        <button disabled={busy || !service.trim() || !email.trim()}>Watch</button>
      </form>
      {err && <div className="err">{err}</div>}

      <div className="card">
        {watches === null && !err && <p className="muted">Loading…</p>}
        {watches?.length === 0 && <p className="muted">No watches yet. Add one above.</p>}
        {watches && watches.length > 0 && (
          <table className="list">
            <thead><tr><th>Service</th><th>Bank</th><th>Email</th><th>Since</th><th></th></tr></thead>
            <tbody>{watches.map((w) => (
              <tr key={w.id}><td>{w.service}</td><td>{bank(w.family)}</td><td>{w.email}</td><td className="small muted">{w.created_at.slice(0, 10)}</td>
                <td><button className="ghost" disabled={busy} onClick={() => remove(w.id)}>Remove</button></td></tr>
            ))}</tbody>
          </table>
        )}
      </div>

      <form className="card" onSubmit={runAlerts}>
        <h2>Send alerts for a new version</h2>
        <p className="small muted">Matches the structural change records of a version pair against every watch above. Without RESEND_API_KEY on the server the emails go to data/flow_c/outbox.jsonl instead.</p>
        <div className="row">
          <label style={{ flex: "1 1 260px" }}>Version pair
            {pairs.length > 0
              ? <select value={pair} onChange={(e) => setPair(e.target.value)}>{pairs.map((p) => <option key={p} value={p}>{p}</option>)}</select>
              : <input value={pair} onChange={(e) => setPair(e.target.value)} placeholder="meezan_2025h2__meezan_2026h1" />}
          </label>
          <label>Min. alignment score<input type="number" min={0} max={1} step={0.05} value={minConf} onChange={(e) => setMinConf(e.target.value)} /></label>
          <button disabled={busy || !pair.trim()}>Run</button>
        </div>
        {pairs.length === 0 && <p className="small muted">No Flow B change records found on the server yet.</p>}
        {run && (
          <div className="kv" style={{ marginTop: 10 }}>
            <div><b>Pair</b> {run.pair} ({run.family ?? "family unknown: only any-bank watches match"})</div>
            <div><b>Change records</b> {run.n_changes} from {run.change_files.length ? run.change_files.join(", ") : "no file"}</div>
            {run.alerts.length === 0 ? <p className="muted">No watch matched a V/C/A/S change.</p> : (
              <table className="list"><thead><tr><th>Email</th><th>Service</th><th>Changes</th><th>Status</th></tr></thead>
                <tbody>{run.alerts.map((a, i) => (
                  <tr key={i}><td>{a.email}</td><td>{a.service}</td><td className="small">{a.changes.join(", ")}</td>
                    <td><span className={`badge ${STATUS[a.status]}`}>{a.status.replace("_", " ")}</span>{a.error && <span className="small"> {a.error}</span>}</td></tr>
                ))}</tbody></table>
            )}
          </div>
        )}
      </form>
    </>
  );
}
