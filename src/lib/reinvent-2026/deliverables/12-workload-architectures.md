# Eight workloads: AWS vs Google reference architectures and cost per outcome

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Bottom line

- **The cloud rarely decides cost per outcome at list price.** Where people are part of the outcome (code review, contact escalation, case rework), one point of success rate is worth more than every platform line combined. That holds in W2, W4 and W6 (ESTIMATE, workbook).
- **Same model, same list price.** Claude list prices match on Bedrock and Vertex, including the +10% for regional or residency endpoints [1][2][4]. The gaps that remain come from five places:
  - Vertex batch for Claude 5.5 models. Bedrock has none.
  - Safety metering: Bedrock bills per text unit per check; Model Armor bills per token.
  - Agent memory and runtime metering.
  - Residency SKUs.
  - Data movement.
- **AWS wins decisively in three cases:**
  - In-country frontier Claude in Japan (W6).
  - On-demand H100 capacity for fine-tuning (W7B).
  - Agents over a data estate that already lives on AWS (W8).
- **AWS also has the broader model shelf.** GPT-6.2 Astra and Sol are GA on Bedrock and absent from Vertex [43]. Quick seats are cheaper at list (W3), but confidence is low.
- **Google wins** batch-heavy inference (W1, and the US variant of W6) and consumer-scale agent metering (W5).
- **Draws:**
  - Coding agents on the same model (W2).
  - Contact center (W4). Google's pricing there is unverified.
- **Too close to call on public evidence:** pre-training on Trainium3 vs Ironwood (W7A). AWS is 2.6% lower at equal 35% FP8 MFU, and no independent training MFU exists for either current chip.
- **Every ratio is list against list.** For AWS-primary buyers, Bedrock spend draws down signed commitments (AWS-CLAIM). An AWS-only discount on cloud spend of 28% erases Google's W1 lead, 44% its W5 lead and 51% its W6 US lead; 0.6% erases W2's (summary table).
- **Independent evidence on Google's same-model edge is unresolved.** Artificial Analysis (AA) measured Google's Claude endpoint at 1.17x Bedrock's cost per task at Opus 5.5 Max ($11.79 against $10.04) and 1.62x at Sonnet 5.5 Max ($14.47 against $8.91), in one five-day window. List and cache prices are identical, so the cause is unexplained (INDEPENDENT, M) [67][68]. In the same runs Bedrock had a 3.2% error rate at Opus Max against 0% on Google. The upper bound, if Google's endpoint got no cache hits, cuts W1 to 1.11x and W5 to 1.40x and widens W8 to 1.60x. AA's measured Opus ratio would make AWS 14% cheaper on W2 cloud cost.
- **Bedrock Reserved is a capacity product, not a discount,** on our reading of its unit (ESTIMATE, M). It does not create a cost win for AWS.

## Method

- **Workbook.** Every number below comes from `public/reinvent-2026/workload-cost-models.xlsx`. It has sheets for Prices, Assumptions, W1 to W8 and Summary. Change a blue cell to rerun a case.
- **Prices.** Only verified list prices, cited by price ID from the research files.
  - Anything unverified is an assumption with a range; see the last section.
  - Regions are us-east-1, us-central1 or global endpoints unless residency applies. A month is 730 hours.
  - No credits, commitments or private pricing are included unless stated. Every ratio is list against list.
  - For AWS-primary buyers, Bedrock spend draws down signed commitments, and AWS Marketplace purchases count toward them (AWS-CLAIM). Commitment and private-pricing terms were not captured on either cloud. The summary table gives the AWS-only discount on cloud spend that erases each Google lead. [INPUT: whether Bedrock third-party model spend is commitment-eligible and discount-eligible in target accounts]
- **Excluded on both sides:** app hosting, databases, CDN, logging, KMS, telephony and payment-provider fees. They are comparable and mostly not captured. For an AWS-primary buyer, a first Google workload also needs vendor onboarding, a landing zone, identity federation and log export; W6 and W8 show that variant with [INPUT] cells.
- **Tokens.** Input is split into cache reads, 5-minute cache writes and uncached input. Each part is billed at its own list price, and output separately.
- **Success rates.**
  - Same-model cases use equal success rates, so any gap is platform-driven.
  - Different-model cases use AA cost and time per task and report the break-even success rate. We do not invent quality gaps.
  - Human effort uses identical assumptions on both sides.
- **Complexity counting method** (all counts ESTIMATE):
  - **Services:** managed services the customer enables or configures for the workload. Hosting, logging and KMS are excluded.
  - **Security boundaries:** points where identity or policy is enforced between components run by different services or parties.
  - **Configuration steps:** discrete setup actions in a reference deployment.
  - **Preview or unverified dependencies:** critical-path components that are not GA, or whose status or price is unverified.
- **Time to production.** Weeks for an experienced team from design to production traffic, excluding procurement and third-party-risk onboarding (ESTIMATE). For an AWS-primary buyer that onboarding falls on the Google side only.

## W1. AI-native startup: seed to global inference

### Scenario

- **Volume.** 400,000 monthly active users at 60 requests each: 24M interactive requests a month. A router sends 85% to Claude Haiku 5.5 and 15% to Sonnet 5.5.
- **Request shape.** 4,000 input tokens per request: 60% cache hits, 10% cache writes, 30% uncached. 500 output tokens.
- **Offline jobs.** 2M latency-tolerant jobs a month on Sonnet 5.5, each with 6,000 input and 800 output tokens.
- **Serving.** Global endpoints and no residency requirement. A safety filter screens 1,000 tokens per request. Each response sends 15 KB of egress.
- All volumes are ESTIMATE.

### Reference architectures

| Layer | AWS | Google |
|---|---|---|
| Models | Bedrock Claude Haiku 5.5 and Sonnet 5.5 via global cross-Region inference (GA) [2][61] | Agent Platform (Vertex) Claude Haiku 5.5 and Sonnet 5.5, global endpoint (GA) [4] |
| Offline jobs | No batch SKU for Claude 5.5 models on Bedrock. Run on-demand, or fall back to Sonnet 4.6 batch (GA, older model) [2] | Vertex batch prediction for Claude, 50% off on-demand (GA) [4] |
| Safety | GuardrailChecks API, billed per 1,000-character text unit per check [3] | Model Armor, billed per token after 2M free (GA) [21] |
| Multi-provider routing | Bedrock Gateway and smart routing (gated preview) [32] | Not modeled |
| Optional models | GPT-6.2 Sol and Astra, Bedrock only (GA since 2026-11-17) [43] | Gemini Flash family, Vertex only [5] |
| Startup credits | AWS Activate not captured in the research | Up to $350,000 for AI startups (FACT, H) [30] |

### Illustrative monthly cost

| Line item | AWS price IDs | AWS cost | Google price IDs | Google cost |
|---|---|---|---|---|
| Haiku 5.5 tokens: 49.0B cache read, 8.2B cache write, 24.5B uncached, 10.2B output | PR-0162, PR-0166, PR-0168, PR-0172 | $9,058 | PR-0681, PR-0683, PR-0675, PR-0677 | $9,058 |
| Sonnet 5.5 interactive tokens: 8.6B, 1.4B, 4.3B, 1.8B | PR-0370, PR-0374, PR-0376, PR-0378 | $31,104 | PR-0690, PR-0691, PR-0686, PR-0687 | $31,104 |
| Offline jobs, Sonnet 5.5: 12.0B input, 1.6B output | PR-0376, PR-0378 (on-demand) | $40,000 | PR-0688, PR-0689 (batch) | $20,000 |
| Safety screening: 96M text units vs 24.0B tokens | PR-1260 | $6,720 | PR-1475 | $2,400 |
| Egress: 260 GB vs 334 GiB billable [15][16] | PR-1442 | $23 | PR-1451 | $40 |
| **Total** | | **$86,905** | | **$62,602** |

### Cost per successful outcome

- **Outcome:** an interactive answer accepted without regeneration, or an offline job completed. Success rate is 90% on both clouds (ESTIMATE; same models).
- **Result:** $3.71 on AWS vs $2.68 on Google per 1,000 successful interactions. AWS costs 1.39x.
- **Where the gap comes from:**
  - Batch: $20,000, or 82% of the gap.
  - Safety metering: $4,320, or 18%.
  - Egress: Google is $17 more expensive.
  - Token lines are identical.

| Sensitivity (monthly total) | AWS | Google | AWS / Google |
|---|---|---|---|
| Base | $86,905 | $62,602 | 1.39x |
| AWS runs offline jobs on Sonnet 4.6 batch (older model) | $76,905 | $62,602 | 1.23x |
| No offline jobs | $46,905 | $42,602 | 1.10x |
| 5M offline jobs (high end) | $146,905 | $92,602 | 1.59x |
| Upper bound if Google's endpoint gets no cache hits: interactive Sonnet 5.5 cache reads and writes billed as uncached input | $86,905 | $78,298 | 1.11x |

**Bedrock Reserved check (ESTIMATE, M).**

- Sonnet 4.6 Reserved for one month costs $0.18 "per 1M TPM-hour" of input (PR-0353).
- We read the unit as per 1K TPM-hour. On that reading the price equals $3.00 per 1M input tokens at full use, the same as Sonnet 4.6 on-demand (PR-0346).
- The 3-month term works out to $2.70 (PR-0357), 10% below on-demand. At 70% utilization the two terms cost $4.29 and $3.86.
- Sonnet 5.5 on-demand is $2.00 on both clouds.
- Read literally, the unit would imply a discount above 99%, which we treat as implausible.
- Reserved therefore buys guaranteed throughput, not a lower price, and only for Claude 4.5 and 4.6 models [2].

### Time to production

