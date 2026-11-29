import fs from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { applyFilters, EMPTY_FILTERS, firmMatrix, countryMatrix, toCsv } from "./explore";
import type { PeData } from "./types";

/** Integrity checks on the published dataset (public/pe/data/pe.json, built by scripts/pe/build.py). */
const d = JSON.parse(fs.readFileSync(path.join(process.cwd(), "public", "pe", "data", "pe.json"), "utf8")) as PeData;
const firmIds = new Set(d.firms.map((f) => f.id));
const mvIds = new Set(d.mvs.map((m) => m.id));
const pcIds = new Set(d.portcos.map((p) => p.id));

describe("PE dataset integrity", () => {
  it("has unique ids", () => {
    expect(pcIds.size).toBe(d.portcos.length);
    expect(firmIds.size).toBe(d.firms.length);
    expect(mvIds.size).toBe(d.mvs.length);
  });

  it("every company has an owner, a known micro-vertical and resolvable sources", () => {
    for (const p of d.portcos) {
      expect(p.owners.length, p.name).toBeGreaterThan(0);
      for (const o of p.owners) expect(firmIds.has(o.firm) || o.firm.startsWith("X-"), `${p.name}: ${o.firm}`).toBe(true);
      expect(mvIds.has(p.mv), p.name).toBe(true);
      for (const m of p.mv2) expect(mvIds.has(m)).toBe(true);
      for (const s of p.srcs) expect(d.sources[s], `${p.name}: ${s}`).toBeTruthy();
      if (p.rev.src) expect(d.sources[p.rev.src]).toBeTruthy();
      if (p.emp.src) expect(d.sources[p.emp.src]).toBeTruthy();
    }
  });

  it("keeps every company in at least one universe firm's portfolio", () => {
    for (const p of d.portcos) expect(p.owners.some((o) => firmIds.has(o.firm)), p.name).toBe(true);
  });

  it("never counts a recorded exit as an active holding of the same firm", () => {
    const norm = (s: string) => s.toLowerCase().replace(/[^a-z0-9]/g, "");
    const exits = new Set(d.exited.filter((e) => e.type !== "partial").map((e) => `${e.firm}|${norm(e.name)}`));
    for (const p of d.portcos) for (const o of p.owners) expect(exits.has(`${o.firm}|${norm(p.name)}`), `${p.name} / ${o.firm}`).toBe(false);
  });

  it("never treats estimated headcount as disclosed", () => {
    for (const p of d.portcos) if (p.emp.estimated) expect(p.emp.basis).toBe("E");
  });

  it("orders AI scenarios low <= base <= high and sizes only companies with a scale fact", () => {
    for (const p of d.portcos) {
      const [l, b, h] = p.ai.total;
      expect(l).toBeLessThanOrEqual(b + 1e-9);
      expect(b).toBeLessThanOrEqual(h + 1e-9);
      if (p.ai.sized) expect(p.emp.v).toBeGreaterThan(0);
      else expect(b).toBe(0);
    }
  });

  it("headline totals are the sum over unique companies", () => {
    const sum = d.portcos.reduce((a, p) => a + (p.counted ? p.ai.total[1] : 0), 0);
    expect(Math.abs(sum - d.meta.totals.ai[1])).toBeLessThan(0.05);
    expect(d.meta.portcos).toBe(d.portcos.length);
  });

  it("ranks and prioritises counted holdings only", () => {
    const byId = new Map(d.portcos.map((p) => [p.id, p]));
    for (const id of d.priorities.portcos) expect(byId.get(id)?.counted, id).toBe(true);
    for (const l of d.priorities.lighthouses) {
      expect(byId.get(l.pc)?.lev).toBe("control");
      expect(byId.get(l.pc)?.status).toBe("active");
    }
  });

  it("counts only confirmed-active, non-passive JAPAC businesses", () => {
    for (const p of d.portcos) expect(p.counted).toBe(p.status === "active" && p.lev !== "passive" && p.japac);
    expect(d.meta.counted).toBe(d.portcos.filter((p) => p.counted).length);
    for (const m of d.mvs) expect(m.stats.n).toBe(d.portcos.filter((p) => p.counted && p.mv === m.id).length);
  });

  it("never prices a non-Japanese company at the Japanese wage", () => {
    for (const p of d.portcos) if (p.ai.sized && p.hq !== "JP" && !p.countries.includes("JP")) expect(p.wageCountry, p.name).not.toBe("JP");
  });

  it("has no two companies sharing a website domain unless they are known platform units", () => {
    const dom = (u: string | null) => (u ? u.replace(/^https?:\/\/(www\.)?/, "").split("/")[0].toLowerCase() : null);
    const seen = new Map<string, string[]>();
    for (const p of d.portcos) { const k = dom(p.web); if (k) seen.set(k, [...(seen.get(k) ?? []), p.name]); }
    const dups = [...seen.entries()].filter(([k, v]) => v.length > 1 && !["chcp.jp"].includes(k));
    expect(dups, JSON.stringify(dups)).toEqual([]);
  });

  it("priority lists reference real entities and respect their sizes", () => {
    expect(d.priorities.firms.length).toBeLessThanOrEqual(25);
    expect(d.priorities.mvs.length).toBeLessThanOrEqual(25);
    expect(d.priorities.portcos.length).toBeLessThanOrEqual(100);
    expect(d.priorities.lighthouses.length).toBeLessThanOrEqual(20);
    for (const f of d.priorities.firms) expect(firmIds.has(f)).toBe(true);
    for (const m of d.priorities.mvs) expect(mvIds.has(m)).toBe(true);
    for (const p of d.priorities.portcos) expect(pcIds.has(p)).toBe(true);
    for (const l of d.priorities.lighthouses) expect(pcIds.has(l.pc)).toBe(true);
  });
});

describe("explorer helpers", () => {
  const mvById = new Map(d.mvs.map((m) => [m.id, m]));
  it("default scope returns counted holdings; scope=all returns everything", () => {
    expect(applyFilters(d, EMPTY_FILTERS, mvById).length).toBe(d.meta.counted);
    expect(applyFilters(d, { ...EMPTY_FILTERS, scope: "all" }, mvById).length).toBe(d.portcos.length);
  });
  it("firm filter returns only that firm's holdings", () => {
    const f = d.firms[0].id;
    const list = applyFilters(d, { ...EMPTY_FILTERS, firm: f }, mvById);
    expect(list.every((p) => p.owners.some((o) => o.firm === f))).toBe(true);
  });
  it("country matrix column totals count each company once", () => {
    const { cols } = countryMatrix(d.portcos, mvById, "l1");
    expect([...cols.values()].reduce((a, c) => a + c.n, 0)).toBe(d.portcos.length);
  });
  it("firm matrix rows cover co-owned companies once per sponsor", () => {
    const { rows } = firmMatrix(d.portcos, mvById, "l1");
    const edges = d.portcos.reduce((a, p) => a + new Set(p.owners.map((o) => o.firm).filter((f) => f.startsWith("F-"))).size, 0);
    expect([...rows.values()].reduce((a, r) => a + r.n, 0)).toBe(edges);
  });
  it("CSV escapes commas, quotes and newlines", () => {
    expect(toCsv([["a,b", 'say "hi"', "x\ny", null]])).toBe('﻿"a,b","say ""hi""","x\ny",');
  });
});
