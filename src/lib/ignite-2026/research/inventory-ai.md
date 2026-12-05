# Microsoft Ignite 2026 — AI announcement inventory (agent `inventory-ai`)

As of 2026-12-05. Independent analysis from public sources only. Labels and statuses follow `SCHEMA.md`. Every record is in `inventory-ai.json` (ids IG-AI-001 to IG-AI-070, plus `facts` and `gaps`). Frontier-program early access is treated as PRIVATE-PREVIEW.

**Event facts (FACT, H).** Microsoft Ignite 2026 ran 17–20 Nov 2026 in San Francisco and online. Satya Nadella gave the opening keynote on 17 Nov with Judson Althoff, and Publicis CEO Arthur Sadoun appeared as a guest [1][2][10]. Nadella opened by apologising for the major Microsoft 365 outage of the previous week [9]. The Book of News has seven sections: Azure, Microsoft Foundry, GitHub, Microsoft Copilot, Microsoft Edge, Microsoft IQ and Security/Windows [1].

**Scope.** This file covers models, Foundry, Copilot, coding, Windows, business apps, contact centre and AI-specific governance, from 3 Nov to 20 Nov 2026. Pre-window items that Microsoft re-announced or relied on at Ignite are flagged `pre-Ignite`: GitHub Universe (28 Oct), the Copilot pricing change (25 Sep) and Agent 365 GA (1 May). Compute, silicon, databases, Fabric and security products belong to `inventory-infra` and appear here only where they are agent-specific.

---

## 1. Executive read-out

1. **Microsoft is now a model maker, not only a reseller.** Microsoft AI released "seven new world-class models", all pitched on price-performance against OpenAI and Anthropic [3]:
   - MAI Code 2 and Code 2 Flash for coding, MAI Cyber 2 Flash for security, and MAI Image 2.7 and 2.7 Flash for images.
   - MAI Realtime 1 for speech, and MAI Transcribe 2 inside Dragon Copilot.
   - Microsoft-Decision-1.1 (GA), which routes requests and makes low-cost decisions.

   MAI Code 2 is GA inside GitHub Copilot. Microsoft claims it gives "98% of the performance of GPT-6.1 Sol at 40% of the price, and 96% of Claude Opus 5.5's performance at just 5% of the price" [3] (MSFT-CLAIM, no independent benchmark found). Microsoft also offers **MAI Licensed Weights**: customers can tune a frontier MAI model on their own data and run it in their own Azure tenancy [3].
2. **Microsoft built its routing model on Google's open model.** Microsoft-Decision-1.1 routes requests in Copilot and sets reasoning effort in Cowork. It is built on "a mid-sized mixture-of-experts model, Gemma 4 26B A4B" [5] (FACT, H). Microsoft says it reached >4,000 customers in about five weeks and prices it from $0.042 per 1M input tokens [5][7].
3. **Copilot is repositioned as "the new operating system for work".** Microsoft now calls the product the "new Copilot". Its parts and status [2][4]:
   - GA: Home, which combines Chat and Cowork; Office in Copilot (full Word, Excel and PowerPoint inside the Copilot app); and Copilot Managed Runtime.
   - Frontier only: Autopilot, an always-on agent with its own Entra Agent ID; Workspaces, which evolved from Copilot Notebooks; and Today.
   - Copilot Code is in Frontier now, with GA planned for December.

   The advanced features are metered in **Copilot Credits at $0.01 each**, in addition to the per-user licence [19][20]. On stage, Microsoft priced 10,000 credits at about $100 [10].
4. **Microsoft IQ is GA with no new SKU.** It is mostly a repackaging: Work IQ, Fabric IQ, Foundry IQ and Web IQ were already shipping, and Microsoft IQ adds >350 third-party connectors and "business plugins" (Frontier) on top [6]. Two parts are new:
   - Web IQ, a grounding API, is now open to every Azure customer from $1 per 1,000 calls.
   - Business plugins can also be used by ChatGPT and Claude. This points Microsoft's context layer at rival assistants.
5. **Foundry concentrated on "continuous improvement" and production runtime, not breadth.** [7]
   - GA: Insights, multi-turn evaluation, Agent Optimizer, hosted agents, voice agents, Browser Automation, Managed Compute, AI Gateway and the Foundry Dev Pack.
   - Preview: Programmed Training (SFT and RL on open weights), human annotation, the model router's Auto mode, and cost controls.
   - New third-party models: **GPT-6.2 (Astra, Sol)**, announced on stage as GA [9][11]; **Claude Fable 5.2** the week before (Anthropic-hosted, $8/$40 per 1M tokens) [25]; and Meta Muse models "coming soon" [7].
6. **Partners and ecosystem.**
   - Salesforce (branded "Copilotforce"): Salesforce in Copilot is in preview, Sales Cloud in Teams is in pilot, and zero-copy data runs with Fabric [1][21].
   - Contact Center Intelligence is GA. It layers Microsoft voice and digital agents over Genesys and other contact-centre platforms instead of replacing them [21].
   - Agent 365 now shows agents from Anthropic, Databricks, OpenAI and Salesforce [4].
7. **Gaps.**
   - Agents built into Windows 11, promised at Ignite 2025, are "still coming" [18]. Ignite added containment pieces (MXC process containers in preview, micro-VMs experimental) and a Hybrid Intelligence developer preview [17].
   - The Book of News has no Microsoft Agent Framework or Copilot Studio headline. The Copilot Studio refresh shipped in August [see gaps].
   - Microsoft again gave no paid Copilot seat count [22].

**What Microsoft got right (INDEPENDENT reading).**
- The governance and cost story (Agent 365 cost management, Foundry cost controls, Copilot credit budgets) answers the main enterprise objection to agents, which is uncontrolled spend. Analysts and practitioners quoted by InfoQ and CX Today recognised this [11][21].
- Openness is also a strength. Microsoft offers Claude and GPT side by side in Copilot, lets business plugins serve ChatGPT and Claude, and integrates Salesforce and Genesys rather than displacing them.

**What is weaker.**
- Most new Copilot experiences are Frontier-only, and pricing for Autopilot, Workspaces and Copilot Code is not published [4][37].
- The Register called trust "missing in action" [9]. Thurrott expects seamless Windows agents "late 2027 at the earliest" [18].

---

## 2. Headline numbers used at or around Ignite (all MSFT-CLAIM unless marked)

