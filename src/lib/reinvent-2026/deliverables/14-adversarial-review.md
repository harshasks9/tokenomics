# Adversarial review and six direct answers

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Summary

Four independent reviewers critiqued every document in this study before it was finalized. Each took a deliberately hostile perspective:

- **An AWS CEO:** where is Google's analysis strategically naive?
- **An AWS principal engineer:** where are the technical comparisons misleading?
- **An enterprise CIO:** where does Google's argument ignore practical customer realities?
- **An independent investor:** where is Google confusing technological superiority with commercial superiority?

They raised 80 findings: 10 Critical (each changed a main conclusion), 52 Major (each changed a rating, number, priority or recommendation) and 18 Minor. The research appendix's own quality check added 15 items. Every finding was accepted in substance. A few were applied in modified form, and those are listed below. The corrections were made across all documents before publication.

The diagnosis survived. Google's self-inflicted frictions are real: quota headroom, price and lifecycle predictability, gated frontier models and churn. So is its gap in agentic and coding quality. Five things did not survive as first written:

- the framing of Google's commercial position;
- three claimed Google technical leads;
- the size and cause of two gaps;
- the order of the bets;
- part of the P0 list.

This document records what changed, then gives the explicit items and the six direct answers the mandate requires.

## How the review was run

- **Independence.** Each reviewer worked alone from the same brief. They read the mandate, the study conventions, all deliverables, the workload workbook and the ten research briefs. They checked claims against the evidence, not against the drafts' own reasoning.
- **What they hunted for.** Weak arguments, cherry-picked evidence, unsupported assumptions, confirmation bias toward Google, false parity, symmetry violations, wrong evidence labels and numbers that disagreed across documents. They also looked for the opposite error: places where the study was unfair to Google or overstated AWS. Several findings are of that kind.
- **Arithmetic checks.** The engineer rebuilt six of the eight workload models from the workbook's inputs, and every total matched. The problems were in how comparisons were set up, not in the arithmetic.
- **New evidence.** Reviewers fetched two primary pages to settle disputed facts: the Amazon Bedrock SLA [13] and Google's BigQuery release notes [19]. Both are cited where used.

| Perspective | Findings | Critical | Major | Minor |
|---|---|---|---|---|
| AWS CEO | 22 | 4 | 13 | 5 |
| AWS principal engineer | 20 | 2 | 12 | 6 |
| Enterprise CIO | 20 | 2 | 14 | 4 |
| Independent investor | 18 | 2 | 13 | 3 |
| Total | 80 | 10 | 52 | 18 |

## What the review changed

