# Microsoft AI strategy and economic architecture (msft-strategy)

As of 2026-12-05. Independent analysis from public sources only: SEC filings, Microsoft IR releases and call transcripts, official blogs, and reputable press. Microsoft's fiscal year ends 30 June, so FY27 Q1 = Jul–Sep 2026 (reported 2026-10-28). Labels follow `SCHEMA.md`: FACT, MSFT-CLAIM, OTHER-CLAIM, INDEPENDENT, ESTIMATE (method shown), HYPOTHESIS. Each claim carries a confidence of H, M or L.

**Method note.** Quarterly numbers come from the Microsoft IR press releases [1]–[6]. Capex, margin, RPO and adoption figures come from the official call transcripts on microsoft.com/investor [7]–[12]. Those pages were read through an extraction tool, so quotes are short excerpts and carry H confidence for the figures and M–H for exact wording. Google Cloud and AWS comparators are reused from the re:Invent study files, as instructed, and their underlying URLs are cited [44][45]. Not re-researched: Phi models, details of the third-party neocloud capacity contracts, Fabric metrics, and GitHub Copilot premium-request pricing (see Gaps).

---

## 0. Key findings

1. **Microsoft's AI economics depend heavily on OpenAI, but the dependence is now hedged. (FACT, H)** Microsoft booked **$24.1B of revenue from OpenAI in FY26** (7.3% of company revenue) [34]. For the Sep-2026 quarter the 10-Q shows **$10.0B, about 10.8%** [35]. About **45% of the $625B commercial RPO** came from OpenAI at Dec-2025 [8]. Microsoft also holds an equity stake of roughly 24–27% [14][34], a model/product IP licence that runs to 2032, and a revenue share from OpenAI that runs to 2030 [13]. All four forms of exposure now survive the loss of exclusivity (April 2026).
2. **Exclusivity is gone, and Microsoft gave it up. (FACT, H)** The Oct-2025 deal kept "Azure API exclusivity until AGI" [14]. Then the Feb-2026 Amazon–OpenAI deal made AWS the "exclusive third-party cloud distribution provider" for OpenAI Frontier [15][42]. The amendment of 2026-04-27 followed: OpenAI "can now serve all its products to customers across any cloud provider," Microsoft's IP licence became non-exclusive, and Microsoft stopped paying OpenAI a revenue share [13][15].
3. **Microsoft is pricing for agents and consumption, not only seats. (FACT, H)**
   - Usage-based billing began in July 2026 [10].
   - Frontier models in Copilot Chat ("GPT Astra and Claude Fable") now *require* metered Copilot Credits [29].
   - An Autopilot agent's account carries a recurring charge of 100 credits ($1) per agent per month, plus consumption [29].
   - The **AI Flex Plan** is a single commitment that spans Copilot Credits, Foundry, GitHub AI and Security Copilot [29].
   - In Nadella's words, the model is "expanding from per-seat subscriptions to include consumption, expanding our TAM and ARPU" [7].
4. **The seat business is real but still early. (FACT/ESTIMATE, H/M)**
   - Microsoft 365 Copilot paid seats rose from 15M (Jan 2026) to over 20M (Apr) to over 30M (Jul) [8][11][10].
   - 15M seats was about 3% of the commercial base [21], which puts 30M at roughly 6% (ESTIMATE).
   - In FY27 Q1 Microsoft declined to update the seat number [7].
   - The $99 E7 bundle (Copilot + E5 + Entra Suite + Agent 365) reached "millions of paid seats" within roughly six months [7][10].
5. **Claude, not Microsoft's own MAI models, does much of the frontier work in Copilot. (FACT, H)** Copilot Cowork was built with Anthropic [23][21], and Claude models ship in Word, Excel, PowerPoint, Chat, Cowork and Copilot Studio [39]. MAI models are deployed in narrower, cost-sensitive roles:
   - MAI Code Flash: 3M GitHub Copilot users in a month.
   - MAI Cyber: more than 40% of the scans in Microsoft's code scanner.
   - Speech and image models [7][20].
6. **Capex is now about three-quarters chips, and the reported figure is being lowered. (FACT, H)**
   - FY27 Q1 capex was **$45.2B**, including $7.4B of finance leases, and "roughly three quarters" went on short-lived CPUs and GPUs [7].
   - Calendar-2026 guidance went from ~$190B (Apr) to ~$175B (Jul), after a lease reclassification, and then to ~$170B (Oct), because of delays in third-party capacity [11][10][7].
   - Datacenter useful lives were extended from 15 to 25 years from FY27 [10].
   - Microsoft also has $329.1B of leases, signed but not yet commenced, that begin in FY27–FY33 [34].
7. **Microsoft has been capacity-constrained since mid-2025. (FACT, H)** Each target date for supply catching up with demand has been pushed back: "first half of our fiscal year" (Jul 2025), then "end of our fiscal year" (Oct 2025), then "at least through 2026" (Apr 2026). In Oct 2026 "Customer demand continues to exceed available supply" [12][9][11][7].
8. **Disclosure was restructured in FY27. (FACT, H)** Intelligent Cloud, Productivity and Business Processes, and More Personal Computing were replaced by **Agents and Infra** ($76.8B, +25%) and **Devices and Consumer** ($15.5B, −3%) [6][16]. Azure revenue is now published in dollars ($33.2B, +48%) [6]. But cloud-infrastructure profitability is no longer visible on its own, because Azure and Microsoft 365 now sit in one segment (INDEPENDENT/HYPOTHESIS, M).

---

## 1. Financials

### 1.1 Six reported quarters (FACT, H unless noted)

| Fiscal qtr (calendar) | Reported | Revenue | Op. income | Microsoft Cloud | Azure growth (cc) | Intelligent Cloud | Commercial RPO (YoY) | Capex incl. finance leases (FL) | Short-lived share | Co. GM / MS Cloud GM | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FY25 Q4 (Apr–Jun 25) | 2025-07-30 | $76.4B (+18%) | $34.3B | $46.7B (+27%) | 39% (39%) | $29.9B (+26%) | $368B (+37%) | $24.2B (FL $6.5B) | <50% ("more than half… long-lived") | 69% / 68% | [1][12] |
| FY26 Q1 (Jul–Sep 25) | 2025-10-29 | $77.7B (+18%) | $38.0B | $49.1B (+26%) | 40% (39%) | $30.9B (+28%) | $392B (+51%) | $34.9B (FL $11.1B) | ~50% | 69% / 68% | [2][9] |
| FY26 Q2 (Oct–Dec 25) | 2026-01-28 | $81.3B (+17%) | $38.3B | $51.5B (+26%) | 39% (38%) | $32.9B (+29%) | $625B (+110%); ~45% OpenAI | $37.5B (FL $6.7B) | ~2/3 | 68% / 67% | [3][8] |
| FY26 Q3 (Jan–Mar 26) | 2026-04-29 | $82.9B (+18%) | $38.4B | $54.5B (+29%) | 40% (39%) | $34.7B (+30%) | $627B (+99%); ex-OpenAI +26% | $31.9B (FL $4.7B) | ~2/3 | 68% / 66% | [4][11] |
| FY26 Q4 (Apr–Jun 26) | 2026-07-29 | $90.0B (+18%) | $40.6B | $59.3B (+27%) | 43% (43%) | $39.3B (+32%) | $678B (+84%); ex-OpenAI +25% | $41.0B (FL $5.6B) | ~2/3 | 67% / 65% | [5][10] |
| FY27 Q1 (Jul–Sep 26) | 2026-10-28 | $92.3B (+19%) | $45.9B (+21%) | $63.9B (+30%) | 48% (48%); **Azure $33.2B** | n/a: Agents and Infra $76.8B (+25%), OI $40.6B; Devices and Consumer $15.5B (−3%), OI $5.4B | $677B (+73%) | $45.2B (FL $7.4B; cash PP&E $39.4B) | ~3/4 | 68% / 66% | [6][7] |