| # | Claim | Source |
|---|---|---|
| F-001 | "50 million agents" (50M+) managed through Agent 365 (Nadella keynote) | [10][32] |
| F-002 | >11,000 models in the Foundry catalog; the model router covers the "top 50" and is "up to 65%" cheaper | [1][10] |
| F-003 | Microsoft-Decision-1.1: >4,000 customers in about 5 weeks since preview. The blog says it is "50x faster and 79x cheaper than GPT-6.1 Sol"; a stage recap says "10x faster and 200x cheaper than large LLMs" (inconsistent framing) | [3][5][10] |
| F-004 | "nearly 80% of the Fortune 500 companies use Cowork" | [4] |
| F-005 | Lilly: >5,000 people use Copilot Cowork monthly | [4] |
| F-006 | Volkswagen Group: >330,000 employees equipped with Copilot (announced 21 Oct) | [2][29] |
| F-007 | Estée Lauder: Copilot expanded to >14,000 people | [2] |
| F-008 | FY27 Q1 (28 Oct): Foundry has >120,000 customers and Foundry revenue more than tripled y/y | [22] |
| F-009 | FY27 Q1: Copilot daily users up about 50% q/q and >5x y/y; customers with >50,000 seats up >8x y/y; **no paid seat count disclosed** (FACT that it was not disclosed) | [22][23] |
| F-010 | FY27 Q1: customers consuming Copilot Credits up >75% q/q | [22] |
| F-011 | Copilot Credits list at $0.01 each (FACT). On stage, 10,000 credits ≈ $100; Judson Althoff's two-hour keynote build used about 10,000 credits; a Chevron session used about 4,500 credits (≈$45) | [10][20] |
| F-012 | GitHub (Universe, 28 Oct): >225M developers; >40% of PRs began with an agent draft in September (17% in March); 110M agent-started drafts in September | [12] |
| F-013 | GitHub: 5,000 concurrent agents on one repository at 7,200 commits per second (keynote demo) | [10] |
| F-014 | Dragon Copilot Transcribe on MAI Transcribe 2: 10M patient encounters per month, "a third of US physicians", multilingual error rate halved | [3][28] |
| F-015 | AT&T: >60,000 agents; a tuned MAI model beat GPT-6.1 Sol at 1/50 of the cost | [3][10] |
| F-016 | Alaska Airlines Foundry demo: accuracy rose from 87% to 94% to 97% while cost fell to about 1/227; about $2.17M annual saving | [10] |
| F-017 | BlackRock (Dynamics 365 + Copilot): quota attainment rose from 73% to 81% in two weeks | [10] |
| F-018 | Microsoft 365 holds >19.5 EB of data; 90B emails, 15B Teams messages and 10B new files are added each week | [4] |
| F-019 | Corporate AI spend "doubled in a year", with >80% outside the IT budget; a GigaOm study (commissioned, per the blog) puts Copilot 84% cheaper than Claude and 63% cheaper than ChatGPT for everyday users | [4] |
| F-020 | MDASH shipped fixes for >1,100 vulnerabilities in October 2026, "more than in all of 2025" | [17] |
| F-021 | FY27 Q1 revenue $92.3B (+19%); Microsoft Cloud $63.9B (+30%); capex $45.2B (FACT, from earnings) | [22][23] |

**Customers on stage or in the keynote materials**

| Customer | What they did | Stage |
|---|---|---|
| Publicis Groupe | CEO Arthur Sadoun said change management was the hardest part. Employees build custom AI skills in Microsoft IQ. | Unclear |
| Chevron | Used Cowork to draft engineering design standards, cutting months to minutes; about $200k saved | Production use claimed |
| BlackRock | Dynamics 365 agents with human approval of customer emails | Unclear |
| Accenture | "Customer zero" and design partner for Copilotforce; 800k Teams users | Pilot |
| Unilever | Records agent decisions in IQ and reuses them | Unclear |
| Alaska Airlines | ATA-code accuracy raised with Foundry optimisation and training | Demo |
| AT&T | Custom MAI 5G model; Agent 365 cost forecasting | Production claimed |
| BNY | Exploring Project Perception; first agent-negotiated US Treasury trade | Pilot |
| Others | DocuSign and Rakuten built custom models. Adobe and Sports Illustrated use MAI Image 2.7. Epic and Xbox use MAI models. Visa is a sales pilot. | Unclear or pilot |

Sources: [2][3][4][10][21]. The production status of most of these customers is not independently verified.

---

## 3. Models

**OpenAI.**
- **GPT-6.2 (Astra and Sol).** Nadella announced it on stage: "We are very excited to bring GPT 6.2 to Foundry" [9]. InfoQ reports both GA in Foundry, with Global Standard in 28 regions [11], and the Foundry catalog lists `gpt-6.2-sol` [26]. Status is GA (FACT, M). We found no Microsoft blog post giving price or regions. A third-party aggregator lists OpenAI API pricing of $2/$10 per 1M tokens for Astra (L) [27].
- **Earlier generations.** GPT-5.6, GPT-6 Astra, GPT-6 Sol and GPT-6 Luna were already GA in Foundry before the window. On 11 Nov, Content Understanding added GPT-5.6, GPT-6 and GPT-6.1 [8].
- **Smaller items.** gpt-oss-120b is a launch model for Programmed Training [7]. `gpt-realtime-2.1` is the judge model for the new audio evaluators [7].
- **No Ignite-window news for Sora or new o-series models.**
- **Google equivalent:** the Gemini 4 family is GA on Agent Platform: Carbon (11-10), Hydrogen (11-12) and Neon (11-18, gated "verified enterprise customers in select regions") [G1][G2].

**Anthropic.**
- **Claude Fable 5.2 and Claude Mythos 5.2.** Anthropic announced both on 9 Nov [G1]. They are available in Microsoft Foundry, hosted by Anthropic, with Fable 5.2 at $8/$40 per 1M tokens [25].
- **Fable 5.2 in Copilot.** It is rolling out to eligible users in Copilot Cowork and Copilot Studio, and admins control access in the Microsoft 365 admin center [35]. Nadella cited "Fable 5.2 released last week" on stage [10].
- **Model choice in Copilot.** Users can pick OpenAI or Anthropic models manually, subject to organisation policy [4]. The licence includes GPT-5.6 and Sonnet 5, and Opus 5 "with limits". "Frontier models such as Fable and Astra" are billed in Copilot Credits [19].
- **Model router.** The router now exposes a Messages API for Claude deployments [7].
- **Google equivalent:** Fable 5.2 landed on Agent Platform the same day Anthropic announced it (11-09). Mythos 5.2 does not appear on the Vertex partner price list [G1][G3].

**Microsoft first-party (MAI and Microsoft-* models)** [3][5][7]. Rows are listed from highest to lowest materiality.

