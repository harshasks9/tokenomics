# Pricing, quotas and SLAs: Microsoft vs Google Cloud AI (as of 2026-12-05)

Agent: `pricing`. All prices are USD list prices checked on 2026-12-05 against official Microsoft, Google, GitHub and Anthropic pages, the Azure Retail Prices API, or official announcements. Machine-readable records are in `pricing.json`: 1,293 price records, 49 quota/SLA records, 19 facts and 11 gaps. Everything is labelled FACT unless marked ESTIMATE. Base regions are eastus2 (Azure) and us-central1/global (Google).

Azure pricing pages load prices in the browser. Values here were read from each page's embedded per-region price data (us-east-2 for Global, US Data Zone and Regional; sweden-central for EU Data Zone) and checked against the Azure Retail Prices API [1][2]. Google and Anthropic model, agent-runtime and Code Assist numbers are reused from the re:Invent register (`src/lib/reinvent-2026/research/pricing.json`, same date), with its source URLs cited. The Anthropic page was re-checked and is unchanged [4].

## Headline findings

1. **OpenAI's flagship costs 2x Claude and about 2.7x Gemini per token.**
   - GPT-6.2 Astra (Global): $8 input / $40 output per 1M tokens.
   - Claude Opus 5.5: $4 / $20, the same on Foundry, Vertex, Bedrock and Anthropic 1P.
   - Gemini 4 Neon: $3 / $15.
   - In the workhorse tier, GPT-6.2 Sol and Claude Sonnet 5.5 both cost $2 / $10, and Gemini 4 Hydrogen costs $1.50 / $7.50 [1][4][30].
2. **Microsoft charges more for EU data residency on GPT-6.x.** EU Data Zone costs 1.2x Global, against 1.1x for the US Data Zone (GPT-6.2 Astra: $9.60/$48 in the EU, $8.80/$44 in the US). EU Data Zone PTUs cost $1.20/hr and $312/month, against $1.10 and $286 in the US. GPT-5.x Data Zone is 1.1x in both zones. Vertex non-global endpoints are +10% everywhere [1][30].
3. **Claude costs the same in Microsoft Foundry as everywhere else.** Foundry bills Claude through Azure Marketplace in Claude Consumption Units ($0.01 each) at Anthropic's standard rates. The US Data Zone costs 1.1x, matching `inference_geo: us` [4].
4. **Microsoft's 2026 price moves.**
   - On 2026-07-01, M365 E3 rose from $36 to $39, E5 from $57 to $60, O365 E3 from $23 to $26, Business Standard from $12.50 to $14 and F3 from $8 to $10 [11].
   - M365 E7 launched at $99 and Agent 365 at $15 standalone [15].
   - Copilot Business is on promotion at $18 (list $21) until 2026-12-31 [13].
   - Advanced Copilot features (Cowork, Code, Autopilot, Work IQ APIs) are now billed in Copilot Credits on top of the $30 seat [13].
   - GitHub Copilot moved to usage-based AI credits ($0.01 each) from 2026-06-01 and added a $100 Max plan [19][20].
5. **Gemini is bundled into Workspace; Copilot is still an add-on.** Workspace Business Starter, Standard and Plus cost $7, $14 and $22 on an annual plan, with Gemini included since January 2025 [23]. The cheapest Microsoft enterprise knowledge-worker bundle with full Copilot costs $69/user-month (E3 + Copilot).
6. **Microsoft has a latency SLA; Google's was not captured.** The December 2026 Microsoft SLA adds a financially backed latency SLA: at least 99% of minutes at or above the model's tokens/sec target, for Provisioned Managed and Priority Processing deployments. This sits on top of a 99.9% availability SLA for Foundry Models and Foundry Agent Service. M365 Copilot's SLA is 99.5% [22]. No Vertex/Gemini SLA was captured in either register.
7. **The quota systems differ.**
   - Azure gives each subscription a tier (Tier 0 to Tier 6) that auto-upgrades with usage and EA status. GPT-6.2 Astra Global Standard starts at 250K TPM / 250 RPM in Tier 1 and reaches 15M TPM in Tier 6. Data Zone limits are about one-third of Global [21].
   - Vertex Standard PayGo grants org-level throughput by spend tier: 500K to 10M TPM for Pro-class models and 2M to 50M for Flash-class. It is not a hard cap [31].

