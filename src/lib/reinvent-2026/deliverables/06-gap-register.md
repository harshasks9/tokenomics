# Google gap register

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Scope and method

- **What is included.** Every capability that `03-capability-matrix.md` rates Behind but recoverable, Materially behind or Structurally disadvantaged: 21 capabilities in 20 entries, because the inference SLA is folded into GAP-03 with quota (one action answers both). Three entries are added. Claude batch versus reserved capacity and analyst positioning are not single capabilities. Measured Claude cost per task (GAP-07) is rated Insufficient evidence in the matrix until the measurement is reproduced, but is kept, provisionally, because the action plan tracks it as P0-4. Total: 23 gaps: 2 Critical, 10 High, 9 Medium and 2 Low.
- **Cross-cutting gaps named in the brief map as follows:** price predictability (GAP-04), model and product churn (GAP-05), frontier models gated or in preview (GAP-06), capacity, quota and uptime SLA (GAP-03), APAC availability of the newest models (GAP-10), Claude batch versus reserved (GAP-14), enterprise LLM API spend share (GAP-02), analyst positioning (GAP-21) and developer mindshare (GAP-11).
- **What is excluded.** Capabilities rated Insufficient evidence are not gaps until evidence shows them to be, except GAP-07 and GAP-21, which are marked provisional. The ones most likely to hide a gap are listed in the final section, with the data that would settle them.
- **Symmetry.** Each gap compares like with like: GA with GA, or preview with preview. Where AWS's answer is a preview or a claim, the entry says so. Missing Google adoption data is never treated as evidence of failure.
- **Labels.** (FACT), (AWS-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE, with method) and (HYPOTHESIS), with confidence H, M or L where it is not obvious. Menlo Ventures, cited for spend shares, is an Anthropic investor. Vertex AI is now Gemini Enterprise Agent Platform ("Agent Platform" below).
- **Internal data.** Where a judgment needs Google-internal data, the entry says `[INPUT: …]`. Accountable owners are named as functions, not people.

## Severity scale

Severity measures commercial impact on Google. It is separate from the matrix position: a structural gap can be Medium if few buyers need the capability, and a recoverable gap can be Critical if it is costing business now.

| Severity | Definition |
|---|---|
| Critical | Google is losing material business now in a core segment, and no adequate workaround exists inside Google's portfolio. |
| High | Material revenue or segment risk within 12 months. A workaround exists but costs the customer money, time or trust. |
| Medium | Affects specific segments, regions or deal types. A workaround is available. |
| Low | Narrow impact or an early market. Monitoring is enough for now. |

Response options: Build, Buy, Partner, Improve distribution, Deliberately concede. Every response names its trade-off.

## Register summary

| ID | Gap | Layer | Type | Severity | Matrix position | Response |
|---|---|---|---|---|---|---|
| GAP-01 | Agentic and coding model quality | Models | Product | Critical | Behind but recoverable | Build; Partner in the interim |
| GAP-03 | Capacity, quota headroom, 429s and uptime SLA | Commercial and Model platforms | Product and Commercial | Critical | Behind but recoverable (quota and SLA rows) | Build; Improve distribution |
| GAP-02 | Share of enterprise LLM API spend | Ecosystem | GTM | High | Materially behind | Improve distribution; Build via GAP-01 |
| GAP-04 | Price predictability | Commercial | Commercial | High | Behind but recoverable | Build (price and lifecycle policy) |
| GAP-05 | Model and product churn | Delivery | Product and GTM | High | Behind but recoverable | Build (long-term-support line) |
| GAP-06 | Frontier models gated or in preview | Models | Product | High | Behind but recoverable | Build |
| GAP-07 | Measured Claude cost per task on Agent Platform | Model platforms | Commercial | High (provisional) | Insufficient evidence until reproduced | Build, after verification |
| GAP-08 | Cost per task versus GPT-6.2 Astra | Models | Product | High | Behind but recoverable | Build |
| GAP-09 | TPU 8 GA on the promised date | Delivery | Product | High | Behind but recoverable | Build |
| GAP-10 | Newest-model in-region availability in APAC | Delivery | Product | High | Behind but recoverable | Build; Partner |
| GAP-11 | Developer cloud mindshare | Ecosystem | GTM | High | Materially behind | Improve distribution |
| GAP-12 | OpenAI frontier model access | Model platforms | Commercial | High | Structurally disadvantaged | Deliberately concede |
| GAP-13 | Japan and APAC public-sector footprint | Delivery | GTM | Medium | Materially behind | Partner |
| GAP-14 | Claude batch versus reserved capacity | Model platforms | Commercial | Medium | Not a single capability | Improve distribution |
| GAP-15 | Deterministic policy enforcement for agents | Agents | Product | Medium | Behind but recoverable | Build or Buy |
| GAP-16 | Agent framework adoption | Agents | GTM | Medium | Behind but recoverable | Improve distribution |
| GAP-17 | Self-serve rack-scale Vera Rubin | Infrastructure | Commercial | Medium | Behind but recoverable | Improve distribution |
| GAP-18 | On-demand GPU access and price | Infrastructure | Commercial | Medium | Behind but recoverable | Deliberately concede on-demand list price; Improve distribution of flex |
| GAP-19 | Anchor-lab committed capacity | Silicon | Commercial | Medium | Behind but recoverable | Build (sales) |
| GAP-20 | Custom accelerators in APAC regions | Infrastructure | Product | Medium | Behind but recoverable | Build |
| GAP-21 | Analyst positioning | Ecosystem | GTM | Medium (provisional) | Insufficient evidence; not a single capability | Improve distribution |
| GAP-22 | Managed agent payments | Agents | Product | Low | Behind but recoverable | Partner |
| GAP-23 | Large open-weight model | Models | Product | Low | Behind but recoverable | Deliberately concede |

---

## Critical gaps

### GAP-01 Agentic and coding model quality

- **Layer and type:** Models. Product.
- **Severity:** Critical. Agentic and coding work is where enterprise model spend is concentrated, and Google's own model trails there today.
- **Customer requirement:** Enterprises building agents and coding tools want the model that completes multi-step tasks most reliably, at a known cost per task.
- **AWS capability and status:** Bedrock sells Claude Fable 5.2 (AA index 65; Arena Agent Index 1435.3), Claude Opus 5.5 (1350.7) and GPT-6.2 Astra (AA 62). All GA. Kiro routes across Claude, GPT and other model families.
- **Google's actual limitation:** Gemini 4 Neon scores 62 on AA and 1313.3 on the Arena Agent Index. Claude and GPT lead WebDev Arena; the best Gemini found was Hydrogen at 1692 (L). Alphabet's CEO said on the Q2 2026 call that coding and agentic coding is an area where "we need to improve". The gap is not universal: Neon is #1 on AA's Finance and Legal indices.
- **Commercial consequence:** Coding apps are the largest enterprise application category at $34.0B, and 70% of it goes to lab-built tools (Menlo, an Anthropic investor). That spend runs on Claude and GPT. When a customer buys Claude on Agent Platform, Google earns hosting margin but not model margin, and Bedrock offers the same Claude at the same list price. Google's own share of enterprise API spend fell from 21% to 9% in a year, in a survey fielded before Gemini 4 shipped (GAP-02).
- **Credible workaround:** Partial. Claude is GA on Agent Platform at the same list price, and is selectable in Gemini Enterprise and Antigravity. This keeps the workload on Google Cloud, but at lower margin and with no differentiation from Bedrock.
- **Response:** **Build** (primary; P0-6 in the action plan): close the agentic and coding gap in the Gemini line, measured on independent agent indices rather than preference arenas. **Trade-off:** training compute is diverted during a period when Google says it is compute constrained, possibly from external TPU sales, and each lab release moves the target. **Partner** (interim): make Claude first-class in Antigravity and Gemini Enterprise. **Trade-off:** deepens reliance on a supplier that is also AWS's anchor tenant.
- **Evidence:** AA index (INDEPENDENT, H for rank order; M for exact scores) [1]; AA domain indices (INDEPENDENT, M) [2]; Arena Agent Index (INDEPENDENT, M) [3]; WebDev Arena (INDEPENDENT, L) [4]; management statement (FACT, H) [5]; Menlo spend data (INDEPENDENT, M; Anthropic investor) [6].
- **Accountable function:** Google DeepMind model development, with Cloud AI product management.