- **AWS:** about 4 weeks (range 3 to 5).
- **Google:** about 5 weeks (range 4 to 6).
- Both stacks are a managed model API plus a filter. Google adds a batch pipeline (bucket, job orchestration, retries), worth about one week (ESTIMATE).

### Operational complexity

- **AWS:** 5 services, 2 boundaries, 7 configuration steps, 0 preview dependencies.
- **Google:** 6 services, 3 boundaries, 8 configuration steps, 0 preview dependencies.
- Google's extra service is the batch input and output bucket. That extra piece is what buys the 50% discount.

### Intelligence, reliability and scalability

- **Quality.** The models are the same, so quality is identical by construction.
- **Bedrock quotas.** Default cross-Region quotas are 10M TPM for Haiku 5.5 and 6M TPM for Sonnet 5.5, both adjustable (FACT) [17].
  - This scenario averages about 2.1M TPM on Haiku and peaks near 6.3M TPM at three times the average (ESTIMATE). That is within the default.
- **Vertex quotas.** Claude-on-Vertex quotas were not captured from Google's quota page (gap) [19]. Google states that Standard PayGo "doesn't reserve dedicated capacity" (FACT) [20], and developers report 429 errors on Gemini (INDEPENDENT, L–M) [64]. Whether the same applies to Claude partner models was not captured.
- **SLAs.** Bedrock commits to 99.9% monthly uptime per Region, with service credits of 10%, 25% and 100% [71]. Google commits to 99.5% for Gemini online inference, with credits of 10%, 25% and 50% [22]. Neither commits to latency for current frontier models; Google's latency SLO names only Gemini 2.5 models.

### Lock-in

- **Low on both.** The Anthropic SDK targets both clouds. The switching work sits in caching, batch and filter code.
- **Model optionality.** AWS adds OpenAI optionality that Vertex lacks [43]. Google adds Gemini.
- **Credits.** Startup credits create short-term stickiness on whichever cloud grants them.

### Verdict

- **Google wins:** AWS costs 1.39x per successful interaction.
- **Confidence:** high on prices, medium on volumes.
- **Conditions for the win:** a material share of the work tolerates batch latency.
  - Without batch, the gap is 1.10x and comes entirely from safety metering.
  - If Google's endpoint got no cache hits on interactive Sonnet 5.5, the upper bound of AA's measured gap, the gap would fall to 1.11x.
- **What would flip it:**
  - The product needs GPT-6.2 Sol or Astra, which are Bedrock only.
  - The founders value guaranteed Reserved throughput over price.
  - Bedrock adds batch for Claude 5.5 models.
  - An AWS-only discount of 28% or more, such as credits or a commitment the startup already holds (9% without batch).

## W2. Autonomous coding agents

### Scenario

- 2,000 developers run 40 background tasks each a month: 80,000 tasks on Claude Opus 5.5 on both clouds.
- **Per task:**
  - 2M cumulative input tokens: 90% cache hits, 5% cache writes. 40,000 output tokens.
  - 25 minutes of wall time. AA's time per task for Opus 5.5 Max is 25.5 minutes [56].
  - A 2 vCPU, 4 GB sandbox with 30% active CPU.
  - 150 tool calls and 50,000 untrusted tokens screened for prompt injection.
- **Review.** Developers spend 15 minutes reviewing each attempt, at $100 an hour (ASSUMPTION; [INPUT: customer review-time telemetry and loaded cost]).

### Reference architectures

| Layer | AWS | Google |
|---|---|---|
| Model | Bedrock Claude Opus 5.5 (GA) | Vertex Claude Opus 5.5 (GA) |
| Agent runtime and sandbox | AgentCore Runtime with microVM sandbox (GA) [35]. Alternative: Claude Managed Agents for Bedrock (public preview, 14 Regions) [31] | Agent Runtime with Code Execution sandbox (GA) [6][24] |
| Tool access | AgentCore Gateway (GA). Harness Connections catalog for GitHub, Atlassian and PagerDuty (public preview) [37] | Agent Gateway and Agent Registry (GA since 2026-06-18) [24] |
| Agent identity | IAM agent and workload identity (public preview) [34]. GA path uses IAM roles | Agent Identity API (launched 2026-06-18; launch stage not captured) [24] |
| Injection screening | GuardrailChecks prompt-attack check [3] | Model Armor (GA) [21] |
| Developer surface | Kiro, with Kiro Crew GA [38]. Pro+ seat $40 a month [66] | Antigravity (GA). Gemini Code Assist stopped selling on 2026-10-09 [27][28] |

**Claude Managed Agents pricing (conflict resolved).**

- AWS says there is no additional charge during the Bedrock preview; customers pay only for models and AWS resources (FACT, H) [31].
- Anthropic's $0.08 per session-hour applies on Anthropic's own platform. Its page says those rates do not apply on Bedrock (FACT, H) [1].
- We model $0. GA pricing on Bedrock is unknown.

### Illustrative monthly cost

| Line item | AWS price IDs | AWS cost | Google price IDs | Google cost |
|---|---|---|---|---|
| Opus 5.5 tokens: 144B cache read, 8B cache write, 8B uncached, 3.2B output | PR-0294, PR-0298, PR-0300, PR-0302 | $164,800 | PR-0697, PR-0698, PR-0693, PR-0694 | $164,800 |
| Runtime CPU, 20,000 active vCPU-hours | PR-1276 | $1,790 | PR-1317 | $1,700 |
| Runtime memory, 133,333 GB-hours | PR-1277 | $1,260 | PR-1320 | $1,200 |
| Gateway, 12M tool calls | PR-1289 | $60 | PR-1322 | $68 |
| Injection screening: 16M text units vs 4.0B tokens | PR-1261 | $1,280 | PR-1475 | $400 |
| Cloud and AI subtotal | | $169,190 | | $168,168 |
| Developer review, 20,000 hours | Assumption W2_rate | $2,000,000 | Assumption W2_rate | $2,000,000 |
| **Total** | | **$2,169,190** | | **$2,168,168** |

### Cost per successful outcome

- **Outcome:** a pull request merged without rework. The merge rate is 60% on both clouds (ESTIMATE; no independent merge-rate data).
- **Result:** $45.19 on AWS vs $45.17 on Google per merged PR.
  - Cloud cost alone is $3.52 vs $3.50 (1.006x).
  - The gap is $1,022 a month: $150 of runtime and $880 of screening, less $8 on the gateway.
  - Review is 92% of the cost per merged PR.

| Sensitivity (per merged PR) | AWS | Google | AWS / Google |
|---|---|---|---|
| Base, total | $45.19 | $45.17 | 1.00x |
| Claude Managed Agents for Bedrock in place of a self-built harness: $0 extra in preview, GA price unknown | $45.19 | $45.17 | 1.00x |
| Review time at 5 minutes | $17.41 | $17.39 | 1.00x |
| Cache-hit share at 80%, cloud only | $4.79 | $4.77 | 1.00x |
| Google tokens at AA's measured Opus 5.5 Max ratio (11.79 / 10.04; INDEPENDENT, M), cloud only | $3.52 | $4.10 | 0.86x |
| Same, total including review | $45.19 | $45.77 | 0.99x |
| Upper bound if Google's endpoint gets no cache hits, cloud only (far above AA's measured ratio at a 90% cache-hit share) | $3.52 | $14.74 | 0.24x |
| Same, total including review | $45.19 | $56.40 | 0.80x |

**Different-model case (ESTIMATE method).**

- **Method:**
  - Token cost per attempt = the Opus 5.5 token cost per attempt in this scenario x (the model's AA cost per task / Opus 5.5 Max's AA cost per task).
  - Platform cost scales with AA time per task.
  - The merge rate is held at 60%. The last column shows the merge rate each model needs to match Opus 5.5 on the same cloud.
- **Sources:** AA figures are INDEPENDENT [56]. Amazon's FMR-Bench [59], DeepSWE and Ultra Long Horizon [72] scores are AWS-CLAIM.

| Model (cloud) | AA index | AA cost per task | Cloud cost per attempt | Total per merged PR at 60% | Break-even merge rate |
|---|---|---|---|---|---|
| Claude Opus 5.5 (Bedrock) | 59 | $10.04 | $2.11 | $45.19 | 60.0% |
| Claude Opus 5.5 (Vertex) | 59 | $10.04 | $2.10 | $45.17 | 60.0% |
| GPT-6.2 Astra (Bedrock only, GA) | 62 | $4.00 | $0.86 | $43.10 | 57.2% |
| GPT-6.2 Sol (Bedrock only, GA) | 57 | $1.01 | $0.23 | $42.06 | 55.8% |
| Amazon Ergo (Bedrock) | 38 | $1.67 | $0.36 | $42.27 | 56.1% |
| Amazon Ergo with merge rate scaled by AWS's own Ergo-to-Opus score ratios: DeepSWE 1.04, FMR-Bench 0.77, Ultra Long Horizon 0.34, giving 62.4%, 46.0% and 20.5% | 38 | $1.67 | $0.36 | $40.61, $55.13, $123.91 | 56.1% |
| Gemini 4 Neon (Vertex only, GA, gated) | 62 | $6.44 | $1.37 | $43.95 | 58.4% |

- **Cheapest per attempt.** The cheapest options per attempt are AWS-only models. Each must still merge within 2.8 to 4.2 points of Opus 5.5 to win.
- **AA index is not a merge rate.** Ergo scores 38 on AA [57]. AWS's own Ergo-to-Opus score ratios range from 1.04 (DeepSWE) to 0.34 (Ultra Long Horizon); none is independent. On those ratios, Ergo costs from about $41 to about $124 per merged PR. Merge rate is the deciding unknown for every model, not only Ergo.
- **Neon access.** Gemini 4 Neon is limited to "verified enterprise customers in select regions", on the global, US and EU endpoints only (FACT, H) [65].

