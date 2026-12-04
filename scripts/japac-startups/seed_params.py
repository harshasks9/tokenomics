#!/usr/bin/env python3
"""Writes src/lib/japac-startups/model/params.json — the editable data layer for the model, workbook and (Stage D) microsite.

Every parameter carries Cons/Base/Aggr values, a unit, an evidence label (FACT / ESTIMATE / ASSUMPTION / INPUT),
a confidence, a source and a note. INPUT = Google-internal figure we do not have; the value is a placeholder.
Research files referenced as R:<file>#<id> live in src/lib/japac-startups/research/.
"""
from __future__ import annotations

import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "src", "lib", "japac-startups", "model", "params.json")
PARAMS: list[dict] = []


def p(key, entity, section, vals, unit, desc, label, conf, src, note="", key_assumption=False):
    if not isinstance(vals, (tuple, list)):
        vals = (vals, vals, vals)
    PARAMS.append({"key": key, "entity": entity, "section": section, "cons": vals[0], "base": vals[1], "aggr": vals[2], "unit": unit,
                   "desc": desc, "label": label, "conf": conf, "src": src, "note": note, "key_assumption": key_assumption})


# ============================================================ regions
REGIONS = [
    # id, name, layer, group, competitors, notes
    ("IN", "India", "core", "South Asia", "AWS (Activate, Bedrock), Azure/OpenAI, IndiaAI-subsidised GPU clouds (Yotta, E2E, Netweb, Sify), open-weight self-hosting", ""),
    ("KR", "Korea", "core", "North Asia", "AWS (SK axis, Twelve Labs), Anthropic/SKT, OpenAI/Kakao-Samsung, Naver Cloud, KT/Microsoft, government GPU leasing", ""),
    ("SG", "Singapore", "core", "SEA", "AWS, Azure/OpenAI, Alibaba Cloud international, Anthropic and OpenAI direct", "Regional billing hub: holds SEA holdcos"),
    ("ID", "Indonesia", "core", "SEA", "AWS (Jakarta), Alibaba, Azure (Indonesia region), Indosat/NVIDIA sovereign AI", ""),
    ("VN", "Vietnam", "core", "SEA", "AWS, local GPU clouds (FPT, Viettel, VNG), Alibaba", "Thin data"),
    ("PH", "Philippines", "core", "SEA", "AWS, Azure, US voice-AI vendors selling into BPOs", "Thin data"),
    ("TH", "Thailand", "core", "SEA", "AWS (Thailand region), Azure, Huawei, local telco clouds", "Thin data"),
    ("MY", "Malaysia", "core", "SEA", "AWS, Azure, YTL AI Cloud (NVIDIA), Alibaba", "Thin data"),
    ("AU", "Australia", "core", "AUNZ", "AWS (A$20B build-out), Azure/OpenAI, Anthropic and OpenAI Sydney, neoclouds", "High US-flip share"),
    ("NZ", "New Zealand", "core", "AUNZ", "AWS, Azure", "Thin data"),
    ("HK", "Hong Kong", "gcr", "GCR", "Alibaba Cloud, Azure, AWS, Huawei", "Gemini availability gated — see GCR brief"),
    ("TW", "Taiwan", "gcr", "GCR", "AWS, Azure, local (Chunghwa HiCloud), NVIDIA-partner GPU clouds", ""),
    ("CN-GG", "China-founded, going global (outside mainland)", "gcr", "GCR", "Alibaba Cloud intl, Tencent Cloud, Huawei Cloud, AWS, Chinese open-weight self-hosting", "Policy-gated layer"),
]

# ============================================================ global
G = "global"
p("target_rr", "*", G, 2000, "$m", "Target AI consumption run rate", "ASSUMPTION", "high", "Mandate", "Target date assumed exit FY2029 (user to confirm)", True)
p("baseline_rr", "*", G, 200, "$m", "Current JAPAC (ex-Japan) AI startup book run rate", "INPUT", "low", "Mandate ($200M)", "Split by region/component/cohort is a Google-internal input", True)
p("baseline_customers", "*", G, 2000, "count", "Paying AI-consumption customers in the current book", "INPUT", "low", "Placeholder", "Replace with actual count", True)
p("base_top20_share", "*", G, 0.5, "%", "Share of current book in top-20 accounts", "INPUT", "low", "Placeholder", "Mandate asks for top-20 concentration; placeholder", True)
p("price_change", "*", G, (-0.30, -0.20, -0.10), "%/yr", "Blended effective $/token paid by startups, change per year", "ESTIMATE", "medium",
  "R:global (Epoch fixed-capability −47%/qtr; frontier list prices flat-to-up in 2026)", "Mix shifts to frontier models offset fixed-capability deflation", True)
p("elasticity", "*", G, (1.0, 1.3, 1.6), "x", "Volume elasticity to price (constant elasticity)", "ESTIMATE", "medium",
  "R:global volume_elasticity_to_price (OpenRouter 2026 ~2.2 full-year, 1.2 Q4 QTD; Bain 2025 ~2.5)", "Base set below the 1.5 central estimate because quarterly elasticity fell through 2026. Revenue factor per year = (1+p)^(1−e)", True)
p("spend_drift", "*", G, (0.15, 0.30, 0.45), "%/yr", "AI-intensity drift: same-stage company spends more each year before price effects", "ESTIMATE", "low", "R:global", "")
for c, v, n in (("a", (0.50, 0.55, 0.60), "First-party Gemini"), ("b", (0.20, 0.25, 0.30), "Partner models (MaaS)"), ("c", (0.35, 0.40, 0.45), "Accelerators"), ("d", (0.55, 0.60, 0.65), "AI-attributable infra")):
    p(f"gm_{c}", "*", G, v, "%", f"Gross margin — {n}", "ASSUMPTION", "low", "Not disclosed by Google", "Placeholder for Finance")
p("credit_cogs", "*", G, 0.35, "%", "Cost to Google of $1 of credits consumed", "ASSUMPTION", "low", "Placeholder", "")
p("usd_per_chip_hour", "*", G, (4.0, 5.0, 6.0), "$/chip-hr", "Blended revenue per accelerator chip-hour (GPU/TPU mix, after commitments)", "ESTIMATE", "medium",
  "R:global (Trillium $2.70 on-demand/$1.22 3-yr; Ironwood $12.00/$5.40; hyperscaler H100 $7.20; B200 ~$14.3)", "")
p("utilisation", "*", G, 0.7, "%", "Average utilisation of contracted accelerators", "ASSUMPTION", "medium", "", "")
p("in_region_share", "*", G, 0.4, "%", "Share of accelerator demand that must be served in-country (residency/latency)", "ASSUMPTION", "low", "", "")
p("lognormal_sigma", "*", G, 1.3, "x", "Spread of customer spend around cohort mean (new logos)", "ASSUMPTION", "medium", "Power-law shape", "")
p("c1_sigma", "*", G, 1.8, "x", "Spread of customer spend in the existing book", "ASSUMPTION", "low", "", "Calibrate to top-20 share when actuals arrive")
p("c7_relative_win", "*", G, (0.4, 0.6, 0.8), "x", "Propensity of region-founded, US-billed companies to choose Google vs in-region peers", "ASSUMPTION", "low", "", "US-billed companies are covered by NA teams")

# ============================================================ cohorts
C = "cohorts"
# C1
p("churn", "C1", C, (0.12, 0.08, 0.05), "%/yr", "C1 dollar churn (logo loss, failure, switch-away)", "ESTIMATE", "low", "R:global (startup failure rates)", "")
p("usage_growth", "C1", C, (0.35, 0.55, 0.80), "%/yr", "C1 organic usage growth of retained customers", "ESTIMATE", "low", "R:global", "", True)
p("grad_rate", "C1", C, (0.15, 0.10, 0.05), "%/yr", "Share of C1 dollars crossing the strategic threshold each year", "ASSUMPTION", "low", "", "Only bites if Control retain = 0")
for c, v in zip("abcd", (0.35, 0.10, 0.35, 0.20)):
    p(f"mix_{c}", "C1", C, v, "%", f"C1 component mix ({c})", "INPUT", "low", "Placeholder", "")
# C2
p("disp_rate", "C2", C, (0.01, 0.025, 0.05), "%/yr", "Share of competitor-hosted AI spend in Series B+ companies migrated to Google per year", "ASSUMPTION", "low", "", "", True)
p("usage_growth", "C2", C, (0.4, 0.5, 0.6), "%/yr", "Growth of displaced workloads", "ESTIMATE", "low", "", "")
p("fail", "C2", C, 0.10, "%/yr", "Failure/churn of displaced workloads", "ESTIMATE", "low", "", "")
p("cac_per_usd_m", "C2", C, (0.35, 0.25, 0.20), "$m per $m", "Acquisition cost per $1M of displaced run rate (CE/FDE migration + credits)", "ASSUMPTION", "low", "", "")
for c, v in zip("abcd", (0.35, 0.25, 0.25, 0.15)):
    p(f"mix_{c}", "C2", C, v, "%", f"C2 component mix ({c})", "ASSUMPTION", "low", "", "")