### GAP-03 Capacity, quota headroom, 429s and uptime SLA

- **Layer and type:** Commercial (quotas) and Model platforms (SLA), with Infrastructure. Product and Commercial.
- **Severity:** Critical. The evidence is not a quota ratio. It is documented shared-pool 429s: developer reports of 10–15% rate-limit errors with peaks of 45% on Gemini 2.0 Flash in 2025, and failures at low production volume in 2026 (INDEPENDENT, L–M). Management has also said Google is "compute constrained" and "supply constrained" and that Cloud revenue "would have been higher" (FACT, H). That is direct evidence of business lost now.
- **Customer requirement:** Predictable throughput from the first production launch, without 429 errors or long quota negotiations, and an uptime commitment with remedies.
- **AWS capability and status:** Bedrock default quotas: Claude Opus 5.5 at 30M tokens per minute cross-region and 15M in-region; Sonnet 5.5 6M; Haiku 5.5 and Fable 5.2 10M (GA). These are hard per-account defaults on a shared pool, not assured capacity. Bedrock SLA: 99.9% monthly uptime per Region, with 10/25/100% service credits; no latency commitment. Reserved tier for Claude 4.5/4.6 with published prices. Capacity Blocks for GPUs and Trainium with published prices. AWS is also constrained: Amazon's CEO said demand exceeds capacity in 2026 and will in 2027.
- **Google's actual limitation:** Standard PayGo publishes organization-level priority thresholds for Pro-class models, from 500K tokens per minute (Tier 1) to 10M (Tier 4, above $50K spend in 30 days). They are counted in burndown-adjusted tokens, apply on the global endpoint only, and are "not a hard cap". Residency traffic in the us and eu multi-regions uses separate pools without tiers. Standard PayGo "doesn't reserve dedicated capacity or provide assured throughput". The Gemini Online Inference SLA is 99.5% monthly uptime with 10/25/50% credits, and the latency SLO names only Gemini 2.5 models. Third-party bridging capacity from the end of Q3 adds a margin headwind.
- **Commercial consequence:** The two quota mechanisms differ and do not reduce to one ratio. Against Bedrock's Opus default, the indicative range is 3x to 60x (ESTIMATE: 30M ÷ 10M to 500K; different models). The quota applied to a new account was not verified on either cloud. HYPOTHESIS (M): 429s bite during proofs of concept, when platform choices are made, and the lost evaluation does not show up as a lost deal. Bedrock's higher uptime commitment and larger maximum credit give AWS a simple procurement argument.
- **Credible workaround:** Partial. Provisioned Throughput (1 week to 1 year) and the Priority tier (1.8x) give assured capacity, but cost more and require commitment before the workload is proven.
- **Response:** P0-1 in the action plan. **Build** capacity (underway: Alphabet 2026 capex guidance $195–205B). **Improve distribution:** publish per-model, per-region limits for Pro-class Gemini and Claude on Agent Platform and a measured 429 rate; publish a 429 and availability SLO with service credits for committed customers; give existing committed customers a capacity floor that cannot be reallocated during their term; raise Tier 1–2 defaults for verified enterprise accounts; offer a short, low-commitment Provisioned Throughput trial. **Trade-off:** less flexibility to allocate scarce capacity, direct financial exposure when capacity is short, and possibly fewer TPUs for more profitable external sales.
- **Evidence:** quota tiers (FACT, H) [8]; Bedrock quotas (FACT, H) [9]; uptime SLAs (FACT, H) [81] [30]; 429 reports (INDEPENDENT, L–M) [10] and PD-G-032 in `04-promise-delivery-ledger.md`; management statements (FACT, H) [11] [12] [13]. [INPUT: 429 rate by tier, model and region; median time to approve a quota increase; deals lost or delayed on capacity]
- **Accountable function:** Cloud AI infrastructure capacity planning, with Agent Platform product management.

---

## High gaps

### GAP-02 Share of enterprise LLM API spend

- **Layer and type:** Ecosystem. GTM.
- **Severity:** High. A measured decline in the fastest-growing AI revenue pool, but it does not meet the Critical test. The survey was fielded 8–26 September 2026, before any Gemini 4 release, when Google's newest Pro-tier model was in Preview. It is a loss of mix, not of total growth, and a partial workaround exists.
- **Customer requirement:** Enterprises concentrate API spend on the models they trust in production. Platforms that sell those models capture the hosting revenue.
- **AWS capability and status:** Bedrock sells GA frontier models from Anthropic (55% of measured enterprise LLM API spend) and OpenAI (31%). ESTIMATE (sum of the shares of vendors whose frontier models each platform sells): about 86% of measured spend is reachable on Bedrock.
- **Google's actual limitation:** Google's own share is 9%, down from 21%. Agent Platform sells Anthropic but not OpenAI's proprietary models, so about 64% of measured spend is reachable (same method). Menlo (an Anthropic investor) says Google "has not matched" the flagships since Gemini 3 Pro and that its spend skews to Flash. The survey cannot separate model quality from enterprise availability (HYPOTHESIS, M): quality (GAP-01) is a contributing cause, and gated or preview frontier models (GAP-06) are the other half.
- **Commercial consequence:** Google is winning the compute contest and losing the model-vendor contest. Year on year to Q3 2026, Google Cloud added $15.5B of revenue and $7.5B of operating income, against AWS's $13.0B and $6.4B (FACT). Up to 14–19% of Google Cloud's Q3 revenue may be TPU system sales, which shows TPU demand, not platform consumption (ESTIMATE, L), and Anthropic is a concentration risk for both clouds. HYPOTHESIS (M): Google's AI revenue leans toward Flash-class tokens and TPU capacity sold to labs, both lower revenue per token than flagship model APIs. Some measured spend goes through the labs' own APIs, not any cloud.
- **Credible workaround:** Partial. Claude on Agent Platform keeps Claude workloads on Google Cloud. TPU sales to Anthropic capture compute revenue from a rival's model.
- **Response:** **Improve distribution** where Gemini already leads (Finance and Legal domain indices, real-time speech, price-sensitive Flash workloads), and ship frontier models on GA terms (GAP-06). Reproduce the measured Claude cost gap and fix it only if it holds (GAP-07). **Build** through GAP-01 for the flagship. **Trade-off:** promoting Claude on Agent Platform grows a competitor's model share; leading with niches cedes the flagship narrative to Anthropic and OpenAI.
- **Evidence:** Menlo Ventures, fielded 8–26 September 2026 (INDEPENDENT, M; Menlo is an Anthropic investor) [6]; Alphabet and Amazon Q3 results (FACT) [7] [82]. [INPUT: Agent Platform API revenue by model family, including the share from Claude, and the trend over 2026] [INPUT: Agent Platform Gemini 4 token and revenue share, December 2026 versus September 2026]
- **Accountable function:** Cloud AI go-to-market, with Cloud AI product management.

### GAP-04 Price predictability

