# Asymmetric bets: where Google can change the basis of competition

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Bottom line

- **Six bets pass the tests, in this order:**
  1. BET-1: knowledge workers build agents in Gemini Enterprise, starting from Workspace.
  2. BET-2: intelligence without migration. Gemini, BigQuery and Google's agent gateway work on data and applications that stay on AWS or Azure.
  3. BET-3: TPU beyond Google Cloud, sold as systems and capacity in customers' and partners' data centers.
  4. BET-4: sovereign and on-premises frontier AI built on Google's own model weights.
  5. BET-5: real-time voice and multimodal agents, sold through partners and priced partly on outcomes.
  6. BET-6: cost per successful task as the price basis, funded by model and silicon co-design.
- **What the six have in common.** Each moves the contest to ground where Google's structure counts: its own frontier model, TPUs, BigQuery and Workspace. On that ground AWS's structure counts for less: the installed base, procurement, lab neutrality and owned capacity. Each would force AWS to reverse a path dependency to respond, not just ship a feature.
- **None of the six works until the P0 fixes in `09-action-plan.md` land.** Quota headroom (GAP-03), price predictability (GAP-04), enterprise-ready frontier models (GAP-06) and agentic model quality (GAP-01) gate every bet. A bet built on a model customers cannot get at scale, at a price that holds, is not a bet.
- **The largest internal tension is TPU allocation.** BET-3 sells TPUs outside Google Cloud. BET-6 and the quota fix need the same TPUs inside it. Leadership has to set the split explicitly (`09`, EX-01).
- **Rejected or deferred:**
  - Capturing the SDLC through Google's own coding stack. The competitors there are the labs, not AWS, and Gemini trails on agentic coding today.
  - A startup credits contest. AWS can match credits, and the segment is transient.
  - Agent runtime as a revenue bet. The agent layer is at parity, and the runtime is about 5% of an agentic bill.
  - OpenAI's proprietary models and a large open-weight model: deliberately conceded.
  - Personal agents interacting with enterprise agents and physical AI: deferred as P2 options.
- **No bet copies AWS.** Where AWS launched something Google lacks, such as managed agent payments, a $1B forward-deployed engineering program or an open-weight showcase model, this document either rejects matching it or routes the need through partners.

## How to read this document

- **Definition.** An asymmetric bet is a move where Google's structural position lets it win at a cost AWS cannot match without reversing an earlier choice. Each candidate faces four tests:
  1. It uses a Google advantage that `05-path-dependency.md` rates as at least Partly supported.
  2. AWS's best response would require reversing a path dependency, such as its lack of a frontier model, its consumption-led data gravity, its owned-capacity margin model or its dependence on two labs.
  3. A revenue mechanism exists.
  4. The Google capability is shipped (GA or a defined preview), not a roadmap item.
- **Inputs.** Gap IDs come from `06-gap-register.md`. Capability positions come from `03-capability-matrix.md`. Hypothesis verdicts (A–H) come from `05-path-dependency.md`. Workload results (W1–W8) and their swing assumptions come from `12-workload-architectures.md`. AWS's ranked bets come from `11-aws-strategy.md`. Action IDs refer to `09-action-plan.md`.
- **Labels.** (FACT), (AWS-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE, with method) and (HYPOTHESIS), with confidence H, M or L where it is not obvious. Menlo Ventures, cited for spend shares, is an Anthropic investor.
- **No invented sizing.** No revenue figure in this document is a Google-internal number. Where sizing needs internal data, the text says `[INPUT: …]`. Public market figures are labelled.

## 1. Candidate evaluation

The eleven candidates in the mandate (C1–C11) and nine added from the evidence (A1–A9).

