# Path dependency: structural advantages and constraints for both companies

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Definition and method

**Definition.** A path dependency is an advantage or a constraint that comes from earlier choices and cannot be reversed cheaply within a three-to-five-year horizon. The choices that matter here are architecture, installed base, organization, revenue model, ecosystem relationships and customer expectations. A product gap that one release can close is not a path dependency. The test is reversibility: what would it cost, in money, time or forgone revenue, to undo the choice?

**Method.**

- We test the eight hypotheses (A–H) in the study mandate. Each uses the same structure: the hypothesis as stated; evidence for and against; analysis; verdict; what it means for Google; and what evidence would change the verdict.
- Verdicts: Supported, Partly supported, Not supported or Insufficient evidence, each with confidence H, M or L. "Supported" means the evidence supports the hypothesis as framed. It does not mean the outcome is good or bad for Google.
- Durability: Durable (more than 3 years), Medium (1–3 years) or Transient (under 1 year).
- Symmetry: every test applied to AWS is applied to Google. Missing adoption data is not read as failure. An AWS GA capability is never treated as equivalent to a Google roadmap item, or the reverse.
- Evidence comes only from this study's research briefs. Estimates show their method. Where Google-internal data is needed, we write [INPUT: ...].
- Recommendation-like statements name their trade-off and use the study's gap-response scale (Build, Buy, Partner, Improve distribution, Deliberately concede).

## Bottom line

- **AWS's strongest structural advantages** are owned capacity and Trainium economics, an installed base in regulated and public-sector accounts, control of procurement, and neutrality across the two labs that take most enterprise model spend.
- **Google's strongest structural advantages** are the closed loop from DeepMind to TPU to Gemini, AI that runs inside BigQuery, and Workspace as a seat surface for agents.
- **Google is winning the compute contest and losing the model-vendor contest.** Year on year to Q3 2026, Google Cloud added $15.5B of revenue and $7.5B of operating income, against AWS's $13.0B and $6.4B (FACT) [132][34]. Its share rose from 14% to 16% between Q1 and Q3 2026 while AWS's fell from 28% to 26% (INDEPENDENT) [134][94]. Up to 14–19% of Google Cloud's Q3 revenue may be TPU system sales, which is evidence of TPU demand, not platform consumption (ESTIMATE, L). Its share of measured enterprise model API spend fell from 21% to 9%, in a survey fielded before Gemini 4 shipped (INDEPENDENT, M; Menlo is an Anthropic investor) [8]. Anthropic is a concentration risk for both clouds (see C and Google's path dependency 4).
- **The largest structural risk to AWS is not fragmentation or the lack of a frontier model.** It is disintermediation by the labs it hosts, though customer ownership is shared today and whether AWS ends up selling wholesale compute is unresolved (HYPOTHESIS, L). Our illustrative model puts AWS's take at about $50 of every $100 of agentic spend when AWS holds the customer contract, and about $20 when the lab does (ESTIMATE, L).
- **Google faces the same arithmetic for Claude on its own cloud.** It escapes it only where Gemini is the intelligence layer.
- **Three common narratives fail the evidence test.**
  - AWS's agent stack is not more fragmented than Google's by service count.
  - Google's integration has not yet shown up in enterprise model spend share, on survey data that predates Gemini 4.
  - Both companies reposition and deprecate products at similar rates.

## A. Infrastructure-first vs intelligence-first

### Hypothesis as stated

AWS built its business on infrastructure and platform primitives. Google can integrate intelligence, silicon, infrastructure, data and applications more directly. Does this give Google a meaningful structural advantage, or does AWS's modularity give customers more flexibility? Can AWS simplify the customer experience without compromising its infrastructure consumption economics?

### Evidence for

- Google owns every layer of the stack. Gemini is trained on TPUs with JAX and Pathways, per its model card (FACT, H) [1]. Google designs the TPUs, the compiler stack, BigQuery and Workspace (FACT, H) [2].
- Gemini 4 models hold LMArena text ranks 1 to 3 (INDEPENDENT, H) [3]. On the Artificial Analysis index, Gemini 4 Neon scores 62, level with GPT-6.2 Astra and behind Claude Fable 5.2 at 65 (INDEPENDENT, H for rank order) [4].
- AI runs inside the warehouse. BigQuery has AI functions and hybrid vector search; `CREATE AI INDEX` and `AI.SEARCH` entered preview on 2026-11-19; conversational analytics agents can be published to Gemini Enterprise (FACT, H) [5].
- Integration does not require exclusivity. Gemini Enterprise users can select Claude Opus 5.5 and Sonnet 5.5 inside Google's app (GA 2026-10-15) (FACT, H) [6].
- Gemini 4 Argon and Hydrogen have the shortest first-token times among Artificial Analysis's top 10 at their default High or Xhigh settings. The figures are not effort-matched, and Ergo and Claude Opus at low effort are faster (INDEPENDENT, M) [4][64][49]. Gemini 4 Live ranks fourth on speech-to-speech with 0.39 s to first audio, on the Gemini API only; Amazon's Nova 2 Sonic is unranked (INDEPENDENT, M) [7].

### Evidence against

- Enterprise model spend is organized by lab, not by stack. Menlo puts Anthropic at 55%, OpenAI at 31% and Google at 9%, down from 21% (INDEPENDENT, M; Menlo is an Anthropic investor) [8]. Integration has not yet translated into model spend share. The survey was fielded 8–26 September 2026, before any Gemini 4 release, when Google's newest Pro-tier model was in Preview, so it cannot separate quality from availability.
- Buyers use more than one lab. AWS sells Claude and OpenAI's proprietary GPT-6 family (some models for eligible customers only) [9][10]. Google sells Gemini and Claude, but not OpenAI's proprietary models (FACT, H) [11].
- AWS is the most-used cloud among developers, at 41.8% of Stack Overflow respondents (INDEPENDENT, H) [12][13]. Strands, AWS's open-source agent SDK that supports many model providers, had 38.7M PyPI downloads in 30 days against 11.6M for Google's ADK (INDEPENDENT, H; downloads are not usage) [14][15].
- AWS is adding integrated, managed layers on top of its primitives:
  - AgentCore, GA since 2025-10-13 [16];
  - Claude Managed Agents for Bedrock (public preview) [17];
  - AWS Context with free graph creation (GA in three Regions) [18];
  - Bedrock Gateway with smart routing (gated preview) [19];
  - AI cost governance (GA) [20].
- Google's own integration is uneven:
  - Gemini 4 Neon is GA only for "verified enterprise customers in select regions" (FACT, H) [21].
  - Gemini 3.x Pro stayed preview-only on Vertex for about 11 months (FACT, H) [22].
  - Gemini 4 models offer no tuning on Agent Platform (FACT, H) [21].

### Analysis

**Where integration is a real advantage.** Integration matters where a hand-off between layers costs money, time or control. Three hand-offs qualify:

1. **Data to model.** BigQuery runs embeddings, vector search and model calls next to the data, under one governance plane. AWS's equivalent spans a warehouse, a catalog, a separate vector store and Bedrock Knowledge Bases (see E).
2. **Model to silicon.** Google trains and serves its own frontier models on its own chips. AWS closes this loop only through a partner, Anthropic, and through Ergo, a model ranked 18th (see D).
3. **Model to user.** Workspace and Gemini Enterprise put agents where knowledge workers already are (see G).

**Where modularity is a real advantage.** It deserves an honest weighting, because it is the main reason large buyers stay on AWS.

- **Model choice.** Most enterprise model spend goes to two labs. A buyer that standardizes on both can do so on AWS, and on Azure, but not on Google.
- **Replace parts without moving data.** Stable primitives (S3, IAM, VPC) let a customer swap a model, a vector store or a framework without re-platforming. AgentCore and Strands work with several model providers [23][15].
- **Blast radius.** Separate services fail separately and scale separately. One integrated path concentrates dependency.
- **Exit options.** A modular estate keeps negotiating leverage, which buyers value even if they never use it.
- **The cost of modularity is real too.** It means more IAM policies, more integration code and overlapping products, such as OpenSearch Memory (GA) alongside AgentCore Memory [24]. It also means repeated migrations, such as Bedrock Agents Classic to AgentCore [25].

**Can AWS simplify without compromising its consumption economics?** Yes for volume. Only partly for control.

- **Volume.** In our estimate of an agentic workload bill (hypothesis B), tokens are about 85% of spend and the agent runtime and governance layer about 5%. AWS's simplification layers are either metered (AgentCore runtime, Gateway, Policy) or free on-ramps to metered services: AWS Context is free, but it drives storage, compute and tokens. Simplification removes friction in front of the consumption base. It does not shrink it (ESTIMATE and HYPOTHESIS, M).
- **AWS already trades price for volume.** It moved Athena to DuckDB, an open engine [26], and cut the Bedrock cache-read price for Claude Sonnet 5.5 by 50% (FACT, H) [27].
- **Control.** The simplest path AWS now offers for Claude and OpenAI agents is the lab's own harness: Claude Managed Agents and Managed Agents for OpenAI [17][9]. Execution and billing stay on AWS. The harness, the feature roadmap and part of the customer relationship move to the lab. Simplification compromises AWS's control, not its consumption (HYPOTHESIS, M).

**The same test applied to Google.** Google can simplify more natively, but its simplifications have come with renames and price changes. Vertex AI became Gemini Enterprise Agent Platform, and Agent Engine became Agent Runtime, on 2026-04-22 (FACT, H) [28]. The Gemini 4 Carbon and Argon launch promotion (50% credit-back, effectively $2/$10) ended on 2026-11-30, so customers now pay the $4/$20 list, and Gemini 3.6–3.8 Flash list prices double on 2027-01-01 (FACT, H) [29]. Integration is not free for the customer either.

### Verdict

**Partly supported (M).** Google has a structural integration advantage in three places: data to model inside BigQuery, model to silicon for Gemini, and model to user in Workspace. It is not a general platform advantage. Buyers choose models from several labs, and AWS has shown it can add integrated managed layers that increase consumption rather than erode it. AWS's modularity is a genuine advantage for multi-lab, large-estate and resilience-sensitive buyers. Durability: Medium.

### What it means for Google

- Lead with integration only where it measurably removes steps or data copies, such as BigQuery with Gemini and Agent Platform. Gap response: Improve distribution. Trade-off: it reinforces the lock-in objection with buyers who value exit options.
- Do not sell integration as a substitute for model choice. Keep Claude first-class on Agent Platform and in Gemini Enterprise. Trade-off: it grows a rival model's share on Google's own surfaces.
- Do not chase OpenAI's proprietary models. Gap response: Deliberately concede. Trade-off: Google loses deals where the buyer standardizes on both leading labs.

### What would change the verdict

- **Toward Supported:** an independent cost-per-task study showing integrated Google paths materially cheaper for the same workload; or Google's share of enterprise model spend rising in the next Menlo-type survey.
- **Toward Not supported:** AWS's integrated layers (AgentCore identity, Context, Gateway) reaching broad GA while AWS reports rising AI margins and no loss of consumption per workload.

## B. The economics of abstraction

### Hypothesis as stated

As agents abstract away databases, infrastructure, applications and workflows, who captures the economic value? Does an agent-first architecture reduce the importance of traditional cloud primitives? Would AWS benefit through more underlying consumption, or lose the customer relationship to the intelligence layer? Model both outcomes.

### Evidence for: value moves to the intelligence layer

