"""CSV + Excel exports for the JAPAC PE Intelligence dataset (outputs A-H). Called by build.py."""
from __future__ import annotations

import csv
import os

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


def _r(v, d=2):
    return None if v is None else round(v, d)


def tables(data, sources, asm):
    firms = {f["id"]: f for f in data["firms"]}
    mvs = {m["id"]: m for m in data["mvs"]}
    fname = lambda fid: firms[fid]["name"] if fid in firms else fid.replace("X-", "")  # noqa: E731
    url = lambda sid: sources.get(sid, {}).get("url") if sid else None  # noqa: E731
    T = {}

    T["A-pe-firm-master"] = [
        ["firm_id", "name", "aliases", "firm_type", "hq_country", "japac_offices", "global_aum_usd_bn", "global_aum_as_of", "global_aum_basis", "global_aum_source",
         "japac_aum", "japac_aum_ccy", "japac_aum_definition", "japac_aum_source", "japac_funds", "dry_powder_est_usd_bn", "asset_classes_japac",
         "holdings_captured_all_statuses", "counted_holdings", "unverified", "exit_announced", "passive", "control_holdings", "minority_holdings", "stake_undisclosed", "exits_recorded", "countries", "top_micro_verticals",
         "holdings_revenue_gross_usd_m", "holdings_revenue_ownership_adj_usd_m", "holdings_with_revenue", "holdings_employees", "recent_entries_2023plus",
         "ops_team_japac", "ops_description", "digital_ai_programs", "group_purchasing", "operating_partners", "japac_leaders",
         "influence_score", "influence_components", "ai_low_usd_m", "ai_base_usd_m", "ai_high_usd_m", "ai_seat_base_usd_m", "ai_api_base_usd_m", "ebitda_base_usd_m", "ai_base_incl_peer_estimates_usd_m", "ebitda_base_incl_peer_estimates_usd_m",
         "rank_regional_aum", "rank_holdings", "rank_revenue", "rank_employees", "rank_influence", "rank_engage", "top5_portcos", "notes"]]
    for f in data["firms"]:
        s = f["stats"]
        T["A-pe-firm-master"].append([
            f["id"], f["name"], "; ".join(f["aliases"]), f["type"], f["hq"], "; ".join(f["offices"]), f["globalAum"]["v"], f["globalAum"]["asOf"], f["globalAum"]["basis"], url(f["globalAum"]["src"]),
            f["japacAum"]["v"], f["japacAum"].get("ccy"), f["japacAum"].get("definition"), url(f["japacAum"]["src"]),
            "; ".join(f"{fu['name']} ({fu['vintage'] or 'n/d'}, {fu['ccy'] or ''} {fu['size'] if fu['size'] is not None else 'n/d'}{fu['unit'] or ''})" for fu in f["funds"]),
            f["dryPowder"]["v"], "; ".join(f["assetClasses"]), s["nCaptured"], s["nActive"], s["nUnverified"], s["nExitAnnounced"], s["nPassive"], s["nControl"], s["nMinority"], s["nUnknownStake"], s["nExited"],
            "; ".join(f"{k}:{v}" for k, v in sorted(s["countries"].items(), key=lambda x: -x[1])), "; ".join(mvs[x["mv"]]["name"] + f" ({x['n']})" for x in s["topMvs"][:5] if x["mv"] in mvs),
            _r(s["revenueGross"], 1), _r(s["revenueAttr"], 1), s["revenueCovered"], s["employeesGross"], s["recentEntries"],
            f["ops"]["team"], f["ops"]["desc"], "; ".join(f["ops"]["programs"]), f["ops"]["gpo"], "; ".join(f["ops"]["partners"]), "; ".join(f"{p['name']} ({p['title']})" for p in f["people"]),
            f["influence"]["score"], "; ".join(f"{k} {v}" for k, v in f["influence"]["parts"].items()),
            _r(s["ai"][0]), _r(s["ai"][1]), _r(s["ai"][2]), _r(s["aiSeat"][1]), _r(s["aiApi"][1]), _r(s["ebitda"][1]), _r(s["aiAdj"][1]), _r(s["ebitdaAdj"][1]),
            f["ranks"]["aum"], f["ranks"]["count"], f["ranks"]["revenue"], f["ranks"]["employees"], f["ranks"]["influence"], f["ranks"]["engage"],
            "; ".join(next((p["name"] for p in data["portcos"] if p["id"] == i), i) for i in f["top5"]), f["notes"]])

    T["B-portfolio-company-master"] = [
        ["portco_id", "name", "aliases", "hq_country", "operating_countries", "website", "description", "industry_l1", "vertical_l2", "subvertical_l3", "micro_vertical_l4", "micro_vertical_id",
         "secondary_micro_verticals", "business_model_l5", "classification_rationale", "asset_class", "sponsors", "sponsor_leverage", "counted_in_totals", "labour_priced_at", "status", "listed", "ticker",
         "revenue_usd_m", "revenue_original", "revenue_ccy", "revenue_unit", "revenue_fy", "revenue_basis", "revenue_confidence", "revenue_source",
         "employees", "employees_basis", "employees_as_of", "employees_source", "executives", "ai_signals", "cloud_signals",
         "ai_seat_low", "ai_seat_base", "ai_seat_high", "ai_api_low", "ai_api_base", "ai_api_high", "ai_total_low", "ai_total_base", "ai_total_high", "ebitda_low", "ebitda_base", "ebitda_high", "sponsor_leverage_counted", "ai_peer_estimate_base", "peer_estimate_basis",
         "priority_score", "priority_rank", "confidence", "notes", "sources"]]
    for p in data["portcos"]:
        m = mvs.get(p["mv"], {})
        a = p["ai"]
        T["B-portfolio-company-master"].append([
            p["id"], p["name"], "; ".join(p["aliases"]), p["hq"], "; ".join(p["countries"]), p["web"], p["desc"], m.get("l1"), m.get("l2"), m.get("l3"), m.get("name"), p["mv"],
            "; ".join(mvs[x]["name"] for x in p["mv2"] if x in mvs), p["bm"], p["why"], p["asset"], "; ".join(f"{fname(o['firm'])} ({o['stake']})" for o in p["owners"]), p["lev"], p["counted"], p.get("wageCountry"), p["status"], p["listed"], p["ticker"],
            _r(p["rev"]["usd"], 1), p["rev"]["orig"], p["rev"]["ccy"], p["rev"]["unit"], p["rev"]["fy"], p["rev"]["basis"], p["rev"]["conf"], url(p["rev"]["src"]),
            p["emp"]["v"], "E" if p["emp"].get("estimated") else p["emp"]["basis"], p["emp"].get("asOf"), url(p["emp"].get("src")),
            "; ".join(f"{e['name']} ({e['title']})" for e in p["execs"]), " | ".join(s["text"] for s in p["aiSignals"]), " | ".join(f"{c['provider']}: {c['text']}" for c in p["cloud"]),
            *[_r(a["seat"][i], 3) for i in range(3)], *[_r(a["api"][i], 3) for i in range(3)], *[_r(a["total"][i], 3) for i in range(3)], *[_r(a["ebitda"][i], 3) for i in range(3)], p["lev"] != "passive", _r(a["imputed"]["total"][1], 3) if a.get("imputed") else None, (a.get("imputed") or {}).get("basis"),
            p["score"], p["rank"], p["conf"], p["notes"], " ".join(filter(None, (url(s) for s in p["srcs"])))])

    T["C-ownership-relationships"] = [["edge_id", "firm_id", "firm_name", "in_universe", "fund", "portco_id", "portco_name", "stake_type", "stake_pct", "entry_year", "entry_ev_m", "entry_ev_ccy", "source"]]
    n = 0
    for p in data["portcos"]:
        for o in p["owners"]:
            n += 1
            T["C-ownership-relationships"].append([f"E-{n:05d}", o["firm"], fname(o["firm"]), o["firm"] in firms, o["fund"], p["id"], p["name"], o["stake"], o["pct"], o["year"], o["ev"], o["evCcy"], url(o["src"])])

    T["D-micro-vertical-master"] = [["mv_id", "industry_l1", "vertical_l2", "subvertical_l3", "micro_vertical_l4", "definition", "workload_profile", "companies_counted", "companies_recorded", "sponsors", "countries",
                                      "revenue_usd_m", "employees", "hhi", "employees_per_usd_m_revenue", "consolidation_signals", "process_similarity_1_5", "regulatory_complexity_1_5", "digital_maturity_1_5",
                                      "ai_low_usd_m", "ai_base_usd_m", "ai_high_usd_m", "ai_seat_base_usd_m", "ai_api_base_usd_m", "ebitda_base_usd_m", "ai_base_incl_peer_estimates_usd_m", "ebitda_base_incl_peer_estimates_usd_m", "companies_on_peer_estimates", "lead_workloads", "repeatable_play"]]
    wl = {w["id"]: w["name"] for w in data["workloads"]}
    for m in data["mvs"]:
        s = m["stats"]
        T["D-micro-vertical-master"].append([m["id"], m["l1"], m["l2"], m["l3"], m["name"], m["def"], m["profile"], s["n"], s["nRecorded"], s["nFirms"], s["nCountries"], s["revenue"], s["employees"], s["hhi"], s["laborIntensity"], s["consolidation"],
                                              m["attrs"]["similarity"], m["attrs"]["regulatory"], m["attrs"]["maturity"], _r(m["ai"]["total"][0]), _r(m["ai"]["total"][1]), _r(m["ai"]["total"][2]),
                                              _r(m["ai"]["seat"][1]), _r(m["ai"]["api"][1]), _r(m["ai"]["ebitda"][1]), _r(m["aiAdj"]["total"][1]), _r(m["aiAdj"]["ebitda"][1]), m["aiAdj"]["imputed"], "; ".join(wl.get(w, w) for w in m["ai"]["top"]), m["play"]])

    live = [m for m in data["mvs"] if m["stats"]["n"] > 0]
    T["E-firm-x-micro-vertical"] = [["firm", *[m["name"] for m in live], "total"]]
    for f in data["firms"]:
        row = [sum(1 for p in data["portcos"] if p["mv"] == m["id"] and any(o["firm"] == f["id"] for o in p["owners"])) for m in live]
        T["E-firm-x-micro-vertical"].append([f["name"], *row, sum(row)])
    ctry = sorted({p["hq"] for p in data["portcos"]})
    T["F-country-x-micro-vertical"] = [["country", *[m["name"] for m in live], "total"]]
    for c in ctry:
        row = [sum(1 for p in data["portcos"] if p["mv"] == m["id"] and p["hq"] == c) for m in live]
        T["F-country-x-micro-vertical"].append([data["countryNames"].get(c, c), *row, sum(row)])

    T["G-ai-opportunity-matrix"] = [["rank", "mv_id", "micro_vertical", "industry_l1", "companies", "sponsors", "countries", "ai_base_incl_peer_estimates_usd_m", "ebitda_base_incl_peer_estimates_usd_m", "score_size", "score_ebitda", "score_repeatability", "score_feasibility", "score_speed", "composite", "lead_workloads", "repeatable_play"]]
    for m in live:
        sc = m["scores"]
        T["G-ai-opportunity-matrix"].append([m["rank"], m["id"], m["name"], m["l1"], m["stats"]["n"], m["stats"]["nFirms"], m["stats"]["nCountries"], _r(m["aiAdj"]["total"][1]), _r(m["aiAdj"]["ebitda"][1]),
                                              sc["tam"], sc["ebitda"], sc["repeat"], sc["feas"], sc["speed"], sc["composite"], "; ".join(wl.get(w, w) for w in m["ai"]["top"]), m["play"]])

    pc = {p["id"]: p for p in data["portcos"]}
    pr = data["priorities"]
    H = [["list", "rank", "id", "name", "detail"]]
    for i, fid in enumerate(pr["firms"]):
        f = firms[fid]
        H.append(["Top 25 PE firms", i + 1, fid, f["name"], f"{f['stats']['nActive']} holdings; influence {f['influence']['score']}; AI base {round(f['stats']['ai'][1], 1)} USD m/yr"])
    for i, mid in enumerate(pr["mvs"]):
        m = mvs[mid]
        H.append(["Top 25 micro-verticals", i + 1, mid, m["name"], f"{m['stats']['n']} companies; {m['stats']['nFirms']} sponsors; {m['play']}"])
    for i, pid in enumerate(pr["portcos"]):
        p = pc[pid]
        H.append(["Top 100 portfolio companies", i + 1, pid, p["name"], f"{p['hq']}; {mvs[p['mv']]['name']}; score {p['score']}; AI base {round(p['ai']['total'][1], 2)} USD m/yr"])
    for i, l in enumerate(pr["lighthouses"]):
        H.append(["Top 20 lighthouses", i + 1, l["pc"], pc[l["pc"]]["name"], l["why"]])
    T["H-priorities"] = H

    T["exited-investments"] = [["name", "firm_id", "firm", "exit_year", "exit_type", "source"]] + [[e["name"], e["firm"], fname(e["firm"]), e["year"], e["type"], url(e["src"])] for e in data["exited"]]
    T["sources"] = [["source_id", "url", "title", "publisher", "date_published", "type", "date_accessed"]] + [[k, v["url"], v["title"], v.get("pub"), v.get("date"), v.get("type"), v.get("accessed")] for k, v in sorted(sources.items())]
    T["coverage"] = [["scope", "key", "listed_by_firm", "captured", "with_revenue", "with_execs_or_headcount", "sponsors", "gaps"]]
    for c in data["coverage"]["byFirm"]:
        T["coverage"].append(["firm", fname(c["firm"]), c["listed"], c["captured"], c["revenue"], c["execs"], None, c["gaps"]])
    for c in data["coverage"]["byCountry"]:
        T["coverage"].append(["country", data["countryNames"].get(c["country"], c["country"]), None, c["n"], c["withRevenue"], c["withEmployees"], c["firms"], None])

    W = [["portco_id", "portco", "workload_id", "workload", "people_in_scope", "process_cost_usd_m", "ai_low_usd_m", "ai_base_usd_m", "ai_high_usd_m", "ebitda_low_usd_m", "ebitda_base_usd_m", "ebitda_high_usd_m"]]
    for p in data["portcos"]:
        for ln in p["ai"]["lines"]:
            W.append([p["id"], p["name"], ln["w"], wl.get(ln["w"], ln["w"]), ln["pop"], ln["pool"], *ln["ai"], *ln["ebitda"]])
    T["workload-sizing"] = W

    A = [["section", "parameter", "low", "base", "high", "note"]]
    A.append(["global", "adoption at maturity", *asm["adoption_at_maturity"]["value"], asm["adoption_at_maturity"]["note"]])
    A.append(["global", "on-cost multiplier", None, asm["on_cost_multiplier"]["value"], None, asm["on_cost_multiplier"]["note"]])
    A.append(["global", "emerging-market seat price factor", None, asm["emerging_seat_price_factor"]["value"], None, asm["emerging_seat_price_factor"]["note"]])
    for w in asm["workloads"]:
        A.append([w["id"], f"{w['name']} — share of tasks AI can take", *w["automatable"], f"kind {w['kind']}; realization {w['realization']}; cost ratio {w.get('cost_ratio', '—')}; wage premium {w['wage_premium']}"])
        if "seat_adoption" in w:
            A.append([w["id"], f"{w['name']} — seat adoption", *w["seat_adoption"], ""])
            A.append([w["id"], f"{w['name']} — seat price USD/yr", *w["seat_price"], ""])
        if "api_per_seat" in w:
            A.append([w["id"], f"{w['name']} — agent/API spend per dev seat USD/yr", *w["api_per_seat"], ""])
    A.append(["note", "cost ratio", None, None, None, asm["cost_ratio_note"]])
    for pid, pr_ in asm["profiles"].items():
        A.append(["profile", f"{pid} {pr_['name']}", None, None, None, "; ".join(f"{k} {v}" for k, v in pr_.items() if k != "name")])
    A.append(["note", "profiles", None, None, None, asm["profile_note"]])
    for r in data["meta"]["fx"]:
        A.append(["fx", f"{r['ccy']} per USD", None, r["perUsd"], None, f"{r['date']} {r['src']}"])
    T["assumptions"] = A
    return T


