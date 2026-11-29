# Methodology, assumptions and audit trail

## What this is — and is not

This is a **cited, bottom-up sample** of the active JAPAC holdings of the private-equity firms with the largest presence in Asia-Pacific and Japan, built only from public sources. It is designed to answer one question well: *where could an AI solution built once be distributed many times — through a sponsor, through a micro-vertical, or both?*

It is **not** a census. The brief targets 100–150 firms and 2,000+ companies; this edition deliberately goes deeper on 40 firms instead (the sponsor relationships that matter most for a go-to-market), and even for those 40, public sources do not list every holding. Every count on the site is therefore a **floor**, not a market size. The Coverage tab reports, firm by firm and country by country, what was and was not found.

## Firm selection (the 40)

Firms were chosen for **demonstrated JAPAC buyout/growth activity**, not global AUM:

- **Global firms with large regional books:** KKR, Blackstone, Carlyle, Bain Capital, Advent, EQT (including BPEA EQT, the former Baring Private Equity Asia), TPG, CVC, Warburg Pincus.
- **Pan-Asian firms:** PAG, Affinity Equity Partners, Affirma Capital, Hillhouse, Navis, Northstar, Creador.
- **Japan:** Japan Industrial Partners, J-STAR, Advantage Partners, Polaris, Integral, Unison, NSSK, JIC Capital.
- **Korea:** MBK Partners, Hahn & Co, IMM PE, VIG Partners, STIC.
- **India:** ChrysCapital, Kedaara, True North, Multiples, Everstone.
- **Australia / New Zealand:** Pacific Equity Partners, BGH, Quadrant, Potentia, Allegro, Adamantem.

Apollo and Brookfield, named in the brief, were left out of this edition. Their JAPAC activity is weighted toward credit, real estate and infrastructure assets, which this edition excludes. They are first in line for the next edition, alongside other country specialists (for example, Japanese bank-affiliated PE and Chinese RMB funds).

## Inclusion rules for a holding

A company is included when **all** of these hold:

1. It is an **operating company** (not a fund, SPV, property or loan).
2. It has a JAPAC link: either its **headquarters** are in JAPAC, it is **held through an Asia/Japan/ANZ/India fund**, or it is a **JAPAC carve-out** of a global group.
3. At least one of the 40 firms holds it **now**, as evidenced by a dated source.

**Status values:**

- **active:** current ownership is confirmed by a recent source.
- **exit-announced:** a sale has been signed but has not yet closed.
- **unverified:** a deal was signed or reported, but no closing or recent confirmation was found. These records stay visible and filterable rather than being silently counted.

**What is counted.** Every total, score, matrix cell and priority list uses **counted holdings** only. A counted holding is:

- confirmed **active**;
- not a **passive** minority stake (see *Sponsor leverage*);
- a **JAPAC business**: headquartered in JAPAC or with JAPAC operations on record.

Unverified and sale-announced holdings, passive stakes, and businesses held through an Asia fund with no JAPAC operations stay in the dataset. They are flagged but not counted. The dashboard's *Status* and *Sponsor leverage* filters show them.

**Exclusions.** Exited investments are kept in a **separate dataset** and never counted as active. Also excluded:

- real-estate property
- private-credit positions
- fund-of-fund stakes
- early-stage VC
- infrastructure SPVs with no operating company

Infrastructure *operating* companies, such as data-centre operators and utilities, are included and flagged.

## Sources and evidence grading

Sources were used in this order: firm portfolio pages and press releases, regulatory filings and exchange disclosures, company websites, then reputable press and deal databases. Every record carries the URL(s) it rests on, and each source carries its access date.

| Code | Meaning |
|---|---|
| **D** | Disclosed by the company, the PE firm or a regulatory filing |
| **R** | Reported by a credible third party (press, deal database) |
| **E** | Our estimate; the method is shown next to it |
| **A** | A modelling assumption (every one is listed below and in the Excel *assumptions* sheet) |

Confidence (high / medium / low) is attached to each company record and each financial figure:

- **High:** a primary, recent source.
- **Medium:** a credible secondary source, or a figure more than two years old.
- **Low:** a single weak source.

