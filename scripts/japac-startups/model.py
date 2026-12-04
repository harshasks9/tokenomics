#!/usr/bin/env python3
"""JAPAC AI startup book model (Stage A, Phase 3).

Pure functions over src/lib/japac-startups/model/params.json (merged with an optional, git-ignored
inputs.local.json holding Google-internal inputs). Every number the memo quotes comes from run().
The workbook built by build_xlsx.py implements the same line arithmetic as spreadsheet formulas;
check_xlsx.py proves the two agree after a LibreOffice recalculation.

Time grid: T0 = exit FY2026 (Dec 2026). Y1..Y3 = exits of FY2027..FY2029 (months 12, 24, 36).
Money: US$ millions unless a key says _k (thousands).
"""
from __future__ import annotations

import copy
import json
import math
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PARAMS = os.path.join(ROOT, "src", "lib", "japac-startups", "model", "params.json")
LOCAL = os.path.join(ROOT, "src", "lib", "japac-startups", "model", "inputs.local.json")
SCEN = ("cons", "base", "aggr")
YEARS = (1, 2, 3)
COMP = ("a", "b", "c", "d")
RULES = ("R1", "R2", "R3", "R4")
TIERS = [("t100", 100.0, None), ("t50", 50.0, 100.0), ("t10", 10.0, 50.0), ("t1", 1.0, 10.0), ("t01", 0.1, 1.0), ("tlt", 0.0, 0.1)]


# ---------------------------------------------------------------- params

def load_params(path: str = PARAMS, local: str | None = LOCAL) -> dict:
    P = json.load(open(path, encoding="utf-8"))
    if local and os.path.exists(local):
        L = json.load(open(local, encoding="utf-8"))
        idx = {(p["key"], p["entity"]): p for p in P["params"]}
        for p in L.get("params", []):
            if (p["key"], p["entity"]) in idx:
                idx[(p["key"], p["entity"])].update({k: v for k, v in p.items() if k in SCEN + ("label", "conf", "src", "note")})
            else:
                P["params"].append(p)
        P["meta"]["local_inputs_applied"] = True
    return P


class Lookup:
    """param(key, entity, scen) with fallback entity -> '*'."""

    def __init__(self, P: dict):
        self.idx = {(p["key"], p["entity"]): p for p in P["params"]}

    def __call__(self, key: str, entity: str, scen: str) -> float:
        p = self.idx.get((key, entity)) or self.idx.get((key, "*"))
        if p is None:
            raise KeyError(f"missing param {key}|{entity}")
        return float(p[scen])

    def has(self, key: str, entity: str) -> bool:
        return (key, entity) in self.idx or (key, "*") in self.idx


def ctrl_default(P: dict) -> dict:
    c = P["control"]
    return {"gcr": c["gcr"], "attr": c["attr"], "retain_grad": c["retain_grad"], "gcr_l1": c["gcr_l1"], "gcr_l2": c["gcr_l2"], "gcr_l3": c["gcr_l3"]}


# ---------------------------------------------------------------- helpers

def pf(v, s):
    """Price factor: revenue multiplier per year from blended price change p with constant elasticity e."""
    p, e = v("price_change", "*", s), v("elasticity", "*", s)
    return (1 + p) ** (1 - e)


def lang_mult(v, r, s):
    return 1 + v("lang_share", r, s) * (v("lang_premium", r, s) - 1)


def logmean(a: float, b: float) -> float:
    """Recognised revenue in a year whose run rate moves geometrically from a to b."""
    if a <= 0 or b <= 0:
        return (a + b) / 2
    if abs(a - b) < 1e-9:
        return a
    return (b - a) / math.log(b / a)


def mix_of(v, entity, s):
    m = {c: v(f"mix_{c}", entity, s) for c in COMP}
    t = sum(m.values()) or 1
    return {c: m[c] / t for c in COMP}


# ---------------------------------------------------------------- line builders