| Topic | First draft | After review | Findings |
|---|---|---|---|
| Google's commercial position | "Losing ground where enterprise AI money is being decided now" | Google Cloud is winning the infrastructure P&L and losing the model-vendor contest. In Q3 2026 it added $15.5B of revenue and $7.5B of operating income year on year, against AWS's $13.0B and $6.4B, and gained two points of share while AWS lost two (FACT; INDEPENDENT) [1][3][5][6]. Part of that is lumpy TPU hardware tied to Anthropic | INV-01, INV-03 |
| Why Google's API spend share fell | Model quality is the root cause | A contributing cause. Menlo's survey was fielded 8–26 September 2026, before any Gemini 4 release, so it cannot separate quality from enterprise availability [7] | INV-02, CEO-22 |
| AWS and frontier models | AWS "conceded the frontier-model race" and "does not own the frontier model" | AWS has separated its cloud from any single model. It holds equity in the two labs that take about 86% of measured API spend. Its constraint is roadmap control and model margin, not growth | CEO-03, INV-12 |
| Latency | "Google is ahead in model latency" | Removed. Artificial Analysis first-token figures are not effort-matched, and Ergo and Opus at low effort are faster. What remains: Gemini 4 Live's 0.39 s to first audio, on the Gemini API only | AWSPE-02, INV-16 |
| Accelerators | "Silicon that is available today (Ironwood)" | Both clouds have current custom silicon GA in US regions only, and both say capacity is constrained. Google's lead is scale-up domain size. On reserved windows the price is at parity: $1.77 against $1.82 per FP8 PF-hour (ESTIMATE) [22][43] | AWSPE-03, AWSPE-10, CEO-20 |
| Quota | Google starts "15x to 60x below" Bedrock | The mechanisms differ: a hard per-account limit against a priority threshold that is "not a hard cap". Depending on tier, Google is indicatively 3x to 60x lower. The real evidence is documented 429 errors and "supply constrained" [15][16] | AWSPE-05, CIO-13, CEO-19 |
| Claude cost per task | Google's endpoint costs "1.2x to 2.7x" Bedrock, because of cache pricing | One five-day window. The range mixes effort levels: 1.17x at Opus Max, 2.7x at low effort. Cache prices are identical on all channels, so the cause is unexplained. In the same runs Bedrock had a 3.2% error rate against Google's 0%. The finding must be reproduced before it drives pricing [9][10] | AWSPE-01, CEO-10 |
| Gemini prices | Carbon and Argon "doubled" | A 50% launch promotion ended on 2026-11-30 against an unchanged $4/$20 list, the same as Opus 5.5. The genuine increases are the Flash list rise on 2027-01-01 and billing for failed long outputs [17] | INV-06, CIO-14 |
| Workload cost ratios | List price against list price | Each ratio now shows the AWS-only discount that erases Google's lead, because AWS-primary buyers draw Bedrock spend down against signed commitments. Other changes: W8's cross-cloud case carries an AWS egress sensitivity. W5 is a Google win of 1.6x to 1.8x, not "parity with three changes". W7 training is too close to call. | CIO-01, CIO-02, CEO-05, AWSPE-09, AWSPE-12, AWSPE-13 |
| Bets | Six bets, led by knowledge workers from Workspace | A foundation move comes first: a Gemini lead on agentic work, at scale, on GA terms, and not on Bedrock. Then five bets, led by TPU beyond Google Cloud. Voice becomes a P1 product play | CEO-01, CEO-04, CEO-07, CEO-17, CIO-02, INV-08 |
| P0s | Six P0s, including Japan in-country Gemini | Japan moves to P1: MUFG is an AWS win, with no evidence that Google competed. TPU 8 GA or a public reset becomes P0. P0-2 becomes a policy rather than a price level. The 2027 capacity allocation (D1) is set on margin per accelerator-hour. The Claude cost-per-task P0 is verify-first | CEO-08, CEO-09, CIO-06, CIO-07, CIO-08, INV-07, INV-09, INV-10 |
| Symmetry | Several tests applied to AWS only | Now applied to both sides: MLPerf coverage, backlog concentration, Anthropic dependence, the capital cycle, unpublished on-premises prices and the uptime SLA (Bedrock 99.9% against Google 99.5%). The claim that Bedrock is the only catalog with both labs was wrong: Microsoft Foundry also carries both [25] | AWSPE-08, AWSPE-14, CEO-12, CEO-13, CIO-12, INV-04, INV-05, INV-11, INV-13 |

### Findings applied in modified form

- **INV-07: move price predictability (P0-2) to P1.**
  - Partly accepted. The *level* of Flash prices is now decided on December data, by 2026-12-28.
  - The *policy* stays P0, because two dated changes hit existing customers within 30 days: the Gemini API's automatic routing of Argon requests to Carbon from 2026-12-15 [18], and the Flash list increase on 2027-01-01. The policy is: no silent substitution, an end to billing for failed outputs, and six months' notice.
- **CIO-07: price for life for every customer.** Adopted going forward: prices change only on new model versions. The pending Flash change goes through the December data gate instead.
- **CEO-11: a "who else benefits" column on every action.** Applied as one line per bet and per P0, not per action row.
- **CIO-05: onboarding cost for a first Google workload.** Added as [INPUT] rows, because the evidence base has no values to put in them.

### What survived

- Claude list-price parity across all three channels.
- Google's 50% Claude batch advantage.
- AWS's exclusive third-party distribution of OpenAI Frontier.
- Google's gap in agentic and coding quality.
- Google's price-predictability and churn problems.
- Most of the P0 list.
- Google's lead in scale-up domain size.
- Gemini on Google Distributed Cloud shipping a year ahead of AI Factories with Claude.
- AWS's dated-commitment record: no outright misses, with silicon dates met.

The ledger totals in `04` and the matrix rating changes in `03` reflect the corrections.

## Perspective 1: AWS CEO

**The question:** where is Google's analysis strategically naive?

**The verdict:** the diagnosis is sound, but the response was ranked on whether AWS *could* copy each Google asset, not on whether AWS *needs* to.