- **Layer and type:** Commercial. Commercial.
- **Severity:** High. Budget owners plan on annual cycles. Between November 2026 and January 2027, one launch promotion ended, one genuine list increase lands (Flash) and two new charges start (failed long outputs and cache writes).
- **Customer requirement:** Unit prices that hold for a planning year, and bills that match successful work.
- **AWS capability and status:** Claude prices on Bedrock are flat or falling: a Sonnet 5 increase was cancelled, and Bedrock cut the Sonnet 5.5 cache-read price by 50% (10-07). Ergo at $1/$3 with no announced change. AWS is not clean either: Bedrock charges higher, provider-set prices for extended access to Legacy models, and allows 45-day Legacy periods for models launched from 2026-09-07. AI cost governance in Billing (GA, free), with spend blocking for Bedrock at account level. Bedrock Gateway per-user budgets with blocking (gated preview).
- **Google's actual limitation:** Gemini 4 Carbon and Argon list at $4/$20, the same as Opus 5.5. Their launch promotion (50% credit-back, effectively $2/$10) ended on 2026-11-30. Gemini 3.6–3.8 Flash list price doubles to Hydrogen's $1.50/$7.50 on 2027-01-01, a genuine list increase. Gemini 4 output above 32K tokens is billed even when the request fails or times out (from 2026-11-13), the clearly hostile change. Gemini 4 cache writes are billed at 1.25x input from 2027-01-12, as Claude's are on every channel. Regional endpoints cost +10% from 07-01, as Claude's do on Bedrock. TTS previews and Robotics-ER double on 2027-01-01. On the Gemini API, Argon auto-routes to Carbon from 2026-12-15, a silent model substitution. Spend-cap enforcement is untested: a user reported an Agent Platform budget alert arriving about 10 hours late on a $76K bill (OTHER-CLAIM).
- **Commercial consequence:** Customers who built on the promotion pay double in effect, within weeks of launch. Finance teams find failed-request billing hard to accept. HYPOTHESIS (M): procurement adds a risk premium to Gemini or defaults to Claude, on either cloud, because its price has held. Claude buyers on Agent Platform are not affected, since Claude prices are identical on both clouds.
- **Credible workaround:** Partial. The 50% credit-back on Gemini 3.6–3.8 Flash runs to 2026-12-31. Provisioned Throughput fixes unit cost for a term. Batch, Flex and Deferred tiers are 50% off.
- **Response:** **Build** a price and lifecycle predictability policy (P0-2 in the action plan): end failed-output billing now; no silent model substitution (make the 2026-12-15 Argon auto-route on the Gemini API opt-in or defer it, and publish the rule before that date); at least 6 months' notice of any change to a current model's price or billing basis, with prices changing only on new model versions, applied prospectively; decide the Flash price level by 2026-12-28 on December data. HYPOTHESIS (M): the increases may partly ration scarce capacity. **Trade-off:** Google loses price as a capacity-rationing tool and must ration through quotas and Provisioned Throughput instead; near-term revenue per token may be lower.
- **Evidence:** Google price pages and release notes (FACT, H) [14] [15] [16]; Claude pricing (FACT, H) [17] [18]; AWS cost controls (FACT, H) [19] [20]; spend-cap report (OTHER-CLAIM) [21]; spend-cap announcement (GOOGLE-CLAIM) [22]. [INPUT: churn and downgrade rates after the promotion ended on 2026-11-30; share of Gemini spend under committed contracts; how many customers hit failed-request charges]
- **Accountable function:** Cloud AI pricing, with Cloud billing product management.

### GAP-05 Model and product churn

- **Layer and type:** Delivery. Product and GTM.
- **Severity:** High. Every forced migration costs a regulated buyer a re-validation cycle, and competitors can cite the record.
- **Customer requirement:** At least 12 months of stability on a production model and on product names, to recover the cost of validation, compliance review and integration.
- **AWS capability and status:** Claude on Bedrock follows Anthropic's lifecycle. AWS's own churn has mostly hit apps and tools: Q Business and Bedrock Agents Classic in maintenance; Q Developer IDE end of support 2027-04-30; Nova Canvas, Reel and Sonic v1 end of life; DevOps Agent renamed; CodeCatalyst and Cloud9 closed to new customers. AWS is not clean: Bedrock's lifecycle policy now allows 45-day Legacy periods for models launched from 2026-09-07, and Ergo carries a 45-day end-of-life notice. The re-rated ledger counts 11 DEPRECATED-REPOSITIONED promises for AWS out of 50, against 6 of 34 for Google.
- **Google's actual limitation:** Google already publishes that GA Gemini models stay available for at least 12 months, and the delivery ledger finds the policy honored (PD-G-028). The problem is that 12 months barely covers one validation cycle: customers still face forced migrations every 12–16 months, and Google's churn hits production model endpoints on short clocks. Gemini 4 Argon was deprecated on the Gemini API about 10 weeks after launch and auto-routes to Carbon from 12-15. Flash 3.6 and 3.7 retire on 2027-01-28, after 5–6 months. Gemini 2.5 retired in October 2026. Product names moved too: Vertex AI and Agentspace were renamed, Project Mariner shut, Vertex AI Extensions shut, and Gemini Code Assist stopped selling with its Gemini Enterprise entitlement ending 2027-03-31.
- **Commercial consequence:** Each retirement forces re-testing, re-approval and sometimes re-contracting. HYPOTHESIS (M): renames confuse buyers and partners and weaken search and documentation continuity. AWS's sales teams can cite this record, even though AWS's own policy now permits the same pace.
- **Credible workaround:** Partial. Customers can pin to GA models with published retirement dates. API-level deprecations cannot be avoided.
- **Response:** **Build** a long-term-support line: at least one GA Gemini model per tier supported for 24 months from GA at its GA price, with 6 months' overlap after its successor is GA in the same regions; at least 6 months' notice of retirement; no automatic routing of a pinned model ID to a different model on any enterprise surface; and a freeze on product renames. The 2026-12-15 Argon auto-route is handled under GAP-04 (P0-2). **Trade-off:** higher serving cost and capacity tied to older models; fewer renames limit marketing repositioning.
- **Evidence:** Google lifecycle and release notes (FACT, H) [23] [24] [16] [25]; AWS lifecycle (FACT, H) [18] [26] [27]; re-rated delivery ledger in `04-promise-delivery-ledger.md`. [INPUT: number of enterprise customers affected by each 2026 retirement; support-case volume tied to migrations]
- **Accountable function:** Agent Platform product management, with Google DeepMind release management.

### GAP-06 Frontier models gated or in preview

- **Layer and type:** Models. Product.
- **Severity:** High. Buyers evaluate Gemini's best model and then deploy a competitor's model that they can actually use everywhere.
- **Customer requirement:** Production use of the newest model with GA terms, open access, in-region endpoints, tuning and an SLA.
- **AWS capability and status:** Claude Fable 5.2, Opus 5.5 and GPT-6.2 Astra and Sol are GA on Bedrock with published prices and quotas. Some OpenAI Daybreak cyber models are limited to eligible customers.
- **Google's actual limitation:** Gemini 4 Neon is GA but "available to verified enterprise customers in select regions", with global, us and eu endpoints only, no tuning, and fixed temperature and top-p. No Gemini 3.x Pro model reached GA (3.1 Pro has been in Preview since 2026-02-19). The latency SLO covers only Gemini 2.5 models. Gemini 4 Live is on the Gemini API but not on Agent Platform. Long decodes on Gemini 4 work only on v1beta1 (known issue).
- **Commercial consequence:** The delivery ledger records that customers needing GA terms stayed on Gemini 2.5 Pro until Argon arrived (FACT, H). Workloads that cannot wait move to Claude or GPT, on either cloud.
- **Credible workaround:** Partial. Gemini 4 Carbon is GA and ungated at AA 60, two points behind Neon.
- **Response:** **Build** (P0-3 in the action plan): release frontier models with GA terms, regional endpoints and SLA coverage on day one; publish a date for ungating Neon; extend the latency SLO to Gemini 4; bring Gemini 4 Live to Agent Platform. Sequence this behind the capacity floors in GAP-03, publishing dates rather than ungating early. **Trade-off:** earlier GA raises safety and capacity risk, and ungating Neon exposes scarce capacity to more demand.
- **Evidence:** Neon documentation (FACT, H) [28]; models page (FACT, H) [29]; SLA (FACT, M) [30]; Bedrock catalog (FACT, H) [31] [32]. [INPUT: the reason Neon is gated (capacity, safety or commercial) and the planned date for ungated GA]
- **Accountable function:** Agent Platform product management, with Google DeepMind release management.