def lines_for(P: dict, s: str, ctrl: dict) -> list[dict]:
    """Every dollar sits on exactly one line. Line RR values are pre-attribution, in US$m."""
    v = Lookup(P)
    regions = P["regions"]
    out = []
    PF = pf(v, s)
    drift = (1 + v("spend_drift", "*", s)) * PF
    retain = 1.0 if ctrl["retain_grad"] else 0.0

    for R in regions:
        r = R["id"]
        layer = R["layer"]
        lm = lang_mult(v, r, s)
        pl = v("price_level", r, s)
        elig = v("elig", r, s)
        wm = v("win_mod", r, s)
        # Population counts are by founder origin; only the share billed in JAPAC is a direct new-logo opportunity.
        # The rest is the C7 allowance below (counted under R3/R4 only).
        inreg = 1 - v("outside_share", r, s)
        elig_in = elig * inreg

        # C1 existing book: retention + expansion of current workloads
        rr0 = v("baseline_rr", "*", s) * v("base_share", r, s)
        g1 = (1 - v("churn", "C1", s)) * (1 + v("usage_growth", "C1", s)) * PF * (1 - v("grad_rate", "C1", s) * (1 - retain))
        rr = [rr0] + [rr0 * g1 ** y for y in YEARS]
        out.append(line("C1", r, layer, rr, mix_of(v, "C1", s), cust=None, note="baseline x annual factor"))

        # C2 competitive displacement: share of competitor-hosted AI spend in Series B+ companies migrated per year
        base_b = v("pop_B_stock", r, s) * v("spend_T0_k", "C4", s) / 1000 * pl * lm
        disp = [base_b * drift ** (y - 1) * v("disp_rate", "C2", s) * elig_in * wm for y in YEARS]
        G2 = (1 + v("usage_growth", "C2", s)) * PF
        f2 = v("fail", "C2", s)
        rr2 = [0.0]
        for Y in YEARS:
            rr2.append(sum(disp[y - 1] * (1 - f2) ** (Y - y + 0.5) * G2 ** (Y - y) for y in YEARS if y <= Y))
        out.append(line("C2", r, layer, rr2, mix_of(v, "C2", s), cust=None, acq=[d * v("cac_per_usd_m", "C2", s) for d in disp]))

        # C4 scaleups (Series B-D) and C5 emerging (pre-seed to Series A): population vintages
        for k, stage in (("C4", "B"), ("C5", "seedA")):
            stock = v(f"pop_{stage}_stock", r, s)
            new1 = v(f"pop_{stage}_new", r, s)
            gpop = v("pop_growth", r, s)
            wins = []
            for y in YEARS:
                opp = new1 * (1 + gpop) ** (y - 1) + stock * v("decision_rate", k, s)
                wins.append(opp * elig_in * v("reach", k, s) * v("reach_mod", r, s) * v("win", k, s) * wm)
            G = (1 + v("usage_growth", k, s)) * PF
            S0 = v("spend_T0_k", k, s) / 1000 * pl * lm * v("wallet", k, s)
            fail = v("fail", k, s)
            lag = v("lag_m", k, s)
            ramps = [v("ramp1", k, s), v("ramp2", k, s), v("ramp3", k, s)]
            credits = [v("credit1", k, s), v("credit2", k, s), 0.0]
            conc = v("concession", k, s)
            rrk, cust = [0.0], [0.0]
            for Y in YEARS:
                tot, n = 0.0, 0.0
                for y in YEARS:
                    if y > Y:
                        continue
                    j = Y - y + 1
                    prod = max(0.0, 1 - lag / 12) if j == 1 else 1.0
                    surv = (1 - fail) ** (j - 0.5)
                    spend = S0 * drift ** (y - 1) * ramps[j - 1] * G ** (j - 1) * (1 - credits[j - 1]) * (1 - conc)
                    tot += wins[y - 1] * prod * surv * spend
                    n += wins[y - 1] * prod * surv
                rrk.append(tot)
                cust.append(n)
            acq = [w * (v("cac_k", k, s) + v("credits_k", k, s) * v("credit_cogs", "*", s)) / 1000 for w in wins]
            out.append(line(k, r, layer, rrk, mix_of(v, k, s), cust=cust, wins=wins, acq=acq))

        # C3u unidentified future breakouts (>= $10M AI spend by FY2029) billed in JAPAC, net of the named
        # JAPAC-billed watchlist in this region (existing Google customers included: they are in the pool and in C1)
        pool = (v("pop_seedA_stock", r, s) + v("pop_B_stock", r, s)) * inreg
        named_p = sum(n["p_reach"][s] for n in P["named"]
                      if n["region"] == r and n["cohort"] in ("C3", "C7", "C6") and n["pot_spend"]["base"] >= 10
                      and n["flags"].get("billing_in_japac"))
        n_unid = max(0.0, pool * v("p_breakout", "C3u", s) - named_p)
        timing = [v("timing1", "C3u", s), v("timing2", "C3u", s), v("timing3", "C3u", s)]
        spend29 = v("spend29", "C3u", s) * pl * lm
        exp3 = n_unid * v("p_google", "C3u", s) * v("wallet", "C3u", s) * elig * wm
        rr3 = [0.0] + [exp3 * spend29 * timing[y - 1] for y in YEARS]  # timing = P(emerged, won, in production) x ramp by exit of year y
        out.append(line("C3u", r, layer, rr3, mix_of(v, "C3u", s), cust=[0.0] + [n_unid * v("p_google", "C3u", s) * elig * wm * timing[y - 1] for y in YEARS],
                        acq=[n_unid * v("p_google", "C3u", s) * v("cac_k", "C3u", s) / 1000 / 3] * 3, n_unid=n_unid))

        # C7 allowance: region-founded companies billed outside JAPAC (unnamed), proportional to in-region new-logo wins
        os_ = v("outside_share", r, s)
        ratio = os_ / (1 - os_) if os_ < 1 else 0.0
        base_lines = [l for l in out if l["region"] == r and l["cohort"] in ("C2", "C4", "C5", "C3u")]
        rr7 = [sum(l["rr"][i] for l in base_lines) * ratio * v("c7_relative_win", "*", s) for i in range(4)]
        out.append(line("C7a", r, layer, rr7, mix_of(v, "C4", s), cust=None, eng_share=v("eng_share", r, s)))

    # Named watchlist (breakouts C3, distribution platforms C6, billed-outside C7, GCR going-global C8)
    for n in P["named"]:
        r = n["region"]
        R = next(x for x in regions if x["id"] == r)
        cur, pot = n["cur_spend"], n["pot_spend"][s]
        path = [cur * (pot / cur) ** (Y / 3) if cur > 0 else pot * Y / 3 for Y in YEARS]
        timing = [v("timing1", n["cohort"], s), v("timing2", n["cohort"], s), v("timing3", n["cohort"], s)]
        pr, pg, w = n["p_reach"][s], n["p_google"][s], n["wallet"]
        rr = [0.0] + [pr * pg * timing[i] * w * path[i] for i in range(3)]  # new logos: zero Google RR at T0 (existing customers sit in C1)
        m = n["mix"]
        t = sum(m.values()) or 1
        out.append(line("N", r, R["layer"], rr, {c: m[c] / t for c in COMP}, cust=None, named=n,
                        acq=[pr * pg * v("cac_k", n["cohort"], s) / 1000 / 3] * 3))

    # C8u unnamed going-global allowance (CN-GG)
    cg = next((x for x in regions if x["id"] == "CN-GG"), None)
    if cg:
        n_u = v("c8u_count", "CN-GG", s)
        rr8 = [0.0] + [n_u * v("c8u_spend29", "CN-GG", s) * v("p_google", "C8u", s) * v("wallet", "C8u", s) * v(f"timing{y}", "C8u", s) for y in YEARS]
        out.append(line("C8u", "CN-GG", "gcr", rr8, mix_of(v, "C8u", s), cust=None, in_share=v("c8u_in_share", "CN-GG", s),
                        acq=[n_u * v("p_google", "C8u", s) * v("cac_k", "C8u", s) / 1000 / 3] * 3))
    return out


