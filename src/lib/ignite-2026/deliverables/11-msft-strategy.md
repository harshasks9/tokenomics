# Microsoft strategy, reverse-engineered

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

This document infers Microsoft's AI strategy from what Microsoft shipped, priced, funded, disclosed and said at Ignite 2026 (2026-11-17 to 2026-11-20) and in the 18 months before it. Facts, vendor claims, independent observations and our own hypotheses are labelled separately. Every estimate shows its method. Where an inference about intent cannot be tested against public evidence, it is labelled HYPOTHESIS. Stage figures come from a Microsoft Korea community recap of the keynote, because no English transcript was retrieved; they are rated MSFT-CLAIM, confidence M [1].

Microsoft is a different competitor from AWS. AWS competes with Google mainly for infrastructure and model consumption. Microsoft also owns the application surface (Microsoft 365, Teams, Windows, GitHub, Dynamics, LinkedIn) and the enterprise identity system (Entra). Many of its advantages are distribution advantages, not technology advantages. Each finding below says which kind it is.

## Bottom line

- **Microsoft is building the system of work for humans and agents, and the meter that bills it.** It wants to be where enterprise work is grounded (Microsoft IQ over Microsoft 365 data), identified and governed (Entra Agent ID, Agent 365, Purview, Defender) and billed (seats plus Copilot Credits, under one AI Flex Plan commitment). Azure sits underneath as a fungible, multi-supplier compute utility. Models are treated as interchangeable inputs (HYPOTHESIS, M). Nadella has said this almost in so many words: "the commodity there will be models" and "a lot of the margin structure for us will be in those other things" (MSFT-CLAIM, H) [2].
- **The pricing architecture changed in 2026, and that is the strategy in plain sight.** Suites were repriced from 2026-07-01 (E3 $36 to $39, E5 $57 to $60), E7 launched at $99, Copilot Credits ($0.01) now meter advanced AI on top of the seat, Autopilot agents carry $1 per agent-month plus consumption, and one AI Flex Plan commitment spans Copilot, Foundry, GitHub AI and Security Copilot (FACT, H) [3][4][5][6]. Nadella: "seat-based pricing is just entitlement to some consumption right" (MSFT-CLAIM, H) [7].
- **Microsoft rents its frontier intelligence by choice and owns everything around it.** Claude does much of Copilot's frontier work, including Cowork, Word, Excel and PowerPoint (FACT, H) [8][9]. No MAI or Phi model has an Artificial Analysis index score; the AA top 10 is all Anthropic, OpenAI and Google (INDEPENDENT, H for rank order) [10]. Copilot's own router, Microsoft-Decision-1.1, is built on Google's open Gemma 4 (FACT, H) [11]. Renting is capital-light; the constraint is concentration on Anthropic, not renting as such (HYPOTHESIS, M).
- **OpenAI is now a financial position more than a product dependency.** Exclusivity ended on 2026-04-27. Microsoft keeps roughly 24% equity, a royalty-free model and product IP license to 2032, and a revenue share from OpenAI to 2030, and stopped paying OpenAI a revenue share (FACT, H) [12][13][14]. OpenAI still supplied about 10.8% of Microsoft's revenue in the September 2026 quarter (FACT, M) and about 45% of the $625B commercial RPO at December 2025 (FACT, H; not disclosed since). We estimate about 40% of the current $677B (ESTIMATE, L; method below) [14][19][15].
- **The fleet is NVIDIA-first, paced and deliberately fungible.** About three-quarters of FY27 Q1 capex went to short-lived assets, the calendar-2026 capex guide fell from ~$190B to ~$170B, and Microsoft stepped back from several neocloud options (FACT, H; INDEPENDENT, M) [15][16][17]. Capacity is still constrained, and every catch-up date has slipped (FACT, H) [15][18][7][19][20][21]. Microsoft's demonstrated NVIDIA scale is a real strength: it made the joint-largest submission in MLPerf Training v6.1 (FACT, H) [22].
- **Most new Ignite revenue pools are Frontier-only or preview.** Autopilot, Workspaces, Today, business plugins and Copilot Code are early access, and pricing for Autopilot, Workspaces and Copilot Code is not final (FACT, H) [6][23]. Near-term revenue stays seat-led, with consumption layered on top (HYPOTHESIS, M).
- **For Google, the main read-across is that Microsoft competes on distribution and contract, not on model quality.** Google cannot win E5 accounts on Gemini benchmark leads alone. Its openings are where AI is a reset (coding, AI-native companies, data, SMB) and where Microsoft's meter creates budget friction (HYPOTHESIS, M). Document 05 tests this.

## What Microsoft is trying to become over 3–5 years

HYPOTHESIS (M): Microsoft wants to become the operating system and control plane for enterprise work done by people and agents together. That means four things. First, the place where work is grounded: Microsoft IQ over the Microsoft 365 graph, Fabric and Dynamics. Second, the place where every agent, Microsoft's or a rival's, gets an identity, a manager, a policy and an audit trail: Entra, Agent 365, Purview and Defender. Third, the place where AI work is billed: a seat for the human, Copilot Credits for the agent work, and one commitment across the portfolio. Fourth, a compute utility that buys GPUs from whoever can deliver them and runs whichever model is good enough at the lowest cost. The plan does not depend on owning the best model. Its price is dependence on Anthropic and OpenAI for frontier quality, a falling cloud gross margin (68% to 66%, guided ~65%, which management attributes to AI infrastructure and the mix shift toward Azure) and a pricing system that customers and analysts already find complex (FACT, H for the margin [15]; INDEPENDENT for the complexity [25]). Company operating margin still rose, from 48.9% to 49.7% (FACT, H) [20][15]. Nadella's line at Ignite, "Copilot is the new operating system for work" (MSFT-CLAIM, M) [1], states the ambition.

Evidence for this reading:

1. **The unit of sale is moving from the user to the user plus the agent.**
   - "Per user… it's per agent… the AI agent needs a computer" (Nadella, MSFT-CLAIM, H) [2].
   - Copilot Credits meter Cowork, Copilot Code, Autopilot and Work IQ APIs on top of the seat. Credits pool at tenant level across Copilot, Copilot Studio, Dynamics 365, Power Platform and Work IQ APIs (FACT, H) [5][26].
   - An Autopilot agent gets its own Entra Agent ID and a named human manager, and costs 100 credits ($1) per agent-month plus consumption (FACT, H; Frontier) [5][23].
   - Nadella in October 2026: "expanding from per-seat subscriptions to include consumption, expanding our TAM and ARPU… as agents take on higher-value work, consumption opens up business-funded demand" (MSFT-CLAIM, H) [15].
2. **Agents are being made into governed identities.**
   - Agent 365 went GA on 2026-05-01 at $15 per user-month for Microsoft-estate agents (FACT, H) [27]. It now shows agents from Anthropic, Databricks, OpenAI and Salesforce; discovery of agents running on AWS and Google Cloud is in preview (FACT, H) [23]. Microsoft claims more than 50M registered agents (MSFT-CLAIM, M) [1].
   - E7 ($99) bundles E5, Copilot, Entra Suite and Agent 365 (FACT, H) [4][27].
3. **Context is treated as the product.**
   - Microsoft IQ (Work IQ, Fabric IQ, Foundry IQ, Web IQ plus 350+ connectors) is GA with no new SKU (FACT, H) [28].
   - Business plugins built on it can be used by ChatGPT and Claude, not only Copilot (Frontier; the OpenAI and Anthropic plugins are "GA claimed, unconfirmed": the IQ blog says GA, the Book of News says "coming soon") [28][6].
   - Constellation's read: "Models are a commodity… the value is in the context" (INDEPENDENT, M) [29].
4. **Models are bought, mixed and routed.**
   - Claude Opus 5.5 and GPT-6 Sol ship side by side across Word, Excel, PowerPoint, Chat, Cowork and Copilot Studio (FACT, H) [8]. Claude Fable 5.2 is rolling out in Cowork and Copilot Studio [6].
   - Foundry's model router spans the "top 50" models and claims "up to 65%" lower cost (MSFT-CLAIM) [30].
   - "We didn't want to just be a hoster for one company" (Nadella, MSFT-CLAIM, H) [2].
5. **The fleet is built for optionality.**
   - "I didn't want to get stuck for four or five years of depreciation on one generation" and "fungible fleet" (Nadella, MSFT-CLAIM, H) [2].
   - The short-lived share of capex rose from under half to about three-quarters in five quarters (FACT, H) [21][15].
6. **Microsoft's own models target cost-sensitive slots first.**
   - MAI Code Flash reached 3M GitHub Copilot users in a month; MAI Cyber runs more than 40% of MDASH scans at 18% lower cost per scan; Decision-1.1 routes Copilot traffic (MSFT-CLAIM, M) [31][11].
   - Maia is planned as "the primary inference system for Microsoft products" (MSFT-CLAIM) [32].

Evidence against:

1. **Microsoft AI states a frontier ambition, not only a cost one.** Suleyman speaks of "long term self-sufficiency", and MAI-Base-2 is a 2.8T-parameter model pre-trained on 16,000 GB200s (MSFT-CLAIM) [33][34]. A move to a first-party frontier model in 2027–2028 cannot be ruled out.
2. **OpenAI is still a large share of the economics.** It was about 10.8% of revenue in the September 2026 quarter (FACT, M; the 10-Q was not opened) [14]. Microsoft remains, financially, partly a hoster for one company.
3. **The control-plane pieces are mostly early.** Shadow, local and MCP agent governance in Agent 365 are in preview. Entra Agent ID for local and Autopilot agents is in preview. Autopilot is Frontier-only (FACT, H) [6][23][35]. The strategy is stated more completely than it is shipped.
4. **Customers may not accept the meter.** Forrester reported customer confusion about whether they "needed to purchase all four products" (INDEPENDENT, M) [25]. Reworked warned usage charges "could strain budgets" (INDEPENDENT, M) [36]. GitHub's move to metered billing drew reports of increases of up to 100x (INDEPENDENT, M) [37].
5. **The consumer bet does not fit the "system of work" frame.** Consumer Copilot holds about 1.1% of AI chatbot web traffic against ChatGPT's 64.5% (INDEPENDENT, M) [38], yet Microsoft keeps funding consumer models such as MAI Image. This is a second strategy, not evidence against the first.