Full years (FACT, H) [5][34]:
- **FY26:** revenue $331.8B (+18%); operating income $155.2B (+21%); Microsoft Cloud $214.4B (+27%, versus $168.9B in FY25); Azure "surpassed $100 billion" (+41%).
- **FY26 additions to property and equipment:** $115.9B, versus $64.6B in FY25.
- **FY26 depreciation:** $34.3B, versus $22.0B.
- **FY25:** Azure "surpassed $75 billion" (+34%) [1].

**Azure guidance against actual results (FACT, H).** Microsoft guided conservatively and beat every time.

| Quarter | Guide (cc) | Actual (cc) | Src |
|---|---|---|---|
| FY26 Q2 | ~37% | 38% | [9] |
| FY26 Q3 | 37–38% | 39% | [8] |
| FY26 Q4 | 39–40% | 43% | [11] |
| FY27 Q1 | ~45% | 48% | [10] |

The FY27 Q2 guide is **49–50%** [7].

**AI contribution to Azure.** Microsoft gave no "points from AI" split in the releases or call excerpts reviewed, so this is a gap. The AI business run-rate was **$13B** at Jan 2025 (+175%) [36] and **above $37B** at Mar 2026 (+123%) [4][11]. No run-rate was given in the FY26 Q4 or FY27 Q1 calls [10][7]. (MSFT-CLAIM, H that it was said)

### 1.2 Capex, depreciation and how capex is reported

- **Quarterly capex including finance leases** (FACT, H) [12][9][8][11][10][7]: $24.2B → $34.9B → $37.5B → $31.9B → $41.0B → $45.2B. ESTIMATE: calendar 2026 to date is $31.9B + $41.0B + $45.2B = $118.1B. Against the ~$170B guide that implies ~$52B in Oct–Dec 2026, consistent with "over $50 billion" [7]. (M)
- **Shift toward short-lived assets** (FACT, H): the short-lived share went from under 50% (Jun-2025 qtr), to ~50%, to ~2/3 for three quarters, to ~3/4 (Sep-2026 qtr). ESTIMATE: FY27 Q1 short-lived spend ≈ 0.75 × $45.2B ≈ **$34B**, mostly GPUs and CPUs that depreciate over 2–6 years [34]. (M)
- **Accounting changes that lower reported intensity** (FACT, H that they were stated):
  - Datacenter useful life extended from 15 to 25 years, effective FY27 [10].
  - The calendar-2026 capex outlook was restated to ~$175B "after the lease reclassification" (Jul 2026), from ~$190B (Apr 2026) [10][11].
  - It was cut again to ~$170B because "some third-party capacity deliveries… were delayed" [7].
  - HYPOTHESIS (M): part of the 2026 guidance decline is definitional or about timing, not a reduction in commitments. Leases not yet commenced were **$329.1B** (FY27–FY33 starts, 1–20-year terms), and total lease obligations including imputed interest were $443.5B at 2026-06-30 [34].
- **Capacity statements** (FACT, H):
  - "remain capacity constrained through the first half of our fiscal year" (2025-07-30) [12]
  - "capacity constrained through at least the end of our fiscal year" (2025-10-29) [9]
  - "demand continues to exceed our supply" (2026-01-28) [8]
  - "remain constrained at least through 2026" (2026-04-29) [11]
  - "Customer demand continues to exceed available supply" (2026-10-28) [7]

### 1.3 Gross margin and operating leverage

- Microsoft Cloud gross margin went 68% → 68% → 67% → 66% → 65% → 66%, with ~65% guided for FY27 Q2 [12][9][8][11][10][7]. Management attributes the decline to AI infrastructure and the sales-mix shift toward Azure [7]. (FACT, H)
- Company gross margin held at 67–69% throughout, and operating income grew at or above revenue in every quarter. Headcount fell 2% year on year at FY26 Q4 [10]. (FACT, H)
- ESTIMATE (M): Agents and Infra operating margin in FY27 Q1 was $40.6B ÷ $76.8B ≈ **53%**. Intelligent Cloud in FY26 was $57.0B ÷ $137.8B ≈ 41% [34]. These are not comparable with AWS (38.7%) or Google Cloud (36.2%) for Q3 2026, because Agents and Infra includes Microsoft 365.

### 1.4 RPO and OpenAI concentration

- **Commercial RPO:** $368B → $392B → $625B → $627B → $678B → $677B [12][9][8][11][10][7].
- The step-up in Dec 2025 reflects OpenAI's incremental $250B Azure contract [9][14]. Hood: "Approximately 45% of our commercial RPO balance is from OpenAI" (2026-01-28) [8]. (FACT, H)
- ESTIMATE (M): 45% × $625B ≈ $281B from OpenAI, leaving ≈ $344B ex-OpenAI. Ex-OpenAI RPO grew 26% and 25% in the next two quarters [11][10], close to the 37% and 51% total-RPO growth rates seen before the OpenAI contract.
- **Duration:** about 2 years (Oct 2025), about 2.5 years (Jan and Apr 2026), 2.3 years (Jul and Oct 2026). About 30% is recognised within 12 months [9][8][11][10][7]. Compare AWS RPO, which has a weighted life of 6.1 years [44]. (FACT, H)
- **Revenue from OpenAI** (related-party disclosure):
  - FY26: $24.1B including revenue share; receivables $6.0B at 2026-06-30 [34] (FACT, H).
  - Sep-2026 quarter: $10.0B; receivables $7.2B [35] (FACT from 10-Q as reported by several outlets, M; the filing itself was not opened).
  - The analyst figure "OpenAI at 11% of revenue in the quarter" was not confirmed by Microsoft on the call [7].
- HYPOTHESIS (M): OpenAI is a large part of the >$37B "AI business" run-rate. Method: FY26 OpenAI revenue of $24.1B averages about $6B a quarter (≈ $24B annualised), roughly two-thirds of $37B. But the two metrics may be defined differently (revenue share versus Azure consumption), and Microsoft does not reconcile them.

### 1.5 Microsoft 365 and Copilot adoption