- Menlo organizes enterprise AI spend by lab and by app. Bedrock, Vertex, AgentCore and Kiro are not mentioned (INDEPENDENT, M; Menlo is an Anthropic investor) [8].
- Lab-built products take 70% of the $34.0B spent on coding apps (INDEPENDENT, M) [8].
- Anthropic's run-rate revenue exceeded $30B by April 2026 (OTHER-CLAIM, H) [30].
- Developers build with lab SDKs. In 30 days claude-agent-sdk had 41.8M PyPI downloads and bedrock-agentcore 7.6M (INDEPENDENT, H) [14]. Claude Code had 71.0M npm downloads in a month and Codex 117.3M (INDEPENDENT, H) [31].
- Labs are moving into AWS's own customer experience:
  - a "Claude Platform on AWS", with Anthropic's console and AWS billing, "coming soon" since April 2026 [30];
  - Claude Managed Agents running on Bedrock [17];
  - Claude Desktop running through Bedrock, and a Claude Enterprise seat in AWS Marketplace [32].
- Features can lag on AWS. Anthropic listed the Fable 5.2 fast mode for its own platform, Google Cloud and Microsoft Foundry, but not AWS (FACT as stated, M) [33].

### Evidence against: AWS gains from consumption

- Fortune 500 Bedrock spend was up about 7x year on year in Q3 2026, and tokens about 17x (AWS-CLAIM, H) [34]. AWS claims more than 300,000 Bedrock customers (AWS-CLAIM) [35].
- Inference is "more than half" of AWS AI revenue (AWS-CLAIM, M) [36]. Bedrock "runs most of its inference on Trainium" (AWS-CLAIM) [37].
- Even when a lab owns the customer, it buys compute. Lab commitments to AWS total at least $238B, roughly 40% of AWS's $578B backlog (ESTIMATE, M; method: attribution of quarterly backlog jumps to deal dates, detailed in document 11) [38][30][39].
- Amazon participates in lab margin through equity. Its Anthropic stake was carried at $238.7B against $18B invested: $146.2B of convertible notes plus $92.5B of preferred stock (ESTIMATE, H; sum of two 10-Q lines) [38]. This is Amazon's gain, not AWS revenue.

### Model: an illustrative $100 of agentic workload spend

ESTIMATE. The structure is medium confidence; the exact numbers are low confidence. Every assumption is stated so it can be challenged.

**Step 1. What an agentic workload bill is made of.** We price one representative enterprise agent task at list prices:

- **Model.** 30 model turns on Claude Sonnet 5.5 at $2 input and $10 output per 1M tokens [40]. Each turn reads about 20,000 input tokens, 80% from cache, and writes about 1,000 output tokens. Cache reads cost 0.1x input and five-minute cache writes 1.25x input [40].
- **Tokens per task:** 30 × (16,000 × $0.20 + 4,000 × $2.50 + 1,000 × $10) ÷ 1M ≈ $0.70. The range is $0.60–0.90 across cache hit rates.
- **Agent runtime.** AgentCore Runtime costs $0.0895 per vCPU-hour of active CPU plus $0.00945 per GB-hour [41]. One to two vCPUs active for 2–10 minutes, with 2–4 GB of memory, costs about $0.005–0.035. Google's Agent Runtime lists $0.085 per vCPU-hour [42].
- **Lab harness, if used.** Claude Managed Agents on Bedrock carries no extra charge during the preview [17]. On Anthropic's own platform it costs $0.08 per session-hour [40]: about $0.013 for a 10-minute session (see the note below).
- **Gateway, memory, policy and observability:** under $0.01 combined. The Gateway costs $5 per 1M calls and Policy $25 per 1M authorizations [41].
- **Guardrails.** Bedrock content filters cost $0.15 per 1,000 text units of 1,000 characters [27]. Filtering only new input and output, about 240,000 characters per task, costs about $0.04. Filtering the full context on every turn would cost about ten times more.
- **Data and tools** (retrieval, database queries, functions, storage): about $0.02–0.10.
- **Result:** tokens are about 85% of spend; runtime, identity, policy, guardrails and observability about 5%; data, tools, storage and network about 10%.

**Note on the Claude Managed Agents fee (resolved).** AWS's What's New post says there is "no additional charge" for Claude Managed Agents on Bedrock during the preview: customers pay only for Claude tokens and the AWS resources their agents use [17]. Anthropic's pricing page lists $0.08 per session-hour for its own platform and says that on Bedrock "AWS bills Claude Managed Agents usage, and the rates in this section don't apply" [40] (FACT, H). The model therefore applies no harness fee in outcome (i), and $0.08 per session-hour only to lab-direct deployments in outcome (ii). The GA price on Bedrock has not been announced. Either way the fee is about 2% of a task's token cost, so it does not change the split materially.

**Step 2. What it costs to serve the tokens.** SemiAnalysis modeled a 73.5% serving margin for Trainium3 and 53% for GB300, at third-party token prices [43]. Compute is therefore roughly 26–47% of token revenue. We use 25–45% in both outcomes below.

**Step 3. The network does not bind inference to the data cloud.** 1M tokens of text is about 4 MB. At $0.09 per GB of internet egress [44], moving it costs about $0.0004, against $2–20 of token charges for the same 1M tokens (ESTIMATE, H for the order of magnitude). Inference is physically separable from the data. What binds it is procurement, identity, residency, latency and audit. This applies to model tokens, not warehouse scans: an agent that queries data on another cloud moves the scanned bytes, which incur egress. Google's BigQuery release notes say Lakehouse cross-cloud caching "helps reduce cross-cloud egress costs" and is "disabled by default" (FACT, H) [5].

**Outcome (i): agents increase consumption and AWS benefits.** The customer contracts with AWS. Claude runs on Bedrock, the agent runs on AgentCore, and the data stays on AWS.

| Component | Spend | AWS captures | Lab captures | Others |
|---|---|---|---|---|
| Tokens | $85 | $21–38 infrastructure fee (25–45% of token spend) plus $0–13 revenue share (0–20% of the remainder) | $37–64 | — |
| Runtime, identity, policy, guardrails, observability | $5 | $5 | — | — |
| Data, tools, storage, network | $10 | $9–10 | — | $0–1 (SaaS tools) |
| **Total** | **$100** | **$35–63; central case about $50** | **$37–64; central case about $50** | **$0–1** |

The central case uses an infrastructure fee of 35% of token spend and a revenue share of 10%. The revenue share is a stated parameter, not a known term. SemiAnalysis reports a revenue share with performance hurdles, but not its size (INDEPENDENT, M) [45].

**Outcome (ii): the intelligence layer takes the relationship and the margin.** The customer contracts with the lab, through Claude Enterprise, Claude Code, Claude Platform or a lab-run agent harness. The lab buys compute across clouds at wholesale rates and reaches data through connectors.

