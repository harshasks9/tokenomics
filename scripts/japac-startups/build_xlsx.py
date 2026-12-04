#!/usr/bin/env python3
"""Build the Stage A workbook (live formulas) from src/lib/japac-startups/model/params.json.

The workbook implements the same line arithmetic as scripts/japac-startups/model.py:
  Control -> Assumptions (one row per parameter x entity, Cons/Base/Aggr) -> Named watchlist
  -> Calc_Cons / Calc_Base / Calc_Aggr (identical formulas, scenario index in B1)
  -> Summary, Attribution, Tiers, Concentration, Capacity, Economics, TAM.
Run check_xlsx.py afterwards: it recalculates with LibreOffice and compares against the Python engine.

Usage: python3 build_xlsx.py [out.xlsx] [--local]   (--local merges inputs.local.json; never commit that output)
"""
from __future__ import annotations

import json
import os
import sys

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as CL
from openpyxl.workbook.defined_name import DefinedName

sys.path.insert(0, os.path.dirname(__file__))
import model as M  # noqa: E402

ROOT = M.ROOT
OUT = os.path.join(ROOT, "public", "japac-startups", "japac-startup-ai-model.xlsx")
FONT = "Arial"
BLUE = Font(name=FONT, color="0000FF", size=10)
BLACK = Font(name=FONT, color="000000", size=10)
GREEN = Font(name=FONT, color="008000", size=10)
BOLD = Font(name=FONT, bold=True, size=10)
H1 = Font(name=FONT, bold=True, size=14)
H2 = Font(name=FONT, bold=True, size=11)
MUTED = Font(name=FONT, color="666666", size=9, italic=True)
YELLOW = PatternFill("solid", fgColor="FFFF00")
HEAD = PatternFill("solid", fgColor="E8EAED")
SECTION = PatternFill("solid", fgColor="F1F3F4")
THIN = Border(bottom=Side(style="thin", color="BBBBBB"))
USD = '$#,##0.0;($#,##0.0);"-"'
USD0 = '$#,##0;($#,##0);"-"'
PCT = '0.0%;(0.0%);"-"'
NUM = '#,##0;(#,##0);"-"'
NUM1 = '#,##0.0;(#,##0.0);"-"'
SC = ["Calc_Cons", "Calc_Base", "Calc_Aggr"]
SCN = ["Conservative", "Base", "Aggressive"]
REPORT = {"C1": "C1", "C2": "C2", "C4": "C4", "C5": "C5", "C3u": "C3", "C7a": "C7", "C8u": "C8"}
TIER_BANDS = [("≥$100M", 100.0, None), ("$50–100M", 50.0, 100.0), ("$10–50M", 10.0, 50.0), ("$1–10M", 1.0, 10.0), ("$0.1–1M", 0.1, 1.0), ("<$0.1M", 0.0, 0.1)]


def P(key: str, entity: str) -> str:
    """Excel expression for an assumption in the calc sheet's scenario (B1), entity override first, then '*'."""
    return (f'IFERROR(INDEX(A_VALS,MATCH("{key}|{entity}",A_KEYS,0),$B$1),'
            f'INDEX(A_VALS,MATCH("{key}|*",A_KEYS,0),$B$1))')


def put(ws, ref, val, font=BLACK, fmt=None, fill=None, bold=False, comment=None, wrap=False):
    c = ws[ref]
    c.value = val
    c.font = Font(name=FONT, color=font.color, size=font.size, bold=bold or font.bold, italic=font.italic)
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    if comment:
        c.comment = Comment(comment, "model")
    if wrap:
        c.alignment = Alignment(wrap_text=True, vertical="top")
    return c


def header(ws, row, cols, start=1):
    for i, h in enumerate(cols):
        c = ws.cell(row=row, column=start + i, value=h)
        c.font = BOLD
        c.fill = HEAD
        c.alignment = Alignment(wrap_text=True, vertical="top")


def widths(ws, w):
    for i, x in enumerate(w, start=1):
        ws.column_dimensions[CL(i)].width = x


def logmean(a, b):
    return f"IF(OR({a}<=0,{b}<=0),({a}+{b})/2,IF(ABS({a}-{b})<0.000001,{a},({b}-{a})/LN({b}/{a})))"


# ------------------------------------------------------------------ sheets

def readme(wb, Pm):
    ws = wb.active
    ws.title = "README"
    m = Pm["meta"]
    rows = [
        (m["title"], H1), (m["subtitle"], MUTED), ("", None),
        ("What this is", H2),
        ("Stage A bottom-up model for growing the JAPAC (ex-Japan) AI startup book from the current run rate to the target. Every dollar sits in exactly one cohort and one sub-region. Built from public sources; every Google-internal figure is a labelled placeholder ([INPUT]) to be replaced.", None),
        ("", None), ("Colour key", H2),
        ("Blue text = hardcoded input or scenario lever · Black = formula · Green = link to another sheet · Yellow fill = key assumption or Google-internal [INPUT] placeholder.", None),
        ("", None), ("How to use", H2),
        ("1. Change levers on Control (attribution rule, graduate retention, GCR legal/policy layers). 2. Change any assumption on Assumptions (Cons/Base/Aggr columns). 3. Add or edit watchlist companies on Named. All other sheets are formulas.", None),
        ("Google-internal inputs must never be saved into the public repository. Keep them in inputs.local.json and build a *.local.xlsx (git-ignored).", None),
        ("", None), ("Definitions", H2),
    ]
    rows += [(d, None) for d in m["definitions"]]
    rows += [("", None), ("Cohorts (precedence when a dollar could sit in two)", H2)]
    rows += [(f'{c["id"]} — {c["name"]}: {c["definition"]}', None) for c in Pm["cohorts"]]
    rows += [("", None), ("Attribution rules", H2)]
    rows += [(f'{a["id"]} — {a["name"]}: {a["definition"]}', None) for a in Pm["attribution"]]
    rows += [("", None), ("Evidence labels", H2), (m["labels"], None), ("", None), ("Status", H2), (m["status"], None)]
    for i, (t, f) in enumerate(rows, start=1):
        c = ws.cell(row=i, column=1, value=t)
        c.font = f or BLACK
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 150


def control(wb, Pm):
    ws = wb.create_sheet("Control")
    c = Pm["control"]
    put(ws, "A1", "Control panel", H1)
    put(ws, "A2", "Levers that change how dollars are counted. Scenario-specific assumptions live on Assumptions.", MUTED)
    rows = [
        ("CTL_ATTR", "Attribution rule (1 = billing-account country, 2 = legal HQ, 3 = founder origin, 4 = primary engineering location)", {"R1": 1, "R2": 2, "R3": 3, "R4": 4}[c["attr"]]),
        ("CTL_RETAIN", "Retain graduates in the startup book after they cross the strategic threshold (1 = yes, 0 = they move to strategic coverage)", int(c["retain_grad"])),
        ("CTL_L1", "GCR constraint L1 — exclude PRC-controlled entities (1 = apply)", int(c["gcr_l1"])),
        ("CTL_L2", "GCR constraint L2 — exclude trust & safety-restricted verticals (1 = apply)", int(c["gcr_l2"])),
        ("CTL_L3", "GCR constraint L3 — first-party Gemini (component a) not sellable to Hong Kong customers: downside if Google legal does not confirm Agent Platform availability (1 = apply)", int(c["gcr_l3"])),
    ]
    for i, (name, label, val) in enumerate(rows, start=4):
        put(ws, f"A{i}", label, BLACK, wrap=True)
        put(ws, f"B{i}", val, BLUE, fill=YELLOW)
        wb.defined_names[name] = DefinedName(name, attr_text=f"Control!$B${i}")
    put(ws, "A10", "L0 is always on (not a lever): partner models (b) are never counted for Hong Kong customers or PRC-controlled companies (Anthropic/OpenAI region policies bound into Google's terms), and accelerators (c) for PRC-headquartered companies are not counted without a BIS licence (EAR §744.24). See the GCR brief.", MUTED, wrap=True)
    put(ws, "A11", "GCR with/without is not a lever: every summary shows both. Scenarios are not a lever: every summary shows all three.", MUTED)
    put(ws, "A12", "Current attribution rule in words:", BOLD)
    put(ws, "B12", '=CHOOSE(CTL_ATTR,"R1 billing-account country","R2 legal HQ","R3 founder origin","R4 engineering location")')
    widths(ws, [110, 34])