| ID | Candidate | Evidence for Google | Evidence against | Verdict |
|---|---|---|---|---|
| C1 | Own the intelligence layer rather than just infrastructure | Google is the only one of the two that can be both the intelligence layer and the cloud. In that case it keeps about $88–93 of each $100 of agentic spend (ESTIMATE, L; 05-B). Gemini 4 holds LMArena text ranks 1–3 (INDEPENDENT, H) [1] | Enterprise model spend is bought by lab: Anthropic 55%, OpenAI 31%, Google 9%, down from 21% (INDEPENDENT, M) [2]. At this layer the rivals are the labs, not AWS | Folded in. It is the objective that BET-1, BET-2, BET-5 and BET-6 serve. On its own it is a slogan, not a bet |
| C2 | Vertically integrated model and silicon economics | The DeepMind, TPU and Gemini loop is complete and durable for training (05-D, Partly supported, M). AWS can pass Trainium savings into its own model only through Ergo, which ranks 18th (INDEPENDENT, H) [3] | No Google model sits on Artificial Analysis's cost-per-task frontier. Neon costs $6.44 per index task against $4.00 for GPT-6.2 Astra at the same score (INDEPENDENT, M) [3]. Gemini 4 Carbon and Argon prices doubled on 2026-12-01 (FACT, H) [4] | Selected as BET-6. Ranked last on time to impact |
| C3 | Agent execution and recurring consumption | Agent Runtime bills active time only and runs operations up to 7 days (FACT, H) [5][6]. Model Armor is about 6x cheaper per character than Bedrock Guardrails (ESTIMATE, M; 05-E) | The agent layer is at parity on service count (05-E, Not supported, M). Runtime and governance are about 5% of an agentic bill (ESTIMATE; 05-B). AgentCore has been GA since 2025-10-13 [7]. Agent Runtime defaults to 90 queries per minute per project and region (FACT, H) [8] | Rejected as a standalone bet. The metering edges are used inside BET-2 and BET-5. The quota fix is an action (PE-06) |
| C4 | Capture the SDLC through models and coding harnesses | Antigravity appears in independent surveys and Kiro does not (INDEPENDENT, L–M; 03). Antigravity paid plans include Gemini 4 and Claude [9] | Lab-built tools take 70% of $34.0B of coding-app spend (INDEPENDENT, M) [2]. 65.5% of AI coding-tool users use Claude Code, per a secondary report of the Stack Overflow 2026 survey (INDEPENDENT, M) [10]. Gemini trails on agentic coding (GAP-01). Code Assist stopped selling on 2026-10-09 [11] | Rejected for this planning cycle. The competitor is the labs, not AWS. The revisit trigger is in section 5 |
| C5 | Turn knowledge workers into agent builders | Workspace is rated Structurally ahead of Quick, whose Docs are in preview and whose Sheets and Slides are due in January 2027 (FACT, H) [12]. Workflow Builder has been GA since 2026-09-03, and Claude has been selectable in Gemini Enterprise since 2026-10-15 [13]. 05-G: Workspace is the one distribution asset AWS cannot match | W3: at list prices, Google costs 1.31x per accepted task in a Microsoft 365 estate (ESTIMATE, L). Adoption claims on both sides are vendor-reported. Microsoft 365 is the main rival in many accounts | Selected as BET-1 |
| C6 | Activate enterprise data without wholesale migration | BigQuery cross-cloud connections to AWS, Azure and Salesforce have been GA since 2026-11-25 (FACT, H) [14]. Data activation needs fewer services, copies and governance planes on Google (05-E, Partly supported at the data layer, M) | W8: when the estate is on AWS and Google replicates the data, Google costs 1.29x per accepted answer and takes about 16 weeks to production against AWS's 8. Querying in place narrows this to 1.09x and about 11 weeks (ESTIMATE, M). AWS Context is free and GA in three Regions [15] | Selected as BET-2, combined with C11 |
| C7 | Acquire AI-native startups through VCs and developer ecosystems | W1: with batch, AWS costs 1.39x per successful interaction (ESTIMATE; H on prices, M on volumes). Up to $350K of credits for AI startups (FACT, H) [16] | The segment is a reset that changes hands each contract cycle (05-F). Credits are easy to copy. Bedrock's default Claude quotas are 15–60x higher than Google's entry tier (GAP-03). Four Gemini price increases in eight weeks hit startup gross margins (GAP-04). GPT-6.2 is only on Bedrock | Rejected as a bet. Run it as a P1 go-to-market program (GT-05) once the P0 fixes land |
| C8 | Multimodal and real-time voice intelligence | Gemini 4 Live ranks #4 on Artificial Analysis's speech-to-speech index, the best hyperscaler model, with 0.39 s to first audio. Nova 2 Sonic is unranked (INDEPENDENT, M) [17]. AWS has no first-party image or video model since Nova Canvas and Reel reached end of life (03) | Gemini 4 Live is not on Agent Platform (FACT, M) [18]. Google's contact-center product status and price are unverified. Connect is the incumbent: MUFG plans 2,500 seats (AWS-CLAIM) [19]. GPT-Live-1 Astra (#5) could reach Bedrock in one release | Selected as BET-5 |
| C9 | Personal agents interacting with enterprise agents | The Gemini app has "1B users" (GOOGLE-CLAIM) [20]. A2A v1.0 is hosted by the Linux Foundation [21]; AP2 was donated to the FIDO Alliance [22] | Consumer assets do not move Cloud AI deals today (05-G). Project Mariner shut on 2026-05-04 (ledger PD-G-013). AgentCore payments is GA [23]. Amazon's consumer businesses were outside this study's evidence | Deferred as a P2 option. The market is early and no revenue mechanism is evidenced |
| C10 | Outcome-based commercial models | A vendor that owns the model can price per outcome without a third party's margin underneath (HYPOTHESIS, M). Success rate dominates cost per outcome in W2, W4 and W6 (ESTIMATE) | Neither cloud sells a per-outcome price (FACT for Google, M) [5]. A pricing model is easy to copy. Google's price credibility is damaged (GAP-04) | Folded into BET-5 as a pilot priced per contained contact. Not a standalone bet |
| C11 | Make Google the default inference platform inside competing cloud estates | Inference is network-light: moving 1M tokens costs about $0.0004 in egress against $2–20 of token charges (ESTIMATE, H for the order of magnitude; 05-B) [24]. Agent Gateway cross-cloud governs agents on EKS and AKS (Limited Preview) [6] | What binds inference to a cloud is procurement, identity, residency and audit, all AWS strengths inside AWS estates (05-F). Bedrock Gateway is built to route external models under AWS control (gated preview) [25] | Combined with C6 in BET-2 |
| A1 | Sovereign and on-premises frontier AI | Gemini on Google Distributed Cloud air-gapped has been GA since 2025-08-28 and is accredited to DoD IL6 (FACT, H) [26]. AWS AI Factories with Claude and OpenAI has no price, SLA or country list [27][28] | AWS's offer carries Claude, which some regulated buyers prefer (OTHER-CLAIM) [29]. AWS's public-sector incumbency is durable (05-F). The lead may close by mid-2027 (03) | Selected as BET-4 |
| A2 | TPU beyond Google Cloud | TPU systems are placed in customers' and third-party data centers, including Oracle and Crux AI, with nearly 100 TPU customers (GOOGLE-CLAIM) [30]. TPU system sales were "a meaningful contributor" to Q3 Cloud growth (FACT, H) [20]. AWS plans external Trainium sales only by end-2027 (AWS-CLAIM, M) [31] | Every TPU sold outside competes with Cloud customers and Gemini for scarce capacity (GAP-03). TPU 8 GA is unverified (GAP-09). Neither side submits current chips to MLPerf | Selected as BET-3 |
| A3 | Cross-cloud agent governance as the control plane | Agent Gateway, Registry and Observability have been GA since 2026-06-18; the cross-cloud gateway is in Limited Preview (FACT, H) [6]. Wiz, a multicloud security product, has been part of Google Cloud since 2026-03-11 [32] | Governance is a small share of spend (05-B). AWS is running the same race and already reaches into Google Cloud through Security Hub [33] | Folded into BET-2 as its control layer |
| A4 | Out-host Bedrock on Claude | 50% batch pricing on every current Claude model, which Bedrock lacks for the newest models (FACT, H) [34] | Anthropic sets Claude's price. AWS can add batch whenever it chooses (03). Measured Claude cost per task is higher on Google's endpoint (INDEPENDENT, M) [35]. It grows a rival model's share | Rejected as a bet. Kept as a defensive P0 fix (PE-03, GAP-07) |
| A5 | Generative media for enterprises | Veo 3.1, Imagen 4, Lyria 3 and Gemini Omni 1.2 Flash are GA (FACT, H) [4] | The lead is in availability, not measured quality. AWS can add third-party media models to Bedrock within a quarter (03) | Folded into BET-5 |
| A6 | Match AWS's forward-deployed engineering ($1B; 22 partners) | — | It copies AWS (AWS-CLAIM) [36][37]. It is people-heavy and low-margin. Google already has GSI-led momentum, for example Tech Mahindra deploying Gemini Enterprise to 50,000 staff (GOOGLE-CLAIM) [38] | Rejected. Work through GSIs instead (EC-03) |
| A7 | A large open-weight model to answer Ergo | Ergo is the top US open-weight model (INDEPENDENT, H) [39] | Ergo scores 38 (rank 18) and is verbose. Gemma and cheaper third-party open models on Agent Platform cover the need (GAP-23) | Rejected. Deliberately concede |
| A8 | OpenAI's proprietary models on Agent Platform | OpenAI takes 31% of measured enterprise API spend (INDEPENDENT, M) [2] | The block is contractual. AWS is OpenAI's "exclusive third-party cloud distribution provider" and Azure keeps API exclusivity (FACT, H) [40] | Rejected. Deliberately concede while current terms hold (GAP-12) |
| A9 | Physical AI and robotics | Gemini Robotics ER 2 (preview) and Genie 4 are on the Gemini API (FACT, M) [41] | No enterprise revenue pool is evidenced. The robotics model is in preview | Deferred as a P2 option |

## 2. Prioritization

### Scoring scales

| Criterion | H | M | L | Favorable end |
|---|---|---|---|---|
| Revenue potential | Addresses one of the largest AI spend pools in the evidence: model APIs, compute or knowledge-work seats | Sizable but specific to a segment or region | Early or narrow | H |
| Defensibility | AWS would have to reverse a path dependency to match | AWS can match within 12–24 months, at real cost | AWS can match within a quarter | H |
| Probability of success | Core product is GA and already selling | Product is GA, but key parts are in preview or unproven against AWS | Requires reversing Google's current direction, or unshipped products | H |
| Execution complexity | New capacity, hardware or model work | Product work on GA services | Mostly packaging, pricing and go-to-market | L |
| Time to impact | Material within 12 months | 12–24 months | Beyond 24 months | H |

Sizing needs internal data that this study does not have. [INPUT: current revenue and growth for Gemini Enterprise seats, Agent Platform tokens by model family, BigQuery cross-cloud usage, TPU system sales, Google Distributed Cloud AI and contact-center AI, each with gross margin.] The public reference points are:

- Enterprise LLM API spend shares (INDEPENDENT, M) [2].
- Coding-app spend of $34.0B (INDEPENDENT, M) [2].
- AWS's AI run-rate above $25B at Q2 2026 (AWS-CLAIM) [36].
- Google Cloud's "tens of billions" of AI revenue in 2026 to date (GOOGLE-CLAIM) [30].

### Summary scores

| Rank | Bet | Revenue potential | Defensibility | Probability of success | Execution complexity | Time to impact |
|---|---|---|---|---|---|---|
| 1 | BET-1 Knowledge workers build agents in Gemini Enterprise | H | H against AWS; L against Microsoft 365 | M | L | H |
| 2 | BET-2 Intelligence without migration | H | M | M | M | M |
| 3 | BET-3 TPU beyond Google Cloud | H | M | H | H | H |
| 4 | BET-4 Sovereign and on-premises frontier AI | M | M | H | M | H |
| 5 | BET-5 Real-time voice and multimodal agents | M | M | M | M | H |
| 6 | BET-6 Cost per successful task from co-design | H | H | L | H | M |