def line(cohort, region, layer, rr, mix, cust=None, named=None, wins=None, acq=None, **kw):
    lid = f"N|{named['id']}" if named else f"{cohort}|{region}"
    d = {"id": lid, "cohort": cohort, "region": region, "layer": layer, "rr": [float(x) for x in rr], "mix": mix,
         "cust": cust, "named": named, "wins": wins, "acq": acq or [0.0, 0.0, 0.0]}
    d.update(kw)
    return d


# ---------------------------------------------------------------- attribution & layers

def factor(l: dict, rule: str, ctrl: dict) -> float:
    """Share of a line's dollars that counts in the JAPAC startup book under an attribution rule and the GCR layer controls."""
    if l["layer"] == "gcr" and not ctrl["gcr"]:
        return 0.0
    n = l["named"]
    if n is not None:
        f = n["flags"]
        if l["layer"] == "gcr":
            if ctrl["gcr_l1"] and f.get("prc_controlled"):
                return 0.0
            if ctrl["gcr_l2"] and f.get("ts_risk"):
                return 0.0
        if f.get("existing_google") == "yes":
            return 0.0  # already inside C1
        if f.get("grad") and not ctrl["retain_grad"]:
            return 0.0  # above the strategic threshold: leaves the startup book
        billed_in = 1.0 if f.get("billing_in_japac") else 0.0
        legal_in = 1.0 if f.get("legal_hq_in_scope") else 0.0
        eng_in = 1.0 if f.get("eng_in_scope") else 0.0
        return {"R1": billed_in, "R2": legal_in, "R3": 1.0, "R4": eng_in}[rule]
    if l["cohort"] == "C7a":
        return {"R1": 0.0, "R2": 0.0, "R3": 1.0, "R4": l["eng_share"]}[rule]
    if l["cohort"] == "C8u":
        return {"R1": l["in_share"], "R2": l["in_share"], "R3": 1.0, "R4": l["in_share"]}[rule]
    return 1.0


