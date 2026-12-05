# Path dependency: structural advantages and constraints for both companies

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Definition and method

**Definition.** A path dependency is an advantage or a constraint that comes from earlier choices and cannot be reversed cheaply within three to five years. The choices that matter are architecture, installed base, organization, revenue model, ecosystem relationships and customer expectations. A gap that one release can close is not a path dependency. The test is reversibility: what would it cost, in money, time or forgone revenue, to undo the choice?

**Two kinds of path dependency.** Microsoft competes with Google on infrastructure and models, and also on the application surface: the productivity suite, identity, endpoints, developer tools and business applications. We separate two kinds of dependency:

- *distribution and control*: who owns the user, the identity, the data and the contract;
- *technology*: who owns the model, the silicon, the compiler and the runtime.

Each finding says which kind it is. Many of Microsoft's advantages are of the first kind. Many of Google's are of the second.

**Method.**

- We test the eight hypotheses (A–H) in the study mandate. Each uses the same structure: the hypothesis as stated; evidence for and against; analysis; verdict; what it means for Google; and what evidence would change the verdict.
- Verdicts: Supported, Partly supported, Not supported or Insufficient evidence, each with confidence H, M or L. "Supported" means the evidence supports the hypothesis as framed. It does not mean the outcome is good or bad for Google.
- Durability: Durable (more than 3 years), Medium (1–3 years) or Transient (under 1 year).
- Symmetry: every test applied to Microsoft is applied to Google. Missing adoption data is not read as failure. Microsoft stopped disclosing Copilot seats; Google's seat figures are equally opaque. A Microsoft GA capability is never treated as equivalent to a Google roadmap item, or the reverse. Microsoft features available only through its Frontier early-access program count as Private preview.
- Evidence comes from this study's research briefs and, for Google, the re:Invent study's verified research. Estimates show their method. Where Google-internal data is needed, we write [INPUT: ...].
- Recommendation-like statements name their trade-off and use the gap-response scale (Build, Buy, Partner, Improve distribution, Deliberately concede).
- Where a Google option repeats a re:Invent action, we cite its ID (for example re:Invent P0-1) and keep its priority. Microsoft-specific fixes get new provisional IDs below, with a suggested priority for document 09.

| ID | Fix | Suggested priority | Related re:Invent action |
|---|---|---|---|
| MS-1 | Microsoft 365 estate coexistence: Gemini that works inside Outlook, Teams and Office files, honoring sensitivity labels | P1 | None |
| MS-2 | Identity federation: Google agents registered, governed and audited in Entra and Agent 365 | P1 | None |
| MS-3 | Developer-tool continuity: a lifecycle commitment for Antigravity and its CLI, for the longer of 36 months or the customer's current contract term plus 12 months, written into contracts | P1 suggested here; adopted at P0 in document 09 as MS-P0-1 | D7 (long-term-support line and naming freeze) |
| MS-4 | Coding distribution: Antigravity inside GitHub Agent HQ and VS Code | P1 | P0-6 (agentic and coding model quality and efficiency) |
| MS-5 | Business-application partners: agent integrations with Salesforce, SAP and ServiceNow, since Google has no Dynamics equivalent | P2 | None |
| MS-6 | Latency SLA: financially backed latency terms on current Gemini models | P1 | P0-1 (capacity, quota and reliability terms) |

The suggested priorities are P1, not P0, because the public evidence shows risk, not a measured loss of Google business now. Document 09 makes two exceptions: developer-tool continuity is P0 (MS-P0-1), because dated retirements hit existing customers inside their contracts; and the scope of a single AI commitment (MS-D3) is a P0 decision by 2027-01-04, because the AI Flex Plan commits AI budgets at each enterprise-agreement renewal (HYPOTHESIS, M). [INPUT: competitive losses to Microsoft by segment, which would justify P0 for the others.]

## Bottom line

- **Microsoft's strongest structural advantages are distribution and control, not technology.** It owns the seat (about 500M commercial Microsoft 365 seats, ESTIMATE), the identity system (Entra), the work graph (Work IQ), the developer system of record (GitHub) and the enterprise agreement. These are Durable. Its strongest technology advantage is demonstrated NVIDIA fleet scale, shown by the joint-largest submission in MLPerf Training v6.1. It also adds a financially backed latency SLA for provisioned deployments from December 2026, though its per-model targets and coverage of GPT-6.2 are not published; Google's latency SLO names only Gemini 2.5 models (FACT, M).
- **Google's strongest structural advantages are technological.** It has the closed loop from DeepMind to TPU to Gemini, demonstrated training efficiency (on the same MLPerf benchmark, on a par with NVIDIA's current generation, GB300, and ahead of Azure's GB200 fleet), rentable custom silicon and AI inside BigQuery. Including Gemini in Workspace at a lower list price is a pricing choice, not technology. Inside Microsoft shops Google is a guest: it federates to Entra, reads Microsoft 365 through connectors and has no Office or Teams add-in.
- **Microsoft can move from seats to consumption without breaking its licensing economics in the near term.** It is layering a meter on repriced seats, not replacing them. Microsoft 365 commercial cloud grew 17% and paid seats about 6% in FY27 Q1 (FACT, H). Microsoft Cloud gross margin fell from 68% to 66%, guided to about 65%, which management attributes to AI infrastructure and the mix shift toward Azure; company operating margin rose from 48.9% to 49.7% over the same year (FACT, H). The model is untested where agents replace people: an Autopilot agent account lists at $1 a month, against $99 for an E7 seat.
- **If agents move the customer relationship to labs or rival assistants, Microsoft's share of knowledge-work AI spend falls from about $81 to about $20 per $100** (ESTIMATE, L). Counting the suite seats it keeps, its revenue from the example account falls by about 40–50%. Google's per-seat Workspace and Gemini Enterprise revenue faces the same substitution risk. Microsoft is hedged against OpenAI winning (a revenue share to 2030, equity and Azure compute), partly hedged against Anthropic, and not hedged against Gemini in knowledge work. In coding, GitHub Copilot already offers Gemini 4 models, so Microsoft earns seat and credit revenue when developers pick them.
- **Opening business plugins to ChatGPT and Claude is a hedge with a concession inside it.** It monetizes Microsoft 365 context whichever assistant wins, and accepts that Copilot may not be the only front end. It names the two labs in which Microsoft holds financial stakes, not Gemini.
- **Microsoft's model dependency is a deliberate capital-light choice. It is less damaging than it looks, and is concentrated on Anthropic.** Royalty-free GPT rights to 2032, with no revenue share paid to OpenAI, make GPT-based features cheap to serve. The real dependency is on Claude for frontier knowledge work. Multi-model choice is a genuine advantage for buyers who want GPT and Claude under one contract; Google's Agent Platform does not offer OpenAI's proprietary models.
- **Three common narratives fail the evidence test.**
  - "Microsoft has no model." It has royalty-free access to GPT models until 2032. That is a model strategy.
  - "Google's integration already shows in enterprise share." Only in infrastructure. In Q3 2026 Google Cloud grew 103% to $30.7B, its operating margin rose from 23.7% a year earlier to 36.2%, and its cloud share rose from 13% to 16% while Microsoft's slipped from 20% to 19% (FACT, H; Synergy INDEPENDENT, H) [131][144]. Google Cloud includes Workspace and TPU system sales, so it is not like for like with Azure. Google is losing the model-vendor and seat contests. Its share of enterprise LLM API spend fell from 21% to 9% in a survey fielded before Gemini 4 (INDEPENDENT, M; Menlo is an Anthropic investor). At the last paired date, Microsoft reported 15M paid Copilot seats (2026-01-28) and Google 8M+ paid Gemini Enterprise seats (2026-02-04); the definitions differ, and Workspace's included Gemini is not counted [127][5]. Copilot also leads usage in large firms.
  - "Microsoft's breadth is technical fragmentation." Inside a Microsoft estate its architecture has fewer trust boundaries than any Google alternative. Its complexity is commercial: licensing tiers and names.
- **For Google, the structural play is to compete where AI resets the stack and to coexist inside the Microsoft estate.** The reset segments are coding, AI-native companies, data and analytics, inference-heavy applications, sovereign and air-gapped AI, and SMB. In E5 accounts, Google wins one workload at a time, not by displacing the suite.

## A. Infrastructure-first vs intelligence-first

### Hypothesis as stated

Microsoft historically built its business around application distribution, per-seat licensing, enterprise identity and the developer toolchain, with Azure as the infrastructure underneath and OpenAI as the intelligence partner. Google can integrate intelligence, silicon, infrastructure, data and applications more directly. Does this give Google a meaningful structural advantage, or does Microsoft's ownership of the application surface (Microsoft 365, Teams, Windows, GitHub, Dynamics) matter more than ownership of the model and silicon? Can Microsoft move from seat-based Copilot pricing to agent and consumption economics without compromising its existing licensing economics?

### Evidence for: Google's integration is a structural advantage

- **Model quality.** Gemini 4 holds LMArena text #1–3, and Gemini 4 Neon scores 62 on the Artificial Analysis (AA) index, tied second. No MAI or Phi model has an AA index score (INDEPENDENT; H for rank order, M for values) [1].
- **Training efficiency on its own silicon.** In MLPerf Training v6.1 (DeepSeek-V3, every result in FP8), Ironwood used about 42% fewer accelerator-minutes than Azure's GB200 submission and about the same as NVIDIA's GB300 system. It is on a par with NVIDIA's current generation and ahead of Azure's GB200 fleet (FACT, H for the times; ESTIMATE, M for the ratios, which MLCommons does not endorse). At list prices the Ironwood run cost about 3.8–3.9x less than Azure's GB200 run; about 2x of that is the list-price gap (ESTIMATE, L) [2][3][4]. Method and table in hypothesis D.
- **Serving cost.** Google says its Gemini serving unit cost fell 78% in 2025 (GOOGLE-CLAIM) [5].
- **Price to the end customer.** Workspace includes Gemini in every Business plan. At list, Workspace Business Standard costs $14 a user-month against $35 for Microsoft 365 Business Standard with Copilot Business ($23.50 on a current bundle offer) (FACT, H) [6][7][8]. Both Business plans are capped at 300 users, and Google publishes no enterprise-edition price, so list prices allow no enterprise comparison [6][9]. Included Gemini is a pricing choice, not technology. Google raised Workspace Business Standard from $12 to $14 (+17%) and Plus from $18 to $22 (+22%) when it added Gemini; Microsoft raised E3 by about 8% and E5 by about 5% on 2026-07-01 [133][7].
- **Microsoft's frontier quality is concentrated on one supplier.** Claude does much of Copilot's frontier work (FACT, H) [10][11], at Anthropic's list price, which is the same on every channel [17]. Buying rather than training frontier models is a deliberate capital-light choice; the exposure is concentration on Anthropic.
- **Microsoft Cloud's gross margin is falling as AI infrastructure grows.** It fell from 68% to 66% and is guided to about 65%. Management attributes the fall to AI infrastructure and the mix shift toward Azure (FACT, H) [13]. Operating margin is not yet falling: in FY27 Q1 company operating income grew 21% against revenue growth of 19%, so operating margin rose from 48.9% to 49.7% (FACT, H; the margins are our arithmetic) [13][151]. Stifel expects Microsoft Cloud gross margin of about 63% (INDEPENDENT, M) [14].
- **Breadth of reach.** Morning Consult finds Gemini used at 55% of all US businesses, against 45% for Copilot (INDEPENDENT, M) [15]. Both figures measure presence, not paid adoption, and both likely include free use (the Gemini app and Copilot Chat).

### Evidence against: the application surface matters more

- **Large-enterprise usage.** At US firms with 5,000+ staff, Copilot is used at 73%, Gemini at 47%, ChatGPT at 44% and Claude at 20%. As across all businesses, the figures measure presence and likely include free use (INDEPENDENT, M) [15].
- **Buyer intent.** Morgan Stanley's CIO survey calls Microsoft the "clearest public beneficiary" of incremental GenAI spend. 62% of CIOs expect higher Azure spend and 65% higher Microsoft 365 spend. Google ranks behind the labs, Amazon and Salesforce (INDEPENDENT, M) [16].
- **Microsoft can buy the intelligence that competes with Gemini.** Claude Opus 5.5 and GPT-6 Sol run inside Word, Excel and PowerPoint (FACT, H) [10]. Claude lists at the same price on every channel (FACT, H) [17]. Against an aggregator, model quality is not a Google-only asset. Copilot's router, Microsoft-Decision-1.1, is built on Google's open Gemma 4 (FACT, H) [12]. That earns Google nothing; it shows Microsoft uses open weights, Google's included, to commoditize the model layer.
- **Integration has not yet shown up in model-vendor share.** Menlo puts Google at 9% of enterprise LLM API spend, down from 21%, against Anthropic at 55% and OpenAI at 31% (INDEPENDENT, M; Menlo is an Anthropic investor; fieldwork ran before Gemini 4) [18].
- **Microsoft's revenue is accelerating.** Azure grew 48% in constant currency to $33.2B, beat its guide four quarters running, and is guided to 49–50% (FACT, H) [13]. Copilot daily users rose 50% quarter on quarter and customers with more than 50,000 seats more than 8x (MSFT-CLAIM) [13].
- **Google is a guest in Microsoft shops.** Its identity story there is federation to Entra. Its Microsoft 365 data store went GA on 2026-11-19. We found no Outlook, Office or Teams add-in (FACT, H) [19][20].

### Can Microsoft move from seats to agent and consumption economics?

The price history shows Microsoft layering a meter on top of the seat, not replacing the seat.

| Date | Change | Effect on seat economics | Source |
|---|---|---|---|
| 2023-11 | Microsoft 365 Copilot at $30 per user-month | New seat add-on | [8] |
| 2025 | Copilot Chat free with Microsoft 365; agents pay as you go | Basic AI included to protect the seat | [21] |
| 2026-04-15 | Unlicensed Copilot Chat users lose in-app Copilot in Office | Pushes users toward the paid seat | [22] |
| 2026-05-01 | E7 at $99 (E5, Copilot, Entra Suite and Agent 365); Agent 365 at $15 | A larger seat: +65% over E5 | [23] |
| 2026-06-01 | GitHub moves to usage-based AI credits and adds a $100 Max plan | Consumption on developer seats | [24][25] |
| 2026-07-01 | E3 $36 to $39, E5 $57 to $60, F3 $8 to $10 and others | Suite repricing funds included AI | [7] |
| 2026-07 to 2026-09 | Copilot Credits at $0.01; advanced AI moves to credits; "everyday AI" stays in the license | A meter on top of the seat | [21][26] |
| 2026-11 (Ignite) | Autopilot agent accounts at $1 per agent-month plus consumption (Frontier); AI Flex Plan across Copilot, Foundry, GitHub AI and Security Copilot; credits reportedly on by default for Copilot Business through CSP from 2026-12-01, with a 4,000-credit cap (FACT, M; [INPUT: whether the cap is per tenant or per user]) | An agent unit, priced as an add-on | [26][27] |

Three design choices protect the licensing economics:

1. **The meter applies only above the seat.** "Everyday AI, including Auto and model selection, is included with the user subscription license (USL), subject to applicable limits." A licensed user working in the standard harness consumes no credits (FACT, H) [26][28]. The seat keeps its value.
2. **Agents hang off humans.** An Autopilot agent has a named human manager. Agent 365 is priced per user, not per agent (FACT, H) [29][23]. The number of agents scales with the human base.
3. **The base was repriced first.** The suite increases from 2026-07-01 were tied to "Copilot Chat enhancements" and security (FACT, H) [7]. Each $1 per user-month across about 500M commercial seats is about $6B a year at list (ESTIMATE, L; method in document 11).

Four risks remain:

1. **Margin.** Microsoft Cloud gross margin has fallen two points in a year and is guided lower. Management attributes this to AI infrastructure and the mix shift toward Azure, and company operating margin is still rising (FACT, H) [13]. Frontier Claude work is bought from Anthropic at about list, and credits pass part of that cost through (HYPOTHESIS, M).
2. **Budget friction.** GitHub's switch to metered billing drew reports of bills rising up to 100x (INDEPENDENT, M) [30]. Reworked warned that usage charges "could strain budgets" (INDEPENDENT, M) [31].
3. **A new buyer.** Hood: "Typically, IT funds this… as agents take on higher-value work, consumption opens up business-funded demand" (MSFT-CLAIM, H) [13]. Business buyers outside IT are also the buyers most likely to choose ChatGPT or Claude directly (HYPOTHESIS, M).
4. **Substitution.** When an agent does a person's work, Microsoft loses a $60–99 seat and gains $1 plus consumption. Hypothesis B models this.

