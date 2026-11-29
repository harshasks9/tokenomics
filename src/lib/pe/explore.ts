import type { MicroVertical, PeData, PortCo, Scen } from "./types";

/* ---------- formatting ---------- */

/** USD millions → "$1.2bn" / "$340m" / "—". */
export function fmtUsdM(v: number | null | undefined, digits = 1): string {
  if (v == null || !Number.isFinite(v)) return "—";
  const a = Math.abs(v);
  if (a >= 1000) return `$${(v / 1000).toFixed(a >= 10000 ? 0 : digits)}bn`;
  if (a >= 10) return `$${Math.round(v)}m`;
  if (a >= 1) return `$${v.toFixed(1)}m`;
  if (a > 0) return `$${Math.round(v * 1000)}k`;
  return "$0";
}
export function fmtInt(v: number | null | undefined): string {
  if (v == null || !Number.isFinite(v)) return "—";
  return Math.round(v).toLocaleString("en-US");
}
export function fmtK(v: number | null | undefined): string {
  if (v == null || !Number.isFinite(v)) return "—";
  if (v >= 1e6) return `${(v / 1e6).toFixed(1)}m`;
  if (v >= 1e4) return `${Math.round(v / 1e3)}k`;
  if (v >= 1e3) return `${(v / 1e3).toFixed(1)}k`;
  return String(Math.round(v));
}
export const fmtRange = (s: Scen | null | undefined) => (s ? `${fmtUsdM(s[0])} – ${fmtUsdM(s[2])}` : "—");
export const pct = (v: number, d = 0) => `${(v * 100).toFixed(d)}%`;

/* ---------- filters ---------- */

export interface Filters {
  q: string; country: string; firm: string; l1: string; mv: string; own: string; rev: string; emp: string; year: string; status: string; lev: string;
  /** "" = counted holdings only (default); "all" = every recorded holding. */
  scope: string;
}
export const EMPTY_FILTERS: Filters = { q: "", country: "", firm: "", l1: "", mv: "", own: "", rev: "", emp: "", year: "", status: "", lev: "", scope: "" };

export const REV_BUCKETS: { id: string; label: string; test: (v: number | null) => boolean }[] = [
  { id: "lt50", label: "< $50m", test: (v) => v != null && v < 50 },
  { id: "50-250", label: "$50–250m", test: (v) => v != null && v >= 50 && v < 250 },
  { id: "250-1000", label: "$250m–1bn", test: (v) => v != null && v >= 250 && v < 1000 },
  { id: "1000-5000", label: "$1–5bn", test: (v) => v != null && v >= 1000 && v < 5000 },
  { id: "gt5000", label: "> $5bn", test: (v) => v != null && v >= 5000 },
  { id: "unknown", label: "Not disclosed", test: (v) => v == null },
];
export const EMP_BUCKETS: { id: string; label: string; test: (v: number | null) => boolean }[] = [
  { id: "lt500", label: "< 500", test: (v) => v != null && v < 500 },
  { id: "500-2000", label: "500–2,000", test: (v) => v != null && v >= 500 && v < 2000 },
  { id: "2000-10000", label: "2,000–10,000", test: (v) => v != null && v >= 2000 && v < 10000 },
  { id: "gt10000", label: "> 10,000", test: (v) => v != null && v >= 10000 },
  { id: "unknown", label: "Not disclosed", test: (v) => v == null },
];
export const YEAR_BUCKETS: { id: string; label: string; test: (y: number | null) => boolean }[] = [
  { id: "2024+", label: "2024 or later", test: (y) => y != null && y >= 2024 },
  { id: "2021-2023", label: "2021–2023", test: (y) => y != null && y >= 2021 && y <= 2023 },
  { id: "2017-2020", label: "2017–2020", test: (y) => y != null && y >= 2017 && y <= 2020 },
  { id: "pre2017", label: "Before 2017", test: (y) => y != null && y < 2017 },
  { id: "unknown", label: "Not disclosed", test: (y) => y == null },
];
export const OWN_TYPES: { id: string; label: string }[] = [
  { id: "control", label: "Control (majority / co-control)" },
  { id: "minority", label: "Minority" },
  { id: "consortium", label: "Consortium" },
  { id: "unknown", label: "Not disclosed" },
];

export function ownClass(stake: string): string {
  if (stake === "majority" || stake === "co-control") return "control";
  if (stake === "minority") return "minority";
  if (stake === "consortium") return "consortium";
  return "unknown";
}
export const entryYear = (p: PortCo, firm?: string) => {
  const ys = p.owners.filter((o) => !firm || o.firm === firm).map((o) => o.year).filter((y): y is number => y != null);
  return ys.length ? Math.min(...ys) : null;
};

