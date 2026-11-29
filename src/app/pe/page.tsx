import fs from "node:fs";
import path from "node:path";
import Link from "next/link";
import PeApp from "@/components/pe/PeApp";
import TopBar from "@/components/pe/TopBar";

/**
 * JAPAC PE INTELLIGENCE — dashboard (output I). Static shell; the dataset is
 * public/pe/data/pe.json (built by scripts/pe/build.py from the cited research
 * in src/lib/pe/raw/), loaded client-side so the page stays light.
 */
function meta() {
  try {
    const raw = JSON.parse(fs.readFileSync(path.join(process.cwd(), "public", "pe", "data", "pe.json"), "utf8"));
    return raw.meta as { asOf: string; firms: number; portcos: number; sources: number; mvs: number; generated: string };
  } catch {
    return null;
  }
}

export default function PePage() {
  const m = meta();
  return (
    <>
      <TopBar />
      <header className="pe-hero">
        <div className="pe-wrap">
          <div className="pe-eyebrow">APAC &amp; Japan private equity · market intelligence &amp; portfolio mapping{m ? ` · as of ${m.asOf}` : ""}</div>
          <h1 className="pe-title">Who controls which businesses — and where one AI build can serve many portfolios</h1>
          <p className="pe-lede">
            {m ? `${m.firms} PE firms, ${m.portcos.toLocaleString("en-US")} active JAPAC portfolio companies, ${m.mvs} micro-verticals and ${m.sources.toLocaleString("en-US")} cited sources. ` : ""}
            Every holding links to its source; disclosed (D), reported (R), estimated (E) and assumed (A) figures are tagged. Start with the{" "}
            <b>firm × micro-vertical matrix</b>: it shows the two ways to distribute an AI solution — one-to-many through a sponsor, and one-to-many through a micro-vertical. The{" "}
            <Link href="/pe/briefing" prefetch={false}>executive briefing</Link> answers the nine strategic questions; the <Link href="/pe/method" prefetch={false}>method page</Link> holds every assumption.
          </p>
          <p style={{ display: "flex", gap: 8, flexWrap: "wrap", marginTop: 12 }}>
            <a className="pe-btn primary" href="/pe/downloads/japac-pe-intelligence.xlsx" download>Download the full dataset (Excel)</a>
            <Link className="pe-btn" href="/pe/method#downloads" prefetch={false}>CSV files</Link>
            <Link className="pe-btn" href="/pe/briefing" prefetch={false}>Read the executive briefing</Link>
          </p>
        </div>
      </header>
      <PeApp dataUrl="/pe/data/pe.json" />
      <footer className="pe-wrap pe-foot">
        Built from public sources only (firm portfolio pages, press releases, filings, company sites and reputable press). Not investment advice. Ownership percentages, private-company financials and fund-level exposure are often undisclosed and are shown as blank rather than guessed.
        {m ? ` Dataset generated ${m.generated}.` : ""}
      </footer>
    </>
  );
}