def write_all(data, sources, asm, pub):
    out = os.path.join(pub, "downloads")
    os.makedirs(out, exist_ok=True)
    T = tables(data, sources, asm)
    for name, rows in T.items():
        if name in ("workload-sizing", "assumptions"):
            continue
        with open(os.path.join(out, f"{name}.csv"), "w", encoding="utf-8-sig", newline="") as fh:
            csv.writer(fh).writerows(rows)
    wb = Workbook()
    ws = wb.active
    ws.title = "README"
    readme = [
        ["JAPAC PE Intelligence & Portfolio Mapping — dataset", ""],
        ["As of", data["meta"]["asOf"]],
        ["Scope", f"{data['meta']['firms']} PE firms · {data['meta']['portcos']} active JAPAC portfolio companies · {data['meta']['exited']} exits (separate) · {data['meta']['sources']} sources"],
        ["Basis codes", "D = disclosed by company/firm/filing · R = reported by credible third party · E = our estimate · A = modelling assumption"],
        ["Money", "USD millions unless stated; converted at the FX rates on the 'assumptions' sheet. Original currency and amount are kept alongside."],
        ["Do not", "Read entry EV as revenue · read fund size as AUM or invested capital · add sponsor rows of the firm × micro-vertical matrix (co-owned companies appear in each sponsor's row)."],
        ["AI model", "Driver-based: people in function × loaded cost × share of tasks AI can take × adoption × consumption ratio (see 'assumptions' and 'workload-sizing'). No revenue-percentage TAM."],
        ["Sheets", "A firms · B companies · C ownership · D micro-verticals · E firm × MV · F country × MV · G AI opportunity · H priorities · exits · sources · coverage · workload sizing · assumptions"],
        ["Web", "https://pe.aitokenomics.app"],
    ]
    for r in readme:
        ws.append(r)
    ws.column_dimensions["A"].width = 18
    ws.column_dimensions["B"].width = 140
    ws["A1"].font = Font(bold=True, size=14)
    order = ["A-pe-firm-master", "B-portfolio-company-master", "C-ownership-relationships", "D-micro-vertical-master", "E-firm-x-micro-vertical", "F-country-x-micro-vertical",
             "G-ai-opportunity-matrix", "H-priorities", "exited-investments", "sources", "coverage", "workload-sizing", "assumptions"]
    head_fill = PatternFill("solid", fgColor="1F2A44")
    for name in order:
        rows = T[name]
        sh = wb.create_sheet(name[:31])
        for r in rows:
            sh.append([("" if v is None else v) if not isinstance(v, (list, dict)) else str(v) for v in r])
        for c in sh[1]:
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = head_fill
            c.alignment = Alignment(wrap_text=True, vertical="top")
        sh.freeze_panes = "B2" if name.startswith(("E-", "F-")) else "A2"
        for i in range(1, min(len(rows[0]), 80) + 1):
            sh.column_dimensions[get_column_letter(i)].width = 14 if name.startswith(("E-", "F-")) else 22
        if name.startswith(("E-", "F-")):
            sh.row_dimensions[1].height = 150
            for c in sh[1][1:]:
                c.alignment = Alignment(text_rotation=90, vertical="bottom")
        sh.auto_filter.ref = sh.dimensions
    wb.save(os.path.join(out, "japac-pe-intelligence.xlsx"))
