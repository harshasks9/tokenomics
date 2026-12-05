# AWS re:Invent 2026: AI announcement inventory (inventory-ai)

As of 2026-12-05. This is an independent analysis built only from public sources. Labels follow `SCHEMA.md`. Every claim carries an evidence label (FACT, AWS-CLAIM, OTHER-CLAIM, INDEPENDENT, ESTIMATE or HYPOTHESIS) and a confidence level (H, M or L). Structured records are in `inventory-ai.json`: 65 announcements, 42 facts and 23 gaps.

**Scope.** This file covers AWS re:Invent 2026 (Las Vegas, 30 Nov – 4 Dec 2026) and the pre:Invent period (about 15–29 Nov 2026). The areas are generative AI, models, Bedrock, agents, coding and the SDLC, knowledge work, contact center, the ML platform, and the AI marketplace and partners. Compute, chips, storage, databases, analytics, networking and general security belong to the sibling agent, and they appear here only when they are specific to agents.

**Method and limits.** We started from AWS's official re:Invent briefing [1] and followed every linked What's New page, product doc and press release. We added keynote transcripts [12][13] and press coverage [6][7][8][16][17][18][28]. The shared web-search quota ran out early in the work, so the inventory may miss minor What's New items. We found no primary recap of the Technical Innovations keynote on 3 Dec or the Partner keynote. See section 9.

---

## 1. Bottom line

1. **AWS shipped its first credible first-party frontier-class model since the Nova reset.** Amazon Ergo-1.0 is an open-weight mixture-of-experts model with 1.1T total and 55B active parameters, aimed at agentic coding. It is live on Bedrock at **$1 / $3 per 1M tokens** and its weights are on Hugging Face (FACT, H) [2][4][5]. AWS frames it as the best **U.S.** open-weight model. AWS's own table shows China's Kimi K3.1 Pro ahead on most public coding benchmarks, and Claude Opus 5.5 far ahead on AWS's internal benchmark (65.4 vs 85.3) (AWS-CLAIM, H) [2][4]. The pitch is speed and cost per task, not leadership in capability.
2. **Bedrock's role is a neutral multi-lab hub plus a governance control plane, not a showcase for Amazon's own models.** Evidence:
   - OpenAI's GPT-6 cyber and frontier models now launch on Bedrock the same day as on OpenAI [29][30].
   - Claude Managed Agents now runs as an AWS-operated service [25].
   - Claude runs on customer premises through AI Factories [26].
   - Bedrock Gateway governs spend even for models outside Bedrock [20].
3. **The theme for agents was trust, not capability.** The trust launches were:
   - IAM identities for agents [23]
   - CloudTrail attribution of actions to agents [12]
   - Greenlight: business rules enforced by automated reasoning outside the agent [22]
   - Strands Box sandbox [70]
   - Agent Registry quarantine [35]
   - Continuum discovery of agents across AWS, Azure and Google Cloud [45]

   Most of these are in **preview** (FACT, H).
4. **AWS entered office productivity.** AWS Quick Docs is in preview from December, with Sheets and Slides following in January 2027. Kiro and Quick now share a pooled licence [51][52][55]. This is the most direct challenge to Google Workspace at the event.
5. **AWS rebranded two of the three re:Invent 2025 "frontier agents".** DevOps Agent became AWS Ops Agent, which is GA. Security Agent capabilities moved into AWS Continuum. Kiro moved from a solo assistant to team "Crews" [47][62][13][44].
6. **The headline adoption numbers are large but unaudited.** AWS reports more than 300,000 Bedrock customers (2.5x YoY), Bedrock spend up more than 10x year to date, AgentCore in use by "tens of thousands" of customers, Kiro monthly users up about 9x, and 140M+ tasks delegated to Quick (AWS-CLAIM) [19][1][47][13].
7. **Nova was absent.** We found no Nova model, Nova Forge or Nova Act announcement in the window. Earlier reporting said AWS was winding down most Nova models (INDEPENDENT, M) [34]. DeSantis acknowledged the cadence lag (INDEPENDENT, M) [7].

---

## 2. Event facts and keynote line-up

- **Dates:** re:Invent ran 30 Nov – 4 Dec 2026 in Las Vegas, with more than 60,000 attendees (AWS-CLAIM, H) [1].
- **Mon 30 Nov, Developer keynote** (Brooker, Rungta, Johnson, Beeby). Launches that day included Kiro Crew, Quick, Connect and Project C2 [15][47][51].
- **Tue 1 Dec, CEO keynote** (Garman). DeSantis presented Ergo and the silicon. Sam Altman (OpenAI), Tony Xu (DoorDash) and Hannes Mühleisen (DuckDB) appeared, along with Allianz and NATO [12][16].
- **Wed 2 Dec, Data & AI keynote** (Sivasubramanian, with Warfield). Delta and Cox Automotive appeared [13][17].
- **Wed 2 Dec, Partner keynote** (Borno).
- **Thu 3 Dec, Technical Innovations keynote** (Matt Wood, Herzog, MacCárthaigh, Diamant) [15].
- **No Werner Vogels keynote** was on the 2026 line-up (INDEPENDENT, M) [15].
- ITPro reported that the CEO keynote ran about 30 minutes shorter than usual (INDEPENDENT, M) [16].

---

## 3. Headline numbers used on stage

| # | Claim | Label / confidence | Source |
|---|---|---|---|
| 1 | Bedrock: more than 300,000 active customers as of Oct 2026, more than 2.5x a year earlier; "fastest-growing multibillion-dollar service in AWS history" | AWS-CLAIM, H | [19][1][12] |
| 2 | Bedrock customer spend up more than 10x since the start of 2026 (as of Nov 2026); Fortune 500 Bedrock usage up nearly 7x YoY | AWS-CLAIM, H / M | [19][12] |
| 3 | Trainium powers "the majority" of Bedrock customer usage; 80% of the Fortune 100 use Trainium-powered models through Bedrock | AWS-CLAIM, M | [12] |
| 4 | AgentCore: "tens of thousands" of customers; Q3 2026 agent deployments were 2x the previous three quarters combined | AWS-CLAIM, H | [1][12] |
| 5 | Kiro: "millions of developers" built with it in 2026; monthly users about 9x YoY; nearly 8B model requests | AWS-CLAIM, H / M | [47][13] |
| 6 | AWS Quick: 140M+ tasks delegated in 2026; tens of billions of requests | AWS-CLAIM, M | [13] |
| 7 | AWS Transform: saved the equivalent of 1,674 full-time years | AWS-CLAIM, M | [13][16] |
| 8 | OpenAI models grew faster on Bedrock than any other provider in under six months (since June 2026) | AWS-CLAIM, H | [29] |
| 9 | AI chip installed every 14 seconds; 2M more NVIDIA GPUs over two years | AWS-CLAIM, H / M | [1][12] |
| 10 | AWS Marketplace: about 6,000 AI agents and tools | AWS-CLAIM, H | [1][12] |
| 11 | Ergo: more than 400 output tok/s on Trainium3; Turbo about 2,200 tok/s; 3.5x faster at one-tenth the per-task cost of Opus 5.5 | AWS-CLAIM, H | [3][12] |
| 12 | Smart routing: 40–50% lower inference cost at comparable quality | AWS-CLAIM, H | [20] |
| 13 | Continuum: "thousands of customers"; 200B events per minute | AWS-CLAIM, H | [44] |

**What AWS did not disclose:** an AWS AI revenue run-rate, total token volumes, Trainium unit volumes, an absolute AgentCore or Kiro user count, or Quick seat counts (FACT, H) [1][12].

---

## 4. Inventory by area

### 4.1 Models

**Amazon Ergo-1.0** (RI-AI-001/002/003/004; 1 Dec; CEO keynote, presented by DeSantis)

- **What it is.** Built by Amazon Frontier Model Research. A mixture-of-experts model with 1.1T total and 55B active parameters (256 routed experts, 8 active plus 1 shared), a 1M-token context window and 128K maximum output (FACT, H) [4][5].
- **Bedrock status.** GA (FACT, H) [5]. Bedrock pricing:

  | Route | Input / 1M | Output / 1M | Cache read | Cache write |
  |---|---|---|---|---|
  | Global cross-Region inference | $1.00 | $3.00 | $0.03 | $1.25 |
  | US cross-Region inference | $1.10 | $3.30 | — | — |

  Standard, Flex and Batch tiers cost the same, so there is no batch discount (FACT, H) [5].
- **Commercial caveats** (all FACT, H) [5]:
  - It is served only through US-geo or global cross-Region inference. There is no in-Region option and no EU geo option, which matters for EU data residency.
  - The lifecycle is "Active" with "at least 45-day EOL notice", which is a weaker commitment than Bedrock's usual minimum.
  - It does not support Knowledge Bases, intelligent prompt routing, CountTokens or watermarking.
  - The Bedrock card gives a knowledge cutoff of May 2026; the Hugging Face card says June 2026 [4][5].