| Date | Disclosure | Label | Src |
|---|---|---|---|
| 2025-07-30 | Copilot apps >100M MAU; "faster rate than any other new Microsoft 365 suite" | MSFT-CLAIM | [12] |
| 2025-10-29 | M365 Copilot adoption "growing 50% quarter over quarter"; >90% of Fortune 500 "use" it; first-party Copilots >150M MAU; AI features 900M MAU | MSFT-CLAIM | [9] |
| 2026-01-28 | **15M paid M365 Copilot seats**; seat adds +160% YoY (about 3% of commercial seats per CNBC) | FACT / INDEPENDENT | [8][21] |
| 2026-04-29 | **>20M paid seats** | FACT | [11] |
| 2026-07-29 | **>30M paid seats**; E7 "millions of seats" 2 months after launch | FACT / MSFT-CLAIM | [10][34] |
| 2026-10-28 | No seat update ("we did not disclose… an update on the Copilot number"); customers with >50k seats up >8x YoY; Copilot daily users up ~50% QoQ and >5x YoY; usage-based-billing customers +75% QoQ | MSFT-CLAIM | [7] |

- **M365 Commercial cloud growth**, reported (cc) [1]–[6]:

  | FY25 Q4 | FY26 Q1 | FY26 Q2 | FY26 Q3 | FY26 Q4 | FY27 Q1 |
  |---|---|---|---|---|---|
  | +18% (16%) | +17% (15%) | +17% (14%) | +19% (15%) | +14% (16% adj.) | +17% (18%) |

- **ARPU:** "led by E5 and M365 Copilot" [8]; "led by our premium seat-based offerings, including M365 Copilot, E5, and E7" [7]. Paid commercial seats grew about 6% [9][21]. (FACT, H)
- ESTIMATE (L–M): 30M seats × $30 × 12 ≈ **$10.8B** annualised at list price. This is an upper bound, because enterprise discounts and E7 bundling lower the effective price, and Microsoft has not disclosed Copilot revenue.

### 1.6 GitHub Copilot

(MSFT-CLAIM, H that it was said)

| Date | Disclosure | Src |
|---|---|---|
| Jul 2025 | 20M users | [12] |
| Oct 2025 | 26M users | [9] |
| Jan 2026 | 4.7M paid subscribers (+75% YoY) | [8] |
| Apr 2026 | ~140k organisations | [11] |
| Jul 2026 | 50M users | [10] |
| Oct 2026 | Agentic-feature credit consumption more than doubled since usage-based billing; agent PRs up 6x in six months; MAI Code Flash 3M users in a month | [7] |

GitHub revenue is not disclosed.

### 1.7 Comparison with AWS and Google Cloud, same calendar quarters

Comparators are taken from the re:Invent study files [44][45]. They are not re-researched.

| Calendar qtr | Microsoft Cloud | Azure growth | AWS revenue (YoY) / op. inc. | Google Cloud revenue (YoY) / op. inc. | Backlog: MSFT commercial RPO / AWS RPO / GC backlog |
|---|---|---|---|---|---|
| Q2 2025 | $46.7B | +39% | $30.9B (+17.5%) / $10.2B | $13.6B (+32%) / $2.83B | $368B / $195B / $106B |
| Q3 2025 | $49.1B | +40% | $33.0B (+20%) / $11.4B | $15.16B (+34%) / $3.59B | $392B / $200B / $155B |
| Q4 2025 | $51.5B | +39% | $35.6B (+24%) / $12.5B | $17.66B (+48%) / $5.31B | $625B / $244B / $240B |
| Q1 2026 | $54.5B | +40% | $37.6B (+28%) / $14.2B | $20.0B (+63%) / $6.6B | $627B / $364B / $462B |
| Q2 2026 | $59.3B | +43% | $42.2B (+37%) / $16.6B | $24.8B (+82%) / $8.8B | $678B / $496B / $514B |
| Q3 2026 | $63.9B; **Azure $33.2B** | +48% | $46.0B (+39%) / $17.8B | $30.7B (+103%) / $11.1B | $677B / ~$578B / $561B |

**Comparability caveats (INDEPENDENT, H):**
- Microsoft Cloud includes M365 commercial, Dynamics and LinkedIn commercial.
- Google Cloud includes Workspace and, from 2026, TPU system sales.
- Microsoft's FY27 Azure definition moves GitHub cloud and Security Copilot out of Azure, according to secondary commentary [18] (L, not verified against the filing).

**Observations:**
- ESTIMATE (M): in Q3 2026, Azure ($33.2B) was ~72% of AWS revenue and ~108% of Google Cloud revenue. Azure grew +48%, AWS +39% and Google Cloud +103%.
- Synergy shares for Q3 2026: AWS 26%, Microsoft 19%, Google 16% [46]. (INDEPENDENT, H)
- Capex in Q3 2026: Microsoft $45.2B (including leases), Amazon $75.9B cash, Alphabet $51.4B [7][44][45]. (FACT, H)

---

## 2. The OpenAI relationship

### 2.1 Restructured agreement, 2025-10-28 [14] (FACT, H)

- **Stake:** about **27%** of OpenAI Group PBC on an as-converted diluted basis, valued at about **$135B**. Microsoft held 32.5% excluding OpenAI's recent rounds. By 2026-06-30 the stake was described as about 25% [34], and press put it at about 24% by Q3 2026 [35].
- **IP:**
  - Models and products: through **2032**, including post-AGI models, with safety guardrails.
  - Research IP: until the AGI panel verifies AGI or through 2030, whichever comes first.
  - OpenAI's consumer hardware is excluded.
- **AGI:** an OpenAI declaration must be verified by an **independent expert panel**. Microsoft may pursue AGI independently; compute thresholds apply if it uses OpenAI IP before AGI.
- **Exclusivity and compute:**
  - "Azure API exclusivity until AGI."
  - **Microsoft's right of first refusal on compute was removed.**
  - OpenAI contracted an **incremental $250B** of Azure services.
  - Non-API products may run on any cloud.
  - API products developed jointly with third parties are exclusive to Azure.
  - National-security customers may use any cloud.
  - OpenAI may release open-weight models that meet capability criteria.
- **Revenue share:** continues until the panel verifies AGI, with payments stretched over a longer period.

### 2.2 Amendment of 2026-04-27 [13][15] (FACT, H)

- Microsoft's IP licence runs through 2032 but is **non-exclusive**.
- **Microsoft no longer pays a revenue share to OpenAI.**
- OpenAI's payments to Microsoft continue **through 2030** at the same percentage, "independent of OpenAI's technology progress," and are **subject to a total cap**. The cap amount is not disclosed. CNBC, citing an unnamed source, reports the percentage as 20% (OTHER/INDEPENDENT, M).
- "OpenAI can now serve all its products to customers across any cloud provider." Azure remains the "primary cloud partner," and OpenAI products "ship first on Azure" unless Microsoft "cannot and chooses not to support the necessary capabilities."
- CNBC reports the AGI-contingent decision point is gone for Microsoft [15].
- Two days later on the FY26 Q3 call:
  - Nadella: "We have a frontier model, royalty free, with all the IP rights… all the way to '32."
  - Hood pointed to "having the revenue share exist through 2030" [11].