def assumptions(wb, Pm):
    ws = wb.create_sheet("Assumptions")
    cols = ["Key", "Parameter", "Applies to", "Conservative", "Base", "Aggressive", "Unit", "Description", "Label", "Confidence", "Source", "Note"]
    header(ws, 1, cols)
    row = 2
    sections = Pm["param_sections"]
    order = []
    for sec in sections:
        order.append(("__section__", sec["name"]))
        order += [p for p in Pm["params"] if p["section"] == sec["id"]]
    for p in order:
        if isinstance(p, tuple):
            put(ws, f"B{row}", p[1], BOLD, fill=SECTION)
            for col in range(1, len(cols) + 1):
                ws.cell(row=row, column=col).fill = SECTION
            row += 1
            continue
        key = f'{p["key"]}|{p["entity"]}'
        put(ws, f"A{row}", key, MUTED)
        put(ws, f"B{row}", p["key"])
        put(ws, f"C{row}", p["entity"])
        fmt = PCT if p.get("unit", "").startswith("%") else ("0.000" if p.get("unit") in ("x", "ratio", "index") else NUM1)
        key_fill = YELLOW if p.get("label") == "INPUT" or p.get("key_assumption") else None
        for j, s in enumerate(M.SCEN):
            put(ws, f"{'DEF'[j]}{row}", p[s], BLUE, fmt=fmt, fill=key_fill)
        put(ws, f"G{row}", p.get("unit", ""))
        put(ws, f"H{row}", p.get("desc", ""), wrap=False)
        put(ws, f"I{row}", p.get("label", ""))
        put(ws, f"J{row}", p.get("conf", ""))
        put(ws, f"K{row}", p.get("src", ""))
        put(ws, f"L{row}", p.get("note", ""))
        row += 1
    n = row - 1
    wb.defined_names["A_KEYS"] = DefinedName("A_KEYS", attr_text=f"Assumptions!$A$2:$A${n}")
    wb.defined_names["A_VALS"] = DefinedName("A_VALS", attr_text=f"Assumptions!$D$2:$F${n}")
    ws.freeze_panes = "D2"
    widths(ws, [26, 22, 10, 13, 13, 13, 10, 60, 11, 11, 50, 50])
    ws.auto_filter.ref = f"A1:L{n}"


def regions(wb, Pm):
    ws = wb.create_sheet("Regions")
    header(ws, 1, ["Region", "Name", "Layer", "Group", "Primary competitors for startup AI workloads", "Notes"])
    for i, R in enumerate(Pm["regions"], start=2):
        for j, k in enumerate(["id", "name", "layer", "group", "competitors", "notes"]):
            put(ws, f"{CL(j + 1)}{i}", R.get(k, ""), BLUE if j < 4 else BLACK)
    widths(ws, [9, 30, 8, 14, 60, 70])


NAMED_COLS = ["ID", "Company", "Region", "Cohort", "Category", "Layer", "Current AI spend, all providers ($m/yr)",
              "FY2029 AI spend if it breaks out — Cons", "— Base", "— Aggr",
              "P(reaches that spend) — Cons", "— Base", "— Aggr", "P(Google wins primary share) — Cons", "— Base", "— Aggr",
              "Google wallet share if won", "Mix a (Gemini)", "Mix b (MaaS)", "Mix c (accelerators)", "Mix d (AI infra)",
              "PRC-controlled (1/0)", "T&S-restricted vertical (1/0)", "Billed in JAPAC (1/0)", "Legal HQ in scope (1/0)", "Engineering in scope (1/0)",
              "Already a Google AI customer (yes/no/unknown)", "Label", "Confidence", "Why it matters / evidence", "Sources",
              "Above strategic threshold by FY2029 (1/0)"]


def named(wb, Pm):
    ws = wb.create_sheet("Named")
    header(ws, 1, NAMED_COLS)
    for i, n in enumerate(Pm["named"], start=2):
        f = n["flags"]
        vals = [n["id"], n["name"], n["region"], n["cohort"], n["category"],
                f'=INDEX(Regions!$C:$C,MATCH(C{i},Regions!$A:$A,0))', n["cur_spend"],
                n["pot_spend"]["cons"], n["pot_spend"]["base"], n["pot_spend"]["aggr"],
                n["p_reach"]["cons"], n["p_reach"]["base"], n["p_reach"]["aggr"],
                n["p_google"]["cons"], n["p_google"]["base"], n["p_google"]["aggr"],
                n["wallet"], n["mix"]["a"], n["mix"]["b"], n["mix"]["c"], n["mix"]["d"],
                int(bool(f.get("prc_controlled"))), int(bool(f.get("ts_risk"))), int(bool(f.get("billing_in_japac"))),
                int(bool(f.get("legal_hq_in_scope"))), int(bool(f.get("eng_in_scope"))), f.get("existing_google", "unknown"),
                n.get("label", "ESTIMATE"), n.get("conf", "low"), n.get("why", ""), " ".join(n.get("sources", [])), int(bool(f.get("grad")))]
        for j, v in enumerate(vals):
            fmt = None
            if 6 <= j <= 9:
                fmt = USD
            elif 10 <= j <= 20:
                fmt = PCT
            put(ws, f"{CL(j + 1)}{i}", v, BLACK if (isinstance(v, str) and v.startswith("=")) else BLUE, fmt=fmt)
    ws.freeze_panes = "C2"
    widths(ws, [9, 26, 7, 7, 18, 7, 12, 11, 11, 11, 9, 9, 9, 9, 9, 9, 9, 8, 8, 8, 8, 7, 7, 7, 7, 7, 10, 9, 9, 70, 50, 9])
    return len(Pm["named"]) + 1  # last row


# ------------------------------------------------------------------ calc

