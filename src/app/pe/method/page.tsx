import type { Metadata } from "next";
import DocPage from "@/components/pe/DocPage";

export const metadata: Metadata = { title: "Method & assumptions — JAPAC PE Intelligence", robots: { index: false, follow: false } };

const FILES: [string, string][] = [
  ["japac-pe-intelligence.xlsx", "Everything below in one workbook, plus the AI model assumptions and per-company workload sizing"],
  ["A-pe-firm-master.csv", "A · PE firm master — one row per firm"],
  ["B-portfolio-company-master.csv", "B · Portfolio company master — one row per unique operating company"],
  ["C-ownership-relationships.csv", "C · Ownership relationship master — firm × fund × company edges"],
  ["D-micro-vertical-master.csv", "D · Micro-vertical master — L1–L4 taxonomy with counts, financials and AI opportunity"],
  ["E-firm-x-micro-vertical.csv", "E · PE firm × micro-vertical matrix (company counts)"],
  ["F-country-x-micro-vertical.csv", "F · Country × micro-vertical matrix (company counts)"],
  ["G-ai-opportunity-matrix.csv", "G · AI opportunity matrix — micro-verticals ranked"],
  ["H-priorities.csv", "H · Top 25 firms, 25 micro-verticals, 100 companies, 20 lighthouses"],
  ["exited-investments.csv", "Exited and historical investments (kept out of every active count)"],
  ["sources.csv", "Every source with URL, publisher and access date"],
  ["coverage.csv", "Coverage and known gaps by firm and by country"],
];

export default function MethodPage() {
  return (
    <DocPage
      file="methodology.md"
      kicker="Research methodology, assumptions & audit trail"
      title="How the dataset and the AI model were built"
      after={
        <section id="downloads" className="pe-doc" style={{ marginTop: 30 }}>
          <h2>Downloads</h2>
          <ul>{FILES.map(([f, d]) => <li key={f}><a href={`/pe/downloads/${f}`} download>{f}</a> — {d}</li>)}</ul>
        </section>
      }
    />
  );
}
