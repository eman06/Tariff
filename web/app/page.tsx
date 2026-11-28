"use client";
// F1 (part 1): document families. Owner: Eman (Flow A).
import Link from "next/link";
import { useEffect, useState } from "react";
import { type Family, get, post } from "@/lib/api";

export default function Families() {
  const [fams, setFams] = useState<Family[] | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [bank, setBank] = useState("");
  const [name, setName] = useState("");
  const [busy, setBusy] = useState(false);

  const load = () => get<Family[]>("/families").then(setFams).catch((e) => setErr(String(e.message ?? e)));
  useEffect(() => { load(); }, []);

  async function create(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true); setErr(null);
    try { await post("/families", { bank: bank.trim(), name: name.trim() || `${bank.trim()} Schedule of Charges` }); setBank(""); setName(""); await load(); }
    catch (e: unknown) { setErr(e instanceof Error ? e.message : String(e)); }
    finally { setBusy(false); }
  }

  return (
    <>
      <h1>Document families</h1>
      <p className="muted">A family is one bank&rsquo;s Schedule of Charges. Upload each half-yearly version and every addendum into it.</p>
      <form className="card row" onSubmit={create}>
        <label>Bank<input required value={bank} onChange={(e) => setBank(e.target.value)} placeholder="Meezan Bank" /></label>
        <label>Family name<input value={name} onChange={(e) => setName(e.target.value)} placeholder="Meezan Bank SOC (optional)" /></label>
        <button disabled={busy || !bank.trim()}>Create family</button>
      </form>
      {err && <div className="err">Could not reach the API: {err}</div>}
      <div className="card">
        {fams === null && !err && <p className="muted">Loading…</p>}
        {fams?.length === 0 && <p className="muted">No families yet. Create one above.</p>}
        {fams && fams.length > 0 && (
          <table className="list">
            <thead><tr><th>Bank</th><th>Family</th><th>Versions</th></tr></thead>
            <tbody>{fams.map((f) => (
              <tr key={f.id}><td>{f.bank}</td><td><Link href={`/families/${f.id}`}>{f.name}</Link></td><td>{f.versions ?? 0}</td></tr>
            ))}</tbody>
          </table>
        )}
      </div>
    </>
  );
}
