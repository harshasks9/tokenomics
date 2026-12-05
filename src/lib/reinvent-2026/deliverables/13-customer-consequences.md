# Customer and competitive consequences: by segment and across JAPAC

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

This document turns the re:Invent 2026 evidence into consequences for customer segments and for the JAPAC markets. It does not repeat the per-announcement answers to mandate §8, which are in `02-announcement-inventory.md`. Position labels use the study's scale (Structurally ahead to Structurally disadvantaged) and describe Google relative to AWS. Moves carry a priority (P0, P1, P2 or Deliberately concede) and a trade-off.

## 1. What changed for customers at re:Invent 2026

**Bedrock added a cheap first-party open-weight model to a catalog with both leading closed labs.** Bedrock and Microsoft Foundry both carry Claude and OpenAI models. Google's Agent Platform carries Claude but not OpenAI's proprietary models (FACT, M) [118][3].
- Claude ships on Bedrock, Vertex (now Gemini Enterprise Agent Platform) and Anthropic's own API on the same day, at identical list prices (FACT, H) [1][2][3].
- OpenAI's GPT-6 family is on Bedrock. The re:Invent Daybreak cyber models are limited to eligible customers (FACT, H) [4]; base GPT-6 Sol and Luna have ungated list prices and are probably GA (HYPOTHESIS, M) [2]. AWS is OpenAI's "exclusive third-party cloud distribution provider for OpenAI Frontier" (FACT, H) [5].
- Amazon Ergo 1.0 is GA on Bedrock at $1/$3 per 1M tokens with open weights (FACT, H) [6]. It scores 38 on the Artificial Analysis index, rank 18 (INDEPENDENT; H for rank, M for the score) [7].

**Agents were sold on trust, mostly in preview.** IAM agent identity, CloudTrail attribution, Greenlight automated-reasoning rules, Bedrock Gateway budgets and Continuum agent discovery are preview or gated preview, mostly without prices or Region lists (FACT, H) [8][9][10][11]. AI cost governance in AWS Billing is GA and free (FACT, H) [12].

**Sovereignty moved on premises.** Claude, and stated OpenAI models, can run in customer data centers through AWS AI Factories. Pricing, country list and SLA are unpublished. Named customers are only exploring. Reported lead time is 3 to 6 months (FACT for the announcement; INDEPENDENT, M for lead time) [13][14]. Google's Gemini on Google Distributed Cloud (GDC) air-gapped has been GA since 2025-08-28 (FACT, H) [15].

**AWS entered office productivity and team coding.** Quick Docs is in preview, with Sheets and Slides due January 2027. Shared Kiro Crew and a pooled Kiro and Quick license launched (FACT, H) [16][17][18][19].

**Nothing changed in the APAC footprint.** No new Region was launched or announced. New services reach Tokyo, Sydney, Mumbai and Singapore first, and several previews are US or EU only (FACT, H) [20][21]. Ergo is served only through global or US-geo cross-Region inference (FACT, H) [6].

**Price direction diverged in the same week.**
- Claude prices are flat or falling. Bedrock cut the Sonnet 5.5 cache-read price by 50% on 2026-10-07 (FACT, H) [22].
- Gemini 4 Carbon and Argon's launch promotion (50% credit-back, effectively $2/$10) ended on 2026-11-30, so early adopters' effective prices doubled on 2026-12-01. The list price stayed at $4/$20, the same as Opus 5.5. Gemini 3.6–3.8 Flash list prices double to $1.50/$7.50 on 2027-01-01, a genuine list increase. Gemini outputs over 32K tokens are billed even when the request fails, from 2026-11-13; this is the clearly customer-hostile change. Gemini 4 cache writes are charged from 2027-01-12, as Claude's already are (FACT, H) [23][1].
- Ergo's headline price is low, but it is verbose. Artificial Analysis measures $1.67 per index task for Ergo against $0.41 for Claude Haiku 5.5, which scores about the same (37 against 38), though Ergo finishes tasks in half the time (7.8 against 15.5 minutes) (INDEPENDENT, M) [7]. By the same test, no Gemini 4 model is on AA's cost frontier either.

**What did not change.** Developers still choose coding agents by model lab, and Claude Code leads every survey found (INDEPENDENT, H) [24][25]. Menlo, an Anthropic investor, puts enterprise LLM API spend at Anthropic 55%, OpenAI 31% and Google 9%, down from 21% (INDEPENDENT, M) [26]. Its fieldwork ran 8–26 September 2026, before any Gemini 4 release, so it cannot separate model quality from enterprise availability. Because Claude is the same model at the same price on both clouds, the cloud decision for Claude workloads turns on residency, batch pricing, quotas, commitments and the incumbent relationship.

**Net reading (HYPOTHESIS, M).** re:Invent strengthened AWS where the incumbent relationship decides: enterprise governance, regulated buyers, ISV distribution and most of APAC's public sector. It did little for the developer-led decision. Google's best-evidenced advantages are shipped on-prem Gemini, Claude batch at 50%, in-country Gemini in India and Singapore, real-time voice (Gemini 4 Live, on the Gemini API) and knowledge-worker distribution. Its largest self-inflicted problem this quarter is price and lifecycle predictability.

## 2. Segment implications

### 2.0 Summary

| Segment | Google position vs AWS | What decides it | Highest-value Google move |
|---|---|---|---|
| AI-native startups | Behind but recoverable | Lab access, credits, quotas, price predictability | Price locks and quota floors for startup-program members (P1) |
| Digital natives | At parity | Unit cost at scale, latency, existing estate | A Gemini 4 latency SLO (part of P0-3) and enforced spend caps (P1) |
| Large enterprises | Behind but recoverable | Incumbent agreement, governance, SI programs | Model lifecycle guarantees; GA references against AWS previews (P1) |
| Regulated industries | Ahead today, potentially temporary (on-prem); behind on incumbency | Residency, on-prem, regulator acceptance | Publish GDC Gemini pricing and in-country frontier processing (P1; Japan becomes P0 only if a 30-day review finds recorded deal blockers) |
| Software companies and ISVs | Behind but recoverable | Where their customers buy; co-sell; marketplace drawdown | Marketplace and co-sell terms for agent ISVs (P1) |
| Developers and engineering leaders | At parity (both secondary to the labs) | Model lab; tool stability | Stop product churn; govern third-party agents (P1) |
| CIOs, CTOs, CFOs | CIO: materially behind in AWS-primary regulated estates; behind but recoverable in multicloud and Workspace estates. CTO: at parity. CFO: behind but recoverable | Risk, architecture, cost predictability | A price and lifecycle predictability policy: end failed-output billing, no silent model substitution, 6 months' notice of changes (P0-2) |

### 2.1 AI-native startups

