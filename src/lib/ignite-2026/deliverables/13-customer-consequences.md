# Customer and competitive consequences: by segment and across JAPAC

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

This document asks what Microsoft Ignite 2026 changes for each customer segment and each JAPAC market, and what Google Cloud should do about it. The mandate's §8 questions for each announcement are answered in `02-announcement-inventory.md`, and this document does not repeat them. Positions use the study's scale. Each finding says whether the advantage comes from distribution or from technology. Each move gives a priority, a response type and a trade-off. Where a fix is the same as a re:Invent action, this document cites the re:Invent ID and keeps its priority unless the Microsoft evidence justifies a change. New moves that apply only to Microsoft are numbered IG-CC-01 onward; the action plan may adopt or renumber them.

## 1. What changed for customers at Ignite 2026

**Product changes.**
- **New Copilot.** Three parts reached GA: Home (Chat plus Cowork), Office in Copilot, and the Copilot Managed Runtime (FACT, H) [1][2].
  - Autopilot, Workspaces and Today are in the Frontier program only. This study treats them as Private preview.
  - Copilot Code is Announced (dated, December) [1].
- **More model choice inside Microsoft 365.**
  - Claude Opus 5.5 runs in Word, Excel, PowerPoint, Chat, Cowork and Copilot Studio. Microsoft built Cowork with Anthropic (MSFT-CLAIM, H) [2].
  - GPT-6.2 is GA according to the keynote and InfoQ, and it has a price on the Azure pricing page (FACT, M) [4][26].
  - Microsoft added seven MAI models. MAI Code 2 and MAI Code Flash are GA in GitHub Copilot [5].
  - Decision-1.1, Microsoft's routing model, is built on Google's Gemma 4 26B A4B (FACT, H) [6].
- **A control plane that reaches beyond Microsoft.**
  - Agent 365 has been GA since 2026-05-01 for Microsoft-estate agents. At Ignite, Microsoft previewed its discovery of agents on AWS and Google Cloud, and Entra Agent IDs for Autopilot agents (Public preview). It also shows agents from Anthropic, Databricks, OpenAI and Salesforce. Governance of shadow agents and MCP servers is in preview (MSFT-CLAIM, M) [1][2][15].
  - Entra Agent ID for local agents, such as Claude Code and GitHub Copilot CLI, is in preview [1].
  - Microsoft IQ is GA but has no SKU of its own [8].
- **Coexistence with business-application vendors** (FACT, M) [1][9].
  - Contact Center Intelligence is GA. It puts Microsoft agents on top of Genesys and other contact-center platforms.
  - Salesforce in Copilot is in preview. Sales Cloud in Teams is a pilot. Zero-copy data sharing between Data 360 and Fabric is GA.
  - In the same week, Microsoft made Dynamics 365 Activate GA. It is an agentic migration tool off Salesforce CRM.
- **Infrastructure.**
  - Foundry adds a latency SLA from December 2026 for provisioned and priority deployments (FACT, M) [28].
  - Cobalt 200 is GA in 14 regions. Australia East, Indonesia Central and Korea Central are among them [30].
  - Maia 200 is still for Microsoft's own services only.

**Pricing and packaging changes.** For customers, the packaging matters more than any single product.
- **Seat prices** (FACT, H) [13][14][15].
  - Microsoft 365 Copilot: $30 per user-month.
  - Copilot Business (up to 300 users): $21, with an $18 promotion until 2026-12-31.
  - E7: $99. It bundles Copilot, E5, the Entra Suite and Agent 365.
  - Agent 365 alone: $15.
  - E3 rose to $39 and E5 to $60 on 2026-07-01.
- **Consumption on top of the seat** (FACT, H) [16][17][18].
  - Copilot Credits list at $0.01 each.
  - Cowork, Copilot Code, Autopilot, the Work IQ APIs and frontier models in Copilot Chat (such as Fable and Astra) all consume Credits on top of the seat.
  - Each Autopilot agent carries 100 Credits ($1) a month, plus whatever it consumes.
  - A licensed user's standard agent usage is not charged.
  - Credits are pooled across the whole tenant.
- **Billing defaults.**
  - Usage billing stays off until an admin creates a spending policy [2].
  - The exception is Copilot Business bought through CSP resellers. There, usage billing is on by default from 2026-12-01, with a default cap of 4,000 Credits (FACT, M; reported) [19].
- **AI Flex Plan.** One monetary commitment funds Copilot Credits, Foundry, GitHub AI and Security Copilot (FACT, H) [16].
- **GitHub Copilot** moved to usage-based billing on 2026-06-01 and added a $100 Max plan [22].
- **Microsoft's stated intent.** Nadella calls the model "per-seat-plus-consumption" and says "consumption opens up business-funded demand" beyond IT budgets (MSFT-CLAIM, H) [20].
- **Independent reactions** (INDEPENDENT, M).
  - Forrester reports that customers were unsure whether they "needed to purchase all four products" in Microsoft IQ [10].
  - Reworked says usage charges "could strain budgets" [12].

**Trust changes.**
- **The outage.** Microsoft 365 was down for about 24 hours on 12–13 November. Exchange, Outlook, Teams, SharePoint, Copilot and Defender were all affected. Microsoft blames a latent defect in a gateway fix (FACT, H) [31].
  - Nadella opened the keynote with an apology [11].
  - Microsoft declared an internal "Code Red" with a one-hour resolution target. That target is not an SLA (INDEPENDENT, M) [32].
- **A pattern, not a single event.** The outage came a year after the Azure Front Door outage of October 2025. The Register called it "a crash course in dependence on Redmond" [33].
- **Google's record, for symmetry.** A global Service Control failure on 2025-06-12 had about 3 hours of core impact on Vertex, the Gemini API and Workspace. No Google incident of comparable length to the Microsoft 365 outage was found in 2025–26 (FACT, H) [147].
- **Contract terms did not change.** The Microsoft 365 Copilot SLA is 99.5%. The Gemini Enterprise and Workspace SLAs were not captured; Google's Gemini inference API SLA (99.5%) is not the comparable term (FACT, H) [28][60].
- **Security.** Three data-exfiltration chains in Copilot have been reported since June 2025. All are fixed, and none was exploited in the wild (INDEPENDENT, M) [51].
- **Regulators are active** (FACT, H) [47][48].
  - The UK CMA has proposed strategic market status for Microsoft's business-software ecosystem. Its final decision is due 2027-02-13.
  - The EU's DMA cloud investigation made a preliminary finding that Azure should be designated. It concerns Azure as a cloud gatekeeper, not Microsoft 365.
  - No remedy will arrive before 2027.
- **Google's trust problem is different: spend controls.** One customer reports that a Vertex budget alert fired 10 hours late on a $76K bill (OTHER-CLAIM; unverified) [46].

**What did not change.**
- No announcement was specific to JAPAC.
- There was no update on in-country processing for Microsoft 365 Copilot.
- No new country data center was announced, and no capacity numbers were given.
- No Copilot seat count was given. Microsoft stopped disclosing it in October 2026 (FACT, H) [19]. That is a fact about opacity, not evidence that Copilot is failing.

**Net reading (HYPOTHESIS, M).**
- Ignite changed the contest from "which assistant" to "which control plane, and which bill".
- Microsoft opened its estate: Claude inside Office, Salesforce and Genesys inside Copilot, and (in preview) discovery of agents on other clouds. This removes reasons to add a second vendor. It is a distribution advantage, not a technology advantage.
- Microsoft also made its bill harder to forecast. That gives Google an opening, but only if Google's own prices are predictable and published. Google publishes no enterprise edition prices or overage rates, and over the same weeks it is changing its prices [58]:
  - 2026-11-13: billing starts for failed outputs over 32K tokens.
  - 2026-11-30: a launch promotion ended.
  - 2027-01-01: Flash list prices double.
  - 2027-01-12: billing starts for Gemini 4 cache writes.
- In JAPAC, Ignite changed nothing directly. The consequences there come from Microsoft's global packaging, from the outage, and from residency facts that predate Ignite.

## 2. Segment implications

### 2.0 Summary

| Segment | Google position | Source of advantage | What decides it | Highest-value Google move |
|---|---|---|---|---|
| AI-native startups | At parity | Mixed | Which lab they choose, credits, price stability | re:Invent P0-2 and GT-05 |
| Digital natives | At parity | Technology | Model mix, quota, cost per task | re:Invent P0-1; IG-CC-01 single AI commitment (scope is a P0 decision) |
| Large enterprise, Microsoft 365-standardized | Materially behind | Distribution, in Microsoft's favor | EA renewal, Entra, Microsoft 365 data, regulated entry conditions | IG-CC-02 coexistence inside Outlook and Teams |
| Large enterprise, mixed estate | Behind but recoverable | Distribution | Which suite holds the data | IG-CC-03 offer for seats without paid Copilot (gated option; mid-size firms first) |
| Large enterprise, Workspace estate | Ahead today, potentially temporary | Distribution, in Google's favor | Clear packaging; ChatGPT and Claude Enterprise | re:Invent CM-04; IG-CC-04 |
| Regulated industries | Behind but recoverable | Mixed | Residency, model lifecycle, standing with regulators | re:Invent P0-2 and CM-03; IG-CC-05 |
| Software companies and ISVs | Behind but recoverable | Distribution | Reach into Microsoft 365 buyers; agent interoperability | IG-CC-06 Agent Gateway GA, working with Agent 365 |
| Developers and engineering leaders | Materially behind | Distribution, in Microsoft's favor | Code host, IDE, model quality, billing | re:Invent CM-04, PE-12 and P0-6; IG-CC-08 (P0, as MS-P0-1) |
| CIOs | Materially behind in Microsoft 365 estates; at parity elsewhere | Distribution | Governance, vendor consolidation, reliability | IG-CC-06 |
| CTOs | At parity | Technology | Model quality, latency terms, capacity | re:Invent P0-1, P0-3 and P0-5 |
| CFOs | At parity | Commercial | Seat price against how predictable the bill is | re:Invent P0-2 and PE-10; IG-CC-09 |

### 2.1 AI-native startups

**Google position: At parity (M).** In this segment, both hyperscalers come second to the model labs.

**What they buy and how they decide.**
- They buy tokens from the best model for their product, plus credits, accelerator capacity and high rate limits.
- Founders choose the lab first. Then they choose the channel with the most credits, the highest quota and the most predictable bill (HYPOTHESIS, M).
- Menlo's survey puts enterprise model-API share at Anthropic 55%, OpenAI 31% and Google 9% (INDEPENDENT, M) [43]. Menlo is an Anthropic investor.
- Claude costs the same on every cloud: Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, Fable 5.2 $8/$40 per 1M input/output tokens (FACT, H) [81].

**Ignite announcements that matter.**
- GPT-6.2 is GA with published prices: Astra $8/$40 and Sol $2/$10 (FACT, M) [26].
- MAI Code 2 is claimed to give "98% of GPT-6.1 Sol at 40% of the price" (MSFT-CLAIM) [5].
  - A third-party replay put it at about 81% of Sol per task, and found that the low price is promotional (INDEPENDENT, L–M) [45].
  - No MAI or Phi model has an Artificial Analysis score [44].
- Decision-1.1 is on OpenRouter and Vercel from $0.042 per 1M input tokens [6].
- Foundry cost budgets are in preview and cover GPT and o-series models only [7].
- Foundry adds a latency SLA [28].
- OpenAI's exclusivity with Azure ended with the April 2026 amendment (FACT, H) [21]. Azure is no longer the only cloud for OpenAI models. Google's Agent Platform still does not carry them.

**Where Microsoft gained.**
- One bill and one quota system for OpenAI, Anthropic and MAI models.
- A published latency SLA.
- Cheap first-party models to anchor cost conversations. Their quality is unverified.
- These are technology and commercial gains, not distribution gains.

**Where Google is better placed (technology).**
- **Claude in batch.** Vertex offers 50% batch pricing on Sonnet 5.5, Haiku 5.5 and Fable 5.2, and 62.5% on Opus 5.5 (FACT, H) [57]. The research found no Foundry batch price for Claude (gap).
- **Open-weight models cost less on Vertex.** gpt-oss-120b is $0.09/$0.36 on Vertex against $0.15/$0.60 on Foundry, 40% less (FACT, M) [57][99].
- **Accelerators.**
  - Ironwood lists at $12.00 per chip-hour. Azure's GB200 lists at $27.04 per GPU-hour, and Azure publishes no GB300 price. These prices are not normalized for performance (FACT, H) [82][99].
  - In MLPerf Training v6.1, Ironwood used about 42% fewer accelerator-minutes than Azure's GB200 submission and about the same as NVIDIA's own GB300 system (FACT, H for the times; ESTIMATE, M for the ratios). The lead is over Azure's GB200 fleet, not over NVIDIA's current generation, and it narrows as Azure moves to GB300. This covers training only; there is no Ironwood inference result [52].
- **Credits.** Google documents AI startup credits of up to $350K over two years (FACT, H) [70]. Microsoft for Startups offers up to $150K of Azure credits (FACT, H) [143]. Google's headline is larger; the terms were not compared.
- **Gemma.** Microsoft built Decision-1.1 on Gemma 4 (FACT, H) [6]. This shows Gemma's quality as a small base model. It is open-weights, so it earns Google no revenue and gives it no leverage over Microsoft.

**Where Google is behind.**
- **No OpenAI proprietary models on Agent Platform.** The reason is contractual.
- **Unstable prices.** These are direct costs for a startup whose gross margin depends on token prices (FACT, H) [58][68]:
  - The Carbon and Argon launch promotion ended on 2026-11-30.
  - Failed outputs over 32K tokens are billed from 2026-11-13.
  - Flash 3.6–3.8 list prices double to $1.50/$7.50 on 2027-01-01.
  - Gemini 4 cache writes are charged from 2027-01-12.
  - Argon was deprecated on the Gemini API after about ten weeks.
- **Access to the top model.** Gemini 4 Neon is "available to verified enterprise customers in select regions" (FACT, H) [56].
- **Quotas are hard to compare.** Azure publishes quota tiers 1–6; Astra ranges from 250K to 15M tokens per minute [27]. Vertex uses organization-level throughput, which Google says is "not a hard cap" [59]. The two cannot be reduced to one ratio.
- **Latency terms.** Microsoft has a financially backed latency SLA for provisioned deployments; Google's latency SLO covers only Gemini 2.5. Neither has a verified latency term on its current flagship: Microsoft publishes neither its per-model targets nor GPT-6.2 coverage (FACT, M) [28][60].
- **Claude cost per task.** Artificial Analysis measured Google's Claude endpoint as the dearest per task on every setting, at max and low effort. The cause is unexplained (INDEPENDENT, M; Insufficient evidence until reproduced, re:Invent P0-4) [149][150].

**What Google should do.**
1. **Make prices and model lifecycles predictable:** re:Invent P0-2. This covers the D2 Flash decision by 2026-12-28, no silent model substitution, an end to billing for failed outputs, and six months' notice of changes. Priority unchanged; Ignite adds no new pressure from startups. Trade-off: margin forgone, as stated in the action plan.
2. **Run the startup motion:** re:Invent GT-05. Lead with Claude batch prices (half price on Sonnet, Haiku and Fable; 62.5% of list on Opus) and with lower open-weight prices (P1, Improve distribution). Do not claim Claude costs less per task on Google until re:Invent P0-4 reproduces the measurement. Trade-off: grows partner-model and open-weight usage rather than Gemini usage.
3. **Offer a latency objective for Gemini 4:** the SLO in re:Invent P0-3. Microsoft's December latency SLA means buyers will now ask for latency terms in writing. Priority unchanged. Trade-off: capacity must be held back to meet the objective.

