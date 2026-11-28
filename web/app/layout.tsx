import type { Metadata } from "next";
import Link from "next/link";
import "./globals.css";

export const metadata: Metadata = { title: "ChargeTrace", description: "Versioned bank Schedules of Charges: what changed, and what applied on any date" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <header className="top">
          <Link href="/" className="brand">ChargeTrace</Link>
          <nav>
            <Link href="/">Families</Link>
            <Link href="/compare">Compare</Link>
            <Link href="/ask">Ask</Link>
            <Link href="/watch">Watch-list</Link>
          </nav>
        </header>
        <main>{children}</main>
      </body>
    </html>
  );
}