# C4 scaleups
p("spend_T0_k", "C4", C, (1800, 2500, 3200), "$k/yr", "Typical Series B–D AI spend, all providers, US price level", "ESTIMATE", "low", "R:korea avg_ai_spend_per_startup_by_stage; R:global", "", True)
p("decision_rate", "C4", C, (0.2, 0.3, 0.4), "%/yr", "Share of existing B–D stock making a new primary AI platform decision each year", "ASSUMPTION", "low", "", "")
p("reach", "C4", C, (0.6, 0.75, 0.9), "%", "Share of B–D decisions Google engages", "ASSUMPTION", "medium", "", "")
p("win", "C4", C, (0.15, 0.22, 0.30), "%", "Win rate on engaged B–D decisions", "ESTIMATE", "low", "R:korea cloud/model share signals", "", True)
p("wallet", "C4", C, (0.5, 0.6, 0.7), "%", "Google share of a won scaleup's AI spend", "ASSUMPTION", "low", "", "")
p("usage_growth", "C4", C, (0.6, 0.9, 1.2), "%/yr", "Within-company AI spend growth (business drivers)", "ESTIMATE", "low", "R:global", "")
p("fail", "C4", C, (0.08, 0.06, 0.05), "%/yr", "Annual failure of B–D companies", "ESTIMATE", "medium", "R:global", "")
p("lag_m", "C4", C, (4, 3, 2), "months", "Time from win to meaningful paid consumption", "ESTIMATE", "low", "", "")
for i, v in enumerate(((0.3, 0.4, 0.5), (0.6, 0.7, 0.8), (0.9, 1.0, 1.0)), start=1):
    p(f"ramp{i}", "C4", C, v, "%", f"Ramp — year {i} of production (share of mature spend)", "ASSUMPTION", "low", "", "")
p("credit1", "C4", C, (0.25, 0.20, 0.15), "%", "Share of year-1 consumption funded by credits (not revenue)", "ASSUMPTION", "low", "", "")
p("credit2", "C4", C, (0.10, 0.05, 0.03), "%", "Share of year-2 consumption funded by credits", "ASSUMPTION", "low", "", "")
p("concession", "C4", C, (0.15, 0.12, 0.10), "%", "Discounts/concessions vs list", "ASSUMPTION", "low", "", "")
p("cac_k", "C4", C, (120, 100, 80), "$k/win", "Seller + CE time per won scaleup", "ASSUMPTION", "low", "", "")
p("credits_k", "C4", C, 150, "$k/win", "Credits granted per won scaleup (list)", "ASSUMPTION", "low", "R:global programs", "")
for c, v in zip("abcd", (0.40, 0.20, 0.20, 0.20)):
    p(f"mix_{c}", "C4", C, v, "%", f"C4 component mix ({c})", "ASSUMPTION", "low", "", "")
# C5 emerging
p("spend_T0_k", "C5", C, (150, 250, 350), "$k/yr", "Typical pre-seed–Series A AI spend, all providers, US price level", "ESTIMATE", "low", "R:india avg_ai_spend_per_startup_by_stage; R:korea; R:global", "India seed/A $0.12M/$0.7M and Korea $0.05M/$0.3M at local price levels imply ~$0.25–0.5M at US level", True)
p("decision_rate", "C5", C, (0.3, 0.4, 0.5), "%/yr", "Share of existing seed–A stock making a new AI platform decision each year", "ASSUMPTION", "low", "", "")
p("reach", "C5", C, (0.25, 0.4, 0.6), "%", "Share of seed–A decisions Google engages (mostly low-touch/digital)", "ASSUMPTION", "low", "", "")
p("win", "C5", C, (0.15, 0.22, 0.30), "%", "Win rate on engaged seed–A decisions", "ESTIMATE", "low", "", "", True)
p("wallet", "C5", C, (0.6, 0.7, 0.8), "%", "Google share of a won emerging company's AI spend", "ASSUMPTION", "low", "", "")
p("usage_growth", "C5", C, (0.8, 1.2, 1.6), "%/yr", "Within-company AI spend growth", "ESTIMATE", "low", "", "")
p("fail", "C5", C, (0.25, 0.20, 0.15), "%/yr", "Annual failure of seed–A companies", "ESTIMATE", "medium", "R:global", "")
p("lag_m", "C5", C, (9, 6, 4), "months", "Time from win to meaningful paid consumption", "ESTIMATE", "low", "", "")
for i, v in enumerate(((0.2, 0.3, 0.4), (0.5, 0.6, 0.7), (0.8, 1.0, 1.0)), start=1):
    p(f"ramp{i}", "C5", C, v, "%", f"Ramp — year {i} of production", "ASSUMPTION", "low", "", "")
p("credit1", "C5", C, (0.7, 0.6, 0.5), "%", "Share of year-1 consumption funded by credits", "ASSUMPTION", "low", "", "")
p("credit2", "C5", C, (0.35, 0.25, 0.15), "%", "Share of year-2 consumption funded by credits", "ASSUMPTION", "low", "", "")
p("concession", "C5", C, 0.05, "%", "Discounts vs list", "ASSUMPTION", "low", "", "")
p("cac_k", "C5", C, (8, 6, 4), "$k/win", "Low-touch acquisition cost per win", "ASSUMPTION", "low", "", "")
p("credits_k", "C5", C, (60, 50, 40), "$k/win", "Credits granted per win (list)", "ASSUMPTION", "low", "R:global programs", "")
for c, v in zip("abcd", (0.55, 0.25, 0.05, 0.15)):
    p(f"mix_{c}", "C5", C, v, "%", f"C5 component mix ({c})", "ASSUMPTION", "low", "", "")
# C3u unidentified breakouts
p("p_breakout", "C3u", C, (0.004, 0.008, 0.015), "%", "Share of funded seed–B AI startups reaching ≥$10M AI spend by FY2029", "ESTIMATE", "low", "Power-law outcomes", "", True)
p("spend29", "C3u", C, (15, 20, 25), "$m/yr", "FY2029 AI spend of a breakout (US price level)", "ESTIMATE", "low", "", "")
p("p_google", "C3u", C, (0.15, 0.25, 0.35), "%", "P(Google wins primary share of an unidentified breakout)", "ASSUMPTION", "low", "", "", True)
p("wallet", "C3u", C, (0.5, 0.6, 0.7), "%", "Google wallet share when won", "ASSUMPTION", "low", "", "")
for i, v in enumerate(((0.05, 0.1, 0.15), (0.3, 0.4, 0.5), (1.0, 1.0, 1.0)), start=1):
    p(f"timing{i}", "C3u", C, v, "%", f"Share of FY2029 value present at exit of year {i}", "ASSUMPTION", "low", "", "")
p("cac_k", "C3u", C, 1500, "$k/win", "FDE/CE/exec cost per breakout won (spread over 3 years)", "ASSUMPTION", "low", "", "")
for c, v in zip("abcd", (0.35, 0.25, 0.25, 0.15)):
    p(f"mix_{c}", "C3u", C, v, "%", f"C3 unidentified component mix ({c})", "ASSUMPTION", "low", "", "")
# Named cohorts timing and cost
for k, cac in (("C3", 1500), ("C6", 1000), ("C7", 1000), ("C8", 1500)):
    for i, v in enumerate(((0.25, 0.35, 0.45), (0.55, 0.70, 0.80), (0.9, 1.0, 1.0)), start=1):
        p(f"timing{i}", k, C, v, "%", f"{k} named: share of FY2029 win probability realised by exit of year {i}", "ASSUMPTION", "low", "", "")
    p("cac_k", k, C, cac, "$k/win", f"{k} named: FDE/CE/exec cost per expected win (spread over 3 years)", "ASSUMPTION", "low", "", "")
# C8u
p("p_google", "C8u", C, (0.08, 0.15, 0.25), "%", "P(Google wins an unnamed going-global company)", "ASSUMPTION", "low", "R:gcr", "")
p("wallet", "C8u", C, (0.4, 0.5, 0.6), "%", "Wallet share when won", "ASSUMPTION", "low", "", "")
for i, v in enumerate(((0.2, 0.3, 0.4), (0.5, 0.65, 0.75), (1.0, 1.0, 1.0)), start=1):
    p(f"timing{i}", "C8u", C, v, "%", f"C8 allowance timing year {i}", "ASSUMPTION", "low", "", "")