### GAP-07 Measured Claude cost per task on Agent Platform

- **Layer and type:** Model platforms. Commercial.
- **Severity:** High (provisional). Claude is the most-bought enterprise model, and buyers who compare hosts see a measured penalty on Google's endpoint. The matrix rates the row Insufficient evidence until the measurement is reproduced; it stays in the register because the action plan tracks it as P0-4.
- **Customer requirement:** Buyers choosing where to run Claude compare cost per completed task, not list price.
- **AWS capability and status:** Artificial Analysis provider runs on Bedrock: Opus 5.5 at Max effort $10.04, matching Anthropic's own API, with a 3.2% error rate; Sonnet 5.5 at Max effort $8.91, below Anthropic's $10.02 at the same list price. Bedrock cut the Sonnet 5.5 cache-read price by 50% on 10-07.
- **Google's actual limitation:** List and cache prices are the same on all three channels. In one five-day window, AA measured Google's endpoint at 1.17x Bedrock at Opus 5.5 Max ($11.79 against $10.04), 1.62x at Sonnet 5.5 Max ($14.47 against $8.91), and 2.7x other providers at Opus low effort ($2.64 against $0.98). Google's endpoint had no errors. The cause is unexplained: identical cache prices rule out pricing, and Bedrock beating Anthropic's own API on Sonnet points to AA's harness or price table as a candidate (HYPOTHESIS, M). Serving hardware is not disclosed. Speed is near parity.
- **Commercial consequence:** Claude holds 55% of enterprise LLM API spend (Menlo, an Anthropic investor). AA's provider pages are where technical buyers look. If the gap reproduces, a measured penalty on the most-bought model gives Bedrock a simple procurement argument and weakens the Claude workaround for GAP-01. If it does not, the published page still tells buyers it exists until AA re-runs it.
- **Credible workaround:** Yes, for batch-tolerant work. Agent Platform offers 50% batch on every current Claude model, which Bedrock does not. Interactive agent traffic gets no relief.
- **Response:** **Build, after verification** (P0-4 in the action plan): within 30 days, reproduce the AA measurement with Google's own harness on Opus and Sonnet at two effort levels; fix the Opus 5.5 batch price page now; fix cache-hit behavior and publish a comparison only if the gap reproduces. Cache-price concessions are P1, and only if it reproduces. **Trade-off:** concessions on Claude benefit Anthropic, in which Amazon holds a large equity stake, and lower Google's revenue per Claude token; Google's room to move may be limited by its terms with Anthropic. [INPUT: pricing latitude under the Anthropic distribution agreement]
- **Evidence:** AA provider measurements (INDEPENDENT, M) [33] [34]; batch pricing (FACT, H) [35] [31]; Menlo (INDEPENDENT, M; Anthropic investor) [6].
- **Accountable function:** Agent Platform partner-model product management.

### GAP-08 Cost per task versus GPT-6.2 Astra

- **Layer and type:** Models. Product.
- **Severity:** High. In high-volume agent workloads, cost per task decides model choice, and GPT-6.2 is sold by one hyperscaler outside Azure: AWS.
- **Customer requirement:** The same task score at the lowest cost per task.
- **AWS capability and status:** GPT-6.2 Astra on Bedrock (GA, list $8/$40) scores 62 on AA at $4.00 per index task. GPT-6.2 Sol scores 57 at $1.01.
- **Google's actual limitation:** Gemini 4 Neon scores 62 at $6.44 per task despite a lower list price ($3/$15). Hydrogen scores 54 at $3.16. No Google model sits on AA's cost-per-task Pareto frontier. Token use, not list price, drives the gap.
- **Commercial consequence:** Astra delivers Neon's score at about 62% of the cost per task. HYPOTHESIS (M): buyers optimizing agent fleets by cost per task pick GPT-6.2 on Bedrock or Claude on either cloud.
- **Credible workaround:** Partial. Flash-class models and the 50% Flex, Batch and Deferred tiers lower cost for less demanding tasks.
- **Response:** **Build:** token efficiency (reasoning-budget controls, less verbose outputs) to put Neon and Hydrogen on the Pareto frontier. **Trade-off:** shorter reasoning can cost score on hard tasks, and the work competes for the same team as GAP-01.
- **Evidence:** AA index and cost per task (INDEPENDENT, M) [1]; list prices (FACT, H) [31] [14].
- **Accountable function:** Google DeepMind model development.

### GAP-09 TPU 8 GA on the promised date

- **Layer and type:** Delivery, with Silicon. Product.
- **Severity:** High. TPU is Google's main structural advantage, and a second consecutive slip weakens it in multi-year capacity deals. The action plan makes this P0-5.
- **Customer requirement:** Buyers committing multi-year AI capacity need the next generation on a public price sheet, with zones, by the promised date.
- **AWS capability and status:** Trainium3 GA on its launch day (2025-12-02) with published prices. P7-VeraRubin and P7-Rubin GA on their launch day (2026-12-01). AWS's next generation is also unshipped: Trainium3SR is in limited preview and unpriced, and Trainium4 is due in 2H 2027 (Announced, dated).
- **Google's actual limitation:** TPU 8t and 8i were announced on 2026-04-22 for "GA later this year". On 2026-12-05 they are not on the TPU price sheet, the zone list or the release notes. Ironwood was promised "GA in the coming weeks" on 2025-11-06 and reached GA on 2026-03-31. Ironwood's public zones are in us-central1 only (the price sheet also lists europe-west2), and slices above 2,048 chips need the account team. TPU 8tx and 8i Max have no date.
- **Commercial consequence:** HYPOTHESIS (M): another slip lets AWS argue on delivery record in exactly the deals where Google's silicon is strongest, such as anchor-lab and large-enterprise capacity commitments for 2027.
- **Credible workaround:** Yes. Ironwood is GA with published prices and is competitive per FLOP (ESTIMATE, list: $1.17 per FP8 PF-hour on a 3-year CUD; $1.82 on a DWS Calendar window, at parity with Trainium3 Capacity Blocks at $1.77).
- **Response:** **Build:** ship TPU 8t and 8i on the public price sheet by 2026-12-31, or publicly reset the date now. **Trade-off:** a rushed GA may launch with thin capacity or one region; resetting the date concedes the slip but protects credibility for the next promise.
- **Evidence:** TPU 8 announcement (GOOGLE-CLAIM for the date) [36]; price sheet, zones and release notes (FACT, H) [37] [38] [39]; Ironwood announcement [40]; AWS launches (FACT, H) [41] [42] [43]. [INPUT: TPU 8t and 8i private-preview status, number of preview customers and the committed GA date]
- **Accountable function:** Cloud TPU product management.

### GAP-10 Newest-model in-region availability in APAC

- **Layer and type:** Delivery. Product.
- **Severity:** High for regulated buyers in Japan and Australia; Medium across APAC as a whole.
- **Customer requirement:** Regulated buyers in Japan, Australia, Korea and India need the newest models processed in country.
- **AWS capability and status:** Claude Opus 5.5 has geo inference profiles for Japan and Australia; Sonnet 5.5 for Australia only. Seoul and Singapore offer in-region inference with "limited model selection". Elsewhere, global routing only; no Hong Kong. All GA.
- **Google's actual limitation:** Gemini 4 Neon, Hydrogen and Carbon are global-only in Gemini Enterprise, and Neon has only global, us and eu endpoints on Agent Platform. In-country processing exists for older models (Gemini 3.5 Flash in Australia, India, Japan and Singapore; Argon in Singapore; 2.5 Flash also in Korea), but outside the US and EU it requires Single Zone Provisioned Throughput. Claude on Agent Platform in APAC is in Singapore only.
- **Commercial consequence:** In Japan and Australia, a buyer who wants the newest frontier model processed in country finds it on Bedrock, not on Google. Google leads on in-country processing of older models in India and Singapore.
- **Credible workaround:** Partial. Single Zone Provisioned Throughput for supported models; older models in country.
- **Response:** **Build:** in-region serving for Gemini 4 in Tokyo, Sydney, Mumbai and Seoul. **Partner:** ask Anthropic to extend Claude regional endpoints on Agent Platform in APAC. Japan in-country processing is P1 in the action plan, with a 30-day gate; it becomes P0 only if [INPUT: Japanese regulated deals where in-country frontier processing was a recorded blocker]. The like-for-like answer to Opus 5.5 in Japan is Claude processed in country on Agent Platform, or Gemini 4 Carbon or Neon in Japan; Hydrogen alone is not (AA 54 against 59). FSA and FISC requirements for Japanese financial institutions were not researched. **Trade-off:** in-region serving fragments scarce capacity and lowers utilization; more Claude regions strengthen a competitor's model on Google's own platform.
- **Evidence:** Bedrock Claude profiles (FACT, H) [44] [45]; Google locations and residency (FACT, M–H) [46] [28] [47]. [INPUT: in-region Provisioned Throughput uptake in JAPAC; deals lost on residency by country]
- **Accountable function:** Cloud AI go-to-market for JAPAC, with Agent Platform product management.

