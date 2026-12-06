# Competitive rebuttal playbook

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## How to use this

This playbook answers the 16 AWS claims from re:Invent 2026 (2026-11-30 to 2026-12-04) that Google Cloud executives and account teams are most likely to hear. It draws on the capability matrix (`03-capability-matrix.md`), the gap register (`06-gap-register.md`), the delivery ledger (`04-promise-delivery-ledger.md`), the AWS strategy read (`11-aws-strategy.md`) and the workload cost model (`12-workload-architectures.md`). Where those documents find Google behind, this one says so.

The short version:

- Google has a strong answer to one claim (Ergo) and conditional answers to seven: Trainium economics, model choice, routing savings, agent governance, data, office work and sovereign AI. Each entry states its condition.
- Google has no good answer today to six claims: Trainium's role inside Bedrock, capacity and quota headroom, self-serve Vera Rubin, Claude Managed Agents, AI spend governance, and marketplace and forward-deployed engineering. Within the agent-governance claim, it also has no answer to Greenlight's provable policy.
- Adoption figures (R-15) and backlog (R-16) should not be argued with customers.
- The most useful single message is not about AWS. It is a measurement discipline: compare cost per resolved task on the customer's own workload, net of the discounts and commitment drawdown the customer actually holds on each cloud, for the models the customer will actually use. Every ratio quoted here is list against list; in AWS-primary accounts a commitment can erase a Google lead (see the outcome rule).

### Two versions

- **Internal leadership version.** For Google Cloud AI leadership, product management, pricing and competitive teams. It states where Google is behind, rates each rebuttal's strength and carries `[INPUT: …]` placeholders for Google-internal data that must be filled before the rebuttal is used in a deal review.
- **Customer-facing version.** For account teams to adapt. It turns 8 of the 16 claims into evaluation questions a customer can run. It uses only public evidence, has no internal data and no `[INPUT]` items, and states facts about AWS without commentary. Claims Google cannot answer with public proof are left out and listed in a separate section for the internal reader.
- **Trade-off.** The customer version is narrower than the internal one. Field teams lose talking points. In return, it should survive a bake-off or an analyst review, provided teams keep its stated conditions: the measured Claude cost-per-task gap (C-02), the metering assumptions behind agent costs (R-09), the absence of a Google deterministic policy engine (C-05) and AWS commitment drawdown (C-02).

### The outcome rule

Every rebuttal ends in a number the customer can measure on its own workload. A rebuttal that cannot be tied to one of the metrics below is not used.

| Metric | Definition | Where it is modeled |
|---|---|---|
| Cost per resolved task | All-in cost (tokens, safety checks, agent runtime and memory, data movement), net of the discounts and commitment drawdown the customer actually holds on each cloud, plus one-time onboarding and the run cost of any second governance plane, divided by tasks that pass the acceptance test. [INPUT: whether Bedrock third-party model spend is commitment-eligible and discount-eligible in target accounts] | `12-workload-architectures.md`, W1 to W8 (list against list; the summary table gives the AWS-only discount that erases each Google lead) |
| Time to production | Weeks from signed contract to first production traffic on the customer's workload. Procurement and third-party-risk onboarding come first and fall on the new vendor; measure them separately | `12-workload-architectures.md` |
| Quota headroom | Tokens per minute available on day one without a support ticket, plus the time to approve an increase | Vendor quota pages |
| 429 rate | Share of requests rejected for capacity at the customer's peak load | The customer's own load test |
| Residency | Whether inference is processed in the required country, at what price premium, for which models | Vendor residency pages |
| Accelerator cost per output | Cost per million tokens served at the customer's latency target, or per training run at measured utilization (MFU) | The customer's benchmark |
| Price stability | Number and size of list-price changes on the models used, over the past 12 months | Vendor price pages |

### Rebuttal strength

- **Strong.** Public evidence supports Google's position today. Usable with customers.
- **Conditional.** True for a defined set of customers or workloads. The condition is stated; outside it, do not use the rebuttal.
- **Weak.** An argument exists, but it invites a counter that Google loses.
- **None today.** Concede, redirect to a different outcome, or say nothing.

### Handling rules

- Fill every `[INPUT: …]` before the internal version is used in a deal review. Accountable functions are named where the owner is obvious; no individuals are named.
- Before any external use, strip the evidence labels, replace source numbers with links and re-check every price on the day. Prices here are list prices as of 2026-12-05.
- Never compare an AWS GA capability with a Google roadmap item. Do not cite TPU 8 performance until its GA is verified.
- Whenever Menlo Ventures data is cited, say Menlo is an Anthropic investor.
- Labels follow the study conventions: (FACT), (AWS-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE) and (HYPOTHESIS), with confidence H, M or L.

### Expiry and re-check dates

Several rebuttals compare a Google GA product with an AWS preview. Those rebuttals expire when AWS ships. Dates follow the delivery ledger, which uses AWS's median of 4.5 months from preview to GA (`04-promise-delivery-ledger.md`).

| Item | Re-check | What changes in this playbook |
|---|---|---|
| TPU 8t and 8i GA ("later this year") | 2026-12-31 | If not GA, R-01 drops every reference to TPU 8 and the internal record notes a missed Google date |
| Bedrock batch for Claude 5.5 models | Monthly | If Bedrock adds it, the batch advantage in R-05, R-07, C-02 and C-04 disappears |
| Ergo benchmarks and throughput | 2027-01-15, then 2027-03-05 | Measured throughput may converge on the claim; R-06 and C-03 must be re-measured |
| Gemini price changes | 2027-01-01 and 2027-01-12 | Gemini 3.6–3.8 Flash doubles; Gemini 4 cache writes start to be billed. Re-run every cost comparison |
| Quick Docs, Sheets and Slides | 2027-02-28 | GA with pricing weakens R-11 and C-07 |
| AWS Context regions and status | 2027-03-31 | APAC regions weaken R-10 |
| Greenlight, Bedrock Gateway, Claude Managed Agents, Ergo Turbo | 2027-04-15; escalate if no GA by 2027-06-01 | GA with prices turns R-07, R-08 and R-09 into GA-against-GA comparisons |
| AI Factories price, SLA and countries | 2027-06-30 | Published terms and a named production customer weaken R-12 and C-08 |

## Claim index

| ID | AWS claim | Where made | Google position (matrix) | Rebuttal strength | Customer version |
|---|---|---|---|---|---|
| R-01 | Trainium3 gives more than 2x the tokens per dollar of GB300; Trainium4 targets 10x Trainium3 | CEO keynote; About Amazon | Tokens per dollar at parity; scale-up domain structurally ahead for large dense training; reserved-window price at parity; next generation insufficient evidence | Conditional | C-01 |
| R-02 | Trainium serves the majority of Bedrock usage | CEO keynote | Insufficient evidence; customer-visible price at parity | None today | Omitted |
| R-03 | Capacity: power doubling by end-2027, 2M more GPUs, an AI chip every 14 seconds | Earnings calls; CEO keynote | Capacity insufficient evidence; quota headroom behind but recoverable | None today | Omitted |
| R-04 | P7 (Vera Rubin) GA on day one | What's New, 12-01 | Behind but recoverable | None today | Omitted |
| R-05 | Bedrock has the broadest model choice, including OpenAI and Anthropic | CEO keynote; About Amazon | OpenAI structurally disadvantaged; Claude catalog at parity; batch ahead | Conditional | C-02 |
| R-06 | Ergo is a fast, low-cost open-weight model; Turbo runs it at about 2,200 tokens per second | CEO keynote | First-party models structurally ahead; large open-weight model behind | Strong | C-03 |
| R-07 | Bedrock Gateway and smart routing cut costs 40–50% | CEO keynote; What's New | Batch ahead today; spend controls insufficient evidence | Conditional | C-04 |
| R-08 | Claude Managed Agents runs on Bedrock | What's New, 12-01 | Insufficient evidence | None today | Omitted |
| R-09 | AgentCore, IAM for agents, Greenlight and Continuum make AWS the most secure governed agent platform, reaching into other clouds | CEO keynote; What's New | Plumbing at parity; deterministic policy behind; guardrail price ahead | Conditional (none on provable policy) | C-05, narrowed |
| R-10 | AWS Context and DuckDB make AWS the data foundation for agents | Data & AI keynote | Warehouse AI and cross-cloud data ahead today; context layer insufficient evidence | Conditional | C-06 |
| R-11 | Quick, Quick Docs and Kiro bring AI to every worker and developer | Developer and CEO keynotes | Agent suite at parity; office suite structurally ahead; coding agent ahead today | Conditional | C-07, narrowed |
| R-12 | AI Factories bring Claude and OpenAI models on premises for sovereign AI | What's New, 12-02 | Ahead today, potentially temporary | Conditional | C-08 |
| R-13 | AWS gives the best control of AI spend | What's New, 12-01 | Spend controls insufficient evidence; price predictability behind but recoverable | None today | Omitted |
| R-14 | Marketplace and forward-deployed engineers get agents to production in 45–90 days | Partner keynote; What's New | Insufficient evidence | None today | Omitted |
| R-15 | More than 300,000 Bedrock customers, and other adoption figures | CEO keynote; About Amazon | Not comparable | Weak | Omitted |
| R-16 | AWS growth has re-accelerated, backed by a $578B backlog | Earnings | Backlog at parity | Internal context only | Omitted |

## Internal leadership version

Each entry follows the same seven parts. "Outcome to measure" is always the first line of the rebuttal.

### R-01 Trainium3 tokens per dollar, and Trainium4

**AWS's claim:**

- Trainium3 delivers more than 2x the tokens per dollar of NVIDIA GB300 on GLM-5.3 (AWS-CLAIM) [1][2].
- Trainium4 targets were raised to 10x the FP4 compute and 5x the memory bandwidth of Trainium3, with UltraServers in production in H2 2027 (AWS-CLAIM) [3].
- Amazon reports "over $225 billion in revenue commitments for Trainium" and calls Trainium3 "nearly fully subscribed" (AWS-CLAIM, M) [4].

