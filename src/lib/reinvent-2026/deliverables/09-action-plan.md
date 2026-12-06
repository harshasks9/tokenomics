# 30/60/90-day action plan

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Bottom line

- **Six P0s, led by one gating P0. All are fixes, not bets.** Each meets the P0 test: business lost now, or a dated change that hits existing customers within 30 days.
  1. Capacity, quota and reliability terms (P0-1). This is the gating P0. The other P0s and the bets draw on the same capacity, and D1 allocates it.
  2. Price and lifecycle predictability policy (P0-2): no silent model substitution, no billing for failed outputs, 6 months' notice of price changes, and prices changed only on new model versions.
  3. Enterprise-ready frontier models (P0-3), sequenced behind the D1 floors.
  4. Claude cost per task on Agent Platform: verify within 30 days, then fix (P0-4).
  5. TPU 8 GA or a public reset by 2026-12-31 (P0-5).
  6. Agentic and coding model quality and efficiency (P0-6), a contributing cause of Google's lost API spend share.
- **Japan in-country processing moves to P1.** MUFG is an AWS win (AWS-CLAIM, H), and nothing shows that Google competed. A 30-day gate promotes it to P0 only if Google's deal records show in-country frontier processing as a recorded blocker.
- **The foundation move and the bets in `08-asymmetric-bets.md` start as P1.** The foundation move is a Gemini lead on agentic work, available at scale on GA terms and not on Bedrock: P0-6 together with P0-1 and P0-3. The five bets follow in rank order:
  1. TPU beyond Google Cloud (BET-3).
  2. Knowledge workers in existing Workspace estates (BET-1).
  3. Cost per successful task (BET-6).
  4. Sovereign and on-premises AI on Gemini weights (BET-4).
  5. Intelligence without migration, in multicloud estates (BET-2).

  Real-time voice (BET-5) is now a P1 product play. Nothing scales until the P0s land.
- **Four dates fall in the next 26 days:**
  - 2026-12-15: publish the no-silent-substitution rule, and make the Gemini API's Argon auto-route to Carbon opt-in or defer it (P0-2). *Trade-off:* a deprecated model keeps serving longer.
  - 2026-12-19: the 2027 capacity allocation (D1). It ranks claimants by margin per accelerator-hour, fixes a multi-year tranche for anchor-lab and external TPU capacity, and sets floors for committed customers. *Trade-off:* strategic uses without near-term revenue lose priority.
  - 2026-12-28: the Flash price level (D2), decided on December data. *Trade-off:* margin and rationing now, against trust later.
  - 2026-12-31: TPU 8 GA or a public reset (D3, P0-5). *Trade-off:* a reset costs credibility now; a silent miss costs more in January.

  Letting any of these dates pass silently is itself a decision, and the worst option.
- **Six concessions fund the plan:**
  1. OpenAI's proprietary models.
  2. A large open-weight model.
  3. On-demand list price for older GPUs.
  4. Japan municipal infrastructure migration.
  5. Replacing Amazon Connect as a platform.
  6. Infrastructure presence in Vietnam and the Philippines.
- **Eleven things to stop.** The biggest are launch promotions that end in a step-up, parallel short-lived model versions and top-level renames.
- **The largest risk to the plan is one shared TPU and GPU pool.** P0-1 (quotas and floors), P0-3 (Neon ungating), P0-5 and BET-3 (external TPU sales), P0-6 (model training) and BET-6 all draw on it. Google's price increases may partly ration that pool (HYPOTHESIS, M), so holding prices adds demand to it. Without D1, the most recent large deal sets the allocation by default.

## How to read this plan

- **Dates.** Day 0 is 2026-12-05. Day 30 is 2027-01-04, day 60 is 2027-02-03 and day 90 is 2027-03-05.
- **IDs.** Actions are numbered by category:
  - PE: Product and engineering.
  - CM: Commercial.
  - GT: Go-to-market.
  - EC: Ecosystem.
  - EX: Executive engagement.

  Gap IDs (GAP-01 to GAP-23) come from `06-gap-register.md`. Bet IDs (BET-1 to BET-6) come from `08-asymmetric-bets.md` and are stable identifiers; the ranks are in `08`. "All" in a Bets column means all five ranked bets. Decision IDs (D1–D7) are in section 6.
- **Owners and targets.**
  - Accountable owners are functions, never people.
  - Where a baseline or target needs Google-internal data, the plan writes `[INPUT: …]` and states the direction of change.
  - Public baselines are given where they exist.
- **Who else benefits.** Each P0 names any gain to AWS or Anthropic. Several fixes help a rival as well as Google.
- **Labels.** (FACT), (AWS-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE) and (HYPOTHESIS), with confidence H, M or L where it is not obvious. Menlo Ventures, cited for spend shares, is an Anthropic investor, and its fieldwork (8–26 September 2026) predates every Gemini 4 release and the recent price changes. For Artificial Analysis (AA), rank order is H and exact values are M.

## 1. Principles

### Priority definitions

| Priority | Definition (mandate §11) | Test applied in this plan |
|---|---|---|
| P0 | Actively losing material business; immediate intervention | Public evidence shows business lost or at risk now. That means a management statement, a measured loss of share, a named competitive loss, or a dated change that hits existing spend within 30 days. Every P0 cites that evidence, and has an accountable function, a measurable outcome and 30/60/90-day milestones |
| P1 | Significant competitive risk or revenue opportunity | A material risk or opportunity without evidence of loss now. Most bet enablers sit here, because a bet is an opportunity, not a loss |
| P2 | Longer-term structural investment | Payoff beyond 12 months, or the evidence base is thin |
| Deliberately concede | Not worth pursuing given the opportunity cost | The cost of competing exceeds the value, or the block is contractual. Each concession names what Google does instead and what would reopen it |

### How the actions were ordered

1. **Capacity gates everything.** P0-1 and D1 come first. P0-3, P0-5, P0-6, BET-3 and any price hold all add demand to the same short pool, so their timing follows the D1 allocation.
2. **Fix before bet.** A gap that gates several bets ranks above any single bet. The dependency matrix in `08` section 4 shows that GAP-03 (capacity), GAP-04 (price predictability), GAP-06 (frontier availability) and GAP-01 (model quality) each affect at least three of the five ranked bets. GAP-03 affects all five.
3. **Irreversible dates first.** Some dates cannot be recovered once they pass: the Argon auto-route on 2026-12-15, the TPU 8 GA promise for 2026, the Flash list increase on 2027-01-01 and the end of the Code Assist entitlement on 2027-03-31. They come first.
4. **Name the resource conflict and the beneficiary.** Where two actions draw on the same TPUs or the same model team, the plan routes the choice to a leadership decision. Where a fix also helps AWS or Anthropic, the P0 says so.
5. **Do not copy AWS.** No action matches an AWS launch feature for feature where Google's structure does not support winning.
6. **Measure on public or verifiable evidence where possible.** Where internal data is needed, the plan asks for it rather than assuming it.

### Where this plan differs from earlier priorities

The first drafts of this plan and of `13-customer-consequences.md` rated several moves P0 that fail the stricter test above. After the adversarial review (`14-adversarial-review.md`), this plan downgrades five of them and raises three items to P0. `13` now uses the same priorities.

| Move | Earlier rating | This plan | Reason |
|---|---|---|---|
| In-country Gemini 4 in Japan | P0 (13 and first draft) | P1 with a 30-day gate (PE-04) | Named AWS win in Japanese financial services; no public evidence that Google competed. MUFG called AWS "one of its primary AI providers" and runs Claude through Bedrock (AWS-CLAIM, H) [1]. The like-for-like Google answers are Claude processed in-country on Agent Platform (EC-01) and Gemini 4 Carbon or Neon in Japan. Hydrogen alone is not like-for-like: it scores 54 on the AA index against Opus 5.5's 59 (INDEPENDENT, M) [32] |
| In-country Gemini 4 Hydrogen in Sydney | P0 (13) | P1 (PE-05) | AWS is better served in Australia, but the evidence names no lost or at-risk Google deal. Capacity for a second country would compete with Japan (PE-04) and P0-1. Promote to P0 if [INPUT: Australian deals lost on residency] shows losses |
| Pay-as-you-go in-India Gemini Flash | P0 (13) | P1 (PE-05) | Google already leads on in-country processing of current models in India (13). The risk is price and the Provisioned Throughput entry ticket, which CM-01 and PE-05 address |
| Publish the Claude 5.5 Singapore status | P0 (13) | P1, done within 30 days (PE-05) | It is a documentation correction, not a loss of business. Do it fast because the current pitch may overstate availability |
| KDDI Gemini-on-GDC to GA | P0 (13) | P1 (EC-02) | Japan's public sector is a Medium-severity gap (GAP-13). AWS's incumbency is not a live deal loss. A partner GA cannot complete in 90 days |
| Agentic and coding model quality | Critical gap (06), not a 13 move | P0 (P0-6) | It is a contributing cause of the measured spend-share decline (GAP-02). The Menlo survey (Menlo is an Anthropic investor) was fielded before any Gemini 4 release, when Google's newest Pro-tier model was in Preview, so the data cannot separate model quality from enterprise availability (HYPOTHESIS, M). P0-3 addresses the availability half. Quality stays P0 because it is the foundation move in `08` |
| TPU 8 GA or a public reset | P1 (EX-03, first draft) | P0 (P0-5) | A dated commitment, "GA later this year", falls due on 2026-12-31, and TPU 8 is not on the price sheet [43][44]. BET-3, the first-ranked bet, depends on it |
| No silent model substitution | P1 (PE-09, first draft) | P0, inside P0-2 | From 2026-12-15 the Gemini API routes Argon requests to Carbon at Carbon rates [41]. That is a dated change that hits existing customers within 30 days |