export function applyFilters(d: PeData, f: Filters, mvById: Map<string, MicroVertical>): PortCo[] {
  const q = f.q.trim().toLowerCase();
  return d.portcos.filter((p) => {
    if (f.scope !== "all" && !p.counted) return false;
    if (f.country && p.hq !== f.country) return false;
    if (f.firm && !p.owners.some((o) => o.firm === f.firm)) return false;
    if (f.mv && p.mv !== f.mv && !p.mv2.includes(f.mv)) return false;
    if (f.l1 && mvById.get(p.mv)?.l1 !== f.l1) return false;
    if (f.status && p.status !== f.status) return false;
    if (f.lev && p.lev !== f.lev) return false;
    if (f.own) {
      const rel = f.firm ? p.owners.filter((o) => o.firm === f.firm) : p.owners;
      if (!rel.some((o) => ownClass(o.stake) === f.own)) return false;
    }
    if (f.rev && !REV_BUCKETS.find((b) => b.id === f.rev)?.test(p.rev.usd)) return false;
    if (f.emp && !EMP_BUCKETS.find((b) => b.id === f.emp)?.test(p.emp.estimated ? null : p.emp.v)) return false;
    if (f.year && !YEAR_BUCKETS.find((b) => b.id === f.year)?.test(entryYear(p, f.firm || undefined))) return false;
    if (q) {
      const mv = mvById.get(p.mv);
      const hay = `${p.name} ${p.aliases.join(" ")} ${p.desc} ${mv?.name ?? ""} ${mv?.l3 ?? ""} ${p.owners.map((o) => o.fund ?? "").join(" ")}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });
}

/* ---------- aggregation ---------- */

/** Base-case AI figure used in aggregates: sized from the company's own scale, else the peer-median estimate (E). */
export const aiBase = (p: PortCo) => (!p.counted ? 0 : p.ai.sized ? p.ai.total[1] : p.ai.imputed?.total[1] ?? 0);

export interface Agg { n: number; revenue: number; employees: number; ai: number; ebitda: number; withRev: number; ids: string[] }
export const emptyAgg = (): Agg => ({ n: 0, revenue: 0, employees: 0, ai: 0, ebitda: 0, withRev: 0, ids: [] });
export function addTo(a: Agg, p: PortCo) {
  a.n += 1;
  a.ids.push(p.id);
  if (p.rev.usd != null) { a.revenue += p.rev.usd; a.withRev += 1; }
  if (p.emp.v != null && !p.emp.estimated) a.employees += p.emp.v;
  if (p.counted) {
    a.ai += aiBase(p);
    a.ebitda += p.ai.sized ? p.ai.ebitda[1] : p.ai.imputed?.ebitda[1] ?? 0;
  }
}

export type Metric = "n" | "revenue" | "employees" | "ai";
export const METRICS: { id: Metric; label: string; fmt: (v: number) => string }[] = [
  { id: "n", label: "Companies", fmt: (v) => fmtInt(v) },
  { id: "revenue", label: "Revenue (disclosed/reported)", fmt: (v) => fmtUsdM(v, 0) },
  { id: "employees", label: "Employees (disclosed/reported)", fmt: (v) => fmtK(v) },
  { id: "ai", label: "AI opportunity, base case $/yr (incl. peer estimates)", fmt: (v) => fmtUsdM(v, 0) },
];

export type Level = "mv" | "l3" | "l2" | "l1";
export const LEVELS: { id: Level; label: string }[] = [
  { id: "l1", label: "Industry (L1)" },
  { id: "l2", label: "Vertical (L2)" },
  { id: "l3", label: "Sub-vertical (L3)" },
  { id: "mv", label: "Micro-vertical (L4)" },
];
export function levelKey(mv: MicroVertical | undefined, level: Level): string {
  if (!mv) return "Unclassified";
  if (level === "mv") return mv.id;
  if (level === "l3") return `${mv.l1} › ${mv.l2} › ${mv.l3}`;
  if (level === "l2") return `${mv.l1} › ${mv.l2}`;
  return mv.l1;
}

/** Firm (rows) × taxonomy level (cols). A co-owned company counts once in each owning firm's row. */
export function firmMatrix(portcos: PortCo[], mvById: Map<string, MicroVertical>, level: Level) {
  const cells = new Map<string, Agg>();
  const rows = new Map<string, Agg>();
  const cols = new Map<string, Agg>();
  for (const p of portcos) {
    const key = levelKey(mvById.get(p.mv), level);
    const col = cols.get(key) ?? emptyAgg(); addTo(col, p); cols.set(key, col);
    const firms = [...new Set(p.owners.map((o) => o.firm).filter((f) => f.startsWith("F-")))];
    for (const f of firms) {
      const ck = `${f}|${key}`;
      const c = cells.get(ck) ?? emptyAgg(); addTo(c, p); cells.set(ck, c);
      const r = rows.get(f) ?? emptyAgg(); addTo(r, p); rows.set(f, r);
    }
  }
  return { cells, rows, cols };
}

export function countryMatrix(portcos: PortCo[], mvById: Map<string, MicroVertical>, level: Level) {
  const cells = new Map<string, Agg>();
  const rows = new Map<string, Agg>();
  const cols = new Map<string, Agg>();
  for (const p of portcos) {
    const key = levelKey(mvById.get(p.mv), level);
    const c = cells.get(`${p.hq}|${key}`) ?? emptyAgg(); addTo(c, p); cells.set(`${p.hq}|${key}`, c);
    const r = rows.get(p.hq) ?? emptyAgg(); addTo(r, p); rows.set(p.hq, r);
    const col = cols.get(key) ?? emptyAgg(); addTo(col, p); cols.set(key, col);
  }
  return { cells, rows, cols };
}

export const metricOf = (a: Agg | undefined, m: Metric) => (a ? a[m] : 0);

/* ---------- CSV ---------- */

export function toCsv(rows: (string | number | null | undefined)[][]): string {
  const esc = (v: string | number | null | undefined) => {
    if (v == null) return "";
    const s = String(v);
    return /[",\n\r]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
  };
  return "﻿" + rows.map((r) => r.map(esc).join(",")).join("\r\n");
}

export function downloadText(filename: string, text: string, type = "text/csv;charset=utf-8") {
  const blob = new Blob([text], { type });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url; a.download = filename; document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

export function portcoCsvRows(d: PeData, list: PortCo[], mvById: Map<string, MicroVertical>) {
  const firmName = new Map(d.firms.map((f) => [f.id, f.name]));
  const head = ["portco_id", "name", "hq_country", "operating_countries", "description", "industry_l1", "vertical_l2", "subvertical_l3", "micro_vertical_l4", "business_model_l5", "classification_rationale",
    "sponsors", "funds", "stake_types", "stake_pct", "entry_years", "sponsor_leverage", "counted", "status", "listed", "ticker",
    "revenue_usd_m", "revenue_original", "revenue_ccy", "revenue_unit", "revenue_fy", "revenue_basis", "revenue_conf", "employees", "employees_basis",
    "ai_total_low_usd_m", "ai_total_base_usd_m", "ai_total_high_usd_m", "ai_seat_base_usd_m", "ai_api_base_usd_m", "ebitda_base_usd_m", "ai_peer_estimate_base_usd_m", "priority_rank", "confidence", "website", "source_urls"];
  const rows: (string | number | null)[][] = [head];
  for (const p of list) {
    const mv = mvById.get(p.mv);
    rows.push([p.id, p.name, p.hq, p.countries.join("; "), p.desc, mv?.l1 ?? "", mv?.l2 ?? "", mv?.l3 ?? "", mv?.name ?? "", p.bm, p.why,
      p.owners.map((o) => firmName.get(o.firm) ?? o.firm).join("; "), p.owners.map((o) => o.fund ?? "").join("; "), p.owners.map((o) => o.stake).join("; "),
      p.owners.map((o) => (o.pct == null ? "" : o.pct)).join("; "), p.owners.map((o) => o.year ?? "").join("; "), p.lev, p.counted ? "yes" : "no", p.status, p.listed ? "yes" : "no", p.ticker,
      p.rev.usd == null ? null : Math.round(p.rev.usd * 10) / 10, p.rev.orig, p.rev.ccy, p.rev.unit, p.rev.fy, p.rev.basis ?? null, p.rev.conf ?? null,
      p.emp.v, p.emp.estimated ? "E" : (p.emp.basis ?? null),
      r1(p.ai.total[0]), r1(p.ai.total[1]), r1(p.ai.total[2]), r1(p.ai.seat[1]), r1(p.ai.api[1]), r1(p.ai.ebitda[1]), p.ai.imputed ? r1(p.ai.imputed.total[1]) : null, p.rank, p.conf, p.web,
      p.srcs.map((s) => d.sources[s]?.url).filter(Boolean).join(" ")]);
  }
  return rows;
}
const r1 = (v: number) => Math.round(v * 100) / 100;
