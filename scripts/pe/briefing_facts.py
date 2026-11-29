#!/usr/bin/env python3
"""Print the computed facts the executive briefing quotes (so every number in it is traceable to pe.json)."""
import json, os
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
d = json.load(open(os.path.join(ROOT, "public", "pe", "data", "pe.json"), encoding="utf-8"))
F = {f["id"]: f for f in d["firms"]}
M = {m["id"]: m for m in d["mvs"]}
P = d["portcos"]
m = d["meta"]
usd = lambda v: "—" if v is None else (f"${v/1000:.1f}bn" if abs(v) >= 1000 else f"${v:.0f}m")
print("## META")
print(json.dumps({k: m[k] for k in ("firms", "portcos", "exited", "sources", "mvs", "sized", "withRevenue", "withEmployees")}), m["totals"])
print("countries", Counter(p["hq"] for p in P).most_common())
print("status", Counter(p["status"] for p in P))
print("\n## FIRMS by holdings / revenue gross / attr / employees / influence / AI base")
for f in sorted(d["firms"], key=lambda f: -f["stats"]["nActive"]):
    s = f["stats"]
    print(f"{f['name'][:26]:26} n={s['nActive']:3} ctrl={s['nControl']:3} min={s['nMinority']:3} rev={usd(s['revenueGross']):>8} attr={usd(s['revenueAttr']):>8} cov={s['revenueCovered']:3} emp={s['employeesGross']:>8} infl={f['influence']['score']:3} ai={usd(s['ai'][1]):>7} eng#{f['ranks']['engage']:2} aum#{f['ranks']['aum']} japacAUM={f['japacAum']['v']} {f['japacAum'].get('ccy')}")
print("\n## MVs by sponsors (n>=2)")
for mv in sorted(d["mvs"], key=lambda x: (-x["stats"]["nFirms"], -x["stats"]["n"])):
    if mv["stats"]["n"] >= 2:
        s = mv["stats"]
        print(f"#{mv['rank']:3} {mv['name'][:58]:58} n={s['n']:3} firms={s['nFirms']:2} ctry={s['nCountries']:2} rev={usd(s['revenue']):>8} ai={usd(mv['ai']['total'][1]):>7} eb={usd(mv['ai']['ebitda'][1]):>7} rep={mv['scores']['repeat']:3} comp={mv['scores']['composite']:3}  {mv['l1']}")
print("\n## L1 counts")
print(Counter(M[p["mv"]]["l1"] for p in P).most_common())
print("\n## Similar bets: MVs with >=3 sponsors, list sponsors")
for mv in d["mvs"]:
    if mv["stats"]["nFirms"] >= 3:
        print(mv["name"], "→", ", ".join(F[f]["name"] for f in sorted(mv["stats"]["firms"], key=lambda x: -mv["stats"]["firms"][x]) if f in F))
print("\n## Priorities")
print("firms:", [F[i]["name"] for i in d["priorities"]["firms"]])
print("mvs:", [M[i]["name"] for i in d["priorities"]["mvs"]])
print("lighthouses:", [(next(p["name"] for p in P if p["id"] == l["pc"])) for l in d["priorities"]["lighthouses"]])
print("\n## Top 30 companies by AI base")
for p in sorted(P, key=lambda p: -p["ai"]["total"][1])[:30]:
    print(f"{p['name'][:34]:34} {p['hq']} {M[p['mv']]['name'][:40]:40} rev={usd(p['rev']['usd']):>8} emp={p['emp']['v']} est={p['emp'].get('estimated')} ai={usd(p['ai']['total'][1])} owners={[F[o['firm']]['name'] if o['firm'] in F else o['firm'] for o in p['owners']]}")