**Answer.** Yes in the near term (12–24 months), with M confidence. The evidence shows ARPU growth (Microsoft 365 commercial cloud +17%, "led by… M365 Copilot, E5, and E7"), paid seats still growing (about +6%) and credit adoption broadening (customers consuming credits up more than 75% quarter on quarter) (FACT, H) [13]. It is not yet shown for the long term. The design holds only while the human seat remains the unit of entitlement. The AI infrastructure behind it is already lowering Microsoft Cloud's gross margin, though not yet company operating margin. Microsoft has also stopped disclosing the metric that would show whether the seat layer is still growing: paid Copilot seats [32].

### Analysis

- **The two companies own different layers.** Google's integration advantage is technological. It shows up in training efficiency and model quality, and helps Google sustain a lower list price, which is a pricing choice. Microsoft's advantage is distribution and control. It shows up in large-enterprise usage, CIO intent and the ability to reprice an installed base.
- **In large-enterprise knowledge work, the application surface decides.** IT usually makes the purchase against an existing enterprise agreement. Microsoft can rent frontier intelligence of equal quality and put it where the work already happens (HYPOTHESIS, M).
- **Integration matters more where the cost of intelligence decides the purchase.** That means AI-native companies, labs, inference-heavy applications and price-sensitive SMBs (HYPOTHESIS, M). Hypothesis F maps these segments.
- **Microsoft is narrowing the integration gap from both ends.** Royalty-free GPT and cheap MAI models lower its intelligence cost. Maia 300 (2027) targets its serving cost (MSFT-CLAIM) [33]. Google's integration lead is an advantage Microsoft is working to reduce, not one it ignores.

### Verdict

**Partly supported (M).** Google's integration is a demonstrated advantage in training efficiency and model quality; its lower list price is a pricing choice that Microsoft could match. In large-enterprise knowledge work, Microsoft's ownership of the application surface matters more today. Durability: Microsoft's surface advantage is Durable. Google's model-quality lead is Transient to Medium, because leads rotate and Microsoft rents Claude and GPT. Google's training-efficiency lead over Azure is also Transient to Medium: it holds while Azure's largest fleet is GB200, Ironwood is at parity with NVIDIA's GB300, and a durable lead depends on TPU 8t.

On the second question: Microsoft can move to seat-plus-consumption without compromising its licensing economics for now (Supported, M). The AI infrastructure behind it lowers Microsoft Cloud's gross margin; company operating margin is still rising. There is no evidence yet for the case where agents replace users.

### What it means for Google

- Do not compete for the Copilot front end in E5 accounts on model quality alone. Microsoft can match model quality by renting it.
- Option: lead with list price and contractual price protection, with no meter on everyday AI, where the buyer is price-sensitive (SMB, mid-market, frontline). The contrast is credible only once Google publishes enterprise edition prices and overage rates and ships GA spend caps. Gap response: Improve distribution. Trade-off: it limits Google's own ability to meter agent work, moves usage risk onto Google, and needs the price and lifecycle discipline of re:Invent P0-2.
- Option: compare on cost per completed task, not cost per token, in AI-native and inference-heavy accounts, once that cost is measured. Gap response: Build. Trade-off: measured cost per task may not favor Google (Google's Claude endpoint was the dearest per task on every AA setting; the cause is unexplained), so Google should publish only results that have been reproduced. This is re:Invent P0-4 and P0-6.
- [INPUT: win and loss rates against Microsoft 365 Copilot by segment and seat count.]

### What would change the verdict

- **Toward "Supported" for Google:** a measured productivity or cost-per-task result in which Gemini, Workspace or Agent Platform beats Copilot on the same work; Copilot paid-seat growth stalling while Gemini Enterprise seats grow.
- **Toward "Not supported":** Microsoft resuming seat disclosure with strong growth; Morning Consult's large-enterprise gap widening in 2027; credit revenue disclosed at a material share of Microsoft 365 revenue.

## B. The economics of abstraction

### Hypothesis as stated

As agents abstract away databases, infrastructure, applications and workflows, who captures the economic value? Does an agent-first architecture reduce the importance of traditional cloud primitives? Would Microsoft benefit, because it owns the applications and identity that agents act on, or does it risk losing seat revenue and the customer relationship as agents replace human users of its applications? Model both outcomes.

### Evidence for outcome (i): Microsoft benefits from abstraction

- **It owns what agents act on.** Work IQ grounds agents in the Microsoft 365 work graph, and Microsoft IQ adds 350+ connectors and is GA (FACT, H) [35].
- **It owns agent identity and governance.** Entra Agent ID; Agent 365 (GA since 2026-05-01 at $15 for Microsoft-estate agents); more than 50M registered agents claimed (MSFT-CLAIM, M) [23][36]. At Ignite, Microsoft previewed Agent 365 discovery of agents running on AWS and Google Cloud [29].
- **Agents add consumption on top of seats.** Customers consuming credits rose more than 75% quarter on quarter. Nadella describes the model as "per-seat-plus-consumption" (FACT; MSFT-CLAIM) [13][37].
- **The runtime for local agents is Windows.** MXC containers on Windows are the default for OpenAI Codex and are used by Anthropic and Meta (MSFT-CLAIM) [38]. Windows 365 for Agents can be paid for with credits [27].
- **Microsoft's cost of GPT intelligence is compute only.** It holds royalty-free IP rights to 2032 and has paid OpenAI no revenue share since 2026-04-27 (FACT, H) [39][40].

### Evidence for outcome (ii): agents replace users and labs take the relationship

- **Several assistants are the norm.** Only 27% of US firms with 5,000+ staff have a single primary AI platform, and 36% expect to replace one within 12 months (INDEPENDENT, M) [15].
- **Users go around Copilot.** At Amgen, staff with 20,000 Copilot seats gravitated to ChatGPT (INDEPENDENT; anecdote) [41]. Melius argued that Cowork could force Microsoft to "give Copilot away" (INDEPENDENT, M) [42].
- **Labs already own the coding front end.** Claude Code is used by 65.5% of AI-tool users against GitHub Copilot's 58.7% (INDEPENDENT, H) [43]. Microsoft hosts Codex and Claude Code in GitHub Agent HQ [44].
- **Microsoft's own flagship agent was built with a lab.** Copilot Cowork "worked closely with Anthropic" (MSFT-CLAIM, H) [11].
- **Microsoft is opening its context to rival assistants.** Business plugins work in ChatGPT and Claude (Frontier; GA claimed, unconfirmed), and Fabric IQ connectors for both are in preview [35][27].
- **Seats are the unit at risk.** Agent 365 is priced per human user, and an Autopilot agent account costs $1 a month (FACT, H) [23][26].

### Model: an illustrative $100 of knowledge-work AI spend

ESTIMATE. The structure is medium confidence; the numbers are low confidence. Every assumption is stated so it can be challenged.

**Step 1. What the bill is made of.** We price, per month at list, a 1,000-person enterprise on E5 that has adopted agents:

- Copilot seats: 1,000 × $30 = $30,000 [8].
- Agent governance and identity: the E7 uplift beyond Copilot, $9 per user ($99 for E7 − $60 for E5 − $30 for Copilot), so $9,000 [23].
- Copilot Credits for advanced work: about $26,000, the midpoint of document 11's moderate ($7,920) and heavy ($45,100) credit scenarios (ESTIMATE, L).
- Line-of-business agents on Foundry: four agents × 10,000 tasks a month × about $0.25 of tokens per task, plus about $1,000 of runtime, search and gateway, so about $11,000. The token figure assumes the router sends most steps to cheaper models; a task dominated by Claude Sonnet costs nearer $0.70 (HYPOTHESIS, L) [45][17].
- **Total: about $76,000 a month.** Normalized to $100: seats $40, credits $34, Foundry $14, governance $12.

**Step 2. Who pays whom.**

- GPT models cost Microsoft compute only: royalty-free IP rights to 2032 and no revenue share paid to OpenAI since April 2026 (FACT, H) [39][40].
- Claude costs Microsoft about Anthropic's list price, which is the same on every channel (FACT, H for list parity; HYPOTHESIS, L that Microsoft pays near list inside Copilot) [17].
- Model tokens are about 15–30% of seat revenue, 40–60% of credit revenue and about 85% of Foundry agent spend (HYPOTHESIS, L; the Foundry share follows the re:Invent task model).
- Claude carries 30–50% of the frontier tokens in Microsoft's products (HYPOTHESIS, L). Microsoft does not disclose the split.
- Neoclouds supply 10–20% of Microsoft's AI compute (HYPOTHESIS, L). Microsoft's disclosed neocloud commitments are up to about $70.9B over several years, against about $170B of capex in calendar 2026 alone [46][47][13]. That capex excludes $329.1B of leases signed but not yet commenced (FACT, H) [34].
- A lab selling directly spends 25–45% of its revenue on compute, the range used in the re:Invent model (HYPOTHESIS, M).
- OpenAI pays Microsoft a revenue share through 2030, reported as 20% and subject to an undisclosed cap. We use 10–20% to allow for the cap (FACT for the terms; INDEPENDENT, M for the 20%) [39][48].
- Azure's share of OpenAI's compute is 25–40% and of Anthropic's 10–20% (HYPOTHESIS, L). OpenAI also has commitments with Oracle, AWS, CoreWeave, AMD, Broadcom and NVIDIA, about $1.15T in total in one estimate. Anthropic's commitments are with AWS, Google and Microsoft [49][50][51].

**Step 3. The seat-erosion arithmetic.**

- When an agent replaces a person, Microsoft loses that person's seat: $99 a month on E7, or $90 on E5 plus Copilot (FACT for list prices) [23].
- An Autopilot agent account earns $1 a month plus consumption (FACT, H) [26]. Break-even consumption is $89–98 a month, about 8,900–9,800 credits per agent-month. On stage, Althoff's two-hour build used about 10,000 credits (MSFT-CLAIM, M) [36]. An always-on agent must therefore do roughly one such job a month just to replace the lost seat (ESTIMATE, M for the arithmetic).
- Agent 365 is priced per user, so governance revenue falls as seats fall (FACT for the price; HYPOTHESIS for the effect).

**Outcome (i): Microsoft owns the relationship, and agents add consumption on top of seats.**

| Component | Spend | Microsoft captures | Labs capture | Google | Others |
|---|---|---|---|---|---|
| Copilot seats | $40 | $32–38 | $2–6 (Anthropic, for Claude inside included features) | Not visible | $0–2 (neocloud compute) |
| Copilot Credits | $34 | $21–29 | $4–10 (Anthropic) | Not visible | $1–3 (neocloud compute) |
| Foundry line-of-business agents | $14 | $6–10 | $4–6 (Anthropic, billed through Azure Marketplace) | Not visible | $1–2 (neocloud compute) |
| Agent governance and identity | $12 | $12 | — | — | — |
| **Total** | **$100** | **$71–89; central about $81** | **$10–22; central about $15** | **$0 visible** | **$2–7; central about $3** |

The central case uses tokens at 22.5% of seat revenue and 50% of credit revenue, Claude at 40% of frontier tokens, and neoclouds at 15% of Microsoft's compute. OpenAI captures nothing directly in this outcome, because Microsoft holds royalty-free rights to its models. Part of Anthropic's share returns to clouds as compute, including Azure under Anthropic's $30B commitment. Microsoft has not disclosed where Claude for Copilot is served, so that flow, which could include Google's TPUs, is not modeled.

**Outcome (ii): agents replace users, and labs or rival assistants own the relationship.**

The $100 now goes to:

- rival assistant and agent subscriptions from ChatGPT, Claude and Gemini ($50);
- lab API consumption for custom agents ($30);
- access to Microsoft 365 context through business plugins, Work IQ APIs or connectors ($8);
- agent governance and identity ($7);
- other tools ($5).

We split the $80 of assistant and API spend by Menlo's enterprise LLM API spend shares, normalized to about 58% Anthropic, 33% OpenAI and 9.5% Google: about $46, $26 and $8 (INDEPENDENT, M; Menlo is an Anthropic investor, and its fieldwork ran before Gemini 4) [18]. Spend is the scarce signal; a presence-weighted split from Morning Consult's usage figures is shown as a sensitivity below [15].

| Component | Spend | Microsoft captures | OpenAI and Anthropic capture | Google | Others |
|---|---|---|---|---|---|
| OpenAI assistant and API | $26 | $2–5 Azure compute plus $3–5 revenue share | $9–17 | — | $4–9 (Oracle, AWS, CoreWeave and others) |
| Anthropic assistant and API | $46 | $1–4 Azure compute | $25–35 | $3–10 (TPU compute) | $3–12 (AWS) |
| Gemini assistant and API | $8 | — | — | $8 | — |
| Microsoft 365 context | $8 | $0–8 (Work IQ APIs and plugins, if rivals use them) | — | — | $0–8 (if rivals use their own connectors) |
| Agent governance and identity | $7 | $5–7 | — | — | $0–2 |
| Other tools | $5 | — | — | — | $5 |
| **Total** | **$100** | **$10–29; central about $20** | **$34–51; central about $43** | **$11–18; central about $14** | **$12–36; central about $22** |

The central case uses lab compute at 35% of revenue; a 33% Azure share of OpenAI's compute; Azure at 15%, Google at 40% and AWS at 45% of Anthropic's compute (ranges 10–20%, 30–50% and 30–60%); a 15% revenue share; and $5 of context and $6 of governance revenue retained by Microsoft. Google's central $14 is about $8 of Gemini spend plus about $6 of TPU compute sold to Anthropic.

**Sensitivity: a presence-weighted split.** The first draft of this model split the $80 40% OpenAI, 35% Anthropic and 25% Google, a blend of Morning Consult's usage figures and Menlo's spend shares (HYPOTHESIS, L). On the same compute assumptions, Microsoft captures about $21, Google about $24 (Gemini $20 plus about $4 of TPU compute), the labs about $34 and others about $21. Microsoft's take barely moves between the two splits. Google's take depends on whether Gemini wins spend, not presence.

**Variant (iii): Gemini as the assistant over the Microsoft estate.**

- Gemini Enterprise reads Microsoft 365 through its data store (GA 2026-11-19) and federates identity to Entra [20][19].
- At Microsoft's price structure, Google could capture up to about $80 of the $100. That is a ceiling: it assumes Gemini takes all assistant and API spend in the account, and it is gross of Anthropic's share where buyers pick Claude, which is selectable in Gemini Enterprise [20]. Only 27% of large US firms have a single primary AI platform [15].
- At Google's own list prices the capture is smaller. In the 1,000-person example, Gemini Enterprise Standard seats cost $30,000 a month, agent consumption about $11,000 and overage $0–15,000 [9]. Less Claude's share at this model's 40% of frontier tokens, Google keeps about $35,000–47,000 a month, or about $45–60 per $100 of the original bill (ESTIMATE, L).
- Microsoft keeps $0–15 per $100 of the AI spend. That comes from governance, if the customer registers Gemini agents in Agent 365, and from context, if Google calls Work IQ rather than its own connectors.
- This is the outcome in which Microsoft's offset on AI spend is smallest. It holds no Google equity and receives no Google revenue share. It keeps the suite seat (about $60,000 a month in the example), Entra and, if Google registers its agents in Agent 365 as document 09 MS-D2 recommends, governance revenue.
- It is reachable only where Gemini wins the assistant choice. Morning Consult suggests that is most plausible in mid-size firms (Gemini 74% against Copilot 82% at 1,000–4,999 staff) and harder in large ones [15].

**At the account level.** The $100 split is a share of AI spend. It leaves out the suite seats Microsoft keeps. In the 1,000-person example, with E5 at $60 a seat and the $76,000 AI bill:

| Outcome | Microsoft's monthly revenue from the account | Change against (i) |
|---|---|---|
| (i) Microsoft owns the relationship | $60,000 of suite plus about 81% of $76,000: about $121,600 | — |
| (ii) Labs or rival assistants own the relationship; seats kept | $60,000 plus about 20% of $76,000: about $75,400 | About −38% |
| (ii) with 100 E5 seats replaced by agents | About $69,400 | About −43% |
| (iii) Gemini over the Microsoft estate | $60,000 plus $0–11,400: $60,000–71,400 | About −41% to −51% |

Counting the suite, Microsoft's revenue from the account falls by about 40–50%, not by three-quarters (ESTIMATE, L). The same test applies to Google: Workspace and Gemini Enterprise are per-seat products, and agents that replace people remove Google seats too (Google's path dependency 8).

