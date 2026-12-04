import fs from "node:fs";
import path from "node:path";
import Link from "next/link";
import type { Metadata } from "next";
import { XLSX_HREF } from "@/components/japac-startups/DocPage";

export const metadata: Metadata = { title: "JAPAC startup AI book — Stage A overview (internal and confidential)" };

type Case = { total: number[]; recognised: number[]; cagr: number; by_region: Record<string, number[]>; by_comp: Record<string, number[]> };
type Summary = {
  as_of: string;
  target_rr: number;
  baseline_rr: number;
  required_cagr: number;
  variants: Record<string, Record<"cons" | "base" | "aggr", Case>>;
};

function load(): Summary {
  const p = path.join(process.cwd(), "src", "lib", "japac-startups", "model", "summary.json");
  return JSON.parse(fs.readFileSync(p, "utf8")) as Summary;
}

const m = (n: number) => Math.round(n).toLocaleString("en-US");
const usd = (n: number) => (n >= 1000 ? `$${(n / 1000).toFixed(2)}B` : `$${Math.round(n)}M`);
const pct = (x: number) => `${Math.round(x * 100)}%`;
const last = (a: number[]) => a[a.length - 1];

const CASES = [
  ["cons", "Conservative"],
  ["base", "Base"],
  ["aggr", "Aggressive"],
] as const;

const REGIONS: [string, string][] = [
  ["IN", "India"], ["SG", "Singapore"], ["KR", "Korea"], ["AU", "Australia"], ["TW", "Taiwan"], ["ID", "Indonesia"],
  ["HK", "Hong Kong"], ["CN-GG", "China-founded, going global"], ["TH", "Thailand"], ["VN", "Vietnam"], ["MY", "Malaysia"],
  ["NZ", "New Zealand"], ["PH", "Philippines"],
];

const COMPONENTS: [string, string][] = [
  ["a", "(a) Gemini"],
  ["b", "(b) Partner models in Model Garden"],
  ["c", "(c) TPU and GPU accelerators"],
  ["d", "(d) AI-attributable infrastructure"],
];

const DOCS = [
  { href: "/japac-startups/memo", k: "Stage A gate", t: "Feasibility memo", d: "One page: is $2B reachable, on what definition, by when, what must be true, and the five decisions needed." },
  { href: "/japac-startups/first-principles", k: "Phase 1", t: "First principles and Q1–Q12", d: "How startup AI spend works, and one-line answers to the twelve questions, global then regional." },
  { href: "/japac-startups/briefs/global", k: "Phase 2", t: "Global brief", d: "Venture money, AI-native economics, token prices, competing startup programmes and accelerator capacity." },
  { href: "/japac-startups/briefs/india", k: "Phase 2 · Market", t: "India", d: "The largest market in the base case, and the biggest share of founders billing from the US." },
  { href: "/japac-startups/briefs/korea", k: "Phase 2 · Market", t: "Korea", d: "Counts re-based to the broad definition; sovereign AI and chip builders treated separately." },
  { href: "/japac-startups/briefs/sea", k: "Phase 2 · Market", t: "Southeast Asia", d: "Singapore, Indonesia, Vietnam, the Philippines, Thailand and Malaysia, each as its own market." },
  { href: "/japac-startups/briefs/aunz", k: "Phase 2 · Market", t: "Australia and New Zealand", d: "A high spend level per company, a small pool, and data-residency demand." },
  { href: "/japac-startups/briefs/gcr", k: "Phase 2 · Market", t: "GCR (with/without layer)", d: "Hong Kong, Taiwan and China-founded companies going global, with the legal and product constraints applied layer by layer." },
];