## 2. Actions by category

The P0 rows are summarized here and detailed in section 3.

### Product and engineering

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| PE-01 | P0 | GAP-03 | All | Publish per-model, per-region limits for Pro-class Gemini and Claude on Agent Platform, and a measured 429 rate. Publish a 429 and availability SLO with service credits for committed customers, and match Bedrock's 99.9% uptime SLA for committed customers (Google's is 99.5%). Give existing committed customers a capacity floor that D1 cannot reallocate during their term. Raise Standard PayGo defaults for verified enterprise accounts on Pro-class models. Offer a short, low-commitment Provisioned Throughput trial. Publish a target for quota approval time | Less allocation flexibility and direct financial exposure when capacity is short. Higher defaults compete with external TPU sales | EX-01 (D1) |
| PE-02 | P0 | GAP-06, GAP-05 | BET-1, BET-2, BET-4, BET-6, voice play | Make the frontier enterprise-ready. Publish Neon's ungating date and ungate behind the D1 floors. Extend the latency SLO to Gemini 4. Bring Gemini 4 Live to Agent Platform with GA terms. Support long decodes on the v1 API | Earlier GA raises safety and capacity risk; ungating Neon adds demand to the pool P0-1 protects | PE-01, D1 |
| PE-03 | P0 | GAP-07, GAP-14 | BET-1, BET-2 | Claude cost per task: verify, then fix. Within 30 days, reproduce the Artificial Analysis measurement with Google's own harness on Opus and Sonnet at two effort levels. If it holds, fix cache-hit behavior. Correct the probable Opus 5.5 global batch price error now. Publish a reproducible comparison | Engineering time on a rival's model. If the gap is real, any price fix benefits Anthropic | EC-01 only if the gap reproduces |
| PE-04 | P1; P0 only if the 30-day gate finds recorded blockers | GAP-10, GAP-13 | BET-4 | Frontier-class processing in Japan: Gemini 4 Carbon or Neon in Japan on pay-as-you-go with no Provisioned Throughput minimum, alongside Claude processed in-country (EC-01). Hydrogen alone is not like-for-like | Tokyo and Osaka capacity leaves the global pool and lowers utilization | D1; EC-01 |
| PE-05 | P1 | GAP-10 | BET-4 | In-country Gemini 4 in Sydney. Pay-as-you-go in-India Gemini 3.8 Flash. Resolve and publish the Claude 5.5 Singapore status within 30 days. Seoul next | Each country fragments capacity; the Singapore correction may weaken the current pitch | PE-04 first; D1 |
| PE-06 | P1 | GAP-03 | BET-2, voice play | Raise Agent Runtime defaults above 90 queries per minute per project and region, and publish the higher tier | Runtime capacity for agents that may never reach production | PE-01 |
| PE-07 | P1 | Readiness | BET-2 | Bring `CREATE AI INDEX` and `AI.SEARCH` in BigQuery, and Agent Gateway for EKS and AKS, from preview to GA. Ship a reference build for a multicloud estate that runs under the customer's existing identity, audit and SIEM | Engineering diverted from new features; legitimizes running agents on a rival cloud | CM-06 |
| PE-08 | P1 | GAP-15 | BET-1, BET-2, BET-4 | Ship deterministic, out-of-agent policy enforcement for regulated agent deals. AWS's Greenlight is in preview with no price or Regions [4] | Competes for the same agent-platform engineers as PE-06 and PE-07 | — |
| PE-09 | P1 | GAP-05 | BET-1, BET-4, BET-6 | Turn Google's existing 12-month minimum for GA models into the long-term-support line in D7, and keep one Flash line at a time. The 12-month minimum is already policy; it is not a fix | Keeping old models longer raises serving cost and ties up capacity | EX-06 (D7) |
| PE-10 | P1 | GAP-04 | BET-6 | Prove spend-cap enforcement: test it, publish the alert and enforcement latency, and fix any delay | Engineering on billing rather than features | CM-01 |
| PE-11 | P1 | GAP-09 | BET-3 | Publish verifiable silicon numbers: an Ironwood MLPerf Inference result and a cost-per-token method that others can reproduce. Ironwood has an MLPerf Training v6.1 result at parity with GB300; Trainium has none | Exposes Google to unfavorable comparisons at some operating points | EX-03 |
| PE-12 | P1 | GAP-16, GAP-11 | BET-2 | One-step ADK deploy to Agent Runtime. Govern Claude Code and Codex sessions through Agent Gateway and Model Armor | Helps rival coding tools run well on Google's governance layer | PE-06 |
| PE-13 | P2 | GAP-20 | BET-3, BET-4 | TPU zones in APAC beyond Tokyo's Trillium | Capital in Regions with uncertain utilization | D1 tranche |
| PE-14 | P2 | GAP-22 | — | Managed AP2 option with payment partners. Not a Google-run payments service | Little revenue until agent commerce volume exists | AP2 1.0 |

### Commercial

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| CM-01 | P0 | GAP-04, GAP-05, GAP-02 | BET-1, BET-6 | A price and lifecycle predictability policy. End failed-output billing now. Make the 2026-12-15 Argon auto-route opt-in or defer it, and publish a no-silent-substitution rule before that date. Give at least 6 months' notice of any change to a current model's price or billing basis, and change prices only on new model versions; this applies to new GA versions from the policy date. Set the Flash price level in D2 by 2026-12-28 | Google loses price as a capacity-rationing tool and must ration through quotas and Provisioned Throughput instead. Lower near-term revenue per token | D2; PE-10 |
| CM-02 | P1 | GAP-14 | BET-2 | Publish Provisioned Throughput terms for Claude 5.x on Agent Platform, so large Claude buyers can compare it with Bedrock's Reserved tier | Commits capacity to a rival model | EC-01 |
| CM-03 | P1 | GAP-13 | BET-4 | Publish price ranges, lead times and an SLA for Gemini on Google Distributed Cloud | Published prices anchor every sovereign negotiation | — |
| CM-04 | P1 | GAP-05 | BET-1 | Publish list prices for every Gemini Enterprise edition, and name the Antigravity entitlement that replaces Code Assist before 2027-03-31 | Less room for deal-by-deal discounting | EX-06 |
| CM-05 | P0, inside P0-5 | GAP-09 | BET-3, BET-6 | Price TPU 8 at GA with the same term structure as Ironwood (on-demand, Flex-start, and 1- and 3-year commitments), plus short terms for anchor customers | Short terms lower utilization certainty | EX-03 |
| CM-06 | P1 | Readiness | BET-2 | Publish pricing for BigQuery cross-cloud queries and the cross-cloud gateway. Fund AWS egress for design-partner pilots through credits, and turn cross-cloud caching on by default for BET-2 reference builds. W8's Option A narrows AWS's 1.29x lead to 1.09x only if no scanned data leaves AWS. At 1% egressed Google costs 1.13–1.15x, and at 10% 1.43–1.69x (ESTIMATE, upper bound at AWS first-tier rates; `12`). AWS, not Google, bills that egress, and Google's Lakehouse cross-cloud caching is off by default [59] | Google pays a competitor's network charge to win model and runtime consumption, and gives up some query margin | PE-07 |
| CM-07 | P1 | — | Voice play | Outcome-priced voice pilots, charged per contained contact, with design partners | Google takes the model-quality risk; it is hard to compare with per-minute prices | PE-02 (Live on Agent Platform) |
| CM-08 | P2 | GAP-17 | — | Self-serve block pricing for rack-scale A5X | Small segment; most buyers negotiate | — |
| CM-09 | P1 | Readiness (`12` W6, W8) | BET-1, BET-2 | Fund first-workload onboarding in AWS-primary regulated accounts through credits: a partner-built landing zone, identity federation and SIEM export. Size the credits from [INPUT: onboarding cost and weeks, excluding procurement and third-party-risk onboarding, from `12` W6 and W8] | Higher cost of sale. Google, not the customer, carries onboarding risk | GT-01, GT-02 |

### Go-to-market

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| GT-01 | P1 | GAP-05 | BET-1 | Workspace-to-Gemini Enterprise agent-builder play in AWS-primary accounts that run Workspace, led by partners | Ties Cloud AI growth to Workspace renewals; does little in Microsoft 365 estates | CM-04 |
| GT-02 | P1 | GAP-15 | BET-2 | Multicloud data play: design partners whose data sits across AWS, Azure and BigQuery, where no single native path covers all of it. Every pilot measures cross-cloud transfer | Leaves storage revenue with the host cloud | PE-07, CM-06 |
| GT-03 | P1 | GAP-21 | All | Proof-standard selling: lead with independent measurements and dated, delivered commitments. Retire claims the delivery ledger does not support | Fewer headline claims while proof is assembled | PE-03, PE-11 |
| GT-04 | P1 | GAP-13, GAP-10 | BET-4 | Sovereign play for defense, regulated and public-sector buyers that need frontier AI on premises | Long, lumpy cycles | CM-03, EC-02 |
| GT-05 | P1 | GAP-11 | — | Startup motion: price locks within the D2 decision and quota floors for startup-program members, "same Claude, half price in batch", and a clean path from AI Studio to Agent Platform billing | Discounts in a segment that changes hands each contract cycle | P0-1, P0-2 |
| GT-06 | P1 | — | Voice play | Voice specialists who sell Gemini speech models into contact-center partners. First, establish [INPUT: GA status, price and references for Gemini Enterprise for Customer Experience] | Specialist headcount ahead of proven demand | PE-02, EC-05 |
| GT-07 | P2 | GAP-21 | — | Analyst relations built on delivered, dated commitments | Slow to move positioning | GT-03 |