p("cac_k", "C8u", C, 800, "$k/win", "Cost per won going-global company", "ASSUMPTION", "low", "", "")
for c, v in zip("abcd", (0.35, 0.15, 0.30, 0.20)):
    p(f"mix_{c}", "C8u", C, v, "%", f"C8 allowance component mix ({c})", "ASSUMPTION", "low", "", "")

# ============================================================ regions (from the Stage A research briefs)
RP = "regions"
S3 = lambda lo, mid, hi: (lo, mid, hi)  # noqa: E731  cons, base, aggr
# Each entry: key -> (value or (cons, base, aggr), label, confidence, source, note)
REG = {
    "IN": {
        "price_level": (S3(0.35, 0.45, 0.55), "ESTIMATE", "low", "R:india IN-008, wtp_index_vs_us", "Seed/A rounds ~0.4–0.5x US (avg seed $1.4M, A $8.4M); consumer AI realises ~0.2x US"),
        "lang_share": (0.25, "ASSUMPTION", "low", "", "B2B startup traffic is mostly English; Indic share rising with voice"),
        "lang_premium": (1.38, "FACT", "medium", "R:tokenisation (FLORES-200, Gemma 4 tokenizer)", "Weighted Hindi 1.31, Marathi 1.40, Bengali 1.21, Tamil 1.47, Telugu 1.78 vs English"),
        "elig": (0.95, "ASSUMPTION", "low", "R:india gemini_models_with_india_residency", "Only Gemini 3.5 Flash/Flash-Lite and 2.5 Flash process in India; no Gemini 4 or Claude in Mumbai; RBI payment-data localisation"),
        "win_mod": (S3(0.9, 1.0, 1.1), "ESTIMATE", "low", "R:india model_share_signal_startups", "Gemini leads IndicParam (58% vs 45%); Claude leads app builders (Emergent, Rocket)"),
        "reach_mod": (1.0, "ASSUMPTION", "low", "", "In-country Google startup team and accelerator"),
        "pop_seedA_stock": (S3(190, 340, 480), "ESTIMATE", "low", "R:india ai_startups_funded_24m_seed/A", "Narrow AI-native count 192 (Tracxn/Inc42) x1.0/1.8/2.5 to match the broader 'AI in product' definition used for KR and AU"),
        "pop_seedA_new": (S3(95, 170, 240), "ESTIMATE", "low", "R:india", "Half the 24-month stock"),
        "pop_B_stock": (S3(25, 45, 65), "ESTIMATE", "low", "R:india ai_startups_funded_24m_B/Cplus, ai_startups_arr_gt_10m", "21 Series B+ AI companies (24 months) plus older AI-first companies billing in India"),
        "pop_B_new": (S3(12, 22, 32), "ESTIMATE", "low", "R:india", ""),
        "pop_growth": (S3(0.0, 0.10, 0.20), "ESTIMATE", "low", "R:india IN-002, IN-004", "Inc42 deals up (57 vs 30 in H1); Tracxn rounds down (87 vs 149 in 9M)"),
        "outside_share": (0.55, "ESTIMATE", "medium", "R:india us_legal_hq_share_top_ai_startups", "58% of top Indian-founded AI startups have a US legal entity (79% at the app layer); Emergent alone ~$40–60M/yr inference, US-billed"),
        "eng_share": (0.8, "ESTIMATE", "low", "R:india", "US-HQ Indian-founded companies mostly keep engineering in India"),
        "base_share": (0.28, "INPUT", "low", "Placeholder", "Google-internal"),
    },
    "KR": {
        "price_level": (S3(0.45, 0.55, 0.70), "ESTIMATE", "low", "R:korea wtp_index_vs_us", "GDP/capita ratio x paid-consumer uplift x B2B discount"),
        "lang_share": (0.6, "ASSUMPTION", "low", "", "Korean-language products dominate the domestic market"),
        "lang_premium": (1.37, "FACT", "medium", "R:tokenisation", "Korean, Gemma 4 tokenizer vs English"),
        "elig": (0.9, "ASSUMPTION", "low", "R:korea", "CSAP public-sector gating; Seoul residency covers only Gemini 2.5 Flash"),
        "win_mod": (S3(0.6, 0.7, 0.8), "ESTIMATE", "low", "R:korea cloud_share_signal_startups, model_share_signal_startups", "Cloud signal AWS 0.55 vs GCP 0.12; model signal Gemini 0.15 vs OpenAI 0.35, Anthropic 0.30"),
        "reach_mod": (0.9, "ESTIMATE", "low", "R:korea", "No Google VC co-programme; Anthropic opened Seoul (Jun 2026) with VC events"),
        "pop_seedA_stock": (S3(240, 315, 400), "ESTIMATE", "low", "R:korea ai_startups_funded_24m_seed/A (re-based at Stage A review)",
                            "~2,250 deals x AI share of deals 18% / 23.6% / 30% (base = AI's measured share of 2025 funding; the research's 30–40% deal share exceeded it although the top three take 55.8% of AI funding) / 1.15 deals per company x 68% seed–A"),
        "pop_seedA_new": (S3(120, 155, 200), "ESTIMATE", "low", "R:korea", "Half the 24-month stock"),
        "pop_B_stock": (S3(95, 125, 160), "ESTIMATE", "low", "R:korea ai_startups_funded_24m_B/Cplus (re-based at Stage A review)",
                        "Same base x 32% B/C+ (H1-26 stage mix), less ~15% chip and sovereign-model builders, which supply or compete for compute rather than buy it"),
        "pop_B_new": (S3(48, 62, 80), "ESTIMATE", "low", "R:korea", "Half the 24-month stock"),
        "pop_growth": (S3(0.0, 0.05, 0.10), "ESTIMATE", "low", "R:korea", "Deal count flat; AI share of deals rising"),
        "outside_share": (0.15, "ESTIMATE", "low", "R:korea us_legal_hq_share_top_ai_startups", "4 of 31 listed companies US-HQ (Twelve Labs, Moloco, Sendbird, Bonai)"),
        "eng_share": (0.7, "ESTIMATE", "low", "R:korea", ""),
        "base_share": (0.14, "INPUT", "low", "Placeholder", "Google-internal"),
    },
    "SG": {
        "price_level": (S3(0.75, 0.90, 1.0), "ASSUMPTION", "low", "R:sea-a wtp_index_vs_us", "High-income market; near-US price realisation"),
        "lang_share": (0.15, "ASSUMPTION", "low", "", "SG-billed holdcos carry Indonesian/Vietnamese/Malay traffic"),
        "lang_premium": (1.15, "ESTIMATE", "medium", "R:tokenisation", "Blend of English, Indonesian (1.15), Malay (1.22), Vietnamese (1.37)"),
        "elig": (1.0, "ASSUMPTION", "medium", "R:sea-a", "Singapore is the only SEA region serving Gemini and partner models in-region"),
        "win_mod": (1.0, "ESTIMATE", "low", "R:sea-a", "Gemini leads SEA-HELM for Indonesian and Malay; SEA-LION v5 moved to Qwen"),
        "reach_mod": (1.0, "ASSUMPTION", "low", "", ""),
        "pop_seedA_stock": (S3(85, 110, 140), "ESTIMATE", "low", "R:sea-a ai_startups_funded_24m_seed/A", "~775 SEA rounds x SG share 0.67 x AI share 0.30–0.45"),
        "pop_seedA_new": (S3(42, 55, 70), "ESTIMATE", "low", "R:sea-a", ""),
        "pop_B_stock": (S3(16, 25, 37), "ESTIMATE", "low", "R:sea-a", ""),
        "pop_B_new": (S3(8, 12, 18), "ESTIMATE", "low", "R:sea-a", ""),
        "pop_growth": (0.05, "ASSUMPTION", "low", "R:sea-a", "Seed funding thin ($270M SEA in 9M-2026)"),
        "outside_share": (0.2, "ASSUMPTION", "low", "", "SG-founded US flips"),
        "eng_share": (0.5, "ASSUMPTION", "low", "", ""),
        "base_share": (0.22, "INPUT", "low", "Placeholder", "Google-internal. SG is the SEA billing hub (~65% of SEA startup AI cloud spend, R:sea-a)"),
    },
    "ID": {
        "price_level": (S3(0.20, 0.25, 0.35), "ESTIMATE", "medium", "R:sea-a wtp_index_vs_us", "ChatGPT Go and Google AI Plus at Rp75,000 (~$4.50) vs $20"),
        "lang_share": (0.5, "ASSUMPTION", "low", "", ""),
        "lang_premium": (1.15, "FACT", "medium", "R:tokenisation", "Indonesian"),
        "elig": (0.95, "ASSUMPTION", "low", "R:sea-a", "OJK/BI residency for financial services; no in-country Gemini"),
        "win_mod": (0.9, "ESTIMATE", "low", "R:sea-a", "Jakarta has G4 GPUs only; Sahabat-AI moving to NVIDIA models"),
        "reach_mod": (0.7, "ASSUMPTION", "low", "", ""),
        "pop_seedA_stock": (S3(5, 11, 21), "ESTIMATE", "low", "R:sea-a", "Documented AI rounds x2–3 for undisclosed; Indonesian-founded companies HQ'd in SG are counted in SG"),
        "pop_seedA_new": (S3(3, 6, 10), "ESTIMATE", "low", "R:sea-a", ""),
        "pop_B_stock": (S3(0.5, 1, 3), "ESTIMATE", "low", "R:sea-a", ""),
        "pop_B_new": (S3(0.25, 0.5, 1.5), "ESTIMATE", "low", "R:sea-a", ""),
        "pop_growth": (0.05, "ASSUMPTION", "low", "", ""),
        "outside_share": (0.1, "ASSUMPTION", "low", "", "Billing via SG stays in JAPAC"),
        "eng_share": (0.8, "ASSUMPTION", "low", "", ""),
        "base_share": (0.04, "INPUT", "low", "Placeholder", "Google-internal"),
    },
    "VN": {
        "price_level": (S3(0.20, 0.25, 0.35), "ESTIMATE", "low", "R:sea-b wtp_index_vs_us", ""),
        "lang_share": (0.8, "FACT", "high", "R:sea-b local_language_share_ai_conversations (e-Conomy SEA 2026)", ""),
        "lang_premium": (1.37, "FACT", "medium", "R:tokenisation", "Vietnamese"),
        "elig": (0.85, "ESTIMATE", "low", "R:sea-b", "AI Law (in force 2026-03-01): 'important' AI in essential sectors must run on national AI infrastructure"),
        "win_mod": (0.7, "ESTIMATE", "low", "R:sea-b", "No Google region; FPT/Viettel/VNG NVIDIA clouds favoured"),
        "reach_mod": (0.5, "ASSUMPTION", "low", "", ""),
        "pop_seedA_stock": (S3(30, 37, 44), "ESTIMATE", "low", "R:sea-b", "23 AI deals in 2025 (FACT) + 15–30 in 2026"),
        "pop_seedA_new": (S3(15, 19, 24), "ESTIMATE", "low", "R:sea-b", ""),
        "pop_B_stock": (S3(0.5, 1, 3), "ESTIMATE", "low", "R:sea-b", ""),
        "pop_B_new": (S3(0.3, 0.5, 1.5), "ESTIMATE", "low", "R:sea-b", ""),
        "pop_growth": (S3(0.10, 0.20, 0.30), "ESTIMATE", "low", "R:sea-b", "AI deals 12 → 13 → 23 (2023–25)"),
        "outside_share": (0.15, "ASSUMPTION", "low", "", ""),
        "eng_share": (0.9, "ASSUMPTION", "low", "", ""),
        "base_share": (0.02, "INPUT", "low", "Placeholder", "Google-internal"),
    },
    "PH": {
        "price_level": (S3(0.10, 0.15, 0.25), "ESTIMATE", "low", "R:sea-b wtp_index_vs_us", ""),
        "lang_share": (0.21, "FACT", "high", "R:sea-b (e-Conomy SEA 2026)", ""),
        "lang_premium": (1.83, "FACT", "medium", "R:tokenisation", "Tagalog; note o200k is 8% cheaper than Gemma for Tagalog"),
        "elig": (1.0, "ASSUMPTION", "low", "", ""),
        "win_mod": (0.9, "ESTIMATE", "low", "R:sea-b", "Support prompts ~3x SEA average on Gemini; Thinking Machines is an OpenAI partner"),
        "reach_mod": (0.5, "ASSUMPTION", "low", "", "No hyperscaler region in PH"),
        "pop_seedA_stock": (S3(7, 12, 17), "ESTIMATE", "low", "R:sea-b", ""),
        "pop_seedA_new": (S3(3.5, 6, 8.5), "ESTIMATE", "low", "R:sea-b", ""),
        "pop_B_stock": (S3(0, 0.5, 1), "ESTIMATE", "low", "R:sea-b", ""),
        "pop_B_new": (S3(0, 0.25, 0.5), "ESTIMATE", "low", "R:sea-b", ""),
        "pop_growth": (0.05, "ASSUMPTION", "low", "", ""),
        "outside_share": (0.2, "ASSUMPTION", "low", "", ""),
        "eng_share": (0.8, "ASSUMPTION", "low", "", ""),
        "base_share": (0.01, "INPUT", "low", "Placeholder", "Google-internal. BPO voice AI ($50–500M by FY2029, R:sea-b) mostly bills to BPO HQs and US vendors — not in this book"),
    },
    "TH": {
        "price_level": (S3(0.15, 0.25, 0.40), "ESTIMATE", "low", "R:sea-b wtp_index_vs_us", ""),
        "lang_share": (0.78, "FACT", "high", "R:sea-b (e-Conomy SEA 2026)", ""),
        "lang_premium": (1.61, "FACT", "medium", "R:tokenisation", "Thai"),
        "elig": (0.9, "ESTIMATE", "low", "R:sea-b", "Bangkok region live but Gemini not served in-country (BoT bank workloads)"),
        "win_mod": (1.0, "ESTIMATE", "low", "R:sea-b", "Gemini leads SEA-HELM Thai; Typhoon built on Gemma"),
        "reach_mod": (0.7, "ASSUMPTION", "low", "", ""),
        "pop_seedA_stock": (S3(8, 13, 18), "ESTIMATE", "low", "R:sea-b", ""),
        "pop_seedA_new": (S3(4, 6.5, 9), "ESTIMATE", "low", "R:sea-b", ""),
        "pop_B_stock": (S3(1, 1, 2), "ESTIMATE", "low", "R:sea-b", ""),
        "pop_B_new": (S3(0.3, 0.5, 1), "ESTIMATE", "low", "R:sea-b", ""),
        "pop_growth": (0.05, "ASSUMPTION", "low", "", ""),
        "outside_share": (0.05, "ASSUMPTION", "low", "", ""),
        "eng_share": (0.8, "ASSUMPTION", "low", "", ""),
        "base_share": (0.02, "INPUT", "low", "Placeholder", "Google-internal"),
    },
    "MY": {
        "price_level": (S3(0.20, 0.30, 0.40), "ASSUMPTION", "low", "R:sea-a wtp_index_vs_us", ""),
        "lang_share": (0.3, "ASSUMPTION", "low", "", ""),
        "lang_premium": (1.22, "FACT", "medium", "R:tokenisation", "Malay"),
        "elig": (1.0, "ASSUMPTION", "low", "", ""),
        "win_mod": (0.8, "ESTIMATE", "low", "R:sea-a", "No Google Malaysia region (AWS and Azure live); ILMU on NVIDIA via YTL"),
        "reach_mod": (0.6, "ASSUMPTION", "low", "", ""),
        "pop_seedA_stock": (S3(4, 9, 17), "ESTIMATE", "low", "R:sea-a", "Malaysian AI rounds skew to chips/hardware"),
        "pop_seedA_new": (S3(2, 4.5, 8), "ESTIMATE", "low", "R:sea-a", ""),
        "pop_B_stock": (S3(1, 1, 3), "ESTIMATE", "low", "R:sea-a", ""),
        "pop_B_new": (S3(0.5, 0.5, 1.5), "ESTIMATE", "low", "R:sea-a", ""),
        "pop_growth": (0.05, "ASSUMPTION", "low", "", ""),
        "outside_share": (0.1, "ASSUMPTION", "low", "", ""),
        "eng_share": (0.7, "ASSUMPTION", "low", "", ""),
        "base_share": (0.02, "INPUT", "low", "Placeholder", "Google-internal"),
    },
    "AU": {
        "price_level": (S3(0.60, 0.70, 0.85), "ESTIMATE", "low", "R:aunz wtp_index_vs_us", "Series A A$15–18.6M (~US$10–13M); talent 50–70% of US"),
        "lang_share": (0.0, "FACT", "high", "", "English"),
        "lang_premium": (1.0, "FACT", "high", "", ""),
        "elig": (0.9, "ESTIMATE", "medium", "R:aunz", "Sydney in-country processing covers only Gemini 3.5 Flash, 2.5 Flash and embeddings; health and government need in-country"),
        "win_mod": (S3(0.7, 0.8, 0.9), "ESTIMATE", "low", "R:aunz cloud_share_signal_startups", "OpenAI holds the VC channel (Blackbird, Square Peg, AirTree); Bedrock keeps Claude in Australia"),
        "reach_mod": (1.0, "ASSUMPTION", "low", "", ""),
        "pop_seedA_stock": (S3(205, 270, 345), "ESTIMATE", "low", "R:aunz ai_startups_funded_24m_seed/A", "~410 AI-tagged deals / 1.15"),
        "pop_seedA_new": (S3(100, 135, 170), "ESTIMATE", "low", "R:aunz", ""),
        "pop_B_stock": (S3(45, 70, 95), "ESTIMATE", "low", "R:aunz ai_startups_funded_24m_B/Cplus", ""),
        "pop_B_new": (S3(22, 35, 48), "ESTIMATE", "low", "R:aunz", ""),
        "pop_growth": (S3(0.0, 0.03, 0.08), "ESTIMATE", "low", "R:aunz", "Deal count down 17% in 2025; AI share rising (81% of Q2-26 seed rounds)"),
        "outside_share": (0.3, "ESTIMATE", "low", "R:aunz us_legal_hq_share_top_ai_startups", "Blackbird ~25% of portfolio US-HQ; Relevance AI, Ivo in SF"),
        "eng_share": (0.6, "ESTIMATE", "low", "R:aunz", ""),
        "base_share": (0.16, "INPUT", "low", "Placeholder", "Google-internal"),
    },
    "NZ": {
        "price_level": (S3(0.50, 0.65, 0.80), "ESTIMATE", "low", "R:aunz wtp_index_vs_us", ""),
        "lang_share": (0.0, "FACT", "high", "", "English"),
        "lang_premium": (1.0, "FACT", "high", "", ""),
        "elig": (1.0, "ASSUMPTION", "low", "", ""),
        "win_mod": (0.7, "ESTIMATE", "low", "R:aunz", "AWS Auckland live; Google NZ region announced 2022, launch not confirmed"),
        "reach_mod": (0.5, "ASSUMPTION", "low", "", ""),
        "pop_seedA_stock": (S3(10, 18, 33), "ESTIMATE", "low", "R:aunz", "7 AI deals in H2-2025 (NZGCP; excludes offshore-led rounds)"),
        "pop_seedA_new": (S3(5, 9, 16), "ESTIMATE", "low", "R:aunz", ""),
        "pop_B_stock": (S3(1, 2, 5), "ESTIMATE", "low", "R:aunz", ""),
        "pop_B_new": (S3(0.5, 1, 2.5), "ESTIMATE", "low", "R:aunz", ""),
        "pop_growth": (0.03, "ASSUMPTION", "low", "", ""),
        "outside_share": (0.3, "ESTIMATE", "low", "R:aunz", ""),
        "eng_share": (0.5, "ASSUMPTION", "low", "", ""),
        "base_share": (0.01, "INPUT", "low", "Placeholder", "Google-internal"),
    },
    "HK": {
        "price_level": (S3(0.50, 0.70, 0.90), "ASSUMPTION", "low", "R:gcr wtp_index_vs_us", ""),
        "lang_share": (0.4, "ASSUMPTION", "low", "", "Cantonese / Traditional Chinese"),
        "lang_premium": (1.12, "FACT", "medium", "R:tokenisation", "Traditional Chinese"),
        "elig": (1.0, "ESTIMATE", "medium", "R:gcr", "Eligibility handled by the GCR layers: Claude always excluded (L0); Gemini on Agent Platform probably sellable (L3 tests the downside)"),
        "win_mod": (0.8, "ESTIMATE", "low", "R:gcr", "Chinese open models are the default; Claude/OpenAI unavailable"),
        "reach_mod": (0.7, "ASSUMPTION", "low", "", ""),
        "pop_seedA_stock": (S3(40, 60, 90), "ESTIMATE", "low", "R:gcr ai_startup_count_by_tier", "Tracxn: 75 funded AI companies, 257 AI companies"),
        "pop_seedA_new": (S3(20, 30, 45), "ESTIMATE", "low", "R:gcr", ""),
        "pop_B_stock": (S3(3, 6, 10), "ESTIMATE", "low", "R:gcr", ""),
        "pop_B_new": (S3(1.5, 3, 5), "ESTIMATE", "low", "R:gcr", ""),
        "pop_growth": (0.03, "ASSUMPTION", "low", "", ""),
        "outside_share": (0.15, "ASSUMPTION", "low", "", ""),
        "eng_share": (0.6, "ASSUMPTION", "low", "", ""),
        "base_share": (0.03, "INPUT", "low", "Placeholder", "Google-internal"),
        "prc_share": (0.40, "ESTIMATE", "low", "R:gcr sizing (L1 haircut)", "Share of HK AI spend at PRC-controlled firms"),
        "ts_share": (0.20, "ESTIMATE", "low", "R:gcr sizing (L2 haircut)", "Share in trust-and-safety-restricted verticals"),
    },
    "TW": {
        "price_level": (S3(0.40, 0.60, 0.80), "ASSUMPTION", "low", "R:gcr wtp_index_vs_us", ""),
        "lang_share": (0.6, "ASSUMPTION", "low", "", ""),
        "lang_premium": (1.12, "FACT", "medium", "R:tokenisation", "Traditional Chinese"),
        "elig": (1.0, "FACT", "high", "R:gcr", "All four components sellable; no licence needed"),
        "win_mod": (1.0, "ESTIMATE", "low", "R:gcr", "PRC models banned in government; but Bedrock live in Taipei and no in-region Gemini"),
        "reach_mod": (0.8, "ASSUMPTION", "low", "", ""),
        "pop_seedA_stock": (S3(80, 120, 160), "ESTIMATE", "low", "R:gcr", "Findit: 75 early-stage AI deals in 2024"),
        "pop_seedA_new": (S3(40, 60, 80), "ESTIMATE", "low", "R:gcr", ""),
        "pop_B_stock": (S3(5, 8, 12), "ESTIMATE", "low", "R:gcr", ""),
        "pop_B_new": (S3(2.5, 4, 6), "ESTIMATE", "low", "R:gcr", ""),
        "pop_growth": (0.05, "ASSUMPTION", "low", "", ""),
        "outside_share": (0.2, "ASSUMPTION", "low", "", ""),
        "eng_share": (0.8, "ASSUMPTION", "low", "", ""),
        "base_share": (0.04, "INPUT", "low", "Placeholder", "Google-internal"),
        "prc_share": (0.03, "ESTIMATE", "low", "R:gcr sizing", ""),
        "ts_share": (0.07, "ESTIMATE", "low", "R:gcr sizing", ""),
    },
    "CN-GG": {
        "price_level": (S3(0.40, 0.55, 0.80), "ASSUMPTION", "low", "R:gcr wtp_index_vs_us", "Unused for population lines (CN-GG is named + allowance only)"),
        "lang_share": (0.3, "ASSUMPTION", "low", "", ""),
        "lang_premium": (1.08, "FACT", "medium", "R:tokenisation", "Simplified Chinese"),
        "elig": (1.0, "ESTIMATE", "low", "R:gcr", "Handled by the GCR layers"),
        "win_mod": (0.6, "ASSUMPTION", "low", "", ""),
        "reach_mod": (0.0, "ASSUMPTION", "high", "", "No population lines"),
        **{k: (0, "ASSUMPTION", "high", "", "Named + allowance only") for k in ("pop_seedA_stock", "pop_seedA_new", "pop_B_stock", "pop_B_new", "pop_growth", "outside_share", "eng_share")},
        "base_share": (0.01, "INPUT", "low", "Placeholder", "Google-internal"),
        "prc_share": (S3(0.65, 0.45, 0.30), "ESTIMATE", "low", "R:gcr prc_controlled_share_going_global_spend", "Largest spenders (Genspark, Plaud, HeyGen) are US-HQ'd"),
        "ts_share": (0.20, "ESTIMATE", "low", "R:gcr sizing", ""),
    },
}
DESC = {
    "price_level": ("x", "Spend level vs US for the same company stage (willingness to pay / price realisation)"),
    "lang_share": ("%", "Share of model traffic in the local language"),
    "lang_premium": ("x", "Gemini-tokenizer tokens vs English for the same content (measured, FLORES-200)"),
    "elig": ("%", "Legal/product eligibility of the region's demand for Google AI (outside the GCR layers)"),
    "win_mod": ("x", "Competitive modifier on win rates vs JAPAC average"),
    "reach_mod": ("x", "Coverage modifier (in-country presence vs remote)"),
    "pop_seedA_stock": ("count", "AI startups funded at pre-seed–Series A in the last 24 months"),
    "pop_seedA_new": ("count/yr", "New AI startups funded at pre-seed–Series A per year"),
    "pop_B_stock": ("count", "AI startups funded at Series B–D in the last 24 months"),
    "pop_B_new": ("count/yr", "New AI startups reaching Series B–D per year"),
    "pop_growth": ("%/yr", "Growth in AI startup formation"),
    "outside_share": ("%", "Share of region-founded AI startup spend billed outside JAPAC (US flips, US entities)"),
    "eng_share": ("%", "Of those billed outside, share with primary engineering in the region"),
    "base_share": ("%", "Share of the current $200M book in this region"),
    "prc_share": ("%", "GCR: share of the region's AI spend at PRC-controlled companies (removed under L1; Claude always removed)"),
    "ts_share": ("%", "GCR: share in trust-and-safety-restricted verticals (removed under L2)"),
}
for r, d in REG.items():
    for k, (v, lab, conf, src, note) in d.items():
        unit, desc = DESC[k]
        p(k, r, RP, v, unit, desc, lab, conf, src, note, key_assumption=k in ("pop_B_stock", "win_mod", "outside_share", "base_share"))
