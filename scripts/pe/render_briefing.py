#!/usr/bin/env python3
"""
Render public/pe/executive-briefing.md from scripts/pe/briefing.template.md and public/pe/data/pe.json.
Every number in the briefing is a {{token}} computed here from the dataset, so it can be traced and re-rendered.
Aggregates use "counted" holdings only: confirmed active, non-passive, JAPAC businesses.
"""
import json, os, re
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
d = json.load(open(os.path.join(ROOT, "public", "pe", "data", "pe.json"), encoding="utf-8"))
F = {f["id"]: f for f in d["firms"]}
M = {m["id"]: m for m in d["mvs"]}
P = d["portcos"]
W = {w["id"]: w["name"] for w in d["workloads"]}
meta, tot = d["meta"], d["meta"]["totals"]
C = [p for p in P if p.get("counted")]


def usd(v, digits=0):
    if v is None:
        return "—"
    if abs(v) >= 1000:
        return f"${v / 1000:.{1 if abs(v) < 10000 else 0}f}bn"
    return f"${v:.{digits}f}m" if abs(v) >= 10 else f"${v:.1f}m"


def base(p):
    if not p.get("counted"):
        return 0.0
    if p["ai"]["sized"]:
        return p["ai"]["total"][1]
    return (p["ai"].get("imputed") or {"total": [0, 0, 0]})["total"][1]


def owns(p, fid):
    return any(o["firm"] == fid for o in p["owners"])


st = meta["status"]
V = {
    "asof": meta["asOf"], "firms": meta["firms"], "recorded": f"{meta['portcos']:,}", "exits": meta["exited"], "sources": f"{meta['sources']:,}", "mvs": meta["mvs"],
    "active": st.get("active", 0), "unverified": st.get("unverified", 0), "exit_ann": st.get("exit-announced", 0),
    "counted": meta["counted"], "c_control": meta["countedLeverage"].get("control", 0), "c_sig": meta["countedLeverage"].get("significant", 0),
    "passive": meta["leverage"].get("passive", 0), "nonjapac": meta["nonJapac"],
    "sized": meta["sizedCounted"], "from_rev_hc": meta["fromRevenueHeadcount"], "imputed": tot["imputed"], "unsized": meta["unsizedCounted"],
    "imp_share": f"{100 * tot['imputedShare']:.0f}%",
    "with_rev": meta["withRevenue"], "with_emp": meta["withEmployees"],
    "ai_sized_low": usd(tot["ai"][0]), "ai_sized_base": usd(tot["ai"][1]), "ai_sized_high": usd(tot["ai"][2]),
    "ai_adj_low": usd(tot["aiAdj"][0]), "ai_adj_base": usd(tot["aiAdj"][1]), "ai_adj_high": usd(tot["aiAdj"][2]),
    "eb_sized_base": usd(tot["ebitda"][1]), "eb_adj_base": usd(tot["ebitdaAdj"][1]), "eb_adj_low": usd(tot["ebitdaAdj"][0]), "eb_adj_high": usd(tot["ebitdaAdj"][2]),
    "seat_share": f"{100 * tot['aiSeat'][1] / max(tot['ai'][1], 1e-9):.0f}%",
    "ai_control": usd(sum(base(p) for p in C if p["lev"] == "control")),
    "n_jp": sum(1 for p in C if p["hq"] == "JP"), "n_in": sum(1 for p in C if p["hq"] == "IN"), "n_kr": sum(1 for p in C if p["hq"] == "KR"),
    "n_au": sum(1 for p in C if p["hq"] in ("AU", "NZ")),
    "sig_assumed": sum(1 for p in C if p["lev"] == "significant" and not p["listed"] and all((o.get("pct") is None) for o in p["owners"] if o["firm"] in F)),
}
live = [m for m in d["mvs"] if m["id"] != "MV-000" and m["stats"]["n"] > 0]
big = [m for m in live if m["stats"]["nFirms"] >= 10]
V["mv_10plus"] = len(big)
V["mv_max_sponsors"] = max((m["stats"]["nFirms"] for m in live), default=0)
for fid, f in F.items():
    k = fid[2:].lower()
    s = f["stats"]
    V.update({f"{k}_n": s["nActive"], f"{k}_cap": s["nCaptured"], f"{k}_ctrl": s["nControl"], f"{k}_ai": usd(s["aiAdj"][1]), f"{k}_infl": f["influence"]["score"]})