### Ecosystem

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| EC-01 | P1 | GAP-07, GAP-10, GAP-14 | BET-1, BET-2, BET-4 | Specific asks of Anthropic: Claude 5.5 processed in-country on Agent Platform in Japan and Australia, Provisioned Throughput terms, and cache-price latitude only if P0-4 reproduces the gap | Grows a rival model's share on Google's platform. Any price concession benefits Anthropic, in which Amazon holds a large equity stake. Anthropic is also AWS's anchor tenant | EX-05 (D4); PE-03 |
| EC-02 | P1 | GAP-13 | BET-4 | Take KDDI's Gemini-on-GDC trial to GA with published pricing [5]. Target ministries and prefectures that want an alternative to the concentration the Digital Agency flagged [6] | Shares margin and the account relationship with KDDI | CM-03 |
| EC-03 | P1 | GAP-11 | BET-1 | Replicate the Tech Mahindra "Client Zero" model with other GSIs: deploy internally first, then resell [7] | Partner margin and channel conflict with direct sales | CM-04 |
| EC-04 | P1 | GAP-02 | BET-1, BET-2 | Make Gemini Enterprise seats and Agent Platform buyable through AWS Marketplace private offers, if D5 approves. This depends on AWS accepting the listing and on how purchases draw down AWS commitments [INPUT: AWS Marketplace eligibility and drawdown terms for Google Cloud services]. If AWS declines, offer commitment-matching credits on Google Cloud for the overlap period | AWS earns listing fees [8] and becomes the procurement system of record for the customer's AI budget | EX-07 (D5) |
| EC-05 | P1 | — | Voice play | Put Gemini speech models inside the leading contact-center platforms instead of competing with them | Platform margin goes to partners | PE-02 |
| EC-06 | P1 | GAP-19 | BET-3 | Sign a second TPU anchor customer inside the D1 tranche, preferably one not already tied to AWS. Meta is reported to be nearing about 375 MW of TPU leases from Crux AI, unsigned (INDEPENDENT, L–M) [9] | Concentrates customer risk; anchor deals carry lower margins than rental (HYPOTHESIS, M) | D1 |
| EC-07 | P2 | GAP-13 | BET-4 | Host current domestic models (Japan's tsuzumi, Takane and PLaMo; India's and Korea's equivalents) on Agent Platform and Google Distributed Cloud | Promotes non-Gemini models | — |

### Executive engagement

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| EX-01 | P0 | GAP-03, GAP-19 | All | Set the 2027 allocation of TPU and GPU capacity by 2026-12-19 (D1): rank claimants by margin per accelerator-hour, fix a multi-year tranche for anchor-lab and external TPU capacity, and set floors for committed customers and other claimants. Covered in P0-1 | Strategic uses with no near-term revenue lose priority; less allocation flexibility | — |
| EX-02 | P0 | GAP-01, GAP-08, GAP-02 | BET-6, BET-2 | A funded agentic and coding model program, measured on independent agent indices and cost per task (D6). This is the foundation move. Covered in P0-6 | Compute diverted from serving and external sales | D1 |
| EX-03 | P0 | GAP-09 | BET-3, BET-6 | Decide by 2026-12-31: TPU 8t and 8i on the public price sheet, or a public reset of the date now (D3). Covered in P0-5 | A reset costs credibility now; a silent miss costs more in January | — |
| EX-04 | P0 | GAP-04, GAP-05 | BET-1, BET-6 | Approve the policy behind CM-01 before 2026-12-15, and decide the Flash price level by 2026-12-28 (D2). Covered in P0-2 | Price as a rationing tool and near-term revenue, against trust | — |
| EX-05 | P1 | GAP-07, GAP-12 | BET-1, BET-2, BET-3 | Set the Anthropic posture (D4) | Every option has a cost; see D4 | P0-4 |
| EX-06 | P1 | GAP-05 | BET-1, BET-4 | Adopt the long-term-support line and freeze top-level product names through 2027 (D7) | Higher serving cost; less room for marketing repositioning | — |
| EX-07 | P1 | GAP-02 | BET-2 | Approve selling Gemini inside AWS estates through AWS Marketplace private offers, not by placing Gemini on Bedrock (D5) | Pays AWS a fee and makes AWS the procurement system of record in those accounts | — |
| EX-08 | Deliberately concede | GAP-12 | — | Stop pursuing OpenAI's proprietary models while current terms hold | Concedes about a third of measured model spend | — |

## 3. P0 detail

### Sequence across the P0s

| Window | Dates | Milestones |
|---|---|---|
| Days 0–10 | To 2026-12-15 | No-silent-substitution rule published; Argon auto-route opt-in or deferred (P0-2) |
| Days 11–30 | To 2027-01-04 | D1 by 2026-12-19, with the anchor tranche and committed-customer floors (P0-1). D2 Flash level by 2026-12-28 (P0-2). D3 TPU 8 GA or reset by 2026-12-31 (P0-5). D6 compute for model work (P0-6). Failed-output billing ended (P0-2). AA measurement reproduced or refuted, and the batch page fixed (P0-4). Japan gate read (PE-04). Baselines for every P0 metric |
| Days 31–60 | To 2027-02-03 | Per-model limits, the first monthly 429 rate and the 429 and availability SLO published (P0-1). Neon ungating date published, latency SLO extended and Live in preview on Agent Platform (P0-3). Cache fix, only if the gap reproduced (P0-4). Efficiency controls shipped (P0-6) |
| Days 61–90 | To 2027-03-05 | Live GA on Agent Platform (P0-3). First reads of the 429 rate, retention and downgrade rate. TPU 8 capacity reaching customers, or on track for the reset date (P0-5). Next Gemini update measured publicly (P0-6) |

### P0-1. Capacity, quota and reliability terms (the gating P0)

**Actions:** PE-01 and EX-01. **Gaps:** GAP-03. **Bets gated:** BET-1, BET-2, BET-4 and BET-6, the foundation move and the voice play. BET-3 competes with it for the same TPUs (D1).

**Why P0 (evidence of business lost now).**
- Alphabet's management said "Cloud revenue would have been higher if we were able to meet the demand" (FACT, H) [10]. On the Q3 call it called Google "supply constrained" (GOOGLE-CLAIM, H that it was said) [11].
- Google publishes organization-level priority thresholds for Pro-class Gemini of 500K tokens per minute (Tier 1) to 10M (Tier 4, above $50K of spend in 30 days). They apply on the global endpoint only, are counted in burndown-adjusted tokens and are "not a hard cap". Standard PayGo "doesn't reserve dedicated capacity or provide assured throughput" (FACT, H) [12].
- Bedrock publishes hard per-account defaults for Claude Opus 5.5 of 30M tokens per minute cross-region and 15M in-region (FACT, H) [13]. The mechanisms differ and do not reduce to one ratio. Google's figure is indicatively 3x to 60x lower, depending on tier (ESTIMATE; different models). Neither is assured capacity, and the quota applied to a new account was not verified on either cloud.
- The evidence of a real problem is documented 429 errors at low production volume (INDEPENDENT, L–M) [14].
- Bedrock's SLA credits begin below 99.9% monthly uptime per Region (FACT, H) [58]. Google's Gemini Online Inference SLA is 99.5%, and its latency SLO names only Gemini 2.5 models (FACT, H) [25].
- AWS is also constrained. Amazon's CEO said demand exceeds capacity in 2026 and will again in 2027 (AWS-CLAIM) [15].

**Accountable function.** Cloud AI infrastructure capacity planning, with Agent Platform product management. Leadership sets the allocation (D1).

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| 429 rate | Share of requests returning resource-exhausted errors, by tier, model and region, per 30 days. Published monthly | [INPUT: baseline] | Below baseline in each 30-day period, and published |
| Published limits and headroom | Per-model, per-region limits for Pro-class Gemini and Claude on Agent Platform, and default headroom for Tier 1–2 verified enterprise accounts | Organization-level thresholds from 500K at Tier 1, global endpoint only; Claude limits on Agent Platform not captured (FACT) [12] | Published for every GA model and region. Higher Tier 1–2 defaults sized to [INPUT: headroom capacity planning can back] |
| 429 and availability SLO | Committed customers covered by a published 429 and availability SLO with service credits, and by a capacity floor for their term | None | All committed customers |
| Uptime commitment | Gemini Online Inference monthly uptime SLA | 99.5%, against Bedrock's 99.9% [25][58] | 99.9% for committed customers, matching Bedrock. [INPUT: serving reliability data to confirm it can be met] |
| Quota approval time | Median time from a verified enterprise quota-increase request to approval | [INPUT: baseline] | Below baseline. Publish the internal service level |
| Capacity-related deal loss | Count and value of deals lost or delayed with capacity as a recorded reason | [INPUT: baseline] | Below baseline |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 30 | 2027-01-04 | D1 decided by 2026-12-19, including committed-customer floors. All metrics instrumented, with baselines. SLO terms and the short Provisioned Throughput trial designed |
| 60 | 2027-02-03 | Per-model, per-region limits and the first monthly 429 rate published. 429 and availability SLO with credits in committed contracts. New Tier 1–2 defaults for verified enterprise accounts. Provisioned Throughput trial live. Internal quota-approval service level in force |
| 90 | 2027-03-05 | First 60-day read of all metrics. Defaults raised or held, based on the 429 rate. 99.9% uptime SLA offered to committed customers |

**Trade-off.** Less allocation flexibility, and direct financial exposure through service credits when capacity is short. Higher defaults raise 429 risk; the floors and the SLO move that risk from existing customers to Google. Each TPU used for headroom is not sold externally (BET-3) or used for training (P0-6).

**Who else benefits.** Anthropic, because Claude on Agent Platform gets the same published limits and SLO. AWS, for a while: published 429 rates give its sales teams a documented comparison until the rates fall.

**Leading indicators.**
- Backlog of quota-increase requests.
- 429 rate in the first week after each default change.
- Service credits paid under the new SLO.
- Share of new enterprise proofs of concept that start on the Provisioned Throughput trial.
- Volume of public developer reports of 429s.

**Kill or adjust criteria.**
- If the 429 rate for committed customers rises above baseline for two consecutive weeks after a default change, stop raising defaults and move headroom to the Provisioned Throughput trial. Committed-customer floors are not reduced.
- If deal-loss data show capacity is not a recorded reason in a material share of losses, keep the published limits and the SLO, and move the default increase to P1. [INPUT: materiality threshold]

### P0-2. Price and lifecycle predictability policy

**Actions:** CM-01 and EX-04, supported by PE-09 and PE-10. **Gaps:** GAP-04, GAP-05 and GAP-02. **Bets gated:** BET-1 and BET-6; BET-4 through support windows.

**Why P0 (dated changes hit existing customers within 30 days).**
- From 2026-12-15, Gemini API requests to Gemini 4 Argon auto-route to Carbon at Carbon rates (FACT, H) [41]. That is a silent model substitution, 10 days away. It is on the Gemini API, not on Agent Platform.
- The Gemini 3.6–3.8 Flash list price doubles to $1.50/$7.50 on 2027-01-01, the same as Gemini 4 Hydrogen. This is a genuine list increase (FACT, H) [16][17].
- Output above 32K tokens has been billed even when the request fails since 2026-11-13. This is the clearly customer-hostile change (FACT, H) [18].
- Three other changes raise bills but are not list increases (FACT, H) [16]:
  - Gemini 4 Carbon and Argon list at $4/$20, the same as Opus 5.5. Their launch promotion (50% credit-back, effectively $2/$10) ended on 2026-11-30, so effective prices doubled for early adopters on 2026-12-01.
  - Gemini 4 cache writes are billed at 1.25x input from 2027-01-12. That matches Claude's terms on every channel.
  - Regional endpoints have cost 10% more since 2026-07-01. That matches Bedrock's premium for Claude [20].
- Google's share of measured enterprise LLM API spend fell from 21% to 9%, and Menlo says the remaining spend skews to Flash (INDEPENDENT, M; Menlo is an Anthropic investor) [19]. The fieldwork ran 8–26 September 2026, so the decline predates these changes. P0-2 qualifies under the dated-change test, not on measured loss.
- Claude prices on Bedrock are flat or falling. Bedrock cut the Sonnet 5.5 cache-read price by 50% (FACT, H) [20]. AWS is not clean on lifecycle: Bedrock charges higher, provider-set prices for extended access to Legacy models, and allows 45-day Legacy periods for models launched from 2026-09-07 (FACT, H) [60][61].
- A user reported an Agent Platform budget alert arriving about 10 hours late on a $76K bill (OTHER-CLAIM; single report) [21]. Google has announced real-time spend caps (GOOGLE-CLAIM) [22]. Neither has been independently tested.
- The increases may partly ration scarce capacity (HYPOTHESIS, M). That is why the Flash price level is a D2 decision on December data, not part of the policy.

**The policy.**
1. End failed-output billing now, and credit past charges.
2. No silent model substitution. Make the Argon auto-route opt-in or defer it, and publish the rule before 2026-12-15: no model ID is routed to a different model without the customer's opt-in.
3. A forward price-change policy. At least 6 months' notice of any change to a current model's price or billing basis, and prices change only on new model versions. It applies to new GA versions from the policy date.
4. The Flash price level is set in D2 by 2026-12-28, on December data.

**Accountable function.** Cloud AI pricing, with Cloud billing product management and Google DeepMind release management for the Gemini API. Leadership approves the policy and decides D2.

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Silent substitutions | Model IDs routed to a different model without customer opt-in | Argon to Carbon scheduled for 2026-12-15 on the Gemini API (FACT) [41] | Zero |
| Failed-output billing | Customers billed for failed outputs | Policy in effect since 2026-11-13 (FACT) [18] | Zero after the policy change, with credits for past charges |
| Notice period | Minimum notice for a change to a current model's price or billing basis | [INPUT: notice given for the 2027-01-01 Flash change] | At least 6 months for every change announced after the policy date |
| Carbon and Argon retention at list | Token volume and customer retention since 2026-12-01, against November | [INPUT: November 2026] | Read by 2026-12-28 to decide D2 |
| Gemini spend retention | Net revenue retention of Gemini spend by tier (Flash; Carbon and Argon) for accounts active in November 2026, monthly | [INPUT: baseline, November 2026] | At or above baseline through 2027-03-31 |
| Downgrade rate | Share of accounts moving spend from Gemini to Claude, to lower Gemini tiers or off platform after 2026-12-01 | [INPUT: baseline] | Below baseline |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 10 | 2026-12-15 | Argon auto-route opt-in or deferred. No-silent-substitution rule published |
| 30 | 2027-01-04 | Failed-output billing ended and past charges credited. D2 decided by 2026-12-28 and announced. Forward price-change policy published by 2026-12-31 |
| 60 | 2027-02-03 | Migration credits to Hydrogen live, if D2 proceeds with the Flash change. Spend-cap enforcement tested, with latency published (PE-10) |
| 90 | 2027-03-05 | First read of retention and downgrade rate after the Flash decision. Long-term-support line (D7) terms drafted, for contracts in 2027 Q2–Q3 |

**Trade-off.** Google loses price as a capacity-rationing tool and must ration through quotas and Provisioned Throughput instead. Near-term revenue per token may be lower. Holding prices spends scarce TPUs on the lowest-margin tokens; raising them risks losing developer volume that seeds enterprise demand. Keeping Argon available longer ties capacity to a deprecated model.

**Who else benefits.** AWS, if held prices add demand to capacity Google lacks and 429 errors rise; that is why the price level waits for December data. Anthropic gains nothing directly, because Claude prices are identical on both clouds.

**Leading indicators.**
- Sales escalations and support cases citing price.
- Carbon and Argon volume in December against November.
- Customers who opt in to the Argon route.
- Renewal cycle time.
- Public developer commentary on Gemini pricing.

**Kill or adjust criteria.**
- The policy has no kill criterion. Notice, no silent substitution and no failed-output billing hold whatever retention does.
- If December retention at list falls materially, D2 locks Flash prices for committed customers.
- If retention falls even where prices are locked, price is not the main driver. Shift effort to P0-3 and P0-6.

### P0-3. Enterprise-ready frontier models

**Actions:** PE-02. **Gaps:** GAP-06 and GAP-05. **Bets gated:** the foundation move and the voice play; it accelerates BET-1, BET-2, BET-4 and BET-6.

**Why P0 (evidence of business lost now).**
- Gemini 4 Neon is GA but "available to verified enterprise customers in select regions". It has only global, us and eu endpoints, no tuning, and fixed temperature and top-p (FACT, H) [23].
- No Gemini 3.x Pro model reached GA. Gemini 3.1 Pro has been in preview since 2026-02-19 (FACT, H) [24]. That was Google's newest Pro-tier model when Menlo, an Anthropic investor, measured the fall in Google's spend share, so availability may explain part of the fall (HYPOTHESIS, M) [19].
- The latency SLO covers only Gemini 2.5 models. No Gemini 4 latency SLO is published (FACT, H) [25].
- Gemini 4 Live is on the Gemini API but not on Agent Platform (FACT, M) [26].
- Long decodes on Gemini 4 work only on the v1beta1 API, a known issue (FACT, H) [23][18].
- The delivery ledger records that customers needing GA terms stayed on Gemini 2.5 Pro until Argon arrived (FACT, H; `04-promise-delivery-ledger.md`).
- On Bedrock, Claude Fable 5.2, Claude Opus 5.5 and GPT-6.2 Astra are GA with published prices and quotas (FACT, H) [20][27]. Workloads that cannot wait move to them.

**Accountable function.** Agent Platform product management, with Google DeepMind release management.

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Neon access | Neon ungating date published; Neon ungated with published quotas and regional endpoints once the D1 floors allow | Gated; global, us and eu only (FACT) [23] | Date published by day 60; ungated on that date |
| SLO coverage | Number of Gemini 4 models covered by the latency SLO | 0 (FACT) [25] | All GA Gemini 4 models |
| Live on Agent Platform | Gemini 4 Live on Agent Platform with GA terms | Not listed (FACT) [26] | GA by 2027-03-31 |
| Long decode on v1 | Long decodes supported on the v1 API | v1beta1 only (FACT) [23] | Supported on v1 |
| Time to enterprise GA | Days from a model's first public launch to GA on Agent Platform with SLA, regional endpoints and tuning | [INPUT: baseline from the Gemini 4 family] | Below baseline for the next release |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 30 | 2027-01-04 | Neon gating reason recorded [INPUT] and an ungating date set within the D1 floors. SLO extension drafted. v1 long-decode fix scheduled |
| 60 | 2027-02-03 | Neon ungating date published. SLO extended to Carbon and Hydrogen. Gemini 4 Live in preview on Agent Platform, with a GA date |
| 90 | 2027-03-05 | Gemini 4 Live GA on Agent Platform (the voice play depends on this by 2027-03-31). The next model release ships with day-one GA terms |

**Trade-off.** Earlier GA raises safety and capacity risk. Ungating Neon adds demand to the pool P0-1 protects. Publishing dates rather than ungating early keeps that risk off committed customers, but leaves Neon gated for longer.

**Who else benefits.** No direct gain to AWS or Anthropic. Contact-center partners gain a GA speech model to embed (EC-05).

**Leading indicators.**
- Enterprise requests for Neon access, and approval time.
- Share of Gemini 4 traffic on preview or v1beta1 endpoints.
- Share of enterprise traffic still on Gemini 2.5.

**Kill or adjust criteria.**
- If Neon is gated for capacity, keep the published date and do not ungate ahead of the D1 floors.
- If Live cannot reach GA on Agent Platform by 2027-03-31, publish a date and narrow the voice play to Gemini API customers until it does.

### P0-4. Claude cost per task on Agent Platform: verify and fix

**Actions:** PE-03; EC-01 (P1) only if the gap reproduces. **Gaps:** GAP-07 and GAP-14. **Bets gated:** BET-1 and BET-2, in deals where the customer picks Claude.

**Why P0 (business at risk now, if the measurement holds).** Claude holds 55% of measured enterprise LLM API spend (INDEPENDENT, M; Menlo is an Anthropic investor) [19]. In one five-day window, Artificial Analysis measured a higher cost per task on Google's endpoint (INDEPENDENT, M) [28][29].

| Model and effort | Google endpoint | Comparator | Ratio (ESTIMATE, from the figures) |
|---|---|---|---|
| Opus 5.5, maximum effort | $11.79 | $10.04 on Bedrock | 1.17x |
| Opus 5.5, low effort | $2.64 | $0.98 on Anthropic and on Bedrock | 2.69x |
| Sonnet 5.5, maximum effort | $14.47 | $8.91 on Bedrock | 1.62x |

- **The cause is unexplained.** List prices, cache prices included, are identical on all three channels [30][20]. Bedrock also came out cheaper than Anthropic's own API on Sonnet ($8.91 against $10.02) [29], which makes AA's harness or price table a candidate cause (HYPOTHESIS, M).
- **The same runs favor Google on reliability.** Bedrock had a 3.2% error rate at Opus maximum effort, against 0% on Google (INDEPENDENT, M) [28].
- **Why it is still P0 for 30 days.** Technical buyers check these provider pages when they choose a host, and Claude is the largest pool of spend Google can sell.
- **A separate page error.** Google lists the Opus 5.5 global batch price at $2.50/$12.50. That is above Anthropic's $2/$10 and above Google's own US multi-region batch price of $2.20/$11, which makes it a probable page error (FACT for the listing; M for the error) [30].

**Accountable function.** Agent Platform partner-model product management, with Cloud AI pricing.

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Reproduced cost-per-task ratio | Cost per task for Opus 5.5 and Sonnet 5.5 at two effort levels, measured with Google's own harness on Google's endpoint and on Bedrock, with the same prompts and cache pattern | AA: 1.17x, 2.69x and 1.62x (public) [28][29] | Reproduced or refuted within 30 days. If reproduced, at or below 1.0x on every configuration |
| Cache-hit rate | Cache-hit rate on Claude traffic on Agent Platform compared with expected behavior | [INPUT: baseline] | At expected behavior |
| Error rate | Error rate on Claude traffic on Google's endpoint | 0% at Opus maximum effort in AA's runs, against 3.2% on Bedrock [28] | At or below Bedrock's |
| Batch price page | Opus 5.5 global batch price consistent with the policy of 50% off list | $2.50/$12.50 listed [30] | Corrected within 30 days |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 30 | 2027-01-04 | AA measurement reproduced or refuted on Opus and Sonnet at two effort levels. Batch price page corrected. If reproduced, root cause confirmed with telemetry: price table, cache handling or both [INPUT] |
| 60 | 2027-02-03 | If reproduced: cache-handling fix shipped, and cache-price asks raised with Anthropic (EC-01, P1). If refuted: method published, AA asked to re-run, and P0-4 closed |
| 90 | 2027-03-05 | AA re-measurement at or below parity, or the published method stands. A reproducible comparison available to buyers |

**Trade-off.** Reproduction costs engineering time on a rival's model. If the gap is real, fixing it lowers revenue per Claude token and strengthens a rival model on Google's own platform, which dilutes the Gemini-first economics of the foundation move and BET-6. Google's room to move may be limited by its terms with Anthropic. [INPUT: pricing latitude under the Anthropic distribution agreement]

**Who else benefits.** Anthropic, from any price concession, and through it Amazon, which carries its Anthropic stake at about $238.7B against $18B invested (ESTIMATE, H; `11-aws-strategy.md`). The batch-page fix and a published method help no rival.

**Leading indicators.**
- Claude token volume on Agent Platform per active account.
- Win/loss notes that cite Claude cost on Google.
- Cache-hit rate after each fix.

**Kill or adjust criteria.**
- If Google's reproduction shows parity and the AA gap is an artifact of its set-up, publish the method, ask AA to re-run, and close P0-4.
- If the gap reproduces and the Anthropic agreement blocks price changes, fix handling only and lead with the 50% batch tier, which Bedrock does not offer for the newest Claude models (FACT, H) [30][20].

### P0-5. TPU 8 GA or a public reset by 2026-12-31

**Actions:** EX-03 and CM-05, supported by PE-11. **Gaps:** GAP-09. **Bets gated:** BET-3 and BET-6.

**Why P0 (a dated commitment falls due within 30 days).**
- Google announced TPU 8t and 8i on 2026-04-22 for "GA later this year" (GOOGLE-CLAIM) [43]. On 2026-12-05 neither is on the public price sheet or in the TPU release notes (FACT, H) [44][48].
- A miss would be the second slip in a row. Ironwood was promised "in the coming weeks" on 2025-11-06 and reached GA on 2026-03-31 (FACT, H; `04`) [47][48]. TPU 8tx and 8i Max were announced on 2026-11-09 without dates (FACT, M) [42].
- BET-3, the first-ranked bet, sells TPU capacity in multi-year deals. Its window runs until AWS's external Trainium sales, planned by end-2027 [46], and Trainium4 UltraServers in H2 2027 [62] (both AWS-CLAIM).
- Google's backlog includes TPU hardware agreements recognized mainly in 2027 (FACT) [11]. Anthropic's ramp of about 3.5 GW through Broadcom starts in 2027 (FACT, H) [50][51].

**Accountable function.** Cloud TPU product management, with Cloud AI infrastructure capacity planning. Leadership decides GA or reset (D3).

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Public status | TPU 8t and 8i on the public price sheet in at least one GA region, or a public reset with a new date | Neither (FACT) [44][48] | One of the two by 2026-12-31 |
| Usable capacity at GA | Chips available to customers outside anchor contracts in the first GA region | [INPUT: baseline] | [INPUT: level capacity planning can back] |
| Date reliability | Dated silicon commitments met on time, per the delivery ledger | Ironwood about 5 months late; TPU 8 pending (`04`) | The next date, GA or reset, met |
| Anchor pipeline | Value of multi-year TPU deals with the TPU 8 date as a recorded objection | [INPUT: baseline] | Below baseline |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 30 | 2027-01-04 | D3 decided by 2026-12-31. Either TPU 8t and 8i are on the price sheet with Ironwood's term structure (CM-05), or a public reset names a new date and Region |
| 60 | 2027-02-03 | Anchor and external TPU customers briefed on capacity by quarter under the D1 tranche. If reset: monthly progress against the new date |
| 90 | 2027-03-05 | First TPU 8 capacity delivered to customers outside anchor contracts, or on track for the reset date. Verifiable performance numbers published (PE-11) |

**Trade-off.** A reset costs credibility now; a silent miss costs more in January. A rushed GA may launch with thin capacity in one Region. Every TPU 8 chip sold externally is not used for Cloud quotas (P0-1) or training (P0-6).

**Who else benefits.** Anthropic, the largest TPU buyer. Amazon indirectly, because TPU supply to Anthropic raises the value of its equity stake. AWS gains if the date passes silently: it can cite a second slip in capacity deals.

**Leading indicators.**
- TPU 8 bring-up and qualification milestones [INPUT].
- Anchor-customer questions about 2027 delivery schedules.
- Analyst and press commentary on the TPU 8 date.

**Kill or adjust criteria.**
- If GA by 2026-12-31 cannot include usable capacity, choose the public reset now rather than a thin launch.
- If the reset date also slips, sell BET-3's incremental tranches on Ironwood terms and re-rank BET-3 below BET-1 in `08`.

### P0-6. Agentic and coding model quality and efficiency (the foundation move)

**Actions:** EX-02. **Gaps:** GAP-01, GAP-08 and GAP-02. **Bets gated:** the foundation move; BET-6 directly; the revenue case of BET-2.

**Why P0 (evidence of business lost now).**
- On the Artificial Analysis index, Claude Fable 5.2 scores 65, and GPT-6.2 Astra and Gemini 4 Neon score 62 (INDEPENDENT; H for rank order, M for exact scores) [32].
- Neon costs $6.44 per index task against $4.00 for Astra at the same score, because it uses more tokens. No Google model sits on the cost-per-task Pareto frontier (INDEPENDENT, M) [32].
- On the Arena Agent Index, Neon scores 1313.3 against 1435.3 for Claude Fable 5.2 (INDEPENDENT, M) [33].
- Alphabet's CEO said coding and agentic coding is an area where "we need to improve" (FACT, H) [34].
- Coding apps take $34.0B of enterprise spend, and 70% of it goes to lab-built tools. Google's share of enterprise LLM API spend fell from 21% to 9% (INDEPENDENT, M; Menlo is an Anthropic investor) [19]. Quality is a contributing cause of that fall, not the root cause: the survey predates every Gemini 4 release (HYPOTHESIS, M).
- It stays P0 because it is the foundation move in `08`. Bedrock carries Google's Gemma models but no Gemini model. A Gemini lead on agentic work, available at scale, is the one move AWS could not answer through its catalog, procurement or price (HYPOTHESIS, M).
- The gap is not universal: Neon leads Artificial Analysis's Finance and Legal indices (`06`, GAP-01).

**Accountable function.** Google DeepMind model development, with Cloud AI product management. Leadership sets the compute allocation (D6).

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Index gap | Best Gemini score minus best score on the Artificial Analysis index | −3 (62 against 65) (public) [32] | Gap closed. Timing: [INPUT: target set by model development] |
| Agent arena gap | Best Gemini score minus best score on the Arena Agent Index | −122 (1313.3 against 1435.3) (public) [33] | Gap narrowed at each release |
| Cost per task | Cost per Artificial Analysis index task for the best Gemini model | $6.44, against $4.00 for Astra at the same score (public) [32] | A Gemini model on the cost-per-task Pareto frontier |
| Spend share | Google's share of enterprise model API spend on an internal measure, since Menlo is a single source and an Anthropic investor | [INPUT: Agent Platform Gemini 4 token and revenue share, December 2026 against September 2026] | Above baseline |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 30 | 2027-01-04 | D6 decided: compute for agentic and coding work, within D1. Targets and evaluation suites fixed on independent indices. Default reasoning budgets reviewed for Neon and Hydrogen |
| 60 | 2027-02-03 | Token-efficiency controls shipped: lower verbose defaults and reasoning-budget controls exposed on Agent Platform. Internal runs on the independent suites |
| 90 | 2027-03-05 | Next Gemini update measured publicly on Artificial Analysis and the Arena Agent Index, with cost per task published |

**Trade-off.** Training compute is diverted while Google says it is supply constrained. That conflicts with P0-1, P0-5 and BET-3, so D1 and D6 set it. Shorter reasoning can lower scores on hard tasks. Each lab release moves the target.

**Who else benefits.** No gain to AWS while Gemini stays off Bedrock (D5 rejects option B). AWS still collects Marketplace fees if Gemini is bought through AWS Marketplace (D5).

**Leading indicators.**
- Tokens per index task on internal runs.
- Results on independent agentic suites at each internal checkpoint.
- Developer adoption of the Gemini models in Antigravity [INPUT].

**Kill or adjust criteria.** The quality gap cannot be closed in 90 days, so the 90-day test is on efficiency and on whether compute is allocated.
- If the efficiency controls do not lower measured cost per task by day 90, route price-sensitive agent work to the Flash tier and to Claude on Agent Platform while the model program continues.
- Review the program each quarter against independent indices, not preference arenas.

### Japan in-country processing: P1, with a 30-day gate (PE-04)

- **Why it is not P0.** At re:Invent, MUFG named AWS "one of its primary AI providers". A secure Bedrock API environment and Claude Code through Bedrock are in production, and a 2,500-seat Amazon Connect deployment is planned (AWS-CLAIM, H) [1]. That is an AWS win. Nothing shows Google competed, and the same test keeps Sydney at P1.
- **The availability gap is real.** Bedrock's Japan geo profile covers Claude Opus 5.5 (FACT, H) [2]. Google processes only Gemini 3.5 Flash, 3.8 Flash and 2.5 Pro in Japan, all on Provisioned Throughput. Neither Gemini 4 nor Claude is processed in Japan (FACT, H) [3]. Gemini 2.5 Pro was removed from Gemini Enterprise in Japan on 2026-10-20 (FACT, H) [31].
- **The like-for-like answer.** Claude processed in-country on Agent Platform (EC-01), and Gemini 4 Carbon or Neon in Japan [INPUT: capacity]. Gemini 4 Hydrogen alone is not like-for-like: it scores 54 on the AA index against Opus 5.5's 59 (INDEPENDENT, M) [32].
- **Regulation.** FSA supervision and FISC security guidelines govern how Japanese financial institutions use cloud and AI. This study did not research them, and ISMAP status was not re-verified (research gap).
- **The gate.** By 2027-01-04, review [INPUT: Japanese regulated deals where in-country frontier processing was a recorded blocker]. Promote PE-04 to P0 only if the review finds them.
- **If promoted.** Day 60: FISC-relevant documentation and ISMAP status published for the services offered, and a design-partner preview. Day 90: GA. Measure win rate in Japanese regulated deals that require in-country processing over the four quarters after GA.
- **Trade-off.** Tokyo and Osaka capacity leaves the global pool and lowers utilization. It competes with P0-1 under the D1 floors, and a Japan-first choice delays Sydney (PE-05).
- **Who else benefits.** Anthropic, if the answer is Claude processed in Japan on Agent Platform.

## 4. Deliberately concede

| Concession | Gap | Why concede | Opportunity cost of not conceding | What Google does instead | What would reopen it |
|---|---|---|---|---|---|
| OpenAI's proprietary models | GAP-12 | The block is contractual. AWS is the "exclusive third-party cloud distribution provider for OpenAI Frontier", and Azure keeps API exclusivity (FACT, H) [27] | Executive and partnership time with no path to a deal. A mixed signal to Anthropic at the moment EC-01 needs its cooperation | Govern multi-model agent traffic, including agents that call OpenAI, through the cross-cloud Agent Gateway (PE-07). Compete with Gemini plus Claude | A change in OpenAI's distribution terms |
| A large open-weight model to answer Ergo | GAP-23 | Demand is unproven. Ergo ranks 18th on the AA index with a score of 38 (INDEPENDENT; H for rank, M for the score) and is verbose [35]. By the same test, no Gemini 4 model is on AA's cost frontier either [32]. Third-party open models on Agent Platform are often cheaper than on Bedrock (FACT, H) [30][20] | Training compute diverted from P0-6 when compute is scarce | Gemma, plus third-party open-weight models hosted at lower prices | A sovereign segment that demonstrably requires a US 1T-class open-weight model |
| On-demand list price for older GPUs | GAP-18 | H100 on demand costs $11.68 per GPU-hour on Google (A3 Mega) against $6.88 on AWS (P5) (FACT, H) [36][37]. Google is cheaper on flexible and committed capacity, and committed buyers are well served (`06`, GAP-18) | Capacity and margin spent on bursty, low-retention demand while quotas (P0-1) are short | Make DWS flex-start the default entry point for experiments | Exploratory workloads that convert to committed spend on AWS at a measurable rate [INPUT] |
| Japan municipal infrastructure migration | GAP-13 | Municipal use: AWS 1,564, OCI 461, Google 8 (INDEPENDENT, H) [6] | Sales effort with low win odds, better spent on the AI layer | Compete for the AI layer above AWS-hosted systems through BigQuery cross-cloud, Gemini Enterprise and KDDI's sovereign Gemini (EC-02) | Government Cloud procurement rules that favor multi-provider AI |
| Replacing Amazon Connect as a platform | — | Connect is the incumbent, and MUFG plans a 2,500-seat deployment (AWS-CLAIM) [1]. Connect added agentic capabilities on 2026-11-30 [38] | Platform build and direct sales effort against an incumbent, when Google's advantage is the speech model, not the platform | Gemini speech models inside contact-center partners, under the voice play (EC-05, GT-06, CM-07) | Google's contact-center product proves GA status, price and references [INPUT] |
| Infrastructure presence in Vietnam and the Philippines | — | AWS has Local Zones in Hanoi and Manila; Google has no presence (FACT, H) [39][40] | Capital in small markets while APAC capacity is short in Japan and Australia | Sell global-endpoint Gemini through partners | Residency rules that make in-country processing mandatory for large buyers |

## 5. Stop doing

| Stop | Evidence | What it frees | Trade-off |
|---|---|---|---|
| Launch promotions that end in a step-up | Carbon and Argon list at $4/$20. Their 50% credit-back launch promotion ended on 2026-11-30, so early adopters' effective prices doubled within weeks of launch. The Flash 3.6–3.8 list price doubles on 2027-01-01 (FACT, H) [16] | The promotion budget, which can fund migration credits under D2 | Fewer launch incentives; less use of price to ration scarce capacity |
| Parallel short-lived model versions | Flash 3.6, 3.7 and 3.8 run side by side, and 3.6 and 3.7 retire on 2027-01-28 after 5–6 months. Argon was deprecated on the Gemini API about 10 weeks after launch and auto-routes to Carbon from 2026-12-15 (FACT, H) [24][41] | Serving capacity, and customers' re-validation effort | Slower release cadence on any one line |
| Top-level product renames | Vertex AI became Agent Platform. Agentspace became Gemini Enterprise and is now marketed as "Gemini for business". NotebookLM Enterprise was renamed twice in 2026 (FACT, H) [31] | Re-certification cost for customers and partners; documentation continuity | Less room to reposition |
| Launching on the consumer API first | Gemini 4 Live is on the Gemini API but not on Agent Platform (FACT, M) [26] | Enterprise launches at the moment of attention | Slower consumer launches, or a split team |
| Undated hardware announcements | TPU 8tx and 8i Max were announced on 2026-11-09 without dates (FACT, M) [42]. TPU 8t and 8i were promised for "later this year" and are not on the price sheet (FACT, H) [43][44] | Credibility in multi-year capacity deals (BET-3, P0-5) | Less pre-announcement demand capture |
| Indefinite frontier previews | Gemini 3.1 Pro has been in preview since 2026-02-19, about 9.5 months (FACT, H) [24] | Enterprise trust in the release path (P0-3) | Some models ship later, or not at all |
| Feature work on overlapping retrieval products | RAG Engine, Agent Search, Vector Search, BigQuery vector search and AlloyDB AI overlap (`05`, hypothesis E) | Engineers for PE-07, with BigQuery named the default agent data path | Before calling any of the five non-default, publish a support horizon of at least 24 months for each, ship migration tooling to BigQuery and fund migration for production customers. Maintenance continues longer, and the savings arrive later |
| Unconverted free-tier frontier capacity | Gemini 4 Hydrogen has a free tier on the Gemini API (FACT, H) [17] | Capacity for P0-1 headroom. [INPUT: share of frontier capacity consumed by free-tier traffic that never converts] | Fewer developers trying the newest model |
| Claims the evidence does not support | "Fewer services" at the agent layer is not supported (`05`, hypothesis E). Counting Android, Chrome or YouTube as enterprise AI channels is not supported (`05`, hypothesis G). Neither is a general latency lead: first-token figures are not effort-matched (`03`) | Sales time and credibility (GT-03) | Fewer headline claims |
| Pursuing OpenAI's proprietary models | See section 4 [27] | Executive time | — |
| Billing failed outputs | Output over 32K tokens is billed even when the request fails, since 2026-11-13 (FACT, H) [18] | Finance-team trust (P0-2) | Lost revenue on failed long decodes, and possible abuse that needs rate controls |

## 6. Decisions required from leadership

### D1. The 2027 allocation of TPU and GPU capacity (by 2026-12-19)

The claimants are committed-customer floors and quota headroom (P0-1), Neon ungating (P0-3), anchor labs and external TPU sales (P0-5, BET-3, EC-06), model training (P0-6), in-country serving (PE-04, PE-05), Gemini volume (BET-6) and consumer launches. Google calls itself supply constrained [11]. TPU system sales were a meaningful contributor to Q3 Cloud growth (FACT) [45]. On a ceiling estimate they were up to $4.2–5.9B of Q3 revenue, 14–19%; that is lumpy hardware revenue, recognized mostly in 2027 (ESTIMATE, L; `03-capability-matrix.md`). The largest external claimant is Anthropic: Google's Q4 2025 and Q1 2026 backlog jumps total $307B, up to about 55% of backlog (ESTIMATE, L, upper bound; `03`).

| Option | Effect | Trade-off |
|---|---|---|
| A. Cloud quotas and committed-customer floors first | Fixes P0-1 fastest | Slows BET-3 while AWS's external Trainium sales are still planned for end-2027 (AWS-CLAIM) [46]. Anchor revenue waits |
| B. External TPU sales first | Locks in anchor revenue and the TPU ecosystem | Quotas stay tight, the P0-1 losses continue, and committed customers carry the 429 risk |
| C. Rank by margin, fix the anchor tranche, floor the rest (recommended) | Before 2026-12-19, rank claimants by revenue and contribution margin per accelerator-hour [INPUT: by claimant, including TPU system sale value per chip]. The public benchmark is Ironwood's 3-year list price of $5.40 per chip-hour, about $47K per chip-year (ESTIMATE: 5.40 × 8,760) [44]. Set a fixed multi-year tranche for anchor-lab and external TPU capacity through 2028. Give existing committed customers a capacity floor that D1 cannot reallocate during their term. Set floors for the other claimants on the remainder, reviewed every 30 days | Strategic uses with no near-term revenue lose priority. Less allocation flexibility. Incremental anchor tranches should prefer labs not already tied to AWS, because sales to Anthropic also raise the value of Amazon's stake. [INPUT: tranche and floor sizes] |

### D2. The Flash price level (by 2026-12-28)

The policy in P0-2 is not an option; it takes effect now. D2 decides only the level of Flash prices. Carbon and Argon have been at list since 2026-12-01, which gives a test of price sensitivity before the Flash date. If the increases partly ration scarce capacity (HYPOTHESIS, M), holding prices adds demand to the pool D1 allocates.

| Option | Effect | Trade-off |
|---|---|---|
| A. Defer the Flash increase for all customers | Removes the near-term churn trigger | Largest revenue cost. Spends scarce TPUs on the lowest-margin tokens. Teaches the market that announced increases are negotiable |
| B. Decide on December data (recommended) | By 2026-12-28, compare Carbon and Argon token volume and customer retention since 2026-12-01 with November [INPUT]. If they hold at list, proceed with the Flash change for uncommitted customers, with 90 days' notice and migration credits to Hydrogen, which costs the same. If they fall materially, lock prices for committed customers | Uses price to ration capacity only where demand proves inelastic. Raising prices risks losing developer volume that seeds enterprise demand. Two price paths to administer |
| C. Proceed as announced on 2027-01-01 | Highest revenue per token | Ignores the December evidence. Confirms the pattern GAP-04 describes, just as AWS is cutting Claude cache prices [20] |

### D3. TPU 8 GA or public reset (by 2026-12-31)

| Option | Effect | Trade-off |
|---|---|---|
| A. Put TPU 8t and 8i on the public price sheet by 2026-12-31 | Keeps the 2026 promise | May launch with thin capacity in one Region |
| B. Reset the date publicly now (recommended if A cannot include usable capacity) | Concedes the slip, but protects the credibility of the next promise | A reset costs credibility now; AWS can cite the slip in capacity deals |
| C. Let the date pass silently | None | The worst option. A silent miss costs more in January. It would be a second slip in a row: Ironwood was promised "in the coming weeks" on 2025-11-06 and reached GA on 2026-03-31 (FACT, H; `04`) [47][48] |

### D4. Anthropic posture

Anthropic is a TPU anchor, with up to 1M TPUs and about 3.5 GW more via Broadcom from 2027 (FACT, H) [49][50][51]. It is also AWS's anchor tenant, and its models hold 55% of measured enterprise spend (INDEPENDENT, M; Menlo is an Anthropic investor) [19]. It is a shared concentration risk for both clouds. The Broadcom ramp is "dependent on Anthropic's continued commercial success" (FACT) [50], and Amazon carries its stake at about $238.7B against $18B invested (ESTIMATE, H; `11-aws-strategy.md`).

| Option | Effect | Trade-off |
|---|---|---|
| A. Deepen, bounded by P0-4 and P0-6 (recommended): first-class Claude on Agent Platform, Gemini Enterprise and Antigravity, and in-country endpoints in Japan and Australia; cache-price latitude only if P0-4 reproduces the gap | Keeps Claude workloads on Google Cloud | Grows a rival model's share. Any price concession benefits Anthropic, in which Amazon holds a large equity stake. Deepens dependence on a supplier aligned with AWS |
| B. Hold the current terms | No new dependence | If P0-4 reproduces, the gap may be unfixable, and Claude buyers default to Bedrock |
| C. De-emphasize Claude to push Gemini | Clear Gemini-first message | Loses the largest pool of model spend while GAP-01 is open |

### D5. Gemini inside AWS estates

| Option | Effect | Trade-off |
|---|---|---|
| A. Make Gemini Enterprise and Agent Platform buyable through AWS Marketplace private offers, keeping Google as the operator (recommended) | AWS-committed buyers can buy Gemini. There is precedent: Anthropic lists a Claude Enterprise seat in AWS Marketplace (FACT, M) [52], and AWS's re:Invent briefing says Salesforce has passed $8B in AWS Marketplace sales (OTHER-CLAIM) [53] | AWS earns listing fees [8]. Gemini spend inside AWS commitments makes AWS the procurement system of record for the customer's AI budget. It depends on AWS accepting the listing and on its commitment-drawdown treatment [INPUT: AWS Marketplace eligibility and drawdown terms for Google Cloud services]; if AWS declines, offer commitment-matching credits on Google Cloud for the overlap period. [INPUT: share of BET-2 and GT-01 target accounts with unburned AWS commitments; Google Cloud Marketplace burn-down rules for third-party AI] |
| B. Offer Gemini on Bedrock (rejected while Gemini leads) | Widest reach inside AWS estates | Gives AWS the one model its catalog lacks and undoes the foundation move. Hands AWS the customer relationship and the governance plane, and makes Gemini one model among many in AWS's catalog |
| C. Neither | Preserves Google procurement only | Leaves BET-2's procurement barrier in place (`05`, hypothesis F) |

### D6. Model compute for agentic and coding work (by day 30)

| Option | Effect | Trade-off |
|---|---|---|
| A. Ring-fenced training and evaluation compute for agentic and coding quality and token efficiency, within D1 (recommended) | Funds P0-6, the foundation move and BET-6 | Less capacity for serving and external sales (D1) |
| B. Efficiency work only, within the current allocation | Cheaper; may move cost per task | Leaves the quality gap in place |
| C. No change | None | GAP-01 persists, and the foundation move has no funding |

### D7. Long-term-support line and naming freeze

Google already publishes that GA Gemini models stay available for at least 12 months, and the delivery ledger finds the policy honored (`04`, PD-G-028) [24]. Customers still face forced migrations every 12–16 months, and the "shorter-term" Flash 3.6 and 3.7 retire after 5–6 months [24]. For a regulated buyer, each migration is a model-risk revalidation. AWS is not clean either: Bedrock allows 45-day Legacy periods for models launched from 2026-09-07 and charges higher, provider-set prices for extended Legacy access (FACT, H) [60][61].

| Option | Effect | Trade-off |
|---|---|---|
| A. Adopt both (recommended). A long-term-support line: at least one GA Gemini model per tier supported for 24 months from GA at its GA price, with 6 months' overlap after its successor is GA in the same regions; at least 6 months' notice of retirement; no automatic routing of a pinned model ID to a different model on any enterprise surface. Plus one Flash line at a time and no top-level renames through 2027 | Answers GAP-05 directly; supports BET-1 and gives BET-4's on-premises buyers the support window they need | Higher serving cost and capacity tied to older models; less marketing flexibility |
| B. Long-term-support line only | Fixes the production-model problem | Renames continue to confuse buyers and partners |
| C. Neither | Keeps the existing 12-month minimum | AWS can keep citing the record (`04`) |

## 7. Risks to the plan

| Risk | Signal to watch | Mitigation |
|---|---|---|
| Capacity contention across the P0s and BET-3 | Allocation disputes escalate; one P0 misses its day-60 milestone on capacity | D1 ranking by margin, the anchor tranche and the floors, reviewed every 30 days |
| Holding prices on scarce capacity | The increases were partly rationing capacity, and held prices raise 429 rates (HYPOTHESIS, M) | The D2 data gate; the 429 SLO and floors in P0-1 |
| Revenue dilution from service credits, migration credits, Claude fixes and quota headroom | Revenue per token falls faster than volume rises [INPUT] | Kill criteria in P0-1 and P0-4; Claude concessions only if P0-4 reproduces |
| Moves that also help AWS or Anthropic | Claude price concessions, Marketplace listings, governance for data that stays on AWS, TPU sales to Anthropic | The "Who else benefits" line on each P0; D4 and D5 trade-offs |
| AWS neutralizes the bets within 12–24 months | Claude 5.5 batch on Bedrock; a top-five speech model GA on Bedrock; AI Factories names a production customer, price or country list by 2027-06-30 [54][55]; Greenlight GA [4]; AWS Context in APAC [56]; external Trainium sales [46]; Trainium4 in H2 2027 [62]; Quick Docs, Sheets and Slides GA [57] | Each bet in `08` has dated invalidation signals; re-rank the bets each quarter |
| Anthropic as a shared concentration | Anthropic shifts incremental capacity to Trainium, declines EC-01 asks, or slows the Broadcom ramp [50] | D4; prefer anchors not tied to AWS for new tranches (D1); keep the Gemini path funded (P0-6) |
| Model-race volatility | A lab release widens GAP-01 during the 90 days | Measure on independent indices; keep Claude first-class as the interim answer |
| Churn during execution | Further retirements, renames or auto-routes before D7 lands | Apply the no-silent-substitution rule and the D7 freeze immediately to anything not yet announced |
| Evidence quality | Artificial Analysis is a single five-day source for Claude cost per task. Menlo is an Anthropic investor, and its fieldwork predates Gemini 4 and the price changes. The 429 reports are anecdotal. The $76K report is a single user's claim (OTHER-CLAIM) | A 30-day verification gate on each P0: replace public baselines with internal telemetry, and downgrade any P0 whose internal data do not confirm the loss |
| Onboarding in AWS-primary estates | First Google workloads stall in procurement and third-party-risk onboarding, which `12`'s weeks exclude | CM-09 onboarding credits; the D5 Marketplace route |
| Microsoft in Microsoft 365 estates | Gemini Enterprise wins in Workspace accounts but not in Microsoft 365 accounts | Scope BET-1 to Workspace estates; use the Microsoft 365 data store as a bridge, not the main play |
| Allocation between Cloud and consumer | Consumer launches take capacity and launch slots from Agent Platform | D1 includes consumer demand; P0-3 requires day-one enterprise GA |
| Precedent from price protection | Every future price change triggers demands for locks | The forward policy (CM-01) sets the rules once: prices change only on new model versions, so exceptions are not negotiated deal by deal |

## Sources

1. MUFG works with AWS to drive transformation toward an AI-native financial group — AWS press release, 2026-12-01. https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption
2. Claude Opus 5.5 model card — AWS Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html
3. Data residency — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
4. AWS Greenlight (Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview
5. KDDI news release (Gemini on Google Distributed Cloud trial) — KDDI, 2026. https://newsroom.kddi.com/english/news/detail/kddi_nr-1103_4634.html
6. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
7. Tech Mahindra and Google Cloud Expand Strategic Partnership to Scale Agentic AI Across Global Enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
8. Understanding listing fees for AWS Marketplace sellers — AWS Docs, 2026-12-05 (accessed). https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html
9. Google TPU Lease: Meta Nears Deal for 75% of Blackstone-Backed Crux AI Capacity — Tech Times (citing Bloomberg), 2026-12-03. https://www.techtimes.com/articles/332116/20261203/google-tpu-lease-meta-nears-deal-75-blackstone-backed-crux-ai-capacity-not-yet-online.htm
10. Alphabet 2026 Q1 Earnings Call transcript — Alphabet, 2026-04-29. https://s206.q4cdn.com/479360582/files/doc_events/2026/Apr/29/2026_Q1_Earnings_Transcript.pdf
11. Alphabet 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
12. Standard PayGo — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
13. Amazon Bedrock endpoints and quotas — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/general/latest/gr/bedrock.html
14. Google Vertex not suitable for small production workloads in practice? Error 429 — Google Developer forums, 2026-02-19. https://discuss.google.dev/t/google-vertex-not-suitable-for-small-production-workloads-in-practice-error-429-resources-exhausted/332643
15. Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/
16. Agent Platform pricing: Gemini and Google models — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
17. Gemini Developer API pricing — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/pricing
18. Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
19. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
20. Amazon Bedrock pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/bedrock/pricing/
21. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
22. Welcome to Gemini at Work 2026: Introducing the Gemini agent — Google Cloud blog, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
23. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
24. Model versions and lifecycle — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
25. Gemini Online Inference API SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
26. Google models (Agent Platform) — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models
27. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
28. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
29. Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
30. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
31. Gemini Enterprise release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
32. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
33. LMArena Agent Index — BenchLeader, 2026-12-05 (accessed). https://www.benchleader.com/benchmarks/lmarena_agent_index
34. Alphabet 2026 Q2 Earnings Call transcript — Alphabet, 2026-07-22. https://s206.q4cdn.com/479360582/files/doc_events/2026/Jul/22/2026_Q2_Earnings_Transcript.pdf
35. Amazon Ergo — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
36. Accelerator-optimized pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/compute/pricing/accelerator-optimized
37. Amazon EC2 On-Demand pricing — AWS, 2026-12-03. https://aws.amazon.com/ec2/pricing/on-demand/
38. Amazon Connect Customer new agentic AI capabilities — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/amazon-connect-new-agentic-ai-capabilities
39. New AWS Local Zone in Hanoi, Vietnam — AWS What's New, 2026-06-19. https://aws.amazon.com/about-aws/whats-new/2026/06/aws-local-zones-hanoi-vietnam/
40. AWS Local Zones locations — AWS, 2026-12-05 (accessed). https://aws.amazon.com/about-aws/global-infrastructure/localzones/locations/
41. Models (Gemini API) — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/models
42. Google Marks First 4-TPU Year with 8tx and 8i Max — TrendForce, 2026-11-10. https://www.trendforce.com/news/2026/11/10/news-google-marks-first-ever-4-tpu-year-with-8tx-and-8i-max-as-8i-max-doubles-hbm-bandwidth-to-tackle-memory-wall/
43. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
44. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
45. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
46. Amazon Q3 Earnings Call Full Transcript (AI-assisted translation) — iTiger, 2026-10-29. https://www.itiger.com/news/1163291845
47. Announcing Ironwood TPUs General Availability and new Axion VMs — Google Cloud blog, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
48. Cloud TPU release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
49. Expanding our use of Google Cloud TPUs and services — Anthropic, 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
50. Broadcom Inc. Form 8-K — SEC EDGAR, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
51. Anthropic expands Google and Broadcom compute partnership — Anthropic, 2026-04-06. https://www.anthropic.com/news/google-broadcom-partnership-compute
52. New ways to build with Claude on AWS — Anthropic, 2026-12-02. https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws
53. 2026 AWS re:Invent News Briefing: AI innovations, AWS news and launches — About Amazon, 2026-12-03. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
54. AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
55. AWS re:Invent 2026 day 3: Claude goes on-premises, Aurora learns to branch, and Swami Sivasubramanian says agents are built on data — iTWire, 2026-12-03. https://itwire.com/business-it-news/data/aws-re-invent-2026-day-3-claude-goes-on-premises-aurora-learns-to-branch-and-swami-sivasubramanian-says-agents-are-built-on-data
56. AWS Context is now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/
57. Quick Docs (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-docs-preview/
58. Amazon Bedrock Service Level Agreement — AWS, page dated 2023-10-04 (fetched 2026-12-05). https://aws.amazon.com/bedrock/sla/
59. BigQuery release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
60. Model lifecycle - Amazon Bedrock (models launched on/after 2026-09-07) — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html
61. Model lifecycle (Legacy) - Amazon Bedrock — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html
62. Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman — The Singju Post, 2026-12-01. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/