- **Context:**
  - 2026-02-27: Amazon agreed to invest up to $50B in OpenAI. OpenAI expanded its AWS deal by $100B over 8 years, and AWS became exclusive third-party cloud distribution for OpenAI Frontier [42][15].
  - OpenAI models (GPT-5.x, then GPT-6) followed on Bedrock [44].
  - The re:Invent study could not find how this squared with the Oct-2025 API exclusivity. The April amendment is the public answer.

### 2.3 What the other OpenAI compute deals imply

**The deals:**
- Oracle: >$300B over 5 years (reported).
- CoreWeave: ~$22.4B.
- AMD: up to 6 GW.
- Broadcom: 10 GW of custom accelerators from H2 2026.
- NVIDIA: up to $100B investment tied to ~10 GW.
- AWS: $38B (2025-11-03), plus $100B (2026).
- Google Cloud.
- Tunguz estimates roughly $1.15T of hardware and cloud commitments for 2025–2035, with a ±30–50% error margin.

Sources: [26][27][43][42]. INDEPENDENT (M); individual deal figures are reported, not all disclosed.

**Implications:**
- (HYPOTHESIS, M) Microsoft has chosen to be one of several suppliers to OpenAI. Nadella: "We didn't want to just be a hoster for one company and have just a massive book of business with one customer" [24].
- Microsoft keeps economic exposure through equity, the revenue share and Azure consumption, and avoids putting single-tenant GPU capacity on its own balance sheet.
- Risk: ~45% of RPO depended on one counterparty at Dec 2025 [8]. That counterparty is now multi-cloud, and its $250B commitment is long-dated.

### 2.4 Accounting for OpenAI

- **Method:** equity method using **HLBV** (hypothetical liquidation at book value). Since the recapitalisation, Microsoft records "gains or losses based on our share of the change in their net assets" [8][34]. Funding commitment $13.0B, of which $11.9B funded at 2026-06-30 [34]. (FACT, H)
- **Net-income impact by quarter** [2][3][4][5][6]:

  | FY26 Q1 | FY26 Q2 | FY26 Q3 | FY26 Q4 | FY27 Q1 |
  |---|---|---|---|---|
  | −$3.1B | **+$7.6B** (dilution gain from the recapitalisation) | −$14M | +$480M | +$207M |

- FY26 net gains were $6.5B pre-tax, versus FY25 net losses of $4.8B [34]. Non-GAAP results exclude these items. (FACT, H)
- HYPOTHESIS (M): under HLBV, OpenAI's operating losses no longer feed straight into Microsoft's other income. The FY27 Q1 swing from −$3.66B to +$38M of other income [6] reflects this change, not an improvement in OpenAI's profitability.

---

## 3. Anthropic and other third-party models

- **2025-11-18 deal** [40] (FACT, H): Anthropic committed **$30B of Azure compute**, with additional capacity of up to 1 GW. NVIDIA will invest up to $10B and Microsoft up to $5B. Claude comes to Foundry and Copilot.
  - Hood recorded "a $3.2 billion gain from our investment in Anthropic" in FY26 Q4 [10]. (FACT, H that it was said)
  - Anthropic priced its IPO on 2026-11-18 [41]. HYPOTHESIS (M): further mark-to-market in FY27 Q2; the amount depends on Microsoft's actual funded stake, which was not found.
- **Claude in Microsoft 365** (FACT, H):
  - 2025-09-24: Claude Opus 4.1 for Researcher; Sonnet 4 and Opus 4.1 in Copilot Studio. Claude was hosted outside Microsoft-managed environments under Anthropic's terms [37][38].
  - 2026-03-09: **Copilot Cowork** "worked closely with Anthropic" on the technology behind Claude Cowork; "Claude is now available in mainline chat in Copilot" via the Frontier programme [23][21][53].
  - 2026-09-22: Claude Opus 5.5 and GPT-6 Sol rolled out "across Word, Excel, PowerPoint, Chat, Cowork, and Copilot Studio" [39].
  - Frontier models (GPT Astra, Claude Fable) need Copilot Credits [29].
- **Multi-model positioning** (MSFT-CLAIM, H that it was said):
  - Customers using both Anthropic and OpenAI on Foundry: >1,500 (Jan 2026) [8], then doubled quarter on quarter (Apr 2026) [11].
  - Customers building with multiple models: up 5x YoY (Oct 2026) [7].
  - Nadella: "you want, in fact, Anthropic and OpenAI… to compete for your workload, not once a quarter but for every task" [7].
- **Foundry catalogue:** "more than 11,000 models from OpenAI, Anthropic, Mistral, SpaceX[AI] and others" (AR26) [34]. Foundry customers went from 100k (Jul 2026, revenue more than doubled) to 120k (Oct 2026, revenue more than tripled) [10][7]. (MSFT-CLAIM, H that it was said)
  - Gap: Grok, Meta, DeepSeek and Mistral availability dates and SKUs were not re-verified in this brief. See the inventory files.

## 4. Microsoft's own models (MAI) and silicon

- **Organisation** (FACT, M–H):
  - Microsoft AI was formed 2024-03-19 under Mustafa Suleyman (stale; historical) [50].
  - First in-house models: MAI-Voice-1 and MAI-1-preview (2025-08-28) [49], then MAI-Image-1 (Oct 2025) [19].
  - MAI Superintelligence Team announced 2025-11-06 with the goal of "humanist superintelligence" [48].
  - 2026-03-17: a separate Copilot organisation was created under Jacob Andreou, reporting to Nadella, and Suleyman now oversees superintelligence [47][19]. No evidence was found on the internal reasons, and none is inferred here.
- **2026 models** (FACT/MSFT-CLAIM, H):
  - MAI-Transcribe-1 (Apr 2026) [11].
  - Seven models at Build (2026-06-02): **MAI Thinking 1** (medium-size reasoning model, "preferred to Sonnet 4.6" in blind side-by-side tests), MAI Code 1 Flash, MAI Image 2.5 and 2.5 Flash, MAI Transcribe-1.5, MAI Voice 2 and Voice 2 Flash. They are distributed via Foundry, OpenRouter, Fireworks and Baseten. Microsoft says they were trained without distillation and co-designed with **Maia 200** (claimed 1.4x efficiency) [20].
  - FY27 Q1: pre-training of **MAI-Base-2** completed, with claimed "4 to 12 times greater training compute efficiency," as the base for upcoming Thinking, Code and Cyber models [7].
- **Stated goals** (MSFT-CLAIM):
  - "This is all about long term self-sufficiency for Microsoft and our partners" and "Over the next year, stand by for a rapid scale-up in our compute and capabilities" (Suleyman, 2026-06-02) [20].
  - Nadella in 2025 put it differently: "Because we have access to the GPT family, the last thing I want to do is use my flops in a way that is just duplicative" [24].
- **Where MAI is actually used** (FACT, H that it was said):
  - MAI Code Flash: 3M users inside GitHub Copilot in a month.
  - MAI Cyber: "over 40 percent of the scans in our agentic MDASH code scanner, at 18 percent lower cost per scan."
  - Voice, image and transcription in Microsoft products [7][20].
  - Microsoft's Copilot model announcements reviewed (Mar and Sep 2026) name OpenAI and Anthropic models only, not MAI [23][39].
  - INDEPENDENT/HYPOTHESIS (M): MAI fills cost-sensitive and specialised slots, while frontier reasoning in Copilot runs on OpenAI and Anthropic.
