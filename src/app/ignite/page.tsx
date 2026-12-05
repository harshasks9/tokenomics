import fs from "node:fs";
import path from "node:path";
import Link from "next/link";
import type { Metadata } from "next";
import { Markdown } from "@/lib/ignite-2026/markdown";
import { availableDocs, readDoc, splitTitle, XLSX_HREF, type StudyDoc } from "@/lib/ignite-2026/docs";

export const metadata: Metadata = { title: "Microsoft Ignite 2026: competitive study overview (internal and confidential)" };

const GROUPS: [StudyDoc["group"], string][] = [
  ["start", "Start here"],
  ["deliverable", "The ten deliverables"],
  ["supporting", "Supporting analysis"],
];

function overview(): string | null {
  const p = path.join(process.cwd(), "src", "lib", "ignite-2026", "deliverables", "00-overview.md");
  return fs.existsSync(p) ? splitTitle(readDoc("00-overview.md"), "").body : null;
}

const hasXlsx = () => fs.existsSync(path.join(process.cwd(), "public", XLSX_HREF.replace(/^\//, "")));

export default function Page() {
  const docs = availableDocs();
  const ov = overview();
  return (
    <>
      <header className="ig-hero">
        <div className="ig-wrap">
          <div className="ig-eyebrow">Google Cloud AI · Competitive intelligence · Leadership discussion draft</div>
          <h1 className="ig-title">Microsoft Ignite 2026: what Microsoft got right, where Google is behind, and the game Google should play</h1>
          <p className="ig-lede">
            An evidence-based assessment of Microsoft Ignite 2026 (17 to 20 Nov) against what Google Cloud and Google DeepMind ship today.
            Vendor statements on both sides are treated as claims until independently verified, and every material claim links to a dated source.
          </p>
        </div>
      </header>
      <main className="ig-wrap">
        {ov ? (
          <section className="ig-section">
            <Markdown source={ov} className="ig-doc" />
          </section>
        ) : null}
        <section className="ig-section">
          <h2 className="ig-h">Documents</h2>
          <p className="ig-sub">Read the executive readout and the six direct answers first. Each deliverable stands on its own and cites its sources.</p>
          {GROUPS.map(([g, label]) => {
            const items = docs.filter((d) => d.group === g);
            if (!items.length) return null;
            return (
              <div key={g}>
                <div className="ig-group">{label}</div>
                <div className="ig-cards">
                  {items.map((d) => (
                    <Link key={d.slug} href={`/ignite/${d.slug}`} prefetch={false} className="ig-card">
                      <div className="k">{d.kicker}</div>
                      <div className="t">{d.title}</div>
                      <div className="d">{d.blurb}</div>
                    </Link>
                  ))}
                </div>
              </div>
            );
          })}
          {hasXlsx() ? (
            <>
              <div className="ig-group">Model</div>
              <div className="ig-cards">
                <a href={XLSX_HREF} download className="ig-card">
                  <div className="k">Download (.xlsx)</div>
                  <div className="t">Workload cost models</div>
                  <div className="d">Verified list prices, every assumption in its own cell, and formulas for the eight workload comparisons.</div>
                </a>
              </div>
            </>
          ) : null}
        </section>
      </main>
    </>
  );
}