- **AWS does not need to answer Workspace.** It bills the tokens and seats behind whichever surface wins. Claude Enterprise seats are sold through AWS Marketplace, and Quick serves about 100,000 Allianz users (OTHER-CLAIM). The study had no Workspace penetration data, and its only knowledge-worker workload (W3, a Microsoft 365 estate) favored AWS.
- **Three bets were not structural.** Intelligence without migration is fought inside the AWS estate. Anthropic has already agreed to on-premises Claude through AWS AI Factories [30]. One OpenAI release on Bedrock could close the voice gap. Each is a 6–12 month lead at best.
- **Missing from the draft: the one move AWS cannot answer through distribution.** That move is a Gemini lead on agentic work, available at scale and absent from Bedrock. TPU capacity for labs before Trainium4 matters for the same reason.
- **Several recommended moves would be welcome at AWS:**
  - price concessions on Claude, which benefit Anthropic, whose stake Amazon carries at about $238.7B against $18B invested (ESTIMATE, H) [2];
  - Gemini sold through AWS Marketplace, which keeps AWS as the procurement system of record;
  - holding prices down on capacity Google says is short.
- **Six P0s drawing on one short pool is a wish list, not a sequence.** Capacity allocation now gates the rest.

## Perspective 2: AWS principal engineer

**The question:** where are the technical comparisons misleading?

**The verdict:** the arithmetic holds; the setups did not. Several headline comparisons did not match on model, effort level, metric, purchase shape or quota mechanism, yet the INDEPENDENT label made them look firmer than they were.

- **Latency, available silicon and quota did not survive as written.** See the table above.
- **The Claude cost-per-task P0 rested on one unreproduced window.** Its stated cause, cache pricing, is impossible, because cache prices are identical on all three channels [17].
- **Trainium2 does have APAC presence.** The ledger said it had none, but it is listed in Tokyo, Mumbai, Hyderabad and Melbourne.
- **The study tested Ergo for verbosity and speed but not Gemini.** By the same test, no Gemini 4 model is on Artificial Analysis's cost frontier [8].
- **Errors that were unfair to Google:**
  - W7 assumed Trainium3 reaches 35% FP8 utilization in training, which no evidence shows.
  - The Artificial Analysis premium sensitivity overshot its own mechanism.
  - W5's "parity" case removed AWS costs without replacing them.
- **Bedrock has a published 99.9% uptime SLA; Google's is 99.5%** [13][14]. Neither commits to latency for current frontier models.

## Perspective 3: Enterprise CIO

**The question:** where does Google's argument ignore practical customer realities?

**The verdict:** the diagnosis of Google's weaknesses is, if anything, understated from a regulated buyer's seat. The analysis was weakest where it priced the decision.

- **Commitments decide.** For an AWS-primary enterprise, Bedrock spend draws down a commitment already signed. Google spend is new budget. List-against-list ratios therefore favor Google in exactly the accounts its bets target. The workload document now shows the AWS-only discount that erases each Google lead.
- **Cross-cloud is not free.** BigQuery cross-cloud queries can move data out of AWS. Google's own release notes say cross-cloud caching "helps reduce cross-cloud egress costs" and is "disabled by default" [19]. AWS, not Google, bills that egress.
- **A second control plane is a cost.** A regulated CIO keeps AWS IAM, CloudTrail and the existing SIEM as the system of record. Google has to work under that control plane, not replace it.
- **Becoming a Google customer has a cost the model did not include.** It covers vendor risk review, contract terms, a landing zone, identity federation, log export, skills and support onboarding. Weeks to production now explicitly exclude procurement.
- **The draft fixes left risk with customers:**
  - the "new" 12-month lifecycle policy was Google's existing policy;
  - price locks went only to committed buyers and could be withdrawn;
  - higher quota defaults would raise 429 risk for existing customers without service credits.
- **Japan's banks are governed by FSA supervision and FISC guidelines.** The study did not research them. MUFG was an AWS win, not a documented Google loss [31].

## Perspective 4: Independent investor

**The question:** where is Google confusing technological superiority with commercial superiority?

**The verdict:** the opposite error was the larger one. The study read Google's commercial position almost entirely through one survey of model-API spend, published by an Anthropic investor. In doing so it missed that Google Cloud is winning the infrastructure P&L.

