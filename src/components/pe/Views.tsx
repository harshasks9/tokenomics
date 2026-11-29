"use client";

import { useMemo, useState } from "react";
import { addTo, aiBase, downloadText, emptyAgg, fmtInt, fmtK, fmtRange, fmtUsdM, portcoCsvRows, toCsv, type Agg } from "@/lib/pe/explore";
import type { Firm, MicroVertical, PortCo } from "@/lib/pe/types";
import type { Ctx } from "./Detail";
import { Bars, Stat, Tag, useTip } from "./ui";

/* ---------------- Overview ---------------- */

export function Overview({ ctx, list }: { ctx: Ctx; list: PortCo[] }) {
  const { d } = ctx;
  const byCountry = useMemo(() => group(list, (p) => [p.hq]), [list]);
  const byL1 = useMemo(() => group(list, (p) => [ctx.mvById.get(p.mv)?.l1 ?? "Unclassified"]), [list, ctx.mvById]);
  const tot = useMemo(() => { const a = emptyAgg(); list.forEach((p) => addTo(a, p)); return a; }, [list]);
  const m = d.meta;
  return (
    <div className="pe-grid" style={{ gap: 16 }}>
      <div className="pe-grid c4">
        <Stat label="PE firms researched" value={m.firms} sub="top-40 by JAPAC presence; see Method for selection" />
        <Stat label="Counted JAPAC portfolio companies" value={fmtInt(tot.n)} sub={`confirmed active, non-passive · ${fmtInt(m.portcos)} recorded (${m.status.unverified ?? 0} unverified, ${m.status["exit-announced"] ?? 0} sale announced) · ${fmtInt(m.exited)} exits kept separately`} />
        <Stat label="Revenue of holdings (where disclosed)" value={fmtUsdM(tot.revenue, 0)} sub={`${tot.withRev} of ${tot.n} companies have a revenue figure`} />
        <Stat label="Modelled AI spend at maturity" value={fmtUsdM(tot.ai, 0)} sub={<>base case per year <Tag b="A" /> · {fmtUsdM(m.totals.ai[1], 0)} from {m.sizedCounted} companies sized on their own data, the rest peer-median estimates <Tag b="E" /> · range {fmtRange(m.totals.aiAdj)}</>} />
      </div>
      <div className="pe-grid c2">
        <div className="pe-card"><h3>Holdings by headquarters country</h3>
          <Bars rows={top(byCountry, 14).map(([k, a]) => ({ key: k, label: d.countryNames[k] ?? k, value: a.n }))} fmt={(v) => String(v)} />
        </div>
        <div className="pe-card"><h3>Holdings by industry (L1)</h3>
          <Bars rows={top(byL1, 14).map(([k, a]) => ({ key: k, label: k, value: a.n }))} fmt={(v) => String(v)} />
        </div>
      </div>
      <div className="pe-grid c2">
        <div className="pe-card"><h3>Largest JAPAC portfolios (counted holdings)</h3>
          <Bars rows={[...d.firms].sort((a, b) => b.stats.nActive - a.stats.nActive).slice(0, 15).map((f) => ({ key: f.id, label: f.name, value: f.stats.nActive, onClick: () => ctx.push({ kind: "firm", id: f.id }) }))} fmt={(v) => String(v)} />
          <p className="pe-small pe-muted" style={{ marginTop: 6 }}>Counted holdings: confirmed active, non-passive, JAPAC.</p>
        </div>
        <div className="pe-card"><h3>Micro-verticals with the most sponsors</h3>
          <Bars rows={[...d.mvs].sort((a, b) => b.stats.nFirms - a.stats.nFirms || b.stats.n - a.stats.n).slice(0, 15).map((mv) => ({ key: mv.id, label: `${mv.name} (${mv.stats.n} cos)`, value: mv.stats.nFirms, onClick: () => ctx.push({ kind: "mv", id: mv.id }) }))} fmt={(v) => `${v} firms`} />
        </div>
      </div>
      <p className="pe-note">Read this as a <b>cited sample, not a census</b>: it covers the JAPAC holdings that 40 firms disclose publicly, with financials where companies or credible press report them. Totals use counted holdings only (confirmed active, non-passive, JAPAC); switch <i>Scope</i> to see every recorded holding. Ownership percentages, private-company financials and fund-level exposure are the largest gaps (see the Coverage tab).</p>
    </div>
  );
}

