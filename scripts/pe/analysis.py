#!/usr/bin/env python3
"""Computed answers that the executive briefing quotes (run after build.py). Prints markdown-ready facts."""
import json, os
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
d = json.load(open(os.path.join(ROOT, "public", "pe", "data", "pe.json"), encoding="utf-8"))
F = {f["id"]: f for f in d["firms"]}
M = {m["id"]: m for m in d["mvs"]}
P = d["portcos"]
W = {w["id"]: w["name"] for w in d["workloads"]}
usd = lambda v: "—" if v is None else (f"${v/1000:.2f}bn" if abs(v) >= 1000 else f"${v:.1f}m")  # noqa: E731
base = lambda p: 0 if p["lev"] == "passive" else (p["ai"]["total"][1] if p["ai"]["sized"] else (p["ai"]["imputed"] or {"total": [0, 0, 0]})["total"][1])  # noqa: E731
ebit = lambda p: 0 if p["lev"] == "passive" else (p["ai"]["ebitda"][1] if p["ai"]["sized"] else (p["ai"]["imputed"] or {"ebitda": [0, 0, 0]})["ebitda"][1])  # noqa: E731

m = d["meta"]
print("# META", m["firms"], m["portcos"], m["exited"], m["sources"], m["mvs"], "sized", m["sized"], "counted", m["sizedCounted"], "lev", m["leverage"])
print("totals sized", m["totals"]["ai"], "adj", m["totals"]["aiAdj"], "ebitda adj", m["totals"]["ebitdaAdj"], "imputed", m["totals"]["imputed"], "seat", m["totals"]["aiSeat"], "api", m["totals"]["aiApi"])
print("country", Counter(p["hq"] for p in P).most_common(12))
print("status", Counter(p["status"] for p in P))
ctrl = [p for p in P if p["lev"] == "control"]
print("control cos", len(ctrl), "by country", Counter(p["hq"] for p in ctrl).most_common(8))

print("\n# Q1 firms: control holdings, all holdings, employees, AI adj, influence")
rows = sorted(d["firms"], key=lambda f: -f["stats"]["aiAdj"][1])
for f in rows[:20]:
    s = f["stats"]
    print(f"{f['name'][:24]:24} n={s['nActive']:3} ctrl={s['nControl']:3} emp={s['employeesGross']:>8} aiAdj={usd(s['aiAdj'][1]):>8} ebitAdj={usd(s['ebitdaAdj'][1]):>8} infl={f['influence']['score']:3} eng#{f['ranks']['engage']}")

print("\n# Q2 MVs by companies (top 15)")
for mv in sorted(d["mvs"], key=lambda x: -x["stats"]["n"])[:15]:
    print(f"{mv['name'][:60]:60} n={mv['stats']['n']:3} sponsors={mv['stats']['nFirms']:2} ctry={mv['stats']['nCountries']}")

print("\n# Q3 similar bets: MVs with >=6 sponsors")
for mv in sorted(d["mvs"], key=lambda x: -x["stats"]["nFirms"]):
    if mv["stats"]["nFirms"] >= 6:
        fs = sorted(mv["stats"]["firms"].items(), key=lambda x: -x[1])
        print(f"{mv['name'][:55]:55} sponsors={mv['stats']['nFirms']:2} n={mv['stats']['n']:2} :: " + ", ".join(f"{F[k]['name']}({v})" for k, v in fs if k in F))

print("\n# platforms: firms with >=3 companies in the same MV (buy-and-build / multi-platform)")
for f in d["firms"]:
    c = Counter(p["mv"] for p in P if any(o["firm"] == f["id"] for o in p["owners"]))
    for mv, n in c.items():
        if n >= 3 and mv != "MV-000":
            print(f"{f['name']:26} {M[mv]['name'][:60]:60} {n}")

print("\n# Q4 top MVs composite with play")
for mv in d["mvs"][:25]:
    print(f"#{mv['rank']:2} {mv['name'][:58]:58} n={mv['stats']['n']:2} sp={mv['stats']['nFirms']:2} aiAdj={usd(mv['aiAdj']['total'][1]):>8} rep={mv['scores']['repeat']} feas={mv['scores']['feas']} comp={mv['scores']['composite']} top={[W[w] for w in mv['ai']['top'][:2]]}")

print("\n# Q5 influence: ops teams & programmes")
for f in sorted(d["firms"], key=lambda f: -f["influence"]["score"])[:20]:
    print(f"{f['name'][:24]:24} infl={f['influence']['score']:3} parts={f['influence']['parts']} ops={f['ops']['team']} progs={len(f['ops']['programs'])} gpo={f['ops']['gpo']}")

print("\n# Q6 workloads: totals across counted companies (sized only) by workload")
wl = defaultdict(lambda: [0.0, 0.0, 0.0])
for p in P:
    if p["lev"] == "passive" or not p["ai"]["sized"]:
        continue
    for ln in p["ai"]["lines"]:
        wl[ln["w"]][0] += ln["ai"][1]
        wl[ln["w"]][1] += ln["ebitda"][1]
        wl[ln["w"]][2] += ln["pool"]
for w, (a, e, pool) in sorted(wl.items(), key=lambda x: -x[1][1]):
    print(f"{W[w]:40} ai={usd(a):>8} ebitda={usd(e):>8} pool={usd(pool):>9}")

print("\n# Q7 candidate 10x10: engage top 12 firms x top 12 MVs (company counts, aiAdj)")
tf = [F[i] for i in d["priorities"]["firms"][:12]]
tm = [M[i] for i in d["priorities"]["mvs"][:14]]
for f in tf:
    cells = []
    for mv in tm:
        cos = [p for p in P if p["mv"] == mv["id"] and any(o["firm"] == f["id"] for o in p["owners"])]
        cells.append(str(len(cos)) if cos else ".")
    print(f"{f['name'][:22]:22} " + " ".join(f"{c:>2}" for c in cells))
print("cols:", [mv["name"][:28] for mv in tm])

print("\n# Q8 opportunity slices")
lev = [p for p in P if p["lev"] != "passive"]
print("all non-passive", len(lev), "aiAdj", usd(sum(base(p) for p in lev)), "ebitdaAdj", usd(sum(ebit(p) for p in lev)))
print("control only", usd(sum(base(p) for p in P if p["lev"] == "control")))
top10f = set(d["priorities"]["firms"][:10]); top10m = set(d["priorities"]["mvs"][:10])
inter = [p for p in lev if p["mv"] in top10m or any(o["firm"] in top10f for o in p["owners"])]
both = [p for p in lev if p["mv"] in top10m and any(o["firm"] in top10f for o in p["owners"])]
print("reach of 10 firms OR 10 MVs:", len(inter), usd(sum(base(p) for p in inter)), "| both:", len(both), usd(sum(base(p) for p in both)))

print("\n# lighthouses")
for l in d["priorities"]["lighthouses"]:
    p = next(x for x in P if x["id"] == l["pc"])
    print(f"{p['name'][:30]:30} {p['hq']} {M[p['mv']]['name'][:40]:40} ai={usd(base(p))} sized={p['ai']['sized']} :: {l['why'][:120]}")

print("\n# top 25 portcos")
for pid in d["priorities"]["portcos"][:25]:
    p = next(x for x in P if x["id"] == pid)
    print(f"{p['name'][:30]:30} {p['hq']} {M[p['mv']]['name'][:36]:36} ai={usd(base(p))} lev={p['lev']} score={p['score']} owners={[F[o['firm']]['name'] for o in p['owners'] if o['firm'] in F]}")