- **Audited results point the other way.** Google Cloud added more revenue and operating income than AWS year on year and grew backlog 3.6x against 2.9x [1][3]. Its margin rose 12.5 points, against 4.1 for AWS.
- **TPU system sales are undisclosed and lumpy.** On a trend-break estimate they are at most $4.2–5.9B of Q3 revenue (ESTIMATE, L). That is evidence of TPU demand, not of platform consumption.
- **Concentration was tested for AWS only.** Applying the same method to Google, lab-linked deals may be up to about 55% of its backlog (ESTIMATE, L). The 2027 Broadcom ramp is "dependent on Anthropic's continued commercial success" [24].
- **Benchmark leadership leaked into commercial claims.** It showed up in the latency lead, the defensibility of cost per task, and the time to impact for voice.
- **Prices may be managing margin and scarce capacity.** Holding them spends scarce TPUs on the lowest-margin tokens. December's post-promotion data will show the elasticity before the Flash decision is due.
- **TPU 8 meets the plan's own P0 test.** It is a dated public promise falling due within 30 days, and the 2027 hardware backlog depends on it [23][21].

## Explicit items

### Where AWS's path dependency is actually an advantage

- **Equity-backed lab demand.**
  - Amazon has invested $18B in Anthropic and $50B in OpenAI.
  - It holds at least $238B of the two labs' compute commitments.
  - Its backlog has a 6.1-year weighted life, against just over 55% of Google's converting within 24 months [2][27][28][4].
- **Neutrality earns lab consent.** Anthropic agreed to on-premises Claude through AI Factories [30]. AWS is OpenAI's exclusive third-party distribution provider for OpenAI Frontier [29]. Google competes with both labs and has neither.
- **The incumbent contract.** Bedrock and Marketplace purchases draw down commitments customers have already signed (AWS-CLAIM). AI becomes an extension of existing identity, audit and procurement, which pushes the CIO's marginal adoption cost toward zero.
- **Utility-grade terms.**
  - Hard published quotas: 30M tokens per minute for Opus 5.5 cross-region.
  - A 99.9% uptime SLA.
  - jp. and au. residency profiles for the newest Claude models.
  - Self-serve, priced Capacity Blocks [13][15].
- **Regulated incumbency.** In Japan's Government Cloud, AWS hosts 1,564 municipalities against Google's 8 [41][44]. MUFG named AWS "one of its primary AI providers" [31].

### Where Google's own path dependency is a disadvantage

- **It competes with the labs it hosts.** Google offers no OpenAI proprietary models and no on-premises Claude. TPU sales to Anthropic strengthen Gemini's main rival and raise the value of Amazon's stake.
- **A shared TPU pool.**
  - "Just over half" of 2026 ML compute goes to Cloud (GOOGLE-CLAIM).
  - Quotas, in-country serving, training, external TPU sales and consumer launches compete for the same chips.
  - Neon is gated to "verified enterprise customers in select regions" [35].
- **Consumer-first release order.** Gemini 4 Live launched on the Gemini API, not Agent Platform. Argon was deprecated there after about 10 weeks and auto-routes to Carbon from 2026-12-15 [18].
- **DeepMind's release cadence becomes customers' revalidation cost.**
  - Model retirements every 12–16 months.
  - Parallel Flash lines, with Flash 3.6 and 3.7 retiring after 5–6 months.
  - Top-level renames: Vertex AI and Gemini Code Assist.
- **A JAX-first TPU software stack.** PyTorch shops face a migration of their own.

### Where Google's narrative has also exceeded its delivery

- **Ironwood.** Announced as "GA in the coming weeks" on 2025-11-06, called "available" in between, and reached GA on 2026-03-31 in one public zone [21].
- **TPU 8t and 8i.** Promised "GA later this year" on 2026-04-22 [23]. They have no release-note entry, price or zone as of 2026-12-05.
- **Gemini 4 Neon.** Described as GA but gated. Gemini 3 and 3.1 Pro never reached GA on Vertex.
- **Undefined adoption claims.** ">100M seats sold … across all AI services" and "about 90% of the Fortune 100" have no definition. The defined anchor is 8M+ paid Gemini Enterprise seats [37].
- **Spend controls.** Real-time spend caps were announced, yet a user reported a 20-minute budget alert firing 10 hours late on a $76K bill (OTHER-CLAIM).
- **Capacity.** "AI Hypercomputer" messaging sits against developer reports of shared-pool 429 errors.