- **Silicon** (MSFT-CLAIM, M): Maia 300 "delivers 40 percent more tokens per watt compared to leading GPU-based systems," per the AR26 letter (2026-10-14) [34]. This has not been independently verified.
- **Phi:** not researched in this brief (gap).

## 5. Distribution and pricing model

### 5.1 Price points (FACT, H unless noted)

| Item | Price | Terms | Src |
|---|---|---|---|
| Microsoft 365 Copilot | $30 per user-month (component price cited for E7) | annual | [21] |
| Microsoft 365 E7 "Frontier Suite" (Copilot + Agent 365 + Entra Suite + E5) | **$99** per user-month; $90.45 without Teams | annual; for sale 2026-05-01 | [23][52][21] |
| Agent 365 | **$15** per user-month | GA 2026-05-01 | [23] |
| Copilot Credit, pay-as-you-go | **$0.01** per credit | billed in arrears | [29] |
| Copilot Studio credit pack | $200 per month for 25,000 credits | no rollover | [28] |
| Copilot Credit pre-purchase plan (P3) | 5–8% discount for 300k–15M credits | 1 year, upfront | [29] |
| Autopilot agent account | 100 credits per agent-month (= $1) plus consumption | Frontier programme | [29] |

**Suite prices, effective 2026-07-01** (announced 2025-12-04) [22]:

| SKU | Before | From 2026-07-01 | Change |
|---|---|---|---|
| Microsoft 365 E3 | $36 | $39 | +8% |
| Microsoft 365 E5 | $57 | $60 | +5% |
| Office 365 E3 | $23 | $26 | +13% |
| Business Basic | $6 | $7 | +16% |
| Business Standard | $12.50 | $14 | +12% |
| F1 | $2.25 | $3 | +33% |
| F3 | $8 | $10 | +25% |
| Business Premium, Office 365 E1 | unchanged | unchanged | 0% |

The increases are tied to bundled Defender, Intune, Security Copilot (E5) and "Copilot Chat enhancements."

### 5.2 Seat versus consumption: how the message has evolved (quotes, FACT that said, H)

| Date | Speaker | Quote | Src |
|---|---|---|---|
| 2025-11-12 | Nadella | "the way to think about the per-user business is not just per user, it's per agent… the AI agent needs a computer." | [24] |
| 2026-03-09 | Althoff | "E5 was created pre the agentic world." | [21] |
| 2026-04-29 | Hood | "I start to think about it as a license business plus a consumption business" | [11] |
| 2026-04-29 | Nadella | "seat-based pricing is just entitlement to some consumption right." | [11] |
| 2026-07-29 | Nadella | "evolving our business model beyond per-seat to per-seat-plus-consumption"; usage-based billing began in July | [10] |
| 2026-10-28 | Nadella | "Our business model is expanding from per-seat subscriptions to include consumption, expanding our TAM and ARPU… Typically, IT funds this… as agents take on higher-value work, consumption opens up business-funded demand" | [7] |

How the mechanism works, per the Dec-2026 guide [29] (FACT, H):
- "Everyday AI, including Auto and model selection, is included with the user subscription license (USL), subject to applicable limits."
- "Advanced AI, such as specific frontier models or continued use of a model after hitting a limit, requires usage-based billing."
- Copilot Credits are pooled at tenant level across Cowork, Code, Autopilot, Copilot Studio, Dynamics 365, Power Platform and Work IQ APIs.
- The AI Flex Plan lets one monetary commitment fund Copilot Credits, Foundry, GitHub AI and Security Copilot.
- HYPOTHESIS (M): this is a commercial counterpart to the "fungible fleet". The customer's AI budget becomes interchangeable across Microsoft surfaces in the same way GPU capacity is interchangeable across workloads.

### 5.3 Infrastructure language: "fungible fleet" and "token factory"

All quotes are FACT that they were said (H).

- "We are building a fungible fleet that is being continuously modernized and spans all stages of the AI lifecycle" (2025-10-29) [9].
- "we just need fungibility of the fleet"; "I didn't want to get stuck for four or five years of depreciation on one generation"; "It's not just like, 'I have a token factory'… a lot of the margin structure for us will be in those other things" (2025-11-12) [24].
- "we have one pool, and we want to get the pool to be as efficient and fungible" (2026-10-28) [7].
- "We are advancing the frontier on the cost-to-outcome curve, ensuring every customer can turn tokens into business results" (2026-07-29) [5].
- Fairwater Wisconsin (2025-09-18) and Atlanta (2025-11-12) are connected by an AI WAN into an "AI superfactory" built on GB200 and GB300 [32][33][8]. Azure added "88 new datacenters" in FY26 [34]. (MSFT-CLAIM, H)

---

## 6. Strategic bets

For each bet: evidence, the revenue pool it defends or creates, and where Microsoft commoditises one layer to monetise another. Labels: evidence lines are FACT/MSFT-CLAIM as cited; the assessments are HYPOTHESIS (M) unless stated.

**B1. Copilot as the "operating system for work".**
- Evidence:
  - Ignite 2026: "Copilot is the new operating system for work" [30].
  - Chat, Cowork, Code and Autopilot are unified in one app [7][34].
  - Paid seats went from 15M to >30M [8][10]; E7 has "millions" of seats [7].
- Pool: **defends** the M365 commercial franchise, where Copilot ARPU is layered on a base of hundreds of millions of seats. It **creates** a consumption pool through credits for frontier models and agents.
- Commoditises: the model (GPT and Claude, chosen per task by "Auto").
- Monetises: the seat, context (Work IQ, more than 17 exabytes [34]) and metered credits.
- Risk: seat penetration was about 6% (ESTIMATE) and the seat count went undisclosed in FY27 Q1.

**B2. Agents as users: identity, governance and the control plane (Agent 365, Entra, E7).**
- Evidence:
  - Agent 365 GA at $15 per user [23]; ~40M registered agents (Jul 2026) rising to >50M (Oct 2026) [10][7].
  - Agent accounts with mailbox and OneDrive cost 100 credits per month [29].
  - Althoff: "E5 was created pre the agentic world" [21].
- Pool: **defends** E5 security and identity (the majority of the enterprise base is on E5 per Althoff [21]). It **creates** an agent-governance pool.
- Commoditises: agent frameworks and protocols (A2A and MCP are supported). Monetises: identity, governance and the agent's own workspace.

**B3. Foundry as model aggregator and "multi-model system".**
- Evidence:
  - 11,000+ models [34]; 120k customers with revenue >3x [7].
  - Customers using both Anthropic and OpenAI doubled quarter on quarter [11].
  - Segment named "Agents and Infra," described as "multi-model system" plus Azure infrastructure [16].