for m in live:
    code = m["id"][3:]
    V.update({f"mv_{code}_n": m["stats"]["n"], f"mv_{code}_f": m["stats"]["nFirms"], f"mv_{code}_c": m["stats"]["nCountries"], f"mv_{code}_ai": usd(m["aiAdj"]["total"][1]), f"mv_{code}_rank": m["rank"]})

# ---- firm tiers by confirmed active holdings
by_active = sorted(d["firms"], key=lambda f: (-f["stats"]["nActive"], f["name"]))
V["tier_active"] = ", ".join(f"{f['name']} ({f['stats']['nActive']})" for f in by_active[:8])
by_ctrl = sorted(d["firms"], key=lambda f: (-f["stats"]["nControl"], f["name"]))
V["tier_control"] = ", ".join(f"{f['name']} ({f['stats']['nControl']})" for f in by_ctrl[:8])

# ---- ten firms = the computed engage ranking
TEN_F = d["priorities"]["firms"][:10]
NEXT5 = d["priorities"]["firms"][10:15]
V["ten_firms"] = ", ".join(F[i]["name"] for i in TEN_F)
V["next_five"] = ", ".join(F[i]["name"] for i in NEXT5)
mk = {"JP": "Japan", "KR": "Korea", "IN": "India", "AU": "Australia/NZ", "NZ": "Australia/NZ", "SG": "Southeast Asia", "ID": "Southeast Asia", "MY": "Southeast Asia",
      "TH": "Southeast Asia", "VN": "Southeast Asia", "PH": "Southeast Asia", "CN": "Greater China", "HK": "Greater China", "TW": "Greater China"}
cov_rows = ["| Firm | Confirmed active holdings | Of which controlled | Where they are |", "|---|---:|---:|---|"]
for fid in TEN_F:
    f = F[fid]
    mk_c = Counter(mk.get(p["hq"], "Other") for p in C if owns(p, fid))
    cov_rows.append(f"| {f['name']} | {f['stats']['nActive']} | {f['stats']['nControl']} | " + ", ".join(f"{k} {v}" for k, v in mk_c.most_common(3)) + " |")
V["ten_coverage"] = "\n".join(cov_rows)

# ---- ten clusters (judgement grouping of the model's top-ranked micro-verticals)
CLUSTERS = [
    ("IT services, SIers & MSPs", ("offs", "si", "msp")),
    ("E-commerce, specialty retail & D2C", ("ecom", "spret")),
    ("SME back-office & productivity software", ("bosaas", "prodsw")),
    ("Contract logistics & express", ("3pl", "xpress")),
    ("QSR & café franchises", ("qsr", "cafe")),
    ("CX/KPO, healthcare RCM & corporate-services outsourcing", ("bpo", "rcm", "corp")),
    ("Elderly care & pharmacies", ("eldc", "phar")),
    ("Hospital chains", ("hosp",)),
    ("Retail, MSME, housing, vehicle & digital lenders", ("msme", "hfc", "vehfin", "dlend")),
    ("Automotive components", ("auto",)),
]
codes_live = {m["id"][3:] for m in live}
CLUSTERS = [(lbl, tuple(c for c in grp if c in codes_live)) for lbl, grp in CLUSTERS]
rank_of = {m["id"][3:]: m["rank"] for m in live}
V["cluster_list"] = "\n".join(
    f"{i + 1}. **{lbl}**: {'; '.join(M['MV-' + c]['name'] + f' (#{rank_of[c]})' for c in grp)}."
    for i, (lbl, grp) in enumerate(CLUSTERS))