### Time to production

- **Both clouds:** about 10 weeks (range 8 to 12). Sandbox images, repository access, CI hooks, identity and the review workflow dominate. Both stacks have GA runtimes and gateways.
- **With Claude Managed Agents:** AWS could reach a pilot in 4 to 6 weeks, but on a preview service (ESTIMATE).

### Operational complexity

- **AWS:** 7 services, 5 boundaries, 12 configuration steps, 2 preview dependencies.
  - The previews are harness Connections and IAM agent identity.
  - Both can be avoided with GA Gateway targets and IAM roles.
- **Google:** 7 services, 5 boundaries, 12 configuration steps, 1 unverified dependency (Agent Identity's stage).
- **Managed Agents trade-off.** Claude Managed Agents would cut AWS to about 4 services, but it is in preview and ties the harness to Anthropic.

### Intelligence, reliability and scalability

- **Error rates.** AA measured Opus 5.5 Max with a 3.2% error rate on Bedrock, against 0.0% on Anthropic and Google, at near-identical speed (INDEPENDENT, M) [67].
- **Bedrock quotas.** The Opus 5.5 default is 30M TPM cross-Region. In-Region it is 15M TPM and not adjustable (FACT) [17].
  - This scenario averages about 3.7M TPM; three times that is about 11M (ESTIMATE).
- **AgentCore limits.** 5,000 active sessions in us-east-1 and an 8-hour session cap [18].
- **Agent Runtime limits.** 90 queries a minute per project per region by default [23].
- Claude-on-Vertex quotas were not captured.

### Lock-in

- **Models:** the model is portable.
- **Harnesses:** proprietary on both clouds. AgentCore Gateway and Policy on one side, Agent Gateway and Registry on the other.
- **Tools:** MCP tools carry over.
- **Developer seats** (Kiro or Antigravity) are the stickier layer.

### Verdict

- **Draw on platform at list price:** within 0.1% per merged PR.
- **Confidence:** high.
- **If AA's measured Opus 5.5 Max ratio holds** in production (1.17x; INDEPENDENT, M), AWS is 14% cheaper on cloud cost and about 1% cheaper in total. An AWS-only discount of 0.6% on cloud spend, such as commitment drawdown, also tips it to AWS.
- **Model choice is the lever.** AWS offers more low-cost frontier options, but each must hold its merge rate within 2.8 to 4.2 points of Opus 5.5.
- **What would flip it:** measured merge rates per model on the customer's own repositories.

## W3. Enterprise-wide knowledge workers

### Scenario

- 20,000 employees on Microsoft 365. Neither vendor owns the productivity suite.
- **Tiers.**
  - 16,000 users take the standard tier: Quick Professional or Gemini Enterprise Standard.
  - 4,000 take the upper tier: Quick Enterprise or Gemini Enterprise Plus.
- **Agent use:** 6 hours a month on the standard tier and 20 on the upper tier (ESTIMATE). Neither vendor publishes usage telemetry.
- **Work:** 40 AI-assisted tasks per user a month, 70% accepted.

### Reference architectures

| Layer | AWS | Google |
|---|---|---|
| Assistant and agents | Amazon Quick Suite Professional and Enterprise (priced seats) [8][39] | Gemini Enterprise Standard and Plus (GA) [26] |
| Documents | Quick Docs (public preview). Quick Sheets and Slides announced for January 2027 [39][40] | Works over Microsoft 365 through connectors; native in Workspace where present |
| Identity | IAM Identity Center federated to Entra ID | Workforce identity federation with Entra ID |
| Included usage | 8 agent-hours (Professional) and 18 (Enterprise); $3 per extra agent-hour [8] | Pooled seat credits of $10 (Standard) and $15 (Plus) covering first-party models [28] |

### Illustrative monthly cost

| Line item | AWS price ID | AWS cost | Google price ID | Google cost |
|---|---|---|---|---|
| Standard tier, 16,000 seats | PR-1368 ($20) | $320,000 | PR-G-060 ($30 "starting at") | $480,000 |
| Upper tier, 4,000 seats | PR-1369 ($40) | $160,000 | ASSUMPTION ($45) | $180,000 |
| Account fee | PR-1370 | $250 | None | $0 |
| Usage beyond allowance, 8,000 agent-hours | PR-1371 | $24,000 | ASSUMPTION ($0) | $0 |
| **Total** | | **$504,250** | | **$660,000** |

### Cost per successful outcome

- **Outcome:** an AI-assisted task whose output the employee accepts. Acceptance is 70% on both (ESTIMATE).
- **Result:** $0.90 on AWS vs $1.18 on Google per accepted task. Google costs 1.31x.

| Sensitivity (monthly total) | AWS | Google | AWS / Google |
|---|---|---|---|
| Base | $504,250 | $660,000 | 0.76x |
| Gemini Enterprise Plus at $30 | $504,250 | $600,000 | 0.84x |
| Gemini Enterprise Plus at $60 | $504,250 | $720,000 | 0.70x |
| Heavy agent use (15 and 40 hours) | $1,080,250 | $660,000 | 1.64x |
| Google usage overage at $15 per user | $504,250 | $960,000 | 0.53x |

**Break-even:** AWS costs the same as Google at 11.2 agent-hours per standard-tier user a month, with the upper tier held at base.

### Time to production

- **Both:** about 8 weeks. Connector permissions, data hygiene and change management dominate, not the vendor (ESTIMATE).

### Operational complexity

- **Both:** 2 services, 3 boundaries, 7 configuration steps.
- **AWS:** no preview on the critical path. Quick Docs is optional.
- **Google:** one unverified commercial dependency, the Plus price.

### Intelligence, reliability and scalability

- **Unmetered usage risk.** Quick meters agent-hours, so cost rises with heavy agentic use. Google's consumption model beyond seat credits was not captured. That leaves Google's cost under heavy use unknown, not zero.
- **Readiness.** Quick's document surfaces are in preview or announced [39][40]. Gemini Enterprise is GA [26].

### Lock-in

- **High on both, at the workflow layer.** Agents and automations built in either suite do not port.
- **Bundling.** AWS is extending Kiro credit pooling to Quick, in public preview [39].

### Verdict

- **AWS wins, narrowly:** Google costs 1.31x per accepted task at list.
- **Confidence:** low. The Gemini Enterprise Plus price and Google's overage pricing are unverified.
- **What would flip it:**
  - Use above 11.2 agent-hours per standard user.
  - Google's Plus price near $30 combined with heavy use.
  - A Workspace estate, where Gemini runs natively.
- [INPUT: Gemini Enterprise Plus and Business-edition list prices; Workspace bundle terms.]

## W4. Multimodal customer service and voice agents

### Scenario

- **Voice:** 1.5M calls a month with 6 AI-handled minutes each.
- **Chat:** 3M chats a month with 12 messages each.
- **Routing:** every contact starts with an AI agent. Containment is 45% on both sides (ESTIMATE).
- **Escalations:** an escalated call adds 7 human minutes at $1.00 a minute. An escalated chat costs $3.00 of human time (ASSUMPTION; [INPUT: customer labor cost]).
- **Resolution:** first-contact resolution is 85% on both sides.

### Reference architectures

| Layer | AWS | Google |
|---|---|---|
| Platform | Amazon Connect with AI voice, the "unlimited AI" rate of $0.038 a minute. It bundles AI agents, Contact Lens, forecasting and evaluations. AI chat at $0.01 a message [9] | Gemini Enterprise for Customer Experience, rebranded from Customer Engagement Suite at Next '26. GA status and pricing not verified [25] |
| Speech model | Inside Connect AI agents. Nova 2 Sonic is unranked on AA speech-to-speech [3][58] | Gemini 3.8 Live on Agent Platform (priced) [5]. Gemini 3.8 Live ranks #9 on AA speech-to-speech. Gemini 4 Live ranks #4 but is on the Gemini API only [58] |
| Agentic features | Predictive insights and Resolutions announced; status not stated [41] | Agent Assist, Shopping and Food Ordering agents announced [25] |
| Telephony | Connect telephony (rates not captured) | Telephony partner or CX telephony (not captured) |
| Resilience | Global Resiliency AI voice at $0.055 a minute [9] | Not captured |

### Illustrative monthly cost

| Line item | AWS price ID | AWS cost | Google price ID or source | Google cost |
|---|---|---|---|---|
| Voice platform, 14.775M minutes | PR-1391 ($0.038) | $561,450 | ASSUMPTION ($0.0275) | $406,312 |
| Chat platform, 36M messages | PR-1397 ($0.01) | $360,000 | ASSUMPTION ($0.006) | $216,000 |
| Speech model, 9M AI minutes | Included | $0 | Gemini 3.8 Live at AA-measured $0.84 an hour | $126,000 |
| Chat model: 72B input and 5.4B output tokens | Included | $0 | PR-1250, PR-1251 (2027 prices) | $148,500 |
| Cloud and AI subtotal | | $921,450 | | $896,812 |
| Human handling: 5.775M minutes and 1.65M chats | ASSUMPTION | $10,725,000 | ASSUMPTION | $10,725,000 |
| **Total** | | **$11,646,450** | | **$11,621,812** |

### Cost per successful outcome

- **Outcome:** a contact resolved on first contact, by AI or by a human after escalation.
- **Result:** $3.045 on AWS vs $3.038 on Google per resolved contact (1.002x).
  - Cloud and AI alone: $0.241 vs $0.234.
- **Containment is worth far more than the platform gap.**
  - One containment point is worth $198,990 a month at AWS prices and $197,888 at Google's assumed prices, counting human time and platform minutes avoided. That is about eight times the base cloud gap of $24,638.
  - At base, Google is already cheaper by the equivalent of 0.12 containment points.

| Sensitivity (monthly cloud and AI) | AWS | Google | AWS / Google |
|---|---|---|---|
| Base | $921,450 | $896,812 | 1.03x |
| Google CX charges at low end ($0.015 a minute, $0.002 a message) | $921,450 | $568,125 | 1.62x |
| Google CX charges at high end ($0.040 a minute, $0.010 a message) | $921,450 | $1,225,500 | 0.75x |

### Time to production

- **AWS:** about 14 weeks (range 12 to 16). Connect is one integrated service with a published price.
- **Google:** about 20 weeks (range 16 to 24). It needs the CX platform, a telephony partner and price negotiation (ESTIMATE).

### Operational complexity

- **AWS:** 3 services, 3 boundaries, 10 configuration steps, 0 preview dependencies on the base path.
- **Google:** 5 services, 4 boundaries, 12 configuration steps, 2 unverified dependencies (CX status and pricing, telephony partner).

### Intelligence, reliability and scalability

- **Independent speech evidence favors Google's model family.** Gemini 4 Live is #4 on AA's speech-to-speech index with 0.39 s time to first audio. Nova 2.0 Sonic is not ranked (INDEPENDENT) [58].
- **But the strongest model is not on the enterprise platform.** The enterprise build uses Gemini 3.8 Live (#9).
- **No containment uplift is modeled.** None is evidenced for a contact-center workload.

### Lock-in

- **High on both.** Flows, routing, workforce management and evaluation data are proprietary.

### Verdict

- **Draw on cost:** 0.2% apart.
- **Confidence:** low.
- **AWS wins on price transparency.** Its all-in AI rate is published, which reduces procurement risk.
- **Containment decides.** A pilot that measures containment on both platforms is worth more than any price negotiation. Google's unverified CX price range moves its platform cost from 0.62x to 1.33x of AWS.

## W5. Agentic commerce and consumer-facing agents

### Scenario

- **Volume:** a retailer's shopping assistant runs 5M sessions of 8 turns: 40M turns a month.
- **Models:** 80% of turns on Haiku 5.5 and 20% on Sonnet 5.5, on both clouds.
- **Turn shape:** 3,000 input tokens (50% cache hits, 10% writes) and 300 output tokens.
- **Retrieval:** 2 vector queries per turn over a 5M-item catalog of 1,024-dimension vectors, 20.5 GB in all.
- **Tools and runtime:** 2 tool calls per turn. Sessions last 10 minutes with 5 active seconds per turn.
- **Memory:** long-term memory for 2M returning shoppers, 10 records each.
- **Safety:** 800 tokens screened per turn.
- **Orders:** 20% of sessions show purchase intent and 20% of those convert, giving 200,000 orders.

### Reference architectures

| Layer | AWS | Google |
|---|---|---|
| Models | Bedrock Claude Haiku 5.5 and Sonnet 5.5 (GA) | Vertex Claude Haiku 5.5 and Sonnet 5.5 (GA) |
| Runtime | AgentCore Runtime (GA) [35] | Agent Runtime (GA) [24] |
| Tools | AgentCore Gateway (GA) | Agent Gateway (GA) |
| Memory | AgentCore Memory, short and long term [7] | Memory Bank and Sessions, billed since 2026-09-01 [6] |
| Retrieval | S3 Vectors with hybrid search (available) [10][44] | Vector Search [6] |
| Safety | GuardrailChecks content and prompt-attack checks [3] | Model Armor (GA) [21] |
| Payments | AgentCore Payments: Stripe, PayPal and Amazon Pay checkout, GA in 5 Regions [36] | AP2 protocol (v0.2, pre-1.0, donated to FIDO) [69], or a direct payment-provider tool behind Agent Gateway (workaround) |

### Illustrative monthly cost

| Line item | AWS price IDs | AWS cost | Google price IDs | Google cost |
|---|---|---|---|---|
| Claude tokens: Haiku and Sonnet, four lines each | Bedrock IDs as in W1 | $60,720 | Vertex IDs as in W1 | $60,720 |
| Retrieval | PR-1340, PR-1341, PR-1338 | $3,478 | PR-1335 (2 nodes, 24x7), PR-1332 | $1,153 |
| Runtime: 55,556 vCPU-hours; memory billed over session wall time on AWS (ESTIMATE) and active time on Google | PR-1276, PR-1277 | $20,722 | PR-1317, PR-1320 | $5,722 |
| Gateway, 80M calls | PR-1289 | $400 | PR-1322 | $453 |
| Memory: 20M stored records, 25M retrieved | PR-1297, PR-1299, PR-1294 | $27,580 | PR-1323, PR-1324, PR-1325, plus Flash-Lite extraction PR-1200, PR-1201 | $5,257 |
| Safety: 160M text units per check, two checks, vs 32.0B tokens | PR-1260, PR-1261 | $24,000 | PR-1475 | $3,200 |
| **Total** | | **$136,900** | | **$76,505** |

### Cost per successful outcome

- **Outcome:** a completed order from a purchase-intent session. Conversion is 20% on both (ESTIMATE; same models).
- **Result:** $0.68 on AWS vs $0.38 on Google per order. AWS costs 1.79x.
- **Where the gap comes from:** memory ($22,323), safety ($20,800), runtime ($15,000) and retrieval ($2,325).

| Sensitivity (per order) | AWS | Google | AWS / Google |
|---|---|---|---|
| Base | $0.68 | $0.38 | 1.79x |
| AWS runtime memory billed on active time only | $0.61 | $0.38 | 1.60x |
| AWS screens user input only, one prompt-attack check | $0.60 | $0.38 | 1.56x |
| AWS keeps shopper memory in its own store (AgentCore Memory lines removed; store not costed) | $0.55 | $0.38 | 1.43x |
| All three AWS changes together. Not like-for-like: the replacement memory store is not costed, and AWS screens input only while Google screens input and output | $0.385 | $0.383 | 1.01x |
| S3 Vectors at tier-1 query price | $0.70 | $0.38 | 1.83x |
| Upper bound if Google's endpoint gets no cache hits on Sonnet 5.5 | $0.68 | $0.49 | 1.40x |

### Time to production

- **AWS:** about 12 weeks.
- **Google:** about 14 weeks. Google adds a payment-provider integration that AgentCore Payments provides as a managed service (ESTIMATE).

### Operational complexity

- **AWS:** 7 services, 5 boundaries, 13 configuration steps, 0 preview dependencies.
- **Google:** 6 services, 5 boundaries, 13 configuration steps, 1 pre-1.0 dependency (AP2, if used).
- **Trade-off.** AWS's extra service, Payments, removes integration work.

### Intelligence, reliability and scalability

- **AWS headroom.** AgentCore defaults are 5,000 active sessions in us-east-1 and 25 new sessions a second [18]. This scenario averages about 1,140 concurrent sessions, with peaks near 3,400 (ESTIMATE). That is within the default but close.
- **Google needs quota increases before launch.** Agent Runtime defaults are 90 queries a minute per project per region and 300 Memory Bank reads a minute (FACT) [23]. At about 900 turns a minute on average, Google needs increases or a multi-project design.

### Lock-in

- **Proprietary on both:** memory stores and gateway policies. The model is portable.
- **Payments:** AP2 is an open protocol, which lowers lock-in. AgentCore Payments ties checkout to AWS.

### Verdict

- **Google wins:** AWS costs 1.6x to 1.8x per order, depending on how AgentCore meters memory (ESTIMATE). A self-built memory store and input-only screening narrow the gap, but the parity row omits the cost of that store and screens less on AWS than on Google.
- **Confidence:** medium. Whether AgentCore bills runtime memory over idle session time is an ESTIMATE.
- **Google must raise its default quotas before launch** (90 Agent Runtime queries a minute; see above). AWS's defaults cover the load.
- **AWS leads on payments readiness.**
- **What would narrow or flip it:**
  - AgentCore memory confirmed as active-only billing (1.60x), plus a self-built memory store and input-only screening.
  - An AWS-only discount on cloud spend of 44% (37% if memory is billed on active time only).
  - Google's endpoint getting no cache hits narrows it to 1.40x at most; it does not flip it.

## W6. Regulated enterprise running governed AI workflows (Japan base case)

### Scenario

- A Japanese financial institution processes 400,000 case files a month.
- **Per case:** 40,000 input tokens (25% cache hits, 5% writes) and 3,000 output tokens. Each case makes 30 policy-checked tool calls and screens 30,000 document tokens.
- **Residency:** data and inference must stay in Japan.
- **Rework:** straight-through processing (STP) is 80%. Each non-STP case costs $15 of human rework (ASSUMPTION; [INPUT: operations cost]).

### Reference architectures

| Layer | AWS | Google |
|---|---|---|
| Model in Japan | Claude Opus 5.5 via the jp. geo profile (Tokyo and Osaka) at $4.40 / $22 (GA) [2][60] | No Claude in Japan on Vertex; in APAC only Singapore is committed. Compliant option: Gemini 3.8 Flash, covered for JP processing, on Single Zone Provisioned Throughput [62] |
| Runtime | AgentCore Runtime and Memory in Tokyo [63] | Agent Runtime; Tokyo availability not verified |
| Tool policy | AgentCore Policy, Cedar-based; third-party guardrail providers in preview [35] | Semantic governance (public preview) [6] |
| Deterministic checks | Guardrails Automated Reasoning checks [3]. Greenlight is in public preview; its only APAC Region is Sydney [33][70] | No deterministic equivalent identified in the research |
| Injection screening | GuardrailChecks prompt-attack check [3] | Model Armor (GA) [21] |
| Agent identity and audit | IAM agent identity and CloudTrail agent attribution (public preview) [34] | Agent Identity (stage not captured) and Cloud Audit Logs |

### Illustrative monthly cost (Japan)

| Line item | AWS price IDs | AWS cost | Google price ID or source | Google cost |
|---|---|---|---|---|
| Opus 5.5 tokens: 4.0B cache read, 0.8B write, 11.2B uncached, 1.2B output | PR-0295, PR-0299 (US geo cache prices applied; Tokyo cache SKUs not captured), PR-0419, PR-0421 | $80,960 | Not available in Japan | None |
| Gemini 3.8 Flash Single Zone PT: 9 GSUs x 730 hours at $4.07 | None | None | DER-GSU-1M-NG, from PR-G-033 + 10% | $26,730 |
| Runtime: 8,000 vCPU-hours, 80,000 GB-hours | PR-1276, PR-1277 (us-east-1 rates) | $1,472 | PR-1317, PR-1320 | $1,400 |
| Policy: 12M authorizations plus 4.8M text units of Automated Reasoning, vs semantic governance | PR-1300, PR-1259 | $1,116 | PR-1326 | $68 |
| Injection screening: 48M text units vs 13.2B tokens | PR-1261 | $3,840 | PR-1475 | $1,320 |
| Cloud and AI subtotal | | $87,388 | | $29,518 |
| Human rework, 80,000 cases | ASSUMPTION | $1,200,000 | ASSUMPTION | $1,200,000 |
| **Total** | | **$1,287,388** | | **$1,229,518** |

The Bedrock text-unit lines (Automated Reasoning and injection screening) convert tokens at the English rate of 4 characters per token. Japanese text has fewer characters per token, so both lines are an upper bound for AWS. At 1 character per token, AWS's cloud and AI cost falls by about $3,500 a month to $83,896, and the cost per STP case to $4.01 (ESTIMATE) [INPUT: measured characters per token for the customer's Japanese documents].

### Cost per successful outcome

- **Outcome:** a case processed straight through.
- **Result at equal STP:** $4.02 on AWS vs $3.84 on Google per STP case (AWS 1.05x).
  - Cloud and AI alone: $0.27 vs $0.09 (2.96x).
- **Break-even.** Google stays cheaper only if Gemini 3.8 Flash's STP is within 0.96 points of Opus 5.5's.
  - The research holds no independent STP or AA index figure for Gemini 3.8 Flash.
  - This is a different model, so the equal-STP base case is an accounting device, not a quality claim.
- **Sensitivity on the unverified GSU inputs:**
  - At 1,000 tokens a second per GSU (18 GSUs), Google's total is $1,256,248.
  - With a Single Zone price factor of 1.5, it is $1,242,883.
  - Both stay below AWS.
- **First Google workload in an AWS-primary estate.** The rows above treat both clouds as already onboarded. For an AWS-primary bank, the Google side also carries a one-time onboarding cost (vendor risk assessment, contract, landing zone, identity federation, private connectivity, key management, log export, training), the run cost of a second landing zone and governance plane, and added weeks for procurement and third-party-risk onboarding. The workbook (W6 rows 82–84) holds these as [INPUT] cells: [INPUT: one-time onboarding cost; monthly run cost; median weeks from first engagement to production approval in AWS-primary regulated accounts]. Until they are filled, this comparison understates Google's cost and time.

**US variant (same model, residency in the US).**

| Line | AWS | Google | AWS / Google |
|---|---|---|---|
| Opus 5.5 tokens: Bedrock US geo on-demand vs Vertex US multi-region batch (PR-0799, PR-0796, PR-0797) | $80,960 | $40,040 | 2.02x |
| Cloud and AI, monthly | $87,388 | $42,828 | 2.04x |
| Total including rework | $1,287,388 | $1,242,828 | 1.04x |
| Cost per STP case | $4.02 | $3.88 | 1.04x |
| Interactive only (no batch), cloud and AI | $87,388 | $83,748 | 1.04x |

**Australia.** The same fit logic applies. Bedrock has au. geo profiles for Opus 5.5 and Sonnet 5.5, routing between Sydney and Melbourne [60][61]. Vertex has no Claude processing commitment in Australia [62].

### Time to production

- **AWS:** about 20 weeks.
- **Google:** about 26 weeks. Google adds a Provisioned Throughput purchase, validation of a different model against the regulator's model-risk process, confirmation of runtime availability in Tokyo, and a governance layer still in preview (ESTIMATE).

### Operational complexity

- **AWS:** 6 services, 4 boundaries, 14 configuration steps, 2 preview dependencies (agent identity, CloudTrail attribution). Both are optional; IAM roles provide a GA path.
- **Google:** 7 services, 5 boundaries, 15 configuration steps, 3 preview or unverified dependencies: semantic governance, Tokyo runtime and Flash GSU throughput.

### Intelligence, reliability and scalability

- **Bedrock capacity.** In-Region Opus 5.5 is capped at 15M TPM and not adjustable [17]. This load averages about 0.4M TPM, so the cap is not binding (ESTIMATE).
- **Google capacity.** Provisioned Throughput reserves capacity, which is a real reliability plus over Standard PayGo [20]. The customer pays for it whether or not it is used.
- **Deterministic rules in Tokyo.** Greenlight is not in Tokyo, so deterministic rule compilation in Japan relies on Automated Reasoning checks today.

### Lock-in

- **AWS:** Cedar policies and Automated Reasoning policies are AWS-specific. Claude is portable in general but not to Google inside Japan.
- **Google:** Provisioned Throughput terms and a Gemini-specific validation set create lock-in on Google.

### Verdict

- **AWS wins decisively on fit** when the workload needs a frontier model processed in Japan. Bedrock is the only option of the two.
- **Confidence:** medium.
- **Eligibility comes before cost.** FSA supervision and FISC security guidelines govern how Japanese financial institutions use cloud and outsourced AI. This study did not research them, or either provider's coverage of its newest AI services (research gap).
- **On cost alone,** Google's compliant option is 5% cheaper per STP case only if Flash matches Opus's STP within one point. That margin is thin and unverifiable today. Bedrock's Japanese text units are an upper bound, and the first-workload costs on Google's side are not yet in the model.
- **In the US with batch-eligible work,** Google halves token cost: 2.04x on cloud cost, 1.04x in total. An AWS-only discount of 51% on cloud spend erases it.
- **What would flip it:**
  - Vertex committing Claude processing in Japan.
  - Bedrock adding batch for Claude 5.5 models.

## W7. Large-scale training and fine-tuning

### Scenario

- **Part A: one continued pre-training run.**
  - 55B active parameters on 2T tokens: 6 x 55B x 2T = 6.6e23 FLOPs.
  - 35% MFU assumed on both chips (ESTIMATE; no like-for-like independent data).
  - Trainium3 peaks at 2.52 PFLOPS FP8 [48] and Ironwood at 4.614 PFLOPS FP8 [49].
- **Part B: monthly fine-tuning bursts** on four 8x H100 nodes for 72 hours each, covering 12 jobs.

### Reference architectures

| Layer | AWS | Google |
|---|---|---|
| Accelerator | Trn3 UltraServer through EC2 Capacity Blocks, us-east-2 and the South Bend Local Zone, $4.47 per chip-hour [12] | Ironwood (TPU7x), us-central1, DWS Calendar mode at $8.40 per chip-hour [13]; slices above 2,048 chips via the account team [49]. GA on 2026-03-31 per Google's TPU release notes [51]; the 2025-11-06 announcement said "generally available in the coming weeks" [50] |
| Software | Neuron SDK 2.34. The TorchNeuron native PyTorch backend is still Beta; JAX NeuronX [54] | JAX and Pathways. PyTorch/XLA deprecated and replaced by TorchTPU; GA status not stated [55] |
| Orchestration | SageMaker HyperPod or EKS | GKE or Vertex training |
| Fine-tuning GPUs | p5.48xlarge on-demand or Capacity Blocks [11][12] | a3-megagpu-8g on-demand or DWS Flex-start [14] |

### Illustrative cost

| Line item | AWS price ID | AWS cost | Google price ID | Google cost |
|---|---|---|---|---|
| Part A: 207,861 Trn3 chip-hours vs 113,526 Ironwood chip-hours | DER-TRN3-CHIP (PR-1417 / 64) | $929,138 | PR-1421 | $953,619 |
| Part B, monthly: 288 node-hours on-demand | PR-1402 ($55.04) | $15,852 | PR-1440 ($93.40) | $26,899 |

### Cost per successful outcome

- **Part A.** The outcome is a run that completes and meets its eval target, with an 85% success rate on both (ESTIMATE).
  - $1.09M on AWS vs $1.12M on Google per successful run (AWS 0.97x).
  - Break-even: Trainium3 needs 34.1% MFU to match Ironwood DWS Calendar at 35%.
  - Per FP8 petaflop-hour on reserved windows the prices are at parity: Trainium3 Capacity Blocks $1.77, Ironwood DWS Calendar $1.82 (ESTIMATE: $8.40 ÷ 4.614).
  - A BF16 case cannot be built: Trainium3's dense BF16 peak is a research gap (Ironwood's is 2.307 PF).