def legal_keep(v, l: dict, ctrl: dict, s: str) -> dict:
    """Share of each component that Google may count, given the GCR legal/policy layers.
    L0 (always on, not a toggle): Claude and other partner models (b) are not sellable to Hong Kong customers or to
    PRC-controlled companies (Anthropic and OpenAI region policies, bound into Google's terms); accelerator capacity (c)
    for PRC-headquartered companies needs a BIS licence (EAR 744.24) and is not counted until one exists.
    L1 removes PRC-controlled companies; L2 removes trust-and-safety-restricted verticals; L3 removes first-party Gemini (a)
    for Hong Kong (downside if Google legal does not confirm Agent Platform availability). The existing book (C1) is
    actual revenue, so L0 does not apply to it. Simplifications [COUNSEL]: the (c) cut applies to every PRC-controlled
    company regardless of the 12M aggregate-TPP licence threshold, and it is keyed to PRC control rather than to where
    the company or its ultimate parent is headquartered; Hong Kong-headquartered companies keep (c)."""
    one = {c: 1.0 for c in COMP}
    if l["layer"] != "gcr":
        return one
    r = l["region"]
    hk = r == "HK"
    l3a = 1.0 if (ctrl["gcr_l3"] and hk) else 0.0
    n = l["named"]
    if n is not None:
        f = n["flags"]
        prc = bool(f.get("prc_controlled"))
        k = {c: 1.0 for c in COMP}
        if prc or hk:
            k["b"] = 0.0
        if prc:
            k["c"] = 0.0
        k["a"] *= 1 - l3a
        return k
    prc, ts = v("prc_share", r, s), v("ts_share", r, s)
    l0 = 0.0 if l["cohort"] == "C1" else 1.0
    L1 = 1.0 if ctrl["gcr_l1"] else 0.0
    L2 = 1.0 if ctrl["gcr_l2"] else 0.0
    k = {}
    for c in COMP:
        isb = 1.0 if c == "b" else 0.0
        isc = 1.0 if c == "c" else 0.0  # PRC-controlled share: no (b), and no (c) until a BIS licence exists
        base = (1 - prc) * (1 - (1.0 if hk else 0.0) * l0 * isb) + prc * (1 - L1) * (1 - l0 * (isb + isc))
        k[c] = base * (1 - ts * L2) * (1 - (l3a if c == "a" else 0.0))
    return k


# ---------------------------------------------------------------- run

