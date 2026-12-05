# 30/60/90-day action plan

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Bottom line

- **Six P0s. All are fixes, not bets.** In each, the evidence shows Google losing material business now or within weeks:
  1. Capacity and quota headroom.
  2. Price predictability before the 2027-01-01 Flash increase.
  3. Enterprise-ready frontier models.
  4. Claude cost per task on Agent Platform.
  5. Gemini 4 processed in Japan.
  6. Agentic and coding model quality and efficiency.
- **The bets in `08-asymmetric-bets.md` start as P1.** Knowledge workers (BET-1), intelligence without migration (BET-2), TPU beyond Google Cloud (BET-3), sovereign AI (BET-4) and voice (BET-5) cannot scale until the P0s land. BET-6, cost per task, is the long-run payoff of P0-2 and P0-6.
- **Three decisions have hard dates:**
  - The 2027 capacity allocation (D1), within 14 days.
  - The pricing doctrine (D2), before 2027-01-01.
  - TPU 8 GA or a public reset (D3), by 2026-12-31.

  Letting any of these dates pass silently is itself a decision, and the worst option.
- **Six concessions fund the plan:**
  1. OpenAI's proprietary models.
  2. A large open-weight model.
  3. On-demand list price for older GPUs.
  4. Japan municipal infrastructure migration.
  5. Replacing Amazon Connect as a platform.
  6. Infrastructure presence in Vietnam and the Philippines.
- **Eleven things to stop.** The biggest are introductory-then-double pricing, parallel short-lived model versions and top-level renames.
- **The largest risk to the plan is one shared TPU and GPU pool.** P0-1 (quotas), P0-5 (Japan), P0-6 (model training), BET-3 (external TPU sales) and BET-6 all draw on it. Without D1, the most recent large deal sets the allocation by default.

## How to read this plan

- **Dates.** Day 0 is 2026-12-05. Day 30 is 2027-01-04, day 60 is 2027-02-03 and day 90 is 2027-03-05.
- **IDs.** Actions are numbered by category:
  - PE: Product and engineering.
  - CM: Commercial.
  - GT: Go-to-market.
  - EC: Ecosystem.
  - EX: Executive engagement.

  Gap IDs (GAP-01 to GAP-23) come from `06-gap-register.md`. Bet IDs (BET-1 to BET-6) come from `08-asymmetric-bets.md`. Decision IDs (D1–D7) are in section 6.
- **Owners and targets.**
  - Accountable owners are functions, never people.
  - Where a baseline or target needs Google-internal data, the plan writes `[INPUT: …]` and states the direction of change.
  - Public baselines are given where they exist.
- **Labels.** (FACT), (AWS-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE) and (HYPOTHESIS), with confidence H, M or L where it is not obvious. Menlo Ventures, cited for spend shares, is an Anthropic investor.

## 1. Principles

### Priority definitions

| Priority | Definition (mandate §11) | Test applied in this plan |
|---|---|---|
| P0 | Actively losing material business; immediate intervention | Public evidence shows business lost or at risk now. That means a management statement, a measured loss of share, a named competitive loss, or a dated change that hits existing spend within 30 days. Every P0 cites that evidence, and has an accountable function, a measurable outcome and 30/60/90-day milestones |
| P1 | Significant competitive risk or revenue opportunity | A material risk or opportunity without evidence of loss now. Most bet enablers sit here, because a bet is an opportunity, not a loss |
| P2 | Longer-term structural investment | Payoff beyond 12 months, or the evidence base is thin |
| Deliberately concede | Not worth pursuing given the opportunity cost | The cost of competing exceeds the value, or the block is contractual. Each concession names what Google does instead and what would reopen it |

### How the actions were ordered

1. **Fix before bet.** A gap that gates several bets ranks above any single bet. The dependency matrix in `08` section 4 shows that GAP-03 (capacity), GAP-04 (price predictability), GAP-06 (frontier availability) and GAP-01 (model quality) gate four to six bets each.
2. **Irreversible dates first.** Some actions have dates that cannot be recovered once they pass: the Flash price increase on 2027-01-01, the TPU 8 GA promise for 2026 and the end of the Code Assist entitlement on 2027-03-31. They come first.
3. **Name the resource conflict.** Where two actions draw on the same TPUs or the same model team, the plan says so and routes the choice to a leadership decision.
4. **Do not copy AWS.** No action matches an AWS launch feature for feature where Google's structure does not support winning.
5. **Measure on public or verifiable evidence where possible.** Where internal data is needed, the plan asks for it rather than assuming it.

### Where this plan differs from earlier priorities

`13-customer-consequences.md` rates several country moves P0. This plan applies the stricter P0 test above and downgrades four of them. It also adds one P0 that 13 does not list, because the gap register rates the gap Critical.

| Move | Earlier rating | This plan | Reason |
|---|---|---|---|
| In-country Gemini 4 Hydrogen in Japan | P0 (13) | P0 (P0-5) | Named loss of the week: MUFG named AWS "one of its primary AI providers" (AWS-CLAIM, H) [1]. Bedrock is the only route to in-country Claude Opus 5.5 in Japan [2][3] |
| In-country Gemini 4 Hydrogen in Sydney | P0 (13) | P1 (PE-05) | AWS is better served in Australia, but the evidence names no lost or at-risk Google deal. Capacity for a second country would compete with P0-5. Promote to P0 if [INPUT: Australian deals lost on residency] shows losses |
| Pay-as-you-go in-India Gemini Flash | P0 (13) | P1 (PE-05) | Google already leads on in-country processing of current models in India (13). The risk is price and the Provisioned Throughput entry ticket, which CM-01 and PE-05 address |
| Publish the Claude 5.5 Singapore status | P0 (13) | P1, done within 30 days (PE-05) | It is a documentation correction, not a loss of business. Do it fast because the current pitch may overstate availability |
| KDDI Gemini-on-GDC to GA | P0 (13) | P1 (EC-02) | Japan's public sector is a Medium-severity gap (GAP-13). AWS's incumbency is not a live deal loss. A partner GA cannot complete in 90 days |
| Agentic and coding model quality | Critical gap (06), not a 13 move | P0 (P0-6) | It is the root cause of the measured spend-share decline (GAP-02) |