- **Part B.** The outcome is a fine-tuning job meeting its target, with an 85% success rate on both.
  - $1,554 on AWS vs $2,637 on Google per successful job. Google costs 1.70x.

| Sensitivity | AWS | Google | AWS / Google |
|---|---|---|---|
| Part A: Ironwood DWS Flex-start ($6.00, PR-1420); queued start, no Trainium3 equivalent | $929,138 | $681,157 | 1.36x |
| Part A: Ironwood 1-year commitment ($8.40, PR-1422) | $929,138 | $953,619 | 0.97x |
| Part A: Ironwood 3-year commitment ($5.40, PR-1423); needs continuous use; no published AWS counterpart | $929,138 | $613,041 | 1.52x |
| Part A: Ironwood on-demand ($12.00, PR-1419) | $929,138 | $1,362,313 | 0.68x |
| Part A: Trainium2 Capacity Block at the independent 30.5% MFU (DER-TRN2-CHIP) | $1,033,441 | $953,619 | 1.08x |
| Part B: p5 Capacity Block (PR-1411) vs a3-mega DWS Flex-start (PR-GC-017-FLEX, $40.32); not like-for-like, Flex-start queues | $13,754 | $11,612 | 1.18x |
| Part B: p5 Capacity Block vs a3-mega DWS Calendar (guaranteed start on both) at $44.00 per VM-hour | $13,754 | $12,672 | 1.09x |
| Part B: same, at $64.21 per VM-hour | $13,754 | $18,492 | 0.74x |

