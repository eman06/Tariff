"use client";
// F5: ask screen. The answer states the value, the version and effective date used, the cited cells and what
// changed, or declines with the reason from the citation check. Owner: Umaima (Flow C).
import { useEffect, useState } from "react";
import { get, post } from "@/lib/api";

type Condition = "P" | "B1" | "B2";
interface Slice { start: string; end: string; doc_ids: string[]; upcoming: string[]; conflict: string[]; date_source: string }
interface Trace {
  parser?: "llm" | "regex"; family?: string; date_source?: string | null; change_files?: string[]; change_note?: string;
  interval?: { start: string; end: string; note: string; assumed_today: boolean; expression: string | null };
  slices?: Slice[]; hits?: { cell_id: string; score: number; value: string; row: string[]; column: string }[];
  stages?: Record<string, number>;
}
interface Answer {
  question: string; condition: Condition; value_text: string | null; version_used: string | null; effective_date: string | null;
  cited_cells: string[]; what_changed: string; claims_change: boolean; abstained: boolean; abstain_reason: string | null; text: string;
  verified: boolean; verify_note: string; model: string | null; latency_s: number | null; cost_usd: number | null; trace: Trace;
}
interface CorpusFamily { family: string; bank: string; versions: number }

const CONDITIONS: [Condition, string][] = [
  ["P", "P: structural change records"], ["B2", "B2: text-diff notes"], ["B1", "B1: no change information"],
];

export default function Ask() {
  const [question, setQuestion] = useState("");
  const [condition, setCondition] = useState<Condition>("P");
  const [family, setFamily] = useState("");
  const [today, setToday] = useState("");
  const [fams, setFams] = useState<CorpusFamily[]>([]);
  const [ans, setAns] = useState<Answer | null>(null);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  useEffect(() => { get<CorpusFamily[]>("/ask/families").then(setFams).catch(() => setFams([])); }, []);

  async function ask(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true); setErr(null); setAns(null);
    try { setAns(await post<Answer>("/ask", { question: question.trim(), condition, family: family || null, today: today || null })); }
    catch (e: unknown) { setErr(e instanceof Error ? e.message : String(e)); }
    finally { setBusy(false); }
  }

  const t = ans?.trace;
  const upcoming = t?.slices?.flatMap((s) => s.upcoming) ?? [];
  const conflict = t?.slices?.flatMap((s) => s.conflict) ?? [];
  return (
    <>
      <h1>Ask</h1>
      <p className="muted">Ask what a service cost on a date. The answer names the version and effective date it used and cites the table cell; if the citation does not check out, it declines.</p>
      <form className="card row" onSubmit={ask}>
        <label style={{ flex: "1 1 420px" }}>Question
          <input required value={question} onChange={(e) => setQuestion(e.target.value)} placeholder="What was Meezan's debit card annual fee in March 2026?" />
        </label>
        <label>Bank (corpus family)<select value={family} onChange={(e) => setFamily(e.target.value)}>
          <option value="">from the question</option>
          {fams.map((f) => <option key={f.family} value={f.family}>{f.bank} ({f.family}, {f.versions} versions)</option>)}
        </select></label>
        <label>As of (blank = today)<input type="date" value={today} onChange={(e) => setToday(e.target.value)} /></label>
        <label>Change information<select value={condition} onChange={(e) => setCondition(e.target.value as Condition)}>
          {CONDITIONS.map(([c, l]) => <option key={c} value={c}>{l}</option>)}
        </select></label>
        <button disabled={busy || !question.trim()}>{busy ? "Answering…" : "Ask"}</button>
      </form>
      {err && <div className="err">{err}</div>}

      {ans && (
        <div className="card">
          {ans.abstained ? (
            <>
              <h2><span className="badge b-warn">Declined</span></h2>
              <p>{ans.abstain_reason ?? ans.text}</p>
              {ans.verify_note && <p className="small muted">Citation check: {ans.verify_note}</p>}
            </>
          ) : (
            <>
              <h2 style={{ fontSize: 22 }}>{ans.value_text ?? "—"}{" "}
                <span className={`badge ${ans.verified ? "b-ok" : "b-bad"}`}>{ans.verified ? "citation checked" : "not verified"}</span>
              </h2>
              {ans.text && <p>{ans.text}</p>}
              <div className="kv">
                <div><b>Version used</b> {ans.version_used ?? "—"}</div>
                <div><b>Effective date</b> {ans.effective_date ?? "—"}{t?.date_source === "inferred" && " (inferred)"}</div>
                <div><b>Cited cells</b> {ans.cited_cells.length ? ans.cited_cells.map((c) => <code key={c} style={{ marginRight: 8 }}>{c}</code>) : "—"}</div>
                <div><b>What changed</b> {ans.what_changed || "—"}{ans.claims_change && <span className="badge b-idle" style={{ marginLeft: 6 }}>claims a change</span>}</div>
                {ans.verify_note && <div><b>Citation check</b> {ans.verify_note}</div>}
              </div>
            </>
          )}
          <div className="kv" style={{ marginTop: 10 }}>
            {t?.interval && <div><b>Period</b> {t.interval.start === t.interval.end ? t.interval.start : `${t.interval.start} → ${t.interval.end}`}
              {t.interval.expression && <> from “{t.interval.expression}”</>}{t.interval.note && <span className="muted"> · {t.interval.note}</span>}</div>}
            {t?.slices && t.slices.length > 0 && <div><b>Versions in force</b> {t.slices.map((s) => `${s.start} → ${s.end}: ${s.doc_ids.join(" + ")}`).join("; ")}</div>}
            {upcoming.length > 0 && <div><b>Upcoming</b> {upcoming.join(", ")}</div>}
            {conflict.length > 0 && <div className="err">Conflicting documents for these dates: {conflict.join(", ")}</div>}
            {ans.condition !== "B1" && <div><b>Change records</b> {t?.change_files?.length ? t.change_files.join(", ") : t?.change_note ?? "none"}</div>}
          </div>
          {t?.hits && t.hits.length > 0 && (
            <details className="small" style={{ marginTop: 8 }}><summary>{t.hits.length} retrieved cells</summary>
              <table className="list"><thead><tr><th>Cell</th><th>Row</th><th>Column</th><th>Value</th><th>Score</th></tr></thead>
                <tbody>{t.hits.map((h) => (
                  <tr key={h.cell_id}><td><code>{h.cell_id}</code></td><td>{h.row.join(" › ")}</td><td>{h.column}</td><td>{h.value}</td><td>{h.score.toFixed(3)}</td></tr>
                ))}</tbody></table>
            </details>
          )}
          <p className="small muted" style={{ marginTop: 10 }}>
            {ans.latency_s != null && <>Total {ans.latency_s.toFixed(2)} s</>}
            {t?.stages && <> ({Object.entries(t.stages).map(([k, v]) => `${k} ${v.toFixed(2)} s`).join(", ")})</>}
            {ans.cost_usd != null && <> · cost ${ans.cost_usd.toFixed(5)}</>}
            {ans.model && <> · {ans.model}</>}
            {t?.parser && <> · parsed by {t.parser === "llm" ? "LLM" : "regex fallback"}</>}
            {" · condition "}{ans.condition}
          </p>
        </div>
      )}
    </>
  );
}