| Model | Status | Price | Key MSFT-CLAIM |
|---|---|---|---|
| MAI Code 2 | GA in GitHub Copilot; "coming soon" to Foundry | ~40% of GPT-6.1 Sol per task (promotional) | 98% of GPT-6.1 Sol and 96% of Claude Opus 5.5 on a four-benchmark average; 64% blind preference for front-end work. Microsoft says it is "not tuned for long-horizon agentic work" |
| MAI Code 2 Flash | GA in GitHub Copilot; limited-access preview in Foundry | ~5¢ per task (promotional); ~65% of GPT-6 Luna's price | Comparable to GPT-6 Luna and Claude Haiku 5.5 |
| Microsoft-Decision-1.1 | GA (Foundry, OpenRouter, Vercel) | From $0.042 per 1M input tokens | AA Decision Index v2.1 score of 68; built on Gemma 4 26B A4B |
| MAI Image 2.7 / 2.7 Flash | Public preview in Foundry | ~$35 and ~$10 per 1,000 images | #1 for image editing on Artificial Analysis; 1/5 the price of GPT Image 2.6 |
| MAI Cyber 2 Flash | Preview, only inside Codename MDASH | Output tokens 86% cheaper than Cyber 1.1 Flash | Beats GPT-6 Astra on CyberGym-E2E at <2% of the cost |
| MAI Realtime 1 | Try in MAI Labs; interest form | From $0.01 per audio minute | Beats GPT-Realtime 2.1 |
| MAI Transcribe 2 (in Dragon Copilot Transcribe) | GA inside Dragon Copilot | ~$0.10 per audio hour, introductory (secondary source) [28] | 5.2% WER across 60 languages (FLEURS) [28] |
| Microsoft Realtime Flash 1; Microsoft-Retriever-1 | Public preview | Voice Live Lite pricing; not published | Retriever uses 32% fewer input tokens than BM25 |
| MAI Licensed Weights; Custom Models | ANNOUNCED-UNDATED, delivered through "Frontier Company" | Not published | AT&T custom model |

Maia 200 now runs the largest MAI models and delivers 1.7x more tokens per watt [3]. That hardware belongs to `inventory-infra`.

**Other providers.**
- **Meta:** Muse Wonder, Muse Spark 1.3 and Muse Ember are "coming soon" to Foundry. Nadella said Meta's latest models "are all coming to Foundry" [7][10].
- **fal:** video models (Kling, LTX, MiniMax) are in preview [1][7].
- **Baseten:** now serves models on Foundry, in public preview by request, serverless and pay-as-you-go [1][7].
- **Programmed Training launch models:** Qwen3.8-27B, Qwen3.6-35B-A3B and Muse-Glimmer-30B [7].
- **No Ignite-window announcements found** for xAI, Mistral, DeepSeek, Cohere or Phi.

---

## 4. Microsoft Foundry (model and agent platform)

**Name.** The product is "Microsoft Foundry", the name Microsoft has used since Ignite 2025 (FACT, H) [7].

- **Continuous improvement** [1][7]:
  - GA: Insights (clusters production traces into findings, including LangGraph and CrewAI agents), multi-turn evaluation, and Agent Optimizer (GA since October).
  - Preview: human annotation (judge alignment rose from 65% to 81%, MSFT-CLAIM), rubric evaluators, Decision-1 as judge (~$0.12 per 1,000 calls), skill optimisation, and audio evaluators for voice agents.
- **Training** [7]:
  - Managed Training is the new name for managed fine-tuning (REBRAND).
  - Programmed Training (custom SFT and RL loops on open weights, serverless, billed per token) is in public preview.
  - RL Environments are in private preview.
- **Model infrastructure** [7][8]:
  - Managed Compute is GA: 150+ open models on dedicated GPUs.
  - Model router "Auto" is in preview across 32 regions, with a pool of 45 models from seven providers.
  - AI Gateway is GA as a standalone product.
- **Foundry Agent Service** [7][8]:
  - GA: hosted agents with enterprise networking, external-agent registration, voice agents (Teams Phone, Twilio, Genesys, SIP), and Browser Automation (GA since 19 Oct).
  - Toolboxes give versioned tool collections behind one MCP endpoint. Its A2A tool is GA for prompt agents. Snowflake, MongoDB and Databricks are new in the tool catalog.
  - Autonomous agents with Entra agent user accounts and Microsoft 365 accounts are in preview with Frontier licensing.
  - Hermes Enterprise is "coming soon".
- **Developer tooling** [7][8][15][16]:
  - Foundry Dev Pack and the Foundry CLI (`azd ai`) are GA.
  - Microsoft Copilot SDK 2.0 is GA. It is the renamed GitHub Copilot SDK (renamed 28 Oct) with a native Rust runtime in six languages. Microsoft says a warm turn fell from 5.25 s to 55.3 ms (MSFT-CLAIM, from a single workload).
- **Governance and cost** [7]:
  - Preview: Fleet and Operations, agent controls, cost views and cost budgets. Budgets cover GPT and o-series tokens only, not tools, hosted compute or provisioned throughput.
  - Private preview: guardrails with custom rules.
- **Deployment targets** [7][11]:
  - Foundry on AKS: limited preview for open-weight models and hosted agents; hosted agents target public preview in early December.
  - Foundry Local on Azure Local: GA.
- **Not announced.** We found no Ignite 2026 announcement for **Microsoft Agent Framework**. Its status should be checked separately (gap).
- **Google equivalent.** Gemini Enterprise Agent Platform (formerly Vertex AI; Agent Runtime, Memory Bank, Agent Gateway and Registry GA 06-18; computer use GA 10-30) [G1].

## 5. Microsoft IQ (enterprise context)

- **Microsoft IQ** is GA with "no new SKU or subscription" [1]. It is an umbrella over Work IQ, Fabric IQ, Foundry IQ, Web IQ and >350 third-party connectors, reachable over MCP [6][7]. This is largely REBRAND-REPACKAGE. The new parts are below.
- **Business plugins** (Frontier) package context and skills for reuse across Microsoft Copilot, GitHub Copilot, Foundry, ChatGPT and Claude [6].
- **Work IQ** [6]:
  - GA: grounding in CRM and ERP records, the Retrieve API, real-time meeting context, long-running tasks with A2A, granular MCP policies, and OpenAI and Anthropic plugins. The Book of News instead calls the OpenAI and Anthropic plugins "coming soon" [1]; this conflict is logged.
  - Preview: Memory, Office content creation, and Listen event subscriptions.
- **Foundry IQ** [6][7]:
  - Preview: knowledge graphs and Microsoft-Retriever-1.
  - GA: SharePoint indexed knowledge source.
  - Serverless GA in December 2026; Managed Foundry IQ reaches all projects in December 2026.
- **Fabric IQ** [6]:
  - GA: Power BI semantic models in Copilot.
  - Preview: Fabric IQ in Excel, and connectors for ChatGPT and Claude.
- **Web IQ** is GA for all Azure customers, with no waitlist, from $1 per 1,000 calls [6][7]:
  - GA: Places (207.5M entities), Weather, and health-aware ranking.
  - Private preview: Commerce (>40B listings) [1].