**Provenance.** Most records were built by fetching the cited pages directly: firm portfolio pages and their data feeds, press releases, company profile pages, exchange filings (TDnet/EDINET, DART, BSE/NSE pages) and PDFs.

- **First-pass search extracts.** Some first-pass records (the thinnest firms before their re-runs, and the 10 KKR holdings) rest on search-engine extracts of the cited pages rather than full reads. Each batch's method is logged in `src/lib/pe/build/audit.json`.
- **Weaker sources.** Some sources are news-aggregator redirect links (Google News) or Wikipedia. These are weaker; replace them with publisher or primary URLs before relying on a single record.
- **Blocked sites.** Sites that block automated access (Blackstone, Carlyle, Affinity, KKR) were not circumvented.
- **Spot-checks.** An independent review fetched 20 sampled records and confirmed ownership for 18. It found no currency or unit errors among the 30 largest revenues.

## Entity resolution and double counting

- **One record per operating company.** Names are normalised: legal suffixes (Co., Ltd., 株式会社, Pvt, Holdings…) are removed, punctuation and width are normalised, and aliases are matched, including Japanese and Korean names. Records that share any normalised name or alias are merged. Every merge is logged in `src/lib/pe/build/audit.json`.
- **Co-investments.** A company owned by two firms is **one company with two ownership edges** (dataset C). In the firm × micro-vertical matrix it appears in both firms' rows, because that is each sponsor's exposure. Row totals therefore overlap, while column totals and all headline totals count each company once.
- **Exits.** If a firm's exit from a company is recorded, that firm's ownership edge is removed, unless the exit is partial.
- **Not double-counted:** subsidiaries and renamed companies sit under the parent record as aliases.

## Money

- **Units.** Revenue is held in its **original currency, amount and fiscal year**, and converted to US dollars at the spot rates listed below (mid/late November 2026). INR crore, KRW 억 and JPY 億 are converted before FX.
- **Entry EV is not revenue.** Entry enterprise value is the deal's EV as reported. It is never used as revenue, and it is not the sponsor's invested equity.
- **Fund size is not AUM.** Fund size means LP commitments at final close. It is not AUM and not invested capital.
- **Dry powder (E)** = JAPAC funds of vintage 2022 or later × an assumed undeployed share by fund age: 85% in year 0, 65%, 45%, 25%, then 10% by year 4.
- **Ownership-adjusted revenue (E)** uses the disclosed stake where known. Otherwise:
  - control positions count at 100%;
  - consortium positions are split equally among the in-universe sponsors;
  - minority stakes with no disclosed percentage are **excluded**.

  Gross figures are always shown alongside.

## Sponsor leverage: who can actually move a technology decision

Every company carries a **sponsor-leverage tier**, taken as the strongest position held by any of the 40 firms:

| Tier | Rule (E) |
|---|---|
| **Control** | A majority or co-control position, or a disclosed stake of 50% or more. |
| **Significant minority** | A consortium seat, a disclosed stake of 10% or more, or a minority stake of **undisclosed** size in an unlisted company. The last case is an assumption (A) that such stakes normally carry board rights; most significant-minority records rest on it. |
| **Passive minority** | Any disclosed stake below 10% (listed or unlisted), or a listed stake of undisclosed size. Examples: small stakes in Jio Platforms, Reliance Retail Ventures, Gree. |

Passive holdings stay in the dataset, and their AI need is sized for reference. They are **excluded from every total, score and priority list**: a 1–15% shareholder in a listed conglomerate cannot steer its technology choices, and counting those companies would let a handful of giants swamp the analysis.

## The five firm rankings

As the brief requires, these are ranked **independently**:

