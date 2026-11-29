/**
 * JAPAC PE Intelligence — data contract for public/pe/data/pe.json.
 * Produced by scripts/pe/build.py from the cited research files in src/lib/pe/raw/.
 * basis: D = disclosed by company/firm/filing · R = reported by credible third party ·
 *        E = our estimate (method in `note`) · A = modelling assumption.
 */
export type Basis = "D" | "R" | "E" | "A";
export type Conf = "high" | "medium" | "low";
export type Scen = [number, number, number]; // low, base, high

export interface Fact<T = number> { v: T | null; basis?: Basis | null; conf?: Conf | null; src?: string | null; asOf?: string | null; note?: string | null }

export interface Fund { id: string; name: string; vintage: number | null; size: number | null; ccy: string | null; unit: string | null; sizeUsdBn: number | null; strategy: string | null; status: string | null; src: string | null }

export interface FirmStats {
  /** All recorded holdings, any status. */
  nCaptured: number; nUnverified: number; nExitAnnounced: number; nPassive: number;
  /** Counted holdings: confirmed active, non-passive, JAPAC business. */
  nActive: number; nExited: number; nControl: number; nMinority: number; nUnknownStake: number;
  countries: Record<string, number>; l1: Record<string, number>;
  revenueGross: number; revenueAttr: number; revenueCovered: number;
  employeesGross: number; employeesCovered: number;
  ai: Scen; ebitda: Scen; aiAdj: Scen; ebitdaAdj: Scen; aiSeat: Scen; aiApi: Scen;
  topMvs: { mv: string; n: number }[];
  recentEntries: number; // entries 2023+
  medianHold: number | null;
}

export interface Firm {
  id: string; name: string; aliases: string[]; type: string; hq: string; offices: string[];
  globalAum: Fact; japacAum: Fact & { definition?: string | null; ccy?: string | null }; japacAumUsdBn: number | null; aumRankNote?: string | null;
  funds: Fund[]; dryPowder: Fact; assetClasses: string[];
  ops: { team: boolean | null; desc: string | null; programs: string[]; gpo: boolean | null; partners: string[]; srcs: string[] };
  people: { name: string; title: string; src: string }[];
  influence: { score: number; parts: Record<string, number>; note: string };
  stats: FirmStats;
  ranks: { aum: number | null; count: number; revenue: number; employees: number; influence: number; engage: number };
  top5: string[];
  notes: string;
}

export interface Owner { firm: string; fund: string | null; stake: string; pct: number | null; year: number | null; ev: number | null; evCcy: string | null; src: string | null }

export interface WorkloadLine { w: string; pop: number; pool: number; ai: Scen; ebitda: Scen }

export interface PortCo {
  id: string; name: string; aliases: string[]; hq: string; countries: string[]; web: string | null; desc: string;
  mv: string; mv2: string[]; bm: string; why: string; asset: string;
  owners: Owner[];
  rev: Fact & { usd: number | null; orig: number | null; ccy: string | null; unit: string | null; fy: string | null };
  emp: Fact & { estimated?: boolean };
  listed: boolean; ticker: string | null;
  execs: { name: string; title: string; src: string }[];
  aiSignals: { text: string; src: string }[];
  cloud: { provider: string; text: string; src: string }[];
  status: string; statusSrc: string | null; conf: Conf; notes: string;
  ai: { seat: Scen; api: Scen; total: Scen; ebitda: Scen; lines: WorkloadLine[]; sized: boolean; imputed: { total: Scen; ebitda: Scen; basis: string; peers: number } | null };
  lev: "control" | "significant" | "passive";
  /** Confirmed active, non-passive, JAPAC business: the only holdings that enter totals, scores and priorities. */
  counted: boolean; japac: boolean; wageCountry?: string;
  flags?: { revenueDropped?: string; noEstimate?: string };
  score: number; rank: number | null; srcs: string[];
}

export interface Exit { name: string; firm: string; year: number | null; type: string; src: string | null }

export interface MicroVertical {
  id: string; l1: string; l2: string; l3: string; name: string; def: string; profile: string;
  attrs: { similarity: number; regulatory: number; maturity: number; growth: string | null };
  stats: { n: number; nRecorded: number; nFirms: number; nCountries: number; revenue: number; employees: number; hhi: number | null; laborIntensity: number | null; countries: Record<string, number>; firms: Record<string, number>; consolidation: number };
  ai: { total: Scen; ebitda: Scen; seat: Scen; api: Scen; top: string[] };
  aiAdj: { total: Scen; ebitda: Scen; imputed: number; imputedShare: number };
  play: string;
  scores: { tam: number; ebitda: number; repeat: number; feas: number; speed: number; composite: number };
  rank: number;
}

export interface Workload { id: string; name: string; kind: "seat" | "api" | "mixed"; ttp: string; complexity: number; data: string; reg: string }

export interface Source { url: string; title: string; pub: string | null; date: string | null; type: string }

export interface PeData {
  meta: {
    asOf: string; generated: string; firms: number; portcos: number; exited: number; sources: number; mvs: number;
    sized: number; sizedCounted: number; leverage: Record<string, number>; withRevenue: number; withEmployees: number;
    status: Record<string, number>; counted: number; countedLeverage: Record<string, number>; nonJapac: number; unsizedCounted: number; fromRevenueHeadcount: number; fx: { ccy: string; perUsd: number; date: string; src: string }[];
    totals: { revenue: number; employees: number; ai: Scen; ebitda: Scen; aiAdj: Scen; ebitdaAdj: Scen; imputed: number; imputedShare: number; aiSeat: Scen; aiApi: Scen };
  };
  firms: Firm[]; portcos: PortCo[]; exited: Exit[]; mvs: MicroVertical[]; workloads: Workload[];
  sources: Record<string, Source>;
  priorities: { firms: string[]; mvs: string[]; portcos: string[]; lighthouses: { pc: string; why: string }[] };
  coverage: { byFirm: { firm: string; listed: number | null; captured: number; active: number; revenue: number; execs: number; page: string | null; gaps: string }[]; byCountry: { country: string; n: number; withRevenue: number; withEmployees: number; firms: number }[] };
  countryNames: Record<string, string>;
}