### Rationale for each score

| Bet | Criterion | Score | Rationale |
|---|---|---|---|
| BET-1 | Revenue potential | H | Seats plus model consumption. Google says it has sold more than 100M AI seats for knowledge work across services, a figure that mixes products (GOOGLE-CLAIM) [30] |
| BET-1 | Defensibility | H against AWS; L against Microsoft 365 | Quick Docs is in preview and Sheets and Slides arrive in January 2027 [12]. A suite's installed base takes years to build. Microsoft 365 estates are a different contest |
| BET-1 | Probability | M | The products are GA. W3 shows AWS narrowly cheaper at list in a Microsoft 365 estate (ESTIMATE, L), and the Gemini Enterprise Plus price is unverified |
| BET-1 | Complexity | L | Packaging, published prices and a partner motion on GA products |
| BET-1 | Time to impact | H | Workflow Builder, Claude choice and the Microsoft 365 data store are already GA [13] |
| BET-2 | Revenue potential | H | It targets the largest installed base: AWS held 26% of cloud infrastructure in Q3 2026 against Google's 16% (INDEPENDENT, H) [42]. In 05-B's variant (iii), Google captures about $88–93 of $100 of agentic spend (ESTIMATE, L) |
| BET-2 | Defensibility | M | AWS can copy federation technically, but it is commercially awkward for the largest cloud, because it invites data out (03). AWS Context is free [15] |
| BET-2 | Probability | M | Cross-cloud connections have been GA only since 2026-11-25. At list prices W8 favors AWS by 1.29x on estates already on AWS |
| BET-2 | Complexity | M | AI.SEARCH and the cross-cloud gateway need to reach GA, and cross-cloud pricing and quotas need to change |
| BET-2 | Time to impact | M | Pilots within 90 days; revenue at scale in 12–24 months |
| BET-3 | Revenue potential | H | TPU system sales were a meaningful contributor to Q3 Cloud growth (FACT) [20]. Inventory rose from $2.4B to $13.3B on TPU system builds (GOOGLE-CLAIM) [30] |
| BET-3 | Defensibility | M | The scale-up advantage (9,216-chip Ironwood pods against 144-chip Trn3 UltraServers) is durable [43][44]. The commercial lead over external Trainium lasts about 12 months on AWS's stated plan [31] |
| BET-3 | Probability | H | Already shipping to nearly 100 customers (GOOGLE-CLAIM) [30], with an anchor lab under contract [45] |
| BET-3 | Complexity | H | Supply chain, partner data centers and support, plus allocation against Cloud demand (GAP-03) |
| BET-3 | Time to impact | H | Contributing now |
| BET-4 | Revenue potential | M | Regulated and public-sector pools are large but lumpy and slow to close. [INPUT: sovereign AI pipeline by country] |
| BET-4 | Defensibility | M | Google controls its own weights; AWS needs Anthropic and OpenAI to place theirs on premises. AWS's public-sector incumbency is durable (05-F) |
| BET-4 | Probability | H | Shipped since 2025-08-28 with IL6 accreditation [26] |
| BET-4 | Complexity | M | Hardware delivery, partner operations (KDDI, S3NS) and an on-premises model update cadence |
| BET-4 | Time to impact | H | Lead times of 3–6 months mean orders can land in 2027 |
| BET-5 | Revenue potential | M | Contact-center and consumer voice. In one W4 scenario, each point of containment is worth $199,000 a month (ESTIMATE). [INPUT: contact-center AI revenue] |
| BET-5 | Defensibility | M | Google owns a top-five speech model. AWS relies on third parties, and one OpenAI release on Bedrock could close the gap |
| BET-5 | Probability | M | The model has shipped on the Gemini API. Agent Platform availability and contact-center GA status and price are unverified |
| BET-5 | Complexity | M | Live on Agent Platform with GA terms, telephony partners and containment measurement |
| BET-5 | Time to impact | H | Within 12 months, if Live reaches Agent Platform |
| BET-6 | Revenue potential | H | It is the volume pool where Google's API spend already sits; Menlo says it skews to Flash [2]. First-party APIs process about 32B tokens a minute (GOOGLE-CLAIM) [30] |
| BET-6 | Defensibility | H | Only a vendor that owns both a frontier-class model and its silicon can pass silicon savings into the model's price. AWS can do this only for Ergo |
| BET-6 | Probability | L | Google's current direction is the reverse: prices have doubled, no Google model is on the cost-per-task frontier, and capacity is constrained |
| BET-6 | Complexity | H | Model token efficiency, the TPU 8i ramp and a change in pricing doctrine |
| BET-6 | Time to impact | M | Depends on TPU 8i GA and 2027 capacity |

**How the order was set.** The order is a judgment, not a sum of scores.

- BET-1 leads because it is fast, cheap and the most defensible against AWS.
- BET-2 ranks above BET-3 despite a lower probability. It is the one bet that turns AWS's largest advantage, the installed base, into a channel for Google. It also carries the largest structural prize in 05-B's model.
- BET-3 scores highest on probability and speed. It ranks third because it competes with the P0 quota fix and BET-6 for the same TPUs.
- BET-6 has the deepest moat but ranks last. Google's current pricing and capacity point the other way.

## 3. The selected bets

Each section answers the questions in mandate §10. Gap IDs are from `06-gap-register.md`; action IDs are from `09-action-plan.md`.

## BET-1. Knowledge workers build agents in Gemini Enterprise

**The bet.** Make Gemini Enterprise, starting from Workspace, the place where employees build, share and run agents over company data. Gemini and Claude both run inside it, and BigQuery and Agent Platform sit underneath. The contest moves from "where the infrastructure runs" to "where employees work".

- **Why now.**
  - AWS entered office productivity at re:Invent. Quick Docs entered preview in December, Sheets and Slides follow in January 2027, and Kiro and Quick now share a pooled license (FACT, H) [12]. The window closes as AWS's suite matures.
  - Google's pieces are already GA. Workflow Builder has been GA since 2026-09-03. Claude Opus 5.5 and Sonnet 5.5 have been selectable since 2026-10-15. A Microsoft 365 data store arrived on 2026-11-19 (FACT, H) [13]. BigQuery conversational analytics agents can be published into Gemini Enterprise [14].
  - The Gemini Code Assist entitlement inside Gemini Enterprise ends on 2027-03-31 [11]. Editions need a coherent agent-building and coding story before renewals.
- **Why Google.**
  - Workspace is a seat surface where agents reach users without a separate purchase.
  - Gemini Enterprise ships from $30 a seat for Standard and Plus (GOOGLE-CLAIM, M) [9] and in a pay-as-you-go edition (GA 2026-08-01) [46].
  - Named outcomes are vendor-reported: Tata Steel with 300+ agents and SOMPO with 10,000+ custom agents (GOOGLE-CLAIM) [47]. Tech Mahindra is deploying to 50,000 staff (GOOGLE-CLAIM) [38].
- **Why AWS would find it hard to replicate.**
  - An office suite's installed base takes years to build and is costly for customers to migrate (03, Structurally ahead).
  - Quick has carried four earlier names, and Amazon shut WorkDocs (INDEPENDENT; 13).
  - AWS can win seats on price: Quick lists at $3–40 per user per month plus $250 per account per month (FACT; 03). It cannot quickly win the documents, mail and calendars that agents work on.
- **Structural advantage exploited.**
  - 05-G (Partly supported, M; durable): Workspace is the one distribution asset AWS cannot match. AWS's channels decide where spend is booked; Google's decide what people use.
  - 05-A (Partly supported, M): integration from model to user is one of Google's three real integration advantages.