## Area by area

### Foundation-model strategy

- **At Ignite:** GPT-6.2 (Astra, Sol) was announced on stage as GA on Foundry; InfoQ reports 28 regions; Astra is priced at $8/$40 per 1M tokens on the Azure pricing page (FACT, M) [39][40]. Claude Fable 5.2 arrived in Cowork and Copilot Studio. Microsoft AI released seven models [31].
- **Before:** OpenAI exclusivity ended on 2026-04-27 [12]. The Anthropic partnership was signed on 2025-11-18 [41]. Microsoft AI formed a superintelligence team on 2025-11-06 and published MAI-Base-2 on 2026-10-15 [34].
- **Independent read:** no MAI or Phi model has an AA index score. MAI-Code-2.1 is #13 on Arena WebDev, provisional (INDEPENDENT, M) [10][42].
- **Intent (HYPOTHESIS, M):** buy the frontier from two labs, build for cost and bargaining power, and route each task to the cheapest adequate model. The model layer is a cost line to be minimized, not the product.

### Foundry and model aggregation

- **At Ignite:**
  - GA: Insights, multi-turn evaluation, Agent Optimizer, hosted agents, voice agents, Browser Automation, Managed Compute, Dev Pack and CLI. AI Gateway is GA as a standalone service in 17 regions and free until 2027-01-01 [30].
  - Preview: Programmed Training (SFT and RL on open weights), model router Auto mode (45 models from 7 providers), cost budgets that cover only GPT and o-series tokens [30].
  - Meta Muse is "coming soon"; fal and Baseten are in preview [30].
- **Before:** Foundry Agent Service v2 GA on 2026-03-16. Foundry customers rose from 100,000 (July) to more than 120,000 (October), with revenue more than tripled year on year (MSFT-CLAIM) [15][18]. The catalog lists more than 11,000 models [30].
- **Independent read:** customers using both Anthropic and OpenAI models on Foundry passed 1,500 in January 2026 and have since doubled (MSFT-CLAIM, M) [19][15]. Foundry and Bedrock carry both OpenAI's proprietary models and Claude; Google's Agent Platform carries Claude but not OpenAI's proprietary models (FACT, H) [43][44].
- **Intent (HYPOTHESIS, M):** be the neutral exchange for models, and own the gateway, evaluation and cost controls that sit in front of them. A free gateway is a land-grab for the control point.

### Microsoft's own models (MAI, Phi)

- **At Ignite:** MAI Code 2 (GA in GitHub Copilot; Foundry "coming soon"; "not tuned for long-horizon agentic work"), Code 2 Flash, Cyber 2 Flash (MDASH only), Image 2.7 and 2.7 Flash, Realtime 1 (private preview), Transcribe 2 (GA in Dragon) and Microsoft-Decision-1.1 (GA on Foundry, OpenRouter and Vercel) [31][11]. MAI Licensed Weights and Custom Models are Announced (undated) [31].
- **Before:** MAI-1-preview (August 2025) debuted at #13 on LMArena. Seven models at Build on 2026-06-02, including MAI Thinking 1, distributed on Foundry, OpenRouter, Fireworks and Baseten [33]. Phi-3 and Phi-4 shipped as open weights.
- **Independent read:**
  - MAI Code 2's "98% of GPT-6.1 Sol at 40% price; 96% of Opus 5.5 at 5%" is MSFT-CLAIM. Botmonster found three of four benchmarks ran on Microsoft's internal MSBench, and the 5% figure relies on a 50% promotion ending 2027-05-17. At list price it is about 10% of Opus's cost per task and about 81% of GPT-6.1 Sol's. A replay test passed 8 of 20 runs against 13 of 20 for Opus (INDEPENDENT, M) [45].
  - Decision-1.1's claims are inconsistent: the blog says "50x faster, 79x cheaper than GPT-6.1 Sol"; the stage recap says "10x faster, 200x cheaper" (FACT, H that they differ) [11][1].
  - Image is the one corroborated strength: MAI-Image-2.6 launched at #2 on Arena and is now #7 (INDEPENDENT, M) [42].
- **Intent (HYPOTHESIS, M):** take cost out of high-volume, narrow slots (code completion, security scans, routing, transcription) and build a credible alternative that strengthens Microsoft's hand with the labs. Nadella in 2025: "the last thing I want to do is use my flops in a way that is just duplicative" (MSFT-CLAIM, H) [2].

### OpenAI dependency and the restructured partnership

- **What changed:**
  - October 2025: Azure API exclusivity "until AGI", Microsoft's right of first refusal on compute removed, and a $250B incremental Azure commitment from OpenAI (FACT, H) [46].
  - February 2026: AWS became the "exclusive third-party cloud distribution provider" for OpenAI Frontier (OTHER-CLAIM, H) [47].
  - 2026-04-27: Microsoft's license became non-exclusive. OpenAI "can now serve all its products to customers across any cloud provider". Azure remains "primary cloud partner", and products "ship first on Azure" unless Microsoft "cannot and chooses not to". Microsoft stopped paying OpenAI a revenue share. OpenAI's payments to Microsoft continue through 2030 at the same percentage, "independent of OpenAI's technology progress", subject to an undisclosed cap (FACT, H) [12]. CNBC reports the share as 20% (INDEPENDENT, M) [13].
- **Financial exposure:** revenue from OpenAI was $24.1B in FY26 (7.3%; FACT, H) [24] and $10.0B in the September 2026 quarter (~10.8%), with $7.2B of receivables (FACT, M; the 10-Q was not opened) [14]. Equity is about 24% (FACT, M) [14].
- **Nadella, 2026-04-29:** "We have a frontier model, royalty free, with all the IP rights… all the way to '32" (MSFT-CLAIM, H) [7].
- **Intent (HYPOTHESIS, M):** convert a product dependency into a financial hedge. If OpenAI wins, Microsoft gains through equity, revenue share and Azure consumption. If OpenAI stumbles, Microsoft keeps the IP and swaps in Claude. The cost is that GPT is no longer a reason to choose Azure.

### Anthropic and other third-party models in Microsoft products

- **Timeline:** Claude in Researcher and Copilot Studio from 2025-09-24, initially hosted outside Microsoft-managed environments [48]. Copilot Cowork "worked closely with Anthropic" (2026-03-09) [9]. Opus 5.5 and GPT-6 Sol across the Office apps, Chat, Cowork and Copilot Studio from 2026-09-22 [8]. Fable 5.2 at Ignite [6].
- **The deal:** Anthropic committed $30B of Azure compute (up to 1 GW more); Microsoft will invest up to $5B and NVIDIA up to $10B (FACT, H) [41]. Microsoft recorded a $3.2B gain on the investment in FY26 Q4 (FACT, H) [18].
- **Limits:** Claude in Foundry is offered only in Global Standard and the US Data Zone. It excludes "Enterprise accounts in South Korea" and CSP subscriptions (FACT, H) [43]. Claude costs the same on Foundry as on every other channel (FACT, H) [43].
- **Intent (HYPOTHESIS, M):** use Anthropic as the quality supplier for frontier knowledge work and as leverage against OpenAI. Nadella frames it as labs that "compete for your workload… for every task" (MSFT-CLAIM, M) [1]. Anthropic also runs on AWS and Google, so Claude gives Microsoft no exclusive advantage.

### Microsoft 365 Copilot, Copilot Studio and agent distribution

- **At Ignite (the "new Copilot"):** GA: Home (Chat plus Cowork), Office in Copilot (unmetered), Copilot Managed Runtime. Frontier only: Autopilot, Workspaces (formerly Notebooks) and Today. Copilot Code is Frontier now with GA "planned for December": Announced (dated) [6][23]. Auto routing runs on Decision-1.1. A plugin catalog and industry skill sets (44 sales, 13 service, 30 finance and more than 20 legal skills) were announced, undated [23].
- **Before:** the Microsoft 365 Copilot app was renamed "Microsoft Copilot" in August 2026 [49]. Unlicensed Copilot Chat users lost in-app Copilot in Office from 2026-04-15 [50]. Forced installs of the Copilot app were paused after admin complaints, then resumed (FACT, M) [51].
- **Windows and Edge:** 1.6B monthly active Windows devices (MSFT-CLAIM). MXC agent containers, adopted as the default by OpenAI Codex and used by Anthropic, Meta and 20+ builders; Windows 365 for Agents (credits-eligible); Edge for Business skills recorder in preview [52]. Agents built into Windows 11, promised at Ignite 2025, are "still coming"; Thurrott expects "late 2027 at the earliest" (INDEPENDENT, M) [53].
- **Adoption:** paid Copilot seats were 15M (January 2026), more than 20M (April) and more than 30M (July) (MSFT-CLAIM, H that it was said). No figure was given in October; Microsoft cited daily users up 50% quarter on quarter and customers with more than 50,000 seats up more than 8x (MSFT-CLAIM) [15][54]. This is an opacity fact, not evidence of failure; Google's seat figures are equally opaque.
- **Independent read:** Morning Consult finds Copilot used at 73% of US firms with 5,000+ staff, against 47% for Gemini, 44% for ChatGPT and 20% for Claude; the Copilot and Gemini figures likely include free use (Copilot Chat; Gemini in Workspace) (INDEPENDENT, M) [55]. Six public-sector evaluations found modest self-reported time savings and no measured productivity result, and all predate agents and Cowork (INDEPENDENT, H) [56][57][58].
- **Intent (HYPOTHESIS, M):** make the Copilot app the front door to all work, so that agents (Microsoft's or partners') are reached, governed and billed through it. The rename of the Microsoft 365 app to "Microsoft Copilot" turns the suite's launcher into the AI's launcher.

### GitHub Copilot and GitHub as a channel