/* ---------------- Firms ---------------- */

type FirmSort = "engage" | "aum" | "count" | "revenue" | "employees" | "influence" | "ai";
export function FirmsView({ ctx, list }: { ctx: Ctx; list: PortCo[] }) {
  const { d } = ctx;
  const [sort, setSort] = useState<FirmSort>("engage");
  const filteredCounts = useMemo(() => { const m = new Map<string, Agg>(); for (const p of list) for (const o of p.owners) { const a = m.get(o.firm) ?? emptyAgg(); if (!a.ids.includes(p.id)) addTo(a, p); m.set(o.firm, a); } return m; }, [list]);
  const key: Record<FirmSort, (f: Firm) => number> = {
    engage: (f) => -f.ranks.engage, aum: (f) => -(f.ranks.aum ?? 999), count: (f) => -f.ranks.count, revenue: (f) => -f.ranks.revenue,
    employees: (f) => -f.ranks.employees, influence: (f) => -f.ranks.influence, ai: (f) => f.stats.aiAdj[1],
  };
  const firms = [...d.firms].sort((a, b) => key[sort](b) - key[sort](a));
  const exportCsv = () => downloadText("pe-firms.csv", toCsv([
    ["firm_id", "name", "type", "hq", "japac_offices", "global_aum_usd_bn", "japac_aum", "japac_aum_ccy", "japac_aum_usd_bn", "japac_aum_definition", "dry_powder_est_usd_bn", "holdings_captured_all_statuses", "counted_holdings", "control", "minority", "exits_recorded", "holdings_revenue_gross_usd_m", "holdings_revenue_ownership_adj_usd_m", "employees_gross", "ai_base_usd_m", "influence_score", "rank_regional_aum", "rank_count", "rank_revenue", "rank_employees", "rank_influence", "rank_engage"],
    ...firms.map((f) => [f.id, f.name, f.type, f.hq, f.offices.join("; "), f.globalAum.v, f.japacAum.v, f.japacAum.ccy ?? null, f.japacAumUsdBn, f.japacAum.definition ?? null, f.dryPowder.v, f.stats.nCaptured, f.stats.nActive, f.stats.nControl, f.stats.nMinority, f.stats.nExited, Math.round(f.stats.revenueGross), Math.round(f.stats.revenueAttr), f.stats.employeesGross, Math.round(f.stats.ai[1] * 10) / 10, f.influence.score, f.ranks.aum, f.ranks.count, f.ranks.revenue, f.ranks.employees, f.ranks.influence, f.ranks.engage]),
  ]));
  const cols: { id: FirmSort; label: string }[] = [
    { id: "engage", label: "Engage rank" }, { id: "aum", label: "Regional AUM rank" }, { id: "count", label: "Holdings rank" }, { id: "revenue", label: "Revenue rank" }, { id: "employees", label: "Employees rank" }, { id: "influence", label: "Influence rank" }, { id: "ai", label: "AI base" },
  ];
  return (
    <div className="pe-card">
      <div style={{ display: "flex", justifyContent: "space-between", gap: 10, flexWrap: "wrap", marginBottom: 8 }}>
        <p className="pe-small pe-muted" style={{ maxWidth: 820 }}>Five independent rankings, as the brief asks: regional AUM (JAPAC-specific disclosures only; firms without one are unranked), counted holdings (confirmed active, non-passive), holdings revenue, holdings employees, and demonstrated influence — an index of <i>public</i> evidence, so firms that publish little are under-scored. AI is whole-company exposure: a co-owned company counts in full for each sponsor. &ldquo;Engage rank&rdquo; is the composite used for prioritisation. Counts in brackets reflect the current filters.</p>
        <button type="button" className="pe-btn" onClick={exportCsv}>Download firms (CSV)</button>
      </div>
      <div className="pe-table-wrap tall">
        <table>
          <thead><tr>
            <th>Firm</th><th>Type</th>
            <th className="num">JAPAC AUM (USD)</th><th className="num">Captured</th><th className="num">Counted</th><th className="num">Control</th><th className="num">Revenue</th><th className="num">Employees</th><th className="num">Influence (public evidence)</th><th className="num">AI exposure/yr</th>
            {cols.map((c) => <th key={c.id} className="num"><button type="button" className="pe-link" style={{ fontWeight: sort === c.id ? 800 : 600 }} onClick={() => setSort(c.id)}>{c.label}{sort === c.id ? " ▾" : ""}</button></th>)}
          </tr></thead>
          <tbody>{firms.map((f) => {
            const fc = filteredCounts.get(f.id);
            return (
              <tr key={f.id}>
                <td><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "firm", id: f.id })}><b>{f.name}</b></button></td>
                <td className="pe-small">{f.type}</td>
                <td className="num" title={f.japacAum.v != null ? `${f.japacAum.ccy ?? "USD"} ${f.japacAum.v}bn${f.japacAum.definition ? ` — ${f.japacAum.definition}` : ""}` : "No JAPAC-specific AUM disclosed"}>{f.japacAumUsdBn != null ? `$${f.japacAumUsdBn}bn` : "n/d"}</td>
                <td className="num" title={`${f.stats.nUnverified} unverified · ${f.stats.nExitAnnounced} sale announced · ${f.stats.nPassive} passive`}>{f.stats.nCaptured}</td>
                <td className="num">{f.stats.nActive}{fc && fc.n !== f.stats.nActive ? ` (${fc.n})` : ""}</td>
                <td className="num">{f.stats.nControl}</td>
                <td className="num">{fmtUsdM(f.stats.revenueGross, 0)}</td>
                <td className="num">{fmtK(f.stats.employeesGross)}</td>
                <td className="num">{f.influence.score}</td>
                <td className="num" title={`Sized from company data: ${fmtUsdM(f.stats.ai[1])}; incl. peer-median estimates: ${fmtUsdM(f.stats.aiAdj[1])}`}>{fmtUsdM(f.stats.aiAdj[1], 0)}</td>
                {cols.map((c) => <td key={c.id} className="num">{c.id === "ai" ? "" : (f.ranks[c.id as keyof Firm["ranks"]] ?? "—")}</td>)}
              </tr>
            );
          })}</tbody>
        </table>
      </div>
    </div>
  );
}