- To match Ironwood's 3-year commitment, Trainium3 would need 53.0% MFU. That commitment needs continuous use: this run's chip-hours equal about 4.3 chips for three years. AWS publishes no Trainium Savings Plan or reserved rate.
- The a3-mega DWS Calendar price was not captured cleanly. The research row is misaligned, and the price record confirms only on-demand, Flex-start ($40.32) and 3-year ($40.65) [14]. Re-capture before use.

### Time to production

- **Part A, AWS:** about 8 weeks for a team moving from GPUs to Neuron. TorchNeuron is still Beta, and SemiAnalysis saw first-step compiles take 30 to 55 times the step time [53][54].
- **Part A, Google:** about 6 weeks on JAX.
- **Already on the target stack:** 0 to 2 weeks on either.
- **Part B:** about 1 week on both (ESTIMATE).

### Operational complexity

- **Part A, AWS:** 5 services, 2 boundaries, 10 configuration steps, 1 preview-grade dependency (TorchNeuron, if using PyTorch).
- **Part A, Google:** 4 services, 2 boundaries, 9 configuration steps, 1 (TorchTPU, if using PyTorch).
- **Part B:** 2 services, 1 boundary and 4 steps on each side.

### Intelligence, reliability and scalability

- **Independent MFU evidence:**
  - SemiAnalysis measured Trainium2 at 30.5% MFU compiled and 23.9% eager on 16 chips (INDEPENDENT, M) [53].
  - It saw Trainium3 MXFP8 throttle on power in an inference study (INDEPENDENT, M) [52]. That is not a training MFU.
  - There is no independent Ironwood training MFU either.