in_clusters = {c for _, g in CLUSTERS for c in g}
skipped = [m for m in live[:25] if m["id"][3:] not in in_clusters]
V["cluster_skipped"] = "; ".join(f"{m['name']} (#{m['rank']}, {m['stats']['n']} companies, {m['stats']['nCountries']} countr{'y' if m['stats']['nCountries'] == 1 else 'ies'})" for m in skipped) or "none"
cell = lambda fid, grp: sum(1 for p in C if p["mv"][3:] in grp and owns(p, fid))  # noqa: E731
rows = ["| Firm | " + " | ".join(lbl for lbl, _ in CLUSTERS) + " | Total |", "|---|" + "---:|" * (len(CLUSTERS) + 1)]
for fid in TEN_F:
    cs = [cell(fid, g) for _, g in CLUSTERS]
    rows.append(f"| {F[fid]['name']} | " + " | ".join(str(c) if c else "·" for c in cs) + f" | {sum(cs)} |")
colt = [sum(1 for p in C if p["mv"][3:] in g) for _, g in CLUSTERS]
rows.append("| *All 40 firms (companies counted once)* | " + " | ".join(str(c) for c in colt) + f" | {sum(colt)} |")
V["ten_matrix"] = "\n".join(rows)
inmv = [p for p in C if any(p["mv"][3:] in g for _, g in CLUSTERS)]
inter = [p for p in inmv if any(owns(p, f) for f in TEN_F)]
union = [p for p in C if p in inmv or any(owns(p, f) for f in TEN_F)]
V.update({"ten_inter_n": len(inter), "ten_inter_ai": usd(sum(base(p) for p in inter)), "ten_union_n": len(union), "ten_union_ai": usd(sum(base(p) for p in union)),
          "ten_mv_n": len(inmv), "ten_mv_ai": usd(sum(base(p) for p in inmv)),
          "ten_mv_sponsors": len({o["firm"] for p in inmv for o in p["owners"] if o["firm"] in F})})


# ---- tables
def firm_table():
    rows = ["| Firm | Holdings captured (all statuses) | Confirmed active, non-passive | Of which controlled | Employees (disclosed) | AI exposure, base/yr (whole companies, incl. est.) | Demonstrated influence |",
            "|---|---:|---:|---:|---:|---:|---:|"]
    for f in sorted(d["firms"], key=lambda f: -f["stats"]["aiAdj"][1])[:15]:
        s = f["stats"]
        emp = sum((p["emp"]["v"] or 0) for p in C if owns(p, f["id"]) and not p["emp"].get("estimated"))
        rows.append(f"| {f['name']} | {s['nCaptured']} | {s['nActive']} | {s['nControl']} | {int(emp):,} | {usd(s['aiAdj'][1])} | {f['influence']['score']} |")
    return "\n".join(rows)


def aum_table():
    rows = ["| Firm | JAPAC AUM (USD) | Definition, as disclosed | As of |", "|---|---:|---|---|"]
    fs = sorted([f for f in d["firms"] if f.get("japacAumUsdBn")], key=lambda f: -(f["japacAumUsdBn"] or 0))
    for f in fs:
        note = (f["japacAum"].get("definition") or "").replace("|", "/")
        note = note[:150] + ("…" if len(note) > 150 else "")
        flag = " *(not ranked: not an AUM figure)*" if f.get("aumRankNote") else ""
        rows.append(f"| {f['name']} | ${f['japacAumUsdBn']}bn{flag} | {note} | {f['japacAum'].get('asOf') or '—'} |")
    return "\n".join(rows)


def conc_table():
    rows = ["| Micro-vertical | Confirmed companies | Sponsors | Countries | Most active sponsors |", "|---|---:|---:|---:|---|"]
    for m in sorted(live, key=lambda m: (-m["stats"]["nFirms"], -m["stats"]["n"]))[:15]:
        top = sorted(m["stats"]["firms"].items(), key=lambda x: -x[1])[:4]
        rows.append(f"| {m['name']} | {m['stats']['n']} | {m['stats']['nFirms']} | {m['stats']['nCountries']} | " + ", ".join(f"{F[k]['name']} ({v})" for k, v in top if k in F) + " |")
    return "\n".join(rows)