- **Capability to fix first.**
  - GAP-05, model and product churn. Agentspace became Gemini Enterprise and is now marketed as "Gemini for business". NotebookLM Enterprise was renamed twice in 2026 [13]. Renames impose re-certification costs on customers and partners.
  - GAP-04, price predictability. Workspace list prices rose 17–22% with the Gemini bundle (FACT) [48], and Gemini model prices rose four times in eight weeks.
  - GAP-15, deterministic policy enforcement, for regulated agent builders.
  - GAP-03, quotas, once agents built by employees go into production.
  - A readiness item outside the gap register: Agent Studio's App Builder needed two security fixes (2026-07-20 and 2026-11-30), and the later one requires apps to be regenerated (FACT, H) [6].
- **How it monetizes.**
  - Seat revenue across editions.
  - Model consumption beyond pooled seat credits.
  - Agent Platform and BigQuery consumption from agents published into Gemini Enterprise.
  - Workspace retention.
  - [INPUT: paid Gemini Enterprise seats, realized price per seat, consumption per seat, and attach rate in AWS-primary accounts that run Workspace.]
- **What would invalidate the thesis.**
  - Quick Docs, Sheets and Slides reach GA with published prices and named seat wins inside Workspace accounts by 2027-12-31.
  - Gemini Enterprise paid seats or consumption per seat stay flat for two consecutive quarters through Q2 2027. [INPUT]
  - Workspace AI attach stalls after the price rises, read at Q2 2027. [INPUT]
  - W3's break-even moves against Google once list prices are published. W3 breaks even at 11.2 agent-hours per user with an unverified Plus price.
- **What Google should stop doing to fund it.**
  - Stop renaming top-level products. Freeze Gemini Enterprise and Notebook names through 2027.
  - Stop letting the Code Assist entitlement lapse without a named Antigravity entitlement in the same editions. [INPUT: current edition contents]
  - Stop counting Android, Chrome or YouTube as enterprise AI channels (05-G). Move that planning effort to partner-led Gemini Enterprise deployments.
- **Key trade-off and risk.**
  - **Trade-off.** Cloud AI growth becomes tied to Workspace renewal cycles and bundle pricing. Keeping Claude selectable grows a rival model's share on Google's own surface.
  - **Risk.** Microsoft 365, not AWS, is the main competitor in many accounts, and this bet does little there. At list prices, Quick may undercut Gemini Enterprise in Microsoft 365 estates (W3, L).

## BET-2. Intelligence without migration

**The bet.** Gemini agents reach data and applications where they already live, on AWS, Azure, Salesforce and SAP. Data is queried through BigQuery cross-cloud connections, and agents are governed through Agent Gateway, including agents running on EKS and AKS. Data stays where it is, and Google supplies the model, the runtime and the context layer. This combines C6 (data activation), C11 (inference inside rival estates) and A3 (cross-cloud governance).

- **Why now.**
  - BigQuery cross-cloud connections to AWS, Azure and Salesforce Data 360 went GA on 2026-11-25. Google describes them as available "from all BigQuery regions with more feature availability than … BigQuery Omni" (FACT, H) [14].
  - AWS launched its counter in the same week. AWS Context, a free context graph, went GA on 2026-12-01 [15]. Security Hub now reaches into Google Cloud [33]. Bedrock Gateway routes to external models (gated preview), and AWS has described support for models on other clouds without a date [25].
  - The race for the context layer over enterprise data started this week.
- **Why Google.**
  - Google is the only one of the two that can be the destination for the intelligence. AWS has no frontier model of its own; Ergo ranks 18th [3].
  - Google's data activation path keeps embeddings and indexes in BigQuery tables, with no separate vector store or sync job (FACT, H for the design) [14].
  - Agent Gateway cross-cloud governs agents on EKS, AKS, OpenShift and bare metal, including MCP and A2A traffic (Limited Preview) [6].
- **Why AWS would find it hard to replicate.**
  - Federation into a rival's warehouse is technically easy. It is commercially awkward for the largest cloud, because it invites data and agents out (03). AWS federates with Snowflake and Databricks, not with Google or Azure (FACT, M; 03).
  - AWS's answer is to keep data on AWS by making the context layer free [15]. That defends storage. It does not supply a frontier model of AWS's own.
- **Structural advantage exploited.**
  - 05-B (Partly supported, M): abstraction moves value toward the intelligence layer. In variant (iii), Google captures about $88–93 of each $100 of agentic spend while AWS keeps $7–12 of storage and query spend (ESTIMATE, L).
  - 05-E (Partly supported at the data layer, M): Google's in-warehouse design needs fewer services, copies and governance planes.
  - 05-F (Partly supported, M): inference is network-light, so the binding forces are procurement, identity and audit. This bet attacks those directly.
  - 05-A (Partly supported, M): data-to-model integration.
- **Capability to fix first.**
  - GAP-03, quotas. Agent Runtime defaults to 90 queries per minute per project and region, which is low for production [8]. Standard pay-as-you-go headroom for Pro-class models starts at 500K tokens per minute [49].
  - Readiness items that are not in the gap register: `CREATE AI INDEX` and `AI.SEARCH` are in preview (since 2026-11-19) [14], the cross-cloud Agent Gateway is in Limited Preview [6], and cross-cloud query pricing was not captured (12). Actions PE-07 and CM-06 cover them.
  - GAP-15, deterministic policy enforcement, which regulated buyers ask for before agents touch systems of record.
  - GAP-07 when the customer's chosen model is Claude.
  - GAP-16, framework adoption: an ADK template that deploys to Agent Runtime in one step.
- **How it monetizes.**
  - Tokens, Agent Runtime hours and BigQuery compute and queries.
  - Storage revenue stays with the host cloud. That is the price of entry.
  - W8's mirror case shows the economics reverse when the estate sits in BigQuery: then AWS costs 1.29x (ESTIMATE, M).
  - [INPUT: BigQuery cross-cloud query volume and Agent Platform consumption attached to it.]
- **What would invalidate the thesis.**
  - AWS Context reaches APAC Regions and its Snowflake and Databricks connectors reach GA in 2027, and customers with data on AWS choose it for agents. The ledger's re-check date for Context Regions is 2027-03-31.
  - BigQuery `AI.SEARCH` is still in preview on 2027-06-30 (05-E lists staying in preview through 2027 as a signal against).
  - After pricing changes, pilot cost per accepted answer is not within 1.09x of AWS on AWS-resident estates by 2027-06-30. W8's Option A reaches 1.09x. [INPUT: pilot data]
  - AWS ships query federation into BigQuery or Azure, which would remove the asymmetry.
- **What Google should stop doing to fund it.**
  - Stop adding features, beyond maintenance, to five overlapping retrieval products: RAG Engine, Agent Search, Vector Search, BigQuery vector search and AlloyDB AI (05-E). Name BigQuery the default agent data path, while honoring existing lifecycle commitments.
  - Stop "fewer services" claims at the agent layer. The evidence does not support them (05-E).
- **Key trade-off and risk.**
  - **Trade-off.** Google leaves storage revenue with AWS and invests engineering in governing workloads on a rival cloud.
  - **Risk.** W8: when the estate is already on AWS, AWS is cheaper at list and faster to production. Google costs 1.29x and takes about 16 weeks against AWS's 8 if it replicates the data, or 1.09x and about 11 weeks if it queries in place (ESTIMATE, M). The bet wins first in multicloud estates, where no single cloud's native path covers all the data. It wins in AWS-only estates only if pricing closes the gap.

## BET-3. TPU beyond Google Cloud

**The bet.** Sell TPU systems and capacity beyond Google Cloud's own regions: into labs, large AI buyers and third-party facilities, and into customers' own data centers. The aim is to make TPU the main alternative to NVIDIA outside any single cloud. This moves the silicon contest from "who owns the most data center capacity", where AWS is strong, to "whose silicon platform others build on".

