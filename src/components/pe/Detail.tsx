"use client";

import { useMemo, useState } from "react";
import { aiBase, fmtInt, fmtK, fmtRange, fmtUsdM, ownClass, pct } from "@/lib/pe/explore";
import type { Firm, MicroVertical, PeData, PortCo } from "@/lib/pe/types";
import { Bars, SourceList, SrcLink, Tag } from "./ui";

export type View = { kind: "firm"; id: string; fund?: string } | { kind: "pc"; id: string } | { kind: "mv"; id: string } | { kind: "list"; title: string; ids: string[] };

export interface Ctx {
  d: PeData; firmById: Map<string, Firm>; pcById: Map<string, PortCo>; mvById: Map<string, MicroVertical>;
  push: (v: View) => void;
}

export function Drawer({ stack, ctx, onBack, onClose }: { stack: View[]; ctx: Ctx; onBack: () => void; onClose: () => void }) {
  const v = stack[stack.length - 1];
  if (!v) return null;
  const crumbs = stack.map((s) => (s.kind === "firm" ? ctx.firmById.get(s.id)?.name + (s.fund ? ` › ${s.fund}` : "") : s.kind === "pc" ? ctx.pcById.get(s.id)?.name : s.kind === "mv" ? ctx.mvById.get(s.id)?.name : s.title));
  return (
    <>
      <div className="pe-drawer-bg" onClick={onClose} />
      <aside className="pe-drawer" role="dialog" aria-modal="true" aria-label="Details">
        <div className="pe-drawer-head">
          <div className="pe-crumbs">{crumbs.map((c, i) => <span key={i}>{i ? "›" : ""} {c}</span>)}</div>
          <span style={{ display: "flex", gap: 6 }}>
            {stack.length > 1 && <button type="button" className="pe-btn" onClick={onBack}>← Back</button>}
            <button type="button" className="pe-btn" onClick={onClose} aria-label="Close">Close ✕</button>
          </span>
        </div>
        {v.kind === "firm" && <FirmDetail ctx={ctx} id={v.id} fund={v.fund} />}
        {v.kind === "pc" && <PcDetail ctx={ctx} id={v.id} />}
        {v.kind === "mv" && <MvDetail ctx={ctx} id={v.id} />}
        {v.kind === "list" && <ListDetail ctx={ctx} title={v.title} ids={v.ids} />}
      </aside>
    </>
  );
}

function CompanyRows({ ctx, list, firm }: { ctx: Ctx; list: PortCo[]; firm?: string }) {
  return (
    <div className="pe-table-wrap">
      <table>
        <thead><tr><th>Company</th><th>HQ</th><th>Micro-vertical</th>{firm && <th>Stake</th>}<th className="num">Revenue</th><th className="num">AI base/yr</th></tr></thead>
        <tbody>
          {list.map((p) => {
            const o = firm ? p.owners.find((x) => x.firm === firm) : undefined;
            return (
              <tr key={p.id}>
                <td><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "pc", id: p.id })}>{p.name}</button>{p.status !== "active" && <span className="pe-chip">{p.status}</span>}</td>
                <td>{p.hq}</td>
                <td><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "mv", id: p.mv })}>{ctx.mvById.get(p.mv)?.name ?? p.mv}</button></td>
                {firm && <td>{o?.stake ?? "—"}{o?.pct != null ? ` ${o.pct}%` : ""}</td>}
                <td className="num">{fmtUsdM(p.rev.usd)}</td>
                <td className="num">{p.ai.sized ? fmtUsdM(p.ai.total[1]) : p.ai.imputed ? `~${fmtUsdM(p.ai.imputed.total[1])}` : "n/s"}</td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}