- Pool: **creates** inference and tooling consumption.
- Commoditises: models ("the commodity there will be models"; model companies "may have a winner's curse" [24]). Monetises: GPU hours, tokens, evaluation and optimisation tooling.
- Risk: OpenAI models are now on Bedrock and other clouds [13][44], which removes Azure's unique-supply advantage.

**B4. Fungible fleet, Fairwater and pacing of capex.**
- Evidence:
  - About $170B capex in calendar 2026, about three-quarters short-lived [7].
  - $329B of leases not yet commenced [34].
  - Refusal to become a "hoster for one company" [24]; right of first refusal on OpenAI compute given up [14].
- Pool: **defends and grows** Azure, which is now >$100B a year and growing 48%.
- Commoditises GPU-generation risk by pacing purchases and using leases and third-party capacity. Monetises utilisation across first-party, OpenAI, Anthropic and enterprise demand.
- Note: capacity has been constrained for six straight quarters (§1.2).

**B5. OpenAI as a financial position rather than a product dependency.**
- Evidence:
  - $24.1B FY26 revenue from OpenAI [34]; ~45% of RPO [8].
  - ~24–27% equity, IP to 2032, revenue share to 2030 (capped) [13][14].
- Pool: **defends** Azure AI consumption and **captures** OpenAI's growth through equity and revenue share, whichever cloud OpenAI runs on.
- HYPOTHESIS (M): the April 2026 amendment swapped exclusivity for a stable, capped revenue stream and freedom to use other labs. Removing Microsoft's own revenue-share payments to OpenAI should, other things equal, improve Azure OpenAI unit economics.

**B6. MAI self-sufficiency, co-designed with Maia.**
- Evidence: §4. Suleyman's "long term self-sufficiency" [20]; MAI-Base-2 [7]; MAI in GitHub and security scanning [7].
- Pool: **defends margin.** MAI replaces paid third-party tokens in high-volume, cost-sensitive workloads such as code completion, scanning, speech and images. It also gives leverage in negotiations with OpenAI and Anthropic.
- Status: Microsoft calls MAI Thinking 1 medium-sized, and the frontier slots in Copilot still use OpenAI and Anthropic models [20][39].

**B7. GitHub as the software-development control point (Agent HQ).**
- Evidence: 50M users [10]; 4.7M paid [8]; usage-based billing on agentic features [7]; Agent HQ hosts third-party coding agents (Codex, Claude Code) [24][7].
- Pool: **defends** developer mindshare and **creates** agentic credit consumption.
- Commoditises: coding agents. Monetises: the repository, workflow, security scanning (MDASH) and credits.

**B8. Context and data layer (Microsoft IQ: Work IQ, Fabric IQ, Foundry IQ).**
- Evidence: Ignite 2026 framed IQ as helping firms "build, retain and continuously improve your own intelligence" [30]; Work IQ spans more than 17 exabytes [34].
- Pool: **defends** Microsoft 365 and Fabric data gravity.
- Gap: Fabric revenue and customer metrics were not verified in this brief.

**B9. Windows as an agentic OS (weakest evidence).**
- Evidence: 1.6B monthly active Windows devices [34]; MXC adopted by Codex, Claude Code and Meta Muse [7].
- The Devices and Consumer segment fell 3%, and Windows OEM and devices fell 22% in FY27 Q1 [6]. No monetisation evidence was found yet.

**B10. Sovereignty.** AR26 calls control and sovereignty "the defining test… of this era" [34]. Sovereign-cloud SKUs and adoption were not verified here and are left to the inventory files (gap).

### 6.1 Where Microsoft commoditises versus monetises (summary)

| Layer | Stance | Evidence |
|---|---|---|
| Frontier models | Commoditise: multi-model, Auto routing, labs "compete… for every task" | [7][24][39] |
| Agent frameworks and protocols | Commoditise (open frameworks; A2A/MCP support) | [24] |
| Seats (M365, E5/E7) | Monetise: price increases plus premium bundles | [22][23] |
| Consumption (credits, Foundry tokens, GitHub agentic) | Monetise: new pool | [29][7] |
| Identity and governance for agents | Monetise ($15 Agent 365; agent accounts) | [23][29] |
| Infrastructure | Monetise through utilisation; risk spread via leases and third-party capacity | [7][34] |
| OpenAI economics | Monetise as investor, licensee and recipient of revenue share | [13][34] |

---

## 7. Leadership statements over time

These quotes feed the promise ledger. All are FACT that they were said (H) unless noted.

| Date | Speaker | Statement | Src |
|---|---|---|---|
| 2024-03-19 | Microsoft | Suleyman joins to lead Microsoft AI and Copilot (stale; historical) | [50] |
| 2025-01-29 | Nadella | "Our AI business has now surpassed an annual revenue run rate of $13 billion, up 175% year-over-year." | [36] |
| 2025-07-30 | Nadella | "Azure surpassed $75 billion in revenue, up 34 percent" | [1] |
| 2025-07-30 | Hood | "remain capacity constrained through the first half of our fiscal year." | [12] |
| 2025-10-28 | Microsoft | OpenAI: Azure API exclusivity until AGI; IP to 2032; $250B | [14] |
| 2025-10-29 | Nadella | "fungible fleet… continuously modernized" | [9] |
| 2025-10-29 | Hood | "capacity constrained through at least the end of our fiscal year"; FY26 capex growth "higher than FY25" | [9] |
| 2025-11-06 | Suleyman | MAI Superintelligence team; "humanist superintelligence" (via The Verge, M) | [48] |
| 2025-11-12 | Nadella | "per user… it's per agent"; "the commodity there will be models"; "We didn't want to just be a hoster for one company" | [24] |
| 2026-01-28 | Nadella | "we have built an AI business that is larger than some of our biggest franchises that took decades to build." | [8] |
| 2026-01-28 | Hood | "Approximately 45% of our commercial RPO balance is from OpenAI." | [8] |
| 2026-03-09 | Althoff | "E5 was created pre the agentic world." | [21] |
| 2026-04-27 | Microsoft | OpenAI amendment: non-exclusive, revenue share capped to 2030, OpenAI on any cloud | [13] |
| 2026-04-29 | Nadella | "frontier model, royalty free, with all the IP rights… all the way to '32"; "seat-based pricing is just entitlement to some consumption right" | [11] |
| 2026-04-29 | Hood | "remain constrained at least through 2026"; calendar-2026 capex "roughly $190 billion" | [11] |
| 2026-06-02 | Suleyman | "long term self-sufficiency"; "rapid scale-up in our compute and capabilities" over the next year | [20] |
| 2026-07-29 | Nadella | "beyond per-seat to per-seat-plus-consumption"; "Azure surpassed $100 billion" | [10][5] |
| 2026-10-14 | Nadella (AR26 letter) | "we are building a frontier ecosystem that enables others to build more value on top of and through the ecosystem" | [34] |
| 2026-10-28 | Nadella | "expanding from per-seat subscriptions to include consumption, expanding our TAM and ARPU"; "Anthropic and OpenAI… compete for your workload… for every task" | [7] |
| 2026-10-28 | Hood | "Customer demand continues to exceed available supply"; calendar-2026 capex ~"$170 billion" | [7] |
| 2026-11-17 | Nadella (Ignite) | "Copilot is the new operating system for work." | [30] |