1. **Regional AUM.** JAPAC-specific disclosures only. Firms that do not disclose one are left unranked; global AUM is never used as a proxy.
2. **Counted holdings** (confirmed active, non-passive, JAPAC). Holdings captured in all statuses are shown alongside.
3. **Holdings revenue,** ownership-adjusted where possible.
4. **Holdings employees,** disclosed or reported only.
5. **Demonstrated (public) influence,** 0–100, built from:
   - share of counted holdings that are control positions (30);
   - an operating / value-creation team on record, in any region (20);
   - digital or AI value-creation programmes on record (up to 20);
   - group purchasing on record (10);
   - portfolio scale (up to 20, log-scaled).

   **This is an index of public evidence.** Absence of public evidence scores zero, so a firm that does not publicise a capability is under-scored. Portfolio scale also depends on how completely its holdings were captured. Read it as *demonstrated* ability to move technology decisions across a portfolio. It **does not assume any firm can mandate adoption**.

The **engage rank** used for prioritisation blends four inputs:

- 40% the AI opportunity in the firm's counted holdings (whole-company exposure, incl. peer estimates)
- 30% influence
- 20% holdings in the top-25 micro-verticals
- 10% recent investment momentum (entries since 2023)

## Micro-vertical taxonomy

The taxonomy has four levels: **L1** industry › **L2** vertical › **L3** sub-vertical › **L4** micro-vertical. Each company also gets an **L5 business-model or operating archetype**. The taxonomy was **built from the companies found**, not imposed in advance:

1. Each company's description and sector evidence was read.
2. Companies with a shared operating model were grouped into micro-verticals.
3. Micro-verticals were rolled up into sub-verticals, verticals and industries.

Each company has one primary micro-vertical, secondary micro-verticals where material, a business-model label, and a one-line rationale. Each micro-vertical carries:

- a definition;
- a **workload profile**, which says how its workforce splits across functions;
- three judgement scores on a 1–5 scale (A): **process similarity** across companies (the key to repeatability), **regulatory complexity**, and **digital maturity**.

## Micro-vertical attractiveness

Computed from the data for each micro-vertical:

- companies, distinct sponsors and countries;
- aggregate revenue and employees (disclosed or reported only);
- fragmentation, as the Herfindahl index of revenue among the PE-backed companies;
- labour intensity (employees per $1m revenue);
- consolidation signals (buy-and-build language in the evidence).

Market growth is not estimated: public growth rates for micro-verticals this narrow are rarely comparable across countries, and inventing them would add false precision.

**Large vs repeatable.** *Size* is the modelled AI spend. *Repeatability* blends four components:

- 35% number of companies
- 30% number of sponsors
- 15% number of countries
- 20% process similarity

They are plotted against each other because they are not the same thing.

## The AI workload model

**No revenue-percentage TAMs.** For each company and each of ten workloads, the model multiplies:

> **people in the function** × **loaded cost per person** × **share of tasks AI can take** × **adoption by about year 3**

That gives the labour value addressed. Two outputs follow from it:

- **Recurring AI consumption** = labour value addressed × a consumption ratio.
- **EBITDA impact** = labour value addressed × realisation − AI spend.

Seat-based workloads (knowledge-worker assistants, developer tools) are sized from seats × adoption × price instead, and reported separately from **API and agent consumption**.

**Inputs:**

| Input | Source / basis |
|---|---|
| Employees | Company disclosure or press (D/R). When only revenue is known, revenue ÷ a revenue-per-employee benchmark for the workload profile (E, flagged). Companies with neither are counted but **not sized**. |
| People per function | Workload profile × employees (A). The profiles are listed in the *assumptions* sheet. |
| Loaded cost | Wage of the **delivery country** (cited, in the *assumptions* sheet) × 1.25 on-cost × a function premium (A). The delivery country is the headquarters for domestic businesses. Offshore BPO and IT-services firms use their lowest-wage JAPAC operating country, or India if none is recorded. A non-Japanese company is never priced at the Japanese wage. Companies with no applicable wage are left unsized. Seat-price discounts follow the same country. |
| Share of tasks AI can take | By workload, low/base/high (A). Deliberately conservative relative to published productivity studies. |
| Adoption at maturity | 25% / 45% / 65% of the eligible process by about year 3 of a 4–6-year hold (A). |
| Consumption ratio | 12–18% of the labour value addressed (A). This is anchored on published per-resolution AI-agent prices (about $1–2) against a loaded human cost of $3–15 per contact across JAPAC. |
| Realisation | 25–55% of the addressed labour value turns into EBITDA within the hold, net of change management (A). |