def run(P: dict, s: str, ctrl: dict | None = None) -> dict:
    ctrl = ctrl or ctrl_default(P)
    v = Lookup(P)
    L = lines_for(P, s, ctrl)
    for l in L:
        k = legal_keep(v, l, ctrl, s)
        K = sum(l["mix"][c] * k[c] for c in COMP)
        l["mix0"], l["keep"], l["K"] = l["mix"], k, K
        if K > 0:
            l["mix"] = {c: l["mix0"][c] * k[c] / K for c in COMP}
        l["f"] = {rule: factor(l, rule, ctrl) * K for rule in RULES}
        l["count"] = [x * l["f"][ctrl["attr"]] for x in l["rr"]]
    tot = [sum(l["count"][i] for l in L) for i in range(4)]
    by_rule = {rule: [sum(l["rr"][i] * l["f"][rule] for l in L) for i in range(4)] for rule in RULES}
    by_cohort, by_region, by_comp = {}, {}, {c: [0.0] * 4 for c in COMP}
    for l in L:
        k = l["named"]["cohort"] if l["named"] else ("C7" if l["cohort"] == "C7a" else ("C8" if l["cohort"] == "C8u" else ("C3" if l["cohort"] == "C3u" else l["cohort"])))
        by_cohort.setdefault(k, [0.0] * 4)
        by_region.setdefault(l["region"], [0.0] * 4)
        for i in range(4):
            by_cohort[k][i] += l["count"][i]
            by_region[l["region"]][i] += l["count"][i]
            for c in COMP:
                by_comp[c][i] += l["count"][i] * l["mix"][c]
    recog = [logmean(tot[i], tot[i + 1]) for i in range(3)]
    # gross margin and contribution at exit FY2029 run rate and FY recognised
    gm = {c: v(f"gm_{c}", "*", s) for c in COMP}
    gm_rr3 = sum(by_comp[c][3] * gm[c] for c in COMP)
    acq = [sum(l["acq"][i] * l["f"][ctrl["attr"]] for l in L) for i in range(3)]
    recog_comp = {c: [logmean(by_comp[c][i], by_comp[c][i + 1]) for i in range(3)] for c in COMP}
    gp = [sum(recog_comp[c][i] * gm[c] for c in COMP) for i in range(3)]
    contrib = [gp[i] - acq[i] for i in range(3)]
    # capacity: accelerator-equivalent chips implied by component (c) at exit FY2029
    chip_year = v("usd_per_chip_hour", "*", s) * 8760 * v("utilisation", "*", s) / 1e6
    chips = {r: sum(l["count"][3] * l["mix"]["c"] for l in L if l["region"] == r) / chip_year for r in by_region}
    return {"scen": s, "ctrl": ctrl, "lines": L, "total": tot, "recognised": recog, "by_rule": by_rule, "by_cohort": by_cohort,
            "by_region": by_region, "by_comp": by_comp, "gm_rr3": gm_rr3, "acq": acq, "gross_profit": gp, "contribution": contrib,
            "chips": chips, "cagr": (tot[3] / tot[0]) ** (1 / 3) - 1 if tot[0] > 0 else None,
            "gap_to_target": v("target_rr", "*", s) - tot[3]}


# ---------------------------------------------------------------- feasibility tests

def norm_cdf(x: float) -> float:
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def tail_share(mean: float, sigma: float, lo: float, hi: float | None, revenue: bool = False) -> float:
    """Share of a lognormal population (given its mean and sigma) with values in [lo, hi).
    revenue=True returns the share of total value held by that band (partial expectation)."""
    if mean <= 0:
        return 0.0
    mu = math.log(mean) - sigma ** 2 / 2
    shift = sigma ** 2 if revenue else 0.0

    def cdf(x):
        return 0.0 if x <= 0 else norm_cdf((math.log(x) - mu - shift) / sigma)

    return (1 if hi is None else cdf(hi)) - cdf(lo)