## 2. Actions by category

The P0 rows are summarized here and detailed in section 3.

### Product and engineering

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| PE-01 | P0 | GAP-03 | All | Raise Standard PayGo defaults for verified enterprise accounts on Pro-class models. Offer a short, low-commitment Provisioned Throughput trial. Set a published target for quota approval time | Higher defaults on scarce capacity raise 429 risk for existing customers and compete with external TPU sales | EX-01 (D1) |
| PE-02 | P0 | GAP-06, GAP-05 | BET-1, BET-2, BET-5 | Make the frontier enterprise-ready: ungate Gemini 4 Neon or publish the date; extend the latency SLO to Gemini 4; bring Gemini 4 Live to Agent Platform with GA terms; move long decodes to the v1 API | Earlier GA raises safety and capacity risk; ungating Neon exposes scarce capacity to more demand | PE-01, D1 |
| PE-03 | P0 | GAP-07, GAP-14 | BET-1, BET-2 | Close the measured Claude cost-per-task penalty on Agent Platform. Align cache pricing and cache-hit behavior with Bedrock, correct the probable Opus 5.5 global batch price error, and publish a reproducible comparison | Lower revenue per Claude token; strengthens a rival model on Google's own platform | EC-01 (pricing latitude under the Anthropic agreement) |
| PE-04 | P0 | GAP-10, GAP-13 | BET-4 | Pay-as-you-go Gemini 4 Hydrogen with in-Japan processing, with no Provisioned Throughput minimum | Tokyo and Osaka capacity leaves the global pool and lowers utilization | D1 |
| PE-05 | P1 | GAP-10 | BET-4 | In-country Gemini 4 in Sydney. Pay-as-you-go in-India Gemini 3.8 Flash. Resolve and publish the Claude 5.5 Singapore status within 30 days. Seoul next | Each country fragments capacity; the Singapore correction may weaken the current pitch | PE-04 first; D1 |
| PE-06 | P1 | GAP-03 | BET-2, BET-5 | Raise Agent Runtime defaults above 90 queries per minute per project and region, and publish the higher tier | Runtime capacity for agents that may never reach production | PE-01 |
| PE-07 | P1 | Readiness | BET-2 | Bring `CREATE AI INDEX` and `AI.SEARCH` in BigQuery, and Agent Gateway for EKS and AKS, from preview to GA. Ship a reference build for an AWS-resident estate | Engineering diverted from new features; legitimizes running agents on a rival cloud | CM-06 |
| PE-08 | P1 | GAP-15 | BET-1, BET-2, BET-4 | Ship deterministic, out-of-agent policy enforcement for regulated agent deals. AWS's Greenlight is in preview with no price or Regions [4] | Competes for the same agent-platform engineers as PE-06 and PE-07 | — |
| PE-09 | P1 | GAP-05 | BET-1, BET-4, BET-6 | Publish a lifecycle policy as a product feature: a minimum 12-month support window for GA models, and one Flash line at a time | Keeping old models longer raises serving cost and ties up capacity | EX-06 |
| PE-10 | P1 | GAP-04 | BET-6 | Prove spend-cap enforcement: test it, publish the alert and enforcement latency, and fix any delay | Engineering on billing rather than features | CM-01 |
| PE-11 | P1 | GAP-09 | BET-3 | Publish verifiable silicon numbers: Ironwood MLPerf results and a cost-per-token method that others can reproduce | Exposes Google to unfavorable comparisons at some operating points | EX-03 |
| PE-12 | P1 | GAP-16, GAP-11 | BET-2 | One-step ADK deploy to Agent Runtime. Govern Claude Code and Codex sessions through Agent Gateway and Model Armor | Helps rival coding tools run well on Google's governance layer | PE-06 |
| PE-13 | P2 | GAP-20 | BET-3, BET-4 | TPU zones in APAC beyond Tokyo's Trillium | Capital in Regions with uncertain utilization | BET-3 allocation |
| PE-14 | P2 | GAP-22 | — | Managed AP2 option with payment partners. Not a Google-run payments service | Little revenue until agent commerce volume exists | AP2 1.0 |

### Commercial

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| CM-01 | P0 | GAP-04, GAP-02 | BET-1, BET-6 | A price predictability package, published before 2027-01-01: at least 90 days' notice of any increase; no increase within a GA model's first 12 months; price locks for committed customers; a decision on the Flash increase (D2); and an end to billing failed outputs | Lower near-term revenue per token while compute is scarce, and a precedent customers will expect again | D2; PE-10 |
| CM-02 | P1 | GAP-14 | BET-2 | Publish Provisioned Throughput terms for Claude 5.x on Agent Platform, so large Claude buyers can compare it with Bedrock's Reserved tier | Commits capacity to a rival model | EC-01 |
| CM-03 | P1 | GAP-13 | BET-4 | Publish price ranges and lead times for Gemini on Google Distributed Cloud | Published prices anchor every sovereign negotiation | — |
| CM-04 | P1 | GAP-05 | BET-1 | Publish list prices for every Gemini Enterprise edition, and name the Antigravity entitlement that replaces Code Assist before 2027-03-31 | Less room for deal-by-deal discounting | EX-06 |
| CM-05 | P1 | GAP-09 | BET-3 | Price TPU 8 at GA with the same term structure as Ironwood (on-demand, Flex-start, and 1- and 3-year commitments), plus short terms for anchor customers | Short terms lower utilization certainty | EX-03 |
| CM-06 | P1 | Readiness | BET-2 | Publish pricing for BigQuery cross-cloud queries and the cross-cloud gateway, designed to bring W8's 1.29x gap to Option A's 1.09x or better | Gives up some query margin to win model and runtime consumption | PE-07 |
| CM-07 | P1 | — | BET-5 | Outcome-priced voice pilots, charged per contained contact, with design partners | Google takes the model-quality risk; it is hard to compare with per-minute prices | PE-02 (Live on Agent Platform) |
| CM-08 | P2 | GAP-17 | — | Self-serve block pricing for rack-scale A5X | Small segment; most buyers negotiate | — |

