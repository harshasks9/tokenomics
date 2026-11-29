#!/usr/bin/env python3
"""
JAPAC PE Intelligence — build pipeline.

  python3 scripts/pe/build.py

Reads   src/lib/pe/raw/B*.json      cited research batches (one per agent batch)
        src/lib/pe/raw/REF.json     cited FX rates and wage benchmarks
        src/lib/pe/taxonomy.json    L1-L4 micro-vertical taxonomy (+ workload profile, attributes, play)
        src/lib/pe/classification.json  company key -> primary/secondary micro-vertical, L5 model, rationale
        src/lib/pe/overrides.json   manual entity merges, status corrections, firm additions
        src/lib/pe/assumptions.json AI workload model parameters
Writes  public/pe/data/pe.json                    dashboard dataset
        public/pe/downloads/*.csv + .xlsx         outputs A-H
        src/lib/pe/build/audit.json               merge log, warnings, dropped records

Deterministic: same inputs -> same outputs. No network access.
"""
from __future__ import annotations

import csv
import glob
import io
import json
import math
import os
import re
import statistics
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LIB = os.path.join(ROOT, "src", "lib", "pe")
RAW = os.path.join(LIB, "raw")
PUB = os.path.join(ROOT, "public", "pe")
AS_OF = "2026-11-28"

COUNTRY = {
    "MV": "Maldives",
    "JP": "Japan", "KR": "South Korea", "CN": "China (mainland)", "HK": "Hong Kong", "TW": "Taiwan", "MO": "Macau",
    "IN": "India", "LK": "Sri Lanka", "BD": "Bangladesh", "PK": "Pakistan", "NP": "Nepal",
    "SG": "Singapore", "ID": "Indonesia", "MY": "Malaysia", "TH": "Thailand", "PH": "Philippines", "VN": "Vietnam",
    "KH": "Cambodia", "MM": "Myanmar", "LA": "Laos", "AU": "Australia", "NZ": "New Zealand", "MN": "Mongolia",
    "US": "United States", "GB": "United Kingdom", "FI": "Finland", "IE": "Ireland", "IL": "Israel", "CA": "Canada", "DK": "Denmark", "IT": "Italy", "ES": "Spain", "BE": "Belgium", "AE": "UAE", "SE": "Sweden", "NL": "Netherlands", "FR": "France", "DE": "Germany", "CH": "Switzerland", "XX": "Unknown",
}
JAPAC = {k for k in COUNTRY if k not in {"US", "GB", "SE", "NL", "FR", "DE", "CH", "XX", "FI", "IE", "IL", "CA", "DK", "IT", "ES", "BE", "AE"}}

FIRM_SHORT = {
    "F-KKR": "KKR", "F-BX": "Blackstone", "F-CARLYLE": "Carlyle", "F-BAIN": "Bain Capital", "F-ADVENT": "Advent International", "F-EQT": "EQT (incl. BPEA EQT)",
    "F-TPG": "TPG", "F-CVC": "CVC Capital Partners", "F-WARBURG": "Warburg Pincus", "F-PAG": "PAG", "F-AFFINITY": "Affinity Equity Partners", "F-AFFIRMA": "Affirma Capital",
    "F-HILLHOUSE": "Hillhouse", "F-NAVIS": "Navis Capital", "F-NORTHSTAR": "Northstar Group", "F-CREADOR": "Creador", "F-JIP": "Japan Industrial Partners",
    "F-JSTAR": "J-STAR", "F-ADVANTAGE": "Advantage Partners", "F-POLARIS": "Polaris Capital", "F-INTEGRAL": "Integral", "F-UNISON": "Unison Capital", "F-NSSK": "NSSK",
    "F-JIC": "JIC Capital", "F-MBK": "MBK Partners", "F-HAHN": "Hahn & Co", "F-IMM": "IMM Private Equity", "F-VIG": "VIG Partners", "F-STIC": "STIC Investments",
    "F-CHRYS": "ChrysCapital", "F-KEDAARA": "Kedaara Capital", "F-TRUENORTH": "True North", "F-MULTIPLES": "Multiples", "F-EVERSTONE": "Everstone",
    "F-PEP": "Pacific Equity Partners", "F-BGH": "BGH Capital", "F-QUADRANT": "Quadrant PE", "F-POTENTIA": "Potentia Capital", "F-ALLEGRO": "Allegro Funds", "F-ADAMANTEM": "Adamantem Capital",
}

warnings: list[str] = []
merges: list[dict] = []