### Where AWS could neutralize Google's advantages within 12–24 months

- **Claude batch.** Bedrock already sells batch for older Claude models. Extending it to the 5.5 models is a pricing decision, and it would remove most of Google's measured workload wins.
- **On-premises frontier AI.** AI Factories with Claude has a reported 3–6 month lead time. A published price, SLA and country list would close Google's delivery lead by mid-2027.
- **Cross-cloud control plane.** AWS already reaches into Google Cloud and Azure through Security Hub, Systems Manager, Credential Broker and Interconnect multicloud. Google's cross-cloud Agent Gateway is in limited preview.
- **Silicon.**
  - Trainium4's planned scale-up of about 1,152 chips would cut the domain-size ratio from 64x to 8x. It is due in H2 2027 and has not taped out.
  - External Trainium sales are planned by the end of 2027 [32].
- **Voice.** One top-five speech model on Bedrock would close the model gap for real-time voice [36].

### Where Google has superior technology but inferior commercial execution

| Technology lead | Commercial gap |
|---|---|
| **TPU pods.** 9,216-chip pods against 144-chip UltraServers | Public zones only in us-central1, slices above 2,048 chips through the account team, and about 4.5 GW of named anchor-lab capacity against AWS's about 7 GW |
| **Gemini 4.** LMArena text #1–3 and tied second on Artificial Analysis | 9% of measured enterprise API spend, measured before Gemini 4 shipped. Neon is gated, there is no Gemini 4 latency SLO, and Live is not on Agent Platform [7][8][35] |
| **Gemini on Google Distributed Cloud air-gapped.** GA since 2025-08-28 [38] | No published price, lead time or SLA, and the Japan offer is a trial |
| **In-warehouse AI.** BigQuery's cross-cloud connections are GA | Cross-cloud pricing is unpublished, egress is unaddressed, and caching is off by default [19] |
| **Serving cost.** Google claims a 78% fall in Gemini serving unit cost over 2025 (GOOGLE-CLAIM) | No Gemini model is on Artificial Analysis's cost-per-task frontier, and Flash list prices are rising [37][8] |

### Where there is insufficient evidence to draw a conclusion

- **Negotiated terms.** Enterprise discount and private-pricing terms on both clouds, Marketplace drawdown rules, and whether Bedrock third-party model spend counts toward commitments.
- **Reliability in practice.**
  - The quotas actually applied to new accounts.
  - Claude-on-Vertex quotas.
  - 429 and availability rates on either cloud.
  - Support terms and quality, which were not researched at all.
- **Hardware economics.**
  - TPU system revenue and margin.
  - The lab share of Google's backlog.
  - Alphabet's equity position in Anthropic.
  - Bedrock revenue and margin.
- **Same-model silicon comparisons.** There is no same-model TPU against Trainium test and no independent training utilization at scale for either chip. Trainium has no MLPerf result; Ironwood's MLPerf Training v6.1 result (missed in this study and corrected on 2026-12-06) is at parity with GB300 [45].
- **Gemini 4-era demand.** Enterprise spend share after Gemini 4 shipped, and price elasticity after the promotion ended on 2026-11-30.
- **Regulated Japan.** Whether the newest AI services on either cloud meet FSA and FISC requirements and appear in ISMAP.
- **Cross-cloud data volume.** How much data BigQuery cross-cloud queries move out of AWS in practice.

## Six direct answers

### 1. What should Google genuinely be worried about?

**AWS has made "good enough inside my existing contract" the default for enterprise AI, and Google's own record gives risk committees a reason to accept it.**
- An AWS-primary enterprise can get both leading labs' models, agent governance, in-country Claude in Japan and Australia, hard quotas and a 99.9% SLA.
- It can pay for all of this from commitments it has already signed.
- Against that, Google's price changes, model churn, gated frontier models and documented 429 errors are exactly what a risk committee blocks on.

**Google's growth engine and its main model rival are the same company.**
- TPU system sales, the Q4 2025 backlog step-up and the 2027 Broadcom ramp all depend on Anthropic's continued success [24].
- Meanwhile Anthropic takes the enterprise API spend Gemini needs: 55% against 9% in a survey fielded before Gemini 4 (Menlo is an Anthropic investor) [7].