/* ---------------- Companies ---------------- */

export function CompaniesView({ ctx, list }: { ctx: Ctx; list: PortCo[] }) {
  const { d } = ctx;
  const [n, setN] = useState(100);
  const [sort, setSort] = useState<"ai" | "rev" | "emp" | "name">("ai");
  const sorted = useMemo(() => [...list].sort((a, b) => sort === "name" ? a.name.localeCompare(b.name) : sort === "rev" ? (b.rev.usd ?? -1) - (a.rev.usd ?? -1) : sort === "emp" ? (b.emp.v ?? -1) - (a.emp.v ?? -1) : aiBase(b) - aiBase(a)), [list, sort]);
  const sh = (k: typeof sort, l: string, num = true) => <th className={num ? "num" : undefined}><button type="button" className="pe-link" style={{ fontWeight: sort === k ? 800 : 600 }} onClick={() => setSort(k)}>{l}{sort === k ? " ▾" : ""}</button></th>;
  return (
    <div className="pe-card">
      <div style={{ display: "flex", justifyContent: "space-between", gap: 10, flexWrap: "wrap", marginBottom: 8 }}>
        <span className="pe-small pe-muted">{list.length} companies match the filters.</span>
        <button type="button" className="pe-btn" onClick={() => downloadText("pe-portfolio-companies-filtered.csv", toCsv(portcoCsvRows(d, sorted, ctx.mvById)))}>Download filtered list (CSV)</button>
      </div>
      <div className="pe-table-wrap tall">
        <table>
          <thead><tr>{sh("name", "Company", false)}<th>HQ</th><th>Sponsor(s)</th><th>Micro-vertical</th>{sh("rev", "Revenue")}{sh("emp", "Employees")}{sh("ai", "AI base/yr")}</tr></thead>
          <tbody>{sorted.slice(0, n).map((p) => (
            <tr key={p.id}>
              <td><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "pc", id: p.id })}><b>{p.name}</b></button>{p.status !== "active" && <span className="pe-chip">{p.status}</span>}<div className="pe-small pe-muted" style={{ maxWidth: 360 }}>{p.desc}</div></td>
              <td>{p.hq}</td>
              <td className="pe-small">{p.owners.map((o, i) => <span key={i}>{i ? ", " : ""}{ctx.firmById.get(o.firm)?.name ?? o.firm.replace(/^X-/, "")}<span className="pe-muted"> ({o.stake})</span></span>)}</td>
              <td className="pe-small"><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "mv", id: p.mv })}>{ctx.mvById.get(p.mv)?.name ?? p.mv}</button></td>
              <td className="num">{fmtUsdM(p.rev.usd)} {p.rev.basis ? <Tag b={p.rev.basis} /> : null}</td>
              <td className="num">{p.emp.v != null ? fmtK(p.emp.v) : "—"} {p.emp.estimated ? <Tag b="E" /> : null}</td>
              <td className="num">{p.ai.sized ? fmtUsdM(p.ai.total[1]) : p.ai.imputed ? <span title="Peer-median estimate — company scale not disclosed">~{fmtUsdM(p.ai.imputed.total[1])} <Tag b="E" /></span> : "n/s"}{!p.counted ? <span className="pe-chip" title="Not counted in totals: unverified, sale announced, passive minority or no JAPAC operations">not counted</span> : null}</td>
            </tr>
          ))}</tbody>
        </table>
      </div>
      {n < sorted.length && <p style={{ marginTop: 10 }}><button type="button" className="pe-btn" onClick={() => setN(n + 200)}>Show more ({sorted.length - n} remaining)</button></p>}
    </div>
  );
}