**What is true:**

- SemiAnalysis found Trainium3 with vLLM beats GB300 on cost per token at total cost of ownership across most of the curve, with weaker time to first token. AWS engineers supported the study (INDEPENDENT, M) [5].
- Trainium3 is GA, in UltraServers of up to 144 chips (FACT) [6].
- List prices: Trainium3 $10.75 per chip-hour on demand and $4.47 in Capacity Blocks; Ironwood $12.00 on demand, $6.00 with DWS Flex-start, $8.40 on a 1-year and $5.40 on a 3-year commitment (FACT) [6][7][8].

**What is missing:**

- The benchmark is against GPUs, not TPUs. The study's cost model finds Trainium's decisive economics are against GPUs, not against TPUs at list price (ESTIMATE, `12-workload-architectures.md` W7).
- Only Google has an MLPerf result for its current chip. In MLPerf Training v6.1 (2026-11-16), Ironwood trained DeepSeek-V3 671B on 8,192 chips in 1.70 minutes, about the same accelerator-hours as NVIDIA's 10,240 GB300 GPUs in 1.38 minutes (FACT, H for the times; ESTIMATE, M for the ratio) [118]. AWS has never submitted Trainium, and no Ironwood MLPerf Inference result exists (FACT, H) [9]. Both vendors took part in the SemiAnalysis studies of their chips. Ironwood's training result is a proof point against an unbenchmarked Trainium3, not evidence of a lead over NVIDIA.
- Trainium4 is a relative target with no absolute specifications (FACT) [3].
- Access is narrow on both clouds. Trainium2 is rated LIMITED-AVAILABILITY and Trainium3 is "nearly fully subscribed" (`04-promise-delivery-ledger.md`) [4]. Ironwood's zones are in us-central1 only, slices above 2,048 chips go through the account team, and Google says it is "supply constrained" (FACT [12]; GOOGLE-CLAIM, H [29]). Both clouds have current-generation custom silicon GA in US regions only. Native PyTorch support on Neuron is still in beta (FACT) [10].

**Google's position:**

- Inference tokens per dollar: **At parity.** Evidence on both sides is vendor-assisted [5][11].
- Scale-up domain: **Structurally ahead for large dense training.** An Ironwood pod is 9,216 chips; a Trainium3 UltraServer is 144, and the Trainium4 target of about 1,152 still leaves an 8x gap (FACT for Ironwood and Trainium3; ESTIMATE for Trainium4) [12][6]. For mixture-of-experts serving the evidence is insufficient: per-chip bandwidth favors Trainium3 within 144 chips; beyond one rack, the larger TPU domain should favor Google.
- Price per FP8 petaflop-hour on reserved windows: Trainium3 Capacity Blocks $1.77, Ironwood DWS Calendar $1.82 (ESTIMATE: $8.40 ÷ 4.614). Ironwood is cheaper on a 3-year commitment ($1.17), for which AWS publishes no Trainium rate.
- Next generation: **Insufficient evidence.** TPU 8t and 8i were promised for "GA later this year" and are not on the price sheet as of 2026-12-05 (FACT) [13][8].
- Developer stack: **Ahead today, potentially temporary.** Google archived PyTorch/XLA on 2026-11-15 in favor of TorchTPU, which is its own migration cost (FACT) [14].

**Our rebuttal:**

- Outcome to measure: accelerator cost per million output tokens at the customer's latency target, including P95 time to first token; for training, cost per run at the customer's measured MFU.
- "2x GB300" is a GPU comparison. Against Ironwood on reserved windows, pre-training is too close to call on public evidence: AWS is 2.6% lower at equal 35% FP8 MFU, and Trainium3 loses below 34.1%. No independent training MFU exists for either current chip (ESTIMATE, L–M, `12-workload-architectures.md` W7A). Google is cheaper if start times can float (Flex-start) or if the customer will use the chips continuously for three years; the 3-year comparison has no published AWS counterpart.
- For interactive agents, ask for time to first token at P95. That is where the independent study found Trainium3 weaker [5].
- For large dense training, the size of the scale-up domain matters: 9,216 chips against 144.
- Ask both vendors for the chip-hours actually available to this customer, by region and start date.

**Proof required:**

- [INPUT: Ironwood cost per million tokens on GLM-5.3 at matched time to first token against Trainium3 and GB300, preferably measured by a third party; accountable function: Cloud TPU product management]
- [INPUT: Ironwood capacity available to customers without anchor-lab commitments, by region and quarter, and current lead time]
- [INPUT: TPU 8t and 8i GA date and zones that Cloud TPU product management can commit to publicly]
- The customer's own MFU on both platforms, from a paid proof of concept.

**When not to use this rebuttal:**

- The customer runs CUDA code and is comparing Trainium with GB300. Moving to TPUs carries a porting cost that the price comparison hides.
- The customer needs accelerators outside the US. Ironwood's public zones are in us-central1, with London listed on the price sheet only (FACT) [8].
- Never quote TPU 8 numbers until GA is verified.
- Latency-tolerant batch inference, where Trainium's cost advantage over GPUs is largest and the TPU comparison is untested.

### R-02 "Trainium serves the majority of Bedrock"

**AWS's claim:**

- Trainium "powers the majority of customer usage in Bedrock", and 80% of the Fortune 100 use Trainium-powered models through Bedrock (AWS-CLAIM, M) [2].
- Customers "saved over $2 billion in the third quarter alone" by using custom chips (AWS-CLAIM, M) [15].

**What is true:**

- Anthropic committed up to 5 GW of Trainium capacity and OpenAI about 2 GW (FACT) [16][17].
- 80–90% of Bedrock customers use Anthropic models (INDEPENDENT, M) [18]. If Claude is served largely on Trainium, the claim is plausible (HYPOTHESIS, M).

**What is missing:**

- No definition of "majority": tokens, requests or revenue.
- No customer-visible effect. Claude list prices are identical on Anthropic's API, Bedrock and Agent Platform (FACT) [19][20][21]. A customer cannot choose or see the chip under a Bedrock model call.
- The "$2 billion saved" is not itemized and has no stated baseline.

**Google's position:**

- **Insufficient evidence** on internal serving, and not a customer-facing capability.
- The outcome customers see, the list price of Claude, is **At parity**.
- Measured Claude cost per task: **Insufficient evidence until reproduced.** Artificial Analysis measured Google's Claude endpoint at 1.17x Bedrock's cost per task at Opus 5.5 Max ($11.79 against $10.04) and 1.62x at Sonnet 5.5 Max ($14.47 against $8.91), and at 2.7x other providers at Opus low effort ($2.64 against $0.98), in one five-day window. List prices, cache prices included, are identical on all three channels, so the cause is unexplained; Artificial Analysis's harness or price table is a candidate. In the same runs Bedrock had a 3.2% error rate at Opus Max against 0% on Google (INDEPENDENT, M) [22][23].

**Our rebuttal:**

- Outcome to measure: cost per resolved task and latency on the model the customer uses.
- Rebuttal strength is **none today**. The chip under an API matters to a customer only if it shows up in price, latency or quota. At list price it does not. One unreproduced measurement of cost per task favors Bedrock.
- Redirect to outcomes where Google's public evidence is better, such as batch-eligible Claude work (R-05).

**Proof required:**