- **At and before Ignite:** GitHub Universe (2026-10-28) claimed more than 225M developers and said more than 40% of pull requests began with an agent draft in September. Copilot Fusion went GA ("within two points of Opus 5.5 Max at half the cost"). Agent HQ hosts OpenAI Codex and Claude Code (MSFT-CLAIM) [59]. GitHub Copilot also lists Gemini 3.8 Flash and Gemini 4 Neon, Hydrogen, Carbon and Argon as GA (FACT, H for the listing; which plans include them was not verified) [109]. The GitHub Copilot SDK became the Microsoft Copilot SDK (Rebrand/repackage) [6].
- **Pricing:** usage-based AI credits since 2026-06-01: Pro $10 (with $15 of credits), Pro+ $39 ($70), Max $100 ($200), Business $19 and Enterprise $39 per user-month (FACT, H) [60][61].
- **Independent read:** Stack Overflow 2026 shows Claude Code used by 65.5% of AI-tool users and GitHub Copilot by 58.7% (INDEPENDENT, H) [62]. JetBrains reports Copilot workplace use falling from 29% to 21% (INDEPENDENT, L) [63]. Copilot still leads VS Code installs: 75M against 31.7M for Claude Code (INDEPENDENT, H) [64].
- **Intent (HYPOTHESIS, M):** if Microsoft cannot own the best coding agent, it will own the repository, the review and the bill where every coding agent runs. Agent HQ and model choice, Gemini included, are the hedge; MAI Code is the cost lever.

### Seat-based versus consumption pricing

- **Price history** (FACT, H unless noted):
  - November 2023: Microsoft 365 Copilot at $30 per user-month.
  - 2025: Copilot Chat free with Microsoft 365, with pay-as-you-go agents [26].
  - From 2026-07-01: E3 $36 to $39, E5 $57 to $60, Office 365 E3 $23 to $26, Business Basic $6 to $7, Business Standard $12.50 to $14, F1 $2.25 to $3, F3 $8 to $10; Business Premium unchanged. Microsoft tied the increases to Defender, Intune, Security Copilot (E5) and "Copilot Chat enhancements" [3].
  - 2026-05-01: E7 at $99 ($90.45 without Teams) and Agent 365 at $15 [27].
  - July 2026: usage-based Copilot Credits. 2026-09-25: advanced AI moves to credits; "Everyday AI, including Auto and model selection, is included with the user subscription license (USL), subject to applicable limits" [26][5].
  - Ignite: Autopilot agent accounts, the AI Flex Plan, Credits as a Fabric billing option. Usage billing is reportedly on by default for Copilot Business via CSP from 2026-12-01, with a 4,000-credit default cap (FACT, M) [5][6].
- **Credit rates:** classic answer 1 credit; generative answer 2; agent action 5; tenant-graph grounding 10; 100 flow actions 13. There is no charge when a Microsoft 365 Copilot-licensed user uses the standard harness (FACT, H) [65]. On stage, 10,000 credits cost about $100; Althoff's two-hour build used about 10,000 and a Chevron session about 4,500 (MSFT-CLAIM, M) [1].
- **Early results:** customers consuming credits rose more than 75% quarter on quarter in FY27 Q1. Microsoft 365 commercial cloud grew 17% (18% in constant currency), with ARPU "led by… M365 Copilot, E5, and E7" and paid commercial seats up about 6% (FACT, H) [15].
- **Intent (HYPOTHESIS, M):** layer, do not switch. The seat stays the entitlement; the meter captures upside from agents and business-funded demand. Document 05 (hypothesis A) tests whether this can hold.

### Custom silicon and accelerated infrastructure

- **Maia 200** (2026-01-26): TSMC 3nm, 10.1 PF FP4, 216 GB HBM3e, 750 W. In production for Copilot, Teams, Cowork and MAI. "Up to 1.7x tokens per watt" and "30% better performance per dollar" are MSFT-CLAIM with no independent measurement. There is no rentable SKU or price; the SDK is in preview by sign-up [66][67].
- **Maia 300** (2026-10-12): production deployments from 2027, multi-gigawatt scale, "7x Maia 200 rack throughput" against an unnamed baseline (MSFT-CLAIM) [32][68]. The Register noted Microsoft's 2024 criticism of Google's vertical integration (INDEPENDENT, M) [68].
- **Cobalt 200:** GA 2026-11-17 in 14 regions, 23 targeted by end-2026. The D4ps_v7 lists at $0.196 an hour against $0.14 for v6, a 40% increase (FACT, H) [69][67].
- **NVIDIA and AMD fleet:** first large GB300 cluster (more than 4,600 GPUs) for OpenAI in October 2025; Fairwater sites with "hundreds of thousands" of GB200 and GB300; 88 new datacenters in FY26; Vera Rubin in expanded preview with no SKU or price (FACT and MSFT-CLAIM) [70][71]. Azure submitted 10,240 GB200s to MLPerf Training v6.1, joint-largest in the round (FACT, H) [22].
- **Track record:** Maia 100 stayed internal; the next generation (Braga) slipped at least six months (INDEPENDENT, M) [72]. The open promise is Foundry and GitHub Copilot on Maia "by end of year" (MSFT-CLAIM) [32].
- **Intent (HYPOTHESIS, M):** stay NVIDIA-first for training and customer compute, and use Maia only to cut the cost of serving Microsoft's own products. This is cost defense, not a product line.

### Agent development and execution platforms

- **At Ignite:** Foundry hosted agents GA ($0.0994 per vCPU-hour against Google Agent Compute at $0.085) [30]. Toolboxes expose one MCP endpoint; the A2A tool is GA. Autonomous agents with Entra agent user accounts are in preview with Frontier licensing. Foundry on AKS is in limited preview; Foundry Local on Azure Local is GA [30][6]. Copilot SDK 2.0 is a rename. Microsoft Agent Framework had no Ignite announcement [6].
- **Contract terms:** Foundry Models sold by Azure carry a 99.9% availability SLA. From December 2026 a financially backed latency SLA covers Provisioned Managed and Priority deployments. Per-model targets and GPT-6.2 coverage are not published, the credit is 10%, and Claude on Foundry may sit outside the 99.9% term (FACT, M) [73].
- **Intent (HYPOTHESIS, M):** offer two build paths (Copilot Studio for makers, Foundry for developers) that end in the same identity, governance and billing layer. The runtime is priced near cost; the control plane is where Microsoft charges.

### Coding and the SDLC

- **At and before Ignite:** Copilot Code (Frontier; GA planned December) brings coding agents into the Microsoft Copilot app; GitHub Copilot Fusion GA; MAI Code 2 GA in GitHub Copilot; GitHub Enterprise Local reported GA (secondary only) [6][59][31].
- **Independent read:** Cursor passed $2B of annualized revenue in February 2026 (INDEPENDENT, M) [74]. Claude Code is used by more developers than GitHub Copilot in the Stack Overflow survey [62]. Coding spend is moving to lab-built and independent tools. Microsoft reportedly told its engineering staff to drop internal Claude Code by 2026-06-30 (INDEPENDENT, L) [75].
- **Intent (HYPOTHESIS, M):** keep GitHub as the system of record for code and the place where every agent's output is reviewed and billed, while accepting that the agent itself may be Claude Code or Codex.

### Knowledge workers