for r in ("IN", "KR", "SG", "ID", "VN", "PH", "TH", "MY", "AU", "NZ"):
    p("prc_share", r, RP, 0, "%", DESC["prc_share"][1], "ASSUMPTION", "high", "", "Not a GCR region")
    p("ts_share", r, RP, 0, "%", DESC["ts_share"][1], "ASSUMPTION", "high", "", "Not a GCR region")
p("c8u_count", "CN-GG", RP, (25, 35, 50), "count", "Unnamed China-founded going-global companies with material AI spend outside mainland (net of the named list)", "ESTIMATE", "low",
  "R:gcr going_global_cos_count_by_tier", "~12 above $10M/yr and ~35 at $1–10M/yr today; named list covers most of the top tier")
p("c8u_spend29", "CN-GG", RP, (6, 10, 15), "$m/yr", "FY2029 AI spend each, all providers", "ESTIMATE", "low", "R:gcr", "Today ~$3M (tier-2 midpoint) x 2–5 growth, net of failures")
p("c8u_in_share", "CN-GG", RP, (0.4, 0.5, 0.6), "%", "Share of unnamed going-global spend billed through JAPAC entities (SG/HK) — counts under R1/R2/R4", "ASSUMPTION", "low",
  "R:gcr; R:sea-a", "Large going-global firms split between Singapore and US holdcos")

