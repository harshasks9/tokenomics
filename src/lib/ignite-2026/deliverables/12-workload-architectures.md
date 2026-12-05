# Eight workloads: Microsoft vs Google reference architectures and cost per outcome

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Bottom line

- **Where people are part of the outcome, the cloud rarely decides cost per outcome at list price.** Review, escalation and rework cost $2.0M, $10.7M and $1.9M a month in W2, W4 and W6. The AI and cloud bills in the same workloads are $0.02M to $0.59M. W4's AI cost gap equals 1.9 points of containment; W6's equals 0.009 points of straight-through processing (ESTIMATE, workbook).
- **Same Claude model, same list price.** Claude list prices match on Microsoft Foundry and Agent Platform, including cache prices [3][4]. Token lines are identical in every same-model case. The gaps that remain come from four places:
  - Batch. Vertex has Claude batch at 50% of list on Sonnet 5.5, Haiku 5.5 and Fable 5.2, and 62.5% on Opus 5.5 [4]. Foundry batch for Claude was not confirmed (W1A).
  - Agent runtime metering and memory (W5).
  - Residency SKUs (W6).
  - Where the data lives (W8).
- **Microsoft wins on fit where the estate is Microsoft's:**
  - GitHub-centric coding (W2): 17% lower AI and cloud cost per merged pull request and 3 weeks to production against 8.
  - Knowledge work on Microsoft 365 E3 (W3A): the same $30 seat, Copilot inside the apps, fewer security boundaries. Cost is level (1.00x) once metered use is priced the same on both sides.
  - EU regulated workflows on an E5 estate (W6): cost is a draw and governance stays on one plane.
  - Agents over data in Fabric (W8B): Google costs 1.30x.
- **GPT-6.2 Sol is Microsoft's strongest value signal on the AA index, and Agent Platform has no counterpart.** Sol has the same per-token list price as Claude Sonnet 5.5 on Foundry [1][3]. On Artificial Analysis (AA) it scores 57 at $1.01 per index task (Max), against 54 at $3.16 for Gemini 4 Hydrogen (Xhigh) and 55 at $10.02 for Sonnet 5.5 (Max) (INDEPENDENT, M) [31]. An AA task is a long agentic run at each model's top setting, so it does not translate into per-request cost, and this study does not scale it onto W1B or W6. Hydrogen's first answer token also arrives sooner (44 s against 133 s).
- **Google wins on price structure:**
  - Workspace with Gemini included (W3B): Microsoft costs 2.5x a seat including the suite ($35 against $14 at list, acceptance assumed equal). On AI alone it is $21 against $0. Microsoft's $23.50 bundle offer gives 1.68x, and a Google buyer who adds Gemini Enterprise Business for agents pays the same (1.00x).
  - Claude batch (W1A): Microsoft costs 1.32x at list. Measured cost per task runs the other way (below).
  - Live API voice (W4): leans Google on AI cost (Microsoft 2.63x) on one measured price; a draw in total (1.03x). Confidence L, because Google's figure is an AA-measured cost, not a list price, and Microsoft's GA GPT-Realtime-2.1 mini tier could not be priced.
  - Ironwood pre-training (W7A): Microsoft costs 3.58x at 1-year list. About 2.06x of that is Azure's GB200 list price against Ironwood's; the rest is one MLPerf ratio at 8,000 to 10,000 chips, applied to a different job. NVIDIA's own GB300 matched Ironwood in the same round, so the efficiency part is a gap with Azure's GB200 generation. Confidence L.
  - Data in BigQuery (W8A): Microsoft costs 1.32x.
- **Draws:** agentic commerce (W5, 0.97x), fine-tuning on demand (W7B, $10.60 per H200-hour on both), and W3A and W6 on cost.
- **Every ratio is list against list.** The Microsoft-only discount on AI and cloud spend that erases each Google lead:
  - W1A 24%, W1B 25% (equal tokens), W4 62%, W6 2%, W7A 72% (51% with no MLPerf credit), W8A 29%.
  - W3A needs none at base. In the E5-bound case, E7 costs 1.10x before its Entra Suite is valued, and an E7 discount of about 9% erases it.
  - W3B is a total including the suite: 60% of suite plus AI spend, or all of the $21 AI seat.
  - Microsoft's AI Flex Plan puts Copilot Credits, Foundry, GitHub AI and Security Copilot under one commitment (MSFT-CLAIM) [15]. Its terms were not captured. [INPUT: commitment and discount terms in target accounts]
- **Measured same-model cost runs against Google, and the cause is unexplained.** Google's Claude endpoint was the dearest per task on every AA setting, at Max and low effort (re:Invent P0-4). Sonnet 5.5 Max cost $14.47 per task on Google against $8.91 on Azure; after Azure's higher error rate (6.2% against 1.3%) it was still $14.66 against $9.50 per success. Sonnet 5.5 low cost $1.03 against $0.48, with no errors on either. Opus 5.5 Max cost $11.79 against $11.43 (INDEPENDENT, M) [32][33]. List and cache prices are identical. Applied as a sensitivity, the Sonnet gap would make Microsoft cheaper in W1A (0.87x), W5 (0.69x) and W8A (0.96x). It stays insufficient evidence until reproduced.
- **Contract and reliability terms differ less than they appear.** Foundry Models sold by Azure carry 99.9% availability [44]. Claude on Foundry is billed through Azure Marketplace, so its coverage is unverified, and Google's 99.5% for Gemini online inference does not cover Claude either [43]. Microsoft adds a financially backed latency SLA from December 2026, for Provisioned Managed and Priority Processing deployments only, against per-model targets that are not published, with a 10% credit [44]. The Azure price page lists no GPT-6.2 PTU or Priority price, so that SLA could not be priced for these workloads [1]. Google's latency SLO names only Gemini 2.5 models [43]. Neither vendor has a verified latency term on its current flagship (FACT, M). The 12–13 November Microsoft 365 outage lasted about 24 hours and took Copilot down with Exchange, Teams and SharePoint (FACT, H) [40]. No Google incident of that length in 2025–26 was found.
- **Fragmentation is close.** Across 12 cases Google uses 47 services against 44, 39 security boundaries against 33 and 113 configuration steps against 107. Product-status risk is small and sits on Google's side: 2 preview or gated dependencies (Semantic Governance in W6, Ironwood slices above 2,048 chips in W7A) against none for Microsoft. Prices the research did not capture are listed separately for both vendors, not counted. Google's extras come from bridging into a Microsoft estate. Where the estate is Google's (W3B, W8A), Microsoft carries the bridging.

## Method

- **Workbook.** Every number below comes from `public/ignite-2026/workload-cost-models.xlsx`.
  - Sheets: README, Prices, Assumptions, W1A to W8B, Summary.
  - Change a blue cell to rerun a case. Black cells are formulas; green cells link across sheets.
- **Prices.** Only verified list prices, cited by price ID:
  - `PR-nnn` from the Ignite pricing register and `SI-nnn` from the Ignite silicon register.
  - `RI-PR-nnnn` from the re:Invent pricing register. The prefix avoids a collision with the Ignite PR namespace.
  - Anything unverified is an assumption with a range; see the last section.
  - Regions are eastus2, us-central1 or global endpoints unless residency applies. A month is 730 hours.
  - No credits, commitments or private pricing are included unless stated.
- **Suite licenses** are included where they are a prerequisite: Microsoft 365 E3 in W3A (on both sides, because the Google case keeps it), the suites in W3B, and GitHub Enterprise Cloud in W2 (on both sides).
- **Excluded on both sides:** app hosting, logging, KMS, telephony, CCaaS seats and payment-provider fees. Azure AI Content Safety was not priced in the research; it is set equal to Model Armor so that an unverified price creates no gap.
- **Tokens.** Input is split into cache reads, cache writes and uncached input, each at its own list price; output is separate.
- **Success rates.**
  - Same-model cases use equal success rates, so any gap is platform-driven.
  - Different-model cases compare list prices at equal tokens per request. AA cost per index task [31] measures long agentic runs at each model's top setting, so it is reported as a value signal and not scaled onto per-request volumes. W2 is the exception: its tasks are agentic runs of about AA's length, so it scales by AA cost per task and reports the break-even merge rate. We do not invent quality gaps. MAI models have no AA score.
  - Human effort uses identical assumptions on both sides.
- **Value side (W3).** Minutes saved per user-week needed to break even, set against four public-sector evaluations of Microsoft 365 Copilot. All four predate Copilot agents and Cowork.
- **Complexity counting method** (all counts ESTIMATE):
  - **Services:** managed services the customer enables or configures for the workload. Hosting, logging and KMS are excluded.
  - **Security boundaries:** points where identity or policy is enforced between components run by different services or parties.
  - **Configuration steps:** discrete setup actions in a reference deployment.
  - **Preview or gated dependencies:** critical-path components in preview, gated by the account team, or with GA unconfirmed (product-status risk only). Prices the research did not capture are listed separately for both vendors and are not counted.
- **Time to production.** Weeks for an experienced team from design to production traffic. Procurement and third-party-risk onboarding are excluded (ESTIMATE). For a Microsoft-primary buyer that onboarding falls on the Google side only; W3A shows it as a separate line and [INPUT].
- **Discount column.** The total gap divided by Microsoft's AI and cloud cost. That is the discount on Microsoft AI and cloud spend alone that erases Google's total lead, because no cloud discount reduces review, agent or rework time. It equals 1 − 1/ratio when non-cloud costs are equal on both sides; W8A and W8B are the cases where they differ. Where Microsoft is cheaper, the summary gives the Google-only discount on the same basis.

## W1. AI-native startup: seed to global inference

### Scenario

- **Volume.** 400,000 monthly active users at 60 requests each: 24M interactive requests a month. A router sends 85% to Claude Haiku 5.5 and 15% to a mid-tier model.
- **Request shape.** 4,000 input tokens per request: 60% cache reads, 10% cache writes, 30% uncached. 500 output tokens.
- **Offline jobs.** 2M latency-tolerant jobs a month on the mid-tier model, each with 6,000 input and 800 output tokens.
- **Serving.** Global endpoints and no residency requirement. A safety filter screens 1,000 tokens per request.
- **Starting estate.** None; a new company choosing its first cloud.
- **Two cases.** W1A uses Claude Sonnet 5.5 as the mid tier on both clouds. W1B lets each cloud use its own mid-tier model: GPT-6.2 Sol on Foundry (not on Agent Platform) and Gemini 4 Hydrogen on Agent Platform (not on Foundry).
- All volumes are ESTIMATE.

### Reference architectures

| Layer | Microsoft | Google |
|---|---|---|
| Small model | Claude Haiku 5.5 on Foundry, Global, billed through Azure Marketplace in Claude Consumption Units (GA) [3] | Claude Haiku 5.5 on Agent Platform, global endpoint (GA) [4] |
| Mid tier, W1A | Claude Sonnet 5.5 on Foundry (GA) [3] | Claude Sonnet 5.5 on Agent Platform (GA) [4] |
| Mid tier, W1B | GPT-6.2 Sol, Global Standard: GA per the keynote and InfoQ; priced on the Azure pricing page (FACT, M) [1] | Gemini 4 Hydrogen, global (GA); cache writes free until 2027-01-12 [5] |
| Offline jobs | Foundry batch for Claude not confirmed; modeled on demand [1]. Workaround: Anthropic's own Batch API at 50% off, billed outside Azure [3] | Vertex batch for Claude Sonnet 5.5 at 50% of list (GA; Opus 5.5 is 62.5%) [4] |
| Safety | Azure AI Content Safety (price not captured) | Model Armor, per token after 2M free (GA) [29] |
| Startup credits | Microsoft for Startups: up to $150,000 of Azure credits (FACT, H; period not captured) [63] | Up to $350,000 over two years for AI startups (FACT, H) [42] |

### Illustrative monthly cost