Low and high scenarios move the task share and adoption together, so the range brackets genuine uncertainty rather than a single point. Implementation complexity, data requirements, regulatory constraints and time to production are recorded per workload. The *workload-sizing* sheet shows, for every company, the people in scope, today's process cost, and the AI spend and EBITDA effect for each workload.

**Coverage adjustment (E).** Many private companies publish neither revenue nor headcount, so they cannot be sized from their own data. Left at zero, they would push data-poor micro-verticals down every ranking, whatever their real size.

Each such counted company therefore carries the **40th percentile** of the AI figures of sized peers. The peer group is:

1. its micro-vertical, if it has at least 5 sized peers;
2. otherwise companies in the same vertical *and* workload profile, if there are at least 8.

Otherwise the company stays unsized.

- **Why the 40th percentile.** Companies that publish their scale tend to be the larger ones, so a median of disclosers is biased upward. The 40th percentile offsets that.
- **No wider fallback.** There is deliberately no profile-wide fallback, which would price, for example, advertising agencies as contact centres.

The dashboard shows both figures: *sized* (bottom-up, from the company's own scale) and *incl. peer estimates*, with each micro-vertical's estimated share. Rankings use the latter.

**How to read the totals.** The AI figures are an **annual run-rate at maturity across all vendors**, covering only the companies in this dataset. They are not a single vendor's revenue, not a year-one number, and not extrapolated to companies we did not find.

## Prioritisation

**Micro-verticals (G).** The composite blends five scores:

- 25% size
- 20% EBITDA impact
- 30% repeatability
- 15% feasibility (digital maturity, and the inverse of regulatory complexity)
- 10% speed to value (spend-weighted time to production)

Each score is a percentile within the taxonomy.

**Companies (top 100).** The score blends:

- 35% AI opportunity percentile
- 20% sponsor influence
- 20% micro-vertical repeatability
- 10% public AI or cloud evidence: a recorded signal that actually mentions AI, automation, data science or a cloud provider. Generic "technology" language does not count.
- 10% sponsor leverage (control 100%, significant minority 50%)
- 5% data confidence

Only counted holdings are ranked. Companies carried on a peer estimate rather than their own scale are discounted by 20%.

**Lighthouses (top 20).** These are taken from the top of the company ranking, with three conditions:

- the company is active and has a controlling sponsor in the universe;
- no more than two lighthouses per micro-vertical;
- no more than three per sponsor.

The aim is that each lighthouse proves a play that can travel.

Every weight above is a judgement. The Excel workbook holds all the inputs, so the ranking can be re-weighted.

## Known gaps

- **Firm coverage.** 40 firms, not 100–150. Several firms have far fewer holdings captured than they own, and the Coverage tab says which.
- **Financials.** Private Japanese, Korean and Indian companies often do not publish revenue or headcount. EBITDA and current valuations are almost never public and are not shown.
- **Ownership percentages** are rarely disclosed for consortium and minority deals.
- **Revenue comparability.** A few revenue figures are partial-year (WuXi Clinical, nine months), older than FY2024 (each record shows its fiscal year), or include investment income (Kyobo Life). Two were removed as not being revenue: Tessolve's equalled the investment amount, and Smart Score's was a forecast.
- **Executives.** CIO, CTO and transformation leaders are captured only where companies or reputable press name them publicly.
- **Cloud and AI usage** is captured only where publicly evidenced. Absence on this site is not evidence of absence.
- **Mainland China** holdings are included for completeness. A vendor's GTM should treat them separately, given market-access constraints.

## Reproducing the dataset

`python3 scripts/pe/build.py` rebuilds every output from the cited research files in `src/lib/pe/raw/`, the taxonomy (`taxonomy.json`), the classification (`classification.json`), manual overrides (`overrides.json`) and the model assumptions (`assumptions.json`). The build is deterministic: the same inputs give the same outputs. Merges, warnings and anything dropped are written to `src/lib/pe/build/audit.json`.
