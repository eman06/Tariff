import type { Metadata } from "next";
import Link from "next/link";
import "./globals.css";

export const metadata: Metadata = {
  title: "ChargeTrace · A3 evaluation",
  description: "Evaluation results for ChargeTrace (AI-4009 Assignment 3, R&D Product track)",
};

const NAV: [string, string, string][] = [
  ["/", "Overview", ""],
  ["/extraction/", "E1 Extraction", "Eman"],
  ["/alignment/", "E2–E3 Alignment & changes", "Ali"],
  ["/qa/", "E4–E5 Retrieval & answers", "Umaima"],
  ["/experiment/", "RQ2 Experiment", "Umaima"],
  ["/errors/", "Error analysis", "all"],
  ["/performance/", "Latency & cost", "all"],
];

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="shell">
          <nav className="side">
            <div className="brand">ChargeTrace<small>Struct-Diff RAG · A3 results</small></div>
            <ul>
              {NAV.map(([href, label, who]) => (
                <li key={href}><Link href={href}>{label}{who && <span>{who}</span>}</Link></li>
              ))}
            </ul>
            <div className="foot">
              AI-4009 Generative AI · FAST-NUCES<br />
              Umaima 23i-0790 · Eman Ihsan 23i-0530 · Ali Mazhar 23i-0796
            </div>
          </nav>
          <main>{children}</main>
        </div>
      </body>
    </html>
  );
}