| Line item | Microsoft price IDs | Microsoft cost | Google price IDs | Google cost |
|---|---|---|---|---|
| Haiku 5.5 tokens: 49.0B cache read, 8.2B cache write, 24.5B uncached, 10.2B output | PR-1096, PR-1097, PR-1094, PR-1095 | $9,058 | RI-PR-0681, RI-PR-0683, RI-PR-0675, RI-PR-0677 | $9,058 |
| W1A: Sonnet 5.5 interactive tokens: 8.6B, 1.4B, 4.3B, 1.8B | PR-1087, PR-1088, PR-1085, PR-1086 | $31,104 | RI-PR-0690, RI-PR-0691, RI-PR-0686, RI-PR-0687 | $31,104 |
| W1A: offline jobs on Sonnet 5.5, 12.0B input, 1.6B output | PR-1085, PR-1086 (on demand) | $40,000 | RI-PR-0688, RI-PR-0689 (batch) | $20,000 |
| Safety screening, 24.0B tokens | G_safety_ms (assumed equal) | $2,400 | RI-PR-1475 | $2,400 |
| **W1A total** | | **$82,562** | | **$62,561** |
| W1B: mid-tier interactive tokens | PR-028, PR-029, PR-027, PR-031 (Sol) | $31,104 | RI-PR-1179, RI-PR-1177, RI-PR-1178 (Hydrogen; cache writes $0) | $20,628 |
| W1B: offline jobs on the mid tier (no batch row captured for either model) | PR-027, PR-031 | $40,000 | RI-PR-1177, RI-PR-1178 | $30,000 |
| **W1B total** | | **$82,562** | | **$62,085** |

GPT-6.2 Sol and Claude Sonnet 5.5 have the same per-token list prices on Foundry, including cache prices, so the Microsoft totals are identical in W1A and W1B [1][3].

### Cost per successful outcome

- **Outcome:** an interactive answer accepted without regeneration, or an offline job completed. Success is 90% on both clouds (ESTIMATE; the same models in W1A).
- **W1A result:** $3.53 on Microsoft against $2.67 on Google per 1,000 successful interactions. Microsoft costs 1.32x.
- **Where the W1A gap comes from:** all $20,000 of it is batch. Token lines are identical and safety is set equal.
- **W1B result at equal tokens per request:** $3.53 against $2.65. Microsoft costs 1.33x, because Hydrogen lists 25% below Sol.
- **W1B and AA.** On AA's agentic index Sol scores 57 at $1.01 per task (Max, 12.7 minutes) against Hydrogen 54 at $3.16 (Xhigh, 15.3 minutes) [31]. That measures long agentic runs at each model's top setting and does not translate into per-request cost, so it is not applied to this workload. Hydrogen's first answer token arrives in 44 s against Sol's 133 s.

| Sensitivity (monthly total) | Microsoft | Google | Microsoft / Google |
|---|---|---|---|
| W1A base | $82,562 | $62,561 | 1.32x |
| W1A: Microsoft sends offline jobs to Anthropic's Batch API (billed by Anthropic, outside Azure) | $62,562 | $62,561 | 1.00x |
| W1A: no offline jobs | $42,562 | $42,561 | 1.00x |
| W1A: 5M offline jobs (high end) | $142,562 | $92,561 | 1.54x |
| W1A: Google's Sonnet 5.5 lines scaled by AA's measured provider ratio (14.47 / 8.91; INDEPENDENT, M) | $82,562 | $94,451 | 0.87x |
| W1A: both vendors' startup credits netted ($350,000 and $150,000, each over 24 months) | $76,312 | $47,978 | 1.59x |
| W1B base: equal tokens per request | $82,562 | $62,085 | 1.33x |
| W1B: Gemini 4 cache writes billed from 2027-01-12 ($1.875) | $82,562 | $64,785 | 1.27x |
| W1B: both offline paths at 50% batch (neither row captured) | $62,562 | $47,085 | 1.33x |
| W1B: Sol batch only | $62,562 | $62,085 | 1.01x |
| W1B: Hydrogen batch only | $82,562 | $47,085 | 1.75x |

### Time to production

- **W1A:** about 4 weeks on Microsoft and 5 on Google. Google adds a batch pipeline (bucket, job orchestration, retries), worth about one week (ESTIMATE).
- **W1B:** about 4 weeks on both. Neither side has a captured batch row for its mid-tier model.

### Operational complexity

- **W1A:** Microsoft 4 services, 3 boundaries, 7 configuration steps, 0 preview or gated dependencies. Google 4 services, 3 boundaries, 8 steps, 0. Prices not captured: Content Safety and Foundry batch for Claude on Microsoft; none on Google.
- **W1B:** Microsoft 4 services, 3 boundaries, 7 steps, 0. Google 2 services, 2 boundaries, 5 steps, 0. Prices not captured: Content Safety and Sol batch on Microsoft; Hydrogen batch on Google. On Microsoft, Claude Haiku comes through an Azure Marketplace subscription while Sol is sold by Azure; on Google both models sit under one Agent Platform project.

### Intelligence, reliability and scalability

- **Quality.** W1A uses the same models, so quality is identical by construction. In W1B, Sol is 3 points above Hydrogen on the AA index (57 against 54) at about a third of the AA cost per task, each at its top setting [31]. AA tasks are not a startup's workload.
- **Quotas.** Azure assigns each subscription a tier that rises with usage and EA status; GPT-6.2 Global Standard runs from 250K TPM in Tier 1 to 15M TPM in Tier 6 (FACT) [51]. A new startup starts low. Vertex Standard PayGo grants organization-level throughput by spend tier and says it is not a hard cap (FACT) [52]. Neither is assured capacity, and the two mechanisms do not reduce to one ratio.
- **SLAs.** SLA coverage for Claude was not verified on either side. Foundry's 99.9% covers Foundry Models sold by Azure [44], while Claude on Foundry is billed through Azure Marketplace. Google's 99.5% covers Gemini online inference [43], not Claude. Microsoft's new latency SLA needs Provisioned Managed or Priority Processing deployments, which a startup on pay-as-you-go does not buy.
- **AA provider measurements.** On AA's runs Google's Claude endpoint was the dearest per task on every setting. Azure's Sonnet 5.5 Max endpoint had a 6.2% error rate against 1.3% on Google, yet still cost $9.50 against $14.66 per success; at low effort it was $0.48 against $1.03 with no errors [32][33]. That gap is not explained by list prices and has not been reproduced.

### Lock-in

- **Low on both** in W1A. The Anthropic SDK targets both clouds. The switching work sits in batch and filter code.
- **Higher in W1B.** Sol is not on Agent Platform and Hydrogen is not on Foundry, so the mid-tier choice is also a cloud choice. Prompt tuning for either model is the main switching cost.
- **Credits** create short-term stickiness on whichever cloud grants them.

### Verdict

- **W1A: Google wins at list price because of Claude batch (1.32x).** Measured cost per success runs the other way on every AA setting, at both Max and low effort, and the cause is unexplained (re:Invent P0-4). Confidence M on list, L on outcome.
  - The whole list-price gap is Claude batch. With no offline jobs the result is 1.00x.
  - Startup credits do not change the winner: with both vendors' credits netted, Microsoft costs 1.59x.
  - What would flip it: Microsoft confirms Foundry batch for Claude; the startup uses Anthropic's own Batch API (parity, but billed outside Azure); AA's Sonnet provider gap is reproduced (0.87x); or a Microsoft-only discount of 24% or more.
- **W1B: Google at equal tokens (1.33x).** Sol's AA value advantage is real but not measured on this workload. Confidence L.
  - Batch moves it either way: Sol batch only gives 1.01x, Hydrogen batch only 1.75x, both 1.33x. Neither batch row was captured.
  - What would settle it: the startup's own token counts per task on Sol and Hydrogen. [INPUT: Gemini 4 Hydrogen tokens per task on customer traffic]

## W2. Autonomous coding agents

### Scenario

- **Volume.** 2,000 developers, each sending 40 background tasks a month to a coding agent: 80,000 tasks.
- **Task shape.** 2M cumulative input tokens per task (90% cache reads, 5% cache writes) and 40,000 output tokens on Claude Opus 5.5. 25 minutes of wall time per task, close to AA's 25.5 minutes for Opus 5.5 Max [31].
- **Starting estate.** Repositories on GitHub Enterprise Cloud. That is the common case for large engineering organizations.
- **Review.** A developer spends 15 minutes on every attempt.
- **Merge rate.** 60% of pull requests merge without rework, the same on both sides because the model is the same.
- Gemini Code Assist stopped selling on 2026-10-09. Antigravity is Google's coding product and its prices are used here.
- All volumes are ESTIMATE.

### Reference architectures

| Layer | Microsoft | Google |
|---|---|---|
| Agent product | GitHub Copilot Enterprise coding agent, $39 a seat with 3,900 AI credits pooled (GA) [17][18] | Antigravity, GA in Gemini Enterprise since 2026-10-20; Gemini Enterprise Standard from $30 a seat [20][21] |
| Model | Claude Opus 5.5 inside Copilot, billed in AI credits at $0.01 each. GitHub prices credits per model by tokens; the Opus rate was not captured [17] | Claude Opus 5.5 on Agent Platform at list [4]. The seat's $10 pooled credit covers Gemini models only |
| Sandbox | GitHub Actions runners (minute price not captured) | Agent Runtime, billed on active time (GA) [6] |
| Tool governance and screening | Copilot's built-in controls; prompt-injection screening price not captured | Agent Gateway and Model Armor (GA) [6][29] |
| Repositories | GitHub Enterprise Cloud (required for Copilot Enterprise) | The same GitHub Enterprise Cloud estate. Workaround: Antigravity works against GitHub as an external repository |

### Illustrative monthly cost

| Line item | Microsoft price IDs | Microsoft cost | Google price IDs | Google cost |
|---|---|---|---|---|
| Agent seats | PR-1238 ($39) | $78,000 | PR-1257 ($30) | $60,000 |
| GitHub Enterprise Cloud, both sides | W2_ghec (ASSUMPTION, $21) | $42,000 | W2_ghec | $42,000 |
| Opus 5.5 usage: $164,800 at API list | PR-1239: 16.48M credits less 7.8M pooled, so 8.68M overage | $86,800 | RI-PR-0697, RI-PR-0698, RI-PR-0693, RI-PR-0694 | $164,800 |
| Sandbox | W2_actions (ASSUMPTION, $0.008 a minute) | $16,000 | PR-1282, PR-1283 | $2,900 |
| Tool calls and screening | G_safety_ms | $400 | PR-1284, RI-PR-1475 | $468 |
| **AI and cloud** | | **$223,200** | | **$270,168** |
| Developer review, 20,000 hours at $100 | G_dev_rate | $2,000,000 | G_dev_rate | $2,000,000 |
| **Total** | | **$2,223,200** | | **$2,270,168** |

### Cost per successful outcome

- **Outcome:** a pull request merged without rework.
- **Result:** $46.32 on Microsoft against $47.30 on Google per merged pull request in total (0.98x). AI and cloud only: $4.65 against $5.63 (0.83x). Microsoft is cheaper; no discount is needed.
- **Why Microsoft is cheaper.** The Copilot seat converts into pooled usage: 3,900 credits are $39 of model consumption. Google's seat credit does not cover Claude, so every Opus token is billed on top of the seat. This holds only if GitHub charges Opus credits at about API list (ESTIMATE).

| Sensitivity (cost per merged pull request) | Microsoft | Google | Microsoft / Google |
|---|---|---|---|
| Base, total | $46.32 | $47.30 | 0.98x |
| Base, AI and cloud only | $4.65 | $5.63 | 0.83x |
| Copilot Business ($19, 1,900 credits) instead of Enterprise; AI and cloud | $4.65 | $5.63 | 0.83x |
| GitHub charges Opus credits at 1.3x API list; AI and cloud | $5.68 | $5.63 | 1.01x |
| Google's API-consumption route: Antigravity with no Gemini Enterprise seat [22]; AI and cloud | $4.65 | $4.38 | 1.06x |
| Runner minutes included at $0; AI and cloud | $4.32 | $5.63 | 0.77x |
| Google tokens at AA's measured Opus 5.5 Max provider ratio (11.79 / 11.43); AI and cloud | $4.65 | $5.74 | 0.81x |
| Review time 5 minutes, total | $18.54 | $19.52 | 0.95x |