- **Scale:**
  - Ironwood pods reach 9,216 chips [49]. A Trn3 UltraServer reaches 144 chips [48]. For large dense training the larger domain is a structural advantage for Google.
- **Availability, on the same test for both:**
  - Trn3 Capacity Blocks are sold in two locations only, us-east-2 and South Bend [12].
  - Ironwood's documented zones are in us-central1 only, and slices above 2,048 chips go through the account team [49].
  - Both managements say capacity is constrained. A listing is not obtainable capacity on either cloud.
- **Benchmark coverage.** Only Google has an MLPerf result for its current chip. In MLPerf Training v6.1 (2026-11-16), Ironwood trained DeepSeek-V3 671B on 8,192 chips in 1.70 minutes, about the same accelerator-hours as NVIDIA's 10,240 GB300 GPUs in 1.38 minutes (FACT, H for the times; ESTIMATE, M for the ratio) [74]. AWS has never submitted Trainium, and no Ironwood MLPerf Inference result exists (FACT, H) [73]. Both vendors took part in the SemiAnalysis studies of their chips.
- **Trainium vs GPUs.** AWS claims more than 2x the tokens per dollar of GB300 (AWS-CLAIM). SemiAnalysis broadly supports this on one inference model, with AWS engineering support (INDEPENDENT, M) [52]. That is a GPU comparison. Against TPUs at list price, the economics are close.

### Lock-in

- **High on both.** Neuron kernels (NKI) are AWS-only; Pallas kernels are TPU-only.
- **JAX code** moves between TPU and GPU more easily than Neuron code moves anywhere.

### Verdict

- **Part A is too close to call on public evidence.** At equal 35% FP8 MFU, AWS is 2.6% lower. Trainium3 loses if its MFU falls below 34.1%. The only independent Trainium training MFU is 30.5% in BF16 on 16 Trn2 chips, and Trn3 MXFP8 throttles on power. There is no independent Ironwood training MFU either. Insufficient evidence, leaning Google on software maturity (ESTIMATE, L–M).
  - Google is cheaper if start times can float (Flex-start) or if the customer will use the chips continuously for three years; the 3-year comparison has no published AWS counterpart.
- **Part B is a decisive AWS win on-demand:** p5 list is 41% below a3-mega.
  - With a guaranteed start on both sides (p5 Capacity Blocks against a3-mega DWS Calendar), the result depends on a Calendar price the research did not capture cleanly: AWS 1.09x at $44.00, Google 1.34x at $64.21. Re-capture before use. Flex-start is a queued start and is not comparable with Capacity Blocks.
- **Trainium's decisive economics are against GPUs, not against TPUs at list price.**

## W8. Activating an existing data estate through agents

### Scenario

- **Estate:** a 2 PB lake on S3 with Redshift and a Glue catalog.
- **Users:** 5,000 analysts ask 120 natural-language questions each a month: 600,000 questions, on Sonnet 5.5 on both clouds.
- **Per question:** 30,000 input tokens (50% cache hits, 5% writes), 2,000 output tokens, and 3 SQL queries scanning 2 GB each.
- **Google option B (base):** replicate a 200 TB working set into BigQuery, sync 20 TB a month, and staff 0.5 FTE for the pipeline and dual governance.
- **Google option A:** query in place.

### Reference architectures

| Layer | AWS | Google |
|---|---|---|
| Model | Bedrock Claude Sonnet 5.5 | Vertex Claude Sonnet 5.5 |
| Semantic layer | AWS Context (GA, free graph creation) [42]; Glue Data Catalog semantic search [45] | Knowledge Catalog (live); BigQuery AI index (preview) [29] |
| Query engine | Athena and Redshift. Athena on DuckDB is in preview and optional [46] | BigQuery on replicated tables (option B), or cross-cloud connections to S3 (option A, GA 2026-11-25) [29] |
| Governance | Lake Formation and IAM: one plane | BigQuery IAM plus AWS IAM roles on the source: two planes |
| Network | In-Region | AWS Interconnect multicloud, with Google already supported (pricing not captured) [47], or internet egress |
| Runtime | AgentCore Runtime | Agent Runtime |

### Illustrative monthly cost

| Line item | AWS price ID or source | AWS cost | Google price ID or source | Google cost |
|---|---|---|---|---|
| Sonnet 5.5 tokens: 9.0B cache read, 0.9B write, 8.1B uncached, 1.2B output | PR-0370, PR-0374, PR-0376, PR-0378 | $31,350 | PR-0690, PR-0691, PR-0686, PR-0687 | $31,350 |
| Query scan, 3,600 TB | ASSUMPTION ($6 per TB) | $21,600 | ASSUMPTION ($6 per TB) | $21,600 |
| Runtime | PR-1276, PR-1277 | $915 | PR-1317, PR-1320 | $870 |
| Sync egress, 20 TB | None | $0 | PR-1442 (first-tier rate) | $1,800 |
| BigQuery storage, 200 TB | None | $0 | ASSUMPTION ($20 per TB-month) | $4,000 |
| Replication and dual governance, 0.5 FTE | None | $0 | ASSUMPTION | $10,000 |
| **Total** | | **$53,865** | | **$69,620** |

### Cost per successful outcome

- **Outcome:** an answer the analyst accepts. Acceptance is 75% on both (ESTIMATE; same model).
- **Result:** $0.120 on AWS vs $0.155 on Google per accepted answer. Google costs 1.29x.
  - Cloud and AI alone: $0.120 vs $0.132.

| Sensitivity (per accepted answer) | AWS | Google | Google / AWS |
|---|---|---|---|
| Base (option B) | $0.120 | $0.155 | 1.29x |
| Option A: query in place via cross-cloud connections, 0.25 FTE, no scanned data leaves AWS | $0.120 | $0.131 | 1.09x |
| Option A with cross-cloud transfer: 1% of scanned bytes leave AWS at $0.05 to $0.09 per GB | $0.120 | $0.135 to $0.138 | 1.13x to 1.15x |
| Option A with cross-cloud transfer: 10% of scanned bytes leave AWS at $0.05 to $0.09 per GB | $0.120 | $0.171 to $0.203 | 1.43x to 1.69x |
| Mirror case: estate in BigQuery, AWS replicates a working set | $0.154 | $0.120 | 0.78x |
| Upper bound if Google's endpoint gets no cache hits on Sonnet 5.5 | $0.120 | $0.192 | 1.60x |

- **Option A and egress.** BigQuery cross-cloud queries can move scanned data out of AWS, and AWS bills that egress. Google's release notes (2026-11-02) say Lakehouse cross-cloud caching "helps reduce cross-cloud egress costs" and is "disabled by default" [29]. The transfer rows use AWS internet egress rates (PR-1448 and PR-1442, first tier); they are an upper bound, because Interconnect prices were not captured (ESTIMATE) [INPUT: bytes egressed per cross-cloud query, and whether compute is pushed down into AWS]. "Inference is network-light" applies to model tokens, not to warehouse scans.
- The one-time initial replication egress for option B is up to $16,000. That is an upper bound, because the 10 to 150 TB tiers were not captured.
- **First Google workload in an AWS-primary estate.** As in W6, the workbook (W8 rows 73–75) adds [INPUT] cells for the one-time onboarding cost, the run cost of the second landing zone and the added weeks for procurement and third-party-risk onboarding. No values are invented.