def calc(wb, Pm, si, nlast):
    ws = wb.create_sheet(SC[si])
    put(ws, "A1", "Scenario index", BOLD)
    put(ws, "B1", si + 1, BLUE)
    put(ws, "C1", SCN[si], BOLD)
    put(ws, "A2", "Price factor per year = (1 + blended price change)^(1 − elasticity)")
    put(ws, "B2", f"=(1+{P('price_change', '*')})^(1-{P('elasticity', '*')})", fmt="0.000")
    put(ws, "A3", "Spend drift per year for new vintages = (1 + AI-intensity drift) × price factor")
    put(ws, "B3", f"=(1+{P('spend_drift', '*')})*B2", fmt="0.000")
    put(ws, "A4", "Retain graduates (from Control)")
    put(ws, "B4", "=CTL_RETAIN", GREEN)
    put(ws, "A5", "One accelerator-chip-year at blended price × utilisation ($m)")
    put(ws, "B5", f"={P('usd_per_chip_hour', '*')}*8760*{P('utilisation', '*')}/1000000", fmt="0.0000")
    put(ws, "A6", "Lognormal sigma — new-logo cohorts / existing book")
    put(ws, "B6", f"={P('lognormal_sigma', '*')}", fmt="0.00")
    put(ws, "C6", f"={P('c1_sigma', '*')}", fmt="0.00")
    ws.column_dimensions["A"].width = 16
    regs = Pm["regions"]
    LM = lambda r: f"(1+{P('lang_share', r)}*({P('lang_premium', r)}-1))"  # noqa: E731
    addr = {}  # (block, region) -> row
    row = 8

    # ---- C1
    put(ws, f"A{row}", "C1 — Existing customers: retention and expansion", H2); row += 1
    header(ws, row, ["Region", "Layer", "RR T0 ($m)", "Annual factor", "RR Y1", "RR Y2", "RR Y3"]); row += 1
    for R in regs:
        r = R["id"]
        put(ws, f"A{row}", r); put(ws, f"B{row}", R["layer"])
        put(ws, f"C{row}", f"={P('baseline_rr', '*')}*{P('base_share', r)}", fmt=USD)
        put(ws, f"D{row}", f"=(1-{P('churn', 'C1')})*(1+{P('usage_growth', 'C1')})*$B$2*(1-{P('grad_rate', 'C1')}*(1-$B$4))", fmt="0.000")
        for k, col in enumerate("EFG", start=1):
            put(ws, f"{col}{row}", f"=C{row}*D{row}^{k}", fmt=USD)
        addr[("C1", r)] = row; row += 1
    row += 1

    # ---- C2
    put(ws, f"A{row}", "C2 — Competitive displacement: competitor-hosted AI spend in Series B+ companies migrated per year", H2); row += 1
    header(ws, row, ["Region", "Layer", "Price level", "Language mult.", "Eligible × billed in JAPAC", "Win modifier", "B+ AI spend pool T0 ($m)",
                     "Migrated Y1", "Migrated Y2", "Migrated Y3", "Growth factor", "Annual failure", "RR Y1", "RR Y2", "RR Y3", "Acq. cost Y1", "Acq. cost Y2", "Acq. cost Y3"]); row += 1
    for R in regs:
        r = R["id"]
        put(ws, f"A{row}", r); put(ws, f"B{row}", R["layer"])
        put(ws, f"C{row}", f"={P('price_level', r)}", fmt="0.00")
        put(ws, f"D{row}", f"={LM(r)}", fmt="0.000")
        put(ws, f"E{row}", f"={P('elig', r)}*(1-{P('outside_share', r)})", fmt=PCT)
        put(ws, f"F{row}", f"={P('win_mod', r)}", fmt="0.00")
        put(ws, f"G{row}", f"={P('pop_B_stock', r)}*{P('spend_T0_k', 'C4')}/1000*C{row}*D{row}", fmt=USD)
        for y, col in enumerate("HIJ", start=1):
            put(ws, f"{col}{row}", f"=G{row}*$B$3^{y - 1}*{P('disp_rate', 'C2')}*E{row}*F{row}", fmt=USD)
        put(ws, f"K{row}", f"=(1+{P('usage_growth', 'C2')})*$B$2", fmt="0.000")
        put(ws, f"L{row}", f"={P('fail', 'C2')}", fmt=PCT)
        put(ws, f"M{row}", f"=H{row}*(1-L{row})^0.5", fmt=USD)
        put(ws, f"N{row}", f"=H{row}*(1-L{row})^1.5*K{row}+I{row}*(1-L{row})^0.5", fmt=USD)
        put(ws, f"O{row}", f"=H{row}*(1-L{row})^2.5*K{row}^2+I{row}*(1-L{row})^1.5*K{row}+J{row}*(1-L{row})^0.5", fmt=USD)
        for y, (src, col) in enumerate(zip("HIJ", "PQR")):
            put(ws, f"{col}{row}", f"={src}{row}*{P('cac_per_usd_m', 'C2')}", fmt=USD)
        addr[("C2", r)] = row; row += 1
    row += 1

    # ---- C4 / C5
    put(ws, f"A{row}", "C4 — High-growth scaleups (Series B–D) and C5 — Emerging (pre-seed to Series A): annual vintages of new logos", H2); row += 1
    h = ["Region", "Layer", "Cohort", "Stock (companies)", "New per year Y1", "Formation growth", "Decision rate of stock", "Eligible × billed in JAPAC", "Reach",
         "Reach modifier", "Win rate", "Win modifier", "Wins Y1", "Wins Y2", "Wins Y3", "Growth factor", "Spend per producing co. T0 ($m)",
         "Annual failure", "Producing share in win year", "Ramp yr1", "Ramp yr2", "Ramp yr3", "Credit share yr1", "Credit share yr2", "Concession",
         "RR Y1", "RR Y2", "RR Y3", "Customers Y1", "Customers Y2", "Customers Y3", "Acq. cost Y1", "Acq. cost Y2", "Acq. cost Y3"]
    header(ws, row, h); row += 1
    for R in regs:
        r = R["id"]
        for k, stage in (("C4", "B"), ("C5", "seedA")):
            put(ws, f"A{row}", r); put(ws, f"B{row}", R["layer"]); put(ws, f"C{row}", k)
            put(ws, f"D{row}", f"={P(f'pop_{stage}_stock', r)}", fmt=NUM)
            put(ws, f"E{row}", f"={P(f'pop_{stage}_new', r)}", fmt=NUM)
            put(ws, f"F{row}", f"={P('pop_growth', r)}", fmt=PCT)
            put(ws, f"G{row}", f"={P('decision_rate', k)}", fmt=PCT)
            put(ws, f"H{row}", f"={P('elig', r)}*(1-{P('outside_share', r)})", fmt=PCT)
            put(ws, f"I{row}", f"={P('reach', k)}", fmt=PCT)
            put(ws, f"J{row}", f"={P('reach_mod', r)}", fmt="0.00")
            put(ws, f"K{row}", f"={P('win', k)}", fmt=PCT)
            put(ws, f"L{row}", f"={P('win_mod', r)}", fmt="0.00")
            for y, col in enumerate("MNO", start=1):
                put(ws, f"{col}{row}", f"=(E{row}*(1+F{row})^{y - 1}+D{row}*G{row})*H{row}*I{row}*J{row}*K{row}*L{row}", fmt=NUM1)
            put(ws, f"P{row}", f"=(1+{P('usage_growth', k)})*$B$2", fmt="0.000")
            put(ws, f"Q{row}", f"={P('spend_T0_k', k)}/1000*{P('price_level', r)}*{LM(r)}*{P('wallet', k)}", fmt="0.000")
            put(ws, f"R{row}", f"={P('fail', k)}", fmt=PCT)
            put(ws, f"S{row}", f"=MAX(0,1-{P('lag_m', k)}/12)", fmt=PCT)
            for col, key in zip("TUV", ("ramp1", "ramp2", "ramp3")):
                put(ws, f"{col}{row}", f"={P(key, k)}", fmt=PCT)
            put(ws, f"W{row}", f"={P('credit1', k)}", fmt=PCT)
            put(ws, f"X{row}", f"={P('credit2', k)}", fmt=PCT)
            put(ws, f"Y{row}", f"={P('concession', k)}", fmt=PCT)
            q = f"Q{row}"
            put(ws, f"Z{row}", f"=M{row}*S{row}*(1-R{row})^0.5*{q}*T{row}*(1-W{row})*(1-Y{row})", fmt=USD)
            put(ws, f"AA{row}", f"=(M{row}*(1-R{row})^1.5*{q}*U{row}*P{row}*(1-X{row})+N{row}*S{row}*(1-R{row})^0.5*{q}*$B$3*T{row}*(1-W{row}))*(1-Y{row})", fmt=USD)
            put(ws, f"AB{row}", f"=(M{row}*(1-R{row})^2.5*{q}*V{row}*P{row}^2+N{row}*(1-R{row})^1.5*{q}*$B$3*U{row}*P{row}*(1-X{row})+O{row}*S{row}*(1-R{row})^0.5*{q}*$B$3^2*T{row}*(1-W{row}))*(1-Y{row})", fmt=USD)
            put(ws, f"AC{row}", f"=M{row}*S{row}*(1-R{row})^0.5", fmt=NUM1)
            put(ws, f"AD{row}", f"=M{row}*(1-R{row})^1.5+N{row}*S{row}*(1-R{row})^0.5", fmt=NUM1)
            put(ws, f"AE{row}", f"=M{row}*(1-R{row})^2.5+N{row}*(1-R{row})^1.5+O{row}*S{row}*(1-R{row})^0.5", fmt=NUM1)
            for src, col in zip("MNO", ("AF", "AG", "AH")):
                put(ws, f"{col}{row}", f"={src}{row}*({P('cac_k', k)}+{P('credits_k', k)}*{P('credit_cogs', '*')})/1000", fmt=USD)
            addr[(k, r)] = row; row += 1
    row += 1

    # ---- C3u
    put(ws, f"A{row}", "C3 (unidentified) — future breakouts (≥$10M AI spend by FY2029) not yet on the named watchlist", H2); row += 1
    header(ws, row, ["Region", "Layer", "Funded seed–B pool billed in JAPAC", "Named JAPAC-billed watchlist P(reach) in region", "Unidentified breakouts", "FY2029 spend each ($m)",
                     "Expected Google-won count × wallet", "RR Y1", "RR Y2", "RR Y3", "Customers Y3", "Acq. cost per year"]); row += 1
    nr = f"Named!$C$2:$C${nlast}"
    nc = f"Named!$D$2:$D${nlast}"
    npr = f"INDEX(Named!$K$2:$M${nlast},0,$B$1)"
    for R in regs:
        r = R["id"]
        put(ws, f"A{row}", r); put(ws, f"B{row}", R["layer"])
        put(ws, f"C{row}", f"=({P('pop_seedA_stock', r)}+{P('pop_B_stock', r)})*(1-{P('outside_share', r)})", fmt=NUM)
        put(ws, f"D{row}", f'=SUMPRODUCT(({nr}="{r}")*((({nc}="C3")+({nc}="C6")+({nc}="C7"))>0)*(Named!$I$2:$I${nlast}>=10)*(Named!$X$2:$X${nlast}=1)*{npr})', GREEN, fmt="0.00")
        put(ws, f"E{row}", f"=MAX(0,C{row}*{P('p_breakout', 'C3u')}-D{row})", fmt="0.00")
        put(ws, f"F{row}", f"={P('spend29', 'C3u')}*{P('price_level', r)}*{LM(r)}", fmt=USD)
        put(ws, f"G{row}", f"=E{row}*{P('p_google', 'C3u')}*{P('wallet', 'C3u')}*{P('elig', r)}*{P('win_mod', r)}", fmt="0.000")
        for y, col in enumerate("HIJ", start=1):
            put(ws, f"{col}{row}", f"=G{row}*F{row}*{P(f'timing{y}', 'C3u')}", fmt=USD)
        put(ws, f"K{row}", f"=E{row}*{P('p_google', 'C3u')}*{P('elig', r)}*{P('win_mod', r)}*{P('timing3', 'C3u')}", fmt="0.00")
        put(ws, f"L{row}", f"=E{row}*{P('p_google', 'C3u')}*{P('cac_k', 'C3u')}/1000/3", fmt=USD)
        addr[("C3u", r)] = row; row += 1
    row += 1

    # ---- C7a
    put(ws, f"A{row}", "C7 (allowance) — region-founded companies billed outside JAPAC, proportional to in-region new-logo dollars (C2+C3u+C4+C5)", H2); row += 1
    header(ws, row, ["Region", "Layer", "Share billed outside JAPAC", "Outside / inside ratio", "Engineering in region share", "RR T0", "RR Y1", "RR Y2", "RR Y3"]); row += 1
    for R in regs:
        r = R["id"]
        put(ws, f"A{row}", r); put(ws, f"B{row}", R["layer"])
        put(ws, f"C{row}", f"={P('outside_share', r)}", fmt=PCT)
        put(ws, f"D{row}", f"=IF(C{row}<1,C{row}/(1-C{row}),0)", fmt="0.000")
        put(ws, f"E{row}", f"={P('eng_share', r)}", fmt=PCT)
        put(ws, f"F{row}", 0, BLUE, fmt=USD)
        c2, c4, c5, c3 = addr[("C2", r)], addr[("C4", r)], addr[("C5", r)], addr[("C3u", r)]
        for y, (col, a2, a4, a3) in enumerate(zip("GHI", "MNO", ("Z", "AA", "AB"), "HIJ"), start=1):
            put(ws, f"{col}{row}", f"=({a2}{c2}+{a4}{c4}+{a4}{c5}+{a3}{c3})*D{row}*{P('c7_relative_win', '*')}", fmt=USD)
        addr[("C7a", r)] = row; row += 1
    row += 1

    # ---- Named
    put(ws, f"A{row}", "Named watchlist (C3 breakouts, C6 distribution platforms, C7 billed outside, C8 GCR going-global)", H2); row += 1
    header(ws, row, ["ID", "Company", "Region", "Cohort", "Layer", "Current spend", "FY2029 spend if breaks out", "P(reach)", "P(Google)", "Wallet",
                     "Timing Y1", "Timing Y2", "Timing Y3", "Spend path Y1", "Spend path Y2", "Spend path Y3", "RR Y1", "RR Y2", "RR Y3", "Acq. cost per year"]); row += 1
    named_rows = []
    for i, n in enumerate(Pm["named"], start=2):
        k = n["cohort"]
        put(ws, f"A{row}", f"=Named!A{i}", GREEN); put(ws, f"B{row}", f"=Named!B{i}", GREEN)
        put(ws, f"C{row}", f"=Named!C{i}", GREEN); put(ws, f"D{row}", f"=Named!D{i}", GREEN); put(ws, f"E{row}", f"=Named!F{i}", GREEN)
        put(ws, f"F{row}", f"=Named!G{i}", GREEN, fmt=USD)
        put(ws, f"G{row}", f"=INDEX(Named!H{i}:J{i},1,$B$1)", GREEN, fmt=USD)
        put(ws, f"H{row}", f"=INDEX(Named!K{i}:M{i},1,$B$1)", GREEN, fmt=PCT)
        put(ws, f"I{row}", f"=INDEX(Named!N{i}:P{i},1,$B$1)", GREEN, fmt=PCT)
        put(ws, f"J{row}", f"=Named!Q{i}", GREEN, fmt=PCT)
        for y, col in enumerate("KLM", start=1):
            put(ws, f"{col}{row}", f"={P(f'timing{y}', k)}", fmt=PCT)
        for y, col in enumerate("NOP", start=1):
            put(ws, f"{col}{row}", f"=IF(F{row}>0,F{row}*(G{row}/F{row})^({y}/3),G{row}*{y}/3)", fmt=USD)
        for y, (col, t, pth) in enumerate(zip("QRS", "KLM", "NOP"), start=1):
            put(ws, f"{col}{row}", f"=H{row}*I{row}*{t}{row}*J{row}*{pth}{row}", fmt=USD)
        put(ws, f"T{row}", f"=H{row}*I{row}*{P('cac_k', k)}/1000/3", fmt=USD)
        named_rows.append((row, i, n)); row += 1
    row += 1

    # ---- C8u
    put(ws, f"A{row}", "C8 (allowance) — unnamed China-founded going-global companies buying cloud outside mainland China", H2); row += 1
    header(ws, row, ["Region", "Layer", "Companies", "FY2029 spend each ($m)", "P(Google)", "Wallet", "RR Y1", "RR Y2", "RR Y3", "Acq. cost per year"]); row += 1
    c8row = None
    if any(R["id"] == "CN-GG" for R in regs):
        put(ws, f"A{row}", "CN-GG"); put(ws, f"B{row}", "gcr")
        put(ws, f"C{row}", f"={P('c8u_count', 'CN-GG')}", fmt=NUM1)
        put(ws, f"D{row}", f"={P('c8u_spend29', 'CN-GG')}", fmt=USD)
        put(ws, f"E{row}", f"={P('p_google', 'C8u')}", fmt=PCT)
        put(ws, f"F{row}", f"={P('wallet', 'C8u')}", fmt=PCT)
        for y, col in enumerate("GHI", start=1):
            put(ws, f"{col}{row}", f"=C{row}*D{row}*E{row}*F{row}*{P(f'timing{y}', 'C8u')}", fmt=USD)
        put(ws, f"J{row}", f"=C{row}*E{row}*{P('cac_k', 'C8u')}/1000/3", fmt=USD)
        c8row = row; row += 1
    row += 2

    # ---- consolidated lines
    put(ws, f"A{row}", "LINES — every dollar on exactly one line (pre-attribution RR, attribution factors, counted RR, tiers)", H2); row += 1
    LH = ["Line", "Cohort", "Region", "Layer", "RR T0", "RR Y1", "RR Y2", "RR Y3", "Mix a", "Mix b", "Mix c", "Mix d",
          "Factor R1", "Factor R2", "Factor R3", "Factor R4", "Factor (active rule)", "Counted T0", "Counted Y1", "Counted Y2", "Counted Y3",
          "Acq. Y1", "Acq. Y2", "Acq. Y3", "Tier type", "Tier n", "Tier mean / point ($m)"] + [f"Customers {b[0]}" for b in TIER_BANDS] + [f"Revenue {b[0]}" for b in TIER_BANDS]
    header(ws, row, LH); row += 1
    first = row

    def mixf(entity):
        tot = "+".join(P(f"mix_{c}", entity) for c in M.COMP)
        return [f"={P(f'mix_{c}', entity)}/({tot})" for c in M.COMP]

    put(ws, f"AN{row - 1}", "Raw mix a", BOLD); put(ws, f"AO{row - 1}", "Raw mix b", BOLD); put(ws, f"AP{row - 1}", "Raw mix c", BOLD); put(ws, f"AQ{row - 1}", "Raw mix d", BOLD)
    put(ws, f"AR{row - 1}", "Keep a (GCR layers)", BOLD); put(ws, f"AS{row - 1}", "Keep b", BOLD); put(ws, f"AT{row - 1}", "Keep c", BOLD); put(ws, f"AU{row - 1}", "Keep d", BOLD)
    put(ws, f"AV{row - 1}", "Keep (weighted)", BOLD)

    def keeps(r, layer, coh, named_i):
        """Legal/policy keep share per component — mirrors model.legal_keep."""
        if layer != "gcr":
            return ["1"] * 4
        hk = 1 if r == "HK" else 0
        l3a = f"IF(CTL_L3=1,{hk},0)"
        if named_i is not None:
            i = named_i
            b = f"IF(OR(Named!V{i}=1,{hk}=1),0,1)"
            c = f"IF(Named!V{i}=1,0,1)"
            return [f"1-{l3a}", b, c, "1"]
        prc, ts = P("prc_share", r), P("ts_share", r)
        l0 = 0 if coh == "C1" else 1
        out = []
        for comp in "abcd":
            isb = 1 if comp == "b" else 0
            isc = 1 if comp == "c" else 0
            base = f"((1-{prc})*(1-{hk}*{l0}*{isb})+{prc}*(1-CTL_L1)*(1-{l0}*{isb + isc}))"
            out.append(f"{base}*(1-{ts}*CTL_L2)" + (f"*(1-{l3a})" if comp == "a" else ""))
        return out

    def write_line(lid, coh, r, layer, rr_refs, mixes, factors, acq_refs, tier, named_i=None):
        nonlocal row
        put(ws, f"A{row}", lid); put(ws, f"B{row}", coh); put(ws, f"C{row}", r); put(ws, f"D{row}", layer)
        for col, ref in zip("EFGH", rr_refs):
            put(ws, f"{col}{row}", ref if isinstance(ref, (int, float)) else f"={ref}", fmt=USD)
        for col, mx in zip(("AN", "AO", "AP", "AQ"), mixes):
            put(ws, f"{col}{row}", mx, fmt=PCT)
        for col, kx in zip(("AR", "AS", "AT", "AU"), keeps(r, layer, coh, named_i)):
            put(ws, f"{col}{row}", f"={kx}", fmt="0.00")
        put(ws, f"AV{row}", f"=SUMPRODUCT(AN{row}:AQ{row},AR{row}:AU{row})", fmt="0.000")
        for col, raw, kc in zip("IJKL", ("AN", "AO", "AP", "AQ"), ("AR", "AS", "AT", "AU")):
            put(ws, f"{col}{row}", f"=IF(AV{row}>0,{raw}{row}*{kc}{row}/AV{row},{raw}{row})", fmt=PCT)
        for col, fx in zip("MNOP", factors):
            put(ws, f"{col}{row}", f"=({fx})*AV{row}", fmt="0.00")
        put(ws, f"Q{row}", f"=INDEX(M{row}:P{row},1,CTL_ATTR)", fmt="0.00")
        for col, src in zip(("R", "S", "T", "U"), "EFGH"):
            put(ws, f"{col}{row}", f"={src}{row}*$Q{row}", fmt=USD)
        for col, ref in zip(("V", "W", "X"), acq_refs):
            put(ws, f"{col}{row}", ref if isinstance(ref, (int, float)) else f"={ref}", fmt=USD)
        ttype, tn, tmean = tier
        put(ws, f"Y{row}", ttype)
        put(ws, f"Z{row}", tn if isinstance(tn, (int, float)) else f"={tn}", fmt=NUM1)
        put(ws, f"AA{row}", tmean if isinstance(tmean, (int, float)) else f"={tmean}", fmt=USD)
        for b, (name, lo, hi) in enumerate(TIER_BANDS):
            ccol, rcol = CL(28 + b), CL(34 + b)
            if ttype in ("ln", "c1"):
                sig = "$B$6" if ttype == "ln" else "$C$6"
                mu = f"(LN(AA{row})-{sig}^2/2)"
                def cdf(x, shift):
                    return "0" if x == 0 else f"NORMSDIST((LN({x})-{mu}-{shift})/{sig})"
                cnt = f"(({1 if hi is None else cdf(hi, '0')})-({cdf(lo, '0')}))"
                rev = f"(({1 if hi is None else cdf(hi, sig + '^2')})-({cdf(lo, sig + '^2')}))"
                put(ws, f"{ccol}{row}", f"=IF(AND(Z{row}>0,AA{row}>0),Z{row}*{cnt},0)", fmt=NUM1)
                put(ws, f"{rcol}{row}", f"=IF(AND(Z{row}>0,AA{row}>0),U{row}*{rev},0)", fmt=USD)
            elif ttype in ("pt", "ptu"):
                band = f"AND(AA{row}>={lo}" + ("" if hi is None else f",AA{row}<{hi}") + ")"
                put(ws, f"{ccol}{row}", f"=IF({band},Z{row},0)", fmt=NUM1)
                rv = f"Z{row}*AA{row}" if ttype == "pt" else f"U{row}"
                put(ws, f"{rcol}{row}", f"=IF({band},{rv},0)", fmt=USD)
            else:
                put(ws, f"{ccol}{row}", 0, fmt=NUM1)
                put(ws, f"{rcol}{row}", 0, fmt=USD)
        row += 1

    ONE = ["1", "1", "1", "1"]
    for R in regs:
        r, lay = R["id"], R["layer"]
        a = addr[("C1", r)]
        n_c1 = f"{P('baseline_customers', '*')}*{P('base_share', r)}*(1-{P('churn', 'C1')})^3"
        write_line(f"C1|{r}", "C1", r, lay, [f"C{a}", f"E{a}", f"F{a}", f"G{a}"], mixf("C1"), ONE, [0, 0, 0],
                   ("c1", n_c1 + f"*Q{row}", f"IF(Z{row}>0,U{row}/Z{row},0)"))
        a = addr[("C2", r)]
        write_line(f"C2|{r}", "C2", r, lay, [0, f"M{a}", f"N{a}", f"O{a}"], mixf("C2"), ONE, [f"P{a}", f"Q{a}", f"R{a}"], ("none", 0, 0))
        for k in ("C4", "C5"):
            a = addr[(k, r)]
            write_line(f"{k}|{r}", k, r, lay, [0, f"Z{a}", f"AA{a}", f"AB{a}"], mixf(k), ONE, [f"AF{a}", f"AG{a}", f"AH{a}"],
                       ("ln", f"AE{a}*Q{row}", f"IF(Z{row}>0,U{row}/Z{row},0)"))
        a = addr[("C3u", r)]
        write_line(f"C3u|{r}", "C3", r, lay, [0, f"H{a}", f"I{a}", f"J{a}"], mixf("C3u"), ONE, [f"L{a}", f"L{a}", f"L{a}"],
                   ("ptu", f"K{a}*Q{row}", f"IF(Z{row}>0,U{row}/Z{row},0)"))
        a = addr[("C7a", r)]
        e = f"E{a}"
        write_line(f"C7a|{r}", "C7", r, lay, [f"F{a}", f"G{a}", f"H{a}", f"I{a}"], mixf("C4"), ["0", "0", "1", e], [0, 0, 0], ("none", 0, 0))
    for (crow, i, n) in named_rows:
        gate = (f'IF(Named!AA{i}="yes",0,1)*IF(AND(Named!F{i}="gcr",CTL_L1=1,Named!V{i}=1),0,1)'
                f'*IF(AND(Named!F{i}="gcr",CTL_L2=1,Named!W{i}=1),0,1)*IF(AND(CTL_RETAIN=0,Named!AF{i}=1),0,1)')
        mx = [f"=Named!{c}{i}/SUM(Named!R{i}:U{i})" for c in "RSTU"]
        write_line(f"N|{n['id']}", n["cohort"], n["region"], next(R["layer"] for R in regs if R["id"] == n["region"]),
                   [0, f"Q{crow}", f"R{crow}", f"S{crow}"], mx,
                   [f"{gate}*Named!X{i}", f"{gate}*Named!Y{i}", gate, f"{gate}*Named!Z{i}"], [f"T{crow}", f"T{crow}", f"T{crow}"],
                   ("pt", f"H{crow}*I{crow}*M{crow}*Q{row}", f"G{crow}*J{crow}"), named_i=i)
    if c8row:
        ins = P("c8u_in_share", "CN-GG")
        write_line("C8u|CN-GG", "C8", "CN-GG", "gcr", [0, f"G{c8row}", f"H{c8row}", f"I{c8row}"], mixf("C8u"), [ins, ins, "1", ins],
                   [f"J{c8row}", f"J{c8row}", f"J{c8row}"], ("none", 0, 0))
    last = row - 1
    ws.freeze_panes = "B2"
    for col in range(2, 49):
        ws.column_dimensions[CL(col)].width = 12
    return first, last