/* ---------------- Micro-verticals ---------------- */

export function MvView({ ctx, list }: { ctx: Ctx; list: PortCo[] }) {
  const { d } = ctx;
  const live = useMemo(() => group(list, (p) => [p.mv]), [list]);
  const [sort, setSort] = useState<"rank" | "n" | "firms" | "ai">("rank");
  const mvs = [...d.mvs].filter((m) => live.has(m.id)).sort((a, b) => sort === "rank" ? a.rank - b.rank : sort === "n" ? (live.get(b.id)?.n ?? 0) - (live.get(a.id)?.n ?? 0) : sort === "firms" ? b.stats.nFirms - a.stats.nFirms : b.aiAdj.total[1] - a.aiAdj.total[1]);
  const exportCsv = () => downloadText("pe-micro-verticals.csv", toCsv([
    ["mv_id", "industry_l1", "vertical_l2", "subvertical_l3", "micro_vertical_l4", "definition", "workload_profile", "companies", "sponsors", "countries", "revenue_usd_m", "employees", "hhi", "employees_per_usd_m", "process_similarity", "regulatory_complexity", "digital_maturity", "ai_low_usd_m", "ai_base_usd_m", "ai_high_usd_m", "ebitda_base_usd_m", "score_size", "score_ebitda", "score_repeatability", "score_feasibility", "score_speed", "composite", "rank", "repeatable_play"],
    ...d.mvs.map((m) => [m.id, m.l1, m.l2, m.l3, m.name, m.def, m.profile, m.stats.n, m.stats.nFirms, m.stats.nCountries, Math.round(m.stats.revenue), m.stats.employees, m.stats.hhi, m.stats.laborIntensity, m.attrs.similarity, m.attrs.regulatory, m.attrs.maturity, r1(m.aiAdj.total[0]), r1(m.aiAdj.total[1]), r1(m.aiAdj.total[2]), r1(m.aiAdj.ebitda[1]), m.scores.tam, m.scores.ebitda, m.scores.repeat, m.scores.feas, m.scores.speed, m.scores.composite, m.rank, m.play]),
  ]));
  const sh = (k: typeof sort, l: string) => <th className="num"><button type="button" className="pe-link" style={{ fontWeight: sort === k ? 800 : 600 }} onClick={() => setSort(k)}>{l}{sort === k ? " ▾" : ""}</button></th>;
  return (
    <div className="pe-card">
      <div style={{ display: "flex", justifyContent: "space-between", gap: 10, flexWrap: "wrap", marginBottom: 8 }}>
        <span className="pe-small pe-muted">{mvs.length} micro-verticals with holdings under the current filters ({d.mvs.length} in the taxonomy). The taxonomy was built from the companies found, not imposed in advance.</span>
        <button type="button" className="pe-btn" onClick={exportCsv}>Download taxonomy (CSV)</button>
      </div>
      <div className="pe-table-wrap tall">
        <table>
          <thead><tr>{sh("rank", "AI rank")}<th>Micro-vertical</th><th>Industry › vertical › sub-vertical</th>{sh("n", "Cos")}{sh("firms", "Sponsors")}<th className="num">Revenue</th>{sh("ai", "AI base/yr")}<th className="num">Repeat</th></tr></thead>
          <tbody>{mvs.map((m) => (
            <tr key={m.id}>
              <td className="num">{m.rank}</td>
              <td><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "mv", id: m.id })}><b>{m.name}</b></button></td>
              <td className="pe-small pe-muted">{m.l1} › {m.l2} › {m.l3}</td>
              <td className="num">{live.get(m.id)?.n ?? 0}</td><td className="num">{m.stats.nFirms}</td>
              <td className="num">{fmtUsdM(m.stats.revenue, 0)}</td><td className="num" title={`Sized: ${fmtUsdM(m.ai.total[1])}; ${m.aiAdj.imputed} companies carry a peer-median estimate`}>{fmtUsdM(m.aiAdj.total[1])}</td><td className="num">{m.scores.repeat}</td>
            </tr>
          ))}</tbody>
        </table>
      </div>
    </div>
  );
}