- **Customer:** AEMO built NEM-GEM in under 12 weeks [6].
- **Google equivalent:** Gemini Enterprise data stores and connectors, including an M365 data store (11-19), and Grounding with Google Search on Agent Platform [G4].

## 6. Microsoft Copilot (formerly branded Microsoft 365 Copilot)

**Naming.** In August 2026 the Microsoft 365 Copilot app was renamed the "Microsoft Copilot" app (FACT, M) [31]. The Ignite Book of News section is titled "Microsoft Copilot" [1].

- **Home (Chat + Cowork)** is GA. Cowork handles multistep workflows. Microsoft claims "nearly 80% of the Fortune 500 companies use Cowork" [4].
- **Office in Copilot** is GA. Word, Excel and PowerPoint, including co-authoring, run inside the Copilot app and are included in the subscription with no metering [1][4].
- **Autopilot** is rolling out to Frontier customers (PRIVATE-PREVIEW). It is a long-running agent with its own Entra Agent ID and a named human manager. It is metered in Copilot Credits, and "final pricing and packaging" will be confirmed later [4][37].
- **Copilot Workspaces** is in Frontier. It is a shared space for people and agents and grew out of Copilot Notebooks (INCREMENTAL, with elements of a rebrand) [1][4].
- **Copilot Code** is in Frontier on Windows, web, iOS and Android, with a local sandbox on Windows. It builds apps, dashboards and widgets from natural language. GA is planned for December [1][4][11].
- **Copilot Managed Runtime** is GA. It hosts generated apps inside the customer's tenant [1][4].
- **Today** is in private preview (Frontier):
  - Brief is included with the licence.
  - Feed consumes Copilot Credits.
- **Auto routing.** The model and reasoning effort are chosen per task, using Decision-1.1. Auto recommendations are GA; Auto in Cowork is in Frontier [1][4][5].
- **Declarative agents in Cowork:** private preview [1].
- **Plugin catalog and unified plugin registry.** Industry skill sets cover 44 sales, 13 service, 30 finance and >20 legal skills [4].
- **Pricing.** On 25 Sep, Microsoft said Copilot would "combine predictable per-user pricing with usage-based pricing" [19]:
  - The user licence covers "everyday AI".
  - Cowork, Code, Autopilot and frontier models are billed in Copilot Credits at $0.01 each [19][20].
  - Usage-based billing stays off until an admin creates a spending policy.
- **Not announced as separate items:** Researcher, Analyst, Agent Mode, Office Agent and Copilot Notebooks. They appear to be folded into Cowork, Office in Copilot and Workspaces (HYPOTHESIS, L; gap).
- **Google equivalent:** Gemini Enterprise ("Gemini for business") and Workspace with Gemini. Claude Opus 5.5 and Sonnet 5.5 have been selectable in the Gemini Enterprise app since 10-15. Gemini Notebook for business was renamed on 11-12 [G4][G5].

## 7. Business applications, Salesforce and contact centre

- **Dynamics 365 plugins in Copilot** are GA: Sales, Customer Service, and ERP/Finance & Operations. They add 57+ skills, and the Spataro blog says >100 [1][4][21].
- **Microsoft–Salesforce "Copilotforce"** [1][21]:
  - Salesforce in Copilot is in preview (38+ sales skills).
  - Sales Cloud in Teams is in pilot.
  - Salesforce Data 360 ↔ Fabric zero-copy federation is GA.
  - Accenture is "customer zero".
- **Dynamics 365 Activate** offers agentic migration from Salesforce CRM (GA). SAP ECC discovery is rolling out, in private preview per CX Today [1][21].
- **Contact Center Intelligence** is GA. It puts Microsoft voice and digital agents on top of an existing contact-centre platform: Genesys Cloud integration, a universal connector, QA dashboards and voice biometrics [21]. Agent Accounts reach public preview in December [21].
- **Assessment (INDEPENDENT).** CX Today says Microsoft "just made the best argument yet for not replacing anything", but asks who owns a failure that spans vendors [21].
- **Google equivalent:** Gemini Enterprise for Customer Experience (formerly Customer Engagement Suite). Its GA scope was not verified [G4].

## 8. Agent 365 and agent governance (AI-specific; security products owned by `inventory-infra`)

- **Agent 365 baseline (pre-Ignite).** GA since 1 May 2026 at $15 per user per month, and included in Microsoft 365 E7 at $99 [24].
- **Agent 365 Business Analytics** (links AI spend to outcomes) rolled out in "Frontier Public" [4][10].
- **Cost Management / FinOps for AI** is in preview for admins, with forecasting in Frontier. Spend delegation and cost visibility for non-Microsoft agents arrive in December [1][10].
- **Governance additions** [1][4]:
  - GA: plugin and skill governance.
  - Preview: MCP server governance (Azure AI Gateway, LiteLLM), local and shadow agent governance, and Dynamic Agent Risk (with Check Point, Cyera, Darktrace and Zenity).
  - Private preview in December: the action center.
  - Agent 365 now sees Anthropic, Databricks, OpenAI and Salesforce agents.
- **AI-agent security items** (detail is owned by the sibling agent) [1][11]:
  - Entra Agent ID for discovered local agents (Claude Code, GitHub Copilot CLI) and for Autopilot agents: preview.
  - Microsoft MCP Server for Enterprise: GA.
  - Entra MCP Firewall: preview.
  - Defender runtime protection for local AI agents: GA, requires Defender for Endpoint P2.
  - Microsoft Perception (formerly Project Perception, specialist security agents on MAI Cyber): GA.
  - Codename MDASH: preview.
- **AI Transparency Initiative.** Announced with about 40 partners and tied to NIST agent standards (ANNOUNCED-UNDATED) [10][32].
- **Google equivalent:** Agent Gateway, Agent Registry and Agent Observability (GA 06-18), plus Agent Gateway for cross-cloud governance of agents on EKS and AKS (Limited Preview 11-11) [G1].

## 9. Coding and the software lifecycle

- **GitHub Universe 2026 (28 Oct, pre-Ignite)** [12][13][14]:
  - **Copilot Fusion** is GA on all Copilot plans. It routes and combines models by effort tier (Standard, High, Max). Microsoft claims Fusion Max is within two points of Claude Opus 5.5 Max at half the cost.
  - Packaging: "Copilot for Enterprise" includes all features, paid with AI credits.
  - Also launched: the GitHub Copilot app, automations, and code review Max.
  - GitHub Copilot has used usage-based billing since 1 June 2026. Business stays at $19 per user per month with 1,900 AI credits included [33].