### Go-to-market

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| GT-01 | P1 | GAP-05 | BET-1 | Workspace-to-Gemini Enterprise agent-builder play in AWS-primary accounts that run Workspace, led by partners | Ties Cloud AI growth to Workspace renewals; does little in Microsoft 365 estates | CM-04 |
| GT-02 | P1 | GAP-15 | BET-2 | Multi-cloud data play: design partners whose data sits across AWS, Azure and BigQuery, where no single native path covers all of it | Leaves storage revenue with the host cloud | PE-07, CM-06 |
| GT-03 | P1 | GAP-21 | All | Proof-standard selling: lead with independent measurements and dated, delivered commitments. Retire claims the delivery ledger does not support | Fewer headline claims while proof is assembled | PE-03, PE-11 |
| GT-04 | P1 | GAP-13, GAP-10 | BET-4 | Sovereign play for defense, regulated and public-sector buyers that need frontier AI on premises | Long, lumpy cycles | CM-03, EC-02 |
| GT-05 | P1 | GAP-11 | — | Startup motion: price locks and quota floors for startup-program members, "same Claude, half price in batch", and a clean path from AI Studio to Agent Platform billing | Discounts in a segment that changes hands each contract cycle | P0-1, P0-2 |
| GT-06 | P1 | — | BET-5 | Voice specialists who sell Gemini speech models into contact-center partners. First, establish [INPUT: GA status, price and references for Gemini Enterprise for Customer Experience] | Specialist headcount ahead of proven demand | PE-02, EC-05 |
| GT-07 | P2 | GAP-21 | — | Analyst relations built on delivered, dated commitments | Slow to move positioning | GT-03 |