- [INPUT: reproduction of the Artificial Analysis measurement with Google's own harness on Opus and Sonnet at two effort levels, within 30 days; if it holds, the root cause and a fix date; accountable function: Cloud AI product management with the Anthropic partnership team]
- [INPUT: share of Gemini and Claude traffic on Agent Platform served on TPUs, if Google chooses to disclose it]

**When not to use this rebuttal:**

- With customers, in any form. Do not argue chip internals.
- Never claim Google serves Claude more cheaply or better while the measured gap is unresolved.

### R-03 Capacity: power doubling, 2M GPUs, an AI chip every 14 seconds

**AWS's claim:**

- Amazon plans to double its 2025 power capacity by the end of 2027 (AWS-CLAIM, H) [24].
- 2 million more NVIDIA GPUs over the next two years (AWS-CLAIM) [25].
- AWS installs an AI chip "every 14 seconds" (AWS-CLAIM) [1][2]. Data center lease-to-ready time was cut from about 30 to about 12 months (AWS-CLAIM) [26].

**What is true:**

- Amazon's 2026 capex guidance is about $220B (FACT) [27].
- The 2M GPU figure was first announced on 2026-08-26 and the 14-second figure repeats earnings material; both are restatements (FACT, `02-announcement-inventory.md`). One analyst converts the 14-second figure to about 2.25M chips a year (ESTIMATE: 31.5M seconds ÷ 14) [28].

**What is missing:**

- Amazon's CEO says AWS "will still not have enough capacity to meet all the demand" in 2026 and 2027 (AWS-CLAIM) [24].
- No split of capacity between anchor labs and other customers. The study estimates labs hold about 41% of AWS's backlog (ESTIMATE, range 30–45%, `11-aws-strategy.md`).

**Google's position:**

- Capacity supply: **Insufficient evidence.** Google's management also says it is supply constrained (GOOGLE-CLAIM) [29][30]. Alphabet capex guidance is $195–205B (FACT) [31].
- Quota headroom: **Behind but recoverable,** on the 429 evidence rather than a ratio. Bedrock publishes hard per-account defaults for Claude Opus 5.5 of 30M tokens per minute cross-region and 15M in-region (FACT) [32]. Google publishes organization-level priority thresholds for Pro-class Gemini of 500K (Tier 1) to 10M (Tier 4, above $50K spend in 30 days) tokens per minute by spend tier, on the global endpoint only, in burndown-adjusted tokens, and says they are "not a hard cap" (FACT) [33]. The mechanisms differ and do not reduce to one ratio; the indicative range is 3x to 60x lower depending on tier (ESTIMATE; different models). Neither is assured capacity, and the quota applied to a new account was not verified on either cloud. The evidence of a real problem is documented shared-pool 429 errors (INDEPENDENT, L–M) [34] and management's "supply constrained" (GOOGLE-CLAIM, H) [29].

**Our rebuttal:**

- Outcome to measure: day-one quota headroom, 429 rate at peak and time to approve an increase.
- Rebuttal strength is **none today**, on either aggregate scale or day-one headroom.
- Internally, the useful move is to make capacity contractual: Provisioned Throughput with stated tokens per minute. Do not answer AWS's scale numbers with Google's.

**Proof required:**

- [INPUT: 429 rate by tier, model and region; median time to approve a quota increase; accountable function: Cloud AI product management]
- [INPUT: Provisioned Throughput availability and lead time for Gemini 4 and Claude 5.x by region]

**When not to use this rebuttal:**

- Never claim Google has more capacity or fewer constraints than AWS.
- Do not cite AWS's own capacity statements against it; Google's management says the same.

### R-04 P7 (Vera Rubin) GA on day one

**AWS's claim:** P7-VeraRubin and P7-Rubin instances are generally available from 2026-12-01 (AWS-CLAIM, FACT for the notice) [35].

**What is true:**

- GA through Capacity Blocks only, at $28.93 and $25.83 per GPU-hour, in one US region each (FACT) [35][7].
- Google's A5X (Vera Rubin) was announced GA on 2026-10-21, but it is reservation-only with no public price (FACT) [36][37].

**What is missing:** no on-demand price; two US regions in total; Capacity Blocks are short fixed-term reservations.

**Google's position:**

- Self-serve Vera Rubin: **Behind but recoverable** (GAP-17 in `06-gap-register.md`). Google shipped first but customers cannot buy it from a price list.
- On-demand GPUs: **Behind but recoverable.** H100 lists at $6.88 per GPU-hour on AWS against $11.68 on Google (FACT) [38][39]. Google's committed and DWS prices are lower: B200 with DWS Flex-start at $8.06 per GPU-hour, H200 on a 3-year commitment at $4.65 (FACT) [39].

**Our rebuttal:**

- Outcome to measure: time from request to first training job, and cost per GPU-hour over the full reservation term.
- Rebuttal strength is **none today** on self-serve access. On fine-tuning, AWS wins at on-demand list (Google costs 1.70x). With a guaranteed start on both sides (p5 Capacity Blocks against a3-mega DWS Calendar), the result is unresolved: AWS 1.09x or Google 1.34x, depending on a Calendar price the research did not capture cleanly (ESTIMATE, `12-workload-architectures.md` W7B). DWS Flex-start is 16% below AWS Capacity Blocks but is a queued start, not comparable with a Capacity Block. Use it only where the customer's start time can float.

**Proof required:**

- [INPUT: A5X reservation price, minimum term and lead time; accountable function: Compute product management]
- [INPUT: plan and date for a published A5X price]

**When not to use this rebuttal:**

- Do not say "Google had Vera Rubin first". The customer can buy AWS's from a price page and cannot buy Google's that way.
- Do not use the Flex-start figure for jobs with fixed start dates.

### R-05 Broadest model choice, including OpenAI and Anthropic

**AWS's claim:** Bedrock offers the broadest choice of frontier models, including Anthropic's and OpenAI's. AWS is the "exclusive third-party cloud distribution provider for OpenAI Frontier" (AWS-CLAIM) [40][2].

**What is true:**

- GPT-5.6, GPT-6 Astra, GPT-6.2 Astra and GPT-6.2 Sol are GA on Bedrock (FACT) [41][42]. The Daybreak cyber models are limited to eligible customers (FACT); the base Sol and Luna models are probably GA (HYPOTHESIS) [42].
- Claude Mythos 5.2 is on Bedrock and not on Google's public price list; Claude Fable 5.2 fast mode is GA on Google and not listed for AWS (FACT) [43][21][20].
- Enterprise LLM API spend: Anthropic 55%, OpenAI 31%, Google 9%, down from 21% (INDEPENDENT, M; Menlo Ventures is an Anthropic investor) [44]. The fieldwork ran 8–26 September 2026, before any Gemini 4 release, so it cannot separate model quality from enterprise availability and predates the Gemini price changes.

**What is missing:**

- Bedrock has no batch tier for Claude 5.5 models. Its Reserved tier covers Claude 4.5, 4.6 and Haiku 4.5 only; Claude 5.x reserved capacity is "contact sales" (FACT) [20].
- Choice of models is not choice of price instruments. Smart routing (R-07) also moves model selection toward AWS (HYPOTHESIS, M, `11-aws-strategy.md`).

**Google's position:**

- OpenAI access: **Structurally disadvantaged.** The gap register recommends conceding it (GAP-12).
- Claude catalog: **At parity.**
- Batch pricing: **Ahead today, potentially temporary.** Agent Platform sells 50% batch on every current Claude model (FACT) [21].
- Measured Claude cost per task: **Insufficient evidence until reproduced** (R-02).
- First-party models against Amazon's: **Structurally ahead** (R-06).

**Our rebuttal:**

- Outcome to measure: cost per resolved task on the models the customer will run, net of the discounts and commitment drawdown the customer actually holds on each cloud.
- If the workload needs GPT-6.2, concede. Bedrock offers it and Agent Platform does not.
- If the workload is Claude and Gemini with a batch-tolerant share, Google wins at list: AWS costs 1.39x per successful interaction in the startup inference model, and batch accounts for 82% of the gap (ESTIMATE, H on prices, M on volumes, `12-workload-architectures.md` W1). An AWS-only discount of 28% erases it. In a US regulated workflow with batch-eligible work, AWS costs 2.04x on cloud cost and 1.04x in total (W6 US variant); a 51% AWS discount on cloud spend erases it.
- Google offers Claude and Gemini side by side, with Gemini 4 models scoring 62 (Neon) on the Artificial Analysis index against Ergo's 38 (INDEPENDENT) [45].

**Proof required:**

- The customer's batch-tolerant share of traffic.
- [INPUT: Claude 5.x Provisioned Throughput terms and prices on Agent Platform]
- [INPUT: reproduction of the measured Claude cost-per-task gap (R-02)]
- [INPUT: whether Bedrock third-party model spend is commitment-eligible and discount-eligible in target accounts]

**When not to use this rebuttal:**

- GPT-6.2 or the Daybreak models are required.
- AWS-primary accounts with an unmet commitment, unless Google's offer is compared net of the commitment the customer must pay anyway.
- The workload is interactive. Without batch the W1 gap falls to 1.10x, and the upper bound of Artificial Analysis's measured gap (no cache hits on Google's endpoint) would reverse it.
- Japan, where frontier Claude processed in country is available only on Bedrock (`12-workload-architectures.md` W6).
- Do not cite Menlo's share data without the investor disclosure, and do not use it to argue Google's models are preferred: Google's share is the smallest of the three.

### R-06 Ergo, and Turbo on Trainium3SR

**AWS's claim:** Amazon Ergo 1.0 is a fast, low-cost open-weight model at $1/$3 per 1M tokens, with more than 400 tokens per second, and Turbo mode on Trainium3SR at about 2,200 tokens per second (AWS-CLAIM) [46][1].

**What is true:**

- Ergo is GA on Bedrock with open weights: 1.1T total and 55B active parameters, $1/$3 (FACT) [47][48].
- It scores 38 on the Artificial Analysis index, rank 18 overall, #2 of 36 open models and the top US open-weight model (INDEPENDENT, H for rank) [49].

**What is missing:**

- Throughput: AWS claims more than 400 tokens per second. Artificial Analysis measured about 164 at launch and about 300 on 2026-12-05; OpenRouter's launch-week median was 147, rising to 188–209 (INDEPENDENT, M) [49][50].
- Structured-output error rates of 35–51% reported (INDEPENDENT, M; the reviewer is a reseller) [51].
- Cost per task: Ergo is verbose and costs $1.67 per Artificial Analysis task, against $0.41 for Claude Haiku 5.5 at a similar score, 38 against 37, though it finishes tasks in about half the time (7.8 against 15.5 minutes) (INDEPENDENT, M) [49]. By the same test no Gemini 4 model is on Artificial Analysis's cost frontier either [45].
- Turbo is in limited preview with no price (FACT) [1]. One analysis estimates it saves 2–24% of task time (ESTIMATE) [28].
- Ergo runs only on global or US-geo routing, so it does not serve residency-bound buyers (FACT) [47]. A third-party host sells it at $0.85/$2.65 (FACT) [50].

**Google's position:**

- First-party models against Amazon's: **Structurally ahead.** Gemini 4 Neon scores 62 against Ergo's 38 (INDEPENDENT) [45].
- Large open-weight model: **Behind but recoverable,** and the gap register recommends conceding it (GAP-23). Google's largest open model on Agent Platform is Gemma 4 26B [52].
- Latency: **Insufficient evidence.** Artificial Analysis first-token figures are not effort-matched, and on that basis Ergo (16.7 s to first token) is faster than Gemini 4 models at their default settings (INDEPENDENT, M) [49][45]. No Gemini 4 latency SLO is published.

**Our rebuttal:**

- Outcome to measure: cost per resolved task at the required quality and latency, including retries from structured-output failures.
- Ergo's price per token is low; its cost per task is not. Haiku 5.5 completes Artificial Analysis tasks at a quarter of Ergo's cost at a similar score. Haiku 5.5 is on both clouds, but only Agent Platform sells it with 50% batch (FACT) [21][20]. Ergo finishes in about half Haiku's time, so this point holds where cost matters more than task time.
- Where quality matters more than price, Gemini 4 scores well above Ergo on the same index.
- Turbo's speed claim should be measured as task completion time, not tokens per second.

**Proof required:**

- [INPUT: cost per resolved task for Gemini 3.8 Flash and Gemini 4 Hydrogen on an agentic coding benchmark, against Ergo, measured by a third party]
- Public: Artificial Analysis cost per task, re-checked on the day of use.

**When not to use this rebuttal:**