## 1. Model inference

### 1a. Azure OpenAI in Foundry Models (per 1M tokens, Global Standard, short-context band) [1][2]

| Model | Input | Cached input | Cache write 30 min / 12 h | Output | US Data Zone in/out | EU Data Zone in/out | Flex in/out | Priority in/out |
|---|---|---|---|---|---|---|---|---|
| GPT-6.2 Astra (flagship) | 8.00 | 0.40 | 10 / 20 | 40.00 | 8.80 / 44 | **9.60 / 48** | not on page* | — |
| GPT-6.2 Sol | 2.00 | 0.10 | 2.50 / 5 | 10.00 | 2.20 / 11 | 2.40 / 12 | not on page* | — |
| GPT-6.1 Terra | 1.00 | 0.05 | 1.25 / 2.50 | 5.00 | 1.10 / 5.50 | 1.20 / 6 | — | — |
| GPT-6 Astra | 10.00 | 1.00 | 12.50 / 25 | 50.00 | 11 / 55 | 12 / 60 | 5 / 25 | — |
| GPT-6 Sol | 2.00 | 0.20 | 2.50 / 5 | 10.00 | 2.20 / 11 | 2.40 / 12 | 1 / 5 | 4 / 20 |
| GPT-6 Luna | 0.10 | 0.01 | 0.125 / 0.25 | 0.50 | 0.11 / 0.55 | 0.12 / 0.60 | 0.05 / 0.25 | — |
| GPT-5.6 Sol / Terra / Luna | 4 / 2 / 0.20 | 0.40 / 0.20 / 0.02 | 5 / 2.50 / 0.25 | 20 / 12 / 1.20 | 1.1x | 1.1x | 0.5x | 2x (Sol, Terra) |
| GPT-5.5 | 5.00 | 0.50 | — | 30.00 | 5.50 / 33 | 5.50 / 33 | 2.50 in (API meter) | 12.50 / 75 |
| GPT-5.4 (<272K) | 2.50 | 0.25 | — | 15.00 | 2.75 / 16.50 | same | — | 5 / 30; **batch 1.25 / 7.50** |
| GPT-5.4 mini / nano | 0.75 / 0.20 | 0.075 / 0.02 | — | 4.50 / 1.25 | 0.825 / 4.95 (mini) | same | — | mini 1.50 / 9; mini batch 0.375 / 2.25 |
| GPT-5 / mini / nano | 1.25 / 0.25 / 0.05 | 0.125 / 0.025 / 0.005 | — | 10 / 2 / 0.40 | 1.1x | same | — | GPT-5 batch 0.625 / 5 |
| GPT-5.4 Pro | 30.00 | — | — | 180.00 | — | — | — | — |
| o3 / o4-mini (reasoning) | 2.00 / 1.10 | 0.50 / 0.275 | — | 8.00 / 4.40 | 2.20 / 8.80; 1.21 / 4.84 | — | — | batch 1 / 4; 0.55 / 2.20 |
| o3-deep-research | 10.00 | 2.50 | — | 40.00 | — | — | — | — |
| gpt-oss-120b | 0.15 | — | — | 0.60 | — | — | — | — |

\*The page shows no Flex column for GPT-6.2, but the Retail Prices API lists GPT-6.2 Flex Global meters at 50% (Astra $4/$20; Sol $1/$5). Treat them as published meters of uncertain availability [2].