**Capacity is short on both clouds, but Google's shortage shows up exactly where platforms are chosen.** It appears as gated models and thin headroom during proofs of concept.

### 2. What is AWS getting fundamentally right?

**It has separated its cloud business from any single model.**
- AWS rents frontier intelligence and holds equity in the two labs that take about 86% of measured API spend.
- It has secured their compute demand with multi-year commitments.
- It grew 39.3% at a 38.7% margin without a frontier model of its own [1].

**It treats AI as an extension of the contract, identity, audit and commitments the customer already has.** It offers model choice inside one vendor relationship, which model-risk teams value as diversification without new third-party risk.

**It sells infrastructure terms buyers can plan around.**
- Published hard quotas, an uptime SLA and residency profiles.
- Priced Capacity Blocks.
- Silicon delivered on its announced dates.
- Trainium3 at price parity with Ironwood on reserved windows.
- Claude prices that held or fell while Google's moved.

### 3. What is AWS promising that customers should scrutinize?

Customers should ask for GA dates, regions, prices and quotas in the contract.

| Promise | Why it needs scrutiny |
|---|---|
| **Ergo** | AWS claims more than 400 tokens/s. Artificial Analysis measured about 300 on 2026-12-05, and OpenRouter's launch-week median was 147 [11][12]. Its coding benchmarks are AWS's own [42]. Turbo mode is in limited preview. |
| **Trainium economics** | "More than 2x tokens per dollar against GB300" rests on one AWS-assisted study of one model [20]. Trainium3 is "nearly fully subscribed" [33]. Trainium4 has not taped out. |
| **The agent trust stack** | IAM agent identity, Greenlight, Bedrock Gateway budgets and agent discovery are in preview, mostly without prices or region lists [39][40] |
| **AI Factories** | No price, SLA, country list or production customer [30] |
| **Bedrock Gateway** | Cross-cloud support is promised for "next year" |
| **Smart routing** | AWS claims 40–50% savings |
| **">300,000 Bedrock customers"** | No published definition |
| **Contract terms** | The quota actually applied to a new account. 45-day Legacy periods and higher-priced extended access for newer models. Claude 5.x reserved capacity, which is "contact sales". |

### 4. Where is AWS structurally constrained?

**Roadmap control and model margin, not growth.**
- Anthropic and OpenAI set the price, lifecycle and on-premises availability of the models customers most want.
- Lab features can reach other clouds first. Claude Fable 5.2 fast mode launched on Google Cloud and Microsoft Foundry, not AWS [26].

**Concentration.** Lab commitments are about 40% of AWS's backlog, or about 15% of its run-rate when straight-lined (ESTIMATE, M). Google carries a comparable Anthropic concentration.

**Capital.** Amazon guides about $220B of 2026 capex, and trailing-twelve-month free cash flow is −$42.4B [2]. Its Anthropic stake partly offsets this, and Alphabet's cycle is similar.

**Scale-up.** Its largest domain is a 144-chip UltraServer, and cross-rack bandwidth is weaker. This holds at least until Trainium4.

**Other limits.**
- Capacity is short through 2027 [34].
- Its newest silicon is in US regions only.
- It cannot offer Gemini, and it has no office suite.

### 5. What does Google need to fix immediately?

| By | Action | Trade-off |
|---|---|---|
| **Before 2026-12-15** | Make the Gemini API's Argon-to-Carbon auto-route opt-in, or defer it. Publish a no-silent-substitution rule. End billing for failed long outputs | Higher serving cost on older models |
| **By 2026-12-19** | Allocate 2027 capacity by revenue and margin per accelerator-hour. Set a fixed multi-year tranche for anchor labs and external TPU sales, and floors that D1 cannot reallocate for existing committed customers. Publish per-model, per-region quotas, a 429 rate and an uptime SLA that matches 99.9% | Strategic uses with no near-term revenue lose priority |
| **By 2026-12-28** | Decide the Flash price on December data. Adopt a forward policy: six months' notice, and prices change only on new model versions | Google loses price as a tool for rationing capacity |
| **By 2026-12-31** | Ship TPU 8 GA, or reset the date publicly | A reset costs credibility now; a silent miss costs more |
| **Within 30 days** | Reproduce the Claude cost-per-task measurement before conceding anything on price, and fix the Opus 5.5 batch price page | — |
| **This quarter** | Publish dates to ungate Neon, a Gemini 4 latency SLO, and Gemini 4 Live GA on Agent Platform | — |