The ledger records with verdicts are in `msft-strategy.json`.

---

## 8. What Microsoft got right, and where the evidence is weaker (neutral assessment)

**Got right** (FACT-based, H):
- Azure accelerated for six straight quarters to +48% at $33B a quarter, beating guidance each time.
- Operating margin held near 50% while capex roughly doubled.
- Microsoft converted the OpenAI dependency into a diversified financial position (equity, capped revenue share to 2030, IP to 2032) without giving up primary-cloud status.
- Seat ARPU uplift: price increases, E7 and Copilot.
- A consumption meter is in place before agent usage scales.
- It moved early on multi-model (Claude in Copilot from Sep 2025).

**Weaker or unproven** (FACT/HYPOTHESIS, M):
- Copilot penetration was about 6% of the commercial base at the last disclosure, and the seat count was withheld in FY27 Q1.
- Capacity has been short for six quarters running.
- Backlog is concentrated: ~45% of RPO came from OpenAI at Dec 2025.
- MAI has not yet reached the frontier in Copilot.
- The new segments make cloud-infrastructure profitability less visible.
- Windows and devices revenue is declining.

---

## Gaps

1. The Sept-2026 investor presentation "FY27 Segments and Investor Metrics" returned HTTP 403. The exact Azure and M365 definitions and the recast FY26 Azure dollar figures are taken from secondary commentary (L).
2. The FY27 Q1 10-Q was not opened directly. The $10.0B OpenAI revenue and $7.2B receivable come from consistent press reports of the filing (M).
3. AI contribution to Azure growth ("points from AI") was not found for the six quarters.
4. OpenAI's share of RPO after Dec 2025 has not been disclosed as a percentage. Only "ex-OpenAI" growth rates are available.
5. The revenue-share cap amount and percentage were not disclosed; 20% is from an unnamed CNBC source.
6. Microsoft's funded Anthropic stake and its carrying value were not found. The $3.2B FY26 Q4 gain is from the call.
7. Third-party (neocloud) capacity contracts behind "3P capacity delays" were not verified. Phi models, Fabric metrics, GitHub Copilot premium-request prices and sovereign-cloud SKUs were not researched in this brief.
8. Leadership quotes from 2023 were not re-verified within the search budget. The ledger starts with 2024 historical items.
9. Copilot Cowork GA timing: secondary sources conflict (May versus 16 June 2026). The Microsoft source reviewed shows only the March research preview.

## Sources