Notes:
- **Long context** costs about 2x input and 1.5x output (GPT-6.2 Astra $16/$60) [1].
- **Regional deployment** is not offered for GPT-6.x. Where it exists (GPT-5.6 and older), it costs about 1.1x Global [1].
- **Batch** is 50% of Global Standard with a 24-hour turnaround. It is listed for GPT-5.4, GPT-5, o-series and GPT-4.1, and the Retail API also has GPT-5.5 batch meters at $2.50/$15 [1][2].
- **12-hour cache writes** have been billed at their own rate since 2026-11-01 [1].
- **Realtime, voice, image and embeddings** [1]:
  - GPT-Realtime-2.1: text $4 / $24, audio $32 / $64, cached $0.40.
  - GPT-Realtime-2.1 mini: audio $10 / $20.
  - GPT-Live: $3.00 per unit-hour (Data Zone $3.30).
  - GPT-Transcribe: $0.27 per hour.
  - GPT-Image-2: text in $5, image in $8, image out $30.
  - Sora 2: $0.10 per second at 720p.
  - text-embedding-3-large: $0.143 per 1M tokens (eastus2; the Global meter is lower).
  - Built-in tools: File Search $2.50 per 1K calls plus $0.11/GB-day; Code Interpreter $0.033 per session.

### 1b. Provisioned Throughput Units (PTU) [1][2]

| Deployment | Min PTUs | Hourly | Monthly reservation | Annual reservation (per-month equivalent) |
|---|---|---|---|---|
| Global | 15 | $1.00 | $260 | $2,652 ($221) |
| US Data Zone | 15 | $1.10 | $286 | $2,916 ($243) |
| EU Data Zone (swedencentral) | 15 | $1.20 | $312 | $3,180 ($265) |
| Regional eastus2 | 50 (25 for mini/nano and o-mini) | $2.00 | $286 | $2,916 |
| Regional swedencentral / japaneast | 50 | $2.36 / $2.46 | $338 / $352 | $3,444 / $3,588 |

ESTIMATE:
- An annual Global reservation costs 15% less than the monthly reservation and 70% less than paying hourly ($730/month).
- The minimum annual Global commitment is 15 × $2,652 = $39,780.

PTU rows exist for GPT-6 Astra/Sol, GPT-5.6, GPT-5.5, GPT-5.4, GPT-5.x, o3, o4-mini and GPT-4.1. **No GPT-6.2 PTU row was shown.** MAI-DS-R1 PTU requires a 100-PTU minimum at $1.00/hr or $260/month [3]. Google Vertex Provisioned Throughput prices were not captured in either register (see Gaps).

### 1c. Claude across channels (per 1M tokens, global) [4][5][6]

| Model | Foundry Global (Azure Marketplace, CCU) | Foundry US Data Zone | Anthropic 1P | Vertex AI global | Bedrock global | Cache hit | Batch (1P / Vertex) |
|---|---|---|---|---|---|---|---|
| Fable 5.2 | 8 / 40 | 8.80 / 44 | 8 / 40 | 8 / 40 | — | 0.20 | 4/20 · 4/20 |
| Opus 5.5 | 4 / 20 | 4.40 / 22 | 4 / 20 | 4 / 20 | 4 / 20 | 0.20 | 2/10 · 2.50/12.50 (Vertex anomaly) |
| Sonnet 5.5 | 2 / 10 | 2.20 / 11 | 2 / 10 | 2 / 10 | 2 / 10 | 0.10 | 1/5 · 1/5 |
| Haiku 5.5 (≤100K) | 0.10 / 0.50 | 0.11 / 0.55 | 0.10 / 0.50 | 0.10 / 0.50 | 0.10 / 0.50 | 0.01 | 0.05/0.25 · 0.05/0.25 |

How Claude is billed on Foundry:
- Usage is rated in USD at Anthropic's rates.
- Negotiated discounts reduce the number of CCUs metered.
- Billing is postpaid, with hourly metering to Azure Marketplace and one CCU line item on the Azure bill [4].