### Time to production

- **AWS:** about 8 weeks.
- **Google option B:** about 16 weeks, covering the replication pipeline, a second governance plane and a security review of cross-cloud identity.
- **Google option A:** about 11 weeks (ESTIMATE).

### Operational complexity

- **AWS:** 6 services, 3 boundaries, 10 configuration steps, 0 preview dependencies.
- **Google option B:** 7 services, 5 boundaries, 16 configuration steps, 0 preview dependencies.
- **Where Google's extra work goes:** keeping two governance planes consistent, not adding capability.

### Intelligence, reliability and scalability

- **Model quality is identical:** the same model runs on both clouds.
- **Freshness.** Option B adds sync lag and a second failure domain.
- **Quotas.** The Sonnet 5.5 default of 6M TPM cross-Region covers an average of about 0.44M TPM [17].

### Lock-in

- **Data gravity is the lock-in in both directions.**
- **BigQuery cross-cloud connections** lower Google's cost of entry but keep governance split.

### Verdict

- **AWS wins decisively when the estate is on AWS:** Google costs 1.29x per accepted answer.
- **Beyond cost:** AWS has half the time to production and one governance plane.
- **Confidence:** medium.
- **What would narrow or flip it:**
  - Option A narrows the gap to 1.09x only if no scanned data leaves AWS. If 1% of scanned bytes cross clouds it is 1.13x to 1.15x; at 10% it is 1.43x to 1.69x (ESTIMATE, upper bound at AWS internet egress rates). AWS, not Google, sets that price.
  - The mirror case reverses it: AWS costs 1.29x when the estate is in BigQuery.
  - If Google's endpoint got no cache hits, AWS's lead would widen to 1.60x at most.

## Summary across the eight workloads

| Workload | Winner | Margin (cost per outcome) | AWS-only discount on cloud spend that erases Google's lead | Confidence | Key swing assumption |
|---|---|---|---|---|---|
| W1 Startup inference | Google | AWS costs 1.39x | 28% (9% without batch) | H on prices, M on volumes | Batch share: 1.10x with none. Upper bound if Google gets no cache hits: 1.11x. Needing GPT-6.2 models flips it to AWS |
| W2 Coding agents (same model) | Draw | 1.00x total, 1.01x cloud | 0.6% | H | Merge rate per model. AA's measured Opus ratio makes AWS 14% cheaper on cloud cost |
| W3 Knowledge workers | AWS, narrow | Google costs 1.31x | None needed | L | Agent-hours (break-even 11.2 per user). Unverified Plus price. A Workspace estate favors Google |
| W4 Contact center | Draw | 1.00x | 2.7% | L | Containment ($199,000 a month per point). Google CX price range: 0.62x to 1.33x of AWS platform cost |
| W5 Agentic commerce | Google | AWS costs 1.6x to 1.8x | 44% (37% on active-time memory) | M | AgentCore memory metering (ESTIMATE). The 1.01x parity row is not like-for-like. Google must raise Agent Runtime quotas. AWS leads on payments |
| W6 Regulated, Japan | AWS, on fit | Google 5% cheaper only if Flash STP is within 1.0 point of Opus | 66% at equal STP | M | Frontier model required in Japan. FSA and FISC not researched. Unverified GSU throughput. Bedrock text units are an upper bound |
| W6 Regulated, US variant | Google | AWS costs 1.04x total, 2.04x cloud | 51% (4% without batch) | H on prices | Batch eligibility. Bedrock adding Claude 5.5 batch |
| W7A Pre-training | Too close to call | AWS 0.97x at equal MFU | None needed | L–M | MFU (break-even 34.1%; no independent training MFU for either chip). Reserved windows at price parity. Google is cheaper on Flex-start or a 3-year commitment, which has no published AWS counterpart |
| W7B Fine-tuning | AWS | Google costs 1.70x on demand | None needed | H | Reserved-window comparison unresolved: Calendar price not captured cleanly (AWS 1.09x or Google 1.34x) |
| W8 Data estate on AWS | AWS | Google costs 1.29x | None needed | M | Where the data lives. Option A is 1.09x only with no egress; 1.13x to 1.69x at 1% to 10% egressed. The mirror case reverses it |

The discount column applies to AWS cloud and AI spend, because a cloud discount cannot reduce review, agent or rework time. It is the gap divided by AWS's cloud and AI cost (1 − 1/ratio where the ratio is cloud only). Margins and weeks exclude procurement and third-party-risk onboarding.

**Reading across.**

- **Google's cost wins** come from pricing structure: Claude batch, per-token safety metering and active-time agent metering.
- **AWS's wins** come from fit: in-country frontier Claude, on-demand GPU list price, data gravity and model breadth.
- **Google's same-model cost edges are exposed in two ways.** AA's unexplained provider gap (INDEPENDENT, M) could narrow them; the upper bound, no cache hits on Google, leaves W1 at 1.11x and W5 at 1.40x. Commitment drawdown on AWS could erase them in AWS-primary accounts. [INPUT: Vertex Claude cache-hit telemetry from production accounts] and [INPUT: commitment terms in target accounts] would settle both.

## Service fragmentation (input to hypothesis E)

| Workload | AWS services | Google services | AWS boundaries | Google boundaries | AWS config steps | Google config steps | AWS preview or unverified | Google preview or unverified |
|---|---|---|---|---|---|---|---|---|
| W1 Startup inference | 5 | 6 | 2 | 3 | 7 | 8 | 0 | 0 |
| W2 Coding agents | 7 | 7 | 5 | 5 | 12 | 12 | 2 | 1 |
| W3 Knowledge workers | 2 | 2 | 3 | 3 | 7 | 7 | 0 | 1 |
| W4 Contact center | 3 | 5 | 3 | 4 | 10 | 12 | 0 | 2 |
| W5 Agentic commerce | 7 | 6 | 5 | 5 | 13 | 13 | 0 | 1 |
| W6 Regulated (Japan) | 6 | 7 | 4 | 5 | 14 | 15 | 2 | 3 |
| W7A Pre-training | 5 | 4 | 2 | 2 | 10 | 9 | 1 | 1 |
| W7B Fine-tuning | 2 | 2 | 1 | 1 | 4 | 4 | 0 | 0 |
| W8 Data estate on AWS | 6 | 7 | 3 | 5 | 10 | 16 | 0 | 0 |
| **Total** | **43** | **46** | **28** | **33** | **87** | **96** | **5** | **9** |

All counts are ESTIMATE, using the counting method above.

- **The counts are close.** Over this sample, Google uses 7% more services and 18% more security boundaries.
- **Google's extras appear where it bridges a gap:**
  - A batch bucket (W1).
  - A telephony partner (W4).
  - Provisioned Throughput in Japan (W6).
  - Replication (W8).
- **AWS's extras appear where it sells a managed piece:** Payments (W5) and the Neuron stack (W7A).
- **Fewer is not better.**
  - Google's extra W1 service buys a 50% batch discount.
  - AWS's extra W5 service removes payment-provider integration work.
  - Claude Managed Agents would cut AWS's W2 stack to about 4 services, but it is in preview and ties the harness to Anthropic.
- **Preview exposure differs in kind.** AWS's preview dependencies are mostly optional identity and connector features with GA fallbacks. Google's sit on the critical path in W4 and W6: CX status and price, Tokyo runtime, and semantic governance.
- **For hypothesis E** (HYPOTHESIS, M): this sample does not show either cloud as materially more fragmented. Differences come from capability gaps, not from service granularity.

## Prices and inputs that had to be assumed

Everything here is an ASSUMPTION or ESTIMATE, not a verified price. Each has its own cell on the workbook's Assumptions sheet.

1. **Gemini Enterprise Plus seat:** base $45 a month, range $30 to $60. Only "Standard/Plus starting at $30" is verified [28].
2. **Gemini Enterprise usage beyond pooled seat credits:** base $0 per user a month, range $0 to $15. Not captured.
3. **Google CX platform charge per voice minute:** base $0.0275, range $0.015 to $0.040. Not captured.
4. **Google CX platform charge per chat message:** base $0.006, range $0.002 to $0.010. Not captured.
5. **Gemini 3.8 Live cost per conversation hour:** $0.84, measured on AA's benchmark [58]. This is not a list price. A list-price build needs the turn structure, because context is re-billed each turn [5].
6. **Gemini 3.8 Flash throughput per GSU:** base 2,000 tokens a second, range 1,000 to 4,000. The verified reference points are Gemini 4 Neon at 345 and Hydrogen at 685.
7. **Provisioned Throughput output-token burndown multiplier:** base 6, range 4 to 9.
8. **Single Zone Provisioned Throughput price factor vs a non-global GSU:** base 1.0, range 1.0 to 1.5.
9. **Vertex Provisioned Throughput for Claude:** not captured. Not used; Claude on Vertex is modeled pay-as-you-go.
10. **Workspace seats:** not captured. Not used; the W3 base estate is Microsoft 365.
11. **Athena and BigQuery scan price:** base $6 per TB, range $5 to $7, set equal on both sides.
12. **BigQuery storage:** base $20 per TB-month, range $10 to $25.
13. **S3 Vectors query-processing tiers:** a blended factor of 0.5 on the tier-1 price, range 0.1 to 1.0. Tier breakpoints were not captured.
14. **AgentCore runtime memory metering:** billed over session wall time (ESTIMATE, M). The research states only "active CPU only".
15. **Bedrock Reserved unit:** read as per 1K TPM-hour (ESTIMATE, M). The price list label is "per 1M TPM-hour".
16. **Tokyo prices:**
    - Bedrock Opus 5.5 cache prices in Tokyo: the US geo prices are applied (ESTIMATE, H). Tokyo input and output match US geo exactly.
    - AgentCore Runtime in Tokyo: the us-east-1 rate is applied.