def platform_list():
    out = []
    for f in d["firms"]:
        c = Counter(p["mv"] for p in C if owns(p, f["id"]))
        for mid, n in c.items():
            if n >= 3 and mid != "MV-000":
                ctrl = sum(1 for p in C if p["mv"] == mid and any(o["firm"] == f["id"] and o["stake"] in ("majority", "co-control") for o in p["owners"]))
                out.append((n, ctrl, f["name"], M[mid]["name"]))
    out.sort(key=lambda x: (-x[0], x[2]))
    return "\n".join(f"- **{name}**: {n} confirmed holdings in *{mvn}* ({ctrl} controlled)" for n, ctrl, name, mvn in out[:16])


def ai_table():
    rows = ["| # | Micro-vertical | Cos / sponsors | AI base/yr (incl. est.) | Of which estimated | Repeatability | Feasibility | Lead workloads |", "|---:|---|---:|---:|---:|---:|---:|---|"]
    for m in live[:20]:
        rows.append(f"| {m['rank']} | {m['name']} | {m['stats']['n']} / {m['stats']['nFirms']} | {usd(m['aiAdj']['total'][1])} | {100 * m['aiAdj']['imputedShare']:.0f}% | {m['scores']['repeat']} | {m['scores']['feas']} | {', '.join(W[w] for w in m['ai']['top'][:2])} |")
    return "\n".join(rows)


def workload_table():
    agg = {}
    for p in C:
        if not p["ai"]["sized"]:
            continue
        for ln in p["ai"]["lines"]:
            a = agg.setdefault(ln["w"], [0.0, 0.0, 0.0])
            a[0] += ln["ai"][1]; a[1] += ln["ebitda"][1]; a[2] += ln["pool"]
    ttp = {w["id"]: w["ttp"] for w in d["workloads"]}
    rows = ["| Workload | Process cost in scope | AI spend (base) | EBITDA effect (base) | Time to production |", "|---|---:|---:|---:|---|"]
    for w, (a, e, pool) in sorted(agg.items(), key=lambda x: -x[1][1]):
        rows.append(f"| {W[w]} | {usd(pool)} | {usd(a)} | {usd(e)} | {ttp[w]} |")
    return "\n".join(rows)


FIRST_WAVE = ("offs", "si", "msp", "ecom", "spret")


def lighthouse_table():
    cand = [p for p in C if p["mv"][3:] in FIRST_WAVE and p["status"] == "active" and p["rank"]
            and any(o["firm"] in F and o["stake"] in ("majority", "co-control") for o in p["owners"])]
    cand.sort(key=lambda p: p["rank"])
    rows = ["| Company | HQ | Controlling sponsor | Micro-vertical | AI base/yr | Public AI/cloud evidence |", "|---|---|---|---|---:|---|"]
    seen = Counter()
    for p in cand:
        mvid = p["mv"]
        if seen[mvid] >= 3:
            continue
        seen[mvid] += 1
        ctrl = next(F[o["firm"]]["name"] for o in p["owners"] if o["firm"] in F and o["stake"] in ("majority", "co-control"))
        ev = "yes" if (p["cloud"] or any(re.search(r"\b(ai|artificial intelligence|machine learning|generative|llm|cloud|automation|data science)\b", s["text"], re.I) for s in p["aiSignals"])) else "—"
        aiv = usd(p["ai"]["total"][1]) if p["ai"]["sized"] else f"~{usd(base(p))} (E)"
        rows.append(f"| {p['name']} | {p['hq']} | {ctrl} | {M[mvid]['name']} | {aiv} | {ev} |")
        if len(rows) >= 12:
            break
    return "\n".join(rows)


V.update({"firm_table": firm_table(), "aum_table": aum_table(), "conc_table": conc_table(), "platforms": platform_list(), "ai_table": ai_table(),
          "workload_table": workload_table(), "lighthouse_table": lighthouse_table()})

tpl = open(os.path.join(ROOT, "scripts", "pe", "briefing.template.md"), encoding="utf-8").read()
missing = set()


def sub(mo):
    k = mo.group(1).strip()
    if k not in V:
        missing.add(k)
        return "??"
    return str(V[k])


out = re.sub(r"\{\{([^}]+)\}\}", sub, tpl)
if missing:
    raise SystemExit(f"unknown tokens: {sorted(missing)}")
open(os.path.join(ROOT, "public", "pe", "executive-briefing.md"), "w", encoding="utf-8").write(out)
print("rendered", len(out.split()), "words")