### GAP-11 Developer cloud mindshare

- **Layer and type:** Ecosystem. GTM.
- **Severity:** High. Developers start projects on the cloud they know, and first projects become production workloads.
- **Customer requirement:** A familiar default cloud and agent stack for new AI projects.
- **AWS capability and status:** 41.8% of developers use AWS (Stack Overflow 2026). Strands Agents sees 38.7M PyPI downloads a month.
- **Google's actual limitation:** Google Cloud's developer usage sits about one point behind Azure's 25.1%. Among LLM providers, Google is used by 54.5% of developers against 74.6% for Anthropic and 74.3% for OpenAI; Stack Overflow calls it "a distant third".
- **Commercial consequence:** HYPOTHESIS (M): a smaller top of funnel for agent workloads, and AWS defaults (Strands, AgentCore) reach more developers first. Survey use is not revenue; Google Cloud's growth rate shows the gap is not limiting growth today.
- **Credible workaround:** Partial. The Gemini API free tier and AI Studio reach developers without a cloud account. Antigravity reaches them in the IDE.
- **Response:** **Improve distribution:** a low-friction path from Gemini API and AI Studio into Agent Platform billing, ADK with Agent Runtime as a default template, and startup credits tied to agent workloads. **Trade-off:** free tiers and credits consume scarce capacity (GAP-03), and developer spend competes with enterprise sales investment.
- **Evidence:** Stack Overflow 2026 (INDEPENDENT, H) [48] [49] [50]; PyPI downloads (INDEPENDENT, M) [51]. [INPUT: conversion rate from Gemini API developers to Google Cloud billing accounts]
- **Accountable function:** Developer relations, with Cloud AI go-to-market.

### GAP-12 OpenAI frontier model access

- **Layer and type:** Model platforms. Commercial.
- **Severity:** High. OpenAI holds 31% of enterprise LLM API spend, and multi-model buyers want GPT and Claude under one contract.
- **Customer requirement:** GPT and Claude under one contract, one governance plane and one bill.
- **AWS capability and status:** GA on Bedrock: GPT-5.6, GPT-6 Astra, GPT-6.2 Astra and GPT-6.2 Sol. Daybreak cyber models for eligible customers; base GPT-6 Sol and Luna probably GA (HYPOTHESIS). AWS is the "exclusive third-party cloud distribution provider for OpenAI Frontier", backed by a $50B Amazon investment. Azure keeps API exclusivity.
- **Google's actual limitation:** Agent Platform offers only OpenAI's open-weight gpt-oss models. The block is contractual, not technical.
- **Commercial consequence:** Buyers who standardize on GPT plus Claude have one hyperscaler option outside Azure. Google cannot address that segment's model spend.
- **Credible workaround:** No verified workaround inside Google billing. HYPOTHESIS (L): cross-cloud agent governance could keep Google in the control plane for agents that call OpenAI's own API.
- **Response:** **Deliberately concede** OpenAI proprietary models while current terms hold. **Improve distribution** of cross-cloud agent governance (Agent Gateway for EKS and AKS is in limited preview) so Google's agent layer still sees multi-model traffic. **Trade-off:** concedes about a third of measured model spend; a governance-only position earns little revenue.
- **Evidence:** AWS–OpenAI terms (FACT, H) [32] [52]; Bedrock catalog (FACT, H) [18]; Agent Platform catalog (FACT, H) [35]; Menlo (INDEPENDENT, M; Anthropic investor) [6]; cross-cloud gateway (FACT, M) [16].
- **Accountable function:** Cloud AI partnerships.

---

## Medium gaps

### GAP-13 Japan and APAC public-sector footprint

- **Layer and type:** Delivery. GTM.
- **Severity:** Medium overall; High inside Japan's public sector.
- **Customer requirement:** Government buyers want accredited platforms that their peers already use.
- **AWS capability and status:** Japan Government Cloud: 1,564 municipalities on AWS. 14 APAC regions.
- **Google's actual limitation:** Japan Government Cloud: 8 municipalities on Google, against 461 on OCI. 12 APAC regions; Bangkok opened on 2026-01-21, and Malaysia and New Zealand are pending.
- **Commercial consequence:** Public-sector AI in Japan will flow first to the platform that already hosts the workloads. The effect is specific to Japan and ANZ.
- **Credible workaround:** Partial. Gemini on Google Distributed Cloud air-gapped (GA, IL6-accredited in the US); KDDI's on-premises Gemini work.
- **Response:** **Partner** with domestic carriers and integrators (for example KDDI and NTT DATA) for sovereign delivery. **Trade-off:** shared margin and less direct control of the customer.
- **Evidence:** ITmedia (INDEPENDENT, H) [53]; regions (FACT, H) [54] [55]; Google Distributed Cloud (FACT, H) [56].
- **Accountable function:** Public sector go-to-market for Japan.

### GAP-14 Claude batch versus reserved capacity

- **Layer and type:** Model platforms. Commercial. Not a single capability: Google leads on one instrument and has no published answer on the other.
- **Severity:** Medium. Affects large Claude buyers choosing a host.
- **Customer requirement:** Large Claude buyers want both discounted batch and guaranteed online capacity, on published terms.
- **AWS capability and status:** No batch for the newest Claude models. A Reserved tier with published prices covers Claude 4.5/4.6 and Haiku 4.5 on 1- or 3-month terms. Claude 5.x provisioned throughput is "contact sales".
- **Google's actual limitation:** Google leads on batch: 50% off on every current Claude model. Google has no published price for reserved or provisioned Claude capacity; Provisioned Throughput coverage of Claude 5.x was not captured.
- **Commercial consequence:** Batch-heavy buyers favor Google. Online-heavy buyers who need guaranteed capacity see a published AWS instrument (for older models) and no published Google one. Neither side publishes reserved prices for Claude 5.x.
- **Credible workaround:** Yes. Provisioned Throughput through sales.
- **Response:** **Improve distribution:** publish Claude Provisioned Throughput terms and lead sales with the batch advantage. **Trade-off:** published reserved prices limit negotiation latitude and commit scarce capacity.
- **Evidence:** price pages (FACT, H) [35] [31] [57]. [INPUT: whether Agent Platform Provisioned Throughput covers Claude 5.x, and at what price]
- **Accountable function:** Agent Platform partner-model product management.

### GAP-15 Deterministic policy enforcement for agents

