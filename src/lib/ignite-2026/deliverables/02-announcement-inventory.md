# Complete announcement inventory

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

This document lists every announcement found for Microsoft Ignite 2026 (2026-11-17 to 11-20, San Francisco and online) and the weeks around it. It classifies each item by status, novelty and readiness, and pairs it with the Google Cloud capability it competes with. Nineteen items are assessed in depth against the eight questions in the study mandate.

**Bottom line.**

- Microsoft shipped a broad program, and more of its AI news is usable today than AWS's was at re:Invent. 59 of 123 announcements are GA. In the 69 model, Foundry, IQ, Copilot, business-app, agent-governance, coding and Windows items, 37 are GA (FACT, from the inventories).
- The GA list is long on packaging, routing and model supply. The agentic experiences shown on stage are not yet for sale: Autopilot, IQ business plugins, Workspaces, Today and Copilot Code are Frontier-only, and MAI Licensed Weights is undated. None of them has a full published price.
- The items that matter most to Google are about distribution and control, not models:
  - Copilot as the front door to Microsoft 365, Dynamics and Salesforce work, with Claude inside the seat;
  - Microsoft IQ and Agent 365 as the context and control layers, now reaching rival assistants and agents that run on Google Cloud;
  - one commercial commitment, the AI Flex Plan, across Copilot, Foundry, GitHub and Security Copilot.
- Most of Microsoft's strongest moves are distribution and packaging strengths built on the Microsoft 365, Entra, Defender, Windows and GitHub installed base. Its clearest technology and contract leads are narrower: a financially backed latency SLA for provisioned deployments (per-model targets and GPT-6.2 coverage not published), endpoint protection for local coding agents, and same-day access to both OpenAI and Anthropic frontier models.
- Microsoft's own models are credible at low price points and unproven at the frontier. No MAI model has an Artificial Analysis index score, and Copilot's request router is built on Google's open Gemma 4 model.

## How to read this

### Scope and sources

- **Window.** Announcements dated from about 2026-11-03 to 2026-12-05.
- **Pre-window items restated at Ignite** are counted and flagged "pre-window, restated":
  - the Copilot pricing model (09-25);
  - Agent 365 GA and Microsoft 365 E7 (05-01);
  - GitHub Universe: Copilot Fusion and Copilot for Enterprise packaging (10-28);
  - Maia 300 and the Maia 200 status (10-12);
  - the sovereignty package (10-20).
- Three sovereign items promised on 10-20 and delivered during Ignite week are flagged "pre-announced 10-20". They were four records before merging.
- **Venues.**
  - Opening keynote by Satya Nadella with Judson Althoff, 11-17. Nadella opened by apologizing for the Microsoft 365 outage of 12–13 November (FACT, H) [1].
  - The Book of News, in seven sections: Azure, Microsoft Foundry, GitHub, Microsoft Copilot, Microsoft Edge, Microsoft IQ, and Security/Windows [2].
  - Product blogs for Copilot, Microsoft AI, Foundry, Azure, Security, Windows, databases and Microsoft IQ.
  - Azure update notices, an NVIDIA press release (11-19) and sessions reported by trade press.
- **Primary inputs.** The study's three inventories:
  - AI, agents, Copilot, coding, Windows and business apps: 70 records.
  - Infrastructure, data, security, silicon, sovereign and regions: 68 records.
  - JAPAC: 6 records.
- **Cross-checks.** The Google portfolio briefs for this study and for re:Invent, the pricing brief, the independent-evidence brief, the Microsoft delivery ledger and the Microsoft strategy brief. No new web searches were run for this document, and no URL was re-fetched.
- **Source order.** Each row cites its Microsoft primary source first. Trade press and the community keynote recap appear where Microsoft published no primary page.

### Coverage limits recorded by the research

The shared search quota ran out during research. The inventories record these specific gaps:

- **No English keynote transcript.**
  - Stage numbers come from a Microsoft Korea community recap [3]. They are labeled MSFT-CLAIM with confidence M.
  - The recap also places the event at "Chase Field", which is wrong. Its details are used with care.
- **Pages that returned HTTP 403:** Windows Report (Claude Mythos 5.2 in Foundry), MSDynamicsWorld, the Fabric announcement blog, SecurityWeek, Petri, HPCwire and Redmond Magazine.
- **No Microsoft primary post found for:**
  - GPT-6.2 on Foundry. Its status rests on the keynote, InfoQ and the Azure pricing page.
  - Contact Center Intelligence. CX Today is the only source.
  - Foundry Local GA. InfoQ cites an MVP newsletter.
- **Missing commercial details.**
  - No price for Autopilot beyond its base fee, Workspaces, Copilot Code, Programmed Training, Foundry IQ Serverless, Windows 365 for Agents credits or Microsoft Perception.
  - Price pages were not checked for HorizonDB, Blob Turbo or Fabric HorizonDB. Cobalt 200's price comes from the Azure Retail Prices API record in the silicon brief [18].
  - The Azure provisioned-throughput table has no GPT-6.2 row.
- **Items not found or not covered.**
  - No Copilot Studio post. Power Platform was not captured.
  - No status was found for Microsoft Agent Framework, Researcher, Analyst, Agent Mode or Notebooks.
  - No in-window news was found for Sora, the o-series, xAI, Mistral, DeepSeek, Cohere or Phi models.
  - Windows MCP and Recall were not mentioned in the Windows post.
  - The GitHub Universe post itself was not fetched; secondary coverage is used.
  - Not found: AI WAN, Container Apps GPU, AI Search, Lustre, SQL Server vNext, Databricks' own announcements, a November Secure Future Initiative report and Azure Government items.
  - The earnings transcript and the final post-incident review of the outage were not fetched.
  - This is "no evidence found", not proof of absence.
- **No capacity figures.** Microsoft gave no gigawatt, GPU, token or Fairwater figures.
- **No independent measurement** of MAI models (beyond one audit and one leaderboard), Copilot Fusion, Cobalt 200 or Maia. Customer production status is as Microsoft states it.
- **Google equivalents.**
  - The inventories' own Google fields are replaced with the Google portfolio briefs' statuses as of 12-05, where those briefs cover the capability.
  - Where they do not, the cell says "not verified".

### Classification scheme

**Status** uses the study vocabulary:

- **GA.**
- **Public preview.**
- **Private preview.** Gated, limited, sign-up or Frontier-only previews.
- **Announced (dated).**
- **Announced (undated).**
- **Not verified.** The research could not establish a status. Four records are in this group: AI-062, INF-013, INF-015 and INF-063.

**How Frontier-only features are classified.**

- Microsoft's Frontier program is early access. Frontier-only features are counted as Private preview unless Microsoft calls them GA.
- Six records are Private preview on this rule:
  - AI-024, Foundry autonomous agents with Microsoft 365 accounts;
  - AI-030, Microsoft IQ business plugins;
  - AI-037, Autopilot;
  - AI-038, Copilot Workspaces;
  - AI-041, Today;
  - AI-049, Agent 365 Business Analytics.
- Copilot Code (AI-039) is Frontier-only today with GA planned for December. It is counted as Announced (dated).
- Several GA records contain a Frontier-only part, such as Auto routing in Cowork (AI-042). The part is named in the row.

**Novelty** is one of three values:

- **Net-new.** A capability Microsoft did not offer before.
- **Incremental.** An extension of an existing service, or the GA of an earlier preview.
- **Rebrand/repackage.** A renamed product, a new bundle of existing products, or a restated earlier commitment.

**Readiness** is judged on three separate axes, written as tech / commercial / production. The codes:

| Axis | Code | Meaning |
|---|---|---|
| Technical | Y | Any customer can use it now, in at least one region |
| Technical | P | Public preview, open to sign-up |
| Technical | G | Gated: Frontier program, eligible customers, limited preview or interest form |
| Technical | N | Not yet usable |
| Technical | ? | Not verified, or GA reported by secondary sources only |
| Commercial | Y | Price and regions published, or explicit "included" terms |
| Commercial | P | Partial: a meter or license named without a rate, a promotional price only, or a "from" price |
| Commercial | N | Neither price nor regions published |
| Production | S | An established GA service's SLA applies; not verified separately for the new feature |
| Production | V | Production use is claimed by Microsoft, a customer or a partner, without independent confirmation |
| Production | N | No production evidence found |
| Any | – | Not applicable, for example an initiative, a demonstration or a first-party system |

Some rules applied when judging readiness:

- "Generally available" in the Book of News or an Azure update notice counts as technical availability (FACT). A GA reported only by secondary sources gets "?".
- A price counts only if it is on a Microsoft price page, in the Azure Retail Prices API, in a Microsoft licensing guide or in the announcement itself. "Billed in Copilot Credits" without a per-feature rate counts as partial.
- The SLAs behind "S" are the December 2026 terms: 99.9% for Foundry Models sold by Azure and Foundry Agent Service, and 99.5% for Microsoft 365 Copilot (FACT, H) [4].
- No production claim in this document has third-party corroboration. Named customers are Microsoft's statements.

**Price** quotes list prices on the main purchase route. "Not published" means the research found no price. "n/a" means the item is not sold.

**Google equivalent and its status.**

- This column uses the Google portfolio briefs' status as of 12-05.
- A Google item that is announced but not GA is labeled as such. It is never treated as an equivalent of a shipped Microsoft capability, and a Microsoft preview is never set against a Google GA as if they were the same stage.
- "None" means none was found. "Not verified" means the research did not check.

**Competitive relevance**:

- **High.** The item changes where AI consumption runs or who controls it, in a deal type Google competes for today.
- **Medium.** It strengthens Microsoft's position in a contested area without changing the decision.
- **Low.** It is a routine improvement or sits outside Google's main AI motions.

**Evidence labels.**

- Labels follow the study conventions: (FACT), (MSFT-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE) and (HYPOTHESIS).
- Microsoft AI, GitHub and LinkedIn statements are MSFT-CLAIM. OpenAI, Anthropic and Salesforce statements are OTHER-CLAIM.
- Microsoft performance, adoption and savings numbers are MSFT-CLAIM unless a third party measured them.
- A status or price on a vendor's own documentation or price page is treated as FACT for both vendors.

## The inventory in numbers

### Records and de-duplication

| Step | Count |
|---|---|
| Raw records (70 AI + 68 infrastructure + 6 JAPAC) | 144 |
| Merged as duplicates (11 AI and infrastructure, 1 JAPAC) | 12 |
| Unique items | 132 |
| of which status checks on earlier commitments, not announced at Ignite (INF-007, INF-055, INF-061, INF-062) | 4 |
| of which JAPAC context records outside the window and not restated (JP-001, 003, 004, 005, 006) | 5 |
| Announcements counted below | 123 |
| Cross-check items shown but not counted (X-01, X-02) | 2 |

Merged pairs:

- INF-056 into AI-027 (Foundry Local on Azure Local).
- INF-032 into AI-033 (Fabric IQ).
- AI-069 into AI-034 (Web IQ health-aware ranking).
- INF-050 into AI-051 (Agent 365 governance operations).
- INF-047 and INF-053 into AI-053 (Entra Agent ID and MCP Server for Enterprise).
- INF-044 into AI-054 (Defender for local agents).
- INF-054 into AI-056 (AI Transparency Initiative).
- INF-066 into AI-061 (SRE Agent).
- AI-055 into INF-042 (Microsoft Perception). AI-055's MDASH half is counted under INF-046.
- AI-068 into INF-008 (Windows Server 2028).
- JP-002 into INF-061 (Microsoft 365 Copilot in-country processing).

Pairs that overlap but were not merged:

- **AI-019 and INF-039.** The router's "Auto" mode is a preview; the standalone AI Gateway is GA. AI-019's record also mentions the gateway, which is counted once, under INF-039.
- **AI-020 and INF-009.** Hosted agents are GA; the Foundry-to-AKS path is a preview and is counted under INF-009.
- **AI-046 and INF-030.** The Copilot and Teams integrations with Salesforce are a preview and a pilot. The Data 360 zero-copy query is GA. Keeping them apart stops the GA data piece from making the partnership look GA.
- **AI-051 and INF-040.** The API Management integration is a separate GA item. Its MCP-via-LiteLLM part is counted under AI-051.
- **AI-037 and AI-053.** Autopilot is the product; Entra Agent ID for Autopilot agents is the identity plumbing beneath it.

Where merged records disagreed on status, the record follows the part Microsoft presented as news at Ignite. AI-051 + INF-050 and AI-053 + INF-047 + INF-053 are counted as Public preview although each contains GA parts. AI-033 + INF-032 is counted as GA because Fabric IQ in Copilot is GA, with rollout pending.

### By status

| Status | Items | Share |
|---|---|---|
| GA | 59 | 48% |
| Public preview | 40 | 33% |
| Private preview | 10 | 8% |
| Announced (dated) | 5 | 4% |
| Announced (undated) | 5 | 4% |
| Not verified | 4 | 3% |
| Total | 123 | 100% |

### By novelty

| Novelty | Items | Share |
|---|---|---|
| Net-new | 43 | 35% |
| Incremental | 72 | 59% |
| Rebrand/repackage | 8 | 7% |
| Total | 123 | 100% |

### By area

| Area | Items | GA | Public preview | Private preview | Announced | Not verified | High relevance |
|---|---|---|---|---|---|---|---|
| Models | 14 | 7 | 4 | 1 | 2 | 0 | 4 |
| Foundry platform, agents and developer tools | 12 | 7 | 4 | 1 | 0 | 0 | 1 |
| Microsoft IQ and grounding | 6 | 4 | 1 | 1 | 0 | 0 | 4 |
| Microsoft 365 Copilot | 11 | 6 | 0 | 3 | 2 | 0 | 5 |
| Business apps, partners and contact center | 6 | 5 | 1 | 0 | 0 | 0 | 2 |
| Agent governance and identity | 10 | 3 | 6 | 1 | 0 | 0 | 3 |
| Security | 7 | 3 | 1 | 1 | 2 | 0 | 3 |
| Coding and GitHub | 5 | 3 | 1 | 0 | 0 | 1 | 1 |
| Windows and devices | 5 | 2 | 3 | 0 | 0 | 0 | 0 |
| Silicon and accelerated compute | 6 | 1 | 2 | 1 | 2 | 0 | 1 |
| Kubernetes and agent infrastructure | 7 | 1 | 4 | 0 | 0 | 2 | 0 |
| Databases | 9 | 5 | 4 | 0 | 0 | 0 | 0 |
| Fabric and OneLake | 7 | 3 | 2 | 0 | 2 | 0 | 2 |
| Storage and networking | 3 | 1 | 2 | 0 | 0 | 0 | 1 |
| Sovereign, hybrid and regions | 9 | 4 | 4 | 0 | 0 | 1 | 1 |
| Operations and migration | 6 | 4 | 1 | 1 | 0 | 0 | 0 |
| Total | 123 | 59 | 40 | 10 | 10 | 4 | 28 |

### The mix

The headline is a program in which the AI items are more often GA than the infrastructure items. That is the reverse of re:Invent. The GA share hides two patterns.

- **AI items are GA; the new agentic experiences are not.**
  - Of the 69 items in the model, Foundry, IQ, Copilot, business-app, governance, coding and Windows areas, 37 are GA (54%). Of the 54 other items, 22 are GA (41%).
  - Most of the 37 AI GAs are incremental: model supply, routing, Office in Copilot, Dynamics plugins and Foundry tooling.
  - The new experiences shown on stage sit behind the Frontier program or have no date: Autopilot, IQ business plugins, Workspaces, Today, Copilot Code, Agent 365 Business Analytics and MAI Licensed Weights.
- **Net-new means preview.** Of the 43 net-new items, 13 are GA, 24 are in public or private preview, 4 are announced only and 2 are not verified.
- **Rebrands are few in the count but large in the story.**
  - Eight items are rebrands or repackaging: Microsoft IQ, Copilot Workspaces, the Copilot SDK rename, the Foundry Dev Pack, the standalone AI Gateway, the Integrated SOC, Azure Catalyst and the Purview retirement.
  - Microsoft IQ, the most prominent new name of the event, adds no SKU. It groups four existing IQ services and a connector catalog.
  - Microsoft renamed three products on 2026-11-17 alone: Copilot Notebooks, managed fine-tuning and Project Perception. The delivery ledger counts about 19 AI-related renames in 36 months (ESTIMATE, M).
- **Prices are often missing.**
  - 59 of the 123 announcements have no published price in the research. 29 name a meter or license without a rate, such as "billed in Copilot Credits". 26 have a published price or explicit included terms. 9 are not sold.
  - Of the 28 items rated High relevance, 8 have no published price and 9 more name only a meter or license. Those 17 include Autopilot, the IQ business plugins, the model router, MAI Licensed Weights, Contact Center Intelligence, Microsoft Perception, the Salesforce integrations, Databricks storage in OneLake and the AI Flex Plan.
  - Reworked made the same point about consumption charges: they "could strain budgets" (INDEPENDENT) [5].
- **The headline numbers are Microsoft's.** Every adoption figure on stage is MSFT-CLAIM: "nearly 80% of the Fortune 500 use Cowork", "50M+ agents" in Agent 365, ">4,000 customers" for Decision-1.1 and "millions of paid seats" for E7. The delivery ledger rates the Fortune 500 metric UNVERIFIABLE because its definition has changed each time it was used [6][3][5].

### Where Microsoft is strong, and what kind of strength it is

Some announcements are strong on their merits. Most of the strength is distribution and packaging on the installed base, not technology. The table keeps the two apart.