**What would change the view.**
- Independent tests showing MAI models match frontier quality. That would make Azure the cheap-and-good default.
- [INPUT: churn of startup cohorts away from Gemini after the 2026-12-01 price changes].
- A reproduction of the Claude cost-per-task gap on Vertex (re:Invent P0-4).

### 2.2 Digital natives

**Google position: At parity (M).**

**What they buy and how they decide.**
- They buy multi-model platforms, data platforms and committed-use discounts. They care about quota and cost per task.
- Many already run on more than one cloud. Engineering chooses, and finance reviews the commitment (HYPOTHESIS, M).
- **Survey evidence** (INDEPENDENT, M) [38]:
  - Across all US businesses, 55% have Gemini approved or in use, against 45% for Copilot. Both figures likely include free use (the Gemini app and Copilot Chat), so they measure presence, not paid adoption.
  - Among firms with 5,000+ staff, only 27% have one primary AI platform, and 36% expect to replace one within 12 months.

**Ignite announcements that matter.**
- The AI Flex Plan.
- GPT-6.2.
- Claude in Foundry. It is deployable only in Global Standard and the US Data Zone [100].
- The Foundry latency SLA.
- Agent 365 Cost Management, in Public preview [1].
- Foundry Programmed Training and Baseten serverless, both in preview [7].

**Where Microsoft gained.**
- **The AI Flex Plan.** One commitment funds GitHub, Foundry and Copilot. For digital natives already standardized on GitHub, this makes it cheaper to consolidate AI spend on Microsoft (HYPOTHESIS, M). It is commercial packaging, and it is a distribution advantage.
- **The limit is capacity.** Microsoft says "Customer demand continues to exceed available supply" (MSFT-CLAIM, H) [20].

**Where Google is better placed.**
- **Prices:** Claude batch and open-weight prices, as in §2.1.
- **Data platform:** BigQuery. This is not specific to Ignite.
- **Training:** Ironwood's list price, and MLPerf training efficiency at parity with NVIDIA's GB300 and ahead of Azure's GB200 submission [52][82].
- **Capacity: no proven lead.** The re:Invent study corrected this. Google has shown no lead in accelerator capacity that customers can actually obtain. Microsoft's shortage helps Google only where Google can show available capacity.

**Where Google is behind.**
- No OpenAI models.
- **No latency term on a current Gemini model.** Google's latency SLO covers only Gemini 2.5; Microsoft's SLA covers provisioned deployments, with per-model targets unpublished [28][60].
- **Spend controls are not trusted** [46][65]. The $76K late alert, one customer's unverified report (OTHER-CLAIM), is the example. Real-time spend caps were announced on 2026-10-08 and have not shipped.

**What Google should do.**
1. **Capacity, quota and reliability terms:** re:Invent P0-1. Priority unchanged.
2. **Enforce spend caps:** re:Invent PE-10. Priority unchanged. Microsoft's Agent 365 Cost Management and Foundry budgets are still in preview, so Google can still get there first. Trade-off: hard caps cut revenue at the moments customers consume most.
3. **IG-CC-01: offer one AI commitment that matches the scope of the AI Flex Plan** (Improve distribution). It should cover Agent Platform, Gemini Enterprise, Workspace and Antigravity. The action plan makes its scope a P0 decision by 2027-01-04 (MS-D3), because the AI Flex Plan commits AI budgets at each EA renewal (HYPOTHESIS, M). Execution stays P1 (MS-CM-01), and becomes P0 if the 30-day review finds deals lost to EA bundling. [INPUT: which Google products already draw down a Google Cloud commitment]. Trade-off: blurs product P&Ls, and can lower price realization as discounts spread across product lines.

**What would change the view.**
- How many customers take up the AI Flex Plan (research gap).
- Azure capacity easing.
- Google's spend caps reaching GA.

### 2.3 Large enterprises

The evidence supports splitting large enterprises by estate.
- **Large firms lean to Microsoft.** Among US firms with 5,000+ staff, Copilot is approved or in use at 73%, against 47% for Gemini (INDEPENDENT, M) [38]. Both figures likely include free use; they measure presence, not paid adoption.
- **Microsoft's usage claims** (MSFT-CLAIM, M) [2]:
  - "Nearly 80% of the Fortune 500" use Cowork.
  - E7 has "millions" of seats.