Whether Claude batch is available on Foundry, and the list of Foundry regions for Claude, were not confirmed.

### 1d. Microsoft first-party (MAI) and other Foundry models [3][2]

| Model | Input | Cached | Output | Note |
|---|---|---|---|---|
| MAI-Thinking-1 (Global) | 2.00 | 0.20 | 8.00 | up to 1.25x in some regions |
| MAI-Cyber-1 Flash | 0.60 | 0.06 | 3.50 | |
| MAI-DS-R1 Global / Regional | 1.35 / 1.485 | — | 5.40 / 5.94 | PTU min 100 |
| MAI-Code-2-Flash | 0.05 | 0.005 | 0.25 | Retail API meter only (confidence M) |
| MAI-Image-2.5 / Flash / Pro | text 5 / 1.75 / 5 | — | image 47 / 19.50 / 106 | |
| MAI-Transcribe-2 | $0.54 per audio hour | | | API meter only |
| Phi-4 / Phi-4-mini | 0.125 / 0.075 | — | 0.50 / 0.30 | |
| Managed compute (Global) | A100 $3.95, H100 $7.91, H200 $9.10, MI300 $7.91 per GPU-hour | | | |

Google comparators on Vertex (global; non-global +10%) [30]:
- Gemini 4 Neon: $3 / $15.
- Gemini 4 Hydrogen: $1.50 / $7.50.
- Gemini 4 Carbon/Argon: $4 / $20. The promotion ended 2026-11-30.
- Gemini 3.8 Flash: $0.75 / $3.75, rising to $1.50 / $7.50 on 2027-01-01.
- Priority costs 1.8x and batch/Flex 0.5x.

## 2. Agents, retrieval and data platform

| Component | Microsoft (eastus2) | Google (us-central1) |
|---|---|---|
| Agent runtime CPU | Foundry hosted agents $0.0994/vCPU-hr [7] | Agent Compute $0.085/vCPU-hr; 1-yr $0.0765 [29] |
| Runtime memory | $0.0118/GiB-hr [7] | $0.009/GiB-hr [29] |
| Code sandbox | Code Interpreter $0.033/session [7] | Agent Compute rates [29] |
| Web grounding | Web Search / Custom Search tool $14 per 1K transactions; Foundry Web Grounding meter $14/1K [7][2] | Grounding with Google Search $14/1K after 5,000 free/month [30] |
| File / vector store for agents | File Search $0.11/GB-day (1 GB free) [7] | Memory Bank/Sessions $0.30/GiB-month [29] |
| Agent memory | No price on page (gap) | Memory Bank reads $0.085/3M, writes $0.085/1M [29] |
| Enterprise search | Azure AI Search serverless $0.24/CU-hr + $0.20/GB-month; Basic $0.101/hr ($73.73/month); S1 $0.336/hr ($245); S2 $1.344; S3 $2.688; L1 $3.839; L2 $7.677 per scale unit-hr; semantic ranker $1/1K (1K free); agentic retrieval $0.022/1M tokens (50M free) plus planning $0.10/1M [8] | Agent Search Standard $1.50/1K queries, Enterprise $4/1K (re:Invent register) |
| Operational DB with vectors | Cosmos DB autoscale $0.012 per 100 RU/s-hr; storage $0.25/GB-month; reserved -20%/-30% [10] | AlloyDB/Spanner not captured |
| Analytics capacity | Fabric F2 $0.36/hr ($262.80/month) PAYG, $156.33/month reserved; F64 $11.52/hr ($8,409.60/month), $5,002.67/month reserved (−40.5%) [9] | BigQuery Standard $0.04, Enterprise $0.06, Enterprise Plus $0.10 per slot-hr; CUD 1y/3y −10%/−20%; Enterprise resource CUD 3y $0.036; on-demand $6.25/TiB (1 TiB free) [28] |