- **At Ignite** [3][10][11][17]:
  - MAI Code 2 and Code 2 Flash are GA in GitHub Copilot.
  - Copilot Fusion with local models (MAI Code 1.1 Flash) is in preview on Hybrid Intelligence PCs.
  - The GitHub Copilot app supports Azure DevOps repositories.
- **GitHub Copilot modernization** [1]:
  - GA: rulebooks and BYOM.
  - Preview: app and database modernization, and BizTalk-to-Logic Apps migration.
  - It is bundled with Azure Catalyst, which is owned by `inventory-infra`.
- **Azure SRE Agent:** new preview features (customer-managed keys, Entra Agent ID, cross-agent communication) [1][11].
- **Visual Studio and VS Code:** no headline Ignite announcement found. One secondary source says VS Code's old local agent harness was deprecated in favour of SDK 2.0, with February 2027 as the cut-off; this is unverified (L).
- **Google equivalent:** Google Antigravity (app, CLI, IDE extensions, SDK; from $30 per seat). Gemini Code Assist stopped selling on 2026-10-09 [G6][G7].

## 10. Windows, devices and Edge

- **Hybrid Intelligence on Windows** is in developer preview through the GitHub Copilot app, CLI and VS Code. It runs on NVIDIA RTX Spark and AMD Ryzen AI Max / Max 400 PCs [17][18]. A pilot includes Adobe, Autodesk, Dell, HP, Insight, NVIDIA and PwC [17].
- **Copilot on Copilot+ PCs** will gain local context, local actions (file management, PC diagnostics) and local models, "coming soon". Copilot in Windows Search is rolling out to Windows Insiders [1][17][18].
- **Microsoft Execution Containers (MXC)** have been GA since October [17]:
  - Adopters: OpenAI (on by default in Codex), Meta (tens of thousands of devices), and Anthropic, Box, Perplexity and Replit among 20+ builders.
  - New at Ignite: process containers in preview, learning and permissive modes GA, and local micro-VMs experimental.
- **Windows 365 for Agents** [1][17]:
  - It is a computer-use tool in Copilot Studio and is eligible for Copilot Credits.
  - Foundry preview comes in early 2027.
  - Persistent agent Cloud PCs come to Frontier.
  - The Microsoft Copilot harness reaches preview in December.
- **Windows 365 Cloud PCs running local AI models** (up to 32 vCPU with GPU, using Foundry Local) are GA [1].
- **Edge for Business** [1]:
  - GA: extension safety.
  - Preview: skills recorder, managed agent browsing, and extension leak control.
  - Edge Copilot Mode is not mentioned.
- **Independent view.** Thurrott writes that agents are "still coming" to Windows 11 and expects seamless integration "late 2027 at the earliest" (INDEPENDENT) [18]. MCP on Windows, agent connectors and Recall were not mentioned in the Ignite Windows post (gap) [17].
- **Google equivalent:** ChromeOS and Chrome Enterprise are outside this brief. No direct Google equivalent was checked.

## 11. Healthcare and industry

- **Dragon Copilot Transcribe on MAI Transcribe 2** is live (GA inside Dragon Copilot) [3][28].
- **Web IQ health-aware ranking:** GA [1].
- **Industry skill sets** for sales, service, finance and legal [4].
- **Not found:** no physical-AI or robotics announcement was found in the AI tracks.
- **Google equivalent:** MedGemma and Gemini Enterprise healthcare offerings. Not researched here.

---

## Announcement index (full records in `inventory-ai.json`)