**Different-model case** (cost per attempt scaled by AA cost per task; ESTIMATE, L). This is the one workload where AA cost per task is applied: AA's index tasks are long agentic runs (25.5 minutes for Opus 5.5 Max), about the length of these tasks. Effort settings still differ by model.

| Model (availability) | AA index | Microsoft AI and cloud per attempt | Google AI and cloud per attempt | Total per merged PR at 60% | Break-even merge rate vs Opus on the same side |
|---|---|---|---|---|---|
| Claude Opus 5.5 (both) | 59 | $2.79 | $3.38 | $46.32 on Microsoft, $47.30 on Google | 60.0% |
| Claude Fable 5.2 (both) | 65 | $6.18 | $6.76 | $51.96 on Microsoft, $52.94 on Google | 67.3% |
| GPT-6.2 Astra or Sol (Microsoft only; GitHub availability not captured) | 62 or 57 | $1.71 | n/a | $44.51 | 57.7% |
| MAI Code 2 (GitHub Copilot, GA) | none | $1.71 | n/a | $44.51 | 57.7% |
| Gemini 4 Neon (Google only; gated to verified enterprises [56]) | 62 | n/a | $2.64 | $46.06 | 58.4% |

- On Microsoft, every cheaper model lands at the same $1.71 per attempt, because its usage fits inside the pooled seat credits. The seat, not the model, sets the cost.
- **MAI Code 2.** It has no AA score. One audit puts its cost at about 10% of Opus 5.5 at list, and 5% only under a launch promotion to 2027-05-17. One developer's replay test passed 8 of 20 tasks against 13 of 20 for Opus (INDEPENDENT, L) [35]. Scaling the merge rate by that ratio gives 36.9% and $72.33 per merged pull request, worse than Opus. One test is not evidence of a gap; it is a reason to measure.
- Review time dominates. A model that saves one minute of review per attempt is worth more than any token difference above.

### Time to production

- **Microsoft:** about 3 weeks. Copilot coding agent is enabled inside the GitHub estate the team already uses.
- **Google:** about 8 weeks. Antigravity, Gemini Enterprise, Agent Platform, the Agent Runtime sandbox and GitHub integration must be set up and federated to the existing identity provider (ESTIMATE).

### Operational complexity

- **Microsoft:** 3 services, 2 boundaries, 6 configuration steps, 0 preview or gated dependencies. Prices not captured: the per-model Opus credit rate, Actions minutes and prompt-injection screening.
- **Google:** 6 services, 5 boundaries, 12 configuration steps, 0. Prices not captured: Claude billing inside Antigravity; the seat is a "starting at" price (M). The GitHub Enterprise Cloud seat was not re-verified for either side.
- Google's extra services are the bridge from its agent platform into GitHub. That bridge is the distribution gap, not a technology gap.

### Intelligence, reliability and scalability

- **Quality.** The same Opus 5.5 model on both sides, so quality is identical by construction. Harness differences were not measured.
- **Adoption context.** GitHub says more than 40% of pull requests began with an agent draft in September (MSFT-CLAIM) [57]. Antigravity had 2.4M weekly active users in July 2026 (GOOGLE-CLAIM) [61]. Neither figure is comparable with the other.
- **Scalability.** Copilot pools credits at the billing entity, so heavy users borrow from light ones [17]. Agent Runtime defaults to 90 queries per minute per region (FACT) [53]; a 2,000-developer rollout needs a quota increase.
- **SLAs.** The GitHub Copilot SLA was not captured. Vertex's 99.5% covers Gemini online inference [43], not Claude on Agent Platform, so SLA coverage for this Claude workload was not verified on either side.

### Lock-in

- **Microsoft: medium.** Pooled credits, Actions runners and pull-request workflows bind the agent to GitHub. The repositories were already there.
- **Google: low to medium.** The model and sandbox are portable; the Gemini Enterprise seat ties the developer front end to Google.

### Verdict

- **Microsoft wins, on fit.** AI and cloud cost per merged pull request is 0.83x Google's and total cost is 0.98x. Time to production is 3 weeks against 8. Confidence M.
- **Assumptions it rests on:** GitHub charges Opus credits at about API list; the repositories are on GitHub; review time is the same on both sides.
- **What would flip it:**
  - GitHub charges Opus credits at 1.3x API list or more (parity at 1.01x).
  - The buyer uses Antigravity on API consumption without a Gemini Enterprise seat (Google 6% cheaper on AI and cloud).
  - A model with a materially higher merge rate is available only on Google. No independent evidence shows one today.

## W3. Enterprise-wide knowledge workers

### Scenario

- **W3A: Microsoft 365 E3 estate.** 20,000 employees on E3 at $39 a user-month [11]. Microsoft adds Microsoft 365 Copilot. Google keeps E3 for mail, files and Teams and adds Gemini Enterprise over the Microsoft 365 data.
- **W3B: Workspace estate.** 300 employees on Workspace Business Standard, the cap for Business plans [19]. Google keeps Workspace, which includes Gemini. Microsoft migrates the company to Microsoft 365 Business Standard plus Copilot Business.
- **Usage.** 40 AI-assisted tasks per user a month; 70% of outputs accepted, held equal on both sides.
- All volumes are ESTIMATE.

### Reference architectures

| Layer | Microsoft | Google |
|---|---|---|
| W3A assistant | Microsoft 365 Copilot, $30 a user-month (GA), inside Word, Excel, Outlook and Teams [12] | Gemini Enterprise Standard from $30 a user-month (GA) [20]. In-app Office integration not captured; modeled as a side-by-side app |
| W3A data access | Microsoft Graph and Work IQ (GA) | Microsoft 365 data store: SharePoint, OneDrive, Outlook, Teams, Entra groups (GA 2026-11-19, two days after Ignite opened) [21] |
| W3A identity | Entra, native | Workforce Identity Federation with Entra ID (GA) [46] |
| W3A metered use | Copilot Credits at $0.01 for Cowork, Copilot Code and frontier models [15] | Pooled $10 seat credit for first-party models. Overage rates are not published, and a buyer who uses Claude in Gemini Enterprise pays them |
| W3A agent governance | Agent 365, $15 standalone or inside E7 at $99 (GA) [14] | Gemini Enterprise admin controls. Governing agents across the Microsoft estate would add Agent 365 (sensitivity below) |
| W3B suite and AI | Microsoft 365 Business Standard $14 plus Copilot Business $21 ($18 promotion to 2026-12-31); a bundle offer lists both at $23.50 (promotional, M) [11][13]. Copilot Chat is included at no charge on eligible plans | Workspace Business Standard $14 with Gemini included since January 2025 [19] |
| W3B agents | Copilot Business | Gemini Enterprise Business from $21, optional [20] |

### Illustrative monthly cost

| Line item | Microsoft price IDs | Microsoft cost | Google price IDs | Google cost |
|---|---|---|---|---|
| W3A: Microsoft 365 E3 (kept on both sides) | PR-1202 | $780,000 | PR-1202 | $780,000 |
| W3A: AI seat | PR-1220 | $600,000 | PR-1257 | $600,000 |
| W3A: metered use, $0 a user on both sides (base; ASSUMPTION) | W3_ms_credits | $0 | W3_g_overage | $0 |
| W3A: second-vendor onboarding, compliance integration and run cost | n/a | n/a | W3_g_onboard | $0 in the base; [INPUT] |
| **W3A total** | | **$1,380,000** | | **$1,380,000** |
| W3B: suite | PR-1209 | $4,200 | PR-1251 | $4,200 |
| W3B: AI seat | PR-1221 | $6,300 | Included | $0 |
| **W3B total** | | **$10,500** | | **$4,200** |

### Cost per successful outcome

- **Outcome:** an AI-assisted task whose output the employee accepts.
- **W3A:** $2.46 per accepted task on both sides, including E3 (1.00x). AI only: $1.07 on both. Base case: level at 1.00x. Google is cheaper only if Copilot Credit use exceeds Gemini overage, and Google does not publish its overage rates. Microsoft publishes no usage telemetry either. Google's onboarding line is an [INPUT] at $0, so the base flatters Google.
- **W3B:** in a Business Standard estate, adding Microsoft's paid assistant costs $35 a seat against $14 for Workspace with Gemini included: 2.5x at list (ESTIMATE; acceptance assumed equal, so the per-task figures, $1.25 against $0.50, are the seat ratio). On AI alone it is $21 against $0 a user-month, which no ratio describes. Eligible Microsoft 365 plans include Copilot Chat at no charge, with custom agents metered [13], but unlicensed Chat users lost direct Copilot access inside the Office apps from 2026-04-15 [65].