# ------------------------------------------------------------------ summaries

def rng(s, col, first, last):
    return f"{SC[s]}!${col}${first}:${col}${last}"


def summary(wb, Pm, spans):
    ws = wb.create_sheet("Summary", 1)
    put(ws, "A1", "Summary — exit run rate and recognised revenue ($m), all scenarios, with and without GCR", H1)
    put(ws, "A2", '="Attribution rule: "&Control!B12&" · Graduates retained: "&IF(CTL_RETAIN=1,"yes","no")&" · GCR layers L1/L2/L3: "&CTL_L1&"/"&CTL_L2&"/"&CTL_L3', MUTED)
    put(ws, "A3", "Target exit run rate ($m)"); put(ws, "B3", f"=INDEX(A_VALS,MATCH(\"target_rr|*\",A_KEYS,0),2)", GREEN, fmt=USD0)
    hdr = ["Scenario", "GCR", "RR T0 (exit FY2026)", "RR M12 (exit FY2027)", "RR M24 (exit FY2028)", "RR M36 (exit FY2029)", "Implied CAGR",
           "Recognised FY2027", "Recognised FY2028", "Recognised FY2029", "Gap to target at M36", "Target reached?"]
    header(ws, 5, hdr)
    r = 6
    for s in range(3):
        f, l = spans[s]
        for g, lab in ((1, "with GCR"), (0, "without GCR")):
            put(ws, f"A{r}", SCN[s]); put(ws, f"B{r}", lab)
            for col, src in zip("CDEF", "RSTU"):
                rr = rng(s, src, f, l)
                lay = rng(s, "D", f, l)
                put(ws, f"{col}{r}", f"=SUM({rr})" if g else f'=SUMIFS({rr},{lay},"core")', GREEN, fmt=USD0)
            put(ws, f"G{r}", f"=IF(C{r}>0,(F{r}/C{r})^(1/3)-1,0)", fmt=PCT)
            for col, (a, b) in zip("HIJ", (("C", "D"), ("D", "E"), ("E", "F"))):
                put(ws, f"{col}{r}", "=" + logmean(f"{a}{r}", f"{b}{r}"), fmt=USD0)
            put(ws, f"K{r}", f"=$B$3-F{r}", fmt=USD0)
            put(ws, f"L{r}", f'=IF(F{r}>=$B$3,"yes","no")')
            r += 1
    r += 1
    put(ws, f"A{r}", "Exit FY2029 run rate by revenue component (with GCR, active attribution rule)", H2); r += 1
    header(ws, r, ["Component", "Conservative", "Base", "Aggressive", "Gross margin (base)"]); r += 1
    names = {c["id"]: c["name"] for c in Pm["components"]}
    for c, mcol in zip(M.COMP, "IJKL"):
        put(ws, f"A{r}", f"({c}) {names[c]}")
        for s, col in enumerate("BCD"):
            f, l = spans[s]
            put(ws, f"{col}{r}", f"=SUMPRODUCT({rng(s, 'U', f, l)},{rng(s, mcol, f, l)})", GREEN, fmt=USD0)
        put(ws, f"E{r}", f"=INDEX(A_VALS,MATCH(\"gm_{c}|*\",A_KEYS,0),2)", GREEN, fmt=PCT)
        r += 1
    r += 1
    put(ws, f"A{r}", "Exit FY2029 run rate by cohort (with GCR, active attribution rule)", H2); r += 1
    header(ws, r, ["Cohort", "Conservative", "Base", "Aggressive", "Share of base"]); r += 1
    c0 = r
    for c in Pm["cohorts"]:
        put(ws, f"A{r}", f'{c["id"]} — {c["name"]}')
        for s, col in enumerate("BCD"):
            f, l = spans[s]
            put(ws, f"{col}{r}", f'=SUMIFS({rng(s, "U", f, l)},{rng(s, "B", f, l)},"{c["id"]}")', GREEN, fmt=USD0)
        r += 1
    for rr_ in range(c0, r):
        put(ws, f"E{rr_}", f"=IF(SUM($C${c0}:$C${r - 1})>0,C{rr_}/SUM($C${c0}:$C${r - 1}),0)", fmt=PCT)
    r += 1
    put(ws, f"A{r}", "Exit FY2029 run rate by sub-region (with GCR, active attribution rule)", H2); r += 1
    header(ws, r, ["Sub-region", "RR T0 (base)", "Conservative", "Base", "Aggressive", "Share of base"]); r += 1
    g0 = r
    for R in Pm["regions"]:
        put(ws, f"A{r}", f'{R["id"]} — {R["name"]}')
        f, l = spans[1]
        put(ws, f"B{r}", f'=SUMIFS({rng(1, "R", f, l)},{rng(1, "C", f, l)},"{R["id"]}")', GREEN, fmt=USD0)
        for s, col in enumerate("CDE"):
            f, l = spans[s]
            put(ws, f"{col}{r}", f'=SUMIFS({rng(s, "U", f, l)},{rng(s, "C", f, l)},"{R["id"]}")', GREEN, fmt=USD0)
        r += 1
    for rr_ in range(g0, r):
        put(ws, f"F{rr_}", f"=IF(SUM($D${g0}:$D${r - 1})>0,D{rr_}/SUM($D${g0}:$D${r - 1}),0)", fmt=PCT)
    widths(ws, [46, 16, 16, 16, 16, 16, 12, 15, 15, 15, 15, 10])
    ws.freeze_panes = "A6"