def load(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------- entity keys

SUFFIX = re.compile(
    r"\b(co|company|corp|corporation|inc|incorporated|ltd|limited|llc|plc|pte|pty|pvt|private|sa|ag|nv|bv|gmbh|kk|k k|"
    r"kabushiki kaisha|holdings?|hd|hldgs|group|the|jsc|tbk|bhd|sdn|public|jsc|ojsc)\b"
)


def norm_key(name: str) -> str:
    s = unicodedata.normalize("NFKC", name or "").lower()
    s = s.replace("株式会社", " ").replace("ホールディングス", " ").replace("(株)", " ")
    s = s.replace("&", " and ")
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[^\w\s]", " ", s)
    s = SUFFIX.sub(" ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


# ---------------------------------------------------------------- FX / units

UNIT = {
    None: 1e6, "": 1e6, "m": 1e6, "mn": 1e6, "mm": 1e6, "million": 1e6, "millions": 1e6,
    "bn": 1e9, "b": 1e9, "billion": 1e9, "k": 1e3, "thousand": 1e3, "cr": 1e7, "crore": 1e7, "lakh": 1e5,
    "oku": 1e8, "億": 1e8, "eok": 1e8, "억": 1e8, "tn": 1e12, "trillion": 1e12, "兆": 1e12, "jo": 1e12, "units": 1.0, "unit": 1.0,
}

FX_FALLBACK = {  # used only if REF.json lacks a currency; flagged in audit
    "USD": 1.0, "JPY": 159.7, "INR": 89.0, "KRW": 1470.0, "AUD": 1.55, "NZD": 1.75, "CNY": 7.15, "HKD": 7.78, "TWD": 31.5,
    "SGD": 1.31, "IDR": 16700.0, "MYR": 4.2, "THB": 33.0, "VND": 26300.0, "PHP": 58.5, "EUR": 0.87, "GBP": 0.76,
}


def build_fx(ref):
    fx, rows = {"USD": 1.0}, []
    for r in (ref or {}).get("fx", []):
        try:
            v = float(r["per_usd"])
        except (TypeError, ValueError, KeyError):
            continue
        if v > 0:
            fx[r["ccy"]] = v
            rows.append({"ccy": r["ccy"], "perUsd": v, "date": r.get("date") or "", "src": r.get("source_url") or ""})
    for c, v in FX_FALLBACK.items():
        if c not in fx:
            fx[c] = v
            rows.append({"ccy": c, "perUsd": v, "date": "fallback", "src": ""})
            if c != "USD":
                warnings.append(f"FX fallback used for {c}")
    return fx, sorted(rows, key=lambda r: r["ccy"])


def to_usd_m(value, ccy, unit, fx):
    if value is None:
        return None
    try:
        v = float(value)
    except (TypeError, ValueError):
        return None
    u = (unit or "m").strip().lower() if isinstance(unit, str) else unit
    mult = UNIT.get(u)
    if mult is None:
        warnings.append(f"unknown unit {unit!r}; assumed millions")
        mult = 1e6
    c = (ccy or "USD").upper()
    rate = fx.get(c)
    if rate is None:
        warnings.append(f"no FX for {c}")
        return None
    return v * mult / rate / 1e6


# ---------------------------------------------------------------- helpers

def pctile(values: list[float]):
    """Return f(x) -> percentile rank 0..100 (ties averaged) against values."""
    s = sorted(values)
    n = len(s)

    def f(x):
        if n <= 1:
            return 50.0
        lo = sum(1 for v in s if v < x)
        eq = sum(1 for v in s if v == x)
        return round(100.0 * (lo + 0.5 * max(eq - 1, 0)) / (n - 1), 1) if n > 1 else 50.0

    return f


BASIS_RANK = {"D": 3, "R": 2, "E": 1, None: 0}
CONF_RANK = {"high": 3, "medium": 2, "low": 1, None: 0}
STATUS_RANK = {"exit-announced": 3, "active": 2, "unverified": 1}


def fy_num(fy):
    m = re.search(r"(19|20)\d\d", str(fy or ""))
    return int(m.group(0)) if m else 0


def best_fact(a, b):
    """Pick the better of two revenue/employee facts: has value, then basis, then recency, then confidence."""
    def score(x):
        if not x or x.get("value") is None:
            return (-1,)
        return (1, BASIS_RANK.get(x.get("basis")), fy_num(x.get("fiscal_year") or x.get("as_of")), CONF_RANK.get(x.get("confidence")))
    return a if score(a) >= score(b) else b


# ---------------------------------------------------------------- load + consolidate

def consolidate():
    batches = sorted(glob.glob(os.path.join(RAW, "B*.json")), key=lambda p: int(re.sub(r"\D", "", os.path.basename(p)) or 0))
    overrides = load(os.path.join(LIB, "overrides.json"), {}) or {}
    sources, url_to_id, src_alias = {}, {}, {}
    firms: dict[str, dict] = {}
    raw_pcs, exits, coverage = [], [], {}
    fetch_notes = []
    # A later batch may re-research firms an earlier batch covered thinly: it lists them in
    # "supersedes_firms", and the earlier batch's firm records, exits and ownership edges for
    # those firms are dropped (its sources are kept; co-owners' edges are kept).
    loaded = [(path, load(path)) for path in batches]
    enrich_files = [(path, load(path)) for path in sorted(glob.glob(os.path.join(RAW, "E*.json")))]
    for _, e in enrich_files:
        for s in e.get("sources", []):
            url = (s.get("url") or "").strip()
            if not url or not s.get("source_id"):
                continue
            if url in url_to_id:
                src_alias[s["source_id"]] = url_to_id[url]
                continue
            url_to_id[url] = s["source_id"]
            sources[s["source_id"]] = {"url": url, "title": s.get("title") or url, "pub": s.get("publisher"), "date": s.get("date_published"), "type": s.get("type") or "other", "accessed": s.get("date_accessed") or AS_OF}
    later_super: list[set] = []
    acc: set = set()
    for _, b in reversed(loaded):
        later_super.append(set(acc))
        acc |= set(b.get("supersedes_firms") or [])
    later_super.reverse()
    for (path, b), sup in zip(loaded, later_super):
        bid = b.get("batch") or os.path.basename(path)[:-5]
        if sup:
            b["firms"] = [f for f in b.get("firms", []) if f.get("firm_id") not in sup]
            b["exited"] = [e for e in b.get("exited", []) if e.get("firm_id") not in sup]
            kept = []
            for p0 in b.get("portcos", []):
                owners = [o for o in p0.get("owners") or [] if o.get("firm_id") not in sup]
                if owners:
                    kept.append({**p0, "owners": owners})
            b["portcos"] = kept
            b["coverage"] = [c for c in b.get("coverage", []) if c.get("firm_id") not in sup]
        fetch_notes.append({"batch": bid, **(b.get("fetch_status") or {})})
        for s in b.get("sources", []):
            url = (s.get("url") or "").strip()
            if not url:
                continue
            if url in url_to_id:
                src_alias[s["source_id"]] = url_to_id[url]
                continue
            url_to_id[url] = s["source_id"]
            sources[s["source_id"]] = {"url": url, "title": s.get("title") or url, "pub": s.get("publisher"), "date": s.get("date_published"), "type": s.get("type") or "other", "accessed": s.get("date_accessed") or AS_OF}
        for f in b.get("firms", []):
            fid = f.get("firm_id")
            if not fid:
                continue
            filled = sum(1 for v in json.dumps(f).split("null"))  # crude: fewer nulls = more complete
            if fid not in firms or filled < firms[fid]["_nulls"]:
                firms[fid] = {**f, "_nulls": filled, "_batch": bid}
        for p in b.get("portcos", []):
            p = dict(p)
            p["_batch"] = bid
            raw_pcs.append(p)
        for e in b.get("exited", []):
            exits.append({**e, "_batch": bid})
        for c in b.get("coverage", []):
            if c.get("firm_id"):
                coverage[c["firm_id"]] = c

    def sid(x):
        if not x:
            return None
        x = src_alias.get(x, x)
        return x if x in sources else None

    # ---- entity resolution: union-find on normalized name + alias keys + manual merges
    parent = list(range(len(raw_pcs)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    key_owner = {}
    manual = {norm_key(k): norm_key(v) for k, v in (overrides.get("merge") or {}).items()}
    for i, p in enumerate(raw_pcs):
        keys = {norm_key(p.get("name", ""))} | {norm_key(a) for a in p.get("aliases") or []}
        keys = {manual.get(k, k) for k in keys if k and len(k) >= 3}
        for k in keys:
            if k in key_owner:
                a, b2 = find(i), find(key_owner[k])
                if a != b2:
                    parent[a] = b2
                    merges.append({"key": k, "a": raw_pcs[i]["name"], "b": raw_pcs[key_owner[k]]["name"], "batches": [raw_pcs[i]["_batch"], raw_pcs[key_owner[k]]["_batch"]]})
            else:
                key_owner[k] = i
    groups = defaultdict(list)
    for i in range(len(raw_pcs)):
        groups[find(i)].append(raw_pcs[i])

    exit_pairs = {(norm_key(e.get("name", "")), e.get("firm_id")) for e in exits}
    status_over = {norm_key(k): v for k, v in (overrides.get("status") or {}).items()}
    drop = {norm_key(k) for k in overrides.get("drop") or []}

    def okeys(d):
        return {norm_key(k): v for k, v in (d or {}).items()}
    owner_patch = okeys(overrides.get("owner_patch"))
    owners_drop = okeys(overrides.get("owners_drop"))
    revenue_drop = okeys(overrides.get("revenue_drop"))
    no_estimate = okeys(overrides.get("no_estimate"))

    portcos = []
    for members in groups.values():
        members.sort(key=lambda p: (-CONF_RANK.get(p.get("confidence")), p["_batch"]))
        head = members[0]
        key = norm_key(head["name"])
        if key in drop:
            warnings.append(f"dropped by override: {head['name']}")
            continue
        aliases = []
        for m in members:
            for a in [m["name"], *(m.get("aliases") or [])]:
                if a and a != head["name"] and a not in aliases:
                    aliases.append(a)
        owners = {}
        for m in members:
            for o in m.get("owners") or []:
                fid = o.get("firm_id") or "X-Unknown"
                cur = owners.get(fid)
                cand = {"firm": fid, "fund": o.get("fund"), "stake": o.get("stake_type") or "unknown", "pct": o.get("stake_pct"), "year": o.get("entry_year"),
                        "ev": o.get("entry_ev"), "evCcy": o.get("entry_ev_currency"), "src": sid(o.get("source_id"))}
                if cur is None or sum(v is not None for v in cand.values()) > sum(v is not None for v in cur.values()):
                    owners[fid] = cand
        all_keys = {key} | {norm_key(a) for a in aliases} | {manual.get(norm_key(m["name"]), norm_key(m["name"])) for m in members}
        for k in all_keys & set(owner_patch):
            for fid, patch in owner_patch[k].items():
                if fid in owners:
                    owners[fid].update({kk: vv for kk, vv in patch.items() if kk in ("stake", "pct")})
                    if patch.get("note"):
                        owners[fid]["note"] = patch["note"]
        for k in all_keys & set(owners_drop):
            for fid in owners_drop[k]:
                if owners.pop(fid, None):
                    warnings.append(f"owner {fid} removed from {head['name']} by override")
        # a sponsor whose exit is recorded for this company is not a current owner (unless partial)
        for fid in list(owners):
            if (key, fid) in exit_pairs and not any(e.get("exit_type") == "partial" and norm_key(e.get("name", "")) == key and e.get("firm_id") == fid for e in exits):
                warnings.append(f"owner {fid} removed from {head['name']}: exit recorded")
                owners.pop(fid)
        if not owners:
            warnings.append(f"no current owner left for {head['name']}; kept out of active set")
            continue
        status = max((m.get("status") or "unverified" for m in members), key=lambda s: STATUS_RANK.get(s, 0))
        status = status_over.get(key, status)
        rev = None
        emp = None
        for m in members:
            rev = best_fact(rev, m.get("revenue"))
            emp = best_fact(emp, m.get("employees"))
        flags = {}
        for k in all_keys & set(revenue_drop):
            rev, flags["revenueDropped"] = None, revenue_drop[k]
        for k in all_keys & set(no_estimate):
            flags["noEstimate"] = no_estimate[k]
        execs, seen = [], set()
        for m in members:
            for e in m.get("executives") or []:
                k2 = (e.get("name") or "").strip().lower()
                if k2 and k2 not in seen:
                    seen.add(k2)
                    execs.append({"name": e["name"], "title": e.get("title") or "", "src": sid(e.get("source_id"))})
        sig = [{"text": s.get("text") or "", "src": sid(s.get("source_id"))} for m in members for s in m.get("ai_signals") or [] if s.get("text")]
        cloud = [{"provider": s.get("provider") or "other", "text": s.get("text") or "", "src": sid(s.get("source_id"))} for m in members for s in m.get("cloud_signals") or []]
        countries = []
        for m in members:
            for c in m.get("operating_countries") or []:
                if c and c not in countries:
                    countries.append(c)
        hq = head.get("hq_country") or next((m.get("hq_country") for m in members if m.get("hq_country")), None) or "XX"
        if hq not in countries:
            countries.insert(0, hq)
        srcs = set()
        for m in members:
            for v in re.findall(r"S-B\d+-\d+", json.dumps(m)):
                s2 = sid(v)
                if s2:
                    srcs.add(s2)
        portcos.append({
            "key": key, "name": head["name"], "aliases": aliases[:8], "hq": hq, "countries": countries,
            "web": next((m.get("website") for m in members if m.get("website")), None),
            "desc": next((m.get("description") for m in members if m.get("description")), ""),
            "sector_hint": " | ".join(sorted({m.get("sector_hint") or "" for m in members} - {""})),
            "bm_hint": head.get("business_model_hint") or "",
            "asset": head.get("asset_class") or "buyout",
            "owners": list(owners.values()),
            "rev_raw": rev or {}, "emp_raw": emp or {},
            "listed": any((m.get("listed") or {}).get("is_listed") for m in members),
            "ticker": next(((m.get("listed") or {}).get("ticker") for m in members if (m.get("listed") or {}).get("ticker")), None),
            "execs": execs, "aiSignals": sig, "cloud": cloud,
            "status": status, "statusSrc": sid(head.get("status_source_id")),
            "conf": head.get("confidence") or "low",
            "notes": " ".join(n for n in dict.fromkeys(m.get("notes") or "" for m in members) if n),
            "srcs": sorted(srcs), "batches": sorted({m["_batch"] for m in members}), "flags": flags,
        })

    # ---- enrichment (E*.json): revenue / employees / executives / signals for existing companies
    by_key = {}
    for pc in portcos:
        for k in [pc["key"], *(norm_key(a) for a in pc["aliases"])]:
            if k and (len(k) >= 3 or k == pc["key"]):
                by_key.setdefault(k, pc)
    for path, e in enrich_files:
        eid = e.get("batch") or os.path.basename(path)[:-5]
        for k, rec in (e.get("enrich") or {}).items():
            pc = by_key.get(k) or by_key.get(norm_key(k))
            if not pc:
                warnings.append(f"enrichment {eid}: no company for key {k!r}")
                continue
            rv = rec.get("revenue") or {}
            if rv.get("value") is not None and not pc["flags"].get("revenueDropped"):
                rv = {**rv, "source_id": sid(rv.get("source_id"))}
                if rv["source_id"]:
                    pc["rev_raw"] = best_fact(pc["rev_raw"], rv)
            em = rec.get("employees") or {}
            if em.get("value") is not None:
                em = {**em, "source_id": sid(em.get("source_id"))}
                if em["source_id"]:
                    pc["emp_raw"] = best_fact(pc["emp_raw"], em)
            have = {x["name"].strip().lower() for x in pc["execs"]}
            for x in rec.get("executives") or []:
                if x.get("name") and x["name"].strip().lower() not in have and sid(x.get("source_id")):
                    pc["execs"].append({"name": x["name"], "title": x.get("title") or "", "src": sid(x.get("source_id"))})
                    have.add(x["name"].strip().lower())
            for x in rec.get("ai_signals") or []:
                if x.get("text") and sid(x.get("source_id")):
                    pc["aiSignals"].append({"text": x["text"], "src": sid(x.get("source_id"))})
            for x in rec.get("cloud_signals") or []:
                if sid(x.get("source_id")):
                    pc["cloud"].append({"provider": x.get("provider") or "other", "text": x.get("text") or "", "src": sid(x.get("source_id"))})
            if not pc["web"] and rec.get("website"):
                pc["web"] = rec["website"]
            for c in rec.get("operating_countries") or []:
                if c and c not in pc["countries"]:
                    pc["countries"].append(c)
            if rec.get("notes"):
                pc["notes"] = (pc["notes"] + " " + rec["notes"]).strip()
            for v in re.findall(r"S-E\d+-\d+", json.dumps(rec)):
                s2 = sid(v)
                if s2 and s2 not in pc["srcs"]:
                    pc["srcs"].append(s2)
            pc["batches"] = sorted(set(pc["batches"]) | {eid})

    ex_out, seen_ex = [], set()
    for e in exits:
        k = (norm_key(e.get("name", "")), e.get("firm_id"))
        if k in seen_ex:
            continue
        seen_ex.add(k)
        ex_out.append({"name": e.get("name"), "firm": e.get("firm_id"), "year": e.get("exit_year"), "type": e.get("exit_type") or "unknown", "src": sid(e.get("source_id"))})

    for f in firms.values():
        for fu in f.get("japac_funds") or []:
            fu["source_id"] = sid(fu.get("source_id"))
        for k in ("global_aum_usd_bn", "japac_aum"):
            if isinstance(f.get(k), dict):
                f[k]["source_id"] = sid(f[k].get("source_id"))
        om = f.get("operating_model") or {}
        om["source_ids"] = [x for x in (sid(s) for s in om.get("source_ids") or []) if x]
        f["operating_model"] = om
        f["key_people_japac"] = [{**p, "source_id": sid(p.get("source_id"))} for p in f.get("key_people_japac") or []]
    for fid, extra in (overrides.get("firms") or {}).items():
        if fid in firms:
            add = extra.get("operating_model_add") or {}
            firms[fid].update({k: v for k, v in extra.items() if k != "operating_model_add"})
            om = firms[fid].setdefault("operating_model", {}) or {}
            for old_prefix, new_text in add.get("rewrite_programs") or []:
                om["digital_ai_programs"] = [new_text if as_text(x).startswith(old_prefix) else x for x in om.get("digital_ai_programs") or []]
            for k, v in add.items():
                if k == "rewrite_programs":
                    continue
                if isinstance(v, list):
                    om[k] = list(dict.fromkeys((om.get(k) or []) + [x for x in (sid(i) if k == "source_ids" else i for i in v) if x]))
                else:
                    om[k] = v
            firms[fid]["operating_model"] = om
    return firms, portcos, ex_out, sources, coverage, fetch_notes


# ---------------------------------------------------------------- AI model

def wage_table(ref, fx, asm):
    on = asm["on_cost_multiplier"]["value"]
    out = {}
    for w in (ref or {}).get("wages", []):
        # office/professional earnings where published (the functions modelled are office roles), else the all-employee average
        usd = w.get("office_worker_usd") or w.get("usd")
        if usd is None and w.get("local_value") and w.get("ccy") in fx:
            usd = float(w["local_value"]) / fx[w["ccy"]]
        if usd:
            out[w["country"]] = float(usd) * on
    defaults = {"JP": 38000, "KR": 40000, "AU": 62000, "NZ": 50000, "SG": 52000, "HK": 40000, "TW": 22000, "CN": 17000, "IN": 6000,
                "ID": 4000, "MY": 8000, "TH": 6500, "VN": 4000, "PH": 4500, "LK": 3000, "BD": 2500, "PK": 2500, "KH": 2500, "MM": 2000, "MO": 30000}
    for c, v in defaults.items():
        if c not in out:
            out[c] = v * on
            warnings.append(f"wage fallback used for {c}")
    return out


DELIVERY_PROFILES = {"P-BPO", "P-ITS"}
DOMESTIC_DELIVERY = {"JP", "KR", "AU", "NZ", "TW", "CN"}


def wage_country(p, prof_id, wages):
    """Country whose wage prices the workforce (A). Offshore-delivery businesses (BPO, IT services) are priced at their
    lowest-wage JAPAC operating country, else India; everyone else at HQ, else the cheapest JAPAC operating country.
    Never falls back to Japan for a non-Japanese company; returns None when nothing applies (company left unsized)."""
    ops = [c for c in p["countries"] if c in wages and c in JAPAC]
    if prof_id in DELIVERY_PROFILES and not (p["hq"] in DOMESTIC_DELIVERY and p["hq"] in wages):
        return min(ops, key=lambda c: wages[c]) if ops else "IN"
    if p["hq"] in wages:
        return p["hq"]
    return min(ops, key=lambda c: wages[c]) if ops else None


def size_company(p, prof, asm, wages, prof_id="P-PRO"):
    """Driver-based AI sizing for one company -> seat, api, total, ebitda (USD m, low/base/high) and per-workload lines."""
    emp = p["emp"]["v"]
    if not emp:
        return None
    wc = wage_country(p, prof_id, wages)
    if not wc:
        return None
    p["wageCountry"] = wc
    em = wc in set(asm["emerging_markets"])
    loaded = wages[wc]
    adopt = asm["adoption_at_maturity"]["value"]
    seat_f = asm["emerging_seat_price_factor"]["value"] if em else 1.0
    seat, api, eb = [0.0] * 3, [0.0] * 3, [0.0] * 3
    lines = []
    for w in asm["workloads"]:
        wid = w["id"]
        share = prof["kw"] if wid == "W2" else prof.get(wid, 0.0)
        pop = emp * share
        cost = loaded * w["wage_premium"]
        pool = pop * cost / 1e6
        ai_l, eb_l = [0.0] * 3, [0.0] * 3
        for s in range(3):
            if wid == "W2":
                seats = pop * w["seat_adoption"][s]
                spend = seats * w["seat_price"][s] * seat_f / 1e6
                gain = seats * cost * w["automatable"][s] * w["realization"] / 1e6
                ai_l[s], eb_l[s] = spend, gain - spend
                seat[s] += spend
            elif wid == "W1":
                seats = pop * w["seat_adoption"][s]
                spend_seat = seats * w["seat_price"][s] * seat_f / 1e6
                spend_api = seats * w["api_per_seat"][s] * seat_f / 1e6
                gain = seats * cost * w["automatable"][s] * w["realization"] / 1e6
                ai_l[s], eb_l[s] = spend_seat + spend_api, gain - spend_seat - spend_api
                seat[s] += spend_seat
                api[s] += spend_api
            else:
                addressed = pool * w["automatable"][s] * adopt[s]
                spend = addressed * w["cost_ratio"]
                ai_l[s], eb_l[s] = spend, addressed * w["realization"] - spend
                api[s] += spend
            eb[s] += eb_l[s]
        lines.append({"w": wid, "pop": round(pop, 1), "pool": round(pool, 3), "ai": [round(x, 4) for x in ai_l], "ebitda": [round(x, 4) for x in eb_l]})
    total = [seat[i] + api[i] for i in range(3)]
    return {"seat": r4(seat), "api": r4(api), "total": r4(total), "ebitda": r4(eb), "lines": lines, "sized": True}


def r4(xs):
    return [round(x, 4) for x in xs]


# ---------------------------------------------------------------- main

def main():
    asm = load(os.path.join(LIB, "assumptions.json"))
    ref = load(os.path.join(RAW, "REF.json"), {}) or {}
    tax = load(os.path.join(LIB, "taxonomy.json"), {"mvs": []}) or {"mvs": []}
    cls = load(os.path.join(LIB, "classification.json"), {}) or {}
    fx, fx_rows = build_fx(ref)
    wages = wage_table(ref, fx, asm)
    firms_raw, pcs, exits, sources, coverage, fetch_notes = consolidate()

    mvs = {m["id"]: m for m in tax["mvs"]}
    UNC = {"id": "MV-000", "l1": "Unclassified", "l2": "Unclassified", "l3": "Unclassified", "name": "Not yet classified", "def": "Awaiting classification.", "profile": "P-PRO", "similarity": 1, "regulatory": 3, "maturity": 2, "growth": None, "play": "—"}
    profiles = asm["profiles"]

    # ---- per-company facts, classification, sizing
    for i, p in enumerate(sorted(pcs, key=lambda x: x["key"])):
        p["id"] = f"PC-{i + 1:04d}"
        c = cls.get(p["key"]) or {}
        mv = c.get("mv") if c.get("mv") in mvs else None
        if not mv:
            if pcs and tax["mvs"]:
                warnings.append(f"unclassified: {p['name']} ({p['key']})")
            mvs.setdefault("MV-000", UNC)
            mv = "MV-000"
        p["mv"] = mv
        p["mv2"] = [m for m in c.get("mv2") or [] if m in mvs and m != mv]
        p["bm"] = c.get("bm") or p["bm_hint"] or "—"
        p["why"] = c.get("why") or "—"
        r = p.pop("rev_raw")
        usd = to_usd_m(r.get("value"), r.get("currency"), r.get("unit"), fx) if r.get("value") is not None else None
        p["rev"] = {"v": usd, "usd": usd, "orig": r.get("value"), "ccy": r.get("currency"), "unit": r.get("unit"), "fy": r.get("fiscal_year"),
                    "basis": r.get("basis"), "conf": r.get("confidence"), "src": r.get("source_id") if r.get("source_id") in sources else None}
        e = p.pop("emp_raw")
        prof = profiles.get(mvs[mv]["profile"], profiles["P-PRO"])
        ev = e.get("value")
        try:
            ev = float(ev) if ev is not None else None
        except (TypeError, ValueError):
            ev = None
        p["emp"] = {"v": ev, "basis": e.get("basis"), "src": e.get("source_id") if e.get("source_id") in sources else None, "asOf": e.get("as_of"), "estimated": False}
        if ev is None and usd and not p["flags"].get("noEstimate"):
            rpe = prof["rpe_em"] if p["hq"] in set(asm.get("emerging_rpe_markets", asm["emerging_markets"])) else prof["rpe_dev"]
            p["emp"] = {"v": round(usd * 1000 / rpe), "basis": "E", "src": None, "asOf": None, "estimated": True, "note": f"revenue ÷ {rpe}k USD per employee ({prof['name']})"}
        sized = size_company(p, prof, asm, wages, mvs[mv].get("profile", "P-PRO"))
        p["ai"] = sized or {"seat": [0, 0, 0], "api": [0, 0, 0], "total": [0, 0, 0], "ebitda": [0, 0, 0], "lines": [], "sized": False}
        p["lev"] = leverage(p, set(firms_raw))
        p["japac"] = p["hq"] in JAPAC or any(c in JAPAC for c in p["countries"])
        p["counted"] = p["lev"] != "passive" and p["status"] == "active" and p["japac"]

    pc_by_id = {p["id"]: p for p in pcs}
    universe = set(firms_raw)

    # ---- coverage adjustment (E): an unsized counted company is assigned the 40th-percentile AI figures of sized counted
    # peers in its micro-vertical (>= 5 peers), else of peers in the same vertical AND workload profile (>= 8). No wider fallback.
    def med(vals):
        if not vals:
            return 0.0
        v = sorted(vals)
        i = 0.4 * (len(v) - 1)
        lo = int(i)
        return v[lo] + (v[min(lo + 1, len(v) - 1)] - v[lo]) * (i - lo)
    sized_np = [p for p in pcs if p["ai"]["sized"] and p["counted"]]
    pools = {}
    for p in sized_np:
        m = mvs[p["mv"]]
        for key in (("mv", p["mv"]), ("l2", m["l1"] + "|" + m["l2"] + "|" + m.get("profile", "P-PRO"))):
            pools.setdefault(key, []).append(p)
    for p in pcs:
        p["ai"]["imputed"] = None
        if p["ai"]["sized"] or not p["counted"] or p["mv"] == "MV-000":
            continue
        m = mvs[p["mv"]]
        for key, need in ((("mv", p["mv"]), 5), (("l2", m["l1"] + "|" + m["l2"] + "|" + m.get("profile", "P-PRO")), 8)):
            peers = pools.get(key, [])
            if len(peers) >= need:
                p["ai"]["imputed"] = {
                    "total": [round(med([q["ai"]["total"][s] for q in peers]), 4) for s in range(3)],
                    "ebitda": [round(med([q["ai"]["ebitda"][s] for q in peers]), 4) for s in range(3)],
                    "basis": key[0], "peers": len(peers),
                }
                break

    # ---- micro-vertical stats
    mv_list = []
    for mid, m in mvs.items():
        recorded = [p for p in pcs if p["mv"] == mid]
        members = [p for p in recorded if p["counted"]]
        revs = [p["rev"]["usd"] for p in members if p["rev"]["usd"]]
        emps = [p["emp"]["v"] for p in members if p["emp"]["v"] and not p["emp"]["estimated"]]
        tot_rev = sum(revs)
        hhi = round(sum((r / tot_rev) ** 2 for r in revs), 3) if len(revs) >= 2 else None
        firms_c = Counter(o["firm"] for p in members for o in p["owners"] if o["firm"] in universe)
        ctry = Counter(p["hq"] for p in members)
        both = [p for p in members if p["rev"]["usd"] and p["emp"]["v"] and not p["emp"]["estimated"]]
        li = (sum(p["emp"]["v"] for p in both) / sum(p["rev"]["usd"] for p in both)) if both else None
        agg = lambda k, s: sum(A(p, k, s) for p in members)  # noqa: E731
        wl_tot = Counter()
        for p in members:
            for ln in p["ai"]["lines"]:
                wl_tot[ln["w"]] += ln["ai"][1]
        mv_list.append({
            "id": mid, "l1": m["l1"], "l2": m["l2"], "l3": m["l3"], "name": m["name"], "def": m.get("def", ""), "profile": m.get("profile", "P-PRO"),
            "attrs": {"similarity": m.get("similarity", 3), "regulatory": m.get("regulatory", profiles.get(m.get("profile", "P-PRO"), {}).get("regulatory", 3)),
                      "maturity": m.get("maturity", profiles.get(m.get("profile", "P-PRO"), {}).get("maturity", 2)), "growth": m.get("growth")},
            "stats": {"n": len(members), "nRecorded": len(recorded), "nFirms": len(firms_c), "nCountries": len(ctry), "revenue": round(tot_rev, 1), "employees": int(sum(emps)), "hhi": hhi,
                      "laborIntensity": round(li, 2) if li else None, "countries": dict(ctry), "firms": dict(firms_c),
                      "consolidation": sum(1 for p in members if re.search(r"add-on|bolt-on|roll-up|platform|buy-and-build|consolidat", (p["notes"] + p["desc"]).lower()))},
            "aiAdj": {"total": [round(sum(AA(p, "total", s) for p in members), 3) for s in range(3)], "ebitda": [round(sum(AA(p, "ebitda", s) for p in members), 3) for s in range(3)],
                      "imputed": sum(1 for p in members if not p["ai"]["sized"] and p["ai"].get("imputed")),
                      "imputedShare": round(sum(AA(p, "total", 1) for p in members if not p["ai"]["sized"]) / max(sum(AA(p, "total", 1) for p in members), 1e-9), 3)},
            "ai": {"total": [round(agg("total", s), 3) for s in range(3)], "ebitda": [round(agg("ebitda", s), 3) for s in range(3)],
                   "seat": [round(agg("seat", s), 3) for s in range(3)], "api": [round(agg("api", s), 3) for s in range(3)],
                   "top": [w for w, _ in wl_tot.most_common(3)]},
            "play": m.get("play", ""),
        })
    live = [m for m in mv_list if m["stats"]["n"] > 0]
    wts = asm["scores"]["weights"]
    rp = asm["scores"]["repeat_parts"]
    ttp_mid = {"W1": 2, "W2": 2, "W3": 4.5, "W4": 6.5, "W5": 4.5, "W6": 3, "W7": 4.5, "W8": 6, "W9": 9, "W10": 9}
    f_tam = pctile([m["aiAdj"]["total"][1] for m in live])
    f_eb = pctile([m["aiAdj"]["ebitda"][1] for m in live])
    f_n = pctile([m["stats"]["n"] for m in live])
    f_fi = pctile([m["stats"]["nFirms"] for m in live])
    f_co = pctile([m["stats"]["nCountries"] for m in live])

    def months(m):
        lines = Counter()
        for p in pcs:
            if p["mv"] == m["id"] and p["counted"]:
                for ln in p["ai"]["lines"]:
                    lines[ln["w"]] += ln["ai"][1]
        tot = sum(lines.values())
        return sum(ttp_mid[w] * v for w, v in lines.items()) / tot if tot else 9.0

    mo = {m["id"]: months(m) for m in live}
    f_sp = pctile([-v for v in mo.values()])
    for m in mv_list:
        if m["stats"]["n"] == 0:
            m["scores"] = {"tam": 0, "ebitda": 0, "repeat": 0, "feas": 0, "speed": 0, "composite": 0}
            continue
        rep = rp["companies"] * f_n(m["stats"]["n"]) + rp["sponsors"] * f_fi(m["stats"]["nFirms"]) + rp["countries"] * f_co(m["stats"]["nCountries"]) + rp["similarity"] * (m["attrs"]["similarity"] - 1) / 4 * 100
        feas = 100 * (0.5 * (m["attrs"]["maturity"] - 1) / 4 + 0.5 * (5 - m["attrs"]["regulatory"]) / 4)
        sc = {"tam": round(f_tam(m["aiAdj"]["total"][1])), "ebitda": round(f_eb(m["aiAdj"]["ebitda"][1])), "repeat": round(rep), "feas": round(feas), "speed": round(f_sp(-mo[m["id"]]))}
        sc["composite"] = round(sum(wts[k] * sc[k] for k in wts))
        m["scores"] = sc
    order = sorted(mv_list, key=lambda m: (-(m["id"] != "MV-000"), -m["scores"]["composite"], -m["stats"]["n"], m["name"]))
    for i, m in enumerate(order):
        m["rank"] = i + 1
    mv_by = {m["id"]: m for m in mv_list}

    # ---- firms
    firms_out = []
    fund_usd = lambda fu: to_usd_m(fu.get("size"), fu.get("currency"), fu.get("unit") or "bn", fx)  # noqa: E731
    for fid, f in firms_raw.items():
        captured = [p for p in pcs if any(o["firm"] == fid for o in p["owners"])]
        held = [p for p in captured if p["counted"]]
        own = {p["id"]: next(o for o in p["owners"] if o["firm"] == fid) for p in captured}
        n_ctrl = sum(1 for p in held if own[p["id"]]["stake"] in ("majority", "co-control"))
        n_min = sum(1 for p in held if own[p["id"]]["stake"] == "minority")
        n_unk = len(held) - n_ctrl - n_min
        attr = 0.0
        for p in held:
            if not p["rev"]["usd"]:
                continue
            o = own[p["id"]]
            if o["pct"] is not None:
                try:
                    attr += p["rev"]["usd"] * float(o["pct"]) / 100
                    continue
                except (TypeError, ValueError):
                    pass
            if o["stake"] in ("majority",):
                attr += p["rev"]["usd"]
            elif o["stake"] in ("co-control", "consortium"):
                k = max(1, sum(1 for x in p["owners"] if x["firm"] in universe and x["stake"] in ("co-control", "consortium", "majority")))
                attr += p["rev"]["usd"] / k
        topmv = Counter(p["mv"] for p in held)
        years = [own[p["id"]]["year"] for p in held if own[p["id"]]["year"]]
        funds = []
        dp = 0.0
        dp_any = False
        for fu in f.get("japac_funds") or []:
            u = fund_usd(fu)
            funds.append({"id": fu.get("fund_id") or fu.get("name"), "name": fu.get("name"), "vintage": fu.get("vintage"), "size": fu.get("size"), "ccy": fu.get("currency"), "unit": fu.get("unit"),
                          "sizeUsdBn": round(u / 1000, 2) if u else None, "strategy": fu.get("strategy"), "status": fu.get("status"), "src": fu.get("source_id")})
            vint = fu.get("vintage")
            if u and vint and fu.get("status") in ("investing", "fundraising", None, "unknown") and 2026 - int(vint) <= 4:
                age = max(0, 2026 - int(vint))
                deployed = [0.15, 0.35, 0.55, 0.75, 0.9][min(age, 4)]
                dp += u / 1000 * (1 - deployed)
                dp_any = True
        om = f.get("operating_model") or {}
        programs = [as_text(x) for x in om.get("digital_ai_programs") or [] if as_text(x)]
        ops_team = om.get("has_japac_ops_team")
        ops_any = bool(ops_team or om.get("has_operating_team_any_region"))
        infl_parts = {
            "control share": round(30 * (n_ctrl / len(held)) if held else 0, 1),
            "operating / value-creation team": 20 if ops_any else 0,
            "digital / AI programme": 20 if len(programs) >= 2 else 12 if len(programs) == 1 else 0,
            "group purchasing": 10 if om.get("group_purchasing") else 0,
            "portfolio scale": round(min(20, 20 * math.log1p(len(held)) / math.log1p(60)), 1),
        }
        full = f.get("name") or fid
        short = FIRM_SHORT.get(fid, full)
        firms_out.append({
            "id": fid, "name": short, "aliases": [a for a in dict.fromkeys(([full] if full != short else []) + (f.get("aliases") or []))], "type": f.get("firm_type") or "—", "hq": f.get("hq_country") or "—", "offices": f.get("japac_offices") or [],
            "globalAum": fact(f.get("global_aum_usd_bn")), "japacAum": {**fact(f.get("japac_aum")), "definition": (f.get("japac_aum") or {}).get("definition"), "ccy": (f.get("japac_aum") or {}).get("currency")},
            "funds": funds, "dryPowder": {"v": round(dp, 1) if dp_any else None, "basis": "E" if dp_any else None, "note": "JAPAC funds of vintage 2022+ × assumed undeployed share by age (85% yr0 → 10% yr4)" if dp_any else "no recent JAPAC fund size disclosed"},
            "assetClasses": f.get("asset_classes_japac") or [],
            "ops": {"team": ops_any, "desc": om.get("description"), "programs": programs, "gpo": om.get("group_purchasing"), "partners": [as_text(x) for x in om.get("named_operating_partners") or [] if as_text(x)], "srcs": om.get("source_ids") or []},
            "people": [{"name": x.get("name"), "title": x.get("title") or "", "src": x.get("source_id")} for x in f.get("key_people_japac") or [] if x.get("name")],
            "influence": {"score": round(sum(infl_parts.values())), "parts": infl_parts, "note": influence_note(infl_parts, n_ctrl, len(held))},
            "stats": {
                "nCaptured": len(captured), "nUnverified": sum(1 for p in captured if p["status"] == "unverified"),
                "nExitAnnounced": sum(1 for p in captured if p["status"] == "exit-announced"), "nPassive": sum(1 for p in captured if p["lev"] == "passive"),
                "nActive": len(held), "nExited": sum(1 for e in exits if e["firm"] == fid), "nControl": n_ctrl, "nMinority": n_min, "nUnknownStake": n_unk,
                "countries": dict(Counter(p["hq"] for p in held)), "l1": dict(Counter(mv_by[p["mv"]]["l1"] for p in held)),
                "revenueGross": round(sum(p["rev"]["usd"] or 0 for p in held), 1), "revenueAttr": round(attr, 1), "revenueCovered": sum(1 for p in held if p["rev"]["usd"]),
                "employeesGross": int(sum(p["emp"]["v"] or 0 for p in held if not p["emp"]["estimated"])), "employeesCovered": sum(1 for p in held if p["emp"]["v"] and not p["emp"]["estimated"]),
                "ai": [round(sum(A(p, "total", s) for p in held), 3) for s in range(3)], "ebitda": [round(sum(A(p, "ebitda", s) for p in held), 3) for s in range(3)],
                "aiAdj": [round(sum(AA(p, "total", s) for p in held), 3) for s in range(3)], "ebitdaAdj": [round(sum(AA(p, "ebitda", s) for p in held), 3) for s in range(3)],
                "aiSeat": [round(sum(A(p, "seat", s) for p in held), 3) for s in range(3)], "aiApi": [round(sum(A(p, "api", s) for p in held), 3) for s in range(3)],
                "topMvs": [{"mv": k, "n": v} for k, v in topmv.most_common(12)], "recentEntries": sum(1 for y in years if y >= 2023), "medianHold": None,
            },
            "notes": f.get("notes") or "",
            "_aum_usd": japac_aum_usd(f.get("japac_aum"), fx) if f.get("japac_aum_rankable", True) else None,
            "aumRankNote": f.get("japac_aum_rank_note"),
            "japacAumUsdBn": round(japac_aum_usd(f.get("japac_aum"), fx) / 1000, 1) if japac_aum_usd(f.get("japac_aum"), fx) else None,
        })

    # ---- portco scores
    infl = {f["id"]: f["influence"]["score"] for f in firms_out}
    f_ai = pctile([AA(p, "total", 1) for p in pcs]) if pcs else (lambda x: 0)
    for p in pcs:
        sponsor = max((infl.get(o["firm"], 0) for o in p["owners"]), default=0)
        ctrl = {"control": 100, "significant": 50}.get(p["lev"], 0) / 100
        ev = 100 if has_ai_evidence(p) else 0
        conf = {"high": 100, "medium": 60, "low": 20}.get(p["conf"], 20)
        act = (1.0 if p["status"] == "active" else 0.6 if p["status"] == "unverified" else 0.3) * (0.4 if p["lev"] == "passive" else 1.0)
        s = 0.35 * f_ai(AA(p, "total", 1)) * (1.0 if p["ai"]["sized"] else 0.8) + 0.2 * sponsor + 0.2 * mv_by[p["mv"]]["scores"]["repeat"] + 0.1 * ev + 0.1 * 100 * ctrl + 0.05 * conf
        p["score"] = round(s * act)
    ranked = sorted([p for p in pcs if (p["ai"]["sized"] or p["ai"].get("imputed")) and p["counted"]], key=lambda p: -p["score"])
    for i, p in enumerate(ranked):
        p["rank"] = i + 1
    for p in pcs:
        p.setdefault("rank", None)

    # ---- firm rankings (five independent + engage composite)
    def rank_by(key, items, reverse=True, allow_none=False):
        vals = [(key(x), x["id"]) for x in items]
        ok = sorted([v for v in vals if v[0] is not None], key=lambda v: (-v[0] if reverse else v[0], v[1]))
        out = {fid: i + 1 for i, (_, fid) in enumerate(ok)}
        return out
    r_aum = rank_by(lambda f: f["_aum_usd"], firms_out)
    r_cnt = rank_by(lambda f: f["stats"]["nActive"], firms_out)  # confirmed active, non-passive, JAPAC
    r_rev = rank_by(lambda f: f["stats"]["revenueAttr"] or f["stats"]["revenueGross"], firms_out)
    r_emp = rank_by(lambda f: f["stats"]["employeesGross"], firms_out)
    r_inf = rank_by(lambda f: f["influence"]["score"], firms_out)
    top_mvs = {m["id"] for m in order[:25]}
    f_fai = pctile([f["stats"]["aiAdj"][1] for f in firms_out])
    f_ftop = pctile([sum(1 for p in pcs if p["counted"] and p["mv"] in top_mvs and any(o["firm"] == f["id"] for o in p["owners"])) for f in firms_out])
    f_rec = pctile([f["stats"]["recentEntries"] for f in firms_out])
    eng = {}
    for f in firms_out:
        ntop = sum(1 for p in pcs if p["counted"] and p["mv"] in top_mvs and any(o["firm"] == f["id"] for o in p["owners"]))
        eng[f["id"]] = 0.4 * f_fai(f["stats"]["aiAdj"][1]) + 0.3 * f["influence"]["score"] + 0.2 * f_ftop(ntop) + 0.1 * f_rec(f["stats"]["recentEntries"])
    r_eng = {fid: i + 1 for i, fid in enumerate(sorted(eng, key=lambda k: -eng[k]))}
    for f in firms_out:
        fid = f["id"]
        f["ranks"] = {"aum": r_aum.get(fid), "count": r_cnt.get(fid), "revenue": r_rev.get(fid), "employees": r_emp.get(fid), "influence": r_inf.get(fid), "engage": r_eng[fid]}
        held = sorted([p for p in pcs if any(o["firm"] == fid for o in p["owners"]) and p["rank"]], key=lambda p: p["rank"])
        f["top5"] = [p["id"] for p in held[:5]]
        f.pop("_aum_usd", None)

    # ---- priorities
    pr_firms = [f["id"] for f in sorted(firms_out, key=lambda f: f["ranks"]["engage"])][:25]
    pr_mvs = [m["id"] for m in order if m["id"] != "MV-000" and m["stats"]["n"] > 0][:25]
    pr_pcs = [p["id"] for p in ranked[:100]]
    light, per_mv, per_firm = [], Counter(), Counter()
    for p in ranked:
        if len(light) >= 20:
            break
        if p["status"] != "active" or p["mv"] == "MV-000":
            continue
        ctrl_owner = next((o for o in p["owners"] if o["stake"] in ("majority", "co-control") and o["firm"] in universe), None)
        if not ctrl_owner:
            continue
        m = mv_by[p["mv"]]
        if per_mv[m["id"]] >= 2 or per_firm[ctrl_owner["firm"]] >= 3:
            continue
        per_mv[m["id"]] += 1
        per_firm[ctrl_owner["firm"]] += 1
        fname = next((f["name"] for f in firms_out if f["id"] == ctrl_owner["firm"]), ctrl_owner["firm"])
        wl = {w["id"]: w["name"] for w in asm["workloads"]}
        lead = wl.get(m["ai"]["top"][0], "") if m["ai"]["top"] else ""
        peers = m["stats"]["n"] - 1
        why = f"{fname} has control; {peers} other confirmed PE-backed compan{'y' if peers == 1 else 'ies'} in this micro-vertical across {m['stats']['nFirms']} sponsor(s) and {m['stats']['nCountries']} countr{'y' if m['stats']['nCountries'] == 1 else 'ies'}; lead workload: {lead}"
        if has_ai_evidence(p):
            why += "; public AI/cloud evidence on record"
        light.append({"pc": p["id"], "why": why + "."})

    # ---- coverage
    cov_firm = []
    for f in firms_out:
        c = coverage.get(f["id"], {})
        cov_firm.append({"firm": f["id"], "listed": c.get("japac_holdings_listed_by_firm"), "captured": f["stats"]["nCaptured"], "active": f["stats"]["nActive"], "revenue": f["stats"]["revenueCovered"],
                         "execs": sum(1 for p in pcs if p["execs"] and any(o["firm"] == f["id"] for o in p["owners"])), "page": c.get("portfolio_page_url"), "gaps": c.get("gaps") or ""})
    cov_firm.sort(key=lambda c: -c["captured"])
    cov_c = []
    for cc, n in Counter(p["hq"] for p in pcs).most_common():
        mem = [p for p in pcs if p["hq"] == cc]
        cov_c.append({"country": cc, "n": n, "withRevenue": sum(1 for p in mem if p["rev"]["usd"]), "withEmployees": sum(1 for p in mem if p["emp"]["v"] and not p["emp"]["estimated"]),
                      "firms": len({o["firm"] for p in mem for o in p["owners"] if o["firm"] in universe})})

    wl_out = [{"id": w["id"], "name": w["name"], "kind": w["kind"], "ttp": w["ttp"], "complexity": w["complexity"], "data": w["data"], "reg": w["reg"]} for w in asm["workloads"]]
    pcs_out = []
    for p in sorted(pcs, key=lambda x: x["id"]):
        q = {k: v for k, v in p.items() if k not in ("key", "sector_hint", "bm_hint", "batches")}
        pcs_out.append(q)
    data = {
        "meta": {
            "asOf": AS_OF, "generated": date.today().isoformat(), "firms": len(firms_out), "portcos": len(pcs), "exited": len(exits), "sources": len(sources), "mvs": sum(1 for m in mv_list if m["stats"]["n"] > 0 and m["id"] != "MV-000"),
            "sized": sum(1 for p in pcs if p["ai"]["sized"]), "leverage": dict(Counter(p["lev"] for p in pcs)), "sizedCounted": sum(1 for p in pcs if p["ai"]["sized"] and p["counted"]),
            "status": dict(Counter(p["status"] for p in pcs)), "counted": sum(1 for p in pcs if p["counted"]),
            "countedLeverage": dict(Counter(p["lev"] for p in pcs if p["counted"])), "nonJapac": sum(1 for p in pcs if not p["japac"]),
            "unsizedCounted": sum(1 for p in pcs if p["counted"] and not p["ai"]["sized"] and not p["ai"].get("imputed")),
            "fromRevenueHeadcount": sum(1 for p in pcs if p["counted"] and p["ai"]["sized"] and p["emp"].get("estimated")), "withRevenue": sum(1 for p in pcs if p["rev"]["usd"]), "withEmployees": sum(1 for p in pcs if p["emp"]["v"] and not p["emp"]["estimated"]),
            "fx": fx_rows,
            "totals": {"revenue": round(sum(p["rev"]["usd"] or 0 for p in pcs), 1), "employees": int(sum(p["emp"]["v"] or 0 for p in pcs if not p["emp"]["estimated"])),
                       "ai": [round(sum(A(p, "total", s) for p in pcs), 2) for s in range(3)], "ebitda": [round(sum(A(p, "ebitda", s) for p in pcs), 2) for s in range(3)],
                       "aiAdj": [round(sum(AA(p, "total", s) for p in pcs), 2) for s in range(3)], "ebitdaAdj": [round(sum(AA(p, "ebitda", s) for p in pcs), 2) for s in range(3)],
                       "imputed": sum(1 for p in pcs if p["counted"] and not p["ai"]["sized"] and p["ai"].get("imputed")),
                       "imputedShare": round(sum(AA(p, "total", 1) for p in pcs if not p["ai"]["sized"]) / max(sum(AA(p, "total", 1) for p in pcs), 1e-9), 3),
                       "aiSeat": [round(sum(A(p, "seat", s) for p in pcs), 2) for s in range(3)], "aiApi": [round(sum(A(p, "api", s) for p in pcs), 2) for s in range(3)]},
        },
        "firms": sorted(firms_out, key=lambda f: f["ranks"]["engage"]), "portcos": pcs_out, "exited": exits, "mvs": sorted(mv_list, key=lambda m: m["rank"]), "workloads": wl_out,
        "sources": {k: {kk: vv for kk, vv in v.items() if kk != "accessed"} for k, v in sources.items()},
        "priorities": {"firms": pr_firms, "mvs": pr_mvs, "portcos": pr_pcs, "lighthouses": light},
        "coverage": {"byFirm": cov_firm, "byCountry": cov_c},
        "countryNames": COUNTRY,
    }
    os.makedirs(os.path.join(PUB, "data"), exist_ok=True)
    with open(os.path.join(PUB, "data", "pe.json"), "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, separators=(",", ":"))
    os.makedirs(os.path.join(LIB, "build"), exist_ok=True)
    with open(os.path.join(LIB, "build", "audit.json"), "w", encoding="utf-8") as fh:
        json.dump({"generated": AS_OF, "merges": merges, "warnings": sorted(set(warnings)), "fetch": fetch_notes,
                   "all_keys": sorted(p["key"] for p in pcs),
                   "classify_queue": [{"key": p["key"], "name": p["name"], "hq": p["hq"], "desc": p["desc"], "sector": p["sector_hint"], "bm": p["bm_hint"]} for p in pcs if p["mv"] == "MV-000"]},
                  fh, ensure_ascii=False, indent=1)
    import exports  # noqa: E402  (sibling module)
    exports.write_all(data, sources, asm, PUB)
    print(f"firms {len(firms_out)} · portcos {len(pcs)} · exits {len(exits)} · sources {len(sources)} · mvs live {data['meta']['mvs']} · sized {data['meta']['sized']}")
    print(f"AI total low/base/high USD m: {data['meta']['totals']['ai']}  · warnings {len(set(warnings))} · merges {len(merges)}")


AI_WORDS = __import__("re").compile(r"\b(ai|a\.i\.|artificial intelligence|machine learning|ml|generative|gen ?ai|llm|chatbot|copilot|gpt|computer vision|deep learning|data science|predictive|cloud|aws|azure|google cloud|gcp|alibaba cloud|oracle cloud|saas platform|automation|rpa)\b", __import__("re").I)


def has_ai_evidence(p):
    """True only when a recorded signal actually mentions AI, data science, automation or cloud (not generic 'technology')."""
    return bool(p["cloud"]) or any(AI_WORDS.search(s.get("text") or "") for s in p["aiSignals"])


def AA(p, k, s):
    """Coverage-adjusted figure: sized value, else the imputed peer estimate (E). Only counted holdings
    (confirmed active, non-passive, JAPAC business) enter aggregates."""
    if not p.get("counted"):
        return 0.0
    if p["ai"]["sized"]:
        return p["ai"][k][s]
    imp = p["ai"].get("imputed")
    return imp[k][s] if imp and k in imp else 0.0


def A(p, k, s):
    """A company's sized AI figure as it enters aggregates: only counted holdings."""
    return p["ai"][k][s] if p.get("counted") else 0.0


def leverage(p, universe):
    """Best sponsor leverage among in-universe owners: control > significant > passive (see assumptions.leverage)."""
    best = "passive"
    for o in p["owners"]:
        if o["firm"] not in universe:
            continue
        try:
            pct = float(o["pct"]) if o.get("pct") is not None else None
        except (TypeError, ValueError):
            pct = None
        st = o.get("stake") or "unknown"
        if st in ("majority", "co-control") or (pct is not None and pct >= 50):
            return "control"
        if st == "consortium" or (pct is not None and pct >= 10) or (pct is None and not p["listed"]):
            best = "significant"
    return best


def as_text(x):
    if x is None:
        return ""
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        name = x.get("name") or x.get("text") or x.get("description") or x.get("program") or ""
        extra = x.get("title") or x.get("role") or ""
        return f"{name} ({extra})" if name and extra else name or json.dumps(x, ensure_ascii=False)
    return str(x)


def fact(x):
    x = x or {}
    return {"v": x.get("value"), "basis": x.get("basis"), "conf": x.get("confidence"), "src": x.get("source_id"), "asOf": x.get("as_of")}


def japac_aum_usd(x, fx):
    if not x or x.get("value") is None:
        return None
    return to_usd_m(x["value"], x.get("currency") or "USD", x.get("unit") or "bn", fx)


def influence_note(parts, n_ctrl, n):
    bits = []
    if n:
        bits.append(f"{n_ctrl} of {n} confirmed active, non-passive holdings are control positions")
    bits.append("operating / value-creation team on record" if parts["operating / value-creation team"] else "no operating team found in public sources")
    if parts["digital / AI programme"]:
        bits.append("digital/AI value-creation programme on record")
    if parts["group purchasing"]:
        bits.append("group purchasing on record")
    return "; ".join(bits) + ". This measures demonstrated, publicly documented influence: absence of public evidence scores zero."


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(__file__))
    main()