| Strength | Type | Evidence |
|---|---|---|
| Copilot as one front door for Microsoft 365 work, with Word, Excel and PowerPoint inside it | Distribution and packaging | GA; included in the seat (FACT) [2][7] |
| Claude and OpenAI frontier models in one contract, on Foundry and inside the Copilot seat | Distribution through partners | GPT-6.2 and Claude Fable 5.2 GA on Foundry (FACT, M) [8][9]; Claude in Cowork (FACT) [7] |
| Agent identity, discovery and endpoint protection for rival agents, including Claude Code and agents on Google Cloud | Distribution through Entra, Defender and Intune, with real product work | Defender for local agents GA; discovery and identity in preview (FACT) [2][10] |
| Financially backed latency SLA for provisioned and priority inference | Contract term | December 2026 SLA (FACT, M: per-model targets and GPT-6.2 coverage not published) [4] |
| Same-day access to both OpenAI and Anthropic frontier models | Commercial relationships | Foundry carries both labs' newest models, as Bedrock does per the re:Invent study; Agent Platform carries Claude but no OpenAI proprietary models (FACT, H) [8][9][11] |
| One commitment across Copilot, Foundry, GitHub and Security Copilot | Commercial packaging | AI Flex Plan in the Copilot Credits Guide (FACT) [12]; rates not published |
| Low-price grounding and routing models | Technology and price | Web IQ from $1 per 1,000 calls; Decision-1.1 from $0.042 per 1M input tokens (FACT) [2][13] |
| MAI Code 2 inside GitHub Copilot | Technology at a promotional price, delivered through distribution | GA; claims not independently replicated (MSFT-CLAIM) [14][15] |

### Conflicts between research files and how they were resolved

| Topic | What the files say | Resolution in this document |
|---|---|---|
| GPT-6.2 status and price | AI inventory: no Microsoft blog; no Azure price found; an aggregator gives $2 / $10 for Astra (L). Pricing brief: Astra $8 / $40 and Sol $2 / $10 on the Azure pricing page | "GA per the keynote and InfoQ; priced on the Azure pricing page" (FACT, M) [8][16]. The aggregator figure matches Sol's price and is not used |
| Work IQ OpenAI and Anthropic plugins | Microsoft IQ blog: GA. Book of News: "coming soon" | "GA claimed, unconfirmed". The record counts as GA on its other parts [17][2] |
| Copilot Code timing | Book of News: GA "planned for December". Copilot blog: "in the coming weeks". AI inventory: Private preview | Announced (dated), December 2026 [2][7] |
| Decision-1.1 multiples | Blog: "50x faster and 79x cheaper than GPT-6.1 Sol". Stage recap: "10x faster, 200x cheaper than large LLMs" | Blog figures cited as MSFT-CLAIM; the inconsistency is noted; neither is independently measured [13][3] |
| MAI Code 2 price claim | Microsoft: "96% of Opus 5.5 at 5% of the price". Independent audit: the 5% uses a 50% promotion ending 2027-05-17; at list price it is about 10% of Opus per task and about 81% of GPT-6.1 Sol | Both shown. Judgments use the list-price comparison [14][15] |
| MAI Transcribe 2 price | AI inventory: about $0.10 per audio hour, introductory (secondary, L). Pricing brief: $0.54 per audio hour on the Azure Retail Prices API | $0.54 (FACT, M) [18]. The $0.10 figure is unconfirmed |
| Cobalt 200 regions | Launch blog: 23 by end-2026. Book of News: 24 | 14 at GA, 23 targeted, citing the Cobalt blog [19] |
| HorizonDB customer-managed keys | Book of News: GA. Independent roundup: still preview | "Conflicting reports" [2][20] |
| Managed Redis 8 | Book of News: preview. Database blog: "now available" | Public preview [2][74] |
| Foundry Local and GitHub Enterprise Local GA | Secondary sources report GA. No Microsoft GA post. Microsoft Learn still says preview for GitHub Enterprise Local | Counted GA with technical readiness "?" [16][21] |
| Salesforce "Copilotforce" | AI inventory: Public preview, with the zero-copy part labeled GA. Infrastructure inventory: GA | Split. AI-046 is a preview and pilot. INF-030 is GA for the Data 360 query only. The partnership is not called GA [2][55][20][16] |
| SAP ECC discovery | Book of News: rolling out. CX Today: private preview | The record counts as GA on the Salesforce migration path; the SAP part is flagged [2][55] |
| Dynamics skills count | CX Today: 57+. Copilot blog: 100+ | Both MSFT-CLAIM; not used in any judgment [55][7] |
| AI Gateway free tier | Microsoft pages disagree on whether 10,000 free requests apply per gateway or per subscription; $500 per gateway-month from one secondary source | Free until 2027-01-01 (FACT) [22]. Paid terms unconfirmed (L) [23] |
| Google latency SLA | Pricing brief: no Google SLA captured. re:Invent Google portfolio: Gemini uptime SLA 99.5%; the provisioned-throughput latency SLO lists only Gemini 2.5 models | re:Invent finding used (FACT, H) [24] |
| Gemini 4 Live | AI inventory: Preview on the Gemini API. re:Invent Google portfolio: launched 12-02/03 on the Gemini API; not listed on Agent Platform | Described as launched on the Gemini API and absent from Agent Platform [25] |
| A5X (Vera Rubin) on Google Cloud | Infrastructure inventory: "GA planned November". re:Invent Google portfolio: Private preview since 10-21, reservation-only | Private preview, reservation-only [116][115] |
| Ironwood GA date | Infrastructure inventory and re:Invent Google portfolio: GA announced 2025-11-06. Study conventions: 2026-03-31 | Conventions followed. No judgment here depends on the date [117][118] |
| AI run-rate | Strategy brief: above $37B in March 2026; no figure in the July or October calls | No Ignite figure. The March figure is cited as MSFT-CLAIM [26] |

## Strategically material announcements

### Selection rule

An item is material if it passes all three tests:

1. It changes where enterprise AI consumption runs, who controls and governs it, or how it is bought.
2. It touches a live Google opportunity in at least one of the mandate's eight workloads:
   - W1: AI-native startup inference.
   - W2: Coding agents.
   - W3: Knowledge work.
   - W4: Customer service and voice.
   - W5: Agentic commerce.
   - W6: Regulated, governed workflows.
   - W7: Training and fine-tuning.
   - W8: Activating the data estate.
3. It is usable now, or on a credible dated path, or its effect on buyer perception is large on its own.

Items are ordered by competitive significance to Google. Related records are grouped when a buyer would meet them as one offer. Nineteen items pass. No item touches W5: Microsoft announced no agentic-commerce capability beyond Web IQ Commerce in private preview.

**Readiness** is written as tech / commercial / production, with the codes defined above. **Urgent** answers whether Google's response is urgent. Where the needed fix is already an action in the re:Invent plan, its ID is cited and its priority is kept unless the Microsoft evidence justifies a change.

| # | Item | Records | Status | Workloads | Advantage type | Urgent |
|---|---|---|---|---|---|---|
| 1 | The new Copilot, with Office and Claude inside the seat | AI-035, 036, 003, 042; X-02 | GA | W3 | Distribution, packaging | Yes |
| 2 | Microsoft IQ and its business plugins | AI-029, 030, 031, 033 | GA (IQ); Private preview (plugins) | W3, W8 | Distribution, packaging | Yes |
| 3 | Agent 365, Entra and Defender as the control plane for every agent | AI-052, INF-048, AI-051, 053, 054, INF-040, 049, 051 | GA (Agent 365, Defender); Public preview (discovery, identity) | W6, W2 | Distribution, product | Yes |
| 4 | Copilot Credits and the AI Flex Plan | AI-044, INF-034 | GA (Credits); Announced (undated) (Flex Plan in Fabric) | W3, all | Commercial | Yes |
| 5 | OpenAI and Anthropic frontier models on Foundry | AI-001, 002 | GA | W1, W6 | Distribution through partners | No |
| 6 | Model router "Auto" and the standalone AI Gateway | AI-019, INF-039, INF-040 | Public preview; GA | W1, W6 | Product, control point | Yes |
| 7 | Financially backed latency SLA | X-01 | GA (contract term) | W1, W4 | Commercial | Yes |
| 8 | Salesforce in Copilot and Dynamics as Copilot plugins | AI-046, INF-030, AI-045, 047 | Public preview and pilot; GA (data query, plugins) | W3, W8 | Distribution, partnership | Yes |
| 9 | Web IQ grounding from $1 per 1,000 calls | AI-034 | GA | W1, W3 | Commercial | No |
| 10 | Microsoft Perception and the bundled SIEM | INF-042, 043, 046 | GA; Private preview (MDASH) | W6 | Commercial (bundling), product | Yes |
| 11 | Contact Center Intelligence and Foundry voice agents | AI-048, 023, 009 | GA (one trade source); Private preview (Realtime 1) | W4 | Distribution through contact-center partners | No |
| 12 | Autopilot, Workspaces, Today and Copilot Code | AI-037, 038, 041, 039 | Private preview; Announced (dated) | W3 | Perception now; product later | No |
| 13 | MAI models and MAI Licensed Weights | AI-004, 005, 007 to 011 | GA (Code 2); previews; Announced (undated) | W2, W1, W6 | Perception, cost to serve | No |
| 14 | GitHub Copilot Fusion and agent containment on Windows | AI-057, 058, 059, 064 | GA; Public preview | W2 | Distribution | Yes |
| 15 | Microsoft-Decision-1.1, built on Gemma 4 | AI-006 | GA | W1, W3 | Product (cost to serve) on Google's open model | No |
| 16 | OneLake as the common lake, and HorizonDB | INF-028, 029, 019, 021 | GA; Public preview | W8 | Product, data gravity | No |
| 17 | Sovereign Private Cloud: Foundry Local and GitHub Enterprise Local | AI-027 + INF-056, INF-057, 058, 059, 060 | GA (secondary sources); Public preview | W6 | Product | No |
| 18 | Foundry agent runtime, evaluation and training | AI-020, 015, 017, 021, INF-009 | GA; Public preview | W1, W7 | Product parity | No |
| 19 | Silicon: Cobalt 200, Maia 200 and 300, Vera Rubin | INF-001, 002, 003, 004 | GA; Announced (dated); Private preview | W1, W7 | Perception | No |

### 1. The new Copilot, with Office and Claude inside the seat

**Records.** AI-035, AI-036, AI-003, AI-042, plus X-02 from the cross-checks.

**Status.** GA.

- The "new Copilot" makes Home, with Chat and Cowork, the starting point for work (FACT) [6][7].
- Office in Copilot puts full Word, Excel and PowerPoint, with coauthoring, inside the Copilot app. It is included in the subscription with no metering (FACT) [2][7].
- Claude Fable 5.2 is rolling out in Cowork and Copilot Studio. Users can choose OpenAI or Anthropic models where policy allows (FACT) [7][27].
- Auto routing of model and reasoning effort is GA in Copilot; Auto in Cowork is Frontier-only (FACT) [2][13].
- GeekWire reports that Copilot became purchasable without a Microsoft 365 prerequisite the week after Ignite, without mention on stage (INDEPENDENT, M; search snippet) [28].

**Readiness: Y / Y / V.**

- Technical: GA, rolling out by region and tenant.
- Commercial: the Microsoft 365 Copilot seat is $30 per user-month; Copilot Business is $21, or $18 on promotion to 2026-12-31 (FACT, H) [29]. Cowork usage and frontier models are billed in Copilot Credits at $0.01 each (FACT) [30][31].
- Production: Microsoft names Eli Lilly (more than 5,000 monthly Cowork users), Volkswagen Group and Estée Lauder (MSFT-CLAIM) [6][7]. "Nearly 80% of the Fortune 500 use Cowork" is MSFT-CLAIM; its definition has shifted each time it was used (ledger PD-MSFT-016) [5].

**The eight questions.**

- **Customer problem.** Knowledge workers switch between many apps and assistants. Microsoft offers one place to start work, with the documents, meetings and mail already inside it.
- **Economic buyer.** The CIO who owns the Microsoft 365 agreement. The CFO approves the Credits budget.
- **Google opportunity at risk.** Gemini Enterprise and Workspace with Gemini in Microsoft 365 estates.
  - Gemini Enterprise works over Microsoft 365 data through the Microsoft 365 data store, GA on 2026-11-19, two days after Ignite opened (FACT) [32].
  - Google's flagship Gemini agent and its coworker agents are Announced (undated), with no stage or price (FACT) [33].
  - Buyers are comparing a GA Copilot with an unstaged Gemini agent. That is a stage gap, not a capability verdict.
- **Changes the platform decision?** Yes, in Microsoft 365 estates. The seat, the documents and now the assistant's front door are one purchase. Claude in the seat removes a common reason to buy a second assistant.
- **Type of advantage.** Distribution and packaging. The technology underneath is largely Anthropic's and OpenAI's.
- **More AI consumption on Microsoft?** Yes. Cowork and frontier-model use are metered in Credits on top of the seat. Microsoft says customers consuming Credits grew 75% quarter on quarter (MSFT-CLAIM) [34].
- **Google response urgent? Yes.** Microsoft 365 estates are re-pricing now: E3 rose to $39 and E5 to $60 on 2026-07-01, and E7 costs $99 (FACT, H) [29]. Each renewal is a decision point, and Google's flagship agent has no stage to offer at it. [INPUT: Gemini Enterprise win-loss in Microsoft 365 estates since 07-01, and the Gemini agent's stage and price plan.]
- **What would change this view.**
  - Independent evidence that Cowork use drives measured productivity. Six public-sector Copilot evaluations found modest self-reported time savings and no measured productivity result; all predate Cowork [35][36].
  - The Gemini agent reaching a published stage and price.
  - Seat counts. Microsoft has not disclosed paid Copilot seats since July (above 30M, MSFT-CLAIM, H that it was said) [37]. That is opacity, not evidence of weakness.

Microsoft is strong here. Putting the Office apps inside the assistant, rather than the assistant inside the apps, is a real design change, and it ships GA with no extra meter.

### 2. Microsoft IQ and its business plugins

**Records.** AI-029, AI-030, AI-031, AI-033 (with INF-032).

**Status.**

- Microsoft IQ is GA. It groups Work IQ, Fabric IQ, Foundry IQ and Web IQ with 350+ connectors, and adds no new SKU (FACT) [17][2].
- Business plugins, which carry company context and skills into Copilot, GitHub Copilot, Foundry, ChatGPT and Claude, are Frontier-only: Private preview (FACT) [17].
- Work IQ's OpenAI and Anthropic plugins are "GA claimed, unconfirmed": the IQ blog says GA and the Book of News says "coming soon" [17][2].
- Fabric IQ in Copilot is GA with rollout pending; its Excel, ChatGPT and Claude connectors are in preview (FACT) [2].

**Readiness: Y / Y / V** for Microsoft IQ; **G / N / N** for business plugins.

- Commercial: no new SKU. Work IQ API calls consume Credits (FACT) [17][12].
- Production: AEMO built an energy-market agent in under 12 weeks (MSFT-CLAIM) [17].

**The eight questions.**

- **Customer problem.** Agents are only as useful as the company context they can reach. Enterprises want one governed context layer rather than one per assistant.
- **Economic buyer.** The CIO and the chief data officer.
- **Google opportunity at risk.** Gemini Enterprise as the agent layer over a Microsoft estate.
  - Google advertises "over 100" integrations against Microsoft IQ's 350+ (FACT on both claims, M) [38][17].
  - Google's Microsoft 365 data store reached GA only on 2026-11-19 (FACT) [32].
  - Workspace Intelligence, Google's cross-app context layer, is Announced (undated) (FACT) [39].
- **Changes the platform decision?** Partly. If Microsoft IQ becomes the context supplier to ChatGPT and Claude as well as Copilot, the customer's context layer stays Microsoft's whichever assistant wins.
- **Type of advantage.** Distribution and packaging. Constellation put it as "Models are a commodity … the value is in the context" (INDEPENDENT) [40]. Forrester reports customer confusion over whether they "needed to purchase all four products" (INDEPENDENT) [41].
- **More AI consumption on Microsoft?** Yes, indirectly. Work IQ and Foundry IQ calls are metered, and grounding runs in Microsoft's stack even when the model is a rival's.
- **Google response urgent? Yes.** Connector breadth and Microsoft 365 coexistence are buildable, but the context layer is being chosen with the assistant. [INPUT: connector roadmap against the 350+ Microsoft IQ catalog, and Gemini Enterprise usage of the Microsoft 365 data store since 11-19.]
- **What would change this view.**
  - Business plugins staying Frontier-only through 2027.
  - ChatGPT and Claude integrations shipping without Work IQ, using their own connectors.
  - Evidence that customers buy Gemini Enterprise over Microsoft 365 data at scale.

### 3. Agent 365, Entra and Defender as the control plane for every agent

**Records.** AI-052, INF-048, AI-051 (with INF-050), AI-053 (with INF-047 and INF-053), AI-054 (with INF-044), INF-040, INF-049, INF-051.

**Status.**

- Agent 365 has been GA since 2026-05-01 at $15 per user-month, and is included in E7 (FACT, H) [42].
- Discovery adds 35 agent types, 60 in all. It includes Claude Code, OpenAI Codex, GitHub Copilot and agents on AWS and Google Cloud: Public preview (FACT) [10].
- Entra Agent ID for local agents and Autopilot agents: Public preview. MCP Server for Enterprise: GA (FACT) [2].
- Defender runtime protection for local agents (Claude Code, GitHub Copilot CLI, Claude Desktop, VS Code) is GA with Defender for Endpoint P2 (FACT) [2].
- Shadow-agent and MCP governance, Dynamic Agent Risk and Intune agent governance are previews. The Action Center is due in December as a private preview (FACT) [2].

**Readiness: Y / Y / S** for Agent 365 and Defender; **P / P / N** for discovery, identity and risk.

- Production: "50M+ agents managed" is MSFT-CLAIM from the stage recap (M) [3]. Gartner's March 2026 First Take found Agent 365 not yet a complete governance solution (INDEPENDENT) [43].