def attribution(wb, Pm, spans):
    ws = wb.create_sheet("Attribution")
    put(ws, "A1", "Attribution — exit FY2029 run rate under each rule (with GCR), and the dollars that depend on the rule", H1)
    header(ws, 3, ["Rule", "Definition", "Conservative", "Base", "Aggressive", "vs R1 (base)"])
    for i, a in enumerate(Pm["attribution"], start=4):
        put(ws, f"A{i}", a["id"]); put(ws, f"B{i}", a["name"])
        col_f = "MNOP"[i - 4]
        for s, col in enumerate("CDE"):
            f, l = spans[s]
            put(ws, f"{col}{i}", f"=SUMPRODUCT({rng(s, 'H', f, l)},{rng(s, col_f, f, l)})", GREEN, fmt=USD0)
        put(ws, f"F{i}", f"=D{i}-$D$4", fmt=USD0)
    put(ws, "A9", "Region-founded dollars billed outside JAPAC (C7 named + allowance), exit FY2029, pre-attribution", H2)
    header(ws, 10, ["", "Conservative", "Base", "Aggressive"])
    put(ws, "A11", "C7 pre-attribution RR")
    for s, col in enumerate("BCD"):
        f, l = spans[s]
        put(ws, f"{col}11", f'=SUMIFS({rng(s, "H", f, l)},{rng(s, "B", f, l)},"C7")', GREEN, fmt=USD0)
    put(ws, "A12", "C8 pre-attribution RR (GCR going-global)")
    for s, col in enumerate("BCD"):
        f, l = spans[s]
        put(ws, f"{col}12", f'=SUMIFS({rng(s, "H", f, l)},{rng(s, "B", f, l)},"C8")', GREEN, fmt=USD0)
    put(ws, "A14", "Proposed crediting rule", H2)
    put(ws, "A15", Pm["meta"]["crediting_rule"], wrap=True)
    ws.merge_cells("A15:F15")
    ws.row_dimensions[15].height = 90
    widths(ws, [44, 40, 15, 15, 15, 15])