1. Microsoft FY25 Q4 press release — Microsoft IR — https://www.microsoft.com/en-us/investor/earnings/fy-2025-q4/press-release-webcast — 2025-07-30
2. Microsoft FY26 Q1 press release — Microsoft IR — https://www.microsoft.com/en-us/investor/earnings/fy-2026-q1/press-release-webcast — 2025-10-29
3. Microsoft FY26 Q2 press release — Microsoft IR — https://www.microsoft.com/en-us/investor/earnings/fy-2026-q2/press-release-webcast — 2026-01-28
4. Microsoft FY26 Q3 press release — Microsoft IR — https://www.microsoft.com/en-us/investor/earnings/fy-2026-q3/press-release-webcast — 2026-04-29
5. Microsoft FY26 Q4 press release — Microsoft IR — https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast — 2026-07-29
6. Microsoft FY27 Q1 press release — Microsoft IR — https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast — 2026-10-28
7. Microsoft FY27 Q1 earnings conference call — Microsoft IR — https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1 — 2026-10-28
8. Microsoft FY26 Q2 earnings conference call — Microsoft IR — https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2 — 2026-01-28
9. Microsoft FY26 Q1 earnings conference call — Microsoft IR — https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q1 — 2025-10-29
10. Microsoft FY26 Q4 earnings conference call — Microsoft IR — https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4 — 2026-07-29
11. Microsoft FY26 Q3 earnings conference call — Microsoft IR — https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3 — 2026-04-29
12. Microsoft FY25 Q4 earnings conference call — Microsoft IR — https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q4 — 2025-07-30
13. The next phase of the Microsoft-OpenAI partnership — Official Microsoft Blog — https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/ — 2026-04-27
14. The next chapter of the Microsoft–OpenAI partnership — Official Microsoft Blog — https://blogs.microsoft.com/blog/2025/10/28/the-next-chapter-of-the-microsoft-openai-partnership/ — 2025-10-28 (OpenAI's version: https://openai.com/index/next-chapter-of-microsoft-openai-partnership/)
15. OpenAI shakes up partnership with Microsoft, capping revenue share payments — CNBC (A. Capoot) — https://www.cnbc.com/2026/04/27/openai-microsoft-partnership-revenue-cap.html — 2026-04-27
16. Microsoft Form 8-K (Item 8.01, segment recast) — SEC EDGAR — https://www.sec.gov/Archives/edgar/data/0000789019/000119312526436149/msft-20261028.htm — 2026-10-28 (refers to 8-K of 2026-09-02, investor deck https://microsoft.gcs-web.com/static-files/6f77f14c-9bdd-49c1-bfa3-1dbe8d872424, not accessible: HTTP 403)
17. (reserved)
18. Commentary on FY27 Azure definition — iTiger — https://www.itiger.com/news/1165030464 — 2026-09 (secondary, L)
19. Microsoft AI — Wikipedia — https://en.wikipedia.org/wiki/Microsoft_AI — accessed 2026-12-05 (used only as an index to primary refs)
20. Building a hillclimbing machine: launching seven new MAI models — Microsoft AI (M. Suleyman) — https://microsoft.ai/news/building-a-hillclimbing-machine-launching-seven-new-mai-models/ — 2026-06-02 (updated 2026-06-08)
21. Microsoft adds higher-priced Office tier with Copilot as it tries to juice sales with AI — CNBC (J. Novet) — https://www.cnbc.com/2026/03/09/microsoft-office-365-e7-copilot-ai.html — 2026-03-09
22. 2026 Microsoft 365 packaging and pricing updates — Microsoft Licensing — https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates — announced 2025-12-04, updated 2026-02-16
23. Powering Frontier Transformation with Copilot and agents — Microsoft Copilot Blog (J. Spataro) — https://www.microsoft.com/en-us/copilot/blog/2026/03/09/powering-frontier-transformation-with-copilot-and-agents/ — 2026-03-09
24. Satya Nadella — How Microsoft is preparing for AGI — Dwarkesh Podcast — https://www.dwarkesh.com/p/satya-nadella-2 — 2025-11-12
25. Microsoft's new Copilot Cowork integrates Anthropic's Claude in rollout of new E7 licensing tier — GeekWire — https://www.geekwire.com/2026/microsofts-new-copilot-cowork-integrates-anthropics-claude-in-rollout-of-new-e7-licensing-tier/ — 2026-03 (headline only)
26. OpenAI has committed to spending $1.15 trillion on hardware & cloud infrastructure 2025–2035 — Tomasz Tunguz — https://tomtunguz.com/openai-hardware-spending-2025-2035/ — 2025 (estimate, ±30–50%)
27. OpenAI–AMD, CoreWeave, Oracle, NVIDIA deals — Construction Dive — https://www.constructiondive.com/news/openai-amd-gpu-infrastructure-partnership-coreweave-oracle-nvidia/802390/ — 2025-10
28. Copilot Studio pricing — Microsoft Azure — https://azure.microsoft.com/en-us/pricing/details/copilot-studio/ — accessed 2026-12-05 (via search extract)
29. Microsoft Copilot Credits Guide, December 2026 — Microsoft — https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf — 2026-12-01
30. Microsoft Ignite 2026: Nadella makes the case — RCP Magazine (C. Paoli) — https://rcpmag.com/articles/2026/11/17/microsoft-ignite-2026-nadella-makes-the-case.aspx — 2026-11-17
31. Nadella once again makes the case for Copilot as the OS for work — Reworked — https://www.reworked.co/digital-workplace/microsoft-ignite-nadella-once-again-makes-the-case-for-copilot-as-the-os-for-work/ — 2026-11 (search extract)
32. Inside the world's most powerful AI datacenter (Fairwater) — Official Microsoft Blog — https://blogs.microsoft.com/blog/2025/09/18/inside-the-worlds-most-powerful-ai-datacenter/ — 2025-09-18
33. Infinite scale: the architecture behind the Azure AI superfactory — Official Microsoft Blog — https://blogs.microsoft.com/blog/2025/11/12/infinite-scale-the-architecture-behind-the-azure-ai-superfactory/ — 2025-11-12
34. Microsoft 2026 Annual Report ("Building the Frontier Ecosystem"; letter dated 2026-10-14, incl. FY26 10-K financial statements) — Microsoft IR — https://www.microsoft.com/investor/reports/ar26/index.html — 2026-10
35. Microsoft made $10bn from OpenAI last quarter, 11% of its revenue — The Next Web — https://thenextweb.com/news/microsoft-openai-revenue-10bn-quarter — 2026-10-29; also MediaPost https://www.mediapost.com/publications/article/419080/microsoft-generated-10b-in-revenue-from-openai.html and 24/7 Wall St https://247wallst.com/investing/2026/10/29/openai-now-makes-up-11-of-microsofts-revenue/
36. Microsoft FY25 Q2 earnings call transcript — Microsoft — https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/TranscriptFY25Q2 — 2025-01-29 (stale; historical); Fortune https://fortune.com/2025/01/30/microsofts-ai-business-has-topped-an-annual-revenue-run-rate-of-13-billion/
37. Expanding model choice in Microsoft 365 Copilot — Microsoft 365 Blog — https://www.microsoft.com/en-us/microsoft-365/blog/2025/09/24/expanding-model-choice-in-microsoft-365-copilot/ — 2025-09-24
38. Anthropic joins the multi-model lineup in Microsoft Copilot Studio — Microsoft Copilot Blog — https://www.microsoft.com/en-us/copilot/blog/copilot-studio/anthropic-joins-the-multi-model-lineup-in-microsoft-copilot-studio/ — 2025-09-24
39. More Models, One Copilot — Microsoft Copilot Blog (Tech Community) — https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/more-models-one-copilot/4559035 — 2026-09-22
40. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Official Microsoft Blog — https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/ — 2025-11-18 (verified in re:Invent study aws-strategy [50])
41. Anthropic prices initial public offering — Anthropic — https://www.anthropic.com/news/anthropic-prices-initial-public-offering — 2026-11-18 (via aws-strategy [47])
42. OpenAI and Amazon partnership — OpenAI — https://openai.com/index/amazon-partnership/ — 2026-02-27 (via aws-strategy [23])
43. AWS and OpenAI announce multi-year strategic partnership ($38B) — About Amazon — https://www.aboutamazon.com/news/aws/aws-open-ai-workloads-compute-infrastructure — 2025-11-03 (via aws-strategy [20])
44. AWS comparators — re:Invent study `aws-strategy.md` §1.1, underlying: Amazon Q3 2026 release https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ (2026-10-29), Amazon 10-Q https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm (2026-10-30), Q2 2026 release https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Second-Quarter-Results/ (2026-07-30), Q1 2026 https://www.aboutamazon.com/md/news/company-news/amazon-earnings-q1-2026-report (2026-04-29), Q4 2025 https://aboutamazon.com/news/company-news/amazon-earnings-q4-2025-report (2026-02-05)
45. Google Cloud comparators — re:Invent study `ledger-google.md` §2.1 and `google-portfolio.md`, underlying: Alphabet 8-K Ex. 99.1 Q3 2026 https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm (2026-10-28), Q2 2026 https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000066/googexhibit991q22026.htm (2026-07-22), Q1 2026 https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000043/googexhibit991q12026.htm (2026-04-29), Q4 2025 remarks https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/ (2026-02-04), Q3 2025 remarks https://blog.google/inside-google/message-ceo/alphabet-earnings-q3-2025/ (2025-10-29), Q2 2025 transcript https://www.fool.com/earnings/call-transcripts/2025/07/23/alphabet-googl-q2-2025-earnings-call-transcript/ (2025-07-23), Q3 2026 transcript https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
46. Cloud Market Growth Rate Surges to Well Over 50% per Year; Q3 Revenues Reach $168 Billion — Synergy Research Group — https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion — 2026-10-29
47. Announcing Copilot leadership update — Official Microsoft Blog — https://blogs.microsoft.com/blog/2026/03/17/announcing-copilot-leadership-update/ — 2026-03-17 (via Wikipedia index; not fetched directly, M)
48. Microsoft AI announces humanist superintelligence team — The Verge — https://www.theverge.com/news/815619/microsoft-ai-humanist-superintelligence — 2025-11-06 (via Wikipedia index, M)
49. Microsoft in-house AI models launch (MAI-Voice-1, MAI-1-preview) — The Verge — https://www.theverge.com/news/767809/microsoft-in-house-ai-models-launch-openai — 2025-08-28 (via Wikipedia index, M)
50. Mustafa Suleyman, DeepMind and Inflection co-founder, joins Microsoft to lead Copilot — Official Microsoft Blog — https://blogs.microsoft.com/blog/2024/03/19/mustafa-suleyman-deepmind-and-inflection-co-founder-joins-microsoft-to-lead-copilot/ — 2024-03-19 (stale; historical)
51. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community — https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295 — 2026-05 (search result; not fetched)
52. Microsoft 365 Enterprise plans and pricing — Microsoft — https://www.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-plans-and-pricing — accessed 2026-12-05 (via search extract)
53. Microsoft debuts Copilot Cowork built with Anthropic's help and E7 software suite — Fortune — https://fortune.com/2026/03/09/microsoft-copilot-cowork-ai-agents-anthropic-e7-m365-saas/ — 2026-03-09 (headline only)
54. At Ignite 2026, Microsoft makes case to be your work operating system, intelligence layer — Constellation Research — https://www.constellationr.com/insights/news/ignite-2026-microsoft-makes-case-be-your-work-operating-system-intelligence-layer — 2026-11 (search result; not fetched)