- The customer wants open weights to self-host or fine-tune. Google has no large open-weight model.
- Do not call Ergo a failure. It is the top US open-weight model and AWS's most credible first-party model since the Nova reset.
- After 2027-01-15, re-measure before use; throughput may converge on the claim.

### R-07 Bedrock Gateway and smart routing (40–50% savings)

**AWS's claim:** Smart routing in Bedrock cuts inference costs 40–50% (AWS-CLAIM) [53]. monday.com reports 57% savings and Bundesliga 35% (OTHER-CLAIM) [54]. Bedrock Gateway adds per-user, group and role dollar budgets with blocking, model allow-lists, fallback models, cost logs, and support for models on other clouds "next year" (AWS-CLAIM) [53][2].

**What is true:**

- Both are in gated preview with no published price or regions (FACT) [53].
- Routing works within the Anthropic and OpenAI model families and has a shadow mode. It is an evolution of 2024's Intelligent Prompt Routing (FACT, `02-announcement-inventory.md`).
- The 40–50% figure comes from AWS's own tests (INDEPENDENT, M) [55].

**What is missing:**

- The savings baseline is not defined. Savings against always calling the largest model are easy; savings against a well-chosen static model are the relevant test.
- No independent measurement of quality held constant.
- AWS's What's New page says external and self-hosted models are supported; keynote recaps say models on other clouds come "next year". The conflict is unresolved (`04-promise-delivery-ledger.md`).

**Google's position:**

- Batch and deferred pricing: **Ahead today, potentially temporary.** Gemini sells 50% Batch, Flex and Deferred tiers; Deferred went GA on 2026-11-16 with a 24-hour target window (FACT) [52]. Every current Claude model has 50% batch on Agent Platform (FACT) [21].
- Spend controls: **Insufficient evidence** (R-13).
- Model router: [INPUT: whether Agent Platform has a GA cross-model router, and its measured savings].

**Our rebuttal:**

- Outcome to measure: cost per resolved task at a fixed acceptance rate, against the customer's best static model choice.
- Routing and batch are different levers. Batch is a published, GA price that applies whatever model is chosen. In the startup inference model, batch alone explains 82% of the cost gap between the clouds (ESTIMATE, `12-workload-architectures.md` W1).
- Ask AWS for the baseline behind 40–50% and for shadow-mode results on the customer's traffic before counting the savings.

**Proof required:**

- [INPUT: Agent Platform routing capability, GA status and measured savings on a public benchmark; accountable function: Cloud AI product management]
- The customer's shadow-mode data from both platforms.

**When not to use this rebuttal:**

- Interactive workloads where batch does not apply.
- Customers who want one managed router across Claude and OpenAI models. Google cannot offer OpenAI's models.
- Do not attack "gated preview". Google's cross-cloud Agent Gateway is also in limited preview.

### R-08 Claude Managed Agents on Bedrock

**AWS's claim:** Claude Managed Agents, Anthropic's managed agent harness, is available on Bedrock in preview with "no additional charge" beyond Claude tokens and AWS resources (AWS-CLAIM, FACT for the notice) [56].

**What is true:**

- Public preview in 14 regions (FACT) [56].
- On its own platform Anthropic charges $0.08 per session-hour; its pricing page says those rates do not apply on Bedrock (FACT) [19].

**What is missing:** a GA date and a GA price. Anthropic's Enterprise Frontier Safeguards do not yet cover these sessions (FACT, `04-promise-delivery-ledger.md`).

**Google's position:** **Insufficient evidence.** Google's own Managed Agents API has been in preview since 2026-05-19; whether Claude Managed Agents runs on Agent Platform was not verified [57].

**Our rebuttal:**

- Outcome to measure: time to production and cost per merged pull request for coding agents.
- Rebuttal strength is **none today**. The study estimates Claude Managed Agents could bring an AWS coding-agent pilot to production in 4–6 weeks, and the two platforms are within 0.1% on cost per merged pull request at list (ESTIMATE, `12-workload-architectures.md` W2). Google cannot show a faster path.

**Proof required:**

- [INPUT: technical and contractual status of Claude Managed Agents on Agent Platform; accountable function: Anthropic partnership team]
- [INPUT: Managed Agents API GA date and price]

**When not to use this rebuttal:**

- Do not argue "it is only a preview". Google's comparable harness is also in preview.
- Do not imply Anthropic favors one cloud. Anthropic is a partner of both.

### R-09 Governed agent platform: AgentCore, IAM for agents, Greenlight, Continuum and cross-cloud reach

**AWS's claim:**

- AgentCore has "tens of thousands" of customers, and Q3 2026 agent deployments were twice the previous three quarters combined (AWS-CLAIM) [58][2].
- IAM agent and workload identity, Greenlight (automated-reasoning policy enforced outside the agent) and Continuum for agents (discovery across AWS, Azure and Google Cloud) make AWS the most secure place to run agents (AWS-CLAIM) [59][60][61].
- Security Hub now covers Google Cloud (FACT) [62].

**What is true:**

- AgentCore Runtime, Memory and Gateway are GA (FACT) [63].
- Bedrock Guardrails Automated Reasoning checks are GA at $0.17 per 1,000 text units (FACT) [20].
- Analysts called provable security the launch that could unlock agents (OTHER-CLAIM) [64].

**What is missing:**

- Greenlight is in public preview with no price; IAM agent identity is in preview; Continuum for agents is in gated preview (FACT) [65][59][61].
- No production customer is named for Greenlight. Delta and LoanLogics "plan to use" it (AWS-CLAIM, `02-announcement-inventory.md`).
- Broader A2A support has been "coming soon" for 13.7 months (FACT, `04-promise-delivery-ledger.md`).

**Google's position:**

- Agent plumbing: **At parity.** Agent Runtime $0.085 per vCPU-hour against AgentCore $0.0895; Google allows runs of up to 7 days against AWS's 8-hour sessions, and AWS has higher default concurrency (5,000 sessions against 90 queries per minute) (FACT) [66][63][67][68]. Agent Gateway, Registry and Observability have been GA since 2026-06-18; Model Armor inline on Agent Gateway since 2026-06-24 (FACT) [57].
- Agent identity: **Insufficient evidence.** Google's Agent Identity API launched 2026-06-18; its stage was not captured [57].
- Deterministic policy: **Behind but recoverable.** Google's semantic governance policies have been in public preview since 2026-06-29; Google has no formal-methods equivalent of automated reasoning (FACT) [57].
- Guardrail price: **Ahead today, potentially temporary.** Bedrock GuardrailChecks costs about $0.28 per 1M tokens per check at 4 characters per token, about 2.8x Model Armor's $0.10 (ESTIMATE; units differ; the older content-filter SKU is about 6x) [69][20].
- Multicloud security: **Ahead today, potentially temporary** (Wiz) [70].

**Our rebuttal:**

- Outcome to measure: cost per completed agent transaction (runtime, memory, safety screening), and the weeks needed to pass the customer's security review with GA controls.
- On GA plumbing the platforms are at parity. On cost, lead with metering transparency, not the ratio. In the agentic commerce model, AWS costs 1.6x to 1.8x per order at default metering, depending on how AgentCore meters memory (ESTIMATE, M, `12-workload-architectures.md` W5). A self-built memory store and input-only screening narrow the gap, but that case omits the store's cost and screens less on AWS than on Google. Google's default Agent Runtime quota (90 queries a minute) must be raised before that load can run. The result does not generalize: coding agents are a draw (W2).
- On provable policy, **no rebuttal today**. Ask for Greenlight's GA date, price and a production reference, and compare stage with stage.

**Proof required:**

- [INPUT: Agent Identity API launch stage and GA date]
- [INPUT: roadmap date for GA deterministic or verifiable policy enforcement on Agent Platform; accountable function: Cloud AI product management with Cloud Security]
- [INPUT: production references for Agent Gateway with Model Armor that can be cited]

**When not to use this rebuttal:**

- The buyer's deciding criterion is provable policy (regulated finance, insurance underwriting). Google has nothing equivalent in GA or preview.
- AWS-primary accounts with an unmet commitment, unless Google's offer is compared net of the commitment the customer must pay anyway. An AWS-only discount of 44% erases the W5 gap.
- Do not call AWS's reach into Google Cloud a threat or overreach. Google does the same through BigQuery cross-cloud connections, cross-cloud Agent Gateway for EKS and AKS, and Wiz on AWS.
- Do not claim Google is "more secure". Agent Studio App Builder needed two SSRF fixes in 2026, the second requiring customers to regenerate apps (FACT) [57].
- Do not use agent framework adoption: Strands has 38.7M downloads in 30 days against ADK's 11.6M (INDEPENDENT, M) [71][72].

### R-10 AWS Context and DuckDB as the data foundation for agents

**AWS's claim:** "Agents are built on data." AWS Context gives agents a semantic layer over enterprise data, and Athena powered by DuckDB is up to 2x faster and 50% cheaper than Athena engine v3 on queries over 100 GB (AWS-CLAIM) [73][74][75]. BBVA reports loan-risk agent accuracy up from 54% to 89% with Context, in testing (OTHER-CLAIM, cited in the CEO keynote) [2].

**What is true:**

- AWS Context is GA in us-east-1, us-west-2 and eu-west-1, with free graph creation; Snowflake and Databricks connectors are in preview (FACT) [74].
- Athena on DuckDB is in preview; Redshift Serverless gained an express configuration aimed at zero-setup use (FACT) [76][77].

**What is missing:**

- No APAC regions for Context; sources disagree on whether every part is GA (`04-promise-delivery-ledger.md`).
- DuckDB for EMR and Redshift comes "over the next year" (AWS-CLAIM) [75].
- No federation into Google Cloud or Azure was found (FACT for absence, M).
- No independent benchmark of the speed or accuracy claims.

**Google's position:**

- Warehouse-native AI: **Ahead today, potentially temporary.** BigQuery AI functions and the Data Engineering Agent are GA (FACT) [78].
- Cross-cloud data: **Ahead today, potentially temporary.** BigQuery cross-cloud connections to AWS, Azure and Salesforce went GA on 2026-11-25 (FACT) [78].
- Semantic context layer: **Insufficient evidence.**

