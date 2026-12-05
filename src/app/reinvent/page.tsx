import fs from "node:fs";
import path from "node:path";
import Link from "next/link";
import type { Metadata } from "next";
import { Markdown } from "@/lib/reinvent-2026/markdown";
import { availableDocs, readDoc, splitTitle, XLSX_HREF, type StudyDoc } from "@/lib/reinvent-2026/docs";

export const metadata: Metadata = { title: "AWS re:Invent 2026: competitive study overview (internal and confidential)" };

const GROUPS: [StudyDoc["group"], string][] = [
  ["start", "Start here"],
  ["deliverable", "The ten deliverables"],
  ["supporting", "Supporting analysis"],
];

function overview(): string | null {
  const p = path.join(process.cwd(), "src", "lib", "reinvent-2026", "deliverables", "00-overview.md");
  return fs.existsSync(p) ? splitTitle(readDoc("00-overview.md"), "").body : null;
}

const hasXlsx = () => fs.existsSync(path.join(process.cwd(), "public", XLSX_HREF.replace(/^\//, "")));

export default function Page() {
  const docs = availableDocs();
  const ov = overview();
  return (
    <>
      <header className="ri-hero">
        <div className="ri-wrap">
          <div className="ri-eyebrow">Google Cloud AI · Competitive intelligence · Leadership discussion draft</div>
          <h1 className="ri-title">AWS re:Invent 2026: what AWS got right, where Google is behind, and the game Google should play</h1>
          <p className="ri-lede">
            An evidence-based assessment of re:Invent 2026 (30 Nov to 4 Dec) against what Google Cloud and Google DeepMind ship today.
            Vendor statements on both sides are treated as claims until independently verified, and every material claim links to a dated source.
          </p>
        </div>
      </header>
      <main className="ri-wrap">
        {ov ? (
          <section className="ri-section">
            <Markdown source={ov} className="ri-doc" />
          </section>
        ) : null}
        <section className="ri-section">
          <h2 className="ri-h">Documents</h2>
          <p className="ri-sub">Read the executive readout and the six direct answers first. Each deliverable stands on its own and cites its sources.</p>
          {GROUPS.map(([g, label]) => {
            const items = docs.filter((d) => d.group === g);
            if (!items.length) return null;
            return (
              <div key={g}>
                <div className="ri-group">{label}</div>
                <div className="ri-cards">
                  {items.map((d) => (
                    <Link key={d.slug} href={`/reinvent/${d.slug}`} prefetch={false} className="ri-card">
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
              <div className="ri-group">Model</div>
              <div className="ri-cards">
                <a href={XLSX_HREF} download className="ri-card">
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