- **At Ignite:** Cowork in Home (GA), Office in Copilot (GA, unmetered), Today and Workspaces (Frontier), Dynamics 365 plugins in Copilot (GA, 57+ skills), Salesforce in Copilot (preview) [23][76].
- **Customer claims:** Volkswagen 330,000 employees; Infosys, TCS and Wipro each more than 100,000 seats; "nearly 80% of the Fortune 500 use Cowork" (MSFT-CLAIM; the Fortune 500 metric's definition has changed each time it was used) [6][1].
- **Independent read:** HMRC estimated savings of 2–3% of the working week from self-reported data, and about £50m a year net at 50,000 licenses; DWP measured 19 minutes a day; UK DBT found no evidence that time savings improved productivity (INDEPENDENT, H) [57][56][58]. Gartner (2025, 187 IT leaders, pre-agent product): 5% of organizations that finished Copilot pilots were moving to larger deployment (INDEPENDENT, M) [77].
- **Intent (HYPOTHESIS, M):** move from "assistant in the apps" to "agents that do the work", because the assistant alone has not shown a measured productivity case and agents can be metered.

### Data platforms and databases

- **At Ignite:** HorizonDB GA (PostgreSQL-compatible with vector search; LSEG as reference customer; conflicting reports on customer-managed keys). Fabric HorizonDB in preview; Database Hub GA; Fabric apps GA. Databricks native storage in OneLake (GA in Fabric, preview in Databricks); OneLake Iceberg writes GA; Salesforce Data 360 zero-copy query GA. Copilot Credits can pay for Fabric [78][76].
- **Before:** Fabric had more than 40,000 paid customers, up 60% (FY26 Q4, MSFT-CLAIM) [18]. Purview data governance retires on 2027-11-12 in favor of the OneLake catalog (FACT, M) [6].
- **Intent (HYPOTHESIS, M):** make OneLake the place where agent context lives, including data that sits in Databricks and Salesforce, and bill it through the same credits as Copilot.

### Inference economics

- **Microsoft's levers:** royalty-free GPT models to 2032, with no revenue share paid to OpenAI since April 2026 [12]; MAI models for cheap slots (MAI-Code-2-Flash meter at $0.05/$0.25; Decision-1.1 from $0.042 per 1M input tokens) [79][11]; Maia 200 for its own products; a model router and Auto mode [30].
- **Margin trend:** Microsoft Cloud gross margin went 68%, 68%, 67%, 66%, 65%, 66% over six quarters and is guided to about 65%. Management attributes the decline to AI infrastructure and the mix shift toward Azure; company operating margin rose from 48.9% (FY26 Q1) to 49.7% (FY27 Q1) (FACT, H) [15][20]. Stifel expects about 63% (INDEPENDENT, M) [80].
- **Independent read:** in one Artificial Analysis five-day window, GPT-6 Luna at maximum effort cost $0.16 per task on Azure against $0.15 on OpenAI, took 14.6 minutes per task against 8.8, and had a 524K context limit against 1M (INDEPENDENT, M) [81][82]. Azure served the same model slower in that window. No hardware is disclosed for either.
- **Intent (HYPOTHESIS, M):** hold Copilot's gross margin by pushing as much traffic as possible to royalty-free GPT and cheap MAI models, and charging credits for frontier Claude and GPT work that it must buy or serve at full cost.

### Security, governance and observability

- **At Ignite:** Microsoft Perception GA (six agents on MAI Cyber; pricing unclear); Sentinel SIEM bundled into E5, E7 and the Defender Suite as an "ISOC"; Defender runtime protection for local AI agents GA (requires Defender for Endpoint P2); Entra MCP Server for Enterprise GA; Entra MCP Firewall and Entra Agent ID for local agents in preview; Intune local-agent governance in preview; Global Secure Access agentic traffic GA [35][6].
- **Security Copilot:** E5 and E7 include 400 SCUs a month per 1,000 users, capped at 10,000; extra capacity costs $4 per SCU-hour (FACT, H) [3].
- **Independent read:** Gartner rated Agent 365 incomplete in March 2026 (INDEPENDENT, M) [83]. Three Copilot data-exfiltration chains (EchoLeak, Reprompt, SearchLeak) have been disclosed since June 2025, all fixed, none exploited in the wild (INDEPENDENT, H) [84]. Microsoft's July 2026 SFI report shows 3 of 18 objectives at target (MSFT-CLAIM) [85]. The 12–13 November Microsoft 365 outage lasted about 24 hours and traced to a defect introduced in July (FACT, H) [86].
- **Intent (HYPOTHESIS, M):** make security the reason to move from E5 to E7, and make the bundle (Sentinel inside E5) the attack on standalone security vendors, Google SecOps included.

### Marketplace and partners

- **At Ignite:** Salesforce ("Copilotforce"): Salesforce in Copilot in preview, Sales Cloud in Teams in pilot, Data 360 zero-copy with Fabric GA; Accenture is customer zero with 800,000 Teams users (FACT, M) [76]. Contact Center Intelligence (GA) layers Microsoft agents over Genesys rather than replacing it [76]. An AI Transparency Initiative was announced with about 40 partners [6].
- **Before:** Claude in Foundry is billed through Azure Marketplace in Claude Consumption Units [43]. MAI models are also sold through OpenRouter, Fireworks and Baseten [33].
- **Independent read:** CX Today called the Genesys approach "the best argument yet for not replacing anything" (INDEPENDENT, M) [76]. Forrester called the Salesforce tie-up "overdue" (INDEPENDENT, M) [25].
- **Gap in our research:** we found no public figures on Microsoft's partner program, marketplace take rate or Azure consumption commitments for AI. [INPUT: Google partner-channel win and loss data against Microsoft CSP and GSI partners.]
- **Intent (HYPOTHESIS, M):** coexist with incumbents (Salesforce, Genesys) and govern their agents, rather than displace them. Microsoft collects the identity, governance and credits revenue either way.

### Sovereign AI

- **Before and at Ignite:** a sovereignty package on 2026-10-20 [87]; Foundry Local on Azure Local GA; GitHub Enterprise Local reported GA (secondary); Sovereign Control Panel in preview (assessment only); 33 partners including Bleu and Delos [87][6].
- **Delivery record:** Microsoft 365 Copilot in-country processing was re-scoped on 2026-04-03 to Australia, India, the UAE, the UK and the US by end-2026, Canada in 2027 and Japan in 2028, with eight countries dropped (FACT, H) [88]. No GPT-6.x model can be deployed in-country anywhere in APAC. Microsoft does have the only pay-as-you-go in-country frontier model in APAC (gpt-5.6-sol in Australia East) and an APAC Data Zone (FACT, H) [111][40]. The EU Data Boundary took 26 months longer than first promised, and the CISPE settlement product was missed (ledger PD-MSFT-044 and PD-MSFT-045) [89].
- **Intent (HYPOTHESIS, M):** meet sovereignty with partner-operated and customer-operated stacks (Azure Local, Bleu, Delos) and regional Data Zones rather than in-country frontier models. Google is no better on frontier models in APAC: no Gemini 4 Neon, Carbon or Hydrogen model is processed in-country there, and the only Gemini 4 model in-country is Argon in Singapore, on Provisioned Throughput only (FACT, H) [99]. Google's real leads are Gemini Enterprise processed in-country in Japan, India and Singapore on Flash-class models [112] and a GA air-gapped Gemini on customer premises (GDC, 2025-08-28), whose model generation was not confirmed [90].

### Physical AI and robotics

- **At Ignite:** no robotics announcement in the AI tracks. Azure Local on arm64 and Jetson Thor (preview), RTX PRO 6000, and Nemotron in Foundry Local for "factory-floor inference" [6][71].
- **Intent (HYPOTHESIS, L):** Microsoft treats physical AI as an edge-compute and NVIDIA-partnership topic, not a first-party model bet. There is no evidence of a robotics model program.

### AI-native startups

- **Evidence:** Microsoft for Startups offers up to $150,000 of Azure credits (FACT, H) [110]; the research found no new startup offer at Ignite. MAI models are distributed through OpenRouter, Fireworks and Baseten, which serve startups [33]. Much AI-native spend goes to labs and independent tools (Cursor) rather than to any hyperscaler [62]. Google offers up to $350,000 of credits to AI startups [91].
- **Intent (HYPOTHESIS, L):** Microsoft reaches startups through Azure credits, GitHub, OpenAI and model marketplaces. Google's credit offer is larger, at up to $350,000 against $150,000. [INPUT: Google's startup win rate against Azure, and whether Azure credits appear in competitive deals.]

## Economic architecture

### Stance by layer

| Layer | Stance | Evidence | Revenue pool defended or created |
|---|---|---|---|
| Power and data centers | Monetize through Azure, with paced commitments | Datacenter useful life extended from 15 to 25 years; $329.1B of signed leases not yet commenced; neocloud options declined; capex guide ~$190B to ~$170B [24][15][16] | Azure consumption (created by AI; defended for existing workloads) |
| Silicon | Subsidize (Maia, internal only); monetize (Cobalt) | Maia has no SKU or price; Cobalt 200 lists 40% above v6 [66][67] | Copilot and MAI serving margin (defended); Azure CPU (defended) |
| Compute | Monetize | Azure $33.2B, +48%; GB200 $27.04 per GPU-hour on demand; demand exceeds supply [15][67] | Azure AI compute, about 10.8% of revenue from OpenAI alone (created) |
| Model hosting | Monetize; give the gateway away | Foundry revenue more than tripled; GPT royalty-free; AI Gateway free until 2027-01-01 [15][12][30] | Foundry consumption (created) |
| Models | Commoditize | Router across top 50 models; Claude at the same price everywhere; MAI-Code-2-Flash $0.05/$0.25; Decision-1.1 on Gemma 4 [30][43][79][11] | None directly; protects seat and credit margins |
| Agent runtime and tools | Monetize thinly; include in the seat for Copilot | Hosted agents $0.0994 per vCPU-hour; Copilot Managed Runtime included; Toolboxes and A2A [30][23] | Foundry consumption and Copilot Credits (created) |
| Context and data (Microsoft IQ, Fabric) | Bundle the IQ layer, monetize Fabric and Work IQ APIs, commoditize web grounding | IQ GA with no new SKU; Web IQ from $1 per 1,000 calls against $14 per 1,000 grounded prompts for Google after 5,000 free (units differ); Fabric 40,000+ paid customers; Work IQ APIs consume credits [28][18][5] | Fabric capacity and credits (created); Microsoft 365 data gravity (defended) |
| Identity and governance | Monetize | Agent 365 $15; Entra Suite in E7; Sentinel bundled into E5 and E7 [27][35] | E5 and E7 ARPU (defended); Agent 365 (created) |
| Applications and seats | Monetize (the core) | Suite rises from 2026-07-01; Copilot $30; E7 $99; Office in Copilot unmetered [3][27][23] | Microsoft 365 commercial (defended); Copilot Credits (created) |
| Devices | Subsidize relevance | Windows OEM and devices revenue −22%; MXC opened to OpenAI, Anthropic and Meta agents; Windows 365 for Agents [15][52] | Windows (defended); Windows 365 for agents (created, small) |
| Marketplace and partners | Monetize through commitments | AI Flex Plan across Copilot, Foundry, GitHub AI and Security Copilot; Claude billed through Azure Marketplace [6][43] | Enterprise agreement and Azure commitment spend (defended) |

### Where does Microsoft expect to capture revenue?

Microsoft's own words point to three places: seats, consumption on top of seats, and Azure. "A lot of the margin structure for us will be in those other things" than models (MSFT-CLAIM, H) [2]. Hood describes "a license business plus a consumption business" (MSFT-CLAIM, H) [15]. The estimates below size each.

**ESTIMATE A: OpenAI's share of commercial RPO.**

- Method 1: Microsoft said about 45% of the $625B RPO at December 2025 came from OpenAI: about $281B (FACT, H for the 45%, dated December 2025 and not disclosed since; arithmetic H) [19]. If that balance stayed roughly flat, it would be about 41% of the $678B at June 2026.
- Method 2: Microsoft reported ex-OpenAI RPO growth of 26% and 25% year on year in the next two quarters [7][18]. Assume OpenAI held $30–60B of the $368B RPO at June 2025 (HYPOTHESIS, L; before the $250B commitment). Ex-OpenAI RPO at June 2026 would then be 1.25 × ($308–338B) = $385–423B, leaving $255–293B for OpenAI: 38–43% of $678B.
- **Result: about 40% of commercial RPO is OpenAI (range 37–43%; ESTIMATE, L).** RPO at September 2026 was $677B (FACT, H) [15].
- Cross-check: about 30% of RPO is recognized within 12 months, a weighted life of about 2.3 years, against AWS's 6.1 years (FACT, M) [15]. Microsoft's backlog is shorter and more concentrated in one customer than AWS's.

