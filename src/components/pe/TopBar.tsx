import Link from "next/link";

/** Shared header for the PE study. Absolute /pe/… links work on both aitokenomics.app/pe and pe.aitokenomics.app. */
export default function TopBar() {
  return (
    <div className="pe-top">
      <div className="pe-wrap pe-top-inner">
        <Link href="/pe" prefetch={false} className="pe-brand">JAPAC PE Intelligence</Link>
        <nav className="pe-toplinks" aria-label="Study pages">
          <Link href="/pe" prefetch={false}>Dashboard</Link>
          <Link href="/pe/briefing" prefetch={false}>Executive briefing</Link>
          <Link href="/pe/method" prefetch={false}>Method &amp; assumptions</Link>
          <a href="/pe/downloads/japac-pe-intelligence.xlsx" download>Excel</a>
          <Link href="/pe/method#downloads" prefetch={false}>CSV downloads</Link>
        </nav>
      </div>
    </div>
  );
}
