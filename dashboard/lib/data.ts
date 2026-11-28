import fs from "node:fs";
import path from "node:path";

const DIR = path.join(process.cwd(), "data");

/** Read dashboard/data/<name>.json at build time. Missing file -> null (shown as "not submitted"). */
export function load<T>(name: string): T | null {
  const f = path.join(DIR, `${name}.json`);
  if (!fs.existsSync(f)) return null;
  return JSON.parse(fs.readFileSync(f, "utf-8")) as T;
}

export function loadAll<T>(prefix: string): T[] {
  if (!fs.existsSync(DIR)) return [];
  return fs
    .readdirSync(DIR)
    .filter((f) => f.startsWith(prefix) && f.endsWith(".json"))
    .sort()
    .map((f) => JSON.parse(fs.readFileSync(path.join(DIR, f), "utf-8")) as T);
}

export const fmt = {
  pct: (x: number | null | undefined, d = 1) => (x == null ? "—" : `${(x * 100).toFixed(d)}%`),
  num: (x: number | null | undefined, d = 2) => (x == null ? "—" : x.toLocaleString("en-US", { maximumFractionDigits: d })),
  date: (iso: string) => new Date(iso).toLocaleString("en-GB", { dateStyle: "medium", timeStyle: "short", timeZone: "Asia/Karachi" }) + " PKT",
};