def tiers_sheet(wb, spans):
    ws = wb.create_sheet("Tiers")
    put(ws, "A1", "Customers required by tier at exit FY2029 (expected counts; active attribution rule, with GCR)", H1)
    put(ws, "A2", "Workload-level lines (C2 displacement, C7 and C8 allowances) are not assigned to tiers. New-logo cohorts use a lognormal spread around the cohort mean; named accounts are placed at their won value.", MUTED)
    header(ws, 4, ["Tier (annual Google AI consumption)", "Customers — Cons", "Customers — Base", "Customers — Aggr", "Revenue — Cons", "Revenue — Base", "Revenue — Aggr"])
    for b, (name, lo, hi) in enumerate(TIER_BANDS):
        r = 5 + b
        put(ws, f"A{r}", name)
        for s in range(3):
            f, l = spans[s]
            put(ws, f"{'BCD'[s]}{r}", f"=SUM({rng(s, CL(28 + b), f, l)})", GREEN, fmt=NUM1)
            put(ws, f"{'EFG'[s]}{r}", f"=SUM({rng(s, CL(34 + b), f, l)})", GREEN, fmt=USD0)
    put(ws, "A12", "Total in tiers"); [put(ws, f"{c}12", f"=SUM({c}5:{c}10)", fmt=(NUM1 if c in "BCD" else USD0), bold=True) for c in "BCDEFG"]
    widths(ws, [34, 16, 16, 16, 16, 16, 16])