**Our rebuttal:**

- Outcome to measure: cost per accepted answer and time to production for agents over the customer's data, including data movement.
- The answer depends on where the data lives. If the estate is on AWS, AWS wins: Google costs 1.29x per accepted answer and takes about twice as long to reach production, 16 weeks against 8, excluding procurement and third-party-risk onboarding (ESTIMATE, M, `12-workload-architectures.md` W8). Querying AWS data in place from BigQuery narrows the gap to 1.09x only if no scanned data leaves AWS; at 1% egressed it is 1.13x to 1.15x, at 10% 1.43x to 1.69x (ESTIMATE, upper bound at AWS internet egress rates). If the estate is in BigQuery, the result reverses and AWS costs 1.29x.
- Google can query data inside AWS today; AWS does not query data inside Google Cloud. AWS, not Google, prices the egress those queries can incur.

**Proof required:**

- [INPUT: Knowledge Catalog pricing and measured accuracy lift on a public benchmark]
- [INPUT: production references running BigQuery cross-cloud connections over Amazon S3]

**When not to use this rebuttal:**

- The data estate is on AWS and the customer wants one governance plane. Concede on fit and compete on model choice or cost per task.
- Do not describe DuckDB on Athena as a copy of BigQuery. Say it is in preview and compare stage with stage.

### R-11 Quick, Quick Docs and Kiro

**AWS's claim:**

- Quick brings agents to every worker, with more than 140M tasks delegated in 2026 (AWS-CLAIM) [73]. Allianz, on AWS's keynote stage, said about 100,000 colleagues use its assistant through the Quick front door (OTHER-CLAIM) [58][2].
- Quick Docs (preview) and Quick Sheets and Slides (January 2027) form an AI-native office suite (AWS-CLAIM) [79][80].
- Kiro monthly users grew about 9x, and Kiro Crew gives teams a shared agent workspace (AWS-CLAIM) [81].

**What is true:**

- Quick is GA at $3, $20 and $40 per user per month plus $250 per account per month (FACT) [82].
- Quick Docs is in public preview from December 2026 in 5 regions; Sheets and Slides are announced for January 2027 (FACT) [79].
- Kiro is GA from $20 a month (FACT) [83].

**What is missing:**

- Quick Docs has no price. AWS previously shut down WorkDocs (FACT) [84]. Amazon Q Business is in maintenance, with customers moved to Quick (FACT) [85].
- Kiro does not appear in independent developer surveys. Among AI coding-tool users, 65.5% use Claude Code and 58.7% use Copilot (INDEPENDENT) [86].

**Google's position:**

- Employee agent suite: **At parity.** Gemini Enterprise is GA in several editions, with Claude Opus 5.5 and Sonnet 5.5 selectable and a Microsoft 365 data store (FACT) [87][88].
- Office suite with embedded AI: **Structurally ahead.** Workspace with Gemini is GA; Quick Docs is a preview.
- First-party coding agent: **Ahead today, potentially temporary.** Antigravity appears in independent surveys and Kiro does not, but both trail lab-built tools. Google stopped selling Gemini Code Assist on 2026-10-09 and is moving users to Antigravity (FACT) [89].

**Our rebuttal:**

- Outcome to measure: cost per accepted task per user, seat cost, and migration cost from the customer's current suite.
- For Workspace estates: strong. Gemini runs natively in GA Docs, Sheets, Slides and Gmail; Quick Docs is a preview with no price.
- For Microsoft 365 estates: AWS wins narrowly on list price, with Google costing 1.31x per accepted task (ESTIMATE, L). Google breaks even above 11.2 agent-hours per standard user (`12-workload-architectures.md` W3).
- For coding: weak. Both first-party tools trail Claude Code and Copilot.

**Proof required:**

- [INPUT: Gemini Enterprise Plus and Business-edition list prices; Workspace bundle terms]
- [INPUT: Antigravity enterprise seat retention after the Code Assist sunset]

**When not to use this rebuttal:**

- Microsoft 365 estates, unless usage is heavy.
- Coding-tool bake-offs.
- Do not mention the WorkDocs shutdown. Google retired Code Assist and Mariner in the same period.

### R-12 AI Factories and sovereign or on-premises AI

**AWS's claim:** AWS AI Factories now bring Anthropic and OpenAI models on premises, so customers "don't have to trust Anthropic with their data" (AWS-CLAIM; headline from The Register) [90][91][92].

**What is true:**

- Announced on 2026-12-02 with "now delivers" wording (FACT) [90].
- Akbank, Forlex and Petrobras are named, all exploring or assessing; none is in production (OTHER-CLAIM) [91][93].
- Reported lead time is about 3–6 months after site handover, with per-customer pricing (INDEPENDENT, M) [93].

**What is missing:**

- No price, SLA or country list (FACT for absence) [90].
- OpenAI on premises is described as an intention (INDEPENDENT, M) [93].
- Bedrock was not found in the AWS European Sovereign Cloud (FACT for absence, M) [94].

**Google's position:**

- Sovereign, on-premises and air-gapped AI: **Ahead today, potentially temporary.** Gemini on Google Distributed Cloud air-gapped has been GA since 2025-08-28 and is accredited to DoD IL6 (FACT) [95][96]. Google Cloud Dedicated is partner-operated, for example by S3NS (FACT), and is designed to run up to 12 months disconnected (GOOGLE-CLAIM) [97]. Google's GDC Gemini prices, lead times and SLA are not published either (CM-03 in `09-action-plan.md`).
- If AI Factories deliver on a 3–6 month lead time, AWS closes the gap by mid-2027 (ESTIMATE, `03-capability-matrix.md`).
- Japan public sector: **Materially behind.** AWS serves more than 80% of Japan's government cloud, 1,564 municipalities against Google's 8 (INDEPENDENT) [98].

**Our rebuttal:**

- Outcome to measure: date of first production inference on the customer's site, accreditation level, model availability and total price.
- If Gemini is acceptable, Google has shipped for more than a year with an IL6 accreditation. IL6 is a US defense accreditation and says little to a bank's regulator. AI Factories have no published price, SLA or country list, and neither does Gemini on GDC: compare dated, priced quotes from both vendors.
- If the customer names Claude or OpenAI on premises, Google has no answer today.

**Proof required:**

- [INPUT: current Gemini on Distributed Cloud lead times, countries and production references that can be cited publicly; accountable function: Distributed Cloud product management]
- [INPUT: whether Claude can run on Google Distributed Cloud, and the contractual path]

**When not to use this rebuttal:**

- Claude or OpenAI models on premises are a stated requirement.
- In-country frontier Claude in Japan, where Bedrock is the only option of the two (`12-workload-architectures.md` W6).
- Do not claim AWS cannot deliver. A 3–6 month lead time would close the gap by mid-2027.

### R-13 AI spend governance

**AWS's claim:** AI cost governance in AWS Billing gives one view of AI spend across Bedrock, Quick and Kiro, by model and IAM principal, with AI budgets and spend blocking (AWS-CLAIM) [99]. Bedrock Gateway adds per-user dollar budgets that block requests (AWS-CLAIM) [53].

**What is true:** the Billing features are GA and free; user and group budgets are in preview; spend blocking applies only to Bedrock at account level (FACT) [99]. Gateway budgets are in gated preview (FACT) [53].

**What is missing:** enforcement latency is not published or tested; blocking does not cover Quick or Kiro.

**Google's position:**

- Spend controls: **Insufficient evidence.** Hacker News commenters date spend-caps GA to 2026-10-30 (OTHER-CLAIM; GA date unverified) [100], and "real-time spend caps" were announced at Gemini at Work (GOOGLE-CLAIM) [101]. A user reports an Agent Platform budget alert that arrived about 10 hours late on a $76K bill (OTHER-CLAIM) [100].
- Price predictability: **Behind but recoverable.** The remedy is a published policy, fully within Google's control. The Gemini 4 Carbon and Argon launch promotion (50% credit-back, effectively $2/$10) ended on 2026-11-30, so early adopters' effective prices doubled to the $4/$20 list on 2026-12-01, the same as Opus 5.5; this is the end of a promotion, not a list increase. Gemini 3.6–3.8 Flash list price doubles to $1.50/$7.50 on 2027-01-01, a genuine list increase. Gemini 4 cache writes are billed from 2027-01-12, at the 1.25x Claude already charges. Gemini output above 32K tokens has been billed even when the request fails since 2026-11-13, the clearly customer-hostile change (FACT) [52][102]. Claude prices on Bedrock held or fell over the same period (FACT, `03-capability-matrix.md`).

**Our rebuttal:**

- Outcome to measure: the largest overspend possible before a cap takes effect, in minutes and dollars; and the number of list-price changes on the customer's models in 12 months.
- Rebuttal strength is **none today**. This is the area where the CFO view of Google has worsened most (`13-customer-consequences.md`).

**Proof required:**

- [INPUT: measured enforcement latency of Agent Platform spend caps, GA status and documentation; accountable function: Cloud billing product management]
- [INPUT: Gemini price roadmap for 2027 that Cloud pricing can commit to publicly]

**When not to use this rebuttal:** in any customer conversation until the inputs above exist. Do not raise price predictability at all.

### R-14 Marketplace and forward-deployed engineers

**AWS's claim:**

- AWS Marketplace lists about 6,000 agents and tools, and purchases count toward AWS commitments (AWS-CLAIM) [103].
- The Forward Deployed Engineering Competency has 22 partners, whose engagements reach production in 45–90 days (AWS-CLAIM) [104]. A joint AWS and OpenAI forward-deployed engineering offer is announced without a date (AWS-CLAIM) [40].
- Salesforce cites more than $8B of sales through AWS Marketplace (OTHER-CLAIM) [103].

**What is true:** agent mode, Data as a Service and Express Checkout are GA; listing fees are 3% for public SaaS offers and 1.5–3% for private offers (FACT) [103][105].