Fabric capacity per month (PAYG / 1-yr reservation) [9]:

| SKU | F2 | F4 | F8 | F16 | F32 | F64 |
|---|---|---|---|---|---|---|
| PAYG | $262.80 | $525.60 | $1,051.20 | $2,102.40 | $4,204.80 | $8,409.60 |
| Reserved | $156.33 | $312.67 | $625.33 | $1,250.67 | $2,501.33 | $5,002.67 |

## 3. Seats and agents

### 3a. Microsoft 365 suites (US list, per user-month, annual; effective 2026-07-01) [11][12]

| SKU | Old | New | Change |
|---|---|---|---|
| Microsoft 365 E3 | $36.00 | **$39.00** | +8% |
| Microsoft 365 E5 | $57.00 | **$60.00** | +5% |
| Office 365 E3 / E5 | $23 / $38 | $26 / $41 | +13% / +8% |
| Microsoft 365 E3 / E5 (no Teams) | $27.45 / $48.45 | $30.45 / $51.45 | +11% / +6% |
| Business Basic / Standard / Premium | $6 / $12.50 / $22 | $7 / $14 / $22 | +16% / +12% / 0 |
| F1 / F3 | $2.25 / $8 | $3 / $10 | +33% / +25% |
| Microsoft 365 E7 (E5 + Copilot + Agent 365 + Entra Suite) | — | **$99** | GA 2026-05-01; unchanged in July [15] |

Existing customers move to the new prices at their first renewal after 2026-07-01. Nonprofit pricing follows at a 60–75% discount [12].

### 3b. Copilot and agent licensing

| Item | Price | Terms |
|---|---|---|
| Microsoft 365 Copilot (enterprise) | **$30** per user-month | Annual, paid yearly. Chat and in-app Copilot are included. Cowork, Code, Autopilot and Work IQ APIs are billed in Copilot Credits [14][13] |
| Microsoft 365 Copilot Business (≤300 users) | $21 list; **$18 promo**; $25.20 monthly | Promotion runs 2026-07-01 to 2026-12-31, first year only [13] |
| Business Standard / Premium with Copilot (page bundles) | $23.50 / $32.00 paid yearly | Promotional and inconsistent with the component sums (confidence M) [13] |
| Copilot Chat | $0 | Included with eligible M365 plans; custom agents are metered [13] |
| Agent 365 | $15 per user-month | Standalone; included in E7 [15] |
| Copilot Studio | $200 per 25,000-credit pack per month ($0.008/credit); PAYG $0.01/credit; pre-purchase saves up to 20% [16][2] | |
| Copilot Credits consumed [17] | Classic answer 1; generative answer 2; agent action 5; tenant-graph grounding 10; 100 agent-flow actions 13; premium AI tools 10 per 1K tokens; content processing 8 per page | **No charge when used by an M365 Copilot-licensed user** (standard harness) |
| Security Copilot | Provisioned $4 per SCU-hour; overage/PAYG $6 per SCU [2] | E5 and E7 include 400 SCUs/month per 1,000 users, capped at 10,000 [18] |
| Dragon Copilot | Seat price not public; PAYG consumption meters only ($0.01 physician unit, $0.10 radiology unit) [2] | contact sales |
| Dynamics 365 agents | not captured | — |

### 3c. GitHub Copilot (usage-based AI credits from 2026-06-01; 1 credit = $0.01) [19][20][2]

| Plan | Price (per user-month) | Included usage |
|---|---|---|
| Free | $0 | 2,000 completions; limited chat and agent use |
| Pro | $10 | $15 of AI credits ($10 base + $5 flex) |
| Pro+ | $39 | $70 of AI credits |
| **Max (new)** | $100 | $200 of AI credits |
| Business | $19 | 1,900 credits/user/month, pooled; unlimited completions |
| Enterprise | $39 | 3,900 credits/user/month, pooled; requires GitHub Enterprise Cloud |