def concentration_sheet(wb, Pm, spans, named_first):
    ws = wb.create_sheet("Concentration")
    put(ws, "A1", "Concentration — share of exit FY2029 counted run rate in the top 10 and top 25 accounts", H1)
    put(ws, "A2", "Accounts = named watchlist (expected counted value) + the existing book's top 20 (base_top20_share of C1, 0.85 geometric decay).", MUTED)
    header(ws, 4, ["", "Conservative", "Base", "Aggressive"])
    nN = len(Pm["named"])
    start = 12
    for s in range(3):
        col = "BCD"[s]
        f, l = spans[s]
        c1 = f'SUMIFS({rng(s, "U", f, l)},{rng(s, "B", f, l)},"C1")'
        top = f'INDEX(A_VALS,MATCH("base_top20_share|*",A_KEYS,0),{s + 1})'
        for i in range(20):
            put(ws, f"{col}{start + i}", f"={top}*{c1}*0.85^{i}/((1-0.85^20)/(1-0.85))", fmt=USD)
        for j in range(nN):
            put(ws, f"{col}{start + 20 + j}", f"={SC[s]}!U{named_first[s] + j}", GREEN, fmt=USD)
        endr = start + 20 + nN - 1
        tot = f"SUM({rng(s, 'U', f, l)})"
        put(ws, f"{col}5", f"=SUMPRODUCT(IFERROR(LARGE({col}{start}:{col}{endr},ROW($1:$10)),0))/{tot}", fmt=PCT)
        put(ws, f"{col}6", f"=SUMPRODUCT(IFERROR(LARGE({col}{start}:{col}{endr},ROW($1:$25)),0))/{tot}", fmt=PCT)
    put(ws, "A5", "Top-10 share"); put(ws, "A6", "Top-25 share")
    put(ws, "A11", "Account values used (C1 top-20 split, then named watchlist)", H2)
    for j, n in enumerate(Pm["named"]):
        put(ws, f"A{start + 20 + j}", n["name"])
    for i in range(20):
        put(ws, f"A{start + i}", f"Existing top-20 account #{i + 1}")
    widths(ws, [40, 16, 16, 16])


def capacity_sheet(wb, Pm, spans):
    ws = wb.create_sheet("Capacity")
    put(ws, "A1", "Capacity — accelerator chip-equivalents implied by component (c) at exit FY2029", H1)
    put(ws, "A2", "Chips = counted accelerator run rate ÷ (blended $ per chip-hour × 8,760 × utilisation). Training can often run outside the country; inference with data-residency needs cannot.", MUTED)
    header(ws, 4, ["Sub-region", "Conservative", "Base", "Aggressive", "In-region share needed (base)", "In-region chips (base)"])
    r = 5
    for R in Pm["regions"]:
        put(ws, f"A{r}", f'{R["id"]} — {R["name"]}')
        for s, col in enumerate("BCD"):
            f, l = spans[s]
            put(ws, f"{col}{r}", f'=SUMPRODUCT(({rng(s, "C", f, l)}="{R["id"]}")*{rng(s, "U", f, l)}*{rng(s, "K", f, l)})/{SC[s]}!$B$5', GREEN, fmt=NUM)
        put(ws, f"E{r}", f'=IFERROR(INDEX(A_VALS,MATCH("in_region_share|{R["id"]}",A_KEYS,0),2),INDEX(A_VALS,MATCH("in_region_share|*",A_KEYS,0),2))', GREEN, fmt=PCT)
        put(ws, f"F{r}", f"=C{r}*E{r}", fmt=NUM)
        r += 1
    put(ws, f"A{r}", "Total", BOLD)
    for col in "BCDF":
        put(ws, f"{col}{r}", f"=SUM({col}5:{col}{r - 1})", fmt=NUM, bold=True)
    widths(ws, [36, 16, 16, 16, 18, 18])