- **Open weights.** MXFP4, MXFP8 and BF16 weights are on Hugging Face under the *Amazon Ergo Open-Weights License*. The licence is free and allows commercial use, fine-tuning and redistribution, subject to an acceptable-use policy. vLLM and SGLang support it from day one, and SageMaker AI can host it (FACT, H) [4][14]. Secondary claims of a revenue threshold for model-as-a-service hosts are unverified (gap).
- **AWS's claims** (AWS-CLAIM, H) [2][4][12]:
  - Faster and cheaper per task: 14.3 min and $1.41 per task, against 21.7 min and $1.58 for Kimi K3.1 Pro.
  - 3.5x faster than Opus 5.5 at one-tenth the cost.
  - "#1 among U.S. open-weights models" on seven coding benchmarks.
- **What AWS's own numbers show** (AWS-CLAIM, H) [2][4]:
  - Kimi K3.1 Pro leads Ergo on DeepSWE (77.9 vs 74.2), Terminal-Bench 4.0 (63.3 vs 46.2) and most other public benchmarks.
  - On AWS's internal FMR-Bench, Ergo scores 65.4 against Opus 5.5 at 85.3 and GPT-6 Astra at 80.8.
  - DeSantis said it is "not as powerful as leading closed-source models" (INDEPENDENT, M) [16].
- **Ergo Turbo.** Runs on Trainium3 plus the SRAM-based Trainium3SR at about 2,200 tok/s. It is in **limited preview** and pricing is "to be announced later" (FACT, H) [3].
- **Ergo in Kiro.** An experimental preview on paid tiers with a 1.2x credit multiplier and US-only inference (FACT, H) [9].
- **Independent views:**
  - Constellation Research: the claims rest on AWS's internal "holdback" evals, and AWS still has to rebuild credibility after Nova [7].
  - TechCrunch: the best results depend on Amazon silicon, and self-hosting the model is non-trivial. AWS engineers still use Claude for some tasks [6].
  - ITPro: this is the first big AWS model announcement "for a while" [16].
  - We found no independent benchmark yet (gap).

**Nova** (context, not an announcement)

- The newest model in the Bedrock catalogue is Nova 2.5 Sonic, launched 5 Oct 2026, before the window (FACT, H) [32][31].
- The Nova 2 developer guide was last updated on 6 Aug 2026. On that date the Nova Forge SDK docs were folded into the SageMaker Python SDK v3 (FACT, H) [33].
- In July 2026 Business Insider and Reuters reported that Nova Premier, Omni, Reel and Canvas were being retired, while Nova 2 Lite, Nova 2 Sonic and Nova Forge continued (INDEPENDENT, M) [34].
- **We found no Nova model, Nova Forge or Nova Act announcement in the window.** This is "no public evidence found" rather than proof that none exists (gap).

**OpenAI on Bedrock** (RI-AI-005 to 009; 1 Dec)

- Bedrock added "Daybreak Red: GPT-6 Cyber", "Daybreak Blue: GPT-6 Sol" and "GPT-6 Luna", with access "limited to eligible customers" (FACT, H) [30].
- On stage, Altman said future cyber models, starting with GPT-6.2 Cyber ("coming soon"), will launch on Bedrock the same day as on OpenAI (OTHER-CLAIM, H) [12][29].
- OpenAI is funding up to $25M in AWS credits, at $50k per eligible essential-services customer [29].
- AWS and OpenAI will offer joint forward-deployed engineering [29].
- Private Safety Processing (public preview) keeps the safety-review data that OpenAI requires in the customer's own S3 bucket, encrypted with the customer's KMS key (FACT, H) [30].
- **Named users:** AlphaSense, Amgen, Autodesk, Box and JPMorgan Chase. JPMorgan's security team uses the cyber models according to Altman (OTHER-CLAIM, M) [29][12].

**Anthropic on AWS** (RI-AI-010, 012, 014, 015)

- **Claude Managed Agents for Amazon Bedrock** (1 Dec). This is Anthropic's agent harness run by AWS.
  - Status: public preview in 14 Regions, with **no additional charge** beyond Claude tokens and AWS resources (FACT, H) [25][27].
  - Limits: Anthropic says its Enterprise Frontier Safeguards do not yet cover these sessions [27]. Secondary reports say there is no built-in web search (unverified).
- **Claude in AWS AI Factories** (2 Dec). Opus, Sonnet and Haiku run on premises on Trainium or NVIDIA hardware with Nitro v7 "zero operator access". Fable access varies by geography (AWS-CLAIM, H) [26][27].
  - Status is ambiguous. About Amazon says AWS "now delivers" it [26]. Anthropic's page gives no status [27]. The linked What's New URL returned 404.
  - iTWire reports a lead time of roughly 3–6 months and pricing set per customer (INDEPENDENT, M) [17].
  - The named customers (Akbank, Forlex, Petrobras) are all exploring or assessing (OTHER-CLAIM, H) [26][17].
  - TechCrunch notes that the isolation claims are Amazon's own description (INDEPENDENT, M) [28].
- **OpenAI in AI Factories.** About Amazon says OpenAI models can now run on premises for "the first time" [29]. iTWire calls this an intention only [18]. The status is unresolved.
- **Distribution through AWS.** Anthropic also listed Claude Desktop (chat, Cowork and Claude Code) running through Bedrock, a Claude Enterprise seat in AWS Marketplace, and Claude in GovCloud. Its page does not say which of these are new [27].
- **Bedrock trusted-access programs** (23 Nov) formalise provider-specific access and retention rules. Anthropic's Enterprise Frontier Safeguards and Enterprise Data Controls are in public preview (FACT, H) [30].
- **Pre-window baseline.** Claude Fable 5.2 and Mythos 5.2 reached Bedrock on 9 Nov, and Kimi K3.1 Pro Highspeed on 4 Nov (FACT, H) [30].

### 4.2 Bedrock platform

- **Bedrock Gateway** (gated preview, 1 Dec) [20][19]:
  - A managed gateway with identity-provider integration (Okta, Entra ID or IAM).
  - Daily, weekly or monthly dollar budgets per user, group or role, with requests blocked once a budget is hit.
  - Per-user model allow-lists, fallback models, and per-request cost logs in S3.
  - Support for external and self-hosted models.
  - No pricing or Regions published (FACT, H).
- **Smart routing** (gated preview) picks a model per request within the Anthropic and OpenAI families and includes a shadow mode.
  - AWS claims 40–50% savings (AWS-CLAIM) [20]. monday.com reports 57% and Bundesliga 35% (OTHER-CLAIM) [19].
  - It is an evolution of the 2024 Intelligent Prompt Routing feature (INCREMENTAL).
- **AI cost governance in AWS Billing** (GA, free, 1 Dec) [21]:
  - A dashboard of AI spend across Bedrock, Quick and Kiro, broken down by model and IAM principal.
  - AI budgets, with user and group budgets in preview.
  - Spend blocking only for Bedrock, at account level (FACT, H).
- **Minor items:** watermarking expanded to Claude and OpenAI models (19–29 Nov), and accepted Marketplace private offers for third-party models can now be distributed across an organisation (16 Nov) [30].

### 4.3 Agents: platform, identity, guardrails, observability

**Identity**

- **AWS IAM agent and workload identity** (preview, all commercial Regions) [23]:
  - Gives each agent a SPIFFE-compliant identity that extends IAM roles.
  - Issues short-lived JWT and X.509 credentials and claims to scale to "millions" of agents.
  - Launch integrations: AgentCore Runtime, AgentCore Gateway and EKS. EKS Workload Identity for agents is also in preview [24].
  - Two companion previews: an **IAM Credential Broker** and enterprise-managed authorisation for the AWS MCP Server.
  - CloudTrail now attributes actions to the agent identity (`aws:OriginIdentity`, preview) [12][35].

**Guardrails and sandboxing**

- **AWS Greenlight** (preview) [22][12]:
  - Uses automated reasoning to turn natural-language rules into deterministic rules.
  - Enforces them outside the agent, inside Strands Box.
  - Proposes new rules from agent traces and AWS Context.
  - Ships as a Kiro power and as plugins for Claude Code and Codex.
  - Pricing, Regions and preview gating were not stated.
  - Adopters, all OTHER-CLAIM or AWS-CLAIM:
    - Using or integrating: ServiceNow, Salesforce, Datadog.
    - Planning: Delta, LoanLogics, Accenture.
    - Exploring: Paylocity.
- **Strands Box** is an open-source sandbox for Claude Code, Codex and Kiro CLI, released in November. Its exact date is unpinned [70][71][12]. AgentCore Runtime support for it is in preview [35].

**AgentCore** (month-level dates from the release notes [35] unless stated)

| Item | Date | Status | Detail | Source |
|---|---|---|---|---|
| Payments for merchant checkout | 29 Nov | GA, 5 Regions | Stripe, PayPal and Amazon Pay; extends the Aug 2026 GA of x402/Coinbase payments | [36] |
| Harness Connections | 29 Nov | Public preview | Admin-approved GitHub, Atlassian, Stripe, PagerDuty, Linear, Zapier and MCP tools | [37] |
| Cost visibility | 1 Dec | Preview, 3 US Regions | Cost per session, trace and span; fleet cost in Agent Registry | [38] |
| Evaluations price cut | 1 Dec | — | Built-in evaluators 10x cheaper, custom evaluators 3x cheaper | [38] |
| Evaluations datasets and scenarios | Nov | Public preview | Dataset evaluation, scenario generation, cross-session failure insights | [35] |
| Policy: third-party guardrail providers | Dec | Not labelled | Check Point, Netskope, Prompt Security, Rubrik and Zscaler | [35] |
| Agent Registry updates | Nov–Dec | Mixed; some preview | Quarantine APIs, auto-detection, entitlement-based discovery, skill packages | [35] |
| Runtime and Gateway hardening | Nov–Dec | GA | Runtime V2 in more Regions, G7 GPU instances, 10 GB images, Gateway default 2,000 TPS (from 200), 5,000 free web searches per month, Rust SDK | [35] |

- Harness managed defaults use Strands with **Claude Opus 5** (FACT, H) [35]. This is one indicator that AWS's own agent stack defaults to Anthropic, not Ergo.

**Observability**

- **CloudWatch Omni** [39]:
  - Agent experiments, a CI gate that fails a release on regressions, are available.
  - Agent cost is in preview and covers Bedrock models only.
  - SLOs for agents are available.
- **CloudWatch Observations** is in preview; we did not verify its details [40].

**Discovery and context**

- **Continuum for agents** (gated preview, 4 Regions) inventories agents across **AWS, Azure and Google Cloud**, including unregistered ones, and flags excess permissions (FACT, H) [45].
- **Continuum for software supply chain** (preview) blocks malicious packages, agent skills and MCP servers [44].
- **AWS Context** (GA, free graph creation) is an agent-facing semantic layer. It is a boundary item covered by the data sibling [72][12].
- **Context claims:** AWS says agents chose the right dashboard 40% more often internally, and BBVA's loan-risk accuracy rose from 54% to 89% (AWS-CLAIM / OTHER-CLAIM, M) [12].

**Distribution**

- AWS Marketplace now supports "agentic procurement": agents buy within budgets and a human confirms. We could not verify the status because the blog body was unretrievable [73][15].
- AgentCore Gateway gained a Marketplace connector for x402-enabled listings (FACT, H) [35].
- The **Forward Deployed Engineering Competency** launched with 22 partners and a 45–90-day path to production. AWS ties it to a $1B FDE investment [41][16].

### 4.4 Coding and SDLC

**Kiro**

- **Shared Kiro Crew** (30 Nov) is a team-wide, persistent agent workspace. Each crew has its own identity, permissions and inference budget; the core is open source [47][48].
  - Status is not labelled; AWS says it is available "starting today". Governance controls are coming "soon".
  - HERE Technologies uses it and estimates up to 2 hours a week saved per engineer (OTHER-CLAIM, M).
- **Kiro memory** (GA) syncs across devices and can import memories from Claude Code and Codex [47][10].
- **Kiro enterprise management** (GA) adds policy-as-code and OpenTelemetry telemetry [47].
- **Kiro reviewer** (preview, 1 Dec) reviews changes before a pull request is opened [10].
- **Kiro for VS Code** (GA, 20 Nov) is an extension rather than a forked IDE [49].
- **Other pre:Invent items** (not individually verified) [11]:
  - Crew "conductor mode" (19 Nov)
  - Remote workspaces and private-network cloud sessions (20 Nov)
  - CLI support for multi-day agent runs (23 Nov)
- **KiroBench** (25 Nov) is a private benchmark. Its best result is Opus 5.5 at 73.6%, and it does not report Ergo [50].
- **Kiro and Quick shared licence** (preview, two Regions): each $20/month Kiro seat adds 500 pooled credits that Kiro and Quick can both use (FACT, H) [55].

**Modernisation**

- **AWS Transform for mainframe build agent** (preview, no charge) can be called through MCP from Kiro, Claude Code, Codex, Cursor and Devin [60].
- **Cognition's Devin** is now available inside Transform through Marketplace. Mercedes-Benz reports finishing an 8-month scope in 8 days (OTHER-CLAIM) [61].

**Operations and security agents (frontier-agent follow-through)**

- **AWS DevOps Agent became AWS Ops Agent.** It is GA according to the Data & AI keynote and iTWire; we found no primary GA date [13][17][62].
  - Constellations add cross-team incident handling [62].
  - Code change risk analysis is GA and free until 2 Feb 2027 [63].
  - The FinOps agent (formerly AWS FinOps Agent) and the networking agent are in preview [64][65].
  - Nubank runs full disaster recovery in under 40 minutes with DevOps Agent (OTHER-CLAIM, M) [13].
- **AWS Security Agent capabilities now live inside AWS Continuum** (REBRAND-REPACKAGE) [44][15].
- **Project C2** (limited access) combines LLMs with Lean proofs to find concurrency bugs. AWS claims more than 800 bugs across 22 open-source projects (AWS-CLAIM) [46].

### 4.5 Knowledge work

- **AWS Quick office apps** [52][51]:
  - Quick Docs: preview from Dec 2026 in 5 Regions.
  - Quick Sheets and Slides: preview Jan 2027.
  - No pricing was published. re:Invent attendees get 6 months of Quick free [12].
- **Proactive "Quick Assist"** (preview) [53].
- **Voice mode** (preview) [51].
- **Industry solutions** (preview, 12 Regions) include partners FactSet, Morningstar, Harvey, Legora, Clio, Docusign, Benchling, S&P Global Energy and GE Vernova [54].
- **HP AI PCs:** AWS and HP plan Quick on HP AI PCs in 2027 [51].
- **Production evidence:**
  - Allianz: about 100,000 users through the Quick front door (production) [1][12].
  - 3M: rolling out to 30,000 employees [67].
  - TUI: about 1,400 Quick users and 1,800 Kiro developers [66].
- **Amazon WorkSpaces agentic capabilities** (preview, us-east-2 only): a governed agent sandboxed inside each virtual desktop [56].
- **Amazon Q Business and Q Developer:** we found no in-window announcement. AWS messaging now centres on Quick and Kiro (HYPOTHESIS, L).

### 4.6 Contact center

- **Amazon Connect Customer** (30 Nov) added several agentic capabilities [57]:
  - Predictive insights: AWS claims more than 90% accuracy in identifying intent (AWS-CLAIM).
  - Resolutions: end-to-end handling with escalation to a human.
  - Manager Assist.
  - Per-AI-agent evaluations and autonomy settings.
- **Confirmed status:**
  - "Chat with your data" (manager assist) is GA [58].
  - Evaluation scores per AI agent are available in 9 Regions [59].
  - The status of predictive insights and Resolutions was not stated.
- **Customers:**
  - Affirm is trialling predictive insights.
  - Flybuys "expects" to use Resolutions [57].
  - MUFG plans a 2,500-seat Connect deployment [1].

### 4.7 ML platform

- We found **no headline SageMaker, HyperPod or Unified Studio AI launch** in the window.
- What we did find:
  - SageMaker AI asset cataloguing in the Glue Data Catalog, with lineage (GA, 29 Nov) [42].
  - HyperPod node moves (`MoveClusterNodes`) and tracking of cluster operations (16 and 20 Nov) [43].
  - Ergo can be hosted and customised on SageMaker [14].
- SageMaker received little attention relative to Bedrock and AgentCore (INDEPENDENT observation from keynote content, M) [12][13].

### 4.8 Partners and other

- **Partner and customer press releases** in the window included Cognition, CrowdStrike, Cyera, Deloitte, PwC, ServiceNow, Salesforce, SailPoint, Cisco/Splunk, Morningstar (Quick via MCP) and ClickHouse [1].
- **Salesforce** has passed $8B in AWS Marketplace sales (OTHER-CLAIM) [1].
- **Amazon Discovery Labs** commits up to $100M to AI-driven robotic materials research with Lila Sciences. Customer access is planned for 2H 2027 [69].
- **MadPot research** (3 Dec) reports exploit attempts against AI systems rising from about 680k to 6.2M between Q1 and Q3 2026. AWS used this to support its agent-security launches (AWS-CLAIM) [68].

---

## 5. Customers on stage and their stage of adoption

| Customer | What was said | Stage | Source |
|---|---|---|---|
| Allianz | About 100,000 colleagues use AllianzGPT through the AWS Quick front door; launched in under 4 months | production | [1][12] |
| OpenAI (Sam Altman) | GPT-6 Cyber on Bedrock "starting today"; same-day launches for future cyber models; $25M credits | announced / eligible-only | [12][29] |
| JPMorgan Chase (via Altman) | Security team uses the cyber models on Bedrock | production (claimed) | [12] |
| DoorDash (Tony Xu) | Dot robot; simulation cut regression detection from 2 weeks to 2.5 days | production (physical AI) | [12] |
| DuckDB (Mühleisen) | Agents are DuckDB's biggest user group; DuckDB Scales | n/a | [12] |
| NATO | Restricted workloads on public cloud across 32 nations | production | [12] |
| Delta Air Lines | First agent from plan to production in 2 months; in-house kill switch; Greenlight "actively working" | production (agents) / planned (Greenlight) | [13][12] |
| Cox Automotive (Marianne Johnson) | 8,000 engineers about 40% faster; 173+ AI processes | production | [13][19] |
| Nubank | Full disaster recovery in under 40 minutes with DevOps Agent | production | [13] |
| Rio Tinto, Marsh, NTT DOCOMO, PGA Tour, UC San Diego Health | Agent results cited (e.g., Marsh in production in about 2 months) | mixed / unclear | [13] |
| BBVA, 3M | AWS Context accuracy gains | preview | [12][17] |
| ServiceNow, Accenture, Entergy | Greenlight integration and rule packs | planned | [12] |

Customer clips also featured Cartesia, Dedalus Labs, RLWRLD, XBOW and Nexus. Production use was implied but not detailed [12].

---

## 6. Assessment: what AWS got right and where the gaps are

**Strengths** (supported by evidence)

- **Breadth of multi-lab supply.** Bedrock now carries same-day OpenAI frontier and cyber models, Anthropic's top models with provider safeguards, and Claude's managed-agent harness [25][29][30]. No other hyperscaler offers both leading closed labs plus a first-party open-weight model.
- **A coherent trust stack for agents.** The pieces fit together:
  - identity (IAM for agents)
  - audit (CloudTrail)
  - deterministic policy (Greenlight)
  - sandboxing (Strands Box)
  - inventory and quarantine (Agent Registry, Continuum)
  - cost controls (Gateway, AI cost governance)

  Greenlight builds on AWS's decade of automated reasoning, which is hard to copy quickly (HYPOTHESIS, M) [22][23][35].
- **Cost and speed positioning.** Ergo's $1/$3 pricing and Trainium co-design give AWS a credible low-cost option for agentic coding, and the open weights add a sovereignty and on-prem angle [5][7].
- **Claude on premises.** AI Factories gives AWS an on-prem route to Claude for sovereignty buyers [26].
- **Real production references** at scale: Allianz, Cox Automotive, Delta, TUI, Nubank and 3M [1][13][66][67].

**Weaknesses and open risks** (evidence-based; not assumptions of failure)

- **Preview-heavy.** About 32 of 65 inventoried items are preview or gated, and 7 more are announced-only or dated. Most governance products lack pricing and Region lists (FACT, H; ESTIMATE from JSON counts).
- **Ergo's commercial terms are thin** [5]:
  - US and global routing only, with no EU geo.
  - 45-day EOL notice.
  - No independent benchmark yet.
  - Behind Kimi K3.1 Pro on most public benchmarks in AWS's own table.
- **AWS's own agent defaults still use Anthropic models.** AgentCore harness defaults to Claude Opus 5, and KiroBench omits Ergo [35][50].
- **Brand churn.**
  - DevOps Agent became Ops Agent.
  - Security Agent became Continuum.
  - Bedrock Agents became "Agents Classic" and was closed to new customers in Jul 2026.
  - Nova models were retired after their 2025 launch.

  The pattern raises questions about the durability of AWS's roadmap (FACT for the renames [30][62]; HYPOTHESIS for the implication, M).
- **AI Factories.** Status, pricing and lead time are unclear, and no customer is in production [26][17].

---

## 7. Master table of announcements

Status, novelty and materiality are as defined in `SCHEMA.md`. Full fields are in `inventory-ai.json`.

