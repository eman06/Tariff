"use client";
// Thin client for the FastAPI backend. Every call carries the Supabase access token when one is set.

export const API = (process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000").replace(/\/$/, "");

let token: string | null = null;
export function setAuthToken(t: string | null) { token = t; }

function headers(extra: Record<string, string> = {}): Record<string, string> {
  return token ? { ...extra, Authorization: `Bearer ${token}` } : extra;
}

async function check(r: Response) {
  if (!r.ok) {
    let msg = `${r.status} ${r.statusText}`;
    try { const j = await r.json(); if (j?.detail) msg = typeof j.detail === "string" ? j.detail : JSON.stringify(j.detail); } catch { /* not JSON */ }
    throw new Error(msg);
  }
  return r;
}

export async function get<T>(path: string): Promise<T> {
  return (await check(await fetch(`${API}${path}`, { headers: headers(), cache: "no-store" }))).json();
}

export async function post<T>(path: string, body: unknown): Promise<T> {
  return (await check(await fetch(`${API}${path}`, { method: "POST", headers: headers({ "Content-Type": "application/json" }), body: JSON.stringify(body) }))).json();
}

export async function del<T>(path: string): Promise<T> {
  return (await check(await fetch(`${API}${path}`, { method: "DELETE", headers: headers() }))).json();
}

export async function upload<T>(path: string, form: FormData): Promise<T> {
  return (await check(await fetch(`${API}${path}`, { method: "POST", headers: headers(), body: form }))).json();
}

/** Images need the auth header too, so fetch them and hand back an object URL. */
export async function imageUrl(path: string): Promise<string> {
  const r = await check(await fetch(`${API}${path}`, { headers: headers() }));
  return URL.createObjectURL(await r.blob());
}

// ---- types returned by the API (api/db.py, common/schema.py)
export interface Family { id: number; bank: string; name: string; doc_type: string; versions?: number }
export interface Job { id: number; state: "queued" | "running" | "done" | "failed"; step: string | null; error: string | null; seconds: number | null }
export interface Version {
  id: number; family_id: number; filename: string; period_label: string | null; effective_from: string | null; effective_to: string | null;
  date_source: string; kind: string; status: string; n_pages: number | null; parser: string | null; created_at: string;
}
export interface PageInfo { page: number; text_layer: "ok" | "scanned_ocr" | "ocr_noisy" | "empty"; needs_vlm: boolean; n_chars: number }
export interface ParsedValue { kind: string; amount?: number | null; currency?: string | null; rate_pct?: number | null; minimum?: number | null; maximum?: number | null; period?: string | null; unit_note?: string | null }
export interface Cell { row: number; col: number; text: string; row_span: number; col_span: number; is_header: boolean; value?: ParsedValue | null }
export interface Row { row: number; path: string[]; key: string }
export interface Footnote { marker: string; text: string; cells: [number, number][] }
export interface Table {
  table_id: string; page: number; bbox: [number, number, number, number] | null; n_rows: number; n_cols: number; header_rows: number;
  cells: Cell[]; section_heading: string | null; continued_from: string | null; label_cols: number[]; rows: Row[]; footnotes: Footnote[];
}
