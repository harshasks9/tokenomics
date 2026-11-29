#!/usr/bin/env python3
"""
Render public/pe/executive-briefing.md from scripts/pe/briefing.template.md and public/pe/data/pe.json.
Every number in the briefing is a {{token}} computed here from the dataset, so it can be traced and re-rendered.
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


def usd(v, digits=0):
    if v is None:
        return "—"
    if abs(v) >= 1000:
        return f"${v / 1000:.{1 if abs(v) < 10000 else 0}f}bn"
    return f"${v:.{digits}f}m" if abs(v) >= 10 else f"${v:.1f}m"


def base(p):
    if p["lev"] == "passive":
        return 0.0
    if p["ai"]["sized"]:
        return p["ai"]["total"][1]
    return (p["ai"].get("imputed") or {"total": [0, 0, 0]})["total"][1]


def mv(code):
    return M[f"MV-{code}"]


def firm_mv(fid, code):
    return sum(1 for p in P if p["mv"] == f"MV-{code}" and any(o["firm"] == fid for o in p["owners"]))


lev = Counter(p["lev"] for p in P)
V = {
    "asof": meta["asOf"], "firms": meta["firms"], "portcos": f"{meta['portcos']:,}", "exits": meta["exited"], "sources": f"{meta['sources']:,}", "mvs": meta["mvs"],
    "control": lev["control"], "significant": lev["significant"], "passive": lev["passive"],
    "sized": meta["sized"], "counted": meta["sizedCounted"], "imputed": tot["imputed"],
    "with_rev": meta["withRevenue"], "with_emp": meta["withEmployees"],
    "ai_sized_low": usd(tot["ai"][0]), "ai_sized_base": usd(tot["ai"][1]), "ai_sized_high": usd(tot["ai"][2]),
    "ai_adj_low": usd(tot["aiAdj"][0]), "ai_adj_base": usd(tot["aiAdj"][1]), "ai_adj_high": usd(tot["aiAdj"][2]),
    "eb_adj_base": usd(tot["ebitdaAdj"][1]), "eb_adj_low": usd(tot["ebitdaAdj"][0]), "eb_adj_high": usd(tot["ebitdaAdj"][2]),
    "seat_base": usd(tot["aiSeat"][1]), "api_base": usd(tot["aiApi"][1]),
    "seat_share": f"{100 * tot['aiSeat'][1] / max(tot['ai'][1], 1e-9):.0f}%",
    "ai_control": usd(sum(base(p) for p in P if p["lev"] == "control")),
    "n_jp": sum(1 for p in P if p["hq"] == "JP"), "n_in": sum(1 for p in P if p["hq"] == "IN"), "n_kr": sum(1 for p in P if p["hq"] == "KR"),
    "n_au": sum(1 for p in P if p["hq"] in ("AU", "NZ")), "n_cn": sum(1 for p in P if p["hq"] in ("CN", "HK", "TW")), "n_sea": sum(1 for p in P if p["hq"] in ("SG", "ID", "MY", "TH", "VN", "PH", "KH")),
    "unverified": sum(1 for p in P if p["status"] == "unverified"),
}
for fid, f in F.items():
    k = fid[2:].lower()
    s = f["stats"]
    V[f"{k}_n"] = s["nActive"]
    V[f"{k}_ctrl"] = s["nControl"]
    V[f"{k}_ai"] = usd(s["aiAdj"][1])
    V[f"{k}_infl"] = f["influence"]["score"]
    V[f"{k}_aum"] = f"${f['japacAumUsdBn']}bn" if f.get("japacAumUsdBn") else "n/d"
for code in [m["id"][3:] for m in d["mvs"] if m["id"] != "MV-000"]:
    m = mv(code)
    V[f"mv_{code}_n"] = m["stats"]["n"]
    V[f"mv_{code}_f"] = m["stats"]["nFirms"]
    V[f"mv_{code}_c"] = m["stats"]["nCountries"]
    V[f"mv_{code}_ai"] = usd(m["aiAdj"]["total"][1])
    V[f"mv_{code}_eb"] = usd(m["aiAdj"]["ebitda"][1])

# 10 x 10 (judgement-selected; see template) -------------------------------------------------
TEN_F = ["F-BAIN", "F-EQT", "F-BX", "F-CARLYLE", "F-TPG", "F-MBK", "F-WARBURG", "F-PEP", "F-INTEGRAL", "F-NAVIS"]
TEN_M = [("offs", "si", "msp"), ("rcm", "bpo"), ("hosp",), ("eldc",), ("qsr",), ("msme", "vehfin", "hfc"), ("spret", "ecom"), ("bosaas", "prodsw"), ("prec", "auto"), ("staff",)]
TEN_LABEL = ["IT services, SIers & MSPs", "Healthcare RCM & CX/KPO outsourcing", "Hospital chains", "Elderly & home care", "QSR & restaurant franchises",
             "Retail, MSME, vehicle & housing lenders", "Specialty retail, D2C & e-commerce", "SME back-office & productivity software", "Precision & automotive components", "Staffing platforms"]
codes_live = {m["id"][3:] for m in d["mvs"]}
TEN_M = [tuple(c for c in grp if c in codes_live) for grp in TEN_M]
cell = lambda fid, grp: sum(1 for p in P if p["mv"][3:] in grp and any(o["firm"] == fid for o in p["owners"]))  # noqa: E731
rows = ["| Firm | " + " | ".join(TEN_LABEL) + " | Total |", "|---|" + "---:|" * (len(TEN_LABEL) + 1)]
for fid in TEN_F:
    cs = [cell(fid, g) for g in TEN_M]
    rows.append(f"| {F[fid]['name']} | " + " | ".join(str(c) if c else "·" for c in cs) + f" | {sum(cs)} |")
colt = [sum(1 for p in P if p["mv"][3:] in g) for g in TEN_M]
rows.append("| *All 40 firms* | " + " | ".join(str(c) for c in colt) + " | |")
V["ten_matrix"] = "\n".join(rows)
inter = [p for p in P if p["lev"] != "passive" and any(p["mv"][3:] in g for g in TEN_M) and any(o["firm"] in TEN_F for o in p["owners"])]
union = [p for p in P if p["lev"] != "passive" and (any(p["mv"][3:] in g for g in TEN_M) or any(o["firm"] in TEN_F for o in p["owners"]))]
inmv = [p for p in P if p["lev"] != "passive" and any(p["mv"][3:] in g for g in TEN_M)]
V.update({"ten_inter_n": len(inter), "ten_inter_ai": usd(sum(base(p) for p in inter)), "ten_union_n": len(union), "ten_union_ai": usd(sum(base(p) for p in union)),
          "ten_mv_n": len(inmv), "ten_mv_ai": usd(sum(base(p) for p in inmv)),
          "ten_mv_sponsors": len({o["firm"] for p in inmv for o in p["owners"] if o["firm"] in F})})

# tables ------------------------------------------------------------------------------------
def firm_table():
    rows = ["| Firm | Active JAPAC holdings | Control | Employees (disclosed) | AI base/yr (incl. est.) | Influence | JAPAC AUM (USD, where disclosed) |", "|---|---:|---:|---:|---:|---:|---:|"]
    for f in sorted(d["firms"], key=lambda f: -f["stats"]["aiAdj"][1])[:15]:
        s = f["stats"]
        rows.append(f"| {f['name']} | {s['nActive']} | {s['nControl']} | {s['employeesGross']:,} | {usd(s['aiAdj'][1])} | {f['influence']['score']} | {('$' + str(f['japacAumUsdBn']) + 'bn') if f.get('japacAumUsdBn') and f['ranks']['aum'] else 'n/d'} |")
    return "\n".join(rows)


def conc_table():
    rows = ["| Micro-vertical | Companies | Sponsors | Countries | Most active sponsors |", "|---|---:|---:|---:|---|"]
    for m in sorted([m for m in d["mvs"] if m["id"] != "MV-000"], key=lambda m: (-m["stats"]["nFirms"], -m["stats"]["n"]))[:15]:
        top = sorted(m["stats"]["firms"].items(), key=lambda x: -x[1])[:4]
        rows.append(f"| {m['name']} | {m['stats']['n']} | {m['stats']['nFirms']} | {m['stats']['nCountries']} | " + ", ".join(f"{F[k]['name']} ({v})" for k, v in top if k in F) + " |")
    return "\n".join(rows)


def platform_list():
    out = []
    for f in d["firms"]:
        c = Counter(p["mv"] for p in P if any(o["firm"] == f["id"] for o in p["owners"]))
        for mid, n in c.items():
            if n >= 3 and mid != "MV-000":
                out.append((n, f["name"], M[mid]["name"]))
    out.sort(key=lambda x: (-x[0], x[1]))
    return "\n".join(f"- **{name}** — {n} companies in *{mvn.lower()}*" for n, name, mvn in out[:16])


def ai_table():
    rows = ["| # | Micro-vertical | Cos / sponsors | AI base/yr (incl. est.) | EBITDA base/yr | Repeatability | Feasibility | Lead workloads |", "|---:|---|---:|---:|---:|---:|---:|---|"]
    for m in d["mvs"][:20]:
        if m["id"] == "MV-000":
            continue
        rows.append(f"| {m['rank']} | {m['name']} | {m['stats']['n']} / {m['stats']['nFirms']} | {usd(m['aiAdj']['total'][1])} | {usd(m['aiAdj']['ebitda'][1])} | {m['scores']['repeat']} | {m['scores']['feas']} | {', '.join(W[w] for w in m['ai']['top'][:2])} |")
    return "\n".join(rows)


def workload_table():
    agg = {}
    for p in P:
        if p["lev"] == "passive" or not p["ai"]["sized"]:
            continue
        for ln in p["ai"]["lines"]:
            a = agg.setdefault(ln["w"], [0.0, 0.0, 0.0])
            a[0] += ln["ai"][1]; a[1] += ln["ebitda"][1]; a[2] += ln["pool"]
    ttp = {w["id"]: w["ttp"] for w in d["workloads"]}
    rows = ["| Workload | Process cost in scope | AI spend (base) | EBITDA effect (base) | Time to production |", "|---|---:|---:|---:|---|"]
    for w, (a, e, pool) in sorted(agg.items(), key=lambda x: -x[1][1]):
        rows.append(f"| {W[w]} | {usd(pool)} | {usd(a)} | {usd(e)} | {ttp[w]} |")
    return "\n".join(rows)


def lighthouse_table():
    rows = ["| Company | HQ | Controlling sponsor | Micro-vertical | Why |", "|---|---|---|---|---|"]
    for l in d["priorities"]["lighthouses"][:12]:
        p = next(x for x in P if x["id"] == l["pc"])
        ctrl = next((F[o["firm"]]["name"] for o in p["owners"] if o["firm"] in F and o["stake"] in ("majority", "co-control")), "—")
        why = l["why"].split(";", 1)[1].strip() if ";" in l["why"] else l["why"]
        rows.append(f"| {p['name']} | {p['hq']} | {ctrl} | {M[p['mv']]['name']} | {why} |")
    return "\n".join(rows)


V.update({"firm_table": firm_table(), "conc_table": conc_table(), "platforms": platform_list(), "ai_table": ai_table(), "workload_table": workload_table(), "lighthouse_table": lighthouse_table()})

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