**ESTIMATE B: Copilot seat share and seat revenue.**

- Seat share: CNBC put 15M seats at about 3% of commercial seats, which implies a base of about 500M (INDEPENDENT, M) [4]. 30M is therefore about 6% (ESTIMATE, M).
- Upper bound on seat revenue: 30M × $30 × 12 = $10.8B a year at list (ESTIMATE, H for the arithmetic). Real revenue is lower: Copilot Business lists at $21 ($18 on promotion), large customers get discounts, and E7 bundles Copilot at an implied price below $30. A plausible range is $6–10B a year (ESTIMATE, L).
- Context: Microsoft's AI business run-rate was "above $37B" in March 2026 (MSFT-CLAIM) [7]. FY26 revenue from OpenAI alone was $24.1B [24]. The two figures may be defined differently, so we do not subtract one from the other (HYPOTHESIS that definitions differ).

**ESTIMATE C: Copilot Credits revenue per seat (illustrative).**

Standard-harness use by a licensed user costs no credits [65]. Credits are spent on Cowork, Copilot Code, Autopilot, Work IQ APIs, frontier models and unlicensed users' agents [5]. The stage anchors are about $100 for a two-hour build and about $45 for a Chevron session (MSFT-CLAIM, M) [1].

| Scenario | Assumption per 1,000 licensed seats per month | Credits a month | Revenue per licensed seat-month |
|---|---|---|---|
| Light | 10% of users run one 1,000-credit Cowork task | 100,000 | $1 |
| Moderate | 25% of users run two 1,500-credit tasks; 20 Autopilot agents at 100 credits plus 2,000 credits of work | 792,000 | $7.92 |
| Heavy | 40% of users run four 2,500-credit tasks; 100 Autopilot agents at 100 credits plus 5,000 credits of work | 4,510,000 | $45.10 |

- Method: credits a month × $0.01 ÷ 1,000 seats. Every input is an assumption (ESTIMATE, L).
- **Result:** in the moderate case, credits add about a quarter to the $30 seat. In the heavy case they exceed the seat. Microsoft's statement that customers consuming credits rose 75% quarter on quarter tells us adoption is broadening, not which case applies [15].
- Implication: the meter becomes material only if agents (Autopilot and Copilot Studio agents) consume at scale. Light chat use stays inside the seat by design.

**ESTIMATE D: what E7 and the suite rises are worth.**