**The eight questions.**

- **Customer problem.** Agents multiply across vendors, clouds and laptops. Security teams need an inventory, an identity per agent, and controls on what each agent can reach.
- **Economic buyer.** The CISO, with the CIO.
- **Google opportunity at risk.** Agent Platform deals in regulated enterprises that run Entra and Defender.
  - Agent Gateway and Agent Registry are GA (FACT) [44]. Agent Gateway for agents on EKS, AKS and OpenShift is in Limited Preview (gated) since 2026-11-11 (FACT) [44].
  - Google's GA agent identity is narrow: 3-legged OAuth for A2A agents, GA 11-13 (FACT) [32].
  - Google has no Intune or Defender equivalent for endpoints. In most large enterprises Google is a federated service provider to Entra (FACT, M) [45].
- **Changes the platform decision?** Yes, for governance. If the agents Google hosts are discovered, identified and risk-scored in Microsoft's console, Microsoft owns the control plane over Google's runtime.
- **Type of advantage.** Distribution through Entra, Defender and Intune, plus real product work. Defender for local agents has no Google counterpart.
- **More AI consumption on Microsoft?** Indirectly. Agent 365 is a seat, not a meter. It makes Microsoft the place where agent policy is set, which shapes where new agents are built.
- **Google response urgent? Yes.** Microsoft's discovery of agents on Google Cloud is a public preview, and Google's cross-cloud gateway is in Limited Preview (gated): preview against preview. This is the same fix as re:Invent PE-07 (Agent Gateway for EKS and AKS to GA) and PE-12 (govern Claude Code and Codex sessions through Agent Gateway). The Microsoft evidence adds Entra and Defender reach, which supports keeping both at P1 with an earlier date. [INPUT: Agent Gateway cross-cloud GA date, and whether Agent Platform agents can register in Entra Agent ID.]
- **What would change this view.**
  - Agent 365 discovery of Google Cloud agents staying a preview with few connectors.
  - Customers choosing per-cloud governance over a single console.
  - A Google federation path that registers its agents in Entra on the customer's terms.

Microsoft is strong here. Protecting rival coding agents on Windows endpoints is useful to customers today, and it ships GA.

### 4. Copilot Credits and the AI Flex Plan

**Records.** AI-044, INF-034. Related: the Autopilot base fee in AI-037.

**Status.**

- The Copilot pricing model was announced on 2026-09-25: a per-user license for "everyday AI" and usage-based Copilot Credits for "advanced AI" (FACT) [30]. Usage-based billing is off until an admin sets a spending policy (FACT) [30]. The exception is Copilot Business sold through CSP, where usage billing is reportedly on by default from 2026-12-01 with a 4,000-credit cap (FACT, M, reported) [37][7].
- Credits list at $0.01. Frontier models in Copilot Chat, Cowork, Copilot Code, Autopilot and Work IQ APIs need Credits on top of the seat (FACT) [31][12].
- An Autopilot agent carries 100 Credits ($1) a month plus consumption (FACT) [12].
- The AI Flex Plan is one commitment across Copilot Credits, Foundry, GitHub AI and Security Copilot (FACT) [12]. Fabric can now be billed in Credits; rates are not published (FACT) [46].

**Readiness: Y / Y / S** for Credits; **N / P / –** for Fabric billing in Credits and the Flex Plan's rates.

**The eight questions.**

- **Customer problem.** Enterprises want to buy AI once and spend it wherever it is useful, without a new contract for each product.
- **Economic buyer.** The CFO and procurement.
- **Google opportunity at risk.** New AI budgets in Microsoft accounts. A pooled commitment pulls incremental spend toward Microsoft meters before Google competes for it.
  - Google offers Gemini Enterprise prepaid credits with monthly spend limits (GA 11-05) and Workspace seats with Gemini included at $7, $14 and $22 (FACT) [32][47].
  - The research did not establish whether one Google commitment can fund Gemini Enterprise seats, Agent Platform and Workspace together. [INPUT: Google commitment terms across those products.]
- **Changes the platform decision?** Partly. It does not change which product wins a workload, but it lowers the procurement cost of choosing Microsoft for the next one.
- **Type of advantage.** Commercial.
- **More AI consumption on Microsoft?** Yes. This is its purpose. Nadella described the model as "expanding from per-seat subscriptions to include consumption, expanding our TAM and ARPU" (MSFT-CLAIM) [34].
- **Google response urgent? Yes.** Microsoft's meters create a predictability argument only if Google's own billing is predictable. This reinforces re:Invent P0-2 (CM-01, price and lifecycle predictability) and CM-04 (published Gemini Enterprise prices). The Microsoft evidence does not change their priority.
- **What would change this view.**
  - Credits consumption staying small relative to seats.
  - Flex Plan rates or discounts that do not favor pooling.
  - Customer pushback that forces Microsoft back to flat pricing. Reworked expects usage charges to "strain budgets" (INDEPENDENT) [5], and GitHub's move to metered billing drew public complaints in June (INDEPENDENT) [48].

### 5. OpenAI and Anthropic frontier models on Foundry

**Records.** AI-001, AI-002.

**Status.** GA.

- GPT-6.2 Astra and Sol: GA per the keynote and InfoQ; priced on the Azure pricing page (FACT, M) [1][16][8]. InfoQ reports 28 regions. No Microsoft blog was found.
- Claude Fable 5.2 and Mythos 5.2 arrived in Foundry on 11-09 through an Anthropic-hosted endpoint (FACT, M) [9]. Mythos gating was not verified.

**Readiness: Y / Y / S** for GPT-6.2; **Y / Y / N** for Claude on Foundry.

- Commercial: GPT-6.2 Astra $8 / $40 and Sol $2 / $10 per 1M tokens, Global. The EU Data Zone costs 1.2x Global and the US Data Zone 1.1x (FACT, H) [8]. Claude Fable 5.2 is $8 / $40 on every channel (FACT) [49].
- Production: the Foundry Models SLA covers models sold by Azure (FACT) [4]. Claude is billed through Azure Marketplace, and whether that SLA covers it was not verified.

**The eight questions.**

- **Customer problem.** Enterprises want both leading labs' newest models in their primary cloud, under one contract and one data boundary.
- **Economic buyer.** The CIO and the platform team that owns the Azure agreement.
- **Google opportunity at risk.** Multi-model platform deals.
  - Agent Platform carries Claude, including Fable 5.2 on the same day, but no OpenAI proprietary models (FACT) [11][44].
  - Claude Mythos 5.2 is not on the Vertex price list (FACT, M) [11].
  - Menlo Ventures, an Anthropic investor, puts Anthropic at 55% and OpenAI at 31% of enterprise LLM API spend, and Google at 9% (INDEPENDENT, M; fielded in September 2026, before any Gemini 4 release) [50].
- **Changes the platform decision?** Only where the buyer requires OpenAI models in its primary cloud. Bedrock now carries both labs as well.
- **Type of advantage.** Distribution through partners.
- **More AI consumption on Microsoft?** Yes. OpenAI and Claude tokens draw down Azure commitments.
- **Google response urgent? No.** The re:Invent plan deliberately concedes OpenAI's proprietary models while current terms hold (re:Invent EX-08). The gap is the same on Foundry as on Bedrock, so the Microsoft evidence does not change that decision. Claude parity is already in place.
- **What would change this view.**
  - OpenAI models offered on Agent Platform after the April amendment, which lets OpenAI serve its products on any cloud (FACT, H) [51].
  - Win-loss data showing OpenAI availability decides deals Google is in.

### 6. Model router "Auto" and the standalone AI Gateway

**Records.** AI-019, INF-039, INF-040.

**Status.**

- Model router "Auto" mode: Public preview in all 32 router regions. The routing pool has 45 models from seven providers, including Claude through a Messages API (FACT) [2][52].
- Azure AI Gateway is GA as a standalone service, separate from API Management, in 17 regions. It routes users, apps and agents to models and MCP tools across providers (FACT) [22][53].
- Agent 365 integrates with API Management and the AI Gateway: GA (FACT) [54].

**Readiness: P / N / N** for the router; **Y / P / S** for the gateway.

- Commercial: the gateway is free until 2027-01-01, with 10,000 free requests a month. Paid terms are unconfirmed: one secondary source gives $500 per gateway-month (L) [22][23].
- Microsoft says the router saves "up to 65%" (MSFT-CLAIM). InfoQ advises treating it as a ceiling, not a forecast (INDEPENDENT) [16].

**The eight questions.**

- **Customer problem.** Teams use many models from many providers. They want one place to route, meter and govern the calls.
- **Economic buyer.** The platform engineering lead; the CFO for spend control.
- **Google opportunity at risk.** Agent Platform as the default model endpoint in multi-model enterprises.
  - Agent Gateway (GA 06-18) and Model Armor (GA 06-24) govern agent traffic (FACT) [44].
  - No Google model router was verified.
- **Changes the platform decision?** It can. A gateway that fronts every provider decides which model receives each request, including requests that could go to Gemini.
- **Type of advantage.** Product, and a control point.
- **More AI consumption on Microsoft?** Yes, where the router picks Foundry-hosted models. Gemini is not in the Foundry catalog, so it cannot be a router choice there.
- **Google response urgent? Yes.** re:Invent rated AWS's Bedrock Gateway urgent for the same reason. A gateway chosen early tends to stay. [INPUT: whether Agent Gateway governs model calls as well as agent traffic, and any plan for cross-provider routing.]
- **What would change this view.**
  - The router staying in preview without a price.
  - Customers routing through neutral gateways rather than a cloud's own.
  - Evidence on what the router actually saves.

### 7. Financially backed latency SLA

**Records.** X-01, a cross-check from the pricing brief.

**Status.** In force from the December 2026 SLA (FACT, H) [4].

- For Provisioned Managed and Priority Processing deployments, at least 99% of minutes must meet the model's tokens-per-second target, with a 10% service credit.
- It sits on a 99.9% availability SLA for Foundry Models sold by Azure and Foundry Agent Service. Claude on Foundry is billed through Azure Marketplace, so its coverage was not verified.
- Per-model tokens-per-second targets and GPT-6.2 coverage are not published.

**Readiness: – / Y / S.**

**The eight questions.**

- **Customer problem.** Latency-sensitive products, such as voice agents and interactive apps, need contractual speed, not only uptime.
- **Economic buyer.** The CTO of an AI-native company; the head of a contact center platform.
- **Google opportunity at risk.** Committed inference deals with startups and voice workloads.
  - Google's Gemini uptime SLA is 99.5%, with 10, 25 and 50% credits (FACT, H) [24].
  - Its provisioned-throughput latency SLO names only Gemini 2.5 models, not Gemini 3 or 4 (FACT, H) [24].
- **Changes the platform decision?** In committed deals, yes. Procurement teams can compare the two documents directly.
- **Type of advantage.** Commercial. Microsoft is ahead on contractual latency terms for provisioned deployments, but neither vendor has a verified latency term on its current flagship (FACT, M).
- **More AI consumption on Microsoft?** Yes, in provisioned capacity, which is the stickiest consumption.
- **Google response urgent? Yes.** This is the same fix as re:Invent PE-02 (extend the latency SLO to Gemini 4) within P0-1 (capacity, quota and reliability terms). The Microsoft evidence strengthens the case but does not change the priority.
- **What would change this view.**
  - Per-model latency targets so low that the SLA is easy to meet. The research did not capture the targets.
  - Google extending its SLO to Gemini 4.

### 8. Salesforce in Copilot and Dynamics as Copilot plugins

**Records.** AI-046, INF-030, AI-045, AI-047.

**Status.**

- "Copilotforce": Salesforce in Copilot is a preview, and Sales Cloud in Teams is a pilot. The partnership is not GA (FACT) [2][55].
- Salesforce Data 360 zero-copy with OneLake: query from Salesforce is GA; sharing into OneLake is a preview (FACT) [20].
- Dynamics 365 Sales, Customer Service and ERP plugins in Copilot are GA. Nadella: "Apps are just plugins to Copilot" (FACT) [2][1].
- Dynamics 365 Activate migrates Salesforce CRM to Dynamics: GA (FACT) [2].

**Readiness: P / N / N** for Copilotforce; **Y / N / V** for Dynamics plugins.

- Production: Accenture is "customer zero" and design partner. BlackRock reports quota attainment rising from 73% to 81% in two weeks (MSFT-CLAIM) [55][7].

**The eight questions.**

- **Customer problem.** Sellers and service agents work in CRM but live in Teams and Outlook. They want CRM actions where they already work.
- **Economic buyer.** The chief revenue officer, with the CIO.
- **Google opportunity at risk.** Google's main CRM route, which runs through partners.
  - Agentforce Sales agents in Gemini Enterprise and Gemini Enterprise in Slack are GA since 09-15 (OTHER-CLAIM) [56].
  - BigQuery cross-cloud connections to Salesforce Data 360 are GA since 11-25 (FACT) [57].
  - Google has no first-party CRM or ERP (FACT, H).
- **Changes the platform decision?** Not yet. It previews a world in which Salesforce users reach Salesforce through Copilot. The same vendor also sells a migration path away from Salesforce.
- **Type of advantage.** Distribution and partnership. Forrester called the Salesforce tie-up "overdue" (INDEPENDENT) [41].
- **More AI consumption on Microsoft?** Yes, through Copilot seats and Credits spent on CRM tasks.
- **Google response urgent? Yes.** Partner positioning is decided early, and Salesforce is Google's main CRM partner. [INPUT: Salesforce partnership terms for Gemini Enterprise placement inside Salesforce and Slack.]
- **What would change this view.**
  - The preview and pilot not reaching GA in 2027.
  - Salesforce deepening Gemini Enterprise placement in its own products.

### 9. Web IQ grounding from $1 per 1,000 calls

**Records.** AI-034 (with AI-069).

**Status.** GA for all Azure customers: Auto, Auto Advanced, Places and Weather. Commerce is a private preview (FACT) [2][17].

**Readiness: Y / Y / S.**

- Commercial: from $1 per 1,000 calls, described as a "new, lower price" (FACT) [2].
- Microsoft claims 207.5M places and more than 40B commerce listings (MSFT-CLAIM) [2].

**The eight questions.**

- **Customer problem.** Agents need fresh web facts at a cost that does not dominate the bill.
- **Economic buyer.** The developer or platform lead building agents.
- **Google opportunity at risk.** Grounding with Google Search, a Google differentiator.
  - Grounding with Google Search costs $14 per 1,000 after 5,000 free a month (FACT) [58].
  - Web IQ lists from $1 per 1,000 calls against $14 per 1,000 grounded prompts for Google after 5,000 free; units differ, and tier and quality are not matched (FACT, M for the comparison).
- **Changes the platform decision?** Rarely on its own. It changes the cost line of grounded agents built on Foundry.
- **Type of advantage.** Commercial.
- **More AI consumption on Microsoft?** Slightly. Grounding is a small part of agent cost.
- **Google response urgent? No.** "From $1" is the lowest tier. Microsoft's own Foundry Web Search tool still lists $14 per 1,000 calls (FACT) [59]. Web IQ's quality has not been measured. The response is a like-for-like test of grounding cost and answer quality within 60 days, then a pricing decision (P1).
- **What would change this view.**
  - A like-for-like comparison showing Web IQ Auto equal to Grounding with Google Search in answer quality at a much lower cost per grounded answer.
  - Developers switching grounding providers on price.

### 10. Microsoft Perception and the bundled SIEM

**Records.** INF-042 (with AI-055), INF-043, INF-046.

**Status.**

- Microsoft Perception is GA, renamed from Project Perception (July preview). Six agents are GA: Alert Triage, Attack Investigation, Detection Authoring, Threat Intelligence, Recon and Posture Prioritization (FACT) [10].
- The Integrated SOC in Defender is GA. Sentinel SIEM features are included for eligible E5, E7 and Defender Suite customers. Sentinel is unsupported in the Azure portal after 2027-03-31 (FACT) [10][60].
- MDASH agentic code security is in an expanded private preview (FACT) [10].

**Readiness: Y / N / N** for Perception; **Y / P / S** for the Integrated SOC.

- Commercial: no Perception price is published, only a cost estimator. Ingestion rates for the bundle are not published (FACT) [10].
- Microsoft says the Triage agent covers about 80% of alerts, and that the cost of finding one high-quality vulnerability fell from about $300,000 to under $5 (MSFT-CLAIM) [10][3]. No independent efficacy data was found.

**The eight questions.**

- **Customer problem.** Security teams cannot keep up with alerts. They want agents to triage and investigate, and fewer tools to pay for.
- **Economic buyer.** The CISO.
- **Google opportunity at risk.** Google Security Operations in Microsoft security estates.
  - Google SecOps is GA. Its Triage and Investigation agents are GA per Google; Threat Hunting and other agents are previews (GOOGLE-CLAIM, M) [61].
  - Wiz is GA and scans Copilot Studio and Agent Platform agents (FACT) [61].
- **Changes the platform decision?** Yes, for SIEM. Bundling SIEM features into E5 and E7 changes the price comparison. The Sentinel portal deadline forces a decision within four months.
- **Type of advantage.** Commercial, through bundling, plus product.
- **More AI consumption on Microsoft?** Yes, through security agents and the Security Copilot units included in E5 and E7.
- **Google response urgent? Yes.** The forced Sentinel migration is a dated decision point in Microsoft security estates. [INPUT: SecOps pipeline in Microsoft security estates and the cost of a migration offer.]
- **What would change this view.**
  - Perception's price at scale turning out high.
  - Independent evidence on agent accuracy.
  - Customers staying on Sentinel through the transition.

### 11. Contact Center Intelligence and Foundry voice agents

**Records.** AI-048, AI-023, AI-009.

**Status.**

- Contact Center Intelligence layers Microsoft voice and digital agents over existing contact-center platforms, Genesys first. It is reported as GA by one trade source, CX Today; no Microsoft primary post was found (FACT for the report, M) [55].
- Avaya, Cisco and Five9 were reported signed on day two (secondary) [55].
- Foundry voice agents are GA across web, Teams Phone, Twilio, Genesys and SIP (FACT) [52].
- MAI Realtime 1 speech-to-speech is a private preview from $0.01 per audio minute (FACT) [14].

**Readiness: ? / N / N** for Contact Center Intelligence; **Y / N / S** for voice agents.

**The eight questions.**

- **Customer problem.** Contact centers want AI agents without replacing the platform they run on.
- **Economic buyer.** The head of customer service, with the CIO.
- **Google opportunity at risk.** Gemini in contact-center platforms.
  - CX Agent Studio is GA, but its GA date was not verified; its price is about $0.40 to $0.50 per session (FACT, M) [62].
  - Gemini 4 Live launched on the Gemini API on 12-02/03 and is not on Agent Platform (FACT, M) [25].
- **Changes the platform decision?** Possibly, where a contact-center platform partner makes Microsoft its default AI layer.
- **Type of advantage.** Distribution through contact-center partners.
- **More AI consumption on Microsoft?** Yes, if adopted: voice is a high-volume, per-minute workload.
- **Google response urgent? No.** The re:Invent plan already covers this with GT-06 (voice specialists into contact-center partners) and EC-05 (Gemini speech models inside contact-center platforms), both P1. The Microsoft evidence is one trade report and does not justify a higher priority.
- **What would change this view.**
  - A Microsoft primary announcement with prices and named production customers.
  - Genesys or another major platform making Microsoft its default.

### 12. Autopilot, Workspaces, Today and Copilot Code

**Records.** AI-037, AI-038, AI-041, AI-039.

**Status.**

- Autopilot, an always-on agent with its own Entra Agent ID and a named human manager, is Frontier-only: Private preview (FACT) [2][7].
- Copilot Workspaces, evolved from Copilot Notebooks, and Today are Frontier-only: Private preview (FACT) [2].
- Copilot Code is Frontier-only today, with GA planned for December: Announced (dated) (FACT) [2][7].

**Readiness: G / P / N.**

- Commercial: Autopilot is metered in Credits with a base fee of 100 Credits ($1) per agent-month. Final pricing comes "before broad availability" (FACT) [12][2]. Judson Althoff's two-hour keynote build used about 10,000 Credits, about $100 (MSFT-CLAIM) [3].
- Workspaces, Today's Feed and Copilot Code have no published rates.

**The eight questions.**

- **Customer problem.** Work that runs for hours or days, such as research, monitoring and app building, without a person driving each step.
- **Economic buyer.** Business-unit leaders, with the CIO.
- **Google opportunity at risk.** Gemini Enterprise's agent roadmap.
  - The Gemini agent and coworker agents with their own identity are Announced (undated) (FACT) [33].
  - Gemini Enterprise Projects (GA 09-04) and Gemini Notebook for business (GA) are the nearest shipped items (FACT) [32].
- **Changes the platform decision?** Not yet. Both companies have announced long-running agents; neither sells one generally.
- **Type of advantage.** Perception now. Microsoft showed working agents on stage; Google has shown none at a published stage.
- **More AI consumption on Microsoft?** Yes, if adopted. The keynote example implies about $50 an hour of Credits for one intensive session (ESTIMATE, L: about $100 over two hours, one demonstration).
- **Google response urgent? No.** Both sides are at the announcement stage. Comparing Microsoft's Frontier preview with Google's undated announcement is a like-for-like comparison of early items. Item 1 covers the GA gap.
- **What would change this view.**
  - Autopilot reaching GA with a price in early 2027.
  - Customer evidence of agents running unattended in production.

### 13. MAI models and MAI Licensed Weights

**Records.** AI-004, AI-005, AI-007, AI-008, AI-009, AI-010, AI-011.

**Status.**

- MAI Code 2 is GA in GitHub Copilot and "coming soon" to Foundry. MAI Code 2 Flash is GA in GitHub and a limited preview in Foundry (FACT) [14].
- MAI Image 2.7 and Cyber 2 Flash are public previews; MAI Realtime 1 is a private preview (FACT) [14].
- MAI Transcribe 2 now powers Dragon Copilot (FACT) [14].
- MAI Licensed Weights and Custom Models, which let a customer tune a MAI model and run it in its own Azure tenancy, are Announced (undated) (FACT) [14].

**Readiness: Y / P / N** for MAI Code 2; **G / N / V** for Licensed Weights.

- Microsoft: MAI Code 2 delivers "98% of GPT-6.1 Sol at 40% of the price" and "96% of Opus 5.5 at 5% of the price", and is not tuned for long-horizon agentic work (MSFT-CLAIM) [14].
- An independent audit found the 5% figure uses a 50% promotion ending 2027-05-17. At list price MAI Code 2 is about 10% of Opus 5.5 per task. Three of four benchmarks ran on Microsoft's own harness (INDEPENDENT, M) [15].
- No MAI model has an Artificial Analysis index score. MAI-Code-2.1 is #13 on Arena WebDev, provisional (INDEPENDENT, M) [63][64].
- AT&T's custom model beat GPT-6.1 Sol at one-fiftieth of the cost (MSFT-CLAIM) [14].

**The eight questions.**

- **Customer problem.** Lower cost per task for high-volume, bounded work; tuned models that stay in the customer's tenancy.
- **Economic buyer.** Engineering leaders for coding; the CIO for Licensed Weights.
- **Google opportunity at risk.** Gemini's price-performance position, and sovereign buyers who want a tuned model on their own terms.
  - Gemini 4 Hydrogen costs $1.50 / $7.50 and Neon $3 / $15 (FACT) [58].
  - Google offers Gemini on Google Distributed Cloud and open Gemma weights, but no licensed Gemini weights (FACT) [65].
- **Changes the platform decision?** Not yet. The claims are unreplicated and the price advantage is partly promotional.
- **Type of advantage.** Perception, and a lower cost to serve Microsoft's own products.
- **More AI consumption on Microsoft?** It moves GitHub and Copilot consumption from partner models to Microsoft's own, which raises Microsoft's margin more than its volume.
- **Google response urgent? No.** The models compete on price in narrow roles, which Microsoft itself states. The developer interest is real: the Microsoft AI model post drew 607 points on Hacker News, more than any Copilot or agent story (INDEPENDENT) [66][67].
- **What would change this view.**
  - An Artificial Analysis index score near the frontier.
  - Licensed Weights reaching GA with a price.
  - MAI Code 2 holding its price after the promotion ends.

### 14. GitHub Copilot Fusion and agent containment on Windows

**Records.** AI-057, AI-058, AI-059, AI-064.

**Status.**

- Copilot Fusion, multi-model orchestration by effort tier, has been GA since GitHub Universe on 10-28 (FACT) [68].
- Copilot for Enterprise packaging and the Copilot app are GA. Copilot Business costs $19 with 1,900 AI credits (FACT) [68][48].
- Fusion with local models on Hybrid Intelligence PCs is a public preview (FACT) [69].
- Microsoft Execution Containers' process containers are a preview. MXC is on by default in OpenAI Codex (MSFT-CLAIM) [69].

**Readiness: Y / Y / S** for Fusion.

- Microsoft says Fusion Max comes within 2 points of Claude Opus 5.5 Max on the Artificial Analysis Coding Agent Index at half the cost (MSFT-CLAIM). No independent run was found [68][70].

**The eight questions.**

- **Customer problem.** Developers want the best model for each task without picking one by hand, at a predictable cost.
- **Economic buyer.** The engineering leader.
- **Google opportunity at risk.** Gemini usage inside GitHub, and Antigravity as Google's single coding product.
  - Antigravity has been GA in Gemini Enterprise since 10-20, with 2.4M weekly active users (GOOGLE-CLAIM) [32][71]. Code Assist is retired from sale (FACT) [72].
  - GitHub Copilot lists Gemini 3.8 Flash and Gemini 4 Neon, Hydrogen, Carbon and Argon as GA (FACT, H for the listing; which plans include them was not verified) [114]. Displaced Code Assist users can keep using Gemini inside GitHub Copilot.
  - Fusion decides which model handles each request. Whether Fusion routes to Gemini was not verified.
- **Changes the platform decision?** For model consumption inside GitHub, yes: the router, not the developer, picks the model.
- **Type of advantage.** Distribution. GitHub and VS Code are Microsoft-owned. Developer surveys show Claude Code used by 65.5% of AI-tool users against 58.7% for GitHub Copilot (INDEPENDENT) [73], so the distribution is not exclusive.
- **More AI consumption on Microsoft?** Yes. Fusion can steer volume toward MAI Code 2 at Microsoft's margin, and Gemini use inside GitHub Copilot still earns Microsoft seat and credit revenue.
- **Google response urgent? Yes.** Gemini's share inside GitHub Copilot will follow coding quality and cost per task. This is the same fix as re:Invent P0-6 (agentic and coding model quality and efficiency). The Microsoft evidence supports it and does not change its priority. [INPUT: Gemini's terms, token share and revenue inside GitHub Copilot, and whether Fusion routes to Gemini.]
- **What would change this view.**
  - An independent Fusion benchmark.
  - Developers moving to tools outside both hyperscalers, which surveys already show for Cursor and Claude Code.

### 15. Microsoft-Decision-1.1, built on Gemma 4

**Records.** AI-006.

**Status.** GA on Foundry, OpenRouter and Vercel. It routes requests in Copilot and sets reasoning effort in Cowork (FACT) [13].

**Readiness: Y / Y / V.**

- Commercial: from $0.042 per 1M input tokens (FACT) [13].
- Built on "a mid-sized mixture-of-experts model, Gemma 4 26B A4B" (FACT, H) [13]. Google serves Gemma 4 26B on MaaS at $0.15 / $0.60 (FACT) [58].
- Microsoft says 4,000+ customers in about five weeks and an Artificial Analysis Decision Index score of 68 (MSFT-CLAIM) [13]. Its blog says "50x faster and 79x cheaper than GPT-6.1 Sol"; the stage recap says "10x faster, 200x cheaper than large LLMs". The two are inconsistent [13][3].

**The eight questions.**

- **Customer problem.** Cheap, fast decisions about which model to call and how hard to think.
- **Economic buyer.** Platform engineering.
- **Google opportunity at risk.** None directly. Google gains no revenue from Gemma inside Copilot.
- **Changes the platform decision?** No.
- **Type of advantage.** Product, through lower cost to serve, built on Google's open model.
- **More AI consumption on Microsoft?** It lowers Microsoft's own serving cost in Copilot.
- **Google response urgent? No.** It is evidence that Gemma is good enough for production routing at the largest assistant vendor. That is a perception asset for Google's open models.
- **What would change this view.** Microsoft rebasing the router on a MAI model, or Gemma licensing terms becoming an issue for either side.

### 16. OneLake as the common lake, and HorizonDB

**Records.** INF-028, INF-029, INF-019, INF-021.

**Status.**

- Azure Databricks native storage in OneLake: GA in Fabric, preview on the Azure Databricks side (FACT, M; one independent roundup) [20].
- OneLake Iceberg writes and credential vending: GA (FACT, M) [20].
- HorizonDB, a managed PostgreSQL-compatible database with vector indexing, is GA. Reports conflict on whether customer-managed keys are GA (FACT) [2][20].
- Fabric HorizonDB, serverless PostgreSQL inside Fabric, is a public preview (FACT) [2].

**Readiness: P / N / N** for Databricks storage; **Y / N / V** for HorizonDB.

- Production: LSEG uses HorizonDB for API services and an MCP layer (MSFT-CLAIM) [74]. "8x faster" from the stage has no stated baseline (MSFT-CLAIM) [3].

**The eight questions.**

- **Customer problem.** Data is split across Databricks, Fabric and operational databases. Agents need it in one governed place.
- **Economic buyer.** The chief data officer.
- **Google opportunity at risk.** BigQuery as the lake for agents in Azure and Databricks estates.
  - BigQuery cross-cloud connections to AWS, Azure and Salesforce Data 360 are GA since 11-25 (FACT) [57].
  - Borderless Lakehouse is Announced (undated) (FACT) [33].
  - AlloyDB AI is GA since 10-28 (FACT) [75].
- **Changes the platform decision?** In Databricks-on-Azure estates, it can make OneLake the default store.
- **Type of advantage.** Product and data gravity.
- **More AI consumption on Microsoft?** Yes, through Fabric capacity and Credits.
- **Google response urgent? No.** Google's cross-cloud query is GA and AlloyDB AI matches HorizonDB's headline features. The open item is Borderless Lakehouse's date, which re:Invent PE-07 and CM-06 already cover.
- **What would change this view.**
  - Databricks' own announcements confirming broad adoption of OneLake storage. They were not covered by the research.
  - HorizonDB prices well below AlloyDB.

### 17. Sovereign Private Cloud: Foundry Local and GitHub Enterprise Local

**Records.** AI-027 (with INF-056), INF-057, INF-058, INF-059, INF-060.

**Status.**

- Foundry Local on Azure Local, connected and fully disconnected, and GitHub Enterprise Local were announced on 10-20 to go GA at Ignite (FACT) [76].
- GA is reported only by secondary sources. Microsoft Learn still labels GitHub Enterprise Local a preview (FACT, M) [16][21].
- The Sovereign Control Panel is a public preview for the EU, for assessment only. Sovereign Public Cloud controls are GA, with Data Guardian still rolling out (FACT) [76].

**Readiness: ? / N / N.**

**The eight questions.**

- **Customer problem.** Governments and regulated firms need AI and developer tools in disconnected or in-country sites.
- **Economic buyer.** The public-sector CIO or the regulated firm's CISO.
- **Google opportunity at risk.** Gemini on Google Distributed Cloud.
  - Gemini on GDC air-gapped is GA and accredited to IL6 (FACT) [65]. Which Gemini generation runs air-gapped was not confirmed.
  - The research found no Google sovereign, on-premises coding appliance.
- **Changes the platform decision?** For disconnected coding, possibly. For sovereign and air-gapped AI on customer premises, Google is ahead: GDC serves Gemini, while Foundry Local serves open models today.
- **Type of advantage.** Product.
- **More AI consumption on Microsoft?** Modestly, through seats and Azure Local.
- **Google response urgent? No.** Google leads on air-gapped AI on customer premises, though the model generation there was not confirmed. The open fixes are already re:Invent CM-03 (publish GDC price ranges, lead times and an SLA) and GT-04 (sovereign play), both P1.
- **What would change this view.**
  - MAI Licensed Weights or OpenAI models running in Foundry Local disconnected.
  - A Microsoft GA post with prices.

### 18. Foundry agent runtime, evaluation and training

**Records.** AI-020, AI-015, AI-017, AI-021, INF-009.

**Status.**

- Hosted agents with enterprise networking are GA. Foundry on AKS is a preview, with hosted agents on AKS targeted for early December (FACT) [52][2].
- Insights, multi-turn evaluation and Agent Optimizer are GA (FACT) [2].
- Programmed Training, SFT and RL on open-weight models billed per token, is a public preview; RL Environments are private (FACT) [2].
- Toolboxes put versioned tools behind one MCP endpoint: GA (FACT) [52].

**Readiness: Y / Y / S** for hosted agents.

- Commercial: hosted agents cost $0.0994 per vCPU-hour against $0.085 for Google's Agent Runtime (FACT) [59][77].
- Foundry has more than 11,000 models and more than 120,000 customers, and its revenue more than tripled year on year (MSFT-CLAIM) [2][34].

**The eight questions.**

- **Customer problem.** Building, evaluating and tuning agents on one platform.
- **Economic buyer.** The head of AI engineering.
- **Google opportunity at risk.** Agent Platform in Azure-first accounts.
  - Agent Runtime, Agent Observability and Agent Registry are GA (FACT) [44].
  - Supervised fine-tuning for Gemini is GA; RL tuning is a preview; Gemini 4 is not tunable (FACT) [44].
- **Changes the platform decision?** No. This is parity.
- **Type of advantage.** Product parity, with distribution into Azure accounts.
- **More AI consumption on Microsoft?** Yes, in accounts already on Azure.
- **Google response urgent? No.** The runtime, evaluation and registry are at parity and Google's runtime price is lower. Programmed Training on open weights is a gap only for buyers who tune open models.
- **What would change this view.** Evidence that Agent Optimizer or Programmed Training measurably improves outcomes.

### 19. Silicon: Cobalt 200, Maia 200 and 300, Vera Rubin

**Records.** INF-001, INF-002, INF-003, INF-004.

**Status.**

- Cobalt 200 VMs are GA in 14 regions, with 23 targeted by end-2026 (FACT) [19]. D4ps_v7 lists at $0.196 an hour against $0.14 for the v6 equivalent in eastus2, about 40% more (FACT, H) [18].
- Maia 200 has been in production for Copilot, Teams, Cowork and MAI since January. It has no rentable SKU or price. Foundry and GitHub Copilot serving on Maia 200 "by end of year" is not verified (FACT, M) [78][79].
- Maia 300 production deployments begin in 2027, at multi-gigawatt scale (MSFT-CLAIM) [78].
- Vera Rubin NVL72 VMs are in an expanded preview, with no SKU, price or GA date (FACT) [80].

**Readiness: Y / Y / V** for Cobalt 200; **– / – / V** for Maia 200; **N / – / N** for Maia 300.

- Microsoft claims Cobalt 200 is "up to 50%" faster than Cobalt 100, Maia 200 gives "up to 1.7x more tokens per watt", and Maia 300 "40% more tokens per megawatt" than an unnamed GPU system (MSFT-CLAIM) [19][78].
- The Register notes the baseline system and workload are unnamed (INDEPENDENT) [81].
- No Maia result exists in any MLPerf round. In MLPerf Training v6.1, Google's Ironwood (8,192 chips) finished in 1.70 minutes and Azure's 10,240 GB200 GPUs in 2.36 minutes. That is about 42% fewer accelerator-minutes on Ironwood (FACT for results, H; ESTIMATE for the ratio, M, which MLCommons does not endorse). NVIDIA's own 10,240 GB300 GPUs finished in 1.38 minutes, using about the same accelerator-minutes as Ironwood. Ironwood is on a par with NVIDIA's current generation and ahead of Azure's GB200 fleet [50].

**The eight questions.**

- **Customer problem.** Lower cost per token over time, and general-purpose compute for agents and tools.
- **Economic buyer.** Infrastructure leaders; for Maia, only Microsoft itself.
- **Google opportunity at risk.** The TPU cost-per-token story, and Axion.
  - Ironwood is rentable at $12.00 per chip-hour on demand and $5.40 on a 3-year commitment (FACT) [82].
  - TPU 8t and 8i were announced on 2026-04-22; GA was not verified by 12-05 (FACT) [83].
- **Changes the platform decision?** No. Maia is not for rent.
- **Type of advantage.** Perception now. Maia lowers Microsoft's own cost to serve Copilot.
- **More AI consumption on Microsoft?** Not directly. Lower serving cost improves Microsoft's margin on Copilot and GitHub.
- **Google response urgent? No.** Google has the stronger public evidence. TPU 8 GA is already re:Invent P0-5. Microsoft's announcements do not change it.
- **What would change this view.**
  - A rentable Maia SKU with a price.
  - An independent Maia benchmark.
  - Microsoft's capacity gap closing. Microsoft said in October that "customer demand continues to exceed available supply" (MSFT-CLAIM) [34].

### Segment implications

| Segment | Items that matter most | Net effect for Google |
|---|---|---|
| AI-native startups | 5, 6, 7, 9 | Latency SLA and frontier model breadth favor Foundry in committed deals. Google's lower runtime price and Gemini 4 prices hold |
| Digital natives | 6, 14, 18 | Routing and GitHub distribution favor Microsoft. Parity on runtime and evaluation |
| Large enterprises | 1, 2, 3, 4, 8 | The strongest Microsoft position: one front door, one context layer, one control plane, one commitment |
| Regulated industries | 3, 10, 17 | Microsoft leads on endpoint and identity governance. Google leads on air-gapped AI on customer premises |
| Software companies and ISVs | 2, 8, 6 | IQ plugins and Copilot as a distribution channel pull ISVs toward Microsoft's surface |
| Developers and engineering leaders | 13, 14, 15 | GitHub distribution is strong but not exclusive; MAI models are cheap but unproven |
| CIOs, CTOs and CFOs | 1, 4, 7, 10 | Bundles and pooled commitments lower procurement friction for Microsoft; metered Credits create a predictability opening for Google only if Google's own billing is predictable |

**JAPAC.** No JAPAC-specific announcement was made at Ignite, and Microsoft gave no update on Microsoft 365 Copilot in-country processing (FACT) [84]. The re-scoped plan still puts Japan at 2028. The regional analysis is in the study's JAPAC document.

## Full inventory

Every de-duplicated record, grouped by area.

- Dates are 2026 unless shown and are written as month-day.
- Readiness is tech / commercial / production, using the codes defined at the start of this document.
- "Src" numbers refer to the source list at the end.
- Rows marked "pre-window, restated" were announced before 3 November and presented again at Ignite. They are counted. Rows marked "pre-announced 10-20" were promised in October and delivered during Ignite week.
- Status checks, JAPAC context rows and X rows (cross-checks) are shown in the last two tables and are not counted.

### Models

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-001 | OpenAI GPT-6.2 Astra and Sol in Foundry; 28 regions per InfoQ; no Microsoft blog found | 11-17, keynote | GA | Incremental | Y / Y / S | Astra $8 / $40, Sol $2 / $10 per 1M tokens (Global); EU Data Zone 1.2x | None: no OpenAI proprietary models on Agent Platform | High: OpenAI's newest models inside the Azure contract on day one | [1][16][85][8] |
| AI-002 | Claude Fable 5.2 and Mythos 5.2 in Foundry (Anthropic-hosted endpoint) | 11-09, blog (in window) | GA | Incremental | Y / Y / N | Fable $8 / $40, the same on every channel | Fable 5.2 on Agent Platform (GA, same day); Mythos 5.2 not on the Vertex price list | Medium: parity on Fable; Mythos gating unverified | [9][49][11] |
| AI-004 | MAI Code 2: GA in GitHub Copilot; Foundry "coming soon" | 11-17, keynote | GA | Incremental | Y / P / N | GitHub AI credits; Foundry price promotional | Gemini 4 models in Antigravity (GA) | High: Microsoft's own model inside the largest coding distribution | [14][15][64] |
| AI-005 | MAI Code 2 Flash: GA in GitHub; limited preview in Foundry | 11-17, Book of News | GA | Incremental | Y / P / N | $0.05 / $0.25 per 1M (Retail API meter, M); about 5 cents per task, promotional | Not verified | Medium: low-cost tier for coding volume | [14][2][18] |
| AI-006 | Microsoft-Decision-1.1 routing model, built on Google's Gemma 4 26B A4B | 11-17, keynote | GA | Incremental | Y / Y / V | From $0.042 per 1M input tokens | Gemma 4 26B A4B on MaaS, $0.15 / $0.60 (GA) | High: Copilot's router runs on Google's open model | [13][14][58] |
| AI-007 | MAI Image 2.7 and 2.7 Flash | 11-17, Book of News | Public preview | Incremental | P / Y / N | About $35 and $10 per 1,000 images | Nano Banana 2.1, Imagen 4 (GA) | Medium | [14][2][18] |
| AI-008 | MAI Cyber 2 Flash, inside MDASH | 11-17, Book of News | Public preview | Incremental | P / P / N | Output $0.25 per 1M (meter); "86% cheaper" than Cyber 1.1 Flash | CodeMender (Preview); Gemini cyber variant, allowlisted | Medium | [14][2][18] |
| AI-009 | MAI Realtime 1 speech-to-speech, via MAI Labs interest form | 11-17, blog | Private preview | Net-new | G / P / N | From $0.01 per audio minute | Gemini 4 Live on the Gemini API (launched 12-02/03; not on Agent Platform) | Medium: price anchor for voice agents | [14][25] |
| AI-010 | Dragon Copilot Transcribe moves to MAI Transcribe 2 | 11-17, blog | GA | Incremental | Y / P / V | $0.54 per audio hour (Retail API meter); a secondary report says $0.10 | Chirp, MedGemma (not verified) | Medium: healthcare documentation volume | [14][86][18] |
| AI-011 | MAI Licensed Weights and Custom Models, via "Frontier Company" | 11-17, keynote | Announced (undated) | Net-new | G / N / V | Not published | Gemini on GDC (GA); Gemma open weights (GA); no licensed Gemini weights | High: a tuned Microsoft model inside the customer's own tenancy | [14][3] |
| AI-012 | Meta Muse Wonder, Spark 1.3 and Ember "coming soon" to Foundry | 11-17, keynote | Announced (undated) | Incremental | N / N / N | Not published | Meta Muse on MaaS (Preview) | Medium | [52][3] |
| AI-013 | fal video models (Kling, LTX, MiniMax) and Baseten serverless on Foundry | 11-17, Book of News | Public preview | Incremental | P / P / N | Pay as you go; access by request | Veo 3.1 (GA) | Low | [2][52] |
| AI-014 | Realtime Flash 1, Partner Voices and VASA-2 Photo Avatar for voice agents | 11-17, blog | Public preview | Incremental | P / P / N | Voice Live pricing | Not verified | Low | [52] |
| AI-070 | Content Understanding adds GPT-5.6, 6 and 6.1 | 11-11, blog (in window) | GA | Incremental | Y / P / S | Underlying model prices | Not verified | Low | [87] |

### Foundry platform, agents and developer tools

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-015 | Insights, multi-turn evaluation and Agent Optimizer (GA since October) | 11-17, Book of News | GA | Incremental | Y / N / S | Not published | Gen AI evaluation service; Agent Observability (GA 06-18) | Medium: parity | [2][52] |
| AI-016 | Evaluation previews: human annotation, rubric and audio evaluators, Decision-1 as judge | 11-17, blog | Public preview | Incremental | P / P / N | Judge about $0.12 per 1,000 calls | Gen AI evaluation service (GA) | Low | [52] |
| AI-017 | Programmed Training (SFT and RL on open weights); Managed Training (renamed fine-tuning); RL Environments (private) | 11-17, Book of News | Public preview | Net-new | P / P / N | Per token; rate not published | SFT for Gemini (GA 10-19); RL tuning (Preview); Gemini 4 not tunable | Medium: training on open-weight models | [2][52] |
| AI-018 | Managed Compute for 150+ open models on dedicated GPUs | 11-20, blog | GA | Incremental | Y / Y / S | A100 $3.95, H100 $7.91, H200 $9.10 per GPU-hour | Model Garden self-deploy (GA) | Medium | [87][88] |
| AI-019 | Model router "Auto" mode across 32 regions; 45-model pool; Messages API for Claude | 11-17, keynote | Public preview | Incremental | P / N / N | Not published; "up to 65%" savings claimed | No Google model router verified | High: decides which model receives the tokens | [2][52][16] |
| AI-020 | Foundry Agent Service: hosted agents with enterprise networking | 11-18, blog | GA | Incremental | Y / Y / S | Hosted agents $0.0994 per vCPU-hour | Agent Runtime (GA), $0.085 per vCPU-hour | Medium: parity on runtime | [52][87][59] |
| AI-021 | Toolboxes (versioned tools behind one MCP endpoint), A2A tool, tool policy, Snowflake, MongoDB and Databricks tools | 11-18, blog | GA | Net-new | Y / N / S | Not published | Agent Registry (GA 06-18); MCP Toolbox for Databases | Medium | [52][87] |
| AI-022 | Browser Automation updates: Live View and session recording (GA); VNet and own proxy | 11-18, blog | GA | Incremental | Y / N / S | Not published | Computer use (GA 10-30); sandboxes (GA 09-09) | Low | [52][87] |
| AI-024 | Autonomous agents with Entra agent user and Microsoft 365 accounts (Frontier); external-agent registration (GA) | 11-17, blog | Private preview | Net-new | G / N / N | Frontier licensing | Coworker agents with own identity (Announced, undated) | Medium | [52] |
| AI-025 | Foundry Dev Pack and CLI (`azd ai`) | 11-18, blog | GA | Rebrand/repackage | Y / – / S | n/a | ADK (GA) | Low | [52][87] |
| AI-026 | Fleet and Operations, cost views and budgets (GPT tokens only); guardrail custom rules (private) | 11-17, blog | Public preview | Incremental | P / N / N | Not published | Billing budgets; Gemini Enterprise spend controls (GA 11-05) | Medium: spend control for agents | [52] |
| AI-028 | Microsoft Copilot SDK 2.0: renamed GitHub Copilot SDK; Rust runtime; six languages | 11-17, Book of News | GA | Rebrand/repackage | Y / N / S | Not published | ADK (GA); Antigravity SDK | Medium: Copilot's agent harness offered to builders | [2][89][90] |

### Microsoft IQ and grounding

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-029 | Microsoft IQ: Work, Fabric, Foundry and Web IQ under one name, plus 350+ connectors | 11-17, keynote | GA | Rebrand/repackage | Y / Y / V | No new SKU | Gemini Enterprise data stores; Microsoft 365 data store (GA 11-19); "over 100" integrations | High: claims the enterprise context layer | [17][2][6] |
| AI-030 | IQ business plugins for Copilot, GitHub Copilot, Foundry, ChatGPT and Claude | 11-17, keynote | Private preview | Net-new | G / N / N | Not published | Not verified | High: Microsoft context supplied to rival assistants | [17][2] |
| AI-031 | Work IQ: business-app grounding, Retrieve, A2A, MCP policies; OpenAI and Anthropic plugins (GA claimed, unconfirmed) | 11-17, Book of News | GA | Incremental | Y / P / S | Work IQ APIs consume Credits | Workspace Intelligence (Announced, undated) | High: Microsoft 365 data exposed to agents under Microsoft's controls | [17][2] |
| AI-032 | Foundry IQ: knowledge graphs and Retriever-1 (preview); SharePoint source (GA); Serverless GA due December | 11-17, Book of News | Public preview | Incremental | P / P / N | Serverless usage-based; rates not captured | RAG Engine; Vertex AI Search (GA) | Medium | [2][52] |
| AI-033 + INF-032 | Fabric IQ in Copilot (GA, rollout pending); ontologies and Excel, ChatGPT and Claude connectors (preview) | 11-17, Book of News | GA | Incremental | Y / Y / S | No new SKU | Conversational Analytics API (GA 06-23); Looker semantic layer | Medium | [2][20] |
| AI-034 + AI-069 | Web IQ for all Azure customers: Auto, Places, Weather, health-aware ranking; Commerce (private) | 11-17, Book of News | GA | Incremental | Y / Y / S | From $1 per 1,000 calls | Grounding with Google Search, $14 per 1,000 grounded prompts after 5,000 free (GA) | High: lower entry price; units differ | [2][17][58] |

### Microsoft 365 Copilot

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-035 | The "new Copilot": Home with Chat and Cowork as the starting point for work | 11-17, keynote | GA | Incremental | Y / Y / V | In the $30 seat; Cowork usage in Credits | Gemini Enterprise (GA; Standard from $30, Business $21 for small firms); Gemini agent (Announced, undated) | High: one front door for Microsoft 365 work | [6][7][1] |
| AI-036 | Office in Copilot: full Word, Excel and PowerPoint with coauthoring inside the Copilot app | 11-17, Book of News | GA | Incremental | Y / Y / S | Included; no metering | Workspace with Gemini (GA) | High: the app suite becomes part of the AI surface | [2][7] |
| AI-003 | Claude Fable 5.2 in Cowork and Copilot Studio; manual OpenAI or Anthropic model choice | 11-17, blog | GA | Incremental | Y / Y / S | Frontier models billed in Credits | Claude Opus and Sonnet 5.5 in the Gemini Enterprise app (GA 10-15) | High: Claude sold inside the Microsoft 365 seat | [7][30][27] |
| AI-042 | Auto routing of model and reasoning effort (Decision-1.1); Auto in Cowork (Frontier) | 11-17, Book of News | GA | Incremental | Y / Y / S | Included | Not verified | Medium: lowers Microsoft's cost to serve | [2][7][13] |
| AI-037 | Autopilot: always-on agent with its own Entra Agent ID and a named manager (Frontier) | 11-17, keynote | Private preview | Net-new | G / P / N | Credits; 100 credits ($1) per agent-month plus use; final price later | Gemini agent; coworker agents (both Announced, undated) | High: agents licensed as workers in the tenant | [2][7][12][3] |
| AI-038 | Copilot Workspaces, evolved from Copilot Notebooks (Frontier) | 11-17, keynote | Private preview | Rebrand/repackage | G / N / N | Not published | Gemini Enterprise Projects (GA 09-04); Gemini Notebook for business (GA) | Medium | [2][7] |
| AI-039 | Copilot Code: apps, dashboards and widgets in natural language (Frontier now; GA planned December) | 11-17, keynote | Announced (dated) | Net-new | G / P / N | Credits | Not verified | Medium | [2][7] |
| AI-040 | Copilot Managed Runtime hosts Copilot-built apps in the tenant | 11-17, Book of News | GA | Net-new | Y / P / S | Credits | Not verified | Medium | [2][7] |
| AI-041 | Today: Brief (included) and Feed (Credits) (Frontier) | 11-17, Book of News | Private preview | Incremental | G / P / N | Brief included; Feed in Credits | AI Inbox in Gmail (Announced, undated) | Medium | [2][7] |
| AI-043 | Plugin catalog, unified registry and industry skill sets | 11-17, blog | Announced (undated) | Incremental | N / N / N | Not published | Agent Marketplace (GA 08-17); Gemini for Financial Services (Preview) | Medium | [7] |
| AI-044 | Copilot pricing: seat for "everyday AI" plus Copilot Credits for "advanced AI" | 09-25, pre-window, restated | GA | Incremental | Y / Y / S | Credits $0.01; Copilot Studio pack $200 per 25,000 | Gemini Enterprise editions and pay as you go (GA); spend controls (GA 11-05) | High: consumption pricing on the seat base | [30][31][12] |

### Business apps, partners and contact center

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-045 | Dynamics 365 Sales, Customer Service and ERP as plugins in Copilot | 11-17, keynote | GA | Incremental | Y / N / V | Not published | No first-party CRM or ERP; Salesforce and ServiceNow connectors (GA) | Medium: Microsoft's apps ride the Copilot front door | [2][7][55] |
| AI-046 | "Copilotforce": Salesforce in Copilot (preview); Sales Cloud in Teams (pilot) | 11-17, keynote | Public preview | Net-new | P / N / N | Not published | Agentforce Sales agents in Gemini Enterprise (GA 09-15, OTHER-CLAIM) | High: Google's CRM partner opens a Copilot front door | [2][55][1] |
| INF-030 | Salesforce Data 360 zero-copy with OneLake: query from Salesforce (GA); sharing into OneLake (preview) | 11-17, press | GA | Net-new | Y / N / S | Not published | BigQuery cross-cloud connection to Salesforce Data 360 (GA 11-25) | Medium: parity on zero-copy | [20][16] |
| AI-047 | Dynamics 365 Activate: Salesforce CRM migration (GA); SAP ECC discovery (status conflicts) | 11-17, Book of News | GA | Incremental | Y / N / N | Not published | None verified | Medium: a migration path off Salesforce | [2][55] |
| AI-023 | Foundry voice agents: web, Teams Phone, Twilio, Genesys, SIP | 11-17, blog | GA | Incremental | Y / N / S | Not published | CX Agent Studio (GA date not verified; about $0.40–0.50 per session) | Medium | [52][62] |
| AI-048 | Contact Center Intelligence: Microsoft agents over existing CCaaS, Genesys first; one trade source | 11-17, session | GA | Net-new | ? / N / N | Not published | CX Agent Studio (GA date not verified) | High: Microsoft agents inside the contact-center installed base | [55] |

### Agent governance and identity

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-052 | Agent 365 at $15 per user-month; included in E7 at $99 | 05-01, pre-window, restated | GA | Net-new | Y / Y / S | $15 standalone; E7 $99 | Agent Gateway and Agent Registry (GA 06-18) | High: a priced control plane for every agent | [42][29] |
| INF-048 | Agent 365 and Entra discovery adds 35 agent types (60 in all), including agents on AWS and Google Cloud | 11-17, blog | Public preview | Incremental | P / P / N | Agent 365 or E7 | Agent Gateway cross-cloud for EKS, AKS, OpenShift (Limited Preview, gated, since 11-11) | High: governs agents that run on Google Cloud | [10][3] |
| AI-051 + INF-050 | Governance: MCP tools, shadow and local agents (preview); plugin and skills governance, insights (GA); Action Center (December) | 11-17, Book of News | Public preview | Incremental | P / P / N | Insights free for Microsoft agents; full governance needs Agent 365 or E7 | Agent Registry (GA) | Medium | [2][7][91] |
| AI-053 + INF-047 + INF-053 | Entra Agent ID for local agents (Claude Code, Copilot CLI) and Autopilot; MCP Server for Enterprise (GA); MCP Firewall (preview) | 11-17, Book of News | Public preview | Incremental | P / P / N | Entra Suite, Agent 365 or E7 | Agent Identity 3LO for A2A (GA 11-13); federation to Entra | High: identity for rival coding agents sits in Entra | [2][10][16] |
| INF-040 | Agent 365 integration with API Management and AI Gateway (GA); MCP governance via LiteLLM (preview) | 11-17, Azure update | GA | Incremental | Y / P / S | Agent 365 or E7 | Agent Gateway with Model Armor (GA) | Medium | [54][2] |
| INF-041 | Entra Global Secure Access: agentic traffic (GA); MCP Firewall and unsanctioned-agent controls (preview) | 11-17, Book of News | GA | Net-new | Y / P / S | Entra Suite | Chrome Enterprise Premium shadow-AI reporting (GA 04-22) | Medium | [2] |
| INF-049 | Dynamic Agent Risk: runtime, posture and blast-radius signals | 11-17, Book of News | Public preview | Net-new | P / P / N | Agent 365 or E7 | Wiz AI-SPM (GA) | Medium | [2][10] |
| INF-051 | Intune governance of local AI agents | 11-17, Book of News | Public preview | Net-new | P / P / N | Intune Suite, in E5 from 07-01 | None: no Intune equivalent | Medium: an endpoint control Google lacks | [2][92] |
| AI-049 | Agent 365 Business Analytics: AI spend against completed work (Frontier) | 11-17, keynote | Private preview | Net-new | G / P / V | Needs a Copilot or Agent 365 license | Agent Observability (GA) | Medium: a CFO view of agent value | [2][7][3] |
| AI-050 | Agent 365 Cost Management and FinOps for AI | 11-17, Book of News | Public preview | Net-new | P / N / N | Not published | Billing budgets; spend controls (GA 11-05) | Medium | [2][7] |

### Security

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-054 + INF-044 | Defender runtime protection for local agents: Claude Code, Copilot CLI, Claude Desktop, VS Code; network-based for others | 11-17, Book of News | GA | Net-new | Y / Y / S | Defender for Endpoint P2 | None found | High: endpoint control over every coding agent | [2][16] |
| INF-042 + AI-055 | Microsoft Perception: six security agents (formerly Project Perception, July preview) | 11-17, keynote | GA | Incremental | Y / N / N | Not published; cost estimator only | SecOps agents: Triage and Investigation GA per Google; others Preview | High: agentic SOC sold into the Defender base | [10][2][3] |
| INF-043 | Integrated SOC in Defender; Sentinel SIEM features bundled into E5 and E7; Sentinel leaves the Azure portal after 2027-03-31 | 11-17, Book of News | GA | Rebrand/repackage | Y / P / S | Included for eligible E5, E7 and Defender Suite; ingestion rates not published | Google Security Operations (GA) | High: SIEM bundled into the suite Google sells against | [10][2][60] |
| INF-045 | Vulnerability shielding: temporary compensating controls | 11-17, Book of News | Public preview | Net-new | P / N / N | Not published | Wiz, Security Command Center (not verified) | Medium | [10][2] |
| INF-046 | Codename MDASH agentic code security: expanded preview; MAI-Cyber-2 | 11-17, Book of News | Private preview | Incremental | G / N / N | Not published | CodeMender (Preview) | Medium | [10][2] |
| INF-052 | Purview for AI: classification GA January 2027; grounding protection preview | 11-17, Book of News | Announced (dated) | Incremental | N / N / N | Not published | Sensitive Data Protection and Model Armor (GA); no Purview equivalent | Medium | [10][2] |
| AI-056 + INF-054 | AI Transparency Initiative: 40+ organizations aligned with NIST agent standards | 11-17, keynote | Announced (undated) | Net-new | – / – / – | n/a | CoSAI, SAIF (not verified) | Low | [1][3] |

### Coding and GitHub

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-057 | GitHub Copilot Fusion: multi-model orchestration by effort tier | 10-28, pre-window (Universe), restated | GA | Net-new | Y / Y / S | No orchestration fee; models billed in AI credits | Antigravity Orchestrator mode (GA) | High: GitHub chooses the model mix for developers | [68][70][1] |
| AI-058 | Copilot for Enterprise packaging, Copilot app, automations | 10-28, pre-window (Universe), restated | GA | Incremental | Y / Y / S | Business $19 with 1,900 credits; Enterprise $39; Max $100 | Antigravity in Gemini Enterprise (GA 10-20); Code Assist retired from sale | Medium | [68][48] |
| AI-059 | Fusion with local models on Hybrid Intelligence PCs (MAI Code 1.1 Flash) | 11-17, blog | Public preview | Net-new | P / N / N | Not published | Not verified | Medium | [69][93] |
| AI-060 | GitHub Copilot modernization: rulebooks and bring-your-own-model (GA); app and database modernization (preview) | 11-17, Book of News | GA | Incremental | Y / N / S | Not published | Not verified | Medium | [2][16] |
| AI-062 | Demonstration: 5,000 concurrent agents on one repository at 7,200 commits per second | 11-17, keynote | Not verified | Incremental | – / – / – | n/a | Not verified | Low: a demonstration, not a product | [3] |

### Windows and devices

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-063 | Hybrid Intelligence developer preview; Copilot local context and actions "coming soon" | 11-17, blog | Public preview | Incremental | P / N / N | Not published | Gemini Nano on Chrome and Android (not verified) | Medium | [69][93] |
| AI-064 | Microsoft Execution Containers: process containers (preview); on by default in OpenAI Codex | 11-17, blog | Public preview | Incremental | P / – / V | Part of Windows | None verified | Medium: Windows as the sandbox for rival agents | [69][2] |
| AI-065 | Windows 365 for Agents: Copilot Studio computer-use tool; Credits eligibility | 11-17, Book of News | GA | Incremental | Y / P / S | Credits; rate not published | Agent sandboxes and computer use (GA) | Medium | [2][69] |
| AI-066 | Windows 365 Cloud PCs running local models, up to 32 vCPU with GPU | 11-17, Book of News | GA | Incremental | Y / N / S | Not published | Not verified | Low | [2] |
| AI-067 | Edge for Business governed AI: skills recorder, managed agent browsing (preview) | 11-17, Book of News | Public preview | Incremental | P / – / N | Part of Edge | Gemini in Chrome with auto browse (GA) | Low | [2] |

### Silicon and accelerated compute

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| INF-001 | Cobalt 200 VMs: 132 Neoverse V3 cores, 3nm; 14 regions, 23 targeted by end-2026 | 11-17, Book of News | GA | Incremental | Y / Y / V | D4ps_v7 $0.196 per hour (Retail API) | Axion C4A and N4A (GA, not re-verified) | Medium: parity on Arm CPUs | [19][2][18] |
| INF-002 | Maia 300: production from 2027, multi-gigawatt | 10-12, pre-window, restated | Announced (dated) | Net-new | N / – / N | No customer SKU | TPU 8t and 8i (announced 04-22; GA not verified); Ironwood (GA) | High: sets Microsoft's cost to serve from 2027 | [78][81][3] |
| INF-003 | Maia 200 in production for Copilot; GitHub and Foundry serving "by end of year" | 10-12, pre-window, restated | Announced (dated) | Incremental | – / – / V | No customer SKU | Ironwood, rentable at $12.00 per chip-hour on demand (GA) | Medium: first-party only | [78][94][79] |
| INF-004 | Vera Rubin NVL72 VMs: expanded preview; no SKU, price or GA date | 11-19, NVIDIA press | Private preview | Incremental | G / N / N | Not published | A5X (Private preview since 10-21; reservation) | Medium | [80][95] |
| INF-005 | Confidential multi-GPU computing on Vera Rubin NVL72 | 11-17, Book of News | Public preview | Net-new | P / N / N | Not published | Confidential GPU VMs (not verified) | Medium | [2][80] |
| INF-006 | Confidential containers (AKS Kata CoCo) and clean rooms | 11-17, Book of News | Public preview | Incremental | P / N / N | Not published | Confidential GKE nodes; Confidential Space (GA) | Low | [2][76] |

### Kubernetes and agent infrastructure

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| INF-009 | Deploy Foundry models and agents to customer-owned AKS clusters | 11-17, Book of News | Public preview | Net-new | P / N / N | AKS and VM consumption | Model Garden deploy to GKE; GKE Inference Gateway (GA) | Medium | [2][96] |
| INF-010 | Agent Sandbox for AKS: VM-level isolation per session | 11-17, Book of News | Public preview | Net-new | P / N / N | Not published | Agent sandboxes (GA 09-09) | Medium | [2][96] |
| INF-011 | Agent Grid: authenticated agent-to-agent, tool and model connections | 11-17, Book of News | Public preview | Net-new | P / N / N | Not published | Agent Gateway (GA 06-18); Agent Gateway for GKE (Preview 11-12) | Medium | [2][96] |
| INF-012 | Flex nodes: AKS on customer servers outside Azure | 11-17, Book of News | Public preview | Net-new | P / N / N | Not published | GKE attached clusters (GA) | Medium | [2][96] |
| INF-013 | AKS AI Manager: places deployments where GPU capacity exists | 11-17, blog | Not verified | Net-new | ? / N / N | Not published | GKE Dynamic Workload Scheduler (GA) | Low | [96] |
| INF-014 | AKS managed GPU node pools with GB200 and GB300 support | 11-17, session | GA | Incremental | Y / Y / S | No extra charge stated | GKE GPU node auto-provisioning (GA) | Low | [16][97] |
| INF-015 | Context caching for long-running agents, kept in the customer's tenant | 11-17, blog | Not verified | Net-new | ? / N / N | Not published | Gemini context caching; Memory Bank (GA) | Medium | [96] |

### Databases

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| INF-019 | HorizonDB: managed PostgreSQL-compatible database with vector indexing; customer-managed keys disputed | 11-17, Book of News | GA | Net-new | Y / N / V | Price page not checked | AlloyDB AI (GA 10-28) | Medium: closes a gap with AlloyDB | [2][74][20] |
| INF-020 | HorizonDB AI functions, model management and pipelines | 11-17, Book of News | Public preview | Net-new | P / N / N | Not published | AlloyDB AI functions (GA) | Medium | [2][74] |
| INF-021 | Fabric HorizonDB: serverless PostgreSQL inside Fabric | 11-17, Book of News | Public preview | Net-new | P / N / N | Fabric capacity or Credits | Not verified | Medium | [2][74] |
| INF-022 | Database Hub in Fabric: one control plane across Azure, on-premises and Fabric databases | 11-17, Book of News | GA | Net-new | Y / N / S | Not published | Database Center (not verified) | Medium | [2][74] |
| INF-023 | Cosmos DB: semantic reranker (GA); Agent Memory Toolkit | 11-17, Book of News | GA | Incremental | Y / N / S | Not published | Firestore, Spanner vector search (not verified) | Low | [2][74] |
| INF-024 | DocumentDB on Azure Arc and Azure Local | 11-17, Book of News | Public preview | Incremental | P / N / N | Not published | Firestore with MongoDB compatibility (not verified) | Low | [2][74] |
| INF-025 | Managed Redis 8; status conflicts (preview against "now available") | 11-17, Book of News | Public preview | Incremental | P / N / N | Not published | Memorystore (not verified) | Low | [2][74] |
| INF-026 | Azure SQL: free local development container (preview) and other updates | 11-17, Book of News | GA | Incremental | Y / P / S | Local container free | Cloud SQL for SQL Server (GA) | Low | [2][74] |
| INF-027 | PostgreSQL: Cobalt 200 compute (GA); Oracle-to-PostgreSQL migration (preview) | 11-17, Book of News | GA | Incremental | Y / N / S | Not published | Database Migration Service, Oracle to AlloyDB (GA) | Medium | [2][74] |

### Fabric and OneLake

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| INF-028 | Azure Databricks native storage in OneLake: GA in Fabric, preview in Azure Databricks | 11-17, blog | GA | Net-new | P / N / N | Not published | BigQuery cross-cloud (GA 11-25); Borderless Lakehouse (Announced, undated) | High: Databricks data lands in Microsoft's lake | [20] |
| INF-029 | OneLake Iceberg writes and credential vending (GA) | 11-17, blog | GA | Incremental | Y / N / S | Not published | BigLake Iceberg tables; BigQuery cross-cloud (GA) | Medium | [20] |
| INF-031 | Semantic views in OneLake on the Apache Ossie standard | 11-17, blog | Public preview | Net-new | P / N / N | Not published | Looker semantic layer (GA) | Medium | [20] |
| INF-033 | Fabric apps (Rayfin SDK and CLI) under OneLake governance | 11-17, Book of News | GA | Net-new | Y / P / S | Power BI Pro for custom data apps | Looker extensions, AppSheet (not verified) | Low | [2][74] |
| INF-034 | Fabric billing in Copilot Credits; Warehouse on-demand (preview); AI Flex Plan | 11-17, blog | Announced (undated) | Incremental | N / P / – | Rates not published; Flex Plan spans Credits, Foundry, GitHub AI and Security Copilot | BigQuery editions; Gemini Enterprise prepaid credits (GA 11-05) | High: one commitment across Microsoft's AI meters | [46][12] |
| INF-035 | Purview data governance products retire 2027-11-12; governance moves into the OneLake catalog | 11-17, blog | Announced (dated) | Rebrand/repackage | – / – / – | n/a | Dataplex Universal Catalog (GA) | Medium: a forced migration for governance buyers | [20] |
| INF-036 | Fabric data engineering, warehouse and Real-Time Intelligence; Dataflow Gen2 writes to BigQuery and S3 | 11-17, blog | Public preview | Incremental | P / N / N | Not published | BigQuery Data Engineering Agent (GA) | Low | [20] |

### Storage and networking

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| INF-037 | Blob Storage Turbo tier: SSD-backed tier inside standard accounts for AI and analytics | 11-17, Azure update | Public preview | Net-new | P / N / N | Not published | Rapid Storage; Anywhere Cache (not verified) | Medium | [98][97] |
| INF-038 | Session-based authentication for Blob and Data Lake Storage | 11-17, blog | Public preview | Incremental | P / N / N | Not published | Not verified | Low | [20] |
| INF-039 | Azure AI Gateway as a standalone service: routes apps and agents to models and MCP tools; 17 regions | 11-17, Azure update | GA | Rebrand/repackage | Y / P / S | Free until 2027-01-01; 10,000 free requests; $500 per gateway-month (secondary, L) | Agent Gateway (GA 06-18); Model Armor (GA 06-24) | High: a control point in front of every model | [22][53][23] |

### Sovereign, hybrid and regions

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-027 + INF-056 | Foundry Local on Azure Local, connected and fully disconnected; GA per InfoQ citing an MVP newsletter | 11-17, pre-announced 10-20 | GA | Incremental | ? / N / N | Not published | Gemini on GDC air-gapped (GA, IL6) | High: AI for disconnected sites | [76][16][99] |
| INF-057 | GitHub Enterprise Local with Copilot on local models; Learn page still says preview | 11-17, pre-announced 10-20 | GA | Net-new | ? / P / N | Per seat; Copilot and Foundry separate | None found | Medium: a sovereign coding appliance Google lacks | [76][16][21] |
| INF-058 | Sovereign Control Panel: EU only, assessment only | 11-17, pre-announced 10-20 | Public preview | Net-new | P / N / N | Not published | Assured Workloads (not verified) | Medium | [76][16] |
| INF-059 | Sovereign Public Cloud controls for EU and EFTA: Data Guardian, Production Touch Ledger | 10-20, pre-window, restated | GA | Incremental | Y / N / S | Not published | Google Cloud Data Boundary; Google Cloud Dedicated (GA) | Medium | [76] |
| INF-060 | Azure Local for Sovereign Private Cloud: multitenancy, rehoming; Microsoft 365 Local (preview) | 11-17, session | Public preview | Incremental | P / N / N | Not published | GDC connected and air-gapped (GA) | Medium | [76][16] |
| INF-008 + AI-068 | Windows Server 2028 preview with inference as a server pillar; Foundry on Windows Server (early access) | 11-17, Book of News | Public preview | Net-new | P / N / N | Not published | GDC (GA) | Medium: on-premises "token factories" | [2][96] |
| INF-016 | Azure Local on arm64 (NVIDIA Jetson Thor); Nemotron in Foundry Local | 11-19, NVIDIA press | Public preview | Incremental | P / N / N | Not published | GDC connected (GA) | Low | [80][16] |
| INF-017 | Windows Admin Center virtualization mode: up to 1,000 Hyper-V hosts | 11-17, session | GA | Incremental | Y / Y / S | No extra cost | None comparable | Low | [16] |
| INF-063 | Capacity framing on stage: 500+ datacenters, 80+ regions; no gigawatt or GPU figures | 11-17, keynote | Not verified | Incremental | – / – / – | n/a | Not comparable | Low | [46][3][100] |

### Operations and migration

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-061 + INF-066 | SRE Agent: customer-managed keys, Entra Agent ID, cross-agent communication | 11-17, Book of News | Public preview | Incremental | P / N / N | Not published | Gemini Cloud Assist (not verified) | Low | [2][16] |
| INF-018 | Chaos Studio Workspaces and AKS extension | 11-17, Book of News | GA | Incremental | Y / N / S | Not published | None identified | Low | [2] |
| INF-064 | Azure Monitor health models | 11-17, Book of News | GA | Incremental | Y / N / S | Not published | Cloud Monitoring (not verified) | Low | [2][46] |
| INF-065 | Azure Copilot deployment agent | 11-17, Book of News | GA | Incremental | Y / N / S | Not published | Gemini Cloud Assist (not verified) | Medium | [2][46] |
| INF-067 | Workload Center for Oracle and SAP | 11-17, Book of News | Private preview | Net-new | G / N / N | Not published | Not verified | Low | [2][46] |
| INF-068 | Azure Catalyst (formerly Azure Migrate); Catalyst agent | 11-17, Book of News | GA | Rebrand/repackage | Y / N / S | Not published | Migration Center (not verified) | Medium | [96][2] |

### Status checks and JAPAC context (not counted)

These records check earlier commitments or give regional context. None was announced at Ignite.

| ID | Item | Date | Status on 12-05 | What the research found | Src |
|---|---|---|---|---|---|
| INF-007 | ND MI455X v7 VMs on AMD Helios racks | 07-20 | Announced (undated) | No GA, region or price by Ignite | [101][102] |
| INF-055 | Security Copilot included in E5 and E7 (400 SCU a month per 1,000 users) | 04-20 | GA | Rollout start dates conflict | [103][104] |
| INF-061 + JP-002 | Microsoft 365 Copilot in-country processing, re-scoped as "local data inferencing" | 04-03 | Announced (dated) | Australia, India, UAE, UK and US by end-2026; Canada 2027; Japan 2028; eight countries dropped; no Ignite update | [84] |
| INF-062 | Saudi Arabia East region | 08-31 | Announced (dated) | Due in November; go-live not confirmed | [105] |
| JP-001 | US$10B Japan investment, 2026–29 | 04-03 | Announced (undated) | Context only | [106] |
| JP-003 | A$25B Australia investment to end-2029 | 04-23 | Announced (dated) | Context only | [107] |
| JP-004 | India South Central (Hyderabad) region | 09-21 | GA | Context only | [108] |
| JP-005 | NTT DATA tsuzumi 2 on Foundry | 05-20 | GA | Context only | [109] |
| JP-006 | Australia five-year Volume Sourcing Arrangement, including Copilot | 02-26 | GA | Context only | [110] |

### Cross-check items (not counted)

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| X-01 | Financially backed latency SLA for Provisioned Managed and Priority Processing deployments: at least 99% of minutes at or above each model's tokens-per-second target | December SLA document | GA (contract term) | Net-new | – / Y / S | 10% service credit | Gemini uptime SLA 99.5%; provisioned-throughput latency SLO names only Gemini 2.5 models | High: contract terms for latency-sensitive inference | [4][24] |
| X-02 | Copilot purchasable without a Microsoft 365 prerequisite; live the week after Ignite; not mentioned on stage | Ignite week, GeekWire | Not verified | Incremental | ? / ? / – | Not captured | Gemini Enterprise sold standalone (GA) | Medium: opens Copilot to non-Microsoft 365 estates | [28] |

## Rebrands, restatements and absences

An event can look bigger than it is for three reasons: new names on existing products, earlier news presented again, and numbers that are no longer reported. This section separates the three, so that the counts above can be read correctly.

### Rebrands and repackaging

Eight counted records are classed Rebrand/repackage. Two more renames sit inside records that also contain new capability, and those records are classed by the new part.

| Item | What changed | What is new underneath | Record | Src |
|---|---|---|---|---|
| Microsoft IQ | One name for Work IQ, Fabric IQ, Foundry IQ and Web IQ, plus 350+ connectors | No new SKU. The new parts are the business plugins (Frontier only) and Web IQ's lower price, counted separately | AI-029 | [17][2] |
| Microsoft Copilot SDK 2.0 | GitHub Copilot SDK renamed on 10-28, then released as 2.0 at Ignite | A Rust runtime and six languages; the harness behind Copilot offered to builders under the Microsoft name | AI-028 | [89][2][90] |
| Copilot Workspaces | Formerly Copilot Notebooks | Frontier only; no price | AI-038 | [2][7] |
| Azure AI Gateway | Gateway features that sat in API Management, now a standalone service | Routing to models and MCP tools in 17 regions; free until 2027-01-01 | INF-039 | [22][53] |
| Integrated SOC in Defender | Sentinel SIEM features bundled into E5 and E7; Sentinel leaves the Azure portal after 2027-03-31 | The bundle is new; the portal move was announced in January | INF-043 | [10][60] |
| Azure Catalyst | Formerly Azure Migrate | A Catalyst migration agent | INF-068 | [96][2] |
| Purview data governance | Products retire on 2027-11-12; governance moves into the OneLake catalog | A forced migration, not a capability | INF-035 | [20] |
| Foundry Dev Pack and CLI | Existing tools packaged together | A new `azd ai` command set | AI-025 | [52][87] |
| Managed Training | Renamed from managed fine-tuning | Counted as Net-new because Programmed Training on open weights is new | AI-017 | [2][52] |
| Microsoft Perception | Formerly Project Perception, in preview since July | Counted as Incremental: six agents now GA, with no price | INF-042 | [10][92] |

What this means:

- **Microsoft IQ is a name, not a product.** Forrester reports that customers were confused about whether they "needed to purchase all four products" (INDEPENDENT) [41]. Constellation describes the same move more favorably: "Models are a commodity … the value is in the context" (INDEPENDENT) [40]. The name matters even without a SKU. It claims the "enterprise context layer" as a category, and Google's equivalent is spread across Gemini Enterprise data stores, connectors and Workspace Intelligence [32][39].
- **The SDK rename moves a developer asset from GitHub to Microsoft.** The SDK that runs GitHub Copilot's agent loop is now offered as a general way to build agents on Microsoft's harness (FACT) [89][90]. It competes with Google's ADK for builder mindshare, not for consumption directly.
- **Renames are frequent.** Microsoft renamed three AI products on 2026-11-17 alone [2]. The study's delivery ledger counts about 19 AI-related renames in the 36 months to November 2026, roughly one every two months (ESTIMATE, M; method: dated renames in Microsoft's own announcements, counted by the ledger). Google also renames often: Bard, Duet AI, Agentspace, and Vertex AI to Gemini Enterprise Agent Platform (FACT, from the study's Google delivery ledger). This is not a point of difference to sell against.
- **What a rename costs a customer.** Capability usually persists. The cost falls on documentation, procurement SKUs, contract references and admin policies. Renames have often traveled with a platform change, such as the new Foundry portal and Agent Service v2 in 2025, so a rename is a prompt to check for API changes (HYPOTHESIS, M).

### Restatements presented as news

These items were announced before Ignite and presented again there. They are counted once, at their original novelty, and flagged in the inventory. Seven rows are "pre-window, restated" and three are "pre-announced 10-20". Without those ten rows, 113 counted announcements were first made in the window.

| Item | First announced | What Ignite added | Records | Src |
|---|---|---|---|---|
| Copilot pricing model: a seat for "everyday AI" plus Copilot Credits for "advanced AI" | 09-25 | The December Copilot Credits Guide, with the AI Flex Plan and Autopilot's base fee | AI-044 | [30][12] |
| Agent 365 GA at $15 per user-month, and Microsoft 365 E7 at $99 | 05-01 | "50M+ agents" (MSFT-CLAIM); Business Analytics (Frontier); governance operations in preview | AI-052 | [42][3] |
| GitHub Universe: Copilot Fusion and Copilot for Enterprise packaging | 10-28 | Restated on stage. MAI Code 2 inside GitHub Copilot is the new part, counted under the MAI models | AI-057, AI-058 | [68][111] |
| Maia 300 and the Maia 200 status | 10-12 | No new figure, SKU or date | INF-002, INF-003 | [78][81] |
| Sovereignty package | 10-20 | Three promised items delivered during Ignite week: Foundry Local GA (secondary sources only), GitHub Enterprise Local and the Sovereign Control Panel in preview. The Sovereign Public Cloud controls were restated | AI-027, INF-057, 058, 059 | [76][99][16] |
| Claude Fable 5.2 and Mythos 5.2 in Foundry | 11-09, in the window but before the event | Nadella cited "Fable 5.2 released last week" on stage | AI-002 | [9][3] |
| Foundry has over 120,000 customers and Foundry revenue "more than tripled" | 10-28, earnings call | Background to the Foundry news; not counted as an announcement | – | [34] |

Restatement is normal event practice for both vendors. The point for readers is narrower. The Copilot pricing change, Agent 365 and Copilot Fusion are among the most consequential items in this document, and none of them was first announced at Ignite. Ignite raised their visibility, not their novelty, and Google has already had weeks or months to respond.

### Notable absences

Each absence below was confirmed against the research files. "Not found" means no evidence was found within the research budget. It is not proof that something does not exist.

| Absence | What the research found | Why it matters to Google | Src |
|---|---|---|---|
| No paid Copilot seat count | The last figure was over 30M in July 2026. Microsoft withheld it on the October call and gave none at Ignite. It reported usage instead: daily users up about 50% quarter on quarter, and customers with more than 50,000 seats up more than 8x (MSFT-CLAIM). Seat share is about 6% (ESTIMATE, M: 30M set against Microsoft's earlier "about 3% at 15M" framing) | Read this as opacity, not failure. Usage and E7 adoption are growing on Microsoft's own figures. A Google pitch built on "Copilot is failing" would rest on missing data | [34][37] |
| Windows agents "still coming" | Agents built into Windows 11, promised at Ignite 2025, did not ship. Thurrott expects seamless integration "late 2027 at the earliest" (INDEPENDENT). Ignite added containment pieces: MXC process containers in preview and micro-VMs as an experiment. MCP on Windows and Recall were not mentioned | Microsoft's endpoint work at Ignite was about securing other vendors' agents, not about its own agent experience on the desktop | [93][69] |
| No Microsoft Agent Framework or Copilot Studio headline | Neither appears as a headline in the Book of News. The Copilot Studio refresh shipped in August, per the AI inventory (not re-verified). Agent Framework's status was not established | Microsoft's builder story moved to Foundry hosted agents and the Copilot SDK. Low-code agent building was not the focus | [2] |
| No rentable Maia SKU | Maia 200 has served Microsoft's own workloads since January. No SKU, price, MLPerf, InferenceX or Artificial Analysis entry exists | Google's TPU cost-per-token argument is not challenged by Maia evidence today | [78][50] |
| No AI revenue run-rate | The last figure was above $37B in March 2026 (MSFT-CLAIM). None was given in July, in October or at Ignite | No current Microsoft AI revenue figure exists to compare against | [26][34] |
| No JAPAC announcement, and no in-country processing update | No JAPAC-specific item was found. Microsoft 365 Copilot in-country processing stays re-scoped: Australia, India, UAE, UK and US by end-2026, Canada in 2027, Japan in 2028, eight countries dropped | The regional gap remains open. The study's JAPAC document covers it | [84] |
| No prices for Autopilot, Workspaces, Today or Copilot Code | Autopilot has a base of 100 Copilot Credits ($1) per agent-month plus use, with a final price still to come. The others are billed in Credits with no per-feature rate | Buyers cannot model the cost of the agentic experiences yet. Predictable published pricing is a Google opening only if Google publishes its own (re:Invent CM-04) | [12][2][7] |
| No capacity figures | No gigawatt, GPU, token or Fairwater numbers were given. In October Microsoft said "customer demand continues to exceed available supply" (MSFT-CLAIM). Trade press reported Azure capacity delays | Capacity assurance remains a live argument for Google in large inference deals (re:Invent P0-1) | [34][100] |
| No independent score for MAI models | No MAI model has an Artificial Analysis index score. There is one independent audit of MAI Code 2's price claim and one provisional Arena placement for MAI-Code-2.1 (#13 on WebDev, above Gemini 4 Hydrogen) | Microsoft's own-model claims remain claims | [63][15][64] |
| No GPT-6.2 provisioned-throughput price | The Azure provisioned-throughput table has no GPT-6.2 row | Buyers cannot yet price the new latency SLA on the newest OpenAI models through provisioned throughput (HYPOTHESIS, M) | [8] |
| No Vera Rubin or MI455X SKU | Vera Rubin NVL72 is in expanded preview, with no SKU, price or GA date. ND MI455X v7 has no GA, region or price | Accelerator parity; no change for Google | [80][101][102] |
| No November Secure Future Initiative report, and nothing new for Azure Government | Neither was found in the window (research gap). The latest Azure Government AI change found dates from January 2026 | Neither changes a current Google opportunity | Research gap |

**Context for these absences.** Ignite opened four days after a Microsoft 365 outage of about 24 hours on 12–13 November. It affected Exchange Online, Outlook, Teams, SharePoint, Copilot and Defender (FACT, H) [112]. Nadella opened the keynote with an apology (FACT, H) [1]. On 11-24 Reuters reported that Microsoft had declared a "Code Red", with an internal target to resolve future worldwide failures within an hour. That is an internal target, not an SLA (INDEPENDENT) [113]. Google has had incidents too, but the research found none of comparable length in 2025–26. Reliability is a fair question for buyers to ask both vendors. It is not a theme for Google to lead with.

## Open questions

Each question lists what would answer it. Microsoft questions can be answered from public sources as they appear. Google questions need internal confirmation.

**Microsoft**

1. **Agentic experience prices.** What will Autopilot, Workspaces, Today and Copilot Code cost per agent or per task? Copilot Code GA is planned for December. Answered by an update to the Copilot Credits Guide or the Microsoft 365 Copilot price page [12][2].
2. **AI Flex Plan terms.** What are the discount tiers, minimum commitment and term? Do Azure consumption commitments count toward it, and does it draw down for third-party models? [12]
3. **Default usage billing through CSP.** Trade press reports that usage-based billing became the default for Copilot Business sold through CSP on 2026-12-01, with a default cap of 4,000 credits (FACT, M, reported) [37]. No Microsoft licensing page was found that states it. Is the cap per tenant or per user? Answered by a Partner Center or licensing notice.
4. **Plugin status.** The Microsoft IQ blog calls the Work IQ plugins for OpenAI and Anthropic assistants GA. The Book of News says "coming soon" [17][2]. When will the IQ business plugins leave the Frontier program?
5. **Contact Center Intelligence.** CX Today is the only source [55]. A Microsoft primary source, a price and the list of CCaaS partners beyond Genesys are all missing.
6. **Foundry Local and GitHub Enterprise Local.** Is either GA? Only secondary sources say so, and Microsoft Learn still says preview for GitHub Enterprise Local [16][21].
7. **Maia 200 serving Foundry and GitHub Copilot.** Did it happen "by end of year" [78]? This can be checked after 2026-12-31.
8. **AI Gateway paid terms.** What does the gateway cost after 2027-01-01? Do the 10,000 free requests apply per gateway or per subscription [22][23]?
9. **Latency SLA scope.** Which models are covered, and what is each model's tokens-per-second target [4]?
10. **MAI models.** What do independent benchmarks show, and what will MAI Code 2 cost after the promotion ends on 2027-05-17 [15][63]?
11. **Copilot Fusion.** GitHub Copilot lists Gemini models as GA [114]. Does Fusion route to them, and which plans include them [68][70]?
12. **Web IQ.** Which features does the $1 tier include, and how does its quality compare with Grounding with Google Search [2][58]?
13. **Salesforce in Copilot.** When will the Copilot and Teams integrations with Salesforce reach GA [55][2]?
14. **Data services.** Are HorizonDB customer-managed keys GA or still preview [2][20]? What does HorizonDB cost? The research did not check that price page. Cobalt 200 is answered: D4ps_v7 lists at $0.196 an hour (FACT, H) [18].
15. **Copilot without Microsoft 365.** Which SKU and price apply to Copilot bought without a Microsoft 365 prerequisite [28]?

**Google**

16. **Gemini agent.** What is its stage and date? It is Announced (undated) on public evidence [33]. [INPUT: product management confirmation of stage and date]
17. **Agent Gateway across clouds.** When will Agent Gateway govern agents running on EKS and AKS (re:Invent PE-07)? [INPUT: product management confirmation of GA date]
18. **Latency SLO for Gemini 4.** Will the provisioned-throughput latency SLO cover Gemini 4 models, and will it carry service credits (re:Invent PE-02)? [24] [INPUT: product management and legal confirmation]
19. **CX Agent Studio.** What is its GA date [62]? [INPUT: product management confirmation]
20. **TPU 8t and 8i.** When will they reach GA (re:Invent P0-5) [83]? [INPUT: product management confirmation]
21. **Commitment pooling.** Can one Google commitment fund Gemini Enterprise, Agent Platform, Workspace AI and Antigravity, as the AI Flex Plan does for Microsoft (re:Invent P0-2 and CM-01)? [INPUT: commercial policy confirmation]

## Sources

1. Satya sorry for SaaS-y snafu, look over there, more AI — The Register, 2026-11-17. https://www.theregister.com/ai-and-ml/2026/11/17/satya-sorry-for-saas-y-snafu-look-over-there,more-ai/5310594
2. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
3. Ignite 2026 keynote recap (Korean) — Microsoft Azure Korea community blog, 2026-11-18. https://microsoft.github.io/azurekorea/ignite-2026-keynote-recap/
4. Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx
5. Nadella once again makes the case for Copilot as the OS for work — Reworked, 2026-11-20. https://www.reworked.co/digital-workplace/microsoft-ignite-nadella-once-again-makes-the-case-for-copilot-as-the-os-for-work/
6. Microsoft Ignite 2026: Empowering human ambition, intelligence and trust — Microsoft Source, 2026-11-17. https://news.microsoft.com/source/2026/11/17/microsoft-ignite-2026-empowering-human-ambition-intelligence-and-trust/
7. Copilot at Microsoft Ignite: expanding what's possible with intelligence built for work — Microsoft Copilot Blog, 2026-11-17. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
8. Azure OpenAI Service pricing — Microsoft, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
9. Anthropic's Claude Fable 5.2 and Mythos 5.2 AI Models Are Now Available in Microsoft Foundry — Windows Report, 2026-11 (day not recorded). https://windowsreport.com/?p=1515323
10. Security for the agentic era, powered by Microsoft Perception — Microsoft Security Blog, 2026-11-17. https://microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception
11. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
12. Microsoft Copilot Credits Guide, December 2026 — Microsoft, 2026-12-01. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
13. Microsoft-Decision-1.1 generally available — Microsoft Office of the CTO, 2026-11-17. https://commandline.microsoft.com/microsoft-decision-model-ga/
14. Microsoft Ignite 2026: seven new world-class models at scalable price-performance — Microsoft AI, 2026-11-17. https://microsoft.ai/news/microsoft-ignite-2026/
15. MAI Code 2 is 96% of Opus 5.5, but 5% is a promo price — Botmonster, 2026-11-30. https://botmonster.com/ai/mai-code-2-is-96-of-opus-5-5-but-5-is-a-promo-price/
16. Recap of Microsoft Ignite 2026 — InfoQ, 2026-11-26. https://infoq.com/news/2026/11/microsoft-ignite-2026-recap
17. Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent
18. Azure Retail Prices API — Microsoft, 2026-12-05 (accessed). https://prices.azure.com/api/retail/prices
19. Azure Cobalt 200 VMs now available: proven on real workloads and built for the agentic era — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/
20. Microsoft Ignite Announcements Nov 2026 — SQLServerCentral (James Serra), 2026-12-01. https://www.sqlservercentral.com/?p=5107146
21. GitHub Enterprise Local overview — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/azure/azure-sovereign-clouds/private/github-local/github-local-overview
22. AZ580080, Generally Available: Azure AI Gateway — Azure Updates (mirror), 2026-11-17. https://mc.merill.net/message/AZ580080
23. Azure AI Gateway: differences from API Management, pricing (Japanese) — issoh.co.jp, 2026-11 (day not recorded). https://www.issoh.co.jp/tech/details/20004/
24. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
25. Google ships Gemini 4 Live and Live Translate — KnowFlowHub, 2026-12-04. https://www.knowflowhub.com/en/content/news/2026-12-04/gemini-4-live-2026-12-03
26. Microsoft FY26 Q3 press release — Microsoft Investor Relations, 2026-04-29. https://www.microsoft.com/en-us/investor/earnings/fy-2026-q3/press-release-webcast
27. Claude Fable 5.2 in Copilot Cowork and Copilot Studio — Windows Blog Japan, 2026-11 (day not recorded). https://blogs.windows.com/japan/?p=47783
28. Copilot without M365 and more news you didn't hear (but maybe should have) at Microsoft Ignite — GeekWire, 2026-11 (day not recorded). https://geekwire.com/2026/copilot-without-m365-and-more-news-you-didnt-hear-but-maybe-should-have-at-microsoft-ignite
29. Microsoft 365 Copilot pricing — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
30. Evolution of the Copilot pricing model — Microsoft Tech Community, 2026-09-25. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416
31. Copilot Credits licensing guidance — Microsoft Licensing, 2026-12-05 (accessed). https://www.microsoft.com/licensing/guidance/Copilot-Credits
32. Gemini Enterprise release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
33. Welcome to Gemini at Work 2026: Introducing the Gemini agent — Google Cloud Blog, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
34. Microsoft FY27 Q1 earnings conference call — Microsoft Investor Relations, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
35. UK government trial of M365 Copilot finds no clear productivity boost — The Register, 2025-09-04. https://www.theregister.com/2025/09/04/m365_copilot_uk_government
36. Microsoft 365 Copilot Experiment: Cross-Government Findings Report — GOV.UK, 2025-06-02. https://www.gov.uk/government/publications/microsoft-365-copilot-experiment-cross-government-findings-report
37. Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
38. Gemini Enterprise — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/gemini-enterprise
39. Introducing Workspace Intelligence — Google Workspace Blog, 2026-04-22. https://workspace.google.com/blog/product-announcements/introducing-workspace-intelligence
40. At Ignite 2026, Microsoft makes case to be your work operating system, intelligence layer — Constellation Research, 2026-11-17. https://www.constellationr.com/insights/news/ignite-2026-microsoft-makes-case-be-your-work-operating-system-intelligence-layer
41. Microsoft Ignite 2026: A Promise To Do Better — Forrester, 2026-11-24. https://www.forrester.com/blogs/microsoft-ignite-2026-a-promise-to-do-better/
42. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026-05-01. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
43. Gartner First Take on Microsoft Agent 365 (abstract) — Gartner, 2026-03 (day not recorded). https://www.gartner.com/en/documents/7567237
44. Gemini Enterprise Agent Platform release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
45. Federating Google Cloud with Microsoft Entra ID — Google Cloud Architecture Center, 2026-12-05 (accessed). https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory
46. Microsoft Ignite 2026: What's new in Azure, the platform purpose-built for AI — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/
47. AI features and pricing updates for Google Workspace Business editions — Google Workspace, 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
48. Usage-based billing for organizations and enterprises — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises
49. Pricing, including Claude in Microsoft Foundry pricing — Anthropic, 2026-12-05 (accessed). https://platform.claude.com/docs/en/about-claude/pricing
50. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
51. The next phase of the Microsoft-OpenAI partnership — Official Microsoft Blog, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
52. What's new in Microsoft Foundry at Ignite 2026 — Microsoft DevBlogs, 2026-11-24. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
53. Azure AI Gateway GA — InfoQ, 2026-11 (day not recorded). https://infoq.com/news/2026/11/azure-ai-gateway-ga/
54. AZ580055, Generally Available: Microsoft Agent 365 integration with Azure API Management and Azure AI Gateway — Azure Updates (mirror), 2026-11-17. https://mc.merill.net/message/AZ580055
55. Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too — CX Today, 2026-11-18. https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce
56. Salesforce and Google Cloud unify infrastructure and agents — Salesforce, 2026-09-15. https://www.salesforce.com/ca/news/stories/salesforce-google-cloud-unify-infrastructure-and-agents/
57. BigQuery release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
58. Agent Platform pricing: Gemini models — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
59. Foundry Agent Service pricing — Microsoft, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/
60. Microsoft sets new timeline for Sentinel transition to Defender portal — Help Net Security, 2026-01-30. https://www.helpnetsecurity.com/2026/01/30/microsoft-transitioning-sentinel-to-defender-timeline/
61. Next '26: Redefining security for the AI era with Google Cloud and Wiz — Google Cloud Blog, 2026-04-22. https://cloud.google.com/blog/products/identity-security/next26-redefining-security-for-the-ai-era-with-google-cloud-and-wiz
62. CX Agent Studio pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/gemini-enterprise-for-customer-experience/cx-agent-studio/pricing
63. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
64. Microsoft's MAI-Code-2.1 hits Arena's top 13 at 5% of Claude's price — AlphaSignal, 2026-11-25. https://alphasignal.ai/news/microsoft-s-mai-code-2-1-hits-arena-s-top-13-at-5-of-claude-s-price
65. Gemini is now available anywhere — Google Cloud Blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
66. Seven new models at scalable price-performance (discussion) — Hacker News, 2026-11-18. https://news.ycombinator.com/item?id=50548021
67. MAI Code 2 and Code 2 Flash (discussion) — Hacker News, 2026-11-17. https://news.ycombinator.com/item?id=50535885
68. GitHub launches Copilot Fusion as agents start 40% of pull requests — The Next Web, 2026-10-28. https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents
69. Microsoft Ignite 2026: Building Windows for the next era of work — Windows Experience Blog, 2026-11-17. https://blogs.windows.com/windowsexperience/2026/11/17/microsoft-ignite-2026-building-windows-for-the-next-era-of-work/
70. Project HydraFusion: Frontier quality via multi-model orchestration — GitHub Blog, 2026-09-04. https://github.blog/2026/09/04/project-hydrafusion-frontier-quality-via-multi-model-orchestration/
71. Q2 2026 earnings call: Remarks from our CEO — Google, 2026-07-22. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
72. Gemini Code Assist sunset — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
73. Stack Overflow Developer Survey 2026, Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
74. What's new in databases at Microsoft Ignite 2026: AI-ready data for apps and agents — Microsoft Tech Community, 2026-11-17. https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-databases-at-microsoft-ignite-2026-ai-ready-data-for-apps-and-agent/4570764
75. AlloyDB for PostgreSQL release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/alloydb/docs/release-notes
76. Advancing digital sovereignty with greater control and choice — Official Microsoft Blog, 2026-10-20. https://blogs.microsoft.com/blog/2026/10/20/advancing-digital-sovereignty-with-greater-control-and-choice/
77. Gemini Enterprise Agent Platform pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
78. Microsoft to expand Azure Maia system to multi-gigawatt deployments — Official Microsoft Blog, 2026-10-12. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
79. Microsoft Maia 200 mass production at Ignite 2026 (French) — Ayi NEDJIMI Consultants, 2026-11 (day not recorded). https://ayinedjimi-consultants.fr/news/microsoft-maia-200-mass-production-ignite-2026
80. Azure and MLPerf v6.1, Vera Rubin on Azure — NVIDIA Blog, 2026-11-19. https://blogs.nvidia.com/?p=100047
81. Maia 300 analysis — The Register, 2026-10-13. https://www.theregister.com/a/5302802
82. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
83. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
84. Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot — Microsoft 365 Blog, 2025-11-04 (editor's note 2026-04-03). https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
85. Microsoft Foundry model catalog, gpt-6.2-sol — Microsoft, 2026-12-05 (accessed). https://ai.azure.com/catalog/models/gpt-6.2-sol
86. MAI-Transcribe-2 in Dragon Copilot — AIBase, 2026-11 (day not recorded). https://www.aibase.com/news/32373
87. Microsoft Foundry dev blog, November 2026 archive — Microsoft DevBlogs, 2026-12-05 (accessed). https://devblogs.microsoft.com/foundry/2026/11/
88. Foundry Models pricing: Microsoft models — Microsoft, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/microsoft/
89. GitHub Copilot SDK is becoming Microsoft Copilot SDK — GitHub Changelog, 2026-10-28. https://github.blog/changelog/2026-10-28-github-copilot-sdk-is-becoming-microsoft-copilot-sdk
90. Ignite 2026: Microsoft Copilot SDK 2.0 is Now Available — Thurrott.com, 2026-11-17. https://www.thurrott.com/dev/344006/ignite-2026-microsoft-copilot-sdk-2-0-is-now-available
91. AKS Newsletter, October 2026 — AKS Newsletter, 2026-10 (day not recorded). https://buttondown.com/aksnewsletter/archive/aks-newsletter-october-2026/
92. What's new in Microsoft Security: July 2026 — Microsoft Security Blog, 2026-07-30. https://www.microsoft.com/en-us/security/blog/?p=148838
93. Ignite 2026: Agents Are Still Coming to Windows 11 — Thurrott.com, 2026-11-17. https://www.thurrott.com/?p=343991
94. From Silicon to Systems: Bending the Cost and Complexity Curves of AI — Microsoft Tech Community, 2026-08-12. https://techcommunity.microsoft.com/blog/azureinfrastructureblog/from-silicon-to-systems-bending-the-cost-and-complexity-curves-of-ai/4545207
95. NVIDIA and Microsoft Expand Azure Vera Rubin and Foundry Offerings — Let's Data Science, 2026-11-19. https://letsdatascience.com/news/nvidia-and-microsoft-expand-azure-vera-rubin-and-foundry-off-8f6764af
96. Introducing Azure Catalyst agentic modernization and new AI infrastructure innovations — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-azure-catalyst-agentic-modernization-and-new-ai-infrastructure-innovations/
97. Azure Blob Storage Turbo preview adds SSD performance for AI and analytics — WindowsForum, 2026-11 (day not recorded). https://windowsforum.com/news/azure-blob-storage-turbo-preview-adds-ssd-performance-for-ai-and-analytics.452895/
98. AZ579031, Public Preview: Azure Blob Storage turbo tier — Azure Updates (mirror), 2026-11-17. https://mc.merill.net/message/AZ579031
99. Microsoft brings GitHub Copilot, Foundry and databases into Sovereign Private Cloud — Visual Studio Magazine, 2026-10-28. https://visualstudiomagazine.com/articles/2026/10/28/microsoft-brings-github-copilot-foundry-and-databases-into-sovereign-private-cloud.aspx
100. Microsoft reports Azure capacity delays as demand outpaces supply — Neoteo, 2026-10-29. https://www.neoteo.com/en/microsoft-reports-azure-capacity-delays-as-demand-outpaces-supply
101. Microsoft expands Azure AI and HPC infrastructure with AMD — Official Microsoft Blog, 2026-07-20. https://blogs.microsoft.com/blog/2026/07/20/microsoft-expands-azure-ai-and-hpc-infrastructure-with-amd/
102. Visit Azure and AMD at Microsoft Ignite and SC26 — Azure Infrastructure Blog, 2026-11 (day not recorded). https://techcommunity.microsoft.com/blog/azureinfrastructureblog/visit-azure-and-amd-at-microsoft-ignite-and-sc26/4570345
103. MC1478465, Security Copilot is now included as part of your Microsoft 365 E5/E7 plan — Microsoft 365 Message Center (mirror), 2026 (day not recorded). https://mc.merill.net/message/MC1478465
104. M365 E7 is here! — SHI, 2026 (day not recorded). https://blog.shi.com/business-of-it/software-licensing/m365-e7/
105. Microsoft announces that Saudi Arabia East datacenter region will be available in November 2026 — Microsoft Source EMEA, 2026-08-31. https://news.microsoft.com/source/emea/2026/08/microsoft-announces-saudi-arabia-east-datacenter-region-will-be-available-in-november-2026/
106. Microsoft deepens its commitment to Japan with $10 billion investment in AI infrastructure, cybersecurity, and workforce — Microsoft Source Asia, 2026-04-03. https://news.microsoft.com/source/asia/2026/04/03/microsoft-deepens-its-commitment-to-japan-with-10-billion-investment-in-ai-infrastructure-cybersecurity-workforce/
107. Microsoft deepens commitment to Australia with A$25 billion investment in AI infrastructure, security, and skills — Microsoft Source Asia, 2026-04-23. https://news.microsoft.com/source/asia/2026/04/23/investing-in-australias-ai-future/
108. AI ambition into action: Microsoft establishes India South Central region as a strategic hub for Asia and Global South — Microsoft Source Asia, 2026-09-21. https://news.microsoft.com/source/asia/2026/09/21/ai-ambition-into-action-microsoft-brings-ai-ready-capabilities-across-its-india-cloud-infrastructure-establishes-india-south-central-region-as-a-strategic-hub-for-asia-and-global-south/
109. tsuzumi 2 now available on Microsoft Azure (Japanese) — NTT DATA, 2026-05-20. https://www.nttdata.com/global/ja/news/topics/2026/052001
110. Enabling the next phase of digital government in Australia — Microsoft Source Asia, 2026-02-26. https://news.microsoft.com/source/asia/2026/02/26/enabling-the-next-phase-of-digital-government-in-australia/
111. GitHub makes Copilot Fusion generally available at Universe 2026 — Unite.AI, 2026-10 (day not recorded). https://www.unite.ai/github-makes-copilot-fusion-generally-available-at-universe-2026/
112. Microsoft blames monster email outage on software defect introduced in July fix — The Register, 2026-11-16. https://www.theregister.com/saas/2026/11/16/microsoft-blames-monster-email-outage-on-software-defect-introduced-in-july-fix/5310026
113. Microsoft declares 'Code Red' after historic outage, internal memos show — Reuters via BNN Bloomberg, 2026-11-24. https://www.bnnbloomberg.ca/business/company-news/2026/11/24/microsoft-declares-code-red-after-historic-outage-internal-memos-show-reuters-exclusive/
114. Supported AI models in GitHub Copilot — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/reference/ai-models/supported-models
115. GPU machine types — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/compute/docs/gpus
116. Google Cloud and NVIDIA Announce General Availability of NVIDIA Vera Rubin Infrastructure — NVIDIA, 2026-10-21. https://blogs.nvidia.com/blog/google-cloud-vera-rubin-infrastructure/
117. Announcing Ironwood TPUs General Availability and new Axion VMs for your AI workloads — Google Cloud, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
118. Cloud TPU release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