- **Layer and type:** Agents. Product.
- **Severity:** Medium. Matters most in regulated agent deals, and AWS's flagship answer is still a preview.
- **Customer requirement:** Regulated buyers want provable limits on what an agent can do, enforced outside the model.
- **AWS capability and status:** Greenlight (automated reasoning, enforced outside the agent): Public preview, no price or regions. Bedrock Guardrails Automated Reasoning checks: GA at $0.17 per 1K text units. Analyst coverage called Greenlight the most important launch of the week (OTHER-CLAIM). No production customer is named; Delta "plans to use" it.
- **Google's actual limitation:** Semantic governance policies are in Public preview (since 06-29). Model Armor is GA but screens content rather than proving policy. No formal-methods equivalent was found.
- **Commercial consequence:** HYPOTHESIS (M): in banking, insurance and airline agent deals, AWS can claim provable controls and shape the buyer's security checklist before Google has an equivalent.
- **Credible workaround:** Partial. Agent Gateway policies, IAM and VPC Service Controls give strong, conventional controls.
- **Response:** **Build** or **Buy** a formal-methods policy engine for agents. **Trade-off:** building is slow, because AWS's lead rests on a decade of automated-reasoning work; buying adds integration risk; waiting lets AWS set the standard.
- **Evidence:** Greenlight (FACT for stage) [58]; analyst view (OTHER-CLAIM) [59]; Guardrails pricing (FACT, H) [31]; Google policies (FACT, H) [16] [60].
- **Accountable function:** Agent Platform security product management.

### GAP-16 Agent framework adoption

- **Layer and type:** Agents. GTM.
- **Severity:** Medium. The metric is noisy, but the default framework shapes where agents are deployed.
- **Customer requirement:** Developers adopt a default open-source framework that maps onto a managed runtime.
- **AWS capability and status:** Strands Agents: 38.7M PyPI downloads in 30 days. bedrock-agentcore SDK: 7.6M.
- **Google's actual limitation:** ADK: 11.6M PyPI downloads in 30 days, 3.3x fewer. ADK leads on GitHub stars (22.5k against 9.4k), so interest is higher than deployment.
- **Commercial consequence:** HYPOTHESIS (M): agents built on Strands deploy to AgentCore by default. Downloads include CI and dependency installs, so the true gap in active developers is unknown.
- **Credible workaround:** Partial. ADK's star lead shows interest that distribution could convert.
- **Response:** **Improve distribution:** ADK templates that deploy to Agent Runtime in one step, and integrations with the coding agents developers already use. **Trade-off:** developer-relations spend, and a risk of fragmenting effort with the Antigravity SDK.
- **Evidence:** PyPI and GitHub (INDEPENDENT, M) [51] [61]. [INPUT: share of ADK projects that deploy to Agent Runtime]
- **Accountable function:** Developer relations, with Agent Platform product management.

### GAP-17 Self-serve rack-scale Vera Rubin

- **Layer and type:** Infrastructure. Commercial.
- **Severity:** Medium. Most rack-scale buyers negotiate, so self-serve matters to a smaller segment.
- **Customer requirement:** Short, self-serve blocks of Vera Rubin capacity at a published price.
- **AWS capability and status:** P7-VeraRubin and P7-Rubin: GA on 2026-12-01 through Capacity Blocks only, one region each, at $28.93 and $25.83 per GPU-hour.
- **Google's actual limitation:** A5X is reservation-only through the account team, with no public price. First instances were live on 2026-10-21, and NVIDIA said GA was planned for November (not confirmed).
- **Commercial consequence:** HYPOTHESIS (M): AI startups and research teams that buy short blocks start on AWS.
- **Credible workaround:** Yes. Reservations through the account team; TPU capacity as an alternative.
- **Response:** **Improve distribution:** publish A5X block pricing. **Trade-off:** published prices limit negotiation and expose scarce capacity to short-term buyers.
- **Evidence:** AWS launch and pricing (FACT, H) [42] [62]; Google GPU docs (FACT, M) [63]; NVIDIA (OTHER-CLAIM) [64].
- **Accountable function:** Compute Engine accelerator product management.

### GAP-18 On-demand GPU access and price

- **Layer and type:** Infrastructure. Commercial.
- **Severity:** Medium. Affects experimenters and bursty inference buyers; committed buyers are well served.
- **Customer requirement:** GPUs on demand, without a reservation, at a competitive hourly price.
- **AWS capability and status:** Broad on-demand GPU access; H100 on demand at $6.88 per GPU-hour. Plan for 2M more NVIDIA GPUs over two years (AWS-CLAIM).
- **Google's actual limitation:** No unreserved on-demand capacity for A5X, A4X Max, A4X, A4 or A3 Ultra. H100 on demand at $11.68. Google is cheaper on flexible and committed capacity: B200 on DWS flex at $8.06; H200 on a 3-year commitment at $4.65.
- **Commercial consequence:** HYPOTHESIS (M): exploratory and bursty workloads start on AWS and sometimes stay.
- **Credible workaround:** Yes. DWS flex start, spot and committed-use discounts.
- **Response:** **Deliberately concede** on-demand list price for older GPUs, and **Improve distribution** of DWS flex as the default entry point. **Trade-off:** some exploratory workloads go elsewhere.
- **Evidence:** list prices (FACT, H) [63] [65]; AWS plan (AWS-CLAIM) [66].
- **Accountable function:** Compute Engine accelerator product management.

### GAP-19 Anchor-lab committed capacity

- **Layer and type:** Silicon. Commercial.
- **Severity:** Medium. Anchor tenants fund silicon roadmaps and validate them for other buyers, but Google's TPU business is broader than its anchors.
- **Customer requirement:** Frontier labs want multi-gigawatt, multi-year capacity on a credible roadmap.
- **AWS capability and status:** Anthropic up to 5 GW of Trainium; OpenAI about 2 GW (FACT). Trainium revenue commitments above $225B (AWS-CLAIM, Q1 2026).
- **Google's actual limitation:** Named lab capacity is about 4.5 GW: Anthropic up to 1M TPUs (more than 1 GW in 2026) plus about 3.5 GW via Broadcom from 2027, "dependent on Anthropic's continued commercial success". Meta is reported to be nearing TPU leases, unsigned.
- **Commercial consequence:** HYPOTHESIS (M): the larger anchor book helps AWS argue that Trainium is the safer multi-year bet. Concentration risk is real on both sides.
- **Credible workaround:** Partial. Nearly 100 TPU customers (GOOGLE-CLAIM) and TPU systems placed in customers' own data centers broaden the base.
- **Response:** **Build** through sales: sign a second anchor, with Meta the visible candidate. **Trade-off:** anchor deals carry low margins and divert capacity from Cloud customers and from Google's own models.
- **Evidence:** lab commitments (FACT, H) [67] [52] [68] [69]; AWS claim [70]; Meta report (INDEPENDENT, L–M) [71]; TPU customers (GOOGLE-CLAIM) [12].
- **Accountable function:** Cloud TPU business development.

### GAP-20 Custom accelerators in APAC regions

- **Layer and type:** Infrastructure. Product.
- **Severity:** Medium. Affects APAC buyers who want custom silicon in country; NVIDIA GPU coverage is broadly comparable.
- **Customer requirement:** Current custom accelerators in country for training and inference.
- **AWS capability and status:** Trn2 instance types are listed in Tokyo, Mumbai, Hyderabad and Melbourne. The study's delivery ledger rates Trainium2 LIMITED-AVAILABILITY because capacity remains sold out, so a listing is not obtainable capacity.
- **Google's actual limitation:** Trillium in Tokyo and v5e in Singapore. No Ironwood zone in APAC (FACT, M; the zone table may be incomplete). The same listing test applies: the Trillium Tokyo listing does not show obtainable volume either.
- **Commercial consequence:** HYPOTHESIS (L–M): APAC customers wanting TPU economics in country must accept an older generation or cross-border processing.
- **Credible workaround:** Yes. NVIDIA GPUs in APAC regions (AWS stronger in Seoul and Jakarta, Google in Singapore); Ironwood in US regions where residency allows.
- **Response:** **Build:** Ironwood or TPU 8 in Tokyo and one more APAC region. **Trade-off:** fragments scarce supply away from the large US pods, and smaller pods give up part of the scale-up advantage.
- **Evidence:** region tables (FACT, M) [72] [38] [37]; ledger rating in `04-promise-delivery-ledger.md`.
- **Accountable function:** Cloud TPU product management, with JAPAC infrastructure planning.