# ============================================================ named watchlist (leads from the research briefs — not facts)
# cur = current annual AI spend, all providers ($m); pot = FY2029 AI spend, all providers ($m, cons/base/aggr);
# p_reach = probability the company reaches that trajectory; p_google = probability Google wins primary share;
# wallet = Google share of spend when won. All ESTIMATE, low confidence, method: ARR x inference share of revenue (0.2–0.35,
# R:global) where ARR is public; otherwise stage benchmarks. grad = above (or likely to cross) the strategic threshold.
NAMED = []


def n(id_, name, region, cohort, category, cur, pot, pr, pg, wallet, mix, flags, why, sources, conf="low"):
    NAMED.append({"id": id_, "name": name, "region": region, "cohort": cohort, "category": category, "cur_spend": cur,
                  "pot_spend": dict(zip(("cons", "base", "aggr"), pot)), "p_reach": dict(zip(("cons", "base", "aggr"), pr)),
                  "p_google": dict(zip(("cons", "base", "aggr"), pg)), "wallet": wallet, "mix": dict(zip("abcd", mix)),
                  "flags": flags, "label": "ESTIMATE", "conf": conf, "why": why, "sources": sources})


def F(bill, legal, eng, existing="unknown", prc=False, ts=False, grad=False):
    return {"billing_in_japac": bill, "legal_hq_in_scope": legal, "eng_in_scope": eng, "existing_google": existing,
            "prc_controlled": prc, "ts_risk": ts, "grad": grad}