export default function Page() {
  const s = load();
  const v = s.variants;
  const base = v.default.base;
  const fy29 = (k: string, c: "cons" | "base" | "aggr") => last(v[k][c].total);
  const gcrAdds = fy29("default", "base") - fy29("without_gcr", "base");
  const regions = REGIONS.map(([k, name]) => ({ k, name, val: last(base.by_region[k] ?? [0]) })).sort((a, b) => b.val - a.val);
  const regionTotal = regions.reduce((acc, r) => acc + r.val, 0);

  return (
    <>
      <header className="jsa-hero">
        <div className="jsa-wrap">
          <div className="jsa-eyebrow">Google Cloud AI · JAPAC (ex-Japan) startup AI consumption · Stage A review draft</div>
          <h1 className="jsa-title">Can the JAPAC AI startup book reach a $2B run rate by FY2029?</h1>
          <p className="jsa-lede">
            <strong>Not on the current definition</strong> [ESTIMATE·L]. The base case reaches {usd(fy29("default", "base"))} at exit FY2029,
            a {pct(base.cagr)} annual growth rate against the {pct(s.required_cagr)} that ten times the ${m(s.baseline_rr)}M baseline in three years needs.
            $2B by FY2029 needs seven families of assumptions at their aggressive values at once. The credible horizon is around FY2031 [HYPOTHESIS·L].
          </p>
          <div className="jsa-kpis">
            <div className="jsa-kpi"><div className="v">{usd(fy29("default", "base"))}</div><div className="l">Base case, exit FY2029 run rate</div></div>
            <div className="jsa-kpi"><div className="v">{usd(fy29("default", "cons"))}–{usd(fy29("default", "aggr"))}</div><div className="l">Range, conservative to aggressive</div></div>
            <div className="jsa-kpi"><div className="v">{pct(base.cagr)}</div><div className="l">Base growth a year; {pct(s.required_cagr)} needed for $2B</div></div>
            <div className="jsa-kpi"><div className="v">+${Math.round(gcrAdds)}M</div><div className="l">What GCR adds to the base case</div></div>
          </div>
        </div>
      </header>

      <main className="jsa-wrap">
        <section className="jsa-section">
          <h2 className="jsa-h">Scenarios</h2>
          <p className="jsa-sub">US$M exit run rate, counted by billing-account country. The ${m(s.baseline_rr)}M baseline is the exit FY2026 run rate.</p>
          <div className="jsa-table-wrap">
            <table>
              <thead>
                <tr>
                  <th>Scenario</th>
                  <th className="num">FY27</th>
                  <th className="num">FY28</th>
                  <th className="num">FY29</th>
                  <th className="num">Recognised FY29</th>
                  <th className="num">Growth a year</th>
                  <th className="num">FY29 without GCR</th>
                  <th className="num">FY29 if graduates leave</th>
                  <th className="num">FY29 by founder origin</th>
                </tr>
              </thead>
              <tbody>
                {CASES.map(([k, label]) => {
                  const c = v.default[k];
                  return (
                    <tr key={k} className={k === "base" ? "hl" : undefined}>
                      <td><strong>{label}</strong></td>
                      <td className="num">{m(c.total[1])}</td>
                      <td className="num">{m(c.total[2])}</td>
                      <td className="num"><strong>{m(c.total[3])}</strong></td>
                      <td className="num">{m(last(c.recognised))}</td>
                      <td className="num">{pct(c.cagr)}</td>
                      <td className="num">{m(fy29("without_gcr", k))}</td>
                      <td className="num">{m(fy29("graduates_leave", k))}</td>
                      <td className="num">{m(fy29("R3", k))}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </section>

        <section className="jsa-section">
          <h2 className="jsa-h">Where the base case comes from</h2>
          <p className="jsa-sub">Base case, exit FY2029 run rate, US$M.</p>
          <div className="jsa-cards" style={{ gridTemplateColumns: "repeat(auto-fit, minmax(300px, 1fr))" }}>
            <div className="jsa-table-wrap" style={{ margin: 0 }}>
              <table>
                <thead><tr><th>Market</th><th className="num">FY29</th><th className="num">Share</th></tr></thead>
                <tbody>
                  {regions.map((r) => (
                    <tr key={r.k}><td>{r.name}</td><td className="num">{r.val.toFixed(r.val < 50 ? 1 : 0)}</td><td className="num">{pct(r.val / regionTotal)}</td></tr>
                  ))}
                </tbody>
              </table>
            </div>
            <div>
              <div className="jsa-table-wrap" style={{ marginTop: 0 }}>
                <table>
                  <thead><tr><th>Component</th><th className="num">FY29</th></tr></thead>
                  <tbody>
                    {COMPONENTS.map(([k, name]) => <tr key={k}><td>{name}</td><td className="num">{m(last(base.by_comp[k]))}</td></tr>)}
                  </tbody>
                </table>
              </div>
              <p className="jsa-sub" style={{ marginTop: 12 }}>
                Credits, commits, Workspace and Gemini Enterprise seats are excluded. Existing accounts produce most of the book, so their usage growth is the
                largest single lever. Four markets (India, Korea, Singapore, Australia) hold about 80%.
              </p>
            </div>
          </div>
        </section>

        <section className="jsa-section">
          <h2 className="jsa-h">Decisions needed at this gate</h2>
          <p className="jsa-sub">Stage B (Phases 4–8) starts only after these are confirmed or corrected.</p>
          <ol className="jsa-decisions">
            <li><strong>Target date.</strong> Confirm it.</li>
            <li><strong>Attribution rule behind the $200M.</strong> Confirm it.</li>
            <li><strong>Graduates.</strong> Do they stay in the book?</li>
            <li><strong>Target.</strong> Plan to the aggressive case, or re-base to about $0.9B at FY2029 and $2B around FY2031?</li>
            <li><strong>[INPUT]s.</strong> Supply them, starting with net revenue retention by region and component.</li>
          </ol>
        </section>

        <section className="jsa-section">
          <h2 className="jsa-h">Documents</h2>
          <p className="jsa-sub">Every figure in these documents comes from the model; the workbook recalculates from its assumptions tab.</p>
          <div className="jsa-cards">
            {DOCS.map((d) => (
              <Link key={d.href} href={d.href} prefetch={false} className="jsa-card">
                <div className="k">{d.k}</div>
                <div className="t">{d.t}</div>
                <div className="d">{d.d}</div>
              </Link>
            ))}
            <a href={XLSX_HREF} download className="jsa-card">
              <div className="k">Phase 3 · Model</div>
              <div className="t">Spreadsheet model (.xlsx)</div>
              <div className="d">Bottom-up model with live formulas and a separate assumptions tab: cons/base/aggr values, each labelled and sourced.</div>
            </a>
          </div>
        </section>
      </main>
    </>
  );
}