**What they buy and how they decide.** Tokens from the best available model, credits, accelerator capacity and high rate limits. The founding team picks the lab first, then the channel that gives the most credits, the highest quota and the most predictable bill (HYPOTHESIS, M; consistent with Menlo's survey, which tracks spend by lab, not cloud; Menlo is an Anthropic investor [26]).

**Announcements that matter.**
- Ergo at $1/$3, open weights (FACT, H) [6]. AWS claims more than 400 tokens/s. Artificial Analysis measured about 164 at launch and about 300 on 2026-12-05; OpenRouter's launch-week median was 147, rising to 188–209 (INDEPENDENT, M) [123][116][27].
- OpenAI's Daybreak cyber models on Bedrock for eligible customers [4]; base GPT-6 Sol and Luna probably GA (HYPOTHESIS, M) [2].
- Claude Managed Agents for Bedrock (public preview, 14 Regions) [28]. No extra charge during the preview; the $0.08 per session-hour is Anthropic's own-platform price and does not apply on Bedrock (FACT) [28][1].
- Trainium3 UltraServer Capacity Blocks at $4.47 per chip-hour against Ironwood at $12.00 on demand and $5.40 on a 3-year commitment (FACT, H; not normalized for performance) [29][30].

**Where AWS gained.** One bill for Anthropic and OpenAI. A low-priced first-party model to anchor cost conversations. Published default quotas that are high for Claude: Opus 5.5 at 30M tokens per minute cross-Region (FACT, H) [31].

**Where Google is better placed.**
- Batch economics on the same model. Vertex sells 50% batch on every current Claude model, including Opus 5.5, Sonnet 5.5 and Haiku 5.5. Bedrock lists no batch tier for those three (FACT, H) [3][2]. One caveat: Vertex's Opus 5.5 global batch price is listed at $2.50/$12.50, above Anthropic's $2/$10, which looks like a page error (FACT, M).
- Cheaper open-weight models: gpt-oss-120b costs 40% less and Qwen3 Coder 480B input 51% less on Vertex (FACT, M) [3][22].
- Documented AI startup credits of up to $350K over two years (FACT, H) [32]. AWS credit tiers were not captured, so this is not a verified comparison.
- Gemini 4 Argon and Hydrogen have the shortest first-answer times among AA's top-10 models at their default High or Xhigh settings (34 s and 44 s, against 133–325 s for Anthropic and OpenAI at Max effort) (INDEPENDENT, M) [7]. This is not effort-matched: Ergo (16.7 s) and Claude Opus 5.5 at low effort (4.8–6.5 s) are faster [7]. From 2026-12-15, Argon requests on the Gemini API auto-route to Carbon (86.0 s) [52].

**Where Google is behind.**
- No OpenAI proprietary models. This is contractual, not technical.
- Price predictability. Effective Carbon and Argon prices doubled on 2026-12-01 when a launch promotion ended, and Flash 3.6–3.8 list prices double on 2027-01-01. Two new charges start: failed outputs over 32K tokens are billed from 2026-11-13, and Gemini 4 cache writes from 2027-01-12 [23]. The cache-write rate and the +10% regional premium match Claude's terms on Bedrock [1]. For a startup whose gross margin is token cost, the effective doubling and the Flash increase are a direct cost of choosing Google.
- Throughput access. Gemini 4 Neon is "available to verified enterprise customers in select regions" (FACT, H) [33]. Standard PayGo tiers for Pro-class Gemini start at 500K TPM and reach 10M TPM only above $50K of 30-day spend (FACT, H) [34]. These are organization-level priority thresholds on the global endpoint, which Google says are "not a hard cap"; Bedrock publishes hard per-account defaults. The two do not reduce to one ratio. Default Claude-on-Vertex quotas are not published (gap).
- Framework mindshare: strands-agents had about 3.3x the PyPI downloads of google-adk in the 30 days to 2026-12-05 (INDEPENDENT, H for counts, L as an adoption proxy) [35].

**What Google should do.**
1. Offer startup-program members a 12-month price lock on Gemini 4 Hydrogen and Gemini 3.8 Flash at current list (P1, Improve distribution; the Flash level is decided in D2 under P0-2). Trade-off: forgoes the margin the increases were meant to recover, spends scarce capacity on low-margin tokens, and sets an expectation other segments will ask for.
2. Publish a quota floor for startup-program members on Gemini 4 and on Claude-on-Vertex (P1, Improve distribution). Trade-off: commits scarce capacity while Google says it is supply constrained [36].
3. Lead startup sales with "same Claude, half price in batch" (P1). Trade-off: grows partner-model consumption rather than Gemini, though it still fills Google capacity.

**What would change this view.** AWS adding a batch tier for Claude 5.5 models. Independent Ergo benchmarks showing a cost-per-task advantage. Startup-cohort win/loss data [INPUT: startup win/loss vs AWS by model lab, H2 2026]. Published AWS Activate credit tiers.

### 2.2 Digital natives

**What they buy and how they decide.** Scaled consumer platforms, marketplaces and fintechs buy committed infrastructure, inference with latency targets, data platforms and real-time voice. They decide on unit economics at scale and on the engineering cost of moving an existing estate (HYPOTHESIS, M).

**Announcements that matter.** Bedrock Gateway and smart routing (gated preview; monday.com self-reports 57% savings) [10][37]. Free AI cost governance [12]. Ergo and Trainium3 for low-cost serving [38]. P7 Vera Rubin GA, through Capacity Blocks in one US Region each [37]. Athena on DuckDB (preview), aimed at BigQuery's serverless simplicity [37].

**Where AWS gained.** Cost-control tooling that is GA today (the billing dashboard) or close (Gateway). Real customer migrations in APAC, such as LINE MAN Wongnai (10M users) to the Thailand Region (AWS-CLAIM, H) [39].

**Where Google is better placed.**
- Real-time voice. Gemini 4 Live is #4 on the Artificial Analysis speech-to-speech index with 0.39 s to first audio; Nova 2 Sonic is unranked (INDEPENDENT, M) [7]. Live-audio list prices are identical on both clouds ($3 in, $12 out per 1M tokens) (FACT, H) [23][22].
- Guardrail cost: Bedrock GuardrailChecks costs about $0.28 per 1M tokens per check at 4 characters per token, about 2.8x Model Armor's $0.10 (ESTIMATE; units differ; the older content-filter SKU is about 6x) [40][22].
- Data activation without migration: BigQuery cross-cloud connections to AWS, Azure and Salesforce went GA on 2026-11-25 (FACT, H) [41].

**Where Google is behind.**
- Trust in spend controls. A 4 Dec Hacker News thread about a $76K bill after a Vertex budget alert fired about 10 hours late drew 578 points (OTHER-CLAIM for the user's report, unverified) [42].
- Billing for failed long outputs [23].
- Uptime commitment. Google's Gemini Online Inference SLA is 99.5% monthly uptime with 10/25/50% credits; Bedrock's is 99.9% per Region with 10/25/100% credits (FACT, H) [43][119]. Neither commits to latency for current frontier models: Google's provisioned-throughput latency SLO names only Gemini 2.5 models, and Bedrock has none (FACT, H) [43][119].
- Incumbency: most digital natives that started before 2020 run on AWS (HYPOTHESIS, M).

**What Google should do.**
1. Publish a Gemini 4 latency SLO (part of P0-3) and state the uptime gap against Bedrock in P0-1's reliability terms (Build). Trade-off: SLA credits become a real liability while capacity is tight.
2. Prove real-time spend caps with a published enforcement latency (P1, Build). Trade-off: hard caps cut revenue at the moment customers are consuming most.
3. End failed-request billing for Gemini outputs over 32K tokens now (part of P0-2). Trade-off: absorbs the cost of wasted decode.

**What would change this view.** Independent latency and reliability data for Bedrock against Vertex at scale. Evidence that Bedrock Gateway's savings hold outside AWS's own tests.

### 2.3 Large enterprises

**What they buy and how they decide.** Enterprise agreements with committed spend, governance, knowledge-worker suites, coding at scale, and SI-led transformation programs. They decide through the incumbent cloud relationship, procurement vehicles (commit drawdown, marketplace), risk teams and SIs (HYPOTHESIS, M).

**Announcements that matter.** The agent trust stack (IAM identity, CloudTrail attribution, Greenlight, Agent Registry quarantine, Continuum) [8][9][11]. Quick Docs [17]. Kiro Crew [18]. Joint AWS–OpenAI forward-deployed engineering and an FDE partner competency with 22 partners [44][45]. AWS reaching into Google estates: Security Hub for Google Cloud and Continuum discovery of agents on Google Cloud [46][11].

**Where AWS gained.** A coherent governance story, even if preview-heavy. Two frontier labs under one agreement. Services capacity to move pilots into production. Production references: Allianz (about 100,000 users), Cox Automotive, Delta, TUI (AWS-CLAIM/OTHER-CLAIM) [37].

**Where Google is better placed.**
- Knowledge-worker distribution on GA products. Gemini Enterprise lets users select Claude Opus 5.5 and Sonnet 5.5 (GA 2026-10-15) and Gemini 4 models (FACT, H) [47]. Google claims about 90% of the Fortune 100 use Gemini Enterprise (GOOGLE-CLAIM) [36].
- Quantified customer outcomes on GA products, for example Tata Steel with 300+ agents and SOMPO with 10,000+ custom agents (GOOGLE-CLAIM) [48]. No re:Invent 2026 launch outcome came with third-party corroboration (INDEPENDENT, M) [37].
- AWS's own record in office software. Quick has had four prior names, and Amazon shut WorkDocs (INDEPENDENT) [49][50].

**Where Google is behind.**
- Enterprise model API spend (9% in Menlo's survey, fielded before Gemini 4 shipped; Menlo is an Anthropic investor) [26].
- Product and model churn of its own: Gemini Code Assist stopped selling on 2026-10-09; Gemini 4 Argon was deprecated on the Gemini API about 10 weeks after launch; Gemini 2.5 Pro was removed from Gemini Enterprise in Japan (FACT, H) [51][52][47].
- No deterministic, automated-reasoning policy engine comparable to Greenlight is known at Google (FACT for absence in the research, M).

**What Google should do.**
1. Offer a long-term-support line: at least one GA Gemini model per tier supported for 24 months from GA at its GA price, with 6 months' overlap after its successor is GA in the same regions, at least 6 months' notice of retirement, and no automatic routing of a pinned model ID to a different model on any enterprise surface (P1, Build). Google already promises at least 12 months for GA models, but customers still face forced migrations every 12–16 months, and each one is a model-risk revalidation for a bank (FACT, H) [122]. The first step is P0-2: make the Gemini API's 2026-12-15 auto-route of Argon to Carbon opt-in or defer it [52]. Trade-off: higher serving cost and capacity tied to older models.
2. Sell governance for agents on any cloud, using Agent Gateway cross-cloud (Limited Preview) and Model Armor (P1, Improve distribution). Trade-off: helps customers run agents on AWS.
3. Lead with GA references against AWS previews, by name and by date (P1). Trade-off: invites scrutiny of Google's own preview items, such as TPU 8t and 8i.

**What would change this view.** Greenlight or IAM agent identity reaching GA with published prices. Evidence that Quick wins seats against Workspace. Enterprise win/loss [INPUT: Gemini Enterprise competitive win/loss vs Quick and Microsoft 365 Copilot].

### 2.4 Regulated industries

**What they buy and how they decide.** Financial services, healthcare and public sector buy residency, sovereignty, on-premises or air-gapped deployment, audit trails and attestations. Regulator acceptance and the already-certified estate decide (HYPOTHESIS, M).

**Announcements that matter.** Claude and OpenAI on premises in AI Factories [13]. Greenlight [9]. Nitro "zero operator access" for accelerators [37]. OpenAI Private Safety Processing (public preview) [4]. MUFG naming AWS "one of its primary AI providers", with Claude Code via Bedrock in production (AWS-CLAIM, H) [53].

**Where AWS gained.** The only announced route to Claude and OpenAI models on premises. Greenlight's deterministic rules speak to model-risk teams. The Register judged on-prem Claude more convincing to regulated buyers than a zero-retention promise (INDEPENDENT) [54].

**Where Google is better placed.**
- Shipped on-prem frontier AI. Gemini on GDC air-gapped has been GA since 2025-08-28 and is accredited to DoD IL6; named early users include GovTech Singapore, HTX, CSIT and KDDI (FACT, H) [15][55]. AWS's Claude-on-prem offer has no published price, SLA or production customer.
- Partner-operated sovereign clouds (Google Cloud Dedicated, for example S3NS in France) and Data Boundary across 25+ boundaries (GOOGLE-CLAIM that offered) [56].
- In-country Gemini processing in India and Singapore, where Bedrock has no in-country Claude 5.5 model (FACT, H) [57][58].
- Enterprise controls on the newest models. Gemini 4 Neon and Hydrogen ship with CMEK, VPC Service Controls and Access Transparency on online, batch and caching paths (FACT, H) [33].

**Where Google is behind.**
- On-prem is Gemini and Gemma only. No Claude or OpenAI on GDC was found.
- Residency is weak for the newest Gemini. Gemini 4 Neon and Hydrogen process only in the us and eu multi-regions. Outside the US and EU, in-region processing "requires Single Zone Provisioned Throughput", a capacity commitment (FACT, H) [33][57]. Google's own ledger scores this LIMITED-AVAILABILITY.
- Incumbency in regulated estates, most clearly Japan's Government Cloud (section 3.1).

**What Google should do.**
1. Publish GDC Gemini pricing and lead times and take the KDDI trial to GA (P1, Improve distribution). Trade-off: published prices anchor every sovereign negotiation.
2. Offer pay-as-you-go in-country processing for a current frontier model in Japan, India, Australia and Singapore (P1, Build; for Japan's like-for-like answer and P0 gate, see 3.1). Trade-off: fragments capacity into single-Region pools while Google is supply constrained.
3. Pursue Claude on GDC with Anthropic (P2, Partner). Trade-off: strengthens a model that competes with Gemini, and depends on Anthropic's terms.

**What would change this view.** AI Factories with Claude reaching a named production customer, a price or a country list. A Google latency or throughput SLA for in-country Gemini.

### 2.5 Software companies and ISVs

**What they buy and how they decide.** Model APIs embedded in products, deployment in their customers' clouds, co-sell and marketplace listings that let customers draw down cloud commitments. They go where their customers buy (HYPOTHESIS, M).

**Announcements that matter.** AWS Marketplace agent mode and agentic procurement, Express Checkout, about 6,000 agents and tools listed (AWS-CLAIM), and Salesforce's $8B+ of Marketplace sales (OTHER-CLAIM) [37]. Greenlight integrations with ServiceNow and Salesforce, and AgentCore Policy third-party guardrails (Check Point, Netskope, Zscaler and others) [9][59]. Quick industry partners such as FactSet, Morningstar and Harvey [16]. Marketplace fees of 3% for SaaS public offers (FACT, H) [60].

**Where AWS gained.** Distribution depth. For most ISVs the incumbent position of AWS in their customers' procurement is the deciding factor, and re:Invent added agent-specific purchase paths on top of it (HYPOTHESIS, M).

**Where Google is better placed.**
- Open protocols: A2A v1.0 under the Linux Foundation and AP2 donated to the FIDO Alliance (FACT, H/M) [61][62].
- An ISV selling into India, Singapore or Japan can embed Gemini with in-country processing (with provisioned throughput); on Bedrock it can only offer global routing for Claude 5.5 models in India and Singapore (FACT, H) [57][63].
- Gemma as an embeddable open base model, used by regional model builders (HYPOTHESIS, M) [64].

**Where Google is behind.** Marketplace scale and fee evidence for Google was not captured (gap). Framework downloads (2.1). No evidence that Gemini Enterprise's Agent Marketplace drives ISV revenue at AWS Marketplace's scale.

**What Google should do.**
1. Match or beat AWS Marketplace fees for agent and AI listings and count them fully toward commit drawdown (P1, Improve distribution). Trade-off: lower take rate. [INPUT: current Google Cloud Marketplace fee and drawdown terms]
2. Give ISVs an "embed Gemini in-country" package for India, Japan and Singapore without a per-ISV provisioned-throughput minimum (P1). Trade-off: Google carries the idle-capacity risk.

**What would change this view.** Google Marketplace transaction data [INPUT: Google Cloud Marketplace AI-listing GMV and growth]. ISV churn from Bedrock to Vertex or the reverse.

### 2.6 Developers and engineering leaders

**What they buy and how they decide.** Developers choose coding agents bottom-up, by model lab. Engineering leaders buy seats, governance and telemetry, and want stable tools (INDEPENDENT pattern across surveys, M) [24][25].

**Announcements that matter.** Shared Kiro Crew, Kiro reviewer, Kiro for VS Code, Kiro enterprise management, Ergo in Kiro (experimental, US-only inference) [18][37]. Strands Box and Greenlight as plugins for Claude Code and Codex [9]. Amazon Q Developer IDE plugins reach end of support on 2027-04-30 (FACT) [65].

**Where AWS gained.** Governance around third-party agents (sandboxing, policy, identity) that engineering leaders can adopt while developers keep Claude Code or Codex. Strands download volume [35].

**Where Google is better placed.** Measurable presence: Antigravity at 15% workplace use in JetBrains' survey (ambiguous; possibly India only), and Gemini Code Assist installs about 3x Amazon Q's (INDEPENDENT, L–M) [25][66]. Kiro is absent from all three independent surveys found (INDEPENDENT, M) [24][25]. Antigravity paid plans include Claude Sonnet 5.5 and Opus 5.5 (FACT, H) [67].

**Where Google is behind.** Churn: Code Assist stopped selling on 2026-10-09 and Gemini CLI users are told to migrate (FACT, H) [51]. Agent framework adoption [35]. Neither cloud's first-party tool is a top-three choice (INDEPENDENT, M).

**What Google should do.**
1. Freeze product naming and publish a two-year Antigravity commitment (P1). Trade-off: less freedom to reorganize the portfolio.
2. Govern Claude Code and Codex sessions through Agent Gateway and Model Armor, as AWS does with Greenlight (P1, Build). Trade-off: makes rival tools easier to adopt on Google Cloud.

**What would change this view.** Kiro appearing in an independent survey. Antigravity user numbers [INPUT: Antigravity weekly active developers by region].

### 2.7 CIOs, CTOs and CFOs

**CIO lens: risk, vendor consolidation, lifecycle.**
- AWS offers one contract for Anthropic, OpenAI and Ergo, plus a governance stack (FACT for catalog; previews for governance). Its product history argues for lifecycle clauses: Q Business and Bedrock Agents Classic moved to maintenance in June 2026, within about three years of launch (FACT, H) [68].
- Google offers GA knowledge-worker AI on Workspace and Gemini Enterprise, but has its own churn (2.3). Gemini 4 Neon and Hydrogen ship with CMEK, VPC Service Controls and Access Transparency on online, batch and caching paths (FACT, H); ML processing is confined to the us or eu multi-regions [33].
- Position: split by estate. AWS-primary regulated estates: Materially behind; Google competes for specific workloads as a second supplier. Multicloud and Workspace estates: Behind but recoverable. The incumbent agreement decides most accounts.

**CTO lens: architecture, model choice, capacity, portability.**
- Google leads on model preference rankings (LMArena text #1–3) and is tied for #2 on the Artificial Analysis index (INDEPENDENT, M–H) [69][7]. It has cross-cloud BigQuery (GA) and A2A.
- AWS offers P7 GA on day one, Trainium price points, Ergo's portable weights, and tooling that now manages Google Cloud resources (Security Hub, Systems Manager) [37][46].
- Newest custom silicon is US-only on both clouds (see 4.4).
- Position: At parity.

**CFO lens: predictability, commitments, cost control.**
- AWS: free AI cost dashboard (GA), per-user budgets (gated preview), flat Claude prices, a 50% Sonnet 5.5 cache-read cut [12][10][22]. But Bedrock charges higher, provider-set prices for extended access to Legacy models, and allows 45-day Legacy periods for models launched from 2026-09-07 (FACT, M) [121]. That is the price rise a customer pinning a validated model meets.
- Google: one launch promotion ended (Carbon and Argon), one list increase is scheduled (Flash 3.6–3.8) and two new charges start (failed long outputs; cache writes) (2.1) [23]. Offsets are Claude batch at 50%, the Deferred tier at 50% and 3-year TPU commitments at 55% off [3][30].
- Worked example (ESTIMATE, method: list price × monthly tokens, global endpoints, 1B input and 200M output tokens a month): Gemini 3.8 Flash $1,500 in December and $3,000 from January; Gemini 4 Carbon $8,000, up from $4,000 under the promotion; Ergo $1,600; Claude Haiku 5.5 $200; Claude Sonnet 5.5 $4,000 [23][6][1].
- Position: Behind but recoverable. This is the lens where Google lost most ground at re:Invent, and it is fully within Google's control.
- Move: adopt a price and lifecycle predictability policy (P0-2). End failed-output billing now. No silent model substitution. Give at least 6 months' notice of any change to a current model's price or billing basis, and change prices only on new model versions. Decide the Flash level by 2026-12-28 on December data (D2): if Carbon and Argon volume and retention hold at list, proceed for uncommitted customers with 90 days' notice and migration credits to Hydrogen; if they fall materially, lock prices for committed customers. The increases may partly ration scarce capacity (HYPOTHESIS, M). Trade-off: less pricing freedom on current models, and holding prices spends scarce TPU capacity on low-margin tokens.

## 3. JAPAC

The overview table summarizes. Cell content is compressed; the subsections give sources and labels. "Newest models" means Claude Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.2, and Gemini 4 Neon, Hydrogen and Carbon. "PT" means Google's Single Zone Provisioned Throughput.

| Market | AWS regions and AI services | Google regions and AI services | Newest-model residency options | Sovereignty and regulation | Pricing sensitivity | Local model ecosystem | Enterprise buying pattern | Net position (Google vs AWS) |
|---|---|---|---|---|---|---|---|---|
| Japan | Tokyo, Osaka. AgentCore in Tokyo only. Trn2 in Tokyo | Tokyo, Osaka. Trillium TPU in Tokyo. Gemini Enterprise JP location (allowlist) | AWS: Opus 5.5 and Haiku 5.5 via jp. geo; no Sonnet 5.5. Google: Gemini 3.5 and 3.8 Flash with PT; no Gemini 4; no Claude | AI Promotion Act (soft law). Government Cloud: AWS 1,564 municipalities, Google 8 | Medium; Tokyo open-weight prices +20% on Bedrock | Domestic LLMs on SAKURA for government; Sakana with Google; KDDI with Google | SIs, keiretsu, telcos, Government Cloud procurement | Materially behind in government; contested in enterprise AI |
| India | Mumbai, Hyderabad; Delhi, Kolkata Local Zones. Trn2 in both regions | Mumbai, Delhi. No TPUs. Gemini Enterprise IN location (allowlist) | AWS: only Haiku 4.5 in-country (in. geo); newest Claude global only. Google: Gemini 3.5 Flash and Flash-Lite with PT; no Claude | DPDP Rules phasing in; RBI payment-data localization | High | IndiaAI compute on domestic GPU clouds; Sarvam, Krutrim, BharatGen | Indian GSIs; government empanelment | At parity; Google ahead on in-country processing of current models |
| Korea | Seoul. AgentCore. No Trainium | Seoul. No accelerators listed | AWS: global only; Seoul in-Region is "limited model selection". Google: Gemini 2.5 Flash only, with PT | AI Basic Act in force 2026-01-22; CSAP for public sector | Medium (not evidenced) | LG EXAONE, Upstage Solar, Naver HyperCLOVA X on Naver Cloud | Chaebol (SK with AWS), telcos, CSAP local clouds | Behind but recoverable; weak on both |
| Singapore | ap-southeast-1. AgentCore incl. Payments. Inf2 only | asia-southeast1. A4 B200 | AWS: global only; in-Region "limited model selection". Google: Gemini 3.5 Flash, Argon with PT; Claude Haiku 5.5 regional; Opus and Sonnet 5.5 documented but not priced | PDPA; regional HQ market | Low to medium | SEA-LION (built on Gemma, not re-verified) | Regional hubs; GSI centers (IBM–AWS CoE) | Ahead today, potentially temporary |
| Indonesia | Jakarta. Nova in-Region; no AgentCore. P5, P6-B300 | Jakarta. No in-country Gemini | Neither offers in-country newest models | PDP Law; GR 71/2019 public-sector localization | High; Jakarta open-weight prices +20% on Bedrock | Sahabat-AI on Indosat (not re-verified) | Telcos, conglomerates | Behind but recoverable |
| Malaysia | Malaysia region (2024). AgentCore core. P6-B300 | No region; "upcoming", no date; US$15B for 2027–28 | Neither | Cyber Security Act 2024 (not re-verified) | Medium to high | ILMU on YTL (not re-verified) | Banks, telcos, GLCs | Behind but recoverable |
| Thailand | Thailand region (2025), Bangkok Local Zone. AgentCore core | Bangkok (2026-01-21). Gemini not served in-region | Neither | PDPA; Bank of Thailand | Medium to high | Typhoon (SCB 10X), open weights | Banks, retail conglomerates, telcos | At parity |
| Vietnam, Philippines | Local Zones only (Hanoi GA 2026-06-19 with residency features; Manila) | None | Neither | VN Decree 53 and PDP Law | High | Not researched | Not researched | Behind (edge presence only on AWS) |
| Australia | Sydney, Melbourne; Perth Local Zone. AgentCore in Sydney. Trn1/Trn2 | Sydney, Melbourne. A3 Mega limited | AWS: all three Claude 5.5 models via au. geo. Google: Gemini 3.5 Flash with PT; no Gemini 4; no Claude | IRAP; Privacy Act amendments | Low to medium; Sydney open-weight prices only +3% | No sovereign model program found | Model-agnostic, hyperscaler-led | Materially behind on newest-model residency |
| New Zealand | NZ region (2025). Feeds au. profile for older Claude | No region; Auckland announced 2022, no date | AWS: older Claude via au. profile; 5.5 models global. Google: none | Not researched | Not evidenced | None found | Trans-Tasman | Materially behind |
| Hong Kong | ap-east-1. No Claude in any model card | asia-east2 | Neither: Anthropic and Gemini API both exclude HK | Anthropic excludes China-controlled entities | Not evidenced | Chinese and open-weight models | Alibaba and Huawei matter (HYPOTHESIS) | Neither has a frontier offer |
| Taiwan | Taipei (2025) and Local Zone. No AgentCore | Changhua (long-standing). Claude Haiku 4.5 priced regionally | Neither for newest models | AI Basic Act status not verified | Not evidenced | TAIDE, FoxBrain on NVIDIA (not re-verified) | Electronics manufacturers (not researched) | At parity |
| Mainland China | Beijing (operated by Sinnet), Ningxia (operated by NWCD); separate accounts | None | Claude excluded; Bedrock availability not verified | Separate regime (not researched) | Not researched | Chinese labs | Multinationals use partner-operated AWS China | Structurally disadvantaged (no presence) |

### 3.1 Japan

**Net position.** AWS leads. Google is materially behind in government and contested in enterprise AI (M–H).

**Pricing sensitivity.** Medium (HYPOTHESIS, M). Bedrock prices open-weight models about 20% above US in Tokyo, against 3% in Sydney (FACT, M) [22]. In-Japan Claude Opus 5.5 costs $4.40/$22 per 1M tokens on Bedrock (ESTIMATE: global price × 1.1) [1]. AWS GPU on-demand prices in Tokyo are 25% (P5) to 47% (P6-B300) above us-east-1; Google's Trillium TPU in Tokyo is 20% above US (FACT, H; percentages computed from list prices) [70][30].

**Sovereignty.**
- The AI Promotion Act is promotion-oriented soft law, fully in force since 2025-09-01 (FACT, H) [71].
- Financial regulation. FSA supervision and FISC security guidelines govern how Japanese financial institutions use cloud and outsourced AI. This study did not research them or either provider's coverage for its newest AI services (research gap). For W6's Japanese financial institution they decide eligibility before cost.
- Government Cloud is the decisive instrument. Five providers are certified: AWS, Azure, OCI, Google and SAKURA. SAKURA, the first domestic provider, was certified on 2026-03-27 (FACT, H) [72].
- Municipal use: AWS 1,564, OCI 461, Google 8, Azure 0. About 85% of national systems ran on AWS on 2026-03-31. The Digital Agency has publicly flagged the concentration (INDEPENDENT, H) [73][74].
- The Digital Agency's GENAI pilot runs domestic models (NTT DATA tsuzumi 2, Fujitsu Takane 32B, PFN PLaMo 2.0 Prime) on SAKURA Cloud for 180,000 staff, and it feeds next year's procurement. It names no AWS or Google model (FACT, H) [75].

**Regional capacity.**
- AWS: Trn2, Inf2, P5, P5en and P6-B300 in Tokyo; no accelerators in Osaka (FACT, H) [76].
- Google: Trillium TPU in Tokyo (the only TPU zone in APAC in the public zone table), plus A4 B200 and A3 Mega (FACT, H) [77][78].
- AgentCore core services run in Tokyo; Agent Registry and Web Search run only in Sydney and Tokyo; nothing runs in Osaka (FACT, H) [79].

**Newest-model residency.**
- Bedrock: the `jp.` geo profile (Tokyo and Osaka) covers Opus 5.5, Haiku 5.5, Sonnet 4.6 and Haiku 4.5, not Sonnet 5.5 (FACT, H) [58][63]. The Tokyo price file has regional SKUs for Opus 5.5 and Haiku 5.5 and no Sonnet 5.5 SKU at all (FACT, H) [2].
- Google: in-Japan processing for Gemini 3.5 Flash, 3.8 Flash and 2.5 Pro, all requiring PT; no Gemini 4; no Claude (FACT, H) [57]. Gemini 2.5 Pro was removed from Gemini Enterprise in Japan on 2026-10-20 (FACT, H) [47].
- Result: Bedrock is the only route to in-country Claude Opus 5.5 in Japan (FACT, H).

**Local model ecosystem.** Domestic models anchor on domestic clouds (SAKURA for government; KDDI for ELYZA). Google has a strategic partnership with and investment in Sakana AI (INDEPENDENT, H) [80], and KDDI offers Gemini on GDC from its Osaka-Sakai data center in trial (OTHER-CLAIM, M) [81][82]. Bedrock Marketplace lists older versions of PLaMo, CALM3, KARAKURI and Stockmark (FACT, H) [64].

**Enterprise buying pattern.** SIs and keiretsu groups, telcos and the Government Cloud framework. NTT DATA co-markets Gemini for Healthcare (GOOGLE-CLAIM) [83]. SOMPO reports 10,000+ custom agents on Gemini Enterprise (GOOGLE-CLAIM) [48].

**What re:Invent changed.**
- MUFG named AWS "one of its primary AI providers". A secure Bedrock API environment and Claude Code via Bedrock are in production; a 2,500-seat Amazon Connect contact center is planned (AWS-CLAIM, H) [53]. "One of" implies other providers.
- Second-generation Outposts now attach to Osaka; OpenSearch vectors and Memory reached Tokyo (FACT, H) [84][37].
- Claude on premises through AI Factories; no country list (FACT) [13].
- Ergo has no `jp.` profile, so it is unusable for residency-bound Japanese workloads (FACT, H) [6].

**Where Google wins.** Sovereign on-prem Gemini through a domestic telco (trial). In-country Gemini Flash. Sakana. Gemini Enterprise's Japan location (allowlist) [85]. The Data Engineering Agent is GA in Tokyo (FACT, H) [41].

**Where Google loses.** Government Cloud incumbency, where AWS's position decides the outcome. In-Japan Claude Opus 5.5. The week's largest financial-services reference, MUFG, is an AWS win; there is no public evidence that Google competed (AWS-CLAIM, H) [53]. No Gemini 4 in Japan.

**Moves.**
1. Offer frontier-class processing in Japan (P1, Build). The like-for-like answers are Claude processed in-country on Agent Platform (with Anthropic; see move 5) and Gemini 4 Carbon or Neon in Japan. Hydrogen alone is not like-for-like: it scores 54 on the AA index against Opus 5.5's 59 [7]. Promote to P0 only if a 30-day review finds [INPUT: Japanese regulated deals where in-country frontier processing was a recorded blocker]. Measure win rate over four quarters, which matches Japanese onboarding and model-validation cycles. Trade-off: Tokyo and Osaka capacity leaves the global pool, which lowers utilization.
2. Take KDDI's Gemini-on-GDC to GA with published pricing and target ministries and prefectures that want an alternative to the concentration the Digital Agency flagged (P1, Partner). Trade-off: shares margin and the account relationship with KDDI.
3. Host current versions of the GENAI domestic models (tsuzumi, Takane, PLaMo) on Agent Platform and GDC (P1, Partner). Trade-off: promotes non-Gemini models; SAKURA may still win the hosting.
4. Deliberately concede municipal infrastructure migration and compete for the AI layer above AWS-hosted systems through cross-cloud BigQuery and Gemini Enterprise (Deliberately concede for infrastructure; P1 for the AI layer). Trade-off: accepts AWS as the system-of-record host for most of Japan's public sector.
5. Ask Anthropic for a Japan regional endpoint for Claude on Vertex (P1, Partner; one of the two answers in move 1). Trade-off: depends on Anthropic's priorities and grows partner-model share.

### 3.2 India

**Net position.** At parity overall; Google ahead on in-country processing of current models (M).

**Pricing sensitivity.** High (HYPOTHESIS, M) [57]. Bedrock open-weight models cost about 20% more in Mumbai than in the US, which pushes buyers toward global routing where residency allows (FACT, M; HYPOTHESIS for the effect) [22]. The Gemini Flash price increase on 2027-01-01 lands hardest here.

**Sovereignty.** DPDP Rules were notified in November 2025 and commence in phases over about 12–18 months; cross-border transfer works by negative list (FACT, M, not re-verified). RBI payment-data localization keeps BFSI processing onshore (FACT, M).

**Regional capacity.**
- AWS: Mumbai (Trn1, Trn2, Inf2, P5, P5en, P6-B200) and Hyderabad (Trn2, P6-B200, P6-B300) (FACT, H) [76]. AgentCore core runs in both; Memory and Runtime only in Mumbai (FACT, H) [79].
- Google: Mumbai and Delhi with A3 Ultra; no TPUs (FACT, H) [78][77].
- Investment claims: Amazon US$48B for 2026–30 including US$13B for AWS data centers (AWS-CLAIM, M) [86]; Google US$15B Visakhapatnam AI hub (INDEPENDENT report, M) [87].

**Newest-model residency.**
- Bedrock: only Haiku 4.5 has an India geo profile (`in.`). Opus, Sonnet and Haiku 5.5 are global-only from Mumbai and Hyderabad (FACT, H) [88][58]. The Mumbai price file lists only global SKUs for the newest models (FACT, H) [2].
- Google: in-India processing for Gemini 3.5 Flash, 3.5 Flash-Lite and 2.5 Flash, with PT; no Claude (FACT, H) [57]. Gemini Enterprise has an India location (allowlist) without Claude (FACT, H) [85].
- ESTIMATE of the entry ticket: one GSU of PT at the 1-month term and the non-global rate costs about $2,970 a month ($3.70 × 1.1 × 730 hours) [23]. That is a real barrier for mid-market BFSI.

**Local model ecosystem.** IndiaAI Mission compute comes mainly from domestic providers (Yotta, E2E, Jio, CtrlS, NxtGen, Tata Communications). Sarvam builds a sovereign LLM; Krutrim runs on Ola's own cloud (all not re-verified, M). Both hyperscalers compete from outside the subsidized GPU pool (HYPOTHESIS).

**Enterprise buying pattern.** Indian GSIs are the channel. Tech Mahindra will deploy Gemini Enterprise to 50,000 staff (GOOGLE-CLAIM, H) [89]. Tata Steel reports 300+ agents in nine months (GOOGLE-CLAIM) [48]. Minfy extended its AWS partnership to 2031, and Dhan uses Kiro (AWS-CLAIM) [37].

**What re:Invent changed.** Little that is India-specific. Ops Agent networking reached Mumbai. Ergo is global-only. No new in-India Claude.

**Where Google wins.** The only in-country processing for a current-generation model family (Gemini Flash), though not for Gemini 4 or Claude. GSI momentum (Tech Mahindra). Possibly developer mindshare: Antigravity at 15% in JetBrains' survey, which one source attributes to India only (INDEPENDENT, L) [25].

**Where Google loses.** Footprint and investment scale. Price: the PT requirement and the Flash increase work against Google in the most price-sensitive large market.

**Moves.**
1. Offer pay-as-you-go in-India processing for Gemini 3.8 Flash, with no PT minimum (P1, Build). Trade-off: capacity risk in two Regions with no TPUs.
2. Hold current Flash prices for India BFSI customers on a 12-month commitment, if the D2 decision on Flash prices allows it (P1). Trade-off: regional price discrimination, and arbitrage pressure from other markets.
3. Replicate the Tech Mahindra "Client Zero" model with other Indian GSIs (P1, Improve distribution). Trade-off: partner margin and channel conflict with direct sales.
4. Offer to host Sarvam or BharatGen models on Agent Platform (P2, Partner). Trade-off: IndiaAI subsidies favor domestic GPU clouds, so the win rate is uncertain.

### 3.3 Korea

**Net position.** AWS leads infrastructure; AI is weak on both clouds. Google: Behind but recoverable (L–M).

**Pricing sensitivity.** Not evidenced. Seoul has the highest internet egress price among AWS's APAC Regions in the price files ($0.126/GB) (FACT, H) [90].

**Sovereignty.** The AI Basic Act took effect on 2026-01-22, with duties for high-impact and generative AI and a domestic-representative requirement for large foreign providers (FACT, M, not re-verified). CSAP governs public-sector cloud; both providers' status is a gap. Public-sector AI tilts to CSAP-certified local clouds (Naver, KT, NHN) (HYPOTHESIS, M).

**Regional capacity.** AWS Seoul has Inf2, P5, P5en and P6-B300, no Trainium (FACT, H) [76], plus AgentCore including Memory and Runtime [79]. Graviton5 instances reached Seoul on 2026-11-25, the week before re:Invent (FACT, H) [91][92]. SK Group and AWS are building an Ulsan AI data center (about KRW7T, operations targeted for 2027, planned to 1 GW) (OTHER-CLAIM, M) [93]. Google lists no accelerators in Seoul (FACT, H) [78].

**Newest-model residency.** Bedrock: no geo profile; in-Region Seoul is "limited model selection", where new models "might not be released" (FACT, H) [94]. Google: only Gemini 2.5 Flash in-country, with PT, and 2.5 is being retired (FACT, H) [57].

**Local model ecosystem.** LG EXAONE, Upstage Solar and NCSOFT VARCO appear on Bedrock Marketplace in old versions (FACT, H) [64]. Naver runs HyperCLOVA X on Naver Cloud. The national sovereign foundation-model program's outcome is a gap (L).

**Enterprise buying pattern.** Chaebol and telcos. SK is AWS's anchor partner. KT aligned with Microsoft and SK Telecom invested in Anthropic (both not re-verified). The IBM–AWS APAC CoE names Korean clients, and Mirae Asset Securities appeared at re:Invent (AWS-CLAIM) [95][37].

**What re:Invent changed.** Little. Graviton5 reached Seoul the week before; the IBM CoE launched. No in-country frontier AI from either cloud.

**Where Google wins.** Nothing decisive in the evidence. **Where Google loses.** Chaebol alignment and accelerator capacity.

**Moves.**
1. Offer in-country Gemini 4 Hydrogen in Seoul (P1, Build). Trade-off: capacity in a Region with no listed accelerators.
2. Host current EXAONE and Solar versions on Agent Platform with in-country processing (P1, Partner). Trade-off: promotes local models over Gemini.
3. Seek a telco or group partner not already aligned with AWS or Microsoft [INPUT: Korean partner pipeline] (P2, Partner). Trade-off: a partner-led sovereign offer cedes control of the account.

### 3.4 ASEAN

**Common points.**
- Neither cloud offers in-country newest models anywhere in ASEAN except Google in Singapore (Claude Haiku 5.5 and Gemini 4 Argon) (FACT, H) [57][63].
- Sovereign and national models anchor on telco or domestic GPU clouds (Indosat, YTL), with the hyperscalers competing as the distribution layer. Google's Gemma is a common base: SEA-LION v4 was built on Gemma (HYPOTHESIS, M; not re-verified). Bedrock lists SEA-LION v2.1, an old version (FACT, H) [64].
- Pricing sensitivity is high outside Singapore (HYPOTHESIS, M). Bedrock open-weight prices are about 20% above US in Jakarta (FACT, M) [22].

**Singapore. Net: Google ahead today, potentially temporary (M).**
- AWS: the regional hub (IBM–AWS CoE, LSEG World-Check deployment) [95][37]. AgentCore including Payments. Accelerators: Inf2 only (FACT, H) [76][79]. Bedrock in-Region inference is "limited model selection" and the newest Claude is global-only (FACT, H) [94][2].
- Google: in-country processing for Gemini 3.5 Flash, 2.5 Flash and Gemini 4 Argon, with PT (FACT, H) [57]. Gemini Enterprise's `sg` location has the fullest Sensitive Data Protection support of the in-country locations, but no Claude (FACT, H) [85]. A4 B200 and A3 Mega GPUs (FACT, H) [78]. GovTech Singapore, HTX and CSIT were named early users of Gemini on GDC air-gapped (FACT, H) [15].
- Claude on Vertex in Singapore: Haiku 5.5, Opus 4.5/4.6 and Sonnet 4.5/4.6 have priced regional SKUs (FACT, H) [3]. Google's residency page also checks Singapore for Opus 5.5 and Sonnet 5.5, but no regional price exists and Anthropic's pricing page says regional endpoints cover only Sonnet 4.6 and earlier [57][1]. Treat in-Singapore Opus and Sonnet 5.5 as unconfirmed.
- Moves: (1) Resolve and publish the Claude 5.5 Singapore status within 30 days (P1, Improve distribution). Trade-off: if it is not available, the correction weakens the current pitch. (2) Pitch the IMDA-style governance buyer with GDC air-gapped references (P1). Trade-off: public-sector references may not be usable commercially.

**Indonesia. Net: Behind but recoverable (L–M).**
- Both clouds have Jakarta Regions. Bedrock serves Nova Lite and Pro in-Region in Jakarta; AgentCore does not run there (FACT, H) [96][79]. AWS has P5, P5e, P5en and P6-B300 in Jakarta; Google lists none (FACT, H) [76][78].
- Regulation: PDP Law in force since October 2024; GR 71/2019 public-sector localization (M, not re-verified).
- Move: in-country Gemini Flash in Jakarta, without PT (P1, Build). Trade-off: capacity in a Region with no listed accelerators.

**Malaysia. Net: Behind but recoverable (M).**
- AWS Region live since 2024 with AgentCore core services and P6-B300; Aurora cluster groups reached preview there at re:Invent (FACT, H) [79][76][37].
- Google's Region is "upcoming" with no date, backed by US$15B for 2027–28; the Elmina data center is live (GOOGLE-CLAIM, H) [97][98]. Named customers (AirAsia, Maxis, Hong Leong Bank, Bank Muamalat, Gamuda, AEON360) have unclear production stage (GOOGLE-CLAIM, M) [97].
- Move: publish the Region date and commit in-region Gemini at launch (P1, Build). Trade-off: a public date becomes a ledger item if it slips.

**Thailand. Net: At parity (M).**
- AWS: Thailand Region (2025) with AgentCore core, Bangkok Local Zone, and a run of wins: CLICX (a virtual bank built end to end on AWS) and LINE MAN Wongnai migrating to the Thailand Region; The Mall Group, Central and Big C (AWS-CLAIM, H) [99][39][37].
- Google: Bangkok Region launched 2026-01-21 as part of US$1B. Gemini is reached "through a high-speed connection" to other Regions, so it is not served in-region (GOOGLE-CLAIM, H) [100]. PanyaThAI has 15 charter members, including SET, TISCO and True Digital [100].
- Move: serve Gemini Flash in Bangkok (P1, Build). Trade-off: small Region, low utilization.

**Vietnam and Philippines. Net: Behind (L).**
- AWS has Local Zones in Hanoi (GA 2026-06-19, with S3 and local EBS snapshots for residency) and Manila; Google has no presence (FACT, H) [101][102].
- Move: Deliberately concede infrastructure presence for now; sell global-endpoint Gemini through partners (Deliberately concede). Trade-off: residency-bound public-sector work in Vietnam goes to AWS by default.

### 3.5 ANZ

**Australia. Net: Materially behind on newest-model residency; behind overall (M–H).**
- **Pricing sensitivity.** Low to medium (HYPOTHESIS). Bedrock open-weight prices are only about 3% above US in Sydney (FACT, M) [22].
- **Sovereignty.** IRAP PROTECTED for both providers and Privacy Act amendments with automated-decision transparency duties from December 2026 (FACT, M, not re-verified). AWS runs a Top Secret cloud with ASD and ASIO (FACT, M, not re-verified).
- **Regional capacity.** AWS: Sydney (Trn1, Inf2, P5, P5e) and Melbourne (Trn1, Trn2), Perth Local Zone. Google: Sydney and Melbourne, with limited A3 Mega in Sydney (FACT, H) [76][78].
- **Newest-model residency.** Bedrock's `au.` profile covers Opus, Sonnet and Haiku 5.5; Opus 5.5 also runs in-Region in Melbourne on the `bedrock-mantle` endpoint (FACT, H) [58][63]. Sydney is the only APAC price file with regional SKUs for all three 5.5 models (FACT, H) [2]. Google: Gemini 3.5 Flash and 2.5 Flash with PT; no Gemini 4; no Claude (FACT, H) [57]. Gemini Enterprise's Australia location appeared on an earlier page version and is absent now (conflict, M) [85].
- **Local models.** No sovereign foundation-model program found; buying is model-agnostic (HYPOTHESIS, M).
- **Buying pattern.** Hyperscaler-led, with banks prominent. ANZ Bank appeared at re:Invent (AWS-CLAIM) [37].
- **What re:Invent changed.** Greenlight and Quick Docs previews launched in Sydney; Graviton5 reached Sydney the week before (FACT, H) [21][91]. AWS reinforced its best-served APAC geography.
- **Where Google wins.** Not evidenced in AI. **Where Google loses.** Australia is where AWS's newest-Claude residency advantage is clearest.
- **Moves.** (1) In-country Gemini 4 Hydrogen in Sydney on pay-as-you-go (P1, Build; promote to P0 only if [INPUT: Australian deals lost on residency] shows losses). Trade-off: capacity diverted from the global pool. (2) Restore or clarify the Gemini Enterprise Australia location (P1). Trade-off: none material beyond operations cost. (3) Ask Anthropic for an Australia regional endpoint for Claude on Vertex (P1, Partner). Trade-off: depends on Anthropic.

**New Zealand. Net: Materially behind (H).**
- AWS's NZ Region (2025) is a source for the `au.` profile for Sonnet 4.6 and Haiku 4.5, routing across Sydney, Melbourne and NZ; the 5.5 models are global-only from NZ (FACT, H) [103][88]. AgentCore does not run in NZ [79].
- Google's Auckland Region was announced in August 2022 and still has no date (FACT, M) [104][105].
- Move: publish an Auckland date or say plainly that NZ is served from Australia (P1). Trade-off: either answer closes off some NZ public-sector deals.

### 3.6 GCR

**Mainland China.**
- AWS's China Regions are Beijing, operated by Sinnet, and Ningxia, operated by NWCD. They need separate AWS (China) accounts and operate separately from AWS global Regions (FACT, H) [106]. Whether Bedrock or AgentCore runs there was not verified (gap).
- Google has no mainland China Region; its 12 APAC Regions are outside the mainland (FACT, H) [105].
- Anthropic does not support mainland China, Hong Kong or Macau, and excludes entities headquartered in or majority-controlled from unsupported regions (FACT, H) [107]. If Bedrock and Vertex enforce the same terms, Claude is unavailable to China-controlled firms wherever they operate (HYPOTHESIS, M).
- Net: Structurally disadvantaged for Google in-country. AWS's partner-operated Regions give multinationals a familiar in-China option, but the evidence does not show frontier AI there.

**Hong Kong. Net: neither cloud has a frontier offer (H).**
- Both clouds have Hong Kong Regions (AWS ap-east-1; Google asia-east2) [108][105].
- Neither Anthropic nor the Gemini API supports Hong Kong (FACT, H) [107][109]. No Bedrock Claude model card lists ap-east-1 (FACT, H) [58]. AgentCore does not run there [79].
- Hong Kong AI workloads therefore go to Chinese or open-weight models; Alibaba and Huawei matter (HYPOTHESIS, M). The IBM–AWS CoE names Hong Kong clients (AWS-CLAIM) [95].

**Taiwan. Net: At parity (L–M).**
- AWS launched Taipei in 2025 and has a Taipei Local Zone; AgentCore does not run there; the newest Claude is global-only (FACT, H) [79][58].
- Google's Changhua Region is long-standing. Vertex prices Claude Haiku 4.5 on a regional `asia-east1` endpoint ($1.10/$5.50) (FACT, H) [3], but the residency page lists no Taiwan ML-processing commitment for Claude (FACT, M) [57]. A regional endpoint is not by itself a processing commitment.
- Local models (TAIDE, FoxBrain) are trained on NVIDIA infrastructure without hyperscaler anchoring (not re-verified, L).

**What multinationals and outbound Chinese companies buy.**
- Multinationals in China use AWS's partner-operated Regions for in-China workloads and global Regions elsewhere (HYPOTHESIS, M; the separate-account model is FACT) [106].
- Anthropic's terms exclude entities controlled from mainland China (FACT, H) [107], so outbound Chinese companies are unlikely to get Claude through any cloud (HYPOTHESIS, M). On the hyperscalers their realistic AI options are Chinese open-weight models (Qwen, DeepSeek, Kimi, GLM, MiniMax), which both Bedrock and Vertex sell (FACT, H) [110][3]. Vertex is cheaper on some of them: DeepSeek V3.2 10% lower and Qwen3 Coder 480B input 51% lower (FACT, M) [3]. Chinese models are 89% of enterprise open-source model spend in the survey by Menlo, an Anthropic investor (INDEPENDENT, M) [26].
- Whether Google serves Gemini to China-controlled entities outside China, and whether OpenAI models on Bedrock are available to them, is not in the evidence [INPUT: Google policy and win/loss for outbound Chinese firms in ASEAN, the Middle East and Europe].
- Move: sell outbound Chinese firms on infrastructure plus open-weight MaaS price leadership in their target markets (P2, Improve distribution). Trade-off: grows usage of Chinese models rather than Gemini, and carries policy and reputational review.

## 4. JAPAC cross-cutting conclusions

### 4.1 Residency of the newest models

Verified against `pricing.json` and the model cards. Bedrock price files cover us-east-1, Tokyo, Mumbai, Sydney, Singapore and Seoul.

| Model | Bedrock regional or geo SKU (price files) | Bedrock APAC geo profile (model cards) | Vertex priced endpoints | Vertex APAC processing commitment |
|---|---|---|---|---|
| Claude Opus 5.5 | us-east-1, Tokyo, Sydney | jp., au.; Melbourne in-Region (mantle) | Global, US and EU multi-region | Singapore listed; not priced (unconfirmed) |
| Claude Sonnet 5.5 | us-east-1, Sydney | au. only | Global, US and EU multi-region | Singapore listed; not priced (unconfirmed) |
| Claude Haiku 5.5 | us-east-1, Tokyo, Sydney | Geo in Tokyo, Osaka, Sydney, Melbourne | Global, US, EU, europe-west1, asia-southeast1 | Singapore priced |
| Claude Fable 5.2 | us-east-1 only | None | Global, US and EU multi-region | None found |
| Gemini 4 Neon, Hydrogen, Carbon | Not sold | Not sold | Global, us, eu | None |
| Gemini 4 Argon | Not sold | Not sold | Global and others | Singapore (PT) |
| Gemini 3.5 Flash; 3.8 Flash | Not sold | Not sold | Global and regional (+10%) | 3.5 Flash: AU, IN, JP, SG. 3.8 Flash: JP (PT) |
| Amazon Ergo 1.0 | Global and US geo only | None | Not sold | Not applicable |

Sources: [2][58][63][96][3][57][33][6]. FACT, H, except the Singapore Claude 5.5 rows (M, conflicting sources).

Conclusions:
1. **Neither cloud offers pay-as-you-go, in-country access to its newest frontier models in most of APAC** (FACT, H). The exceptions are Bedrock in Japan (Opus and Haiku 5.5) and Australia (all three 5.5 models).
2. **The brief's premise holds with one nuance.** Bedrock's newest Claude models have regional SKUs only in us-east-1, Tokyo and Sydney (Sonnet 5.5: us-east-1 and Sydney), and Mumbai, Singapore and Seoul are global-only. On Vertex, Opus 5.5, Sonnet 5.5 and Fable 5.2 are global or US/EU multi-region only, but **Haiku 5.5 also has a priced Singapore SKU**. The pricing brief's statement that regional Claude on Vertex covers "only older models" is slightly too strong.
3. **Google's in-country story is Flash-class and commitment-gated.** Gemini 4 Neon and Hydrogen process only in us and eu [33]. In-country processing outside the US and EU needs Single Zone PT [57]. Usage-tier headroom applies only to the global endpoint, so residency traffic also gets less throughput (FACT, H) [34].
4. **Customer consequence (HYPOTHESIS, M).** Residency-bound buyers in Japan and Australia who want the best Claude choose Bedrock. Residency-bound buyers in India and Singapore who can accept a Flash-class model and a commitment have a Google option and no Bedrock equivalent. Everyone else uses global routing on either cloud, where residency stops being a differentiator.

### 4.2 APAC availability lag history

| Item | First availability | APAC status | Lag |
|---|---|---|---|
| AWS AgentCore | GA 2025-10-13 | Mumbai, Singapore, Sydney, Tokyo at GA | 0 months [111] |
| AWS Aurora DSQL | GA 2025-05-27 | Tokyo, Osaka at GA | 0 months [112] |
| AWS P5 at-scale on demand | 2023 (US) | Mumbai, Tokyo, Jakarta announced 2025-06-05 | About 23 months [113] |
| AWS Bedrock Custom Model Import | GA 2024-10-21 (two US Regions) | No APAC Region | More than 25 months, open [114] |
| AWS Trainium3 | GA label 2025-12 | us-east-2 only | Open [76] |
| AWS Context (re:Invent 2026) | GA 2026-12 (us-east-1, us-west-2, eu-west-1) | None at GA | New [115] |
| Amazon Ergo (re:Invent 2026) | GA 2026-12-01 | Global routing only; no APAC geo | New [6] |
| Google Gemini 4 Neon, Hydrogen | GA 2026-11 | Global, us, eu only | Open [33] |
| Google Ironwood TPU | GA 2026-03-31 (Google TPU release notes) | us-central1 zones only | Open [77][120] |
| Google Auckland Region | Announced 2022-08 | No date | More than 4 years [104] |
| Google Malaysia Region | Announced; "upcoming" | No date | Open [97] |
| Google Bangkok Region | 2026-01-21 | Gemini not served in-region | Open [100] |

Conclusions (ESTIMATE from the ledger, M):
1. **AWS:** platform services have launched in APAC on day one since 2025. Models, accelerators and customization features still launch US-first and take months to more than two years; some never arrive. AWS's own ledger scores regional availability LIMITED-AVAILABILITY.
2. **Google:** the lag is in Regions (New Zealand, Malaysia) and in newest-model residency, which is worse than AWS's in Japan and Australia.
3. **Symmetry:** both clouds use global routing to bridge the lag. That is acceptable to unregulated buyers and unacceptable to the regulated buyers who most need the newest models.

### 4.3 Price sensitivity: Gemini increases against Ergo's price point

| Model (global list, per 1M tokens) | Input / output | AA index | AA cost per index task | In-country in APAC |
|---|---|---|---|---|
| Amazon Ergo 1.0 | $1 / $3 | 38 | $1.67 | No |
| Claude Haiku 5.5 | $0.10 / $0.50 | 37 | $0.41 | Bedrock JP, AU; Vertex SG |
| GPT-6.1 Terra (Bedrock only) | $1 / $5 | 51 | $0.96 | Not verified |
| Gemini 4 Hydrogen | $1.50 / $7.50 | 54 | $3.16 | No |
| Gemini 3.8 Flash, from 2027-01-01 | $1.50 / $7.50 (from $0.75 / $3.75) | Not on index | Not available | JP (PT) |
| Gemini 4 Carbon (list; launch promotion ended 2026-11-30) | $4 / $20 (effectively $2 / $10 under the promotion) | 60 | $7.76 | No |
| Claude Opus 5.5 | $4 / $20 | 59 | $10.04 | Bedrock JP, AU |

Sources: [7][23][1][6][2]. AA figures are INDEPENDENT, H for rank and M for exact values.

Conclusions:
1. **The perception problem is real (HYPOTHESIS, M).** In the week AWS launched a $1/$3 model, Google ended a launch promotion that had halved two Gemini 4 prices, and Flash's list price doubles on 2027-01-01. From 2027-01-01, Gemini 3.8 Flash costs the same as Gemini 4 Hydrogen and 2.5x Ergo's output price. In price-sensitive markets (India, Indonesia, Vietnam, the Philippines) the headline matters in procurement.
2. **The cost-per-outcome problem is smaller than the headline (INDEPENDENT, M).** Ergo is verbose (#34 of 36 open models on output tokens), so it costs $1.67 per AA task against $0.41 for Haiku 5.5 at a similar score, though it finishes in about half the time. Ergo is not on the AA cost Pareto frontier, and neither is any Google model.
3. **Ergo is not an option for residency-bound APAC buyers.** It runs only on global or US-geo routing [6]. AWS claims more than 400 tokens/s; Artificial Analysis measured about 164 at launch and about 300 on 2026-12-05, and OpenRouter's launch-week median was 147, rising to 188–209 (INDEPENDENT, M) [123][116][27]. Third-party hosts undercut Bedrock's price (Chutes $0.85/$2.65) [116].
4. **Google's best answer in price-sensitive APAC is not Gemini at list price.** It is Haiku 5.5 on Vertex with 50% batch (Bedrock has no Haiku 5.5 batch), open-weight MaaS where Vertex is cheaper, and, if December data show demand falling at list, a Flash price lock for committed customers decided in D2 (HYPOTHESIS, M) [3][2].
5. **Bedrock's APAC surcharges create openings.** Open-weight models cost about 20% more in Tokyo, Mumbai and Jakarta, and about 3% more in Sydney (FACT, M) [22]. Claude prices are identical across APAC on Bedrock; only availability differs (FACT, H) [2].

### 4.4 Capacity

| Signal | AWS | Google |
|---|---|---|
| Newest custom silicon in APAC | None. Trn3 in us-east-2 only | None. Ironwood in us-central1 only (price list also shows London) |
| Previous-generation custom silicon in APAC | Trn2 in Tokyo, Mumbai, Hyderabad, Melbourne | Trillium in Tokyo; v5e in Singapore (price list) |
| NVIDIA GPUs in APAC | Stronger in Seoul and Jakarta | Stronger in Singapore |
| Stated constraint | Demand exceeds capacity in 2026 and 2027 (AWS-CLAIM) | "Supply constrained" (GOOGLE-CLAIM) |
| Residency-path throughput | In-Region Opus 5.5 capped at 15M TPM, not adjustable; cross-Region 30M TPM | Usage tiers apply only to the global endpoint; residency traffic runs from separate pools |

Sources: [76][77][78][30][117][36][31][34]. FACT, H unless marked.

Conclusions:
1. **AWS has the demonstrated edge for local custom silicon in APAC** (Trn2 in four Regions against Google's older TPUs in two) (FACT, H) [76][77]. This corrects the `japac` brief, which found no APAC Trainium; the EC2 instance-by-Region documentation shows Trn2 in four APAC Regions.
2. **Both clouds ration residency capacity.** That is why both push global routing, and why in-country commitments are the binding constraint on regulated APAC deals (HYPOTHESIS, M).
3. **APAC customers pay more for accelerators on both clouds:** AWS P5 in Tokyo is 25% above us-east-1, and Google Trillium in Tokyo is 20% above US (FACT, H; percentages computed from list prices) [70][30].

### 4.5 Local models, telcos and government procurement

1. **Sovereign models anchor on domestic clouds** (SAKURA, KDDI, Indosat, YTL, Indian GPU providers). The hyperscalers compete to be the distribution and agent layer above them (HYPOTHESIS, M).
2. **Google is better placed as the base-model supplier** through Gemma, and as a partner to domestic AI firms (Sakana, KDDI). Bedrock Marketplace's Asian models are mostly stale versions (FACT, H) [64].
3. **AWS is better placed in government procurement** wherever certification and incumbency already exist, most clearly Japan's Government Cloud. Here AWS's incumbent position is the deciding factor, and Google should not plan on displacing it in the next 12–24 months (HYPOTHESIS, M–H).

## 5. Open questions

1. Regional win/loss against AWS for AI workloads, by market and segment [INPUT: Google Cloud APAC win/loss, H2 2026, by country and segment].
2. Available in-country Gemini capacity in Tokyo, Osaka, Mumbai, Delhi, Sydney, Singapore and Seoul, and the cost of offering pay-as-you-go there [INPUT: regional TPU and GPU capacity plan, 2027].
3. Whether Claude Opus and Sonnet 5.5 are actually purchasable with Singapore ML processing on Vertex [INPUT: product confirmation from Cloud AI product management and Anthropic partnership team].
4. The revenue at risk from the Gemini price changes in APAC (the end of the Carbon and Argon promotion and the Flash list increase) [INPUT: APAC Gemini consumption by model and segment, before and after 2026-12-01].
5. Government Cloud strategy in Japan after SAKURA's certification and the Digital Agency's concentration concern [INPUT: Japan public-sector pipeline and partner plan].
6. Korean CSAP status and the national foundation-model program outcome (research gap).
7. Bedrock availability in AWS's China Regions and whether OpenAI models on Bedrock are offered to China-controlled entities (research gap).
8. Country-level cloud market shares for Japan, India, Korea, Australia and Southeast Asia (research gap).
9. Local-currency billing for AI services on both clouds in JPY, INR, KRW, AUD and IDR (research gap).
10. AWS Activate credit tiers and whether credits on either cloud cover Claude (research gap).
11. Lead times and pricing for KDDI's Gemini-on-GDC and for AWS AI Factories with Claude in JAPAC countries (research gap) [INPUT: GDC JAPAC pipeline].
12. FSA supervision and FISC guideline coverage, and ISMAP status, for Gemini 4, Agent Platform and Bedrock's newest models (research gap).
13. Japanese characters per token on each model, which sets the real cost of Japanese workloads [INPUT: measured characters per token for the customer's Japanese documents].

## Sources

1. Pricing — Claude API Docs — Anthropic, 2026-12-05 (accessed). https://platform.claude.com/docs/en/about-claude/pricing
2. AWS Price List API, AmazonBedrockFoundationModels — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/region_index.json
3. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
4. Document history for the Amazon Bedrock User Guide — AWS, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html
5. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
6. Amazon Ergo-1.0 model card — AWS Bedrock User Guide, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
7. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
8. AWS IAM agent and workload identity (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/
9. AWS Greenlight lets organizations trust AI agents with their most complex work — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents
10. Amazon Bedrock Gateway and smart routing are now available in gated preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
11. AWS Continuum for agents (gated preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-continuum-for-agents-gated-preview/
12. AI cost governance in AWS Billing and Cost Management — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/
13. AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
14. AWS re:Invent 2026 day 3: Claude goes on-premises, Aurora learns to branch, and Swami Sivasubramanian says agents are built on data — iTWire, 2026-12-03. https://itwire.com/business-it-news/data/aws-re-invent-2026-day-3-claude-goes-on-premises-aurora-learns-to-branch-and-swami-sivasubramanian-says-agents-are-built-on-data
15. Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
16. AWS Quick's new AI-native productivity tools transform how work gets done — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work
17. Quick Docs (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-docs-preview/
18. Shared Kiro Crew — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/kiro-crew-shared-ai-agent-enterprise
19. AWS Quick and Kiro integration and a shared license — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-kiro-integration-shared-license/
20. AWS Global Infrastructure: Regions and Availability Zones — AWS, 2026-12-05. https://aws.amazon.com/about-aws/global-infrastructure/regions_az/
21. AWS What's New feed (Greenlight, Ops Agent, Ergo, Quick Docs, Connect) — AWS, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/recent/feed/
22. Amazon Bedrock pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/bedrock/pricing/
23. Agent Platform pricing: Gemini and Google models — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
24. Stack Overflow 2026 survey: the AI coding agents devs use — Agentic Weekly, 2026-11-09. https://www.agenticweeklyhq.com/posts/stack-overflow-2026-survey-ai-coding-agents-what-developers-use
25. JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
26. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
27. Amazon Ergo 1.0 Review: Benchmarks, Pricing and Our Tests vs Claude Opus 5.5 — AI/ML API (reseller), 2026-12-01 (updated 2026-12-03). https://aimlapi.com/blog/amazon-ergo-review
28. Claude Managed Agents for Amazon Bedrock now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
29. Amazon EC2 Capacity Blocks for ML pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/capacityblocks/pricing/
30. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
31. Amazon Bedrock endpoints and quotas — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/general/latest/gr/bedrock.html
32. Google for Startups Cloud Program — AI — Google Cloud, 2026-12-05. https://cloud.google.com/startup/ai
33. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
34. Standard PayGo — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota
35. pypistats: strands-agents — pypistats.org, 2026-12-05 (accessed). https://pypistats.org/api/packages/strands-agents/recent
36. Alphabet (GOOGL) Q3 2026 Earnings Call Transcript — The Motley Fool, 2026-10-29. https://www.fool.com/earnings/call-transcripts/2026/10/29/alphabet-googl-q3-2026-earnings-call-transcript/
37. 2026 AWS re:Invent News Briefing: AI innovations, AWS news and launches — About Amazon, 2026-12-03. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
38. Introducing Amazon Ergo — About Amazon, 2026-12-01. https://www.aboutamazon.com/amazon-ergo
39. DailiTech migrates LINE MAN Wongnai's services for 10 million users to the AWS Thailand Region — Amazon press release, 2026-12-04. https://press.aboutamazon.com/aws/2026/12/dailitech-migrates-line-man-wongnais-services-for-10-million-users-to-the-aws-thailand-region
40. Security Command Center pricing (Model Armor section) — Google Cloud, 2026-12-05. https://cloud.google.com/security-command-center/pricing
41. BigQuery release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
42. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
43. Gemini Online Inference API SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
44. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
45. AWS Forward Deployed Engineering Competency for Services Partners — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/fde-competency-services-partners/
46. AWS Security Hub extends unified security management to Google Cloud Platform — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/security-hub-gcp/
47. Gemini Enterprise release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
48. Welcome to Gemini at Work 2026: Introducing the Gemini agent — Google Cloud blog, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
49. Amazon wants you to forget it killed its last office suite so you'll try its new office suite — The Register, 2026-11-30. https://www.theregister.com/saas/2026/11/30/amazon-wants-you-to-forget-it-killed-its-last-office-suite-so-youll-try-its-new-office-suite/5313451
50. AWS's application graveyard (What's Next with AWS) — The Register, 2026-04-29. https://www.theregister.com/2026/04/29/aws_whats_next_application_graveyard_corey_quinn/
51. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
52. Models (Gemini API) — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/models
53. MUFG works with AWS to drive transformation toward an AI-native financial group — Amazon press release, 2026-12-01. https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption
54. AWS will let you run Claude on-prem so you don't have to trust Anthropic with your data — The Register, 2026-12-02. https://www.theregister.com/ai-and-ml/2026/12/02/aws-will-let-you-run-claude-on-prem-so-you-dont-have-to-trust-anthropic-with-your-data/5314063
55. Google Distributed Cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/distributed-cloud
56. Sovereign cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/sovereign-cloud
57. Data residency — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
58. Claude Opus 5.5 model card — AWS Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html
59. Release notes for Amazon Bedrock AgentCore — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html
60. Understanding listing fees for AWS Marketplace sellers — AWS Docs, 2026-12-05 (accessed). https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html
61. A2A Protocol — Linux Foundation, 2026-12-05 (accessed). https://a2a-protocol.org/latest/
62. Agent Payments Protocol — AP2, 2026-12-05 (accessed). https://ap2-protocol.org/
63. Claude Sonnet 5.5 model card (Amazon Bedrock User Guide) — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-5.html
64. Bedrock Marketplace model compatibility list — Amazon Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-marketplace-model-reference.html
65. Amazon Q Developer — AWS, 2026-12-05 (accessed). https://aws.amazon.com/q/developer/
66. Visual Studio Marketplace item pages (Amazon Q, Kiro for VS Code and others) — Microsoft, 2026-12-05 (accessed). https://marketplace.visualstudio.com/items?itemName=AmazonWebServices.amazon-q-vscode
67. Google Antigravity — Pricing — Google, 2026-12-05 (accessed). https://antigravity.google/pricing
68. AWS Service Availability Updates (June 2026) — AWS What's New, 2026-06-30. https://aws.amazon.com/about-aws/whats-new/2026/06/aws-service-availability/
69. LMArena text results — Pydantic AI Model Registry, 2026-12-04. https://pydantic.dev/models/benchmarks/lmarena/
70. EC2 on-demand pricing JSON (publication 2026-12-03) — AWS, 2026-12-03. https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia)/Linux/index.json
71. AI法 (Act on the Promotion of Research and Development and Utilization of AI-Related Technologies) — Cabinet Office Japan, 2026-12-05 (accessed). https://www8.cao.go.jp/cstp/ai/ai_act/ai_act.html
72. さくらのクラウド ガバメントクラウド正式採択 — Impress Internet Watch, 2026-03. https://internet.watch.impress.co.jp/docs/news/2097089.html
73. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
74. Government cloud provider counts (column) — issoh, 2026-12-05 (accessed). https://www.issoh.co.jp/md/column/16643
75. Government AI "GENAI" starts trial use of Domestic Foundation Models on a Domestic Cloud Platform — Digital Agency, 2026-07-10. https://www.digital.go.jp/en/news/7eef939d-1c58-4229-b210-7b5adc9af590
76. Amazon EC2 instance types by Region — AWS docs, 2026-12-05 (accessed). https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-regions.html
77. TPU regions and zones — Google Cloud docs, 2026-12-02. https://docs.cloud.google.com/tpu/docs/regions-zones
78. GPU regions and zones — Google Cloud Docs, 2026-12-05 (accessed). https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones
79. Amazon Bedrock AgentCore supported Regions — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html
80. Google Invests in Sakana AI to Boost Gemini's Presence in Japan — Bloomberg, 2026-01-23. https://www.bloomberg.com/news/articles/2026-01-23/google-invests-in-sakana-ai-to-boost-gemini-s-presence-in-japan
81. KDDI news release (Gemini on Google Distributed Cloud trial) — KDDI, 2026. https://newsroom.kddi.com/english/news/detail/kddi_nr-1103_4634.html
82. KDDI news release (Osaka Sakai data center) — KDDI, 2026-01. https://newsroom.kddi.com/english/news/detail/kddi_nr-916_4323.html
83. Google Cloud Press Corner index (NTT DATA Gemini for Healthcare) — Google Cloud, 2026-11-10. https://www.googlecloudpresscorner.com/
84. Second-generation AWS Outposts racks now supported in the AWS Asia Pacific (Osaka) Region — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-outposts-racks-osaka/
85. Gemini Enterprise locations — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/locations
86. Amazon India investment ($13B AWS, $48B 2026–2030) — About Amazon, 2026-12-05 (accessed). https://www.aboutamazon.com/md/news/company-news/amazon-india-investment
87. Amazon to invest $35B in India by 2030 (mentions Google's $15B India AI hub) — SiliconANGLE, 2025-12-10. https://siliconangle.com/2025/12/10/amazon-invest-35b-india-2030-focus-ai-logistics/
88. Claude Haiku 4.5 model card — Amazon Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-4-5.html
89. Tech Mahindra and Google Cloud Expand Strategic Partnership to Scale Agentic AI Across Global Enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
90. AWS Price List API, offer AWSDataTransfer — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/region_index.json
91. Amazon EC2 M9g instances now available in additional regions — AWS What's New, 2026-11-25. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ec2-m9g-instances-additional-regions/
92. Amazon EC2 M9gd instances are now available in Asia Pacific (Seoul) — AWS What's New, 2026-11-25. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ec2-m9gd-asiapacific-seoul/
93. SK, AWS break ground for AI data center in Ulsan — Korea Times, 2025-08-29. https://www.koreatimes.co.kr/business/tech-science/20250829/sk-aws-break-ground-for-ai-data-center-in-ulsan
94. Inference profiles with limited model selection — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-limited-model-selection.html
95. IBM and AWS Launch APAC Center of Excellence to Help Enterprises Scale AI and Modernize Core Systems — Amazon press release, 2026-12-03. https://press.aboutamazon.com/aws/2026/12/ibm-and-aws-launch-apac-center-of-excellence-to-help-enterprises-scale-ai-and-modernize-core-systems
96. Regional availability by models — Amazon Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html
97. Google Announces Digital Infrastructure Expansion, Local Jobs, Water Replenishment and Clean Energy Initiatives with US$15 Billion Malaysia Investment — Google Cloud Press Corner, 2026-11-04. https://www.googlecloudpresscorner.com/2026-11-04-Google-Announces-Digital-Infrastructure-Expansion-Local-Jobs-Water-Replenishment-and-Clean-Energy-Initiatives-with-US-15-Billion-Malaysia-Investment
98. Google Elmina data centre is now live — SoyaCincau, 2026-11-04. https://soyacincau.com/2026/11/04/google-elmina-data-centre-live-puncak-alam-serendah-port-dickson/amp/
99. CLICX builds Thailand's first virtual bank end-to-end on AWS — AWS press release, 2026-12-04. https://press.aboutamazon.com/aws/2026/12/clicx-builds-thailands-first-virtual-bank-end-to-end-on-aws-to-extend-financial-inclusion-to-gig-economy-and-informal-workers-through-secure-and-accessible-services
100. Google Cloud Launches New Cloud Region in Thailand — Google Cloud Press Corner, 2026-01-21. https://www.googlecloudpresscorner.com/2026-01-21-Google-Cloud-Launches-New-Cloud-Region-in-Thailand,-Bolstering-its-Commitment-to-Advancing-the-Countrys-AI-Driven-Digital-Economy
101. New AWS Local Zone in Hanoi, Vietnam — AWS What's New, 2026-06-19. https://aws.amazon.com/about-aws/whats-new/2026/06/aws-local-zones-hanoi-vietnam/
102. AWS Local Zones locations — AWS, 2026-12-05 (accessed). https://aws.amazon.com/about-aws/global-infrastructure/localzones/locations/
103. Claude Sonnet 4.6 model card — Amazon Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-4-6.html
104. Bringing our first cloud region to Aotearoa New Zealand — Google NZ blog, 2022-08-09. https://blog.google/intl/en-nz/company-news/2022_08_bringing-our-first-cloud-region-to-nz/
105. Google Cloud locations — Google Cloud, 2026-03-27. https://cloud.google.com/about/locations
106. Amazon Web Services in China — Amazon Web Services (China), 2026-12-05 (accessed). https://www.amazonaws.cn/en/about-aws/china/
107. Supported countries and regions — Anthropic, 2026-12-05 (accessed). https://www.anthropic.com/supported-countries
108. AWS Regions — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html
109. Available regions for Gemini API and Google AI Studio — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/available-regions
110. Models at a glance — Amazon Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html
111. Amazon Bedrock AgentCore is now generally available — AWS What's New, 2025-10-13. https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available
112. Amazon Aurora DSQL is now generally available — AWS What's New, 2025-05-27. https://aws.amazon.com/about-aws/whats-new/2025/05/amazon-aurora-dsql-generally-available/
113. Announcing up to 45% price reduction for Amazon EC2 NVIDIA GPU-accelerated instances — AWS What's New, 2025-06-05. https://aws.amazon.com/about-aws/whats-new/2025/06/pricing-usage-model-ec2-instances-nvidia-gpus/
114. Amazon Bedrock Custom Model Import now generally available — AWS What's New, 2024-10-21. https://aws.amazon.com/about-aws/whats-new/2024/10/amazon-bedrock-custom-model-import
115. AWS re:Invent 2026: Key announcements from Matt Garman's keynote — tbreak, 2026-12-01 (updated 2026-12-03). https://tbreak.com/aws-reinvent-2026-keynote-announcements-matt-garman/
116. Amazon Ergo 1.0 providers — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/amazon/ergo-1.0
117. Amazon Q3 Earnings Call Full Transcript (AI-assisted translation) — iTiger, 2026-10-29. https://www.itiger.com/news/1163291845
118. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Microsoft, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
119. Amazon Bedrock Service Level Agreement — AWS, 2023-10-04 (fetched 2026-12-05). https://aws.amazon.com/bedrock/sla/
120. Cloud TPU release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
121. Model lifecycle (Legacy) - Amazon Bedrock — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html
122. Model versions and lifecycle — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
123. Amazon Ergo model page — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