**What is missing:** no independent time-to-production data; budget-bounded agent purchasing could not be verified (`02-announcement-inventory.md`).

**Google's position:** **Insufficient evidence** for marketplace, GSI and forward-deployed engineering. The Gemini Enterprise Agent Marketplace is GA, and Tech Mahindra expanded its Google Cloud partnership on 2026-12-03 (FACT) [88][106].

**Our rebuttal:**

- Outcome to measure: time to production for the customer's first agent, and whether third-party purchases count against existing commitments.
- Rebuttal strength is **none today**. Google has no public comparison to offer.

**Proof required:**

- [INPUT: Google Cloud Marketplace fees and commitment burn-down rules for AI agents; count of AI agent listings]
- [INPUT: time to production for Google partner-led agent deployments, with references]

**When not to use this rebuttal:** in any customer conversation until the inputs above exist.

### R-15 "More than 300,000 Bedrock customers" and other adoption claims

**AWS's claim:**

- More than 300,000 active Bedrock customers as of October 2026, more than 2.5x a year earlier (AWS-CLAIM) [54][2].
- AgentCore has "tens of thousands" of customers; Kiro monthly users grew about 9x; more than 140M tasks were delegated to Quick (AWS-CLAIM) [58][81][73].
- Fortune 500 Bedrock spend grew about 7x and tokens about 17x year on year in Q3 2026 (AWS-CLAIM) [27].
- MUFG named AWS one of its primary AI providers (AWS-CLAIM, H; FACT that AWS announced it) [107].

**What is true:** AWS said it. The MUFG announcement is a named, public customer commitment and an AWS win. Nothing public shows that Google competed, so it is not a documented Google loss.

**What is missing:**

- No definitions. AWS reported "over 125,000" Bedrock customers in April 2026; reaching "more than 300,000 active" by October implies 97% of the year's net additions came in the second half. Real acceleration, a changed definition and loose floors cannot be told apart from public evidence (HYPOTHESIS, M, `04-promise-delivery-ledger.md`).

**Google's position:** not comparable. Google also uses undefined metrics: about 90% of the Fortune 100 use Gemini Enterprise, and Antigravity had 1.5M weekly active users in February 2026 (GOOGLE-CLAIM) [29][108]. Do not infer failure from either side's missing definitions.

**Our rebuttal:**

- Outcome to measure: production references in the customer's industry and region running the same workload.
- Rebuttal strength is **weak**. Ask for definitions only if the customer treats the number as decision evidence.

**Proof required:** [INPUT: referenceable Google production customers by industry, region and workload]

**When not to use this rebuttal:** almost always. Never answer an AWS adoption number with a Google one.

### R-16 Backlog and re-acceleration

**AWS's claim:** AWS growth re-accelerated to 39.3% in Q3 2026, its sixth straight quarter of acceleration, with about $578B of remaining performance obligations; AWS projects more than 40% growth in 2027 and 2028 (FACT for reported figures; AWS-CLAIM for the projection) [27][109][15].

**What is true:** revenue $46.0B and operating income $17.8B (38.7% margin) in Q3 2026; backlog weighted life about 6.1 years (FACT) [27][109].

**What is missing:**

- AWS's market share fell from 28% to 26% while the market grew about 55% (INDEPENDENT) [110].
- Amazon's trailing-twelve-month free cash flow is −$42.4B (FACT) [27].
- The study estimates frontier labs hold about 41% of AWS's backlog (ESTIMATE, range 30–45%, `11-aws-strategy.md`).

**Google's position:**

- Backlog **At parity**: Google Cloud reported $561B, up from $155B a year earlier, with revenue of $30.7B, up 103% (FACT) [31]. Synergy puts Google's share at 16% (INDEPENDENT) [110].
- TPU system sales are not disclosed. Extending the sequential trend before Q2 2026 gives a ceiling of $4.2–5.9B of Q3 2026 revenue (14–19%), or 27–38% of the year-on-year increase (ESTIMATE, L) [29][31]. That hardware revenue is recognized on delivery, mostly in 2027. It is evidence of TPU demand, not of Agent Platform consumption.
- Google's backlog is also concentrated: it includes Anthropic TPU commitments, part of them conditional on Anthropic's commercial success. By the same quarter-jump method, lab and TPU hardware deals are up to about 55% of it (ESTIMATE, L, upper bound) [29][30]. Anthropic is a shared concentration risk for both clouds.

**Our rebuttal:**

- Outcome to measure: none for customers. Customers do not buy cloud on backlog. Internally, the relevant measure is Google's win rate in competitive AI evaluations.
- Use this context for investor and leadership framing only.

**Proof required:** [INPUT: competitive win and loss rates in AI evaluations against AWS, by segment]; [INPUT: TPU system revenue and gross margin by quarter]

**When not to use this rebuttal:**

- With customers, in any form.
- Never suggest AWS is financially weak. Google's 103% growth includes TPU system sales, which are not like-for-like with AWS cloud revenue.

## Customer-facing version

This section is written for customers. Account teams may adapt the wording but must not add claims. Each item gives the question the customer should ask both vendors, what to measure, and what Google can show today with public evidence. Prices are list prices as of 2026-12-05 and must be re-checked on the day.

### C-01 Accelerator economics

- **Evaluation question:** What does it cost per million output tokens at our latency target, or per training run at our measured utilization, and how many chip-hours can we actually get, where and from when?
- **What to measure:** cost per million tokens at P95 time to first token; model FLOPs utilization on your own model; chip-hours available by region and start date.
- **What Google can demonstrate today:**
  - Public Ironwood prices: $12.00 per chip-hour on demand, $6.00 with DWS Flex-start, $8.40 on a 1-year commitment and $5.40 on a 3-year commitment [8].
  - Ironwood pods of up to 9,216 chips in one scale-up domain; slices above 2,048 chips are arranged through the account team [12].
  - A paid proof of concept on your model, so the comparison uses your utilization rather than a vendor's benchmark.

### C-02 Model choice and the discounts that apply to it

- **Evaluation question:** Which models will we run, and what will each cost per resolved task, net of the discounts and commitments we actually hold on each cloud?
- **What to measure:** cost per resolved task by model, run with your own prompts and your own cache pattern on both clouds; the share of your work that can wait for batch processing; reserved or provisioned capacity terms for the model versions you will use.
- **What Google can demonstrate today:**
  - Claude list prices are the same on Google Cloud, AWS and Anthropic's own API [19][21][20].
  - Independent measurement has found Claude cost per task higher on Google's endpoint than on Bedrock in some configurations; the cause is unexplained [22][23]. Run your own prompts with your own cache pattern on both.
  - Agent Platform sells 50% batch pricing on every current Claude model, and 50% Batch, Flex and Deferred tiers on Gemini [21][52]. AWS's public price page lists no batch tier for Claude 5.5 models [20].
  - Gemini 4 and Claude are available side by side.
  - If your workload requires OpenAI's GPT-6.2 models, Bedrock offers them and Google Cloud does not.

### C-03 Price per token against cost per task

- **Evaluation question:** What does a completed task cost, including retries, not just a million tokens?
- **What to measure:** tokens consumed per task, task success rate, structured-output validity and measured throughput on your prompts.
- **What Google can demonstrate today:**
  - Artificial Analysis publishes cost per task for most models. On its index, Ergo scores 38 at $1.67 per task, and Claude Haiku 5.5 scores 37 at $0.41 per task; Ergo finishes tasks in about half the time [49].
  - Gemini 4 Neon scores 62 on the same index [45]. Apply the same cost-per-task test to every model you shortlist, Gemini included.
  - Agent Platform offers Haiku 5.5 with 50% batch pricing [21].

### C-04 Routing savings

- **Evaluation question:** Savings against what baseline, at what quality?
- **What to measure:** cost per resolved task at a fixed acceptance rate, against your best single-model choice; shadow-mode results on your own traffic before you count savings.
- **What Google can demonstrate today:**
  - Published 50% discounts for batch-tolerant work: Batch and Flex on Gemini, the Deferred tier (GA since 2026-11-16, 24-hour target window), and batch on every current Claude model [52][21].
  - These discounts are GA list prices and do not depend on a router.

### C-05 Governed agents in production

- **Evaluation question:** Which agent controls are GA, priced and available in our regions today, and what does a governed transaction cost end to end?
- **What to measure:** cost per completed agent transaction including runtime, memory and safety screening; the release stage of each control your security team requires.
- **What Google can demonstrate today:**
  - Agent Gateway, Agent Registry and Agent Observability GA since 2026-06-18; Model Armor inline on Agent Gateway GA since 2026-06-24 [57].
  - Published prices for Agent Runtime ($0.085 per vCPU-hour, idle time not billed) and Model Armor [66][69].
  - Wiz for security posture across clouds [70]. Cross-cloud Agent Gateway for EKS and AKS is in limited preview [57].
  - If your risk team requires deterministic, provable policy enforcement, ask both vendors for its GA date; Google has none in GA or preview.

### C-06 Agents over your data

- **Evaluation question:** Where does our data live, and what does it cost in money and weeks to put agents on it?
- **What to measure:** cost per accepted answer, time to production and data-movement cost.
- **What Google can demonstrate today:**
  - BigQuery cross-cloud connections that query data in AWS, Azure and Salesforce without replicating it, GA since 2026-11-25 [78]. Scanned data may still leave AWS and incur AWS egress; ask both vendors for the transfer volume on your queries, and note that Lakehouse caching (GA, off by default) reduces it [78].
  - BigQuery AI functions and the Data Engineering Agent, GA [78].
  - If your estate is mostly on AWS, the native AWS path may reach production sooner. Test both on the same data.

### C-07 AI where your people already work

- **Evaluation question:** Where do our people work today, and what does it cost to bring agents there?
- **What to measure:** seat cost, accepted tasks per user and migration cost.
- **What Google can demonstrate today** (for Google Workspace customers):
  - Gemini in Gmail, Docs, Sheets and Slides, GA.
  - Gemini Enterprise editions with Claude Opus 5.5 and Sonnet 5.5 selectable, and a Microsoft 365 data store for mixed estates [87][88].