- **Paid Copilot seats** passed 30M at the last disclosure (MSFT-CLAIM, H that it was said). That is about 6% of the commercial base (ESTIMATE, M; built on Microsoft's earlier framing of "~3% at 15M") [19].

**What they buy and how they decide.**
- They sign three-year Enterprise Agreements (EAs). They buy suites (E3, E5, E7) together with identity (Entra) and security.
- AI is usually added at renewal. The CIO and procurement decide, while business units increasingly fund consumption (HYPOTHESIS, M). This matches Nadella's "business-funded demand" [20].

**Ignite announcements that matter.**
- E7.
- Claude in Office.
- Cowork.
- Microsoft IQ.
- Agent 365's discovery of agents on other clouds (preview).
- Business plugins that ChatGPT and Claude can use [1].
- The outage.
- The E3 and E5 price rises.

**Microsoft 365-standardized estates: Materially behind (M–H; distribution).**
- **Where Microsoft gained (distribution).**
  - Claude inside Office removes the main reason to add a second assistant (HYPOTHESIS, M).
  - E7 turns AI into a line item in the bundle.
  - Agent 365 claims to be the enterprise's agent registry.
- **Where Google is better placed: coexistence features have shipped.**
  - Gemini Enterprise's Microsoft 365 data store and actions went GA on 2026-11-19 [65].
  - Workforce federation with Entra ID works [76].
- **Price: no advantage either way.** No enterprise suite comparison is possible from list prices: Workspace Business plans stop at 300 users, and Google publishes no Workspace Enterprise or Gemini Enterprise Plus price. The AI seat lists at parity: Gemini Enterprise Standard from $30 against Microsoft 365 Copilot at $30 (FACT, H for Microsoft; M for Google) [14][75].
- **Evidence on value (both vendors).**
  - Six public-sector evaluations of Copilot find self-reported savings of 10–26 minutes a day. None measured a productivity gain, and the UK's DBT found no evidence that time savings improved productivity (INDEPENDENT, H) [34][35][36][145].
  - HMRC estimated about £50m a year net at 50,000 licenses from self-reported savings (INDEPENDENT, H) [144], and then bought more than 15,000 seats (MSFT-CLAIM).
  - None of the evaluations covers financial services, and all predate Copilot agents and Cowork.
  - Gartner's figure, that 5% of organizations that finished a pilot were moving to a larger deployment, comes from a 2025 survey of 187 IT leaders on the pre-agent product (INDEPENDENT, M) [37].
  - No independent evaluation of Gemini exists, so Copilot's measured savings cannot be lent to Gemini. Only a customer pilot that measures both supports a claim either way.
- **Resilience: not a Google advantage.** The outage raises a resilience question for every vendor. Gemini Enterprise over Microsoft 365 shares Microsoft's dependency, so it is not an answer to concentration (HYPOTHESIS, M) [33]. Whether the outage changes buying is a weak hypothesis (L): EA renewals rarely turn on one outage.
- **Where Google is behind.**
  - **AI is already in the seat.** Eligible Microsoft 365 plans include Copilot Chat at no extra charge, and the July 2026 E3 and E5 increases were tied to "Copilot Chat enhancements" (FACT, H) [13][14]. A Gemini seat is a second AI line item.
  - **No presence inside Microsoft's apps.** The research found no Gemini add-in for Outlook, Office or Teams (FACT, M) [65].
  - **Fewer connectors.** Gemini Enterprise has "over 100" connectors, against the 350+ Microsoft claims [75].
  - **Labels.** Gemini Enterprise has no published commitment to honor Purview sensitivity labels, encryption or DLP when reading Microsoft 365 content. Google's only dated label promise, "by the end of the year", covers preserving MIP labels and encrypted email during migration into Workspace, and no delivery was found (FACT, M) [151].
  - **Entry conditions in regulated estates.** Banks, insurers and public bodies also require a third-party-risk review and a data-protection impact assessment; retention, legal hold and eDiscovery of Gemini interactions; audit export to their own SIEM; the data-store index location and permission-sync latency; Conditional Access and Intune coverage of Gemini clients; a Gemini Enterprise SLA (not captured); joint escalation with Microsoft; and financial-services contract terms. Most have no public status [INPUT: status of each control].
  - **Identity.** In most of these estates, Google is a federated service provider to Entra [76].
  - **Agent governance.** Agent 365 is GA for Microsoft-estate agents, and its discovery of agents on other clouds is in preview. Agent Gateway's cross-cloud governance has been in Limited Preview since 2026-11-11 [15][69].
- **What Google should do.**
  1. **IG-CC-02: work inside Microsoft's surfaces** (P1, Build; MS-PE-01 in the action plan, with a 30-day gate).
     - Ship Gemini Enterprise inside Outlook and Teams, and make Entra the default onboarding path.
     - Commit dates for honoring Purview labels, encryption and DLP when reading Microsoft 365 content (MS-PE-03b), and for retention, eDiscovery and audit export of Gemini interactions.
     - The gate counts opportunities lost, stalled, disqualified at security or architecture review, or not pursued, plus input from regulated design partners. Missing data is unknown, not "no loss".
     - Trade-off: this reinforces Microsoft 365 as the system of record and makes Google a feature on Microsoft's surface.
  2. **Do not raise the outage in pitches or board reviews.** Where a customer's operational-resilience program asks for a continuity or exit plan for its productivity suite, offer the Workspace business-continuity option (ledger W-023) as a conversation separate from AI [146]. Run this under re:Invent GT-03, proof-standard selling. Trade-off: gives up a short-lived news hook, and the continuity offer has no published price.
  3. **Deliberately concede** the productivity suite in these accounts during the current EA term. Compete for the agent, data and model layers instead. Trade-off: forgoes Workspace seat revenue in the largest accounts.
- **What would change the view.**
  - [INPUT: Gemini Enterprise opportunities in Microsoft 365-standardized accounts lost, stalled, disqualified at security or architecture review, or not pursued since 2026-07-01, with reason codes].
  - Microsoft resuming seat disclosure.
  - How many customers attach E7.

**Mixed estates: Behind but recoverable (L–M; distribution).**
- **Where Microsoft gained.** Business plugins now work with ChatGPT and Claude, and Agent 365 previews discovery of Google Cloud agents [1]. The Microsoft estate becomes the hub even where other suites are present.
- **Where Google is better placed.** Where part of the estate already runs Workspace, Google is already an approved supplier, and Gemini Enterprise can read both suites through its Microsoft 365 data store (GA 2026-11-19) [65].
- **What the seat numbers say.**
  - About 94% of Microsoft 365 commercial seats had no paid Copilot license in July (ESTIMATE, M; from the ~6% above). Most of those seats include Copilot Chat at no extra charge, with custom agents metered; since 2026-04-15, unlicensed Chat users have no Copilot inside the Office apps [14][148]. Many are frontline seats, and most belong to buyers who have so far not paid for an assistant. The pool for a Gemini seat is unsized.
  - Gemini Enterprise Business ($21) is limited to small firms (1–300 seats in one record, 1–500 in another; M), where Copilot Business also lists at $21 ($18 on promotion to 2026-12-31). In enterprise accounts, Gemini Enterprise Standard from $30 matches Microsoft 365 Copilot at $30 (FACT, H for Microsoft; M for Google) [14][75].
- **What Google should do.** **IG-CC-03: an offer for seats without paid Copilot** (P1, Improve distribution; MS-CM-04 in the action plan).
  - Sell Gemini Enterprise over the Microsoft 365 data store to employees without a paid Copilot license. Anchor on Standard (from $30); Business ($21) applies only to small firms.
  - This is the customer face of MS-BET-1, which the bets document now holds as a gated P1 option, not a ranked bet. Start with mid-size firms outside regulated industries.
  - Scale only when the Outlook and Teams add-in is GA, label-aware retrieval, retention and eDiscovery have shipped, and [INPUT: pilot-to-paid conversion] has cleared a set threshold for two quarters.
  - Trade-off: no price advantage over Copilot's $30 list in enterprise accounts, so the case rests on fit and model choice. It competes with AI already included in the seat, reinforces coexistence rather than replacement, and Microsoft can answer cheaply with E7 bundling, discounts or the included Copilot Chat.

**Workspace estates: Ahead today, potentially temporary (M; distribution in Google's favor).**
- **Where Google is better placed.**
  - Workspace Business plans include Gemini: Starter $7, Standard $14, Plus $22. They are capped at 300 users [72].
  - For a small business, Microsoft 365 Business Standard plus Copilot Business costs $420 per user-year ($282 on a current promotional bundle, confidence M). Workspace Business Standard costs $168 (ESTIMATE, from list prices) [14][72].
  - Included Gemini is a pricing choice, not technology. Google raised Business Standard from $12 to $14 (+17%) and Plus from $18 to $22 (+22%) when it included Gemini in January 2025 (FACT, H) [152].
  - Google claims 13M+ Workspace customers (GOOGLE-CLAIM) [74].
- **The threat** is ChatGPT Enterprise and Claude Enterprise more than Copilot (HYPOTHESIS, M).
- **Where Google is behind.**
  - **Two overlapping AI packages, and repeated renames** [65].
    - Agentspace became Gemini Enterprise.
    - NotebookLM Enterprise became Gemini Notebook for business on 2026-11-12.
  - **Data regions.** Workspace data can be held only in the US or the EU, and Gemini is excluded from the Data Region edition (FACT, M) [73].
- **What Google should do.**
  1. **Publish Gemini Enterprise and Workspace Enterprise prices and overage rates:** re:Invent CM-04. This is the precondition for BET-1 extended, "Price-protected AI work" (rank 2 in the bets document), and for any switching pitch above 300 users. Trade-off: less room for deal-by-deal discounting.
  2. **IG-CC-04: one statement of AI entitlement for Workspace customers** (P1, Improve distribution). It should list which Gemini Enterprise features are included and which are paid. Trade-off: may reduce Gemini Enterprise upsell.

### 2.4 Regulated industries

**Google position: Behind but recoverable (M).** On sovereign and air-gapped AI on customer premises, Google is Ahead today, potentially temporary.

**What they buy and how they decide.**
- They buy residency, sovereignty controls, audit evidence, stable model lifecycles and contractual SLAs.
- Risk and compliance teams hold a veto.
- Suppliers that regulators and governments already use start with an advantage (HYPOTHESIS, M).

**Ignite announcements that matter.**
- The sovereignty package of 2026-10-20, restated at Ignite [29][1].
  - The Sovereign Control Panel is in preview, for the EU only.
  - Foundry Local on Azure Local is GA.
- Data Zones.
- The latency SLA.
- Agent 365 governance.
- Entra Agent ID.
- Defender runtime protection for local agents (GA) [1].
- The outage, and the exfiltration chains.

**Where Microsoft gained.**
- **Data Zones** in the US, EU and APAC offer GPT-6.2 on pay-as-you-go [96][99].
  - The caveat for compliance teams: Microsoft "can add regions to either data zone without prior notice" (FACT, H) [96].
- **Foundry Local on premises.**
- **Government relationships**, such as Australia's whole-of-government agreement and IRAP assessments [103][104]. These are distribution advantages.

**Where Google is better placed.**
- **Sovereign and air-gapped AI** (technology).
  - Gemini on Google Distributed Cloud (GDC) air-gapped has been GA since 2025-08-28. GovTech Singapore, HTX and CSIT are named early users (FACT, H) [64]. Which Gemini generation runs air-gapped was not confirmed.
  - Microsoft's on-premises offer runs local models. The research found no on-premises frontier OpenAI model from Microsoft (gap).
  - The lead may be temporary. AWS now offers Claude on premises [83].
- **In-country productivity AI** in Japan, India and Singapore. Gemini Enterprise offers it, on Flash-class models with an allowlist, while Copilot's in-country processing has slipped. Whether regulated buyers require it is unproven (§4.3).

**Where Google is behind.**
- **Residency of the newest models.** Gemini 4 Neon, Hydrogen and Carbon are processed only in the global, us and eu locations [54][56].
- **Coexistence over Microsoft 365 meets the entry conditions in §2.3.** A pilot on production Microsoft 365 content likely follows a third-party-risk review and a data-protection impact assessment, so two to three quarters; scale takes 18–30 months (HYPOTHESIS, M).
- **Workspace data regions** are US and EU only [73].
- **Lifecycle churn** [68][65][78]:
  - Argon was deprecated on the Gemini API after about ten weeks.
  - Gemini 2.5 Pro was removed from Gemini Enterprise in Japan on 2026-10-20.
  - Google's policy promises at least 12 months for GA models. Customers still face forced migrations every 12–16 months, and for a bank each one means revalidating model risk.
- **Microsoft's incumbency** with regulators and governments.

**What Google should do.**
1. **Reuse the re:Invent actions, with priorities unchanged:**
   - P0-2: model lifecycle.
   - P0-3: ungating Neon.
   - CM-03: GDC pricing.
   - EC-02: KDDI's Gemini on GDC to GA.
2. **IG-CC-05: publish a dated residency roadmap** (P1, Build).
   - It should cover Gemini 4 and the Gemini Enterprise features that are global-only today (Grounding and the Gemini 4 models), for markets outside the US and EU.
   - Commit that any multi-region has a fixed, published membership that changes only with notice.
   - Trade-off: every date becomes a ledger item, and fixed membership limits how capacity can be balanced.

**What would change the view.**
- Copilot in-country processing reaching GA in Australia and India in December.
- [INPUT: regulated deals lost on residency or lifecycle].

### 2.5 Software companies and ISVs

**Google position: Behind but recoverable (M; distribution).**

**What they buy and how they decide.**
- They want reach into the tools customers use every day. They also want marketplace and co-sell programs, model access, and interoperability for their own agents.
- Product and partnership leaders decide. The key question is where their agent appears to the end user (HYPOTHESIS, M).

**Ignite announcements that matter.**
- **Salesforce** (preview, pilot and GA in parts) and **Genesys** (Contact Center Intelligence GA).
- **Dynamics 365 Activate** for migrating off Salesforce (GA) [1][9].
- **Agent 365's discovery of agents on other clouds** (preview).
- **Business plugins** served to ChatGPT and Claude.
- **Work IQ plugins** for OpenAI and Anthropic. Microsoft's blog says GA; the Book of News says "coming soon". This study classifies them as GA claimed, unconfirmed [1][2].
- **Copilot SDK 2.0.**
- **Foundry Toolboxes** (GA): an MCP endpoint and an A2A tool [7].

**Where Microsoft gained (distribution).**
- Copilot is now the surface where SaaS agents meet Microsoft 365 users.
  - CX Today called Contact Center Intelligence "the best argument yet for not replacing anything" [9].
  - Forrester called the Salesforce tie-up "overdue" [10].
- It is also a rivalry. Microsoft sold migration off Salesforce in the same week.

**Where Google is better placed.**
- **Salesforce.** Agentforce on Gemini is GA, and Hyperforce runs on Google Cloud in North America (OTHER-CLAIM, M) [77].
- **Open agent standards and cross-cloud governance** [69].
  - Google promotes A2A.
  - Wiz scans Copilot Studio agents.
  - Agent Gateway governs agents on EKS and AKS, including MCP and A2A traffic. It is in Limited Preview.
- **Less overlap with ISVs.** Google does not sell a CRM, so it competes less with Salesforce's core (HYPOTHESIS, M). CX Agent Studio does compete with contact-center vendors.

**Where Google is behind.**
- Agent 365 is GA for Microsoft-estate agents, and Google has no equivalent there. Across clouds, both are previews: Agent 365's discovery is in preview and Agent Gateway is in Limited Preview.
- Google has no presence inside Microsoft 365.
- Salesforce's partnership with Google is not exclusive.

**What Google should do.**
1. **IG-CC-06: take Agent Gateway's cross-cloud governance to GA** (P1, Build). Make Google agents register cleanly in Agent 365, and Microsoft agents reachable from Google through A2A. Trade-off: legitimizes Agent 365 as the enterprise registry.
2. **IG-CC-07: co-sell Gemini-based agents** with Salesforce and with contact-center vendors (P1, Partner). Microsoft is both integrating and displacing these vendors. Draw the deals down against marketplace commitments. [INPUT: Google Cloud Marketplace fee and drawdown terms]. Trade-off: shares margin, and the partners stay multi-cloud and will also co-sell with Microsoft.

**What would change the view.**
- A GA date for Salesforce in Copilot.
- Data on how many non-Microsoft agents are registered in Agent 365. None is published.

### 2.6 Developers and engineering leaders

**Google position: Materially behind on distribution (M).** The model contest is still open.

**What they buy and how they decide.**
- They buy coding agents (Claude Code, Codex, Cursor, GitHub Copilot), an IDE, a code host and CI.
- Adoption starts bottom-up. Engineering leaders then standardize on security, governance and billing (HYPOTHESIS, M).

**Evidence.**
- **Surveys** (INDEPENDENT, M).
  - Stack Overflow 2026: 65.5% of AI-tool users use Claude Code, and 58.7% use GitHub Copilot [39].
  - JetBrains: Copilot's workplace use fell from 29% to 21% [40].
- **VS Code installs:** GitHub Copilot 75M, Claude Code 31.7M, Gemini Code Assist 5.8M [41].
- **Revenue.**
  - Cursor has passed $2B in annual recurring revenue [42].
  - Claude Code is reported at about a $2.5B run-rate (OTHER-CLAIM).
- **GitHub's own figures** (MSFT-CLAIM) [23]:
  - More than 225M developers.
  - More than 40% of pull requests began with an agent draft.
- **Billing.** GitHub's switch to metered billing caused a backlash [24][25].

**Ignite and GitHub Universe announcements that matter.**
- Copilot Fusion, GA since 2026-10-28 [23].
- MAI Code 2 and MAI Code Flash in GitHub Copilot [5].
- Copilot Code in Microsoft 365: Announced (dated, December).
- Agent HQ, which hosts Codex and Claude Code.
- Entra Agent ID for local agents (preview), and Defender runtime protection for local agents (GA) [1].
- The $100 GitHub Max plan [22].

**Where Microsoft gained (distribution).**
- Microsoft now governs coding agents it does not own, such as Claude Code, through Entra and Defender. That is a control-plane gain over third-party tools.
- It already owns the code host (GitHub) and the most popular editor (VS Code).
- It earns GitHub seat and credit revenue when developers use Gemini. GitHub Copilot lists Gemini 3.8 Flash and Gemini 4 Neon, Hydrogen, Carbon and Argon as GA (FACT, H for the listing; which plans include them was not verified) [142].

**Where Google is better placed.**
- **Antigravity** has been GA in Gemini Enterprise since 2026-10-20 [65]. Google reports 2.4M weekly active users (GOOGLE-CLAIM) [71].
- **Claude on Vertex** lets Google sell the coding model that developers use most [39][57].

**Where Google is behind.**
- **Product churn.** Google stopped selling Code Assist on 2026-10-09. Gemini CLI, Jules and Firebase Studio are being retired; Firebase Studio shuts down on 2027-03-22 [67].
- **No IDE and no code host.**
- **Developers carry the cost** of moving between Google tools.

**What Google should do.**
1. **Reuse the re:Invent actions:**
   - CM-04: name the Antigravity entitlement that replaces Code Assist before 2027-03-31.
   - PE-12: govern Claude Code and Codex through Agent Gateway.
   - P0-6: agentic and coding model quality, now measured primarily by enterprise API spend share and paid seats, with benchmark position secondary.
   - Priorities unchanged. Ignite's Entra Agent ID for Claude Code turns PE-12 into a direct race with Microsoft.
2. **IG-CC-08: contractual continuity for developer tools** (P0, Improve distribution; MS-P0-1 in the action plan). Raised from P1 because dated retirements hit existing customers inside the window.
   - Support Antigravity surfaces for the longer of 36 months or the customer's current contract term plus 12 months, written into contracts.
   - Let any Code Assist entitlement holder extend to the end of its current contract term on request.
   - By 2026-12-31, publish a parity statement for Antigravity against Code Assist Enterprise on data use, IP indemnity and private-repository customization.
   - Publish deprecation-notice terms and offer migration credits to Code Assist customers.
   - Trade-off: longer support cost, and less freedom to consolidate the line.
3. **Concede the code host and IDE; compete for the model slot** (Deliberately concede for the code host and IDE; P1 for the model slot). Gemini models are already GA inside GitHub Copilot [142], so developers displaced from Code Assist can keep using Gemini there. Make Gemini a well-priced choice in Cursor and JetBrains as well. [INPUT: Gemini's terms, token share and revenue inside GitHub Copilot]. Trade-off: Gemini use inside GitHub Copilot also earns Microsoft seat and credit revenue, and Microsoft controls routing and defaults inside GitHub (MAI, Decision-1.1) and can steer traffic away.

**What would change the view.**
- The trend in Antigravity weekly active users.
- Churn from GitHub Copilot after metered billing.
- Reports that Microsoft is cutting its own Claude Code licenses (INDEPENDENT, L) [53].

### 2.7 CIOs, CTOs and CFOs

**CIO lens: Materially behind in Microsoft 365 estates, at parity elsewhere (M; distribution).**
- **What CIOs buy:** consolidation, governance and reliability.
- **What Ignite offered,** all on Microsoft's terms:
  - E7.
  - Agent 365. Microsoft claims it manages more than 50M agents (MSFT-CLAIM, M) [3].
  - Microsoft IQ.
- **The outage raises a resilience question for every vendor.** Gemini Enterprise over Microsoft 365 shares Microsoft's dependency, so it is not an answer to concentration (HYPOTHESIS, M) [33].
- **Google's answer** is cross-cloud governance (Agent Gateway, Wiz), still in Limited Preview, and lower seat prices for firms of up to 300 users.
- **Move:** IG-CC-06 in §2.5, with the trade-off stated there.

**CTO lens: At parity (M; technology).**
- **What CTOs buy:** model quality, latency, capacity and freedom of architecture.
- **Microsoft** offers OpenAI, Anthropic and MAI models, a latency SLA for provisioned deployments (per-model targets unpublished), and Cobalt 200. It is short of capacity [20].
- **Google** offers Gemini and Claude, TPU economics, GDC and BigQuery.
- **Artificial Analysis scores** (INDEPENDENT; H for rank order, M for values) [44]: Fable 5.2 scores 65, GPT-6.2 Astra 62, and Gemini 4 Neon 62.
- **Moves:** re:Invent P0-1, P0-3 and P0-5 (TPU 8 GA or a public reset by 2026-12-31). Priorities unchanged.

**CFO lens: predictable billing under seat-plus-consumption. At parity (M; commercial).**
- **Microsoft: a seat floor plus a variable layer** [16][18].
  - Credits are pooled across the tenant.
  - Pre-purchase plans give discounts of 5–8%.
  - Copilot Studio packs save up to 20%.
  - Usage billing is on by default for Copilot Business bought through CSP (FACT, M; reported) [19]. Enterprise-agreement customers keep usage billing off until an admin sets a policy, and meet the July 2026 seat prices at their next renewal [2][153].
  - GitHub shows what happens when metered billing lands on users who are not expecting it [24][25].
  - Microsoft's cost tools are all previews [1][7]: Agent 365 Cost Management (Public preview), Business Analytics (Frontier), and Foundry cost budgets (preview; GPT and o-series models only).
- **A consumer precedent, not an enterprise one** (FACT, M) [49][50].
  - Australia's ACCC sued Microsoft over how it disclosed the Copilot price rise on consumer Personal and Family plans. The Personal plan rose 45%, to A$159 a year.
  - The ACCC alleges that 2.7 million Australians were misled, because the no-AI "Classic" plan was offered only in the cancellation flow.
  - Microsoft apologized and offered refunds. There is no judgment yet.
  - This shows that regulators will test how AI price rises are disclosed. It is not evidence about enterprise contracts.
- **Google: flat seats, unstable tokens** [65][75][58][46].
  - Gemini in Workspace Business plans is a flat price, up to 300 users.
  - Gemini Enterprise: Business $21 (small firms only) and Standard from $30. Pay-as-you-go has been GA since 2026-08-01. Workspace Enterprise and Gemini Enterprise Plus prices, and overage rates beyond the pooled seat credit, are not published.
  - Spend controls:
    - Prepaid credits with monthly limits: GA 2026-11-05.
    - Single-user quotas: GA 2026-10-22.
    - Real-time spend caps: announced, not shipped.
  - Token prices are less predictable this quarter, and the late spend alert (OTHER-CLAIM) is a live example.
- **Net.** Google is ahead on seat price only for firms of up to 300 users. In enterprise accounts the AI seat lists at parity ($30 against $30), and Google publishes no enterprise suite price or overage rate, so it cannot claim to be the more transparent vendor. It is behind on how predictable token prices and spend controls are.
- **Moves.**
  1. re:Invent P0-2 and PE-10, priorities unchanged.
  2. **IG-CC-09: a flat-seat commitment and a published comparison** (P1, Improve distribution; part of MS-CM-02 in the action plan). Commit that standard use of Gemini in Workspace and of Gemini Enterprise seats carries no consumption charges for the full contract term, with a stated maximum increase at first renewal. The contrast to sell is contractual price protection, not transparency. Offer it above 300 users only once Google publishes enterprise edition prices and overage rates (re:Invent CM-04) and ships GA spend caps (re:Invent PE-10). Publish a worked cost comparison against seat-plus-Credits for three common workloads, metering both sides the same way (`12`). Trade-off: caps the upside from agent consumption, makes heavy users unprofitable, and invites a rebuttal.
- **What would change the view.**
  - [INPUT: Copilot Credits spend per seat in shared accounts].
  - Evidence of Copilot Credits overages.
  - Google's spend caps reaching GA.

## 3. JAPAC

**Ignite had no announcement specific to JAPAC, and no update on in-country processing for Microsoft 365 Copilot (FACT, H) [1].** Ignite's effects on the region come from three things:
- Microsoft's global packaging.
- Residency facts that predate Ignite.
- The race to pledge investment.

Pledges are labeled MSFT-CLAIM or GOOGLE-CLAIM. Their headline sums cover different periods and scopes.

| Market | Microsoft regions and AI availability | Google regions and AI availability | Newest-model residency | Productivity-suite AI residency | Sovereignty and regulation | Pricing sensitivity | Local model ecosystem | Enterprise buying pattern | Net position for Google |
|---|---|---|---|---|---|---|---|---|---|
| Japan | Japan East, Japan West. Azure OpenAI in Japan East only [95][97] | Tokyo, Osaka. Trillium TPU in Tokyo; A4 B200 [61][62] | Azure: GPT-5.4 class on Regional PT; GPT-6.2 only through the APAC Data Zone. Google: Gemini 3.8 Flash on PT; no Gemini 4; no Claude [97][54] | Copilot local inferencing slipped to 2028. Gemini Enterprise Japan location GA with allowlist, Flash-class. Workspace: no APAC data region [101][55][73] | AI Promotion Act (soft law). Government Cloud dominated by AWS. GENAI runs domestic models on SAKURA [140][135][134] | Medium | tsuzumi 2 on Foundry for evaluation. Google invested in Sakana. KDDI trials Gemini on GDC [111][126][127] | SIs and keiretsu, telcos, Government Cloud. The large SIs are in Microsoft's skilling program. "94% of Nikkei 225" use Microsoft 365 Copilot (MSFT-CLAIM) [86] | Behind but recoverable (L–M) |
| India | Four regions, including India South Central (GA 2026-08-06). Azure OpenAI in South India only [85][97] | Mumbai, Delhi. A3 Ultra; no TPUs [62][61] | Azure: GPT-5, 5.1, 5.4-mini on Regional PT. Google: Gemini 3.5 Flash, Flash-Lite, 2.5 Flash on PT [97][54] | Copilot local inferencing due end-2026, still "In development". Gemini Enterprise India location (allowlist), no Claude [102][55] | DPDP Rules phasing in; RBI payment-data localization (not re-verified) | High | Sarvam-105B on Foundry; Sarvam on Vertex not found [110][113] | GSIs. Infosys, TCS and Wipro run 300,000+ Copilot seats; Tech Mahindra 50,000 Gemini Enterprise [114][129] | Behind but recoverable (M) |
| Korea | Korea Central, Korea South. Azure OpenAI in Korea Central [95][97] | Seoul. No accelerators listed [62] | Azure: GPT-5.4, 5.2, 5, 5.4-mini on Regional PT. Google: Gemini 2.5 Flash on PT, which is being retired [97][54] | Not in Microsoft's in-country promise. No Gemini Enterprise Korea location [101][55] | AI Basic Act in force 2026-01-22 (not re-verified). CSAP status of both is a gap | Medium (HYPOTHESIS) | National AI Computing Center awarded to a Samsung SDS consortium; no hyperscaler [107] | Chaebol and telcos. KT runs a secure public cloud on Azure; E7 GA in Korea [106][93] | Materially behind (L–M) |
| Singapore | Southeast Asia; Southeast Asia 3 (Johor) in preview. Azure OpenAI deploys in Southeast Asia [95][97] | asia-southeast1. A4 B200, A3 Mega; v5e on price list [62][82] | Azure: GPT-5.4-mini and 4.x on Regional PT. Google: Gemini 4 Argon, 3.5 Flash, 2.5 Flash on PT; Claude Haiku 5.5 priced in-region [97][54][57] | Not in Microsoft's promise. Gemini Enterprise `sg` location (allowlist), no Claude [101][55] | Government buys from several vendors. GDC air-gapped used by GovTech, HTX, CSIT [109][64] | Low to medium | SEA-LION v4 built on Gemma 3 27B (GOOGLE-CLAIM) [112] | Government agencies, regional headquarters, banks. GovTech LaunchPad on Azure OpenAI (MSFT-CLAIM) [108] | Ahead today, potentially temporary (M) |
| Indonesia | Indonesia Central (2025-05-27). No Azure OpenAI deployments; GB200 and H200 priced [92][97][99] | Jakarta. No GPUs listed; no in-country Gemini [62][54] | Neither serves a current model in-country. Azure reaches GPT-6.2 through the APAC Data Zone | Neither | Not researched (gap) | High (HYPOTHESIS) | No hyperscaler-hosted local model found | Telcos, SIs, Microsoft EAs (split unknown) | Behind but recoverable (L–M) |
| Malaysia | Malaysia West GA; Southeast Asia 3 (Johor) in preview. No Azure OpenAI deployments [95][97] | No region; "upcoming", no date. Elmina data center live [130][131] | Neither in-country | Microsoft dropped Malaysia from its Copilot promise. Google: none [101] | Not researched (gap) | Medium to high (HYPOTHESIS) | None found | SIs and telcos. Google names AirAsia, Maxis, Hong Leong Bank (stage unclear) [130] | Behind but recoverable (M) |
| Thailand | No region, first promised May 2024 [90][95] | Bangkok, launched 2026-01-21. Gemini reached through other regions, not served in-region [132] | Neither in-country | Neither | Not researched (gap) | High (HYPOTHESIS) | PanyaThAI program, 15 charter members (Google) [132] | Conglomerates and telcos. Microsoft partners Gulf, AIS, CP, True [89] | Ahead today, potentially temporary (M; infrastructure only) |
| Vietnam | No region [95] | No region [63] | Neither | Neither | Not researched | High (HYPOTHESIS) | No evidence | No evidence | Insufficient evidence |
| Philippines | No region [95] | No region [63] | Neither | Neither | Not researched | High (HYPOTHESIS) | No evidence | No evidence | Insufficient evidence |
| Australia | Australia East, Southeast, Central (plus restricted Central 2). Azure OpenAI in Australia East. Maia 200 serves Copilot here (MSFT-CLAIM) [95][97][141] | Sydney, Melbourne. Limited A3 Mega [62] | Azure: GPT-5.6 Sol on pay-as-you-go in-country, the only such case in APAC. Google: Gemini 3.5 Flash, 2.5 Flash on PT; no Gemini 4; no Claude [97][54] | Copilot local inferencing due end-2026, "In development". Gemini Enterprise Australia location appeared on an earlier page version and is absent now (conflict) [102][55] | IRAP assessments with Microsoft 365 Copilot in scope (MSFT-CLAIM). GovAI Chat runs onshore [104][105] | Medium | No sovereign model program found | Whole-of-government agreement with Microsoft covers Copilot [103] | Materially behind (H) |
| New Zealand | New Zealand North GA. No Foundry OpenAI models [95][97] | No region. Auckland announced 2022, no date [133][63] | Neither in-country | Neither | Not researched | Medium | None found | Microsoft incumbency | Materially behind (M) |
| Mainland China | Azure operated by 21Vianet as a physically separate instance. No Azure OpenAI model table published [119] | None [63] | Microsoft reportedly sells OpenAI models to Chinese firms (INDEPENDENT, M) [120] | No evidence of Copilot in the 21Vianet instance (gap) | Separate legal regime; US export-control exposure | Not assessed | Chinese open-weight models dominate | Multinationals need an in-China instance; outbound firms buy abroad | Structurally disadvantaged; concede |
| Hong Kong | East Asia region. Azure OpenAI maintained for Hong Kong customers (2024 source) [122] | asia-east2. The Gemini API and Anthropic exclude Hong Kong [79][80] | Azure: through deployments outside Hong Kong. Google: no confirmed enterprise route (gap) | E7 GA in Hong Kong since 2026-05-01 [124] | China-adjacent policy risk | Medium | Consumer Gemini app opened 2026-03-16 [123] | Banks and regional headquarters | Materially behind (M) |
| Taiwan | Taiwan North in preview (plus restricted Taiwan Northwest). No Foundry OpenAI [95][97] | Changhua (asia-east1), long-standing [63] | Neither commits to in-country processing. Claude Haiku 4.5 on a regional Vertex endpoint, with no processing commitment [57][54] | Neither | Not researched | Medium | Not researched | Electronics manufacturers, SIs | Ahead today, potentially temporary (M; infrastructure) |

### 3.1 Japan

**Net position: Behind but recoverable (L–M).**
- Microsoft owns the productivity seats, and Japan's large integrators are in its skilling program.
- Google can offer in-country productivity agents before Microsoft, but the window is about one selling year once supplier review is counted, and demand for in-country processing is unproven (HYPOTHESIS, L–M).
- AWS, not Microsoft, holds the government cloud.

**Pricing sensitivity: medium (HYPOTHESIS, M).**
- Copilot Business lists at ¥3,148 per user-month, with a ¥2,698 promotion. That is about ¥150 to the dollar, roughly the market rate, so Japan gets no local discount (FACT, M; ESTIMATE for the rate) [116].
- **Microsoft's in-Japan GPT-5.x is expensive** (ESTIMATE, M) [99].
  - A provisioned throughput unit (PTU) costs $2.46 an hour in Japan East, against $1.00 Global.
  - The minimum in-Japan commitment is about $17,600 a month (50 PTU × $352). The Global minimum is about $3,900 (15 × $260).
- **Google's Tokyo accelerators carry a premium too.** Trillium in Tokyo lists 20% above the US price (FACT, H) [82].

**Sovereignty.**
- **The AI Promotion Act** is soft law that promotes AI rather than restricting it (FACT, H) [140].
- **Government Cloud is AWS's market** [137][135][136].
  - Five providers are certified: AWS, Azure, Oracle Cloud, Google and SAKURA (FACT, H).
  - Municipal systems: AWS runs 1,564, Oracle Cloud 461, Google 8 and Azure 0. About 85% of national systems run on AWS (INDEPENDENT, H).
- **Government AI uses domestic models.** The Digital Agency's GENAI pilot serves 180,000 staff with domestic models (tsuzumi 2, Takane 32B, PLaMo 2.0 Prime) on SAKURA (FACT, H) [134].
- **Prime Minister Takaichi** called access to SAKURA and SoftBank GPUs "highly significant" for "safeguarding data sovereignty" [86].
- **The regulatory picture favors domestic suppliers** over either US hyperscaler (HYPOTHESIS, M).

**Regional capacity and investment pledges.**
- **Microsoft (MSFT-CLAIM)** [86].
  - US$10B for 2026–29, on top of US$2.9B pledged in 2024.
  - SoftBank will offer its AI compute "from within the Microsoft Azure environment". SAKURA is "exploring" the same.
  - GitHub Enterprise Cloud data residency in Japan.
  - A goal of 1M engineers trained by 2030, with Fujitsu, Hitachi, NEC, NTT Data and SoftBank.
- **Azure regions.** Azure OpenAI deploys only in Japan East; Japan West has none (FACT, H) [97].
- **Google.**
  - Tokyo has Trillium TPUs (the only APAC TPU zone in the public zone table), A4 B200 and A3 Mega GPUs (FACT, H) [61][62].
  - Google's ¥100B Japan figure is excluded from the pledge totals because confidence is low.

**Local model ecosystem.**
- **Microsoft:** NTT DATA's tsuzumi 2 has been on Foundry since 2026-05-20, for evaluation only, with no tuning (FACT, H) [111].
- **Google:**
  - Google invested in Sakana AI (INDEPENDENT, H) [126].
  - KDDI is trialing Gemini on GDC from its Osaka-Sakai data center (OTHER-CLAIM, M) [127][128].
- **Neither cloud hosts the GENAI models in production.**

**Enterprise buying patterns.**
- Customers buy through SIs and keiretsu groups, telcos, and the Government Cloud framework.
- **Groupware surveys put Microsoft first and Workspace third** (INDEPENDENT, M; stale: 2025 and 2024 sources) [117][118]:
  - BOXIL (2025): Microsoft 14.72%, Cybozu 12.86%, Workspace 7.21%.
  - PIGNUS (2024): 25.21%, 14.67% and 9.0%.
- **Microsoft says 94% of the Nikkei 225 use Microsoft 365 Copilot** (MSFT-CLAIM, M) [86].
- **The integrator channel is Microsoft's.** Fujitsu, Hitachi, NEC, NTT Data and SoftBank are partners in Microsoft's 1M-engineer program (MSFT-CLAIM) [86]. The research names no Japanese integrator for Gemini Enterprise over Microsoft 365.
- **Google's references.** SOMPO reports 10,000+ custom agents on Gemini Enterprise (GOOGLE-CLAIM) [66].

**What Ignite changed.** Nothing specific to Japan. Two things that predate Ignite still stand:
- **Copilot in-country processing slipped to 2028.** Microsoft announced this on 2026-04-03, the same day as the US$10B pledge (FACT, H) [101][86].
- **GPT-6.x cannot be processed in Japan.** The only route is the APAC Data Zone, which may process anywhere in APAC (FACT, H) [97][96].

**Where Google wins.**
- **In-country productivity agents before Copilot,** on Flash-class models behind an allowlist (FACT, H) [55].
  - Gemini 4 models route to the global location, after a warning.
  - Whether regulated Japanese buyers require in-country processing is unproven. The research found no regulator or buyer evidence that they do [INPUT: deals in Japan where residency was recorded].
  - Treat the window as about one selling year once a regulated buyer's supplier review is counted (HYPOTHESIS, L–M).
- **In-country Gemini Flash on PT** [54].
- **On-premises Gemini through a domestic telco** (trial) [127].
- **Sakana** [126].

**Where Google loses.**
- **Productivity incumbency, where Microsoft's position decides** [86][117].
- **Government Cloud**, where AWS decides [135].
- **No Gemini 4 in Japan.**
- **2.5 Pro removed.** Gemini 2.5 Pro was removed from Gemini Enterprise's Japan location on 2026-10-20 [65].

**Moves.**
1. **Frontier-class processing in Japan:** re:Invent PE-04 (P1; P0 only if the 30-day gate finds recorded blockers).
   - The Microsoft evidence strengthens the case for the productivity route, but it does not change the priority. Run the gate now.
   - Trade-off: Tokyo and Osaka capacity leaves the global pool.
2. **IG-CC-10: put a Gemini 4 model into Gemini Enterprise's Japan location** (P1, Build).
   - Add Hydrogen in-country, and drop the allowlist for regulated customers who qualify, while Copilot waits for 2028.
   - It supports BET-4, sovereign and air-gapped AI (rank 3 in the bets document). Time to impact for in-country productivity AI is L–M.
   - Trade-off: scarce capacity is spent on seat-priced usage before demand is proven, and the window closes if Microsoft brings 2028 forward.
3. **Reuse the re:Invent partner actions:**
   - EC-02: take KDDI's Gemini on GDC to GA.
   - EC-01: ask Anthropic for in-country Claude in Japan.
   - EC-07: host the GENAI domestic models (P2).
   - Priorities unchanged. Trade-off for EC-07: promotes models other than Gemini.
4. **Deliberately concede productivity seats in Nikkei 225 accounts standardized on Microsoft 365.** Offer Gemini Enterprise over Microsoft 365 data in these accounts only through IG-CC-03, once its gate is met (§2.3). Trade-off: no Workspace growth in Japan's largest firms.
5. **IG-CC-16: name at least one Japanese systems integrator to deliver and support Gemini Enterprise over Microsoft 365 in Japanese** (P1, Partner). [INPUT: Japanese integrator pipeline and terms]. Trade-off: partner margin, and the integrator stays in Microsoft's skilling program and keeps selling Copilot.

### 3.2 India

**Net position: Behind but recoverable (M).** Microsoft leads on investment, regions, SI seats and developers. Google has the more current in-country model family.

**Pricing sensitivity: high (HYPOTHESIS, M).**
- **Azure's in-India AI is costly** (FACT, H) [99].
  - Regional PTU in South India costs $2.28 an hour.
  - GB200 in South India lists 51% above eastus2.
- **Google's in-India Gemini needs PT.** The re:Invent study estimates the entry commitment at about $2,970 a month (ESTIMATE: $3.70 × 1.1 × 730 hours) [58]. Throughput units differ from Azure's PTU, so the two entry points are not like-for-like.
- **Gemini price changes land hardest here.** The Flash list price doubles on 2027-01-01 [58].

**Sovereignty.**
- **DPDP Rules** are phasing in over about 12–18 months. RBI payment-data localization keeps banking, financial-services and insurance (BFSI) processing onshore. Neither point was re-verified for this study.
- **Microsoft offers a full sovereignty stack:** Sovereign Public Cloud, Sovereign Private Cloud (Azure Local, connected or disconnected) and Microsoft 365 Local (MSFT-CLAIM) [84].
- **Government.** The e-Shram and National Career Service platforms integrate Azure OpenAI and target 310M+ informal workers (MSFT-CLAIM) [84].

**Regional capacity and investment pledges.**
- **Microsoft (MSFT-CLAIM)** [84][85].
  - US$17.5B for CY2026–29. Microsoft now presents it as US$20.5B, including an earlier US$3B.
  - India South Central (Hyderabad) went GA on 2026-08-06 and was launched as a hub on 2026-09-21.
  - Named customers: HDFC, Adani, Bajaj Finserv and PB Pay.
  - Reliance Jio partner regions carry H100 SKUs [99].
- **Azure OpenAI deploys only in South India** (FACT, H) [97]. There is none in Central India or India South Central.
  - Pay-as-you-go: GPT-4.1-mini, GPT-4o and Whisper.
  - Regional PT: GPT-5, GPT-5.1 and GPT-5.4-mini.
- **Google.**
  - A US$15B Visakhapatnam AI hub, as reported (INDEPENDENT, M) [138].
  - Mumbai and Delhi have A3 Ultra GPUs and no TPUs (FACT, H) [62][61].
  - In-India processing for Gemini 3.5 Flash, 3.5 Flash-Lite and 2.5 Flash, all on PT (FACT, H) [54].

**Local model ecosystem.**
- **Sarvam-105B** has been on Foundry since 2026-03-30. It covers English plus 22 Indian languages (FACT, H) [110]. The research did not find Sarvam on Vertex [113].
- **IndiaAI Mission compute** comes mainly from domestic providers. No Microsoft role was found (gap).
- **Microsoft distributes the local champion; Google does not** (FACT for the listing, M).

**Enterprise buying patterns.**
- **The GSIs are the channel.**
  - Infosys, TCS and Wipro run more than 300,000 Microsoft 365 Copilot seats. Wipro reports more than 95% monthly active usage and Infosys more than 91% (MSFT-CLAIM) [114].
  - Tech Mahindra will deploy Gemini Enterprise to 50,000 staff (GOOGLE-CLAIM, H) [129].
- **Developers.** GitHub counts 21.9M developers in India and projects 57.5M by 2030 (MSFT-CLAIM) [115].

**What Ignite changed.** Nothing specific to India. Microsoft gave no update on whether Copilot local inferencing will be GA by end-2026 [102].

**Where Google wins.**
- In-India processing of a current model family. It is Flash-class, needs PT, and excludes Claude and Gemini 4 [54][55].
- Gemini Enterprise's India location (allowlist).
- Momentum at Tech Mahindra.

**Where Google loses.**
- **The scale of Microsoft's investment and footprint.**
- **The other three IT majors' own Copilot deployments.** These SIs also sell what they use (HYPOTHESIS, M).
- **GitHub's developer base.**
- **Sarvam.**
- **Price**, once Flash doubles.

**Moves.**
1. **Pay-as-you-go India Flash** without a PT minimum: re:Invent PE-05, within 30 days. Priority unchanged. Trade-off: capacity risk in two regions with no TPUs.
2. **GSI Client Zero:** re:Invent EC-03.
   - Microsoft's 300,000 seats at three GSIs raise the urgency, but the response is the same.
   - Trade-off: concessions on internal seats, and the GSIs stay multi-vendor.
3. **Host Sarvam and other Indian-language models** with in-India processing: re:Invent EC-07.
   - Raise it from P2 to P1 for India only. Microsoft already lists Sarvam, so Google is behind on this point, not level.
   - Trade-off: promotes non-Gemini models.

### 3.3 Korea

**Net position: Materially behind (L–M).** Microsoft's advantage runs through KT. The evidence on both sides is thin.

**Pricing sensitivity: medium (HYPOTHESIS, M).**
- Azure GB200 lists 15% (Korea South) to 35% (Korea Central) above eastus2 (FACT, H) [99].
- Regional PTU costs $2.46 an hour in Korea Central [99].

**Sovereignty.**
- **The AI Basic Act** took effect on 2026-01-22. It sets duties for high-impact and generative AI, and requires large foreign providers to have a domestic representative (FACT, M; not re-verified).
- **CSAP status** for Azure, KT's secure public cloud and Google is a research gap.
- **The national compute program went to domestic firms.** The National AI Computing Center was awarded to a Samsung SDS consortium (Naver Cloud, Kakao, KT, Samsung Electronics), signed on 2026-05-11, with 15,000+ GPUs by 2028 and no hyperscaler (FACT, H) [107].

**Regional capacity and investment pledges.**
- **Microsoft.**
  - No 2026 investment figure was found.
  - At AI Tour Seoul (2026-03-26), Microsoft cited KT, Hyundai Department Store's HEYDI assistant on Azure OpenAI (80,000 uses a month), Hyundai AutoEver on GitHub Copilot, and 2.72M Korean GitHub developers (MSFT-CLAIM) [93].
  - E7 has been GA in Korea since 2026-05-01 [93].
  - Cobalt 200 is GA in Korea Central [30].
- **Google.** Seoul lists no accelerators. Only Gemini 2.5 Flash is processed in-country, on PT, and 2.5 is being retired (FACT, H) [62][54].

**Local model ecosystem.**
- Korea's national champions (Naver, LG, Upstage and others) run on domestic clouds (HYPOTHESIS, M).
- The research did not find EXAONE or HyperCLOVA X as first-party serverless models on either catalogue (gap).

**Enterprise buying patterns.**
- Customers buy through chaebol groups and telcos.
- **KT is aligned with Microsoft** (MSFT-CLAIM) [94][106].
  - KT's 2024 partnership with Microsoft.
  - KT's Secure Public Cloud runs on Azure. It launched on 2025-11-12, starting with finance and manufacturing.

**What Ignite changed.** Nothing specific to Korea.

**A gap on Microsoft's side.**
- Claude in Foundry is not available to "Enterprise accounts in South Korea" or on CSP subscriptions (FACT, H) [100].
- This matters because Claude is now inside Copilot and is the leading coding model.
- The research found no similar exclusion on Vertex. Google should confirm this before selling against it.

**Where Google wins.** Possibly Claude access for Korean enterprises, once confirmed. Nothing else in the evidence decides an outcome.

**Where Google loses.**
- KT's alignment with Microsoft.
- No accelerators in Seoul.
- No current Gemini model in Korea.
- No Gemini Enterprise location in Korea.

**Moves.**
1. **IG-CC-11: sell Claude on Vertex to Korean enterprises that Foundry excludes** (P1, Improve distribution).
   - Confirm the Vertex terms first. [INPUT: whether Vertex Claude terms permit Korean enterprise accounts].
   - Trade-off: grows partner-model share, and Microsoft may fix the exclusion quickly.
2. **In-country Gemini 4 Hydrogen in Seoul:** re:Invent §3.3 move 1 (P1, Build). Trade-off: capacity in a region with no listed accelerators.
3. **Find a telco or group partner not aligned with Microsoft or AWS** (P2, Partner). [INPUT: Korean partner pipeline]. Trade-off: a partner-led offer gives up control of the account.

### 3.4 ASEAN

**Common points.**
- **Data Zone only.** Microsoft deploys Azure OpenAI in one ASEAN region, Southeast Asia (Singapore). There it offers only embeddings on pay-as-you-go, and GPT-5.4-mini and 4.x on Regional PT (FACT, H) [97].
  - Every other ASEAN customer reaches GPT-6.2 only through the APAC Data Zone, priced at 1.2x Global [96][99].
- **Google's only in-ASEAN model processing is in Singapore** [54].
- **Pledges** (MSFT-CLAIM and GOOGLE-CLAIM) [88][89][91][130][132]:
  - Microsoft: Singapore US$5.5B, Thailand >US$1B, Malaysia US$2.2B, Indonesia US$1.7B.
  - Google: Malaysia US$2B plus US$15B, Thailand US$1B.
- **Sovereign and national models** are built on telco or domestic GPU clouds. Google's Gemma is a common base for them: SEA-LION v4 is built on Gemma 3 27B (GOOGLE-CLAIM, M) [112].
- **No local ASEAN model was found in Foundry** (gap).

**Singapore. Net: Ahead today, potentially temporary (M).**
- **Microsoft.**
  - US$5.5B for 2025–29. Free Microsoft 365 Premium with Copilot for 12 months for every tertiary student (200,000+) (MSFT-CLAIM) [88].
  - GovTech LaunchPad runs on Azure OpenAI (MSFT-CLAIM) [108].
  - Regional PTU costs $2.72 an hour, the highest in APAC (FACT, H) [99].
- **Google** (FACT, H) [54][55][64][57].
  - In-country processing for Gemini 4 Argon, 3.5 Flash and 2.5 Flash, all on PT.
  - Gemini Enterprise's `sg` location has the fullest Sensitive Data Protection support, but no Claude.
  - GovTech, HTX and CSIT are named early users of GDC air-gapped.
  - Claude Haiku 5.5 is priced in-region at $0.11/$0.55.
  - Opus and Sonnet 5.5 are checked on Google's residency page but have no regional price, and Anthropic says regional endpoints cover only Sonnet 4.6 and earlier. Treat them as unconfirmed [54][81].
- **Contested.** GovTech's 2026 deck lists Copilot, Claude, ChatGPT and Gemini (FACT, M) [109].
- **Caution on Argon.** It scores 51 on Artificial Analysis, was deprecated on the Gemini API, and runs in-country only on Single Zone Provisioned Throughput [44][68][54]. It is a weak anchor for in-country frontier claims.
- **Moves.**
  1. **Resolve the Claude 5.5 Singapore status:** re:Invent PE-05, within 30 days. Trade-off: if the models are not available, the correction weakens the current pitch.
  2. **Use the GDC air-gapped references** with other public agencies (P1). Trade-off: public-sector references may not be usable commercially.
  3. **Replace Argon with Hydrogen in Singapore before Argon retires** (P1, Build). Trade-off: capacity.

**Indonesia. Net: Behind but recoverable (L–M).**
- **Microsoft** [92][91][30][99].
  - Indonesia Central opened on 2025-05-27, backed by a US$1.7B pledge.
  - Cobalt 200 is GA there.
  - GB200 lists 17% above eastus2. H200 is $99.22 an hour, tied with Malaysia as the lowest APAC H200 price in the research.
  - Azure OpenAI is not deployed there [97].
- **Google** [62][54]. Jakarta lists no GPUs and processes no Gemini in-country.
- **Move.** In-country Gemini Flash in Jakarta without PT, from re:Invent §3.4 (P1, Build). Trade-off: capacity in a region with no listed accelerators.

**Malaysia. Net: Behind but recoverable (M).**
- **Microsoft** [95][97][101].
  - Malaysia West is live, and Southeast Asia 3 (Johor) is in preview.
  - Azure OpenAI is not deployed in Malaysia.
  - Microsoft dropped Malaysia from its Copilot in-country promise without an explicit statement. The ledger rates this DEPRECATED-REPOSITIONED.
- **Google** [130][131].
  - Google's pledge is larger here: US$2B plus US$15B, announced 2026-11-04 (GOOGLE-CLAIM).
  - The Elmina data center is live, but the region is "upcoming" with no date.
  - Named customers (AirAsia, Maxis, Hong Leong Bank, Bank Muamalat, Gamuda, AEON360) are at an unclear production stage (GOOGLE-CLAIM, M).
- **Move.** Publish the region date and commit to in-region Gemini at launch, from re:Invent §3.4 (P1, Build). Trade-off: a public date becomes a ledger item if it slips.

**Thailand. Net: Ahead today, potentially temporary (M; infrastructure only).**
- **Microsoft** [89][90][95].
  - More than US$1B for 2026–28, with Gulf, AIS, CP and True as partners (MSFT-CLAIM).
  - A Thai region was first promised in May 2024, and none is live.
- **Google** [132].
  - Bangkok launched on 2026-01-21.
  - Gemini is reached "through a high-speed connection" to other regions, so it is not served in-region (GOOGLE-CLAIM, H).
  - PanyaThAI has 15 charter members, including SET, TISCO and True Digital.
- **Overlap.** True is a partner of both.
- **Move.** Serve Gemini Flash in Bangkok, from re:Invent §3.4 (P1, Build). Microsoft's missing region gives Google a time-limited reason to act. Trade-off: a small region with low utilization.

**Vietnam and the Philippines. Net: Insufficient evidence (L).**
- Neither cloud has a region [95][63]. The research found no evidence on how customers buy.
- **Move: Deliberately concede infrastructure presence for now,** and sell global-endpoint Gemini through partners. Trade-off: residency-bound public-sector work goes to whoever builds locally first.

### 3.5 ANZ

**Australia. Net: Materially behind (H).** Microsoft's government relationships and investment decide this market.
- **Pricing sensitivity: medium (HYPOTHESIS, M).**
  - Azure GB200 in Australia East lists 45% above eastus2; H200 is $122.96 an hour (FACT, H) [99].
  - Regional PTU costs $2.28 an hour [99].
- **Sovereignty and government.**
  - **A five-year agreement led by the Digital Transformation Agency (DTA)** covers Copilot, Microsoft 365, Azure and Dynamics. It was announced on 2026-02-26 (MSFT-CLAIM) [103].
  - **IRAP.** The 2026 IRAP assessments include Microsoft 365 with Copilot in scope (MSFT-CLAIM). IRAP is an assessment, not a certification [104].
  - **MACS.** Microsoft says it has secured 38,000+ government accounts under the Microsoft–ASD Cyber Shield (MSFT-CLAIM) [87].
  - **GovAI Chat is a government-run platform** [105].
    - It processes onshore.
    - It reached alpha in April 2026 and beta in July 2026.
    - Its model supplier is not disclosed.
    - Public ChatGPT, Claude and Gemini are allowed for information up to OFFICIAL.
  - **Evaluations of Copilot.**
    - Treasury staff found it less useful than expected. The break-even point was about 13 minutes a week (FACT, H) [35].
    - The DTA trial covered 7,769 licenses in about 60 agencies. 77% of users were optimistic, and 1 in 3 used it daily [36].
  - **Consumer disclosure.** The ACCC case concerns consumer plans, not enterprise Copilot (§2.7) [49].
- **Regional capacity and investment pledges.**
  - **Microsoft** (MSFT-CLAIM) [87][141][30].
    - A$25B (about US$18B) to end-2029, growing its footprint by 140%.
    - Maia 200 serves Copilot in Australia.
    - Cobalt 200 is GA in Australia East.
  - **Google** [139][62].
    - A$1B through its Digital Future Initiative (GOOGLE-CLAIM).
    - Sydney and Melbourne have limited A3 Mega GPUs.
- **Newest-model residency.**
  - **Azure** (FACT, H) [97].
    - Australia East is the only APAC region where a current frontier OpenAI model, GPT-5.6 Sol, is processed in-country on pay-as-you-go.
    - Regional PT adds GPT-5 to GPT-5.4 and o3.
  - **Google** [54][55].
    - Gemini 3.5 Flash and 2.5 Flash on PT. No Gemini 4 and no Claude.
    - Gemini Enterprise's Australia location is in conflict: it appeared on an earlier page version and is absent now.
- **Local models.** No sovereign foundation-model program was found.
- **Enterprise buying patterns.** Government buys through the whole-of-government agreement. Enterprises largely follow Microsoft EAs (HYPOTHESIS, M).
- **What Ignite changed.**
  - Nothing specific to Australia.
  - Copilot local inferencing is still "In development" for December 2026 [102].
- **Where Google wins.** Nothing the evidence shows in AI.
- **Where Google loses.**
  - The whole-of-government agreement, where incumbency decides.
  - In-country processing of current models.
  - The size of the pledges.
- **Moves.**
  1. **Reuse the re:Invent actions:**
     - PE-05: Gemini 4 in Sydney.
     - EC-01: ask Anthropic for in-country Claude in Australia.
     - Restore or clarify the Gemini Enterprise Australia location (re:Invent §3.5).
     - Priorities unchanged. Trade-off: capacity diverted from the global pool.
  2. **IG-CC-12: bid for the model layer of government-run platforms** such as GovAI Chat, rather than for seats (P2, Partner). [INPUT: Australian public-sector pipeline and the GovAI Chat supplier]. Trade-off: low revenue, and a model-supply role without the account relationship.
  3. **Deliberately concede** whole-of-government productivity seats for the term of the agreement. Trade-off: cedes the largest single buyer in the market for five years.

**New Zealand. Net: Materially behind (M).**
- **Microsoft.** New Zealand North is live, though it hosts no Foundry OpenAI models [95][97].
- **Google.** The Auckland region was announced in August 2022 and still has no date [133][63].
- **Move: Deliberately concede** until Google dates the Auckland region. [INPUT: Auckland region date]. Trade-off: residency-bound New Zealand public-sector work goes to Microsoft or AWS.

### 3.6 GCR

**Mainland China. Net: Structurally disadvantaged; concede (H).**
- **What Azure operated by 21Vianet offers** [119][120][121].
  - It is a physically separate instance run by Shanghai Blue Cloud.
  - Microsoft's stated goal is to "match service availability in Azure", which is not a guarantee of parity (FACT, H).
  - Microsoft Learn publishes no Azure OpenAI model table for it (gap).
  - Bloomberg reporting, carried by a secondary newsletter, says Microsoft sells OpenAI models to Chinese companies through Azure. ByteDance is reportedly on track to spend more than US$1B in 2026 (INDEPENDENT, M).
  - Earlier reporting (2024) described Azure China as a route to OpenAI models after OpenAI cut off direct API access (INDEPENDENT, M; stale).
- **What it does not offer.**
  - The research found no evidence that Microsoft 365 Copilot or the Ignite agent stack runs in the 21Vianet instance (gap).
  - Anthropic does not serve mainland China [80].
- **Google** has no mainland region [63].
- **Risk.** This Microsoft business is exposed to US export-control and political action (HYPOTHESIS, M).
  - In 2024, Microsoft offered relocation to 700–800 China-based AI and cloud staff (INDEPENDENT, H; historical) [125].
- **For Google, this is a reputational point, not a competitive gap.**

**Hong Kong. Net: Materially behind (M).**
- **Microsoft** [122][124].
  - Azure OpenAI continues for Hong Kong customers, served from deployments outside Hong Kong (INDEPENDENT, M; stale: a 2024 report).
  - E7 has been GA in Hong Kong since 2026-05-01.
- **Google** [63][79][80][123].
  - Google has a Hong Kong region (asia-east2).
  - The Gemini developer API and Anthropic both exclude Hong Kong (FACT, H).
  - The consumer Gemini app opened to all Hong Kong users on 2026-03-16 (INDEPENDENT, H).
  - The research found no confirmed enterprise route for Gemini on Agent Platform billed in Hong Kong (gap).
- **Net.** Microsoft is the only one of the two with a confirmed enterprise frontier-model route.
- **Move.** Clarify Google's enterprise policy for Hong Kong and publish it (P2, Improve distribution). [INPUT: Agent Platform terms for Hong Kong-billed customers]. Trade-off: a clear "no" ends the pitch, and a clear "yes" draws policy scrutiny.

**Taiwan. Net: Ahead today, potentially temporary (M; infrastructure).**
- **Google** [63][57][54].
  - The Changhua region (asia-east1) is long-standing.
  - Vertex prices Claude Haiku 4.5 on a regional asia-east1 endpoint ($1.10/$5.50), but the residency page lists no Taiwan processing commitment. A regional endpoint is not by itself a processing commitment.
- **Microsoft** [95][97]. Azure Taiwan North is in preview, and no Foundry OpenAI models are deployed there.
- **Move.** Commit to in-country Gemini Flash processing in Taiwan before Taiwan North reaches GA (P2, Build). Trade-off: capacity in a region where demand is unproven.

**Multinationals and outbound Chinese companies.**
- **Multinationals.** Those that operate inside China need an in-China instance for those operations. Of the two companies, only Microsoft offers one, through 21Vianet (FACT, H).
- **Outbound Chinese companies** buy cloud outside China.
  - Anthropic's terms exclude entities controlled from mainland China [80], so Claude is unlikely to be available to them on any cloud (HYPOTHESIS, M).
  - Their realistic options on a hyperscaler are Chinese open-weight models.
  - **Vertex prices for these models** (FACT, M) [57]:
    - DeepSeek V3.2: $0.56/$1.68.
    - DeepSeek V4.1 Flash: $0.30/$1.20.
    - Qwen3 Coder 480B: $0.22/$1.80.
    - Kimi K2 Thinking: $0.60/$2.50.
    - GLM-5: $1.00/$3.20.
  - **Foundry** lists MAI-DS-R1 at $1.35/$5.40. The research captured no Foundry pay-as-you-go price for DeepSeek or Qwen (gap) [99].
  - **Microsoft's OpenAI route.** If the Bloomberg reporting is right, Microsoft also sells OpenAI models to these firms, and Google has no equivalent.
- **Move.** Sell outbound Chinese firms on infrastructure plus lower open-weight prices in their target markets, from re:Invent §3.6 (P2, Improve distribution). [INPUT: Google policy and win/loss for outbound Chinese firms]. Trade-off: grows usage of Chinese models rather than Gemini, and requires policy and reputational review.

## 4. JAPAC cross-cutting conclusions

### 4.1 Neither vendor processes its newest models in-country in APAC

| Market | Azure, in-country, pay-as-you-go | Azure, in-country, provisioned | Google, in-country (all need PT) | Regional bloc option |
|---|---|---|---|---|
| Japan | GPT-4.1-mini, GPT-4o | GPT-5.4, 5.2, 5.1, 5, o1, o4-mini | Gemini 3.8 Flash, 3.5 Flash, 2.5 Pro | Azure APAC Data Zone; Google none |
| India (South India) | GPT-4.1-mini, GPT-4o | GPT-5.4-mini, 5.1, 5 | Gemini 3.5 Flash, 3.5 Flash-Lite, 2.5 Flash | Azure APAC Data Zone; Google none |
| Korea | Embeddings only | GPT-5.4, 5.4-mini, 5.2, 5 | Gemini 2.5 Flash | Azure APAC Data Zone; Google none |
| Singapore | Embeddings only | GPT-5.4-mini and 4.x | Gemini 4 Argon, 3.5 Flash, 2.5 Flash; Claude Haiku 5.5 priced | Azure APAC Data Zone; Google none |
| Australia | GPT-5.6 Sol, GPT-4.1-mini, GPT-4o | GPT-5.6 Sol, 5.4, 5.2, 5.1, 5, o3 | Gemini 3.5 Flash, 2.5 Flash | Azure APAC Data Zone; Google none |
| Other APAC Azure regions | No Azure OpenAI deployments | None | None | Azure APAC Data Zone; Google none |

Sources: [97][98][54][57]. Other APAC Azure regions are Central India, India South Central, Japan West, Indonesia Central, Malaysia West, New Zealand North and East Asia.

**Conclusions.**
1. **Neither vendor processes its newest models in-country in APAC** (FACT, H) [97][54].
   - No GPT-6.x model can be deployed in-country anywhere in APAC.
   - No Gemini 4 Neon, Hydrogen or Carbon model is processed in-country in APAC either; they process only in the global, us and eu locations.
   - The only exception for either company is Gemini 4 Argon in Singapore. It scores 51 on Artificial Analysis, has been deprecated on the Gemini API, and needs Single Zone Provisioned Throughput [44][68][54].
   - **Net: mixed.** Microsoft has the only pay-as-you-go in-country frontier model in APAC (Australia) and an APAC bloc (§4.2). Google processes Gemini Enterprise in-country in Japan, India and Singapore, and serves Flash-class models and Argon in-country on PT (ESTIMATE, M).
2. **Both clouds put most in-country processing behind a commitment.**
   - Microsoft's in-Japan minimum is about $17,600 a month (ESTIMATE, M) [99].
   - Google's entry PT commitment is about $2,970 a month in India (ESTIMATE, M; re:Invent method) [58].
   - The throughput units differ, so these entry points are not like-for-like.
3. **Microsoft has one clear in-country lead:** pay-as-you-go GPT-5.6 Sol in Australia (FACT, H) [97].
4. **Google has a narrow lead on Claude** (FACT, H for Microsoft, M for Google) [100][57].
   - Claude in Foundry has no APAC deployment option at all.
   - On Vertex, Haiku 5.5 is priced in Singapore.
5. **On public data, the in-country models are not comparable** (HYPOTHESIS, M). Microsoft offers GPT-5.x on PT; Google offers Gemini Flash on PT. Neither is the vendor's best.

### 4.2 The APAC Data Zone against Google's lack of an APAC multi-region

- **Microsoft's APAC Data Zone** processes "within any Asia Pacific nation" (FACT, H) [96][99].
  - It prices GPT-6.2 Astra at $9.60/$48, 1.2x the Global price. The US Data Zone is 1.1x.
  - It is pay-as-you-go.
  - Microsoft "can add regions to either data zone without prior notice".
  - The APAC Data Zone's provisioned option covers only GPT-5.2 and GPT-5.6 Sol.
  - Partner models, such as Claude, have no APAC Data Zone option [97][100].
- **Google's multi-regions exist only for us and eu** [54].
  - Outside them, in-country processing requires PT.
  - Usage-tier headroom applies only to the global endpoint, so residency traffic also gets less throughput (FACT, H) [59].
- **Consequence (HYPOTHESIS, M).** Microsoft wins buyers whose rule is "not outside APAC" rather than "in-country". It offers them GPT-6.2 on pay-as-you-go. Google offers them only Flash-class models on PT, or global routing.
  - Banks in Japan and Korea, and Australian government, usually need in-country processing. For them the bloc does not count, and neither cloud has a current frontier model.
- **Move: IG-CC-13, an APAC multi-region for Gemini 4 Hydrogen on pay-as-you-go, with a fixed, published membership** (P1, Build).
  - Fixed membership turns Microsoft's "without prior notice" clause into a selling point for Google.
  - Trade-off: a bloc is weaker than in-country processing for regulated buyers; it pools scarce APAC accelerator capacity; and it may reduce pressure to fund in-country processing under re:Invent PE-04 and PE-05.
- **Priority relative to PE-13.** This move is not re:Invent PE-13 (APAC TPU zones, P2). It can be served from existing GPU and TPU capacity in Tokyo and Singapore. [INPUT: Gemini 4 serving capacity in asia-northeast1 and asia-southeast1].

### 4.3 Productivity-suite AI residency: Microsoft slipped, Google has a narrow window

| Market | Microsoft 365 Copilot in-country processing | Gemini Enterprise in-country location | Workspace with Gemini |
|---|---|---|---|
| Japan | Promised for end-2025; slipped to 2028 (DELAYED) | GA with allowlist; Flash-class; Gemini 4 routes to global | No APAC data region |
| India | Promised for end-2025; now end-2026 as "local data inferencing", "In development" (DELAYED) | GA with allowlist; no Claude | No APAC data region; India named as a future data region |
| Australia | Promised for end-2025; now end-2026, "In development" (DELAYED) | In conflict: on an earlier page version, absent now | No APAC data region |
| Malaysia | Promised for 2026; dropped (DEPRECATED-REPOSITIONED) | None | No APAC data region |
| Singapore | Never promised | GA with allowlist; fullest Sensitive Data Protection; no Claude | No APAC data region |
| Korea and others | Never promised | None | No APAC data region |

Sources: [101][102][55][73].

**Conclusions.**
1. **Google has a real but narrow window** (HYPOTHESIS, L–M).
   - In Japan, Google can offer in-country processing for productivity agents before Microsoft, on Flash-class models behind an allowlist (FACT, H) [55].
   - Treat the window as about one selling year once a regulated buyer's supplier review is counted. Whether regulated Japanese buyers require in-country processing is unproven, and Japan's large integrators are in Microsoft's skilling program [86].
   - In India, the window may close in December 2026 if Microsoft delivers.
   - Microsoft's slips are the type its record predicts: regulatory and partner commitments slip, while Azure platform GAs mostly land on time.
2. **Google's offer is weaker than the label** [55][73].
   - It needs an allowlist.
   - The models are Flash-class.
   - Grounding and Gemini 4 are global-only.
   - Workspace with Gemini has no APAC data region at all. Its data regions are US or EU, and Gemini is excluded from the Data Region edition.
3. **Moves.**
   - IG-CC-10 and IG-CC-16 for Japan (§3.1).
   - **IG-CC-14: add Japan, India and Australia as Workspace data regions, with Gemini included** (P2, Build). Trade-off: cost and engineering for a suite with about 7–9% of Japanese groupware use in 2024 and 2025 surveys [117][118].

### 4.4 The investment-pledge gap

| Market | Microsoft pledge (MSFT-CLAIM) | Google pledge (GOOGLE-CLAIM or reported) |
|---|---|---|
| India | US$17.5B, CY2026–29 (now cited as US$20.5B including an earlier US$3B) [84][85] | US$15B Visakhapatnam AI hub (reported) [138] |
| Australia | A$25B (about US$18B) to end-2029 [87] | A$1B Digital Future Initiative [139] |
| Japan | US$10B, 2026–29, on top of US$2.9B [86] | Excluded (¥100B figure, low confidence) |
| Singapore | US$5.5B, 2025–29 [88] | None found |
| Malaysia | US$2.2B, 2024–28 [91] | US$2B plus US$15B [130] |
| Indonesia | US$1.7B, 2024–28 [91] | None found |
| Thailand | More than US$1B, 2026–28 [89] | US$1B (including the Bangkok region) [132] |
| Total | About US$56B | About US$34B |

**Conclusions.**
1. **The totals** (ESTIMATE, M).
   - Microsoft's headline JAPAC pledges total about US$56B, against about US$34B for Google. The sums cover different periods and scopes.
   - Google's pledge is larger only in Malaysia.
2. **Regions.** Azure has 16 GA APAC regions to Google's 12 (FACT, H) [95][63].
   - Azure is live in Malaysia and New Zealand, where Google is not.
   - Google is live in Thailand and Taiwan, where Azure is not.
3. **A pledge is not capacity.** Microsoft's model serving in APAC is thin: Azure OpenAI deploys in only five of its 16 APAC regions (FACT, H) [97]. Microsoft has also cut its calendar-2026 capex guide twice and says it is short of capacity [20].
   - The pledges are mainly a distribution asset. They buy goodwill with governments, as in the Japanese Prime Minister's endorsement [86].
4. **Move: do not match Microsoft dollar for dollar** (Deliberately concede the headline contest). Put Google's announcements where it already has a region but serves no AI in-region: Thailand, Indonesia and Korea. Pair each with a dated in-region Gemini commitment. Trade-off: Google loses the headline comparison in government relations in Japan, India and Australia.

### 4.5 Price sensitivity: seat-plus-Credits and the Gemini price changes

- **Microsoft's seat prices are not discounted for the region.**
  - Copilot Business in Japan is priced at about the dollar rate (§3.1) [116].
  - The Credits model adds a variable cost in the most price-sensitive markets.
- **CSP is the likely pressure point.**
  - Usage billing is on by default for Copilot Business bought through CSP (FACT, M; reported) [19].
  - Claude in Foundry is not available on CSP subscriptions at all [100].
  - Small and mid-sized buyers in JAPAC often buy through resellers. The country-level split between EA and CSP is a research gap.
- **The token premium for residency is higher on Azure than on Google, for each vendor's own models.**
  - Azure charges 1.2x for the APAC Data Zone and 2.28–2.72 times the Global PTU price for in-country provisioned throughput (FACT, H) [99].
  - Google charges +10% for non-global endpoints, but requires PT [58].
  - The models differ. For the same model, Claude, both charge +10% for a residency endpoint where one exists; Foundry has no APAC option for Claude [81][100].
- **Accelerators cost more in APAC on both clouds** (FACT, H; percentages computed from list prices) [99][82].
  - Azure GB200: 15% to 51% above eastus2.
  - Google Trillium in Tokyo: 20% above the US.
  - Google TPU v5e in Singapore: 30% above.
- **Google's own price changes cut against it.** The Flash price doubles on 2027-01-01, and the promotion has ended. This lands hardest in India, Indonesia, Thailand, Vietnam and the Philippines, where list price matters in procurement (HYPOTHESIS, M) [58].
- **Moves.**
  1. **The D2 Flash decision (re:Invent P0-2)** should count JAPAC exposure explicitly. [INPUT: APAC Gemini consumption by model and segment, before and after 2026-12-01]. Priority unchanged.
  2. **IG-CC-15: a reseller channel for small and mid-sized JAPAC buyers** (P2, Improve distribution). Sell Gemini Enterprise and Claude on Vertex through resellers, where Microsoft's CSP route excludes Claude. Trade-off: reseller margin, and less direct control of the customer.

### 4.6 Capacity

- **Microsoft says demand exceeds supply** (MSFT-CLAIM, H) [20].
  - GB200 and H200 meters exist in several APAC regions [99]. A meter is not proof of capacity, and there is no GB300 meter.
  - Cobalt 200 is GA in Australia East, Indonesia Central and Korea Central [30].
  - Microsoft says Maia 200 serves Copilot in Australia (MSFT-CLAIM) [141].
- **Google's APAC accelerators** (FACT, H) [61][62][82].
  - Trillium in Tokyo, the only APAC zone in the public TPU table. The price list also shows v5e in Singapore.
  - A4 B200 GPUs in Tokyo and Singapore.
  - A3 Ultra GPUs in India.
  - No GPUs listed in Seoul or Jakarta.
- **Conclusion (HYPOTHESIS, M).** Neither company has shown that it can serve frontier models at scale in-country anywhere in APAC.
  - The re:Invent correction stands: Google has no demonstrated lead in accelerator capacity that customers can obtain.
  - re:Invent PE-13 (APAC TPU zones) stays at P2. Microsoft's APAC serving footprint is thin too, so Ignite adds no new pressure.

### 4.7 Local models, telcos, SIs and government

- **Microsoft distributes local models and earns through local partners** (FACT for listings, H; pattern HYPOTHESIS, M) [110][111][106][86][114].
  - It lists local champions in Foundry: Sarvam-105B, and tsuzumi 2 for evaluation.
  - It earns through telco and SI partners: KT, SoftBank, and the Indian IT majors.
- **Google seeds local models and works through telcos** [112][126][127].
  - Gemma is the base for SEA-LION v4.
  - Google invested in Sakana.
  - It offers on-premises Gemini through KDDI.
  - Gemma is credible enough that Microsoft built Decision-1.1 on it [6]. As open weights, it earns Google reach, not revenue.
- **Flagship national programs run on domestic clouds in all three large markets** (FACT, H) [134][107].
  - Japan's GENAI runs on SAKURA.
  - Korea's National AI Computing Center went to a Samsung SDS consortium.
  - India's IndiaAI Mission relies mainly on domestic providers.
  - Neither hyperscaler wins these programs directly.
- **Government incumbency favors Microsoft** in Australia (the whole-of-government agreement), Singapore (LaunchPad) and India (e-Shram) (MSFT-CLAIM) [103][108][84].
  - **Japan is the exception:** AWS leads its Government Cloud [135].
- **Moves:** re:Invent EC-02, EC-03 and EC-07. Raise EC-07 to P1 for India only (§3.2); the other priorities are unchanged. Trade-offs as stated in the action plan.

## 5. Open questions

1. How has Google done against Microsoft by JAPAC market and segment since 2026-11-17? [INPUT: win/loss records naming Microsoft, by country and segment].
2. Where was the timing of Copilot's in-country processing, or Gemini residency, a recorded factor in a deal? [INPUT: regulated deals in Japan, Australia and India where residency was recorded].
3. Did Microsoft 365 Copilot local inferencing reach GA in Australia and India in December 2026? Watch roadmap item RM571886 [102].
4. What share of Microsoft's JAPAC business goes through EAs and what share through CSP, by country (research gap)? How well do Google's resellers cover the same buyers? [INPUT: reseller coverage by country].
5. How has APAC Gemini consumption changed since the price changes? [INPUT: APAC Gemini consumption by model and segment, before and after 2026-12-01].
6. How much do customers spend on Copilot Credits beyond the seat? [INPUT: evidence from accounts shared with Microsoft].
7. Do Vertex's Claude terms allow Korean enterprise accounts and customers billed in Hong Kong? [INPUT: legal and product confirmation].
8. Which Azure OpenAI models does 21Vianet offer, and does Microsoft 365 Copilot run there (research gap)?
9. When did the APAC Data Zone launch, and which countries are in it today (research gap)?
10. Who supplies the models for GovAI Chat (research gap)? [INPUT: Australian public-sector pipeline].
11. What is the CSAP status of Azure, KT's Secure Public Cloud and Google in Korea (research gap)?
12. How much Gemini 4 serving capacity exists in Tokyo and Singapore for IG-CC-10 and IG-CC-13? [INPUT: capacity plan].
13. Which Google products draw down a Google Cloud commitment today (needed for IG-CC-01)? [INPUT: commercial terms].
14. How many JAPAC developers use Antigravity? [INPUT: Antigravity weekly active users by country]. GitHub developer counts by country beyond India and Korea are a research gap.
15. What are enterprise prices for Microsoft 365 Copilot in JPY and INR (research gap)?
16. How do customers in Vietnam and the Philippines buy cloud and AI (research gap)?

## Sources

1. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
2. Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work (Jared Spataro) — Microsoft, 2026-11-17. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
3. Ignite 2026 keynote recap (Korean) — Microsoft Azure Korea community, 2026-11-18. https://microsoft.github.io/azurekorea/ignite-2026-keynote-recap/
4. Recap of Microsoft Ignite 2026: Copilot as the Work OS and Agent Governance — InfoQ, 2026-11-26. https://infoq.com/news/2026/11/microsoft-ignite-2026-recap
5. Seven new world-class models at scalable price-performance — Microsoft AI, 2026-11-17. https://microsoft.ai/news/microsoft-ignite-2026/
6. Microsoft-Decision-1.1 is now generally available for fast, low-cost decision making — Microsoft, 2026-11-17. https://commandline.microsoft.com/microsoft-decision-model-ga/
7. What's new in Microsoft Foundry, Ignite 2026 — Microsoft Foundry blog, 2026-11-24. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
8. Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent — Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent
9. Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too — CX Today, 2026-11-18. https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce
10. Microsoft Ignite 2026 — A Promise To Do Better — Forrester, 2026-11-24. https://www.forrester.com/blogs/microsoft-ignite-2026-a-promise-to-do-better/
11. Satya sorry for SaaS-y SNAFU - look over there, more AI! — The Register, 2026-11-17. https://www.theregister.com/ai-and-ml/2026/11/17/satya-sorry-for-saas-y-snafu-look-over-there,more-ai/5310594
12. Nadella once again makes the case for Copilot as the OS for work — Reworked, 2026-11-20. https://www.reworked.co/digital-workplace/microsoft-ignite-nadella-once-again-makes-the-case-for-copilot-as-the-os-for-work/
13. Packaging and pricing updates for Microsoft 365 commercial suites — Microsoft, 2026-02-16. https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates
14. Microsoft 365 Copilot pricing (business plans and FAQ) — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
15. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026-05-01. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
16. Microsoft Copilot Credits Guide, December 2026 — Microsoft, 2026-12-01. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
17. Evolution of the Copilot pricing model — Microsoft Copilot Blog, 2026-09-25. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416
18. Billing rates and management, Microsoft Copilot Studio — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management
19. Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
20. Microsoft FY27 Q1 earnings conference call — Microsoft Investor Relations, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
21. The next phase of the Microsoft-OpenAI partnership — Official Microsoft Blog, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
22. GitHub Copilot plans — GitHub, 2026-12-05 (accessed). https://github.com/features/copilot/plans
23. GitHub launches Copilot Fusion as agents start 40% of pull requests — The Next Web, 2026-10-28. https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents
24. GitHub Copilot users threaten exit as metered billing kicks in — The Register, 2026-06-02. https://www.theregister.com/ai-and-ml/2026/06/02/github-copilot-users-threaten-exit-as-metered-billing-kicks-in/5249826
25. Copilot billing shock hits developers — Visual Studio Magazine, 2026-06-04. https://visualstudiomagazine.com/articles/2026/06/04/copilot-billing-shock-hits-developers.aspx
26. Azure OpenAI Service pricing — Microsoft, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
27. Azure OpenAI in Foundry Models quotas and limits — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits
28. Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx
29. Advancing digital sovereignty with greater control and choice — Official Microsoft Blog, 2026-10-20. https://blogs.microsoft.com/blog/2026/10/20/advancing-digital-sovereignty-with-greater-control-and-choice/
30. Azure Cobalt 200 VMs now available, proven on real workloads and built for the agentic era — Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/
31. Microsoft 365 outage: Company exec lifts lid on the 'cascading failure' that caused lengthy disruption — ITPro, 2026-11-16. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption
32. Microsoft declares 'Code Red' after historic outage, internal memos show — Reuters via BNN Bloomberg, 2026-11-24. https://www.bnnbloomberg.ca/business/company-news/2026/11/24/microsoft-declares-code-red-after-historic-outage-internal-memos-show-reuters-exclusive/
33. Microsoft outage gives customers a crash course in dependence on Redmond — The Register, 2026-11-13. https://www.theregister.com/saas/2026/11/13/microsoft-outage-gives-customers-a-crash-course-in-dependence-on-redmond/5309805
34. An evaluation of DWP's Microsoft 365 Copilot trial — UK Department for Work and Pensions, 2026-01-29. https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial/an-evaluation-of-dwps-microsoft-365-copilot-trial
35. Evaluation of a trial of generative AI (Copilot) in The Treasury — Australian Treasury, 2025-02-11. https://evaluation.treasury.gov.au/publications/evaluation-generative-artificial-intelligence
36. Evaluation of the whole-of-government trial of Microsoft 365 Copilot — Digital Transformation Agency, 2024-10-23. https://www.digital.gov.au/initiatives/copilot-trial
37. Gartner: Microsoft Copilot hype offset by ROI and readiness realities — Techpartner.news, 2025-06-26. https://www.techpartner.news/news/gartner-microsoft-copilot-hype-offset-by-roi-and-readiness%20realities-618118
38. The State of Enterprise AI: Budgets Are Growing & Platform Lineups Remain in Flux — Morning Consult, 2026-08-03. https://morningconsult.com/articles/state-of-enterprise-ai
39. Stack Overflow 2026 survey: the AI coding agents devs use — Agentic Weekly, 2026-11-09. https://www.agenticweeklyhq.com/posts/stack-overflow-2026-survey-ai-coding-agents-what-developers-use
40. JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
41. Visual Studio Marketplace listings (GitHub Copilot, Claude Code, Gemini Code Assist) — Microsoft, 2026-12-05 (accessed). https://marketplace.visualstudio.com/items?itemName=GitHub.copilot
42. AI Coding Startup Cursor Hits $2 Billion Annual Sales Rate — Bloomberg, 2026-03-02. https://www.bloomberg.com/news/articles/2026-03-02/cursor-recurring-revenue-doubles-in-three-months-to-2-billion
43. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
44. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
45. MAI Code 2 is 96% of Opus 5.5, but 5% is a promo price — Botmonster, 2026-11-30. https://botmonster.com/ai/mai-code-2-is-96-of-opus-5-5-but-5-is-a-promo-price/
46. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
47. Microsoft's business software ecosystem (case page) — UK Competition and Markets Authority, 2026-12-02. https://www.gov.uk/cma-cases/microsofts-business-software-ecosystem
48. Commission launches market investigations on cloud computing services under the Digital Markets Act — European Commission, 2025-11-18. https://digital-markets-act.ec.europa.eu/commission-launches-market-investigations-cloud-computing-services-under-digital-markets-act-2025-11-18_en
49. Microsoft in court for allegedly misleading millions of Australians over Microsoft 365 subscriptions — ACCC, 2025-10-27. https://www.accc.gov.au/media-release/microsoft-in-court-for-allegedly-misleading-millions-of-australians-over-microsoft-365-subscriptions
50. Microsoft apologizes for not explaining cheaper no-AI M365 plans — The Register, 2025-11-06. https://www.theregister.com/2025/11/06/microsoft_copilot_m365_apology/
51. Microsoft 365 Copilot SearchLeak: one-click data exfiltration — The Next Web, 2026-06-15. https://thenextweb.com/news/microsoft-365-copilot-searchleak-one-click-data-exfiltration
52. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
53. Microsoft cancels Claude Code licences after engineers use it too much — People Matters, 2026-12-05 (accessed). https://www.peoplematters.in/news/ai-and-emerging-tech/microsoft-cancels-claude-code-licences-after-engineers-use-it-too-much-49918
54. Data residency — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
55. Gemini Enterprise locations — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/locations
56. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
57. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
58. Agent Platform pricing: Gemini and Google models — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
59. Standard PayGo — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota
60. Gemini Online Inference API SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
61. TPU regions and zones — Google Cloud docs, 2026-12-02. https://docs.cloud.google.com/tpu/docs/regions-zones
62. GPU regions and zones — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones
63. Google Cloud locations — Google Cloud, 2026-03-27. https://cloud.google.com/about/locations
64. Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
65. Gemini Enterprise release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
66. Welcome to Gemini at Work 2026: Introducing the Gemini agent — Google Cloud blog, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
67. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
68. Models (Gemini API) — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/models
69. Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
70. Google for Startups Cloud Program — AI — Google Cloud, 2026-12-05. https://cloud.google.com/startup/ai
71. Q2 2026 earnings call: Remarks from our CEO — Google, 2026-07-22. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
72. AI features and pricing updates for Google Workspace Business editions — Google, 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
73. Introducing Workspace Intelligence — Google Workspace blog, 2026-04-22. https://workspace.google.com/blog/product-announcements/introducing-workspace-intelligence
74. 10 more announcements for Workspace at Next 2026 — Google Workspace blog, 2026-04-22. https://workspace.google.com/blog/product-announcements/10-more-announcements-workspace-at-next-2026
75. Gemini Enterprise (product page) — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/gemini-enterprise
76. Configure Workforce Identity Federation with Microsoft Entra ID — Google Cloud IAM docs, 2026-12-05 (accessed). https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id
77. Salesforce and Google Cloud unify infrastructure and agents — Salesforce, 2026-09-15. https://www.salesforce.com/ca/news/stories/salesforce-google-cloud-unify-infrastructure-and-agents/
78. Model versions and lifecycle — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
79. Available regions for Gemini API and Google AI Studio — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/available-regions
80. Supported countries and regions — Anthropic, 2026-12-05 (accessed). https://www.anthropic.com/supported-countries
81. Pricing — Claude API Docs — Anthropic, 2026-12-05 (accessed). https://platform.claude.com/docs/en/about-claude/pricing
82. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
83. AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
84. Microsoft invests US$17.5 billion in India to drive AI diffusion at population scale — Microsoft Source Asia, 2025-12-09. https://news.microsoft.com/source/asia/2025/12/09/microsoft-invests-us17-5-billion-in-india-to-drive-ai-diffusion-at-population-scale/
85. AI ambition into action: Microsoft establishes India South Central region as a strategic hub for Asia and Global South — Microsoft Source Asia, 2026-09-21. https://news.microsoft.com/source/asia/2026/09/21/ai-ambition-into-action-microsoft-brings-ai-ready-capabilities-across-its-india-cloud-infrastructure-establishes-india-south-central-region-as-a-strategic-hub-for-asia-and-global-south/
86. Microsoft deepens its commitment to Japan with $10 billion investment in AI infrastructure, cybersecurity, and workforce — Microsoft Source Asia, 2026-04-03. https://news.microsoft.com/source/asia/2026/04/03/microsoft-deepens-its-commitment-to-japan-with-10-billion-investment-in-ai-infrastructure-cybersecurity-workforce/
87. Microsoft deepens commitment to Australia with A$25 billion investment in AI infrastructure, security, and skills — Microsoft Source Asia, 2026-04-23. https://news.microsoft.com/source/asia/2026/04/23/investing-in-australias-ai-future/
88. Microsoft announces $5.5 billion spend and new Microsoft Elevate programs to power Singapore's AI future — Microsoft Source Asia, 2026-04-01. https://news.microsoft.com/source/asia/2026/04/01/microsoft-announces-5-5-billion-spend-and-new-microsoft-elevate-programs-to-support-every-tertiary-student-educator-and-nonprofit-to-power-singapores-ai-future/
89. Microsoft Deepens Thailand Partnership with more than US$1 billion Investment — Microsoft Source Asia, 2026-03-31. https://news.microsoft.com/source/asia/2026/03/31/microsoft-deepens-thailand-partnership-with-more-than-us1-billion-investment-spanning-technology-trust-and-talent/
90. Microsoft announces Thai datacenter region — Hürriyet Daily News, 2024-05. https://www.hurriyetdailynews.com/microsoft-announces-thai-datacenter-region-ai-training-193006
91. Microsoft's commitment to supporting cloud infrastructure demand in Asia — Azure Blog, 2025-05. https://azure.microsoft.com/en-us/blog/microsofts-commitment-to-supporting-cloud-infrastructure-demand-in-asia/
92. Microsoft opens its first cloud region in Indonesia — Microsoft Source Asia, 2025-05-27. https://news.microsoft.com/source/asia/2025/05/27/microsoft-opens-indonesia-central/?lang=id
93. 마이크로소프트, 대한민국을 '글로벌 AI 허브'로 (AI Tour Seoul) — Microsoft Source Asia, 2026-03-26. https://news.microsoft.com/source/asia/2026/03/26/%EB%A7%88%EC%9D%B4%ED%81%AC%EB%A1%9C%EC%86%8C%ED%94%84%ED%8A%B8-%EB%8C%80%ED%95%9C%EB%AF%BC%EA%B5%AD%EC%9D%84-%EA%B8%80%EB%A1%9C%EB%B2%8C-ai-%ED%97%88%EB%B8%8C/?lang=ko
94. KT Corporation and Microsoft take 'giant step' to accelerate AI innovation in Korea — Microsoft Source Asia, 2024-09-28. https://news.microsoft.com/source/asia/2024/09/28/kt-corporation-and-microsoft-take-giant-step-to-accelerate-ai-innovation-in-korea-2/
95. List of Azure Regions — Microsoft Learn, 2026-11-22. https://learn.microsoft.com/en-us/azure/reliability/regions-list
96. Understanding deployment types in Microsoft Foundry Models — Microsoft Learn, 2026-08-12. https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/deployment-types
97. Region availability for Foundry Models sold by Azure — Microsoft Learn, 2026-10-19. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability
98. Foundry Models sold by Azure — Microsoft Learn, 2026-11-24. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure
99. Azure Retail Prices API (Foundry Models and Virtual Machines, APAC regions and eastus2) — Microsoft, 2026-12-05 (accessed). https://prices.azure.com/api/retail/prices
100. Compare hosting options for Claude models in Microsoft Foundry — Microsoft Learn, 2026-11-24. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison
101. Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot (editor's note 2026-04-03) — Microsoft 365 Blog, 2025-11-04. https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
102. RM571886 – Microsoft Copilot (Microsoft 365): Local inferencing — mc.merill.net (Microsoft 365 Roadmap mirror), 2026-09-23. https://mc.merill.net/message/RM571886
103. Enabling the next phase of digital government in Australia — Microsoft Source Asia, 2026-02-26. https://news.microsoft.com/source/asia/2026/02/26/enabling-the-next-phase-of-digital-government-in-australia/
104. Now Available: 2026 Independent IRAP Assessments of Microsoft's Azure, Dynamics365 and Microsoft 365 — Microsoft Source Asia, 2026-03-26. https://news.microsoft.com/source/asia/2026/03/26/irap-au-2026/
105. GovAI Chat alpha trial now open — Department of Finance (Australia), 2026 (alpha opened April 2026). https://www.finance.gov.au/about-us/news/2026/govai-chat-alpha-trial-now-open-sign-now
106. KT, MS 협업으로 국내 특화 '시큐어 퍼블릭 클라우드' 출시 — Herald Corp, 2025-11-11. https://www.heraldk.com/article/2025111116092840322
107. 국가 AI컴퓨팅센터 민간참여자로 '삼성SDS 컨소시엄' 확정 — MTN, 2026-05-11. https://news.mtn.co.kr/news-detail/2026051116505976891
108. GovTech's LaunchPad ignites AI innovation across Singapore's Public Sector — Microsoft Singapore, 2026-12-05 (accessed; undated). https://news.microsoft.com/en-sg/?p=33179
109. GovTech IE 2026 AI Presentation — GovTech Singapore, 2026-12-05 (accessed). https://isomer-user-content.by.gov.sg/85/b5112a0f-b943-426b-a35a-e877d414349d/GovTech%20IE%202026_AI%20Presentation%20(Chang%20Sau%20Sheong).pdf
110. Now in Foundry: NVIDIA Nemotron 3 Super, IBM Granite 4.0 and Sarvam-105B — Microsoft Foundry Blog, 2026-03-30. https://techcommunity.microsoft.com/t5/microsoft-foundry-blog/now-in-foundry-nvidia-nemotron-3-super-120b-a12b-ibm-granite-4-0/ba-p/4506917
111. Microsoft Azure上で「tsuzumi 2」の提供開始 — NTT DATA, 2026-05-20. https://www.nttdata.com/global/ja/news/topics/2026/052001
112. SEA-LION v4 (Gemmaverse) — Google DeepMind, 2026-12-05 (accessed). https://deepmind.google/models/gemma/gemmaverse/sea-lion-v4/
113. Indian AI lab Sarvam's new models are a major bet on the viability of open-source AI — TechCrunch, 2026-02-18. https://techcrunch.com/2026/02/18/indian-ai-lab-sarvams-new-models-are-a-major-bet-on-the-viability-of-open-source-ai/
114. Infosys, TCS and Wipro scale Microsoft 365 Copilot to over 300,000 employees — Microsoft Source Asia, 2026-06-03. https://news.microsoft.com/source/asia/2026/06/03/infosys-tcs-and-wipro-scale-microsoft-365-copilot-to-over-300000-employees
115. GitHub projects India to have over 57.5 million developers by 2030 — Business Standard, 2025-10-28. https://www.business-standard.com/industry/news/github-india-57-million-developers-2030-ai-growth-125102801381_1.html
116. Microsoft 365 additional services plans and pricing (Japan) — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/ja-jp/microsoft-365/business/additional-services-plans-and-pricing
117. グループウェアのシェア・市場規模 — BOXIL Magazine, 2025-06. https://boxil.jp/mag/a7630/
118. グループウェア、「Microsoftシリーズ」「サイボウズOffice」「Google Workspace」がシェア上位に【PIGNUS調べ】 — Web担当者Forum, 2024-07-15. https://webtan.impress.co.jp/n/2024/07/15/47329
119. Service availability and roadmaps for Azure in China — Microsoft Learn, 2026-11-04. https://learn.microsoft.com/en-us/azure/reliability/sovereign-cloud-china
120. Microsoft is OpenAI's China reseller (citing Bloomberg) — Verse Studio, 2026-06-21. https://buttondown.com/versestudio/archive/microsoft-is-openai-s-china-reseller/
121. Microsoft Azure China offers Chinese businesses a loophole to OpenAI's departure — Tom's Hardware, 2024. https://www.tomshardware.com/tech-industry/artificial-intelligence/microsoft-azure-china-offers-chinese-businesses-a-loophole-to-openais-departure
122. Microsoft maintains AI services in Hong Kong, as OpenAI curbs API access from China — South China Morning Post, 2024-07. https://www.scmp.com/tech/big-tech/article/3268233/microsoft-maintains-ai-services-hong-kong-openai-curbs-api-access-china
123. Google to open Gemini to all users in Hong Kong — Caixin Global, 2026-03-17. https://www.caixinglobal.com/2026-03-17/google-to-open-gemini-to-all-users-in-hong-kong-102423987.html
124. From AI experiments to Frontier Success: Microsoft Brings Agentic AI to Hong Kong Organizations — Microsoft Source Asia, 2026-04-22. https://news.microsoft.com/source/asia/2026/04/22/from-ai-experiments-to-frontier-success-microsoft-brings-agentic-ai-to-hong-kong-organizations/
125. Microsoft asks some China staff to relocate — The Register, 2024-05-17. https://www.theregister.com/2024/05/17/microsoft_china_staff_relocate/
126. Google Invests in Sakana AI to Boost Gemini's Presence in Japan — Bloomberg, 2026-01-23. https://www.bloomberg.com/news/articles/2026-01-23/google-invests-in-sakana-ai-to-boost-gemini-s-presence-in-japan
127. KDDI news release (Gemini on Google Distributed Cloud trial) — KDDI, 2026-12-05 (accessed). https://newsroom.kddi.com/english/news/detail/kddi_nr-1103_4634.html
128. KDDI news release (Osaka Sakai data center) — KDDI, 2026-01. https://newsroom.kddi.com/english/news/detail/kddi_nr-916_4323.html
129. Tech Mahindra and Google Cloud Expand Strategic Partnership to Scale Agentic AI Across Global Enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
130. Google Announces Digital Infrastructure Expansion, Local Jobs, Water Replenishment and Clean Energy Initiatives with US$15 Billion Malaysia Investment — Google Cloud Press Corner, 2026-11-04. https://www.googlecloudpresscorner.com/2026-11-04-Google-Announces-Digital-Infrastructure-Expansion-Local-Jobs-Water-Replenishment-and-Clean-Energy-Initiatives-with-US-15-Billion-Malaysia-Investment
131. Google Elmina data centre is now live — SoyaCincau, 2026-11-04. https://soyacincau.com/2026/11/04/google-elmina-data-centre-live-puncak-alam-serendah-port-dickson/amp/
132. Google Cloud Launches New Cloud Region in Thailand — Google Cloud Press Corner, 2026-01-21. https://www.googlecloudpresscorner.com/2026-01-21-Google-Cloud-Launches-New-Cloud-Region-in-Thailand,-Bolstering-its-Commitment-to-Advancing-the-Countrys-AI-Driven-Digital-Economy
133. Bringing our first cloud region to Aotearoa New Zealand — Google NZ blog, 2022-08-09. https://blog.google/intl/en-nz/company-news/2022_08_bringing-our-first-cloud-region-to-nz/
134. Government AI "GENAI" starts trial use of Domestic Foundation Models on a Domestic Cloud Platform — Digital Agency, 2026-07-10. https://www.digital.go.jp/en/news/7eef939d-1c58-4229-b210-7b5adc9af590
135. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
136. Government cloud provider counts (column) — issoh, 2026-12-05 (accessed). https://www.issoh.co.jp/md/column/16643
137. さくらのクラウド ガバメントクラウド正式採択 — Impress Internet Watch, 2026-03. https://internet.watch.impress.co.jp/docs/news/2097089.html
138. Amazon to invest $35B in India by 2030 (mentions Google's $15B India AI hub) — SiliconANGLE, 2025-12-10. https://siliconangle.com/2025/12/10/amazon-invest-35b-india-2030-focus-ai-logistics/
139. Google Australia blog (A$1B Digital Future Initiative) — Google, 2026-12-05 (accessed). https://blog.google/intl/en-au/
140. AI法 (Act on the Promotion of Research and Development and Utilization of AI-Related Technologies) — Cabinet Office Japan, 2026-12-05 (accessed). https://www8.cao.go.jp/cstp/ai/ai_act/ai_act.html
141. Microsoft to expand Azure Maia system to multi-gigawatt deployments — Official Microsoft Blog, 2026-10-12. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
142. Supported AI models in GitHub Copilot — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/reference/ai-models/supported-models
143. Microsoft for Startups — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/startups
144. Evaluating the impact of Microsoft Copilot in HMRC (Phase 3) — HM Revenue and Customs, 2026-07-09. https://www.gov.uk/government/publications/evaluation-report-phase-3-trial-of-microsoft-copilot/evaluating-the-impact-of-microsoft-copilot-in-hmrc
145. Microsoft 365 Copilot pilot: DBT evaluation report — UK Department for Business and Trade, 2025-09. https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report
146. Break free from Microsoft 365's lock-in, vulnerabilities, and outages with Google Workspace and partners — Google Workspace blog, 2025-10-16. https://workspace.google.com/blog/product-announcements/m365-alternative-business-continuity?hl=en
147. Google Cloud Service Health, incident ow5i3PPK96RduMcb1SsW — Google Cloud, 2025-06-12. https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
148. Microsoft 365 is paywalling most of Copilot in Office apps — Windows Central, 2026 (accessed 2026-12-05). https://www.windowscentral.com/microsoft/microsoft-office/microsoft-365-is-paywalling-most-of-copilot-in-office-apps-whats-changing
149. Claude Opus 5.5 – providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
150. API providers leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/providers
151. Experience easier migration and collaboration between Google Workspace and Microsoft 365 — Google Workspace blog, 2026-10. https://workspace.google.com/blog/product-announcements/experience-easier-migration-and-collaboration-between-google-workspace-and-microsoft-365
152. Google Workspace price increase 2025 — 9to5Google, 2025-01-15. https://9to5google.com/2025/01/15/google-workspace-price-increase-2025/
153. Packaging and Pricing Updates for Microsoft 365 Commercial Suites: Public FAQs — Microsoft, 2026-03-24. https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates-faq