| ID | Date | Title | Status | Novelty | Materiality |
|---|---|---|---|---|---|
| IG-AI-001 | 2026-11-17 | OpenAI GPT-6.2 (Astra, Sol) available in Microsoft Foundry | GA | INCREMENTAL | high |
| IG-AI-002 | 2026-11-09 | Anthropic Claude Fable 5.2 and Claude Mythos 5.2 in Microsoft Foundry (pre-Ignite) | GA | INCREMENTAL | high |
| IG-AI-003 | 2026-11-17 | Claude Fable 5.2 rolling out in Copilot Cowork and Copilot Studio; manual OpenAI/Anthropic model choice in Copilot | GA | INCREMENTAL | high |
| IG-AI-004 | 2026-11-17 | MAI Code 2 coding model | GA | INCREMENTAL | high |
| IG-AI-005 | 2026-11-17 | MAI Code 2 Flash | GA | INCREMENTAL | medium |
| IG-AI-006 | 2026-11-17 | Microsoft-Decision-1.1 decision/routing model GA | GA | INCREMENTAL | high |
| IG-AI-007 | 2026-11-17 | MAI Image 2.7 and MAI Image 2.7 Flash | PUBLIC-PREVIEW | INCREMENTAL | medium |
| IG-AI-008 | 2026-11-17 | MAI Cyber 2 Flash security model | PUBLIC-PREVIEW | INCREMENTAL | medium |
| IG-AI-009 | 2026-11-17 | MAI Realtime 1 speech-to-speech model | PRIVATE-PREVIEW | NET-NEW | medium |
| IG-AI-010 | 2026-11-17 | Dragon Copilot Transcribe moves to MAI Transcribe 2 | GA | INCREMENTAL | medium |
| IG-AI-011 | 2026-11-17 | MAI Licensed Weights and MAI Custom Models (via 'Frontier Company') | ANNOUNCED-UNDATED | NET-NEW | high |
| IG-AI-012 | 2026-11-17 | Meta models coming to Foundry (Muse Wonder, Muse Spark 1.3, Muse Ember) | ANNOUNCED-UNDATED | INCREMENTAL | medium |
| IG-AI-013 | 2026-11-17 | fal video generation models (Kling, LTX, MiniMax) and Baseten serverless inference on Foundry | PUBLIC-PREVIEW | INCREMENTAL | low |
| IG-AI-014 | 2026-11-17 | Microsoft Realtime Flash 1, Partner Voices and VASA-2 Photo Avatar for voice agents | PUBLIC-PREVIEW | INCREMENTAL | low |
| IG-AI-015 | 2026-11-17 | Foundry continuous improvement: Insights, multi-turn evaluation, Agent Optimizer (GA) | GA | INCREMENTAL | high |
| IG-AI-016 | 2026-11-17 | Foundry evaluation previews: human annotation, rubric/safety evaluators, Decision-1 as judge, audio evaluators, skill optimization | PUBLIC-PREVIEW | INCREMENTAL | medium |
| IG-AI-017 | 2026-11-17 | Programmed Training (SFT + RL on open-weight models), Managed Training (renamed managed fine-tuning), RL Environments | PUBLIC-PREVIEW | NET-NEW | high |
| IG-AI-018 | 2026-11-20 | Foundry Managed Compute GA (open models on dedicated GPUs) | GA | INCREMENTAL | medium |
| IG-AI-019 | 2026-11-17 | Model router 'Auto' mode, 45-model routing pool, Messages API for Claude; Azure AI Gateway GA as standalone | PUBLIC-PREVIEW | INCREMENTAL | high |
| IG-AI-020 | 2026-11-18 | Foundry Agent Service: hosted agents enterprise networking (GA) + previews; Foundry on AKS | GA | INCREMENTAL | high |
| IG-AI-021 | 2026-11-18 | Foundry Toolboxes (versioned tool sets behind one MCP endpoint), A2A tool, tool policy, new catalog tools (Snowflake, MongoDB, Databricks) | GA | NET-NEW | medium |
| IG-AI-022 | 2026-11-18 | Browser Automation Tool updates (action batching, Live View, session recording GA; VNet, BYO proxy, Web Bot Auth preview) | GA | INCREMENTAL | medium |
| IG-AI-023 | 2026-11-17 | Foundry voice agents GA (web, Teams Phone, Twilio, Genesys, SIP) | GA | INCREMENTAL | medium |
| IG-AI-024 | 2026-11-17 | Foundry autonomous agents with Entra agent user accounts and Microsoft 365 accounts; external-agent registration GA | PUBLIC-PREVIEW | NET-NEW | medium |
| IG-AI-025 | 2026-11-18 | Foundry Dev Pack and Foundry CLI (azd ai) GA | GA | REBRAND-REPACKAGE | low |
| IG-AI-026 | 2026-11-17 | Foundry governance and FinOps: Fleet and Operations, agent controls, cost views and budgets (preview); guardrails custom rules (private preview) | PUBLIC-PREVIEW | INCREMENTAL | medium |
| IG-AI-027 | 2026-11-17 | Foundry Local on Azure Local GA | GA | INCREMENTAL | low |
| IG-AI-028 | 2026-11-17 | Microsoft Copilot SDK 2.0 GA (renamed GitHub Copilot SDK; native Rust runtime) | GA | REBRAND-REPACKAGE | medium |
| IG-AI-029 | 2026-11-17 | Microsoft IQ GA: enterprise context management platform (Work IQ + Fabric IQ + Foundry IQ + Web IQ + 350+ connectors) | GA | REBRAND-REPACKAGE | high |
| IG-AI-030 | 2026-11-17 | Microsoft IQ business plugins (reusable context and skills for Copilot, GitHub Copilot, Foundry, ChatGPT and Claude) | PRIVATE-PREVIEW | NET-NEW | high |
| IG-AI-031 | 2026-11-17 | Work IQ expansion: business-app grounding, Retrieve, real-time meeting context, A2A, MCP policies, OpenAI and Anthropic plugins (GA); Memory, Office creation, Listen (preview) | GA | INCREMENTAL | high |
| IG-AI-032 | 2026-11-17 | Foundry IQ: knowledge graphs and Microsoft-Retriever-1 (preview); SharePoint indexed source (GA); Foundry IQ Serverless | PUBLIC-PREVIEW | INCREMENTAL | medium |
| IG-AI-033 | 2026-11-17 | Fabric IQ in Microsoft Copilot (GA); Fabric IQ in Excel, connectors for ChatGPT and Claude, ontologies in GitHub Copilot (preview) | GA | INCREMENTAL | medium |
| IG-AI-034 | 2026-11-17 | Web IQ GA for all Azure customers (Auto, Auto Advanced, Places, Weather; Commerce private preview; health-aware ranking) | GA | INCREMENTAL | high |
| IG-AI-035 | 2026-11-17 | The 'new Copilot': Home (Chat + Cowork) as the starting point | GA | INCREMENTAL | high |
| IG-AI-036 | 2026-11-17 | Office in Copilot (full Word, Excel, PowerPoint with coauthoring inside the Copilot app) | GA | INCREMENTAL | high |
| IG-AI-037 | 2026-11-17 | Autopilot: long-running autonomous agent with its own Entra Agent ID and named manager | PRIVATE-PREVIEW | NET-NEW | high |
| IG-AI-038 | 2026-11-17 | Copilot Workspaces (shared space for people and agents; evolved from Copilot Notebooks) | PRIVATE-PREVIEW | REBRAND-REPACKAGE | medium |
| IG-AI-039 | 2026-11-17 | Copilot Code: build apps, dashboards and widgets in natural language | PRIVATE-PREVIEW | NET-NEW | high |
| IG-AI-040 | 2026-11-17 | Copilot Managed Runtime GA (hosts Copilot-built apps in tenant; optional Fabric backend) | GA | NET-NEW | medium |
| IG-AI-041 | 2026-11-17 | Today (Brief and Feed): command centre across mail, calendar, Teams, meetings, tasks | PRIVATE-PREVIEW | INCREMENTAL | medium |
| IG-AI-042 | 2026-11-17 | Auto routing of model and reasoning effort in Copilot and Cowork (Decision-1.1); declarative agents in Cowork | GA | INCREMENTAL | medium |
| IG-AI-043 | 2026-11-17 | Plugin catalog, unified plugin registry and industry skill sets (sales, service, finance, legal) | ANNOUNCED-UNDATED | INCREMENTAL | medium |
| IG-AI-044 | 2026-09-25 | Copilot pricing model: per-user licence for 'everyday AI' + usage-based Copilot Credits for 'advanced AI' (pre-Ignite) | GA | INCREMENTAL | high |
| IG-AI-045 | 2026-11-17 | Dynamics 365 Sales, Customer Service and ERP plugins in Copilot (Copilot as front door to Dynamics 365) | GA | INCREMENTAL | high |
| IG-AI-046 | 2026-11-17 | Microsoft-Salesforce 'Copilotforce': Salesforce in Copilot (preview), Sales Cloud in Teams (pilot), Data 360-Fabric zero copy (GA) | PUBLIC-PREVIEW | NET-NEW | high |
| IG-AI-047 | 2026-11-17 | Dynamics 365 Activate agentic migration (Salesforce CRM GA; SAP ECC discovery) | GA | INCREMENTAL | medium |
| IG-AI-048 | 2026-11-17 | Contact Center Intelligence GA (Microsoft voice/digital agents layered on existing CCaaS, incl. Genesys) | GA | NET-NEW | high |
| IG-AI-049 | 2026-11-17 | Agent 365 Business Analytics (AI spend vs completed work) | PRIVATE-PREVIEW | NET-NEW | high |
| IG-AI-050 | 2026-11-17 | Agent 365 Cost Management and FinOps for AI | PUBLIC-PREVIEW | NET-NEW | medium |
| IG-AI-051 | 2026-11-17 | Agent 365 governance expansion: MCP servers/tools (AI Gateway, LiteLLM), plugins and skills governance (GA), local and shadow agents, Dynamic Agent Risk, action center | PUBLIC-PREVIEW | INCREMENTAL | medium |
| IG-AI-052 | 2026-05-01 | Agent 365 GA at $15/user/month; included in Microsoft 365 E7 ($99/user/month) (pre-Ignite) | GA | NET-NEW | high |
| IG-AI-053 | 2026-11-17 | Entra Agent ID for discovered local agents (Claude Code, GitHub Copilot CLI) and Autopilot agents; Microsoft MCP Server for Enterprise GA; Entra MCP Firewall (preview) | PUBLIC-PREVIEW | INCREMENTAL | medium |
| IG-AI-054 | 2026-11-17 | Defender runtime protection for local AI agents (Claude Code, GitHub Copilot CLI, Claude Desktop, VS Code; network-based for OpenClaw, Ollama, ChatGPT Desktop) | GA | NET-NEW | medium |
| IG-AI-055 | 2026-11-17 | Microsoft Perception GA (specialist security agents on MAI Cyber models) and Codename MDASH agentic code security (preview) | GA | REBRAND-REPACKAGE | medium |
| IG-AI-056 | 2026-11-17 | AI Transparency Initiative (aligned with NIST agent standards; ~40 partners) | ANNOUNCED-UNDATED | NET-NEW | low |
| IG-AI-057 | 2026-10-28 | GitHub Copilot Fusion GA (multi-model orchestration by effort tier) at GitHub Universe 2026 (pre-Ignite) | GA | NET-NEW | high |
| IG-AI-058 | 2026-10-28 | GitHub Universe packaging: Copilot for Enterprise (all features, pay for AI credits), GitHub Copilot app, automations, code review Max (pre-Ignite) | GA | INCREMENTAL | medium |
| IG-AI-059 | 2026-11-17 | GitHub Copilot Fusion with local models on Hybrid Intelligence PCs (preview) | PUBLIC-PREVIEW | NET-NEW | medium |
| IG-AI-060 | 2026-11-17 | GitHub Copilot modernization: rulebooks and BYOM (GA); app/database modernization and BizTalk-to-Logic Apps (preview), within Azure Catalyst | GA | INCREMENTAL | medium |
| IG-AI-061 | 2026-11-17 | Azure SRE Agent updates (customer-managed keys, Entra Agent ID, cross-agent communication) | PUBLIC-PREVIEW | INCREMENTAL | low |
| IG-AI-062 | 2026-11-17 | GitHub multi-agent scale demonstration (5,000 concurrent agents on one repository) | UNKNOWN | INCREMENTAL | low |
| IG-AI-063 | 2026-11-17 | Hybrid Intelligence on Windows: developer preview and Copilot local context/actions/models on Copilot+ PCs | PUBLIC-PREVIEW | INCREMENTAL | medium |
| IG-AI-064 | 2026-11-17 | Microsoft Execution Containers: process containers (preview), learning/permissive modes (GA), local micro-VMs (experimental) | PUBLIC-PREVIEW | INCREMENTAL | medium |
| IG-AI-065 | 2026-11-17 | Windows 365 for Agents: Copilot Studio computer-use tool, Copilot Credits eligibility, persistent Cloud PCs (Frontier), Foundry MCP (early 2027) | GA | INCREMENTAL | medium |
| IG-AI-066 | 2026-11-17 | Windows 365 Cloud PCs running local AI models (up to 32 vCPU with GPU, Foundry Local) | GA | INCREMENTAL | low |
| IG-AI-067 | 2026-11-17 | Edge for Business governed AI workflows (skills recorder, managed agent browsing preview; extension safety GA) | PUBLIC-PREVIEW | INCREMENTAL | low |
| IG-AI-068 | 2026-11-17 | Foundry on Windows Server 2028 / Windows Server hybrid intelligence (early access) | PRIVATE-PREVIEW | NET-NEW | low |
| IG-AI-069 | 2026-11-17 | Web IQ health-aware ranking | GA | INCREMENTAL | low |
| IG-AI-070 | 2026-11-11 | Azure Content Understanding adds GPT-5.6, GPT-6 and GPT-6.1 model families (pre-Ignite) | GA | INCREMENTAL | low |