IN_, US_ = F(True, True, True), F(False, False, True)
APP = (0.2, 0.6, 0.0, 0.2)   # app builders on partner models
CX = (0.4, 0.3, 0.0, 0.3)    # CX / agent platforms
OWN = (0.0, 0.0, 0.8, 0.2)   # own-model builders (accelerators)
# ---- India
n("IN-01", "Emergent", "IN", "C7", "app builder / coding agent", 45, (80, 150, 250), (0.5, 0.6, 0.7), (0.05, 0.10, 0.20), 0.4, APP, F(False, False, True, grad=True),
  "FACT: $120M ARR (Jul 2026); India 8–9% of revenue; 'built entirely with Claude'. ESTIMATE: inference $40–60M/yr. US-billed.", ["R:india"])
n("IN-02", "Sarvam AI", "IN", "C3", "sovereign / foundation models", 8, (15, 30, 60), (0.5, 0.6, 0.7), (0.10, 0.15, 0.25), 0.4, OWN, IN_,
  "FACT: ~$345M Series B in 2026; IndiaAI subsidy covered its Rs 246.72 cr compute bill; own 30B/105B models; Gemini 3 used for evaluation.", ["R:india"])
n("IN-03", "Gnani.ai", "IN", "C3", "voice AI", 4, (8, 15, 30), (0.5, 0.6, 0.7), (0.15, 0.25, 0.35), 0.5, (0.3, 0.0, 0.5, 0.2), IN_,
  "FACT: 30M calls/day; own voice foundation model on IndiaAI compute (Rs 177 cr approval).", ["R:india"])
n("IN-04", "Rocket.new", "IN", "C7", "app builder", 2, (5, 12, 25), (0.3, 0.4, 0.5), (0.10, 0.15, 0.25), 0.4, APP, US_,
  "FACT: ~$4.5M ARR at seed (secondary); Claude; Rocket USA Inc.", ["R:india"])
n("IN-05", "Smallest AI", "IN", "C7", "voice AI", 1, (3, 8, 15), (0.3, 0.4, 0.5), (0.05, 0.10, 0.15), 0.4, (0.3, 0.0, 0.5, 0.2), US_,
  "FACT: US-DE entity; AWS Generative AI Accelerator 2025 (up to $1M credits).", ["R:india"])
n("IN-06", "Uniphore", "IN", "C7", "CX / conversational AI", 8, (12, 20, 35), (0.7, 0.8, 0.9), (0.10, 0.15, 0.25), 0.4, (0.3, 0.2, 0.3, 0.2), F(False, False, True, grad=True),
  "US-HQ, Indian-founded; scale suggests it is above the strategic threshold (unverified).", ["R:india"])
n("IN-07", "Observe.AI", "IN", "C7", "CX / voice AI", 4, (8, 15, 25), (0.6, 0.7, 0.8), (0.10, 0.15, 0.25), 0.4, (0.3, 0.3, 0.2, 0.2), US_,
  "Observe.AI Inc. (Redwood City); engineering in India.", ["R:india"])
n("IN-08", "Gupshup", "IN", "C6", "conversational messaging platform", 5, (10, 18, 30), (0.6, 0.7, 0.8), (0.10, 0.15, 0.25), 0.4, CX, F(False, False, True, grad=True),
  "US-HQ (Gupshup Inc); SMB messaging drives downstream model consumption.", ["R:india"])
n("IN-09", "Yellow.ai", "IN", "C6", "CX agent platform", 3, (6, 12, 20), (0.6, 0.7, 0.8), (0.10, 0.15, 0.25), 0.4, CX, US_,
  "US-HQ (Bitonic Technology Labs); enterprise agent platform.", ["R:india"])
n("IN-10", "Qure.ai", "IN", "C3", "health imaging AI", 2, (4, 8, 15), (0.5, 0.6, 0.7), (0.15, 0.25, 0.35), 0.5, (0.1, 0.0, 0.6, 0.3), IN_,
  "Indian entity; medical imaging (residency-sensitive).", ["R:india"])
n("IN-11", "SpotDraft", "IN", "C3", "legal AI", 1, (2, 5, 10), (0.5, 0.6, 0.7), (0.30, 0.40, 0.50), 0.5, (0.6, 0.1, 0.0, 0.3), IN_,
  "Uses Gemini with Chrome on-device AI — on-device use earns no cloud revenue.", ["R:india"])
n("IN-12", "Invideo", "IN", "C3", "video generation", 10, (15, 25, 40), (0.6, 0.7, 0.8), (0.5, 0.6, 0.7), 0.5, (0.6, 0.0, 0.2, 0.2), F(True, True, True, existing="yes"),
  "Documented Gemini Omni user (AgentOne). Existing customer — counted in C1, shown for coverage.", ["R:india"])
n("IN-13", "VideoSDK", "IN", "C6", "real-time voice/video infrastructure", 1, (3, 6, 12), (0.5, 0.6, 0.7), (0.5, 0.6, 0.7), 0.5, (0.6, 0.0, 0.1, 0.3), F(True, True, True, existing="yes"),
  "Gemini Live API; Google Cloud case study. Existing customer — counted in C1.", ["R:india"])