| Sensitivity (cost per user a month) | Microsoft | Google | Microsoft / Google |
|---|---|---|---|
| W3A base: AI seat, no metered use on either side | $30 | $30 | 1.00x |
| W3A: metered use of $5 a user on both sides | $35 | $35 | 1.00x |
| W3A: one-sided, Copilot Credits $5 and Gemini overage $0 (the draft's base case) | $35 | $30 | 1.17x |
| W3A: heavy metered use (Copilot Credits $20, Gemini overage $15) | $50 | $45 | 1.11x |
| W3A, E5-bound buyer including the suite: E7 against E5 plus Gemini Enterprise. Entra Suite (in E7) is not priced; the ratio overstates Google | $99 | $90 | 1.10x |
| Same, with Google's buyer also licensing Agent 365 to govern agents in the Microsoft estate (cross-cloud agent discovery is preview) [66] | $99 | $105 | 0.94x |
| W3A including E3 | $69 | $69 | 1.00x |
| W3B base | $35 | $14 | 2.50x |
| W3B: Copilot Business at the $18 promotion | $32 | $14 | 2.29x |
| W3B: Microsoft 365 Business Standard with Copilot bundle at $23.50 (promotional; M) [13] | $23.50 | $14 | 1.68x |
| W3B: AI only, Copilot Business against Gemini included in Workspace | $21 | $0 | n/a |
| W3B: Google also adds Gemini Enterprise Business ($21) for agents | $35 | $35 | 1.00x |
| W3B upper tier: Business Premium plus Copilot Business against Workspace Business Plus. Not like for like: the endpoint and security functions in Business Premium are not priced on the Google side | $43 | $22 | 1.95x |
| W3B: migration at $20 a user-month amortized (top of range) | $55 | $14 | 3.93x |

**Value side (W3A).** At a $60 loaded hourly cost, the AI increment breaks even at 6.9 minutes saved per user-week on both sides (ESTIMATE).

| Evidence | Minutes saved per user-week | Source and caveat |
|---|---|---|
| UK DWP: 19 minutes a day (95% CI 17–22) | 95 | Copilot only; predates agents (INDEPENDENT) [36] |
| UK HMRC: 2% to 3% of the working week | 45 to 67.5 | Phase 3; predates agents (INDEPENDENT) [37] |
| Australian Treasury: break-even on its own cost basis | 13 | Predates agents (INDEPENDENT) [38] |
| UK DBT: no evidence that time savings improved productivity | 0 | Predates agents (INDEPENDENT) [39] |

- Self-reported savings clear the break-even by a wide margin. DWP's figure is worth about $411 per user-month at the loaded cost.
- No study measured a productivity or cost-benefit result, and DBT found none. All four evaluations predate Copilot agents and Cowork.
- No comparable public evaluation of Gemini Enterprise was found. The value side cannot separate the two products.

### Time to production

- **W3A:** about 8 weeks on Microsoft (licensing, data governance review, rollout); 10 weeks plus the new-vendor review on Google (the same plus identity federation and the data store), which is the longer path in a regulated buyer (ESTIMATE). In banks, insurers and public bodies that review, with a data-protection impact assessment, likely takes two to three quarters before a pilot on production content (HYPOTHESIS, M).
- **W3B:** about 1 week on Google, where Gemini is already in the suite, against 12 on Microsoft for a suite migration (ESTIMATE).

### Operational complexity

- **W3A:** Microsoft 2 services, 1 boundary, 4 steps, 0 preview or gated dependencies. Google 3 services, 3 boundaries, 8 steps, 0; the Microsoft 365 data store is GA, but only since 2026-11-19. Prices not captured: Entra Suite in the E7 case; Gemini Enterprise overage rates.
- **W3B:** Microsoft 3 services, 2 boundaries, 10 steps, 0. Google 1 service, 1 boundary, 1 step, 0.

### Intelligence, reliability and scalability

- **Models.** Copilot uses both OpenAI and Anthropic models; Claude Opus 5.5 ships in Word, Excel, PowerPoint, Chat, Cowork and Copilot Studio (FACT, H) [60]. Copilot's router, Microsoft-Decision-1.1, is built on Google's open Gemma 4 26B A4B model (FACT, H) [59]. Gemini Enterprise runs Gemini models first. There is no independent task-level comparison of the two assistants.
- **Reliability.** The Microsoft 365 outage of 12–13 November 2026 lasted about 24 hours and took down Exchange, Outlook, Teams, SharePoint, Copilot and Defender. Microsoft attributed it to a latent defect in a gateway fix (FACT, H) [40]. Microsoft then declared a "Code Red" with an internal one-hour resolution target, which is not an SLA [41]. In W3A, Google's agent reads the same Microsoft 365 data, so the outage would have hit both sides.
- **SLAs.** Microsoft 365 Copilot: 99.5% [44]. The Workspace and Gemini Enterprise SLAs were not captured.
- **Previews.** Copilot Autopilot, Workspaces and Today are Frontier only, and Copilot Code is Announced (dated, December 2026) [55]. None is in the base case.

### Lock-in

- **W3A: high on Microsoft,** but the estate is already Microsoft's; Copilot adds little new lock-in. Google's agent adds a second vendor without removing the first.
- **W3B: high on Google** for the same reason. Moving to Microsoft is a suite migration, not an AI decision.

### Verdict

- **W3A: Microsoft wins, on fit; cost is level (1.00x).** The seats cost the same, Copilot works inside the apps where the work happens, and the Google route adds identity federation, a data store that went GA two days into Ignite, and a second vendor to onboard. Confidence M on fit, L on cost.
  - Google is cheaper only if Copilot Credit use exceeds Gemini overage, and Google does not publish its overage rates. At $5 of credits against $0 of overage, Google is 1.17x cheaper.
  - No discount is needed at base. In the E5-bound case E7 costs 1.10x before its Entra Suite is valued, and an E7 discount of about 9% erases that; with Agent 365 on the Google side Microsoft is already cheaper (0.94x).
  - What would flip it to Google: heavy Copilot Credit consumption with no matching Gemini overage, or a buyer who needs only search, chat and agents over Microsoft 365 data rather than help inside the Office apps.
  - [INPUT: second-vendor onboarding, compliance integration and run cost per user for Gemini Enterprise in a Microsoft 365 estate]
- **W3B: Google wins on seat price.** Microsoft costs 2.5x a seat including the suite ($35 against $14). Confidence H on prices.
  - On AI alone it is $21 against $0, so no discount on the AI seat short of giving it away closes the gap; a 60% discount on suite plus AI spend does. The $23.50 bundle offer narrows it to 1.68x.
  - Once the Google customer also buys Gemini Enterprise Business for agents, the two cost the same (1.00x).
  - It is a suite-migration decision more than an AI-pricing result.

## W4. Multimodal customer service and voice agents

### Scenario

- **Volume.** 1.5M calls a month with 6 AI-handled minutes each (150,000 voice hours) and 3M chats with 12 messages each (36M messages).
- **Containment.** 45% of contacts resolved without a human; 85% first-contact resolution. Both held equal.
- **Escalation.** 7 human minutes per escalated call at $1.00 a minute; $3.00 per escalated chat.
- **Starting estate.** An existing CCaaS platform and telephony, kept on both sides and excluded from the cost.
- All volumes are ESTIMATE.

### Reference architectures

| Layer | Microsoft | Google |
|---|---|---|
| Voice model | GPT-Live realtime voice on Foundry, $3.00 per unit-hour Global, $3.30 Data Zone [1] | Gemini 3.8 Live on Agent Platform. Its $0.84 per hour is AA's measured benchmark cost, not a list price [34] |
| Chat model | GPT-6.2 Sol, Global [1] | Gemini 4 Hydrogen, global [5] |
| Agent runtime | Foundry hosted agents [7] | Agent Runtime, active time [6] |
| Contact-center layer | Contact Center Intelligence over the existing CCaaS (GA; price not captured) [47] | Built on the Live API and Agent Runtime. Packaged alternative: CX Agent Studio (GA; about $0.40 to $0.50 per session from a search excerpt; GA scope not confirmed) [45] |
| Lower-cost voice option | MAI Realtime 1, "from $0.01 per audio minute" (Private preview, MSFT-CLAIM) [48]. GPT-Realtime-2.1 mini (GA), audio $10 in and $20 out per 1M tokens [1]: the closer tier match for Gemini 3.8 Live, not computed | Not modeled |

### Illustrative monthly cost

| Line item | Microsoft price IDs | Microsoft cost | Google price IDs | Google cost |
|---|---|---|---|---|
| Voice, 150,000 hours | PR-568 | $450,000 | W4_gem_live_hr (AA-measured) | $126,000 |
| Chat tokens: 54.0B cache read, 4.5B cache write, 31.5B uncached, 5.4B output | PR-028, PR-029, PR-027, PR-031 | $133,650 | RI-PR-1179, RI-PR-1177, RI-PR-1178 | $91,800 |
| Agent runtime for voice and chat | PR-1166, PR-1167 | $9,533 | PR-1282, PR-1283 | $7,983 |
| **AI and cloud** | | **$593,183** | | **$225,783** |
| Human handling of escalations | G_agent_min, G_chat_esc | $10,725,000 | same | $10,725,000 |
| **Total** | | **$11,318,183** | | **$10,950,783** |

### Cost per successful outcome

- **Outcome:** a contact resolved on first contact, by AI or by a human after escalation.
- **Result:** $2.96 on Microsoft against $2.86 on Google per resolved contact (1.03x). AI and cloud only: $0.155 against $0.059 (2.63x).
- **Containment decides.** One point of containment is worth $195,000 a month in human time. The whole AI and cloud gap equals 1.9 points. No independent containment data exists for either stack.

| Sensitivity (monthly AI and cloud cost) | Microsoft | Google | Microsoft / Google |
|---|---|---|---|
| Base | $593,183 | $225,783 | 2.63x |
| Microsoft voice on MAI Realtime 1 at $0.01 a minute (Private preview; MSFT-CLAIM price) | $233,183 | $225,783 | 1.03x |
| Gemini 3.8 Live at $1.70 an hour (top of range) | $593,183 | $354,783 | 1.67x |
| Gemini 3.8 Live at $0.50 an hour (bottom of range) | $593,183 | $174,783 | 3.39x |
| Google packaged: CX Agent Studio at $0.45 a session plus voice overage after 5 minutes | $593,183 | $2,250,000 | 0.26x |
| Microsoft chat on Copilot Studio generative answers ($0.02 each) [16] | $1,174,613 | $225,783 | 5.20x |
| GPT-Live in the US Data Zone ($3.30) | $638,183 | $225,783 | 2.83x |
| Microsoft voice on GPT-Realtime-2.1 mini (GA, list) | not computed | $225,783 | not computed |

GPT-Realtime-2.1 mini is billed per audio token, and audio tokens per conversation hour were not captured for OpenAI's realtime models, so the GA tier closest to Gemini 3.8 Live could not be priced. The 2.63x therefore sets one Microsoft list price against one Google measured cost.

### Time to production

- **Microsoft:** about 14 weeks. Contact Center Intelligence is a packaged layer over the existing CCaaS.
- **Google:** about 16 weeks on the Live API, with the CCaaS integration built by the customer or a partner (ESTIMATE). CX Agent Studio would shorten this, at the session prices above.

### Operational complexity

- **Microsoft:** 4 services, 4 boundaries, 12 steps, 0 preview or gated dependencies. Prices not captured: Contact Center Intelligence; audio tokens per hour for the realtime models.
- **Google:** 3 services, 4 boundaries, 12 steps, 0. Prices not captured: Gemini 3.8 Live's list cost per hour (AA-measured here); CX Agent Studio's price comes from a search excerpt and its GA scope is unconfirmed, but it is not on the base path.

### Intelligence, reliability and scalability

- **These are different models.** On AA's Speech-to-Speech Index, Gemini 4 Live (High) ranks #4 at 84.7 with the lowest time to first audio in the top 15 (0.39 s). GPT-Live-1 Astra ranks #5 at 83.3, and Gemini 3.8 Live, the model priced here, ranks #9 (INDEPENDENT, M) [34]. Whether Azure's GPT-Live meter is the Astra variant was not captured, and Gemini 4 Live's price was not captured.
- **Price basis differs.** GPT-Live has a list price per unit-hour. Gemini Live is billed per token with context re-billed each turn, so its hourly cost depends on turn structure. The $0.84 is one benchmark's measurement.
- **SLAs.** Foundry Models and Agent Service: 99.9% [44]. Gemini on Vertex: 99.5% [43]. Microsoft's latency SLA does not cover realtime voice on pay-as-you-go.

### Lock-in

- **Medium on both.** Voice prompts, tool integrations and CCaaS connectors are rebuilt on a switch. Contact Center Intelligence ties the agent layer to Microsoft's stack; CX Agent Studio would do the same on Google.

### Verdict

- **Leans Google on AI cost, on one measured price** (Microsoft costs 2.63x); **a draw in total** (1.03x). Confidence L.
- **Assumptions it rests on:** AA's measured $0.84 per hour for Gemini 3.8 Live; equal containment; a build on the Live API rather than CX Agent Studio; GPT-Live rather than the GA GPT-Realtime-2.1 mini tier.
- **What would flip it:**
  - Containment on Microsoft 1.9 points or more above Google's.
  - GPT-Realtime-2.1 mini, priced on the customer's own call audio, coming in near Google's measured cost.
  - MAI Realtime 1 reaching GA near $0.01 a minute (1.03x).
  - Google's buyer choosing CX Agent Studio at the excerpted prices (Microsoft then 3.8x cheaper).
  - A Microsoft-only discount of 62% on AI and cloud spend.
- [INPUT: Gemini 3.8 and 4 Live list-price cost per conversation hour on customer call recordings]

## W5. Agentic commerce and consumer-facing agents

### Scenario

- **Volume.** 5M shopping-assistant sessions a month at 8 turns each: 40M turns. 80% of turns run on Claude Haiku 5.5 and 20% on Sonnet 5.5, on both clouds.
- **Turn shape.** 3,000 input tokens (50% cache reads, 10% cache writes), 300 output tokens, 2 tool calls and 5 active runtime seconds.
- **Memory.** 2M returning shoppers with 10 records each; a memory-extraction call per session.
- **Retrieval.** A 5M-item catalog vector index.
- **Outcome base.** 20% of sessions show purchase intent and 20% of those convert: 200,000 orders. Conversion is held equal; the models are the same.
- **Starting estate.** An existing commerce platform; payment-provider fees excluded.
- All volumes are ESTIMATE.

### Reference architectures

| Layer | Microsoft | Google |
|---|---|---|
| Models | Claude Haiku 5.5 and Sonnet 5.5 on Foundry (GA) [3] | The same models on Agent Platform (GA) [4] |
| Runtime | Foundry hosted agents; enterprise networking GA at Ignite [49]. Metering basis assumed to be active time; not captured [7] | Agent Runtime; idle time between turns not billed (GA) [6] |
| Retrieval | Azure AI Search, 3 S1 units [8] | Vector Search, 2 serving nodes (GA) [6] |
| Memory | Foundry agent memory is unpriced (gap). Workaround: a self-built store on Cosmos DB with Haiku extraction [10] | Memory Bank (GA), with extraction on Gemini 3.1 Flash-Lite [6][5] |
| Gateway | Azure AI Gateway, GA and free until 2027-01-01 [50] | Agent Gateway, about $5.67 per 1M calls [6] |
| Safety | Content Safety (price not captured) | Model Armor [29] |

### Illustrative monthly cost

| Line item | Microsoft price IDs | Microsoft cost | Google price IDs | Google cost |
|---|---|---|---|---|
| Haiku 5.5 and Sonnet 5.5 tokens | PR-1094 to PR-1097, PR-1085 to PR-1088 | $60,720 | RI-PR-0675 to RI-PR-0691 | $60,720 |
| Retrieval | PR-1175 | $736 | RI-PR-1335, RI-PR-1332 | $1,153 |
| Runtime and gateway, 55,556 active hours | PR-1166, PR-1167, W5_aigw ($0) | $6,833 | PR-1282, PR-1283, PR-1284 | $6,176 |
| Memory store and extraction | PR-1196, PR-1197, PR-1094, PR-1095 | $1,685 | PR-1285, RI-PR-1324, RI-PR-1325, RI-PR-1200, RI-PR-1201 | $4,013 |
| Safety screening, 32.0B tokens | G_safety_ms | $3,200 | RI-PR-1475 | $3,200 |
| **Total** | | **$73,174** | | **$75,261** |

### Cost per successful outcome

- **Outcome:** a completed order.
- **Result:** $0.366 on Microsoft against $0.376 on Google per order (0.97x). Microsoft is $2,087 a month cheaper; no discount is needed.
- **Where the gap comes from:**
  - Memory extraction: Haiku on Microsoft costs $2,500 less than Flash-Lite on Google. That is a design choice, not a platform price; Memory Bank's choice of extraction model was not captured.
  - Memory storage: Memory Bank is $172 cheaper than the Cosmos DB store.
  - Retrieval: AI Search is $417 cheaper at this index size.
  - Runtime: Agent Runtime and Agent Gateway together are $658 cheaper, while Azure AI Gateway is free.

| Sensitivity (cost per order) | Microsoft | Google | Microsoft / Google |
|---|---|---|---|
| Base | $0.366 | $0.376 | 0.97x |
| Foundry hosted agents billed on session wall time, not active time | $0.844 | $0.376 | 2.24x |
| Azure AI Search at 6 S1 units | $0.370 | $0.376 | 0.98x |
| Azure AI Gateway after its free period, at Agent Gateway's rate | $0.368 | $0.376 | 0.98x |
| Google's Sonnet 5.5 lines at AA's measured provider ratio (14.47 / 8.91; INDEPENDENT, M) | $0.366 | $0.534 | 0.69x |

### Time to production

- **Microsoft:** about 13 weeks, including a self-built memory store.
- **Google:** about 12 weeks with managed Memory Bank (ESTIMATE).

### Operational complexity

- **Microsoft:** 6 services, 5 boundaries, 14 steps, 0 preview or gated dependencies. Prices not captured: the hosted-agent metering basis, agent memory, Content Safety, and AI Gateway after 2027-01-01.
- **Google:** 6 services, 5 boundaries, 13 steps, 0. Prices not captured: none.

### Intelligence, reliability and scalability

- **Quality.** The same models, so quality is identical by construction.
- **Scalability.** The load averages about 15 turns a second, ten times Agent Runtime's default of 90 queries per minute per region, so Google needs a quota increase before launch (FACT for the default) [53]. Azure model throughput depends on the subscription tier [51].
- **SLAs.** Foundry Agent Service: 99.9% [44]. Vertex's 99.5% covers Gemini online inference, not Claude [43]; an Agent Runtime SLA was not captured. SLA coverage for the Claude models in this case was not verified on either side.

### Lock-in

- **Medium on both.** The memory store is the stickiest part. Microsoft's self-built Cosmos DB store is portable code; Memory Bank is a managed Google format.

### Verdict

- **Draw.** Microsoft is 2.8% cheaper per order (0.97x). Confidence M on prices, L on metering.
- **What would flip it:**
  - Foundry hosted agents bill on wall time (Google 2.24x cheaper). [INPUT: Foundry hosted-agent meter readings for an idle-heavy session]
  - AA's Sonnet provider gap is reproduced (Microsoft 31% cheaper).
  - Microsoft prices Foundry agent memory.

## W6. Regulated enterprise running governed AI workflows (EU base case)

### Scenario

- **Workload.** An EU insurer runs 300,000 claims cases a month through an agent. Each case uses 24,000 input tokens (40% cache reads, 5% cache writes), 2,500 output tokens, 4 retrieval queries and 4 tool calls.
- **Human role.** A claims handler reviews every case for 4 minutes. A case that fails straight-through processing costs $15 of rework. STP is 85% on both sides.
- **Starting estate.** Microsoft 365 E5: Entra ID P2, Purview and Defender already licensed.
- **Residency.** Model processing must stay in the EU.
- All volumes are ESTIMATE.

### Reference architectures

| Layer | Microsoft | Google |
|---|---|---|
| Model in the EU | GPT-6.2 Sol, EU Data Zone at 1.2x Global [1]. Claude on Foundry: US Data Zone at 1.1x; an EU Data Zone price was not captured [3] | Claude Sonnet 5.5, EU multi-region endpoint at 1.1x [4] |
| Agent runtime | Foundry Agent Service, EU region at up to 1.2x eastus2 [7] | Agent Runtime, EU price not captured (factor 1.0 to 1.2) [6] |
| Retrieval | Azure AI Search, 2 S1 replicas for the read SLA [8] | Agent Search Standard, $1.50 per 1,000 queries [28] |
| Guardrails | Content Safety and Prompt Shields (price not captured) | Model Armor, Agent Gateway and Semantic Governance policy evaluations. Semantic Governance has been in Public Preview since 2026-06-29; it is priced, with billing "later in 2026" [29][6][62] |
| Identity, DLP and audit | Entra, Purview and Defender from the existing E5 estate | Workforce Identity Federation with Entra [46], VPC Service Controls, log export to the customer's SIEM |
| Agent governance (optional) | Agent 365, $15 per user (GA for Microsoft-estate agents; cross-cloud discovery is preview) [14][66] | Agent Gateway; its cross-cloud governance of agents on AKS and other platforms is in Limited Preview (gated) since 2026-11-11 [62] |
| Latency SLA | Available only on Provisioned Managed and Priority Processing, against per-model targets that are not published, with a 10% credit; no GPT-6.2 PTU or Priority price listed [44][1] | Google's latency SLO names only Gemini 2.5 models [43] |

### Illustrative monthly cost

| Line item | Microsoft price IDs | Microsoft cost | Google price IDs | Google cost |
|---|---|---|---|---|
| Model tokens: 2.9B cache read, 0.4B cache write, 4.0B uncached, 0.75B output | PR-699, PR-700, PR-698, PR-702 (Sol, EU Data Zone) | $19,930 | RI-PR-0862, RI-PR-0863, RI-PR-0858, RI-PR-0859 (Sonnet 5.5, EU) | $18,269 |
| Agent runtime, 2,500 active hours | PR-1166, PR-1167 at 1.1x | $338 | PR-1282, PR-1283 at 1.0x | $258 |
| Retrieval | PR-1175 | $491 | RI-PR-1468 | $1,800 |
| Guardrails and governance | G_safety_ms | $795 | RI-PR-1475, PR-1284, RI-PR-1326 | $807 |
| **AI and cloud** | | **$21,553** | | **$21,133** |
| Handler review and rework | G_agent_min, G_rework | $1,875,000 | same | $1,875,000 |
| **Total** | | **$1,896,553** | | **$1,896,133** |

### Cost per successful outcome

- **Outcome:** a claim closed without rework.
- **Result:** $7.4375 on Microsoft against $7.4358 on Google per claim (1.0002x). AI and cloud only: $0.085 against $0.083 (1.02x).
- **STP decides.** One STP point is worth $45,000 a month in rework. The AI and cloud gap equals 0.009 points.
- **These are different models.** Sol and Sonnet 5.5 have the same Global list price; the EU uplift is 1.2x for Sol and 1.1x for Claude. STP is held equal because no comparative evidence exists.

| Sensitivity (monthly AI and cloud cost) | Microsoft | Google | Microsoft / Google |
|---|---|---|---|
| Base | $21,553 | $21,133 | 1.02x |
| Microsoft on Claude Sonnet 5.5 in an EU Data Zone at 1.1x (not captured; ASSUMPTION) | $19,893 | $21,133 | 0.94x |
| Google on Gemini 4 Hydrogen, EU multi-region (cache writes free until 2027-01-12) | $21,553 | $15,823 | 1.36x |
| Agent 365 for 1,000 claims handlers ($15 each) | $36,553 | $21,133 | 1.73x |
| EU runtime factors at the top of the range (1.2 on both) | $21,584 | $21,185 | 1.02x |

### Time to production

- **Microsoft:** about 10 weeks. Identity, DLP, audit and threat protection reuse the E5 estate.
- **Google:** about 14 weeks. Identity federation, perimeter controls, log export and a second governance review add about 4 weeks (ESTIMATE).

### Operational complexity

- **Microsoft:** 5 services, 3 boundaries, 11 steps, 0 preview or gated dependencies. Prices not captured: Content Safety and Prompt Shields, the Foundry EU factor, Claude in an EU Data Zone, and GPT-6.2 PTU or Priority.
- **Google:** 9 services, 6 boundaries, 18 steps, 1 (Semantic Governance, Public Preview). Prices not captured: the Agent Runtime EU price; Semantic Governance billing starts "later in 2026".
- Google's extra services bridge into the customer's Microsoft identity and security estate. They buy no capability the E5 estate lacks.

### Intelligence, reliability and scalability

- **Quality.** Different models, no comparative evidence on claims work. Sol scores 57 and Sonnet 5.5 55 on AA [31].
- **Quotas.** Azure Data Zone limits are about a third of Global (FACT) [51]. Vertex residency-bound traffic runs from separate pools without usage tiers (FACT) [53]. Both need planning at this volume.
- **SLAs.** Foundry Agent Service: 99.9% [44]. Vertex's 99.5% covers Gemini online inference [43], not the Claude model this case runs on Google. Microsoft's latency SLA is a real step, but it requires provisioned or priority capacity that was not priced for GPT-6.2, its per-model targets are not published and its credit is 10%. Google's latency SLO names only Gemini 2.5. Neither has a verified latency term on its current flagship (FACT, M).
- **Outage exposure.** Defender was part of the 12–13 November outage [40]. An insurer on E5 shares that dependency whichever model cloud it uses.
- **APAC variant.** Neither vendor offers its newest frontier model in-country in APAC. No GPT-6.x model can be deployed in-country anywhere in APAC (FACT, H) [54]. No Gemini 4 Neon, Carbon or Hydrogen model is processed in-country either; the only Gemini 4 model in-country is Argon in Singapore, on Single Zone Provisioned Throughput (FACT, H) [64]. Microsoft has the only pay-as-you-go in-country frontier model in APAC (gpt-5.6-sol in Australia East) and an APAC Data Zone [54]; Google's multi-region endpoints exist only for us and eu. A Japan case was not re-priced here.

### Lock-in

- **Microsoft: high,** through Purview, Defender and Entra policy. The insurer already carries it.
- **Google: medium.** The agent is portable, but the governance bridge into the Microsoft estate is custom work that would have to be maintained.

### Verdict

- **Draw on cost; Microsoft wins on fit** for an E5 estate. Confidence M.
- **Why:** total cost differs by 0.02%. Microsoft reaches production about 4 weeks sooner with half the boundaries.
- **What would flip it:**
  - Model choice: Hydrogen on Google is 1.36x cheaper on AI and cloud; Claude in an EU Data Zone on Foundry, if priced at 1.1x, would make Microsoft cheaper (0.94x).
  - The insurer runs Google Workspace or Google identity, which removes Google's bridging work.
  - Agent 365 is required per handler (Google 1.73x cheaper on AI and cloud).
  - A Microsoft-only discount of 2% erases Google's base lead.

## W7. Large-scale training and fine-tuning

### Scenario

- **W7A: pre-training.** A run sized at 2M Azure GB200 GPU-hours, about 4,096 GB200 for 20 days. 85% of runs complete and meet the evaluation target, held equal.
- **Normalization.** Google's chip-hours come from MLPerf Training v6.1 (DeepSeek-V3 671B, closed division). Ironwood finished in 1.70 minutes on 8,192 chips (232.1 accelerator-hours). Azure finished in 2.36 minutes on 10,240 GB200 (402.8). NVIDIA's own GB300 system finished in 1.38 minutes on 10,240 GPUs (235.5), at parity with Ironwood. Ironwood needed 0.576 chip-hours per Azure GB200-hour (FACT for results; ESTIMATE, M for the ratio and L as a guide to a 20-day run) [30].
- **W7B: fine-tuning bursts.** 12 jobs a month on 8-GPU H200 nodes: 288 node-hours.
- All volumes are ESTIMATE.

### Reference architectures

| Layer | Microsoft | Google |
|---|---|---|
| W7A accelerator | ND GB200 v6 VMs, 4 GPUs each: $27.04 per GPU-hour on demand, $17.31 on 1-year and $11.90 on 3-year reservations (GA) [2] | Ironwood (TPU7x), GA 2026-03-31: $12.00 per chip-hour on demand, $8.40 on 1-year and $5.40 on 3-year commitments; DWS Flex-start $6.00 [25] |
| W7A scale | Azure ran 10,240 GB200 in MLPerf v6.1 [30]. ND GB300 v6 is GA at scale with no public price | Slices above 2,048 chips go through the account team [58]; Google ran 8,192 in MLPerf v6.1 [30] |
| W7A software | CUDA, PyTorch | JAX or PyTorch on XLA. Workaround for a CUDA team: a port, priced in time below |
| W7B accelerator | ND96isr H200 v5 [2] | a3-ultragpu-8g [26] |

### Illustrative cost

| Line item | Microsoft price ID | Microsoft | Google price ID | Google |
|---|---|---|---|---|
| W7A: 500,000 VM-hours against 1,152,433 Ironwood chip-hours, 1-year terms | SI-031 | $34,611,000 | RI-PR-1422 | $9,680,437 |
| W7B: 288 H200 node-hours on demand, $84.80 against $84.81 per node-hour | SI-024 | $24,422 | RI-PR-1437 | $24,425 |

### Cost per successful outcome

- **W7A:** $40.7M on Microsoft against $11.4M on Google per successful run. Microsoft costs 3.58x: 2.06x from list prices (Azure's GB200 1-year price per GPU-hour against Ironwood's per chip-hour) times 1.74x from the MLPerf ratio.
- **W7B:** $2,394 on Microsoft and $2,395 on Google per successful job. The list price is $10.60 per H200-hour on each cloud.

| W7A sensitivity (cost per successful run) | Microsoft | Google | Microsoft / Google |
|---|---|---|---|
| Base: 1-year reservation against 1-year commitment | $40.7M | $11.4M | 3.58x |
| On demand on both | $63.6M | $16.3M | 3.91x |
| 3-year terms on both | $28.0M | $7.3M | 3.82x |
| No long commitment: Azure on demand against Ironwood DWS Calendar ($8.40) | $63.6M | $11.4M | 5.59x |
| Queued start: Ironwood DWS Flex-start ($6.00) against Azure on demand | $63.6M | $8.1M | 7.82x |
| No MLPerf efficiency credit: equal accelerator-hours, 1-year terms | $40.7M | $19.8M | 2.06x |
| Ironwood in europe-west2 on demand ($13.20) against Azure eastus2 on demand | $63.6M | $17.9M | 3.56x |
| Azure at NVIDIA's GB300 MLPerf efficiency (235.5 against 402.8 accelerator-hours), priced at the GB200 1-year list because no GB300 price is published | $23.8M | $11.4M | 2.09x |

- **Break-even.** At 1-year list prices, Ironwood stays cheaper until it needs 2.06 chip-hours per GB200-hour. MLPerf v6.1 measured 0.58.
- **Caveats** (ESTIMATE, L): one benchmark run of under 3 minutes at 8,192 and 10,240 chips, applied to a 20-day job where sustained goodput, failures and checkpointing matter more; MLCommons warns that cross-vendor ratios are not official; all DeepSeek-V3 results used FP8, so precision is not a factor; NVIDIA's GB300 at 10,240 GPUs matched Ironwood, so the gap is with Azure's GB200 generation; chip counts differ by 25%; list prices that large buyers negotiate.

| W7B sensitivity (monthly cost) | Microsoft | Google | Microsoft / Google |
|---|---|---|---|
| Base: H200 on demand | $24,422 | $24,425 | 1.00x |
| H200 1-year terms ($46.52 against $58.47 per node-hour; needs continuous use) | $13,398 | $16,839 | 0.80x |
| H200 3-year terms ($42.22 against $37.21) | $12,160 | $10,716 | 1.13x |
| H100 on demand: ND96isr H100 v5 against a3-megagpu-8g | $28,316 | $26,899 | 1.05x |
| Azure H100 spot ($18.17 per node-hour) against Google on demand; Google spot not captured, so not like for like | $5,233 | $26,899 | 0.19x |

### Time to production

- **W7A:** about 4 weeks on Azure for a CUDA team and 6 on Ironwood, including the port to XLA (ESTIMATE). For a JAX team the order reverses.
- **W7B:** about 1 week on both.

### Operational complexity

- **W7A:** 2 services, 1 boundary and 8 steps on both. Google has 1 gated dependency: slice sizes above 2,048 chips need the account team. Prices not captured: Azure ND GB300 v6 and Google A4X (GB200).
- **W7B:** 2 services, 1 boundary, 4 steps, 0 on both.

### Intelligence, reliability and scalability

- **Measured performance.** Ironwood made its MLPerf debut in v6.1. Azure's GB200 result was the joint-largest scale in the round, and NVIDIA's GB300 matched Ironwood's accelerator-hours [30]. No Ironwood MLPerf Inference result and no Maia result in any round exist.
- **Capacity is the binding constraint on both.** Microsoft has said demand exceeds supply since mid-2025; Google also says it is supply constrained. Neither has a demonstrable lead in obtainable capacity at this scale.
- **Published prices.** Microsoft publishes a GB200 list price but none for GB300; Google publishes none for its GB200 (A4X). Neither side has a like-for-like GPU row, so the base compares Azure GPU list prices with Google TPU list prices.

### Lock-in

- **W7A: high on Google** for a team that ports to JAX or XLA. Code moves back to GPUs with effort. **Medium on Microsoft:** CUDA runs on any GPU cloud.
- **W7B: low on both.** The same GPUs and containers run anywhere.

### Verdict

- **W7A: Google wins at 1-year list.** Microsoft costs 3.58x. About 2.06x is Azure's GB200 list price against Ironwood's; the rest is one MLPerf ratio from a run of under 3 minutes, applied to a 20-day job. At NVIDIA's GB300 efficiency the ratio would be 2.09x. Confidence L.
  - What would flip it: obtainable Ironwood capacity at the needed slice size; a negotiated GB200 price 72% below list (51% with no efficiency credit); a published Azure GB300 price; a CUDA-bound codebase whose port costs more than the saving; or a workload where Ironwood needs 2.06 chip-hours per GB200-hour.
- **W7B: Draw on demand.** Confidence H on prices.
  - Azure is cheaper on 1-year terms (Google costs 1.26x) and Google on 3-year terms (Microsoft costs 1.13x).

## W8. Activating an existing data estate through agents

### Scenario

- **Volume.** 5,000 analysts ask 120 questions a month each: 600,000 questions. Each uses 30,000 input tokens (50% cache reads, 5% cache writes) and 2,000 output tokens on Claude Sonnet 5.5, plus 3 SQL queries scanning 2 GB each.
- **W8A.** The estate is in BigQuery. Google queries in place. Microsoft replicates a 200 TB working set into OneLake, with a 20 TB monthly sync and 0.5 FTE of pipeline and dual-governance work.
- **W8B (mirror).** The estate is in Fabric and OneLake. Microsoft queries in place. Google replicates into BigQuery.
- **Acceptance.** 75% of answers accepted on both sides; the model is the same.
- All volumes are ESTIMATE.

### Reference architectures

| Layer | Microsoft | Google |
|---|---|---|
| Model and runtime | Claude Sonnet 5.5 on Foundry with hosted agents [3][7] | Claude Sonnet 5.5 on Agent Platform with Agent Runtime [4][6] |
| Query engine | Fabric capacity [9] | BigQuery on demand, $6.25 per TiB [23] |
| W8A data path | Replication from BigQuery into OneLake, modeled as a pipeline. A Microsoft query-in-place option (OneLake shortcut or mirroring for BigQuery) was not researched: a stated gap | In place |
| W8B data path | In place | Replication into BigQuery. Option A: BigQuery cross-cloud connections to Azure (GA 2026-11-25; price not captured) [24] |
| Egress | Google internet egress at $0.12 per GiB, first tier (W8A) [27] | Azure internet egress, not captured: $0.05 to $0.12 per GB (W8B) |

### Illustrative monthly cost

| Line item | Price IDs | W8A Microsoft | W8A Google | W8B Microsoft | W8B Google |
|---|---|---|---|---|---|
| Sonnet 5.5 tokens | PR-1085 to PR-1088; RI-PR-0686 to RI-PR-0691 | $31,350 | $31,350 | $31,350 | $31,350 |
| Query compute, 3,274 TiB (equal by assumption) | W8_scan_price | $20,464 | $20,464 | $20,464 | $20,464 |
| Agent runtime | PR-1166, PR-1167; PR-1282, PR-1283 | $410 | $343 | $410 | $343 |
| Replica storage, 200 TB | PR-1195 (OneLake); PR-1281 (BigQuery) | $4,600 | $0 | $0 | $4,284 |
| Sync egress, 20 TB | RI-PR-1451; W8_az_egress | $2,235 | $0 | $0 | $1,600 |
| **AI and cloud** | | **$59,059** | **$52,157** | **$52,224** | **$58,041** |
| Replication pipeline and dual governance, 0.5 FTE | G_de_fte | $10,000 | $0 | $0 | $10,000 |
| **Total** | | **$69,059** | **$52,157** | **$52,224** | **$68,041** |

### Cost per successful outcome

- **W8A:** $0.153 on Microsoft against $0.116 on Google per accepted answer. Microsoft costs 1.32x in total and 1.13x on AI and cloud.
- **W8B:** $0.116 on Microsoft against $0.151 on Google. Google costs 1.30x in total and 1.11x on AI and cloud.
- **Fabric capacity has no per-TiB price.** Query compute is set equal on both sides at BigQuery's list price. The F64 rows below show how capacity sizing moves the result.

| Sensitivity (cost per accepted answer) | Microsoft | Google | Microsoft / Google |
|---|---|---|---|
| W8A base | $0.153 | $0.116 | 1.32x |
| W8A: Microsoft query compute on a reserved F64 ($5,003 a month; sufficiency not known) | $0.119 | $0.116 | 1.03x |
| W8A: replication effort at 1.0 FTE | $0.176 | $0.116 | 1.52x |
| W8A: Google's Sonnet 5.5 lines at AA's measured provider ratio (INDEPENDENT, M) | $0.153 | $0.159 | 0.96x |
| W8B base | $0.116 | $0.151 | 0.77x |
| W8B: Google option A, cross-cloud query in place, 0.25 FTE, 1% of scanned bytes leave Azure | $0.116 | $0.133 | 0.87x |
| W8B: option A with 10% of scanned bytes leaving Azure | $0.116 | $0.191 | 0.61x |
| W8B: Microsoft query compute on a reserved F64 | $0.082 | $0.151 | 0.54x |
| W8B: Google's Sonnet 5.5 lines at AA's measured provider ratio | $0.116 | $0.195 | 0.60x |

### Time to production

- **W8A:** about 16 weeks on Microsoft (replication, dual governance) against 8 on Google.
- **W8B:** about 8 weeks on Microsoft against 16 on Google (ESTIMATE).

### Operational complexity

- **W8A:** Microsoft 5 services, 5 boundaries, 15 steps. Google 4 services, 3 boundaries, 9 steps.
- **W8B:** Microsoft 4 services, 3 boundaries, 9 steps. Google 5 services, 5 boundaries, 15 steps.
- No preview or gated dependencies on either side in either case. Prices not captured: Fabric has no per-TiB equivalent (both cases); in W8A a Microsoft query-in-place option was not researched; in W8B, Azure egress and BigQuery cross-cloud connection prices.

### Intelligence, reliability and scalability

- **Quality.** The same model; answer quality depends on the semantic layer and the freshness of the data, which favors the side that queries in place.
- **Freshness.** A monthly or daily sync makes the replica stale. Query in place avoids that.
- **Scalability.** BigQuery on demand allows up to 2,000 concurrent slots per project [23]. Fabric throughput depends on the capacity SKU bought.

### Lock-in

- **Data gravity dominates.** The agent layer is portable on both sides. The estate is not.

### Verdict

- **W8A: Google wins.** Microsoft costs 1.32x per accepted answer. Confidence M.
  - What would flip it: an F64 or smaller capacity that carries the agent load (1.03x); a Microsoft query-in-place option for BigQuery data, not researched here; a Microsoft-only discount of 29% on AI and cloud spend; AA's Sonnet provider gap reproduced (0.96x).
- **W8B: Microsoft wins.** Google costs 1.30x. A Google-only discount of 27% on its AI and cloud spend would erase the lead. Confidence M.
  - What would narrow it: BigQuery cross-cloud query in place with little egress (Google costs 1.15x at 1%). [INPUT: BigQuery cross-cloud connection pricing and push-down rates on an Azure estate]

## Summary across the eight workloads

| Workload | Winner | Margin (cost per outcome) | Discount that erases the lead (Microsoft-only unless stated) | Confidence | Key swing assumption | Weeks, Microsoft / Google |
|---|---|---|---|---|---|---|
| W1A Startup, same Claude models | Google at list | Microsoft costs 1.32x | 24% | M on list, L on outcome | Batch share (1.00x with none). Anthropic's own Batch API gives parity outside Azure. Both vendors' startup credits netted: 1.59x. Measured Claude cost per task runs against Google (the Sonnet gap would give 0.87x) | 4 / 5 |
| W1B Startup, own mid-tier models | Google at equal tokens | Microsoft costs 1.33x | 25% | L | Batch, neither row captured: Sol only 1.01x, Hydrogen only 1.75x. Sol's AA value advantage is not measured on this workload | 4 / 4 |
| W2 Coding agents (GitHub estate) | Microsoft, on fit | 0.83x on AI and cloud, 0.98x total | None needed (Google-only: 17% of its AI and cloud spend) | M | Per-model credit rate (1.3x of API list gives parity). Antigravity without a seat is 6% cheaper | 3 / 8 |
| W3A Knowledge workers, E3 estate | Microsoft, on fit; cost level | 1.00x, metered use priced the same on both sides | None needed. E5-bound case: E7 costs 1.10x, erased by an E7 discount of about 9% | M on fit, L on cost | Metered use; Google's overage rates are unpublished ($5 on Copilot only gives 1.17x). E7 case overstates Google (Entra Suite not priced); 0.94x with Agent 365. Google onboarding [INPUT] | 8 / 10 plus the new-vendor review |
| W3B Knowledge workers, Workspace estate | Google on seat price | Microsoft costs 2.5x a seat including the suite ($35 against $14); AI only $21 against $0 | 60% of suite plus AI spend; all of the AI seat | H on prices | The $23.50 bundle gives 1.68x. Adding Gemini Enterprise Business for agents makes it a tie. A suite-migration decision | 12 / 1 |
| W4 Contact center and voice | Leans Google on AI cost (one measured price); draw in total | 2.63x on AI and cloud, 1.03x total | 62% | L | Containment (gap = 1.9 points). Google's voice cost is AA-measured; GPT-Realtime-2.1 mini (GA) not computed. MAI Realtime 1 at its preview price gives 1.03x. CX Agent Studio flips it (0.26x) | 14 / 16 |
| W5 Agentic commerce | Draw | 0.97x | None needed (Google-only: 3%) | M on prices, L on metering | Foundry hosted-agent metering (wall time gives 2.24x). AA's Sonnet gap gives 0.69x | 13 / 12 |
| W6 Regulated, EU, E5 estate | Draw on cost; Microsoft on fit | 1.0002x total, 1.02x AI and cloud | 2% | M | Model choice: Hydrogen on Google 1.36x; Claude in an EU Data Zone on Foundry 0.94x. Agent 365 per handler 1.73x | 10 / 14 |
| W7A Pre-training | Google at list | Microsoft costs 3.58x at 1-year terms: 2.06x list price × 1.74x MLPerf ratio | 72% (51% with no MLPerf credit) | L | One MLPerf ratio from a run of under 3 minutes; 2.09x at NVIDIA's GB300 efficiency. Obtainable capacity above 2,048 chips. Porting cost | 4 / 6 |
| W7B Fine-tuning | Draw | 1.00x on demand | None needed | H on prices | Term: Azure 0.80x at 1 year, Google 1.13x at 3 years | 1 / 1 |
| W8A Data estate in BigQuery | Google | Microsoft costs 1.32x | 29% | M | Replication effort; Fabric capacity sizing (F64 gives 1.03x); a Microsoft query-in-place option was not researched | 16 / 8 |
| W8B Data estate in Fabric | Microsoft | Google costs 1.30x | Google-only: 27% of its AI and cloud spend | M | BigQuery cross-cloud query in place (1.15x at 1% egress) | 8 / 16 |

The discount column is the total gap divided by the dearer vendor's AI and cloud cost, because a cloud discount cannot reduce review, agent or rework time. It equals 1 − 1/ratio when non-cloud costs are equal on both sides. W8A and W8B are the exceptions, because only the replicating side carries pipeline effort; there 1 − 1/ratio gives 24% and 23%. Margins and weeks exclude procurement and third-party-risk onboarding.

**Reading across.**

- **Google's cost wins come from pricing structure and ownership of the estate:** Gemini bundled into Workspace, Claude batch, Ironwood's list price, and data already in BigQuery. Two further leads rest on single measurements, not prices: the Live API's AA-measured voice cost (W4) and one MLPerf ratio (W7A).
- **Microsoft's wins come from distribution, not technology:** GitHub, Microsoft 365, Entra, Purview and Fabric are already in place, so the AI layer is the shortest path. Its strongest technology signal is GPT-6.2 Sol's value on AA's agentic index, which Agent Platform cannot match because it does not carry OpenAI's proprietary models. That is a value signal, not a measured cost lever on these workloads.
- **Google's same-model edges are exposed in two ways.** Measured Claude cost per task runs against Google on every AA setting, and that unexplained gap could reverse W1A, W5 and W8A. Commitment drawdown under the AI Flex Plan could erase them in Microsoft-primary accounts. [INPUT: Vertex Claude cost per task on production traffic] and [INPUT: commitment terms in target accounts] would settle both.

## Service fragmentation (input to hypothesis E)

| Workload | Microsoft services | Google services | Microsoft boundaries | Google boundaries | Microsoft config steps | Google config steps | Microsoft preview or gated | Google preview or gated |
|---|---|---|---|---|---|---|---|---|
| W1A Startup, same models | 4 | 4 | 3 | 3 | 7 | 8 | 0 | 0 |
| W1B Startup, own models | 4 | 2 | 3 | 2 | 7 | 5 | 0 | 0 |
| W2 Coding agents | 3 | 6 | 2 | 5 | 6 | 12 | 0 | 0 |
| W3A Knowledge workers, E3 | 2 | 3 | 1 | 3 | 4 | 8 | 0 | 0 |
| W3B Knowledge workers, Workspace | 3 | 1 | 2 | 1 | 10 | 1 | 0 | 0 |
| W4 Contact center | 4 | 3 | 4 | 4 | 12 | 12 | 0 | 0 |
| W5 Agentic commerce | 6 | 6 | 5 | 5 | 14 | 13 | 0 | 0 |
| W6 Regulated, EU | 5 | 9 | 3 | 6 | 11 | 18 | 0 | 1 |
| W7A Pre-training | 2 | 2 | 1 | 1 | 8 | 8 | 0 | 1 |
| W7B Fine-tuning | 2 | 2 | 1 | 1 | 4 | 4 | 0 | 0 |
| W8A Data estate in BigQuery | 5 | 4 | 5 | 3 | 15 | 9 | 0 | 0 |
| W8B Data estate in Fabric | 4 | 5 | 3 | 5 | 9 | 15 | 0 | 0 |
| **Total** | **44** | **47** | **33** | **39** | **107** | **113** | **0** | **2** |

All counts are ESTIMATE, using the counting method above. "Preview or gated" counts product-status risk only. Prices the research did not capture are not product fragmentation; they are listed here for both vendors and not counted.

| Workload | Microsoft prices not captured | Google prices not captured |
|---|---|---|
| W1A | Content Safety; Foundry batch for Claude | None |
| W1B | Content Safety; Sol batch | Hydrogen batch |
| W2 | Per-model Opus credit rate; Actions minutes; prompt-injection screening; GitHub Enterprise Cloud seat (both sides) | Claude billing inside Antigravity; GitHub Enterprise Cloud seat (both sides) |
| W3A | Entra Suite (E7 case) | Gemini Enterprise overage rates |
| W3B | None (migration cost is [INPUT]) | None |
| W4 | Contact Center Intelligence; audio tokens per hour for GPT-Realtime-2.1 mini | Gemini 3.8 Live list cost per hour (AA-measured); CX Agent Studio (search excerpt) |
| W5 | Content Safety; hosted-agent metering basis; agent memory; AI Gateway after 2027-01-01 | None |
| W6 | Content Safety and Prompt Shields; Foundry EU factor; Claude EU Data Zone; GPT-6.2 PTU or Priority | Agent Runtime EU price; Semantic Governance billing date |
| W7A | ND GB300 v6 | A4X (GB200) |
| W7B | None | Spot |
| W8A | Fabric per-TiB equivalent; a Fabric mirror or OneLake shortcut for BigQuery (not researched) | None |
| W8B | Fabric per-TiB equivalent; Azure egress (paid in Google's case) | BigQuery cross-cloud connection price |

- **The totals are close.** Google uses 7% more services, 18% more security boundaries and 6% more configuration steps.
- **The differences follow the estate, not the vendor.** Google's extras sit in W2, W3A and W6, where it bridges into GitHub, Microsoft 365 or E5 security. Microsoft's extras sit mainly in W3B and W8A, where it bridges into a Google estate, and in W1B, where Claude comes through an Azure Marketplace subscription beside models sold by Azure. W8A and W8B mirror each other exactly.
- **Fewer is not better.**
  - Google's extra W1A step buys a 50% batch discount.
  - In W5 the service counts are equal, but Microsoft's memory store is built on Cosmos DB rather than bought as a managed feature, which costs about a week.
  - The W3B Google count is 1 because Gemini is already in the suite. That is a pricing decision, not an architecture.
- **Product-status risk is small and sits with Google.** Its two items are Semantic Governance (Public Preview) in W6 and gated Ironwood slices above 2,048 chips in W7A. Microsoft has none in these base cases; its open items are prices the research did not capture, which is a research gap, not fragmentation. Google's Microsoft 365 data store is GA but only weeks old, and CX Agent Studio's scope is unconfirmed off the base path.
- **For hypothesis E** (HYPOTHESIS, M): this sample does not show either cloud as materially more fragmented. Fragmentation tracks which vendor already owns the estate. Microsoft's distribution advantage therefore shows up as fewer boundaries in Microsoft estates, which is the more common starting point in large enterprises.

## Prices and inputs not taken from a list price

Each item has its own cell on the workbook's Assumptions sheet and carries the same label there: ASSUMPTION or ESTIMATE unless another label is stated.

1. **Azure AI Content Safety and Prompt Shields:** base $0.10 per 1M tokens, range $0 to $0.40. Not captured; set equal to Model Armor so that it creates no gap (ASSUMPTION).
2. **GitHub AI-credit rate for Claude Opus 5.5:** base 1.0x API list, range 0.9x to 1.3x. GitHub prices credits per model by tokens (FACT); per-model rates were not captured [17].
3. **GitHub Enterprise Cloud seat:** base $21 a user-month, range $21 to $25. Not re-verified in the research.
4. **GitHub Actions runner minutes for the agent sandbox:** base $0.008 a minute, range $0 to $0.016.
5. **MAI Code 2 cost per task:** 10% of Opus 5.5 at list, range 5% to 10% (INDEPENDENT, M) [35].
6. **Copilot Credits per user a month (W3A):** base $0, the same as Google's; $5 on both sides as a second case; range $0 to $20 (ASSUMPTION). Metered at $0.01 per credit (FACT); no usage telemetry is published.
7. **Gemini Enterprise usage beyond the pooled seat credit:** base $0 a user-month, $5 in the second case, range $0 to $15 (ASSUMPTION). Overage rates are not published.
8. **Gemini Enterprise Standard seat:** "starting at" $30 (FACT, M) [20]. Plus is contact-sales.
9. **Suite migration cost (W3B):** base $0 a user-month, range $0 to $20. [INPUT: migration quote]
10. **Gemini 3.8 Live cost per conversation hour:** $0.84, measured on AA's benchmark (INDEPENDENT, M) [34]; range $0.50 to $1.70 (ESTIMATE). Not a list price.
11. **CX Agent Studio:** $0.45 per session, range $0.40 to $0.50, plus $0.0025 a second after 5 minutes of voice (ASSUMPTION). From a search excerpt of a JS-rendered page (M); GA scope unconfirmed [45].
12. **MAI Realtime 1:** $0.01 per audio minute, range $0.01 to $0.03 (MSFT-CLAIM; Private preview; not on the Azure price list) [48].
13. **Contact Center Intelligence:** price not captured; excluded.
14. **Foundry hosted-agent metering:** active time in the base case; session wall time as a sensitivity. Not captured.
15. **Foundry agent memory:** unpriced. Modeled as a Cosmos DB store at 2,000 RU/s autoscale, range 1,000 to 6,000.
16. **Azure AI Search scale units (W5):** 3 S1 units, range 2 to 6. Queries per second per replica not captured.
17. **Vector Search serving nodes (W5):** 2, range 2 to 4.
18. **Azure AI Gateway after 2027-01-01:** base $0 per 1M calls, range $0 to $5.67 (Google's Agent Gateway rate).
19. **Foundry Agent Service EU price factor:** base 1.1x eastus2, range 1.0 to 1.2. Up to 1.2x is FACT [7].
20. **Agent Runtime EU price factor:** base 1.0x us-central1, range 1.0 to 1.2. Not captured.
21. **Claude on Foundry in an EU Data Zone:** not captured; 1.1x Global assumed in a sensitivity only.
22. **Query compute (W8):** $6.25 per TiB on both sides, range $3 to $9. BigQuery on-demand list (FACT) [23]; Fabric capacity has no per-TiB equivalent.
23. **Azure internet egress:** base $0.08 per GB, range $0.05 to $0.12. Not captured.
24. **Share of scanned bytes leaving the source cloud with cross-cloud query:** base 1%, range 0% to 10%. BigQuery cross-cloud connection pricing was not captured.
25. **MLPerf-derived efficiency ratio (W7A):** 0.576 Ironwood chip-hours per GB200-hour (ESTIMATE, L; one benchmark run of under 3 minutes, all FP8). Break-even 2.06. NVIDIA's GB300 used 235.5 accelerator-hours, about Ironwood's 232.1; the GB300 sensitivity prices those hours at the GB200 1-year list because Azure publishes no GB300 price (ASSUMPTION) [30].
26. **Batch for GPT-6.2 Sol and Gemini 4 Hydrogen, and for Claude on Foundry:** not captured; on demand in the base cases. W1B tests either or both at 50% of list (ASSUMPTION). Vertex Claude batch is 50% of list on Sonnet 5.5, Haiku 5.5 and Fable 5.2 and 62.5% on Opus 5.5 (FACT, H) [4]; W2 runs Opus interactively, so no batch applies there.
27. **Human-effort inputs** [INPUT: customer data]:
    - Developer time: $100 an hour, range $60 to $150.
    - Contact-center or claims-handler time: $1.00 a minute, range $0.60 to $1.50.
    - Escalated chat: $3.00, range $1.50 to $6.00.
    - Case rework: $15, range $5 to $40.
    - Knowledge-worker time: $60 an hour, range $40 to $100.
    - Data engineering: $20,000 per FTE-month, range $15,000 to $30,000.
28. **Startup credits:** Google up to $350,000 (FACT, H) [42]; Microsoft for Startups up to $150,000 of Azure credits (FACT, H) [63]. Both spread over 24 months in the W1A sensitivity (ASSUMPTION).
29. **AA provider gap:** applied as AA's measured cost-per-task ratio to Google's Claude lines, sensitivity only. Google's endpoint was the dearest on every AA setting; list and cache prices are identical, so the cause is unexplained (INDEPENDENT, M) [32][33].
30. **Success, merge, containment, conversion, STP and acceptance rates:** held equal on both sides in every case (ASSUMPTION). No independent comparative data exists for any of them.
31. **Second-vendor onboarding, compliance integration and run cost (W3A, Google side):** base $0 a user-month because it was not estimated, not because it is zero (ASSUMPTION). [INPUT: third-party-risk review, DPIA, retention and eDiscovery integration, SIEM audit export and run cost for a second AI vendor]

## Sources

1. Azure OpenAI Service pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
2. Azure Retail Prices API — Microsoft, 2026-12-05. https://prices.azure.com/api/retail/prices
3. Pricing, including "Claude in Microsoft Foundry pricing" — Anthropic, 2026-12-05. https://platform.claude.com/docs/en/about-claude/pricing
4. Partner model pricing (Claude on Vertex AI) — Google Cloud, 2026-12-05. https://cloud.google.com/model-garden/partner-models/pricing
5. Agent Platform pricing: Gemini models — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/pricing
6. Gemini Enterprise Agent Platform pricing — Google Cloud, 2026-12-05. https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
7. Foundry Agent Service pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/
8. Azure AI Search pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/search/
9. Microsoft Fabric pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/
10. Azure Cosmos DB pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/cosmos-db/
11. Packaging and pricing updates for Microsoft 365 commercial suites — Microsoft, 2026-02-16. https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates
12. Microsoft Copilot pricing: enterprise — Microsoft, 2026-12-05. https://www.microsoft.com/en-us/copilot/pricing/enterprise
13. Microsoft 365 Copilot pricing (business plans and FAQ) — Microsoft, 2026-12-05. https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
14. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026-05-01. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
15. Evolution of the Copilot pricing model — Microsoft Tech Community, 2026-09-25. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416
16. Billing rates and management, Microsoft Copilot Studio — Microsoft Learn, 2026-12-05. https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management
17. Usage-based billing for organizations and enterprises — GitHub Docs, 2026-12-05. https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises
18. GitHub Copilot plans — GitHub, 2026-12-05. https://github.com/features/copilot/plans
19. AI features and pricing updates for Google Workspace Business editions — Google, 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
20. Gemini Enterprise — Google Cloud, 2026-12-05. https://cloud.google.com/gemini-enterprise
21. Gemini Enterprise release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
22. Google Antigravity pricing — Google, 2026-12-05. https://antigravity.google/pricing
23. BigQuery pricing — Google Cloud, 2026-12-05. https://cloud.google.com/bigquery/pricing
24. BigQuery release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/bigquery/docs/release-notes
25. Cloud TPU pricing — Google Cloud, 2026-12-05. https://cloud.google.com/tpu/pricing
26. Accelerator-optimized VM pricing — Google Cloud, 2026-12-05. https://cloud.google.com/products/compute/pricing/accelerator-optimized
27. VPC network pricing — Google Cloud, 2026-12-05. https://cloud.google.com/vpc/network-pricing
28. AI Applications (Agent Search) pricing — Google Cloud, 2026-12-05. https://cloud.google.com/generative-ai-app-builder/pricing
29. Security Command Center pricing, including Model Armor — Google Cloud, 2026-12-05. https://cloud.google.com/security-command-center/pricing
30. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17 (results published 2026-11-16). https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
31. LLM Leaderboard — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/leaderboards/models
32. Provider page: Microsoft Azure — Artificial Analysis, 2026-11-26. https://artificialanalysis.ai/providers/azure
33. Provider page: Google — Artificial Analysis, 2026-11-26. https://artificialanalysis.ai/providers/google
34. Speech-to-Speech Index — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/speech-to-speech
35. MAI Code 2 is 96% of Opus 5.5, but 5% is a promo price — Botmonster, 2026-11-30. https://botmonster.com/ai/mai-code-2-is-96-of-opus-5-5-but-5-is-a-promo-price/
36. An evaluation of DWP's Microsoft 365 Copilot trial — UK Department for Work and Pensions, 2026-01-29. https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial/an-evaluation-of-dwps-microsoft-365-copilot-trial
37. Evaluating the impact of Microsoft Copilot in HMRC (Phase 3) — HMRC, 2026-07-09. https://www.gov.uk/government/publications/evaluation-report-phase-3-trial-of-microsoft-copilot/evaluating-the-impact-of-microsoft-copilot-in-hmrc
38. Evaluation of a trial of generative AI (Copilot) in The Treasury — Australian Treasury, 2025-02-11. https://evaluation.treasury.gov.au/publications/evaluation-generative-artificial-intelligence
39. Microsoft 365 Copilot pilot: DBT evaluation report — UK Department for Business and Trade, 2025-09. https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report
40. Microsoft 365 outage: Company exec lifts lid on the "cascading failure" that caused lengthy disruption — ITPro, 2026-11-16. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption
41. Microsoft declares "Code Red" after historic outage, internal memos show (Reuters, via BNN Bloomberg) — Reuters, 2026-11-24. https://www.bnnbloomberg.ca/business/company-news/2026/11/24/microsoft-declares-code-red-after-historic-outage-internal-memos-show-reuters-exclusive/
42. Google for Startups Cloud Program: AI — Google Cloud, 2026-12-05. https://cloud.google.com/startup/ai
43. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
44. Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, 2026-12-05. https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx
45. CX Agent Studio pricing — Google Cloud, 2026-12-05. https://cloud.google.com/products/gemini-enterprise-for-customer-experience/cx-agent-studio/pricing
46. Configure Workforce Identity Federation with Microsoft Entra ID — Google Cloud, 2026-12-05. https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id
47. Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too — CX Today, 2026-11-18. https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce
48. Seven new world-class models at scalable price-performance — Microsoft AI, 2026-11-17. https://microsoft.ai/news/microsoft-ignite-2026/
49. What's new in Microsoft Foundry, Ignite 2026 — Microsoft Foundry blog, 2026-11-24. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
50. Generally Available: Azure AI Gateway (AZ580080) — Azure Updates via mc.merill.net, 2026-11-17. https://mc.merill.net/message/AZ580080
51. Azure OpenAI in Foundry Models quotas and limits — Microsoft Learn, 2026-12-05. https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits
52. Standard PayGo — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota
53. Agent quotas — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas
54. Region availability for Foundry Models sold by Azure — Microsoft Learn, 2026-10-19. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability
55. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
56. Gemini 4 Neon — Google Cloud, 2026-12-04 (last updated). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
57. GitHub launches Copilot Fusion as agents start 40% of pull requests — The Next Web, 2026-10-28. https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents
58. TPU7x (Ironwood) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/tpu/docs/tpu7x
59. Microsoft-Decision-1.1 is now generally available — Microsoft, 2026-11-17. https://commandline.microsoft.com/microsoft-decision-model-ga/
60. Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work — Microsoft, 2026-11-17. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
61. Q2 2026 earnings call: Remarks from our CEO — Google, 2026-07-22. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
62. Gemini Enterprise Agent Platform release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
63. Microsoft for Startups — Microsoft, accessed 2026-12-05. https://www.microsoft.com/en-us/startups
64. Vertex AI data residency — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
65. Microsoft 365 is paywalling most of Copilot in Office apps — Windows Central, 2026. https://www.windowscentral.com/microsoft/microsoft-office/microsoft-365-is-paywalling-most-of-copilot-in-office-apps-whats-changing
66. Security for the agentic era, powered by Microsoft Perception — Microsoft Security Blog, 2026-11-17. https://microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception
