# Competitive rebuttal playbook

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## How to use this

This playbook answers the 16 Microsoft claims from Ignite 2026 (2026-11-17 to 2026-11-20), the FY27 Q1 earnings call and GitHub Universe that Google Cloud executives and account teams are most likely to hear. It draws on the capability matrix (`03-capability-matrix.md`), the delivery ledger (`04-promise-delivery-ledger.md`), the gap register (`06-gap-register.md`), the Microsoft strategy read (`11-msft-strategy.md`), the workload cost model (`12-workload-architectures.md`) and the customer-consequences analysis (`13-customer-consequences.md`). Where those documents find Google behind, this one says so.

The short version:

- Google has a strong answer to one claim: Microsoft's silicon (R-10). Ironwood can be rented at a published price and has an MLPerf training result; Maia can do neither. That answer holds only if TPU 8 ships or is publicly reset by 2026-12-31.
- Google has conditional answers to seven claims: Copilot as the operating system for work, model choice, Microsoft's own models, Copilot value and price, scale and fleet, sovereign AI, and data. Each entry states its condition. Most conditions come down to one question: whose estate is the customer already on?
- Google has no good answer today to six claims: Microsoft IQ grounding, Agent 365 as the control plane for every agent, GitHub as the home of coding agents, Microsoft's contractual guarantees, security across the Microsoft estate, and business-application openness. In each, Microsoft's advantage is mainly distribution (Microsoft 365, Entra, GitHub, Dynamics and the enterprise agreement), not technology.
- Adoption figures (R-02) and Azure growth (R-16) should not be argued with customers.
- The most useful single message is not about Microsoft. It is a measurement discipline: compare total cost per knowledge worker, including the suite license, the AI seat and metered credits, and cost per resolved task on the customer's own workload. Every ratio here is list against list. In Microsoft-primary accounts, enterprise-agreement discounts and the AI Flex Plan can erase a Google lead (see the outcome rule).
- In Microsoft 365 estates, Google should argue for coexistence (Gemini Enterprise as an agent and model layer over Microsoft 365 data), not replacement, and state its current limits (C-01). Cost is level there (W3A, 1.00x) and Microsoft wins on fit. Scaling coexistence is a gated option in the bets and action plan (MS-BET-1), not a ranked bet.

### Two versions

- **Internal leadership version.** For Google Cloud AI leadership, product management, pricing and competitive teams. It states where Google is behind, rates each rebuttal's strength and carries `[INPUT: …]` placeholders for Google-internal data that must be filled before the rebuttal is used in a deal review.
- **Customer-facing version.** For account teams to adapt. It turns 9 of the 16 claims, in whole or in part, into 7 evaluation questions a customer can run. It uses only public evidence, has no internal data and no `[INPUT]` items, and states facts about Microsoft without commentary. Claims Google cannot answer with public proof are left out and listed in a separate section for the internal reader.
- **Trade-off.** The customer version is narrower than the internal one. Field teams lose talking points, most visibly on Microsoft 365, GitHub, security and contract terms. In return it should survive a bake-off, an analyst review and a customer who forwards it to Microsoft. It does so only if teams keep its stated conditions: the known limits in Microsoft 365 estates (C-01), the unexplained Claude cost-per-task gap between providers (C-02), Gemini 4 Neon's gated access (C-03), the preview status of Google's cross-cloud agent gateway (C-04) and enterprise-agreement discounts (C-01, C-02).

### The outcome rule

Every rebuttal ends in a number the customer can measure on its own workload. A rebuttal that cannot be tied to one of the metrics below is not used.

| Metric | Definition | Where it is modeled |
|---|---|---|
| Cost per resolved task | All-in cost (tokens, safety checks, agent runtime, data movement), net of the discounts and commitment drawdown the customer actually holds on each cloud, plus the run cost of any second governance plane, divided by tasks that pass the acceptance test. [INPUT: AI Flex Plan and enterprise-agreement discount terms in target accounts; accountable function: Google Cloud sales finance] | `12-workload-architectures.md`, W1 to W8 (list against list; the summary table gives the Microsoft-only discount that erases each Google lead) |
| Total cost per knowledge worker | Suite license plus AI seat plus metered consumption (Copilot Credits or Gemini overage) per user-month, at the customer's own usage. Report it per accepted task as well | `12-workload-architectures.md`, W3A and W3B |
| Time to production | Weeks from signed contract to first production traffic. Procurement and third-party-risk onboarding come first and fall on the new vendor; measure them separately | `12-workload-architectures.md` |
| Residency | Whether inference is processed in the required country or on the customer's premises, at what price premium, for which models, at which stage (GA or preview) | Vendor residency pages |
| Outage exposure | Hours in the past 24 months when the AI service or one of its dependencies (identity, mail, gateway) was unavailable, plus what changed afterward. Asked of every vendor, Google included | Vendors' public post-incident reports; the customer's own monitoring |
| Quota headroom | Tokens per minute available on day one without a support ticket, the time to approve an increase, and the 429 rate at the customer's peak | Vendor quota pages; the customer's load test |
| Accelerator cost per output | Cost per million tokens served at the customer's latency target, or per training run at measured utilization | The customer's benchmark; `12-workload-architectures.md` W7 |

### Rebuttal strength

- **Strong.** Public evidence supports Google's position today. Usable with customers.
- **Conditional.** True for a defined set of customers or workloads. The condition is stated; outside it, do not use the rebuttal.
- **Weak.** An argument exists, but it invites a counter that Google loses.
- **None today.** Concede, redirect to a different outcome, or say nothing.

### Handling rules

- Fill every `[INPUT: …]` before the internal version is used in a deal review. Accountable functions are named where the owner is obvious; no individuals are named.
- Before any external use, strip the evidence labels, replace source numbers with links and re-check every price on the day. Prices here are list prices as of 2026-12-05.
- Never compare a Microsoft GA capability with a Google roadmap item. Do not cite TPU 8 performance until its GA is verified.
- Say whether a Microsoft advantage is distribution or technology. Most of Microsoft's Ignite advantages are distribution. The answer to distribution is coexistence and price, not a feature list.
- Do not use the 12–13 November 2026 Microsoft 365 outage with customers beyond the neutral resilience question in the outcome rule. Ask it of every vendor, Google included.
- Do not attack Microsoft's vendor-commissioned studies. Google commissioned one of its own [1].
- Whenever Menlo Ventures data is cited, say Menlo is an Anthropic investor.
- Where a fix is the same as one in the re:Invent action plan, this playbook cites the re:Invent ID (for example "re:Invent P0-1") and the gap-register ID (G-MS-nn).
- Labels follow the study conventions: (FACT), (MSFT-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE) and (HYPOTHESIS), with confidence H, M or L. GitHub and Microsoft AI statements are Microsoft claims.

### Expiry and re-check dates

Several rebuttals compare a Google GA product with a Microsoft preview, or rest on a promotion or a date. They expire when the date passes. Microsoft's median announcement-to-GA for product GAs is 7.5 months, close to Google's 7–8 months (`04-promise-delivery-ledger.md`).

| Item | Re-check | What changes in this playbook |
|---|---|---|
| TPU 8t and 8i GA ("later this year") | 2026-12-31 | If not GA and not publicly reset, R-10 and C-05 drop the proof-standard line on Maia, and the internal record notes a missed Google date (re:Invent P0-5) |
| Copilot Business promotion ($18) ends | 2026-12-31 | W3B ratio moves from 2.29x to 2.5x; re-run R-07 and C-01 |
| Gemini price changes | 2027-01-01 and 2027-01-12 | Gemini 3.6–3.8 Flash list price doubles; Gemini 4 cache writes start to be billed. Re-run every cost comparison |
| Microsoft latency SLA per-model targets; Maia for Foundry and GitHub Copilot ("by end of year"); Cobalt 200 in 23 regions; Copilot Code GA; Sovereign Private Cloud status | 2027-01-15 | Targets published strengthen R-09; Maia serving customers weakens R-10; Copilot Code GA adds to R-01 and R-08; a confirmed GA for GitHub Enterprise Local weakens R-13 |
| Microsoft FY27 Q2 earnings call | Late January 2027 | Any new seat, Fortune 500 or agent count; update R-02 and R-16 |
| UK CMA final decision on Microsoft's business-software ecosystem | 2027-02-13 | Context for R-07 only; never a customer argument |
| Work IQ OpenAI and Anthropic plugins; MAI Code 2 on Foundry | 2027-02-17 | Confirmed GA strengthens Microsoft in R-03, R-06 and R-15 |
| Gemini Code Assist entitlement ends | 2027-03-31 | R-08 continuity exposure peaks; check that every Code Assist customer has a migration path |
| Agent 365 shadow, local-agent and MCP governance; Autopilot pricing | 2027-04-30; escalate if not GA by 2027-06-01 | GA turns R-04 into a GA-against-GA comparison. Autopilot prices let R-01 and R-07 be costed in full |
| MAI Code 2 launch promotion ends | 2027-05-17 (re-check 2027-05-18) | The post-promotion list price replaces every promotional comparison in R-06 and C-03 |
| Cross-cloud Agent Gateway for AKS and EKS reaches GA | [INPUT: committed GA date; accountable function: Agent Platform product management] | C-04 can be widened to agents running on Azure and AWS |

## Claim index

| ID | Microsoft claim | Where made | Google position (matrix) | Rebuttal strength | Customer version |
|---|---|---|---|---|---|
| R-01 | Copilot is "the new operating system for work": Copilot in the apps, Office in Copilot, Cowork, Autopilot | Nadella keynote; Copilot blog; Book of News | Suite installed base structurally disadvantaged; AI features in the suite at parity; suite AI price ahead today, potentially temporary | Conditional | C-01 |
| R-02 | "Nearly 80% of the Fortune 500" use Cowork; Volkswagen 330,000; "50M agents"; Foundry 120,000 customers | Copilot blog; keynote; FY27 Q1 call | Large-enterprise adoption materially behind; broad-market adoption ahead today; metrics not comparable | Weak | Omitted |
| R-03 | Microsoft IQ grounds every agent in Microsoft 365 context: 350+ connectors, Web IQ | IQ blog; Copilot blog; Book of News | Agent suite over Microsoft's estate behind, recoverable only on Microsoft's terms; retrieval and web grounding insufficient evidence | None today | Omitted |
| R-04 | Agent 365, Entra Agent ID and Defender are the control plane for every agent, including on AWS and Google Cloud | Keynote; Security blog; Book of News | Estate-wide governance materially behind; gateway at parity; agent identity behind but recoverable | None today (estate-wide); Conditional (agents on Google Cloud) | C-04, narrowed |
| R-05 | Foundry offers OpenAI and Anthropic side by side, a model router "up to 65%" cheaper, and GPT-6.2 on day one | Keynote; Foundry blog | OpenAI access structurally disadvantaged; Claude access at parity with batch ahead; routing insufficient evidence | Conditional | C-02 |
| R-06 | Microsoft's own models: MAI Code 2 at "98% of GPT-6.1 Sol at 40% of the price", MAI Licensed Weights, Decision-1.1 | Microsoft AI blog; Decision blog | First-party frontier models ahead today, potentially temporary; agentic and coding quality behind but recoverable | Conditional | C-03 |
| R-07 | Copilot is the better value: GigaOm "84% cheaper than Claude", E7 at $99, Copilot Credits | Copilot blog; pricing pages | Suite AI price ahead today, potentially temporary; enterprise-agreement bundling structurally disadvantaged | Conditional | C-01 (E7 part omitted) |
| R-08 | GitHub is the home of coding agents: 225M developers, more than 40% of pull requests start with an agent | GitHub Universe | Code host structurally disadvantaged; coding adoption materially behind; continuity behind but recoverable | None today | Omitted |
| R-09 | Microsoft backs AI with contracts: 99.9% availability and a financially backed latency SLA | SLA document; Book of News | Availability and latency commitments behind but recoverable; reliability record ahead today, potentially temporary | None today | Omitted |
| R-10 | Microsoft's silicon: Maia 200 "1.7x tokens per watt", multi-gigawatt Maia 300, Cobalt 200 GA | Maia blogs; Cobalt blog | Rentable custom accelerator structurally ahead; Maia inference insufficient evidence; Cobalt at parity | Strong (on rentability and measurability) | C-05 |
| R-11 | Microsoft's scale: the largest MLPerf training run, the GB200 fleet, record capex | MLCommons; NVIDIA; earnings | MLPerf training ahead of Azure's GB200, at parity with NVIDIA's GB300; capacity insufficient evidence; published GB200 price behind | Conditional | C-05 (capacity part omitted) |
| R-12 | Security for the agentic era: Microsoft Perception, Defender for agents, the Secure Future Initiative | Security blog; keynote | Identity, endpoint and data governance structurally disadvantaged; SOC agents insufficient evidence | None today | Omitted |
| R-13 | Sovereign cloud: Foundry Local and GitHub Enterprise Local, connected or disconnected | Sovereignty blog; InfoQ | Sovereign and air-gapped AI ahead today, potentially temporary; EU suite AI behind but recoverable; sovereign coding insufficient evidence | Conditional | C-06 |
| R-14 | Fabric, OneLake and HorizonDB are the data foundation for agents | Databases blog; Book of News | Warehouse AI ahead today, potentially temporary; lakehouse and operational databases at parity | Conditional | C-07 |
| R-15 | Microsoft is open: Salesforce in Copilot, Genesys under Contact Center Intelligence, business plugins for ChatGPT and Claude | Keynote; CX Today; IQ blog | Business applications structurally disadvantaged; contact center insufficient evidence | None today | Omitted |
| R-16 | Azure grows 48%, backed by $677B of commercial RPO | FY27 Q1 earnings | Not a capability; backlog concentration on both sides | Internal context only | Omitted |

## Internal leadership version

Each entry follows the same seven parts. "Outcome to measure" is always the first line of the rebuttal.

### R-01 "Copilot is the new operating system for work"

**Microsoft's claim:**

- Satya Nadella: "Copilot is the new operating system for work" (MSFT-CLAIM, M; stage recap) [2][3].
- The new Copilot puts Home (Chat plus Cowork), Office in Copilot and Copilot Managed Runtime in GA. Autopilot (an always-on agent with its own Entra Agent ID), Workspaces and Today are in the Frontier program. Copilot Code is due in December (MSFT-CLAIM) [4][5].
- Claude Opus 5.5 has run in Word, Excel, PowerPoint, Chat, Cowork and Copilot Studio alongside OpenAI models since 2026-09-22 (FACT, H) [6].

**What is true:**

- Home, Office in Copilot and Managed Runtime are GA (FACT, H) [4].
- Copilot is approved or in use at 73% of US firms with 5,000+ staff, against 47% for Gemini (INDEPENDENT, M) [7].
- Copilot sits inside the apps where large enterprises already work. That is a distribution advantage, not a technology one.
- Copilot is model-agnostic in practice. Much of its frontier work runs on Claude (FACT, H).

**What is missing:**

- Autopilot, Workspaces and Today are Frontier only, which this study treats as private preview. Prices for Autopilot, Workspaces and Copilot Code are not published (FACT, H) [4].
- Value is self-reported. Six public-sector evaluations found 10–26 minutes saved a day, and none measured a productivity gain. DWP: 19 minutes a day (95% CI 17–22). DBT found no evidence that time savings improved productivity (INDEPENDENT, H) [8][10]. HMRC estimated about £50m a year net from self-reported savings (INDEPENDENT, H) [9] and then bought more than 15,000 seats (MSFT-CLAIM) [113]. All predate Cowork and agents, and none covers financial services. No comparable public evaluation of Gemini exists, so the gap applies to both vendors.
- Advanced features and frontier models in Copilot Chat consume Copilot Credits on top of the seat, and Microsoft publishes no usage telemetry (FACT, M) [11].
- Concentration: the 12–13 November outage took Copilot down with Exchange, Teams and SharePoint for about 24 hours (FACT, H) [12]. Internal context only; see the handling rules.

**Google's position:**

- Productivity-suite installed base in large enterprises: **Structurally disadvantaged.** Distribution, not technology.
- AI features in the suite: **At parity.**
- Price of AI in the suite: **Ahead today, potentially temporary.** Gemini has been included in Workspace Business editions since January 2025: Starter $7, Standard $14, Plus $22 per user-month on annual plans (FACT, H) [13]. Business plans are capped at 300 users, and Google raised them 17–22% when it included Gemini [52]. Included Gemini is a pricing choice, not technology. Microsoft could match it with one pricing decision.
- Agent suite working over Microsoft's estate: **Behind; recoverable only on Microsoft's API and add-in terms.** The Gemini Enterprise Microsoft 365 data store (SharePoint, OneDrive, Outlook, Teams, Entra groups) went GA on 2026-11-19, two days into Ignite. There is no Outlook, Teams or Office add-in (FACT, H) [14]. This is G-MS-02, a High gap (Critical if the coexistence gate finds coexistence or labels a blocker).

**Our rebuttal:**

- Outcome to measure: total cost per knowledge worker per month (suite license, AI seat and metered credits or overage), cost per accepted task, and time to production.
- Strength: **Conditional.** Strong in Workspace estates and with small and mid-sized businesses. None in Microsoft 365 E3 and E5 estates where users want help inside Word, Excel, Outlook and Teams.
- Workspace estate: Microsoft costs 2.5x a seat including the suite ($35 against $14 per user-month at list, acceptance assumed equal), with 12 weeks to production against 1 (ESTIMATE, H on prices, `12-workload-architectures.md` W3B). On AI alone it is $21 against $0. A Microsoft-only discount of 60% of suite plus AI, or all of the AI seat, would erase the gap. Microsoft's $23.50 bundle offer gives 1.68x. The comparison becomes a tie if the Workspace customer also buys Gemini Enterprise Business ($21) for agents.
- Microsoft 365 E3 estate: concede fit (W3A). The seats cost the same ($30). Base case: level at 1.00x. Google is cheaper only if Copilot Credit use exceeds Gemini overage, and Google does not publish its overage rates (ESTIMATE, L on cost). Sell Gemini Enterprise as a search, chat and agent layer over Microsoft 365 data only where the customer accepts its current limits (C-01). Do not sell a suite migration as an AI decision.
- "Operating system" is a framing. Ask the customer to price a full year with the features it actually wants. Cowork, Code and Autopilot consume credits, and Autopilot's price is not published.

**Proof required:**

- [INPUT: accepted tasks per user-week for Gemini in Workspace and Gemini Enterprise, by edition and customer size; accountable function: Workspace product management]
- [INPUT: Workspace and Gemini Enterprise SLA terms (not captured in this study); accountable function: Workspace product management with Cloud legal]
- [INPUT: an independent evaluation of Gemini in Workspace comparable with the DWP and HMRC studies; accountable function: Workspace marketing, with an independent evaluator]
- [INPUT: dated roadmap for an Outlook and Teams add-in and Purview-label awareness in Gemini Enterprise (G-MS-02, G-MS-09, IG-CC-02); accountable function: Gemini Enterprise product management]

**When not to use this rebuttal:**

- Microsoft 365 E3 or E5 estates whose users want AI inside the Office apps. Google loses on fit and time to production there.
- Never claim Copilot does not deliver productivity. The evaluations found no measured result, which is not evidence of no result, and no Gemini evaluation exists.
- Never cite the November outage beyond the neutral resilience question. In W3A, Google's agent reads the same Microsoft 365 data, so the outage would have hit both routes.

### R-02 Adoption claims: Fortune 500, Volkswagen, "50M agents", Foundry customers

**Microsoft's claim:**

- "Nearly 80% of the Fortune 500 companies use Cowork" (MSFT-CLAIM) [5].
- More than 330,000 Volkswagen Group employees equipped with Copilot (MSFT-CLAIM, H that it was announced) [15].
- "50 million agents" managed through Agent 365 (MSFT-CLAIM, M; stage recap) [2].
- Foundry has more than 120,000 customers and its revenue more than tripled year on year (MSFT-CLAIM) [16].

**What is true:**

- Volkswagen is a named customer with a dated announcement (FACT, H) [15]. Infosys, TCS and Wipro have scaled Copilot to more than 300,000 employees (MSFT-CLAIM) [17].
- Large enterprises favor Microsoft: Copilot is approved or in use at 73% of US firms with 5,000+ staff (INDEPENDENT, M) [7].
- Paid Copilot seats passed 30M in July 2026, about 6% of the commercial base (MSFT-CLAIM, H that it was said [18]; ESTIMATE, M for the share).
- At the last paired date, Microsoft reported 15M paid Copilot seats (2026-01-28) and Google 8M+ paid Gemini Enterprise seats (2026-02-04). Both are vendor figures with different definitions, and Workspace's included Gemini is not counted (MSFT-CLAIM and GOOGLE-CLAIM, H that they were said) [107][114].

**What is missing:**

- The Fortune 500 metric has changed definition each time it was used: 60% using "Copilots" (April 2024), about 70% using Microsoft 365 Copilot (October 2024), 90% using Copilot Studio (April 2025), over 90% using Microsoft 365 Copilot (October 2025), about 80% using Cowork (November 2026). "Use" is not defined (`04-promise-delivery-ledger.md`, PD-MSFT-016).
- The agent count moved from about 40M registered (July 2026) to "50M+ managed", with no definition of an agent or of "managed".
- Microsoft did not disclose a Copilot seat count in October 2026 [19]. That is an opacity fact, not evidence of failure.
- "Equipped with Copilot" is not a paid-seat or active-use figure.

**Google's position:**

- Large-enterprise adoption and CIO intent: **Materially behind** (G-MS-04).
- Broad-market adoption: **Ahead today, potentially temporary.** Across all US businesses Gemini is approved or in use at 55%, ChatGPT 48% and Copilot 45% (INDEPENDENT, M) [7]. Both Gemini's and Copilot's figures likely include free use: they measure presence, not paid adoption, in a different segment from large enterprise.
- Google's own metrics are equally undefined. Thomas Kurian's "more than 100M seats for knowledge work across all of our AI services" (GOOGLE-CLAIM) [20] mixes Workspace, Gemini Enterprise and possibly education, and is not comparable with a Copilot paid-seat count.

**Our rebuttal:**

- Outcome to measure: weekly active users as a share of licensed users, and accepted tasks per user-week, in the customer's own pilot; reference customers of the same size and industry.
- Strength: **Weak.** Questioning Microsoft's numbers invites the same question about Google's.
- Do not dispute the figures. Ask both vendors for active-use data on the customer's pilot tenant and for references in its industry and size band.
- For the internal reader: the adoption gap is real in large enterprise and comes from distribution (G-MS-04). Tech Mahindra's 50,000 Gemini Enterprise seats (GOOGLE-CLAIM) [21] is a start against Infosys, TCS and Wipro's 300,000 Copilot seats.

**Proof required:**

- [INPUT: Gemini Enterprise weekly active users as a share of paid seats, by customer size band; accountable function: Gemini Enterprise product management]
- [INPUT: referenceable Gemini Enterprise customers with 10,000+ seats running on Microsoft 365, by industry; accountable function: Google Cloud customer references]
- [INPUT: one defined adoption metric that Google will report every quarter; accountable function: Google Cloud finance with investor relations]

**When not to use this rebuttal:**

- With customers, always. This entry is for understanding the claim, not answering it.
- Never say Microsoft stopped disclosing seats because adoption is failing.

### R-03 Microsoft IQ as the grounding for every agent

**Microsoft's claim:**

- Microsoft IQ is GA with "no new SKU or subscription". It combines Work IQ, Fabric IQ, Foundry IQ and Web IQ with more than 350 third-party connectors, reachable over MCP (MSFT-CLAIM for scope) [22][4].
- Web IQ, a web-grounding API, is open to all Azure customers "from $1 per 1,000 calls" (MSFT-CLAIM for the price) [22].
- Business plugins can be used by ChatGPT and Claude. The IQ blog calls the OpenAI and Anthropic Work IQ plugins GA; the Book of News says "coming soon" [22][4].

**What is true:**

- Microsoft IQ is GA. It is mostly a repackaging of products that were already shipping (FACT, H) [4].
- In Microsoft 365 estates, the graph of mail, documents, chats and permissions is where knowledge work happens. That is a distribution advantage that grows with every Microsoft 365 seat.

**What is missing:**

- No independent measurement of retrieval quality exists for Microsoft IQ, or for Google's equivalents.
- The plugin GA claim conflicts between Microsoft's own sources: GA claimed, unconfirmed.
- Web IQ lists from $1 per 1,000 calls against $14 per 1,000 grounded prompts for Google after 5,000 free; the units differ, and there is no quality comparison (FACT, M) [22][23].

**Google's position:**

- Enterprise retrieval over company content: **Insufficient evidence.**
- Agent suite working over Microsoft's estate: **Behind; recoverable only on Microsoft's API and add-in terms.** Gemini Enterprise advertises "over 100" integrations against Microsoft IQ's 350+ (GOOGLE-CLAIM, MSFT-CLAIM) [24]. Its Microsoft 365 data store has been GA only since 2026-11-19 [14]. Google's only dated label promise covers preserving labels during migration into Workspace. It has made no public commitment to honor Purview labels when Gemini Enterprise reads content that stays in Microsoft 365 (G-MS-09).
- Web grounding: **Insufficient evidence.**

**Our rebuttal:**

- Outcome to measure: answer accuracy with correct citations on the customer's own question set, and cost per grounded answer.
- Strength: **None today** on connector breadth and depth in the Microsoft estate. Concede it.
- Redirect to measured retrieval quality on a shared test set and, where the data sits in BigQuery, to R-14.
- Do not fight on Web IQ price until a like-for-like test of grounding cost and answer quality reports (`09-action-plan.md` MS-CM-05, within 60 days). The units differ and the quality is unmeasured.

**Proof required:**

- [INPUT: Gemini Enterprise retrieval accuracy on Microsoft 365 content against Copilot on the same test set; accountable function: Gemini Enterprise product management]
- [INPUT: committed date for honoring Purview sensitivity labels, encryption and DLP when Gemini Enterprise reads Microsoft 365 content (G-MS-09; MS-PE-03b); accountable function: Gemini Enterprise product management]
- [INPUT: result of the like-for-like grounding test and the pricing decision that follows (MS-CM-05); accountable function: Cloud AI pricing]

**When not to use this rebuttal:**

- When the customer's knowledge sits mostly in Microsoft 365. Google's agent would read Microsoft's data through Microsoft's APIs.
- Never call Microsoft IQ "just a rename" with customers. It is GA and it works.
- Never claim Google connects to more sources.

### R-04 Agent 365, Entra Agent ID and Defender as the control plane for every agent

**Microsoft's claim:**

- Agent 365 ($15 per user-month, GA 2026-05-01, included in E7) governs agents across Microsoft, now discovers agents on AWS and Google Cloud (in preview), and shows agents from Anthropic, Databricks, OpenAI and Salesforce (MSFT-CLAIM) [25][4].
- Entra Agent ID gives each agent an identity, including discovered local agents such as Claude Code and GitHub Copilot CLI, and Autopilot agents [4].
- Defender protects local agents on Windows endpoints, including Claude Code, Copilot CLI and Claude Desktop [26].

**What is true:**

- Agent 365 is GA for agents in the Microsoft estate (FACT, H) [25]. Discovery covers 60 local agent types (FACT, M) [26].
- Defender's local-agent protection is GA and requires Defender for Endpoint P2 (FACT, H) [4].
- Azure AI Gateway reached GA on 2026-11-17 (FACT, H) [4].
- Entra, Intune and Purview are already deployed in most large enterprises. Microsoft is extending each to agents. That is distribution.

**What is missing:**

- Shadow-agent, local-agent and MCP governance are still in preview. Discovery of agents on AWS and Google Cloud, and Entra Agent IDs for discovered local agents and Autopilot agents, are in preview (FACT, H) [4][26].
- The announcements describe discovery and inventory of agents on other clouds. We found no description of runtime policy enforcement for them (FACT, M).
- A Gartner research note rated Agent 365 incomplete (INDEPENDENT, M) [27].

**Google's position:**

- Estate-wide agent registry and governance: **Materially behind** (G-MS-08).
- Agent gateway and MCP governance: **At parity.** Google's Agent Registry, Agent Gateway and Agent Observability reached GA on 2026-06-18, five months before Azure AI Gateway (FACT, H) [28].
- Cross-cloud Agent Gateway for agents on AKS and EKS: Limited Preview since 2026-11-11 (FACT, H) [28]. Microsoft's cross-cloud discovery is also in preview, so compare preview with preview.
- Agent identity: **Behind but recoverable.** Entra Agent ID is in preview; Google's Agent Identity auth manager for A2A has been GA since 2026-11-13, with narrower scope [14].
- Wiz scans agents built on Copilot Studio, AgentCore and Agentforce (GOOGLE-CLAIM, M) [29].

**Our rebuttal:**

- Outcome to measure: the share of the customer's agents, by count and by spend, under policy enforced at runtime (not just inventoried), and the time to detect and block a violation.
- Strength: **None today** for estate-wide governance in a Microsoft estate. **Conditional** for agents that run on Google Cloud, where Agent Gateway is GA.
- Do not claim to be the control plane for the Microsoft estate. Ask the customer to separate four controls (discovery, identity, runtime enforcement, audit) and record the stage of each, per agent location. Google's answer is that Agent 365 can inventory agents on Google Cloud, Agent Gateway enforces policy on them at runtime, and the two should interoperate (IG-CC-06).
- Price it honestly. In W3A, a Google buyer that also licenses Agent 365 to govern agents in the Microsoft estate pays $105 a user-month against $99 for E7 (0.94x; ESTIMATE, `12-workload-architectures.md` W3A).

**Proof required:**

- [INPUT: cross-cloud Agent Gateway GA date and price for AKS and EKS (re:Invent PE-07; G-MS-08); accountable function: Agent Platform product management]
- [INPUT: tested interoperability between Agent Gateway, Agent 365 inventory and Entra Agent ID (IG-CC-06); accountable function: Agent Platform product management]
- [INPUT: Agent Identity stage, scope and roadmap; accountable function: Cloud IAM product management]

**When not to use this rebuttal:**

- E5 and E7 estates, where Agent 365 is already licensed and a second governance plane adds cost.
- Never claim Google governs agents on Azure or AWS in production. That capability is in Limited Preview.

### R-05 Model choice: OpenAI and Anthropic side by side, a router, GPT-6.2 on day one

**Microsoft's claim:**

- Foundry carries more than 11,000 models, with OpenAI and Anthropic frontier models side by side (MSFT-CLAIM) [30][4].
- The model router covers the "top 50" models and is "up to 65%" cheaper (MSFT-CLAIM) [2][30].
- GPT-6.2 Astra and Sol were announced as GA on day one (MSFT-CLAIM) [2].

**What is true:**

- GPT-6.2 is GA per the keynote and InfoQ, and priced on the Azure pricing page: Astra $8/$40 and Sol $2/$10 per million tokens, Global (FACT, M) [31][32].
- Claude list prices are identical on Foundry, Agent Platform and Anthropic's API: Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, Fable 5.2 $8/$40 (FACT, H) [33][34].
- On Artificial Analysis, GPT-6.2 Sol scores 57 at $1.01 per index task, against 54 at $3.16 for Gemini 4 Hydrogen and 55 at $10.02 for Sonnet 5.5 (INDEPENDENT, M) [35].
- OpenAI's exclusivity with Microsoft ended on 2026-04-27; AWS is the "exclusive third-party cloud distribution provider" for OpenAI Frontier. Google Cloud does not carry OpenAI's proprietary models (FACT, H) [36][37].

**What is missing:**

- The "up to 65%" router saving has no published baseline or independent test.
- Claude on Foundry is offered on Global and US Data Zone deployments only, and not to South Korean Enterprise accounts or CSP subscriptions (FACT, H) [38]. Foundry batch for Claude was not confirmed.
- The Azure price page lists no GPT-6.2 provisioned (PTU) row, so Microsoft's new latency SLA cannot be priced for GPT-6.2 (FACT, H) [32].
- Same-model cost differs by provider for unexplained reasons, and Google's endpoint was the dearest on every Artificial Analysis setting. Sonnet 5.5 Max: $8.91 per task on Azure against $14.47 on Google ($9.50 against $14.66 per success), with error rates of 6.2% and 1.3%. Sonnet 5.5 low effort: $0.48 against $1.03, with no errors on either. Opus 5.5 Max: $11.43 against $11.79 (INDEPENDENT, M) [39][40].

**Google's position:**

- OpenAI frontier models: **Structurally disadvantaged.** Deliberately concede (G-MS-11; re:Invent EX-08).
- Claude access: **At parity**, with batch ahead. Agent Platform sells batch at 50% of list on Sonnet 5.5, Haiku 5.5 and Fable 5.2, and at 62.5% of list on Opus 5.5 (FACT, H) [34].
- Measured Claude cost per task: **Insufficient evidence** until reproduced. The direction is against Google on every setting measured; the cause is unexplained (re:Invent P0-4).
- Routing: **Insufficient evidence.**
- Cost per task against GPT-6.2: **Behind but recoverable** (G-MS-16).

**Our rebuttal:**

- Outcome to measure: cost per resolved task per model on the customer's own prompts and cache pattern, net of the discounts and commitments it holds; the share of work that can run in batch.
- Strength: **Conditional.** Strong at list for Claude workloads with a batch share: Microsoft costs 1.32x in W1A; with no batch the two are level (ESTIMATE; confidence M on list, L on outcome, `12-workload-architectures.md`). Measured cost per task runs the other way, so test on both. A 24% Microsoft-only discount erases the gap. A buyer willing to contract with Anthropic directly can also get batch pricing there, which removes Google's edge. None where the workload needs OpenAI models. For own mid-tier models (W1B), Microsoft costs 1.33x at equal tokens (confidence L), but GPT-6.2 Sol has the stronger value signal on AA's index (57 at $1.01 per task against 54 at $3.16 for Gemini 4 Hydrogen). That index measures long agentic runs and does not translate into per-request cost.
- Offer Gemini 4 and Claude side by side, with batch. Ask that router savings be measured on the customer's traffic with quality held constant.

**Proof required:**

- [INPUT: Agent Platform Claude cost per task on production traffic, reproducing or refuting Artificial Analysis's Sonnet 5.5 provider gap (re:Invent PE-03, P0-4); accountable function: Cloud AI product management]
- [INPUT: Gemini cost per task against GPT-6.2 Sol on customer-representative tasks (G-MS-16); accountable function: Gemini model product management]
- [INPUT: enterprise-agreement and AI Flex Plan drawdown terms in target accounts; accountable function: Google Cloud sales finance]

**When not to use this rebuttal:**

- The customer requires OpenAI models. Concede.
- Interactive workloads with no batch share. The list prices are the same.
- Microsoft-primary accounts whose commitments erase a list-price lead.
- Do not cite the AA Claude gap as evidence for either provider until it is reproduced. Disclose it only as a reason to test on both, as C-02 does.

### R-06 Microsoft's own models: MAI Code 2, MAI Licensed Weights, Decision-1.1

**Microsoft's claim:**

- Microsoft AI released seven models at Ignite. MAI Code 2 delivers "98% of the performance of GPT-6.1 Sol at 40% of the price" (MSFT-CLAIM, no independent benchmark) [41].
- MAI Licensed Weights let customers tune a MAI model and run it in their own Azure tenancy. AT&T's tuned MAI model beat GPT-6.1 Sol at 1/50 of the cost (MSFT-CLAIM) [41].
- Microsoft-Decision-1.1, Copilot's router, is GA. The blog says "50x faster and 79x cheaper than GPT-6.1 Sol"; the stage recap says "10x faster and 200x cheaper" (MSFT-CLAIM; the two are inconsistent) [42][2].

**What is true:**

- MAI Code 2 is GA in GitHub Copilot; Foundry is "coming soon" (MSFT-CLAIM) [41].
- MAI-Code-2.1 ranks #13 on Arena WebDev, above Gemini 4 Hydrogen (provisional) (INDEPENDENT, M) [43].
- Decision-1.1 is built on Google's open Gemma 4 26B A4B (FACT, H) [42].
- Microsoft trains models of its own and holds a model and product IP license from OpenAI to 2032. "Microsoft has no model" is false.

**What is missing:**

- No MAI or Phi model has an Artificial Analysis index score.
- An independent audit puts MAI Code 2 at about 81% of Sol's list price, not 40%, and about 10% of Claude Opus 5.5's. The widely quoted "5% of Claude" relies on a 50% promotion that ends 2027-05-17 (INDEPENDENT, L) [44].
- One developer's replay test passed 8 of 20 tasks with MAI Code 2 against 13 of 20 for Opus 5.5 (INDEPENDENT, L) [44]. Microsoft AI says MAI Code 2 is "not tuned for long-horizon agentic work" (MSFT-CLAIM) [41].
- MAI Licensed Weights is Announced (undated), delivered through Microsoft's "Frontier Company" program (FACT, M) [41].

**Google's position:**

- First-party frontier models: **Ahead today, potentially temporary.** Gemini 4 holds LMArena text #1–3 (INDEPENDENT, M) [45]. This is a technical lead. It becomes commercial only through spend share: Gemini 3 Pro led AA at its November 2025 launch, and Google's share of enterprise LLM API spend still fell from 21% to 9% (INDEPENDENT, M; Menlo is an Anthropic investor) [109].
- Agentic and coding quality: **Behind but recoverable.** LMArena Agent Index: Claude Fable 5.2 1435.3, Opus 5.5 1350.7, Gemini 4 Neon 1313.3 (INDEPENDENT, M) [46]. G-MS-03, a Critical gap (re:Invent P0-6).
- Open access to the newest model: **Behind but recoverable.** Neon is GA but "available to verified enterprise customers in select regions" (FACT, H) [47]. G-MS-13 (re:Invent P0-3).

**Our rebuttal:**

- Outcome to measure: cost per resolved task on the customer's own evaluation set, at list price after any promotion ends.
- Strength: **Conditional.** As a proof standard it is strong: ask which independent index covers the model and what it costs after 2027-05-17. Google meets the first half: Gemini 4 is on Artificial Analysis and LMArena. It fails the second half for Neon, which is gated, and Gemini trails on agentic indices.
- In W2, scaling the merge rate by the replay result gives $72.33 per merged pull request with MAI Code 2, against $46.32 for Opus 5.5 on GitHub (ESTIMATE, L, `12-workload-architectures.md`). One test is a reason to measure, not evidence of a gap. Offer the customer a replay on its own repository.
- Do not argue with Decision-1.1. It shows Gemma is good enough for Microsoft to build on; it does not show Google earns anything from it.

**Proof required:**

- [INPUT: Gemini 4 Neon GA without gating, with published regions (re:Invent PE-02, P0-3; G-MS-13); accountable function: Cloud AI product management]
- [INPUT: date and target for Gemini agentic and coding scores (re:Invent EX-02, P0-6; G-MS-03); accountable function: Google DeepMind with Cloud AI product management]
- The customer's own replay of MAI Code 2, Gemini 4 Neon and Claude Opus 5.5 on its repository.

**When not to use this rebuttal:**

- The customer's own tests show MAI Code 2 is good enough for short tasks at its price.
- The customer cannot get Neon. Do not use a gated model as the comparator.
- Never say "Microsoft has no model of its own".

### R-07 Copilot value and price: GigaOm, E7, Copilot Credits

**Microsoft's claim:**

- A GigaOm study, commissioned by Microsoft per its blog, finds Copilot 84% cheaper than Claude and 63% cheaper than ChatGPT for everyday users (68% and 35% for advanced users) (MSFT-CLAIM) [5].
- E7 at $99 per user-month bundles Copilot, E5, Entra Suite and Agent 365 [25][48].
- Copilot Credits ($0.01 each) are the common currency for advanced features. The AI Flex Plan puts Copilot Credits, Foundry, GitHub AI and Security Copilot under one commitment (MSFT-CLAIM) [11][49].

**What is true:**

- List prices: Microsoft 365 Copilot $30; Copilot Business $21 ($18 promotion until 2026-12-31); E7 $99; Agent 365 $15. From 2026-07-01, E3 rose to $39 and E5 to $60 (FACT, H) [48][50].
- E7 costs about 6% less than E5 plus Copilot plus Agent 365 bought separately ($105) (ESTIMATE).
- Cowork, Code, Autopilot, Work IQ APIs and frontier models in Copilot Chat need Credits on top of the seat. An Autopilot agent carries 100 credits ($1) a month plus consumption (FACT, H) [11].

**What is missing:**

- GigaOm compares Copilot with standalone chat subscriptions. It does not answer the customer's question, which is the total cost per worker including the suite and metered credits.
- Credit consumption per user is not published. This study's range runs from about $1 to $45 per user-month depending on use (ESTIMATE, L, `11-msft-strategy.md`).
- Forrester reports customer confusion about whether they "needed to purchase all four products" (INDEPENDENT) [51].

**Google's position:**

- Price of AI in the suite: **Ahead today, potentially temporary.**
- Agent-suite seat price: **At parity.** For small firms, Gemini Enterprise Business from $21 against Copilot Business at $21; Business is limited to small firms (1–300 seats in one record, 1–500 in another). For enterprises, Gemini Enterprise Standard from $30 against Microsoft 365 Copilot at $30 (FACT, M) [24][48]. Never set $21 against $30.
- Enterprise-agreement bundling and one AI commitment: **Structurally disadvantaged** (G-MS-01, a Critical gap, provisional: the AI Flex Plan commits AI budgets at each enterprise-agreement renewal; IG-CC-01). The action plan makes the scope of a single AI commitment a P0 decision by 2027-01-04 (MS-D3).
- Price predictability: **Behind but recoverable** (G-MS-14; re:Invent P0-2).

**Our rebuttal:**

- Outcome to measure: total cost per knowledge worker per year, including the suite license, the AI seat and metered credits or overage; cost per accepted task.
- Strength: **Conditional.** Strong in Workspace estates and for small businesses: Microsoft costs 2.5x a seat including the suite at base, 2.29x at the $18 promotion and 1.68x on its $23.50 bundle offer (ESTIMATE, H on prices, W3B; a per-seat price ratio, acceptance assumed equal). On AI alone it is $21 against $0. Level in E3 estates: base case 1.00x. Google is cheaper only if Copilot Credit use exceeds Gemini overage, and Google does not publish its overage rates (W3A). None for E5-bound buyers: E7 costs 1.10x ($99 against $90 for E5 plus Gemini Enterprise) before its Entra Suite is valued, and about 9% off E7 erases that. If the Google buyer also needs Agent 365, Google costs more (0.94x, $99 against $105).
- Reframe the GigaOm number rather than attack it. Ask Microsoft for a 12-month credit forecast per user persona, and for what happens when a cap is reached.
- On value, Copilot's self-reported savings clear its break-even (6.9 minutes saved per user-week on both sides; ESTIMATE, W3A). No comparable evidence exists for Gemini. A customer pilot that measures both is the only basis for a claim.

**Proof required:**

- [INPUT: Gemini overage prices and typical overage per user persona in Workspace and Gemini Enterprise; accountable function: Workspace and Gemini Enterprise pricing]
- [INPUT: all Gemini Enterprise list prices on one public page (re:Invent CM-04); accountable function: Gemini Enterprise pricing]
- [INPUT: one AI commitment spanning Workspace, Gemini Enterprise and Agent Platform, with terms (IG-CC-01); accountable function: Google Cloud commercial]
- [INPUT: published 2027 price roadmap for Workspace and Gemini models (re:Invent CM-01, P0-2); accountable function: Workspace pricing with Cloud AI pricing]

**When not to use this rebuttal:**

- E5 and E7 buyers where Copilot is already in the enterprise agreement.
- Never claim Google is more predictable on price. Workspace list prices rose 17–22% when Gemini was bundled [52], and Gemini 3.6–3.8 Flash doubles on 2027-01-01 [23].
- Never claim Google is price-transparent for enterprises. Enterprise edition prices and overage rates are unpublished, and real-time spend caps are not shipped. Offer contractual price protection only once those prices are published (`09-action-plan.md` MS-CM-02).
- Never attack GigaOm for being commissioned. Google commissioned the Hypothesis Group study, which reports 54% of Gemini users rating ROI high against 39% for Copilot (GOOGLE-CLAIM) [1].

### R-08 GitHub as the home of coding agents

**Microsoft's claim:**

- GitHub has more than 225M developers, and more than 40% of pull requests began with an agent draft in September (MSFT-CLAIM) [53].
- Copilot Fusion is GA on all Copilot plans. Fusion Max is "within two points of Claude Opus 5.5 Max at half the cost" (MSFT-CLAIM) [53].
- Copilot Code brings coding agents to Microsoft 365 users, with GA planned for December (MSFT-CLAIM; Announced, dated) [4].

**What is true:**

- GitHub Copilot has 75M VS Code Marketplace installs, the largest base of any coding assistant (FACT, H) [54].
- GitHub Copilot moved to usage-based credits on 2026-06-01; Business is $19 with 1,900 credits and Enterprise $39 with 3,900 (FACT, H) [55][56].
- In W2, Microsoft wins on fit: 0.83x Google's AI and cloud cost per merged pull request, 0.98x in total, and 3 weeks to production against 8 (ESTIMATE, M, `12-workload-architectures.md`).
- GitHub lists Gemini 3.8 Flash and Gemini 4 Neon, Hydrogen, Carbon and Argon as GA in GitHub Copilot (FACT, H for the listing; which plans include them was not verified) [115]. Microsoft earns GitHub seat and credit revenue when developers use Gemini there.

**What is missing:**

- "Agent draft" is not defined, and no merge or rework rate was published.
- Developers choose tools by model lab. Stack Overflow 2026: Claude Code 65.5% of AI-tool users, GitHub Copilot 58.7% (INDEPENDENT, M) [57]. JetBrains: Copilot use at work fell from 29% to 21% [58]. Cursor passed $2B in annualized revenue (OTHER-CLAIM) [59]. Coding spend is moving to lab-built tools outside both hyperscalers.

**Google's position:**

- Code host: **Structurally disadvantaged.** Deliberately concede code hosting (G-MS-06).
- Coding-tool adoption: **Materially behind.**
- Developer-tool continuity: **Behind but recoverable.** Gemini Code Assist stopped selling on 2026-10-09 [60]; Gemini CLI, Jules and Firebase Studio are being sunset [61][62][63]. Antigravity is Google's single coding product [60][64]; it had 2.4M weekly active users in July 2026 (GOOGLE-CLAIM) [65]. G-MS-07.
- Multi-model orchestration: **At parity.**

**Our rebuttal:**

- Outcome to measure: cost per pull request merged without rework, and review minutes per pull request.
- Strength: **None today** in GitHub-centric estates. Concede.
- Redirect to model consumption inside whatever tool developers use, GitHub Copilot included. In W2, Antigravity on API consumption without a Gemini Enterprise seat is 6% cheaper on AI and cloud (1.06x). The result also flips if GitHub charges Opus credits at 1.3x API list or more (ESTIMATE, M).
- Review time dominates. In W2, review costs about $2.0M a month; across W2, W4 and W6 the AI and cloud bills are $0.02M to $0.59M (ESTIMATE). A model that saves one minute of review per attempt is worth more than any token difference.

**Proof required:**

- [INPUT: Gemini's terms, token share and revenue inside GitHub Copilot (G-MS-06); accountable function: Cloud AI partnerships]
- [INPUT: a public Antigravity continuity commitment for the longer of 36 months or the customer's current contract term plus 12 months, written into contracts (`09-action-plan.md` MS-P0-1; G-MS-07); accountable function: Antigravity product management]
- [INPUT: Antigravity merge rate and review time on customer repositories; accountable function: Antigravity product management]

**When not to use this rebuttal:**

- GitHub-standardized buyers, always.
- Never present Gemini Code Assist as Google's answer.
- Never cite GitHub's metered-billing backlash. Google retired four developer products in the same year.

### R-09 Contractual guarantees: 99.9% availability and a financially backed latency SLA

**Microsoft's claim:**

- Foundry Models sold by Azure and Foundry Agent Service carry a 99.9% availability SLA. From December 2026 Microsoft adds a financially backed latency SLA: at least 99% of minutes at or above the model's tokens-per-second target, for Provisioned Managed and Priority Processing deployments (FACT, H) [66][4].

**What is true:**

- Both terms are in Microsoft's December 2026 SLA document (FACT, H) [66].
- Google's Gemini Online Inference SLA is 99.5%, with credits of 10%, 25% and 50%. Google's provisioned-throughput latency SLO names only Gemini 2.5 models (FACT, H) [67].
- Microsoft's latency SLA is a real step that Google has not matched for Gemini 4 (FACT, H).

**What is missing:**

- Per-model tokens-per-second targets are not published, and the latency credit is 10% (FACT, M) [66].
- The latency SLA covers only provisioned and priority deployments, and the price page shows no GPT-6.2 provisioned row, so GPT-6.2 coverage is not shown [32].
- Claude on Foundry is billed through Azure Marketplace and may sit outside the 99.9% "Foundry Models sold by Azure" term (FACT, M) [38][66].
- Neither vendor has a verified latency term on its current flagship (FACT, M).
- An SLA is a credit, not capacity. Microsoft said in October that "customer demand continues to exceed available supply" (MSFT-CLAIM, H) [16]. Quota on both clouds is tiered and neither is assured capacity [68][69].
- Microsoft 365 Copilot's SLA is 99.5% [66]. The November outage lasted about 24 hours [12]. Microsoft's "Code Red" one-hour target is internal, not an SLA [70].

**Google's position:**

- Availability and latency commitments: **Behind but recoverable** (G-MS-17).
- Reliability record: **Ahead today, potentially temporary.** No Google incident of comparable length to the November outage was found in 2025–26. Google had a global Service Control incident of about 3 hours on 2025-06-12 (FACT, H) [71]. One bad incident would erase the lead.
- Quota headroom: **Insufficient evidence.**

**Our rebuttal:**

- Outcome to measure: outage exposure and quota headroom on the customer's critical path, with the contractual credit as a secondary term.
- Strength: **None today** on contract terms. The fix is policy, and it is already in the re:Invent plan: P0-1 (PE-01: publish limits and 429 rates, and match 99.9% for committed capacity) and P0-3 (PE-02: extend the latency SLO to Gemini 4). G-MS-17 adds one new element: make the latency term financially backed.
- With customers, use only the neutral resilience question in the outcome rule, asked of every vendor.

**Proof required:**

- [INPUT: 99.9% availability SLA for committed Gemini capacity on Agent Platform (re:Invent PE-01, P0-1); accountable function: Cloud AI product management with Cloud legal]
- [INPUT: financially backed latency SLA covering Gemini 4 on Provisioned Throughput (re:Invent PE-02, P0-3; G-MS-17); accountable function: Cloud AI product management]
- [INPUT: Agent Platform 429 rate at peak, by model and tier, that Google will disclose to customers; accountable function: Cloud AI site reliability engineering]

**When not to use this rebuttal:**

- With customers, until Google's terms exist.
- Never cite Microsoft's outage as a reason to choose Google.
- Never claim Google has more capacity. Both companies say they are supply constrained.

### R-10 Microsoft's silicon: Maia 200, Maia 300, Cobalt 200

**Microsoft's claim:**

- Maia 200 has served Copilot, Teams, Cowork and MAI models since January 2026, with "up to 1.7x more tokens per watt" and "30% better performance per dollar" (MSFT-CLAIM) [72].
- Maia 300 reaches production in 2027 and will scale to multi-gigawatt deployments as "the primary inference system for Microsoft products" (MSFT-CLAIM) [73][74].
- Cobalt 200 is GA in 14 regions, with 23 targeted by end-2026 (FACT, H) [75].

**What is true:**

- Maia 200 runs Microsoft's own services (MSFT-CLAIM, H that it was said).
- Cobalt 200 is GA (FACT, H) [75].
- Owning inference silicon can lower Microsoft's own serving cost for Copilot. That helps Microsoft's margins, not directly a customer's bill.

**What is missing:**

- Maia 200 has no rentable SKU and no price; the SDK is in preview (FACT, H) [72].
- No independent measurement exists: no MLPerf, InferenceX or Artificial Analysis entry. No Maia result exists in any MLPerf round (FACT, H) [76].
- Maia 300's "40% more tokens per megawatt" uses an unnamed baseline [74].
- The previous generation slipped: production of the Maia successor was reported delayed by six months or more (INDEPENDENT, M) [77].
- Foundry and GitHub Copilot on Maia "by end of year" is open.

**Google's position:**

- Rentable custom accelerator: **Structurally ahead.** Ironwood has been GA since 2026-03-31, at $12.00 per chip-hour on demand and $5.40 on a 3-year commitment (FACT, H) [78].
- Scale-up domain: **Ahead today, potentially temporary.** An Ironwood pod is 9,216 chips against 72 GPUs in a GB200 NVL72 domain (FACT, H) [79]. Its value for MoE training and serving is unproven: GB300 NVL72 systems matched Ironwood on MLPerf's MoE benchmark [76].
- Maia inference performance: **Insufficient evidence.**
- Next-generation silicon: **Insufficient evidence.** TPU 8t and 8i were announced for "GA later this year" and are not verified as GA (FACT, H) [80].
- General-purpose Arm CPUs (Cobalt against Axion): **At parity.**

**Our rebuttal:**

- Outcome to measure: accelerator cost per million output tokens at the customer's latency target, or per training run at measured utilization, and chip-hours obtainable by region and start date.
- Strength: **Strong** on rentability and measurability. A customer can rent Ironwood at a published price and check an independent training result. Maia is used for Microsoft's own services and can be neither rented nor independently checked.
- Ask three questions of every accelerator claim: can we rent it, at what published price, and with which independent benchmark?
- Do not argue Cobalt. It is at parity.

**Proof required:**

- [INPUT: TPU 8t and 8i GA date, zones and prices that can be stated publicly, or a public reset by 2026-12-31 (re:Invent P0-5, EX-03, CM-05); accountable function: Cloud TPU product management]
- [INPUT: Ironwood MLPerf Inference submission plan (re:Invent PE-11, verifiable silicon numbers); accountable function: Cloud TPU product management]
- [INPUT: Ironwood capacity available to customers without anchor-lab commitments, by region and quarter; accountable function: Cloud TPU capacity planning]

**When not to use this rebuttal:**

- If TPU 8 misses 2026-12-31 without a public reset. Microsoft can then turn the same proof standard on Google.
- CUDA-bound customers: porting cost hides inside the price comparison.
- Customers who need accelerators outside the US. Ironwood's public zones are in us-central1, with London listed on the price sheet only (FACT) [78].
- Never quote TPU 8 numbers.

### R-11 Microsoft's scale: the largest MLPerf run, the GB200 fleet, record capex

**Microsoft's claim:**

- Azure ran the joint-largest submission in MLPerf Training v6.1: 10,240 GB200 GPUs, 2.36 minutes on DeepSeek-V3 671B (FACT, H) [76][81].
- Microsoft "added more datacenter capacity in 18 months than in Azure's first decade" (MSFT-CLAIM, no figure) [82].
- Capex including finance leases was $45.2B in FY27 Q1 (FACT, H) [16].

**What is true:**

- The MLPerf submission is a fact (FACT, H) [76].
- Azure publishes a GB200 list price: $27.04 per GPU-hour on demand and $11.90 on a 3-year reservation (FACT, H) [83]. Google does not publish one for its GB200 instances [84].

**What is missing:**

- In the same round, Ironwood ran 8,192 chips in 1.70 minutes (result 6.1-0026). That is about 42% fewer accelerator-minutes (8,192 × 1.70 against 10,240 × 2.36; FACT, H for the times; ESTIMATE, M for the ratio, which MLCommons does not endorse). At list prices Ironwood is about 2x cheaper before any efficiency credit, and up to 3.8–3.9x if the MLPerf ratio carries over (ESTIMATE, L: list prices, different chip counts, and no one rents 10,000 accelerators on demand) [76][85].
- NVIDIA's own GB300 run (10,240 GPUs, 1.38 minutes) was level with Ironwood: about 235.5 accelerator-hours against 232.1 (FACT, H for the times) [76]. The lead is over Azure's GB200 generation, not over NVIDIA's current one. Azure already deploys GB300 at volume and publishes no GB300 price (MSFT-CLAIM for the volume) [83], so the lead is Transient to Medium; a durable lead depends on TPU 8t.
- Microsoft cut its calendar-2026 capex guide from about $190B to about $170B, citing delayed third-party capacity, and pulled back from some neocloud contracts [16][86]. That is pacing, not weakness.

**Google's position:**

- MLPerf training efficiency: **Ahead today, potentially temporary**, over Azure's GB200 fleet; at parity with NVIDIA's GB300.
- Obtainable capacity: **Insufficient evidence.** Both companies say they are supply constrained.
- Published NVIDIA Blackwell price: **Behind but recoverable** (G-MS-23).

**Our rebuttal:**

- Outcome to measure: cost per training run at the customer's measured utilization, and chip-hours obtainable by region and start date.
- Strength: **Conditional.** For pre-training, Microsoft costs 3.58x at 1-year list: 2.06x is Azure's GB200 list price against Ironwood's, and 1.74x is one MLPerf ratio applied to a different job. At NVIDIA GB300 efficiency it is 2.09x (ESTIMATE, L, `12-workload-architectures.md` W7A). A 72% Microsoft-only discount erases the gap, or 51% with no MLPerf credit. Fine-tuning on H200 is a draw ($10.60 per GPU-hour on both, W7B).
- The size of a submission is not the cost of a run. Ask for accelerator-minutes and list cost on the same benchmark.

**Proof required:**

- [INPUT: a published list price for Google's GB200 instances (G-MS-23); accountable function: Compute pricing]
- [INPUT: Ironwood capacity above 2,048 chips available to the customer, with lead time; accountable function: Cloud TPU capacity planning]
- The customer's own utilization on both platforms, from a paid proof of concept.

**When not to use this rebuttal:**

- CUDA workloads, fine-tuning and customers who want GB200 at a published price.
- Once Azure submits GB300 or Vera Rubin results, re-check before use.
- Never say Microsoft is capacity constrained, and never claim Google has more capacity.

### R-12 Security for the agentic era: Perception, Defender, the Secure Future Initiative

**Microsoft's claim:**

- Microsoft Perception is GA, with six specialist security agents: alert triage, attack investigation, detection authoring, threat intelligence, reconnaissance and posture (MSFT-CLAIM for performance) [26].
- The triage agent handles about 80% of alerts, and the cost of finding a vulnerability fell from $300,000 to under $5 (MSFT-CLAIM, M) [26].
- The Secure Future Initiative is the foundation for securing agents [87].

**What is true:**

- Perception and Defender's local-agent protection are GA (FACT, H) [26][4].
- Entra, Intune, Defender and Purview are already deployed across most large Microsoft estates. That is distribution.
- Three Copilot data-exfiltration chains (EchoLeak, Reprompt, SearchLeak) were found since June 2025, all fixed and none exploited in the wild (FACT, H) [88].

**What is missing:**

- No independent comparison of SOC agents exists. Performance figures are Microsoft's.
- The July 2026 Secure Future Initiative report is self-reported: 3 of 18 objectives at target, 3 nearing it, 12 with significant progress (MSFT-CLAIM) [87].
- Purview's data-governance products retire on 2027-11-12 in favor of OneLake catalog governance, with no automatic migration announced (FACT, M) [4].

**Google's position:**

- Workforce identity, endpoint management and data governance: **Structurally disadvantaged** (G-MS-05, G-MS-09).
- SOC agents: **Insufficient evidence.** Google Security Operations' triage and investigation agent is GA (GOOGLE-CLAIM, M) [29].
- Cloud security posture across clouds: **Insufficient evidence.** Wiz covers multicloud estates (FACT, H) [89].
- Agent identity: **Behind but recoverable.**

**Our rebuttal:**

- Outcome to measure: time to detect and contain on a replay of the customer's own incidents; the share of agents covered by label and DLP enforcement; cost per protected user including the E5 or E7 uplift.
- Strength: **None today** on identity, endpoints and data governance in Microsoft estates. Deliberately concede them (G-MS-05, G-MS-09).
- Position Google as complementary: Wiz and Google Security Operations across a multicloud estate, federated to Entra ID [90], and Model Armor screening prompts and responses [91].

**Proof required:**

- [INPUT: Google Security Operations agent results on a customer incident replay; accountable function: Google Security Operations product management]
- [INPUT: GA status of Wiz coverage for Copilot Studio and Agent 365-registered agents; accountable function: Wiz product management]
- [INPUT: Purview-label honoring in Gemini Enterprise (G-MS-09); accountable function: Gemini Enterprise product management]

**When not to use this rebuttal:**

- E5 and E7 estates where security is already bundled.
- Never say "Google is more secure". Agent Studio App Builder needed two SSRF fixes in 2026, the second requiring customers to regenerate apps (FACT, H) [28].
- Never cite EchoLeak, Reprompt or SearchLeak. All were fixed.

### R-13 Sovereign cloud: Foundry Local and GitHub Enterprise Local

**Microsoft's claim:**

- Sovereign Private Cloud brings Foundry Local on Azure Local and GitHub Enterprise Local to customer hardware, connected or fully disconnected (MSFT-CLAIM) [92][31].
- Microsoft 365 Copilot offers in-country data processing to 15 countries (MSFT-CLAIM) [93].

**What is true:**

- Foundry Local runs open and local models on premises, connected or disconnected (FACT, M) [92].
- Microsoft processes a current frontier model (gpt-5.6-sol) in country on pay-as-you-go in Australia East, and its APAC Data Zone keeps processing within Asia Pacific. Google has no APAC bloc (FACT, H) [95].

**What is missing:**

- The GA status conflicts. InfoQ, citing an MVP newsletter, reports both products GA; Microsoft Learn still labels GitHub Enterprise Local as preview (FACT, H) [31][94].
- Foundry Local runs open models, not OpenAI's frontier models, on customer premises.
- Microsoft 365 Copilot in-country processing for Japan moved from end-2025 to 2028; Malaysia was dropped (FACT, H) [93].
- No GPT-6.x model can be deployed in country anywhere in APAC (FACT, H) [95].

**Google's position:**

- Sovereign and air-gapped AI: **Ahead today, potentially temporary.** Gemini on Google Distributed Cloud air-gapped has been GA since 2025-08-28 and runs on customer premises (FACT, H) [96][97]. Which Gemini generation runs air-gapped was not confirmed. Microsoft could close this within 6–12 months if it chooses.
- In-country agent suite in Japan: **Ahead today, potentially temporary.** Gemini Enterprise has in-country locations in Japan, India and Singapore, GA with an allowlist (FACT, H) [98]. They run Flash-class models; Gemini 4 and grounding route to the global location, and Gemini 2.5 Pro was removed from the Japan location on 2026-10-20 (FACT, H) [14][98]. This is a lead for the agent suite, a different product from frontier model APIs.
- Residency surcharges: **Ahead today, potentially temporary.** Non-global endpoints cost +10% for Gemini and Claude on Agent Platform; GPT-6.x EU Data Zone costs 1.2x Global (FACT, H) [23][34][32].
- EU sovereignty for suite AI: **Behind but recoverable.** Gemini features are excluded from Workspace's Data Region Edition (FACT, M) [99]. G-MS-21.
- Sovereign coding assistant: **Insufficient evidence.** Google has no coding appliance.
- Newest-model processing inside APAC: **Behind but recoverable.** Neon is on global, US and EU endpoints only [47]. The only Gemini 4 model processed in country in APAC is Argon in Singapore, on Single Zone Provisioned Throughput (FACT, H) [110].

**Our rebuttal:**

- Outcome to measure: residency (which model, processed where, at what premium, at which stage) and time to production for the on-premises stack.
- Strength: **Conditional.** Strong for AI on customer premises and for the agent suite in country in Japan. None for a sovereign coding appliance or for EU suite AI.
- For EU regulated work on an E5 estate, cost is a draw and Microsoft wins on fit, with 10 weeks to production against 14 (ESTIMATE, M, `12-workload-architectures.md` W6).

**Proof required:**

- [INPUT: Google Distributed Cloud air-gapped price, lead time and SLA (re:Invent CM-03); accountable function: Google Distributed Cloud product management]
- [INPUT: date for Gemini in Workspace's Data Region Edition (G-MS-21); accountable function: Workspace product management]
- [INPUT: Gemini 4 in-country processing plan for Japan, India and Australia (G-MS-19); accountable function: Cloud AI product management]
- [INPUT: EU sovereign-partner coverage for the sovereign play (re:Invent GT-04); accountable function: Google Cloud sovereign cloud go-to-market]

**When not to use this rebuttal:**

- EU E5 estates where fit decides.
- Customers who need an on-premises coding assistant.
- Customers who need the newest model processed in country in APAC. Neither vendor offers it.

### R-14 Fabric, OneLake and HorizonDB as the data foundation for agents

**Microsoft's claim:**

- Azure HorizonDB, Microsoft's own cloud-native PostgreSQL engine, is GA, "8x faster" (MSFT-CLAIM, no baseline), with LSEG in production [100].
- Fabric and OneLake hold the data agents use, with Fabric IQ inside Microsoft IQ. Fabric had more than 40,000 paid customers (MSFT-CLAIM) [18][22].

**What is true:**

- HorizonDB is GA with one named production customer (FACT, H) [100].
- Power BI and Fabric sit inside the Microsoft 365 estate. That is distribution.

**What is missing:**

- "8x faster" has no stated baseline.
- Reports conflict on whether HorizonDB customer-managed keys are GA or preview [100][101].
- HorizonDB AI features and Fabric's data-engineering agent are in preview (FACT, H) [4].

**Google's position:**

- AI inside the warehouse: **Ahead today, potentially temporary.** BigQuery AI functions and the Data Engineering Agent are GA (FACT, H) [102].
- Cross-cloud lakehouse: **At parity.** BigQuery cross-cloud queries reached GA on 2026-11-25 (FACT, H) [102].
- Operational databases with AI: **At parity.** AlloyDB AI is GA (FACT, H) [103].

**Our rebuttal:**

- Outcome to measure: cost per answered question or agent run over the customer's data, including data movement, and time to production.
- Strength: **Conditional** on where the data lives. Data in BigQuery: Microsoft costs 1.32x, with 16 weeks to production against 8 (W8A). Data in Fabric: Google costs 1.30x, with 8 weeks against 16 (W8B). Querying Fabric data in place with BigQuery cross-cloud narrows the gap to 1.15x at 1% egress (ESTIMATE, M, `12-workload-architectures.md`).
- Agents should go to the data. Do not sell a migration to win an agent.

**Proof required:**

- [INPUT: BigQuery cross-cloud pricing for OneLake and ADLS data (re:Invent CM-06); accountable function: BigQuery pricing]
- [INPUT: AlloyDB against HorizonDB at matched cost on a published workload; accountable function: Cloud databases product management]

**When not to use this rebuttal:**

- Fabric and Power BI estates.
- Never call "8x faster" false. Say no baseline was given.

### R-15 Microsoft is open: Salesforce in Copilot, Genesys, business plugins for ChatGPT and Claude

**Microsoft's claim:**

- Satya Nadella: "Apps are just plugins to Copilot." Salesforce comes into Copilot, Sales Cloud into Teams, with zero-copy data in Fabric (MSFT-CLAIM) [104].
- Contact Center Intelligence is GA. It layers Microsoft voice and digital agents over Genesys and other contact-center platforms instead of replacing them (FACT, H) [104].
- Business plugins can be used by ChatGPT and Claude (MSFT-CLAIM) [22].

**What is true:**

- Contact Center Intelligence and the Dynamics plugins are GA (FACT, H) [104].
- Integrating rather than displacing is a real strength. It lowers the cost of choosing Microsoft.

**What is missing:**

- Salesforce in Copilot is in preview and Sales Cloud in Teams is a pilot. It is not GA (FACT, H) [104].
- The Work IQ plugins for OpenAI and Anthropic are GA claimed, unconfirmed (see R-03).
- Microsoft names ChatGPT and Claude, not Gemini, as plugin consumers.

**Google's position:**

- Business applications: **Structurally disadvantaged** (G-MS-18).
- Contact center: **Insufficient evidence.**
- Partners: **Insufficient evidence.** Agentforce Sales agents have been GA inside Gemini Enterprise since 2026-09-15 (OTHER-CLAIM) [105].

**Our rebuttal:**

- Outcome to measure: time to production for an agent that reads and writes the customer's CRM; cost per contained contact.
- Strength: **None today** on business applications. For voice, Google leans ahead on AI cost (Microsoft 2.63x, on one AA-measured price), but total cost is a draw (1.03x) because containment dominates. Microsoft's GA GPT-Realtime-2.1 mini tier was not priced; confidence L (`12-workload-architectures.md` W4).
- Match openness with openness: Agentforce in Gemini Enterprise, and A2A, which Google authored. Ask whether Gemini Enterprise can consume Microsoft's business plugins.

**Proof required:**

- [INPUT: Gemini Enterprise access to Dynamics and Microsoft business plugins; accountable function: Gemini Enterprise partnerships]
- [INPUT: CX Agent Studio containment rates at named customers; accountable function: Customer Engagement Suite product management]
- [INPUT: dated SAP, Workday and ServiceNow agent integrations (G-MS-18); accountable function: Google Cloud partner engineering]

**When not to use this rebuttal:**

- Dynamics estates.
- Never call Microsoft closed, and never call the Salesforce integration vapor. It is a preview and a pilot, and should be described that way.

### R-16 Azure growth and commercial RPO

**Microsoft's claim:**

- Azure revenue was $33.2B in FY27 Q1, up 48% in constant currency, with 49–50% guided for Q2. Commercial RPO was $677B, up 73% (FACT, H) [106][16].

**What is true:**

- All of it (FACT, H). Microsoft beat its Azure guide in each of the last four quarters.

**What is missing:**

- About 45% of the $625B RPO at December 2025 came from OpenAI (FACT, H) [107].
- Microsoft Cloud gross margin fell from 68% to 66% and is guided to about 65%, which management attributes to AI infrastructure and the mix shift to Azure (FACT, H) [16].
- Google Cloud grew 103% in Q3 2026 to $30.7B, with a $561B backlog (FACT, H) [108]. Its revenue includes Workspace and TPU system sales, and Anthropic-linked TPU deals may be up to about 55% of the backlog (ESTIMATE, L, upper bound). Concentration exists on both sides.

**Google's position:**

- Not a capability. Backlog concentration on a frontier lab: both sides. Never compare Microsoft Cloud with Google Cloud as like for like.

**Our rebuttal:**

- Outcome to measure: none with customers.
- Strength: **Internal context only.** Google Cloud is winning the infrastructure P&L and losing the model-vendor contest (Menlo: Google's share of enterprise LLM API spend fell from 21% to 9%; INDEPENDENT, M; Menlo is an Anthropic investor; fieldwork 8–26 September 2026, before Gemini 4) [109]. Say both.

**Proof required:**

- [INPUT: share of Google Cloud backlog tied to anchor AI labs, for internal risk review; accountable function: Google Cloud finance]

**When not to use this rebuttal:**

- With customers, always.
- Never suggest Microsoft is financially weak or dependent on OpenAI for its survival.

## Customer-facing version

This section is written for customers. Account teams may adapt the wording but must not add claims. Each item gives the question the customer should ask every vendor, what to measure, and what Google can show today with public evidence. Prices are list prices as of 2026-12-05 and must be re-checked on the day.

### C-01 AI where your people already work

- **Evaluation question:** What will AI cost per knowledge worker per year, including the productivity-suite license, the AI seat and any metered consumption, and what share of AI-assisted tasks do our employees accept?
- **What to measure:**
  - Total cost per knowledge worker per year at your own usage, for each user persona.
  - Accepted tasks per user-week in a pilot, measured the same way for every vendor.
  - Weeks to production, including identity and data-governance setup.
  - Retention, eDiscovery and audit of AI interactions in your existing tools, for each vendor.
  - One resilience question for every vendor, Google included: what was the longest outage of the assistant and the services it depends on (identity, mail, gateways) in the past 24 months, and what changed afterward?
- **What Google can demonstrate today:**
  - Gemini is included in Google Workspace Business editions, for up to 300 users: Starter $7, Standard $14 and Plus $22 per user-month on annual plans [13].
  - Gemini Enterprise for agents and search: Business from $21 per seat-month for small firms, and Standard from $30 [24].
  - For Microsoft 365 estates, Gemini Enterprise reads SharePoint, OneDrive, Outlook and Teams content through a Microsoft 365 data store (GA since 2026-11-19), with sign-in federated to Microsoft Entra ID [14][90].
  - Known limits today: no Outlook, Teams or Office add-in; no public commitment yet to honor Purview sensitivity labels, encryption and DLP when Gemini Enterprise reads content that stays in Microsoft 365; Google lists over 100 connectors, Microsoft over 350 [14][24][22]. Adding Gemini Enterprise adds a supplier to your third-party-risk program; measure that time separately. Your Microsoft 365 suite already includes Copilot Chat [48].
  - For comparison, Microsoft's published list prices: Microsoft 365 Copilot $30 per user-month and Copilot Business $21, with Copilot Credits at $0.01 for features such as Cowork and Autopilot [48][11]. Ask each vendor for a 12-month consumption forecast for your personas.

### C-02 Model choice and cost per resolved task

- **Evaluation question:** Which models will we run, and what will each cost per resolved task, net of the discounts and commitments we actually hold on each cloud?
- **What to measure:** cost per resolved task by model, on your own prompts and cache pattern, on each cloud; the share of your work that can wait for batch processing; tokens per minute available on day one and the time to raise them.
- **What Google can demonstrate today:**
  - Claude list prices are the same on Google Cloud, Microsoft Foundry and Anthropic's own API [33][34].
  - Agent Platform sells batch at 50% of list on Claude Sonnet 5.5, Haiku 5.5 and Fable 5.2, and at 62.5% of list on Opus 5.5 [34].
  - Gemini 4 and Claude are available side by side on Agent Platform.
  - Independent measurement found Claude cost per task lower on Azure than on Google's endpoint in every configuration measured, at maximum and low effort, with a higher error rate on Azure at maximum effort; the cause is unexplained [39][40]. Run your own prompts on both.
  - If your workload requires OpenAI's GPT-6.2 models, Microsoft Foundry offers them and Google Cloud does not.

### C-03 Claims about a vendor's own models

- **Evaluation question:** For each vendor's own model, which independent benchmark covers it, what will it cost after any launch promotion ends, and can we get access on general-availability terms in our region?
- **What to measure:** score on an independent index; task success on your own evaluation set; cost per task at the post-promotion list price; availability stage and regions.
- **What Google can demonstrate today:**
  - Gemini 4 models are scored on public independent indices. Gemini 4 Neon scores 62 on the Artificial Analysis index [35], and Gemini 4 holds the top three places on LMArena's text ranking as of 2026-12-04 [45]. Rankings move often.
  - Apply the same test to Gemini. On LMArena's Agent Index, Gemini 4 Neon trails Claude Fable 5.2 and Opus 5.5 [46], and Neon is available to verified enterprise customers in select regions [47].
  - A replay of your own tasks on each shortlisted model, at list price, settles the question better than any vendor figure.

### C-04 Governed agents across clouds

- **Evaluation question:** For each agent we run or plan, by location (Microsoft 365, Azure, Google Cloud, AWS, developer laptops), which controls are generally available today: discovery, identity, policy enforcement at runtime and audit?
- **What to measure:** the share of agents under runtime policy enforcement, not only inventoried; the stage of each control per location; the cost per governed agent or user.
- **What Google can demonstrate today:**
  - Agent Registry, Agent Gateway and Agent Observability have been GA on Gemini Enterprise Agent Platform since 2026-06-18, for agents running on Google Cloud [28].
  - Agent Gateway for agents on AKS and EKS is in limited preview, not GA [28]. Microsoft's discovery of agents on AWS and Google Cloud is also in preview [4].
  - Google Cloud sign-in federates to Microsoft Entra ID [90].

### C-05 Accelerator economics

- **Evaluation question:** Can we rent the accelerator, at what published price, with which independent benchmark, and how many chip-hours can we actually get, where and from when?
- **What to measure:** cost per million output tokens at your latency target, or per training run at your measured utilization; chip-hours available by region and start date; the effort to port your code.
- **What Google can demonstrate today:**
  - Public Ironwood prices: $12.00 per chip-hour on demand and $5.40 on a 3-year commitment [78].
  - An MLPerf Training v6.1 result: Ironwood trained DeepSeek-V3 671B on 8,192 chips in 1.70 minutes. In the same round, Azure ran 10,240 GB200 GPUs in 2.36 minutes, and NVIDIA ran 10,240 GB300 GPUs in 1.38 minutes, about the same accelerator-hours as Ironwood [76][85].
  - Ironwood pods of up to 9,216 chips in one scale-up domain; slices above 2,048 chips are arranged through the account team [79].
  - A paid proof of concept on your model, so the comparison uses your utilization rather than a vendor benchmark.

### C-06 Sovereign, on-premises and in-country AI

- **Evaluation question:** For each model we need, where is it processed (in country, in a regional bloc, or on our premises and disconnected), at what price premium, and at which stage?
- **What to measure:** processing location, stage and accreditation per model; the price premium over global processing; weeks to production for an on-premises stack.
- **What Google can demonstrate today:**
  - Gemini on Google Distributed Cloud air-gapped, GA since 2025-08-28, running on customer premises [96][97]. Ask which Gemini model version is available air-gapped.
  - Gemini Enterprise in-country locations in Japan, India and Singapore, GA with an allowlist [98]. In-country locations run Flash-class models; Gemini 4 and grounding route to the global location; Gemini 2.5 Pro was removed from the Japan location on 2026-10-20 [14].
  - Published residency terms for Agent Platform; non-global endpoints carry a 10% premium for Gemini and Claude [110][23][34].
  - Check each model by region. Neither Google nor Microsoft processes its newest frontier model in country anywhere in APAC today [47][95].

### C-07 Agents over your data

- **Evaluation question:** Where does our data live today, and what does it cost to run agents over it in place rather than moving it?
- **What to measure:** cost per answered question or agent run, including data movement; weeks to production; whether existing access policies carry over.
- **What Google can demonstrate today:**
  - BigQuery AI functions and the Data Engineering Agent are GA [102].
  - BigQuery cross-cloud queries reached GA on 2026-11-25, so agents can query data in other clouds in place [102].
  - AlloyDB AI is GA for operational data [103].
  - If most of your data is already in another vendor's platform, run the agents there or query in place. Moving data to win an agent rarely pays.

## Omitted from the customer version

For the internal reader. These claims are left out, in whole or in part, because Google cannot prove its position with public evidence, or because the only honest answer helps Microsoft.

| Claim | Why omitted | What would make it usable |
|---|---|---|
| R-02 Adoption claims | Google's own metrics are equally undefined; large-enterprise adoption is materially behind | Defined, comparable metrics from both sides, and referenceable 10,000-seat Gemini Enterprise customers on Microsoft 365 |
| R-03 Microsoft IQ grounding | Connector breadth favors Microsoft (350+ against "over 100"); the Microsoft 365 data store is two weeks old; no retrieval-quality evidence; Web IQ units not comparable | A shared retrieval-accuracy test on Microsoft 365 content and Purview-label honoring |
| R-04, estate-wide part | Agent 365 governs the Microsoft estate; both vendors' cross-cloud controls are in preview | Cross-cloud Agent Gateway GA and tested interoperability with Agent 365 and Entra Agent ID |
| R-05, OpenAI part | Structurally disadvantaged; conceded | None planned |
| R-07, E7 part | For E5-bound buyers, E7 costs 1.10x against E5 plus Gemini Enterprise, which about 9% off E7 erases; with Agent 365 added, Google costs more (0.94x); enterprise-agreement bundling is structurally disadvantaged | One AI commitment across Workspace, Gemini Enterprise and Agent Platform with published terms |
| R-08 GitHub and coding agents | Microsoft wins on fit and time to production; Google retired four developer products in 2026 | Published terms for Gemini inside GitHub Copilot, the contractual Antigravity continuity commitment (`09-action-plan.md` MS-P0-1) and measured merge rates |
| R-09 Contractual guarantees | Microsoft is ahead on availability terms and has a latency SLA Google lacks for Gemini 4, though its per-model targets are unpublished; using the outage would breach the handling rules | A 99.9% availability SLA for committed Gemini capacity and a financially backed latency SLA covering Gemini 4 |
| R-11, capacity part | Both companies say they are supply constrained; Google publishes no GB200 price | A published GB200 price and disclosed lead times for large Ironwood slices |
| R-12 Security | Identity, endpoints and data governance are structurally disadvantaged; SOC agents unmeasured | An independent SOC-agent comparison and Purview-label honoring |
| R-13, EU suite and coding part | Gemini is excluded from Workspace's Data Region Edition; no sovereign coding appliance | Gemini in the Data Region Edition |
| R-15 Partner openness | Business applications are structurally disadvantaged; contact-center evidence is weak | Dated SAP, Workday and ServiceNow integrations and named containment results |
| R-16 Azure growth and RPO | Not a customer outcome | Not applicable |

## Rebuttals Google should not use

These lines are tempting and will fail, because Google's own record invites the same charge or because the evidence does not hold. Facts in the table are labeled and sourced in the claim entries above; the ledger figures come from `04-promise-delivery-ledger.md`.

The rule behind the table: hold Microsoft to a public proof standard (GA date, regions, price, quotas, lifecycle commitment, independent benchmark) only where Google meets the same standard. Microsoft's distinctive weakness is verifiability: its ledger has more vendor-run claims as entries (21.3% UNVERIFIABLE), while Google's comparable claims sit outside its ledger, so the two rates are not directly comparable. Google's distinctive weakness is continuity. Press the first only with questions, never with assertions. Trade-off: avoiding these lines leaves some Microsoft weaknesses unchallenged in deals where they matter. Raise them only with customer-specific evidence. [INPUT: win and loss records where product churn, outages or model retirements decided the outcome; accountable function: Google Cloud competitive intelligence]

| Tempting line | Why it fails | Google's own record | Use instead |
|---|---|---|---|
| "Microsoft renames everything" | Both vendors rename often: Azure AI Studio became Microsoft Foundry, and Vertex AI became Gemini Enterprise Agent Platform | Agentspace became Gemini Enterprise; NotebookLM Enterprise was renamed twice | Ask both vendors for written lifecycle and migration commitments |
| "Copilot depends on OpenAI and Anthropic" | Anthropic sits on all three clouds; Microsoft holds an OpenAI IP license to 2032 and trains its own models | Google hosts Claude and supplies Anthropic with TPUs; Google's share of enterprise LLM API spend is 9% (Menlo, an Anthropic investor) [109] | Offer Gemini and Claude side by side, with batch (C-02) |
| "Microsoft stopped disclosing Copilot seats because adoption is failing" | Opacity is not evidence of failure | Google's "100M seats across all AI services" is undefined [20] | Pilot telemetry and references in the customer's industry |
| "Ignite was mostly previews and Frontier features" | Microsoft's median announcement-to-GA is 7.5 months, close to Google's 7–8; its slips cluster in Windows, capacity and partner commitments, not Azure platform GAs | Neon gated; TPU 8 GA unverified; cross-cloud Agent Gateway in Limited Preview | Compare stage with stage, product by product |
| "Google's pricing is transparent" | Enterprise edition prices and overage rates are unpublished, and real-time spend caps are not shipped | Workspace Enterprise and Gemini Enterprise Plus are priced by sales; Google changed prices and billing several times in 2026 [23] | Contractual price protection, once enterprise prices are published (`09-action-plan.md` MS-CM-02) |
| "Microsoft keeps raising prices" | Google raised its own | Workspace list prices rose 17–22% with Gemini [52]; Gemini 3.6–3.8 Flash doubles on 2027-01-01; failed long outputs billed since 2026-11-13; cache writes billed from 2027-01-12 [23] | Total cost per knowledge worker, measured on the day (C-01) |
| "GitHub's tooling keeps churning" | Google's coding line churned more in 2026 | Code Assist stopped selling 2026-10-09; Gemini CLI, Jules and Firebase Studio being sunset [60][61] | Nothing until Google publishes a continuity commitment (G-MS-07) |
| "The November outage shows Microsoft is unreliable" | One incident does not make a record, and one Google incident would erase the lead | A global Service Control incident of about 3 hours on 2025-06-12 hit Vertex and Workspace [71]; a Vertex budget alert fired 10 hours late on a $76k bill (OTHER-CLAIM) [111] | The neutral resilience question for every vendor (C-01) |
| "Copilot doesn't deliver productivity" | No measured result is not evidence of no result | No comparable public evaluation of Gemini exists | A pilot with acceptance measured on both |
| "GigaOm was paid for by Microsoft" | Google paid for its own | The Hypothesis Group study, commissioned by Google [1] | The customer's own cost per accepted task |
| "Microsoft has no model of its own" | Microsoft ships MAI models and holds OpenAI IP to 2032 | Gemini trails on agentic indices [46] | Cost per task on an independent index (C-03) |
| "Copilot's router runs on our Gemma" | True, but it earns Google nothing and invites the reply that Google's model is a commodity | Decision-1.1 is built on Gemma 4 26B A4B [42] | Say nothing |
| "Microsoft is capacity constrained" | Both companies say so | Google says it is supply constrained; Ironwood slices above 2,048 chips go through the account team [79] | Contractual capacity with stated tokens per minute |
| "Gemini is the best model" | Independent agentic and coding indices put Gemini behind | Neon 62 against Fable 65 on Artificial Analysis [35]; Agent Index 1313.3 against 1435.3 [46] | Cite the benchmark that matches the customer's task |
| "Google is more secure" | Unprovable | Two SSRF fixes in Agent Studio App Builder in 2026 [28] | Name the specific GA controls and their attestations |
| "Regulators will break up the bundle" | The CMA case is UK-only and decides on 2027-02-13 [112]; the EU DMA case concerns Azure, not Microsoft 365. Regulation raises the cost of restricting rivals, not of uniform pricing | Alphabet has its own exposure in search and ad tech | Say nothing; do not predict regulators |
| "Microsoft depends on OpenAI for its backlog" | Google's backlog has the same shape | Anthropic-linked TPU deals may be up to about 55% of Google Cloud's backlog (ESTIMATE, L) | Not a customer topic |
| "Microsoft's stack is fragmented" | The study's architectures need more Google services, not fewer | 47 Google services against 44 and 39 security boundaries against 33 (`12-workload-architectures.md`) | Time to production on the customer's workload |
| "Maia is vaporware" | Maia 200 runs Microsoft's own services | TPU 8 GA unverified as of 2026-12-05 | Ask whether it can be rented, at what price and with which benchmark, and only if TPU 8 is GA or publicly reset by 2026-12-31 (R-10) |

## Sources

1. Google Workspace vs Microsoft 365 AI report (Hypothesis Group, vendor-commissioned) — Google, 2026-01. https://services.google.com/fh/files/misc/gws_v_m365_ai_report_jan2026.pdf
2. Ignite 2026 keynote recap — Microsoft Azure Korea community, 2026-11-18. https://microsoft.github.io/azurekorea/ignite-2026-keynote-recap/
3. Nadella once again makes the case for Copilot as the OS for work — Reworked, 2026-11-20. https://www.reworked.co/digital-workplace/microsoft-ignite-nadella-once-again-makes-the-case-for-copilot-as-the-os-for-work/
4. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
5. Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work — Microsoft, 2026-11-17. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
6. More Models, One Copilot — Microsoft Copilot Blog, 2026-09-22. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/more-models-one-copilot/4559035
7. The State of Enterprise AI: Budgets Are Growing and Platform Lineups Remain in Flux — Morning Consult, 2026-08-03. https://morningconsult.com/articles/state-of-enterprise-ai
8. An evaluation of DWP's Microsoft 365 Copilot trial — UK Department for Work and Pensions, 2026-01-29. https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial/an-evaluation-of-dwps-microsoft-365-copilot-trial
9. Evaluating the impact of Microsoft Copilot in HMRC (Phase 3) — HM Revenue and Customs, 2026-07-09. https://www.gov.uk/government/publications/evaluation-report-phase-3-trial-of-microsoft-copilot/evaluating-the-impact-of-microsoft-copilot-in-hmrc
10. Microsoft 365 Copilot pilot: DBT evaluation report — UK Department for Business and Trade, 2025-09. https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report
11. Evolution of the Copilot pricing model — Microsoft Tech Community, 2026-09-25. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416
12. Microsoft 365 outage: Company exec lifts lid on the cascading failure that caused lengthy disruption — ITPro, 2026-11-16. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption
13. AI features and pricing updates for Google Workspace Business editions — Google, 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
14. Gemini Enterprise release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
15. Microsoft empowers more than 330,000 Volkswagen Group employees with Copilot — Microsoft Source, 2026-10-21. https://news.microsoft.com/source/2026/10/21/microsoft-empowers-more-than-330000-volkswagen-group-employees-with-copilot/
16. Microsoft FY27 Q1 earnings conference call — Microsoft Investor Relations, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
17. Infosys, TCS and Wipro scale Microsoft 365 Copilot to over 300,000 employees — Microsoft Source Asia, 2026-06-03. https://news.microsoft.com/source/asia/2026/06/03/infosys-tcs-and-wipro-scale-microsoft-365-copilot-to-over-300000-employees
18. FY26 Q4 earnings conference call — Microsoft Investor Relations, 2026-07-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4
19. Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
20. Alphabet 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
21. Tech Mahindra and Google Cloud Expand Strategic Partnership to Scale Agentic AI Across Global Enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
22. Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent
23. Agent Platform pricing: Gemini models — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/pricing
24. Gemini Enterprise — Google Cloud, 2026-12-05. https://cloud.google.com/gemini-enterprise
25. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026-05-01. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
26. Security for the agentic era, powered by Microsoft Perception — Microsoft Security Blog, 2026-11-17. https://microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception
27. Gartner First Take on Microsoft Agent 365 (abstract) — Gartner, 2026-03. https://www.gartner.com/en/documents/7567237
28. Gemini Enterprise Agent Platform release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
29. Next '26: Redefining security for the AI era with Google Cloud and Wiz — Google Cloud, 2026-04-22. https://cloud.google.com/blog/products/identity-security/next26-redefining-security-for-the-ai-era-with-google-cloud-and-wiz
30. What's new in Microsoft Foundry, Ignite 2026 — Microsoft Foundry Blog, 2026-11-24. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
31. Recap of Microsoft Ignite 2026: Copilot as the Work OS and Agent Governance — InfoQ, 2026-11-26. https://infoq.com/news/2026/11/microsoft-ignite-2026-recap
32. Azure OpenAI Service pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
33. Pricing — Claude API Docs — Anthropic, 2026-12-05. https://platform.claude.com/docs/en/about-claude/pricing
34. Partner models pricing — Google Cloud, 2026-12-05. https://cloud.google.com/model-garden/partner-models/pricing
35. LLM Leaderboard — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/leaderboards/models
36. The next phase of the Microsoft-OpenAI partnership — Microsoft, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
37. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
38. Compare hosting options for Claude models in Microsoft Foundry — Microsoft Learn, 2026-11-24. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison
39. Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
40. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/models/claude-opus-5-5/providers
41. Seven new world-class models at scalable price-performance — Microsoft AI, 2026-11-17. https://microsoft.ai/news/microsoft-ignite-2026/
42. Microsoft-Decision-1.1 is now generally available for fast, low-cost decision making — Microsoft, 2026-11-17. https://commandline.microsoft.com/microsoft-decision-model-ga/
43. Microsoft's MAI-Code-2.1 hits Arena's top 13 at 5% of Claude's price — AlphaSignal, 2026-11-25. https://alphasignal.ai/news/microsoft-s-mai-code-2-1-hits-arena-s-top-13-at-5-of-claude-s-price
44. MAI Code 2 is 96% of Opus 5.5, but 5% is a promo price — Botmonster, 2026-11-30. https://botmonster.com/ai/mai-code-2-is-96-of-opus-5-5-but-5-is-a-promo-price/
45. LMArena text results — Pydantic AI Model Registry, 2026-12-04. https://pydantic.dev/models/benchmarks/lmarena/
46. LMArena Agent Index — BenchLeader, 2026-12-05. https://www.benchleader.com/benchmarks/lmarena_agent_index
47. Gemini 4 Neon — Google Cloud, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
48. Microsoft 365 Copilot pricing — Microsoft, 2026-12-05. https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
49. Microsoft Copilot Credits Guide, December 2026 — Microsoft, 2026-12-01. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
50. Packaging and pricing updates for Microsoft 365 commercial suites — Microsoft, 2026-02-16. https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates
51. Microsoft Ignite 2026 — A Promise To Do Better — Forrester, 2026-11-24. https://www.forrester.com/blogs/microsoft-ignite-2026-a-promise-to-do-better/
52. Empowering businesses with AI — Google Workspace Blog, 2025-01-15. https://workspace.google.com/blog/product-announcements/empowering-businesses-with-AI
53. GitHub launches Copilot Fusion as agents start 40% of pull requests — The Next Web, 2026-10-28. https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents
54. GitHub Copilot — Visual Studio Marketplace, 2026-12-05. https://marketplace.visualstudio.com/items?itemName=GitHub.copilot
55. GitHub Copilot plans — GitHub, 2026-12-05. https://github.com/features/copilot/plans
56. Usage-based billing for organizations and enterprises — GitHub Docs, 2026-12-05. https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises
57. Stack Overflow Developer Survey 2026, Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
58. JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
59. Cursor has reportedly surpassed $2B in annualized revenue — TechCrunch, 2026-03-02. https://techcrunch.com/2026/03/02/cursor-has-reportedly-surpassed-2b-in-annualized-revenue
60. Gemini Code Assist sunset — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
61. An important update: transitioning Gemini CLI to Antigravity CLI — Google Developers Blog, 2026-05-19. https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
62. Google kills off Jules, its AI coding agent — TechRadar, 2026-11-02. https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to
63. Firebase Studio sunset and project migration — Firebase, 2026-12-05. https://firebase.google.com/docs/studio/migrating-project
64. Google Antigravity — Pricing — Google, 2026-12-05. https://antigravity.google/pricing
65. Q2 2026 earnings call: Remarks from our CEO — Google, 2026-07-22. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
66. Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, 2026-12-05. https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx
67. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
68. Azure OpenAI in Foundry Models quotas and limits — Microsoft Learn, 2026-12-05. https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits
69. Standard PayGo — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
70. Microsoft declares 'Code Red' after historic outage, internal memos show — Reuters via BNN Bloomberg, 2026-11-24. https://www.bnnbloomberg.ca/business/company-news/2026/11/24/microsoft-declares-code-red-after-historic-outage-internal-memos-show-reuters-exclusive/
71. Google Cloud Service Health incident ow5i3PPK96RduMcb1SsW — Google Cloud, 2025-06-12. https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
72. Maia 200: The AI accelerator built for inference — Microsoft, 2026-01-26. https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/
73. Microsoft to expand Azure Maia system to multi-gigawatt deployments — Microsoft, 2026-10-12. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
74. Microsoft plans multi-gigawatt rollout of next-gen Azure Maia AI accelerator racks — The Register, 2026-10-13. https://www.theregister.com/a/5302802
75. Azure Cobalt 200 VMs now available, proven on real workloads and built for the agentic era — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/
76. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
77. Microsoft delays production of Maia AI chip to 2026 – report — DatacenterDynamics, 2025-06-27. https://www.datacenterdynamics.com/en/news/microsoft-delays-production-of-maia-100-ai-chip-to-2026-report/
78. Cloud TPU pricing — Google Cloud, 2026-12-05. https://cloud.google.com/tpu/pricing
79. TPU7x (Ironwood) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/tpu/docs/tpu7x
80. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
81. NVIDIA and Microsoft Expand Accelerated Computing From Azure to Windows PCs — NVIDIA, 2026-11-19. https://blogs.nvidia.com/?p=100047
82. Microsoft Ignite 2026: What's new in Azure, the platform purpose-built for AI — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/
83. Azure Retail Prices API — Microsoft, 2026-12-05. https://prices.azure.com/api/retail/prices
84. Accelerator-optimized pricing — Google Cloud, 2026-12-05. https://cloud.google.com/products/compute/pricing/accelerator-optimized
85. MLPerf Training v6.1 results for Ironwood — Google, 2026-11-16. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus/
86. Microsoft pulls back from neocloud bets with Nscale, Nebius, IREN (summarizing Bloomberg) — AI News Weekly, 2026-11-05. https://aiweekly.co/alerts/microsoft-pulls-back-from-neocloud-bets-with-nscale-nebius-iren
87. Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative — Microsoft Security Blog, 2026-07-10. https://microsoft.com/en-us/security/blog/2026/07/10/securing-our-future-july-2026-progress-report-on-microsofts-secure-future-initiative
88. Microsoft 365 Copilot SearchLeak: one-click data exfiltration — The Next Web, 2026-06-15. https://thenextweb.com/news/microsoft-365-copilot-searchleak-one-click-data-exfiltration
89. Google completes acquisition of Wiz — Google Cloud, 2026-03-11. https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz
90. Configure Workforce Identity Federation with Microsoft Entra ID — Google Cloud, 2026-12-05. https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id
91. Model Armor — Google Cloud, 2026-12-05. https://cloud.google.com/security/products/model-armor
92. Advancing digital sovereignty with greater control and choice — Microsoft, 2026-10-20. https://blogs.microsoft.com/blog/2026/10/20/advancing-digital-sovereignty-with-greater-control-and-choice/
93. Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot (updated 2026-04-03) — Microsoft 365 Blog, 2025-11-04. https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
94. GitHub Enterprise Local overview — Microsoft Learn, 2026-12-05. https://learn.microsoft.com/azure/azure-sovereign-clouds/private/github-local/github-local-overview
95. Region availability for Foundry Models sold by Azure — Microsoft Learn, 2026-10-19. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability
96. Gemini is now available anywhere — Google Cloud, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
97. Sovereign cloud — Google Cloud, 2026-12-05. https://cloud.google.com/sovereign-cloud
98. Gemini Enterprise locations — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini/enterprise/docs/locations
99. 10 more announcements for Workspace at Next 2026 — Google Workspace, 2026-04-22. https://workspace.google.com/blog/product-announcements/10-more-announcements-workspace-at-next-2026
100. What's new in databases at Microsoft Ignite 2026: AI-ready data for apps and agents — Microsoft Tech Community, 2026-11-17. https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-databases-at-microsoft-ignite-2026-ai-ready-data-for-apps-and-agent/4570764
101. Microsoft Ignite Announcements Nov 2026 — SQLServerCentral, 2026-12-01. https://www.sqlservercentral.com/?p=5107146
102. BigQuery release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/bigquery/docs/release-notes
103. AlloyDB for PostgreSQL release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/alloydb/docs/release-notes
104. Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too — CX Today, 2026-11-18. https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce
105. Salesforce and Google Cloud unify infrastructure and agents — Salesforce, 2026-09-15. https://www.salesforce.com/ca/news/stories/salesforce-google-cloud-unify-infrastructure-and-agents/
106. FY27 Q1 earnings press release — Microsoft Investor Relations, 2026-10-28. https://www.microsoft.com/en-us/investor/earnings/FY-2027-Q1/press-release-webcast
107. Microsoft FY26 Q2 earnings conference call — Microsoft Investor Relations, 2026-01-28. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2
108. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
109. 2026: The State of Enterprise AI — Menlo Ventures, 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
110. Data residency (generative AI) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
111. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
112. Microsoft's business software ecosystem (case page) — UK Competition and Markets Authority, 2026-12-02. https://www.gov.uk/cma-cases/microsofts-business-software-ecosystem
113. Microsoft FY26 Q1 earnings conference call — Microsoft Investor Relations, 2025-10-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q1
114. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
115. Supported AI models in GitHub Copilot — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/reference/ai-models/supported-models
