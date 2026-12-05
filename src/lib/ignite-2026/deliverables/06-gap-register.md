# Google gap register

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Scope and method

- **What is included.** Every capability that `03-capability-matrix.md` rates Behind but recoverable, Materially behind or Structurally disadvantaged: 29 capabilities in 23 entries. Related capabilities that one response answers are folded together. For example, workforce identity, agent identity, endpoint management and the endpoint OS form one entry (G-MS-05), and the suite installed base and large-enterprise adoption form another (G-MS-04). Two re:Invent carry-overs are added although the matrix does not rate them as gaps against Microsoft. Capacity and quota (G-MS-12) is rated Insufficient evidence in the matrix, because both companies are constrained, but it still costs Google evaluations. Developer cloud mindshare (G-MS-24) is near parity and is kept, narrowed, for continuity. Total: 25 gaps: 2 Critical (G-MS-01, provisional, and G-MS-03), 15 High, 6 Medium and 2 Low.
- **Commercial and GTM gaps named in the brief map as follows:** coexistence with the Microsoft 365 estate (G-MS-02), identity and endpoint dependence (G-MS-05), coding distribution (G-MS-06), developer-tool continuity (G-MS-07), business applications (G-MS-18), estate-wide compliance (G-MS-09), contractual latency terms (G-MS-17), enterprise-agreement bundling and procurement (G-MS-01) and large-enterprise adoption (G-MS-04).
- **re:Invent carry-overs map as follows:** price predictability (G-MS-14, GAP-04), model and product churn (G-MS-15, GAP-05), frontier models held in preview (G-MS-13, GAP-06), capacity and quota (G-MS-12, GAP-03), APAC in-country frontier models (G-MS-19, GAP-10), enterprise LLM API spend share (G-MS-10, GAP-02), analyst positioning (G-MS-22, GAP-21) and developer mindshare (G-MS-24, GAP-11). Where a Google fix is the same as one in the re:Invent action plan, the entry cites that action's ID (P0-1 to P0-6) and keeps its priority unless the Microsoft evidence justifies a change. Microsoft-specific fixes are marked "new action".
- **What is excluded.** Capabilities rated Insufficient evidence are not gaps until evidence shows them to be. The ones most likely to hide a gap are listed in the final section, with the data that would settle them. Two re:Invent gaps do not carry over against Microsoft: Japan's public sector (GAP-13), where Google serves 8 municipalities in Japan's Government Cloud against Azure's 0, and anchor-lab capacity (GAP-19), which this matrix does not rate. GAP-14, GAP-16, GAP-20, GAP-22 and GAP-23 have no matching row rated Behind but recoverable or worse against Microsoft. GAP-07 and GAP-09 remain Insufficient evidence and appear in the final section.
- **Symmetry.** Each gap compares like with like: GA with GA, or preview with preview. Where Microsoft's answer is a preview, a Frontier-only feature or a claim, the entry says so. Missing adoption data is never treated as evidence of failure, on either side. Each entry says whether Microsoft's advantage is distribution or technology.
- **Labels.** (FACT), (MSFT-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE, with method) and (HYPOTHESIS), with confidence H, M or L where it is not obvious. GitHub, LinkedIn and Microsoft AI statements are Microsoft claims. Menlo Ventures, cited for spend shares, is an Anthropic investor. Vertex AI is now Gemini Enterprise Agent Platform ("Agent Platform" below).
- **Internal data.** Where a judgment needs Google-internal data, the entry says `[INPUT: …]`. Accountable owners are named as functions, not people.

## Severity scale

Severity measures commercial impact on Google. It is separate from the matrix position: a structural gap can be Medium if few buyers need the capability, and a recoverable gap can be Critical if it is costing business now.

| Severity | Definition |
|---|---|
| Critical | Google is losing material business now in a core segment, and no adequate workaround exists inside Google's portfolio. |
| High | Material revenue or segment risk within 12 months. A workaround exists but costs the customer money, time or trust. |
| Medium | Affects specific segments, regions or deal types. A workaround is available. |
| Low | Narrow impact or an early market. Monitoring is enough for now. |

**Critical (provisional)** marks a gap whose loss mechanism is documented and operating now, where no public deal record yet confirms the loss. It is reviewed when [INPUT: win/loss against Microsoft in E5 and E7 accounts, by reason code] arrives. Missing loss data is treated as unknown, not as evidence of no loss.

Response options: Build, Buy, Partner, Improve distribution, Deliberately concede. Every response names its trade-off.

## Register summary

| ID | Gap | Layer | Type | Severity | Matrix position | re:Invent match | Response |
|---|---|---|---|---|---|---|---|
| G-MS-01 | Enterprise-agreement bundling and procurement | Commercial | Commercial and GTM | Critical (provisional) | Structurally disadvantaged | None (new) | Improve distribution; Deliberately concede E5 security displacement |
| G-MS-02 | Coexistence with the Microsoft 365 estate | Enterprise AI | Product and GTM | High (Critical if the gate finds a blocker) | Behind but recoverable | None (new) | Build; Improve distribution |
| G-MS-03 | Agentic and coding model quality | Models | Product | Critical | Behind but recoverable | GAP-01 (P0-6) | Build; Partner in the interim |
| G-MS-04 | Large-enterprise adoption | Ecosystem and Enterprise AI | GTM | High | Materially behind; Structurally disadvantaged (suite base) | None (new) | Improve distribution |
| G-MS-05 | Identity and endpoint dependence | Security and Enterprise AI | Product and GTM | High | Structurally disadvantaged (identity, endpoints, OS); Behind but recoverable (agent identity) | None (new) | Partner; Deliberately concede workforce identity and endpoint management |
| G-MS-06 | Coding distribution against GitHub and VS Code | Coding | GTM | High | Structurally disadvantaged (code host); Materially behind (adoption) | GAP-11 (partly) | Improve distribution; Deliberately concede code hosting |
| G-MS-07 | Developer-tool continuity | Coding | Product | High | Behind but recoverable | GAP-05 (coding part) | Build (continuity commitment) |
| G-MS-08 | Estate-wide agent governance | Agents | Product | High | Materially behind | None (new) | Build; Partner |
| G-MS-09 | Estate-wide compliance and data governance | Security | Product | High | Structurally disadvantaged | None (new) | Partner; Deliberately concede a Purview equivalent |
| G-MS-10 | Share of enterprise LLM API spend | Ecosystem | GTM | High | Materially behind | GAP-02 | Improve distribution; Build via G-MS-03 |
| G-MS-11 | OpenAI frontier model access | Model platforms | Commercial | High | Structurally disadvantaged | GAP-12 | Deliberately concede |
| G-MS-12 | Capacity, quota headroom and 429s | Infrastructure and Model platforms | Product and Commercial | High | Insufficient evidence (both constrained) | GAP-03 (P0-1) | Build; Improve distribution |
| G-MS-13 | Frontier models gated or in preview | Models | Product | High | Behind but recoverable | GAP-06 (P0-3) | Build |
| G-MS-14 | Price predictability | Commercial | Commercial | High | Behind but recoverable | GAP-04 (P0-2) | Build (price and lifecycle policy) |
| G-MS-15 | Model and product churn | Delivery | Product and GTM | High | Behind but recoverable | GAP-05 | Build (long-term-support line) |
| G-MS-16 | Cost per task versus GPT-6.2 Astra | Models | Product | High | Behind but recoverable | GAP-08 | Build |
| G-MS-17 | Contractual availability and latency terms | Model platforms | Commercial | High | Behind but recoverable | GAP-03 (SLA part; P0-1, P0-3) | Build (contract policy) |
| G-MS-18 | Business applications | Enterprise AI | Product and GTM | Medium | Structurally disadvantaged | None (new) | Partner; Deliberately concede building |
| G-MS-19 | Newest-model processing inside APAC | Delivery | Product | Medium | Behind but recoverable | GAP-10 | Build |
| G-MS-20 | APAC regions and public sector | Delivery | GTM | Medium | Behind but recoverable (regions); Materially behind (public sector) | GAP-13 (does not carry over for Japan) | Build; Partner |
| G-MS-21 | EU sovereignty for suite AI | Security | Product | Medium | Behind but recoverable | None (new) | Build |
| G-MS-22 | Analyst and CIO positioning | Ecosystem | GTM | Medium | Materially behind (CIO intent); At parity (analysts) | GAP-21 | Improve distribution |
| G-MS-23 | NVIDIA GPU access and published prices | Infrastructure | Commercial | Medium | Behind but recoverable | GAP-18 (and GAP-17) | Deliberately concede on-demand list price; Improve distribution |
| G-MS-24 | Developer cloud mindshare | Ecosystem | GTM | Low | At parity (cloud); Ahead today, potentially temporary (models) | GAP-11 (narrowed) | Improve distribution |
| G-MS-25 | AMD accelerators | Infrastructure | Commercial | Low | Behind but recoverable | None (new) | Deliberately concede |

---

## Critical gaps

### G-MS-01 Enterprise-agreement bundling and procurement