---

## 12. Material conflicts and caveats

- **GPT-6.2.** Nadella announced it and InfoQ reports it GA in 28 regions, but no Microsoft blog was found. Microsoft's own Foundry roundup does not list it [7][9][11].
- **Work IQ OpenAI and Anthropic plugins.** The Microsoft IQ blog calls them GA; the Book of News says "coming soon" [1][6].
- **Copilot Code GA timing.** "In the coming weeks" [4] versus "planned for December" [1].
- **Decision-1.1 speed and cost claims** differ between the blog and the stage recap [3][10].
- **The keynote recap [10]** is a Microsoft community page (microsoft.github.io/azurekorea), not an official transcript. Its numbers are MSFT-CLAIM at confidence M.

---

## Sources

1. Microsoft, "Microsoft Ignite 2026 Book of News". https://news.microsoft.com/events/ignite/2026/book-of-news/ — 2026-11-17 (accessed 2026-12-05).
2. Microsoft Source, "Microsoft Ignite 2026: Empowering human ambition, intelligence and trust". https://news.microsoft.com/source/2026/11/17/microsoft-ignite-2026-empowering-human-ambition-intelligence-and-trust/ — 2026-11-17.
3. Microsoft AI, "Seven new world-class models at scalable price-performance". https://microsoft.ai/news/microsoft-ignite-2026/ — 2026-11-17.
4. Jared Spataro (Microsoft), "Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work". https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/ — 2026-11-17.
5. Achint Srivastava (Microsoft), "Microsoft-Decision-1.1 is now generally available for fast, low-cost decision making". https://commandline.microsoft.com/microsoft-decision-model-ga/ — 2026-11-17.
6. Yitzhak Kesselman (Microsoft), "Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent". https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent — 2026-11-17.
7. Nick Brady (Microsoft), "What's new in Microsoft Foundry | Ignite 2026". https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/ — 2026-11-24.
8. Microsoft Foundry dev blog, November 2026 archive (hosted agents, Agent Service, Browser Automation, Dev Pack, Toolboxes 11-18; Managed Compute GA 11-20; Content Understanding GPT-6.x 11-11). https://devblogs.microsoft.com/foundry/2026/11/ — accessed 2026-12-05.
9. Thomas Claburn, The Register, "Satya sorry for SaaS-y SNAFU - look over there, more AI!". https://www.theregister.com/ai-and-ml/2026/11/17/satya-sorry-for-saas-y-snafu-look-over-there,more-ai/5310594 — 2026-11-17.
10. Junghun Lee, Microsoft Azure Korea community, "Ignite 2026 keynote recap". https://microsoft.github.io/azurekorea/ignite-2026-keynote-recap/ — 2026-11 (accessed 2026-12-05).
11. Steef-Jan Wiggers, InfoQ, "Recap of Microsoft Ignite 2026". https://infoq.com/news/2026/11/microsoft-ignite-2026-recap — 2026-11-26.
12. Ana Maria Constantin, The Next Web, "GitHub launches Copilot Fusion as agents start 40% of pull requests". https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents — 2026-10-28.
13. GitHub blog, "Project HydraFusion: Frontier quality via multi-model orchestration". https://github.blog/2026/09/04/project-hydrafusion-frontier-quality-via-multi-model-orchestration/ — 2026-09-04.
14. Unite.AI, "GitHub makes Copilot Fusion generally available at Universe 2026". https://www.unite.ai/github-makes-copilot-fusion-generally-available-at-universe-2026/ — 2026-10 (search snippet only).
15. GitHub changelog, "GitHub Copilot SDK is becoming Microsoft Copilot SDK". https://github.blog/changelog/2026-10-28-github-copilot-sdk-is-becoming-microsoft-copilot-sdk — 2026-10-28 (search snippet).
16. Paul Thurrott, "Ignite 2026: Microsoft Copilot SDK 2.0 is Now Available". https://www.thurrott.com/dev/344006/ignite-2026-microsoft-copilot-sdk-2-0-is-now-available — 2026-11-17 (search snippet).
17. Pavan Davuluri (Microsoft), "Microsoft Ignite 2026: Building Windows for the next era of work". https://blogs.windows.com/windowsexperience/2026/11/17/microsoft-ignite-2026-building-windows-for-the-next-era-of-work/ — 2026-11-17.
18. Paul Thurrott, "Ignite 2026: Agents Are Still Coming to Windows 11". https://www.thurrott.com/?p=343991 — 2026-11-17.
19. Nicole Herskowitz (Microsoft), "Evolution of the Copilot pricing model". https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416 — 2026-09-25.
20. Microsoft Licensing, "Copilot Credits" guidance ($0.01 per credit). https://www.microsoft.com/licensing/guidance/Copilot-Credits — accessed 2026-12-05 (search snippet).
21. Rob Scott, CX Today, "Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too". https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce — 2026-11-18.
22. Futurum Group, "Microsoft Q1 FY 2027: Copilot Consumption Expands the AI Business". https://futurumgroup.com/insights/microsoft-q1-fy-2027-copilot-consumption-expands-the-ai-business/ — 2026-10-29 (search snippet).
23. Redmondmag, "Microsoft revenue jumps as Azure and AI demand fuel growth". https://redmondmag.com/articles/2026/10/30/microsoft-revenue-jumps-as-azure-and-ai-demand--fuel-growth.aspx — 2026-10-30 (search snippet).
24. Microsoft Tech Community, "Microsoft 365 E7 and Agent 365 are now generally available". https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295 — 2026-05-01 (search snippet).
25. Windows Report, "Anthropic's Claude Fable 5.2 and Mythos 5.2 AI Models Are Now Available in Microsoft Foundry". https://windowsreport.com/?p=1515323 — 2026-11 (fetch returned 403; search snippet only). Foundry catalog: https://ai.azure.com/catalog/models/claude-fable-5-2.
26. Microsoft Foundry model catalog, "gpt-6.2-sol". https://ai.azure.com/catalog/models/gpt-6.2-sol — accessed 2026-12-05 (search snippet).
27. LLM Reference, "GPT-6.2 Astra on Azure OpenAI". https://www.llmreference.com/model/gpt-6.2-astra/azure-openai — accessed 2026-12-05 (aggregator, L).
28. AIBase, MAI-Transcribe-2 in Dragon Copilot. https://www.aibase.com/news/32373 — 2026-11; DoNews https://www.donews.com/news/detail/1/6774116.html — 2026-11 (secondary).
29. Microsoft Source, "Microsoft empowers more than 330,000 Volkswagen Group employees with Copilot". https://news.microsoft.com/source/2026/10/21/microsoft-empowers-more-than-330000-volkswagen-group-employees-with-copilot/ — 2026-10-21.
30. Microsoft Korea (MW Korea), "Ignite 2026 Book of News guide". https://microsoft.github.io/mwkorea/ignite/ignite2026-book-of-news/ — 2026-11-17.
31. Microsoft Support, "The Microsoft 365 app transition to the Microsoft Copilot app". https://support.microsoft.com/office/22eac811-08d6-4df3-92dd-77f193e354a5 — accessed 2026-12-05 (search snippet); Windows Central, unified Copilot app rollout. https://www.windowscentral.com/artificial-intelligence/microsoft-copilot/microsoft-begins-unified-copilot-app-rollout-reveals-major-plan-to-merge-copilot-and-microsoft-365-copilot-across-all-platforms-along-with-updated-branding.
32. RCPmag, "Microsoft Ignite 2026: Nadella makes the case". https://rcpmag.com/articles/2026/11/17/microsoft-ignite-2026-nadella-makes-the-case.aspx — 2026-11-17 (search snippet).
33. GitHub Docs, "Usage-based billing for organizations and enterprises". https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises — accessed 2026-12-05 (search snippet).
34. (reserved)
35. Windows Blog Japan, Claude Fable 5.2 in Copilot Cowork and Copilot Studio. https://blogs.windows.com/japan/?p=47783 — 2026-11 (search snippet).
36. Redmondmag, "Microsoft adds Anthropic Claude Fable 5". https://redmondmag.com/blogs/redmond-dispatch/2026/06/microsoft-adds-anthropic-claude-fable-5.aspx — 2026-06.
37. 2-data, "Microsoft Ignite 2026: What Copilot Credits, Autopilot and Agent 365 Mean for Licensing Costs". https://2-data.com/knowledge-hub/microsoft-ignite-2026-what-copilot-credits-autopilot-and-agent-365-mean-for-licensing-costs/ — 2026-11 (partner commentary, search snippet).

**Google comparison sources (reused from `src/lib/reinvent-2026/research/google-portfolio.*`, verified 2026-12-05):**
- G1. Google Cloud, "Gemini Enterprise Agent Platform release notes". https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
- G2. Google Cloud, "Gemini 4 Neon". https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
- G3. Google Cloud, "Partner models pricing". https://cloud.google.com/model-garden/partner-models/pricing
- G4. Google Cloud, "Gemini Enterprise release notes". https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
- G5. Google Cloud, "Gemini Enterprise editions". https://docs.cloud.google.com/gemini/enterprise/docs/editions
- G6. Google, "Google Antigravity — Pricing". https://antigravity.google/pricing
- G7. Google Cloud, "Gemini Code Assist sunset". https://docs.cloud.google.com/gemini/docs/codeassist/sunset