### C-08 Sovereign and on-premises AI

- **Evaluation question:** What is GA, accredited and deliverable to our site, by when, with which models, at what price?
- **What to measure:** date of first production inference on your site; accreditation level; model availability; total price including hardware and support.
- **What Google can demonstrate today:**
  - Gemini on Google Distributed Cloud air-gapped, GA since 2025-08-28 and accredited to DoD IL6 [95][96].
  - Partner-operated sovereign options such as S3NS, designed for up to 12 months of disconnected operation; ask for a reference [97].
  - Google's on-premises Gemini prices, lead times and SLA are not published either. Compare dated, priced quotes from both vendors, whichever models you require.

## Omitted from the customer version

For the internal reader. These claims are left out because Google cannot prove its position with public evidence, or because the only honest answer helps AWS.

| Claim | Why omitted | What would make it usable |
|---|---|---|
| R-02 Trainium serving Bedrock | Not customer-visible; one unreproduced measurement of Claude cost per task favors Bedrock | Google's own reproduction of the measurement and, if it holds, a fix verified by Artificial Analysis |
| R-03 Capacity and scale | Google's priority thresholds for Pro-class Gemini sit an indicative 3x to 60x below Bedrock's hard Opus default, depending on spend tier (different models and mechanisms); documented 429s; both managements say they are constrained | Published Provisioned Throughput terms and a 429 rate Google is willing to disclose |
| R-04 P7 Vera Rubin | AWS sells it from a price page; Google's A5X is reservation-only | A published A5X price |
| R-05, OpenAI part | Structurally disadvantaged; conceded | None planned |
| R-08 Claude Managed Agents | Google's status unknown; its own harness is in preview | Claude Managed Agents on Agent Platform, or Managed Agents API GA with a price |
| R-09, Greenlight and identity part | No formal-methods equivalent; Agent Identity stage unknown | GA deterministic policy enforcement and a stated Agent Identity stage |
| R-11, Microsoft 365 and coding part | AWS wins narrowly on Microsoft 365 estates; both coding tools trail lab-built ones | Published Gemini Enterprise prices; independent survey gains for Antigravity |
| R-13 AI spend governance | Unverified enforcement; recent price changes (a promotion ending, a Flash list increase, failed-output billing) make the topic unfavorable | Measured cap latency and a published 2027 price roadmap |
| R-14 Marketplace and forward-deployed engineering | No public comparison | Published fees, burn-down rules and partner time-to-production data |
| R-15 Adoption claims | Google's metrics are equally undefined | Defined, comparable metrics from both sides |
| R-16 Backlog and growth | Not a customer outcome | Not applicable |

## Rebuttals Google should not use

These lines are tempting and will fail, because Google's own record invites the same charge or because the evidence does not hold. Facts in the table are labeled and sourced in the claim entries above; the ledger counts come from `04-promise-delivery-ledger.md`.

The rule behind the table: hold AWS to a public proof standard (GA date, regions, price, quotas, lifecycle commitment, independent benchmark) only where Google meets the same standard. Trade-off: avoiding these lines leaves some AWS weaknesses unchallenged in deals where they matter. Raise them only with customer-specific evidence. [INPUT: win and loss records where AWS product churn or Google model retirements decided the outcome]

| Tempting line | Why it fails | Google's own record | Use instead |
|---|---|---|---|
| "AWS kills products" | Google's retirement record is no better | Gemini Code Assist stopped selling 2026-10-09; Project Mariner shut after 16.7 months; Gemini 4 Argon deprecated on the Gemini API about 10 weeks after launch; Vertex AI renamed in 2026 [89][111]. Ledger: 6 of 34 Google entries and 11 of 50 AWS entries repositioned or retired | Ask both vendors for written lifecycle and data-export commitments |
| "AWS announcements are mostly previews" | Google keeps frontier models in preview or gated | Gemini 3.1 Pro in preview since 2026-02-19; Gemini 4 Neon limited to verified customers in select regions; TPU 8 "GA later this year" unverified; semantic governance and Managed Agents API in preview [112][113][57] | Compare stage with stage, product by product |
| "Google is cheaper and more predictable on price" | Google changed effective and list prices; Claude prices on Bedrock held or fell | Gemini 4 Carbon and Argon launch promotion (effectively $2/$10) ended 2026-11-30, so early adopters now pay the $4/$20 list, the end of a promotion rather than a list increase; Gemini 3.6–3.8 Flash list price doubles 2027-01-01; cache writes billed from 2027-01-12; failed long outputs billed since 2026-11-13 [52][102] | Cost per resolved task net of the discounts and commitments that apply, measured on the day |
| "AWS is capacity constrained" | Both managements say so, and Google's published thresholds are lower | Google says it is supply constrained; Pro-class PayGo priority thresholds run from 500K (Tier 1) to 10M (Tier 4) tokens per minute and are "not a hard cap", against a hard 30M default for Opus on Bedrock (different models and mechanisms); documented 429s [33][32][34] | Contractual capacity: Provisioned Throughput with stated tokens per minute |
| "AWS's adoption numbers are undefined" | Google's are too | "About 90% of the Fortune 100"; Antigravity 1.5M weekly users | Ask for references in the customer's industry |
| "AWS depends on Anthropic" | Google hosts Claude and supplies Anthropic with TPUs | Up to 1M TPUs for Anthropic; Claude on Agent Platform; Google's enterprise API spend share is 9% (INDEPENDENT, M; Menlo, an Anthropic investor; fieldwork 8–26 September 2026, before any Gemini 4 release) [44]. Google's own backlog includes Anthropic TPU commitments, part of them conditional on Anthropic's commercial success | Offer Claude and Gemini side by side, with batch |
| "Gemini is the best model" | Independent agentic and coding indices put Gemini behind | Neon 62 against Fable 65 on Artificial Analysis; Agent Index 1313.3 against 1435.3 [45][114]; Alphabet's CEO said coding and agentic coding is an area where Google needs to improve [115] | Cite the specific benchmark that matches the customer's task |
| "Gemini is #1 on LMArena" | Gemini 4 holds LMArena text #1–3 today [116], but preference rankings move weekly and do not measure agentic work | Google itself described Neon as "#3 overall" on Artificial Analysis in November [117] | Cost per resolved task on the customer's evaluation set |
| "Trainium isn't on MLPerf" | True, but it proves nothing about Trainium3's cost, and it invites a claim of TPU leadership the results do not support | Ironwood's MLPerf Training v6.1 result is at parity with NVIDIA's GB300, not ahead; Ironwood has no MLPerf Inference result [118]. Both vendors took part in the SemiAnalysis studies of their chips | State Ironwood's published result and price, then a customer-run benchmark at matched latency |
| "AWS lags in APAC" | Google's newest models are not in APAC either | Neon on global, US and EU endpoints only; Ironwood public zones in us-central1 [113][8]; Bedrock has in-country frontier Claude in Japan and Australia | Name the exact region and model the customer needs, then check both |
| "Ergo is a failure" | It is the top US open-weight model; Google concedes that segment | No large Google open-weight model | Cost per completed task (C-03) |
| "Fewer services, simpler stack" | The study's architectures need more Google services, not fewer | 46 Google services against 43 for AWS; 33 security boundaries against 28 (`12-workload-architectures.md`) | Time to production on the customer's workload |
| "AWS reaching into Google Cloud is a threat" | Google does the same | BigQuery cross-cloud, cross-cloud Agent Gateway, Wiz on AWS | Treat multicloud reach as normal and compare GA coverage |
| "Neuron is immature" | Google is migrating its own PyTorch path | PyTorch/XLA archived 2026-11-15 in favor of TorchTPU [14] | Customer-run porting effort estimate |
| "TPU 8 beats Trainium4" | Both are roadmap items; TPU 8 GA is unverified | TPU 8 not on the price sheet as of 2026-12-05 | Compare GA products only: Ironwood against Trainium3 |
| "Google is more secure" | Unprovable, and Google has recent fixes | Two SSRF fixes in Agent Studio App Builder in 2026 | Name the specific GA controls and their attestations |

## Sources