17. **AWS egress between 10 and 150 TB:** the first-tier rate is applied, which makes it an upper bound.
18. **AWS Interconnect multicloud and BigQuery cross-cloud query pricing:** not captured. Cross-cloud query is priced as an on-demand scan. The share of scanned bytes that leave AWS in option A is an input: base 1%, range 0% to 10%, priced at AWS internet egress of $0.05 to $0.09 per GB (upper bound).
19. **Telephony on both sides and payment-provider fees:** excluded.
20. **Claude Managed Agents on Bedrock:** $0 during preview (FACT) [31]. The GA price is unknown.
21. **Human-effort inputs** [INPUT: customer data]:
    - Developer time: $100 an hour, range $60 to $150.
    - Contact-center agent time: $1.00 a minute, range $0.60 to $1.50.
    - Escalated chat: $3.00, range $1.50 to $6.00.
    - Case rework: $15, range $5 to $40.
    - Data engineering: $20,000 per FTE-month, range $15,000 to $30,000.
22. **AWS Activate credits:** not captured. Google's up to $350,000 is FACT [30].
23. **Claude-on-Vertex quotas:** not captured. The Bedrock SLA is now captured (99.9% monthly uptime per Region) [71].
24. **AA provider gap:** modeled as zero Google cache hits, the upper bound if the gap comes from cache handling. Cache reads and writes are then billed at the uncached input price.
25. **Japanese characters per token (W6):** base 4 (the English rate), low 1. The low end is a reviewer estimate, not a measurement.
26. **a3-megagpu-8g DWS Calendar price:** $44.00 or $64.21 per VM-hour. The research row is misaligned; re-capture before use.
27. **First Google workload in an AWS-primary estate (W6, W8):** onboarding cost, run cost and added weeks are [INPUT] cells, left blank on purpose.

## Sources

1. Pricing — Claude API Docs — Anthropic, 2026-12-05. https://platform.claude.com/docs/en/about-claude/pricing
2. AWS Price List API, offer AmazonBedrockFoundationModels — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/region_index.json
3. AWS Price List API, offers AmazonBedrock and AmazonBedrockService — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrock/current/region_index.json
4. Partner model pricing (Claude and open models on Vertex / Agent Platform) — Google Cloud, 2026-12-05. https://cloud.google.com/model-garden/partner-models/pricing
5. Agent Platform pricing: Gemini and Google models — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/pricing
6. Gemini Enterprise Agent Platform pricing — Google Cloud, 2026-12-05. https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
7. AWS Price List API, offer AmazonBedrockAgentCore — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockAgentCore/current/region_index.json
8. Amazon Quick Suite pricing — AWS, 2026-12-05. https://aws.amazon.com/quick/pricing/
9. Amazon Connect pricing — AWS, 2026-12-05. https://aws.amazon.com/connect/pricing/
10. AWS Price List API, offers AmazonS3 (S3 Vectors), AmazonES (OpenSearch Serverless), AmazonKendra — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/index.json
11. EC2 on-demand pricing JSON (publication 2026-12-03) — AWS, 2026-12-03. https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia)/Linux/index.json
12. Amazon EC2 Capacity Blocks for ML pricing — AWS, 2026-12-05. https://aws.amazon.com/ec2/capacityblocks/pricing/
13. Cloud TPU pricing — Google Cloud, 2026-12-05. https://cloud.google.com/tpu/pricing
14. Accelerator-optimized VM pricing — Google Cloud, 2026-12-05. https://cloud.google.com/products/compute/pricing/accelerator-optimized
15. AWS Price List API, offer AWSDataTransfer — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/region_index.json
16. VPC network pricing — Google Cloud, 2026-12-05. https://cloud.google.com/vpc/network-pricing
17. Amazon Bedrock endpoints and quotas — AWS, 2026-12-05. https://docs.aws.amazon.com/general/latest/gr/bedrock.html
18. Quotas for Amazon Bedrock AgentCore — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/bedrock-agentcore-limits.html
19. Generative AI on Agent Platform quotas and system limits — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/docs/quotas
20. Standard PayGo — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota
21. Security Command Center pricing (Model Armor section) — Google Cloud, 2026-12-05. https://cloud.google.com/security-command-center/pricing
22. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
23. Agent quotas — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas
24. Gemini Enterprise Agent Platform release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
25. Next '26 day 1 recap — Google Cloud, 2026-04-23. https://cloud.google.com/blog/topics/google-cloud-next/next26-day-1-recap
26. Gemini Enterprise editions — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/enterprise/docs/editions
27. Gemini Code Assist sunset — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
28. Google Antigravity — Pricing — Google, 2026-12-05. https://antigravity.google/pricing
29. BigQuery release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/bigquery/docs/release-notes
30. Google for Startups Cloud Program — AI — Google Cloud, 2026-12-05. https://cloud.google.com/startup/ai
31. Claude Managed Agents for Amazon Bedrock now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
32. Amazon Bedrock Gateway and smart routing are now available in gated preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
33. AWS Greenlight lets organizations trust AI agents with their most complex work — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents
34. AWS IAM agent and workload identity (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/
35. Release notes for Amazon Bedrock AgentCore — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html
36. Amazon Bedrock AgentCore payments supports agentic e-commerce — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/
37. Simplified external tool integration for AgentCore harness (public preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-connections-preview/
38. Shared Kiro Crew — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/kiro-crew-shared-ai-agent-enterprise
39. AWS Quick's new AI-native productivity tools transform how work gets done — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work
40. Quick Docs (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-docs-preview/
41. Amazon Connect Customer new agentic AI capabilities — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/amazon-connect-new-agentic-ai-capabilities
42. AWS Context now generally available with free graph creation — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation
43. OpenAI GPT-6.2 Astra and GPT-6.2 Sol are now generally available on Amazon Bedrock — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/openai-gpt-6-2-astra-sol-amazon-bedrock/
44. Amazon S3 Vectors now supports hybrid search — AWS What's New, 2026-11-16. https://aws.amazon.com/about-aws/whats-new/2026/11/s3-vectors-hybrid-search/
45. AWS Glue Data Catalog now supports automatic metadata ingestion, annotation, and semantic search — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-semantic-search/
46. Amazon Athena powered by DuckDB, now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb
47. AWS announces general availability of AWS Interconnect - multicloud connectivity with Microsoft Azure — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-announces-AWS-interconnect-multicloud-azure-ga/
48. Amazon EC2 Trn3 UltraServers — AWS, 2026-12-05. https://aws.amazon.com/ec2/instance-types/trn3/
49. TPU7x (Ironwood) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/tpu/docs/tpu7x
50. Announcing Ironwood TPUs General Availability and new Axion VMs — Google Cloud blog, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
51. Cloud TPU release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/tpu/docs/release-notes
52. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
53. Amazon's Trainium Takes a Strike at the Training King — SemiAnalysis, 2026-10-23. https://newsletter.semianalysis.com/p/amazons-trainium-takes-a-strike-at
54. AWS Neuron SDK release notes (2.34.0) — AWS, 2026-11-30. https://awsdocs-neuron.readthedocs-hosted.com/en/latest/release-notes/index.html
55. Run a calculation on a Cloud TPU VM using PyTorch (PyTorch/XLA deprecation notice) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/tpu/docs/run-calculation-pytorch
56. LLM Leaderboard (Intelligence Index v5.0.2, cost and time per task) — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/leaderboards/models
57. Amazon Ergo model page — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/models/amazon-ergo
58. Speech to Speech leaderboard — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/speech-to-speech
59. Introducing Amazon Ergo — About Amazon, 2026-12-01. https://www.aboutamazon.com/amazon-ergo
60. Claude Opus 5.5 model card, Amazon Bedrock User Guide — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html
61. Claude Sonnet 5.5 model card, Amazon Bedrock User Guide — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-5.html
62. Data residency (Where your data lives and is processed) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
63. Amazon Bedrock AgentCore supported Regions — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html
64. Google Vertex not suitable for small production workloads in practice? Error 429 — Google Developer forums, 2026-02-19. https://discuss.google.dev/t/google-vertex-not-suitable-for-small-production-workloads-in-practice-error-429-resources-exhausted/332643
65. Gemini 4 Neon — Google Cloud, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
66. Kiro pricing — AWS, 2026-11-19. https://kiro.dev/pricing/
67. Claude Opus 5.5 – providers — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/models/claude-opus-5-5/providers
68. Claude Sonnet 5.5 – providers — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
69. Agent Payments Protocol — AP2, 2026-12-05. https://ap2-protocol.org/
70. AWS What's New feed (Greenlight, Ops Agent, Ergo, Quick Docs, Connect) — AWS, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/recent/feed/
71. Amazon Bedrock Service Level Agreement — AWS, 2023-10-04 (fetched 2026-12-05). https://aws.amazon.com/bedrock/sla/
72. Amazon Ergo 1.0 Review: Benchmarks, Pricing and Our Tests vs Claude Opus 5.5 — AI/ML API blog, 2026-12-01 (updated 2026-12-03). https://aimlapi.com/blog/amazon-ergo-review
73. MLCommons result repositories (training v5.0 to v6.0, inference v5.0 to v6.0) — MLCommons on GitHub, 2026-12-05 (accessed). https://github.com/mlcommons/inference_results_v6.0/tree/main/closed
74. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