- E7 at $99 against E5 at $60 is a $39 (+65%) uplift per user-month. Bought separately, E5 plus Copilot plus Agent 365 costs $105, so E7 is a 6% discount that also includes Entra Suite (FACT for prices; arithmetic H) [4][27].
- Suite rises: increases range from $0.75 (F1) to $3 (E3, E5, Office 365 E3) per user-month [3]. Each $1 per user-month across about 500M commercial seats is about $6B a year at list, before discounts, mix and timing (ESTIMATE, L).
- **Result:** the suite rises are probably the largest near-term AI-attributed revenue line. They are priced as security and "Copilot Chat enhancements", so they defend the seat base while funding included AI. Folding more AI into the seat and raising its price is how Microsoft monetizes included AI, not a cost it avoids. What it would give up is part of the Copilot add-on upside, at most about $10.8B a year at list (ESTIMATE B's ceiling).

### Where Microsoft commoditizes one layer to monetize another

1. **Models, to monetize seats and credits.** Copilot offers Claude and GPT side by side; the router and Auto pick among them; MAI and Decision-1.1 undercut both on cost [8][30][11]. Microsoft even builds its router on Google's open Gemma 4, which shows how little it values owning that layer (FACT for Gemma; HYPOTHESIS for intent, M) [11].
2. **Context access, to monetize the data estate whoever wins the front end.** Business plugins and Work IQ open Microsoft 365 context to ChatGPT and Claude; Fabric IQ connectors for both are in preview [28]. Work IQ API calls consume credits [5]. Microsoft names ChatGPT and Claude, the two labs in which it holds financial stakes, and not Gemini (FACT for the names; HYPOTHESIS on reason, L).
3. **Web grounding, to undercut Google.** Web IQ lists from $1 per 1,000 calls for every Azure customer, against $14 per 1,000 grounded prompts for Google after 5,000 free, and $14 for Foundry's own Web Search tool. The units differ (FACT, M for the comparison) [28][92]. It is a price attack on a Google revenue line whose real size needs a like-for-like test (document 09, MS-CM-05).
4. **The AI gateway, to win the control point.** AI Gateway is free until 2027-01-01 (FACT, H); a $500-per-gateway price afterwards is reported but unconfirmed (L) [30].
5. **Basic chat, to protect the seat.** Office in Copilot is unmetered and "everyday AI" is included in the license [23][5]. This blocks ChatGPT and Gemini from becoming the default free assistant inside Office.
6. **SIEM, to raise E5 and E7 value.** Sentinel is bundled into E5, E7 and the Defender Suite [35]. This commoditizes a market where Google sells SecOps.
7. **Third-party GPU capacity, to monetize Azure.** Microsoft rents neocloud capacity (commitments disclosed up to about $70.9B) while keeping the customer contract and margin [16][17][93].

### Defends versus creates

| Defends an existing pool | Creates a new pool |
|---|---|
| Suite price rises from 2026-07-01 (Microsoft 365 seat base) | Copilot Credits for Cowork, Copilot Code, Autopilot and Work IQ APIs |
| Office in Copilot unmetered; free Copilot Chat (seat relevance) | Autopilot agent accounts ($1 per agent-month plus consumption) |
| E7 ($99) as the E5 upgrade path | Agent 365 ($15) governing agents on any cloud |
| Sentinel bundled into E5 and E7 | Foundry consumption (router, hosted agents, Managed Training) |
| Dynamics 365 Activate migration from Salesforce; Contact Center Intelligence over Genesys | Web IQ grounding API |
| Windows MXC open to rival agents; Windows 365 for Agents | MAI Licensed Weights and Custom Models (Announced, undated) |
| GitHub Agent HQ hosting Codex and Claude Code | GitHub usage credits and the $100 Max plan |
| Copilotforce (coexistence with Salesforce) | AI Flex Plan as a cross-portfolio commitment |
| Purview and Entra in the agent era | HorizonDB and Fabric apps |

HYPOTHESIS (M): most of what Microsoft announced defends the Microsoft 365 franchise. The new pools are real, but almost all of them are metered extensions of that franchise and depend on the seat base to reach customers. Only Foundry, Web IQ and Azure compute are new pools that a customer can buy without Microsoft 365.

## The strategic bets, ranked

Ranked by their importance to Microsoft's economics and their consequence for Google.

| Rank | Bet | Status | Signal to watch and by when |
|---|---|---|---|
| 1 | Seat plus consumption: turning the Microsoft 365 base into a metered agent platform | Shipped (credits, E7); Autopilot pricing not final | Microsoft 365 commercial cloud growth and ARPU through FY27 Q4 (reported July 2027); first disclosure of credit revenue |
| 2 | Agents as governed identities (Agent 365, Entra Agent ID, Autopilot accounts) | Agent 365 GA; Entra Agent ID for local and Autopilot agents in preview | Autopilot GA with a published price; Entra Agent ID GA; by mid-2027 |
| 3 | Context as the moat (Microsoft IQ, opened to rival assistants) | IQ GA; business plugins Frontier; OpenAI and Anthropic plugins GA claimed, unconfirmed | Confirmed GA of ChatGPT and Claude plugins; Work IQ API consumption; by mid-2027 |
| 4 | Model neutrality and aggregation (Foundry, Copilot model choice, router) | Shipped | Foundry customer and revenue disclosures; Claude availability beyond the US Data Zone; through 2027 |
| 5 | OpenAI as a financial position | Contracted to 2030 and 2032 | Revenue from OpenAI per quarter; disclosure of the revenue-share cap; OpenAI capacity moves away from Azure |
| 6 | A fungible, paced, NVIDIA-first fleet | Shipped; capacity still constrained | Whether demand still exceeds supply in the FY27 Q3 call (April 2027); Azure growth against the 49–50% guide |
| 7 | GitHub as the control point for agentic software work | Shipped (Agent HQ, Fusion, usage credits) | Copilot share in the 2027 developer surveys; Copilot Code GA in December 2026 |
| 8 | MAI and Maia for cost-sensitive inference | Maia 200 internal; Maia 300 in 2027; MAI in narrow slots | An independent benchmark entry for any MAI model or Maia chip; Maia 300 production on schedule in 2027 |
| 9 | Security bundling as the E7 driver | Shipped (Sentinel in E5 and E7, Perception GA) | CMA SMS final decision due 2027-02-13; E7 seat disclosures |

### 1. Seat plus consumption

**The bet.** Microsoft can keep the seat as the entitlement and add a consumption meter for agent work, growing ARPU without eroding the seat base [15][26][5].

**Evidence.** Suite rises from 2026-07-01; E7 at $99 with "millions of paid seats" (MSFT-CLAIM); credits customers up 75% quarter on quarter; Microsoft 365 commercial cloud +17% with paid seats +6% (FACT, H) [3][27][15]. Nadella: "per-seat-plus-consumption" (MSFT-CLAIM, H) [18].

**Status.** Shipped: credits GA since July 2026, E7 GA. Not final: Autopilot, Workspaces and Copilot Code pricing.

**Right or wrong.** Right if Microsoft 365 commercial cloud keeps growing in the mid-teens through FY27 while paid seats grow, and Microsoft discloses a credits or consumption figure by the FY27 Q4 call (July 2027). Wrong if credit prices are cut or capped after customer pushback, as happened with GitHub's billing reaction [37], or if paid seat growth turns negative as agents replace users.

**Implication for Google.** Workspace Business Standard includes Gemini at $14 per user-month ($168 a year, annual plan), against $420 a year for Microsoft 365 Business Standard plus Copilot Business at list, or $282 on a current bundle offer ($23.50 a month) (FACT, H) [94][3][95]. Both Business plans are capped at 300 users, and Google publishes no enterprise price, so the contrast holds only for small firms [94][95]. Option: make contractual price protection ("no meter for everyday AI, a fixed price for agents") the explicit counter-position for firms of 300 users or fewer; extend it to enterprises only once Google publishes enterprise prices and overage rates and ships GA spend caps. Gap response: Improve distribution. Trade-off: a flat price moves usage risk onto Google and limits its ability to meter agent work later, and Google added a paid add-on five months after promising "no add-ons" (ledger W-003) [96], so the claim must be one Google can keep. This is the same policy as re:Invent P0-2 (price and lifecycle predictability); the Microsoft evidence does not change its priority.

### 2. Agents as governed identities

**The bet.** Every agent, wherever built, should carry an Entra identity, a named human manager and Agent 365 governance, which makes Microsoft the system of record for agents [23][27].

**Evidence.** Agent 365 GA at $15 for Microsoft-estate agents, with discovery of agents on AWS and Google Cloud in preview (FACT, H) [27][23]; more than 50M agents claimed (MSFT-CLAIM, M) [1]; Autopilot agents with their own Entra Agent ID (Frontier) [23]; Defender runtime protection for local agents GA [35].

**Status.** Agent 365 GA; cross-cloud discovery, Entra Agent ID for local and Autopilot agents, and MCP, shadow and local-agent governance in preview.

**Right or wrong.** Right if enterprises register non-Microsoft agents in Agent 365 and Autopilot reaches GA with a published price by mid-2027. Wrong if agent identity standardizes on vendor-neutral protocols that other identity providers serve equally, or if Gartner's "incomplete" rating persists through 2027.

**Implication for Google.** In Microsoft shops Google's identity story is federation to Entra (FACT, H) [97]. Option: make Google agents first-class citizens of Entra and Agent 365 (register, govern and audit them there) rather than compete for the agent directory. Gap response: Partner. Trade-off: it concedes the agent directory to Microsoft in those accounts in return for faster approval of Google agents. New Microsoft-specific fix: identity federation (provisional ID MS-2).

### 3. Context as the moat

**The bet.** Whoever owns the work graph owns agent quality. Microsoft IQ, Work IQ and Fabric IQ make Microsoft 365 data the default context, and opening it to ChatGPT and Claude monetizes it even when the user is elsewhere [28].

**Evidence.** IQ GA with no new SKU; 350+ connectors; business plugins reusable in Copilot, GitHub Copilot, Foundry, ChatGPT and Claude (Frontier) [28].

**Status.** IQ GA; plugins Frontier; the ChatGPT and Claude plugins are "GA claimed, unconfirmed"; Fabric IQ connectors for ChatGPT and Claude in preview.

**Right or wrong.** Right if Work IQ API consumption becomes a reported metric and rival assistants use the plugins rather than their own connectors. Wrong if rival assistants reach Microsoft 365 data adequately through their own connectors (Google's Microsoft 365 data store went GA on 2026-11-19 [98]), or if the CMA requires cheaper or open access in the UK.

**Implication for Google.** Google advertises "over 100" integrations against Microsoft IQ's 350+ (GOOGLE-CLAIM; MSFT-CLAIM) [98][28]. Option: invest in the depth of the Microsoft 365 connectors (permissions fidelity, sensitivity labels, Teams) rather than the count. Gap response: Build. Trade-off: engineering spent on a rival's estate rather than on Workspace. New Microsoft-specific fix: Microsoft 365 estate coexistence (provisional ID MS-1).

### 4. Model neutrality and aggregation

**The bet.** Buyers want a choice of frontier labs under one contract, and a neutral aggregator beats a vertically integrated vendor for those buyers [2][30].

**Evidence.** Claude and GPT side by side in Copilot; Foundry multi-model customers doubled since January 2026 (MSFT-CLAIM); the router spans 50 models [8][30][19].

**Status.** Shipped.

**Right or wrong.** Right if Foundry keeps growing faster than lab-direct API revenue. Wrong if a single lab pulls ahead and sells direct (OpenAI on AWS, Anthropic's own enterprise sales), or if Claude's restricted regions on Foundry push regulated buyers to other channels.

**Implication for Google.** Agent Platform does not carry OpenAI's proprietary models (FACT, H) [44]. Option: accept this and compete on Gemini plus Claude, with Claude available in regions where Foundry does not offer it (Vertex commits Claude processing in Singapore) [99]. Gap response: Deliberately concede (OpenAI models). Trade-off: buyers who require GPT and Claude in one platform go to Microsoft or AWS. This touches re:Invent D4 (Anthropic posture).

### 5. OpenAI as a financial position

**The bet.** Equity, a revenue share to 2030 and IP rights to 2032 capture OpenAI's upside without exclusivity [12][13].

**Evidence.** About 24% equity; revenue share continuing "independent of OpenAI's technology progress", subject to a cap; $10.0B of revenue from OpenAI in the September 2026 quarter (FACT, M); OpenAI was about 45% of commercial RPO at December 2025 (FACT, H) and is about 40% now (ESTIMATE, L) [12][14][19].

**Status.** Contracted.

**Right or wrong.** Right if OpenAI keeps Azure as primary cloud and the revenue line holds at about $10B a quarter through 2027. Wrong if OpenAI's other commitments (Oracle more than $300B, AWS $38B plus $100B, and others, about $1.15T in total by one estimate) pull incremental workloads away from Azure, or if OpenAI's ability to pay weakens (receivables were $7.2B) [14][34].

**Implication for Google.** Microsoft is hedged against OpenAI winning. It is less hedged against Anthropic winning (a $30B compute commitment and up to $5B of equity) and not hedged against Gemini winning in knowledge work. In coding it earns GitHub revenue when developers pick Gemini [109]. Option: track where Gemini displaces ChatGPT or Claude inside Microsoft accounts, since that is the outcome Microsoft has no financial offset for. Gap response: Improve distribution. Trade-off: none material; it is a measurement step. [INPUT: Gemini Enterprise wins in accounts that also hold Microsoft 365 E5.]

### 6. A fungible, paced, NVIDIA-first fleet

**The bet.** Short-lived accelerators, leases and third-party capacity let Microsoft follow demand without being stranded on one chip generation [2][15].

**Evidence.** About three-quarters of capex on short-lived assets; capex guide cut to about $170B because third-party capacity was delayed; neocloud pullback (Nscale options declined, Nebius oversight tightened) (FACT; INDEPENDENT, M) [15][16][17]. Microsoft says it added more than $200B of new lease commitments, mostly for facilities it will run itself (MSFT-CLAIM) [17].

**Status.** Shipped. Capacity remains constrained: "Customer demand continues to exceed available supply" (FACT, H) [15].

**Right or wrong.** Right if Microsoft says supply has caught up by the FY27 Q3 call (April 2027) and Azure meets its 49–50% guide. Wrong if constraint language persists into FY28, or Microsoft Cloud gross margin falls below 63%.

**Implication for Google.** Google says it is also supply constrained ("Cloud revenue would have been higher if we were able to meet the demand", GOOGLE-CLAIM) [100]. Google has no lead on obtainable accelerator capacity. Option: compete on contractual capacity terms, not claimed capacity. This is re:Invent P0-1 (capacity, quota and reliability terms); the Microsoft evidence does not change its priority.

### 7. GitHub as the control point for agentic software work

**The bet.** Owning the repository, review and billing for all coding agents matters more than owning the best agent [59].

**Evidence.** Agent HQ hosts Codex and Claude Code; more than 40% of pull requests began with an agent draft (MSFT-CLAIM); GitHub usage credits since 2026-06-01; MAI Code 2 inside GitHub Copilot [59][60][31].

**Status.** Shipped.

**Right or wrong.** Right if agentic credit consumption keeps growing and Copilot's workplace share stabilizes in the 2027 surveys. Wrong if Claude Code and Cursor keep gaining while Copilot's work use keeps falling (29% to 21% in JetBrains' data) [63].

**Implication for Google.** Antigravity is Google's single coding product (2.0 on 2026-05-19; 2.4M weekly active users, GOOGLE-CLAIM), after Gemini Code Assist stopped selling on 2026-10-09 (FACT, H) [101][102][103]. Gemini models are already GA in GitHub Copilot [109], so the task there is terms and share, not entry. [INPUT: Gemini's terms, token share and revenue inside GitHub Copilot.] Option: ship Antigravity as a first-class agent inside GitHub (Agent HQ) and VS Code rather than only as a separate IDE. Gap response: Improve distribution. Trade-off: it reinforces GitHub as the control point, and Microsoft earns GitHub revenue on Gemini use. New Microsoft-specific fix: coding distribution (provisional ID MS-4), alongside re:Invent P0-6 (agentic and coding model quality and efficiency, now measured by spend share as well).

### 8. MAI and Maia for cost-sensitive inference

**The bet.** First-party models and chips will cut serving cost for Microsoft's own high-volume products from 2027 [66][32][31].

**Evidence.** Maia 200 in production for Copilot, Teams, Cowork and MAI; Maia 300 "the primary inference system for Microsoft products"; MAI Code Flash at 3M users; MAI Cyber at more than 40% of MDASH scans (MSFT-CLAIM) [66][32][31].

**Status.** Partly shipped (internal); Maia 300 Announced (dated, 2027).

**Right or wrong.** Right if Maia 300 deploys in 2027 and Microsoft Cloud gross margin stabilizes as Copilot traffic grows. Wrong if Maia 300 slips (the previous generation slipped at least six months [72]) or MAI stays absent from independent indexes.

**Implication for Google.** Google's TPUs are rentable, and in MLPerf Training v6.1 Ironwood showed training efficiency on a par with NVIDIA's current generation (GB300) and ahead of Azure's GB200 fleet (FACT, H for the times; ESTIMATE, M for the ratios) [22][104]. Maia is neither rentable nor benchmarked. TPU's competitor is Azure's NVIDIA fleet, not Maia. Option: publish independent inference results for Ironwood, which do not yet exist. Gap response: Build. Trade-off: a public benchmark can disappoint. This relates to re:Invent P0-5 (TPU 8 GA or a public reset by 2026-12-31).

### 9. Security bundling as the E7 driver

**The bet.** Agent-era security (Perception, Sentinel in E5 and E7, Defender for local agents) gives customers the reason to move from E5 to E7 [35][27].

**Evidence.** Sentinel bundled into E5 and E7; Perception GA; Entra Suite in E7 [35]. Althoff: "E5 was created pre the agentic world" (MSFT-CLAIM, M) [1].

**Status.** Shipped.

**Right or wrong.** Right if E7 disclosures grow and Sentinel bundling survives regulatory review. Wrong if the CMA's final SMS decision (due 2027-02-13; UK only) restricts bundling in the UK [105]. The EU DMA investigation concerns Azure as a cloud gatekeeper, not Microsoft 365 bundling [106].

**Implication for Google.** Wiz is multicloud and scans Copilot Studio agents; Google SecOps faces a bundled competitor in E5 accounts (FACT, M) [107][108]. Option: position Wiz and SecOps as the multicloud layer over Microsoft security rather than a replacement. Gap response: Partner. Trade-off: it concedes the endpoint and identity layers (Defender, Intune, Entra) in Microsoft shops, where Google has no equivalent.

## What Microsoft is not doing

| Absence | Evidence | Reading | Implication for Google |
|---|---|---|---|
| No first-party frontier model that leads independent indexes | No MAI or Phi model has an AA index score; AA top 10 is all Anthropic, OpenAI and Google; MAI-Code-2.1 #13 on Arena WebDev (provisional) [10][42] | A deliberate choice not to duplicate GPT ("the last thing I want to do is use my flops in a way that is just duplicative"), now partly reversed by MAI's frontier pre-training (HYPOTHESIS, M) [2][34] | Gemini's model quality is a real differentiator against Microsoft's own models, but not against the Claude and GPT models inside Copilot |
| No rentable Maia | No SKU or price in the Azure Retail Prices API; SDK preview by sign-up [66][67] | Maia is a cost-down tool for Microsoft's products, not a product (HYPOTHESIS, M) | Google is the only one of the two that rents custom AI silicon ("nearly 100" TPU customers, though the same call also said "over a hundred significant"; GOOGLE-CLAIM [100]). That matters for labs and AI-native companies, not for knowledge-work buyers |
| No Copilot seat count since July 2026 | Hood: "We did not disclose… an update on the Copilot number" [54] | An opacity fact, not evidence of failure. Microsoft now steers investors to usage and consumption metrics (FACT) | Google's own seat figures are equally opaque (Kurian's ">100M seats" is undefined [100]). Do not use Microsoft's silence as a sales argument |
| Stepping back from some neocloud contracts | Nscale options declined (~700 MW Texas, 1.35 GW West Virginia LOI, ~$3B Loughton anchor); Nebius oversight tightened; CoreWeave's Microsoft share falling from ~67% to 36% (INDEPENDENT, M) [16][17] | Pacing, not retreat: Microsoft is shifting to facilities it runs itself, with $329.1B of leases signed [24] | No sign of a demand slowdown at Microsoft. Do not read the pullback as weakness |
| Ending OpenAI exclusivity | 2026-04-27 amendment; OpenAI Frontier on AWS [12][47] | Microsoft traded exclusivity for a revenue share to 2030 and no revenue-share payments of its own (FACT, H) | GPT is no longer a reason to choose Azure. Microsoft's differentiation now rests on the application surface and contract |
| No in-country frontier models in most of APAC | No GPT-6.x in-country in APAC; gpt-5.6-sol in-country only in Australia East, plus an APAC Data Zone; Microsoft 365 Copilot in-country processing re-scoped, eight countries dropped [111][40][88] | Sovereignty is met through partners, private stacks and Data Zones, not frontier models (HYPOTHESIS, M) | Google is no better on frontier models (only Gemini 4 Argon, in Singapore). Its differentiators are Gemini Enterprise in-country in Japan, India and Singapore, air-gapped Gemini on GDC (generation not confirmed) and Claude processing in Singapore [112][90][99] |
| No physical AI or robotics model bet | No announcement in the AI tracks [6] | Edge inference with NVIDIA only (HYPOTHESIS, L) | Not a competitive front with Microsoft today |

## Sources

1. Ignite 2026 keynote recap (Korean) — Microsoft Azure Korea community blog, 2026-11-18. https://microsoft.github.io/azurekorea/ignite-2026-keynote-recap/
2. Satya Nadella — How Microsoft is preparing for AGI — Dwarkesh Podcast, 2025-11-12. https://www.dwarkesh.com/p/satya-nadella-2
3. 2026 Microsoft 365 packaging and pricing updates — Microsoft Licensing, 2026-02-16. https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates
4. Microsoft adds higher-priced Office tier with Copilot as it tries to juice sales with AI — CNBC, 2026-03-09. https://www.cnbc.com/2026/03/09/microsoft-office-365-e7-copilot-ai.html
5. Microsoft Copilot Credits Guide, December 2026 — Microsoft, 2026-12-01. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
6. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
7. Microsoft FY26 Q3 earnings conference call — Microsoft IR, 2026-04-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3
8. More Models, One Copilot — Microsoft Copilot Blog, 2026-09-22. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/more-models-one-copilot/4559035
9. Powering Frontier Transformation with Copilot and agents — Microsoft Copilot Blog, 2026-03-09. https://www.microsoft.com/en-us/copilot/blog/2026/03/09/powering-frontier-transformation-with-copilot-and-agents/
10. LLM Leaderboard — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/leaderboards/models
11. Microsoft-Decision-1.1 is now generally available for fast, low-cost decision making — Microsoft, 2026-11-17. https://commandline.microsoft.com/microsoft-decision-model-ga/
12. The next phase of the Microsoft-OpenAI partnership — Official Microsoft Blog, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
13. OpenAI shakes up partnership with Microsoft, capping revenue share payments — CNBC, 2026-04-27. https://www.cnbc.com/2026/04/27/openai-microsoft-partnership-revenue-cap.html
14. Microsoft made $10bn from OpenAI last quarter, 11% of its revenue — The Next Web, 2026-10-29. https://thenextweb.com/news/microsoft-openai-revenue-10bn-quarter
15. Microsoft FY27 Q1 earnings conference call — Microsoft IR, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
16. Microsoft pulls back from neocloud bets with Nscale, Nebius and IREN (summarizing Bloomberg) — AI News Weekly, 2026-11-05. https://aiweekly.co/alerts/microsoft-pulls-back-from-neocloud-bets-with-nscale-nebius-iren
17. Microsoft is renting less AI capacity, and the neoclouds that built on its contracts are exposed — MLQ.ai, 2026-11-07. https://mlq.ai/news/microsoft-is-renting-less-ai-capacity-and-the-neoclouds-that-built-on-its-contracts-are-exposed/
18. Microsoft FY26 Q4 earnings conference call — Microsoft IR, 2026-07-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4
19. Microsoft FY26 Q2 earnings conference call — Microsoft IR, 2026-01-28. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2
20. Microsoft FY26 Q1 earnings conference call — Microsoft IR, 2025-10-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q1
21. Microsoft FY25 Q4 earnings conference call — Microsoft IR, 2025-07-30. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q4
22. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
23. Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work — Microsoft Copilot Blog, 2026-11-17. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
24. Microsoft 2026 Annual Report (FY26 10-K financial statements) — Microsoft IR, 2026-10-14. https://www.microsoft.com/investor/reports/ar26/index.html
25. Microsoft Ignite 2026 — A Promise To Do Better — Forrester, 2026-11-24. https://www.forrester.com/blogs/microsoft-ignite-2026-a-promise-to-do-better/
26. Evolution of the Copilot pricing model — Microsoft Copilot Blog, 2026-09-25. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416
27. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026-05-01. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
28. Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent — Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent
29. At Ignite 2026, Microsoft makes case to be your work operating system, intelligence layer — Constellation Research, 2026-11-17. https://www.constellationr.com/insights/news/ignite-2026-microsoft-makes-case-be-your-work-operating-system-intelligence-layer
30. What's new in Microsoft Foundry, Ignite 2026 — Microsoft Foundry Blog, 2026-11-24. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
31. Seven new world-class models at scalable price-performance — Microsoft AI, 2026-11-17. https://microsoft.ai/news/microsoft-ignite-2026/
32. Microsoft to expand Azure Maia system to multi-gigawatt deployments — Official Microsoft Blog, 2026-10-12. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
33. Building a hillclimbing machine: launching seven new MAI models — Microsoft AI, 2026-06-02. https://microsoft.ai/news/building-a-hillclimbing-machine-launching-seven-new-mai-models/
34. Frontier Pre-training at Microsoft AI — Microsoft AI, 2026-10-15. https://microsoft.ai/news/frontier-pre-training-at-microsoft-ai/
35. Security for the agentic era, powered by Microsoft Perception — Microsoft Security Blog, 2026-11-17. https://microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception
36. Nadella once again makes the case for Copilot as the OS for work — Reworked, 2026-11-20. https://www.reworked.co/digital-workplace/microsoft-ignite-nadella-once-again-makes-the-case-for-copilot-as-the-os-for-work/
37. GitHub Copilot users threaten exit as metered billing kicks in — The Register, 2026-06-02. https://www.theregister.com/ai-and-ml/2026/06/02/github-copilot-users-threaten-exit-as-metered-billing-kicks-in/5249826
38. Is Microsoft losing the AI race? Copilot web is still stuck at 1% market share — Windows Latest, 2026-01-09. https://www.windowslatest.com/2026/01/09/is-microsoft-losing-the-ai-race-copilot-web-is-still-stuck-at-1-market-share-we-dont-know-how-popular-it-is-on-windows-11
39. Recap of Microsoft Ignite 2026 — InfoQ, 2026-11-26. https://infoq.com/news/2026/11/microsoft-ignite-2026-recap
40. Azure OpenAI Service pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
41. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Official Microsoft Blog, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
42. Microsoft's MAI-Code-2.1 hits Arena's top 13 at 5% of Claude's price — AlphaSignal, 2026-11-25. https://alphasignal.ai/news/microsoft-s-mai-code-2-1-hits-arena-s-top-13-at-5-of-claude-s-price
43. Pricing, including Claude in Microsoft Foundry pricing — Anthropic, 2026-12-05. https://platform.claude.com/docs/en/about-claude/pricing
44. Partner models pricing — Google Cloud, 2026-12-05. https://cloud.google.com/model-garden/partner-models/pricing
45. MAI Code 2 is 96% of Opus 5.5, but 5% is a promo price — Botmonster, 2026-11-30. https://botmonster.com/ai/mai-code-2-is-96-of-opus-5-5-but-5-is-a-promo-price/
46. The next chapter of the Microsoft–OpenAI partnership — Official Microsoft Blog, 2025-10-28. https://blogs.microsoft.com/blog/2025/10/28/the-next-chapter-of-the-microsoft-openai-partnership/
47. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
48. Expanding model choice in Microsoft 365 Copilot — Microsoft 365 Blog, 2025-09-24. https://www.microsoft.com/en-us/microsoft-365/blog/2025/09/24/expanding-model-choice-in-microsoft-365-copilot/
49. The Microsoft 365 app transition to the Microsoft Copilot app — Microsoft Support, 2026-12-05. https://support.microsoft.com/office/22eac811-08d6-4df3-92dd-77f193e354a5
50. Microsoft 365 is paywalling most of Copilot in Office apps — Windows Central, 2026-12-05. https://www.windowscentral.com/microsoft/microsoft-office/microsoft-365-is-paywalling-most-of-copilot-in-office-apps-whats-changing
51. Microsoft 365 pauses Copilot creep after admins cry foul — The Register, 2026-03-18. https://www.theregister.com/2026/03/18/automatic_deployment_copilot/
52. Microsoft Ignite 2026: Building Windows for the next era of work — Windows Experience Blog, 2026-11-17. https://blogs.windows.com/windowsexperience/2026/11/17/microsoft-ignite-2026-building-windows-for-the-next-era-of-work/
53. Ignite 2026: Agents Are Still Coming to Windows 11 — Thurrott, 2026-11-17. https://www.thurrott.com/?p=343991
54. Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
55. The State of Enterprise AI: Budgets Are Growing and Platform Lineups Remain in Flux — Morning Consult, 2026-08-03. https://morningconsult.com/articles/state-of-enterprise-ai
56. An evaluation of DWP's Microsoft 365 Copilot trial — UK Department for Work and Pensions, 2026-01-29. https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial/an-evaluation-of-dwps-microsoft-365-copilot-trial
57. Evaluating the impact of Microsoft Copilot in HMRC (Phase 3) — HM Revenue and Customs, 2026-07-09. https://www.gov.uk/government/publications/evaluation-report-phase-3-trial-of-microsoft-copilot/evaluating-the-impact-of-microsoft-copilot-in-hmrc
58. Microsoft 365 Copilot pilot: DBT evaluation report — UK Department for Business and Trade, 2025-09-01. https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report
59. GitHub launches Copilot Fusion as agents start 40% of pull requests — The Next Web, 2026-10-28. https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents
60. GitHub Copilot plans — GitHub, 2026-12-05. https://github.com/features/copilot/plans
61. Usage-based billing for organizations and enterprises — GitHub Docs, 2026-12-05. https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises
62. Stack Overflow Developer Survey 2026, Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
63. JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
64. Visual Studio Marketplace: GitHub Copilot — Microsoft, 2026-12-05. https://marketplace.visualstudio.com/items?itemName=GitHub.copilot
65. Billing rates and management, Microsoft Copilot Studio — Microsoft Learn, 2026-12-05. https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management
66. Maia 200: The AI accelerator built for inference — Official Microsoft Blog, 2026-01-26. https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/
67. Azure Retail Prices API — Microsoft, 2026-12-05. https://prices.azure.com/api/retail/prices
68. Maia 300 analysis — The Register, 2026-10-13. https://www.theregister.com/a/5302802
69. Azure Cobalt 200 VMs now available, proven on real workloads and built for the agentic era — Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/
70. Infinite scale: The architecture behind the Azure AI superfactory — Official Microsoft Blog, 2025-11-12. https://blogs.microsoft.com/blog/2025/11/12/infinite-scale-the-architecture-behind-the-azure-ai-superfactory/
71. Microsoft Ignite 2026: What's new in Azure, the platform purpose-built for AI — Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/
72. Microsoft delays production of Maia AI chip to 2026 – report — DatacenterDynamics, 2025-06-27. https://www.datacenterdynamics.com/en/news/microsoft-delays-production-of-maia-100-ai-chip-to-2026-report/
73. Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, 2026-12-05. https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx
74. AI Coding Startup Cursor Hits $2 Billion Annual Sales Rate — Bloomberg, 2026-03-02. https://www.bloomberg.com/news/articles/2026-03-02/cursor-recurring-revenue-doubles-in-three-months-to-2-billion
75. Microsoft cancels Claude Code licences after engineers use it too much — People Matters, 2026-12-05. https://www.peoplematters.in/news/ai-and-emerging-tech/microsoft-cancels-claude-code-licences-after-engineers-use-it-too-much-49918
76. Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too — CX Today, 2026-11-18. https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce
77. Gartner: Microsoft Copilot hype offset by ROI and readiness realities — Techpartner.news, 2025-06-26. https://www.techpartner.news/news/gartner-microsoft-copilot-hype-offset-by-roi-and-readiness%20realities-618118
78. What's new in databases at Microsoft Ignite 2026: AI-ready data for apps and agents — Azure SQL Blog, 2026-11-17. https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-databases-at-microsoft-ignite-2026-ai-ready-data-for-apps-and-agent/4570764
79. Foundry Models pricing: Microsoft models — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/microsoft/
80. This Analyst Has Finally Had Enough of AI CapEx at Microsoft — Barchart, 2026-12-05. https://www.barchart.com/story/news/113979/this-analyst-has-finally-had-enough-of-ai-capex-at-microsoft-should-you-be-done-with-msft-stock-too
81. API providers leaderboard — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/leaderboards/providers
82. Provider page: Microsoft Azure — Artificial Analysis, 2026-11-26. https://artificialanalysis.ai/providers/azure
83. Gartner First Take on Microsoft Agent 365 (abstract) — Gartner, 2026-03. https://www.gartner.com/en/documents/7567237
84. Microsoft 365 Copilot SearchLeak: one-click data exfiltration — The Next Web, 2026-06-15. https://thenextweb.com/news/microsoft-365-copilot-searchleak-one-click-data-exfiltration
85. Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative — Microsoft Security Blog, 2026-07-10. https://microsoft.com/en-us/security/blog/2026/07/10/securing-our-future-july-2026-progress-report-on-microsofts-secure-future-initiative
86. Microsoft 365 outage: Company exec lifts lid on the cascading failure that caused lengthy disruption — ITPro, 2026-11-16. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption
87. Advancing digital sovereignty with greater control and choice — Official Microsoft Blog, 2026-10-20. https://blogs.microsoft.com/blog/2026/10/20/advancing-digital-sovereignty-with-greater-control-and-choice/
88. Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot — Microsoft 365 Blog, 2025-11-04. https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
89. CISPE and Microsoft abandon dreams of cloud licensing peace — The Register, 2025-05-16. https://www.theregister.com/2025/05/16/cispe_and_microsoft_abandon_dreams/
90. Gemini is now available anywhere — Google Cloud Blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
91. Google for Startups Cloud Program — AI — Google Cloud, 2026-12-05. https://cloud.google.com/startup/ai
92. Agent Platform pricing: Gemini models — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/pricing
93. Microsoft Bets $33 Billion on Neoclouds like Nebius to Ease AI Crunch — Bloomberg, 2025-10-02. https://www.bloomberg.com/news/articles/2025-10-02/microsoft-neocloud-deals-a-strategy-for-ai-supply-crunch
94. AI features and pricing updates for Google Workspace Business editions — Google, 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
95. Microsoft 365 Copilot pricing — Microsoft, 2026-12-05. https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
96. Empowering businesses with AI — Google Workspace Blog, 2025-01-15. https://workspace.google.com/blog/product-announcements/empowering-businesses-with-AI
97. Configure Workforce Identity Federation with Microsoft Entra ID — Google Cloud, 2026-12-05. https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id
98. Gemini Enterprise release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
99. Data residency (Generative AI on Vertex AI) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
100. Alphabet 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
101. Google launches Antigravity 2.0 with an updated desktop app and CLI tool — TechCrunch, 2026-05-19. https://techcrunch.com/2026/05/19/google-launches-antigravity-2-0-with-an-updated-desktop-app-and-cli-tool/
102. Q2 2026 earnings call: Remarks from our CEO — Google, 2026-07-22. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
103. Gemini Code Assist sunset — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
104. Cloud TPU pricing — Google Cloud, 2026-12-05. https://cloud.google.com/tpu/pricing
105. Microsoft's business software ecosystem (case page) — UK Competition and Markets Authority, 2026-12-02. https://www.gov.uk/cma-cases/microsofts-business-software-ecosystem
106. Commission launches market investigations on cloud computing services under the Digital Markets Act — European Commission, 2025-11-18. https://digital-markets-act.ec.europa.eu/commission-launches-market-investigations-cloud-computing-services-under-digital-markets-act-2025-11-18_en
107. Google completes acquisition of Wiz — Google Cloud Blog, 2026-03-11. https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz
108. Next '26: Redefining security for the AI era with Google Cloud and Wiz — Google Cloud Blog, 2026-04-22. https://cloud.google.com/blog/products/identity-security/next26-redefining-security-for-the-ai-era-with-google-cloud-and-wiz
109. Supported AI models in GitHub Copilot — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/reference/ai-models/supported-models
110. Microsoft for Startups — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/startups
111. Region availability for Foundry Models sold by Azure — Microsoft Learn, 2026-10-19. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability
112. Gemini Enterprise locations — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/locations