- **Why now.**
  - On the Q3 call Google said "TPU systems are now being placed in customers' own data centres and in third-party facilities", and named partnerships with Oracle and Crux AI (GOOGLE-CLAIM, H that it was said) [30].
  - Meta is reported to be nearing about 375 MW of TPU leases from Crux AI, plus a similar Google Cloud deal; neither was signed (INDEPENDENT, L–M) [50].
  - AWS plans to "begin external sales of Trainium by the end of 2027" (AWS-CLAIM, M) [31]. Google's window is about 12 months.
- **Why Google.**
  - The scale-up domain is rated Structurally ahead: Ironwood pods of 9,216 chips are GA, against 144-chip Trn3 UltraServers (FACT, H) [43][44].
  - The software path is mature: JAX is native, and vLLM and SGLang run on TPU. It is also in transition, with PyTorch/XLA replaced by TorchTPU (03).
  - Anthropic has contracted up to 1M TPUs, more than 1 GW in 2026, and about 3.5 GW more through Broadcom from 2027 (FACT, H) [51][45][52].
  - On list price per peak FP8 petaflop-hour, Ironwood on a 3-year commitment costs $1.17, against $1.77 for a Trn3 Capacity Block (ESTIMATE, M; peak, not delivered, performance) [53][54].
- **Why AWS would find it hard to replicate.**
  - AWS's margin engine is owned capacity: it claims "about 3,500 basis points" better operating margins than on rented capacity (AWS-CLAIM) [31]. Selling silicon to others cannibalizes that model.
  - Trainium2 is rated LIMITED-AVAILABILITY and Trainium3 is "nearly fully subscribed" (AWS-CLAIM) [55]. TorchNeuron is still Beta (03).
  - Trainium4 is designed for a scale-up domain of more than 1,000 chips (AWS-CLAIM). On AWS's figures that would cut Google's scale-up ratio from 64x to about 8x (ESTIMATE; 03). It is a roadmap item, not a shipping product.
- **Structural advantage exploited.**
  - 05-D (Partly supported, M): co-design is durable for Google's training loop, and Google is ahead on pod scale and developer access.
  - 05-C (Partly supported, M): being Anthropic's supplier is a hedge, because Google earns on Claude's growth whoever wins the model race.
  - In W7A, Trainium's decisive economics are against GPUs, not against TPUs at list price (ESTIMATE, M).
- **Capability to fix first.**
  - GAP-09, TPU 8 GA on the promised date. TPU 8t and 8i were due "later this year" and are not on the price sheet with 26 days left [56][53]. A second slip in a row undercuts the delivery argument in exactly these deals.
  - GAP-19, anchor-lab committed capacity: sign a second anchor.
  - GAP-03, capacity. External sales compete with Cloud quotas, so EX-01 must set the split.
  - GAP-20, custom accelerators in APAC.
  - Publish verifiable numbers: Ironwood MLPerf results and cost per token (PE-11).
- **How it monetizes.**
  - TPU system sales, leases and managed capacity in partner facilities.
  - Software and support.
  - Capacity rented to labs on Google Cloud.
  - [INPUT: TPU system revenue, gross margin against cloud rental, and the 2027 allocation between external sales and Google Cloud.]
- **What would invalidate the thesis.**
  - Meta or another second anchor is unsigned by 2027-03-31.
  - TPU 8t and 8i are not on the public price sheet by 2027-03-31.
  - AWS names an external Trainium customer before end-2027, earlier than planned.
  - An independent benchmark without vendor support shows Trainium3 or Trainium4 below TPU on cost per token at a matched model during 2027.
  - Anthropic moves incremental capacity away from TPU as the Broadcom ramp begins in 2027.
- **What Google should stop doing to fund it.**
  - Stop making undated silicon announcements. TPU 8tx and 8i Max were announced on 2026-11-09 without dates (FACT, M) [57].
  - Stop holding TPU capacity for parallel short-lived model versions. Gemini 3.6, 3.7 and 3.8 Flash run side by side, and 3.6 and 3.7 retire after 5–6 months [58].
- **Key trade-off and risk.**
  - **Trade-off.** Google arms rivals, Anthropic and possibly Meta, with its best silicon, and diverts capacity from Cloud customers and Gemini. Anchor deals carry lower margins than cloud rental (HYPOTHESIS, M) and concentrate customer risk.
  - **Risk.** AWS's external Trainium sales and NVIDIA's next generation may compress the window. FP4 GPUs still win at most operating points in independent inference tests [59].

## BET-4. Sovereign and on-premises frontier AI

**The bet.** Win regulated, defense and sovereign buyers who need a frontier model inside their own walls or a partner-operated sovereign cloud. Google offers this today with its own weights. AWS has announced it with someone else's.

- **Why now.**
  - On 2026-12-02 AWS announced Claude, and stated OpenAI models, on premises through AI Factories, with "now delivers" wording. It has no price, SLA or country list. iTWire reports a 3–6 month lead time and calls OpenAI on premises an intention (FACT for the announcement; INDEPENDENT, M) [27][28].
  - Regulated buyers are choosing now. MUFG named AWS "one of its primary AI providers" (AWS-CLAIM, H) [19].
  - The capability matrix expects AWS to close the gap by mid-2027 if AI Factories meets its lead time (03).
- **Why Google.**
  - Gemini on Google Distributed Cloud air-gapped has been GA since 2025-08-28 and is accredited to DoD IL6. Named early users include GovTech Singapore, HTX, CSIT and KDDI (FACT, H) [26].
  - Google Cloud Dedicated (partner-operated, for example S3NS) is designed to run up to 12 months disconnected (GOOGLE-CLAIM that it is offered) [60].
  - The ledger records that Google delivered Gemini on Google Distributed Cloud ahead of its stated date (PD-G-020).
  - KDDI offers Gemini on Google Distributed Cloud from its Osaka-Sakai data center as a trial (OTHER-CLAIM, M) [61].
- **Why AWS would find it hard to replicate.**
  - AWS's roadmap control at the model layer is "None" (05-C). To ship frontier AI on premises, AWS needs Anthropic and OpenAI to place model weights in customers' buildings and to keep them updated there.
  - Google needs only its own decision.
  - AWS can close the delivery gap. It cannot remove its dependence on the labs' consent.
- **Structural advantage exploited.**
  - 05-C (Partly supported, M): AWS has no roadmap control over the model; Google has full control over Gemini.
  - 05-D: Gemini runs on Google infrastructure, including Google Distributed Cloud.
  - The opposing force is 05-F (Partly supported; durable in the public sector). AWS's incumbency means this bet targets the AI layer, not infrastructure migration.
- **Capability to fix first.**
  - GAP-10, in-country availability of the newest models. Gemini 4 Neon and Hydrogen process only in the US and EU multi-regions; elsewhere, in-region processing needs Single Zone Provisioned Throughput (FACT, H) [62][63].
  - GAP-13, Japan and APAC public sector, through partners.
  - GAP-05, lifecycle. On-premises buyers need long support windows, which Google's 12–16-month model retirements do not offer.
  - GAP-15, deterministic policy enforcement.
  - Pricing: publish Google Distributed Cloud Gemini price ranges and lead times (CM-03).
- **How it monetizes.**
  - Hardware and software subscriptions for Google Distributed Cloud.
  - Gemini licensing on premises.
  - Revenue shared with partners such as KDDI and S3NS.
  - [INPUT: Google Distributed Cloud AI revenue, pipeline by country, and current lead times that can be cited publicly.]
- **What would invalidate the thesis.**
  - AI Factories with Claude names a production customer, a price or a country list by 2027-06-30, the ledger's re-check date. That would close the window.
  - No new named Gemini-on-Google-Distributed-Cloud production customer, and no published price or lead time, by 2027-06-30.
  - Deal reviews show regulated buyers choosing Claude on premises over Gemini on model grounds. [INPUT: win/loss]
- **What Google should stop doing to fund it.**
  - Stop pursuing municipal infrastructure migration in Japan's Government Cloud. AWS has 1,564 municipalities to Google's 8 (INDEPENDENT, H) [64]. Redirect that effort to the AI layer, through partners.
  - Stop pricing Google Distributed Cloud AI bespoke for each deal. Publish ranges.