| Component | Spend | AWS captures | Lab captures | Others |
|---|---|---|---|---|
| Tokens | $85 | $8–23 (AWS's share of the lab's compute) | $47–64 after paying for compute | $8–23 (other clouds' share of compute) |
| Runtime and harness | $5 | — | $5 | — |
| Data, tools, storage, network | $10 | $5–10 (data stays put; some moves to lab memory and connectors) | $0–5 | — |
| **Total** | **$100** | **$13–33; central case about $20** | **$52–74; central case about $67** | **$8–23; central case about $13** |

Assumptions: the lab pays 25–45% of token revenue for compute, the same range as in Step 2. AWS's share of that compute is 40–60%, our hypothesis for AWS's share of Anthropic's incremental compute (HYPOTHESIS, L). That share is uncertain: Anthropic also has multi-gigawatt TPU capacity from 2027 [46], and in 2025 SemiAnalysis said "most of Anthropic's inference is believed to run on Google Cloud" (INDEPENDENT, L–M) [47]. The central case uses compute at 30% of tokens, a 50% AWS share and $7.50 of data spend retained by AWS. It sits below outcome (i)'s 35% because a lab buying at multi-gigawatt scale pays wholesale rates, while a cloud that holds the contract keeps a resale margin (HYPOTHESIS, M).

**Variant (iii): Google as the intelligence layer.** The agent runs on Gemini on TPU, through Agent Platform or Gemini Enterprise. It reaches data left on AWS through BigQuery cross-cloud connections (GA 2026-11-25) [5] or connectors. Google then captures tokens, runtime and compute, about $88–93 of the $100. AWS keeps data storage and some query spend, about $7–12, plus egress on any data scanned across clouds, which this variant does not price. The $88–93 applies only where Gemini is the model; with Claude on Agent Platform, Google is in AWS's outcome (i) position. This is the outcome that AWS's free data-context layer and its cross-cloud governance push are designed to prevent (HYPOTHESIS, M).

**What the model shows.**

- AWS's take falls from about $50 to about $20 per $100 when the contract moves to the lab, a drop of roughly 60%. Volume grows in both outcomes, so AWS's absolute AI revenue can still rise while its share falls.
- Traditional primitives (compute for applications, databases, storage) are only about 10–15% of an agentic bill in either outcome. In share-of-wallet terms, an agent-first architecture does reduce their importance. In absolute terms, agents create more queries, storage and sandboxes.
- The swing factor is not tokens or compute. It is who holds the contract, the harness and the data connectors.
- Equity offsets part of the loss for Amazon, but not for AWS's reported revenue.
- Google faces the same arithmetic for Claude on its cloud. It escapes it only in variant (iii).

### Signals that show which outcome is happening

| Signal | Points to | Current reading | Source |
|---|---|---|---|
| Enterprise spend reported by lab rather than by cloud platform | (ii) | Menlo reports by lab; platforms not mentioned | [8] |
| Lab-built share of coding-app spend | (ii) | 70% | [8] |
| Claude Platform on AWS reaches GA | Hybrid: the lab owns the experience, AWS keeps billing | "Coming soon" since April 2026; status unverified | [30] |
| Lab-managed agents on Bedrock versus lab-direct agents | Hybrid | Claude and OpenAI Managed Agents in preview on Bedrock | [17][9] |
| Agent SDK downloads, lab versus AWS | (ii) if lab SDKs lead | claude-agent-sdk 41.8M; strands-agents 38.7M; bedrock-agentcore 7.6M | [14] |
| Feature lag on Bedrock | (ii) | Fable 5.2 fast mode not listed for AWS | [33] |
| Lab seats bought through AWS Marketplace | Hybrid: AWS keeps procurement | Claude Enterprise seat listed | [32] |
| Bedrock token growth and customer count | (i) | Fortune 500 tokens about 17x; more than 300,000 customers claimed | [34][35] |
| Wholesale share of AWS backlog | (ii)-type economics, already contracted | About 40% of backlog is lab compute (ESTIMATE) | [38] |
| Bedrock revenue and margin disclosure | Either | No AWS disclosure; third-party estimate of about 55% EBIT | [45] |

### Analysis

The evidence points to a split by workload, not one winner.

- **Coding and knowledge work are moving toward outcome (ii).** The labs own the product the user touches: Claude Code, Codex and Claude Enterprise. AWS's response is to keep procurement and the team layer. Kiro now imports Claude Code and Codex memory [48], and Claude Enterprise seats are sold through AWS Marketplace [32].
- **Regulated, data-heavy back-office agents lean toward outcome (i).** They need private networking, residency, audit and existing identity, which favor the cloud where the data and controls already sit.
- **Hybrids are forming in between.** Lab harnesses run inside AWS on AWS billing. The lab owns the experience and the roadmap. AWS owns the bill, the identity and the compute.

### Verdict

**Partly supported (M)** that abstraction moves value toward the intelligence layer and reduces the share of traditional primitives. **Insufficient evidence (L)** that AWS is being disintermediated overall: its consumption is rising fast, and hybrid channels keep it in the transaction. Durability: Medium. Contract ownership in 2027–2028 will decide the outcome, not technology.

### What it means for Google

- Google is the only one of the two that can be both the intelligence layer and the cloud. Variant (iii) is the structurally attractive outcome, and it is reachable only where Gemini wins the model choice.
- For Claude on Google Cloud, Google is in AWS's position with a smaller installed base. Its 50% Claude batch discount is a real advantage [11]. But in one five-day window Artificial Analysis measured Claude cost per task higher on Google's endpoint: 1.17x Bedrock at Opus 5.5 Max and 1.62x at Sonnet 5.5 Max. List and cache prices are identical on all channels, so the cause is unexplained, and the same runs showed a 3.2% Bedrock error rate at Opus Max against 0% on Google (INDEPENDENT, M) [49][50].
- Option: price Gemini agent paths per completed task, with runtime and governance bundled. Gap response: Build. Trade-off: lower margin on the runtime layer, which is small today, and harder like-for-like price comparisons for buyers.
- Option: make BigQuery cross-cloud connections the default way Gemini agents reach AWS-resident data. Gap response: Improve distribution. Trade-off: storage revenue stays with AWS, and the feature has been GA for days.
- [INPUT: share of Agent Platform token revenue from Claude versus Gemini, and whether Claude workloads are growing faster on Google Cloud or on Bedrock.]

### What would change the verdict

- **Toward outcome (ii):** Claude Platform on AWS reaching GA with fast adoption; a lab announcing that incremental capacity moves away from AWS; Bedrock growth falling below lab-direct growth.
- **Toward outcome (i):** AWS disclosing Bedrock or AgentCore revenue growing faster than lab-direct revenue; lab-managed agents on Bedrock becoming the default enterprise path, running under AWS identity and policy.
- Anthropic's first annual report with revenue by channel would settle much of this.

## C. Foundation-model dependency

### Hypothesis as stated

Can AWS capture durable, differentiated value if the most strategically important intelligence layer is controlled by an external partner? Assess bargaining power, customer ownership, distribution, inference economics, roadmap control and differentiation. Is AWS's model neutrality a competitive advantage over Google's vertical integration? Do not assume that external model dependency is inherently a disadvantage.

### Evidence by dimension

| Dimension | AWS position | Evidence | Google comparison |
|---|---|---|---|
| Bargaining power | Mutual, shifting toward Anthropic (HYPOTHESIS, M) | Amazon invested $18B; Anthropic committed more than $100B and up to 5 GW [30][38]. Anthropic raised about $93.5B in its IPO [51] and has capacity at Google and Microsoft [52][53]. The deal includes "obligations tied to AWS chip performance" (FACT) [38] | Google is also a major Anthropic supplier: up to 1M TPUs and more than 1 GW in 2026, plus about 3.5 GW via Broadcom from 2027 (FACT) [52][54] |
| Customer ownership | Shared. AWS holds billing, identity and support; Anthropic is seller of record on Bedrock (INDEPENDENT, M) | SemiAnalysis deal structure [45]; lab-direct products growing [8] | The same for Claude on Agent Platform. Google owns the full relationship for Gemini |
| Distribution | Broad but not exclusive | More than 100,000 organizations run Claude on Bedrock (AWS-CLAIM) [30]; Claude ships the same day on all three major clouds [33] | The same, plus Claude selectable inside Gemini Enterprise [6] |
| Inference economics | Strong. AWS serves Claude mostly on Trainium and earns the compute margin | Trainium "powers the majority of customer usage in Bedrock" (AWS-CLAIM) [35]. Claude cost per task measured lower on Bedrock than on Google in one Artificial Analysis window; cause unexplained (INDEPENDENT, M) [49][50] | Serves Claude on TPU and GPU. 50% batch discount on all current Claude models [11]; higher measured cost per task in the same window, cause unexplained, with 0% errors against Bedrock's 3.2% at Opus Max |
| Roadmap control | None | Fable 5.2 fast mode not listed for AWS [33]; the Managed Agents harness is Anthropic's; Anthropic's Enterprise Frontier Safeguards do not yet cover those sessions on Bedrock [32] | None for Claude; full for Gemini |
| Differentiation | Low at the model layer; higher in combinations | Identical Claude list prices [40]. AWS-specific combinations: Claude plus OpenAI's GPT-6 family [9]; Claude on premises in AI Factories (status ambiguous) [55]; Trainium economics | Gemini itself; Gemini on Google Distributed Cloud air-gapped, delivered [56] |

Additional evidence:

- **AWS's own model fallback is thin.** Ergo scores 38 on the Artificial Analysis index and ranks 18th (INDEPENDENT, H for rank order) [4]. AWS's first-party model line has reset roughly every 12–18 months, from Titan to Nova to Nova 2 to Ergo, and the Nova flagships were reported as winding down in July 2026 (INDEPENDENT, M) [57].
- **Lab market power is concentrated.** Anthropic and OpenAI take 86% of enterprise LLM API spend in Menlo's survey (INDEPENDENT, M; Menlo is an Anthropic investor) [8].
- **Third-party serving is near parity on speed.** Claude's time per task and time to first token are close across Anthropic, Bedrock and Google. Cost per task differed by host in one window for reasons not explained, since list and cache prices are identical (INDEPENDENT, M) [49][50].

### Analysis

**Bargaining power.** Amazon's leverage rests on three things: equity, the largest single compute commitment, and "primary training partner" status, which Anthropic reaffirmed in April 2026 [46]. Anthropic's leverage grew through 2026. It raised IPO capital, signed multi-gigawatt TPU capacity from 2027, and wrote AWS chip-performance obligations into the contract. Our hypothesis is that leverage has moved toward Anthropic. Amazon's response has been to lock in capacity and silicon through Trainium4, not distribution, and to add OpenAI as a second anchor (HYPOTHESIS, M).

**Customer ownership and distribution.** Bedrock gives Anthropic reach into AWS accounts, procurement and identity. That reach is not exclusive. Anthropic sells directly, through Google and through Microsoft. Anthropic is also building its own experience inside AWS (Claude Platform on AWS, Managed Agents). This keeps AWS in the bill but moves the experience to the lab.

**Inference economics.** This is where dependency costs AWS least. AWS earns the compute margin on the majority of Bedrock traffic, which runs on Trainium. Measured cost per task for Claude on Bedrock was at or below other hosts' in one Artificial Analysis window, though Bedrock also had the highest error rate at Opus Max. AWS cannot cut Claude's list price, because Anthropic sets it.

**Roadmap control and differentiation.** AWS has none at the model layer. Its differentiation comes from combinations a single lab or Google cannot offer: two leading labs on one bill, frontier models on premises, and its own silicon cost base.

**Is neutrality an advantage? For some buyers, yes.**

- **Multi-lab buyers.** Most enterprise spend goes to Anthropic and OpenAI. AWS offers both, plus open-weight models, under one identity, network and audit plane.
- **Buyers who want the model vendor separate from the cloud vendor.** The Register summarized AWS's on-premises pitch as running Claude "so you don't have to trust Anthropic with your data" [58]. The same logic applies to buyers who prefer their cloud not to be their model supplier (HYPOTHESIS, M).
- **On-premises Claude or OpenAI buyers.** AI Factories is the only announced route. Its status is ambiguous and it has no named production customer [55].

**Is integration an advantage? For other buyers, yes.**

- Buyers who choose by model quality for Gemini's strengths: real-time speech, long context and the Flash price tier [4][7].
- Workspace-centric organizations (see G).
- Buyers who want one accountable vendor for the model and the infrastructure. Google publishes a 99.5% uptime SLA for its own models' online inference [59]. Bedrock's is higher, at 99.9% [133], so the case rests on single accountability, not on the uptime figure.

**The same test applied to Google.** Google is also exposed to Anthropic. It supplies Anthropic's compute, resells Claude at identical list prices and lets Gemini Enterprise users pick Claude. Alphabet is also widely reported to be an Anthropic investor. Its equity position is not in evidence: it is a public-filings question to source from Alphabet's 10-Q. [INPUT: any contractual terms affecting Claude distribution on Google Cloud.] [INPUT: Claude's share of Agent Platform consumption.] If Gemini's enterprise share stays near Menlo's 9%, Google's AI platform revenue may depend on Claude more than its strategy assumes (HYPOTHESIS, L).

### Verdict

**Partly supported (M).** AWS cannot capture differentiated value at the model layer: it has no roadmap control and no list-price lever on Claude. It does capture durable value in compute, equity, procurement and on-premises delivery. External dependency is not simply a weakness. Neutrality is a real advantage with multi-lab buyers and with buyers who want the model vendor separate from the cloud. The advantage goes to AWS for multi-lab and on-premises frontier buyers, and to Google for Gemini-first buyers. Durability: Medium, because it depends on the labs continuing to distribute through clouds.

### What it means for Google

- Win on Gemini's measured strengths: real-time speech and price-performance in the Flash tier. Gap response: Improve distribution. Trade-off: it concedes buyers whose first criterion is the top Artificial Analysis score, where Claude Fable 5.2 leads.
- Reproduce the Artificial Analysis cost-per-task measurement for Claude within 30 days with Google's own harness, and fix the serving path only if the gap holds (P0-4 in the action plan). Gap response: Build. Trade-off: any concession on Claude benefits Anthropic, in which Amazon holds a large equity stake.
- Treat Anthropic as a shared concentration risk for both clouds, not a hedge. Google's TPU system sales, backlog step-up and Claude resale all depend on Anthropic's commercial success (see Google's path dependency 4). Trade-off: every TPU gigawatt sold to Anthropic strengthens Gemini's main enterprise rival, and limiting sales forgoes revenue Google can book now.

### What would change the verdict

- **Toward Supported:** Anthropic moving its incremental capacity away from AWS; Claude features appearing on other clouds first as a pattern; Claude Platform on AWS replacing Bedrock as the main Claude path inside AWS.
- **Toward Not supported:** an AWS-exclusive Claude capability, such as on-premises Claude, reaching named production deployments; or an Amazon model successor reaching the top five on independent indexes.

## D. Custom silicon and co-design

### Hypothesis as stated

Compare Google's and AWS's ability to co-design models, compilers, silicon, networking and inference systems. Do their architectures and software ecosystems produce measurable differences in cost per successful task, training efficiency, inference throughput, latency, developer accessibility, model portability and capacity scalability? Separate demonstrated advantages from theoretical ones.

### Demonstrated versus theoretical, by dimension

| Dimension | Demonstrated: Google | Demonstrated: AWS | Theoretical only | Edge today | Evidence quality |
|---|---|---|---|---|---|
| Cost per successful task | Neither company publishes cost per task for its own models on its own silicon | The same. Claude cost per task measured at or below Google's on Bedrock in one window; the cause is unexplained and not shown to be silicon [49][50] | Google TPU 8i performance-per-dollar claims; AWS Trainium3 TCO and Trainium3SR | Insufficient evidence | Weak |
| Training efficiency | Gemini trained end to end on TPU with JAX and Pathways at frontier scale [1]; 9,216-chip Ironwood pods [60] | Anthropic trains on Trainium as AWS's "primary training partner" [46]; an independent test found 30.5% MFU on Qwen3-32B on Trainium2 [61] | Trainium4 scale-up domain above 1,000 chips (H2 2027) | Google ahead: a closed loop with its own lab | Moderate; no current MLPerf results from either |
| Inference throughput per dollar | TPUv7 is the cheapest FP8 option on several mixture-of-experts models; FP4 GB300 still wins at most speeds [62] | Trainium3 with vLLM beats GB300 on cost per token at TCO across most of the curve (study done with AWS engineering support) [43] | Trainium3SR; TPU 8i with native FP4 | Split. No head-to-head TPU-versus-Trainium test on the same model | Moderate |
| Latency | Gemini 4 Argon and Hydrogen have the shortest first-token times among Artificial Analysis's top 10 at their default High or Xhigh settings; Ergo and Opus at low effort are faster still. Not effort-matched, and a model-and-service result rather than silicon alone [4]. Gemini 4 Live has 0.39 s to first audio, on the Gemini API only [7] | Ergo: 16.7 s to first token on Artificial Analysis [64]. Throughput: AWS claims more than 400 tokens/s [65]; Artificial Analysis measured about 164 at launch and about 300 on 2026-12-05 [64]; OpenRouter's launch-week median was 147, rising to 188–209 [63]. Claude on Bedrock near parity with other hosts [49] | Trainium3SR "Turbo" at about 2,200 tokens/s (AWS-CLAIM, limited preview) [66] | Insufficient evidence (not effort-matched); Google ahead on real-time voice. Both silicon stacks lag GB300 on time to first token | Moderate for models; insufficient for silicon |
| Developer accessibility | JAX is native; vLLM runs on TPU; PyTorch/XLA was archived and replaced by TorchTPU in 2026, a transition [67] | Neuron SDK with TorchNeuron in Beta [68]; 131 open GitHub issues, some reporting silent wrong results [69]; a reported 2024 internal document put Trainium at about 0.5% of NVIDIA usage among large customers [70] | TorchNeuron GA; TorchTPU maturity | Google ahead, though in transition | Moderate |
| Model portability | Gemini runs only on Google infrastructure, including Google Distributed Cloud [56] | Ergo has open weights but is tuned for Trainium [71]; Claude runs on Trainium, TPU and NVIDIA [46] | — | Parity. Portability is achievable for labs that invest; both stacks now support PyTorch with vLLM or SGLang | Moderate |
| Capacity scalability | Anthropic: up to 1M TPUs, more than 1 GW in 2026 and about 3.5 GW via Broadcom from 2027 (SEC-filed) [52][54]. Ironwood GA on 2026-03-31 per Google's TPU release notes [72], 4.8 months after a 2025-11-06 post said "generally available in the coming weeks" [73]; public zones only in us-central1 (this study's delivery ledger), with slices above 2,048 chips through the account team [60]. TPU 8t and 8i GA not verified [2] | Named Trainium commitments: Anthropic up to 5 GW and OpenAI about 2 GW [30][39]; Anthropic says it uses more than 1M Trainium2 chips [30]; Trainium2 rated LIMITED-AVAILABILITY in this study's delivery ledger: GA in one region through Capacity Blocks [74] and "largely sold out" in April 2026 (AWS-CLAIM) [75]. The EC2 Region table now lists Trainium2 in eight Regions, four in APAC [76]; capacity remains sold out, and a listing does not prove purchasable capacity | Trainium4; TPU 8t and 8i | Parity on contracted scale. Google ahead on scale-up domain size. AWS lists more APAC Regions for previous-generation silicon, but sold-out capacity makes this an undemonstrated access advantage | Moderate. Both say they are capacity constrained |

**Price per unit of peak compute (ESTIMATE, M).** Method: list price per chip-hour divided by peak dense FP8 petaflops per chip, from vendor specifications. Peak is not delivered performance, and the purchase terms differ.

| Offer | $ per FP8 petaflop-hour | Commitment |
|---|---|---|
| Ironwood, 3-year commitment | 1.17 ($5.40 ÷ 4.614) | 3 years |
| Trainium2 Capacity Block | 1.72 ($2.235 per chip-hour) | Short-term reservation |
| Trainium3 UltraServer Capacity Block | 1.77 ($4.47 per chip-hour) | Short-term reservation |
| Ironwood DWS Calendar | 1.82 ($8.40 ÷ 4.614) | Short-term reservation |
| Ironwood on demand | 2.60 ($12.00 ÷ 4.614) | None |
| Trainium3 on demand | 4.27 ($10.75 ÷ 2.52) | None |

Sources: [77][78][60][79].

Reserved windows are at parity: Trainium3 Capacity Blocks at $1.77 against Ironwood DWS Calendar at $1.82. The 3-year Ironwood price has no published Trainium counterpart and needs continuous use.

A list price is not availability. Trainium2 is LIMITED-AVAILABILITY and Trainium3 is "nearly fully subscribed" (AWS-CLAIM) [75]; Ironwood's public zones are only in us-central1. A buyer without a reservation may not obtain any of these prices.

### Analysis

- **Google's co-design loop is older, complete and proven in production.** DeepMind, TPU, XLA, JAX, Pathways and Gemini serving all sit inside one company. AWS's loop is newer and rests on two pillars: Anthropic as design partner and anchor tenant, and Ergo, "co-designed with Trainium" [71].
- **The loop's benefit is not yet visible in Gemini prices.** Google ended the Gemini 4 Carbon and Argon launch promotion on 2026-11-30 and raises Flash list prices on 2027-01-01 [29]. Either co-design savings are being kept as margin, or capacity is being rationed by price. We cannot tell which (HYPOTHESIS, L).
- **AWS has matched or beaten Google on the listed commercial terms of custom silicon.** That means short-term price per chip and named anchor-tenant gigawatts. On reserved windows the two are at parity ($1.77 against $1.82). Google's 3-year Ironwood price is the lowest per peak petaflop-hour, but it needs a 3-year commitment. Neither side's list price is reliably purchasable: Trainium2 launched in one region and is still sold out, and Ironwood's public zones are in one US region. Listed regional spread is therefore not a demonstrated advantage for either.
- **Both are mostly opaque on inference.** Only Google has an MLPerf result for its current chip. In MLPerf Training v6.1 (2026-11-16), Ironwood trained DeepSeek-V3 671B on 8,192 chips in 1.70 minutes, about the same accelerator-hours as NVIDIA's 10,240 GB300 GPUs in 1.38 minutes (FACT, H for the times; ESTIMATE, M for the ratio) [135]. AWS has never submitted Trainium, and no Ironwood MLPerf Inference result exists (FACT, H) [43]. Both vendors took part in the SemiAnalysis studies of their chips. The one independent inference benchmark covering both (InferenceX) shows neither clearly ahead of the other, and both behind FP4 NVIDIA systems on several models [43][62].
- **The 2027 contest is entirely theoretical today:** Trainium4 and Trainium3SR against TPU 8t and 8i. Google's specific exposure is that TPU 8 "GA later this year" had not been confirmed by 2026-12-05 [2].

### Verdict

**Partly supported (M).** Google has a demonstrated co-design advantage in training, first-party real-time voice, developer accessibility and pod scale for large dense training. AWS has matched it commercially on listed price per chip and contracted gigawatts, but access is constrained: Trainium2 is rated LIMITED-AVAILABILITY and AWS says it is largely sold out. For cost per successful task, the dimension buyers care about most, the evidence is insufficient for both. Durability: Durable for Google's training loop; Medium for the commercial balance, which Trainium4 and TPU 8 will reset in 2027.

### What it means for Google

- Publish verifiable numbers: an MLPerf Inference result for Ironwood (its training result is at parity with GB300), and cost per token for Gemini on TPU. Gap response: Improve distribution. Trade-off: it invites comparison where FP4 GPUs currently win, until TPU 8 ships with native FP4.
- Confirm TPU 8t and 8i GA dates publicly. Trade-off: a firm date creates a new promise to keep, and the ledger already records Ironwood as delayed.
- DWS Calendar already matches Trainium3 Capacity Blocks per peak petaflop-hour. Make it available at larger slice sizes and outside us-central1. Gap response: Build. Trade-off: more utilization risk on scarce TPU capacity.

### What would change the verdict

- **Toward Supported:** independent cost-per-task data showing Gemini on TPU materially cheaper at equal quality; or TPU 8 shipping with clear MLPerf leadership.
- **Toward Not supported:** an independent study, without vendor assistance, showing Trainium3 or Trainium4 ahead of TPU on cost per token for the same model; or TPU 8 slipping well into 2027.

## E. Service fragmentation

### Hypothesis as stated

AWS's breadth of services has been a competitive advantage. Does it now create unnecessary integration and operational complexity in AI-native environments? Compare equivalent production architectures, measuring services, configuration steps, security boundaries, operational dependencies, engineering effort and ongoing maintenance. Do not confuse fewer services with better architecture; weigh flexibility, resilience and composability.

### Counting method

| Measure | How we count it | Confidence |
|---|---|---|
| Services | Distinct managed services that are separately configured or billed in the request path or control plane. Account-level baselines such as billing are excluded | M: existence is FACT; completeness depends on design choices |
| Configuration steps | Discrete resources a team defines in infrastructure-as-code for a minimal production deployment: roles, policies, endpoints, runtimes, stores, gateways, guardrails, logs, keys | L: estimated from documentation structure, not built hands-on |
| Security boundaries | Points where an authorization or data-protection decision must be configured | M |
| Operational dependencies | Services whose failure or default limit breaks the workload, with published limits | H for published limits |
| Engineering effort | Relative effort to first production | L: judgement |
| Maintenance | Components with independent lifecycles, plus lifecycle events in the last 18 months | H for events |

### Architecture 1: a governed enterprise agent with tools, memory, identity and observability

| Function | AWS | Google |
|---|---|---|
| Model access | Amazon Bedrock, cross-Region inference profile | Agent Platform model endpoint, Gemini or Claude |
| Agent runtime | AgentCore Runtime | Agent Runtime |
| Session and long-term memory | AgentCore Memory | Sessions and Memory Bank |
| Tool access over MCP | AgentCore Gateway | Agent Gateway |
| Tool implementations | Lambda | Cloud Run |
| Agent identity and outbound credentials | AgentCore Identity; IAM agent identity (preview) [80] | Agent Identity (launch stage not confirmed) [28]; IAM |
| Authorization policy | AgentCore Policy | Agent Gateway policies; semantic governance (preview) [28] |
| Content safety | Bedrock Guardrails | Model Armor, inline on Agent Gateway (GA) [81] |
| Agent registry | AWS agent registry (a price-list offer exists; status not captured) [82] | Agent Registry (GA) [28] |
| Observability | AgentCore Observability with CloudWatch | Agent Observability with Cloud Logging, Monitoring and Trace |
| Audit | CloudTrail | Cloud Audit Logs |
| Encryption keys | KMS | Cloud KMS (CMEK) |
| Network isolation | VPC with PrivateLink endpoints | VPC Service Controls with Private Service Connect |
| Secrets | Secrets Manager, or the AgentCore Identity token vault | Secret Manager |

Optional AWS previews that add capability and services: Bedrock Gateway smart routing [19], Greenlight [83], IAM Credential Broker [84] and Continuum for agents. The Google equivalents include the cross-cloud Agent Gateway (Limited Preview) and Agent Gateway for GKE (preview in two Regions) [28].

| Measure | AWS | Google | Notes |
|---|---|---|---|
| Managed services | 13–14 | 13–14 | Parity |
| Configuration steps, minimal production | About 25–35 | About 20–30 | ESTIMATE, L |
| Security boundaries | 6–8: execution roles, resource policies, AgentCore Policy, Guardrails, VPC endpoint policies, KMS key policies, inbound and outbound identity | 5–6: IAM, VPC Service Controls perimeter, Agent Gateway policy, Model Armor, CMEK, Agent Identity | HYPOTHESIS, M: VPC Service Controls draws one perimeter around many services, while AWS uses per-endpoint and per-resource policies. AWS is finer-grained; Google needs fewer definitions |
| Default limits | Claude Opus 5.5 30M tokens per minute cross-Region [85]; AgentCore 5,000 active sessions, 8-hour maximum session [86] | Agent Runtime 90 queries per minute per project per Region by default; operations up to 7 days [87][28] | FACT, H. Google's default query limit is low for production; AWS's session cap binds long-running agents |
| Governance maturity | AgentCore GA since 2025-10-13 in 9 Regions, including APAC [16]; IAM agent identity and Greenlight in preview | Gateway, Registry and Observability GA since 2026-06-18; Model Armor inline GA since 2026-06-24 [28] | FACT, H. Each is ahead on different components |
| Lifecycle events, last 18 months | Bedrock Agents Classic into maintenance on 2026-07-30 [25] | Vertex AI renamed Agent Platform and Agent Engine renamed Agent Runtime on 2026-04-22 [28] | FACT, H. Both stacks have churned |
| Guardrail cost per character | About 2.8x Google's with GuardrailChecks; about 6x with the older content filter | Baseline | ESTIMATE, M; units differ. Bedrock GuardrailChecks: $0.07 per 1M characters per content check; older content filter: $0.15 per 1M characters [27]. Model Armor: $0.10 per 1M tokens [88], about $0.025 per 1M characters at 4 characters per token |
| Engineering effort | Comparable | Comparable | HYPOTHESIS, M. Tool integration and evaluation dominate effort, not platform wiring |

**Reading.** At the agent layer the two stacks are near parity in service count. The real differences are in how security boundaries are drawn, which components are GA, and default limits. AWS's design is more granular and its runtime has been GA longer across more Regions. Google's design concentrates enforcement in the gateway and the VPC Service Controls perimeter.

### Architecture 2: RAG and data activation over an existing warehouse

Each company is assessed on its own warehouse: Redshift for AWS and BigQuery for Google.

| Function | AWS | Google |
|---|---|---|
| Warehouse | Redshift | BigQuery |
| Catalog, governance and semantic context | Glue Data Catalog with Lake Formation; AWS Context (GA in three Regions) [18] | Knowledge Catalog |
| Natural language to SQL | Bedrock Knowledge Bases structured retrieval, $2 per 1,000 GenerateQuery requests [27] | BigQuery conversational analytics agent [5] |
| Document store | S3 | Cloud Storage |
| Embeddings and vector index | A Bedrock embedding model writing to S3 Vectors or OpenSearch Serverless through Knowledge Bases | BigQuery `CREATE AI INDEX` and `AI.SEARCH` (preview) or BigQuery vector search [5] |
| Model | Bedrock | Gemini on Agent Platform |
| Agent or end-user surface | AgentCore, or Quick | Agent Runtime, or Gemini Enterprise |
| Security and audit | IAM, KMS, CloudTrail, VPC | IAM, CMEK, Cloud Audit Logs, VPC Service Controls |

| Measure | AWS | Google | Notes |
|---|---|---|---|
| Managed services | About 10–13 | About 8–11 | FACT for existence; M for completeness |
| Extra data stores outside the warehouse | One or more vector stores with sync jobs | None required: embeddings and indexes live in BigQuery tables | FACT, H for design; Google's in-warehouse index is in preview |
| Governance planes | Two or three: Lake Formation, the vector store's own access policies, Knowledge Bases | One: BigQuery and Knowledge Catalog | HYPOTHESIS, M |
| Retrieval product choices | Several overlapping: Knowledge Bases, AgentCore Knowledge Base, Kendra GenAI, OpenSearch, S3 Vectors [82][41] | Several overlapping: RAG Engine, Agent Search, Vector Search, BigQuery vector search, AlloyDB AI [89][5] | FACT, H. Both portfolios overlap |
| Storage price for vectors | S3 Vectors $0.06 per GB-month [82] | Inside BigQuery storage | AWS offers a cheap tier for large, cold indexes |
| Regional reach | AWS Context only in us-east-1, us-west-2 and eu-west-1 [18] | BigQuery cross-cloud connections GA from all BigQuery Regions [5] | FACT, H |

**Reading.** For data activation, Google's in-warehouse design needs fewer services, fewer data copies and fewer governance planes. The trade-offs are that its newest pieces are in preview and that it ties AI to BigQuery. AWS offers more choice of vector store, including a very cheap storage tier, at the cost of overlapping products and an extra copy of the data.

**Cross-cloud.** Each company can activate the other's warehouse. Google offers BigQuery cross-cloud connections to AWS (GA 2026-11-25) [5]. AWS offers Glue catalog federation, Context connectors for Snowflake and Databricks (preview) [18] and Credential Broker tokens for Google Cloud [84]. Either path adds services and boundaries.

### Flexibility, resilience and composability

- **Flexibility** favors AWS: more model suppliers, more vector-store choices, an open multi-provider SDK, and Bedrock Gateway routing to external models [19][15].
- **Resilience** is mixed. AWS's finer-grained services limit blast radius. Google's concentrated gateway is a single enforcement point, which simplifies policy and concentrates risk. Both have had incidents that hit AI services. AWS's us-east-1 outage of 2025-10-19/20 lasted about 14.5 hours and spread to Lambda, STS and IAM sign-in [90]. Google Cloud's 2025-06-12 incident affected the Vertex Gemini API [91], and the Gemini API global endpoint had elevated errors for about two hours on 2026-02-27 (FACT, H) [92].
- **Composability** is comparable. Both expose MCP gateways and both govern agents on other clouds: AWS through Security Hub and Systems Manager, Google through a cross-cloud Agent Gateway (Limited Preview) [93][28].

### Verdict

**Not supported at the agent layer (M).** AWS's agent stack is not more fragmented than Google's by service count, and its runtime has been GA longer. **Partly supported at the data-activation layer (M).** Google's in-warehouse design needs fewer services, copies and governance planes, while AWS's retrieval portfolio overlaps. Overall: Partly supported, M. Durability: Medium. AWS is already consolidating, and Google's advantage rests on preview features.

### What it means for Google

- Compete on data activation, not on service counts. A side-by-side build guide for "agents over your warehouse" plays to the measured difference. Gap response: Improve distribution. Trade-off: it invites AWS to answer with AWS Context, which is free.
- Raise Agent Runtime's default query limit and publish production quotas. Gap response: Build. Trade-off: capacity committed to agent workloads is unavailable for other demand.
- Do not market "fewer services" at the agent layer. The evidence does not support it, and AWS customers value granularity.

### What would change the verdict

- **Toward Supported:** hands-on builds by an independent party showing materially more steps or person-weeks on AWS for the same agent; or AWS retiring overlapping retrieval products without a migration path.
- **Toward Not supported:** AWS consolidating retrieval into one GA path inside its warehouse; or Google's in-warehouse AI staying in preview through 2027.

## F. Installed-base advantage vs installed-base inertia

### Hypothesis as stated

Does AWS's existing customer estate make AI adoption easier, or does it create incentives to retrofit AI onto architectures that should be redesigned? Where do incumbent cloud relationships matter more than model quality, and where do AI workloads create a genuine infrastructure reset? Can AI inference become a buying decision separate from the customer's main cloud?

### Evidence for: the installed base helps AWS

- AWS held 26% of cloud infrastructure in Q3 2026, against Google's 16% (INDEPENDENT, H) [94].
- On Japan's Government Cloud, 1,564 municipalities use AWS and 8 use Google (INDEPENDENT, H) [95].
- MUFG named AWS "one of its primary AI providers" (AWS-CLAIM) [96]. NATO presented restricted workloads on AWS at re:Invent (OTHER-CLAIM) [35].
- Fortune 500 Bedrock spend grew about 7x year on year (AWS-CLAIM) [34].
- In APAC, AWS is the only route to in-country Claude Opus 5.5 in Japan and Australia through geography-bound inference profiles (FACT, H) [97]. Google commits to in-country ML processing in more APAC countries, but outside the US and EU this requires Single Zone Provisioned Throughput (FACT, H) [98].

### Evidence for: inertia and retrofit

- AWS has replaced rather than retrofitted, at the customer's cost. Q Business moved to Quick [99], Q Developer to Kiro [100], and Bedrock Agents Classic to AgentCore [25]. Eleven of the 50 AWS entries in this study's delivery ledger are DEPRECATED-REPOSITIONED (FACT, H). A single June 2026 update moved several older AI and search services into maintenance [101].
- AWS says "85% of global IT spend remains on-premises" (AWS-CLAIM) [37]. Much of AWS's growth still comes from migration, which pulls AI products toward modernization tools such as Transform.
- Capacity, not the installed base, is AWS's binding constraint: Jassy says demand exceeds capacity through 2027 (AWS-CLAIM) [102].

### Where incumbency matters more than model quality, and where AI resets the stack

| Segment | Incumbency or reset | Evidence | Advantage today | Durability |
|---|---|---|---|---|
| Public sector and defense | Incumbency | Japan Government Cloud counts [95]; NATO [35]; Claude in GovCloud [32] | AWS | Durable |
| Regulated financial services | Incumbency, with model quality as an entry gate | MUFG [96]; JPMorgan's security team uses OpenAI cyber models on Bedrock (OTHER-CLAIM) [9] | AWS | Medium |
| Large enterprises with data estates on AWS | Incumbency | Fortune 500 Bedrock growth [34]; AWS Context [18] | AWS | Medium |
| In-country frontier AI in APAC | Incumbency plus availability | Claude Opus geo profiles only in Japan and Australia; Seoul and Singapore have "limited model selection" [97][103] | Split by country | Medium |
| Frontier labs | Reset | Anthropic trains and serves on Trainium, TPU and NVIDIA [46] | Neither; capacity decides | Transient per contract cycle |
| AI-native startups | Reset | Spend organized by lab; open-source models are 19% of tokens and 4% of spend [8]; Google offers up to $350K of credits [104] | Contestable | Transient |
| Coding | Reset | Lab-built products take 70% of coding-app spend [8]; Claude Code used by 65.5% of Stack Overflow respondents [105] | The labs | Medium |
| Knowledge work | Partial reset | Suite owners and labs compete; AWS's Quick is a new entrant [99] | Suite owners and labs | Medium |
| Voice and contact center | Partial reset | Gemini 4 Live ranks fourth on speech; Nova 2 Sonic unranked [7]. MUFG plans a 2,500-seat Amazon Connect deployment (AWS-CLAIM) [65] | Split: Google on the speech model, AWS on contact-center deployments | Medium |

### Can inference become a separate buying decision?

**Technically, yes.** Inference is network-light: moving 1M tokens costs about $0.0004 in egress, against $2–20 in token charges (ESTIMATE; see B) [44]. That applies to model tokens. Agents that scan warehouse data on another cloud move far more bytes, and AWS charges egress on them; Google's Lakehouse cross-cloud caching reduces this but is disabled by default [5]. Claude list prices are identical everywhere [40]. Anthropic's direct business is large: its run-rate passed $30B in April 2026 (OTHER-CLAIM) [30].

**Commercially, partly.** Inference is being bought separately at scale through lab APIs and apps. But five things pull it back to the main cloud:

1. **Procurement.** Committed cloud spend can be drawn down through Marketplace. AWS Marketplace now lists a Claude Enterprise seat [32], with fees of 1.5–3% on private offers [106].
2. **Identity and network.** Private connectivity and existing IAM.
3. **Residency.** Geography-bound endpoints cost 10% more on both clouds [40].
4. **Audit and governance.** Agent identity, policy and logging.
5. **Data latency,** which matters less than the other four.

The hyperscalers' response is to route the separate decision through their own procurement and billing: Claude Platform on AWS with AWS billing [30], and Claude inside Gemini Enterprise [6].

### Verdict

**Partly supported (M).** The installed base is a durable advantage for AWS in public-sector, regulated and data-heavy accounts. It counts for little where AI resets the stack: frontier labs, AI-native startups, coding and voice. Inertia shows up less as retrofitting than as repeated replacement, with migration costs passed to customers, a pattern Google shares. Inference is already a separate purchase for apps and APIs, and both hyperscalers are working to pull it back through procurement. Durability: Durable in the public sector; Medium elsewhere.

### What it means for Google

- Concentrate where AI resets the stack: AI-native startups, voice, and data-activation workloads on BigQuery. Gap response: Improve distribution. Trade-off: it concedes, for now, the public-sector and regulated estates where AWS incumbency is durable.
- Make Google Cloud Marketplace the procurement path for lab seats and agents bought separately. Gap response: Partner. Trade-off: marketplace fees and margin on third-party products, and more Claude seats sold on Google's paper.
- [INPUT: win and loss data for AI deals in AWS-primary accounts, by segment.]

### What would change the verdict

- **Toward Supported:** AWS AI revenue growth concentrated in existing large accounts, with lab-direct share in those accounts falling.
- **Toward Not supported:** regulated buyers buying frontier inference directly from labs at scale, outside their primary cloud's procurement.

## G. Application and distribution advantage

### Hypothesis as stated

Evaluate Google's distribution through Search, Workspace, Android, Chrome, YouTube, developers and its wider ecosystem. Which create an actual enterprise AI distribution advantage? Which are irrelevant to Google Cloud's commercial execution? Compare them with AWS's developer relationships, installed base, marketplace, procurement relationships and partner ecosystem.

### Google's assets

| Asset | Enterprise AI distribution advantage? | Evidence | Assessment |
|---|---|---|---|
| Search | Partly: grounding quality, and the Gemini consumer funnel | Google's search grounding costs $14 per 1,000 queries after 5,000 free; AWS's web search tool costs $7 per 1,000 [29][27]. Gemini app "one billion users" (GOOGLE-CLAIM; metric not stated as MAU) [107] | Real for grounding, at a higher price. Consumer reach is not an enterprise sales channel |
| Workspace | Yes | Gemini bundled into Workspace plans with list-price rises of 17–22% [108]; Gemini Enterprise from $30 per seat [109]; about 90% of the Fortune 100 use Gemini Enterprise (GOOGLE-CLAIM) [107]; 8M+ paid Gemini Enterprise seats sold (GOOGLE-CLAIM, 2026-02-04) [129]. The later ">100M seats" figure mixes products and is undefined [107] | Real. Limited where Microsoft 365 is the suite. [INPUT: Workspace penetration in AWS-primary enterprise accounts] |
| Android | No, for Google Cloud | No evidence in this study links Android to Cloud AI deals | Irrelevant to Cloud commercial execution (HYPOTHESIS, M) |
| Chrome | Marginal | Project Mariner, Google's browser agent, shut down on 2026-05-04; its technology moved into Chrome auto-browse and Gemini Agent [110] | Marginal for enterprise AI today |
| YouTube | No | No enterprise AI channel identified | Irrelevant to Cloud commercial execution |
| Developers | Mixed | Google LLMs used by 54.5% of Stack Overflow respondents; Amazon is not listed [12]. Gemini Code Assist has 5.83M VS Code installs against Amazon Q's 1.90M [111]. Gemini CLI has 2.19M npm downloads in a month against Claude Code's 71.0M [31]. ADK 11.6M PyPI downloads against Strands' 38.7M [14]. Antigravity used by 15% in JetBrains' survey (L) [112] | Ahead of AWS on model-level developer reach; behind the labs; behind AWS on cloud usage |

### AWS's assets

| Asset | Evidence | Assessment |
|---|---|---|
| Developer relationships | Most-used cloud at 41.8% [12][13]; Strands downloads [14] | Strong with infrastructure developers; weak with model-first developers |
| Installed base | 26% share against Google's 16% [94] | Strong |
| Marketplace | About 6,000 AI agents and tools (AWS-CLAIM) [65]; Salesforce reports more than $8B of Marketplace sales (OTHER-CLAIM) [65]; fees of 3% on public SaaS offers [106]; Claude Enterprise seat listed [32] | Strong. Procurement is a moat |
| Procurement | Enterprise discount program terms were not captured in this study (gap) | Likely strong (HYPOTHESIS, M) |
| Partners | Forward-deployed engineering competency with 22 partners [113]; a $1B FDE commitment (AWS-CLAIM) [102] | Strong |

Google's go-to-market signals are positive but self-reported. New-customer velocity more than doubled, Marketplace transactions grew more than 7x, and Gemini Enterprise seats sold through partners grew 9x (GOOGLE-CLAIM) [114]. Tech Mahindra is deploying Gemini Enterprise to 50,000 staff (OTHER-CLAIM) [115].

### Analysis

- **Workspace is the one distribution asset AWS has chosen not to match.** AWS reaches knowledge workers through Quick (GA; Allianz runs about 100,000 users through it, OTHER-CLAIM) and through Claude seats billed on AWS [99][65][32]. Workspace gives Google a seat surface where agents can be deployed without a separate purchase. Pull-through from Workspace into Agent Platform and BigQuery is unproven.
- **Search matters as an ingredient, not a channel.** Grounding on Google Search is a product feature buyers can use from any agent. It does not bring enterprise buyers to Google Cloud on its own.
- **Android, Chrome and YouTube are consumer assets.** We found no evidence that they influence enterprise AI purchases on Google Cloud. They may matter for consumer-facing agents, which this study did not measure.
- **Developers are split three ways.** The labs lead with model-first developers. Google leads AWS on model and coding-tool reach. AWS leads on infrastructure developers and on agent-SDK downloads.
- **AWS's channels are built for buying, not for using.** Marketplace, enterprise agreements and partners decide where spend is booked. Google's channels (Workspace, developer tools) decide what people use. In enterprise AI both matter. AWS's are harder to displace in the short run.

### Verdict

**Partly supported (M).** Workspace, Search grounding and developer reach for Gemini give Google a real enterprise distribution advantage. Android and YouTube are irrelevant to Google Cloud's commercial execution, and Chrome is marginal. AWS's marketplace, procurement and partner channels are at least comparable, and stronger in AWS-primary accounts. Advantage: Google in knowledge-worker surfaces; AWS in procurement and infrastructure buying. Durability: Durable for both.

### What it means for Google

- Lead knowledge-work deals with Workspace and Gemini Enterprise, including Claude inside Gemini Enterprise where buyers want it. Gap response: Improve distribution. Trade-off: it does little in Microsoft 365 accounts, and bundling ties AI pricing to Workspace renewals.
- Do not count Android, Chrome or YouTube in enterprise AI plans. Gap response: Deliberately concede them as enterprise channels. Trade-off: none of substance for Cloud.
- Close the procurement gap through Marketplace and partners. Gap response: Partner. Trade-off: partner margin and less direct control of the customer.

### What would change the verdict

- **Toward Supported:** evidence that Workspace-led deals pull through Agent Platform and BigQuery consumption at scale.
- **Toward Not supported:** Workspace AI attach stalling after the price rises, or Quick gaining material seats in Workspace accounts.

## H. Organizational and commercial incentives

### Hypothesis as stated

Do AWS's sales incentives, organizational structure, service ownership and revenue model make an integrated, AI-first customer proposition easier or harder to execute? Apply the same scrutiny to Google. Do not speculate about internal dynamics without evidence; label hypotheses where internal data is unavailable.

### Public evidence

| Signal | AWS | Google |
|---|---|---|
| Reorganizations | On 2025-12-17, AGI, Nova, custom silicon and quantum were combined under one leader reporting to the Amazon CEO [117]. About 14,000 corporate roles were cut on 2025-10-28 [118] | Vertex AI folded into Gemini Enterprise Agent Platform on 2026-04-22 [28]. No reorganization evidence in this study |
| Renames and repositioning | Q Business to Quick, Q Developer to Kiro, DevOps Agent to Ops Agent; 11 of 50 ledger entries DEPRECATED-REPOSITIONED [99][100] | Duet AI to Gemini; Agentspace to Gemini Enterprise; Code Assist to Antigravity; Anthos to GKE Enterprise to GKE; 6 of 34 ledger entries DEPRECATED-REPOSITIONED [119][120][121] |
| Overlapping products | OpenSearch Memory alongside AgentCore Memory [24]; five retrieval products (see E) | Five retrieval products (see E) |
| Pricing structures | Every agent component metered; Kiro and Quick share pooled credits [122]; AI cost governance (GA) [20]; smart routing that can lower spend per task [19] | Seat bundles (Workspace, Gemini Enterprise) [109]; Antigravity seats with pooled credits [123]; the end of the Gemini 4 launch promotion and a Flash list-price rise [29] |
| Lifecycle discipline | A Maintenance, Sunset and Shutdown taxonomy since October 2025 [124]; CodeCommit returned to GA in 2025 after earlier de-emphasis [125] | A 12-month lifecycle policy that has been honored, but forced migrations every 12–16 months; some 2026 Flash models are "shorter-term" [22]; Gemini 4 Argon deprecated on the Gemini API about 10 weeks after launch [126] |
| Investment signals | A $1B forward-deployed engineering commitment (AWS-CLAIM) [102] | "Just over half" of 2026 ML compute to go to Cloud (GOOGLE-CLAIM) [127] |
| Sales compensation and coverage | No public evidence | No public evidence |

### Analysis

All statements about internal causes below are HYPOTHESIS.

**AWS.**

- **The revenue model favors neutrality (HYPOTHESIS, M).** AWS books revenue on consumption. A token served from any lab's model on AWS counts, which aligns sales incentives with a multi-lab catalog. Supporting public evidence: the breadth of Bedrock's catalog and per-unit metering of every agent component.
- **Service-team ownership correlates with overlap and later consolidation (HYPOTHESIS, L).** The overlaps and deprecations are FACT. That they result from service-team autonomy is a hypothesis we cannot test.
- **An end-to-end AI proposition is harder to assemble (HYPOTHESIS, L).** re:Invent launches were split across Bedrock, AgentCore, IAM, Billing, Quick, Kiro and Marketplace, with no single product owning the customer outcome. The new forward-deployed engineering investment is consistent with that gap being filled by people rather than product.
- **The 2025 reorganization links models and silicon (FACT, H for the reorganization).** Putting Nova and custom silicon under one leader fits Ergo's positioning as "co-designed with Trainium" [71]. That this was the purpose is a hypothesis.

**Google.**

- **The integration incentive is strong (HYPOTHESIS, M).** Gemini appears across Workspace, Agent Platform, BigQuery and developer tools.
- **Capacity allocation is an explicit internal trade-off (GOOGLE-CLAIM for the allocation).** "Just over half" of 2026 ML compute goes to Cloud [127], and management said "Cloud revenue would have been higher if we were able to meet the demand" [114].
- **Launch sequencing favors consumer and developer surfaces (HYPOTHESIS, M).** Gemini 4 Live is on the Gemini API only, and Gemini 3.x Pro stayed preview-only on Vertex for about 11 months [22]. We cannot tell from public evidence whether this reflects incentives, capacity or engineering sequence.
- **Seat bundling creates a different incentive from AWS's consumption model (HYPOTHESIS, M).** The goal is to attach AI to every Workspace seat. That brings pricing backlash risk; PCWorld called the bundle a forced upsell (INDEPENDENT, L) [128].

### Verdict

**Insufficient evidence (L)** about internal dynamics on either side. Public signals show that both organizations produce product overlap and churn at similar rates. AWS's consumption model is aligned with neutrality. Google's model is aligned with integration but must balance compute between Cloud and consumer products. Neither shows a clear incentive advantage for delivering an integrated, AI-first proposition. Durability: Medium.

### What it means for Google

- Make Cloud's compute allocation visible to customers, for example through published production quotas and capacity commitments. Gap response: Build. Trade-off: it limits flexibility to redirect compute to consumer launches.
- Hold model and product names stable through 2027. Trade-off: it slows repositioning when the market moves.
- [INPUT: how Cloud AI sales compensation treats Claude consumption against Gemini consumption.]

### What would change the verdict

Public disclosures of sales-compensation structures, organizational changes that unify AI product ownership on either side, or a sustained drop in either company's rate of deprecation and renaming.

## Google's own path dependencies

The same lens applied to Google. Each item states the dependency, the evidence, whether it constrains or helps, and how durable it is.

### 1. An ads-funded parent, with capex competing against consumer products

- **Evidence.**
  - Alphabet raised its 2026 capex guidance from $175–185B in February to $180–190B in April and $195–205B in July, and left it unchanged in October (FACT, H) [129][114][130][107].
  - "Just over half" of 2026 ML compute is to go to Cloud (GOOGLE-CLAIM) [127].
  - Management said "Cloud revenue would have been higher if we were able to meet the demand" (FACT) [114].
  - Google's shared pay-as-you-go tier "doesn't reserve dedicated capacity", and 429 errors signal contention (FACT, H) [131].
  - Alphabet's Q3 2026 free cash flow was −$9.1B, reflecting capex, a TPU inventory build and a fine payment (FACT, H) [107].
- **Constraint and advantage.** Cloud competes with Search, the Gemini app and other consumer products for the same TPU pool. The advantage is that ads cash flow funds capex on a scale comparable to Amazon's. Amazon's trailing free cash flow was −$42.4B (FACT) [34]. The periods differ, so the two figures are not directly comparable.
- **Durability.** Medium, until capacity catches up with demand in 2027–2028.
- **Option.** Commit a published share of new capacity to Cloud. Trade-off: less flexibility for consumer launches. [INPUT: Cloud's committed share of 2027 TPU and GPU capacity.]

### 2. Product and naming churn

- **Evidence.**
  - Six of 34 Google ledger entries are DEPRECATED-REPOSITIONED, against 11 of 50 for AWS. The rates are similar, at 18% and 22% (FACT, H; this study's delivery ledger).
  - Overall ratings are also similar: 14 of 34 Google entries are DELIVERED (41%), against 19 of 50 for AWS (38%). Neither has a MISSED-EXPLICIT entry.
  - Distinct Google patterns:
    - Brand churn: Vertex AI to Agent Platform, Agentspace to Gemini Enterprise, Duet AI to Gemini [28][119].
    - Short model lifecycles, with forced migrations every 12–16 months and Argon deprecated on the Gemini API after about 10 weeks [22][126].
    - Preview-heavy frontier models [22][21].
    - Whole-service retirements: Mariner, Code Assist, GKE on AWS and Azure [110][120][121].
  - Delivery speed, measured differently on each side:
    - Google's median from announcement to GA is about 7–8 months.
    - AWS's median from preview to GA for its own AI and data software is about 4.5 months.
    - These measures are not equivalent; they start the clock at different points.
    - The like-for-like measure is dated commitments. Google: 10, with 5 on time, 2 late (median slip 2.3 months), 1 pending and 2 unverifiable. AWS: 9, with 4 on time, 3 late (median slip 5.1 months), 1 preview only and 1 unverifiable. The samples are too small to rank either company with confidence.
- **Constraint.** Enterprise buyers weigh platform stability. Renames impose re-certification and documentation costs on customers and partners.
- **Durability.** Medium. It is reversible by policy, but only if the policy holds through more than one product cycle.
- **Option.** Freeze top-level product names through 2027. Trade-off: less room to reposition.

### 3. A consumer-first launch culture

- **Evidence.**
  - Gemini 4 Live launched on the Gemini API only.
  - Gemini 3.x Pro stayed preview-only on Vertex for about 11 months [22].
  - Gemini 4 Neon's GA is restricted to verified enterprise customers in select regions [21].
  - The provisioned-throughput latency SLA names only Gemini 2.5 models [59].
  - Gemini 4 has no tuning on Agent Platform [21].
- **Constraint.** Enterprise availability, SLAs and controls trail the model launch. That hands AWS and Claude a window on each new Gemini model.
- **Durability.** Medium (HYPOTHESIS: this reflects sequencing and capacity, not a fixed choice).
- **Option.** Launch enterprise availability, with SLA and regional coverage, on the same day as the consumer API. Trade-off: slower model launches, or capacity diverted from consumer surfaces.

### 4. Being an Anthropic supplier

- **Evidence.**
  - Google supplies up to 1M TPUs and more than 1 GW in 2026, plus about 3.5 GW via Broadcom from 2027, which the SEC filing makes "dependent on Anthropic's continued commercial success" (FACT) [52][54].
  - Google Cloud's backlog rose $85B in Q4 2025, the quarter of the Anthropic TPU deal, and $222B in Q1 2026, "incl. TPU hardware deals". Together that is up to about 55% of the $561B backlog (ESTIMATE, L, upper bound) [129][114][132].
  - TPU system sales may be up to $4.2–5.9B, or 14–19%, of Google Cloud's Q3 2026 revenue (ESTIMATE, L: the excess over the sequential trend before Q2 2026; a ceiling) [132]. Hardware revenue is lumpy and recognized on delivery, mostly in 2027. [INPUT: TPU system revenue and gross margin by quarter]
  - Google resells Claude at identical list prices, with a 50% batch discount [11].
  - Claude is selectable in Gemini Enterprise [6].
  - Alphabet's equity position in Anthropic: Not in evidence (a public-filings question; source it from Alphabet's 10-Q).
- **The exposure.** Google's TPU system sales, the Q4 2025 backlog step-up and the 3.5 GW Broadcom ramp from 2027 all depend on Anthropic's continued commercial success, as does Claude resale on Agent Platform. Google also strengthens Gemini's main enterprise rival with its own silicon. Amazon's exposure is correlated but partly offset by equity carried at about $238.7B against $18B invested (ESTIMATE, H) [38]. Treat Anthropic as a shared concentration risk for both clouds.
- **Durability.** Durable. The Broadcom capacity runs from 2027.
- **Option.** Keep the supply relationship, compete on Gemini where it leads, and prefer anchors not already tied to AWS for new TPU tranches. Trade-off: TPU capacity sold to Anthropic is not available to Gemini customers, and diversifying anchors slows near-term TPU revenue.

### 5. A smaller enterprise installed base

- **Evidence.**
  - Market share of 16% against AWS's 26% [94].
  - Eight Japanese municipalities against AWS's 1,564 [95].
  - The gap is narrowing. Google Cloud's revenue was about 67% of AWS's in Q3 2026 ($30.7B ÷ $46.0B), up from about 46% a year earlier (ESTIMATE, H) [132][34]. Part of Google's Q3 revenue is TPU system sales (see 4).
  - Google Cloud's backlog of $561B is close to Amazon's $578B, but the definitions differ: Google's includes Workspace and TPU system sales, and Amazon's is company-wide.
- **Constraint.** Fewer existing estates to activate with agents, and fewer procurement relationships.
- **Durability.** Durable in the public sector and regulated industries; Medium elsewhere, given the growth gap.

### 6. Go-to-market coverage

- **Evidence.** No public evidence on sales coverage. Positive self-reported signals exist: new-customer velocity more than doubled, and partner-sold Gemini Enterprise seats grew 9x (GOOGLE-CLAIM) [114].
- **Constraint.** Unknown from public data. [INPUT: enterprise account coverage and AI specialist headcount by region, compared with AWS.]
- **Durability.** Insufficient evidence.

### Where each side's path dependency cuts the other way

**Where AWS's path dependency is an advantage:**

- the installed base in public-sector and regulated accounts;
- procurement through Marketplace and committed spend;
- neutrality across the two leading labs;
- owned capacity and Trainium cost;
- a faster preview-to-GA record for platform software;
- in-country Claude Opus in Japan and Australia, and a wider listed APAC footprint for accelerators (though Trainium2 itself is LIMITED-AVAILABILITY).

**Where Google's path dependency is a disadvantage:**

- brand and model-lifecycle churn;
- capacity shared with consumer products;
- enterprise availability that trails model launches;
- supplying its main model rival, which makes Anthropic a concentration risk;
- a smaller installed base in the segments where incumbency is durable.

## Summary

| Hypothesis | Verdict | Confidence | Advantage to whom | Durability |
|---|---|---|---|---|
| A. Infrastructure-first vs intelligence-first | Partly supported | M | Google for in-warehouse, model-to-silicon and Workspace integration; AWS for multi-lab and large-estate buyers | Medium |
| B. Economics of abstraction | Partly supported (value shifts to the intelligence layer); Insufficient evidence (AWS disintermediated) | M; L | Labs in coding and knowledge work; AWS in regulated, data-heavy agents; Google only where Gemini is the intelligence layer | Medium |
| C. Foundation-model dependency | Partly supported | M | AWS with multi-lab and on-premises frontier buyers; Google with Gemini-first buyers | Medium |
| D. Custom silicon and co-design | Partly supported | M | Google on training loop, first-party real-time voice and developer access; AWS on commercial silicon terms; cost per task unproven for both | Durable for Google's training loop; Medium commercially |
| E. Service fragmentation | Not supported for agents; Partly supported for data activation | M | Parity for agents; Google for in-warehouse data activation | Medium |
| F. Installed base vs inertia | Partly supported | M | AWS in public-sector, regulated and data-heavy accounts; open in reset segments | Durable in the public sector; Medium elsewhere |
| G. Application and distribution | Partly supported | M | Google in knowledge-worker surfaces; AWS in procurement and infrastructure buying | Durable |
| H. Organizational and commercial incentives | Insufficient evidence | L | Neither demonstrated | Medium |

## Sources

1. Gemini 4 Argon model card — Google DeepMind, 2026-10-13. https://deepmind.google/models/model-cards/gemini-4-argon/
2. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
3. LMArena text results (Pydantic AI Model Registry) — Pydantic, 2026-12-04. https://pydantic.dev/models/benchmarks/lmarena/
4. LLM Leaderboard (Intelligence Index v5.0.2) — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/leaderboards/models
5. BigQuery release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/bigquery/docs/release-notes
6. Gemini Enterprise release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
7. Speech to Speech leaderboard — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/speech-to-speech
8. 2026: The State of Enterprise AI — Menlo Ventures, 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
9. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
10. Document history for the Amazon Bedrock User Guide — AWS, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html
11. Partner models pricing (Claude and open models on Agent Platform) — Google Cloud, 2026-12-05. https://cloud.google.com/model-garden/partner-models/pricing
12. Stack Overflow Developer Survey 2026 — Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
13. Stack Overflow Survey: AWS Leads Cloud Usage, Azure and Google Nearly Tied — Virtualization Review, 2026-10-06. https://virtualizationreview.com/articles/2026/10/06/stack-overflow-survey-aws-leads-cloud-usage-azure-and-google-nearly-tied.aspx
14. pypistats.org recent downloads API — pypistats, 2026-12-05. https://pypistats.org/api/packages/strands-agents/recent
15. Strands Agents — AWS (open source), 2026-12-05. https://strandsagents.com/
16. Amazon Bedrock AgentCore is now generally available — AWS What's New, 2025-10-13. https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available
17. Claude Managed Agents for Amazon Bedrock now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
18. AWS Context is now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/
19. Amazon Bedrock Gateway and smart routing are now available in gated preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
20. AI cost governance in AWS Billing and Cost Management — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/
21. Gemini 4 Neon — Google Cloud, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
22. Model versions and lifecycle (Gemini on Vertex AI) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
23. Amazon Bedrock AgentCore FAQs — AWS, 2026-12-05. https://aws.amazon.com/bedrock/agentcore/faqs/
24. Amazon OpenSearch Memory is now generally available — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-opensearch-memory-generally-available/
25. Amazon Bedrock Agents Classic maintenance mode — AWS documentation, 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html
26. Amazon Athena powered by DuckDB, now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb
27. Amazon Bedrock pricing — AWS, 2026-12-05. https://aws.amazon.com/bedrock/pricing/
28. Gemini Enterprise Agent Platform release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
29. Agent Platform pricing: Gemini and Google models — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/pricing
30. Anthropic and Amazon expand collaboration for up to 5 GW of new compute — Anthropic, 2026-04-20. https://www.anthropic.com/news/anthropic-amazon-compute
31. npm registry downloads API (last month) — npm, 2026-12-05. https://api.npmjs.org/downloads/point/last-month/@openai/codex
32. New ways to build with Claude on AWS — Anthropic, 2026-12-02. https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws
33. Claude Fable 5.2 and Mythos 5.2 — Anthropic, 2026-11-09. https://www.anthropic.com/news/claude-fable-and-mythos-5-2
34. Amazon.com Announces Third Quarter Results — Amazon IR, 2026-10-29. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
35. Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman — The Singju Post, 2026-12-01. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/
36. Amazon Q3 Earnings Call Full Transcript (AI-assisted translation) — iTiger, 2026-10-29. https://www.itiger.com/news/1163291845
37. CEO Andy Jassy's 2025 Letter to Shareholders — About Amazon, 2026-04-09. https://www.aboutamazon.com/news/company-news/amazon-ceo-andy-jassy-2025-letter-to-shareholders
38. Amazon.com Form 10-Q for the quarter ended 2026-09-30 — SEC EDGAR, 2026-10-30. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm
39. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
40. Pricing — Claude API Docs — Anthropic, 2026-12-05. https://platform.claude.com/docs/en/about-claude/pricing
41. AWS Price List API, offer AmazonBedrockAgentCore — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockAgentCore/current/region_index.json
42. Gemini Enterprise Agent Platform pricing — Google Cloud, 2026-12-05. https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
43. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
44. AWS Price List API, offer AWSDataTransfer — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/region_index.json
45. Anthropic Growth and Bedrock Mix Drive AWS Margins Higher While Peers Lag — SemiAnalysis, 2026-05-27. https://newsletter.semianalysis.com/p/anthropic-growth-and-bedrock-mix
46. Anthropic expands Google and Broadcom compute partnership — Anthropic, 2026-04-06. https://www.anthropic.com/news/google-broadcom-partnership-compute
47. Amazon's AI Resurgence: AWS & Anthropic's Multi-Gigawatt Trainium Expansion — SemiAnalysis, 2025-09-03. https://newsletter.semianalysis.com/p/amazons-ai-resurgence-aws-anthropics-multi-gigawatt-trainium-expansion
48. Kiro changelog — Kiro, 2026-12-04. https://kiro.dev/changelog/
49. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/models/claude-opus-5-5/providers
50. Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
51. Anthropic prices initial public offering — Anthropic, 2026-11-18. https://www.anthropic.com/news/anthropic-prices-initial-public-offering
52. Expanding our use of Google Cloud TPUs and services — Anthropic, 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
53. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Microsoft, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
54. Broadcom Inc. Form 8-K — SEC EDGAR, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
55. AWS and Anthropic extend partnership (Claude on-premises, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
56. Google Distributed Cloud — Google Cloud, 2026-12-05. https://cloud.google.com/distributed-cloud
57. Amazon Overhauls AI Strategy as Flagship Nova Models Wind Down — GuruFocus via Yahoo Finance, 2026-07-28. https://finance.yahoo.com/technology/ai/articles/amazon-overhauls-ai-strategy-flagship-174413868.html
58. AWS will let you run Claude on-prem so you don't have to trust Anthropic with your data — The Register, 2026-12-02. https://www.theregister.com/ai-and-ml/2026/12/02/aws-will-let-you-run-claude-on-prem-so-you-dont-have-to-trust-anthropic-with-your-data/5314063
59. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
60. TPU7x (Ironwood) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/tpu/docs/tpu7x
61. Amazon's Trainium Takes a Strike at the Training King — SemiAnalysis, 2026-10-23. https://newsletter.semianalysis.com/p/amazons-trainium-takes-a-strike-at
62. The Iron(wood) Throne: Google's TPU Stakes Its Claim on Inference — SemiAnalysis, 2026-11-05. https://newsletter.semianalysis.com/p/tpu-strikes-the-king
63. Amazon Ergo 1.0 providers — OpenRouter, 2026-12-05. https://openrouter.ai/amazon/ergo-1.0
64. Amazon Ergo model page — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/models/amazon-ergo
65. 2026 AWS re:Invent News Briefing: AI innovations, AWS news and launches — About Amazon, 2026-12-03. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
66. Amazon unveils Trainium3SR, a faster AI inference chip, plus new Trainium, Graviton, and Nitro advancements — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
67. Run a calculation on a Cloud TPU VM using PyTorch (PyTorch/XLA deprecation notice) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/tpu/docs/run-calculation-pytorch
68. AWS Neuron SDK release notes (2.34.0) — AWS, 2026-11-30. https://awsdocs-neuron.readthedocs-hosted.com/en/latest/release-notes/index.html
69. AWS Neuron SDK issues — GitHub, 2026-12-05. https://github.com/aws-neuron/aws-neuron-sdk/issues
70. Startups find Amazon's AI chips 'less competitive' than Nvidia GPUs, internal document shows — Business Insider Japan, 2025-11-10. https://www.businessinsider.jp/article/startups-amazon-ai-chips-less-competitive-nvidia-gpus-trainium-aws-2025-11/
71. Introducing Amazon Ergo — Amazon, 2026-12-01. https://www.aboutamazon.com/amazon-ergo
72. Cloud TPU release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/tpu/docs/release-notes
73. Announcing Ironwood TPUs General Availability and new Axion VMs — Google Cloud blog, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
74. AWS Trainium2 Instances Now Generally Available — Amazon press release, 2024-12-03. https://press.aboutamazon.com/2024/12/aws-trainium2-instances-now-generally-available
75. Amazon (AMZN) Q1 2026 Earnings Call Transcript — The Motley Fool, 2026-04-29. https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/
76. Amazon EC2 instance types by Region — AWS, 2026-12-05. https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-regions.html
77. Cloud TPU pricing — Google Cloud, 2026-12-05. https://cloud.google.com/tpu/pricing
78. Amazon EC2 Capacity Blocks for ML pricing — AWS, 2026-12-05. https://aws.amazon.com/ec2/capacityblocks/pricing/
79. Amazon EC2 Trn3 UltraServers — AWS, 2026-12-05. https://aws.amazon.com/ec2/instance-types/trn3/
80. AWS IAM agent and workload identity (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/
81. Model Armor — Google Cloud, 2026-12-05. https://cloud.google.com/security/products/model-armor
82. AWS Price List API index (S3 Vectors, OpenSearch Serverless, Kendra and agent offers) — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/index.json
83. AWS Greenlight lets organizations trust AI agents with their most complex work — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents
84. AWS announces the public preview of AWS IAM Credential Broker — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-iam-credential-broker-preview/
85. Amazon Bedrock endpoints and quotas — AWS, 2026-12-05. https://docs.aws.amazon.com/general/latest/gr/bedrock.html
86. Quotas for Amazon Bedrock AgentCore — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/bedrock-agentcore-limits.html
87. Agent quotas — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas
88. Security Command Center pricing (Model Armor section) — Google Cloud, 2026-12-05. https://cloud.google.com/security-command-center/pricing
89. Agent Search (Vertex AI Search) pricing — Google Cloud, 2026-12-05. https://cloud.google.com/generative-ai-app-builder/pricing
90. Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region — AWS, 2025-10-23. https://aws.amazon.com/message/101925/
91. Google Cloud Service Health incident ow5i3PPK96RduMcb1SsW — Google Cloud, 2025-06-12. https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
92. Google Cloud Service Health incident 41E5S3mkTGDfkZuJZH5k (Vertex AI Gemini API) — Google Cloud, 2026-02-27. https://status.cloud.google.com/incidents/41E5S3mkTGDfkZuJZH5k
93. AWS Security Hub extends unified security management to Google Cloud Platform — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/security-hub-gcp/
94. Cloud Infrastructure Services Market, Q3 2026 Update — Synergy Research / TechInsights, 2026-10-30. https://techinsights.com/blog/global-cloud-market-q3-2026-growth
95. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
96. MUFG works with AWS to drive transformation toward an AI-native financial group — Amazon press release, 2026-12-01. https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption
97. Claude Opus 5.5 model card (Amazon Bedrock User Guide) — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html
98. Data residency (Generative AI on Vertex AI) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
99. Amazon Q Business availability change (migration to Amazon Quick) — AWS documentation, 2026-12-05. https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qbusiness-availability-change.html
100. Amazon Q Developer IDE plugins end of support — AWS documentation, 2026-12-05. https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html
101. AWS Service Availability Updates (June 2026) — AWS What's New, 2026-06-30. https://aws.amazon.com/about-aws/whats-new/2026/06/aws-service-availability/
102. Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/
103. Inference profiles with limited model selection (Amazon Bedrock User Guide) — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-limited-model-selection.html
104. Google for Startups Cloud Program — AI — Google Cloud, 2026-12-05. https://cloud.google.com/startup/ai
105. The results of the 2026 Developer Survey are here! — Stack Overflow, 2026-10-06. https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/
106. Understanding listing fees for AWS Marketplace sellers — AWS Docs, 2026-12-05. https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html
107. Alphabet 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
108. Google Workspace price increase 2025 — 9to5Google, 2025-01-15. https://9to5google.com/2025/01/15/google-workspace-price-increase-2025/
109. Gemini Enterprise editions — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/enterprise/docs/editions
110. Google quietly shuts down its browser AI agent, Project Mariner — Gigazine, 2026-05-07. https://gigazine.net/gsc_news/en/20260507-google-shuts-down-project-mariner
111. Visual Studio Marketplace item pages (including Amazon Q and Gemini Code Assist) — Microsoft, 2026-12-05. https://marketplace.visualstudio.com/items?itemName=AmazonWebServices.amazon-q-vscode
112. JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
113. AWS Forward Deployed Engineering Competency for Services Partners — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/fde-competency-services-partners/
114. Alphabet 2026 Q1 Earnings Call transcript — Alphabet, 2026-04-29. https://s206.q4cdn.com/479360582/files/doc_events/2026/Apr/29/2026_Q1_Earnings_Transcript.pdf
115. Tech Mahindra and Google Cloud Expand Strategic Partnership to Scale Agentic AI Across Global Enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
116. AWS's application graveyard (What's Next with AWS) — The Register, 2026-04-29. https://www.theregister.com/2026/04/29/aws_whats_next_application_graveyard_corey_quinn/
117. Andy Jassy makes Amazon leadership announcement — About Amazon, 2025-12-17. https://aboutamazon.com/news/company-news/andy-jassy-peter-desantis-amazon-leadership-update
118. Amazon workforce reduction — About Amazon, 2025-10-28. https://www.aboutamazon.com/news/company-news/amazon-workforce-reduction
119. Google launches Gemini Enterprise — 9to5Google, 2025-10-09. https://9to5google.com/2025/10/09/google-gemini-enterprise/
120. Gemini Code Assist sunset — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
121. GKE on AWS deprecation announcement — Google Cloud, 2026-12-05. https://docs.cloud.google.com/kubernetes-engine/multi-cloud/docs/aws/deprecations/deprecation-announcement
122. AWS Quick and Kiro integration and a shared license — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-kiro-integration-shared-license/
123. Google Antigravity — Pricing — Google, 2026-12-05. https://antigravity.google/pricing
124. AWS Lifecycle Changes (Maintenance, Sunset and Full Shutdown definitions) — AWS documentation, 2026-12-05. https://docs.aws.amazon.com/general/latest/gr/service-lifecycle.html
125. AWS CodeCommit returns to general availability — AWS DevOps Blog, 2025-11-24. https://aws.amazon.com/blogs/devops/aws-codecommit-returns-to-general-availability
126. Models (Gemini API) — Google, 2026-12-05. https://aistudio.google.com/docs/models
127. Cloud Next '26: Momentum and innovation at Google scale — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/
128. Google couldn't sell AI for Workspace, so it upped the price and bundled it — PCWorld, 2025-01-15. https://www.pcworld.com/article/2578255/google-couldnt-sell-ai-for-workspace-so-it-upped-the-price-and-bundled.html
129. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
130. Alphabet 2026 Q2 Earnings Call transcript — Alphabet, 2026-07-22. https://s206.q4cdn.com/479360582/files/doc_events/2026/Jul/22/2026_Q2_Earnings_Transcript.pdf
131. Standard PayGo (dynamic shared quota) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota
132. Alphabet Q3 2026 earnings release (Form 8-K Exhibit 99.1) — SEC EDGAR, 2026-10-28. https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm
133. Amazon Bedrock Service Level Agreement — AWS, 2023-10-04 (fetched 2026-12-05). https://aws.amazon.com/bedrock/sla/
134. Worldwide market share of leading cloud infrastructure service providers (Synergy Q1 2026) — Statista, 2026-12-05. https://www.statista.com/chart/18819/worldwide-market-share-of-leading-cloud-infrastructure-service-providers/
135. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
