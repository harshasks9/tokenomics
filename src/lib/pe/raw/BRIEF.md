# JAPAC PE Intelligence: research brief for batch agents (as of 2026-11-28)

## Purpose
We are building a public, cited dataset of private-equity firms that matter in Asia-Pacific & Japan (JAPAC),
their CURRENT JAPAC portfolio companies, and evidence about those companies' scale and AI/cloud usage.
It will be used to plan a PE-led go-to-market for AI services. Rigor and traceability beat volume.

## Hard rules (non-negotiable)
1. Never manufacture a record. If you cannot find it, leave it out (holdings) or use null (fields).
2. Cite every material fact with a source_id that points to a URL in `sources`. No source → null.
3. Use the firm's OWN current portfolio page first; then the firm's press releases; then the company's own
   site/filings; then reputable press (Reuters, Bloomberg, Nikkei, AFR, Economic Times, Mint, KED/Korea JoongAng
   Daily, DealStreetAsia, AVCJ, Mergermarket summaries, PitchBook public pages). Wikipedia only as last resort.
4. JAPAC inclusion rule for a holding: HQ in JAPAC (Japan, Korea, Greater China incl. HK/Taiwan/mainland,
   India & South Asia, Southeast Asia, Australia, New Zealand) OR held through an Asia/Japan/ANZ/India fund OR
   a JAPAC carve-out of a global company. Exclude: real-estate property assets, credit/loan positions,
   pure infrastructure assets with no operating company (a toll road SPV), and fund-of-fund LP stakes.
   Infrastructure OPERATING companies (data centres, telecom towers, utilities) are in, flagged asset_class "infra".
5. ACTIVE vs EXITED: only holdings that are currently held go in `portcos`. Exited/fully-sold go in `exited`
   (with exit year/type if known). If a sale has been ANNOUNCED but not completed, keep it in portcos with
   status "exit-announced". If unsure whether still held, status "unverified" + say why in notes.
6. Do not confuse fund size (commitments) with AUM or invested capital. Do not use GLOBAL AUM as a proxy for
   JAPAC influence: record JAPAC-specific figures separately, null if not disclosed.
7. Do not treat deal enterprise value as revenue. Revenue = the company's annual revenue/sales, with fiscal year.
8. Record the ORIGINAL currency and amount. Add value_usd_m only if the source itself gives USD; we convert centrally.
9. basis: "D" = disclosed by the company/firm/regulatory filing; "R" = reported by credible third party (press,
   database); "E" = your estimate (then explain the method in notes; use sparingly, prefer null).
10. confidence: "high" (primary source, recent), "medium" (credible secondary or >2 yrs old), "low" (single weak source).
11. Co-investments: one portco record per company, with several entries in `owners`. Don't create duplicates
    for subsidiaries or renamed companies — use `aliases`, and note parent/child links in notes.
12. Be explicit about gaps in `coverage`. A short, true list is better than a long, padded one.