**What the model shows.**

- **Microsoft's share of AI spend falls from about $81 to about $20 per $100** when the relationship moves to labs or rival assistants, a drop of about three-quarters. Its revenue from the account, counting the suite, falls by about 40–50%. AWS's take in the re:Invent model fell from about $50 to about $20 on a different bill, so the two are not like for like.
- **Microsoft's hedge is asymmetric.** Each dollar of OpenAI spend returns about 27 cents to Microsoft, through Azure compute and the revenue share. Each dollar of Anthropic spend returns about 5 cents. Gemini spend returns nothing in knowledge work. In coding, Gemini use inside GitHub Copilot earns Microsoft seat and credit revenue [148].
- **Seat erosion matters as much as share of AI spend.** In the 1,000-person example, Microsoft's AI capture in outcome (ii) is about $15,400 a month (about 20% of $76,000). Losing 100 seats to agents costs $6,000 a month at E5 prices and $9,900 at E7, about 40% to two-thirds of that (ESTIMATE, L).
- **Traditional cloud primitives are a small share of a knowledge-work AI bill in either outcome.** What decides the split is who holds the contract, the identity and the context.
- **Google gains materially only where Gemini wins the assistant:** in variant (iii), and in Gemini's share of outcome (ii), about $14 per $100 on spend shares (about $24 on presence). About $6 of the $14 is TPU compute sold to Anthropic. In outcome (i), Google captures nothing it can see.

### Signals that show which outcome is happening

| Signal | Points to | Current reading | Source |
|---|---|---|---|
| Paid Copilot seat disclosure | (i), if resumed with growth | More than 30M in July 2026; withheld in October | [32] |
| Microsoft 365 paid commercial seats | (ii), if growth turns negative | About +6% year on year | [13] |
| Microsoft 365 commercial cloud revenue | (i) | +17% (18% in constant currency); ARPU led by Copilot, E5 and E7 | [13] |
| Customers consuming Copilot Credits | (i) | Up more than 75% quarter on quarter | [13] |
| Large firms with a single primary AI platform | (ii), when low | 27%; 36% expect to replace one within 12 months | [15] |
| Staff using rival assistants inside Copilot customers | (ii) | One anecdote (Amgen) | [41] |
| ChatGPT and Claude plugins built on Microsoft IQ | Hybrid: Microsoft keeps context revenue | GA claimed, unconfirmed | [35][27] |
| Autopilot GA with a published price | (i) | Frontier only; final price not published | [29] |
| Revenue from OpenAI per quarter | Value of the hedge in (ii) | $10.0B in the September 2026 quarter | [52] |
| Microsoft Cloud gross margin | Cost of the AI infrastructure behind (i) | 66%, guided to about 65%; company operating margin still rising | [13] |
| Lab-direct and Gemini enterprise seats in Microsoft accounts | (ii) or (iii) | Not in our research | [INPUT: Gemini Enterprise and competitor seat data in Microsoft 365 accounts] |

### Opening business plugins to ChatGPT and Claude: hedge or concession?

**A hedge, with a concession inside it (HYPOTHESIS, M).**

- **Why it is a hedge.**
  - It monetizes Microsoft 365 context whichever assistant the user prefers. Work IQ API calls consume Copilot Credits, which pool at tenant level [26].
  - It keeps Entra, Purview and Agent 365 as the control layer for rival assistants' access to enterprise data [35][23].
  - It turns a likely regulatory demand into a product before regulators require it. The CMA's proposed strategic-market-status designation of Microsoft's business-software ecosystem has a final decision due 2027-02-13 (FACT for the timeline; HYPOTHESIS that it motivates the timing) [53].
  - It names exactly the two labs in which Microsoft holds financial stakes (FACT for the names) [35]. In outcome (ii), the assistants it helps are the ones that pay it back.
- **Why it contains a concession.** It accepts that the Copilot front end may not be where every user works. Microsoft is pricing for a world in which part of the relationship moves to ChatGPT and Claude.
- **Why it is not yet in force.** Business plugins are Frontier-only. The ChatGPT and Claude plugins are "GA claimed, unconfirmed". The Fabric IQ connectors are in preview [35][27].
- **What it means for Gemini.** Gemini is not named. Google reaches Microsoft 365 data through its own connectors and data store [20]. If Microsoft later meters third-party access to Work IQ, Google's connector path becomes either a cost or a policy dispute (HYPOTHESIS, L).

### Analysis

The evidence points to a split by user type and workload, not one outcome.

- **Large-enterprise knowledge work on E5 leans to outcome (i) in the near term.** Seats are growing, ARPU is rising and agent governance sits in Entra.
- **Coding has already moved toward outcome (ii).** The labs own the most-used agents. Microsoft keeps the repository and the bill through GitHub.
- **Firms that use several assistants are a hybrid.** Copilot stays the default inside Office, while ChatGPT, Claude and Gemini serve other users and tasks. Microsoft's plugins and Agent 365 are built to collect context and governance revenue from this hybrid.

### Verdict

**Partly supported (M) for both outcomes.** Outcome (i) is what the evidence shows today in large enterprises. Outcome (ii) is under way in coding and in firms that use several assistants. Abstraction does reduce the share of traditional cloud primitives in a knowledge-work bill (Supported, M). Durability: Medium. Contract ownership and seat counts in 2027–2028 will decide it.

### What it means for Google

- Google gains most in variant (iii), Gemini as the assistant over the Microsoft estate. That requires coexistence features, not migration. Option: MS-1 (Microsoft 365 estate coexistence). Gap response: Build. Trade-off: engineering effort spent on a rival's estate, and it legitimizes an architecture centered on Microsoft.
- Option: price Gemini Enterprise agents per completed task or as a flat agent fee, as the counter to Microsoft's credit meter. Gap response: Build. Trade-off: Google carries the consumption risk when agents run long.
- Google's TPU supply to Anthropic may earn it some compute revenue from Claude features inside Microsoft products. That is not a substitute for Gemini winning the assistant. See Google's path dependency 4.
- [INPUT: the share of Gemini Enterprise seats sold into Microsoft 365 tenants, and their retention.]

### What would change the verdict

- **Toward outcome (i):** Microsoft discloses credit revenue growing faster than seats; Autopilot reaches GA with broad adoption; Morning Consult's single-platform share rises.
- **Toward outcome (ii):** Microsoft 365 paid seat growth turns negative; ChatGPT or Claude enterprise seats are disclosed inside large Microsoft accounts; Microsoft cuts credit prices or caps consumption.

## C. Foundation-model dependency

### Hypothesis as stated

Can Microsoft capture durable differentiated value if the most strategically important intelligence layer is controlled by an external partner? Assess bargaining power, customer ownership, distribution, inference economics, roadmap control and differentiation. Is Microsoft's multi-model strategy a competitive advantage over Google's vertically integrated strategy? Do not assume that external model dependency is inherently a disadvantage.

### Evidence by dimension

