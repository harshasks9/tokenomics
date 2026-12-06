import Link from "next/link";
import type { Metadata } from "next";
import LevelTabs from "@/components/sellers-guide/LevelTabs";
import { headings, Markdown } from "@/lib/sellers-guide/markdown";
import { LEVELS, readLevel } from "@/lib/sellers-guide/levels";

export const metadata: Metadata = { title: "Seller guide: Microsoft and AWS (internal and confidential)" };

const KEY: [string, string][] = [
  ["hi", "High impact: changes the outcome of a deal"],
  ["med", "Medium impact: helps you qualify or position"],
  ["safe", "Customer-safe: public evidence, may be adapted"],
  ["int", "Internal only: never show a customer"],
  ["avoid", "Do not say: invites a counter Google loses"],
];

export default function Page() {
  const tabs = LEVELS.map((l) => {
    const md = readLevel(l);
    const toc = headings(md, 2);
    return {
      id: l.id,
      label: l.label,
      title: l.title,
      panel: (
        <>
          <div className="sg-levelhead">
            <div className="sg-eyebrow">{l.label}</div>
            <h2 className="sg-leveltitle">{l.title}</h2>
            <dl className="sg-meta">
              <div><dt>For</dt><dd>{l.audience}</dd></div>
              <div><dt>Reading time</dt><dd>{l.time}</dd></div>
              <div><dt>Goal</dt><dd>{l.goal}</dd></div>
            </dl>
            {toc.length > 2 ? (
              <nav className="sg-toc" aria-label={`${l.label} contents`}>
                {toc.map((h) => <a key={h.id} href={`#${h.id}`}>{h.text}</a>)}
              </nav>
            ) : null}
          </div>
          <Markdown source={md} className="sg-doc" />
        </>
      ),
    };
  });

  return (
    <>
      <header className="sg-hero">
        <div className="sg-wrap">
          <div className="sg-eyebrow">Google Cloud AI · Seller enablement · Microsoft and AWS</div>
          <h1 className="sg-title">Selling against Microsoft and AWS in AI: the seller guide</h1>
          <p className="sg-lede">
            Two competitive studies, Microsoft Ignite 2026 and AWS re:Invent 2026, cut down to what sellers need.
            Start at Level 100. Go deeper only as far as your role needs. Within each level, the most important points come first.
          </p>
          <ul className="sg-key" aria-label="Badge key">
            {KEY.map(([cls, text]) => {
              const [label, rest] = text.split(": ");
              return <li key={cls}><span className={`sg-badge ${cls}`}>{label}</span> {rest}</li>;
            })}
          </ul>
        </div>
      </header>
      <main className="sg-wrap sg-main">
        <LevelTabs tabs={tabs} />
        <p className="sg-note">
          Want the evidence behind a line? The full studies are at <Link href="/ignite" prefetch={false}>/ignite</Link> and{" "}
          <Link href="/reinvent" prefetch={false}>/reinvent</Link>.
        </p>
      </main>
    </>
  );
}