/* ---------------- AI opportunity ---------------- */

export function AiView({ ctx }: { ctx: Ctx }) {
  const { d } = ctx;
  const tip = useTip();
  const mvs = [...d.mvs].filter((m) => m.stats.n > 0).sort((a, b) => a.rank - b.rank);
  const W = 760, H = 420, P = 46;
  const maxAi = Math.max(1, ...mvs.map((m) => m.aiAdj.total[1]));
  const x = (v: number) => P + (v / 100) * (W - P - 16);
  const y = (v: number) => H - P - (Math.sqrt(v / maxAi)) * (H - P - 16);
  const r = (m: MicroVertical) => 4 + Math.sqrt(m.stats.n) * 2.2;
  const wl = new Map(d.workloads.map((w) => [w.id, w]));
  // Direct labels for the strongest dots only, skipping any that would collide with one already placed.
  const placed: { x: number; y: number; w: number }[] = [];
  const labels = [...mvs].sort((a, b) => b.scores.composite - a.scores.composite).slice(0, 14).flatMap((m) => {
    const cx = x(m.scores.repeat), cy = y(m.aiAdj.total[1]);
    const text = m.name.length > 30 ? `${m.name.slice(0, 29)}…` : m.name;
    const w = text.length * 6.2;
    const right = cx > W * 0.62;
    const lx = right ? cx - r(m) - 4 : cx + r(m) + 4;
    const box = { x: right ? lx - w : lx, y: cy, w };
    if (placed.some((p) => Math.abs(p.y - box.y) < 13 && box.x < p.x + p.w && p.x < box.x + box.w)) return [];
    placed.push(box);
    return [{ id: m.id, x: lx, y: cy + 4, anchor: (right ? "end" : "start") as "end" | "start", text }];
  }).slice(0, 8);
  return (
    <div className="pe-grid" style={{ gap: 16 }}>
      <div className="pe-card">
        <h3>Large market vs repeatable market</h3>
        <p className="pe-small pe-muted">Each dot is a micro-vertical (size = companies). Across: repeatability score (companies, sponsors, countries, process similarity, regulatory homogeneity). Up: modelled base-case AI spend at maturity (square-root scale). Top-right is where one build can be distributed many times.</p>
        <div style={{ overflowX: "auto" }}>
          <svg className="pe-scatter" viewBox={`0 0 ${W} ${H}`} width="100%" style={{ minWidth: 560, maxWidth: W }} role="img" aria-label="Scatter of micro-verticals: repeatability vs AI opportunity">
            {[0, 25, 50, 75, 100].map((t) => <g key={t}><line className="grid" x1={x(t)} x2={x(t)} y1={16} y2={H - P} /><text x={x(t)} y={H - P + 16} textAnchor="middle">{t}</text></g>)}
            {[0.1, 0.25, 0.5, 1].map((t) => <g key={t}><line className="grid" x1={P} x2={W - 16} y1={y(maxAi * t)} y2={y(maxAi * t)} /><text x={P - 6} y={y(maxAi * t) + 4} textAnchor="end">{fmtUsdM(maxAi * t, 0)}</text></g>)}
            <line className="axis" x1={P} x2={W - 16} y1={H - P} y2={H - P} />
            <text x={(W + P) / 2} y={H - 8} textAnchor="middle">Repeatability score →</text>
            {mvs.map((m) => (
              <circle key={m.id} cx={x(m.scores.repeat)} cy={y(m.aiAdj.total[1])} r={r(m)} tabIndex={0}
                onMouseMove={(e) => tip.show(e, <div><b>{m.name}</b><div>{m.stats.n} companies · {m.stats.nFirms} sponsors · {m.stats.nCountries} countries</div><div>AI base {fmtUsdM(m.aiAdj.total[1])}/yr (incl. estimates) · repeatability {m.scores.repeat}</div></div>)}
                onMouseLeave={tip.hide} onClick={() => ctx.push({ kind: "mv", id: m.id })} onKeyDown={(e) => { if (e.key === "Enter") ctx.push({ kind: "mv", id: m.id }); }} />
            ))}
            {labels.map((l) => <text key={l.id} x={l.x} y={l.y} textAnchor={l.anchor} style={{ fill: "var(--ink)" }}>{l.text}</text>)}
          </svg>
        </div>
        {tip.node}
      </div>
      <div className="pe-card">
        <h3>G · AI opportunity matrix — micro-verticals ranked</h3>
        <p className="pe-small pe-muted">AI and EBITDA columns include peer-median estimates (E) for companies whose scale is not public. Scores 0–100, each a percentile within the taxonomy. Composite = 25% size + 20% EBITDA impact + 30% repeatability + 15% feasibility + 10% speed to value. Weights are a judgement; change them in the Excel model.</p>
        <div className="pe-table-wrap tall"><table>
          <thead><tr><th className="num">#</th><th>Micro-vertical</th><th className="num">Cos / sponsors</th><th className="num">AI base/yr</th><th className="num">EBITDA base/yr</th><th className="num">Size</th><th className="num">EBITDA</th><th className="num">Repeat</th><th className="num">Feasible</th><th className="num">Speed</th><th className="num">Composite</th><th>Lead workloads</th></tr></thead>
          <tbody>{mvs.slice(0, 80).map((m) => (
            <tr key={m.id}>
              <td className="num">{m.rank}</td>
              <td><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "mv", id: m.id })}>{m.name}</button></td>
              <td className="num">{m.stats.n} / {m.stats.nFirms}</td><td className="num" title={`${Math.round(m.aiAdj.imputedShare * 100)}% from peer estimates`}>{fmtUsdM(m.aiAdj.total[1])}</td><td className="num">{fmtUsdM(m.aiAdj.ebitda[1])}</td>
              <td className="num">{m.scores.tam}</td><td className="num">{m.scores.ebitda}</td><td className="num">{m.scores.repeat}</td><td className="num">{m.scores.feas}</td><td className="num">{m.scores.speed}</td><td className="num"><b>{m.scores.composite}</b></td>
              <td className="pe-small">{m.ai.top.slice(0, 2).map((w) => wl.get(w)?.name ?? w).join(", ")}</td>
            </tr>
          ))}</tbody>
        </table></div>
      </div>
      <div className="pe-card">
        <h3>Workloads in the model</h3>
        <div className="pe-table-wrap"><table>
          <thead><tr><th>Workload</th><th>Revenue type</th><th>Time to production</th><th className="num">Complexity (1–5)</th><th>Data & integration</th><th>Regulatory watch-outs</th></tr></thead>
          <tbody>{d.workloads.map((w) => <tr key={w.id}><td><b>{w.name}</b></td><td>{w.kind}</td><td>{w.ttp}</td><td className="num">{w.complexity}</td><td className="pe-small">{w.data}</td><td className="pe-small">{w.reg}</td></tr>)}</tbody>
        </table></div>
      </div>
    </div>
  );
}