n("IN-14", "Lyzr", "IN", "C7", "agent platform", 0.5, (2, 4, 8), (0.3, 0.4, 0.5), (0.10, 0.15, 0.25), 0.4, CX, US_,
  "Lyzr, Inc. (US); ~$1.5M ARR.", ["R:india"])
# ---- Korea
n("KR-01", "Wrtn Technologies", "KR", "C3", "consumer chat / companion", 30, (60, 90, 130), (0.6, 0.7, 0.8), (0.35, 0.45, 0.55), 0.5, (0.6, 0.3, 0.0, 0.1), F(True, True, True, existing="yes", grad=True),
  "FACT: 2025 revenue KRW 47.1B, >KRW 200B guided for 2026; uses Gemini 2.5 and Claude; overseas revenue > domestic. Existing customer — counted in C1.", ["R:korea"])
n("KR-02", "Twelve Labs", "KR", "C7", "video understanding models", 10, (25, 40, 60), (0.5, 0.6, 0.7), (0.05, 0.10, 0.15), 0.4, (0.1, 0.0, 0.7, 0.2), US_,
  "US-HQ (SF), Korean-founded; AWS-preferred with a Trainium commitment.", ["R:korea"])
n("KR-03", "Scatter Lab (Zeta)", "KR", "C3", "AI companion", 6, (12, 25, 40), (0.5, 0.6, 0.7), (0.15, 0.25, 0.35), 0.5, (0.6, 0.1, 0.1, 0.2), IN_,
  "Zeta has more users in Japan than Korea (~$19M Japan run-rate). Companion vertical needs trust-and-safety review.", ["R:korea"])
n("KR-04", "Upstage", "KR", "C3", "foundation models / document AI", 5, (10, 20, 35), (0.5, 0.6, 0.7), (0.05, 0.10, 0.15), 0.4, OWN, IN_,
  "Sovereign-model finalist; Amazon is an investor; own Solar models.", ["R:korea"])
n("KR-05", "Channel Corp (Channel Talk)", "KR", "C6", "CX platform", 3, (6, 12, 20), (0.6, 0.7, 0.8), (0.10, 0.15, 0.25), 0.4, APP, IN_,
  "Claude customer (Anthropic case); KR and JP entities; ~$27M ARR (date unverified).", ["R:korea"])
n("KR-06", "Liner", "KR", "C3", "AI search", 4, (8, 15, 30), (0.4, 0.5, 0.6), (0.15, 0.20, 0.30), 0.5, (0.5, 0.3, 0.0, 0.2), IN_,
  "AI search with a large overseas user base; billing entity not verified.", ["R:korea"])
n("KR-07", "Mathpresso (Qanda)", "KR", "C3", "education AI", 2, (4, 8, 14), (0.5, 0.6, 0.7), (0.15, 0.25, 0.35), 0.5, (0.5, 0.2, 0.1, 0.2), IN_,
  "Lead only; AI spend not documented.", ["R:korea"])
n("KR-08", "Sendbird", "KR", "C6", "CX agent platform", 2, (4, 8, 15), (0.5, 0.6, 0.7), (0.10, 0.15, 0.25), 0.4, CX, US_,
  "US-HQ, Korean-founded.", ["R:korea"])
n("KR-09", "Law&Company", "KR", "C3", "legal AI", 1, (2, 4, 8), (0.5, 0.6, 0.7), (0.10, 0.15, 0.25), 0.4, APP, IN_,
  "Claude customer (Anthropic case).", ["R:korea"])
# ---- Australia and New Zealand
n("AU-01", "Heidi Health", "AU", "C3", "clinical AI scribe", 15, (30, 50, 80), (0.6, 0.7, 0.8), (0.10, 0.20, 0.30), 0.5, (0.4, 0.3, 0.1, 0.2), F(True, True, True, grad=True),
  "ESTIMATE: ~US$50M ARR (Mar 2026, Sacra). Health data needs in-country processing: Gemini 4 not processed in Sydney; Bedrock keeps Claude in Australia.", ["R:aunz"])
n("AU-02", "Harrison.ai", "AU", "C3", "radiology AI", 4, (8, 15, 25), (0.5, 0.6, 0.7), (0.10, 0.20, 0.30), 0.5, (0.1, 0.0, 0.7, 0.2), IN_,
  "Own radiology VLM (Harrison.rad.1); Sydney HQ, Boston office.", ["R:aunz"])
n("AU-03", "Lorikeet", "AU", "C6", "CX agents", 2, (5, 10, 20), (0.4, 0.5, 0.6), (0.10, 0.20, 0.30), 0.5, CX, IN_,
  "Series A CX agent platform.", ["R:aunz"])
n("AU-04", "Relevance AI", "AU", "C7", "agent platform", 4, (10, 20, 35), (0.5, 0.6, 0.7), (0.10, 0.15, 0.25), 0.4, (0.3, 0.5, 0.0, 0.2), US_,
  "SF + Sydney; legal HQ likely US (HYPOTHESIS).", ["R:aunz"])
n("AU-05", "Sphere", "AU", "C3", "AI tax compliance", 1, (2, 5, 10), (0.4, 0.5, 0.6), (0.15, 0.25, 0.35), 0.5, (0.5, 0.3, 0.0, 0.2), IN_,
  "Series A.", ["R:aunz"])
n("NZ-01", "Ivo", "NZ", "C7", "legal AI", 2, (5, 10, 20), (0.5, 0.6, 0.7), (0.05, 0.10, 0.20), 0.4, (0.3, 0.5, 0.0, 0.2), F(False, False, False),
  "NZ-founded, San Francisco HQ (legal HQ likely US-DE).", ["R:aunz"])
# ---- Southeast Asia
n("SG-01", "Agnes AI", "SG", "C3", "consumer AI / own models", 5, (10, 20, 35), (0.4, 0.5, 0.6), (0.15, 0.25, 0.35), 0.5, (0.2, 0.0, 0.6, 0.2), IN_,
  "~$20M ARR (R:sea-a); proprietary Agnes-1.5 models.", ["R:sea-a"])
n("SG-02", "Dyna.AI", "SG", "C3", "financial-services AI", 1, (2, 5, 10), (0.4, 0.5, 0.6), (0.15, 0.25, 0.35), 0.5, (0.5, 0.2, 0.1, 0.2), IN_,
  "Series A.", ["R:sea-a"])
n("MY-01", "respond.io", "MY", "C6", "conversational CX platform", 2, (5, 10, 18), (0.5, 0.6, 0.7), (0.10, 0.20, 0.30), 0.5, CX, IN_,
  "$62.5M Series B (Q2 2026); HQ and AI-native status uncertain.", ["R:sea-a"])
n("ID-01", "Kata.ai", "ID", "C6", "conversational AI", 1, (2, 4, 8), (0.4, 0.5, 0.6), (0.15, 0.25, 0.35), 0.5, (0.5, 0.2, 0.0, 0.3), IN_,
  "Series B; Indonesian-language conversational AI.", ["R:sea-a"])
n("TH-01", "Amity", "TH", "C3", "CX / vertical AI", 5, (8, 15, 25), (0.6, 0.7, 0.8), (0.15, 0.25, 0.35), 0.5, (0.3, 0.1, 0.4, 0.2), F(True, True, True, grad=True),
  "FACT: $100M Series D (Mar 2026); ~$100M group revenue, mostly Europe; own vertical models.", ["R:sea-b"])
n("VN-01", "AI Hay", "VN", "C3", "consumer AI search", 2, (4, 8, 15), (0.4, 0.5, 0.6), (0.10, 0.20, 0.30), 0.5, (0.5, 0.2, 0.1, 0.2), IN_,
  "100M+ queries/month; AWS startup programme.", ["R:sea-b"])
# ---- GCR (Taiwan, Hong Kong, China-founded going global)
n("CN-01", "Manus (Butterfly Effect)", "CN-GG", "C8", "general agent", 60, (100, 180, 300), (0.5, 0.6, 0.7), (0.10, 0.15, 0.25), 0.4, (0.4, 0.4, 0.0, 0.2), F(True, True, True, grad=True),
  "Singapore HQ (moved from China 2025); Meta deal blocked Apr 2026, independent since Aug 2026; run-rate $125M (Dec 2025). PRC control unverified — if controlled, Claude is excluded and L1 removes it.", ["R:gcr", "R:sea-a"])
n("CN-02", "Genspark", "CN-GG", "C8", "general agent", 70, (120, 200, 320), (0.5, 0.6, 0.7), (0.05, 0.10, 0.15), 0.4, (0.4, 0.4, 0.0, 0.2), F(False, False, False, grad=True),
  "US-HQ, Chinese founders; ~$250M ARR. Counts only under founder-origin attribution.", ["R:gcr"])
