"use client";

import { useCallback, useEffect, useMemo, useState } from "react";
import { applyFilters, EMP_BUCKETS, EMPTY_FILTERS, OWN_TYPES, REV_BUCKETS, YEAR_BUCKETS, type Filters, type Level } from "@/lib/pe/explore";
import type { PeData } from "@/lib/pe/types";
import { Drawer, type Ctx, type View } from "./Detail";
import Matrix from "./Matrix";
import { AiView, CompaniesView, CoverageView, FirmsView, MvView, Overview, PrioritiesView } from "./Views";

const TABS = [
  { id: "overview", label: "Overview" },
  { id: "matrix", label: "Firm × micro-vertical" },
  { id: "country", label: "Country × micro-vertical" },
  { id: "firms", label: "Firms" },
  { id: "companies", label: "Companies" },
  { id: "mvs", label: "Micro-verticals" },
  { id: "ai", label: "AI opportunity" },
  { id: "priorities", label: "Priorities" },
  { id: "coverage", label: "Coverage & gaps" },
] as const;
type Tab = (typeof TABS)[number]["id"];

/** I · Interactive intelligence dashboard. Loads public/pe/data/pe.json once, then filters client-side. */
export default function PeApp({ dataUrl }: { dataUrl: string }) {
  const [d, setD] = useState<PeData | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [tab, setTab] = useState<Tab>("overview");
  const [f, setF] = useState<Filters>(EMPTY_FILTERS);
  const [stack, setStack] = useState<View[]>([]);

  useEffect(() => {
    let live = true;
    fetch(dataUrl).then((r) => { if (!r.ok) throw new Error(`HTTP ${r.status}`); return r.json(); })
      .then((j: PeData) => { if (live) setD(j); })
      .catch((e: Error) => { if (live) setErr(e.message); });
    return () => { live = false; };
  }, [dataUrl]);

  // Deep links: #firm=F-KKR, #pc=PC-0001, #mv=MV-001, #tab=matrix
  useEffect(() => {
    if (!d) return;
    const h = new URLSearchParams(window.location.hash.slice(1));
    const t = h.get("tab");
    if (t && TABS.some((x) => x.id === t)) setTab(t as Tab);
    const firm = h.get("firm"), pc = h.get("pc"), mv = h.get("mv");
    if (firm) setStack([{ kind: "firm", id: firm }]);
    else if (pc) setStack([{ kind: "pc", id: pc }]);
    else if (mv) setStack([{ kind: "mv", id: mv }]);
  }, [d]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => { if (e.key === "Escape") setStack([]); };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  const maps = useMemo(() => d && ({
    firmById: new Map(d.firms.map((x) => [x.id, x])),
    pcById: new Map(d.portcos.map((x) => [x.id, x])),
    mvById: new Map(d.mvs.map((x) => [x.id, x])),
  }), [d]);
  const push = useCallback((v: View) => setStack((s) => [...s, v]), []);
  const list = useMemo(() => (d && maps ? applyFilters(d, f, maps.mvById) : []), [d, f, maps]);

  if (err) return <div className="pe-wrap pe-skel">Could not load the dataset ({err}). The CSV and Excel downloads above still work.</div>;
  if (!d || !maps) return <div className="pe-wrap pe-skel">Loading the dataset…</div>;
  const ctx: Ctx = { d, ...maps, push };

  const countries = [...new Set(d.portcos.map((p) => p.hq))].sort((a, b) => (d.countryNames[a] ?? a).localeCompare(d.countryNames[b] ?? b));
  const l1s = [...new Set(d.mvs.map((m) => m.l1))].sort();
  const mvOpts = [...d.mvs].filter((m) => !f.l1 || m.l1 === f.l1).sort((a, b) => a.name.localeCompare(b.name));
  const set = (k: keyof Filters) => (e: React.ChangeEvent<HTMLSelectElement | HTMLInputElement>) => setF((x) => ({ ...x, [k]: e.target.value }));
  const active = Object.values(f).some(Boolean);

  const onCol = (key: string, level: Level) => {
    if (level === "mv") push({ kind: "mv", id: key });
    else push({ kind: "list", title: key, ids: list.filter((p) => { const m = maps.mvById.get(p.mv); return m && (level === "l1" ? m.l1 : level === "l2" ? `${m.l1} › ${m.l2}` : `${m.l1} › ${m.l2} › ${m.l3}`) === key; }).map((p) => p.id) });
  };

  return (
    <div className="pe-wrap">
      <div className="pe-tabs" role="tablist" aria-label="Dashboard views">
        {TABS.map((t) => <button key={t.id} type="button" role="tab" aria-selected={tab === t.id} aria-pressed={tab === t.id} onClick={() => setTab(t.id)}>{t.label}</button>)}
      </div>

      {!["ai", "priorities", "coverage"].includes(tab) && (
        <div className="pe-filters" aria-label="Filters">
          <label>Scope<select value={f.scope} onChange={set("scope")}><option value="">Counted holdings (default)</option><option value="all">All recorded holdings</option></select></label>
          <label>Search<input type="search" value={f.q} onChange={set("q")} placeholder="Company, fund, sector…" /></label>
          <label>HQ country<select value={f.country} onChange={set("country")}><option value="">All</option>{countries.map((c) => <option key={c} value={c}>{d.countryNames[c] ?? c}</option>)}</select></label>
          <label>PE firm<select value={f.firm} onChange={set("firm")}><option value="">All</option>{[...d.firms].sort((a, b) => a.name.localeCompare(b.name)).map((x) => <option key={x.id} value={x.id}>{x.name}</option>)}</select></label>
          <label>Ownership<select value={f.own} onChange={set("own")}><option value="">All</option>{OWN_TYPES.map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}</select></label>
          <label>Industry<select value={f.l1} onChange={(e) => setF((x) => ({ ...x, l1: e.target.value, mv: "" }))}><option value="">All</option>{l1s.map((l) => <option key={l} value={l}>{l}</option>)}</select></label>
          <label>Micro-vertical<select value={f.mv} onChange={set("mv")}><option value="">All</option>{mvOpts.map((m) => <option key={m.id} value={m.id}>{m.name}</option>)}</select></label>
          <label>Revenue<select value={f.rev} onChange={set("rev")}><option value="">All</option>{REV_BUCKETS.map((b) => <option key={b.id} value={b.id}>{b.label}</option>)}</select></label>
          <label>Employees<select value={f.emp} onChange={set("emp")}><option value="">All</option>{EMP_BUCKETS.map((b) => <option key={b.id} value={b.id}>{b.label}</option>)}</select></label>
          <label>Investment date<select value={f.year} onChange={set("year")}><option value="">All</option>{YEAR_BUCKETS.map((b) => <option key={b.id} value={b.id}>{b.label}</option>)}</select></label>
          <label>Sponsor leverage<select value={f.lev} onChange={set("lev")}><option value="">All</option><option value="control">Control</option><option value="significant">Significant minority</option><option value="passive">Passive minority (not counted)</option></select></label>
          <label>Status<select value={f.status} onChange={set("status")}><option value="">All</option><option value="active">Active</option><option value="exit-announced">Exit announced</option><option value="unverified">Unverified</option></select></label>
          {active && <button type="button" className="pe-btn" onClick={() => setF(EMPTY_FILTERS)}>Clear filters</button>}
          <span className="pe-small pe-muted" style={{ alignSelf: "center" }}>{list.length} of {f.scope === "all" ? d.portcos.length : d.meta.counted} {f.scope === "all" ? "recorded" : "counted"} companies</span>
        </div>
      )}

      {tab === "overview" && <Overview ctx={ctx} list={list} />}
      {tab === "matrix" && <Matrix d={d} list={list} mvById={maps.mvById} mode="firm" onRow={(id) => push({ kind: "firm", id })} onCol={onCol} onCell={(title, ids) => push({ kind: "list", title, ids })} />}
      {tab === "country" && <Matrix d={d} list={list} mvById={maps.mvById} mode="country" onRow={(c) => setF((x) => ({ ...x, country: c }))} onCol={onCol} onCell={(title, ids) => push({ kind: "list", title, ids })} />}
      {tab === "firms" && <FirmsView ctx={ctx} list={list} />}
      {tab === "companies" && <CompaniesView ctx={ctx} list={list} />}
      {tab === "mvs" && <MvView ctx={ctx} list={list} />}
      {tab === "ai" && <AiView ctx={ctx} />}
      {tab === "priorities" && <PrioritiesView ctx={ctx} />}
      {tab === "coverage" && <CoverageView ctx={ctx} />}

      <Drawer stack={stack} ctx={ctx} onBack={() => setStack((s) => s.slice(0, -1))} onClose={() => setStack([])} />
    </div>
  );
}