Agentic and coding quality has no 90-day fix. It needs sustained funding, and it competes for the same TPUs.

### 6. What game should Google play that AWS would find difficult to win?

**Be the model AWS cannot sell.** Make Gemini the best model for agentic work, available at scale on GA terms, and keep it off Bedrock. AWS cannot answer that through catalog breadth, procurement or price.

**Be the merchant for scale.** Sell TPU pod-scale capacity and systems to labs and large buyers before external Trainium sales (end-2027) and Trainium4 (H2 2027) arrive.
- Allocate chips by margin per accelerator-hour.
- Disclose the Anthropic concentration rather than treat it as a hedge.

**Be the most dependable model supplier.** Offer contractual guarantees AWS cannot give for third-party models:
- version longevity;
- price fixed for the life of a version;
- in-country processing;
- the same weights on premises.

Make that model easy to buy and run under the customer's existing AWS controls.

**Avoid** fighting inside AWS-resident data estates, regulated incumbency and procurement, where the installed base decides. Avoid price wars on Claude.

**Trade-offs:**
- The model lead, the quota fix and merchant TPU sales all draw on one TPU pool.
- Long-term support raises serving cost.
- Selling capacity to labs funds Gemini's rivals.

## Sources

1. Amazon.com Announces Third Quarter Results — Amazon IR, 2026-10-29. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
2. Amazon.com Form 10-Q for the quarter ended 2026-09-30 — SEC EDGAR, 2026-10-30. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm
3. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
4. 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
5. Cloud Infrastructure Services Market, Q3 2026 Update — Synergy Research / TechInsights, 2026-10-30. https://techinsights.com/blog/global-cloud-market-q3-2026-growth
6. Worldwide market share of leading cloud infrastructure service providers (Synergy Q1 2026) — Statista, accessed 2026-12-05. https://www.statista.com/chart/18819/worldwide-market-share-of-leading-cloud-infrastructure-service-providers/
7. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
8. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
9. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
10. Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
11. Amazon Ergo — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
12. Amazon Ergo 1.0 providers — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/amazon/ergo-1.0
13. Amazon Bedrock Service Level Agreement — AWS, page dated 2023-10-04 (fetched 2026-12-05). https://aws.amazon.com/bedrock/sla/
14. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
15. Amazon Bedrock endpoints and quotas — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/general/latest/gr/bedrock.html
16. Standard PayGo — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
17. Agent Platform pricing: Gemini and Google models — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
18. Models (Gemini API) — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/models
19. BigQuery release notes — Google Cloud docs, fetched 2026-12-05 (entries 2026-11-02 and 2026-11-25). https://docs.cloud.google.com/bigquery/docs/release-notes
20. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
21. Cloud TPU release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
22. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
23. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
24. Broadcom Inc., Form 8-K — SEC, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
25. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Microsoft, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
26. Claude Fable 5.2 and Mythos 5.2 — Anthropic, 2026-11-09. https://www.anthropic.com/news/claude-fable-and-mythos-5-2
27. Anthropic and Amazon expand collaboration for up to 5 GW of new compute — Anthropic, 2026-04-20. https://www.anthropic.com/news/anthropic-amazon-compute
28. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
29. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
30. AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
31. MUFG works with AWS to drive transformation toward an AI-native financial group — Amazon press release, 2026-12-01. https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption
32. Amazon Q3 Earnings Call Full Transcript (AI-assisted translation) — iTiger, 2026-10-29. https://www.itiger.com/news/1163291845
33. Amazon (AMZN) Q1 2026 Earnings Call Transcript — The Motley Fool, 2026-04-29. https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/
34. Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/
35. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
36. Speech to Speech leaderboard — Artificial Analysis, accessed 2026-12-05. https://artificialanalysis.ai/speech-to-speech
37. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
38. Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
39. AWS Greenlight (Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview
40. Amazon Bedrock Gateway and smart routing (gated preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
41. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
42. Amazon Ergo-1.0 model card — AWS Bedrock User Guide, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
43. Amazon EC2 Trn3 UltraServers — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/instance-types/trn3/
44. Government cloud provider counts (column) — issoh, accessed 2026-12-05. https://www.issoh.co.jp/md/column/16643
45. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