/* ---------------- Priorities ---------------- */

export function PrioritiesView({ ctx }: { ctx: Ctx }) {
  const { d } = ctx;
  const pr = d.priorities;
  return (
    <div className="pe-grid" style={{ gap: 16 }}>
      <div className="pe-grid c2">
        <div className="pe-card"><h3>Top 25 PE firms to engage</h3>
          <ol className="pe-small">{pr.firms.map((id) => { const f = ctx.firmById.get(id); return f ? <li key={id}><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "firm", id })}><b>{f.name}</b></button> — {f.stats.nActive} holdings · influence {f.influence.score} · AI base {fmtUsdM(f.stats.aiAdj[1], 0)}/yr</li> : null; })}</ol>
        </div>
        <div className="pe-card"><h3>Top 25 micro-verticals to build for</h3>
          <ol className="pe-small">{pr.mvs.map((id) => { const m = ctx.mvById.get(id); return m ? <li key={id}><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "mv", id })}><b>{m.name}</b></button> — {m.stats.n} cos · {m.stats.nFirms} sponsors · {m.play.split(".")[0]}</li> : null; })}</ol>
        </div>
      </div>
      <div className="pe-card"><h3>Top 20 potential lighthouse deployments</h3>
        <div className="pe-table-wrap"><table>
          <thead><tr><th className="num">#</th><th>Company</th><th>Sponsor(s)</th><th>Micro-vertical</th><th className="num">AI base/yr</th><th>Why a lighthouse</th></tr></thead>
          <tbody>{pr.lighthouses.map((l, i) => { const p = ctx.pcById.get(l.pc); return p ? (
            <tr key={l.pc}><td className="num">{i + 1}</td><td><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "pc", id: p.id })}><b>{p.name}</b></button> <span className="pe-muted pe-small">{p.hq}</span></td>
              <td className="pe-small">{p.owners.map((o) => ctx.firmById.get(o.firm)?.name ?? o.firm.replace(/^X-/, "")).join(", ")}</td>
              <td className="pe-small">{ctx.mvById.get(p.mv)?.name}</td><td className="num">{p.ai.sized ? fmtUsdM(p.ai.total[1]) : `~${fmtUsdM(p.ai.imputed?.total[1])}`}</td><td className="pe-small">{l.why}</td></tr>
          ) : null; })}</tbody>
        </table></div>
      </div>
      <div className="pe-card"><h3>Top 100 portfolio companies to target</h3>
        <p className="pe-small pe-muted">Score blends modelled AI opportunity (base), sponsor influence, micro-vertical repeatability, public AI/cloud evidence and data confidence. It ranks where to start a conversation — not a forecast of spend.</p>
        <div className="pe-table-wrap tall"><table>
          <thead><tr><th className="num">#</th><th>Company</th><th>HQ</th><th>Sponsor(s)</th><th>Micro-vertical</th><th className="num">Revenue</th><th className="num">AI base/yr</th><th className="num">Score</th></tr></thead>
          <tbody>{pr.portcos.map((id, i) => { const p = ctx.pcById.get(id); return p ? (
            <tr key={id}><td className="num">{i + 1}</td><td><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "pc", id })}>{p.name}</button></td><td>{p.hq}</td>
              <td className="pe-small">{p.owners.map((o) => ctx.firmById.get(o.firm)?.name ?? o.firm.replace(/^X-/, "")).join(", ")}</td>
              <td className="pe-small">{ctx.mvById.get(p.mv)?.name}</td><td className="num">{fmtUsdM(p.rev.usd)}</td><td className="num">{p.ai.sized ? fmtUsdM(p.ai.total[1]) : `~${fmtUsdM(p.ai.imputed?.total[1])}`}</td><td className="num">{p.score}</td></tr>
          ) : null; })}</tbody>
        </table></div>
      </div>
    </div>
  );
}