### Ecosystem

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| EC-01 | P1 | GAP-07, GAP-10, GAP-14 | BET-1, BET-2 | Specific asks of Anthropic: pricing latitude for cache and Provisioned Throughput on Agent Platform, and Claude 5.5 regional endpoints in Japan and Australia | Grows a rival model's share on Google's platform; Anthropic is also AWS's anchor tenant | EX-05 (D4) |
| EC-02 | P1 | GAP-13 | BET-4 | Take KDDI's Gemini-on-GDC trial to GA with published pricing [5]. Target ministries and prefectures that want an alternative to the concentration the Digital Agency flagged [6] | Shares margin and the account relationship with KDDI | CM-03 |
| EC-03 | P1 | GAP-11 | BET-1 | Replicate the Tech Mahindra "Client Zero" model with other GSIs: deploy internally first, then resell [7] | Partner margin and channel conflict with direct sales | CM-04 |
| EC-04 | P1 | GAP-02 | BET-1, BET-2 | Make Gemini Enterprise seats and Agent Platform buyable through AWS Marketplace private offers, if D5 approves | AWS earns listing fees [8] and its procurement is legitimized | EX-07 (D5) |
| EC-05 | P1 | — | BET-5 | Put Gemini speech models inside the leading contact-center platforms instead of competing with them | Platform margin goes to partners | PE-02 |
| EC-06 | P1 | GAP-19 | BET-3 | Sign a second TPU anchor customer. Meta is reported to be nearing about 375 MW of TPU leases from Crux AI, unsigned (INDEPENDENT, L–M) [9] | Concentrates customer risk; anchor deals carry lower margins than rental (HYPOTHESIS, M) | D1 |
| EC-07 | P2 | GAP-13 | BET-4 | Host current domestic models (Japan's tsuzumi, Takane and PLaMo; India's and Korea's equivalents) on Agent Platform and Google Distributed Cloud | Promotes non-Gemini models | — |

### Executive engagement

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| EX-01 | P0 | GAP-03, GAP-19 | All | Set the 2027 allocation of TPU and GPU capacity across Cloud quotas, in-country serving, model training and external TPU sales (D1). Covered in P0-1 | Every allocation leaves one claimant short | — |
| EX-02 | P0 | GAP-01, GAP-08, GAP-02 | BET-6 | A funded agentic and coding model program, measured on independent agent indices and cost per task (D6). Covered in P0-6 | Compute diverted from serving and external sales | D1 |
| EX-03 | P1 | GAP-09 | BET-3, BET-6 | Decide by 2026-12-31: TPU 8t and 8i on the public price sheet, or a public reset of the date now (D3) | A rushed GA may launch thin; a reset concedes the slip | — |
| EX-04 | P0 | GAP-04 | BET-6 | Approve the pricing doctrine behind CM-01 before 2027-01-01 (D2). Covered in P0-2 | Revenue per token versus trust | — |
| EX-05 | P1 | GAP-07, GAP-12 | BET-1, BET-2, BET-3 | Set the Anthropic posture (D4) | Every option has a cost; see D4 | — |
| EX-06 | P1 | GAP-05 | BET-1, BET-4 | Freeze top-level product names through 2027 and adopt the lifecycle policy (D7) | Less room for marketing repositioning | — |
| EX-07 | P1 | GAP-02 | BET-2 | Approve selling Gemini inside AWS estates through AWS Marketplace, not by placing Gemini on Bedrock (D5) | Pays AWS a fee and accepts AWS procurement as a channel | — |
| EX-08 | Deliberately concede | GAP-12 | — | Stop pursuing OpenAI's proprietary models while current terms hold | Concedes about a third of measured model spend | — |

## 3. P0 detail

### P0-1. Capacity and quota headroom

**Actions:** PE-01 and EX-01. **Gaps:** GAP-03. **Bets gated:** all six.

**Why P0 (evidence of business lost now).**
- Alphabet's management said "Cloud revenue would have been higher if we were able to meet the demand" (FACT, H) [10]. On the Q3 call it called Google "supply constrained" (GOOGLE-CLAIM, H that it was said) [11].
- Standard PayGo organization limits for Pro-class models start at 500K tokens per minute (Tier 1). They reach 10M only at Tier 4, which requires more than $50K of spend in 30 days. Standard PayGo "doesn't reserve dedicated capacity or provide assured throughput" (FACT, H) [12].
- Bedrock's default quota for Claude Opus 5.5 is 30M tokens per minute cross-region (FACT, H) [13].
- Developers report 429 errors at low production volume (INDEPENDENT, L–M) [14].
- AWS is also constrained. Amazon's CEO said demand exceeds capacity in 2026 and will again in 2027 (AWS-CLAIM) [15].

**Accountable function.** Cloud AI infrastructure capacity planning, with Agent Platform product management. Leadership sets the allocation (D1).

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| 429 rate | Share of Standard PayGo requests returning resource-exhausted errors, by tier, model and region, per 30 days | [INPUT: baseline] | Below baseline in each 30-day period. Size: [INPUT: level capacity planning can guarantee] |
| Quota approval time | Median time from a verified enterprise quota-increase request to approval | [INPUT: baseline] | Below baseline. Publish the internal service level |
| Published entry headroom | Default tokens per minute for Tier 1 and Tier 2 verified enterprise accounts on Pro-class models | 500K at Tier 1 (FACT) [12] | Higher published default. Size: [INPUT: headroom capacity planning can back] |
| Capacity-related deal loss | Count and value of deals lost or delayed with capacity as a recorded reason | [INPUT: baseline] | Below baseline |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 30 | 2027-01-04 | D1 decided. All four metrics instrumented, with baselines. Short Provisioned Throughput trial designed |
| 60 | 2027-02-03 | New Tier 1–2 defaults for verified enterprise accounts published on the Standard PayGo page. Provisioned Throughput trial live. Internal quota-approval service level in force |
| 90 | 2027-03-05 | First 60-day read of all four metrics. Defaults adjusted up or held, based on the 429 rate |

**Trade-off.** Higher defaults on scarce capacity raise 429 risk for existing customers. Each TPU used for headroom is not sold externally (BET-3) or used for training (P0-6).

**Leading indicators.**
- Backlog of quota-increase requests.
- 429 rate in the first week after each default change.
- Share of new enterprise proofs of concept that start on the Provisioned Throughput trial.
- Volume of public developer reports of 429s.

**Kill or adjust criteria.**
- If the 429 rate for committed customers rises above baseline for two consecutive weeks after a default change, stop raising defaults and move headroom to the Provisioned Throughput trial.
- If deal-loss data show capacity is not a recorded reason in a material share of losses, downgrade to P1. [INPUT: materiality threshold]

### P0-2. Price predictability before 2027-01-01

**Actions:** CM-01 and EX-04, supported by PE-10. **Gaps:** GAP-04 and GAP-02. **Bets gated:** BET-1 and BET-6.

**Why P0 (evidence of business at risk now).**
- Five changes to Google's own model pricing raise customer costs between July 2026 and January 2027 (FACT, H) [16][17][18]:
  1. Regional endpoints cost 10% more from 2026-07-01.
  2. Output above 32K tokens is billed even when the request fails, from 2026-11-13.
  3. Gemini 4 Carbon and Argon doubled to $4/$20 on 2026-12-01.
  4. Gemini 3.6–3.8 Flash doubles to $1.50/$7.50 on 2027-01-01.
  5. Gemini 4 cache writes are billed at 1.25x input from 2027-01-12.
- Google's share of measured enterprise LLM API spend fell from 21% to 9%. Menlo, an Anthropic investor, says Google's remaining spend skews to Flash (INDEPENDENT, M) [19]. The Flash increase therefore hits the spend Google still has, 27 days from now.
- Claude prices on Bedrock are flat or falling. Bedrock cut the Sonnet 5.5 cache-read price by 50% (FACT, H) [20].
- A widely discussed report describes an Agent Platform budget alert arriving about 10 hours late on a $76K bill (INDEPENDENT, M; single report) [21]. Google has announced real-time spend caps (GOOGLE-CLAIM) [22]; neither has been independently tested.

**Accountable function.** Cloud AI pricing, with Cloud billing product management. Leadership approves the doctrine (D2).

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Gemini spend retention | Net revenue retention of Gemini API spend by tier (Flash; Carbon and Argon) for accounts active in November 2026, measured monthly | [INPUT: baseline, November 2026] | At or above baseline through 2027-03-31 |
| Locked share | Share of Gemini spend under price locks or committed contracts | [INPUT: baseline] | Above baseline |
| Downgrade rate | Share of accounts moving spend from Gemini to Claude, to lower Gemini tiers or off platform after 2026-12-01 and 2027-01-01 | [INPUT: baseline] | Below baseline |
| Failed-output billing | Customers billed for failed outputs | Policy in effect since 2026-11-13 (FACT) [18] | Zero after the policy change, with credits for past charges |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 30 | 2027-01-04 | D2 decided and the price-change policy published by 2026-12-31. Flash decision in effect on 2027-01-01. Failed-output billing ended or credited |
| 60 | 2027-02-03 | Price locks offered in all committed renewals. Spend-cap enforcement tested, with latency published (PE-10) |
| 90 | 2027-03-05 | First read of retention, locked share and downgrade rate. Decide whether to extend or end any Flash deferral |

**Trade-off.** Lower near-term revenue per token while compute is scarce. Less freedom to use price to ration capacity. A precedent customers will expect at every future change.

**Leading indicators.**
- Sales escalations and support cases citing price.
- Flash token volume in the first two weeks of January compared with December.
- Renewal cycle time.
- Public developer commentary on Gemini pricing.

**Kill or adjust criteria.**
- If retention holds at baseline for 60 days in segments that did not receive locks, narrow locks to committed customers only.
- If retention falls even with locks, price is not the main driver. Shift effort to P0-3 and P0-6.

### P0-3. Enterprise-ready frontier models

**Actions:** PE-02. **Gaps:** GAP-06 and GAP-05. **Bets gated:** BET-1, BET-2 and BET-5.

**Why P0 (evidence of business lost now).**
- Gemini 4 Neon is GA but "available to verified enterprise customers in select regions". It has only global, us and eu endpoints, no tuning, and fixed temperature and top-p (FACT, H) [23].
- No Gemini 3.x Pro model reached GA. Gemini 3.1 Pro has been in preview since 2026-02-19 (FACT, H) [24].
- The latency SLO covers only Gemini 2.5 models (FACT, M) [25].
- Gemini 4 Live is on the Gemini API but not on Agent Platform (FACT, M) [26].
- Long decodes on Gemini 4 work only on the v1beta1 API, a known issue (FACT, H) [23][18].
- The delivery ledger records that customers needing GA terms stayed on Gemini 2.5 Pro until Argon arrived (FACT, H; `04-promise-delivery-ledger.md`).
- On Bedrock, Claude Fable 5.2, Claude Opus 5.5 and GPT-6.2 Astra are GA with published prices and quotas (FACT, H) [20][27]. Workloads that cannot wait move to them.

**Accountable function.** Agent Platform product management, with Google DeepMind release management.

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Neon access | Neon ungated, with published quotas and regional endpoints | Gated; global, us and eu only (FACT) [23] | Ungated, or a published date |
| SLO coverage | Number of Gemini 4 models covered by the latency SLO | 0 (FACT) [25] | All GA Gemini 4 models |
| Live on Agent Platform | Gemini 4 Live on Agent Platform with GA terms | Not listed (FACT) [26] | GA by 2027-03-31 |
| Long decode on v1 | Long decodes supported on the v1 API | v1beta1 only (FACT) [23] | Supported on v1 |
| Time to enterprise GA | Days from a model's first public launch to GA on Agent Platform with SLA, regional endpoints and tuning | [INPUT: baseline from the Gemini 4 family] | Below baseline for the next release |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 30 | 2027-01-04 | Neon gating reason recorded [INPUT] and an ungating date set. SLO extension drafted. v1 long-decode fix scheduled |
| 60 | 2027-02-03 | Neon ungated or its date published. SLO extended to Carbon and Hydrogen. Gemini 4 Live in preview on Agent Platform with a GA date |
| 90 | 2027-03-05 | Gemini 4 Live GA on Agent Platform (BET-5 depends on this by 2027-03-31). The next model release ships with day-one GA terms |

**Trade-off.** Earlier GA raises safety and capacity risk. Ungating Neon exposes scarce capacity to more demand, in direct conflict with P0-1.

**Leading indicators.**
- Enterprise requests for Neon access, and approval time.
- Share of Gemini 4 traffic on preview or v1beta1 endpoints.
- Share of enterprise traffic still on Gemini 2.5.

**Kill or adjust criteria.**
- If Neon is gated for capacity, sequence it behind P0-1 and publish a date rather than ungating early.
- If Live cannot reach GA on Agent Platform by 2027-03-31, publish a date and narrow BET-5 to Gemini API customers until it does.

### P0-4. Claude cost per task on Agent Platform

**Actions:** PE-03, supported by EC-01. **Gaps:** GAP-07 and GAP-14. **Bets gated:** BET-1 and BET-2, in deals where the customer picks Claude.

**Why P0 (evidence of business at risk now).** Claude holds 55% of measured enterprise LLM API spend (INDEPENDENT, M; Menlo is an Anthropic investor) [19]. List prices are identical on both clouds, but Artificial Analysis measures a higher cost per task on Google's endpoint. It attributes most of the difference to cache pricing and cache handling (INDEPENDENT, M) [28][29].

| Model and setting | Google endpoint | Comparison endpoint | Ratio (ESTIMATE, from the figures) |
|---|---|---|---|
| Opus 5.5, maximum effort | $11.79 | $10.04 on Bedrock | 1.17x |
| Opus 5.5, low effort | $2.64 | $0.98 elsewhere | 2.69x |
| Sonnet 5.5, maximum effort | $14.47 | $8.91 on Bedrock | 1.62x |

Technical buyers check these provider pages when they choose a host. Separately, Google lists the Opus 5.5 global batch price at $2.50/$12.50. That is above Anthropic's $2/$10 and above Google's own US multi-region batch price of $2.20/$11, which makes it a probable page error (FACT for the listing; M for the error) [30].

**Accountable function.** Agent Platform partner-model product management, with Cloud AI pricing.

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Measured cost-per-task ratio | Artificial Analysis cost per task for each measured Claude 5.5 configuration on Google's endpoint, divided by the same figure on Bedrock or the lowest comparison endpoint | 1.17x, 2.69x and 1.62x (public) [28][29] | At or below 1.0x on every configuration measured |
| Cache-hit rate | Cache-hit rate on Claude traffic on Agent Platform compared with expected behavior | [INPUT: baseline] | Above baseline |
| Batch price page | Opus 5.5 global batch price consistent with the policy of 50% off list | $2.50/$12.50 listed [30] | Corrected within 30 days |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 30 | 2027-01-04 | Root cause confirmed with telemetry: price, handling or both [INPUT]. Batch price page corrected. Pricing latitude raised with Anthropic (EC-01) |
| 60 | 2027-02-03 | Cache-handling fix shipped. Cache pricing aligned, where the agreement allows |
| 90 | 2027-03-05 | Artificial Analysis re-measurement at or below parity. A reproducible comparison published for buyers |

**Trade-off.** Lower revenue per Claude token. A stronger rival model on Google's own platform, which dilutes the Gemini-first economics of BET-6. Google's room to move may be limited by its terms with Anthropic. [INPUT: pricing latitude under the Anthropic distribution agreement]

**Leading indicators.**
- Claude token volume on Agent Platform per active account.
- Win/loss notes that cite Claude cost on Google.
- Cache-hit rate after each fix.

**Kill or adjust criteria.**
- If customer telemetry shows parity and the measured gap is an artifact of the benchmark set-up, publish the method and downgrade to P1.
- If the Anthropic agreement blocks price changes, fix handling only and lead with the 50% batch tier, which Bedrock does not offer for the newest Claude models (FACT, H) [30][20].

### P0-5. Gemini 4 processed in Japan

**Actions:** PE-04. **Gaps:** GAP-10 and GAP-13. **Bets gated:** BET-4.

**Why P0 (evidence of business lost now).**
- At re:Invent, MUFG named AWS "one of its primary AI providers". A secure Bedrock API environment and Claude Code through Bedrock are in production, and a 2,500-seat Amazon Connect deployment is planned (AWS-CLAIM, H) [1].
- Bedrock's Japan geo profile covers Claude Opus 5.5 (FACT, H) [2].
- Google processes only Gemini 3.5 Flash, 3.8 Flash and 2.5 Pro in Japan, and all three require Provisioned Throughput. Neither Gemini 4 nor Claude is processed in Japan (FACT, H) [3].
- Gemini 2.5 Pro was removed from Gemini Enterprise in Japan on 2026-10-20 (FACT, H) [31].
- Result: Bedrock is the only route to a current frontier model processed in Japan.

**Accountable function.** Cloud AI go-to-market for JAPAC, with Agent Platform product management and Cloud AI infrastructure capacity planning.

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Availability | Gemini 4 Hydrogen with in-Japan processing on pay-as-you-go, without a Provisioned Throughput minimum | Not available (FACT) [3] | GA by day 90 |
| Win rate | Win rate in Japanese regulated financial-services and public-sector AI deals that require in-country processing | [INPUT: baseline] | Above baseline over the two quarters after GA |
| Residency-blocked pipeline | Value of Japan pipeline where in-country frontier processing is a recorded blocker | [INPUT: baseline] | Below baseline |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 30 | 2027-01-04 | Tokyo and Osaka capacity allocated under D1. Japanese financial-services and public-sector accounts with residency requirements listed [INPUT] |
| 60 | 2027-02-03 | Preview with design partners. Regional price published, using the same 10% regional uplift as today |
| 90 | 2027-03-05 | GA. Sales enablement for Japanese financial services, alongside the KDDI sovereign path (EC-02) |

**Trade-off.** Tokyo and Osaka capacity leaves the global pool, which lowers utilization. A Japan-first choice delays Sydney (PE-05).

**Leading indicators.**
- Design-partner sign-ups.
- Japanese accounts asking for in-country Gemini 4.
- Share of Japanese Gemini traffic on global endpoints.

**Kill or adjust criteria.**
- If no Japanese financial-services account records in-country Gemini 4 as a blocker [INPUT], downgrade to P1.
- If capacity cannot be allocated, publish a GA date and offer Single Zone Provisioned Throughput on trial terms in the meantime.

### P0-6. Agentic and coding model quality and efficiency

**Actions:** EX-02. **Gaps:** GAP-01, GAP-08 and GAP-02. **Bets gated:** BET-6 directly; the margins of BET-1 and BET-2.

**Why P0 (evidence of business lost now).**
- On the Artificial Analysis index, Claude Fable 5.2 scores 65 and GPT-6.2 Astra and Gemini 4 Neon score 62 (INDEPENDENT, H) [32].
- Neon costs $6.44 per index task against $4.00 for Astra at the same score, because it uses more tokens. No Google model sits on the cost-per-task Pareto frontier (INDEPENDENT, M) [32].
- On the Arena Agent Index, Neon scores 1313.3 against 1435.3 for Claude Fable 5.2 (INDEPENDENT, M) [33].
- Alphabet's CEO said coding and agentic coding is an area where "we need to improve" (FACT, H) [34].
- Coding apps take $34.0B of enterprise spend, and 70% of it goes to lab-built tools. Google's share of enterprise LLM API spend fell from 21% to 9% (INDEPENDENT, M; Menlo is an Anthropic investor) [19].
- The gap is not universal: Neon leads Artificial Analysis's Finance and Legal indices (`06`, GAP-01).

**Accountable function.** Google DeepMind model development, with Cloud AI product management. Leadership sets the compute allocation (D6).

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Index gap | Best Gemini score minus best score on the Artificial Analysis index | −3 (62 against 65) (public) [32] | Gap closed. Timing: [INPUT: target set by model development] |
| Agent arena gap | Best Gemini score minus best score on the Arena Agent Index | −122 (1313.3 against 1435.3) (public) [33] | Gap narrowed at each release |
| Cost per task | Cost per Artificial Analysis index task for the best Gemini model | $6.44, against $4.00 for Astra at the same score (public) [32] | A Gemini model on the cost-per-task Pareto frontier |
| Spend share | Google's share of enterprise model API spend on an internal measure, since Menlo is a single source and an Anthropic investor | [INPUT: baseline] | Above baseline |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 30 | 2027-01-04 | D6 decided: compute for agentic and coding work. Targets and evaluation suites fixed on independent indices. Default reasoning budgets reviewed for Neon and Hydrogen |
| 60 | 2027-02-03 | Token-efficiency controls shipped: lower verbose defaults and reasoning-budget controls exposed on Agent Platform. Internal runs on the independent suites |
| 90 | 2027-03-05 | Next Gemini update measured publicly on Artificial Analysis and the Arena Agent Index, with cost per task published |

**Trade-off.** Training compute is diverted while Google says it is supply constrained. That conflicts with P0-1, P0-5 and BET-3. Shorter reasoning can lower scores on hard tasks. Each lab release moves the target.

**Leading indicators.**
- Tokens per index task on internal runs.
- Results on independent agentic suites at each internal checkpoint.
- Developer adoption of the Gemini models in Antigravity [INPUT].

**Kill or adjust criteria.** The quality gap cannot be closed in 90 days, so the 90-day test is on efficiency and on whether compute is allocated.
- If the efficiency controls do not lower measured cost per task by day 90, route price-sensitive agent work to the Flash tier and to Claude on Agent Platform (P0-4) while the model program continues.
- Review the program each quarter against independent indices, not preference arenas.

## 4. Deliberately concede

| Concession | Gap | Why concede | Opportunity cost of not conceding | What Google does instead | What would reopen it |
|---|---|---|---|---|---|
| OpenAI's proprietary models | GAP-12 | The block is contractual. AWS is the "exclusive third-party cloud distribution provider for OpenAI Frontier", and Azure keeps API exclusivity (FACT, H) [27] | Executive and partnership time with no path to a deal. A mixed signal to Anthropic at the moment EC-01 needs its cooperation | Govern multi-model agent traffic, including agents that call OpenAI, through the cross-cloud Agent Gateway (PE-07). Compete with Gemini plus Claude | A change in OpenAI's distribution terms |
| A large open-weight model to answer Ergo | GAP-23 | Demand is unproven. Ergo scores 38 (rank 18) and is verbose (INDEPENDENT, H) [35]. Third-party open models on Agent Platform are often cheaper than on Bedrock (FACT, H) [30][20] | Training compute diverted from P0-6 when compute is scarce | Gemma, plus third-party open-weight models hosted at lower prices | A sovereign segment that demonstrably requires a US 1T-class open-weight model |
| On-demand list price for older GPUs | GAP-18 | H100 on demand costs $11.68 per GPU-hour on Google (A3 Mega) against $6.88 on AWS (P5) (FACT, H) [36][37]. Google is cheaper on flexible and committed capacity, and committed buyers are well served (`06`, GAP-18) | Capacity and margin spent on bursty, low-retention demand while quotas (P0-1) are short | Make DWS flex-start the default entry point for experiments | Exploratory workloads that convert to committed spend on AWS at a measurable rate [INPUT] |
| Japan municipal infrastructure migration | GAP-13 | Municipal use: AWS 1,564, OCI 461, Google 8 (INDEPENDENT, H) [6] | Sales effort with low win odds, better spent on the AI layer | Compete for the AI layer above AWS-hosted systems through BigQuery cross-cloud, Gemini Enterprise and KDDI's sovereign Gemini (EC-02) | Government Cloud procurement rules that favor multi-provider AI |
| Replacing Amazon Connect as a platform | — | Connect is the incumbent, and MUFG plans a 2,500-seat deployment (AWS-CLAIM) [1]. Connect added agentic capabilities on 2026-11-30 [38] | Platform build and direct sales effort against an incumbent, when Google's advantage is the speech model, not the platform | Gemini speech models inside contact-center partners (EC-05, BET-5) | Google's contact-center product proves GA status, price and references [INPUT] |
| Infrastructure presence in Vietnam and the Philippines | — | AWS has Local Zones in Hanoi and Manila; Google has no presence (FACT, H) [39][40] | Capital in small markets while APAC capacity is short in Japan and Australia | Sell global-endpoint Gemini through partners | Residency rules that make in-country processing mandatory for large buyers |

## 5. Stop doing

| Stop | Evidence | What it frees | Trade-off |
|---|---|---|---|
| Introductory-then-double pricing | Carbon and Argon launched at $2/$10 and doubled to $4/$20. Flash 3.6–3.8 doubles on 2027-01-01 (FACT, H) [16] | The credit-back promotion budget, which can fund price locks (CM-01) | Less use of price to ration scarce capacity |
| Parallel short-lived model versions | Flash 3.6, 3.7 and 3.8 run side by side, and 3.6 and 3.7 retire on 2027-01-28 after 5–6 months. Argon was deprecated on the Gemini API about 10 weeks after launch (FACT, H) [24][41] | Serving capacity, and customers' re-validation effort | Slower release cadence on any one line |
| Top-level product renames | Vertex AI became Agent Platform. Agentspace became Gemini Enterprise and is now marketed as "Gemini for business". NotebookLM Enterprise was renamed twice in 2026 (FACT, H) [31] | Re-certification cost for customers and partners; documentation continuity | Less room to reposition |
| Launching on the consumer API first | Gemini 4 Live is on the Gemini API but not on Agent Platform (FACT, M) [26] | Enterprise launches at the moment of attention | Slower consumer launches, or a split team |
| Undated hardware announcements | TPU 8tx and 8i Max were announced on 2026-11-09 without dates (FACT, M) [42]. TPU 8t and 8i were promised for "later this year" and are not on the price sheet (FACT, H) [43][44] | Credibility in multi-year capacity deals (BET-3) | Less pre-announcement demand capture |
| Indefinite frontier previews | Gemini 3.1 Pro has been in preview since 2026-02-19, about 9.5 months (FACT, H) [24] | Enterprise trust in the release path (P0-3) | Some models ship later, or not at all |
| Feature work on overlapping retrieval products | RAG Engine, Agent Search, Vector Search, BigQuery vector search and AlloyDB AI overlap (`05`, hypothesis E) | Engineers for PE-07, with BigQuery named the default agent data path | Some existing customers wait longer for features; lifecycle commitments must still be honored |
| Unconverted free-tier frontier capacity | Gemini 4 Hydrogen has a free tier on the Gemini API (FACT, H) [17] | Capacity for P0-1 headroom. [INPUT: share of frontier capacity consumed by free-tier traffic that never converts] | Fewer developers trying the newest model |
| Claims the evidence does not support | "Fewer services" at the agent layer is not supported (`05`, hypothesis E). Counting Android, Chrome or YouTube as enterprise AI channels is not supported (`05`, hypothesis G) | Sales time and credibility (GT-03) | Fewer headline claims |
| Pursuing OpenAI's proprietary models | See section 4 [27] | Executive time | — |
| Billing failed outputs | Output over 32K tokens is billed even when the request fails, since 2026-11-13 (FACT, H) [18] | Finance-team trust (P0-2) | Lost revenue on failed long decodes, and possible abuse that needs rate controls |

## 6. Decisions required from leadership

### D1. The 2027 allocation of TPU and GPU capacity (by 2026-12-19)

The claimants are Cloud quota headroom (P0-1), in-country serving (P0-5, PE-05), model training (P0-6), external TPU sales (BET-3, EC-06) and Gemini volume (BET-6). Google calls itself supply constrained [11], and TPU system sales were a meaningful contributor to Q3 Cloud growth (FACT) [45].

| Option | Effect | Trade-off |
|---|---|---|
| A. Cloud quotas and in-country serving first | Fixes P0-1 and P0-5 fastest | Slows BET-3 while AWS's external Trainium sales are still planned for end-2027 (AWS-CLAIM) [46]. Lower-margin anchor deals wait |
| B. External TPU sales first | Locks in anchor revenue and the TPU ecosystem | Quotas stay tight, and the P0-1 losses continue |
| C. Explicit floors for each claimant, reviewed every 30 days (recommended) | Every P0 gets a guaranteed minimum; the rest goes to the highest marginal return | Slower decisions on large deals; requires an internal market for capacity. [INPUT: floor sizes] |

### D2. Pricing doctrine and the 2027-01-01 Flash increase (before 2027-01-01)

| Option | Effect | Trade-off |
|---|---|---|
| A. Defer the Flash increase for all customers | Removes the near-term churn trigger | Largest revenue cost; teaches the market that announced increases are negotiable |
| B. Hold current Flash prices for committed and startup-program customers, publish the price-change policy and end failed-output billing (recommended) | Protects the spend Google already has and the startup funnel; makes future increases predictable | Two price tiers to administer; customers without commitments may churn |
| C. Proceed as announced | Highest revenue per token | Confirms the pattern GAP-04 describes, just as AWS is cutting Claude cache prices [20] |

### D3. TPU 8 GA or public reset (by 2026-12-31)

| Option | Effect | Trade-off |
|---|---|---|
| A. Put TPU 8t and 8i on the public price sheet by 2026-12-31 | Keeps the 2026 promise | May launch with thin capacity in one Region |
| B. Reset the date publicly now (recommended if A cannot include usable capacity) | Concedes the slip, but protects the credibility of the next promise | AWS can cite the slip in capacity deals |
| C. Let the date pass silently | None | The worst option. It would be a second slip in a row: Ironwood was promised "in the coming weeks" on 2025-11-06 and reached GA on 2026-03-31 (FACT, H; `04`) [47][48] |

### D4. Anthropic posture

Anthropic is a TPU anchor, with up to 1M TPUs and about 3.5 GW more via Broadcom from 2027 (FACT, H) [49][50][51]. It is also AWS's anchor tenant, and its models hold 55% of measured enterprise spend [19].

| Option | Effect | Trade-off |
|---|---|---|
| A. Deepen: first-class Claude on Agent Platform, Gemini Enterprise and Antigravity, plus regional endpoints and cache-pricing latitude (recommended, bounded by P0-6) | Keeps Claude workloads on Google Cloud; fixes P0-4 | Grows a rival model's share; deepens dependence on a supplier aligned with AWS |
| B. Hold the current terms | No new dependence | P0-4 may be unfixable, and Claude buyers default to Bedrock |
| C. De-emphasize Claude to push Gemini | Clear Gemini-first message | Loses the largest pool of model spend while GAP-01 is open |

### D5. Gemini inside AWS estates

| Option | Effect | Trade-off |
|---|---|---|
| A. Make Gemini Enterprise and Agent Platform buyable through AWS Marketplace private offers, keeping Google as the operator (recommended) | AWS-committed buyers can buy Gemini. There is precedent: Anthropic lists a Claude Enterprise seat in AWS Marketplace (FACT, M) [52], and AWS's re:Invent briefing says Salesforce has passed $8B in AWS Marketplace sales (OTHER-CLAIM) [53] | AWS earns listing fees [8] and its procurement is legitimized |
| B. Offer Gemini on Bedrock | Widest reach inside AWS estates | Hands AWS the customer relationship and the governance plane, and makes Gemini one model among many in AWS's catalog |
| C. Neither | Preserves Google procurement only | Leaves BET-2's procurement barrier in place (`05`, hypothesis F) |

### D6. Model compute for agentic and coding work (by day 30)

| Option | Effect | Trade-off |
|---|---|---|
| A. Ring-fenced training and evaluation compute for agentic and coding quality and token efficiency (recommended) | Funds P0-6 and BET-6 | Less capacity for serving and external sales (D1) |
| B. Efficiency work only, within the current allocation | Cheaper; may move cost per task | Leaves the quality gap and the spend-share decline in place |
| C. No change | None | GAP-01 and GAP-02 persist |

### D7. Lifecycle policy and naming freeze

| Option | Effect | Trade-off |
|---|---|---|
| A. Adopt both: a 12-month minimum support window for GA models, one Flash line at a time and no top-level renames through 2027 (recommended) | Answers GAP-05 directly; supports BET-1 and BET-4 | Higher serving cost; less marketing flexibility |
| B. Lifecycle policy only | Fixes the production-model problem | Renames continue to confuse buyers and partners |
| C. Neither | None | AWS can keep citing the record (`04`) |

## 7. Risks to the plan

| Risk | Signal to watch | Mitigation |
|---|---|---|
| Capacity contention across the P0s and BET-3 | Allocation disputes escalate; one P0 misses its day-60 milestone on capacity | D1 floors, reviewed every 30 days |
| Revenue dilution from price locks, Claude cost fixes and quota headroom | Revenue per token falls faster than volume rises [INPUT] | Kill criteria in P0-2 and P0-4; narrow locks to committed customers |
| AWS neutralizes the bets within 12–24 months | Claude 5.5 batch on Bedrock; a top-five speech model GA on Bedrock; AI Factories names a production customer, price or country list by 2027-06-30 [54][55]; Greenlight GA [4]; AWS Context in APAC [56]; external Trainium sales [46]; Quick Docs, Sheets and Slides GA [57] | Each bet in `08` has dated invalidation signals; re-rank the bets each quarter |
| Dependence on Anthropic | Anthropic shifts incremental capacity to Trainium or declines EC-01 asks | D4; keep the Gemini path funded (P0-6) |
| Model-race volatility | A lab release widens GAP-01 during the 90 days | Measure on independent indices; keep Claude first-class as the interim answer |
| Churn during execution | Further retirements or renames before D7 lands | Apply the D7 freeze immediately to anything not yet announced |
| Evidence quality | Artificial Analysis is a single source for cost per task; Menlo is an Anthropic investor; the 429 reports are anecdotal; the $76K report is a single case | A 30-day verification gate on each P0: replace public baselines with internal telemetry, and downgrade any P0 whose internal data do not confirm the loss |
| Microsoft in Microsoft 365 estates | Gemini Enterprise wins in Workspace accounts but not in Microsoft 365 accounts | Scope BET-1 to Workspace estates; use the Microsoft 365 data store as a bridge, not the main play |
| Allocation between Cloud and consumer | Consumer launches take capacity and launch slots from Agent Platform | D1 includes consumer demand; P0-3 requires day-one enterprise GA |
| Precedent from grandfathering | Every future price change triggers demands for locks | The published policy (CM-01) sets the rules once, so exceptions are not negotiated deal by deal |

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