| ID | Date | Announcement | Area | Status | Novelty | Mat. | Nearest Google equivalent (unverified) | Src |
|---|---|---|---|---|---|---|---|---|
| RI-AI-001 | 2026-12-01 | Amazon Ergo-1.0 open-weight agentic reasoning model on Amazon Bedrock | models | GA | NET-NEW | high | Gemma open-weight family (Vertex AI Model Garden); Gemini 2.x/3.x proprietary (UNKNOWN) | [2][3][5][4][12][6][7][8][30] |
| RI-AI-002 | 2026-12-01 | Ergo open weights released on Hugging Face (Amazon Ergo Open-Weights License) with vLLM/SGLang day-one support and SageMaker AI hosting | models | GA | NET-NEW | high | Gemma (open weights) (GA) | [4][3][6][8][14] |
| RI-AI-003 | 2026-12-01 | Ergo Turbo mode on Trainium3SR (~2,200 output tokens/s) | models | PRIVATE-PREVIEW | NET-NEW | medium | No direct Google equivalent identified (Gemini Flash-class low-latency serving on TPU i... | [3][12][6][7] |
| RI-AI-004 | 2026-12-01 | Amazon Ergo available in Kiro (experimental preview) | coding | PUBLIC-PREVIEW | INCREMENTAL | medium | Gemini models in Gemini Code Assist / Antigravity (UNKNOWN) | [9][10] |
| RI-AI-005 | 2026-12-01 | OpenAI 'Daybreak Red: GPT-6 Cyber' on Amazon Bedrock for eligible customers; future OpenAI cyber models to launch same-day on Bedrock | models | PRIVATE-PREVIEW | NET-NEW | high | Gemini security models / Google Security Operations; Sec-Gemini (UNKNOWN) | [29][30][12][14] |
| RI-AI-006 | 2026-12-01 | OpenAI 'Daybreak Blue: GPT-6 Sol' and 'GPT-6 Luna' on Amazon Bedrock for eligible customers | models | PRIVATE-PREVIEW | INCREMENTAL | medium | OpenAI models are not offered on Vertex AI to the agent's knowledge (NONE) | [30][29] |
| RI-AI-007 | 2026-12-01 | OpenAI credits: up to $25M in AWS credits ($50k per eligible essential-services customer) for cyber models on Bedrock | partners | ANNOUNCED-UNDATED | NET-NEW | low | Google Cloud credits programs (UNKNOWN) | [29][12] |
| RI-AI-008 | 2026-12-01 | Joint AWS-OpenAI forward-deployed engineering offering | partners | ANNOUNCED-UNDATED | NET-NEW | medium | Google Cloud / DeepMind applied AI teams (UNKNOWN) | [29][16][14] |
| RI-AI-009 | 2026-12-01 | Private Safety Processing (PSP) for OpenAI models on Bedrock (trusted access program) | bedrock | PUBLIC-PREVIEW | NET-NEW | medium | Vertex AI data governance / zero data retention (UNKNOWN) | [30] |
| RI-AI-010 | 2026-11-23 | Bedrock 'trusted access programs' framework; Anthropic Enterprise Frontier Safeguards (EFS) and Enterprise Data Controls (EDC) in public preview | bedrock | PUBLIC-PREVIEW | NET-NEW | medium | Vertex AI / Model Armor (UNKNOWN) | [30][27] |
| RI-AI-011 | 2026-11-19 | Bedrock watermarking expanded to Claude Opus 4.7 and Claude Mythos 5 (11-19), Claude 4.x models (11-25) and OpenAI GPT models via Responses API hea... | bedrock | GA | INCREMENTAL | low | SynthID (Google DeepMind) (GA) | [30][5] |
| RI-AI-012 | 2026-12-02 | Anthropic Claude on-premises via AWS AI Factories (Opus, Sonnet, Haiku; Fable access varies by geography) | models | ANNOUNCED-UNDATED | NET-NEW | high | Gemini on Google Distributed Cloud (air-gapped / connected) (UNKNOWN) | [26][27][28][17] |
| RI-AI-013 | 2026-12-01 | OpenAI models in AWS AI Factories (on-premises via Bedrock) | models | ANNOUNCED-UNDATED | NET-NEW | medium | None known for OpenAI models on Google infrastructure (NONE) | [29][18] |
| RI-AI-014 | 2026-12-01 | Claude Managed Agents for Amazon Bedrock (Anthropic's agent harness as an AWS-operated service) | agents | PUBLIC-PREVIEW | NET-NEW | high | Vertex AI Agent Engine (hosts ADK/LangGraph agents); Claude on Vertex AI (UNKNOWN) | [25][26][27][17] |
| RI-AI-015 | 2026-12-02 | Anthropic distribution via AWS: Claude Desktop (chat, Cowork, Claude Code) on Bedrock, Claude Enterprise seat in AWS Marketplace, Claude Platform o... | partners | UNKNOWN | INCREMENTAL | medium | Claude on Vertex AI; Gemini Enterprise seats (UNKNOWN) | [27] |
| RI-AI-016 | 2026-12-01 | Amazon Bedrock Gateway (managed AI gateway with per-user/group/role dollar budgets, model access control, multi-provider routing) | bedrock | PRIVATE-PREVIEW | NET-NEW | high | Apigee / Vertex AI gateway capabilities (UNKNOWN) | [20][19][12] |
| RI-AI-017 | 2026-12-01 | Smart routing in Amazon Bedrock (automatic per-request model selection within a family; shadow mode) | bedrock | PRIVATE-PREVIEW | INCREMENTAL | medium | Vertex AI Model Optimizer (UNKNOWN) | [19][20] |
| RI-AI-018 | 2026-12-01 | AI cost governance in AWS Billing and Cost Management (AI Cost Dashboard, AI budgets, spend blocking) | bedrock | GA | NET-NEW | medium | Cloud Billing budgets (UNKNOWN) | [21] |
| RI-AI-019 | 2026-11-16 | Distribute already-accepted AWS Marketplace private offers for third-party Bedrock models | marketplace | GA | INCREMENTAL | low | Google Cloud Marketplace private offers (UNKNOWN) | [30] |
| RI-AI-020 | 2026-12-01 | AWS IAM agent and workload identity (per-agent, SPIFFE-compliant identities extending IAM roles) | agents | PUBLIC-PREVIEW | NET-NEW | high | Agent identity in Vertex AI Agent Engine / Google Cloud IAM workload identity (UNKNOWN) | [23][12][16][35] |
| RI-AI-021 | 2026-12-01 | AWS IAM Credential Broker (preview) and Enterprise-Managed Authorization for AWS Sign-In (agent access to the AWS MCP Server) | agents | PUBLIC-PREVIEW | NET-NEW | medium | Google Cloud Secret Manager / agent auth in Agent Engine (UNKNOWN) | [23] |
| RI-AI-022 | 2026-12-01 | AWS CloudTrail attribution of actions to agent identity (agent and workload identity condition keys aws:OriginIdentity) | agents | PUBLIC-PREVIEW | INCREMENTAL | medium | Cloud Audit Logs (UNKNOWN) | [12][35][14] |
| RI-AI-023 | 2026-12-01 | Amazon EKS Workload Identity for agents (IAM for agents on EKS) | agents | PUBLIC-PREVIEW | INCREMENTAL | low | GKE Workload Identity (GA) | [24][1] |
| RI-AI-024 | 2026-12-01 | AWS Greenlight - automated-reasoning service that compiles natural-language business rules into deterministic rules enforced outside the agent | agents | PUBLIC-PREVIEW | NET-NEW | high | No deterministic automated-reasoning policy engine known at Google (Model Armor is prob... | [22][12][16][14] |
| RI-AI-025 | 2026-11-17 | Strands Box - open-source agent sandbox (policy-governed file/network/tool/credential access for Claude Code, Codex, Kiro CLI); AgentCore Runtime s... | agents | PUBLIC-PREVIEW | NET-NEW | medium | Agent Development Kit (ADK) / Agent Engine sandbox (UNKNOWN) | [70][12][35][18][22] |
| RI-AI-026 | 2026-11-29 | AgentCore payments for agentic e-commerce (Stripe, PayPal, Amazon Pay checkout inside shopping agents) | agents | GA | INCREMENTAL | medium | Agent Payments Protocol (AP2) - Google-led open protocol (UNKNOWN) | [36][35] |
| RI-AI-027 | 2026-11-29 | AgentCore harness Connections - admin-approved external tool catalog (GitHub, Atlassian, Stripe, PagerDuty, Linear, Zapier, public MCP endpoints) w... | agents | PUBLIC-PREVIEW | INCREMENTAL | medium | Vertex AI Agent Builder tools / Agentspace connectors (UNKNOWN) | [37][35] |
| RI-AI-028 | 2026-12-01 | AgentCore cost visibility: per-session/trace/span cost in AgentCore Observability, fleet cost in AWS Agent Registry; AgentCore Evaluations price cu... | agents | PUBLIC-PREVIEW | INCREMENTAL | medium | Vertex AI Agent Engine observability (UNKNOWN) | [38][35] |
| RI-AI-029 | 2026-11-30 | AgentCore Evaluations: dataset evaluation, dataset/scenario generation from traces (public preview) and cross-session failure Insights | agents | PUBLIC-PREVIEW | INCREMENTAL | low | Vertex AI Gen AI evaluation service (UNKNOWN) | [35] |
| RI-AI-030 | 2026-12-01 | AgentCore Policy: third-party guardrail providers (Check Point, Netskope, Prompt Security, Rubrik, Zscaler) and Cedar originIdentity matching (prev... | agents | PUBLIC-PREVIEW | INCREMENTAL | medium | Model Armor partner integrations (UNKNOWN) | [35] |
| RI-AI-031 | 2026-12-01 | AWS Agent Registry updates: quarantine APIs, auto-detection of EKS/Ops Agent spaces/Quick agents, account-scoped registries, entitlement-based disc... | agents | PUBLIC-PREVIEW | INCREMENTAL | medium | Agent registry in Gemini Enterprise / Agentspace (UNKNOWN) | [35][45][13] |
| RI-AI-032 | 2026-11-30 | AgentCore Runtime/Gateway platform expansion: Runtime V2 in 10+ more Regions, G7 GPU Instances, nested virtualization, 10 GB images, 250 concurrent... | agents | GA | INCREMENTAL | low | Vertex AI Agent Engine (UNKNOWN) | [35] |
| RI-AI-033 | 2026-12-01 | Amazon CloudWatch Omni: agent experiments (CI gate, GA), agent cost (preview), SLOs for agents | observability | GA | INCREMENTAL | medium | Cloud Trace / Vertex AI agent observability (UNKNOWN) | [39][12] |
| RI-AI-034 | 2026-11-30 | Amazon CloudWatch Observations (preview) | observability | PUBLIC-PREVIEW | INCREMENTAL | low | Gemini Cloud Assist (UNKNOWN) | [1][40] |
| RI-AI-035 | 2026-12-01 | AWS Continuum for agents - discovers AI agents (incl. unregistered 'shadow' agents) across AWS, Microsoft Azure and Google Cloud and flags excess p... | security | PRIVATE-PREVIEW | NET-NEW | medium | Google Security Command Center AI protection / Wiz (UNKNOWN) | [45][44][12] |
| RI-AI-036 | 2026-12-01 | AWS Continuum for software supply chain - blocks malicious open-source packages, agent skills and MCP servers via proxy or IDE plugin | security | PUBLIC-PREVIEW | INCREMENTAL | low | Assured Open Source Software (UNKNOWN) | [44][12][14] |
| RI-AI-037 | 2026-11-30 | Project C2 - agentic AI + automated reasoning (Lean) to find, reproduce and prove fixes for rare concurrency bugs | coding | PRIVATE-PREVIEW | NET-NEW | medium | Big Sleep / CodeMender (Google DeepMind) (UNKNOWN) | [46][12] |
| RI-AI-038 | 2026-12-01 | AWS Context GA - governed semantic/context graph so agents query the right business data (works with AgentCore, Strands, Claude Code, Kiro, Quick) | data-analytics | GA | NET-NEW | medium | Dataplex / Looker semantic layer for agents (UNKNOWN) | [72][12][17][1] |
| RI-AI-039 | 2026-11-30 | AWS Marketplace agentic procurement - agents discover and buy software within budget limits with human confirmation; ~6,000 AI agents and tools listed | marketplace | UNKNOWN | NET-NEW | medium | Google Cloud Marketplace AI agents (UNKNOWN) | [73][15][12][35] |
| RI-AI-040 | 2026-11-29 | AWS Forward Deployed Engineering (FDE) Competency for Services Partners (22 launch partners) | partners | GA | NET-NEW | medium | Google Cloud partner specialisations for agents (UNKNOWN) | [41][16] |
| RI-AI-041 | 2026-11-30 | Shared Kiro Crew - team-wide, self-improving agent workspace with shared memory, skills, schedules and per-crew identity, permissions and inference... | coding | GA | NET-NEW | high | Jules / Gemini Code Assist agent mode / Antigravity (UNKNOWN) | [47][48] |
| RI-AI-042 | 2026-11-30 | Kiro memory (GA) synced across IDE, CLI, web, mobile and Crew; import memories from Claude Code and Codex | coding | GA | INCREMENTAL | low | Gemini Code Assist memory (UNKNOWN) | [47][10] |
| RI-AI-043 | 2026-11-30 | Kiro enterprise management (GA): Kiro Governance Language policy-as-code for models/tools/MCP servers; OpenTelemetry usage & cost telemetry | coding | GA | INCREMENTAL | medium | Gemini Code Assist Enterprise admin controls (UNKNOWN) | [47][11] |
| RI-AI-044 | 2026-12-01 | Kiro reviewer (preview) - pre-PR code review in IDE, VS Code extension and CLI (/review) | coding | PUBLIC-PREVIEW | INCREMENTAL | low | Gemini Code Assist code review (UNKNOWN) | [10] |
| RI-AI-045 | 2026-11-20 | Kiro for VS Code (GA) - native Kiro agent extension for VS Code/Open VSX | coding | GA | INCREMENTAL | medium | Gemini Code Assist for VS Code (GA) | [49] |
| RI-AI-046 | 2026-11-19 | Kiro pre:Invent batch: conductor mode in Kiro Crew (11-19), remote workspaces and cloud sessions reaching private networks (11-20), Kiro CLI for mu... | coding | UNKNOWN | INCREMENTAL | low | Jules / Gemini CLI (UNKNOWN) | [11] |
| RI-AI-047 | 2026-11-25 | KiroBench - private 300+ task coding-agent benchmark (results published for Anthropic and OpenAI models) | coding | GA | NET-NEW | low | None (NONE) | [50] |
| RI-AI-048 | 2026-11-30 | AWS Quick + Kiro integration (preview) and shared license (Kiro credit pooling extended to Quick) | knowledge-work | PUBLIC-PREVIEW | INCREMENTAL | medium | Gemini Enterprise + Gemini Code Assist bundles (UNKNOWN) | [55][51] |
| RI-AI-049 | 2026-11-29 | AWS Transform for mainframe - modernization build agent (builds modernised apps from approved requirements; callable from Kiro, Claude Code, Codex,... | coding | PUBLIC-PREVIEW | INCREMENTAL | medium | Google mainframe modernization (Gemini-assisted) (UNKNOWN) | [60][13] |
| RI-AI-050 | 2026-12-02 | Cognition Devin in AWS Transform (partner integration, purchasable via AWS Marketplace) | partners | GA | INCREMENTAL | low | Partner agents on Google Cloud Marketplace (UNKNOWN) | [61] |
| RI-AI-051 | 2026-12-02 | AWS Ops Agent - AWS DevOps Agent renamed and generally available; constellations for cross-team incident management | devtools | GA | REBRAND-REPACKAGE | medium | Gemini Cloud Assist investigations (UNKNOWN) | [62][13][17] |
| RI-AI-052 | 2026-12-02 | AWS Ops Agent code change risk analysis (GA; replaces 'release readiness review' preview) | devtools | GA | INCREMENTAL | low | None known (UNKNOWN) | [63] |
| RI-AI-053 | 2026-12-02 | AWS Ops Agent for FinOps (preview; formerly AWS FinOps Agent) and Ops Agent for networking (preview, via Cloud WAN Policy Dry Run) | devtools | PUBLIC-PREVIEW | REBRAND-REPACKAGE | low | Gemini Cloud Assist (FinOps/networking) (UNKNOWN) | [64][65][1] |
| RI-AI-054 | 2026-12-01 | AWS Security Agent capabilities folded into AWS Continuum (continuous penetration testing; code vulnerability discovery GA Oct 2026) | security | GA | REBRAND-REPACKAGE | medium | Google Security Operations agents (UNKNOWN) | [44][15][1] |
| RI-AI-055 | 2026-11-29 | AWS Quick Docs - AI-native collaborative documents co-edited by people and agents | knowledge-work | PUBLIC-PREVIEW | NET-NEW | high | Google Docs with Gemini (Workspace) (GA) | [52][51][16][12] |
| RI-AI-056 | 2026-11-30 | AWS Quick Sheets (500+ functions, pivot tables) and Quick Slides | knowledge-work | ANNOUNCED-DATED | NET-NEW | medium | Google Sheets / Slides with Gemini (GA) | [51] |
| RI-AI-057 | 2026-11-30 | AWS Quick proactive capabilities ('Quick Assist') - surfaces changes across email, meetings, chat, docs and dashboards and drafts follow-ups withou... | knowledge-work | PUBLIC-PREVIEW | INCREMENTAL | medium | Gemini Enterprise / Workspace proactive features (UNKNOWN) | [53][51] |
| RI-AI-058 | 2026-11-29 | AWS Quick industry solutions (preview): partner plugins, agents, skills and connectors for financial services, life sciences, legal, oil & gas, pow... | knowledge-work | PUBLIC-PREVIEW | INCREMENTAL | medium | Gemini Enterprise agent gallery / partner agents (UNKNOWN) | [54][51][17] |
| RI-AI-059 | 2026-11-30 | AWS Quick voice mode (preview) and HP collaboration (Quick on select HP AI PCs with hybrid AI in 2027) | knowledge-work | ANNOUNCED-DATED | NET-NEW | low | Gemini on Chromebook Plus / Gemini Nano (UNKNOWN) | [51] |
| RI-AI-060 | 2026-11-29 | Amazon WorkSpaces agentic capabilities - per-user governed agent inside each virtual desktop (chat, terminal, full desktop) | knowledge-work | PUBLIC-PREVIEW | NET-NEW | low | None known (Chrome Enterprise / Project Mariner are not equivalent) (UNKNOWN) | [56] |
| RI-AI-061 | 2026-11-30 | Amazon Connect Customer agentic capabilities: predictive insights, Resolutions (end-to-end issue handling with human escalation), Manager Assist, p... | contact-center | UNKNOWN | INCREMENTAL | medium | Google Customer Engagement Suite (CCAI) (GA) | [57][58][59][1] |
| RI-AI-062 | 2026-11-29 | Amazon Connect Customer: AI case assistance, AI-driven agent workspace, embeddable step-by-step guides, real-time data integration in agent workspa... | contact-center | UNKNOWN | INCREMENTAL | low | Agent Assist (Google CES) (GA) | [1] |
| RI-AI-063 | 2026-11-29 | SageMaker AI asset cataloging in AWS Glue Data Catalog ('SageMaker AI Catalog') with end-to-end lineage for models, feature groups, evaluators and... | ml-platform | GA | INCREMENTAL | low | Vertex AI Model Registry + Dataplex lineage (GA) | [42] |
| RI-AI-064 | 2026-11-20 | SageMaker HyperPod: MoveClusterNodes API (11-20) and cluster operations tracking (11-16) | ml-platform | GA | INCREMENTAL | low | GKE / Vertex AI training clusters (UNKNOWN) | [43] |
| RI-AI-065 | 2026-12-01 | Amazon Discovery Labs - up to $100M AI + robotic-lab materials research program with Lila Sciences; customer access planned | physical-ai | ANNOUNCED-DATED | NET-NEW | low | Google DeepMind science programs (e.g., GNoME) (UNKNOWN) | [69] |

Counts: 65 announcements. Status: GA 21, PRIVATE-PREVIEW 7, PUBLIC-PREVIEW 25, ANNOUNCED-UNDATED 4, UNKNOWN 5, ANNOUNCED-DATED 3. Novelty: NET-NEW 29, INCREMENTAL 33, REBRAND-REPACKAGE 3. Materiality: high 10, medium 34, low 21.

Notes on the table:

- The Google column comes from the agent's pre-mid-2026 knowledge only. Most entries are UNKNOWN for Dec 2026, so the Google research agent should verify them.
- Where a record's date is approximate (e.g., Strands Box), the JSON says so.

---

## 8. Ten most material items (for the AI competitiveness lens)

1. **Amazon Ergo-1.0.** An open-weight model, GA on Bedrock at $1/$3, with Turbo mode in limited preview (RI-AI-001 to 003).
2. **Claude Managed Agents for Amazon Bedrock** (public preview, no added charge) (RI-AI-014).
3. **Claude on-premises via AWS AI Factories**, with OpenAI models also announced for AI Factories (RI-AI-012/013).
4. **OpenAI GPT-6 Cyber, Sol and Luna on Bedrock** for eligible customers, with same-day launches promised for future cyber models (RI-AI-005/006).
5. **Amazon Bedrock Gateway and smart routing** (gated preview) (RI-AI-016/017).
6. **AWS IAM agent and workload identity and CloudTrail agent attribution** (preview) (RI-AI-020/022).
7. **AWS Greenlight**, deterministic agent guardrails (preview) (RI-AI-024).
8. **AWS Quick Docs, with Sheets and Slides to follow**: AWS's entry into office productivity (RI-AI-055/056).
9. **Shared Kiro Crew and the Kiro/Quick pooled licence** (RI-AI-041/048).
10. **AWS Ops Agent GA**, the rebranded DevOps Agent, plus Continuum for agents discovering agents on Azure and Google Cloud (RI-AI-051/035).

---

## 9. Gaps and caveats

- WebSearch quota (shared across agents) was exhausted early; coverage after that relied on WebFetch of AWS, About Amazon, Kiro, Anthropic and press URLs linked from the official re:Invent briefing. Some announcements (especially minor What's New items) may be missing.
- Technical Innovations keynote (Thu 3 Dec; Matt Wood, Amy Herzog, Colm MacCarthaigh, Ron Diamant) - no primary recap or transcript found; any AI announcements made there are not captured.
- Partner keynote (Wed 2 Dec; Ruba Borno) - no primary recap found beyond FDE Competency, Marketplace and partner press releases.
- Werner Vogels did not deliver a keynote per the published line-up; no Vogels content to inventory.
- AWS Marketplace agentic-procurement blog and AWS Partner Central AI-capabilities blog bodies could not be retrieved (page shell only); status of agentic procurement not verified.
- AWS AI Factories + Claude What's New page linked from the official briefing returned HTTP 404; status (orderable now vs. announced), pricing, countries and lead time rely on About Amazon wording and iTWire reporting.
- OpenAI models in AI Factories: About Amazon says 'for the first time' they can run on-prem; iTWire calls it a stated intention only. Not resolved.
- Bedrock Gateway and smart routing: no pricing, Regions or GA date published; smart-routing savings have no independent validation.
- AWS Greenlight: pricing, Regions and whether the preview is open or gated were not stated.
- 'Security Threat Check' for Bedrock Guardrails (reported by iTWire as a Day-4 item) and 'Package Hound' were not found in primary AWS sources.
- 'Cost-Optimized Agents' (briefing link text) resolves to the AgentCore cost-visibility What's New; no separate product found.
- AWS Ops Agent: GA date and pricing not found in primary docs (GA stated in keynote transcript and iTWire); exact date of the DevOps Agent -> Ops Agent rename not found. Well-Architected optimization WN URL returned 404; directed mitigation plans and specialist capabilities not fetched.
- CloudWatch Observations (preview) and several Amazon Connect Customer What's New items (AI case assistance, agent workspace, embedded guides, real-time data integration) were not fetched; details unverified.
- Amazon Nova: no Nova model, Nova Forge or Nova Act announcement was found in the window (Nova 2.5 Sonic launched 5 Oct 2026, pre-window). Searches for Nova Act/Nova Forge updates were not possible after the search quota ran out - absence is 'no public evidence found', not proof of none.
- No in-window announcements found for Amazon Q Developer, Amazon Q Business, HealthScribe/HealthLake/Connect Health, AWS Supply Chain or Amazon One; these may exist but could not be searched. Q Developer/Q Business appear superseded in AWS messaging by Kiro and AWS Quick (not verified).
- Ergo licence: secondary reports of a separate-agreement requirement for model-as-a-service hosts with >$20M revenue were not verified against the licence text. Knowledge cutoff differs between Bedrock card (May 2026) and Hugging Face card (June 2026).
- No independent third-party benchmark of Ergo (beyond leaderboard results AWS itself marks as independently run) or of Ergo Turbo throughput found as of 2026-12-05.
- AgentCore: exact customer count ('tens of thousands') and absolute agent counts not disclosed; AgentCore release notes give month-level dates only.
- Strands Box exact release date not pinned (Garman: 'a couple of weeks' before 1 Dec; a Linux-support post is dated 5 Nov 2026). The 28% token-efficiency claim for Strands is from iTWire, not a primary source.
- Shared Kiro Crew pricing and formal status (GA vs preview) not stated; Kiro pre:Invent posts (conductor mode, remote workspaces, long-running CLI) not individually fetched.
- SageMaker AI: no headline training, HyperPod or Unified Studio AI launches were found beyond asset cataloging and HyperPod node-management features; Ergo customization on SageMaker was stated but no SageMaker-specific announcement fetched.
- Google equivalents are from the agent's pre-mid-2026 knowledge and are marked UNKNOWN where Dec-2026 status could not be checked; the Google research agent should verify.
- Several stage numbers come from third-party transcripts (The Singju Post) rather than official AWS transcripts; marked confidence M.

---

## Sources

1. 2026 AWS re:Invent News Briefing: AI innovations, AWS news and launches (About Amazon). https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates (2026-12-03; accessed 2026-12-05)
2. Introducing Amazon Ergo (About Amazon / Amazon Frontier Model Research). https://www.aboutamazon.com/amazon-ergo (2026-12-01; accessed 2026-12-05)
3. Introducing Amazon Ergo (About Amazon, markdown edition). https://www.aboutamazon.com/md/amazon-ergo (2026-12-01; accessed 2026-12-05)
4. Amazon-FMR/Ergo model card (Hugging Face). https://huggingface.co/Amazon-FMR/Ergo (2026-12-01; accessed 2026-12-05)
5. Amazon Ergo-1.0 model card (Amazon Bedrock User Guide). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html (2026-12-01; accessed 2026-12-05)
6. Amazon releases its first open-weight model, Ergo (TechCrunch, Julie Bort). https://techcrunch.com/2026/12/01/amazon-releases-its-first-open-weight-model-ergo-to-protect-enterprise-exhaust/ (2026-12-01; accessed 2026-12-05)
7. AWS enters the open model game with launch of Ergo (Constellation Research, Larry Dignan). https://www.constellationr.com/insights/news/aws-enters-open-model-game-launch-ergo (2026-12-01; accessed 2026-12-05)
8. AWS unveils Amazon Ergo, a new open-weight AI model for agentic coding tasks (ITPro, Ross Kelly). https://www.itpro.com/artificial-intelligence/generative-ai/aws-unveils-amazon-ergo-a-new-open-weight-ai-model-for-agentic-coding-tasks (2026-12-01; accessed 2026-12-05)
9. Amazon Ergo is now available in Kiro (Kiro blog). https://kiro.dev/blog/ergo/ (2026-12-01; accessed 2026-12-05)
10. Kiro changelog. https://kiro.dev/changelog/ (2026-12-04; accessed 2026-12-05)
11. Kiro blog index. https://kiro.dev/blog/ (2026-12-05; accessed 2026-12-05)
12. Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman (The Singju Post). https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/ (2026-12-01; accessed 2026-12-05)
13. AWS re:Invent 2026 Data & AI Keynote w/ Dr. Swami Sivasubramanian (Transcript, The Singju Post). https://singjupost.com/aws-reinvent-2026-data-ai-keynote-w-dr-swami-sivasubramanian-transcript/ (2026-12-02; accessed 2026-12-05)
14. 31 Announcements from Matt Garman's AWS re:Invent 2026 Keynote (Logicata). https://www.logicata.com/blog/31-announcements-aws-reinvent-2026-keynote/ (2026-12-01; accessed 2026-12-05)
15. AWS re:Invent 2026: Announcement Tracker and Day-by-Day Keynote Guide (jamesm.blog). https://jamesm.blog/news/aws-reinvent-2026-announcements/ (2026-12-02; accessed 2026-12-05)
16. AWS re:Invent 2026 live blog (ITPro, Ross Kelly). https://www.itpro.com/it-infrastructure/live/aws-re-invent-2026-all-the-news-updates-and-announcements-from-the-day-one-keynote (2026-12-02; accessed 2026-12-05)
17. AWS re:Invent 2026 day 3: Claude goes on-premises... (iTWire). https://itwire.com/business-it-news/data/aws-re-invent-2026-day-3-claude-goes-on-premises-aurora-learns-to-branch-and-swami-sivasubramanian-says-agents-are-built-on-data (2026-12-03; accessed 2026-12-05)
18. AWS re:Invent 2026 wrap: AI agents get a home, a budget, a rulebook and a security guard (iTWire). https://itwire.com/business-it-news/data/aws-re-invent-2026-wrap-ai-agents-get-a-home-a-budget-a-rulebook-and-a-security-guard (2026-12-04; accessed 2026-12-05)
19. New cost controls and smart routing in Amazon Bedrock (About Amazon). https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs (2026-12-01; accessed 2026-12-05)
20. Amazon Bedrock Gateway and smart routing are now available in gated preview (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/ (2026-12-01; accessed 2026-12-05)
21. AI cost governance in AWS Billing and Cost Management (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/ (2026-12-01; accessed 2026-12-05)
22. AWS Greenlight lets organizations trust AI agents with their most complex work (About Amazon). https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents (2026-12-01; accessed 2026-12-05)
23. AWS IAM agent and workload identity (preview) (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/ (2026-12-01; accessed 2026-12-05)
24. Amazon EKS supports IAM for agents (preview) (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/eks-supports-iam-for-agents-preview/ (2026-12-01; accessed 2026-12-05)
25. Claude Managed Agents for Amazon Bedrock now available in preview (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/ (2026-12-01; accessed 2026-12-05)
26. AWS and Anthropic extend partnership... Claude on-premises via AI Factories (About Amazon). https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents (2026-12-02; accessed 2026-12-05)
27. New ways to build with Claude on AWS (Anthropic). https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws (2026-12-02; accessed 2026-12-05)
28. AWS is making Anthropic Claude available on-premises for the first time (TechCrunch, Julie Bort). https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/ (2026-12-02; accessed 2026-12-05)
29. AWS and OpenAI partner to help enterprises secure, build, and scale AI (About Amazon). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai (2026-12-02; accessed 2026-12-05)
30. Document history for the Amazon Bedrock User Guide. https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html (2026-12-01; accessed 2026-12-05)
31. Amazon models in Amazon Bedrock (model cards index). https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards-amazon.html (2026-12-05; accessed 2026-12-05)
32. Nova 2.5 Sonic model card (Amazon Bedrock User Guide). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html (2026-10-05; accessed 2026-12-05)
33. Document history for the Amazon Nova 2.0 Developer Guide. https://docs.aws.amazon.com/nova/latest/nova2-userguide/doc-history.html (2026-08-06; accessed 2026-12-05)
34. Amazon Overhauls AI Strategy as Flagship Nova Models Wind Down (GuruFocus via Yahoo Finance, citing Business Insider/Reuters). https://finance.yahoo.com/technology/ai/articles/amazon-overhauls-ai-strategy-flagship-174413868.html (2026-07-28; accessed 2026-12-05)
35. Release notes for Amazon Bedrock AgentCore. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html (2026-12-05; accessed 2026-12-05)
36. Amazon Bedrock AgentCore payments supports agentic e-commerce (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/ (2026-11-29; accessed 2026-12-05)
37. Simplified external tool integration for AgentCore harness (public preview) (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-connections-preview/ (2026-11-29; accessed 2026-12-05)
38. Amazon Bedrock AgentCore adds cost visibility (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/ (2026-12-01; accessed 2026-12-05)
39. Amazon CloudWatch Omni: agent experiments, agent cost and SLOs (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/cloudwatch-omni-agent-observability-v2/ (2026-12-01; accessed 2026-12-05)
40. Amazon CloudWatch Observations (preview) (AWS What's New) [not fetched]. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-observations-preview/ (2026-11-30; accessed 2026-12-05)
41. AWS Forward Deployed Engineering Competency for Services Partners (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/fde-competency-services-partners/ (2026-11-29; accessed 2026-12-05)
42. Amazon SageMaker AI asset cataloging in AWS Glue Data Catalog (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/sagemaker-ai-asset-cataloging/ (2026-11-29; accessed 2026-12-05)
43. Amazon SageMaker HyperPod release notes. https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-release-notes.html (2026-11-20; accessed 2026-12-05)
44. AWS Continuum now provides end-to-end security for AI agents and software at machine speed (About Amazon). https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents (2026-12-01; accessed 2026-12-05)
45. AWS Continuum for agents (gated preview) (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/aws-continuum-for-agents-gated-preview/ (2026-12-01; accessed 2026-12-05)
46. Project C2: new AWS technique spots the rare bugs the most advanced models miss (About Amazon). https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss (2026-11-30; accessed 2026-12-05)
47. Shared Kiro Crew (About Amazon). https://www.aboutamazon.com/news/aws/kiro-crew-shared-ai-agent-enterprise (2026-11-30; accessed 2026-12-05)
48. Shared Kiro Crew: one AI agent workspace for your whole team (Kiro blog). https://kiro.dev/blog/crew-for-teams/ (2026-11-30; accessed 2026-12-05)
49. Introducing Kiro for VS Code (Kiro blog). https://kiro.dev/blog/kiro-for-vs-code/ (2026-11-20; accessed 2026-12-05)
50. Benchmarking coding agents on the work developers bring to Kiro (KiroBench) (Kiro blog). https://kiro.dev/blog/kirobench/ (2026-11-25; accessed 2026-12-05)
51. AWS Quick's new AI-native productivity tools transform how work gets done (About Amazon, Jigar Thakkar). https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work (2026-11-30; accessed 2026-12-05)
52. Quick Docs (Preview) (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-docs-preview/ (2026-11-29; accessed 2026-12-05)
53. AWS Quick proactive capabilities (preview) (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-proactive-capabilities/ (2026-11-30; accessed 2026-12-05)
54. AWS Quick for industry verticals (preview) (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-for-industry-verticals-preview/ (2026-11-29; accessed 2026-12-05)
55. AWS Quick and Kiro integration and a shared license (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-kiro-integration-shared-license/ (2026-11-30; accessed 2026-12-05)
56. Amazon WorkSpaces agentic capabilities (Preview) (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-workspaces-agentic-preview/ (2026-11-29; accessed 2026-12-05)
57. Amazon Connect Customer new agentic AI capabilities (About Amazon). https://www.aboutamazon.com/news/aws/amazon-connect-new-agentic-ai-capabilities (2026-11-30; accessed 2026-12-05)
58. Amazon Connect Customer chat with your data (manager assist) GA (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-connect-customer-chat-with-data-ga/ (2026-11-29; accessed 2026-12-05)
59. Amazon Connect Customer attributes evaluation scores to self-service AI agents (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-connect-customer-attributes-evaluation-scores-self-service-ai-agents/ (2026-11-29; accessed 2026-12-05)
60. AWS Transform for mainframe modernization build agent (preview) (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/11/aws-transform-mainframe-build-agent/ (2026-11-29; accessed 2026-12-05)
61. Cognition launches Devin in AWS Transform (Amazon press release). https://press.aboutamazon.com/aws/2026/12/cognition-launches-devin-in-aws-transform-to-help-enterprises-modernize-more-software-at-scale (2026-12-02; accessed 2026-12-05)
62. AWS Ops Agent (formerly AWS DevOps Agent) supports constellations (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-constellations/ (2026-12-02; accessed 2026-12-05)
63. AWS Ops Agent code change risk analysis is now generally available (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/ops-agent-code-change-analysis/ (2026-12-02; accessed 2026-12-05)
64. AWS Ops Agent for FinOps (preview), formerly AWS FinOps Agent (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-finops/ (2026-12-02; accessed 2026-12-05)
65. AWS Cloud WAN Policy Dry Run with AWS Ops Agent for networking (preview) (AWS What's New). https://aws.amazon.com/about-aws/whats-new/2026/12/announcing-AWS-ops-agent-for-networking-preview/ (2026-12-02; accessed 2026-12-05)
66. TUI puts agentic AI to work across its business with AWS Quick and Kiro (Amazon press release). https://press.aboutamazon.com/aws/2026/11/tui-puts-agentic-ai-to-work-across-its-business-with-aws-quick-and-kiro (2026-11-30; accessed 2026-12-05)
67. 3M expands its collaboration with AWS to scale enterprise AI (Amazon press release). https://press.aboutamazon.com/aws/2026/12/3m-expands-its-collaboration-with-aws-to-scale-enterprise-ai (2026-12-03; accessed 2026-12-05)
68. New AWS research shows that AI systems are the fastest-growing target for threat actors (About Amazon). https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence (2026-12-03; accessed 2026-12-05)
69. Amazon launches Discovery Labs to find new materials faster (About Amazon). https://www.aboutamazon.com/news/aws/amazon-discovery-labs-ai-robotics-materials-research (2026-12-01; accessed 2026-12-05)
70. Strands Box (Strands Agents site). https://strandsagents.com/box/ (2026-11-05; accessed 2026-12-05)
71. Strands Agents site. https://strandsagents.com/ (2026-12-05; accessed 2026-12-05)
72. AWS Context now generally available with free graph creation (About Amazon). https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation (2026-12-01; accessed 2026-12-05)
73. AWS Marketplace helps humans and agents buy, deploy, and transact (AWS Marketplace blog) [body not retrievable]. https://aws.amazon.com/blogs/awsmarketplace/aws-marketplace-helps-humans-and-agents-buy-deploy-and-transact/ (2026-11-30; accessed 2026-12-05)