/* ---------------- Coverage ---------------- */

export function CoverageView({ ctx }: { ctx: Ctx }) {
  const { d } = ctx;
  return (
    <div className="pe-grid c2">
      <div className="pe-card"><h3>Coverage by firm</h3>
        <div className="pe-table-wrap tall"><table>
          <thead><tr><th>Firm</th><th className="num">Listed by firm</th><th className="num">Captured</th><th className="num">With revenue</th><th className="num">With execs</th><th>Known gaps</th></tr></thead>
          <tbody>{d.coverage.byFirm.map((c) => <tr key={c.firm}><td>{ctx.firmById.get(c.firm)?.name ?? c.firm}{c.page ? <> <a href={c.page} target="_blank" rel="noreferrer noopener" className="pe-small">portfolio↗</a></> : null}</td><td className="num">{c.listed ?? "n/d"}</td><td className="num">{c.captured}</td><td className="num">{c.revenue}</td><td className="num">{c.execs}</td><td className="pe-small">{c.gaps}</td></tr>)}</tbody>
        </table></div>
      </div>
      <div className="pe-card"><h3>Coverage by headquarters country</h3>
        <div className="pe-table-wrap"><table>
          <thead><tr><th>Country</th><th className="num">Companies</th><th className="num">With revenue</th><th className="num">With headcount</th><th className="num">Sponsors</th></tr></thead>
          <tbody>{d.coverage.byCountry.map((c) => <tr key={c.country}><td>{d.countryNames[c.country] ?? c.country}</td><td className="num">{c.n}</td><td className="num">{c.withRevenue}</td><td className="num">{c.withEmployees}</td><td className="num">{c.firms}</td></tr>)}</tbody>
        </table></div>
        <p className="pe-small pe-muted" style={{ marginTop: 10 }}>Not covered: firms outside the top 40 (the brief targets 100–150; we chose depth over breadth), VC and early-stage holdings, real-estate property, private-credit positions, and most ownership percentages and EBITDA figures, which private companies rarely publish.</p>
      </div>
    </div>
  );
}

/* ---------------- helpers ---------------- */

function group(list: PortCo[], keys: (p: PortCo) => string[]) {
  const m = new Map<string, Agg>();
  for (const p of list) for (const k of keys(p)) { const a = m.get(k) ?? emptyAgg(); addTo(a, p); m.set(k, a); }
  return m;
}
const top = (m: Map<string, Agg>, n: number) => [...m.entries()].sort((a, b) => b[1].n - a[1].n).slice(0, n);
const r1 = (v: number) => Math.round(v * 100) / 100;