| Dimension | OpenAI | Anthropic | MAI and open weights |
|---|---|---|---|
| Bargaining power | Shifted toward OpenAI: exclusivity ended on 2026-04-27; Microsoft's right of first refusal on compute was removed in October 2025; OpenAI Frontier is distributed through AWS. Microsoft keeps about 24% equity, IP rights to 2032 and a revenue share to 2030 (FACT, H) [39][54][55][52] | Anthropic is on all three clouds and priced its IPO on 2026-11-18. Microsoft's leverage is a $30B compute commitment and up to $5B of equity (FACT, H) [50][56] | MAI is Microsoft's alternative supplier. Its leverage depends on quality, which no independent index has scored [1] |
| Customer ownership | ChatGPT competes for the same knowledge workers; it is used at 44% of large US firms (INDEPENDENT, M) [15] | Claude Enterprise and Claude Code sell direct; Claude is used at 20% of large US firms [15] | Microsoft owns the customer. MAI is sold inside Microsoft's products and through OpenRouter, Fireworks and Baseten [57] |
| Distribution | Codex is the default agent in Windows MXC and runs in GitHub Agent HQ [38][44] | Claude is in Word, Excel, PowerPoint, Cowork and Copilot Studio. On Foundry it is offered only in Global Standard and the US Data Zone, excluding Enterprise accounts in South Korea and CSP subscriptions (FACT, H) [10][17] | MAI Code Flash reached 3M GitHub Copilot users in a month; MAI Cyber runs more than 40% of MDASH scans (MSFT-CLAIM, M) [58] |
| Inference economics | Royalty-free to Microsoft, with no revenue share paid since April 2026 (FACT, H) [39]. AA: GPT-6 Luna on Azure cost $0.16 per task against $0.15 direct, took 14.6 against 8.8 minutes, and had a 524K against a 1M context (INDEPENDENT, M) [59] | Microsoft pays about list, and Claude costs the same on every channel (FACT, H) [17]. AA: Opus 5.5 on Azure cost $11.43 per task against $10.04 direct, with 1.6% errors; Sonnet 5.5 on Azure had a 6.2% error rate (INDEPENDENT, M) [60][61] | At list, MAI Code 2 costs about 10% of Opus 5.5 per task (INDEPENDENT, M) [62]. Decision-1.1 starts at $0.042 per 1M input tokens [12] |
| Roadmap control | None: products "ship first on Azure" unless Microsoft "cannot and chooses not to" (FACT, H) [39] | None | Full, but MAI Code 2 is "not tuned for long-horizon agentic work" (MSFT-CLAIM) [58], and Decision-1.1 depends on Google's Gemma 4 [12] |
| Differentiation | Low: GPT is available on other clouds | None: Claude is on every major cloud at the same price | Narrow: image generation is the one corroborated strength (MAI-Image-2.6 launched at #2 on Arena and is now #7) [63] |

### Does multi-model beat vertical integration, and for whom?

| Buyer | Better served by | Why | Evidence |
|---|---|---|---|
| Wants GPT and Claude under one contract | Microsoft (or AWS) | Agent Platform carries Claude but not OpenAI's proprietary models | [64][17] |
| Hedging against rotation in model leadership | Microsoft | Router and Auto across 50 models; Copilot model choice; the AA top 10 is split across three labs | [45][1] |
| Optimizing cost per task on high-volume inference | Google, where Gemini is good enough | Own silicon and own model; demonstrated training efficiency; Microsoft pays list for Claude | [2][17] |
| Needs AI air-gapped on its own premises | Google | Air-gapped Gemini on Google Distributed Cloud is GA (IL6); which Gemini generation it runs was not confirmed. Microsoft runs GPT-5.2 in Azure Government Secret and Top Secret, which are Microsoft-operated clouds, not customer premises (FACT, M) | [65] |
| Needs in-country processing in APAC | Mixed | Microsoft has the only pay-as-you-go in-country frontier model (gpt-5.6-sol in Australia East) and an APAC Data Zone. Google processes Gemini Enterprise in-country in Japan, India and Singapore, and serves Flash-class models and Gemini 4 Argon (Singapore, Provisioned Throughput only) in-country. Neither offers its newest frontier model in-country in APAC. Claude on Foundry is limited to Global and the US Data Zone; Vertex commits Claude processing in Singapore | [66][68][150][17] |
| Wants one accountable vendor for model and platform | Google | One vendor owns the model, serving and support | HYPOTHESIS, M |
| Lives inside Microsoft 365 and buys through the enterprise agreement | Microsoft | Models arrive inside the seat without a separate purchase | [10][13] |

### Anthropic as a shared dependency

Anthropic depends on all three clouds, and all three depend on Anthropic (FACT, H) [50][51][67].

- **For Microsoft,** Claude powers much of the frontier work in Copilot. Microsoft cannot differentiate on it, and Claude's availability on Foundry is narrower than on Vertex, which commits Claude processing in Singapore [17][68].
- **For Google,** Anthropic is a large TPU customer: up to 1M TPUs plus about 3.5 GW through Broadcom from 2027. Broadcom's 8-K says the latter is "dependent on Anthropic's continued commercial success" (FACT, H) [51][67]. Up to about 55% of Google Cloud's backlog may be linked to Anthropic (ESTIMATE, L, upper bound; method in the re:Invent study).
- **The consequence is symmetric.** Claude's success raises both clouds' revenue and both companies' dependence. It is not a Google asset against Microsoft. Claude features inside Copilot may even run partly on Google's TPUs; Microsoft has not disclosed where they are served.

### Analysis

- **Microsoft's model strategy is a portfolio with four roles:**
  - OpenAI is a financial position;
  - Anthropic is the frontier-quality supplier for knowledge work;
  - MAI is a source of lower cost and of bargaining power;
  - open weights (Gemma) provide routing.
- **Durable differentiated value does not come from the models.** It comes from packaging (the model inside the document), context (Work IQ), identity and the contract. Nadella says as much: "a lot of the margin structure for us will be in those other things" (MSFT-CLAIM, H) [69].
- **The dependency is not uniformly bad.** Royalty-free GPT is cheaper to serve than any model Microsoft could train itself today. Multi-model choice is a selling point that Google cannot fully match without OpenAI.
- **Where the dependency costs Microsoft:**
  - inference margin on Claude, which it buys at about list;
  - roadmap control, since Copilot Cowork depends on what Anthropic builds;
  - hosting quality: AA measured Azure serving GPT-6 Luna slower than OpenAI direct, and Claude Sonnet with the highest error rate of the hosts measured (INDEPENDENT, M) [59][61];
  - sovereignty: no GPT-6.x model is deployable in-country in APAC (gpt-5.6-sol is, in Australia East), and Claude on Foundry is narrower than on Vertex [66][17][68]. The same test finds no Gemini 4 Neon, Carbon or Hydrogen model in-country in APAC; the only Gemini 4 model there is Argon in Singapore, which is being retired on the Gemini API [68][71].
- **The same tests applied to Google.** Vertical integration gives Google roadmap control and serving economics. But Gemini 4 Neon is GA only for "verified enterprise customers in select regions". Gemini 3.x Pro stayed in preview for about 11 months. Gemini 4 has no tuning on Agent Platform. Gemini 4 Argon was deprecated on the Gemini API about 10 weeks after launch (FACT, H) [70][71]. Integration does not guarantee enterprise readiness. This is the subject of re:Invent P0-3.

### Verdict

**Partly supported (M).** Microsoft can capture durable value without owning the frontier model. It does so through packaging, context, identity, the contract and its financial position in OpenAI. It cannot capture model-level differentiation or the full inference margin, and it depends on Anthropic for frontier quality in knowledge work.

**Supported (M)** that multi-model is an advantage over vertical integration for buyers who want several labs under one contract.

Durability: Medium. It depends on Anthropic and OpenAI staying at the frontier, and on MAI's progress.

### What it means for Google

- Gemini's quality lead is a weapon against MAI, not against the Claude and GPT models inside Copilot. Against Microsoft, Google's model argument has to be cost, latency under contract, availability and enterprise readiness, not benchmark rank.
- Option: make Gemini's enterprise readiness match its benchmark rank, with GA in all regions, tuning and lifecycle terms. This is re:Invent P0-3, at its existing priority.
- Option: keep Claude broadly available on Agent Platform, including regions where Foundry does not offer it. Gap response: Partner. Trade-off: it strengthens a rival model on Google's own platform. This is re:Invent D4 (Anthropic posture).
- Option: do not chase OpenAI's proprietary models. Gap response: Deliberately concede. Trade-off: buyers who want both GPT and Claude go to Microsoft or AWS.

### What would change the verdict

- **Toward "Not supported" (Microsoft's dependency matters little):** a MAI model entering the AA top 10, or Maia measurably lowering Copilot's serving cost, would turn dependency into optionality.
- **Toward "Supported" (Microsoft cannot capture durable value):** Anthropic or OpenAI restricting Microsoft's access to new models or charging it above list; Copilot features shipping materially later than the labs' own products.

## D. Custom silicon and co-design

### Hypothesis as stated

Compare Google's and Microsoft's ability to co-design models, compilers, silicon, networking and inference systems. Do their architectures and software ecosystems produce measurable differences in cost per successful task, training efficiency, inference throughput, latency, developer accessibility, model portability and capacity scalability? Separate demonstrated advantages from theoretical ones.

### What each company can co-design

| Layer | Google | Microsoft |
|---|---|---|
| Frontier model | Gemini (DeepMind) | None of its own at the frontier on public evidence; GPT under license; MAI below the frontier |
| Compiler and framework | XLA, JAX and Pathways; TorchTPU replaced PyTorch/XLA, whose repository was archived on 2026-11-15 | CUDA (NVIDIA's); Maia SDK in preview by sign-up |
| Training silicon | TPU: Ironwood GA 2026-03-31; TPU 8t announced, GA not verified | NVIDIA GB200 and GB300; AMD MI300X. Maia is for inference and reinforcement learning only |
| Inference silicon | TPU: Ironwood; TPU 8i announced | Maia 200 (internal use only); Maia 300 from 2027; NVIDIA |
| Systems and network | TPU pods with optical circuit switching | Fairwater datacenters, AI WAN, multipath networking for more than 100,000 GPUs, 800 VDC power; microfluidic cooling in the lab |

Sources: [72][73][74][75][33][76][77].

Google's loop is closed: one organization designs the model, compiler, chip and serving system. Microsoft runs two tracks. It trains at the frontier on NVIDIA, and co-designs Maia with MAI for inference; Microsoft claims a 1.4x gain from that co-design (MSFT-CLAIM) [57]. Its deepest co-design is at the system level (datacenter, network and power), where it works with NVIDIA.

### Demonstrated versus theoretical, by dimension

| Dimension | Demonstrated: Google | Demonstrated: Microsoft | Theoretical only | Edge today | Evidence quality |
|---|---|---|---|---|---|
| Cost per successful task | None per task on its own silicon. Google's Claude endpoint was the dearest per task on every AA setting; Claude Sonnet 5.5 (max) cost $14.47 per task on Google's endpoint against $8.91 on Azure, at identical list prices. The cause is unexplained | None on its own silicon. Azure served GPT-6 Luna slower than OpenAI direct; Azure's Sonnet 5.5 (max) error rate was 6.2% | Maia 200 "30% better performance per dollar" (MSFT-CLAIM); Gemini serving cost −78% (GOOGLE-CLAIM) | Insufficient evidence | L–M: five-day windows; token counts vary between runs; no hardware disclosed |
| Training efficiency | MLPerf Training v6.1: Ironwood, 8,192 chips, 1.70 minutes; about 42% fewer accelerator-hours than Azure's GB200 and about the same as NVIDIA's GB300 | MLPerf Training v6.1: 10,240 GB200s, 2.36 minutes, joint-largest scale in the round. Azure's ND GB300 v6 is GA at scale with no public price. MAI-Base-2 at 21% MFU and 89% goodput (MSFT-CLAIM) | Maia does not train frontier models | Google over Azure's GB200; parity with NVIDIA's GB300 | M: one model; different chip counts; all FP8 |
| Inference throughput | No Ironwood MLPerf Inference result. Gemini APIs serve about 32B tokens a minute (GOOGLE-CLAIM) | Azure GB300 led cloud DeepSeek-R1 interactive results by more than 10% (OTHER-CLAIM via NVIDIA). Copilot throughput rose 4x in H1 2026 (MSFT-CLAIM) | Maia 200 "1.7x tokens per watt"; Maia 300 "40% more tokens per MW" (MSFT-CLAIM) | Insufficient evidence | L: vendor claims only |
| Latency | No general latency lead (re:Invent correction). Gemini 4 Argon took 38.1 minutes per task on Vertex against 25.5 on AI Studio. The provisioned-throughput latency SLO names only Gemini 2.5 models | A financially backed latency SLA from December 2026 for Provisioned Managed and Priority deployments, with a 10% credit; per-model targets and GPT-6.2 coverage not published | — | Microsoft on contract structure, narrowly: neither has a verified latency term on its current flagship. Neither leads on measured latency | M for contract coverage; M for measurements |
| Developer accessibility | TPUs are rentable, by about 100 customers (GOOGLE-CLAIM); JAX and TorchTPU, though the PyTorch path changed in November 2026 | CUDA, the default target for most AI code. Maia is not rentable | — | Microsoft for GPU developers; Google is the only one of the two renting custom silicon | M |
| Model portability | GPUs are also offered (A4 B200, A3 Ultra). TPUs run Gemini, Gemma and Claude | The fleet runs any model built for NVIDIA. MAI also runs on third-party hosts | — | At parity for GPU workloads; Microsoft slightly ahead because NVIDIA is the default target | M |
| Capacity scalability | Supply constrained: "Cloud revenue would have been higher if we were able to meet the demand". Ironwood slices above 2,048 chips go through the account team; two zones on the price list | Supply constrained since mid-2025. "Hundreds of thousands" of GB200 and GB300 at Fairwater; the first large GB300 cluster; 88 new datacenters in FY26 | Maia 300 at multi-gigawatt scale from 2027; TPU 8 GA | Neither leads on obtainable capacity (re:Invent correction). Microsoft has the larger demonstrated NVIDIA fleet | M |

Sources: [2][4][3][59][60][61][78][75][33][79][80][5][13][76][81][82][37].

### Training: MLPerf Training v6.1 (DeepSeek-V3 671B, closed division)

| Submission | Chips | Minutes | Accelerator-hours | Cost at on-demand list | Cost at 3-year list |
|---|---|---|---|---|---|
| Google Ironwood (TPU7x) | 8,192 | 1.70 | 232.1 | $2,785 at $12.00 | $1,253 at $5.40 |
| Azure ND GB200 v6 | 10,240 | 2.36 | 402.8 | $10,891 at $27.04 | $4,793 at $11.90 |
| NVIDIA GB300 (reference) | 10,240 | 1.38 | 235.5 | No list price | No list price |

- Method: chips × minutes ÷ 60, then × list price per chip-hour (ESTIMATE; H for the arithmetic; L–M for cost, because no one rents 10,000 accelerators on demand and the chip counts differ) [2][3][4].
- Ironwood used about 42% fewer accelerator-hours than Azure's GB200, and about the same as NVIDIA's GB300 (FACT, H for the times; ESTIMATE, M for the ratios). MLCommons does not endorse cross-vendor ratios [2].
- Every DeepSeek-V3 result used FP8 in linear layers, so precision does not explain the gap. The gap is between hardware generations and submitters' tuning, not between TPU and current NVIDIA silicon. Azure's ND GB300 v6 is GA at scale with no public price.
- About 2x of the 3.8–3.9x cost gap is Azure's GB200 list price against Ironwood's; the rest is the one MLPerf ratio (ESTIMATE, L).
- No Maia result exists in any MLPerf round. No Ironwood MLPerf Inference result exists (FACT, H) [2].
- Google claims 96% scaling efficiency to 4,096 chips (GOOGLE-CLAIM) [83].

### Price per peak FP8 petaflop-hour

| Accelerator and term | List price per chip-hour | $ per peak FP8 PF-hour |
|---|---|---|
| AMD MI300X, 3-year (Azure) | $2.63 | about 1.01 |
| Ironwood, 3-year (Google) | $5.40 | about 1.17 |
| GB200, 3-year (Azure) | $11.90 | about 2.38 |
| Ironwood, on demand (Google) | $12.00 | about 2.60 |
| GB200, on demand (Azure) | $27.04 | about 5.41 |

Method: list price ÷ peak dense FP8 petaflops per chip (ESTIMATE, M). Peak FLOPs are not delivered FLOPs, so this compares list prices, not performance [4][3]. Both companies publish these list prices. Microsoft publishes no price for Maia.

### Analysis

- **Google's co-design advantage is demonstrated in training and in the list price of rentable custom silicon.** The training lead is over Azure's GB200 fleet, not over NVIDIA's GB300, and it narrows as Azure moves to GB300. That matters most to labs, AI-native companies and anyone who trains or serves at scale.
- **Microsoft's chosen advantage is fungibility and scale.** Nadella: "I didn't want to get stuck for four or five years of depreciation on one generation" (MSFT-CLAIM, H) [69]. Microsoft's NVIDIA fleet is real and large, and it put the first large GB300 cluster into service. This is a demonstrated strength, not a fallback.
- **Microsoft has reversed its public stance on vertical integration.** In 2024 it criticized Google's. In October 2026 it announced multi-gigawatt Maia as "the primary inference system for Microsoft products" (INDEPENDENT, M; MSFT-CLAIM) [84][33]. Its record is mixed: Maia 100 stayed internal, and the next generation slipped at least six months [85]. Foundry and GitHub Copilot on Maia "by end of year" is still open [33].
- **Neither side has demonstrated a cost-per-task lead.** The same-model data measure hosting and pricing policy, not silicon, and they cut both ways. Google's Claude endpoint was the dearest per task on every AA setting, and Azure's had the higher error rate; the cause of the cost gap is unexplained. The re:Invent finding stands: differences in Claude cost per task across channels are Insufficient evidence until reproduced.
- **Microsoft's knowledge-work business is less sensitive to silicon than Google's cloud business.** Copilot is priced per seat, and Microsoft absorbs serving cost inside the seat. A 30% serving-cost advantage changes Google's cloud margin more than it changes Microsoft's competitive position in Microsoft 365 (HYPOTHESIS, M).

### Verdict

**Partly supported (M).** Google's co-design produces a demonstrated advantage in training efficiency over Azure's GB200 fleet (parity with NVIDIA's GB300) and in the list price of custom silicon. Microsoft has a demonstrated advantage in NVIDIA fleet scale and GPU breadth. Its lead on contract terms is narrower: the latency SLA is a real step, but its per-model targets and GPT-6.2 coverage are not published, and neither vendor has a verified latency term on its current flagship (FACT, M). Cost per successful task, inference throughput and measured latency are Insufficient evidence for both.

Durability:

- Google's training-efficiency lead over Azure: Transient to Medium. It holds while Azure's largest fleet is GB200; Ironwood is at parity with GB300. A durable lead depends on TPU 8t.
- Microsoft's fleet lead: Medium. It depends on NVIDIA allocation.
- Maia's effect: theoretical until 2027.

### What it means for Google

- Option: publish independent inference results for Ironwood and, at GA, TPU 8i. Gap response: Build. Trade-off: a public result can disappoint, and it invites comparison with NVIDIA systems that Microsoft can deploy faster. This relates to re:Invent P0-5 (TPU 8 GA or a public reset by 2026-12-31), at its existing priority.
- Option: offer a financially backed latency SLA on current Gemini models. Google's provisioned-throughput latency SLO names only Gemini 2.5 models, while Microsoft's latency SLA starts in December 2026; Microsoft's per-model targets and GPT-6.2 coverage are not published (FACT, M) [80]. This is new fix MS-6, which can be delivered within re:Invent P0-1. Trade-off: committed latency needs reserved capacity, which competes with Google's own and Anthropic's demand.
- Do not claim a capacity lead. Both companies say demand exceeds supply.

### What would change the verdict

- An independent cost-per-task study of the same model on TPU and on GPU, with the hardware disclosed.
- Maia appearing in MLPerf or on InferenceX, or a rentable Maia SKU.
- TPU 8 reaching GA with published prices, or slipping further.

## E. Service fragmentation

### Hypothesis as stated

Microsoft's breadth of products and Copilots has historically been a competitive advantage. Does this breadth create unnecessary integration and operational complexity in AI-native environments? Compare equivalent production architectures for Microsoft and Google by counting services, configuration steps, security boundaries, operational dependencies, engineering effort and ongoing maintenance. Do not confuse fewer services with better architecture; consider flexibility, resilience and composability.

### Counting method

| Measure | What we count | Notes |
|---|---|---|
| Services | Products the team must provision or pay for separately | A product with several features counts once |
| Licensing SKUs | Distinct licenses or commitments needed to light up the architecture | Captures the commercial layer, which matters more for Microsoft |
| Configuration steps | Major setup actions: enable, license, connect, grant consent, set policy | Order of magnitude only |
| Security boundaries | Distinct trust domains the data or identity crosses: tenants, subscriptions, projects, vendors | Each cross-vendor link counts as one |
| Operational dependencies | Services whose outage stops the workload | Includes identity and the data source |
| Engineering effort | Person-weeks to production for a competent team | ESTIMATE, L |
| Maintenance | Components with their own release, rename or retirement cycles, plus license renewals | Uses the renames and deprecations in the two ledgers |

This analysis does not depend on 12-workload-architectures.md, which is written separately. All counts are ESTIMATE, L. They compare the shape of the two architectures; they do not cost them.

### Architecture 1: a governed enterprise agent acting on Microsoft 365 and line-of-business data

The agent reads and acts on mail, files and Teams; queries a line-of-business system; uses tools; keeps memory; runs under its own identity; and is observable and governed.

| Function | Microsoft | Google |
|---|---|---|
| User surface | Microsoft Copilot app, Teams, Outlook | Gemini Enterprise web app; Gemini in Chrome for Workspace users (availability without Workspace not verified); Outlook actions GA; no Teams or Office add-in found |
| Agent build | Copilot Studio for makers, or Foundry Agent Service for developers; Microsoft Copilot SDK | Agent Platform with ADK and Agent Runtime, or Workflow Builder in Gemini Enterprise |
| Models | GPT, Claude and MAI through Foundry and Copilot | Gemini; Claude through Model Garden and in Gemini Enterprise |
| Microsoft 365 grounding | Work IQ, native and permissions-aware | Microsoft 365 data store (GA 2026-11-19), through connectors and Entra groups |
| Line-of-business data | Dataverse, Dynamics 365 plugins, Fabric IQ, 350+ connectors | BigQuery, "over 100" integrations, Salesforce partnership |
| Tools | Toolboxes (one MCP endpoint), A2A, Power Platform connectors | Agent Gateway, MCP, A2A |
| Memory | Foundry memory (no published price) | Memory Bank (GA, priced) |
| Agent identity | Entra Agent ID (preview for Autopilot and local agents) | Agent Identity (3LO auth manager GA 2026-11-13), federated to Entra through Workforce Identity Federation |
| Governance and registry | Agent 365 ($15 per user) | Agent Registry and Agent Gateway (GA); cross-cloud gateway in limited preview |
| Data protection | Purview sensitivity labels and DLP | Model Armor and VPC Service Controls; preservation of Microsoft sensitivity labels during migration into Workspace promised "by end of year", still open; no commitment or date for label-aware retrieval over content that stays in Microsoft 365 |
| Threat protection | Defender (runtime protection for local agents needs Defender for Endpoint P2) and Sentinel | Security Command Center, SecOps and Wiz |
| Observability | Foundry Insights, Azure Monitor, Application Insights | Agent Observability (GA), Cloud Logging and Cloud Trace |
| Cost control | Credit budgets; Foundry cost budgets (preview; GPT tokens only); Agent 365 cost management (preview) | Cloud Billing budgets; a budget alert that fired 10 hours late on a $76k bill was reported on 2026-12-04 (OTHER-CLAIM) |

Sources: [29][45][28][23][86][20][87][19][9][88][89].

| Measure | Microsoft | Google |
|---|---|---|
| Services | 10–12 | 9–11, plus the Microsoft 365 and Entra services that the data and identity still depend on |
| Licensing SKUs | 3–5 incremental: Copilot or E7; Agent 365 (unless E7); Copilot Credits; an Azure subscription; Defender for Endpoint P2 if on E3. The customer keeps Microsoft 365 and Entra | 2–3 incremental: Gemini Enterprise and Agent Platform consumption. The customer keeps Microsoft 365 and Entra |
| Configuration steps | 25–40 | 30–45, adding connector consent, federation and label mapping |
| Security boundaries | 1–2: one Entra tenant and an Azure subscription, plus Anthropic's boundary when Claude is used | 3: the Microsoft 365 tenant, the Google Cloud organization and the federation trust |
| Operational dependencies | Microsoft 365, Entra, Azure | Microsoft 365, Entra and Google Cloud: strictly more |
| Engineering effort | 6–12 person-weeks | 8–16 person-weeks |
| Maintenance | High churn in names and SKUs (Azure AI Studio became Microsoft Foundry) | Churn in Google's own line at about the same rate (Vertex AI became Gemini Enterprise Agent Platform), plus Microsoft's connector and API changes |

**Reading.** In this architecture Microsoft's fragmentation is commercial: more licenses and more Copilot names. Google's is architectural. Every Google design over the Microsoft estate adds a vendor boundary and an operational dependency, because the data and identity stay with Microsoft (ESTIMATE, L for the counts; HYPOTHESIS, M for the reading).

### Architecture 2: RAG and data activation over an existing warehouse or lakehouse

The team grounds agents and analysts on structured and unstructured enterprise data that already sits in a warehouse or lakehouse.

| Function | Microsoft | Google |
|---|---|---|
| Storage and tables | OneLake (Fabric); Iceberg writes GA; Databricks native storage in OneLake | BigQuery; cross-cloud connections to AWS, Azure and Salesforce GA 2026-11-25 |
| Ingest or mirror | Fabric mirroring (Azure SQL mirroring GA since November 2024); Salesforce Data 360 zero-copy | BigQuery cross-cloud and Lakehouse (cross-cloud caching "disabled by default") |
| Vector search and retrieval | Azure AI Search or Foundry IQ; HorizonDB with vectors (GA) | `CREATE AI INDEX` and `AI.SEARCH` (preview from 2026-11-19); RAG Engine; Agent Search; AlloyDB AI (GA) |
| Model calls on the data | Foundry models; Copilot in Fabric | `AI.GENERATE` inside BigQuery |
| Semantic layer and agents | Fabric IQ; Copilot in Power BI | Conversational Analytics API (GA); Looker; Data Engineering Agent (GA) |
| Catalog and governance | Purview data governance, retiring on 2027-11-12 in favor of the OneLake catalog | Knowledge Catalog |
| Billing | Fabric capacity (F2 $262.80 a month; F64 $8,409.60 pay-as-you-go), plus Foundry tokens; Copilot Credits can pay for Fabric | BigQuery slots ($0.04–0.10 per slot-hour) or on-demand queries ($6.25 per TiB), plus model tokens |

Sources: [90][91][92][35][27].

| Measure | Microsoft | Google |
|---|---|---|
| Services | 6–8 | 4–6 |
| Licensing SKUs | 2–3: Fabric capacity and an Azure subscription; Copilot Credits optional | 1–2: a Google Cloud billing account; Workspace not required |
| Security boundaries | 1 | 1 if the data is in BigQuery; 2 if it stays on Azure or AWS |
| Operational dependencies | Fabric capacity, Azure AI Search, Foundry, Entra | BigQuery, Agent Platform, Cloud IAM |
| Maintenance | Migration from Purview data governance to the OneLake catalog by 2027-11-12 | Preview features (the AI index) still to reach GA |

**Reading.** Starting conditions decide this architecture more than vendor breadth does (HYPOTHESIS, M).

- If the warehouse is BigQuery, Google needs fewer services, because model calls run inside the query engine.
- If the estate is Fabric, Synapse or SQL Server, Microsoft needs fewer.
- If it is Databricks or Snowflake, the two are comparable: Microsoft through OneLake, Google through cross-cloud connections.

### The Copilot surfaces and the licenses needed to light them up

More than ten Microsoft products carry the Copilot name (FACT, H; ledger renames). The main surfaces relevant to an enterprise buyer:

| Surface | What lights it up | Status |
|---|---|---|
| Copilot Chat in the Microsoft Copilot app | Included for Microsoft 365 users | GA |
| Copilot in Word, Excel, PowerPoint, Outlook and Teams | Microsoft 365 Copilot ($30), Copilot Business ($21) or E7 | GA |
| Cowork | Seat, plus Copilot Credits for advanced use | GA by mid-2026 |
| Copilot Code | Seat plus credits | Frontier; GA planned for December 2026 |
| Autopilot | Seat, plus $1 per agent-month, plus credits | Frontier |
| Workspaces and Today | Seat; Today's Feed consumes credits | Frontier |
| Copilot Studio agents | Credits; no charge for licensed users in the standard harness | GA |
| Agent 365 | $15 per user, or E7 | GA |
| GitHub Copilot | Separate plans ($10 to $100 per user) plus AI credits | GA |
| Security Copilot | Security compute units; E5 and E7 include 400 a month per 1,000 users | GA |
| Copilot in Dynamics 365 and Dynamics plugins | Dynamics licenses | GA |
| Copilot in Fabric and Power BI | Fabric capacity or credits | GA |
| Copilot in Windows and Edge | Windows and Edge; Copilot+ PC features need specific hardware | Mixed; Windows agents "still coming" |

Sources: [29][27][26][23][25][93].

Forrester reported customers confused about whether they "needed to purchase all four" Microsoft IQ products (INDEPENDENT, M) [94].

**The same test applied to Google.**

- Google's surfaces include the Gemini app, Gemini in Workspace, Gemini Enterprise (now marketed as "Gemini for business"), Workspace Studio, Workflow Builder, Gemini Notebook (renamed twice), Antigravity and Gemini in Chrome.
- They are sold across Workspace Business Starter, Standard and Plus, the AI Ultra Access add-on, three Gemini Enterprise editions and pay-as-you-go (FACT, H) [6][9][20].
- Google renames about as often as Microsoft, and it is retiring four developer products [95][96][97][98]. No like-for-like rename count over one window exists for the two.
- Google's tiers are fewer and cheaper, but not simpler by an order of magnitude.

### Flexibility, resilience and composability

- **Flexibility.** Microsoft's two build paths (Copilot Studio and Foundry) and its choice of models let a team pick the right tool for each agent. Google's single platform (Agent Platform) is more coherent but offers fewer third-party frontier models.
- **Resilience.** Concentration is a risk on both sides.
  - The Microsoft 365 outage of 12–13 November lasted about 24 hours, with more than 80% of servers unresponsive at its worst, and came from a defect introduced in July (FACT, H) [99].
  - A Google agent over Microsoft 365 data would have failed too. It adds Google as a dependency without removing Microsoft.
  - Google's comparable incidents were shorter: about 3 hours on 2025-06-12 and 1 hour 58 minutes on 2026-02-27 [100].
- **Composability.** Microsoft's agents compose across Teams, Outlook, Dynamics and Power Platform without leaving the tenant. Google's compose well across BigQuery, Agent Platform and Workspace, and across clouds through the cross-cloud gateway (limited preview) and BigQuery connections (GA) [87][92].

### Verdict

**Partly supported (M).** Microsoft's breadth creates real commercial and naming complexity: more licenses, more Copilot surfaces, frequent renames and Frontier gating. It does not create more technical fragmentation than Google inside a Microsoft estate; there, any Google design has more trust boundaries and dependencies. In data activation, starting conditions decide. Durability: Medium. Microsoft can simplify its licensing (E7 is a step), and Google can deepen its connectors.

### What it means for Google

- Do not sell "fewer services" in Microsoft shops; the count does not favor Google there. Sell fewer incremental licenses, contractual price protection once enterprise prices and spend caps are published, and an architecture that works across clouds.
- Option: MS-1 (Microsoft 365 coexistence) and MS-2 (identity federation), which reduce Google's boundary count in Architecture 1. Gap response: Build. Trade-off: they deepen Google's dependence on Microsoft's APIs and policies.
- Option: lead with Architecture 2 where the warehouse is BigQuery or can be reached through cross-cloud connections. Gap response: Improve distribution. Trade-off: the storage revenue stays with the incumbent cloud.

### What would change the verdict

- Microsoft collapsing its Copilot SKUs into E7 and credits only, or Google adding SKUs and add-ons.
- A published, like-for-like implementation study of both architectures.

## F. Installed-base advantage vs installed-base inertia

### Hypothesis as stated

Does Microsoft's existing customer estate make AI adoption easier, or does it create incentives to retrofit AI onto architectures that should be redesigned? In which customer segments do incumbent cloud relationships matter more than model quality, and where do AI workloads create a genuine infrastructure reset? Can AI inference become a separate buying decision from the customer's traditional cloud infrastructure?

### Evidence for: the installed base makes adoption easier

- Copilot is used at 73% of US firms with 5,000+ staff and 82% of those with 1,000–4,999 (INDEPENDENT, M) [15].
- Large deployments ride existing agreements: Volkswagen with 330,000 employees; Infosys, TCS and Wipro with more than 100,000 seats each; 94% of the Nikkei 225 (MSFT-CLAIM) [27][36]. E7 reached "millions of paid seats" within months (MSFT-CLAIM) [101].
- CIOs expect to spend more on Microsoft 365 (65%) and Azure (62%) (INDEPENDENT, M) [16].
- Public bodies buy after evaluation even without a measured productivity result. HMRC bought more than 15,000 seats (MSFT-CLAIM, FY26 Q1 earnings call) [151] after a phase 3 study that estimated about £50m a year net at 50,000 licenses (FACT, H for the study) [102].

### Evidence for: retrofit and inertia

- **The suite is being retrofitted.** Althoff: "E5 was created pre the agentic world" (MSFT-CLAIM, M) [36]. E7 bundles the retrofit. Office in Copilot moves the apps inside the assistant rather than redesigning them [29].
- **Evidence of value is thin.** Six public-sector studies found modest self-reported time savings (10–26 minutes a day) and no measured productivity result. All predate agents and Cowork (INDEPENDENT, H) [103][102][104][105]. Gartner (2025, 187 IT leaders, pre-agent product): 5% of organizations that finished Copilot pilots were moving to larger deployment (INDEPENDENT, M) [106].
- **Retrofitted permissions leak.** Three Copilot data-exfiltration chains have been disclosed since June 2025, all fixed and none exploited in the wild. The ledger rates Copilot's permission controls PARTIAL (INDEPENDENT, H) [107].
- **Windows slips.** Agents built into Windows 11 are "still coming". Recall was delayed by about 10 months (ledger PD-MSFT-030). Copilot+ PCs reached about 2.3% of shipments (INDEPENDENT, M) [93][108].
- **The core proved fragile.** The 24-hour Microsoft 365 outage came from a latent July defect, and the fix took 5–6 days to reach all regions (FACT, H) [99]. Reuters reported a "Code Red" with a one-hour response target (INDEPENDENT, M) [109].
- **Microsoft is also redesigning.** The Copilot Managed Runtime, Cowork (built with Anthropic) and Autopilot are new architecture, not only retrofit [29][11].

### Where incumbency matters more than model quality, and where AI resets the stack

| Segment | Incumbency or reset | Evidence | Advantage today | Durability |
|---|---|---|---|---|
| Large-enterprise knowledge work on E3 or E5 | Incumbency | Copilot used at 73% of 5,000+ firms; E7; CIO intent [15][16][101] | Microsoft | Durable |
| Regulated and public sector: productivity | Incumbency | UK departments buy Copilot after evaluations; Microsoft 365 Copilot in-country processing re-scoped [102][110] | Microsoft | Durable |
| Regulated and public sector: sovereign and air-gapped AI | Reset | Air-gapped Gemini on GDC is GA (IL6), generation not confirmed; Microsoft runs GPT-5.2 only in its own classified clouds. In APAC neither vendor offers its newest frontier model in-country; Microsoft has the only pay-as-you-go in-country frontier model (Australia East) and an APAC Data Zone, Google has Gemini Enterprise in-country in Japan, India and Singapore [65][66][68][150] | Google on customer premises; mixed in APAC | Medium |
| SMB and new companies | Reset on price | Workspace Business Standard at $14 a month against $35 for Microsoft 365 Business Standard with Copilot Business, both capped at 300 users; Gemini 55% against Copilot 45% across all US businesses, presence that likely includes free use on both sides [6][8][15] | Google | Medium |
| Software engineering | Reset | Claude Code used by 65.5%; Copilot workplace use 29% to 21%; Cursor above $2B ARR [43][111][112] | Labs and independents; Microsoft keeps the repository | Transient to Medium |
| AI-native startups and labs | Reset | Labs buy compute from every cloud; Google offers TPUs and up to $350,000 of credits; Microsoft for Startups offers up to $150,000 of Azure credits [51][113][149] | Google on custom silicon; contested on GPUs | Medium |
| Data and analytics | Mixed: depends on the warehouse | AI inside BigQuery; Fabric above 40,000 paid customers, +60% [92][37] | Whoever holds the warehouse | Medium |
| Security operations | Incumbency in E5 shops | Sentinel bundled into E5 and E7; Wiz is multicloud [86][114] | Microsoft in E5 shops; Google in multicloud estates | Medium (CMA decision due 2027-02-13) |
| CRM and business applications | Partner-led | Salesforce in Copilot (preview); Agentforce on Gemini (GA); Dynamics 365 Activate migration from Salesforce [115][116] | Contested | Medium |
| Customer service | Partial reset | Microsoft layers its agents over Genesys; Google's CX Agent Studio is priced per session [115] | Insufficient evidence | Transient |

### Can inference become a separate buying decision?

**For developer and API inference, it already is.**

- Claude costs the same on every channel, so buyers choose the channel on terms, not price (FACT, H) [17].
- Menlo reports enterprise spend by lab, not by cloud (INDEPENDENT, M) [18].
- Microsoft itself first served Claude for Copilot from outside Microsoft-managed environments. It bought inference separately from its own cloud (FACT, H) [117].
- Microsoft sells MAI models through OpenRouter, Fireworks and Baseten, and Decision-1.1 through OpenRouter and Vercel (FACT, H) [57][12].
- Moving 1M tokens of text costs about $0.0004 in egress, against $2–20 in token charges for the same tokens (ESTIMATE, H for the order of magnitude; the re:Invent method).

**For knowledge-work inference, it is not.** Inference is bundled into the seat ("everyday AI" is included) and into credits. The AI Flex Plan pulls Copilot, Foundry, GitHub and Security Copilot consumption into one commitment [26][27]. HYPOTHESIS (M): the AI Flex Plan is Microsoft's answer to the risk that inference becomes a separate purchase. It uses the enterprise agreement to keep inference bundled.

What binds inference to a vendor is procurement, identity, residency, latency terms and audit, not physics. In most large enterprises Microsoft holds the first two.

### Verdict

**Supported (M)** that the installed base makes AI adoption easier for Microsoft in large-enterprise and regulated productivity segments. **Partly supported (M)** that it creates incentives to retrofit (E5 to E7, Office in Copilot, Windows), though Microsoft is also building new architecture. Durability: Durable for the installed-base advantage; Medium for the cost of retrofitting.

### What it means for Google

- Option: concentrate on the reset segments (coding, AI-native companies, air-gapped and in-country AI, data activation, SMB). Gap response: Improve distribution. Trade-off: Google cedes the largest seat pools (E5 knowledge work) for now.
- Option: treat inference as a separate purchase in developer and API accounts. Sell Gemini and Claude on Agent Platform into Azure-primary customers through cross-cloud gateways and BigQuery connections. Gap response: Improve distribution. Trade-off: Google sells tokens without pulling through the rest of its platform.
- [INPUT: the share of Google AI revenue from customers whose primary cloud is Azure.]

### What would change the verdict

- A measured productivity result for Copilot agents in a large enterprise would strengthen the installed-base advantage.
- A large E5 customer publicly moving its knowledge workers to Gemini Enterprise or ChatGPT Enterprise would weaken it.

## G. Application and distribution advantage

### Hypothesis as stated

Evaluate Google's distribution through Search, Workspace, Android, Chrome, YouTube, developers and its broader ecosystem. Which of these assets create an actual enterprise AI distribution advantage? Which are irrelevant to Google Cloud's commercial execution? Compare this with Microsoft's distribution through Microsoft 365, Teams, Windows, Edge, GitHub, LinkedIn, Bing, enterprise agreements, marketplace, procurement relationships and partners.

### Google's assets

| Asset | Scale | Enterprise AI relevance | Verdict |
|---|---|---|---|
| Workspace | 3B+ users and 13M+ customers (GOOGLE-CLAIM; not paid seats); Gemini included in Business plans | The main seat surface for Gemini at work; strong in SMB, weaker in large enterprises | Relevant |
| Chrome | Runs on Windows fleets; Gemini in Chrome GA for Workspace plans and ChromeOS, not for customers under a HIPAA BAA; availability to Gemini Enterprise users without Workspace not verified; support for Microsoft Purview DLP announced | The only Google surface on many Microsoft desktops, but governed there by the customer's Intune and Edge policies, and many E5 estates standardize on Edge | Relevant for Workspace customers; unproven in Microsoft 365 estates (HYPOTHESIS, M) |
| Developer reach | Google is an LLM provider for 54.5% of Stack Overflow respondents, against 26.4% for Microsoft; Antigravity has 2.4M weekly active users (GOOGLE-CLAIM) | Drives model adoption, including inside rivals' tools: Gemini 4 models are GA in GitHub Copilot (FACT, H for the listing). Weak in coding tools: GitHub Copilot has 75M VS Code installs, and no like-for-like adoption measure exists for Antigravity | Relevant for models; weak for tools |
| Gemini app | 950M monthly active users (GOOGLE-CLAIM) | Builds familiarity and bring-your-own-AI demand; probably lifts Gemini's all-business usage figure | Partly relevant |
| Search | AI Mode above 1B monthly users (GOOGLE-CLAIM); Grounding with Google Search at $14 per 1,000 | A grounding product. Microsoft's Web IQ lists from $1 per 1,000 calls against $14 per 1,000 grounded prompts after 5,000 free; the units differ, and a like-for-like test is document 09's MS-CM-05. Not an enterprise sales channel | Partly relevant, as an API |
| Android | Large installed base; Android XR's device-management list includes Microsoft Intune | Devices in Microsoft shops are often managed by Intune | Largely irrelevant to Google Cloud's commercial execution |
| ChromeOS | About 1.56% of desktop traffic; about 5.7% of 2026 PC shipments | Too small to carry enterprise AI | Irrelevant at scale |
| YouTube | 150M+ subscribers | No role in enterprise AI distribution | Irrelevant |
| Security brand | Wiz (multicloud); "90% of the Fortune 100 are Google Cloud Security users" (GOOGLE-CLAIM) | A way into Microsoft and AWS shops | Relevant |

Sources: [6][118][43][119][120][79][121][35][122][123][114][124][125].

### Microsoft's assets

| Asset | Scale | Enterprise AI relevance | Verdict |
|---|---|---|---|
| Microsoft 365 | About 500M commercial seats (ESTIMATE); paid seats up about 6% | The default work surface, with Copilot in every app | Decisive in large enterprises |
| Teams | Accenture alone has 800,000 Teams users as Salesforce's customer zero (MSFT-CLAIM) | Where agents meet people; the EU accepted Teams unbundling commitments on 2025-09-12 | Relevant |
| Windows | 1.6B monthly active devices (MSFT-CLAIM); Windows OEM and devices revenue −22% | MXC hosts rival agents; Windows agents are late; Copilot+ PCs about 2.3% | Relevant as a runtime; weak as an AI driver |
| Edge | Skills recorder in preview | No share data in our research | Insufficient evidence |
| GitHub | More than 225M developers; 4.7M paid users in January 2026 (MSFT-CLAIM) | The developer system of record; hosts rival agents | Relevant |
| LinkedIn | No evidence of an AI distribution role in our research | — | Insufficient evidence |
| Bing | Powers Web IQ (Places has 207.5M entities, MSFT-CLAIM); consumer Copilot has about 1.1% of AI chatbot web traffic | Grounding supply, not distribution | Partly relevant, as an API |
| Enterprise agreements and procurement | E5 covers most of the enterprise base (MSFT-CLAIM); the AI Flex Plan is one commitment | AI arrives through an existing contract | Decisive |
| Partners and marketplace | GSIs with more than 100,000 seats each; 33 sovereign-cloud partners; credits reportedly on by default for Copilot Business through CSP partners (FACT, M) | Reach into SMB through CSP partners; delivery through GSIs | Relevant |

Sources: [13][115][126][38][108][44][127][35][128][27][129][26][36].

### What the Morning Consult split shows

| Segment | Copilot | Gemini | ChatGPT | Claude |
|---|---|---|---|---|
| US firms with 5,000+ staff | 73% | 47% | 44% | 20% |
| US firms with 1,000–4,999 staff | 82% | 74% | 72% | — |
| All US businesses | 45% | 55% | 48% | — |

July 2026, n = 3,003. The figures measure usage, not the primary platform, and both Copilot's and Gemini's figures likely include free use (INDEPENDENT, M) [15].

- Microsoft's distribution lead is concentrated in large firms, where the enterprise agreement and IT purchasing decide.
- Google leads on breadth across all businesses. That is consistent with Gemini's inclusion in Workspace and consumer familiarity with the Gemini app (HYPOTHESIS, M).
- In mid-size firms, Gemini is close behind Copilot. This is the segment where Google's distribution is nearest to converting.
- Most large firms run several assistants. Distribution gets a vendor in; it does not make it exclusive.

### Analysis

- **Three of Google's assets create enterprise AI distribution:** Workspace, Chrome (for Workspace customers, and on Windows only where the customer's policies allow it), and developer reach for its models. Security (Wiz) is a fourth way into Microsoft shops.
- **Search, YouTube, Android and ChromeOS create consumer reach and brand familiarity, not enterprise sales.** They are largely irrelevant to Google Cloud's commercial execution, except through grounding APIs and bring-your-own-AI pressure.
- **Microsoft's decisive assets are Microsoft 365, the enterprise agreement and Entra.** GitHub and Teams are strong supporting channels. Windows, Edge, LinkedIn and Bing matter less to enterprise AI than their scale suggests.

### Verdict

**Supported (H)** that Microsoft has the stronger enterprise AI distribution in large enterprises. **Partly supported (M)** that Google's assets give it an enterprise distribution advantage. Only Workspace, Chrome, developer reach and security do, and their advantage is in SMB, the mid-market and developers. Durability: Durable for Microsoft's large-enterprise channel; Medium for Google's breadth.

### What it means for Google

- Option: use Chrome as a Gemini surface inside Windows estates, once [INPUT: Gemini in Chrome entitlement for Gemini Enterprise-only tenants] is confirmed; today Gemini in Chrome is GA for Workspace users. Gap response: Improve distribution. Trade-off: it competes with Edge and Copilot on Microsoft's own desktop, Chrome on managed Windows sits under the customer's Intune and Edge policies, and many E5 estates standardize on Edge. This narrows the re:Invent stop on counting Chrome as an enterprise AI channel, because Chrome is the only Google surface on many Windows desktops.
- Option: concentrate seat sales on firms with 1,000–4,999 employees, where Gemini usage is nearest to Copilot's. Gap response: Improve distribution. Trade-off: smaller deals per account. [INPUT: Google's account coverage and win rate in that band.]
- Do not count Search, YouTube or Android reach as enterprise distribution, in planning or in claims to customers.

### What would change the verdict

- A second independent survey with primary-platform data (not usage) by company size.
- Disclosure of paid seat counts by either vendor on a defined basis.

## H. Organizational and commercial incentives

### Hypothesis as stated

Do Microsoft's sales incentives, organizational structure, service ownership and revenue model make an integrated AI-first customer proposition easier or harder to execute? Apply the same scrutiny to Google. Do not speculate about internal organizational dynamics without evidence; label inferences as hypotheses when internal data is unavailable.

### Public evidence

| Signal | Microsoft | Google |
|---|---|---|
| Segment reporting | From FY27, Agents and Infra combines Azure and Microsoft 365 in one segment ($76.8B revenue; $40.6B operating income) (FACT, H) [130] | Google Cloud combines Google Cloud Platform, Workspace and TPU system sales; the Gemini app sits elsewhere in Alphabet (FACT, H) [131] |
| Organization | A Copilot organization reporting to the CEO was created on 2026-03-17; Microsoft AI is separate (FACT) [132]. No public evidence on the reasons | DeepMind is separate from Google Cloud (FACT). No public evidence on internal dynamics |
| Cross-portfolio commitment | The AI Flex Plan spans Copilot Credits, Foundry, GitHub AI and Security Copilot. Credits pool across Copilot, Dynamics, Power Platform and Work IQ, and can pay for Fabric (FACT, H) [27][26] | No single AI commitment across Workspace, Gemini Enterprise and Agent Platform found in our research. [INPUT: whether Google Cloud commitments can be drawn down on Workspace and Gemini Enterprise] |
| Pricing model | Seat plus consumption; suite repricing; the E7 bundle [7][23] | Gemini included in Workspace, then a paid add-on (AI Ultra Access); Gemini Enterprise per seat and pay-as-you-go (GA 2026-08-01) [6][133][134][9] |
| Renames | Frequent: Azure AI Studio to Azure AI Foundry to Microsoft Foundry; five more at Ignite | Frequent, at about Microsoft's rate: Vertex AI to Gemini Enterprise Agent Platform; Agentspace to Gemini Enterprise to "Gemini for business". No like-for-like count over one window exists [20][135] |
| Early-access gating | The Frontier program gates Autopilot, Workspaces, Today, business plugins and Copilot Code | Gemini 4 Neon GA only for "verified enterprise customers in select regions"; Gemini 3.x Pro in preview for about 11 months [70][71] |
| Deprecations and repositioning | Copilot Pro and Copilot Workspace repositioned; Purview data governance retires on 2027-11-12; unlicensed users lost in-app Copilot | Code Assist stopped selling on 2026-10-09; Jules, Firebase Studio and Mariner shut or winding down; Gemini CLI moved to Antigravity CLI [95][97][98][136][96] |
| Delivery record (study ledgers) | 47 entries after re-rating: 19 DELIVERED, 10 UNVERIFIABLE, 2 DELAYED, 1 MISSED-EXPLICIT; median announcement-to-GA 7.5 months; slips cluster in Windows and regulatory commitments | 23 new entries: 10 DELIVERED, 5 DELAYED, 1 UNVERIFIABLE, 0 MISSED-EXPLICIT; "soon" means a median wait of about a year; dated items slip 1.5–8 months |
| Openness to rivals | Claude in Office; Codex and Claude Code in Agent HQ; plugins for ChatGPT and Claude; coexistence with Salesforce and Genesys [10][44][35][115] | Claude in Gemini Enterprise since 2026-10-15; Salesforce partnership; Microsoft 365 data store [20][116] |
| Internal tool use | Reported instruction to engineering staff to drop internal Claude Code by 2026-06-30 (INDEPENDENT, L) [137] | "75% of new Google code AI-generated" (GOOGLE-CLAIM) [138] |
| Response to reliability problems | "Code Red" after the November outage, per Reuters' reporting of internal memos [109]; 3 of 18 Secure Future Initiative objectives at target [139] | A live trust issue in spend controls (a late budget alert reported in December 2026, OTHER-CLAIM) [89] |
| Regulatory limits on bundling | CMA SMS final decision due 2027-02-13 (UK only); EU DMA cloud investigation (Azure as a cloud gatekeeper, not Microsoft 365); EU Teams commitments; open FTC inquiry [53][140][126][141] | No cloud-specific DMA or CMA action; Google withdrew its EU complaint against Microsoft on 2025-11-28 [142] |

### Analysis

- **Microsoft's commercial packaging makes an integrated proposition easier to buy.** One segment, one commitment (the AI Flex Plan), one credit pool and one bundle (E7) are public facts (FACT, H). Whether Microsoft's sales compensation follows them is not public (HYPOTHESIS, L).
- **Its revenue model shapes its product design.** Agents carry a named human manager, Agent 365 is priced per user, and everyday AI sits inside the seat. Together these keep the human seat as the unit of value (FACT for the design; HYPOTHESIS, M that the revenue model drives it). This protects revenue in outcome (i) of hypothesis B, and would slow Microsoft's response if outcome (ii) arrives.
- **Microsoft's openness to rivals fits a platform strategy, not a model-vendor strategy.** It hosts competitors' agents where it controls the identity, the repository or the bill.
- **Google's structure separates model, cloud and applications commercially.** Separate pricing for Workspace, Gemini Enterprise and Agent Platform, plus naming churn and the 2026 coding consolidation, make an integrated proposition harder to buy, even though Google's technology is more integrated (HYPOTHESIS, M).
- **Both companies face regulatory limits on bundling.** Microsoft's are live in 2027: the CMA case (UK only) and the EU DMA case (Azure, not Microsoft 365). They raise the cost of restricting a rival's access, not of pricing it uniformly. Google's are in search and ad tech, not cloud.

### Verdict

**Insufficient evidence (L)** on internal incentives and organization; we make no claims about internal dynamics.

On public signals:

- **Partly supported (M)** that Microsoft's commercial structure makes an integrated AI proposition easier to buy, and that its seat-based revenue model limits how far it will price for agents that replace people.
- **Partly supported (M)** for Google that separate pricing and product churn make its integrated technology harder to buy as one proposition.

Durability: Medium on both sides. Pricing structures can change within a year; organizations change more slowly.

### What it means for Google

- Option: a single AI commitment that spans Workspace, Gemini Enterprise, Agent Platform and Antigravity. Gap response: Build. Trade-off: it blurs revenue attribution between Google Cloud's products and may require harmonizing prices. [INPUT: whether existing commitment structures already allow this.]
- Option: a naming freeze and long-term-support line for the enterprise AI portfolio. This is re:Invent D7. Both companies rename often, so stable naming is a parity requirement, not a differentiator. MS-3 (MS-P0-1 in document 09) applies the same idea to developer tools.

### What would change the verdict

- Public disclosure of either company's sales compensation design for AI.
- Microsoft unbundling credits from seats, or Google launching an AI commitment across its portfolio.

## Google's own path dependencies

The same reversibility test, applied to Google.

### 1. An ads-funded parent, with capex competing against consumer products

- **Evidence.** Alphabet guides 2026 capex to $195–205B. Q3 capex was $51.4B and quarterly free cash flow was −$9.1B. "Just over half" of 2026 machine-learning compute investment is expected to go to Cloud (FACT for capex and cash flow; GOOGLE-CLAIM for the split) [131][79][143].
- **Constraint.** Cloud competes with Search, YouTube and the Gemini app for the same accelerators. Google says Cloud revenue "would have been higher if we were able to meet the demand" (GOOGLE-CLAIM) [79].
- **Durability.** Durable.
- **Option.** A capacity reservation framework for enterprise customers, with contractual terms. This is re:Invent P0-1 and D1 (the 2027 allocation of TPU and GPU capacity). Trade-off: capacity reserved for enterprise customers is unavailable for consumer launches.

### 2. Product and naming churn

- **Evidence.**
  - Frequent renames: Vertex AI became Gemini Enterprise Agent Platform, and Agentspace became Gemini Enterprise, now marketed as "Gemini for business" [20][135].
  - The coding line was consolidated in 2026. Gemini Code Assist stopped selling on 2026-10-09; Gemini CLI moved to Antigravity CLI; Jules is winding down; Firebase Studio shuts on 2027-03-22. Gemini Enterprise entitlements for Code Assist end on 2027-03-31 (FACT, H) [95][96][97][98].
  - Microsoft churns too, at about the same rate (Azure AI Studio became Microsoft Foundry). No like-for-like count over one window exists.
- **Constraint.** Enterprise developer buyers discount Google's roadmap. Antigravity has 2.4M weekly active users (GOOGLE-CLAIM), but it faces GitHub Copilot's distribution and Claude Code's usage [120][125][43]. Gemini 4 models are GA inside GitHub Copilot, so displaced Code Assist users can keep Gemini there. Google may keep the model use but loses the seat [148]. [INPUT: Gemini's terms, token share and revenue inside GitHub Copilot.]
- **Durability.** Medium. A record of stable names takes two to three years to build.
- **Option.** MS-3, adopted at P0 in document 09 as MS-P0-1: continuity for Antigravity and its CLI for the longer of 36 months or the customer's current contract term plus 12 months, written into contracts, with extension on request to the end of the current term, and a parity statement against Code Assist Enterprise (data use, IP indemnity, private-repository customization) by 2026-12-31. It sits within re:Invent D7. Trade-off: longer support cost and less freedom to consolidate.

### 3. A consumer-first launch culture

- **Evidence.**
  - Gemini 4 Neon is GA only for "verified enterprise customers in select regions", and Gemini 4 has no tuning on Agent Platform.
  - Gemini 4 Argon was deprecated on the Gemini API about 10 weeks after launch.
  - From 2026-11-13, Gemini outputs over 32K tokens are billed even when the request fails (FACT, H) [70][71].
  - When Google says "soon" about Workspace and agent features, the median wait is about a year.
- **Constraint.** Google's best model is not always its enterprise-ready model. Microsoft rents enterprise-ready Claude and GPT.
- **Durability.** Medium.
- **Option.** re:Invent P0-3 (enterprise-ready frontier models) and P0-2 (price and lifecycle predictability), at their existing priorities. Trade-off: slower consumer launches, or a separate enterprise release train.

### 4. Being an Anthropic supplier

- **Evidence.** Up to 1M TPUs and about 3.5 GW through Broadcom from 2027, the latter "dependent on Anthropic's continued commercial success" (FACT, H) [51][67]. Up to about 55% of Google Cloud's backlog may be linked to Anthropic (ESTIMATE, L, upper bound). Claude powers much of Microsoft Copilot's frontier work [10].
- **Constraint.** Google's backlog depends on a lab whose success also strengthens Microsoft's flagship product. Claude costs the same on Azure.
- **Durability.** Durable for the contracts; Medium for the strategic tension.
- **Option.** re:Invent D4 (Anthropic posture). Trade-off: any restriction on Claude availability would weaken Google's position as a neutral cloud and shift Claude demand to Azure and AWS.

### 5. A smaller enterprise installed base

- **Evidence.** Gemini is used at 47% of US firms with 5,000+ staff, against 73% for Copilot (INDEPENDENT, M) [15]. Synergy puts cloud share at 19% for Microsoft and 16% for Google (INDEPENDENT, H) [144]. At the last paired date, Microsoft reported 15M paid Copilot seats (2026-01-28, MSFT-CLAIM) and Google 8M+ paid Gemini Enterprise seats at 2,800+ companies (2026-02-04, GOOGLE-CLAIM). The definitions differ, and Workspace's included Gemini is not counted [127][5]. Microsoft later reported more than 30M (July 2026) and then stopped disclosing [32].
- **Constraint.** Google enters most large enterprises as a second assistant, not the default.
- **Durability.** Durable.
- **Option.** Concentrate on reset segments and mid-size firms (hypotheses F and G). Trade-off: Google's share of the largest seat pools grows slowly.

### 6. Dependence on Entra and Intune inside Microsoft shops

- **Evidence.**
  - Google's identity story in Microsoft shops is federation to Entra (FACT, H) [145][19].
  - Android XR's device-management list includes Intune.
  - Preservation of Microsoft sensitivity labels during migration into Workspace is promised "by end of year" and is still open. No commitment or date exists for Gemini Enterprise honoring Purview labels when it reads content that stays in Microsoft 365.
  - We found no Outlook, Office or Teams add-in, and Google has no equivalent of Intune, Purview or Defender for Endpoint (FACT, H) [20][118].
- **Constraint.** Microsoft controls the identity and device policy under which Google's agents run. If Microsoft changes Graph access, Entra agent policy or Agent 365 requirements, Google must follow.
- **Durability.** Durable.
- **Option.** MS-1 and MS-2: coexist rather than compete for identity. Trade-off: it concedes the identity and device layers in those accounts.

### 7. Go-to-market coverage

- **Evidence.** Microsoft reaches SMB through CSP partners (credits are reportedly on by default for Copilot Business through CSP from 2026-12-01; FACT, M). It reaches large enterprises through enterprise agreements and GSIs; Infosys, TCS and Wipro each have more than 100,000 seats [26][36]. Google's public partner evidence includes Tech Mahindra (50,000 Gemini Enterprise users) [146] and Salesforce, but our research has no data on account coverage [116].
- **Constraint.** In large-enterprise knowledge-work deals, distribution decides, not product (hypotheses A and G).
- **Durability.** Medium. Partner channels can be built in two to three years.
- **Option.** Partner-led coverage of mid-size firms and Microsoft-heavy accounts, including MS-5 for business-application partners. Trade-off: partner margins reduce Google's take. [INPUT: Google field and partner coverage of Microsoft 365 E5 accounts.]

### 8. Per-seat revenue exposed to agent substitution

- **Evidence.**
  - Workspace and Gemini Enterprise are priced per user (FACT, H) [6][9]. When an agent does a person's work, Google loses that seat just as Microsoft does.
  - Microsoft offsets part of its loss with a meter: Copilot Credits and a $1 agent account plus consumption [26]. Google has consumption lines too (Agent Platform and Gemini Enterprise pay-as-you-go), but its proposed flat-seat commitment (document 09, MS-CM-02) would remove the meter on everyday AI (HYPOTHESIS, M).
  - In hypothesis B's example, counting the suite, Microsoft's revenue from the account falls by about 40–50% when the relationship moves elsewhere. The same test applies to a Workspace account; this study has not sized it. [INPUT: share of Workspace and Gemini Enterprise revenue in roles most exposed to agent substitution.]
- **Constraint.** The flat seat Google sells against seat-plus-credits is the structure most exposed when agents replace users.
- **Durability.** Medium. Prices can change within a year, but a published flat-seat commitment binds Google for its term.
- **Option.** Price Gemini Enterprise agents per completed task or as a flat agent fee alongside the flat seat, so that revenue follows work rather than headcount (hypothesis B). Gap response: Build. Trade-off: it reintroduces a meter, which weakens the price-protection contrast, and Google carries the consumption risk when agents run long. [INPUT: serving cost per Workspace user-month at the 90th usage percentile; Workspace finance.]

## Where Microsoft's path dependency is actually an advantage

1. **The seat base is a funding engine.** Microsoft repriced about 500M commercial seats (E3 +$3, E5 +$3, F3 +$2) and tied the rise to included AI and security [7]. Each $1 per user-month is about $6B a year at list (ESTIMATE, L). Microsoft 365 commercial cloud grew 17% [13]. No AI-native competitor can fund included AI this way. Folding more AI into the suite and raising the price is how Microsoft monetizes included AI, not a cost it avoids. What it gives up by doing so is part of the Copilot add-on upside, at most about $10.8B a year at list (30M seats at $30; a ceiling, ESTIMATE, L).
2. **Identity is the agent control plane.** Agents need identities, managers and audit trails, and Entra already holds the identities of the people they work for. Google federates to Entra rather than replacing it [145][19]. Agent 365 is GA for Microsoft-estate agents, and at Ignite Microsoft previewed discovery of agents on AWS and Google Cloud [23][29].
3. **The data is already there.** Work IQ grounds agents in the Microsoft 365 work graph [35]. Every rival assistant, Gemini included, reaches that data through connectors that run on Microsoft's APIs and under Microsoft's policies [20].
4. **The OpenAI position is a hedge no competitor has.** Royalty-free GPT rights to 2032, a revenue share from OpenAI to 2030 and about 24% equity mean Microsoft gains if OpenAI wins and keeps the models if OpenAI stumbles. Microsoft no longer pays OpenAI a revenue share (FACT, H) [39][52].
5. **Fungible NVIDIA scale.** Microsoft put the first large GB300 cluster into service, built Fairwater with "hundreds of thousands" of GB200 and GB300 GPUs, and made the joint-largest MLPerf Training v6.1 submission [76][2]. Its short-lived, multi-supplier fleet avoids being stranded on one chip generation [69].
6. **Neutrality from a position of control.** Microsoft offers GPT and Claude side by side, hosts Codex and Claude Code in GitHub, and opens its context to ChatGPT and Claude [10][44][35]. Google cannot match the GPT half of this while it does not carry OpenAI's proprietary models [64].
7. **Contractual maturity.** Microsoft offers a financially backed latency SLA from December 2026, Data Zones in the US, the EU and APAC, and quota tiers tied to enterprise status [80][147]. Google's latency SLO covers only Gemini 2.5 models. The lead is narrower than it looks: Microsoft's per-model latency targets and GPT-6.2 coverage are not published, the credit is 10%, and Claude on Foundry may sit outside the 99.9% term for "Foundry Models sold by Azure". Neither vendor has a verified latency term on its current flagship (FACT, M).
8. **The enterprise agreement.** AI arrives through a contract that already exists, and the AI Flex Plan folds Copilot, Foundry, GitHub and Security Copilot consumption into one commitment [27]. Each renewal can commit a customer's AI budget to Microsoft for the term (HYPOTHESIS, M; enterprise-agreement terms are not in our research). Procurement friction, the largest barrier for a second vendor, works in Microsoft's favor.

Where Google's path dependency cuts the other way:

- its closed loop from model to silicon gives it demonstrated training efficiency and rentable custom silicon (hypothesis D);
- including Gemini in Workspace, a pricing choice, gives it a list-price advantage in firms of up to 300 users (hypotheses A and F);
- its separation from the Microsoft estate makes it the natural second vendor for buyers who want to reduce concentration after the November outage, though no evidence yet shows that demand at scale [99].

## Summary

| Hypothesis | Verdict | Confidence | Advantage to whom | Durability |
|---|---|---|---|---|
| A. Integration vs application surface | Partly supported. Integration is a real cost and quality advantage, but the application surface decides large-enterprise knowledge work. The move from seats to consumption works for now (Supported, M) | M | Microsoft in large enterprises; Google in cost-sensitive and AI-native segments | Microsoft Durable; Google's model lead and training-efficiency lead Transient to Medium |
| B. Economics of abstraction | Partly supported for both outcomes: (i) today in large enterprises, (ii) under way in coding and in firms with several assistants. The plugins are a hedge with a concession inside | M | Microsoft in the near term; labs in coding; Google only where Gemini wins the assistant | Medium |
| C. Foundation-model dependency | Partly supported. Durable value comes from packaging, context and the OpenAI position, not model differentiation. Multi-model is an advantage for buyers who want several labs (Supported, M) | M | Microsoft for multi-lab buyers; Google for cost, air-gapped and single-vendor buyers; mixed for in-country processing in APAC | Medium |
| D. Custom silicon and co-design | Partly supported. Google is demonstrated in training efficiency over Azure's GB200 (parity with NVIDIA's GB300) and in silicon list price; Microsoft in NVIDIA scale and, narrowly, latency terms; cost per task unproven for both | M | Google in training and rentable silicon; Microsoft in fleet scale and contract structure | Google Transient to Medium; Microsoft Medium |
| E. Service fragmentation | Partly supported. Microsoft's complexity is commercial and in naming, not technical fragmentation inside its own estate | M | Microsoft inside its estate; Google where the data sits in BigQuery | Medium |
| F. Installed base vs inertia | Supported that the base eases adoption; Partly supported that it drives retrofit. Inference is already a separate purchase for developer and API use, not for knowledge work | M | Microsoft in large-enterprise and regulated productivity; Google in reset segments | Durable for the base; Medium for the cost of retrofit |
| G. Application and distribution | Supported that Microsoft leads in large enterprises; Partly supported for Google, through Workspace, Chrome, developers and security only | H for Microsoft; M for Google | Microsoft in large enterprises; Google in SMB, the mid-market and developers | Microsoft Durable; Google Medium |
| H. Organizational and commercial incentives | Insufficient evidence on internal dynamics. Public signals Partly support easier integrated buying at Microsoft and harder at Google | L | Microsoft, on packaging | Medium |