Premium requests ($0.04) are now a legacy meter [20][2].

### 3d. Google seats

| Item | Price | Terms |
|---|---|---|
| Workspace Business Starter / Standard / Plus | **$7 / $14 / $22** (annual); $8.40 / $16.80 / $26.40 (Flexible) | Gemini included. Max 300 users. New-customer prices from 2025-01-16; existing customers from 2025-03-17 (>10 users) or 2025-07-07 (1–10 users) [23] |
| Workspace Enterprise Standard / Plus | Contact sales | No published list price [23] |
| Gemini Enterprise Business | from $21 per seat-month | 1–500 users (confidence M: price read from Google's localized page; English page renders it client-side) [24][25] |
| Gemini Enterprise Standard / Plus | from $30 (Standard); Plus contact sales | Includes Gemini Code Assist and third-party agents (confidence M) [24][25] |
| Gemini Code Assist Standard / Enterprise | $19 / $45 annual; $22.80 / $54 monthly | Gemini CLI included [26] |
| Google AI Plus / Pro / Ultra / Ultra (top) | $7.99 / $19.99 / **$100 (new)** / **$200 (cut from $250)** | Consumer plans that include Jules and Antigravity at increasing limits. Changed 2026-05-19 [27] |

### 3e. Seat economics (ESTIMATE: US annual list × 12; excludes taxes, discounts, usage-based credits and agent compute)

| Scenario | Microsoft | $/user-year | Google | $/user-year |
|---|---|---|---|---|
| SMB knowledge worker | Business Standard $14 + Copilot Business $21 | **$420** ($384 on the $18 promo) | Workspace Business Standard (Gemini included) | **$168** |
| SMB, premium tier | Business Premium $22 + Copilot Business $21 | $516 | Workspace Business Plus (Gemini included) | $264 |
| Enterprise knowledge worker | M365 E3 $39 + M365 Copilot $30 | **$828** | Workspace Business Plus + Gemini Enterprise Business ($22 + $21)† | $516 |
| Enterprise premium/security | M365 E5 $60 + Copilot $30 | **$1,080** | Workspace Business Plus + Gemini Enterprise Standard ($22 + $30)† | $624 |
| Enterprise "frontier" | M365 E7 $99 (incl. Agent 365) | $1,188 | Gemini Enterprise Plus / Workspace Enterprise Plus | not published |
| Same, à la carte | E5 + Copilot + Agent 365 ($105) | $1,260 | — | — |

†Public-list proxies only. Workspace Enterprise Standard and Plus are contact-sales and Business Plus is capped at 300 users, so the enterprise rows are not like-for-like. Microsoft totals exclude Copilot Credits for Cowork, Code and Autopilot.

Coding seats (ESTIMATE, annual list × 12):

| Tier | GitHub Copilot | $/user-year | Gemini Code Assist | $/user-year |
|---|---|---|---|---|
| Team/standard | Business $19 (1,900 credits/month) | **$228** | Standard $19 (annual) | **$228** |
| Enterprise | Enterprise $39 (3,900 credits/month; plus GitHub Enterprise Cloud licence) | **$468** + GHEC | Enterprise $45 (annual) / $54 (monthly) | **$540** / $648 |
| Individual power user | Max $100 ($200 of credits) | $1,200 | Google AI Ultra $100 (Antigravity, Jules) | $1,200 |

## 4. Quotas and SLAs

| Item | Microsoft | Google |
|---|---|---|
| Default throughput, flagship model | GPT-6.2 Astra Global Standard: Tier 1 250K TPM / 250 RPM; T2 1M; T3 2.5M; T4 7M; T5 10M; T6 15M TPM. Data Zone: T1 100K up to T6 5M. The same limits apply to GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna [21] | Gemini Pro-class Standard PayGo (org-level, global endpoint): T1 500K, T2 1M, T3 2M, T4 10M TPM by 30-day spend ($10 to >$50K); Flash-class 2M–50M. Not a hard cap [31] |
| GPT-5.5 / GPT-5.4 | GPT-5.5: 1M TPM (T1) to 15M (T6). GPT-5.4: 250K TPM / 2,500 RPM (T1) to 15M TPM / 150K RPM (T6) [21] | — |
| How tiers move | Auto-upgrade by consumption, payment history and EA/MCA-E status (opt-out possible). Tier 0 (free) cannot request increases. Increases via request form or Foundry portal (preview), reviewed case by case [21] | Spend-based tier; Flex/Deferred 3,000 RPM per project per base model [31][32] |
| Latency-consistency threshold | "Usage tier" per model per tenant per month: GPT-5.5 and GPT-5.6-sol 25B tokens, GPT-5.4 50B. Above it, latency can exceed 2x [21] | — |
| Batch quota | Global batch enqueued tokens for GPT-5.5/5.4: 5B (EA/MCA-E), 200M default, 50M credit card [21] | Batch at 0.5x; quota not captured |
| Availability SLA | Foundry Models (sold by Azure) and Foundry Agent Service: 99.9% (10% credit below 99.9%, 25% below 99%); the Developer tier is excluded [22] | Not captured |
| Latency SLA | Provisioned Managed and Priority Processing: at least 99% of minutes at or above the per-model tokens/sec target (P50 per 5 min or 1-min average); 10% credit [22] | None found |
| Seat-service SLA | M365 Copilot 99.5% (25/50/100% credits); Copilot Studio 99.9% [22] | Workspace/Gemini Enterprise SLA not captured |
| Agent runtime limits | — | Agent Runtime: 90 query RPM, 100 runtimes per project, Memory Bank 100 write RPM (re:Invent register) [32] |

## Gaps

- **Google seats:** Workspace Enterprise Standard/Plus and Gemini Enterprise Plus prices are contact-sales. Gemini Enterprise Business ($21) and Standard ($30) come from a localized Google page (confidence M), and Gemini Enterprise Pay-as-you-go unit rates were not captured. Jules and Antigravity enterprise or standalone pricing was not found; only the consumer AI plans were.
- **SLAs:** Vertex AI / Gemini API, Workspace and Gemini Enterprise SLAs were not captured, so the latency-SLA comparison is one-sided.
- **Provisioned throughput:** Vertex GSU prices were not captured. The Azure PTU table has no GPT-6.2 row, and tokens-per-PTU was not captured. The per-model latency targets behind the Foundry latency SLA were not captured.
- **Microsoft agents and seats:**
  - Foundry agent Memory has no published price.
  - Dynamics 365 agent pricing and Dragon Copilot seat pricing were not captured.
  - M365 Copilot service limits were not captured.
  - The GitHub Enterprise Cloud seat price was not re-verified.
  - Microsoft Entra Suite was not priced, so E7's à-la-carte saving is incomplete.
- **Claude on Foundry:** batch availability and region list were not confirmed.
- **Cosmos DB:** standard provisioned and serverless rows did not render, and there is no separate vector-search line item.

## Sources

1. Azure OpenAI Service pricing. Microsoft. https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/ (accessed 2026-12-05)
2. Azure Retail Prices API (serviceName 'Foundry Models'; productName contains 'Copilot'). Microsoft. https://prices.azure.com/api/retail/prices (accessed 2026-12-05)
3. Foundry Models pricing: Microsoft models. Microsoft. https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/microsoft/ (accessed 2026-12-05)
4. Pricing, including "Claude in Microsoft Foundry pricing". Anthropic. https://platform.claude.com/docs/en/about-claude/pricing (accessed 2026-12-05)
5. Partner model pricing (Claude on Vertex AI), via re:Invent register. Google Cloud. https://cloud.google.com/model-garden/partner-models/pricing (accessed 2026-12-05)
6. AWS Price List API, AmazonBedrockFoundationModels, via re:Invent register. AWS. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/region_index.json (accessed 2026-12-05)
7. Foundry Agent Service pricing. Microsoft. https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/ (accessed 2026-12-05)
8. Azure AI Search (Foundry IQ) pricing. Microsoft. https://azure.microsoft.com/en-us/pricing/details/search/ (accessed 2026-12-05)
9. Microsoft Fabric pricing. Microsoft. https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/ (accessed 2026-12-05)
10. Azure Cosmos DB pricing. Microsoft. https://azure.microsoft.com/en-us/pricing/details/cosmos-db/ (accessed 2026-12-05)
11. Packaging and pricing updates for Microsoft 365 commercial suites. Microsoft. https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates (accessed 2026-12-05)
12. Packaging and Pricing Updates for Microsoft 365 Commercial Suites: Public FAQs. Microsoft, 2026-03-24. https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates-faq
13. Microsoft 365 Copilot pricing (business plans and FAQ). Microsoft. https://www.microsoft.com/en-us/microsoft-365-copilot/pricing (accessed 2026-12-05)
14. Microsoft Copilot pricing: enterprise. Microsoft. https://www.microsoft.com/en-us/copilot/pricing/enterprise (accessed 2026-12-05)
15. Microsoft 365 E7 and Agent 365 are now generally available. Microsoft Tech Community, 2026. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295 (accessed 2026-12-05)
16. Microsoft Copilot Studio pricing. Microsoft. https://www.microsoft.com/en-us/copilot/pricing/copilot-studio (accessed 2026-12-05)
17. Billing rates and management, Microsoft Copilot Studio. Microsoft Learn. https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management (accessed 2026-12-05)
18. Security Copilot inclusion in Microsoft 365 E5. Microsoft Learn. https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion (accessed 2026-12-05, via search excerpt)
19. GitHub Copilot plans. GitHub. https://github.com/features/copilot/plans (accessed 2026-12-05)
20. Usage-based billing for organizations and enterprises. GitHub Docs. https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises (accessed 2026-12-05)
21. Azure OpenAI in Foundry Models quotas and limits. Microsoft Learn. https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits (accessed 2026-12-05)
22. Service Level Agreements for Microsoft Online Services (December 2026). Microsoft. https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx (accessed 2026-12-05)
23. AI features and pricing updates for Google Workspace Business editions. Google, page updated 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions?hl=en
24. Gemini Enterprise. Google Cloud. https://cloud.google.com/gemini-enterprise (accessed 2026-12-05; prices from localized variant via search)
25. Compare Gemini Enterprise editions. Google Cloud. https://docs.cloud.google.com/gemini/enterprise/docs/editions?hl=en (accessed 2026-12-05)
26. Gemini for Google Cloud pricing (Gemini Code Assist), via re:Invent register. Google Cloud. https://cloud.google.com/products/gemini/pricing (accessed 2026-12-05)
27. Everything new in our Google AI subscriptions, fresh from I/O 2026. Google, 2026-05-19. https://blog.google/products-and-platforms/products/google-one/google-ai-subscriptions
28. BigQuery pricing. Google Cloud. https://cloud.google.com/bigquery/pricing (accessed 2026-12-05)
29. Gemini Enterprise Agent Platform pricing, via re:Invent register. Google Cloud. https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing (accessed 2026-12-05)
30. Agent Platform pricing: Gemini models, via re:Invent register. Google Cloud. https://cloud.google.com/vertex-ai/generative-ai/pricing (accessed 2026-12-05)
31. Standard PayGo, via re:Invent register. Google Cloud. https://cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota (accessed 2026-12-05)
32. Generative AI on Agent Platform quotas and system limits, via re:Invent register. Google Cloud. https://cloud.google.com/vertex-ai/generative-ai/docs/quotas (accessed 2026-12-05)