## Fetching
First test that WebFetch works (fetch the firm's portfolio page). If WebFetch fails (DNS/blocked/JS-only page),
say so in `fetch_status` and fall back to WebSearch result snippets + press releases. Portfolio pages are often
JS-rendered; try the firm's press-release/news pages, sitemap, or regional pages (e.g. /japan, /asia, /en).

## Depth expected per firm (priority order — do 1–3 for every firm before going deep on 4–6)
1. Firm profile: HQ, type, JAPAC offices, JAPAC funds (name, vintage, size, currency, strategy, status),
   asset classes active in JAPAC, global AUM and any disclosed JAPAC/Asia AUM (each with as_of + source).
2. Complete list of CURRENT JAPAC holdings (PE/growth/infra operating companies) with country, one-line
   description, owner entry (fund if known, stake type, entry year).
3. Exits in the last ~5 years (names only + year/type) — so they are not counted as active.
4. Per holding: latest annual revenue (original currency + FY), employees, listed/ticker, website.
5. Per holding: executives relevant to a technology sale: CEO and (if public) CIO/CTO/CDO names + source.
   Only names/titles that the company or reputable press publish. Never guess.
6. Per holding: public evidence of AI/data/cloud usage (press releases, case studies, job posts) and any
   public evidence of which cloud provider(s) it uses — each with a source.
7. Firm operating model: does it have an operating/portfolio-ops/value-creation team in JAPAC? digital/AI
   value-creation programs? group purchasing? named operating partners? (each cited). This drives whether a
   firm can realistically influence technology choices across its portfolio — don't assume it can.

## Output file
Write ONE JSON file: `<scratchpad>/pe/raw/<BATCH>.json` (path given in your task). Validate it with
`python3 -c "import json,sys; json.load(open(sys.argv[1]))" <file>` before finishing. Write progressively
(e.g. after each firm) so work is not lost. Schema:

```json
{
  "batch": "B1",
  "generated": "2026-11-28",
  "fetch_status": {"webfetch_ok": true, "notes": "which sites blocked, what fallback used"},
  "firms": [{
    "firm_id": "F-KKR",
    "name": "KKR", "aliases": ["Kohlberg Kravis Roberts"],
    "hq_country": "US", "firm_type": "global|pan-asian|country-specialist|government-backed",
    "japac_offices": ["Tokyo","Hong Kong"],
    "global_aum_usd_bn": {"value": null, "as_of": null, "source_id": null, "basis": "D", "confidence": "high"},
    "japac_aum": {"value": null, "currency": "USD", "unit": "bn", "definition": "e.g. Asia PE AUM", "as_of": null, "source_id": null, "basis": "D", "confidence": "high"},
    "japac_funds": [{"fund_id": "KKR-AF4", "name": "KKR Asian Fund IV", "vintage": 2021, "size": 15.0, "currency": "USD", "unit": "bn", "strategy": "buyout|growth|infra|core|credit|tech|healthcare|impact|other", "status": "investing|harvesting|fundraising|unknown", "source_id": "S-B1-003"}],
    "asset_classes_japac": ["buyout","growth","infra"],
    "japac_investment_headcount": {"value": null, "as_of": null, "source_id": null},
    "operating_model": {"has_japac_ops_team": null, "description": null, "digital_ai_programs": [], "group_purchasing": null, "named_operating_partners": [], "source_ids": []},
    "key_people_japac": [{"name": "", "title": "", "source_id": ""}],
    "notes": ""
  }],
  "portcos": [{
    "local_id": "B1-0001",
    "name": "", "aliases": [], "hq_country": "JP", "operating_countries": ["JP"],
    "website": null, "description": "what it does, one line",
    "sector_hint": "free text, e.g. 'industrial — semiconductor materials'",
    "business_model_hint": "B2B|B2C|B2B2C|marketplace|platform|regulated-utility",
    "asset_class": "buyout|growth|infra|minority-listed|other",
    "owners": [{"firm_id": "F-KKR", "fund": null, "stake_type": "majority|co-control|minority|consortium|unknown", "stake_pct": null, "entry_year": null, "entry_ev": null, "entry_ev_currency": null, "source_id": ""}],
    "revenue": {"value": null, "currency": null, "unit": "m", "fiscal_year": null, "basis": null, "source_id": null, "confidence": null},
    "employees": {"value": null, "as_of": null, "basis": null, "source_id": null},
    "listed": {"is_listed": false, "ticker": null},
    "executives": [{"name": "", "title": "CEO", "source_id": ""}],
    "ai_signals": [{"text": "", "source_id": ""}],
    "cloud_signals": [{"provider": "AWS|Azure|Google Cloud|Alibaba|Oracle|other", "text": "", "source_id": ""}],
    "status": "active|exit-announced|unverified",
    "status_source_id": "", "status_as_of": "2026-11",
    "confidence": "high|medium|low",
    "notes": ""
  }],
  "exited": [{"name": "", "firm_id": "", "exit_year": null, "exit_type": "IPO|trade-sale|secondary|partial|write-off|unknown", "source_id": ""}],
  "sources": [{"source_id": "S-B1-001", "url": "", "title": "", "publisher": "", "date_published": null, "date_accessed": "2026-11-28", "type": "firm-site|press-release|filing|company-site|news|database|other"}],
  "coverage": [{"firm_id": "F-KKR", "portfolio_page_url": null, "portfolio_page_fetched": false, "japac_holdings_listed_by_firm": null, "japac_holdings_captured": 0, "revenue_found": 0, "exec_found": 0, "gaps": ""}]
}
```
Country codes: ISO-3166 alpha-2 (JP, KR, CN, HK, TW, IN, SG, ID, MY, TH, VN, PH, AU, NZ, etc.).
Firm IDs are fixed (see your task) — use them exactly.