export function FirmDetail({ ctx, id, fund }: { ctx: Ctx; id: string; fund?: string }) {
  const { d } = ctx;
  const f = ctx.firmById.get(id);
  const holdings = useMemo(() => d.portcos.filter((p) => p.owners.some((o) => o.firm === id && (!fund || o.fund === fund))).sort((a, b) => aiBase(b) - aiBase(a)), [d.portcos, id, fund]);
  if (!f) return <p>Unknown firm.</p>;
  const exits = d.exited.filter((e) => e.firm === id);
  const s = f.stats;
  const srcIds = [f.globalAum.src, f.japacAum.src, ...f.funds.map((x) => x.src), ...f.ops.srcs, ...f.people.map((p) => p.src)].filter((x): x is string => !!x);
  return (
    <div>
      <h2 style={{ marginBottom: 2 }}>{f.name}</h2>
      <p className="pe-muted pe-small">{f.type} · HQ {f.hq} · JAPAC offices: {f.offices.join(", ") || "—"}</p>
      <dl className="pe-kv">
        <dt>Global AUM</dt><dd>{f.globalAum.v != null ? `$${f.globalAum.v}bn` : "—"} <Tag b={f.globalAum.basis} /> {f.globalAum.asOf ? <span className="pe-muted pe-small">as of {f.globalAum.asOf}</span> : null} <SrcLink d={d} id={f.globalAum.src} /></dd>
        <dt>JAPAC AUM</dt><dd>{f.japacAum.v != null ? `${f.japacAum.ccy ?? "USD"} ${f.japacAum.v}bn` : "Not disclosed"} {f.japacAum.definition ? <span className="pe-muted pe-small">({f.japacAum.definition})</span> : null} <Tag b={f.japacAum.basis} /> <SrcLink d={d} id={f.japacAum.src} /></dd>
        <dt>Dry powder (est.)</dt><dd>{f.dryPowder.v != null ? `~$${f.dryPowder.v}bn` : "—"} <Tag b={f.dryPowder.basis} /> <span className="pe-muted pe-small">{f.dryPowder.note}</span></dd>
        <dt>Asset classes</dt><dd>{f.assetClasses.map((a) => <span className="pe-chip" key={a}>{a}</span>)}</dd>
        <dt>JAPAC holdings</dt><dd>{s.nCaptured} captured · <b>{s.nActive} counted</b> (confirmed active, non-passive) · {s.nControl} control · {s.nMinority} minority · {s.nUnknownStake} stake n/d · {s.nUnverified} unverified · {s.nExitAnnounced} sale announced · {s.nPassive} passive · {s.nExited} exits recorded</dd>
        <dt>Holdings revenue</dt><dd>{fmtUsdM(s.revenueGross)} gross ({s.revenueCovered} of {s.nActive} with revenue) · {fmtUsdM(s.revenueAttr)} ownership-adjusted <Tag b="E" title="Disclosed stake, else control = 100% / consortium = equal split; minority stakes without a disclosed % excluded" /></dd>
        <dt>Employees</dt><dd>{fmtInt(s.employeesGross)} ({s.employeesCovered} companies reporting)</dd>
        <dt>AI exposure</dt><dd>{fmtUsdM(s.aiAdj[1])}/yr base incl. peer estimates (whole companies; co-owned companies count in full for each sponsor) · range {fmtRange(s.aiAdj)} <Tag b="A" /> · sized on own data {fmtUsdM(s.ai[1])} (seat {fmtUsdM(s.aiSeat[1])} / API & agents {fmtUsdM(s.aiApi[1])})</dd>
        <dt>Demonstrated influence</dt><dd><b>{f.influence.score}</b>/100 — {f.influence.note}</dd>
        <dt>Typical hold</dt><dd>{s.medianHold != null ? `${s.medianHold.toFixed(1)} yrs (median of recorded exits)` : "—"}</dd>
      </dl>

      <div className="pe-section"><h3>Operating model</h3>
        <p className="pe-small">{f.ops.desc ?? "No public description of a JAPAC operating / value-creation team found."}</p>
        {f.ops.programs.length > 0 && <ul className="pe-small">{f.ops.programs.map((p, i) => <li key={i}>{p}</li>)}</ul>}
        <p className="pe-small pe-muted">Group purchasing evidence: {f.ops.gpo == null ? "none found" : f.ops.gpo ? "yes" : "no"} · Named operating partners: {f.ops.partners.join(", ") || "—"}</p>
        {f.people.length > 0 && <p className="pe-small">JAPAC leadership: {f.people.map((p, i) => <span key={i}>{i ? "; " : ""}{p.name} ({p.title}) <SrcLink d={d} id={p.src} label="↗" /></span>)}</p>}
      </div>

      <div className="pe-section"><h3>Funds (JAPAC)</h3>
        {f.funds.length ? (
          <div className="pe-table-wrap"><table>
            <thead><tr><th>Fund</th><th>Vintage</th><th className="num">Size</th><th>Strategy</th><th>Status</th><th>Holdings</th></tr></thead>
            <tbody>{f.funds.map((fu) => {
              const n = d.portcos.filter((p) => p.owners.some((o) => o.firm === id && o.fund === fu.name)).length;
              return (
                <tr key={fu.id}>
                  <td>{fu.name} <SrcLink d={d} id={fu.src} label="↗" /></td><td>{fu.vintage ?? "—"}</td>
                  <td className="num">{fu.size != null ? `${fu.ccy ?? ""} ${fu.size}${fu.unit ?? ""}` : "—"}</td><td>{fu.strategy ?? "—"}</td><td>{fu.status ?? "—"}</td>
                  <td>{n ? <button type="button" className="pe-link" onClick={() => ctx.push({ kind: "firm", id, fund: fu.name })}>{n} →</button> : "—"}</td>
                </tr>
              );
            })}</tbody>
          </table></div>
        ) : <p className="pe-small pe-muted">No JAPAC fund disclosures captured.</p>}
        <p className="pe-small pe-muted">Fund size = LP commitments at close, not AUM or invested capital.</p>
      </div>

      <div className="pe-section"><h3>Micro-vertical exposure</h3>
        <Bars rows={s.topMvs.slice(0, 10).map((x) => ({ key: x.mv, label: ctx.mvById.get(x.mv)?.name ?? x.mv, value: x.n, onClick: () => ctx.push({ kind: "mv", id: x.mv }) }))} fmt={(v) => String(v)} />
      </div>

      {f.top5.length > 0 && <div className="pe-section"><h3>Top five portfolio companies to approach first</h3>
        <ol className="pe-small">{f.top5.map((pid) => { const p = ctx.pcById.get(pid); return p ? <li key={pid}><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "pc", id: pid })}>{p.name}</button> — {ctx.mvById.get(p.mv)?.name} · {p.ai.sized ? fmtUsdM(p.ai.total[1]) : `~${fmtUsdM(aiBase(p))}`}/yr base</li> : null; })}</ol>
      </div>}

      <div className="pe-section"><h3>{fund ? `Holdings in ${fund}` : "Active JAPAC holdings"} ({holdings.length})</h3>
        <CompanyRows ctx={ctx} list={holdings} firm={id} />
      </div>

      {exits.length > 0 && <div className="pe-section"><h3>Exits recorded ({exits.length}) — not counted as active</h3>
        <p className="pe-small">{exits.map((e, i) => <span key={i}>{i ? " · " : ""}{e.name}{e.year ? ` (${e.year}${e.type !== "unknown" ? `, ${e.type}` : ""})` : ""}</span>)}</p>
      </div>}

      {f.notes && <div className="pe-section"><h3>Notes</h3><p className="pe-small">{f.notes}</p></div>}
      <div className="pe-section"><h3>Sources</h3><SourceList d={d} ids={srcIds} /></div>
    </div>
  );
}