- **Key trade-off and risk.**
  - **Trade-off.** The business is hardware-heavy and lumpy, and margins are shared with partners. Published prices anchor every sovereign negotiation.
  - **Risk.** Once AI Factories delivers, buyers who prefer Claude may choose AWS (OTHER-CLAIM) [29]. In Japan, W6 shows AWS winning on fit whenever a frontier model must be processed in-country (ESTIMATE, M).

## BET-5. Real-time voice and multimodal agents

**The bet.** Make Gemini's speech and multimodal models the default intelligence inside customer-service and consumer voice agents. Sell them through contact-center and telephony partners and directly through the API, not by replacing Amazon Connect as a platform. Price some deployments per contained contact.

- **Why now.**
  - Gemini 4 Live launched on about 2026-12-02. It ranks #4 on Artificial Analysis's speech-to-speech index (84.7) and has the lowest time to first audio among the top 15 (0.39 s) (INDEPENDENT, M) [17].
  - Amazon Connect added agentic capabilities on 2026-11-30 [65].
  - The lead is open to closure. GPT-Live-1 Astra scores 83.3 (#5) [17], and OpenAI's models reach Bedrock through the AWS partnership [40].
- **Why Google.**
  - Google owns a speech model at the frontier. Amazon's Nova 2 Sonic is unranked on that index because it has no full-duplex results (INDEPENDENT, M) [17].
  - Google also has a GA generative media line, while AWS's first-party image and video models have reached end of life (FACT, H) [4].
  - Real-time speech list prices are identical on both clouds: Nova 2 Sonic and Gemini 3.8 Live both charge $3 input and $12 output per 1M audio tokens (FACT, H) [4][66]. Quality and latency therefore decide.
- **Why AWS would find it hard to replicate.**
  - AWS has no first-party speech model in the top tier, so it depends on a third party to close the gap.
  - It can close the model gap in one release, which is why defensibility is only M.
  - It cannot copy Google's latency co-design on its own model, and it would be distributing a rival lab's model.
- **Structural advantage exploited.**
  - 05-C (Partly supported, M): win on Gemini's measured strengths, which are latency, speech and Flash-tier price-performance.
  - 05-A (Partly supported, M): the model-to-silicon loop shows up in first-party latency.
  - 05-F: voice is a partial reset. Google leads on the speech model and AWS on contact-center deployments.
- **Capability to fix first.**
  - GAP-06. Gemini 4 Live is on the Gemini API only, not on Agent Platform [18]. Enterprise customers need GA terms, an SLA and regional endpoints.
  - GAP-03, quotas for concurrent sessions. Agent Runtime's defaults need raising for consumer-scale traffic (W5).
  - GAP-04. Gemini 3.8 Flash TTS preview prices double on 2027-01-01 (FACT, H) [67].
  - A readiness item: [INPUT: GA status, price and reference customers for Gemini Enterprise for Customer Experience]. W4 shows Google's unverified contact-center price moving its platform cost between 0.62x and 1.33x of AWS's.
- **How it monetizes.**
  - Audio and text tokens.
  - Contact-center platform charges where Google sells them.
  - Outcome-priced pilots that charge per contained contact (CM-07). This tests C10 where Google owns the model risk.
  - [INPUT: contact-center AI revenue and containment rates in current deployments.]
- **What would invalidate the thesis.**
  - An OpenAI or other top-five speech model reaches GA on Bedrock in 2027.
  - Gemini 4 Live is not on Agent Platform with GA terms by 2027-03-31.
  - By 2027-06-30, containment pilots measured on both platforms show no advantage over Connect-based stacks. [INPUT]
  - Gemini drops out of the speech-to-speech top five for a quarter.
- **What Google should stop doing to fund it.**
  - Stop launching Live models on the consumer API first.
  - Stop the 2027-01-01 TTS preview price doubling for design partners.
  - Stop investing in replacing Connect as a platform in accounts where it is the incumbent (see Deliberately concede in `09`).
- **Key trade-off and risk.**
  - **Trade-off.** Selling through partners gives up platform margin and some customer control. Outcome pricing puts model-quality risk on Google.
  - **Risk.** W4 is a draw on cost (L), so containment decides. If containment does not differ measurably, the bet falls back to price.

## BET-6. Cost per successful task as the price basis, funded by co-design

**The bet.** Use the DeepMind, TPU and Gemini loop to put Gemini's high-volume models on the cost-per-task frontier and keep them there with stable prices. The contest for agent fleets moves from list price per token to cost per completed task. Only a vendor that owns both the model and the silicon can set that price on a frontier-class model.

- **Why now.**
  - The next price-setting moment is fixed. Gemini 3.6–3.8 Flash doubles on 2027-01-01, and Gemini 4 cache writes are billed from 2027-01-12 (FACT, H) [4].
  - AWS launched Ergo at $1 input and $3 output per 1M tokens. AWS claims Trainium3 delivers more than 2x the tokens per dollar of GB300 (AWS-CLAIM), and SemiAnalysis, working with AWS engineers, found Trainium3 cheaper per token at TCO across most of the curve (INDEPENDENT, M) [68].
  - Google says TPU 8i delivers "80% better perf/$" for inference (GOOGLE-CLAIM) [56]. If that holds at GA, it is the lever.
- **Why Google.**
  - Google sets Gemini's price and owns the chip it runs on.
  - Gemini 4 Argon and Hydrogen have the shortest first-answer-token times among the top-10 models on Artificial Analysis (INDEPENDENT, M) [3].
  - Google's remaining API spend already sits in the Flash tier (INDEPENDENT, M) [2].
- **Why AWS would find it hard to replicate.**
  - AWS cannot set the price of Claude or GPT; their labs do.
  - Its own model, Ergo, scores 38 and is verbose: $1.67 per index task against $0.41 for Claude Haiku 5.5 at a similar score (INDEPENDENT, H) [39][3].
  - AWS can pass Trainium savings into compute prices and into Ergo, not into a frontier-class model's price.
- **Structural advantage exploited.**
  - 05-D (Partly supported, M; durable for the training loop). The analysis notes that "the loop's benefit is not yet visible in Gemini prices". This bet makes it visible.
  - 05-B: Google captures the most only where Gemini is the intelligence layer.
- **Capability to fix first.**
  - GAP-08, cost per task against GPT-6.2 Astra. Neon reaches Astra's score at $6.44 per task against $4.00, because it uses more tokens [3].
  - GAP-04, price predictability. A cost-per-task promise is worthless if list prices double after launch.
  - GAP-09, TPU 8i GA.
  - GAP-03, capacity.
  - GAP-01, agentic quality, so that cheap tasks are also successful tasks.
- **How it monetizes.**
  - Volume growth in the token pool where Google already competes.
  - Higher TPU fleet utilization.
  - Price-stability commitments that win multi-year agent-fleet contracts.
  - [INPUT: serving cost per 1M tokens for Gemini 4 Hydrogen and Flash on Ironwood and on TPU 8i.]
- **What would invalidate the thesis.**
  - No Gemini model is on Artificial Analysis's cost-per-task frontier by 2027-09-30, after TPU 8i GA.
  - Gemini list prices rise again during 2027.
  - An independent study shows Gemini on TPU no cheaper per successful task than Claude Haiku-class models or an Ergo successor on Trainium.
- **What Google should stop doing to fund it.**
  - Stop introductory-then-double pricing. Carbon and Argon launched at $2/$10 and doubled to $4/$20 [4]. The promotional credit-back budget funds stable prices instead.
  - Stop shipping verbose default reasoning budgets.
  - Stop keeping Pro-class previews open for 9 months or more: Gemini 3.1 Pro has been in preview since 2026-02-19 [58].
- **Key trade-off and risk.**
  - **Trade-off.** Revenue per token falls, and capacity is committed to volume at lower prices while Google says it is "supply constrained" [30].
  - **Risk.** The price floor may be set by Claude Haiku-class models, which Google also hosts, and by Chinese open-weight models, which take 89% of enterprise open-source spend (INDEPENDENT, M) [2]. Neither is AWS.

## 4. Sequencing and dependencies

### Which bets depend on which gap fixes

"Prerequisite" means the bet cannot scale until the fix lands. "Accelerant" means the fix improves the bet's odds or economics. "Conflict" means the fix and the bet compete for the same resource.

| Gap fix | Action and priority in `09` | BET-1 | BET-2 | BET-3 | BET-4 | BET-5 | BET-6 |
|---|---|---|---|---|---|---|---|
| GAP-01 Agentic and coding model quality | EX-02 (P0) | Accelerant | Accelerant | — | Accelerant | — | Prerequisite |
| GAP-03 Capacity and quota headroom | PE-01 and EX-01 (P0); PE-06 (P1) | Accelerant | Prerequisite | Conflict | Accelerant | Prerequisite | Prerequisite |
| GAP-04 Price predictability | CM-01 (P0); PE-10 (P1) | Prerequisite | Accelerant | — | — | Accelerant | Prerequisite |
| GAP-05 Model and product churn | PE-09 and EX-06 (P1) | Prerequisite | Accelerant | — | Prerequisite | — | Accelerant |
| GAP-06 Frontier models gated or in preview | PE-02 (P0) | Accelerant | Accelerant | — | Accelerant | Prerequisite | Accelerant |
| GAP-07 Claude cost per task on Agent Platform | PE-03 (P0) | Accelerant | Accelerant | — | — | — | — |
| GAP-08 Cost per task against GPT-6.2 Astra | EX-02 (P0) | — | — | — | — | — | Prerequisite |
| GAP-09 TPU 8 GA on the promised date | EX-03 (P1, decide by 2026-12-31) | — | — | Prerequisite | — | — | Prerequisite |
| GAP-10 Newest-model in-country availability in APAC | PE-04 (P0, Japan); PE-05 (P1) | — | Accelerant | — | Prerequisite | — | — |
| GAP-13 Japan and APAC public sector | EC-02 (P1) | — | — | — | Accelerant | — | — |
| GAP-15 Deterministic policy enforcement | PE-08 (P1) | Accelerant | Accelerant | — | Accelerant | — | — |
| GAP-16 Agent framework adoption | PE-12 (P1) | — | Accelerant | — | — | — | — |
| GAP-19 Anchor-lab committed capacity | EC-06 (P1) | — | — | Prerequisite | — | — | — |
| GAP-20 Custom accelerators in APAC | PE-13 (P2) | — | — | Accelerant | Accelerant | — | — |
| Readiness: AI.SEARCH and cross-cloud gateway to GA; cross-cloud pricing | PE-07 and CM-06 (P1) | — | Prerequisite | — | — | — | — |
| Readiness: contact-center product status and price | GT-06 (P1) with [INPUT] | — | — | — | — | Prerequisite | — |

### Critical path

```
Decision or fix (owner action)            Unlocks
EX-01 capacity allocation for 2027 -----> PE-01 quotas, BET-3 floor, BET-6 volume
CM-01 price predictability (by 01-01) --> BET-1 renewals, BET-6 credibility
PE-02 enterprise-ready frontier --------> BET-5 (Live on Agent Platform), BET-1, BET-2
PE-03 Claude cost per task -------------> defends BET-1 and BET-2 deals that pick Claude
PE-04 Gemini 4 processed in Japan ------> BET-4 in Japan
EX-02 agentic quality and efficiency ---> BET-6, then BET-1 and BET-2 margins
EX-03 TPU 8 date (by 12-31) ------------> BET-3, BET-6
PE-07 and CM-06 cross-cloud readiness --> BET-2 at scale
```

### Sequence

| Window | Fixes | Bets |
|---|---|---|
| Now to 2027-01-04 (30 days) | EX-03 TPU 8 decision by 2026-12-31. CM-01 pricing decision before 2027-01-01. EX-01 capacity allocation. Baselines for every P0 metric | BET-1 and BET-4 packaging and price publication start (CM-04, CM-03). No bet scales yet |
| 2027-01-05 to 2027-03-05 (days 31–90) | PE-01, PE-02, PE-03 and PE-04 go live. EX-02 targets set | BET-1 go-to-market play (GT-01). BET-4 KDDI path to GA (EC-02). BET-2 design-partner pilots (GT-02). BET-5 design partners once Live reaches Agent Platform |
| 2027 Q2–Q3 | PE-07 and CM-06 cross-cloud readiness. PE-09 lifecycle policy in contracts. TPU 8 at scale | BET-2 scales. BET-3 scales with TPU 8 and a second anchor. BET-5 outcome-priced pilots report |
| 2027 H2 onward | TPU 8i capacity. Token-efficiency gains appear on independent indices | BET-6. Re-test C4 (SDLC) against its trigger |

### Conflicts between bets

- **BET-3 against BET-6 and PE-01.** All three need TPU capacity in 2027. Without an explicit allocation (EX-01), the most recent large deal will set the split by default.
- **BET-1 and BET-2 against Gemini's own share.** Claude is selectable in Gemini Enterprise, and PE-03 makes Claude cheaper per task on Agent Platform. Both keep workloads on Google Cloud. Both also dilute the Gemini-first economics that BET-6 depends on.
- **BET-4 in Japan against the global pool.** In-country capacity in Tokyo and Osaka leaves the global pool and lowers utilization.

## 5. Bets considered and rejected

| Candidate | Why rejected or deferred | What Google does instead | What would reopen it |
|---|---|---|---|
| C4 Capture the SDLC through Google's own models and coding harnesses | The competitors are the labs. They take 70% of $34.0B of coding-app spend (INDEPENDENT, M) [2], and Claude Code reaches 65.5% of AI coding-tool users [10]. Gemini trails on independent agent indices (GAP-01). Google has just forced users off Code Assist and the Gemini CLI [11] | Keep Antigravity as a multi-model harness that includes Claude [9]. Govern Claude Code and Codex sessions through Agent Gateway and Model Armor (PE-12). Pursue the model fix (EX-02) | Gemini leads the Arena Agent Index and the Artificial Analysis index for two consecutive quarters. Google claims Neon is #1 on the AA Coding Agent Index (58.6) (GOOGLE-CLAIM, 2026-11-18) [69]; independent confirmation would count. Or [INPUT: Antigravity weekly active developers] grows while lab-tool share falls |
| C7 Startup acquisition through VCs and developers | A transient segment (05-F). Credits are easy to copy. Google's W1 advantage rests on Claude batch, which AWS can add at any time. Quotas and price changes work against Google today | A P1 program (GT-05): price locks and quota floors for startup-program members, "same Claude, half price in batch", and a clean path from AI Studio into Agent Platform billing | The P0 quota and price fixes land, and [INPUT: startup cohort retention onto paid Agent Platform] rises above baseline |
| C3 Agent execution as a revenue bet | The agent layer is at parity (05-E). The runtime and governance layer is about 5% of an agentic bill (05-B). AgentCore has been GA longer and in more Regions [7] | Use Google's metering edges inside BET-2 and BET-5. Raise Agent Runtime quotas (PE-06) | The runtime and harness share of agentic spend rises materially, or lab-run harnesses become the default path on Bedrock |
| C9 Personal agents interacting with enterprise agents | An early market. Consumer assets do not move Cloud AI deals today (05-G). Mariner shut (PD-G-013). AP2 is pre-1.0 [22]. Amazon's consumer businesses were not assessed | P2 option: a managed AP2 option with payment partners (PE-14). Keep A2A and AP2 moving in standards bodies | AP2 reaches 1.0, and measurable agent-commerce volume appears on either cloud |
| C10 Outcome-based pricing as a standalone bet | No product advantage of its own. Easy to copy. Google's price credibility must be repaired first (GAP-04) | A pilot inside BET-5 (CM-07) | Pilot containment and margin results at 2027-06-30 |
| C1 Own the intelligence layer | An objective, not a bet. The rivals at this layer are the labs | Expressed through BET-1, BET-2, BET-5 and BET-6 | — |
| A4 Out-host Bedrock on Claude | Not defensible: Anthropic sets the price, and AWS can add batch at any time | A defensive P0 fix (PE-03), because Claude is the largest pool of spend Google can sell | — |
| A5 Generative media as a standalone bet | An availability lead without a measured quality lead. AWS can close it with third-party models within a quarter | Folded into BET-5 | Independent quality evidence for Veo, Imagen or Lyria against third-party models on Bedrock |
| A6 Match AWS's forward-deployed engineering program | Copies AWS. People-heavy and low-margin | GSI "Client Zero" programs (EC-03) | — |
| A7 Large open-weight model | Low demand evidence. Ergo's uptake is limited by verbosity and structured-output errors (INDEPENDENT, M) [39] | Deliberately concede (GAP-23). Host third-party open models at lower prices | A sovereign buyer segment that demonstrably requires a US 1T-class open-weight model |
| A8 OpenAI's proprietary models | Contractual exclusivity [40] | Deliberately concede (GAP-12). Govern multi-model traffic through the cross-cloud gateway | A change in OpenAI's distribution terms |
| A9 Physical AI and robotics | No enterprise revenue pool evidenced | P2 watch | Named enterprise robotics deployments on Gemini Robotics |

**What this document deliberately does not recommend.** It does not recommend copying AWS's launches. That rules out:

- a Bedrock-style catalog of both leading labs, which Google cannot assemble;
- an Ergo-style open-weight showcase;
- a Google-run payments service matching AgentCore payments;
- a $1B forward-deployed engineering program;
- a new office suite, which Google already has.

Where a gap must close for regulated deals, such as deterministic policy enforcement (GAP-15), it is treated as a fix in `09`, not as a bet.

## Sources

1. LMArena text results (Pydantic AI Model Registry) — Pydantic, 2026-12-04. https://pydantic.dev/models/benchmarks/lmarena/
2. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
3. LLM Leaderboard (Intelligence Index v5.0.2) — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
4. Agent Platform pricing: Gemini and Google models — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
5. Gemini Enterprise Agent Platform pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
6. Gemini Enterprise Agent Platform release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
7. Amazon Bedrock AgentCore is now generally available — AWS What's New, 2025-10-13. https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available
8. Agent quotas — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas
9. Google Antigravity — Pricing — Google, 2026-12-05 (accessed). https://antigravity.google/pricing
10. Stack Overflow 2026 survey: the AI coding agents devs use — Agentic Weekly, 2026-11-09. https://www.agenticweeklyhq.com/posts/stack-overflow-2026-survey-ai-coding-agents-what-developers-use
11. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
12. Quick Docs (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-docs-preview/
13. Gemini Enterprise release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
14. BigQuery release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
15. AWS Context is now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/
16. Google for Startups Cloud Program — AI — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/startup/ai
17. Speech to Speech leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/speech-to-speech
18. Google models (Agent Platform) — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models
19. MUFG works with AWS to drive transformation toward an AI-native financial group — AWS press release, 2026-12-01. https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption
20. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
21. A2A Protocol — Linux Foundation, 2026-12-05 (accessed). https://a2a-protocol.org/latest/
22. Agent Payments Protocol — AP2, 2026-12-05 (accessed). https://ap2-protocol.org/
23. AgentCore payments supports agentic e-commerce — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/
24. AWS Price List API, offer AWSDataTransfer — AWS, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/region_index.json
25. Amazon Bedrock Gateway and smart routing are now available in gated preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
26. Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
27. AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
28. AWS re:Invent 2026 day 3: Claude goes on-premises, Aurora learns to branch, and Swami Sivasubramanian says agents are built on data — iTWire, 2026-12-03. https://itwire.com/business-it-news/data/aws-re-invent-2026-day-3-claude-goes-on-premises-aurora-learns-to-branch-and-swami-sivasubramanian-says-agents-are-built-on-data
29. AWS will let you run Claude on-prem so you don't have to trust Anthropic with your data — The Register, 2026-12-02. https://www.theregister.com/ai-and-ml/2026/12/02/aws-will-let-you-run-claude-on-prem-so-you-dont-have-to-trust-anthropic-with-your-data/5314063
30. Alphabet 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
31. Amazon Q3 Earnings Call Full Transcript (AI-assisted translation) — iTiger, 2026-10-29. https://www.itiger.com/news/1163291845
32. Google completes acquisition of Wiz — Google Cloud blog, 2026-03-11. https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz
33. AWS Security Hub extends unified security management to Google Cloud Platform — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/security-hub-gcp/
34. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
35. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
36. Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/
37. AWS Forward Deployed Engineering Competency for Services Partners — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/fde-competency-services-partners/
38. Tech Mahindra and Google Cloud Expand Strategic Partnership to Scale Agentic AI Across Global Enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
39. Amazon Ergo — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
40. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
41. Gemini Developer API pricing — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/pricing
42. Cloud Infrastructure Services Market, Q3 2026 Update — Synergy Research / TechInsights, 2026-10-30. https://techinsights.com/blog/global-cloud-market-q3-2026-growth
43. TPU7x (Ironwood) — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/tpu7x
44. Amazon EC2 Trn3 UltraServers — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/instance-types/trn3/
45. Anthropic expands Google and Broadcom compute partnership — Anthropic, 2026-04-06. https://www.anthropic.com/news/google-broadcom-partnership-compute
46. Gemini Enterprise editions — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/enterprise/docs/editions
47. Welcome to Gemini at Work 2026: Introducing the Gemini agent — Google Cloud blog, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
48. Google Workspace price increase 2025 — 9to5Google, 2025-01-15. https://9to5google.com/2025/01/15/google-workspace-price-increase-2025/
49. Standard PayGo — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
50. Google TPU Lease: Meta Nears Deal for 75% of Blackstone-Backed Crux AI Capacity — Tech Times (citing Bloomberg), 2026-12-03. https://www.techtimes.com/articles/332116/20261203/google-tpu-lease-meta-nears-deal-75-blackstone-backed-crux-ai-capacity-not-yet-online.htm
51. Expanding our use of Google Cloud TPUs and services — Anthropic, 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
52. Broadcom Inc. Form 8-K — SEC EDGAR, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
53. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
54. Amazon EC2 Capacity Blocks for ML pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/capacityblocks/pricing/
55. Amazon (AMZN) Q1 2026 Earnings Call Transcript — The Motley Fool, 2026-04-29. https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/
56. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
57. Google Marks First 4-TPU Year with 8tx and 8i Max — TrendForce, 2026-11-10. https://www.trendforce.com/news/2026/11/10/news-google-marks-first-ever-4-tpu-year-with-8tx-and-8i-max-as-8i-max-doubles-hbm-bandwidth-to-tackle-memory-wall/
58. Model versions and lifecycle — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
59. The Iron(wood) Throne: Google's TPU Stakes Its Claim on Inference — SemiAnalysis, 2026-11-05. https://newsletter.semianalysis.com/p/tpu-strikes-the-king
60. Sovereign cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/sovereign-cloud
61. KDDI news release (Gemini on Google Distributed Cloud trial) — KDDI, 2026. https://newsroom.kddi.com/english/news/detail/kddi_nr-1103_4634.html
62. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
63. Data residency — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
64. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
65. Amazon Connect Customer new agentic AI capabilities — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/amazon-connect-new-agentic-ai-capabilities
66. Amazon Bedrock pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/bedrock/pricing/
67. Text-to-Speech pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/text-to-speech/pricing
68. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
69. Introducing Gemini 4 Neon — Google, 2026-11-18 (updated 2026-11-23). https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