- **Layer, type and re:Invent match:** Commercial. Commercial and GTM. New: AWS has no comparable suite bundle.
- **Severity:** Critical (provisional). Most large enterprises already hold a Microsoft enterprise agreement, and Microsoft now prices AI, security, identity and agent governance into it. In those accounts Google competes against a marginal price of zero for capabilities already licensed. The AI Flex Plan turns AI spend into pre-committed Microsoft money at each enterprise-agreement renewal, so every renewal signed before Google has a cross-product commitment removes that budget for the term (HYPOTHESIS, M; enterprise-agreement terms are not in the research). The adoption gap at 5,000+ staff (73% against 47%) is consistent with that (INDEPENDENT, M). No public deal record confirms the loss, so the rating is provisional until win/loss data arrives.
- **Customer requirement:** One procurement vehicle, one commitment and one renewal for productivity, security and AI, with discounts that rise with total spend.
- **Microsoft capability and status:** E5 ($60) includes Security Copilot (400 SCUs a month per 1,000 users, capped at 10,000) and, for eligible customers, Sentinel SIEM features with 500+ connectors. E7 ($99, GA since 2026-05-01) adds Microsoft 365 Copilot, Entra Suite and Agent 365; "millions of paid E7 seats" (MSFT-CLAIM). The AI Flex Plan lets one monetary commitment fund Copilot Credits, Foundry, GitHub AI and Security Copilot (FACT, H; December 2026 credits guide). A distribution and procurement advantage, not a technology one.
- **Google's actual limitation:** Workspace, Gemini Enterprise and Google Cloud are bought separately. Google has no identity, endpoint or data-governance suite to bundle. Whether one Google commitment can fund Workspace, Gemini Enterprise and Agent Platform together was not verified. Google's public list prices are lower only for small firms: Workspace Business Standard with Gemini included costs $14 a user-month against $35 for Microsoft 365 Business Standard with Copilot Business, and both plans are capped at 300 users. Google publishes no enterprise-edition price, and list price is not what an E5 customer compares.
- **Commercial consequence:** Microsoft can attach Copilot, Security Copilot and Agent 365 at renewal without a competitive evaluation. The AI Flex Plan also pulls model consumption toward Foundry, because the money is already committed (HYPOTHESIS, M). Google Security Operations faces a Sentinel that eligible E5 customers already hold. HYPOTHESIS (M): Google's AI products win technical evaluations and lose at procurement in E5 accounts.
- **Credible workaround:** Partial. Google can lead where no E5 is held (SMB, Workspace-native firms, frontline workers) and on work that is not in the bundle (data, models, agents over the Microsoft estate). In E5 accounts there is no adequate workaround inside Google's portfolio.
- **Response:** **Improve distribution:** one Google AI commitment that funds Agent Platform, Gemini Enterprise, Workspace and Antigravity. Its scope is a P0 decision by 2027-01-04 (document 09, MS-D3); execution (MS-CM-01) stays P1 and becomes P0 if the 30-day review finds deals lost to enterprise-agreement bundling. Sell it through systems integrators that sell into Microsoft accounts, a possible channel (HYPOTHESIS, L: the largest also resell Copilot, and the research has no data on Microsoft's partner incentives), with a land motion built on G-MS-02 rather than suite displacement. **Deliberately concede** head-on displacement of E5 security bundles. New action; not in the re:Invent plan. **Trade-off:** a cross-product commitment lowers price realization and can hide product-level losses; conceding E5 security cedes the security operations center in Microsoft's largest accounts.
- **Evidence:** licensing and packaging (FACT, H) [1] [2] [3] [4]; security bundling (FACT, H) [5]; adoption survey (INDEPENDENT, M) [6]; CIO survey (INDEPENDENT, M) [7]; seat economics (ESTIMATE from list prices) [8] [9]. [INPUT: win/loss against Microsoft in accounts holding E5 or E7, by reason code] [INPUT: realized discounts in Microsoft-competitive deals; whether any current Google commitment vehicle spans Workspace, Gemini Enterprise and Agent Platform] [INPUT: partner margin on Gemini Enterprise against Copilot in the same accounts]
- **Accountable function:** Google Cloud and Workspace pricing and licensing, with partner sales.

### G-MS-03 Agentic and coding model quality

- **Layer, type and re:Invent match:** Models. Product. re:Invent GAP-01; action P0-6.
- **Severity:** Critical, as in the re:Invent study. Agentic and coding work is where enterprise model spend is concentrated. Against Microsoft the gap shows twice: in Foundry's catalog, and inside Microsoft 365, where Cowork and the Office agents run on Claude.
- **Customer requirement:** Enterprises building agents and coding tools want the model that completes multi-step tasks most reliably, at a known cost per task.
- **Microsoft capability and status:** Foundry sells Claude Fable 5.2 (AA index 65; Arena Agent Index 1435.3), Claude Opus 5.5 (1350.7) and GPT-6.2 Astra (AA 62), all GA (GPT-6.2 per the keynote and InfoQ). Claude Opus 5.5 ships in Word, Excel, PowerPoint, Chat, Cowork and Copilot Studio. Microsoft's own MAI models have no AA index score: Microsoft wins this segment by reselling other labs' models, not with its own technology.
- **Google's actual limitation:** Gemini 4 Neon scores 62 on AA and 1313.3 on the Arena Agent Index. Alphabet's CEO said on the Q2 2026 call that coding and agentic coding is an area where "we need to improve". The gap is not universal: Neon is #1 on AA's Finance (65) and Legal (64) indices.
- **Commercial consequence:** When a customer buys Claude on Agent Platform, Google earns hosting margin but not model margin, and Foundry offers the same Claude at the same list price plus GPT. Google's own share of enterprise API spend fell from 21% to 9% in a year (G-MS-10).
- **Credible workaround:** Partial. Claude is GA on Agent Platform at the same list prices and is selectable in Gemini Enterprise and Antigravity. This keeps the workload on Google Cloud, at lower margin and with no differentiation from Foundry.
- **Response:** re:Invent P0-6, with commercial targets added. Primary: Google's share of enterprise LLM API spend back above its 2025 level (21%) in the next Menlo cycle, Agent Platform revenue by model family reported monthly, and Pro-tier Gemini models GA on SLA terms within 30 days of launch. Secondary: a Gemini model on AA's cost frontier. A Gemini lead would not force Microsoft to license Gemini, because Microsoft routes Copilot to adequate Claude and GPT models it already holds. **Build:** close the agentic and coding gap in the Gemini line, judged on independent agent indices rather than preference arenas. **Partner** in the interim: keep Claude first-class in Gemini Enterprise and Antigravity. **Trade-off:** training compute is diverted while Google says it is supply constrained, and each lab release moves the target; the interim partnership deepens reliance on a supplier that sits on all three clouds.
- **Evidence:** AA index (INDEPENDENT; H for rank order, M for exact scores) [16]; Arena Agent Index (INDEPENDENT, M) [17]; management statement (FACT, H) [18]; Claude in Microsoft 365 (FACT, H) [15]; Claude prices (FACT, H) [19]; Menlo spend data (INDEPENDENT, M; Anthropic investor) [20].
- **Accountable function:** Google DeepMind model development, with Cloud AI product management.

---

## High gaps

### G-MS-02 Coexistence with the Microsoft 365 estate

- **Layer, type and re:Invent match:** Enterprise AI. Product and GTM. New.
- **Severity:** High; Critical if the coexistence gate finds coexistence or labels as a blocker. Most large enterprises keep their documents, mail, meetings and groups in Microsoft 365. An agent suite that cannot work fully over that estate cannot be sold into them at scale, and Google's full Microsoft 365 data store reached GA only on 2026-11-19, two days after Ignite opened. The gap is critical to MS-BET-1, which is a gated P1 option, not a ranked bet. No public evidence shows lost business, and in regulated estates little will appear: an agent that cannot honor labels or sit in Outlook and Teams is screened out at security or architecture review, before a deal record exists. The gate (document 09, MS-PE-01) therefore counts Gemini Enterprise opportunities in Microsoft 365 estates lost, stalled, disqualified at security or architecture review, or not pursued since 2026-07-01, plus structured input from regulated design-partner customers. Missing data is treated as unknown, not as no loss.
- **Customer requirement:** Agents that read, reason over and act on SharePoint, OneDrive, Outlook, Teams and Office content, inside the apps employees already use, under existing Entra groups and Purview labels.
- **Microsoft capability and status:** Microsoft IQ is GA with 350+ connectors and no new SKU. Copilot works inside Word, Excel, PowerPoint, Outlook and Teams; Office in Copilot is GA; Claude Opus 5.5 runs inside the Office apps. Agent 365 discovery of agents on Google Cloud is in preview. A distribution advantage: Microsoft owns the estate.
- **Google's actual limitation:** The Gemini Enterprise Microsoft 365 data store (SharePoint, OneDrive, Outlook, Teams, Entra groups) went GA on 2026-11-19. SharePoint, Outlook and OneDrive connectors have been GA since 2025-12-12, the Teams federated data store since 2026-07-28, and Outlook actions since 2026-09-29. Google advertises "over 100" integrations against Microsoft IQ's 350+. No Outlook, Teams or Office add-in was found, and the Gemini agent's Microsoft 365 "surface" has no dated release. Google's only dated label promise covers preserving MIP labels and encrypted email during migration into Workspace; it is due "by end of year" and not shipped. No public commitment or date exists for Gemini Enterprise honoring Purview labels, encryption and DLP when it reads content that stays in Microsoft 365.
- **Commercial consequence:** In Microsoft estates Gemini Enterprise runs beside the work, not inside it. Buyers compare an agent in a separate app with Copilot inside Outlook and Teams. HYPOTHESIS (M): this caps Gemini Enterprise at pilot scale in Microsoft-first enterprises, whatever the model quality. Google's Workspace migration tools serve only customers willing to leave Microsoft 365.
- **Credible workaround:** Partial and new. The data store makes retrieval over Microsoft 365 possible today; actions and in-app presence are thin.
- **Coexistence control checklist.** For banks, insurers and public bodies, the add-in, labels and agent identity are only part of the gate:

| Control | Status |
|---|---|
| Outlook, Teams and Office add-in for Gemini Enterprise | Not found; the Gemini agent's Microsoft 365 surface has no dated release |
| Purview label-aware retrieval, encrypted-content handling and DLP enforcement over Microsoft 365 | Not shipped; no public commitment or date (document 09, MS-PE-03b) |
| Preservation of MIP labels and encrypted email in migration into Workspace | Promised "by end of year"; not shipped (MS-PE-03a). It serves migration, not coexistence |
| Retention, legal hold and eDiscovery of Gemini interactions in the customer's archive | [INPUT] |
| Export of AI-interaction audit to the customer's SIEM | [INPUT] |
| Data-store index location, copy semantics, permission-sync latency and deletion latency | [INPUT] |
| Entra Conditional Access and Intune app protection for Gemini web and mobile clients | [INPUT] |
| SLA for Gemini Enterprise and the Microsoft 365 data store | Not captured |
| Joint escalation with Microsoft when a Graph change or throttle breaks the agent | None found |
| Financial-services contract terms for Gemini Enterprise in the US, EU and Japan | [INPUT] |
| Third-party-risk review and data-protection impact assessment for a new supplier | Customer-side; likely two to three quarters before a pilot on production content (HYPOTHESIS, M) |

- **Response:** **Build** connector and action coverage for the Microsoft 365 workloads customers use most, an Outlook and Teams add-in for Gemini Enterprise, and Entra-group and Purview-label awareness in retrieval (with G-MS-05 and G-MS-09), then work down the checklist. **Improve distribution:** sell Gemini Enterprise explicitly as an agent layer for Microsoft 365 estates, not as a Workspace migration. Limit first targets to mid-size firms outside regulated industries until the checklist is complete. New action; P1 in document 09 (MS-PE-01), promoted to P0 if the gate finds coexistence or labels as a blocker. **Trade-off:** dependence on Microsoft APIs and add-in policies that Microsoft controls and can change; investment that helps customers stay on Microsoft 365 rather than move to Workspace; and coexistence spend raises the value of E5, E7 and Agent 365 before it earns Google revenue, so fund it in stages.
- **Evidence:** Google release notes and product pages (FACT, H; M for the integration count) [10] [11] [12]; Microsoft IQ (FACT, H) [13] [14]; Copilot and Claude in Office (FACT, H) [15]. [INPUT: Gemini Enterprise opportunities in Microsoft 365 estates lost, stalled, disqualified at security or architecture review, or not pursued since 2026-07-01, with reason codes] [INPUT: usage of the Microsoft 365 data store since GA]
- **Accountable function:** Gemini Enterprise product management, with Workspace interoperability engineering.

### G-MS-04 Large-enterprise adoption

- **Layer, type and re:Invent match:** Ecosystem, with Enterprise AI. GTM. New. Matrix: Materially behind (adoption at 5,000+ staff) and Structurally disadvantaged (suite installed base).
- **Severity:** High. It is an outcome of G-MS-01, G-MS-02 and G-MS-05, and the large-enterprise figure rests on one survey. Google's 55% presence across all US businesses does not offset it: it is a different segment, and like Copilot's figure it likely includes free use.
- **Customer requirement:** Large enterprises standardize on the AI assistant that comes with their productivity suite and that their security team has already approved.
- **Microsoft capability and status:** Copilot is approved or in use at 73% of US firms with 5,000+ staff (Morning Consult, July 2026). Paid Copilot seats passed 30M in July 2026 (MSFT-CLAIM, H that it was said), about 6% of the commercial base (ESTIMATE, M); Microsoft did not disclose a figure in October. Infosys, TCS and Wipro passed 300,000 Copilot seats combined (MSFT-CLAIM). A distribution advantage.
- **Google's actual limitation:** Gemini is approved or in use at 47% of US firms with 5,000+ staff. At the last paired date, Microsoft reported 15M paid Copilot seats (2026-01-28) and Google 8M+ paid Gemini Enterprise seats at 2,800+ companies (2026-02-04, GOOGLE-CLAIM). Both are vendor figures with different definitions, and Workspace's included Gemini is not counted. Microsoft later reported more than 30M (July 2026) and then stopped; Google has given no Gemini Enterprise seat count since, only a claim of more than 100M seats "across all of our AI services" (October 2026), which is undefined and not comparable.
- **Commercial consequence:** Copilot's value evidence is weak: six public-sector evaluations found modest time savings and no measured productivity gain, and all predate Copilot agents. HYPOTHESIS (M): incumbency, not proven value, decides first deployment. Microsoft's missing seat disclosure is an opacity fact, not evidence of failure; Google's seat figures are equally opaque.
- **Credible workaround:** Partial. Google leads the broad US market and can win divisions, regions and Workspace-native firms inside large groups.
- **Response:** **Improve distribution:** land Gemini Enterprise in large Microsoft accounts as a cross-estate agent layer (G-MS-02), through the GSIs that already serve them, with industry reference customers; do not lead with suite displacement. **Trade-off:** coexistence earns less per seat than a suite sale, and the largest GSIs are also Microsoft's largest Copilot partners.
- **Evidence:** Morning Consult (INDEPENDENT, M) [6]; seat disclosure (MSFT-CLAIM; INDEPENDENT for the missing figure) [21]; Gemini Enterprise seats (GOOGLE-CLAIM) [22] [23]; Indian GSIs (MSFT-CLAIM) [24]; public-sector evaluations (INDEPENDENT, H) [25] [26]. [INPUT: Gemini Enterprise paid seats and realized price per seat at firms with 5,000+ staff, and the share of those firms that also hold Microsoft 365 E3 or E5]
- **Accountable function:** Gemini Enterprise go-to-market, with the partner organization.

### G-MS-05 Identity and endpoint dependence

- **Layer, type and re:Invent match:** Security and Enterprise AI. Product and GTM. New. Matrix: Structurally disadvantaged (workforce identity, endpoint management, endpoint OS) and Behind but recoverable (agent identity).
- **Severity:** High. As agents run on endpoints and act under identities, whoever controls identity and endpoints controls agents. In Microsoft estates that is Entra and Intune, and Microsoft is extending both to cover third-party agents. Federation works today, but it leaves Microsoft's policies in charge.
- **Customer requirement:** One identity, one set of access policies and one endpoint-compliance signal for people and agents, whichever vendor's agent runs.
- **Microsoft capability and status:** Entra ID, with Entra Suite in E7. Entra Agent ID for discovered local agents (Claude Code, GitHub Copilot CLI) and Autopilot agents: Public preview. Intune local-agent governance: preview. Defender runtime protection for local AI agents: GA, requires Defender for Endpoint P2. Windows has 1.6B monthly active devices (MSFT-CLAIM); Execution Containers are GA and adopted by OpenAI Codex, Meta and Anthropic; agents built into Windows 11 are "still coming". Mostly a distribution advantage; agent identity is a product race at preview stage.
- **Google's actual limitation:** In Microsoft estates Google documents itself as a service provider federated to Entra. Google's agent identity is GA only in narrow form (the 3LO auth manager for A2A, 2026-11-13); the broader Agent Identity announced at Next '26 has no captured stage, and "cryptographically attested" per-agent identities were promised at Gemini at Work. Endpoint management and protection are Chrome-centric, and ChromeOS is 1.56% of desktop web traffic. HYPOTHESIS (M): Google's agent identities are scoped to Google Cloud and Workspace, while Entra's span Windows, Microsoft 365 and Azure.
- **Commercial consequence:** Google agents in a Microsoft estate are governed and, if policy says so, blocked by Microsoft's control plane; Agent 365 discovery of agents on Google Cloud is in preview. HYPOTHESIS (M): security teams default to the agent their identity and endpoint tools already understand.
- **Credible workaround:** Partial. Workforce Identity Federation with Entra works today. Chrome Enterprise gives Google a surface on Windows, but on managed Windows Chrome sits under the customer's Intune and Edge policies, and Gemini in Chrome is GA for Workspace users only.
- **Response:** **Partner:** make Google agents first-class citizens of Entra and Intune: Entra-federated agent identities, Conditional Access and Intune compliance signals honored by Gemini Enterprise, Chrome and Antigravity, and registration into Agent 365 where customers require it. **Deliberately concede** workforce identity and Windows endpoint management. New action; not in the re:Invent plan. **Trade-off:** this cements Entra and Intune as the control point and exposes Google to Microsoft's API and licensing terms; in return, Google agents become deployable in Microsoft estates without a security exception.
- **Evidence:** Google federation documentation (FACT, H) [27] [28]; Microsoft Ignite security items (FACT, H) [14] [5]; Google agent identity (FACT, M) [10] [29] [30]; Windows (MSFT-CLAIM; INDEPENDENT for timing) [31] [32] [33]; ChromeOS share (INDEPENDENT, M) [34]. [INPUT: share of Gemini Enterprise and Google Cloud customers whose identity provider is Entra] [INPUT: deals where agent identity or endpoint control was a recorded blocker]
- **Accountable function:** Cloud identity and security product management, with Chrome Enterprise.

### G-MS-06 Coding distribution against GitHub and VS Code

- **Layer, type and re:Invent match:** Coding. GTM. Partly re:Invent GAP-11, which covered developer cloud mindshare; coding distribution is new.
- **Severity:** High. Coding is the largest enterprise AI application category, and Microsoft owns the code host and the default editor where coding agents are chosen.
- **Customer requirement:** A coding agent that works where the code and the developers already are, with enterprise controls and one bill.
- **Microsoft capability and status:** GitHub has more than 225M developers (MSFT-CLAIM), and VS Code is the default editor. GitHub Copilot: 50M users and 4.7M paid subscribers (MSFT-CLAIM); used by 58.7% of AI-tool users (Stack Overflow 2026); 75M VS Code installs; Copilot Fusion GA; more than 40% of pull requests began with an agent draft (MSFT-CLAIM). GitHub hosts third-party agents including Codex and Claude Code. Copilot Code: Announced (dated, December). A distribution advantage.
- **Google's actual limitation:** Google owns no code host. Antigravity has 2.4M weekly active users (GOOGLE-CLAIM) and about 15% workplace use (JetBrains, L). Gemini Code Assist reached 5.8M VS Code installs before it was retired from sale. Gemini 3.8 Flash and Gemini 4 Neon, Hydrogen, Carbon and Argon are listed GA in GitHub Copilot (FACT, H for the listing; which plans include them was not verified).
- **Commercial consequence:** Google's coding agent must win on a competitor's platform. Both hyperscalers are also losing coding spend to Claude Code (65.5% use) and Cursor (more than $2B ARR). HYPOTHESIS (M): Google's best path to coding revenue is model consumption inside other tools, not seat share.
- **Credible workaround:** Partial. Antigravity works with GitHub repositories and can use Claude. Displaced Code Assist users can keep using Gemini inside GitHub Copilot. GitHub Copilot's workplace share is falling (29% to 21%, JetBrains), so the market is not closed.
- **Response:** **Improve distribution:** make Gemini a first-class, competitively priced model inside third-party coding tools such as Cursor, JetBrains and GitHub Copilot. Gemini is already GA in GitHub Copilot, so the task there is terms and share, not entry. Give Antigravity deep GitHub integration. **Deliberately concede** code hosting. New action; not in the re:Invent plan. **Trade-off:** model revenue earned inside a competitor's product at lower margin; Microsoft earns GitHub seat and credit revenue when developers pick Gemini; more value accrues to GitHub; and Microsoft can change model terms in GitHub Copilot at will.
- **Evidence:** GitHub claims (MSFT-CLAIM) [35] [36] [37] [15]; surveys and installs (INDEPENDENT, M) [38] [39] [40] [41]; Antigravity (GOOGLE-CLAIM) [42] [43]; Cursor (INDEPENDENT, M) [44]; Gemini in GitHub Copilot (FACT, H for the listing) [97]. [INPUT: Gemini's terms, token share and revenue inside GitHub Copilot] [INPUT: Gemini token volume served through third-party coding tools] [INPUT: Antigravity enterprise seats and retention after the Code Assist migration]
- **Accountable function:** Developer products (Antigravity), with Cloud AI partnerships.

### G-MS-07 Developer-tool continuity

- **Layer, type and re:Invent match:** Coding. Product. The coding part of re:Invent GAP-05; a separate entry here because coding is where Microsoft competes.
- **Severity:** High. Enterprises buy developer tools for multi-year rollouts. Google retired or is retiring four developer products in one year, and competing sales teams can cite the list.
- **Customer requirement:** A coding product line that will still exist, under the same name and contract, through a two- to three-year rollout.
- **Microsoft capability and status:** GitHub Copilot has run continuously since 2021. Microsoft's disruption was to price, not product: usage-based AI credits from 2026-06-01, with reports of increases of up to 100x and threatened exits. The GitHub Copilot SDK was renamed Microsoft Copilot SDK on 2026-10-28.
- **Google's actual limitation:** Gemini Code Assist stopped selling on 2026-10-09, and its Gemini Enterprise entitlement ends 2027-03-31. Gemini CLI is being sunset for the Antigravity CLI. Jules is read-only after mid-November, with shutdown reported for 2026-12-31. Firebase Studio shuts on 2027-03-22. Antigravity, GA in Gemini Enterprise since 2026-10-20, is now the single line.
- **Commercial consequence:** Code Assist customers must migrate within months. They can keep Gemini inside GitHub Copilot, and Claude Code and Cursor are the larger independent destinations. HYPOTHESIS (M): procurement adds a continuity risk premium to any new Google developer product, and GitHub Copilot's billing backlash does not offset it.
- **Credible workaround:** Partial. Antigravity is GA and covers the retired products' use cases, and migration paths are published.
- **Response:** **Build** a continuity commitment for Antigravity and its CLI: product and contract stability for the longer of 36 months or the customer's current contract term plus 12 months, written into contracts, with extension on request to the end of the current contract term; no further renames; a parity statement for Antigravity against Code Assist Enterprise (data use, IP indemnity, private-repository customization) by 2026-12-31; and assisted migration for Code Assist entitlement holders before 2027-03-31. Document 09 adopts this at P0 as MS-P0-1, extending re:Invent P0-2 (price and lifecycle predictability) to developer tools. **Trade-off:** longer support cost and less freedom to consolidate the line again, for a product that may need to change faster than the market.
- **Evidence:** Google sunset notices (FACT, H; M for the Jules and Firebase Studio dates) [45] [46] [47] [48] [10]; GitHub billing (FACT, H; INDEPENDENT for the backlash) [49] [50]. [INPUT: Code Assist customers migrated to Antigravity versus lost, by segment]
- **Accountable function:** Developer products (Antigravity) product management.

### G-MS-08 Estate-wide agent governance

- **Layer, type and re:Invent match:** Agents. Product. New; re:Invent GAP-15 (deterministic policy enforcement) is related but narrower.
- **Severity:** High. Governance is becoming a buying criterion for agent platforms in large enterprises, and Microsoft's control plane is extending, in preview, to agents on Google Cloud.
- **Customer requirement:** One registry, policy plane and audit trail for every agent in the enterprise, whichever cloud or vendor built it.
- **Microsoft capability and status:** Agent 365 GA since 2026-05-01 ($15 per user-month; included in E7). At Ignite: discovery of 60 local agent types; discovery of agents on AWS and Google Cloud in preview; visibility of Anthropic, Databricks, OpenAI and Salesforce agents; plugin and skill governance GA; shadow, local-agent and MCP governance in preview; Action Center in private preview from December. "50M+ agents managed" (MSFT-CLAIM, M). A product lead built on a distribution base (Entra and the Microsoft 365 admin plane).
- **Google's actual limitation:** Agent Registry, Gateway and Observability have been GA since 2026-06-18 for agents on Google Cloud. Cross-cloud Agent Gateway for agents on EKS and AKS has been in Limited Preview since 2026-11-11. Wiz scans agents built with Copilot Studio, AgentCore and Agentforce.
- **Commercial consequence:** In Microsoft estates Agent 365 becomes the inventory of record, and Google's agents appear in Microsoft's console. HYPOTHESIS (M): the governance layer influences which agent platform is approved next.
- **Credible workaround:** Partial. Wiz gives security posture across clouds, and Google's registry governs Google-built agents.
- **Response:** **Build:** take cross-cloud Agent Gateway to GA, with discovery of Microsoft 365, Copilot Studio and Foundry agents, priced to land in Microsoft estates. **Partner:** publish Google agents into Agent 365 where customers require it. New action; not in the re:Invent plan. **Trade-off:** building duplicates a control plane many customers already own; partnering concedes the inventory of record to Microsoft.
- **Evidence:** Agent 365 (FACT, H; MSFT-CLAIM for counts) [2] [14] [5]; Google agent governance (FACT, H) [51] [29]. [INPUT: Google-built agents in production at customers that also run Agent 365] [INPUT: demand in the cross-cloud Agent Gateway preview]
- **Accountable function:** Agent Platform product management, with Google Cloud Security.

### G-MS-09 Estate-wide compliance and data governance

- **Layer, type and re:Invent match:** Security. Product. New.
- **Severity:** High. Regulated enterprises will not let an agent read data whose labels and DLP policies it cannot honor, and in Microsoft estates those labels live in Purview.
- **Customer requirement:** Agents that respect existing sensitivity labels, DLP rules and retention across mail, documents, endpoints and clouds.
- **Microsoft capability and status:** Purview labels and DLP across Microsoft 365, endpoints and clouds (GA). Most Ignite additions are dated January 2027: enhanced classification GA; grounding protection for Copilot and DLP for prompts and local agents in preview. Purview's data-governance (catalog) products retire on 2027-11-12 in favor of OneLake catalog governance, with no automatic migration announced; sensitivity labels and DLP do not move. A distribution advantage: the labels are already on the data.
- **Google's actual limitation:** Google has no Purview equivalent. It offers pieces: Workspace DLP and client-side encryption, Chrome DLP with an announced MIP integration, and Sensitive Data Protection (not re-verified). Preservation of MIP labels and encrypted email in migration into Workspace is promised "by end of year", not shipped. No public commitment or date exists for Gemini Enterprise honoring Purview labels, encryption and DLP when it reads content that stays in Microsoft 365.
- **Commercial consequence:** HYPOTHESIS (M): compliance teams hold Gemini Enterprise back from Microsoft 365 data until it is shown to honor Purview labels, which turns G-MS-02 into a compliance question.
- **Credible workaround:** Partial. Workspace DLP and client-side encryption cover Workspace data, and Chrome DLP covers browser use. Nothing in the evidence covers Purview-labeled Microsoft 365 data inside Google's agents today.
- **Response:** **Partner:** honor Purview and MIP labels end to end, in two actions (document 09). MS-PE-03a: preserve MIP labels and encrypted email in Workspace migration, delivered or publicly reset by 2026-12-31; it serves BET-1. MS-PE-03b: Purview label-aware retrieval, encrypted-content handling and DLP enforcement in Gemini Enterprise over Microsoft 365, [INPUT: committed date]; it gates MS-BET-1 in regulated estates. Ship the announced MIP integration in Chrome DLP. **Deliberately concede** building a Purview equivalent. Microsoft's move of data-catalog governance into OneLake strengthens its data estate; it is not an opening for Google on labels or DLP. New action; not in the re:Invent plan. **Trade-off:** reinforces Purview as the policy source, and a label-handling failure in a Google product would be costly.
- **Evidence:** Microsoft Purview items (FACT, H for status) [14] [5] [52]; Google DLP and MIP status (FACT, M) [29] [53] [12]. [INPUT: deals where Purview label handling was a recorded blocker] [INPUT: ship date for the MIP integration in Chrome DLP and Gemini Enterprise]
- **Accountable function:** Workspace security and Google Cloud Security product management.

### G-MS-10 Share of enterprise LLM API spend

- **Layer, type and re:Invent match:** Ecosystem. GTM. re:Invent GAP-02.
- **Severity:** High, as in the re:Invent study. A measured decline in the fastest-growing AI revenue pool, but it does not meet the Critical test: the survey was fielded before any Gemini 4 release, it is a loss of mix rather than of total growth, and a partial workaround exists. Gemini 3 Pro led AA at launch and the share still fell, so a Gemini 4 lead is not by itself evidence that the decline will reverse.
- **Customer requirement:** Enterprises concentrate API spend on the models they trust in production. Platforms that sell those models capture the hosting revenue.
- **Microsoft capability and status:** Foundry sells GA frontier models from Anthropic (55% of measured enterprise LLM API spend) and OpenAI (31%): about 86% of measured spend is reachable (ESTIMATE: sum of the shares of vendors whose frontier models each platform sells). Microsoft also holds roughly a quarter of OpenAI's equity and a revenue share from OpenAI to 2030, so it earns from OpenAI spend even on OpenAI's own API. A contractual and distribution advantage.
- **Google's actual limitation:** Google's own share is 9%, down from 21%. Agent Platform sells Anthropic but not OpenAI's proprietary models, so about 64% of measured spend is reachable (same method). The survey cannot separate model quality from enterprise availability (HYPOTHESIS, M): quality (G-MS-03) and gated frontier models (G-MS-13) both contribute.
- **Commercial consequence:** Google is winning the compute contest and losing the model-vendor contest. Year on year to Q3 2026, Google Cloud added $15.5B of revenue and $7.5B of operating income (FACT); TPU sales to Anthropic capture compute revenue from a rival's model, and Anthropic is a concentration risk for all three clouds.
- **Credible workaround:** Partial. Claude on Agent Platform keeps Claude workloads on Google Cloud.
- **Response:** As in the re:Invent study. **Improve distribution** where Gemini already leads (Finance and Legal domain indices, price-sensitive Flash workloads, real-time speech once Gemini 4 Live reaches Agent Platform), and ship frontier models on GA terms (G-MS-13, P0-3). **Build** through G-MS-03 (P0-6) for the flagship. Measure the response by spend share and Agent Platform revenue by model family, not benchmark rank. **Trade-off:** promoting Claude on Agent Platform grows a competitor's model share; leading with niches cedes the flagship narrative to Anthropic and OpenAI.
- **Evidence:** Menlo Ventures, fielded 8–26 September 2026 (INDEPENDENT, M; Menlo is an Anthropic investor) [20]; Microsoft–OpenAI terms (FACT, H) [54] [55]; Alphabet Q3 results (FACT, H) [56]. [INPUT: Agent Platform API revenue by model family, including the share from Claude, December 2026 versus September 2026]
- **Accountable function:** Cloud AI go-to-market, with Cloud AI product management.

### G-MS-11 OpenAI frontier model access

- **Layer, type and re:Invent match:** Model platforms. Commercial. re:Invent GAP-12.
- **Severity:** High. OpenAI holds 31% of measured enterprise API spend, and Microsoft sells it beside Claude under one contract.
- **Customer requirement:** GPT and Claude under one contract, one governance plane and one bill.
- **Microsoft capability and status:** GPT-6.2 Astra and Sol (GA per the keynote and InfoQ; priced on the Azure pricing page), plus GPT-6.x and GPT-5.x, on Foundry. Microsoft's OpenAI IP license runs to 2032 and has been non-exclusive since 2026-04-27. A contractual advantage, not a technology one.
- **Google's actual limitation:** Agent Platform offers only OpenAI's open-weight gpt-oss models. Since the 2026-04-27 amendment OpenAI may serve its products on any cloud, but AWS is OpenAI Frontier's "exclusive third-party cloud distribution provider", and no Google arrangement has been announced. This corrects the re:Invent line that "Azure keeps API exclusivity".
- **Commercial consequence:** Buyers who standardize on GPT plus Claude have two hyperscaler options, Azure and AWS. Google cannot address that segment's model spend.
- **Credible workaround:** No verified workaround inside Google billing. HYPOTHESIS (L): cross-cloud agent governance (G-MS-08) could keep Google in the control plane for agents that call OpenAI's own API.
- **Response:** **Deliberately concede** OpenAI proprietary models while current terms hold, as in the re:Invent study. **Improve distribution** of cross-cloud agent governance so Google's agent layer still sees multi-model traffic. **Trade-off:** concedes about a third of measured model spend; a governance-only position earns little revenue.
- **Evidence:** Microsoft–OpenAI amendment (FACT, H) [54]; AWS–OpenAI terms (FACT, H) [57]; Foundry pricing (FACT, H) [58]; Menlo (INDEPENDENT, M; Anthropic investor) [20]. [INPUT: whether the amended terms leave any commercial route for OpenAI models on Google Cloud]
- **Accountable function:** Cloud AI partnerships.

### G-MS-12 Capacity, quota headroom and 429s

- **Layer, type and re:Invent match:** Infrastructure and Model platforms. Product and Commercial. re:Invent GAP-03; action P0-1.
- **Severity:** High, down from Critical in the re:Invent study. Against Microsoft, capacity is not a differentiator: Microsoft says "customer demand continues to exceed available supply", its third-party capacity slipped, and it cut its calendar-2026 capex guide to about $170B citing delayed third-party capacity (FACT, H). Google's own 429 reports and supply statements still cost evaluations, so the gap stays High. The uptime and latency part of re:Invent GAP-03 is split out as G-MS-17, because Microsoft's contract terms there are a differentiator in structure, if narrower than they look.
- **Customer requirement:** Predictable throughput from the first production launch, without 429 errors or long quota negotiations.
- **Microsoft capability and status:** Subscription tiers 0–6 that rise with usage and EA status; GPT-6.2 Astra Global Standard from 250K tokens per minute (Tier 1) to 15M (Tier 6); Data Zone about a third of Global. Provisioned throughput from $1.00 per PTU-hour, with no GPT-6.2 PTU row. Tying quota tiers to EA status links capacity to G-MS-01.
- **Google's actual limitation:** Standard PayGo publishes organization-level priority thresholds for Pro-class models from 500K to 10M tokens per minute, on the global endpoint only, and says they are "not a hard cap". It "doesn't reserve dedicated capacity or provide assured throughput". Developers report 429 errors at low production volume (INDEPENDENT, L–M). Management says Google is "supply constrained".
- **Commercial consequence:** The two quota mechanisms differ and do not reduce to one ratio (carried over from re:Invent). HYPOTHESIS (M): 429s bite during proofs of concept, when platform choices are made, and the lost evaluation does not show up as a lost deal.
- **Credible workaround:** Partial. Provisioned Throughput (1 week to 1 year) gives assured capacity, but cost more and require commitment before the workload is proven.
- **Response:** re:Invent P0-1, at the same priority. **Build** capacity; **Improve distribution:** publish per-model, per-region limits and a measured 429 rate, give committed customers a capacity floor, raise defaults for verified enterprise accounts and offer a short, low-commitment Provisioned Throughput trial. The Microsoft evidence lowers this gap's severity relative to the AWS comparison; it does not justify changing the action's priority, because the same action answers the AWS gap. **Trade-off:** less flexibility to allocate scarce capacity, financial exposure when capacity is short, and possibly fewer TPUs for external sales.
- **Evidence:** Azure quotas (FACT, H) [59]; Google quota tiers (FACT, H) [60]; 429 reports (INDEPENDENT, L–M) [61]; capacity statements (FACT, H) [62] [23]. [INPUT: 429 rate by tier, model and region; median time to approve a quota increase; deals lost or delayed on capacity against Azure specifically]
- **Accountable function:** Cloud AI infrastructure capacity planning, with Agent Platform product management.

### G-MS-13 Frontier models gated or in preview

- **Layer, type and re:Invent match:** Models. Product. re:Invent GAP-06; action P0-3.
- **Severity:** High. Buyers evaluate Gemini's best model and then deploy a competitor's model they can use everywhere.
- **Customer requirement:** Production use of the newest model with GA terms, open access, in-region endpoints, tuning and an SLA.
- **Microsoft capability and status:** GPT-6.2 Astra and Sol: GA per the keynote and InfoQ in 28 regions, priced on the Azure pricing page, with Global, US, EU and APAC Data Zones. Claude Fable 5.2 GA. Microsoft is not clean either: no GPT-6.2 PTU row is shown, and the GA rests on stage and secondary reporting rather than a Microsoft blog.
- **Google's actual limitation:** Gemini 4 Neon is GA but "available to verified enterprise customers in select regions", with global, us and eu endpoints only, no tuning, and fixed temperature and top-p. The latency SLO covers only Gemini 2.5 models. Gemini 4 Live is on the Gemini API but not on Agent Platform.
- **Commercial consequence:** Workloads that cannot wait move to GPT-6.2 or Claude, and on Foundry both are available under one contract.
- **Credible workaround:** Partial. Gemini 4 Carbon is GA and ungated at AA 60, two points behind Neon.
- **Response:** re:Invent P0-3, unchanged. **Build:** publish a date for ungating Neon, extend the latency SLO to Gemini 4 (see G-MS-17) and bring Gemini 4 Live to Agent Platform, sequenced behind the capacity floors in G-MS-12. **Trade-off:** earlier GA raises safety and capacity risk, and ungating Neon exposes scarce capacity to more demand.
- **Evidence:** Neon documentation (FACT, H) [63]; GPT-6.2 status (FACT, M) [64] [58] [65]; SLA (FACT, H) [66]; Gemini 4 Live (INDEPENDENT, M) [67]. [INPUT: the reason Neon is gated (capacity, safety or commercial) and the planned date for ungated GA]
- **Accountable function:** Agent Platform product management, with Google DeepMind release management.

### G-MS-14 Price predictability

- **Layer, type and re:Invent match:** Commercial. Commercial. re:Invent GAP-04; action P0-2.
- **Severity:** High. Budget owners plan on annual cycles. Between November 2026 and January 2027 one Google launch promotion ended, one genuine list increase lands and two new charges start.
- **Customer requirement:** Unit prices that hold for a planning year, and bills that match successful work.
- **Microsoft capability and status:** Microsoft is not clean. GitHub Copilot moved to usage-based billing on 2026-06-01, with reports of increases up to 100x. Microsoft 365 list prices rose on 2026-07-01 (E3 +8%, F3 +25%). Frontier models in Copilot Chat and advanced Copilot features now need metered credits. GPT-6.x costs 1.2x Global in the EU Data Zone. No failed-request billing was found in the evidence.
- **Google's actual limitation:** The Gemini 4 Carbon and Argon launch promotion ended on 2026-11-30 (the end of a promotion, not a list increase). The Gemini 3.6–3.8 Flash list price doubles on 2027-01-01, a genuine increase. Output above 32K tokens is billed even when the request fails, from 2026-11-13. Gemini 4 cache writes are billed from 2027-01-12. On the Gemini API, Argon auto-routes to Carbon from 2026-12-15, a silent model substitution. Spend-cap enforcement is untested: a user reported a budget alert about 10 hours late on a $76K bill (OTHER-CLAIM). Workspace Business Standard and Plus list prices rose 17% and 22% when Gemini was included.
- **Commercial consequence:** Microsoft's changes hit seats and coding credits that sit inside the enterprise agreement; Google's hit the per-token prices and billing rules that platform buyers model. HYPOTHESIS (M): procurement adds a risk premium to Gemini, or defaults to Claude, whose price has held on every channel.
- **Credible workaround:** Partial. The 50% credit-back on Gemini 3.6–3.8 Flash runs to 2026-12-31. Provisioned Throughput fixes unit cost for a term.
- **Response:** re:Invent P0-2, unchanged. **Build** a price and lifecycle predictability policy: end failed-output billing; no silent model substitution; at least six months' notice of any change to a current model's price or billing basis. **Trade-off:** Google loses price as a capacity-rationing tool and must ration through quotas and Provisioned Throughput; near-term revenue per token may be lower.
- **Evidence:** Google price pages and release notes (FACT, H) [68] [51]; spend-cap report (OTHER-CLAIM) [69]; Microsoft price changes (FACT, H; INDEPENDENT for the backlash) [1] [49] [50] [4] [58]. [INPUT: churn and downgrade rates after the promotion ended on 2026-11-30; how many customers hit failed-request charges]
- **Accountable function:** Cloud AI pricing, with Cloud billing product management.

### G-MS-15 Model and product churn

- **Layer, type and re:Invent match:** Delivery. Product and GTM. re:Invent GAP-05.
- **Severity:** High. Every forced migration costs a regulated buyer a re-validation cycle, and competitors can cite the record.
- **Customer requirement:** At least 12 months of stability on a production model and on product names, to recover the cost of validation, compliance review and integration.
- **Microsoft capability and status:** Microsoft renames often: three names for its model platform in three years (Azure AI Studio, Azure AI Foundry, Microsoft Foundry), two round-trip renames, and Copilot Workspaces, which grew out of Copilot Notebooks, at Ignite. It also retires products (Copilot Pro, Copilot Workspace) and is retiring Purview's data-governance products on 2027-11-12. Most of its renames left capability in place.
- **Google's actual limitation:** Google's churn hits production model endpoints on short clocks. Gemini 4 Argon was deprecated on the Gemini API about 10 weeks after launch and auto-routes to Carbon from 2026-12-15. Flash 3.6 and 3.7 retire on 2027-01-28. Vertex AI and Agentspace were renamed, and NotebookLM Enterprise was renamed twice. Both companies rename at about the same rate; no like-for-like count over one window exists. Coding-tool churn is in G-MS-07.
- **Commercial consequence:** Microsoft's renames cost documentation, procurement and admin effort; Google's retirements cost re-validation. HYPOTHESIS (M): regulated buyers weigh retirements more heavily than renames, so Microsoft's sales teams gain more from Google's record than the reverse.
- **Credible workaround:** Partial. Customers can pin to GA models with published retirement dates. API-level deprecations cannot be avoided.
- **Response:** As in the re:Invent study. **Build** a long-term-support line: at least one GA Gemini model per tier supported for 24 months from GA at its GA price, with six months' overlap after its successor is GA in the same regions, no automatic routing of a pinned model ID on enterprise surfaces, and a freeze on product renames. **Trade-off:** higher serving cost and capacity tied to older models; fewer renames limit marketing repositioning.
- **Evidence:** Google lifecycle and release notes (FACT, H) [51] [68] [70]; Microsoft renames and retirements (FACT, H for each event) [14] [52]. [INPUT: number of enterprise customers affected by each 2026 Gemini retirement; support-case volume tied to migrations]
- **Accountable function:** Agent Platform product management, with Google DeepMind release management.

### G-MS-16 Cost per task versus GPT-6.2 Astra

- **Layer, type and re:Invent match:** Models. Product. re:Invent GAP-08.
- **Severity:** High. In high-volume agent workloads cost per task decides model choice, and GPT-6.2 is now sold by two hyperscalers, Azure and AWS, and not by Google.
- **Customer requirement:** The same task score at the lowest cost per task.
- **Microsoft capability and status:** GPT-6.2 Astra on Foundry (GA per the keynote and InfoQ; $8/$40 Global) scores 62 on AA at $4.00 per index task; GPT-6.2 Sol scores 57 at $1.01. Foundry's model router claims savings of up to 65% (MSFT-CLAIM, unverified).
- **Google's actual limitation:** Gemini 4 Neon scores 62 at $6.44 per task despite a lower list price ($3/$15). Hydrogen scores 54 at $3.16. Token use, not list price, drives the gap.
- **Commercial consequence:** Astra reaches Neon's score at about 62% of the cost per task (ESTIMATE: $4.00 ÷ $6.44). HYPOTHESIS (M): buyers optimizing agent fleets by cost per task pick GPT-6.2 on Foundry or Bedrock, or Claude on any cloud.
- **Credible workaround:** Partial. Flash-class models lower cost for less demanding tasks, and Claude on Agent Platform is available at the same list price as on Foundry.
- **Response:** As in the re:Invent study. **Build** token efficiency (reasoning-budget controls, less verbose outputs) to bring Neon and Hydrogen onto AA's cost-per-task frontier. **Trade-off:** shorter reasoning can cost score on hard tasks, and the work competes for the same team as G-MS-03.
- **Evidence:** AA index and cost per task (INDEPENDENT, M) [16]; list prices (FACT, H) [58] [68]; Foundry router claim (MSFT-CLAIM) [71].
- **Accountable function:** Google DeepMind model development.

### G-MS-17 Contractual availability and latency terms

- **Layer, type and re:Invent match:** Model platforms. Commercial. The SLA part of re:Invent GAP-03; actions P0-1 and P0-3, plus a new element.
- **Severity:** High. From December 2026 Microsoft can put a financially backed latency SLA and a 99.9% availability SLA into Foundry-versus-Agent Platform comparisons. Google can answer with 99.5% availability and a latency SLO that names only Gemini 2.5. The lead is narrower than it looks: Microsoft's per-model latency targets and GPT-6.2 coverage are not published, the latency credit is 10%, and Claude on Foundry, billed through Azure Marketplace, may sit outside the 99.9% term for "Foundry Models sold by Azure". Neither vendor has a verified latency term on its current flagship (FACT, M). The workaround is custom contract terms, which are slow and not public.
- **Customer requirement:** Availability and latency commitments with service credits for production agents and real-time workloads.
- **Microsoft capability and status:** Foundry Models and Foundry Agent Service: 99.9% availability, credits of 10% below 99.9% and 25% below 99%. From December 2026, a latency SLA for Provisioned Managed and Priority Processing deployments: at least 99% of minutes at or above the model's tokens-per-second target. Microsoft 365 Copilot: 99.5%, which is not comparable with the Gemini API SLA. A contract lead in structure (FACT, H for the terms; M for coverage).
- **Google's actual limitation:** Gemini Online Inference: 99.5% monthly uptime, credits 10/25/50%. The Provisioned Throughput latency SLO names only Gemini 2.5 models. Workspace and Gemini Enterprise SLAs were not captured.
- **Commercial consequence:** HYPOTHESIS (M): RFP scoring and regulated buyers' vendor-risk reviews favor the written commitment. Contract terms are not delivered reliability: Microsoft's 24-hour Microsoft 365 outage in November 2026 is the counterargument, and Google's maximum service credit is higher.
- **Credible workaround:** Partial. Gemini 2.5 on Provisioned Throughput carries a latency SLO. [INPUT: whether custom availability or latency terms are offered in enterprise contracts today]
- **Response:** **Build** contract policy: extend the latency SLO to Gemini 4 on Provisioned Throughput (re:Invent P0-3) and publish availability terms of at least 99.9% for committed customers (re:Invent P0-1). New element: match Microsoft's structure with a financially backed latency commitment, not only an objective. The Microsoft evidence does not change either action's priority. **Trade-off:** direct financial exposure when capacity is short, and reserved headroom lowers utilization.
- **Evidence:** Microsoft SLA (FACT, H for the terms; M for coverage) [72]; Google SLA (FACT, H) [66]; Microsoft 365 outage (INDEPENDENT, H) [73].
- **Accountable function:** Agent Platform product management, with Cloud commercial and legal.

---

## Medium gaps

### G-MS-18 Business applications

- **Layer, type and re:Invent match:** Enterprise AI. Product and GTM. New.
- **Severity:** Medium. It matters most where Dynamics 365 is the system of record. Partners cover much of the rest, and Salesforce works with both companies.
- **Customer requirement:** Agents that act inside CRM, ERP and service systems, with the business data and permissions those systems hold.
- **Microsoft capability and status:** Dynamics 365 plugins in Copilot are GA (Sales, Customer Service, Finance and Operations). Dynamics 365 Activate offers agentic migration from Salesforce CRM (GA). Power Platform. Contact Center Intelligence (GA) layers Microsoft agents over Genesys and other platforms. "Copilotforce": Salesforce in Copilot (preview), Sales Cloud in Teams (pilot), Data 360–Fabric zero copy (GA). An ownership and distribution advantage.
- **Google's actual limitation:** No first-party CRM or ERP. AppSheet (Gemini included in Workspace Business editions). Salesforce: Agentforce Reasoning Engine with Gemini GA; Agentforce Sales agents inside Gemini Enterprise; Hyperforce on Google Cloud reported GA in North America. SAP and Workday appear as zero-copy data sources.
- **Commercial consequence:** Microsoft sells agents that act on systems it owns, and now offers to migrate customers off Salesforce. Google depends on partners that Microsoft is also courting.
- **Credible workaround:** Yes, through partners for Salesforce, SAP, Workday and ServiceNow estates.
- **Response:** **Partner:** deepen joint offers with Salesforce, SAP, Workday and ServiceNow. **Deliberately concede** building business applications. New action; not in the re:Invent plan. **Trade-off:** revenue shared with partners and dependence on their roadmaps; Copilotforce shows partners hedge between both clouds.
- **Evidence:** Microsoft business applications (FACT, H) [74] [14]; Google partnerships (OTHER-CLAIM and GOOGLE-CLAIM, M) [75] [8]. [INPUT: Gemini Enterprise deals where Dynamics 365 was the system of record, and outcomes]
- **Accountable function:** Cloud ISV partnerships.

### G-MS-19 Newest-model processing inside APAC

- **Layer, type and re:Invent match:** Delivery. Product. re:Invent GAP-10.
- **Severity:** Medium against Microsoft (High against AWS in the re:Invent register). Neither company processes its newest frontier model in country anywhere in APAC. Microsoft's advantage is a regional bloc, which satisfies some regulated buyers and not others, and Google leads on in-country processing for its agent suite in Japan, India and Singapore.
- **Customer requirement:** Regulated buyers in Japan, Australia, Korea and India need the newest models processed in country, or at least within the region.
- **Microsoft capability and status:** The APAC Data Zone (processing within any APAC nation) carries GPT-6.2 Astra and Sol at 1.2x Global. No GPT-6.x model can be deployed in country anywhere in APAC; gpt-5.6-sol is in country on pay-as-you-go only in Australia East. Japan, Korea and India get GPT-5.x in country only through Regional PTU at $2.28–2.72 per hour against $1.00 Global. Claude on Foundry is Global and US Data Zone only. Microsoft 365 Copilot in-country processing in Japan has moved to 2028.
- **Google's actual limitation:** Gemini 4 Neon has global, us and eu endpoints only, and Gemini 4 models are global-only in Gemini Enterprise. No Gemini 4 Neon, Carbon or Hydrogen model is processed in country anywhere in APAC; the only Gemini 4 model in country is Argon in Singapore (AA 51, being retired on the Gemini API, Single Zone Provisioned Throughput only). Google has no APAC multi-region endpoint at any price. Older models are processed in country (Gemini 3.5 Flash in Australia, India, Japan and Singapore), but outside the US and EU that needs Single Zone Provisioned Throughput. Claude processing is committed in Singapore. Gemini Enterprise is GA with allowlist in Japan, India and Singapore, on Flash-class models; Gemini 4 and grounding route to global, and Gemini 2.5 Pro was removed from the Japan location on 2026-10-20.
- **Commercial consequence:** A buyer who accepts APAC-bloc processing for the newest model finds it on Azure, not Google. A buyer who needs an agent suite processed in country in Japan finds it on Google, not Microsoft.
- **Credible workaround:** Partial. Single Zone Provisioned Throughput for supported models; older models in country; Gemini Enterprise in country.
- **Response:** **Build** an APAC multi-region endpoint for Gemini 4, then in-region serving in Tokyo, Sydney, Mumbai and Seoul. Japan in-country processing stays P1 with a 30-day gate, as in the re:Invent plan; Microsoft's 2028 date for Copilot in Japan does not justify raising it. **Trade-off:** in-region serving fragments scarce capacity and lowers utilization.
- **Evidence:** Foundry regional availability and pricing (FACT, H) [65] [58] [76]; Google residency and locations (FACT, M–H) [77] [63] [78]; Copilot in-country (FACT, H) [79] [80]. [INPUT: in-region Provisioned Throughput uptake in JAPAC; deals lost to Azure on APAC-bloc processing, by country]
- **Accountable function:** Cloud AI go-to-market for JAPAC, with Agent Platform product management.

### G-MS-20 APAC regions and public sector

- **Layer, type and re:Invent match:** Delivery. GTM. re:Invent GAP-13 in part; the Japan element does not carry over.
- **Severity:** Medium. Affects specific countries and the public sector.
- **Customer requirement:** In-country regions and public-sector purchasing vehicles.
- **Microsoft capability and status:** 16 GA APAC regions; only Azure is live in Malaysia and New Zealand. Australia's five-year Volume Sourcing Arrangement includes Copilot. "94% of Nikkei 225" firms use Microsoft 365 Copilot (MSFT-CLAIM, M). A distribution advantage in the public sector.
- **Google's actual limitation:** 12 APAC regions; only Google is live in Thailand and Taiwan. Google announced a US$15B Malaysia investment on 2026-11-04. In Japan's Government Cloud Google serves 8 municipalities against Azure's 0, the reverse of the AWS comparison.
- **Commercial consequence:** HYPOTHESIS (M): Australian federal agencies default to Microsoft for AI in the productivity suite for the term of the arrangement.
- **Credible workaround:** Partial. Partners, and Google's position in Japan's Government Cloud.
- **Response:** **Build** regions on the announced plan. **Partner** with local systems integrators and sovereign operators, and lead with the Japan Government Cloud position. **Trade-off:** region builds commit capital ahead of demand; public-sector partner programs take years to pay back.
- **Evidence:** region lists (FACT, H) [81] [82] [83]; Australia (FACT, H) [84]; Japan (FACT, M; MSFT-CLAIM for the Nikkei figure) [85] [86]. [INPUT: APAC public-sector AI pipeline and losses to Microsoft, by country]
- **Accountable function:** JAPAC public-sector go-to-market.

### G-MS-21 EU sovereignty for suite AI

- **Layer, type and re:Invent match:** Security. Product. New.
- **Severity:** Medium. Affects EU public-sector and regulated buyers who need AI in the productivity suite processed in the EU.
- **Customer requirement:** Productivity-suite AI processed and stored inside the EU, with no feature carve-outs.
- **Microsoft capability and status:** Microsoft 365 Copilot processing is delivered regionally under the EU Data Boundary. Microsoft 365 Local is in preview for approved customers. A product advantage on suite AI, built on regional infrastructure Microsoft already runs.
- **Google's actual limitation:** Workspace processing and storage can be locked to the US or EU, but Gemini features are excluded from the Data Region Edition custom SKU (FACT, M). Google Cloud's sovereign cloud and air-gapped options sit outside Workspace.
- **Commercial consequence:** In EU tenders that require data-region guarantees for AI features, Microsoft can bid Copilot; Google must bid Workspace without Gemini, or a SKU without the data-region guarantee.
- **Credible workaround:** Partial. Workspace sovereign controls outside the Data Region Edition (scope by SKU; see the matrix's evidence conflicts).
- **Response:** **Build:** bring Gemini into the Data Region Edition. New action; not in the re:Invent plan. **Trade-off:** EU-only serving fragments capacity and may delay new Gemini features for EU customers.
- **Evidence:** Workspace sovereign controls (FACT, M) [87] [8]; Microsoft EU Data Boundary and sovereignty (FACT, H) [79] [88]; Google sovereign cloud (FACT, H) [89]. [INPUT: EU tenders lost or not bid because Gemini was excluded from the Data Region Edition]
- **Accountable function:** Workspace product management, with Google Cloud sovereignty.

### G-MS-22 Analyst and CIO positioning

- **Layer, type and re:Invent match:** Ecosystem. GTM. re:Invent GAP-21; no longer provisional on the analyst side.
- **Severity:** Medium. Analyst positioning is at parity: both are Leaders in Gartner's 2025 AI application development report, and Forrester's Q3 2026 AI Platforms Wave names Google a Leader with the top Strategy score (Microsoft's placement is not public). The gap is CIO spending intent.
- **Customer requirement:** CIO shortlists and budgets start from analyst reports and peer intent.
- **Microsoft capability and status:** Morgan Stanley's Q2 2026 CIO survey calls Microsoft the "clearest public beneficiary" of incremental GenAI spend; 62% of CIOs expect higher Azure spend and 65% higher Microsoft 365 spend. A distribution advantage.
- **Google's actual limitation:** Google ranks behind the LLM labs, Amazon and Salesforce in the same survey.
- **Commercial consequence:** HYPOTHESIS (M): incremental AI budgets follow stated intent, which favors Microsoft in 2027 planning cycles.
- **Credible workaround:** Partial. Analyst positioning supports shortlisting.
- **Response:** **Improve distribution** through CIO reference programs and analyst relations. **Trade-off:** effort with low marginal value where Google is already a Leader.
- **Evidence:** CIO survey (INDEPENDENT, M; one survey, fielded 8 May–8 June 2026) [7]; analyst reports (FACT, M) [90] [91]. [INPUT: Google's placement in the Gartner and Forrester 2026 agent-platform reports]
- **Accountable function:** Analyst relations, with Cloud marketing.

### G-MS-23 NVIDIA GPU access and published prices

- **Layer, type and re:Invent match:** Infrastructure. Commercial. re:Invent GAP-18, with GAP-17.
- **Severity:** Medium. Affects buyers who start with on-demand GPUs or need a published Blackwell price.
- **Customer requirement:** Self-serve Blackwell capacity with a published price.
- **Microsoft capability and status:** ND GB200 v6 GA with published prices: $27.04 per GPU-hour on demand, $17.31 1-year and $11.90 3-year. H100 on demand $12.29; H200 1-year $5.82.
- **Google's actual limitation:** No unreserved on-demand capacity for A5X, A4X Max, A4X, A4 or A3 Ultra, and no public A4X price. Google is cheaper on H100 on demand ($11.06 to $11.68) and on H200 over 3 years ($4.65 against $5.28).
- **Commercial consequence:** Buyers who need a GB200 price for a business case find one on Azure. A pricing and supply decision, not a technical gap.
- **Credible workaround:** Yes. DWS Flex-start and committed-use pricing; TPU where workloads fit.
- **Response:** As in the re:Invent study: **Deliberately concede** on-demand list price for the newest GPUs; **Improve distribution** by publishing A4X and A5X reservation prices and promoting flex capacity. **Trade-off:** published prices reduce negotiating room in large deals.
- **Evidence:** list prices (FACT, H) [92] [93] [94].
- **Accountable function:** Compute product management (accelerators).

---

## Low gaps

### G-MS-24 Developer cloud mindshare

- **Layer, type and re:Invent match:** Ecosystem. GTM. re:Invent GAP-11, narrowed.
- **Severity:** Low (High against AWS). Against Microsoft, cloud mindshare is near parity, and Google leads in developer use of its models. The real developer gap against Microsoft is coding distribution (G-MS-06).
- **Customer requirement:** A familiar default cloud and agent stack for new AI projects.
- **Microsoft capability and status:** Azure is used by 25.1% of developers (Stack Overflow 2026). Microsoft is used by 26.4% of developers as an LLM provider.
- **Google's actual limitation:** Google Cloud is used by about one point fewer developers than Azure. Google leads Microsoft as an LLM provider (54.5%), but trails Anthropic (74.6%) and OpenAI (74.3%).
- **Commercial consequence:** Small against Microsoft. HYPOTHESIS (M): Microsoft's developer pull runs through GitHub, not Azure.
- **Credible workaround:** Yes. The Gemini API free tier and AI Studio reach developers without a cloud account.
- **Response:** As in the re:Invent study: **Improve distribution** with a low-friction path from the Gemini API and AI Studio into Agent Platform billing. **Trade-off:** free tiers consume scarce capacity (G-MS-12).
- **Evidence:** Stack Overflow 2026 (INDEPENDENT, H) [38] [39]. [INPUT: conversion rate from Gemini API developers to Google Cloud billing accounts]
- **Accountable function:** Developer relations.

### G-MS-25 AMD accelerators

- **Layer, type and re:Invent match:** Infrastructure. Commercial. New.
- **Severity:** Low. Narrow demand; TPU covers most of the price and supply role.
- **Customer requirement:** A second merchant-GPU supplier for price and supply diversity.
- **Microsoft capability and status:** ND MI300X v5 GA at $6.00 per GPU-hour on demand and $2.63 on 3-year terms, the lowest list price per peak FP8 PF-hour in this study ($1.01; ESTIMATE). MI355X and MI455X v7 announced 2026-07-20.
- **Google's actual limitation:** No AMD accelerator offering.
- **Commercial consequence:** Buyers with AMD-specific software paths go elsewhere.
- **Credible workaround:** Yes. TPU (Ironwood 3-year at $1.17 per peak FP8 PF-hour; ESTIMATE) or NVIDIA.
- **Response:** **Deliberately concede.** **Trade-off:** forgoes a second merchant supplier as a hedge if TPU and NVIDIA supply both tighten.
- **Evidence:** Azure prices and announcements (FACT, H) [92] [95]; Ironwood price (FACT, H) [96].
- **Accountable function:** Compute product management (accelerators).

---

## Evidence-limited gaps and the data that would settle them

### Gaps in this register that rest on thin evidence

- **G-MS-01 Enterprise-agreement bundling.** The bundle contents are facts; the claim that bundling causes Google losses is a hypothesis supported by adoption and CIO surveys, not win/loss data. It is rated Critical (provisional) because the mechanism, AI budgets committed at each renewal, operates now. [INPUT: win/loss against Microsoft in E5 and E7 accounts, by reason code]
- **G-MS-02 Microsoft 365 coexistence.** Rated High; Critical if the gate finds coexistence or labels as a blocker. Connector counts are vendor-stated on both sides, and the Microsoft 365 data store has been GA for under three weeks. In regulated estates the loss happens at security or architecture review, before a deal record forms, so the gate counts disqualified and unpursued opportunities too. [INPUT: Gemini Enterprise usage over Microsoft 365 data since 2026-11-19]
- **G-MS-04 Large-enterprise adoption and G-MS-22 CIO intent.** One survey each (Morning Consult; Morgan Stanley). Both are US-centric.
- **G-MS-05 and G-MS-09 Identity and compliance.** The commercial consequence is inferred. No public source records a deal lost on agent identity or label handling. Such losses happen at security review, before a deal record exists, so missing data is unknown, not evidence of no loss. [INPUT: deals where Entra, Intune or Purview integration was a recorded blocker]
- **G-MS-10 Spend share.** One survey, fielded before any Gemini 4 release, by an Anthropic investor. [INPUT: Agent Platform Gemini 4 token and revenue share, December 2026 versus September 2026]
- **G-MS-12 Capacity and quota.** The 429 evidence is developer reports, not rates, and no Azure equivalent was collected. [INPUT: 429 rate by tier, model and region against Azure OpenAI on the same workloads]
- **G-MS-16 Cost per task versus GPT-6.2.** One index and one task mix. An independent cost-per-task study on enterprise agent workloads would confirm or overturn it.

### Matrix rows rated Insufficient evidence that could hide a gap

| Area | Why it could be a gap | Data that would settle it |
|---|---|---|
| Win and loss against Microsoft | No row can show where deals are actually lost | [INPUT: win/loss against Microsoft by reason code, segment, region and Microsoft license tier] |
| Negotiated enterprise-agreement prices | Every price row uses list prices; Microsoft's AI often arrives inside E5 or E7 | [INPUT: realized price per seat for Workspace and Gemini Enterprise in Microsoft-competitive deals, and the discounts Microsoft offered] |
| One commitment across AI products | Microsoft's AI Flex Plan funds Copilot, Foundry, GitHub and Security Copilot from one commitment; the scope of Google's commitments was not verified | [INPUT: whether a Google commitment can fund Agent Platform, Gemini Enterprise and Workspace together] |
| Measured Claude cost per task by channel (re:Invent GAP-07, P0-4) | Google's Claude endpoint was the dearest per task on every AA setting (Sonnet 5.5 max: $14.47 against $8.91 on Azure) at identical list prices; the cause is unexplained | Reproduction with Google's own harness on Opus and Sonnet at two effort levels |
| TPU 8 GA (re:Invent GAP-09, P0-5) | The dated "later this year" promise falls due on 2026-12-31 | [INPUT: TPU 8t and 8i private-preview status and GA date] |
| Maia inference economics | Microsoft claims 30% better performance per dollar; nothing is measured | MLPerf Inference or InferenceX results for Maia 200 |
| Always-on worker agents | Autopilot is in Frontier; the Gemini agent has no published stage, edition or price | [INPUT: Gemini agent GA date, editions and price] |
| Web grounding price | Web IQ lists from $1 per 1,000 calls against $14 per 1,000 grounded prompts for Grounding with Google Search after 5,000 free; the units differ | A like-for-like test of cost and answer quality per grounded task within 60 days (document 09, MS-CM-05, P1) |
| Model routing | Microsoft claims up to 65% savings from its router; no Google comparator was captured | [INPUT: Agent Platform routing capability and measured savings] |
| AI spend controls | Microsoft's budgets are in preview; Google's cap enforcement is untested | Independent test of cap enforcement latency on both clouds; [INPUT: cap enforcement latency distribution] |
| Security operations agents | Microsoft Perception has six GA agents and Sentinel features in E5; Google's agent stages were not re-verified | [INPUT: GA status and adoption of Google Security Operations agents] |
| Cloud security posture | Wiz is multicloud; Defender for Cloud was not researched | Feature and price comparison of Wiz and Defender for Cloud for AI workloads |
| Contact center AI | Contact Center Intelligence is GA over Genesys; Google's CX GA scope was not confirmed | [INPUT: GA status, pricing and reference customers for Gemini Enterprise for Customer Experience] |
| Sovereign coding assistant | GitHub Enterprise Local's GA status is conflicting; Google has no appliance | Microsoft Learn status for GitHub Enterprise Local; [INPUT: demand for an on-premises coding assistant in Google's regulated accounts] |
| Coding seat price | GitHub publishes seat prices; no standalone Antigravity enterprise price was found | [INPUT: Antigravity enterprise price list and realized price per seat] |
| Suite and agent-suite SLAs | Microsoft 365 Copilot carries 99.5%; Workspace and Gemini Enterprise SLAs were not captured | Workspace and Gemini Enterprise SLA documents |
| Agent-suite seats | Vendor claims only, on both sides, with shifting definitions | [INPUT: paid Gemini Enterprise seats, realized price per seat, and Workspace with Gemini seats] |
| Partner capacity | Microsoft cites 300,000 Copilot seats at three Indian GSIs; Google cites Tech Mahindra's 50,000 | [INPUT: certified AI practitioners at top GSIs and partner-sourced Gemini Enterprise revenue] |
| Real-time speech on the enterprise platform | Gemini 4 Live ranks #4 on AA but is not on Agent Platform | [INPUT: Gemini 4 Live Agent Platform GA date]; AA ranks for OpenAI realtime models on Foundry |

---

## Sources

1. Packaging and pricing updates for Microsoft 365 commercial suites — Microsoft, 2026-02-16. https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates
2. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026-05-01. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
3. MC1478465 – Security Copilot is now included as part of your Microsoft 365 E5/E7 plan — Microsoft 365 Message Center mirror, 2026. https://mc.merill.net/message/MC1478465
4. Microsoft Copilot Credits Guide, December 2026 — Microsoft, 2026-12-01. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
5. Security for the agentic era, powered by Microsoft Perception — Microsoft Security Blog, 2026-11-17. https://microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception
6. The State of Enterprise AI: Budgets Are Growing and Platform Lineups Remain in Flux — Morning Consult, 2026-08-03. https://morningconsult.com/articles/state-of-enterprise-ai
7. Morgan Stanley's Q2 CIO survey shows these names are winning the race — Investing.com, 2026-07-16. https://www.investing.com/news/stock-market-news/morgan-stanleys-q2-cio-survey-shows-these-names-are-winning-the-race-4795684
8. AI features and pricing updates for Google Workspace Business editions — Google, 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
9. Microsoft 365 Copilot pricing — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
10. Gemini Enterprise release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
11. Gemini Enterprise — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/gemini-enterprise
12. Experience easier migration and collaboration between Google Workspace and Microsoft 365 — Google Workspace, 2026-10. https://workspace.google.com/blog/product-announcements/experience-easier-migration-and-collaboration-between-google-workspace-and-microsoft-365
13. Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent
14. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
15. Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work — Microsoft, 2026-11-17. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
16. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
17. LMArena Agent Index — BenchLeader, 2026-12-05 (accessed). https://www.benchleader.com/benchmarks/lmarena_agent_index
18. 2026 Q2 Earnings Call transcript — Alphabet, 2026-07-22. https://s206.q4cdn.com/479360582/files/doc_events/2026/Jul/22/2026_Q2_Earnings_Transcript.pdf
19. Pricing — Claude API Docs — Anthropic, 2026-12-05 (accessed). https://platform.claude.com/docs/en/about-claude/pricing
20. 2026: The State of Enterprise AI — Menlo Ventures, 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
21. Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
22. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
23. 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
24. Infosys, TCS and Wipro scale Microsoft 365 Copilot to over 300,000 employees — Microsoft Source Asia, 2026-06-03. https://news.microsoft.com/source/asia/2026/06/03/infosys-tcs-and-wipro-scale-microsoft-365-copilot-to-over-300000-employees
25. Microsoft 365 Copilot pilot: DBT evaluation report — UK Department for Business and Trade, 2025-09. https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report
26. An evaluation of DWP's Microsoft 365 Copilot trial — UK Department for Work and Pensions, 2026-01-29. https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial/an-evaluation-of-dwps-microsoft-365-copilot-trial
27. Federating Google Cloud with Microsoft Entra ID — Google Cloud Architecture Center, 2026-12-05 (accessed). https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory
28. Configure Workforce Identity Federation with Microsoft Entra ID — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id
29. Next '26: Redefining security for the AI era with Google Cloud and Wiz — Google Cloud, 2026-04-22. https://cloud.google.com/blog/products/identity-security/next26-redefining-security-for-the-ai-era-with-google-cloud-and-wiz
30. Welcome to Gemini at Work 2026: Introducing the Gemini agent — Google Cloud, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
31. Microsoft 2026 Annual Report — Microsoft Investor Relations, 2026-10. https://www.microsoft.com/investor/reports/ar26/index.html
32. Microsoft Ignite 2026: Building Windows for the next era of work — Microsoft, 2026-11-17. https://blogs.windows.com/windowsexperience/2026/11/17/microsoft-ignite-2026-building-windows-for-the-next-era-of-work/
33. Ignite 2026: Agents Are Still Coming to Windows 11 — Thurrott, 2026-11-17. https://www.thurrott.com/?p=343991
34. Desktop Operating System Market Share Worldwide — StatCounter, 2026-12-05 (accessed). https://gs.statcounter.com/os-market-share/desktop/worldwide
35. GitHub launches Copilot Fusion as agents start 40% of pull requests — The Next Web, 2026-10-28. https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents
36. FY26 Q2 earnings conference call — Microsoft Investor Relations, 2026-01-28. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2
37. FY26 Q4 earnings conference call — Microsoft Investor Relations, 2026-07-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4
38. Stack Overflow Developer Survey 2026, Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
39. Stack Overflow 2026 survey: the AI coding agents devs use — Agentic Weekly, 2026-11-09. https://www.agenticweeklyhq.com/posts/stack-overflow-2026-survey-ai-coding-agents-what-developers-use
40. JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
41. GitHub Copilot — Visual Studio Marketplace, 2026-12-05 (accessed). https://marketplace.visualstudio.com/items?itemName=GitHub.copilot
42. Q2 2026 earnings call: Remarks from our CEO — Google, 2026-07-22. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
43. Google Antigravity — Pricing — Google, 2026-12-05 (accessed). https://antigravity.google/pricing
44. Cursor has reportedly surpassed $2B in annualized revenue — TechCrunch, 2026-03-02. https://techcrunch.com/2026/03/02/cursor-has-reportedly-surpassed-2b-in-annualized-revenue
45. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
46. An important update: transitioning Gemini CLI to Antigravity CLI — Google Developers Blog, 2026-05-19. https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
47. Google kills off Jules, its AI coding agent — TechRadar, 2026-11-02. https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to
48. Firebase Studio sunset and project migration — Firebase docs, 2026-12-05 (accessed). https://firebase.google.com/docs/studio/migrating-project
49. Usage-based billing for organizations and enterprises — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises
50. GitHub Copilot users threaten exit as metered billing kicks in — The Register, 2026-06-02. https://www.theregister.com/ai-and-ml/2026/06/02/github-copilot-users-threaten-exit-as-metered-billing-kicks-in/5249826
51. Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
52. Microsoft Ignite Announcements Nov 2026 — SQLServerCentral, 2026-12-01. https://www.sqlservercentral.com/?p=5107146
53. New ways to navigate the AI era with Google's enterprise platforms and devices — Google Cloud, 2026-04-22. https://cloud.google.com/blog/products/chrome-enterprise/new-ways-to-navigate-the-ai-era-with-googles-enterprise-platforms-and-devices
54. The next phase of the Microsoft-OpenAI partnership — Microsoft, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
55. The next chapter of the Microsoft–OpenAI partnership — Microsoft, 2025-10-28. https://blogs.microsoft.com/blog/2025/10/28/the-next-chapter-of-the-microsoft-openai-partnership/
56. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
57. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
58. Azure OpenAI Service pricing — Microsoft, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
59. Azure OpenAI in Foundry Models quotas and limits — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits
60. Standard PayGo — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
61. Google Vertex not suitable for small production workloads in practice: error 429 resources exhausted — Google Developer forums, 2026. https://discuss.google.dev/t/google-vertex-not-suitable-for-small-production-workloads-in-practice-error-429-resources-exhausted/332643
62. FY27 Q1 earnings conference call — Microsoft Investor Relations, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
63. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
64. Recap of Microsoft Ignite 2026: Copilot as the Work OS and Agent Governance — InfoQ, 2026-11-26. https://infoq.com/news/2026/11/microsoft-ignite-2026-recap
65. Region availability for Foundry Models sold by Azure — Microsoft Learn, 2026-10-19. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability
66. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
67. Speech to Speech leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/speech-to-speech
68. Agent Platform pricing (Gemini models) — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
69. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
70. Gemini 4 Argon model card — Google DeepMind, 2026-10-13. https://deepmind.google/models/model-cards/gemini-4-argon/
71. What's new in Microsoft Foundry, Ignite 2026 — Microsoft, 2026-11-24. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
72. Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx
73. Microsoft 365 outage: Company exec lifts lid on the 'cascading failure' that caused lengthy disruption — ITPro, 2026-11-16. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption
74. Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too — CX Today, 2026-11-18. https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce
75. Salesforce and Google Cloud unify infrastructure and agents — Salesforce, 2026-09-15. https://www.salesforce.com/ca/news/stories/salesforce-google-cloud-unify-infrastructure-and-agents/
76. Compare hosting options for Claude models in Microsoft Foundry — Microsoft Learn, 2026-11-24. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison
77. Data residency (generative AI) — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
78. Gemini Enterprise locations — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/locations
79. Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot — Microsoft 365 Blog, 2025-11-04 (updated 2026-04-03). https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
80. RM571886 – Microsoft Copilot (Microsoft 365): Local inferencing — Microsoft 365 Roadmap mirror, 2026-09-23. https://mc.merill.net/message/RM571886
81. List of Azure Regions — Microsoft Learn, 2026-11-22. https://learn.microsoft.com/en-us/azure/reliability/regions-list
82. Google Cloud locations — Google Cloud, 2026-03-27. https://cloud.google.com/about/locations
83. Google Announces Digital Infrastructure Expansion with US$15 Billion Malaysia Investment — Google Cloud Press Corner, 2026-11-04. https://www.googlecloudpresscorner.com/2026-11-04-Google-Announces-Digital-Infrastructure-Expansion-Local-Jobs-Water-Replenishment-and-Clean-Energy-Initiatives-with-US-15-Billion-Malaysia-Investment
84. Enabling the next phase of digital government in Australia — Microsoft Source Asia, 2026-02-26. https://news.microsoft.com/source/asia/2026/02/26/enabling-the-next-phase-of-digital-government-in-australia/
85. Japan Government Cloud provider counts — ITmedia, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
86. Microsoft deepens its commitment to Japan with $10 billion investment in AI infrastructure, cybersecurity, and workforce — Microsoft Source Asia, 2026-04-03. https://news.microsoft.com/source/asia/2026/04/03/microsoft-deepens-its-commitment-to-japan-with-10-billion-investment-in-ai-infrastructure-cybersecurity-workforce/
87. 10 more announcements for Workspace at Next 2026 — Google Workspace, 2026-04-22. https://workspace.google.com/blog/product-announcements/10-more-announcements-workspace-at-next-2026
88. Advancing digital sovereignty with greater control and choice — Microsoft, 2026-10-20. https://blogs.microsoft.com/blog/2026/10/20/advancing-digital-sovereignty-with-greater-control-and-choice/
89. Sovereign cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/sovereign-cloud
90. Microsoft again named a Leader in AI application development platforms research — Visual Studio Magazine, 2025-12-18. https://visualstudiomagazine.com/articles/2025/12/18/microsoft-again-named-a-leader-in-ai-application-development-platforms-research.aspx
91. The Forrester Wave: AI Platforms, Q3 2026 Is Live: Prepare To Recalibrate — Forrester, 2026-08-10. https://www.forrester.com/blogs/the-forrester-wave-ai-platforms-q3-2026-is-live-prepare-to-recalibrate/
92. Azure Retail Prices API — Microsoft, 2026-12-05 (accessed). https://prices.azure.com/api/retail/prices
93. Accelerator-optimized pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/compute/pricing/accelerator-optimized
94. GPU machine types — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/compute/docs/gpus
95. Microsoft expands Azure AI and HPC infrastructure with AMD — Microsoft, 2026-07-20. https://blogs.microsoft.com/blog/2026/07/20/microsoft-expands-azure-ai-and-hpc-infrastructure-with-amd/
96. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
97. Supported AI models in GitHub Copilot — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/reference/ai-models/supported-models