export function PcDetail({ ctx, id }: { ctx: Ctx; id: string }) {
  const { d } = ctx;
  const p = ctx.pcById.get(id);
  if (!p) return <p>Unknown company.</p>;
  const mv = ctx.mvById.get(p.mv);
  const wl = new Map(d.workloads.map((w) => [w.id, w]));
  return (
    <div>
      <h2 style={{ marginBottom: 2 }}>{p.name}</h2>
      <p className="pe-muted pe-small">{p.aliases.length ? `${p.aliases.join(" · ")} · ` : ""}{d.countryNames[p.hq] ?? p.hq}{p.countries.length > 1 ? ` · operates in ${p.countries.join(", ")}` : ""}{p.web ? <> · <a href={p.web} target="_blank" rel="noreferrer noopener">website↗</a></> : null}</p>
      <p>{p.desc}</p>
      {p.status !== "active" && <p className="pe-note">Status: {p.status}. {p.notes}</p>}
      <dl className="pe-kv">
        <dt>Micro-vertical</dt><dd>{mv ? <><span className="pe-muted">{mv.l1} › {mv.l2} › {mv.l3} › </span><button type="button" className="pe-link" onClick={() => ctx.push({ kind: "mv", id: mv.id })}>{mv.name}</button></> : p.mv}{p.mv2.length ? <span className="pe-small pe-muted"> · also {p.mv2.map((m) => ctx.mvById.get(m)?.name ?? m).join(", ")}</span> : null}</dd>
        <dt>Business model (L5)</dt><dd>{p.bm}</dd>
        <dt>Why classified so</dt><dd className="pe-small">{p.why}</dd>
        <dt>Revenue</dt><dd>{p.rev.orig != null ? `${p.rev.ccy} ${fmtInt(p.rev.orig)}${p.rev.unit ? ` ${p.rev.unit}` : ""}` : "Not disclosed"}{p.rev.fy ? ` (${p.rev.fy})` : ""}{p.rev.usd != null ? ` ≈ ${fmtUsdM(p.rev.usd)}` : ""} <Tag b={p.rev.basis} /> {p.rev.conf ? <span className="pe-chip">{p.rev.conf}</span> : null} <SrcLink d={d} id={p.rev.src} /></dd>
        <dt>Employees</dt><dd>{p.emp.v != null ? fmtInt(p.emp.v) : "Not disclosed"} {p.emp.estimated ? <Tag b="E" title="Estimated from revenue ÷ revenue-per-employee benchmark — used for sizing only" /> : <Tag b={p.emp.basis} />} {p.emp.asOf ? <span className="pe-small pe-muted">{p.emp.asOf}</span> : null} <SrcLink d={d} id={p.emp.src} /></dd>
        <dt>Listed</dt><dd>{p.listed ? `Yes${p.ticker ? ` — ${p.ticker}` : ""}` : "No"}</dd>
        <dt>Counted in totals</dt><dd>{p.counted ? "Yes" : `No — ${[p.status !== "active" ? `status ${p.status}` : "", p.lev === "passive" ? "passive minority" : "", !p.japac ? "no JAPAC operations on record" : ""].filter(Boolean).join("; ")}`}{p.wageCountry ? <span className="pe-small pe-muted"> · labour priced at {d.countryNames[p.wageCountry] ?? p.wageCountry} wages</span> : null}</dd>
        <dt>Sponsor leverage</dt><dd>{p.lev === "control" ? "Control" : p.lev === "significant" ? "Significant minority" : "Passive minority — listed and sized for reference, excluded from all totals and rankings"} <Tag b="E" title="Derived from stake type and disclosed percentage — see Method" /></dd>
        <dt>Asset class</dt><dd>{p.asset}</dd>
        <dt>Data confidence</dt><dd>{p.conf}</dd>
      </dl>

      <div className="pe-section"><h3>Ownership</h3>
        <div className="pe-table-wrap"><table>
          <thead><tr><th>Sponsor</th><th>Fund</th><th>Stake</th><th>Entry</th><th>Entry EV</th><th /></tr></thead>
          <tbody>{p.owners.map((o, i) => {
            const f = ctx.firmById.get(o.firm);
            return (
              <tr key={i}>
                <td>{f ? <button type="button" className="pe-link" onClick={() => ctx.push({ kind: "firm", id: f.id })}>{f.name}</button> : o.firm.replace(/^X-/, "")}</td>
                <td>{o.fund ?? "—"}</td><td>{o.stake}{o.pct != null ? ` (${o.pct}%)` : ""} <span className="pe-chip">{ownClass(o.stake)}</span></td>
                <td>{o.year ?? "—"}</td><td>{o.ev != null ? `${o.evCcy ?? ""} ${fmtInt(o.ev)}m` : "—"}</td><td><SrcLink d={d} id={o.src} /></td>
              </tr>
            );
          })}</tbody>
        </table></div>
        <p className="pe-small pe-muted">Entry EV is the deal's enterprise value — not revenue, and not the sponsor's invested equity.</p>
      </div>

      <div className="pe-section"><h3>AI workloads and revenue opportunity</h3>
        {p.ai.sized ? (
          <>
            <p className="pe-small">Annual AI spend at maturity (about year 3 of a holding period): <b>{fmtUsdM(p.ai.total[1])}</b> base, range {fmtRange(p.ai.total)} <Tag b="A" />. Seat-based {fmtUsdM(p.ai.seat[1])} · API & agent consumption {fmtUsdM(p.ai.api[1])}. Modelled EBITDA impact {fmtUsdM(p.ai.ebitda[1])}/yr base{p.rev.usd ? ` (${pct(p.ai.ebitda[1] / p.rev.usd, 1)} of revenue)` : ""}.</p>
            <div className="pe-table-wrap"><table>
              <thead><tr><th>Workload</th><th>Type</th><th className="num">People in scope</th><th className="num">Process cost today</th><th className="num">AI spend (base)</th><th className="num">EBITDA (base)</th><th>Time to production</th></tr></thead>
              <tbody>{p.ai.lines.filter((l) => l.ai[1] > 0.0005).sort((a, b) => b.ai[1] - a.ai[1]).map((l) => (
                <tr key={l.w}><td>{wl.get(l.w)?.name ?? l.w}</td><td>{wl.get(l.w)?.kind}</td><td className="num">{fmtK(l.pop)}</td><td className="num">{fmtUsdM(l.pool)}</td><td className="num">{fmtUsdM(l.ai[1])}</td><td className="num">{fmtUsdM(l.ebitda[1])}</td><td>{wl.get(l.w)?.ttp}</td></tr>
              ))}</tbody>
            </table></div>
            {p.emp.estimated && <p className="pe-small pe-muted">Headcount is estimated from revenue for sizing, so this range is wider than it looks.</p>}
          </>
        ) : p.ai.imputed ? <p className="pe-small">Not sized from company data (neither revenue nor headcount is public). For portfolio totals it carries the median of {p.ai.imputed.peers} sized peers in its {p.ai.imputed.basis === "mv" ? "micro-vertical" : p.ai.imputed.basis === "l2" ? "vertical" : "workload profile"}: <b>~{fmtUsdM(p.ai.imputed.total[1])}</b>/yr base, range {fmtRange(p.ai.imputed.total)} <Tag b="E" />.</p>
          : <p className="pe-small pe-muted">Not sized: neither revenue nor headcount could be established from public sources{p.lev === "passive" ? ", and passive minority stakes are excluded from totals" : ""}.</p>}
      </div>

      <div className="pe-section"><h3>Executives &amp; technology signals</h3>
        {p.execs.length ? <p className="pe-small">{p.execs.map((e, i) => <span key={i}>{i ? "; " : ""}{e.name} — {e.title} <SrcLink d={d} id={e.src} label="↗" /></span>)}</p> : <p className="pe-small pe-muted">No executive names captured from public sources.</p>}
        {p.aiSignals.length > 0 && <ul className="pe-small">{p.aiSignals.map((s, i) => <li key={i}>{s.text} <SrcLink d={d} id={s.src} label="↗" /></li>)}</ul>}
        {p.cloud.length > 0 && <p className="pe-small">Cloud: {p.cloud.map((c, i) => <span key={i}>{i ? "; " : ""}<b>{c.provider}</b> — {c.text} <SrcLink d={d} id={c.src} label="↗" /></span>)}</p>}
        {!p.aiSignals.length && !p.cloud.length && <p className="pe-small pe-muted">No public AI or cloud-provider evidence found.</p>}
      </div>
      {p.notes && p.status === "active" && <div className="pe-section"><h3>Notes</h3><p className="pe-small">{p.notes}</p></div>}
      <div className="pe-section"><h3>Sources</h3><SourceList d={d} ids={p.srcs} /></div>
    </div>
  );
}