def tiers(P: dict, res: dict) -> dict:
    """Expected number of customers by annual Google AI consumption tier at exit FY2029."""
    v = Lookup(P)
    s = res["scen"]
    sig = v("lognormal_sigma", "*", s)
    out = {t[0]: 0.0 for t in TIERS}
    rev = {t[0]: 0.0 for t in TIERS}
    for l in res["lines"]:
        f = l["f"][res["ctrl"]["attr"]]
        if f == 0:
            continue
        if l["named"]:
            n = l["named"]
            p = n["p_reach"][s] * n["p_google"][s] * v("timing3", n["cohort"], s)
            sp = n["pot_spend"][s] * n["wallet"]
            for name, lo, hi in TIERS:
                if sp >= lo and (hi is None or sp < hi):
                    out[name] += p * f
                    rev[name] += p * f * sp
        elif l["cohort"] == "C3u":
            n = l["cust"][3] * f
            sp = l["count"][3] / n if n > 0 else 0
            for name, lo, hi in TIERS:
                if sp >= lo and (hi is None or sp < hi):
                    out[name] += n
                    rev[name] += l["count"][3]
        elif l["cohort"] in ("C4", "C5") and l["cust"] and l["cust"][3] > 0:
            n = l["cust"][3] * f
            mean = l["count"][3] / n if n > 0 else 0
            for name, lo, hi in TIERS:
                out[name] += n * tail_share(mean, sig, lo, hi)
                rev[name] += l["count"][3] * tail_share(mean, sig, lo, hi, revenue=True)
        elif l["cohort"] == "C1":
            # survivors after churn (expansion is per customer), times the line's attribution factor
            n = v("baseline_customers", "*", s) * v("base_share", l["region"], s) * (1 - v("churn", "C1", s)) ** 3 * f
            mean = l["count"][3] / n if n > 0 else 0
            for name, lo, hi in TIERS:
                out[name] += n * tail_share(mean, v("c1_sigma", "*", s), lo, hi)
                rev[name] += l["count"][3] * tail_share(mean, v("c1_sigma", "*", s), lo, hi, revenue=True)
    return {"count": out, "revenue": rev}


def concentration(P: dict, res: dict) -> dict:
    """Top-10 and top-25 share of counted exit-FY2029 run rate. Accounts = named watchlist lines (expected counted value)
    plus the existing book's top 20 (base_top20_share of C1, split on a 0.85 geometric decay)."""
    v = Lookup(P)
    s = res["scen"]
    accts = [(l["named"]["name"], l["count"][3]) for l in res["lines"] if l["named"] and l["count"][3] > 0]
    c1 = res["by_cohort"].get("C1", [0, 0, 0, 0])[3]
    top20 = v("base_top20_share", "*", s) * c1
    norm = sum(0.85 ** j for j in range(20))
    accts += [(f"Existing top-20 #{i + 1}", top20 * 0.85 ** i / norm) for i in range(20)]
    accts.sort(key=lambda a: -a[1])
    t = res["total"][3] or 1
    return {"top10": sum(a[1] for a in accts[:10]) / t, "top25": sum(a[1] for a in accts[:25]) / t, "top": accts[:25]}


def tam(P: dict, s: str, ctrl: dict) -> dict:
    """Top-down cross-check: total in-scope startup AI spend across all providers (typical funded companies plus the
    named watchlist), at T0 and exit FY2029, per region. Google's implied share = counted book / TAM."""
    v = Lookup(P)
    PF = pf(v, s)
    drift = (1 + v("spend_drift", "*", s)) * PF
    out = {}
    for R in P["regions"]:
        r = R["id"]
        if R["layer"] == "gcr" and not ctrl["gcr"]:
            continue
        lm, pl = lang_mult(v, r, s), v("price_level", r, s)
        typ = (v("pop_seedA_stock", r, s) * v("spend_T0_k", "C5", s) + v("pop_B_stock", r, s) * v("spend_T0_k", "C4", s)) / 1000 * pl * lm
        n0 = sum(n["cur_spend"] for n in P["named"] if n["region"] == r)
        n3 = sum(n["pot_spend"][s] * n["p_reach"][s] for n in P["named"] if n["region"] == r)
        out[r] = [typ + n0, typ * drift ** 3 * (1 + v("pop_growth", r, s)) ** 3 + n3]
    return out


if __name__ == "__main__":
    P = load_params()
    for s in SCEN:
        res = run(P, s)
        print(s, [round(x) for x in res["total"]], "recognised", [round(x) for x in res["recognised"]])