## Sources

1. LLM Leaderboard — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/leaderboards/models
2. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
3. Cloud TPU pricing — Google Cloud, 2026-12-05. https://cloud.google.com/tpu/pricing
4. Azure Retail Prices API — Microsoft, 2026-12-05. https://prices.azure.com/api/retail/prices
5. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
6. AI features and pricing updates for Google Workspace Business editions — Google, 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
7. 2026 Microsoft 365 packaging and pricing updates — Microsoft Licensing, 2026-02-16. https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates
8. Microsoft 365 Copilot pricing — Microsoft, 2026-12-05. https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
9. Compare Gemini Enterprise editions — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/enterprise/docs/editions
10. More Models, One Copilot — Microsoft Copilot Blog, 2026-09-22. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/more-models-one-copilot/4559035
11. Powering Frontier Transformation with Copilot and agents — Microsoft Copilot Blog, 2026-03-09. https://www.microsoft.com/en-us/copilot/blog/2026/03/09/powering-frontier-transformation-with-copilot-and-agents/
12. Microsoft-Decision-1.1 is now generally available for fast, low-cost decision making — Microsoft, 2026-11-17. https://commandline.microsoft.com/microsoft-decision-model-ga/
13. Microsoft FY27 Q1 earnings conference call — Microsoft IR, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
14. This Analyst Has Finally Had Enough of AI CapEx at Microsoft — Barchart, 2026-12-05. https://www.barchart.com/story/news/113979/this-analyst-has-finally-had-enough-of-ai-capex-at-microsoft-should-you-be-done-with-msft-stock-too
15. The State of Enterprise AI: Budgets Are Growing and Platform Lineups Remain in Flux — Morning Consult, 2026-08-03. https://morningconsult.com/articles/state-of-enterprise-ai
16. Morgan Stanley's Q2 CIO survey shows these names are winning the race — Investing.com, 2026-07-16. https://www.investing.com/news/stock-market-news/morgan-stanleys-q2-cio-survey-shows-these-names-are-winning-the-race-4795684
17. Pricing, including Claude in Microsoft Foundry pricing — Anthropic, 2026-12-05. https://platform.claude.com/docs/en/about-claude/pricing
18. 2026: The State of Enterprise AI — Menlo Ventures, 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
19. Configure Workforce Identity Federation with Microsoft Entra ID — Google Cloud, 2026-12-05. https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id
20. Gemini Enterprise release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
21. Evolution of the Copilot pricing model — Microsoft Copilot Blog, 2026-09-25. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416
22. Microsoft 365 is paywalling most of Copilot in Office apps — Windows Central, 2026-12-05. https://www.windowscentral.com/microsoft/microsoft-office/microsoft-365-is-paywalling-most-of-copilot-in-office-apps-whats-changing
23. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026-05-01. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
24. Usage-based billing for organizations and enterprises — GitHub Docs, 2026-12-05. https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises
25. GitHub Copilot plans — GitHub, 2026-12-05. https://github.com/features/copilot/plans
26. Microsoft Copilot Credits Guide, December 2026 — Microsoft, 2026-12-01. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
27. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
28. Billing rates and management, Microsoft Copilot Studio — Microsoft Learn, 2026-12-05. https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management
29. Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work — Microsoft Copilot Blog, 2026-11-17. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
30. GitHub Copilot users threaten exit as metered billing kicks in — The Register, 2026-06-02. https://www.theregister.com/ai-and-ml/2026/06/02/github-copilot-users-threaten-exit-as-metered-billing-kicks-in/5249826
31. Nadella once again makes the case for Copilot as the OS for work — Reworked, 2026-11-20. https://www.reworked.co/digital-workplace/microsoft-ignite-nadella-once-again-makes-the-case-for-copilot-as-the-os-for-work/
32. Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
33. Microsoft to expand Azure Maia system to multi-gigawatt deployments — Official Microsoft Blog, 2026-10-12. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
34. Microsoft 2026 Annual Report (FY26 10-K financial statements) — Microsoft IR, 2026-10-14. https://www.microsoft.com/investor/reports/ar26/index.html
35. Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent — Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent
36. Ignite 2026 keynote recap (Korean) — Microsoft Azure Korea community blog, 2026-11-18. https://microsoft.github.io/azurekorea/ignite-2026-keynote-recap/
37. Microsoft FY26 Q4 earnings conference call — Microsoft IR, 2026-07-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4
38. Microsoft Ignite 2026: Building Windows for the next era of work — Windows Experience Blog, 2026-11-17. https://blogs.windows.com/windowsexperience/2026/11/17/microsoft-ignite-2026-building-windows-for-the-next-era-of-work/
39. The next phase of the Microsoft-OpenAI partnership — Official Microsoft Blog, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
40. Microsoft FY26 Q3 earnings conference call — Microsoft IR, 2026-04-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3
41. ChatGPT Wows Office Workers. That's a Problem for Microsoft — Bloomberg, 2025-06-24. https://www.bloomberg.com/news/articles/2025-06-24/chatgpt-vs-copilot-inside-the-openai-and-microsoft-rivalry
42. Melius Downgrades Microsoft (MSFT) to Hold, Flags AI Capex and Cash Flow Risks — Finviz, 2026-02-09. https://finviz.com/news/305283/melius-downgrades-microsoft-msft-to-hold-flags-ai-capex-and-cash-flow-risks
43. Stack Overflow Developer Survey 2026, Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
44. GitHub launches Copilot Fusion as agents start 40% of pull requests — The Next Web, 2026-10-28. https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents
45. What's new in Microsoft Foundry, Ignite 2026 — Microsoft Foundry Blog, 2026-11-24. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
46. Microsoft pulls back from neocloud bets with Nscale, Nebius and IREN (summarizing Bloomberg) — AI News Weekly, 2026-11-05. https://aiweekly.co/alerts/microsoft-pulls-back-from-neocloud-bets-with-nscale-nebius-iren
47. Microsoft is renting less AI capacity, and the neoclouds that built on its contracts are exposed — MLQ.ai, 2026-11-07. https://mlq.ai/news/microsoft-is-renting-less-ai-capacity-and-the-neoclouds-that-built-on-its-contracts-are-exposed/
48. OpenAI shakes up partnership with Microsoft, capping revenue share payments — CNBC, 2026-04-27. https://www.cnbc.com/2026/04/27/openai-microsoft-partnership-revenue-cap.html
49. OpenAI has committed to spending $1.15 trillion on hardware and cloud infrastructure 2025–2035 — Tomasz Tunguz, 2026-12-05 (published 2025; estimate). https://tomtunguz.com/openai-hardware-spending-2025-2035/
50. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Official Microsoft Blog, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
51. Expanding our use of Google Cloud TPUs and services — Anthropic, 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
52. Microsoft made $10bn from OpenAI last quarter, 11% of its revenue — The Next Web, 2026-10-29. https://thenextweb.com/news/microsoft-openai-revenue-10bn-quarter
53. Microsoft's business software ecosystem (case page) — UK Competition and Markets Authority, 2026-12-02. https://www.gov.uk/cma-cases/microsofts-business-software-ecosystem
54. The next chapter of the Microsoft–OpenAI partnership — Official Microsoft Blog, 2025-10-28. https://blogs.microsoft.com/blog/2025/10/28/the-next-chapter-of-the-microsoft-openai-partnership/
55. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
56. Anthropic prices initial public offering — Anthropic, 2026-11-18. https://www.anthropic.com/news/anthropic-prices-initial-public-offering
57. Building a hillclimbing machine: launching seven new MAI models — Microsoft AI, 2026-06-02. https://microsoft.ai/news/building-a-hillclimbing-machine-launching-seven-new-mai-models/
58. Seven new world-class models at scalable price-performance — Microsoft AI, 2026-11-17. https://microsoft.ai/news/microsoft-ignite-2026/
59. Provider page: Microsoft Azure — Artificial Analysis, 2026-11-26. https://artificialanalysis.ai/providers/azure
60. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/models/claude-opus-5-5/providers
61. API providers leaderboard — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/leaderboards/providers
62. MAI Code 2 is 96% of Opus 5.5, but 5% is a promo price — Botmonster, 2026-11-30. https://botmonster.com/ai/mai-code-2-is-96-of-opus-5-5-but-5-is-a-promo-price/
63. Microsoft's MAI-Code-2.1 hits Arena's top 13 at 5% of Claude's price — AlphaSignal, 2026-11-25. https://alphasignal.ai/news/microsoft-s-mai-code-2-1-hits-arena-s-top-13-at-5-of-claude-s-price
64. Partner models pricing — Google Cloud, 2026-12-05. https://cloud.google.com/model-garden/partner-models/pricing
65. Gemini is now available anywhere — Google Cloud Blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
66. Azure OpenAI Service pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
67. Broadcom Form 8-K — SEC EDGAR, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
68. Data residency (Generative AI on Vertex AI) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
69. Satya Nadella — How Microsoft is preparing for AGI — Dwarkesh Podcast, 2025-11-12. https://www.dwarkesh.com/p/satya-nadella-2
70. Gemini 4 Neon — Google Cloud, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
71. Model versions and lifecycle (Gemini on Vertex AI) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
72. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
73. TPU7x (Ironwood) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/tpu/docs/tpu7x
74. The Iron(wood) Throne: Google's TPU Stakes Its Claim on Inference — SemiAnalysis, 2026-11-05. https://newsletter.semianalysis.com/p/tpu-strikes-the-king
75. Maia 200: The AI accelerator built for inference — Official Microsoft Blog, 2026-01-26. https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/
76. Infinite scale: The architecture behind the Azure AI superfactory — Official Microsoft Blog, 2025-11-12. https://blogs.microsoft.com/blog/2025/11/12/infinite-scale-the-architecture-behind-the-azure-ai-superfactory/
77. Microfluidics: liquid cooling inside AI chips — Microsoft Source, 2025-09-23. https://news.microsoft.com/source/features/innovation/microfluidics-liquid-cooling-ai-chips/
78. Provider page: Google — Artificial Analysis, 2026-11-26. https://artificialanalysis.ai/providers/google
79. Alphabet 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
80. Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, 2026-12-05. https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx
81. Frontier Pre-training at Microsoft AI — Microsoft AI, 2026-10-15. https://microsoft.ai/news/frontier-pre-training-at-microsoft-ai/
82. Azure and MLPerf v6.1; Vera Rubin on Azure — NVIDIA Blog, 2026-11-19. https://blogs.nvidia.com/?p=100047
83. MLPerf Training v6.1 results for Ironwood — Google, 2026-11-16. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus/
84. Maia 300 analysis — The Register, 2026-10-13. https://www.theregister.com/a/5302802
85. Microsoft delays production of Maia AI chip to 2026 – report — DatacenterDynamics, 2025-06-27. https://www.datacenterdynamics.com/en/news/microsoft-delays-production-of-maia-100-ai-chip-to-2026-report/
86. Security for the agentic era, powered by Microsoft Perception — Microsoft Security Blog, 2026-11-17. https://microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception
87. Gemini Enterprise Agent Platform release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
88. Gemini Enterprise Agent Platform pricing — Google Cloud, 2026-12-05. https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
89. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
90. What's new in databases at Microsoft Ignite 2026: AI-ready data for apps and agents — Azure SQL Blog, 2026-11-17. https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-databases-at-microsoft-ignite-2026-ai-ready-data-for-apps-and-agent/4570764
91. Microsoft Fabric pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/
92. BigQuery release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/bigquery/docs/release-notes
93. Ignite 2026: Agents Are Still Coming to Windows 11 — Thurrott, 2026-11-17. https://www.thurrott.com/?p=343991
94. Microsoft Ignite 2026 — A Promise To Do Better — Forrester, 2026-11-24. https://www.forrester.com/blogs/microsoft-ignite-2026-a-promise-to-do-better/
95. Gemini Code Assist sunset — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
96. An important update: transitioning Gemini CLI to Antigravity CLI — Google Developers Blog, 2026-05-19. https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
97. Google kills off Jules, its AI coding agent — TechRadar, 2026-11-02. https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to
98. Firebase Studio sunset and project migration — Firebase, 2026-12-05. https://firebase.google.com/docs/studio/migrating-project
99. Microsoft 365 outage: Company exec lifts lid on the cascading failure that caused lengthy disruption — ITPro, 2026-11-16. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption
100. Google Cloud Service Health incident ow5i3PPK96RduMcb1SsW — Google Cloud, 2025-06-12. https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
101. Microsoft adds higher-priced Office tier with Copilot as it tries to juice sales with AI — CNBC, 2026-03-09. https://www.cnbc.com/2026/03/09/microsoft-office-365-e7-copilot-ai.html
102. Evaluating the impact of Microsoft Copilot in HMRC (Phase 3) — HM Revenue and Customs, 2026-07-09. https://www.gov.uk/government/publications/evaluation-report-phase-3-trial-of-microsoft-copilot/evaluating-the-impact-of-microsoft-copilot-in-hmrc
103. An evaluation of DWP's Microsoft 365 Copilot trial — UK Department for Work and Pensions, 2026-01-29. https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial/an-evaluation-of-dwps-microsoft-365-copilot-trial
104. Microsoft 365 Copilot pilot: DBT evaluation report — UK Department for Business and Trade, 2025-09-01. https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report
105. Evaluation of a trial of generative AI (Copilot) in The Treasury — Australian Treasury, 2025-02-11. https://evaluation.treasury.gov.au/publications/evaluation-generative-artificial-intelligence
106. Gartner: Microsoft Copilot hype offset by ROI and readiness realities — Techpartner.news, 2025-06-26. https://www.techpartner.news/news/gartner-microsoft-copilot-hype-offset-by-roi-and-readiness%20realities-618118
107. Microsoft 365 Copilot SearchLeak: one-click data exfiltration — The Next Web, 2026-06-15. https://thenextweb.com/news/microsoft-365-copilot-searchleak-one-click-data-exfiltration
108. Microsoft's Copilot+ AI PC plan fizzled, but it still served a purpose — Engadget, 2025-12-05. https://www.engadget.com/computing/laptops/microsofts-copilot-ai-pc-plan-fizzled-but-it-still-served-a-purpose-130000239.html
109. Microsoft declares 'Code Red' after historic outage, internal memos show (Reuters) — BNN Bloomberg, 2026-11-24. https://www.bnnbloomberg.ca/business/company-news/2026/11/24/microsoft-declares-code-red-after-historic-outage-internal-memos-show-reuters-exclusive/
110. Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot — Microsoft 365 Blog, 2025-11-04. https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
111. JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
112. AI Coding Startup Cursor Hits $2 Billion Annual Sales Rate — Bloomberg, 2026-03-02. https://www.bloomberg.com/news/articles/2026-03-02/cursor-recurring-revenue-doubles-in-three-months-to-2-billion
113. Google for Startups Cloud Program — AI — Google Cloud, 2026-12-05. https://cloud.google.com/startup/ai
114. Google completes acquisition of Wiz — Google Cloud Blog, 2026-03-11. https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz
115. Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too — CX Today, 2026-11-18. https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce
116. Salesforce and Google Cloud unify infrastructure and agents — Salesforce, 2026-09-15. https://www.salesforce.com/ca/news/stories/salesforce-google-cloud-unify-infrastructure-and-agents/
117. Expanding model choice in Microsoft 365 Copilot — Microsoft 365 Blog, 2025-09-24. https://www.microsoft.com/en-us/microsoft-365/blog/2025/09/24/expanding-model-choice-in-microsoft-365-copilot/
118. New ways to navigate the AI era with Google's enterprise platforms and devices — Google Cloud Blog, 2026-04-22. https://cloud.google.com/blog/products/chrome-enterprise/new-ways-to-navigate-the-ai-era-with-googles-enterprise-platforms-and-devices
119. Google launches Antigravity 2.0 with an updated desktop app and CLI tool — TechCrunch, 2026-05-19. https://techcrunch.com/2026/05/19/google-launches-antigravity-2-0-with-an-updated-desktop-app-and-cli-tool/
120. Q2 2026 earnings call: Remarks from our CEO — Google, 2026-07-22. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
121. Agent Platform pricing: Gemini models — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/pricing
122. Desktop Operating System Market Share Worldwide — StatCounter, 2026-12-05. https://gs.statcounter.com/os-market-share/desktop/worldwide
123. Global Chromebook shipments decreased in Q2 2026 (citing Omdia) — Databoks, 2026-12-05. https://databoks.katadata.co.id/en/technology-telecommunications/statistics/6a7bc2bb77723/global-chromebook-shipments-decreased-in-q2-2026-lenovo-maintains-lead
124. Next '26: Redefining security for the AI era with Google Cloud and Wiz — Google Cloud Blog, 2026-04-22. https://cloud.google.com/blog/products/identity-security/next26-redefining-security-for-the-ai-era-with-google-cloud-and-wiz
125. Visual Studio Marketplace: GitHub Copilot — Microsoft, 2026-12-05. https://marketplace.visualstudio.com/items?itemName=GitHub.copilot
126. Microsoft slips unscathed through EU competition probe after promising to unbundle Teams — TechCrunch, 2025-09-12. https://techcrunch.com/2025/09/12/microsoft-slips-unscathed-through-eu-competition-probe-after-promising-to-unbundle-teams
127. Microsoft FY26 Q2 earnings conference call — Microsoft IR, 2026-01-28. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2
128. Is Microsoft losing the AI race? Copilot web is still stuck at 1% market share — Windows Latest, 2026-01-09. https://www.windowslatest.com/2026/01/09/is-microsoft-losing-the-ai-race-copilot-web-is-still-stuck-at-1-market-share-we-dont-know-how-popular-it-is-on-windows-11
129. Advancing digital sovereignty with greater control and choice — Official Microsoft Blog, 2026-10-20. https://blogs.microsoft.com/blog/2026/10/20/advancing-digital-sovereignty-with-greater-control-and-choice/
130. Microsoft Form 8-K (Item 8.01, segment recast) — SEC EDGAR, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0000789019/000119312526436149/msft-20261028.htm
131. Alphabet Q3 2026 earnings release (Form 8-K Exhibit 99.1) — SEC EDGAR, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
132. Announcing Copilot leadership update — Official Microsoft Blog, 2026-03-17. https://blogs.microsoft.com/blog/2026/03/17/announcing-copilot-leadership-update/
133. Google Workspace enables the future of AI-powered work for every business — Google Workspace Blog, 2025-01-15. https://workspace.google.com/blog/product-announcements/empowering-businesses-with-AI
134. Google AI Ultra for Business — Google Workspace Updates, 2025-06-26. https://workspaceupdates.googleblog.com/2025/06/google-ai-ultra-for-business.html
135. Google ramps up its AI-in-the-workplace ambitions with Gemini Enterprise — TechCrunch, 2025-10-09. https://techcrunch.com/2025/10/09/google-ramps-up-its-ai-in-the-workplace-ambitions-with-gemini-enterprise
136. Google quietly shuts down its browser AI agent, Project Mariner — Gigazine, 2026-05-07. https://gigazine.net/gsc_news/en/20260507-google-shuts-down-project-mariner
137. Microsoft cancels Claude Code licences after engineers use it too much — People Matters, 2026-12-05. https://www.peoplematters.in/news/ai-and-emerging-tech/microsoft-cancels-claude-code-licences-after-engineers-use-it-too-much-49918
138. Google CEO says 75% of company's new code is AI-generated — Semafor, 2026-04-24. https://www.semafor.com/article/04/24/2026/google-ceo-says-75-of-companys-new-code-is-ai-generated
139. Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative — Microsoft Security Blog, 2026-07-10. https://microsoft.com/en-us/security/blog/2026/07/10/securing-our-future-july-2026-progress-report-on-microsofts-secure-future-initiative
140. Commission launches market investigations on cloud computing services under the Digital Markets Act — European Commission, 2025-11-18. https://digital-markets-act.ec.europa.eu/commission-launches-market-investigations-cloud-computing-services-under-digital-markets-act-2025-11-18_en
141. FTC Ratchets Up Microsoft Probe, Queries Rivals on Cloud, AI — Bloomberg Law, 2026-12-05 (published February 2026). https://news.bloomberglaw.com/antitrust/ftc-ratchets-up-microsoft-probe-queries-rivals-on-cloud-ai
142. Google drops EU antitrust complaint against Microsoft amid cloud probe — SiliconANGLE, 2025-11-28. https://siliconangle.com/2025/11/28/google-drops-eu-antitrust-complaint-microsoft-amid-cloud-probe/
143. Cloud Next '26: Momentum and innovation at Google scale — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/
144. Cloud Market Growth Rate Surges to Well Over 50% per Year; Q3 Revenues Reach $168 Billion — Synergy Research Group, 2026-10-29. https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion
145. Federating Google Cloud with Microsoft Entra ID — Google Cloud Architecture Center, 2026-12-05. https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory
146. Tech Mahindra and Google Cloud expand strategic partnership to scale agentic AI across global enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
147. Azure OpenAI in Foundry Models quotas and limits — Microsoft Learn, 2026-12-05. https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits
148. Supported AI models in GitHub Copilot — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/reference/ai-models/supported-models
149. Microsoft for Startups — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/startups
150. Gemini Enterprise locations — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/locations
151. Microsoft FY26 Q1 earnings conference call — Microsoft IR, 2025-10-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q1