export function MvDetail({ ctx, id }: { ctx: Ctx; id: string }) {
  const { d } = ctx;
  const mv = ctx.mvById.get(id);
  const [sort, setSort] = useState<"ai" | "rev">("ai");
  const list = useMemo(() => d.portcos.filter((p) => p.mv === id || p.mv2.includes(id)).sort((a, b) => (sort === "ai" ? aiBase(b) - aiBase(a) : (b.rev.usd ?? -1) - (a.rev.usd ?? -1))), [d.portcos, id, sort]);
  if (!mv) return <p>Unknown micro-vertical.</p>;
  const wl = new Map(d.workloads.map((w) => [w.id, w]));
  const s = mv.stats;
  return (
    <div>
      <p className="pe-muted pe-small" style={{ marginBottom: 2 }}>{mv.l1} › {mv.l2} › {mv.l3}</p>
      <h2>{mv.name}</h2>
      <p>{mv.def}</p>
      <dl className="pe-kv">
        <dt>Companies</dt><dd>{s.n} counted ({s.nRecorded} recorded) · {s.nFirms} distinct sponsors · {s.nCountries} countries</dd>
        <dt>Revenue / employees</dt><dd>{fmtUsdM(s.revenue)} · {fmtInt(s.employees)} (disclosed/reported only)</dd>
        <dt>Fragmentation (HHI)</dt><dd>{s.hhi != null ? s.hhi.toFixed(2) : "—"} <span className="pe-muted pe-small">revenue concentration among PE-backed companies here; 1 = one company</span></dd>
        <dt>Labour intensity</dt><dd>{s.laborIntensity != null ? `${s.laborIntensity.toFixed(1)} employees per $1m revenue` : "—"}</dd>
        <dt>Process similarity</dt><dd>{mv.attrs.similarity}/5 · regulatory complexity {mv.attrs.regulatory}/5 · digital maturity {mv.attrs.maturity}/5 <Tag b="A" /></dd>
        <dt>AI opportunity</dt><dd>{fmtUsdM(mv.aiAdj.total[1])}/yr base · {fmtRange(mv.aiAdj.total)} · EBITDA {fmtUsdM(mv.aiAdj.ebitda[1])}/yr <Tag b="A" /> <span className="pe-small pe-muted">({mv.aiAdj.imputed} of {mv.stats.n} companies on peer-median estimates <Tag b="E" />)</span></dd>
        <dt>Scores</dt><dd className="pe-small">size {mv.scores.tam} · EBITDA {mv.scores.ebitda} · repeatability {mv.scores.repeat} · feasibility {mv.scores.feas} · speed {mv.scores.speed} → composite <b>{mv.scores.composite}</b> (rank {mv.rank})</dd>
      </dl>
      <div className="pe-section"><h3>Repeatable AI play</h3><p>{mv.play}</p>
        <p className="pe-small">Highest-value workloads here: {mv.ai.top.map((w) => wl.get(w)?.name ?? w).join(" · ")}</p>
      </div>
      <div className="pe-section"><h3>Sponsors in this micro-vertical</h3>
        <Bars rows={Object.entries(s.firms).sort((a, b) => b[1] - a[1]).map(([f, n]) => ({ key: f, label: ctx.firmById.get(f)?.name ?? f, value: n, onClick: ctx.firmById.has(f) ? () => ctx.push({ kind: "firm", id: f }) : undefined }))} fmt={(v) => String(v)} />
      </div>
      <div className="pe-section">
        <h3 style={{ display: "flex", justifyContent: "space-between", gap: 8, flexWrap: "wrap" }}>Companies ({list.length}) <span className="pe-seg"><button type="button" aria-pressed={sort === "ai"} onClick={() => setSort("ai")}>by AI</button><button type="button" aria-pressed={sort === "rev"} onClick={() => setSort("rev")}>by revenue</button></span></h3>
        <CompanyRows ctx={ctx} list={list} />
      </div>
    </div>
  );
}

function ListDetail({ ctx, title, ids }: { ctx: Ctx; title: string; ids: string[] }) {
  const list = ids.map((i) => ctx.pcById.get(i)).filter((p): p is PortCo => !!p).sort((a, b) => aiBase(b) - aiBase(a));
  return (<div><h2>{title}</h2><CompanyRows ctx={ctx} list={list} /></div>);
}