def economics_sheet(wb, Pm, spans):
    ws = wb.create_sheet("Economics")
    put(ws, "A1", "Economics — recognised revenue, gross profit, acquisition cost and contribution ($m, active rule, with GCR)", H1)
    put(ws, "A2", "Gross margins by component are [ASSUMPTION] placeholders: Google does not disclose them. Acquisition cost = seller/CE/FDE time + credits at cost.", MUTED)
    r = 4
    for s in range(3):
        f, l = spans[s]
        put(ws, f"A{r}", SCN[s], H2); r += 1
        header(ws, r, ["", "FY2027", "FY2028", "FY2029"]); r += 1
        rows0 = r
        for c, mcol in zip(M.COMP, "IJKL"):
            put(ws, f"A{r}", f"Recognised revenue ({c})")
            for y, col in enumerate("BCD"):
                a = f"SUMPRODUCT({rng(s, 'RSTU'[y], f, l)},{rng(s, mcol, f, l)})"
                b = f"SUMPRODUCT({rng(s, 'RSTU'[y + 1], f, l)},{rng(s, mcol, f, l)})"
                put(ws, f"{col}{r}", "=" + logmean(a, b), GREEN, fmt=USD0)
            r += 1
        put(ws, f"A{r}", "Recognised revenue (total)", BOLD)
        for col in "BCD":
            put(ws, f"{col}{r}", f"=SUM({col}{rows0}:{col}{r - 1})", fmt=USD0, bold=True)
        tot_r = r; r += 1
        put(ws, f"A{r}", "Gross profit")
        for col in "BCD":
            terms = "+".join(f"{col}{rows0 + i}*INDEX(A_VALS,MATCH(\"gm_{c}|*\",A_KEYS,0),{s + 1})" for i, c in enumerate(M.COMP))
            put(ws, f"{col}{r}", f"={terms}", fmt=USD0)
        gp_r = r; r += 1
        put(ws, f"A{r}", "Acquisition cost (sellers, CE/FDE, credits at cost)")
        for y, col in enumerate("BCD"):
            put(ws, f"{col}{r}", f"=SUMPRODUCT({rng(s, 'VWX'[y], f, l)},{rng(s, 'Q', f, l)})", GREEN, fmt=USD0)
        ac_r = r; r += 1
        put(ws, f"A{r}", "Contribution", BOLD)
        for col in "BCD":
            put(ws, f"{col}{r}", f"={col}{gp_r}-{col}{ac_r}", fmt=USD0, bold=True)
        r += 1
        put(ws, f"A{r}", "Contribution margin")
        for col in "BCD":
            put(ws, f"{col}{r}", f"=IF({col}{tot_r}>0,{col}{r - 1}/{col}{tot_r},0)", fmt=PCT)
        r += 2
    widths(ws, [48, 16, 16, 16])


def tam_sheet(wb, Pm, spans):
    ws = wb.create_sheet("TAM")
    put(ws, "A1", "Top-down cross-check — in-scope startup AI spend, all providers ($m), and Google's implied share", H1)
    put(ws, "A2", "TAM = typical funded companies (stock × typical spend) + named watchlist. Exit FY2029 grows typical spend by drift and formation; named at potential × P(reach).", MUTED)
    header(ws, 4, ["Sub-region", "TAM T0 (base)", "TAM FY2029 — Cons", "— Base", "— Aggr", "Google share T0 (base)", "Google share FY2029 (base)"])
    r = 5
    nl = len(Pm["named"]) + 1
    for R in Pm["regions"]:
        rid = R["id"]
        put(ws, f"A{r}", f'{rid} — {R["name"]}')

        def Q(key, ent, s):
            return f'IFERROR(INDEX(A_VALS,MATCH("{key}|{ent}",A_KEYS,0),{s + 1}),INDEX(A_VALS,MATCH("{key}|*",A_KEYS,0),{s + 1}))'

        def typ(s):
            lm = f"(1+{Q('lang_share', rid, s)}*({Q('lang_premium', rid, s)}-1))"
            return (f"({Q('pop_seedA_stock', rid, s)}*{Q('spend_T0_k', 'C5', s)}+{Q('pop_B_stock', rid, s)}*{Q('spend_T0_k', 'C4', s)})/1000"
                    f"*{Q('price_level', rid, s)}*{lm}")
        put(ws, f"B{r}", f'={typ(1)}+SUMIFS(Named!$G$2:$G${nl},Named!$C$2:$C${nl},"{rid}")', fmt=USD0)
        for s, col in enumerate("CDE"):
            put(ws, f"{col}{r}", f'={typ(s)}*{SC[s]}!$B$3^3*(1+{Q("pop_growth", rid, s)})^3'
                                 f'+SUMPRODUCT((Named!$C$2:$C${nl}="{rid}")*INDEX(Named!$H$2:$J${nl},0,{s + 1})*INDEX(Named!$K$2:$M${nl},0,{s + 1}))', fmt=USD0)
        f, l = spans[1]
        put(ws, f"F{r}", f'=IF(B{r}>0,SUMIFS({rng(1, "R", f, l)},{rng(1, "C", f, l)},"{rid}")/B{r},0)', fmt=PCT)
        put(ws, f"G{r}", f'=IF(D{r}>0,SUMIFS({rng(1, "U", f, l)},{rng(1, "C", f, l)},"{rid}")/D{r},0)', fmt=PCT)
        r += 1
    put(ws, f"A{r}", "Total (with GCR)", BOLD)
    for col in "BCDE":
        put(ws, f"{col}{r}", f"=SUM({col}5:{col}{r - 1})", fmt=USD0, bold=True)
    f, l = spans[1]
    put(ws, f"F{r}", f"=IF(B{r}>0,SUM({rng(1, 'R', f, l)})/B{r},0)", fmt=PCT, bold=True)
    put(ws, f"G{r}", f"=IF(D{r}>0,SUM({rng(1, 'U', f, l)})/D{r},0)", fmt=PCT, bold=True)
    widths(ws, [36, 16, 16, 16, 16, 18, 18])


def sources_sheet(wb, Pm):
    ws = wb.create_sheet("Sources")
    header(ws, 1, ["ID", "Title", "Publisher", "Date", "URL", "Stale (>18 months)"])
    for i, s in enumerate(Pm.get("sources", []), start=2):
        for j, k in enumerate(["id", "title", "publisher", "date", "url", "stale"]):
            put(ws, f"{CL(j + 1)}{i}", s.get(k, ""))
    widths(ws, [10, 70, 24, 12, 80, 10])


def tokenisation_sheet(wb):
    p = os.path.join(ROOT, "src", "lib", "japac-startups", "research", "tokenisation.json")
    if not os.path.exists(p):
        return
    T = json.load(open(p, encoding="utf-8"))
    ws = wb.create_sheet("Tokenisation")
    put(ws, "A1", T["title"], H1)
    put(ws, "A2", T["method"], MUTED)
    langs = list(T["tokenizers"]["gemma4"]["langs"].keys())
    keys = ["gemma4", "gpt_o200k", "llama4", "qwen3", "deepseekv3", "kimik2", "mistral32", "sarvam105b", "exaone4"]
    keys = [k for k in keys if k in T["tokenizers"]]
    header(ws, 4, ["Tokens vs Gemini proxy (same text)"] + [T["tokenizers"][k]["label"] for k in keys])
    for i, lg in enumerate(langs, start=5):
        put(ws, f"A{i}", lg)
        base = T["tokenizers"]["gemma4"]["langs"][lg]["tokens"]
        for j, k in enumerate(keys):
            put(ws, f"{CL(j + 2)}{i}", T["tokenizers"][k]["langs"][lg]["tokens"] / base, fmt="0.00")
    r = 6 + len(langs)
    for c in T["caveats"]:
        put(ws, f"A{r}", c, MUTED); r += 1
    widths(ws, [24] + [16] * len(keys))


def main():
    local = "--local" in sys.argv
    out = next((a for a in sys.argv[1:] if a.endswith(".xlsx")), OUT if not local else OUT.replace(".xlsx", ".local.xlsx"))
    Pm = M.load_params(local=M.LOCAL if local else None)
    wb = Workbook()
    readme(wb, Pm)
    control(wb, Pm)
    assumptions(wb, Pm)
    regions(wb, Pm)
    nlast = named(wb, Pm)
    spans, named_first = [], []
    for si in range(3):
        f, l = calc(wb, Pm, si, nlast)
        spans.append((f, l))
        ws = wb[SC[si]]
        nf = next(r for r in range(f, l + 1) if str(ws[f"A{r}"].value).startswith("N|"))
        named_first.append(nf)
    summary(wb, Pm, spans)
    attribution(wb, Pm, spans)
    tiers_sheet(wb, spans)
    concentration_sheet(wb, Pm, spans, named_first)
    capacity_sheet(wb, Pm, spans)
    economics_sheet(wb, Pm, spans)
    tam_sheet(wb, Pm, spans)
    tokenisation_sheet(wb)
    sources_sheet(wb, Pm)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wb.save(out)
    print(out)


if __name__ == "__main__":
    main()