1. Amazon unveils Trainium3SR, a faster AI inference chip, plus new Trainium, Graviton, and Nitro advancements — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
2. Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman — The Singju Post, 2026-12-01. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/
3. Amazon.com Speeds Data Center Builds, Boosts Trainium4 AI Chip Target at AWS re:Invent — MarketBeat via TradingView, 2026-12-03. https://www.tradingview.com/news/marketbeat:3fac0dc2d094b:0-amazon-com-speeds-data-center-builds-boosts-trainium4-ai-chip-target-at-aws-re-invent/
4. Amazon (AMZN) Q1 2026 Earnings Call Transcript — The Motley Fool, 2026-04-29. https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/
5. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
6. Amazon EC2 Trn3 UltraServers — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/instance-types/trn3/
7. Amazon EC2 Capacity Blocks for ML pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/capacityblocks/pricing/
8. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
9. MLCommons inference results v6.0, closed division — MLCommons on GitHub, 2026-12-05 (accessed). https://github.com/mlcommons/inference_results_v6.0/tree/main/closed
10. AWS Neuron SDK release notes — AWS, 2026-11-30. https://awsdocs-neuron.readthedocs-hosted.com/en/latest/release-notes/index.html
11. The Iron(wood) Throne — SemiAnalysis, 2026-11-05. https://newsletter.semianalysis.com/p/tpu-strikes-the-king
12. TPU7x (Ironwood) — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/tpu7x
13. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
14. Run a calculation on a Cloud TPU VM using PyTorch (deprecation notice) — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/run-calculation-pytorch
15. Amazon Q3 Earnings Call Full Transcript (AI-assisted translation) — iTiger, 2026-10-29. https://www.itiger.com/news/1163291845
16. Anthropic and Amazon expand collaboration for up to 5 GW — Anthropic, 2026-04-20. https://www.anthropic.com/news/anthropic-amazon-compute
17. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
18. Anthropic Growth and Bedrock Mix Drive AWS Margins Higher While Peers Lag — SemiAnalysis, 2026-05-27. https://newsletter.semianalysis.com/p/anthropic-growth-and-bedrock-mix
19. Pricing — Claude API Docs — Anthropic, 2026-12-05 (accessed). https://platform.claude.com/docs/en/about-claude/pricing
20. Amazon Bedrock pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/bedrock/pricing/
21. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
22. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
23. Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
24. Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/
25. AWS and NVIDIA to Deliver 2 Million Additional GPUs and Next-Generation Infrastructure for Agentic and Physical AI — NVIDIA Newsroom, 2026-08-26. https://nvidianews.nvidia.com/news/aws-and-nvidia-to-deliver-2-million-additional-gpus-and-next-generation-infrastructure-for-agentic-and-physical-ai
26. AWS at re:Invent 2026: betting on faster AI infrastructure (Technical Innovations keynote) — Investing.com, 2026-12-03. https://www.investing.com/news/transcripts/aws-at-reinvent-2026-betting-on-faster-ai-infrastructure-93CH-5065213
27. Amazon.com Announces Third Quarter Results — Amazon IR, 2026-10-29. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
28. Analysis: Amazon Trainium3SR Brings Fast Decode In-House, Months After Cerebras Deal — i10x, 2026-12-02. https://i10x.ai/news/analysis-amazon-trainium3sr-sram-decode-chip-cerebras
29. Alphabet (GOOGL) Q3 2026 Earnings Call Transcript — The Motley Fool, 2026-10-29. https://www.fool.com/earnings/call-transcripts/2026/10/29/alphabet-googl-q3-2026-earnings-call-transcript/
30. 2026 Q1 Earnings Call transcript — Alphabet, 2026-04-29. https://s206.q4cdn.com/479360582/files/doc_events/2026/Apr/29/2026_Q1_Earnings_Transcript.pdf
31. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
32. Amazon Bedrock endpoints and quotas — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/general/latest/gr/bedrock.html
33. Standard PayGo — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
34. Google Vertex not suitable for small production workloads in practice? Error 429 — Google Developer forums, 2026-02-19. https://discuss.google.dev/t/google-vertex-not-suitable-for-small-production-workloads-in-practice-error-429-resources-exhausted/332643
35. EC2 P7-VeraRubin and P7-Rubin GA — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-p7-verarubin-rubin-available/
36. Google Cloud and NVIDIA Announce General Availability of NVIDIA Vera Rubin Infrastructure — NVIDIA, 2026-10-21. https://blogs.nvidia.com/blog/google-cloud-vera-rubin-infrastructure/
37. GPU machine types — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/compute/docs/gpus
38. EC2 on-demand pricing JSON, US East (N. Virginia), Linux — AWS, 2026-12-03. https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia)/Linux/index.json
39. Accelerator-optimized pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/compute/pricing/accelerator-optimized
40. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
41. OpenAI GPT-6.2 Astra and GPT-6.2 Sol are now generally available on Amazon Bedrock — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/openai-gpt-6-2-astra-sol-amazon-bedrock/
42. Document history for the Amazon Bedrock User Guide — AWS, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html
43. Claude Fable 5.2 and Mythos 5.2 — Anthropic, 2026-11-09. https://www.anthropic.com/news/claude-fable-and-mythos-5-2
44. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
45. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
46. Introducing Amazon Ergo — About Amazon, 2026-12-01. https://www.aboutamazon.com/amazon-ergo
47. Amazon Ergo-1.0 model card — AWS Bedrock User Guide, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
48. Amazon-FMR/Ergo — Hugging Face, 2026-12-01. https://huggingface.co/Amazon-FMR/Ergo
49. Amazon Ergo — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
50. Amazon Ergo 1.0 providers — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/amazon/ergo-1.0
51. Amazon Ergo 1.0 Review: Benchmarks, Pricing and Our Tests vs Claude Opus 5.5 — AI/ML API blog (a reseller), 2026-12-01. https://aimlapi.com/blog/amazon-ergo-review
52. Agent Platform pricing (Google models) — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
53. Amazon Bedrock Gateway and smart routing (gated preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
54. New cost controls and smart routing in Amazon Bedrock — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs
55. AWS Steps Up to the Plate in AI at AWS re:Invent 2026 — eWeek, 2026-12-01. https://www.eweek.com/news/aws-reinvent-2026-keynote-ai/
56. Claude Managed Agents for Amazon Bedrock is now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
57. Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
58. 2026 AWS re:Invent News Briefing — About Amazon, 2026-12-03. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
59. AWS IAM agent and workload identity (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/
60. AWS Greenlight lets organizations trust AI agents with their most complex work — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents
61. AWS Continuum for agents (gated preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-continuum-for-agents-gated-preview/
62. Security Hub extends to Google Cloud — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/security-hub-gcp/
63. AWS Price List API, AmazonBedrockAgentCore — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockAgentCore/current/region_index.json
64. AWS re:Invent takeaways: provable security could unlock agents — SiliconANGLE, 2026-12-04. https://siliconangle.com/2026/12/04/aws-re-invent-takeaways-provable-security-could-unlock-agents-awsreinvent/
65. AWS Greenlight (Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview
66. Gemini Enterprise Agent Platform pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
67. Agent quotas — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas
68. Quotas for Amazon Bedrock AgentCore — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/bedrock-agentcore-limits.html
69. Model Armor — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/security/products/model-armor
70. Google completes acquisition of Wiz — Google Cloud blog, 2026-03-11. https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz
71. pypistats: strands-agents — pypistats.org, 2026-12-05 (accessed). https://pypistats.org/api/packages/strands-agents/recent
72. google-adk — PyPI, 2026-12-03. https://pypi.org/project/google-adk/
73. AWS re:Invent 2026 Data & AI Keynote transcript — The Singju Post, 2026-12-02. https://singjupost.com/aws-reinvent-2026-data-ai-keynote-w-dr-swami-sivasubramanian-transcript/
74. AWS Context is now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/
75. AWS goes all in on DuckDB to power analytics for the agentic era — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-athena-duckdb-faster-analytics-queries
76. Athena powered by DuckDB (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb
77. Redshift Serverless express configuration — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/redshift-serverless-express-configuration/
78. BigQuery release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
79. Quick Docs (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-docs-preview/
80. AWS Quick's new AI-native productivity tools — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work
81. Shared Kiro Crew — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/kiro-crew-shared-ai-agent-enterprise
82. Amazon Quick Suite pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/quick/pricing/
83. Kiro pricing — AWS, 2026-12-05 (accessed). https://kiro.dev/pricing/
84. Amazon wants you to forget it killed its last office suite so you'll try its new office suite — The Register, 2026-11-30. https://www.theregister.com/saas/2026/11/30/amazon-wants-you-to-forget-it-killed-its-last-office-suite-so-youll-try-its-new-office-suite/5313451
85. Amazon Q Business availability change (migration to Amazon Quick) — AWS documentation, 2026-12-05. https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qbusiness-availability-change.html
86. Stack Overflow 2026 survey: the AI coding agents devs use — Agentic Weekly, 2026-11-09. https://www.agenticweeklyhq.com/posts/stack-overflow-2026-survey-ai-coding-agents-what-developers-use
87. Gemini Enterprise editions — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/enterprise/docs/editions
88. Gemini Enterprise release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
89. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
90. AWS AI Factories now bring Anthropic and OpenAI models on-premises — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/
91. AWS and Anthropic extend partnership (Claude on-premises) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
92. AWS will let you run Claude on-prem so you don't have to trust Anthropic with your data — The Register, 2026-12-02. https://www.theregister.com/ai-and-ml/2026/12/02/aws-will-let-you-run-claude-on-prem-so-you-dont-have-to-trust-anthropic-with-your-data/5314063
93. AWS re:Invent 2026 day 3: Claude goes on-premises, Aurora learns to branch — iTWire, 2026-12-03. https://itwire.com/business-it-news/data/aws-re-invent-2026-day-3-claude-goes-on-premises-aurora-learns-to-branch-and-swami-sivasubramanian-says-agents-are-built-on-data
94. Amazon CloudFront is now available in the AWS European Sovereign Cloud — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/cloudfront-european-sovereign-cloud
95. Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
96. Google Distributed Cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/distributed-cloud
97. Sovereign cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/sovereign-cloud
98. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
99. AI cost governance — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/
100. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
101. Welcome to Gemini at Work 2026 — Google Cloud blog, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
102. Gemini Developer API pricing — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/pricing
103. AWS Marketplace agent mode now helps you assess, buy, and deploy solutions — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace/aws-marketplace-agent-mode-expansion
104. AWS Forward Deployed Engineering Competency for Services Partners — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/fde-competency-services-partners/
105. Understanding listing fees for AWS Marketplace sellers — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html
106. Tech Mahindra and Google Cloud Expand Strategic Partnership to Scale Agentic AI Across Global Enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
107. MUFG works with AWS to drive transformation toward an AI-native financial group — Amazon press release, 2026-12-01. https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption
108. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
109. Amazon Form 10-Q Q3 2026 — SEC, 2026-10-30. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm
110. Cloud Infrastructure Services Market, Q3 2026 Update — Synergy Research / TechInsights, 2026-10-30. https://techinsights.com/blog/global-cloud-market-q3-2026-growth
111. Models (Gemini API) — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/models
112. Google models (Agent Platform) — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models
113. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
114. LMArena Agent Index — BenchLeader, 2026-12-05 (accessed). https://www.benchleader.com/benchmarks/lmarena_agent_index
115. 2026 Q2 Earnings Call transcript — Alphabet, 2026-07-22. https://s206.q4cdn.com/479360582/files/doc_events/2026/Jul/22/2026_Q2_Earnings_Transcript.pdf
116. LMArena text results — Pydantic AI Model Registry, 2026-12-04. https://pydantic.dev/models/benchmarks/lmarena/
117. Introducing Gemini 4 Neon — Google, 2026-11-18. https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
118. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