### GAP-21 Analyst positioning

- **Layer and type:** Ecosystem. GTM. Not a single capability.
- **Severity:** Medium, provisional. The evidence is one-sided.
- **Customer requirement:** Enterprise shortlists often start from analyst reports.
- **AWS capability and status:** A Leader in the Gartner 2025 Magic Quadrant for AI Application Development Platforms (FACT).
- **Google's actual limitation:** Google's placement in the same report was not verified (L). 2026 reports were not captured.
- **Commercial consequence:** Unknown. If Google is also a Leader, there is no gap.
- **Credible workaround:** Not applicable until placement is known.
- **Response:** **Improve distribution** through analyst relations if a gap is confirmed. **Trade-off:** effort with low marginal value if Google is already a Leader.
- **Evidence:** AWS analyst page (FACT) [73]. [INPUT: Google's placement in the Gartner and Forrester 2025–26 AI platform and agent reports]
- **Accountable function:** Analyst relations.

---

## Low gaps

### GAP-22 Managed agent payments

- **Layer and type:** Agents. Product.
- **Severity:** Low. Agent-initiated payments are an early market.
- **Customer requirement:** Agents that can pay merchants through managed, auditable rails.
- **AWS capability and status:** AgentCore payments: GA on 2026-11-29 in 5 regions, with Stripe, PayPal and Amazon Pay; x402 GA since August.
- **Google's actual limitation:** Google authored the AP2 open protocol (v0.2, donated to the FIDO Alliance) but offers no managed payments service that the research found.
- **Commercial consequence:** Small today; relevant to commerce and travel agents.
- **Credible workaround:** Yes. Customers can call payment providers' APIs from Agent Runtime.
- **Response:** **Partner** with payment providers to run AP2 inside Agent Runtime as a managed option. **Trade-off:** shared economics, and protocol neutrality weakens if Google ships its own wallet later.
- **Evidence:** AgentCore payments (FACT, H) [74]; AP2 (FACT, H) [75].
- **Accountable function:** Agent Platform product management.

### GAP-23 Large open-weight model

- **Layer and type:** Models. Product.
- **Severity:** Low. Demand for a 1T-class open-weight model is unproven.
- **Customer requirement:** A large open-weight model that sovereign or self-hosting buyers can run and tune.
- **AWS capability and status:** Amazon Ergo 1.0: GA on Bedrock, 1.1T total and 55B active parameters, open weights; #2 of 36 open models on AA and the top US open model.
- **Google's actual limitation:** Gemma 4 stops at small models (26B A4B on MaaS at $0.15/$0.60). No large open-weight model.
- **Commercial consequence:** Small. Ergo's reported license clause for large hosts, its verbosity and structured-output error rates of 35–51% limit uptake (INDEPENDENT, M), and third-party hosts already undercut Bedrock on Ergo.
- **Credible workaround:** Yes. Agent Platform hosts third-party open-weight models, often cheaper than Bedrock (gpt-oss-120b 40% lower).
- **Response:** **Deliberately concede.** **Trade-off:** cedes the "top US open model" narrative to Amazon, and leaves sovereign self-hosting buyers to Ergo or non-US models.
- **Evidence:** AA (INDEPENDENT, H for rank order) [76]; model card and license discussion (FACT; OTHER-CLAIM, M) [77] [78]; error rates and hosts (INDEPENDENT, M) [79] [80]; Agent Platform prices (FACT, H) [35].
- **Accountable function:** Google DeepMind open models.

---

## Evidence-limited gaps and the data that would settle them

### Gaps in this register that rest on thin evidence

- **GAP-02 Spend share.** One survey, fielded before any Gemini 4 release. [INPUT: Agent Platform Gemini 4 token and revenue share, December 2026 versus September 2026]
- **GAP-03 Capacity and quota.** The 429 evidence is developer reports, not rates: 10–15% with peaks of 45% on Gemini 2.0 Flash in 2025, and low-volume failures in 2026. The quota applied to a new account was not verified on either cloud. [INPUT: 429 rate by tier, model and region; quota-increase turnaround; deals lost or delayed on capacity]
- **GAP-08 Cost per task versus GPT-6.2.** One index and one task mix. An independent cost-per-task study on enterprise agent workloads would confirm or overturn it.
- **GAP-11 and GAP-16 Developer mindshare and framework adoption.** Surveys and download counts, not active use. [INPUT: Antigravity and Gemini CLI active users after the Code Assist migration; ADK projects deployed to Agent Runtime]
- **GAP-21 Analyst positioning.** One side captured. [INPUT: Google's Gartner and Forrester placements, 2025–26]
- **GAP-07 Claude cost per task on Agent Platform.** One measurement source (AA), one five-day window, two models, and no explanation, since cache prices are identical. Reproduction with Google's own harness on Opus and Sonnet at two effort levels would settle it.

### Matrix rows rated Insufficient evidence that could hide a gap

| Area | Why it could be a gap | Data that would settle it |
|---|---|---|
| Win and loss versus Bedrock | No row can show where deals are actually lost | [INPUT: win/loss against Bedrock by reason code, segment and region] |
| Negotiated prices | Every price row uses list prices | [INPUT: distribution of negotiated discounts on Gemini, Claude-on-Agent-Platform and TPU deals versus list] |
| Reserved Claude 5.x capacity | AWS publishes a Reserved tier for older Claude; Google publishes none | [INPUT: Agent Platform Provisioned Throughput coverage and price for Claude 5.x] |
| Latency SLO for frontier models | Neither cloud commits to latency on current frontier models: Google's SLO names only Gemini 2.5, and Bedrock's SLA covers uptime only. The uptime gap (99.5% against 99.9%) is now in GAP-03 | [INPUT: plan and date for a Gemini 4 latency SLO] |
| Support terms and quality | Not researched on either cloud. A first Google workload in an AWS-primary estate also needs support onboarding, which the AWS side already has | [INPUT: support plan terms, response-time commitments and enterprise support satisfaction for Agent Platform versus AWS] |
| Spend-control enforcement | A widely discussed late-alert report; no test on either side | Independent test of spend-cap enforcement latency on both clouds; [INPUT: cap enforcement latency distribution] |
| Next-generation silicon | Both roadmaps are unshipped | [INPUT: TPU 8t and 8i private-preview status and GA date]; MLPerf submissions for Ironwood and Trainium3 |
| Agent identity | AWS is in preview; Google's stage was not captured | [INPUT: Agent Identity API launch stage and adoption] |
| Lab harness as a service | Claude Managed Agents is in preview on Bedrock; its status on Agent Platform is unknown | [INPUT: technical and contractual status of Claude Managed Agents on Agent Platform] |
| Contact center AI | Amazon Connect is established; Google's CX product status was not verified | [INPUT: GA status, pricing and reference customers for Gemini Enterprise for Customer Experience] |
| Legacy code modernization | AWS Transform has a mainframe agent in preview; the Google offering was not researched | [INPUT: Google's mainframe and legacy modernization offering and partners] |
| GSI and partner capacity | AWS claims 22 FDE partners and a $1B FDE investment; Google's programs were not researched | [INPUT: partner-program metrics, certified AI practitioners at top GSIs, partner-sourced AI revenue] |
| Marketplace scale | AWS gives scale; Google gives only growth | [INPUT: Google Cloud Marketplace AI and agent transaction value and fee terms] |
| Startup programs | Google's credits are known; AWS Activate was not captured | AWS Activate AI terms; [INPUT: startup cohort retention onto paid Agent Platform usage] |
| Office and agent-suite adoption | Vendor claims only, on both sides | [INPUT: paid Gemini Enterprise seats, realized price per seat, and Workspace with Gemini seats] |
| Compliance attestations | Not captured for Gemini 4, Ergo or new Claude versions | [INPUT: Gemini 4 attestation list (FedRAMP, ISMAP, IRAP and others) and dates] |
| APAC in-region uptake | Single Zone Provisioned Throughput exists, but uptake is unknown | [INPUT: in-region Provisioned Throughput uptake by APAC country] |
| Service reliability | Incident lists are not availability rates | [INPUT: measured monthly availability of Gemini and Claude endpoints on Agent Platform]; AWS equivalent if published |

---

## Sources

1. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
2. Artificial Analysis homepage (Capability Index) — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/
3. LMArena Agent Index — BenchLeader, 2026-12-05 (accessed). https://www.benchleader.com/benchmarks/lmarena_agent_index
4. WebDev Arena November ranking — Neoteo, 2026-11. https://www.neoteo.com/en/claude-opus-55-leads-the-reported-november-webdev-arena-ranking
5. 2026 Q2 Earnings Call transcript — Alphabet, 2026-07-22. https://s206.q4cdn.com/479360582/files/doc_events/2026/Jul/22/2026_Q2_Earnings_Transcript.pdf
6. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
7. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
8. Standard PayGo — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
9. Amazon Bedrock endpoints and quotas — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/general/latest/gr/bedrock.html
10. Google Vertex not suitable for small production workloads in practice? Error 429 — Google Developer forums, 2026-02-19. https://discuss.google.dev/t/google-vertex-not-suitable-for-small-production-workloads-in-practice-error-429-resources-exhausted/332643
11. 2026 Q1 Earnings Call transcript — Alphabet, 2026-04-29. https://s206.q4cdn.com/479360582/files/doc_events/2026/Apr/29/2026_Q1_Earnings_Transcript.pdf
12. Alphabet (GOOGL) Q3 2026 Earnings Call Transcript — The Motley Fool, 2026-10-29. https://www.fool.com/earnings/call-transcripts/2026/10/29/alphabet-googl-q3-2026-earnings-call-transcript/
13. Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/
14. Agent Platform pricing (Google models) — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
15. Gemini Developer API pricing — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/pricing
16. Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
17. Pricing — Claude API Docs — Anthropic, 2026-12-05 (accessed; re-checked for the Managed Agents conflict). https://platform.claude.com/docs/en/about-claude/pricing
18. Document history for the Amazon Bedrock User Guide — AWS, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html
19. AI cost governance — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/
20. Amazon Bedrock Gateway and smart routing (gated preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
21. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
22. Welcome to Gemini at Work 2026 — Google Cloud blog, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
23. Model versions and lifecycle — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
24. Models (Gemini API) — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/models
25. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
26. Amazon Ergo-1.0 model card — AWS Bedrock User Guide, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
27. Amazon Q Developer — AWS, 2026-12-05 (accessed). https://aws.amazon.com/q/developer/
28. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
29. Google models (Agent Platform) — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models
30. Gemini Online Inference API SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
31. Amazon Bedrock pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/bedrock/pricing/
32. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
33. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
34. Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
35. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
36. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
37. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
38. TPU regions and zones — Google Cloud docs, 2026-12-02. https://docs.cloud.google.com/tpu/docs/regions-zones
39. Cloud TPU release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
40. Announcing Ironwood TPUs General Availability and new Axion VMs — Google Cloud blog, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
41. Amazon EC2 Trn3 UltraServers — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/instance-types/trn3/
42. EC2 P7-VeraRubin and P7-Rubin GA — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-p7-verarubin-rubin-available/
43. Amazon unveils Trainium3SR — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
44. Claude Opus 5.5 model card — AWS Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html
45. Inference profiles with limited model selection — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-limited-model-selection.html
46. Gemini Enterprise locations — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/locations
47. Data residency — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
48. Stack Overflow Survey: AWS Leads Cloud Usage, Azure and Google Nearly Tied — Virtualization Review, 2026-10-06. https://virtualizationreview.com/articles/2026/10/06/stack-overflow-survey-aws-leads-cloud-usage-azure-and-google-nearly-tied.aspx
49. Stack Overflow Developer Survey 2026 — Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
50. The results of the 2026 Developer Survey are here — Stack Overflow, 2026-10-06. https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/
51. pypistats: strands-agents — pypistats.org, 2026-12-05 (accessed). https://pypistats.org/api/packages/strands-agents/recent
52. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
53. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
54. Google Cloud launches new cloud region in Thailand — Google Cloud Press Corner, 2026-01-21. https://www.googlecloudpresscorner.com/2026-01-21-Google-Cloud-Launches-New-Cloud-Region-in-Thailand,-Bolstering-its-Commitment-to-Advancing-the-Countrys-AI-Driven-Digital-Economy
55. Google announces US$15B Malaysia investment — Google Cloud Press Corner, 2026-11-04. https://www.googlecloudpresscorner.com/2026-11-04-Google-Announces-Digital-Infrastructure-Expansion-Local-Jobs-Water-Replenishment-and-Clean-Energy-Initiatives-with-US-15-Billion-Malaysia-Investment
56. Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
57. AWS Price List API, AmazonBedrockFoundationModels — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/region_index.json
58. AWS Greenlight (Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview
59. AWS re:Invent takeaways: provable security could unlock agents — SiliconANGLE, 2026-12-04. https://siliconangle.com/2026/12/04/aws-re-invent-takeaways-provable-security-could-unlock-agents-awsreinvent/
60. Model Armor — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/security/products/model-armor
61. google-adk — PyPI, 2026-12-03. https://pypi.org/project/google-adk/
62. Amazon EC2 Capacity Blocks for ML pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/capacityblocks/pricing/
63. GPU machine types — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/compute/docs/gpus
64. Google Cloud and NVIDIA Announce General Availability of NVIDIA Vera Rubin Infrastructure — NVIDIA, 2026-10-21. https://blogs.nvidia.com/blog/google-cloud-vera-rubin-infrastructure/
65. Accelerator-optimized pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/compute/pricing/accelerator-optimized
66. 2026 AWS re:Invent News Briefing — About Amazon, 2026-12-03. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
67. Anthropic and Amazon expand collaboration for up to 5 GW — Anthropic, 2026-04-20. https://www.anthropic.com/news/anthropic-amazon-compute
68. Expanding our use of Google Cloud TPUs and services — Anthropic, 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
69. Broadcom Form 8-K — SEC, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
70. Amazon (AMZN) Q1 2026 Earnings Call Transcript — The Motley Fool, 2026-04-29. https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/
71. Google TPU Lease: Meta Nears Deal for 75% of Blackstone-Backed Crux AI Capacity — Tech Times (citing Bloomberg), 2026-12-03. https://www.techtimes.com/articles/332116/20261203/google-tpu-lease-meta-nears-deal-75-blackstone-backed-crux-ai-capacity-not-yet-online.htm
72. Amazon EC2 instance types by Region — AWS docs, 2026-12-05 (accessed). https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-regions.html
73. AWS analyst reports (Gartner 2025 Magic Quadrant for AI Application Development Platforms) — AWS, 2025. https://aws.amazon.com/resources/analyst-reports/
74. AgentCore payments supports agentic e-commerce — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/
75. Agent Payments Protocol — AP2, 2026-12-05 (accessed). https://ap2-protocol.org/
76. Amazon Ergo — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
77. Amazon-FMR/Ergo — Hugging Face, 2026-12-01. https://huggingface.co/Amazon-FMR/Ergo
78. Amazon Ergo: A fast, cost-effective open-weights model — Hacker News, 2026-12-01. https://news.ycombinator.com/item?id=50718402
79. Amazon Ergo 1.0 Review: Benchmarks, Pricing and Our Tests vs Claude Opus 5.5 — AI/ML API blog (a reseller), 2026-12-01. https://aimlapi.com/blog/amazon-ergo-review
80. Amazon Ergo 1.0 providers — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/amazon/ergo-1.0
81. Amazon Bedrock Service Level Agreement — AWS, 2023-10-04 (fetched 2026-12-05). https://aws.amazon.com/bedrock/sla/
82. Amazon.com Announces Third Quarter Results — Amazon IR, 2026-10-29. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