n("CN-03", "Plaud", "CN-GG", "C8", "AI note-taking hardware + subscription", 25, (40, 70, 110), (0.6, 0.7, 0.8), (0.10, 0.15, 0.25), 0.4, (0.5, 0.3, 0.0, 0.2), F(False, False, False, grad=True),
  "US-DE (SF); APAC HQ in Singapore from Sep 2026; >$250M ARR.", ["R:gcr"])
n("CN-04", "HeyGen", "CN-GG", "C8", "video avatars", 50, (80, 130, 200), (0.6, 0.7, 0.8), (0.10, 0.15, 0.25), 0.4, (0.3, 0.1, 0.4, 0.2), F(False, False, False, ts=True, grad=True),
  "US-HQ (LA), Chinese founders; ~$200M ARR; avatar/deepfake-adjacent (trust-and-safety review).", ["R:gcr"])
n("CN-05", "PixVerse (AIsphere)", "CN-GG", "C8", "video generation", 12, (20, 35, 60), (0.5, 0.6, 0.7), (0.05, 0.10, 0.15), 0.4, (0.2, 0.0, 0.6, 0.2), F(True, False, False, prc=True, ts=True, grad=True),
  "Mainland HQ (est.); ~$40M ARR. Billing entity unverified (assumed SG). PRC-controlled: Claude excluded; large accelerator footprints need a BIS licence.", ["R:gcr"])
n("CN-06", "Meshy", "CN-GG", "C8", "3D generation", 6, (12, 20, 35), (0.5, 0.6, 0.7), (0.10, 0.15, 0.25), 0.4, (0.3, 0.0, 0.5, 0.2), F(False, False, False),
  "~$60M ARR; 85% gross margin; HQ and billing unverified.", ["R:gcr"])
n("CN-07", "VAST (Tripo)", "CN-GG", "C8", "3D generation", 2, (4, 8, 15), (0.4, 0.5, 0.6), (0.05, 0.10, 0.15), 0.4, (0.3, 0.0, 0.5, 0.2), F(True, False, False, prc=True),
  "Mainland HQ (est.); >80% of users overseas; billing assumed via HK/SG.", ["R:gcr"])
n("TW-01", "iKala", "TW", "C6", "AI ISV / partner", 2, (4, 6, 10), (0.6, 0.7, 0.8), (0.6, 0.7, 0.8), 0.5, CX, F(True, True, True, existing="yes"),
  "Google Cloud partner and ISV in TW, HK and SEA. Existing relationship — counted in C1.", ["R:gcr"])

CONTROL = {"gcr": True, "attr": "R1", "retain_grad": True, "gcr_l1": False, "gcr_l2": False, "gcr_l3": False}

META = {
    "title": "JAPAC AI startup book — Stage A bottom-up model",
    "subtitle": "Independent analysis from public sources (as of 2026-12-04). Google-internal figures are [INPUT] placeholders.",
    "as_of": "2026-12-04",
    "status": "Stage A draft for gate review. Not Google data. Replace every INPUT with actuals (in inputs.local.json — never commit them).",
    "labels": "FACT = sourced · ESTIMATE = derived from sourced data (method in note) · ASSUMPTION = judgement, adjustable · INPUT = Google-internal figure we do not have (placeholder).",
    "definitions": [
        "AI consumption revenue = (a) first-party Gemini on Vertex AI and paid Gemini API + (b) partner models via Model Garden/MaaS + (c) TPU/GPU accelerators + (d) AI-attributable infrastructure. Excludes Workspace, Gemini Enterprise seats, general cloud, credits, bookings, commits and pipeline.",
        "Run rate = annualised exit-month consumption. Recognised revenue = in-year revenue (geometric average of the run rate path).",
        "Scope: India, Korea, Singapore, Indonesia, Vietnam, Philippines, Thailand, Malaysia, Australia, New Zealand; GCR layer = Hong Kong, Taiwan and China-founded companies buying cloud outside mainland China. Japan excluded.",
        "Startup = venture-funded, pre-IPO, below the strategic threshold; digital natives above the threshold are out of scope unless Control retains graduates.",
    ],
    "crediting_rule": "Count each dollar once, in the book of the billing account (R1), so the JAPAC number reconciles to the ledger. Region-founded companies billed outside JAPAC (C7) and China-founded companies billed outside JAPAC (C8) are reported as a separate 'influence' line under founder origin (R3) and primary engineering location (R4), with shared credit only by written agreement with the billing region — never added to the JAPAC total. Existing Google customers stay in C1 and are never re-counted as named wins.",
}

COHORTS = [
    {"id": "C1", "name": "Existing customers", "definition": "Run rate at T0 and its retention/expansion on current workloads."},
    {"id": "C2", "name": "Competitive displacement", "definition": "Workloads migrated from another provider (AWS, Azure/OpenAI, Anthropic direct, local clouds, self-hosting) in Series B+ companies — existing or new logos."},
    {"id": "C3", "name": "Breakout AI companies", "definition": "Named watchlist of future $10M+ consumers (new logos) plus an allowance for breakouts not yet identifiable."},
    {"id": "C4", "name": "High-growth scaleups", "definition": "New logos at Series B–D, greenfield workloads."},
    {"id": "C5", "name": "Emerging startups", "definition": "New logos at pre-seed to Series A."},
    {"id": "C6", "name": "AI distribution platforms and aggregators", "definition": "Companies whose model consumption is driven by downstream customers (routers, agent/CX platforms, app builders, GPU clouds reselling MaaS)."},
    {"id": "C7", "name": "Region-founded, billed outside JAPAC", "definition": "Founded in scope, billed from a US/other entity. Counted only under the attribution rule."},
    {"id": "C8", "name": "GCR going-global", "definition": "China-founded companies buying cloud outside mainland China; shown with and without policy constraints."},
]
ATTR = [
    {"id": "R1", "name": "Billing-account country", "definition": "Dollars count where the billing account sits (assumed basis of the current $200M — INPUT)."},
    {"id": "R2", "name": "Legal HQ", "definition": "Dollars count where the company is incorporated / headquartered."},
    {"id": "R3", "name": "Founder origin", "definition": "Dollars count where the founders built the company, wherever it bills."},
    {"id": "R4", "name": "Primary engineering location", "definition": "Dollars count where the engineering team that makes the model/cloud decision sits."},
]
COMPONENTS = [{"id": "a", "name": "First-party Gemini"}, {"id": "b", "name": "Partner models via Model Garden / MaaS"},
              {"id": "c", "name": "AI accelerators (TPU/GPU)"}, {"id": "d", "name": "AI-attributable infrastructure"}]
SECTIONS = [{"id": "global", "name": "Global and baseline"}, {"id": "cohorts", "name": "Cohort parameters"}, {"id": "regions", "name": "Sub-region parameters"}]


RESEARCH = os.path.join(ROOT, "src", "lib", "japac-startups", "research")
R_FILES = {"R:global": "global", "R:india": "india", "R:korea": "korea", "R:sea-a": "sea-a", "R:sea-b": "sea-b", "R:aunz": "aunz", "R:gcr": "gcr",
           "R:tokenisation": "tokenisation"}


def collect_sources():
    """Research-file pointers first, then every dated URL cited by a fact or model input in the research JSON (deduplicated)."""
    out = [{"id": k, "title": f"Stage A research file: research/{v}.md / {v}.json", "publisher": "This analysis", "date": "2026-12-04", "url": f"src/lib/japac-startups/research/{v}.json", "stale": ""}
           for k, v in R_FILES.items()]
    seen = set()
    for key, stem in R_FILES.items():
        path = os.path.join(RESEARCH, f"{stem}.json")
        if not os.path.exists(path) or stem == "tokenisation":
            continue
        d = json.load(open(path, encoding="utf-8"))
        for f in d.get("facts", []):
            url = (f.get("url") or "").strip()
            if not url.startswith("http") or url in seen:
                continue
            seen.add(url)
            out.append({"id": f"{key[2:]}:{f.get('id', '')}", "title": (f.get("source_title") or f.get("claim") or "")[:200], "publisher": f.get("publisher") or "",
                        "date": f.get("pub_date") or "", "url": url, "stale": "yes" if f.get("stale") else ""})
    return out


def main():
    out = {"meta": META, "control": CONTROL, "regions": [dict(zip(("id", "name", "layer", "group", "competitors", "notes"), r)) for r in REGIONS],
           "components": COMPONENTS, "cohorts": COHORTS, "attribution": ATTR, "param_sections": SECTIONS, "params": PARAMS, "named": NAMED, "sources": collect_sources()}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(OUT, len(PARAMS), "params", len(NAMED), "named", len(out["sources"]), "sources")


if __name__ == "__main__":
    main()
