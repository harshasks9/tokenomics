# Google portfolio delta vs Microsoft's application, identity and devtools estate (agent `google-portfolio`)

As of 2026-12-05. Independent analysis from public sources only. Labels follow `SCHEMA.md` (FACT / GOOGLE-CLAIM / OTHER-CLAIM / INDEPENDENT / ESTIMATE / HYPOTHESIS, confidence H/M/L). Structured records are in `google-portfolio.json`: capabilities GC-W-001 to GC-W-049, facts GC-W-F01 to GC-W-F27, and gaps.

**Scope and reuse.** This file is the *delta* to the re:Invent study's Google inventory (`src/lib/reinvent-2026/research/google-portfolio.*`, `ledger-google.*`, verified 2026-12-05). That study already settles models, Agent Platform, TPUs, infrastructure, Model Armor pricing, the Wiz closing, A2A history and the Gemini Enterprise editions. They are only summarised here, with the underlying URLs cited as [R*]. New research is cited as [n].

**Method and limits.**
- About 20 web searches and 25 fetches were made on 2026-12-05.
- Several Google pages render client-side (Gemini Enterprise pricing, Google Cloud Dedicated, CX Agent Studio pricing). Some values therefore come from search-result excerpts of Google pages and are marked confidence M.
- Workspace per-app GA status was checked only for the items named below, not feature by feature.

**Microsoft comparators used** (from sibling `inventory-ai.md`, `inventory-infra.md` and `pricing.md`):
- the "new Copilot" with Cowork;
- Microsoft IQ (GA, 350+ connectors);
- Agent 365 (GA 2026-05-01, $15 per user-month; now discovers agents on AWS and Google Cloud);
- Entra Agent ID;
- Defender runtime protection for local agents;
- Azure HorizonDB;
- OneLake Iceberg writes;
- Foundry Local on Azure Local;
- GitHub Copilot;
- M365 E3 at $39 plus Copilot at $30.

---

## Executive read-out

| Verdict vs Microsoft | Area | Evidence (short) |
|---|---|---|
| **Google ahead** | Price of AI in the productivity suite | Gemini has been included in Workspace Business plans since Jan 2025, at $7 / $14 / $22 annual [6]. Microsoft charges $21–30 per user-month for Copilot on top of the suite (sibling `pricing.md`). FACT, H |
| **Google ahead** | Owning the model and the cost curve | Google ships first-party frontier models (Gemini 4) into Workspace and Gemini Enterprise within days of launch [R2][7], and also offers Claude in Gemini Enterprise [R1]. Microsoft relies mainly on OpenAI and Anthropic; its own MAI models are new at Ignite. FACT/HYPOTHESIS, M |
| **Google ahead (consumer reach)** | Consumer AI distribution | Gemini app at 1B users; AI Mode above 1B MAU (GOOGLE-CLAIM) [2][21]. Whether this helps Google Cloud's enterprise sales is a HYPOTHESIS (L–M) |
| **Google ahead or parity** | Air-gapped sovereign frontier AI | Gemini on Google Distributed Cloud (GDC) air-gapped has been GA since 2025-08-28 and is IL6-accredited [R7]. The Ignite comparator, Foundry Local on Azure Local, is newer. FACT/HYPOTHESIS, M |
| **Parity** | No-code agent building | Workflow Builder GA 2026-09-03 and Workspace Studio GA 2026-03-19 [3][35], against Copilot Studio / Agent Builder. FACT, H |
| **Parity** | Conversational analytics over data and BI | Conversational Analytics API GA for BigQuery and Looker (Jun–Jul 2026). BigQuery cross-cloud connections GA 2026-11-25 [30][R5]. Comparator: Fabric / OneLake. FACT, M–H |
| **Parity (lagging)** | Working over the Microsoft 365 estate | The Gemini Enterprise M365 data store (SharePoint, OneDrive, Outlook, Teams, Entra groups) only went GA on 2026-11-19 [3]. Google advertises "over 100" integrations [33], against Microsoft IQ's 350+. FACT, H/M |
| **Behind** | Identity | In Microsoft shops, Google's enterprise identity story is to **federate to Entra** [13][14]. Agent identity exists (Agent Identity auth manager GA 2026-11-13) but has nothing like Entra's installed base [3]. FACT/HYPOTHESIS |
| **Behind** | Endpoint and device management | ChromeOS is about 1.5% of desktop web traffic and is forecast at 5.7% of 2026 PC shipments [36][37]. Google's own Android XR enterprise announcement lists Microsoft Intune as one of six EMMs [22]. INDEPENDENT, M |
| **Behind** | Developer tools | Google has no IDE or code host to match VS Code + GitHub. Its own SDLC line-up churned in 2026: Code Assist stopped selling 10-09; Gemini CLI, Jules and Firebase Studio are being sunset [R3][15][17][18]. Antigravity has 2.4M WAU (GOOGLE-CLAIM) [21]. FACT, H |
| **Behind** | Business applications | Google has no Dynamics 365 / Power Platform equivalent. It partners instead: Salesforce Agentforce runs on Gemini (OTHER-CLAIM) [26][27]. CX Agent Studio is priced per session [25]. FACT/HYPOTHESIS |
| **Behind** | Estate-wide compliance and data governance | Google has no Purview equivalent. It offers pieces: Workspace DLP and client-side encryption (CSE), Chrome DLP with an announced MIP integration, and Sensitive Data Protection [4][22]. HYPOTHESIS, M |

**Bottom line (HYPOTHESIS, M).**
- Google competes best where AI quality, model cost, or cloud data and security matter: Gemini models, BigQuery, Wiz, SecOps and GDC air-gapped. It also competes well inside organisations already on Workspace, which Google says number 13M+ customers [5].
- It is structurally weakest where Microsoft's distribution comes from: Windows and Intune, Entra, Office file formats and Teams, GitHub and VS Code, and enterprise agreements that bundle them.
- For Microsoft-standardised enterprises, Google's 2026 answer is mostly to **sit on top of the Microsoft estate**:
  - Gemini Enterprise connectors to M365;
  - Entra federation;
  - the Gemini agent claiming a "Microsoft 365" surface;
  - Wiz and Agent Gateway governing agents on Azure.
- Displacing that estate is the secondary play. The exception is the Workspace migration tooling [9]–[12].

---

## 1. Knowledge-worker AI

### 1.1 Google Workspace with Gemini

**Packaging and price (FACT, H) [6].**
- Gemini is bundled into the Workspace Business editions:

  | Edition | Annual (per user-month) | Flexible (per user-month) |
  |---|---|---|
  | Business Starter | $7 | $8.40 |
  | Business Standard | $14 | $16.80 |
  | Business Plus | $22 | $26.40 |

- These prices applied to new subscriptions from 2025-01-16. The page was last updated 2026-12-03.
- Business Starter is limited:
  - the Gemini app context is 32K, against 1M on higher editions;
  - Deep Research is capped at 5 reports per month, against 20 per day.
- Gemini features are not included in custom editions such as "Enterprise Essentials (Data Region Edition)".
- Enterprise edition prices were not captured (gap).

**Features with a stated status.**
- **GA:**
  - Ask Gemini and AI Overviews in Drive (GA at Next '26, 2026-04-22) [4].
  - Gemini in Chrome for Workspace (GA 2025-10-03; blocked for customers with a HIPAA BAA) [23].
  - Workspace Studio, the successor to the Workspace Flows alpha. It launched to all domains on 2026-03-19, is included in all Business and Enterprise plans, and its agents are built on Gemini 3 [35].
- **Rolling out from Next '26 (2026-04-22):**
  - Workspace Intelligence (a cross-app context layer) with admin controls [4].
  - Ask Gemini in Chat, with Asana, Jira and Salesforce connectors [5].
  - Sheets third-party import and the interactive Sheets canvas [5].
  - Workspace Studio skills [5].
  - Meet "Take notes for me" for in-person, Zoom and Teams meetings [5].
- **No status stated:** AI Inbox and AI Overviews in Gmail [4].
- **"Soon":** one-shot Slides deck generation [4].
- **Rolling out from 2026-12-02:** Gemini 4 Live Translate in Meet, for Business Standard/Plus, Enterprise Standard/Plus and Frontline Plus [7].

**Developer surface [5].** The Workspace MCP Server is in **Preview**. An official Workspace CLI was "coming soon" as of 2026-04-22.

**Adoption (GOOGLE-CLAIM, 2026-04-22) [5].**
- Workspace has "over 3 billion users and more than 13 million customers". Users include consumer Gmail and free accounts, so this is not a paid-seat figure.
- Meet "Take notes for me" reached 110M+ attendees in a month, 8.5x year on year.
- **Google Vids** has 7M+ MAU.
- No 2026 paid Workspace seat count or Gemini-in-Workspace active-user count was found (gap). Microsoft likewise gives no paid Copilot seat count (sibling `inventory-ai`).

### 1.2 Gemini Enterprise ("Gemini for business")

**History (FACT, H) [R1][34].** Agentspace entered early access on 2024-12-13 and went GA on 2025-07-31. It was folded into Gemini Enterprise on 2025-10-09, and Gemini Enterprise is now marketed as "Gemini for business".

**Editions [R1][33].**

| Edition | Seats / list price |
|---|---|
| Business | 1–300 seats; from $21 per seat-month. The re:Invent study recorded 1–500 seats from the editions doc (M). |
| Standard / Plus | From $30 per seat-month |
| Frontline | Price not published. A Jan 2026 UK G-Cloud reseller sheet showed $15; not authoritative (gap). |
| Pay-as-you-go | GA 2026-08-01 |
| EDU and Emerging-Market variants | Not captured |

**Gemini agent (ANNOUNCED 2026-10-08; rollout under way) [1][2][3][38].**
- Gemini at Work 2026 announced a "single universal agent for work". It handles chat, autonomous, scheduled and event-driven tasks, and orchestrates sub-agents in persistent cloud execution.
- Claimed surfaces: web, iOS, Android, Windows, Mac, command line, Workspace, **Microsoft 365**, Slack, and headless or third-party apps.
- **"Coworker agents"** get their own identity, an @agents.company.com email address and a Workspace account.
- On 2026-10-28 Kurian said "Gemini Enterprise now includes the Gemini agent". Pichai said it was rolled out "to Enterprise first … we are in the process of expanding".
- **No release-note entry gives a GA or preview stage** for the agent, the coworker agents or the Microsoft 365 surface (FACT for absence, M).

**Agent building and gallery (FACT, H) [3][8][1].**
- Workflow Builder (formerly Agent Designer) went GA on 2026-09-03. No-code agents and agent-flow nodes went GA on 11-18.
- The Agent Marketplace / Gallery was announced on 2026-04-22 with partner agents, e.g. Accenture, Oracle and ServiceNow.
- Registration of A2A and A2UI agents went GA on 08-17. Bring-your-own MCP is supported.
- Industry editions: Financial Services and Legal are in **preview**. Government, Healthcare and Retail are "coming soon".

**Deep Research.** It is built into Gemini Enterprise and the Workspace Gemini app [6][8]. The Starter cap is noted above. The Deep Research Agent API is priced on Agent Platform [R2].

**Gemini Notebook for business** [3]. It was renamed from NotebookLM Enterprise on 2026-11-12. CMEK rotation went GA on 09-14, and quizzes and flashcards went GA on 08-26.

**Cost controls (FACT, H) [3][1].**
- Overage controls: 09-01.
- Single-user quotas: GA 10-22.
- Prepaid credits with monthly spend limits: GA 11-05.
- "Real-time spend caps" per project: announced 10-08.

**Adoption (GOOGLE-CLAIM) [2][21][R12][R13][R14][1].**
- About 90% of the Fortune 100 "use" Gemini Enterprise (Q2 and Q3 2026).
- Customers who used it in Q3 2025 more than quadrupled their spend.
- Google says it has sold more than **100M seats for knowledge work "across all of our AI services"**. This mixes Workspace, Gemini Enterprise and possibly education, so it is not comparable with a Copilot seat count.
- Earlier counts: 8M+ paid seats at 2,800+ companies (2026-02-04); 2M subscribers at 700 companies (2025-10-29).
- Named deployments (vendor-reported):
  - BNP Paribas: 65,000+ employees.
  - SOMPO: 10,000+ custom agents.
  - Ryanair: Gemini Enterprise and Workspace for 35,000 staff.
  - US CDAO: 3M service members; 100,000+ agents.

---

## 2. Interoperability with the Microsoft estate

**Gemini Enterprise over Microsoft 365 (FACT, H) [3].**
- 2026-09-18: OneDrive, Outlook, SharePoint and Teams actions entered Public Preview.
- 2026-09-29: Outlook actions went GA.
- 2026-10-13: workflow connectors for Teams, Notion and Salesforce.
- 2026-11-19: a **single Microsoft 365 data store** went GA, covering SharePoint, OneDrive, Excel, Outlook mail, Teams, and Entra users and groups.
- This data store is the core of Google's "work over the Microsoft estate" offer. It reached GA **one week before** Microsoft IQ's GA announcement at Ignite with 350+ connectors.

**Gemini inside Outlook or Teams (gap, M) [1][3].**
- No Google-published Outlook add-in, Office add-in or Teams app for Gemini Enterprise was found.
- The Gemini agent's claimed Microsoft 365 "surface" has no dated release note.
- By contrast, the Gemini Enterprise Slack app is GA (channel mentions and multi-turn, 09-10).

**Migration from Microsoft 365 to Workspace (FACT, M–H).**
- "Data import", a no-extra-cost admin-console service, was announced in 2026-04 [9].
- OneDrive advanced mode went GA on 2026-08-25 for Business and Enterprise editions [10].
- Setup-time import of up to 10 Microsoft users for small businesses arrived in 2026-09 [11].
- Exchange Online, SharePoint, OneDrive and Teams import is GA. Source: an October 2026 Workspace post, seen only as a search excerpt (M) [12].
- Preservation of Microsoft Information Protection labels and encrypted email was promised "by the end of the year". No delivery was found, so this remains open [12].
- Google claims migration is "up to five times faster" (GOOGLE-CLAIM) [5].

**Office co-existence.**
- Announced as "will allow" on 2026-04-22: Office file editing in Gmail, redlining in Docs, and an AI macro converter [5].
- Editing CSE-encrypted PowerPoint files in Slides is in **beta** (2026-12-04) [7].

**Entra ID with Google Cloud and Workspace (FACT, H).**
- Entra ID can be the identity provider for Cloud Identity and Workspace. It uses SAML SSO plus one-way user and group provisioning through a Microsoft-maintained gallery app [13].
- **Workforce Identity Federation** lets Entra users reach supported Google Cloud services and the console via OIDC or SAML [14].
- Gemini Enterprise accepts Entra users and groups through the M365 data store [3].
- Implication (HYPOTHESIS, M): Google treats Entra as the system of record in Microsoft shops. It does not try to displace it.

**MCP and A2A (FACT, H/M).**
- Google offers managed remote MCP servers for its services (announced 2025-12-10; GA 2026-05-01) [R11]. The Workspace MCP Server is in Preview [5].
- A2A was donated to the Linux Foundation in June 2025. By 2026-04-09 it had 150+ supporting organisations, and Microsoft supports it in Copilot Studio and Foundry [32].
- Axios reported on 2026-08-17 that A2A is moving to the **Agentic AI Foundation**, which also houses MCP [31]. The AAIF is a Linux Foundation directed fund (FACT, M) [R18], so A2A stays under Linux Foundation governance.
- Independent commentary rates A2A adoption as "quieter" than MCP's (INDEPENDENT) [R-ledger].

**Cross-cloud agent governance (FACT, H) [R2][24].**
- Agent Gateway for cross-cloud has been in **Limited Preview** since 11-11. It governs agents on EKS and AKS, including MCP and A2A traffic.
- Wiz covers Azure and scans agents built with Copilot Studio, AWS AgentCore and Agentforce (2026-04-22).
- Microsoft's Agent 365 is GA and discovers agents on AWS and Google Cloud. Google's estate-wide equivalent is less mature: Limited Preview versus GA.

---

## 3. Coding and SDLC

**Antigravity is now Google's single coding product line (FACT, H).**
- Antigravity 2.0, with a desktop app and CLI, launched on 2026-05-19 [19].
- The Antigravity app, CLI and IDE extensions went GA in Gemini Enterprise on 2026-10-20 [3].
- Plans: Free; Google AI Pro and Ultra; Business via Google Cloud or Gemini Enterprise [R4].
- **Adoption (GOOGLE-CLAIM):** 1.5M weekly active users on 2026-02-04 [R12]; **2.4M** on 2026-07-22 [21].
- Independent signals [R16]:
  - JetBrains 2026 reportedly puts Antigravity at 15% workplace use (INDEPENDENT, L).
  - Stack Overflow 2026: Google AI is used by 54.5% of LLM users, against 74.6% for Anthropic and 74.3% for OpenAI (INDEPENDENT).

**Consolidation and churn in 2026 (FACT, H unless noted).**
- **Gemini Code Assist** Standard and Enterprise: no new subscriptions after 2026-10-09. The Gemini Enterprise entitlement ends 2027-03-31 [R3][3].
- **Gemini CLI** is being sunset in favour of the Antigravity CLI. Source: Google Developers Blog, 2026-05-19, seen as a search excerpt (M) [18].
- **Jules** wind-down was announced on 2026-10-29 (M) [15][16]:
  - sessions end in mid-November, after which Jules is read-only;
  - secondary reports give 2026-12-31 as the shutdown date;
  - TechRadar prints "11 November 2027", probably an error.
- **Firebase Studio** is being sunset, with Antigravity as the migration path (M) [17]. New workspaces were disabled on 2026-06-22 according to one localised page, and shutdown is 2027-03-22.
- **Project Mariner** shut down on 2026-05-04 [R-ledger].
- HYPOTHESIS (M): retiring four developer products in one year raises switching-risk objections against GitHub Copilot, which has run continuously since 2021.

**Other developer surfaces.**
- **Android Studio** is listed as a Gemini 4 surface [R2].
- **Colab:** current Gemini and agent status not verified (gap).
- **GitHub integration:** Gemini Enterprise has a GitHub connector [R1]. The status of Google's GitHub code-review app after the Code Assist sunset was not verified (gap). Google owns no code host, so it depends on Microsoft-owned GitHub for most enterprise repositories (FACT for ownership; HYPOTHESIS for impact).

**Internal code-generation share (GOOGLE-CLAIM, M) [20][2].**
- Pichai said at Next '26 that **75% of all new code at Google is AI-generated and approved by engineers**, up from about 50% in autumn 2025.
- Earlier figures: >25% (Oct 2024) and >30% (Q1 2025).
- On the Q3 2026 call, Google said teams using Gemini 4 Argon "shipped 35% more code with 30% fewer errors".

---

## 4. Identity, endpoints and devices

**Cloud Identity and Workspace identity.**
- Cloud Identity is a full identity provider. In Microsoft shops, however, Google documents itself as the **service provider**, with Entra as the identity provider [13][14].
- Agent identity on the Google side:
  - Agent Identity was announced at Next '26 [24].
  - The 3LO Agent Identity auth manager for A2A went GA on 2026-11-13 [3].
  - Gemini at Work promised "cryptographically attested" per-agent identities and @agents email accounts [1].
- Microsoft comparator: Entra Agent ID, used by Autopilot (Frontier) and Agent 365 (GA).
- HYPOTHESIS (M): Google's agent identities are scoped to Google Cloud and Workspace. Entra's span the Windows, M365 and Azure estate.

**Chrome Enterprise (FACT, H) [22][23].**
- Gemini in Chrome is GA for Workspace.
- **Auto browse** (agentic browsing with confirmation checkpoints) is "available now for eligible US Workspace users" (2026-04-22).
- Chrome Enterprise Premium sends telemetry on anomalous agent and extension activity to SecOps and other SIEMs.
- A shadow-AI report was "coming soon". **MIP integration for Chrome DLP** was announced without a stated stage.
- HYPOTHESIS (M): Chrome is Google's strongest enterprise endpoint asset because it already runs on Windows fleets. It is the one place where Google AI reaches Microsoft-managed users without displacing Windows. Browser share was not re-verified (gap).

**ChromeOS and Chromebook Plus (INDEPENDENT, M).**
- StatCounter puts Chrome OS at about **1.56%** of worldwide desktop web traffic (Aug 2026) [36].
- Omdia, via a secondary source, reports Chromebook shipments down 8.6% year on year in Q2 2026, to 5.4M units. It forecasts ChromeOS at 5.7% of 2026 PC shipments [37].
- As an enterprise AI distribution channel, this is not comparable to Windows plus Intune.

**Android Enterprise.**
- Google's own announcement says Android XR headsets can be managed by six EMMs, **including Microsoft Intune** [22].
- HYPOTHESIS (M): Android devices in Microsoft shops are commonly Intune-managed. Android therefore gives Google an AI surface (the Gemini app) rather than a management control point.

---

## 5. Data and analytics vs Fabric

**BigQuery (FACT, H) [R5][2].**
- AI functions: the AI.GENERATE family. `CREATE AI INDEX` / `AI.SEARCH` have been in Preview since 11-19.
- The Data Engineering Agent is GA.
- Conversational-analytics agents can be published into Gemini Enterprise.
- **Cross-cloud connections to AWS, Azure and Salesforce Data 360 went GA on 2026-11-25**, with "more feature availability than BigQuery Omni".
- GOOGLE-CLAIM: query speed improved by more than 40% and query processing cost fell by more than 50% year on year.

**Conversational analytics (FACT, M) [30].**
- The Conversational Analytics API is GA for BigQuery and Looker. The release notes date this 2026-06-23; a blog says 2026-07-28.
- It is in preview for AlloyDB, Cloud SQL and Spanner.
- Agent observability went GA on 11-02; BigQuery Graph connections went GA on 09-30.
- Conversational Analytics is available to all Looker platform users.

**Lakehouse and Knowledge Catalog (GOOGLE-CLAIM on capability; statuses mixed) [1][R5].**
- The "Borderless Lakehouse" queries S3 and Azure Data Lake "without egress fees", and reads Salesforce Data 360, SAP and Workday without copying.
- It federates Iceberg across **Databricks Unity, Snowflake Horizon** and AWS Glue.
- Knowledge Catalog reads metric definitions from Databricks, dbt, LookML and SAP.
- These are Google's counterparts to OneLake shortcuts and Iceberg writes.
- Delivered so far: Iceberg/Delta ingestion (Preview), SAP BDC federation (Preview), and Workday as a remote catalog.

**Databases (Azure HorizonDB comparator).**
- **AlloyDB AI** (vector search, AI functions, MCP Toolbox) is settled in [R6].
- **Spanner** was not re-verified this run (gap).

---

## 6. Security and governance vs Entra / Purview / Defender / Sentinel / Security Copilot

**Wiz [R10][2][24].**
- The acquisition closed on 2026-03-11.
- GOOGLE-CLAIM (Q3): more than 95% of Wiz customers are adopting its AI features.
- Wiz is multicloud: AWS, Azure, Google Cloud, OCI and the OpenAI SaaS environment.

**Google Security Operations [24][2].**
- The Triage and Investigation agent processed 5M+ alerts in a year (GOOGLE-CLAIM). A Google blog states it is GA; that blog was seen as a search excerpt (M).
- As of 2026-04-22:
  - the Threat Hunting and Detection Engineering agents were in **Preview**;
  - the Third-Party Context agent was "coming soon to preview".
  Their current status was not re-verified (gap).
- The SecOps remote MCP server is GA.
- Dark-web intelligence in Google Threat Intelligence is in Preview. Google claims 98% accuracy across millions of events a day.

**Security Command Center [R2][24].**
- Runtime discovery of unmanaged agentic workloads was "coming soon in preview" (04-22).
- Agent Platform AI security findings are GA.
- SCC Standard gained data security posture management (DSPM) and compliance at no extra cost.

**Model Armor [R9][24].**
- Priced, and runs inline on Agent Gateway [R9].
- GA with Firebase; Preview with Agent Runtime and LangChain [24].

**Adoption (GOOGLE-CLAIM, 2026-07-22) [21].** "90% of the Fortune 100 are Google Cloud Security users".

**Gaps vs Microsoft (HYPOTHESIS, M).**
- Google has no equivalent of:
  - **Entra ID** at Microsoft's workforce scale;
  - **Intune and Defender for Endpoint** across Windows fleets. Google's endpoint protection is Chrome-centric;
  - **Purview's** estate-wide data classification and DLP across M365, endpoints and clouds.
- Ignite's Defender runtime protection for *local* agents has no Google equivalent on Windows endpoints. The closest is Chrome extension and agent telemetry [22].
- Google's strengths are elsewhere: cloud security (Wiz), the SOC (SecOps and Mandiant), threat intelligence, and agent-runtime protection.
- **Sensitive Data Protection** and **Mandiant** were not re-verified this run (gap).

---

## 7. Business applications vs Dynamics 365 / Power Platform

**No first-party ERP or CRM suite (FACT, H).** Google's comparators are:
- **AppSheet**, a no-code app builder. "Gemini in AppSheet" is included in Workspace Business editions [6].
- **Workspace Studio** and **Workflow Builder** for automation [35][3].
- **Gemini Enterprise for Customer Experience** (formerly Customer Engagement Suite) [25]:
  - CX Agent Studio is billed per session, about $0.40–$0.50 per chat or voice session depending on commitment tier.
  - Voice sessions incur an overage of $0.0025/s after 5 minutes.
  - These prices come from a search excerpt of Google's pricing page (M).
  - GA scope was not confirmed (gap).

**Partner-led strategy (OTHER-CLAIM / GOOGLE-CLAIM, M).**
- **Salesforce:**
  - 2026-04-22: Agentforce Sales agents work inside Gemini Enterprise, and Gemini Enterprise works in Slack [26].
  - 2026-09-15 (Dreamforce): Gemini runs natively in Agentforce; Agentforce Reasoning Engine with Gemini is GA [27].
  - Hyperforce on Google Cloud is reported GA in North America in November 2026 [27].
  - Microsoft announced a deeper Salesforce tie-up at Ignite ("Copilotforce"; sibling `inventory-ai`), so Salesforce is not exclusive to either side (FACT).
- **SAP and Workday** appear as zero-copy data sources [1][R5].
- **ServiceNow** appears as a Workflow Builder connector and a Marketplace agent partner [3][8].

---

## 8. Sovereign

**Google Distributed Cloud [R7][R8].**
- Air-gapped: runs Gemini (GA 2025-08-28) and is IL6-accredited.
- Connected: Gemini in preview since 2025-08.

**Google Cloud Dedicated [R8][28][29].**
- Partner-operated, and designed to run up to 12 months disconnected.
- **S3NS** (Thales/Google, France): SecNumCloud 3.2 qualification reportedly came on 2025-12-17 (INDEPENDENT via Futurum, M).
- Germany: Dedicated is listed as **preview** (search excerpt of a Google page, M).
- **T-Systems:** its sovereign-controls offering is now branded "Germany Data Boundary", and it has offered GDC Hosted (air-gapped) since 2023 (M).

**Google Cloud Data Boundary [R8].** It covers 25+ boundaries with in-region ML processing.

**Workspace sovereign controls [4][5][6].**
- Processing and storage can be locked to the **US and EU**. Germany and India are named as future options.
- Client-side encryption is available.
- Gemini features are excluded from the "Data Region Edition" custom SKU. This is a sovereignty-versus-AI trade-off (FACT, M).

**Comparison (HYPOTHESIS, M).**
- Google is ahead or at parity on disconnected frontier-model deployment (Gemini on GDC). Microsoft's Ignite answer, Foundry Local on Azure Local, focuses on local and open models.
- Google is behind on breadth of *productivity-suite* sovereignty. Microsoft's EU Data Boundary covers M365 Copilot, while Workspace AI is excluded from the data-region custom edition.

---

## 9. Distribution assets: which help enterprise AI sales

| Asset | Scale (label) | Helps Google Cloud's enterprise AI sales? |
|---|---|---|
| Gemini app | 950M MAU (Q2). "One billion users" (Q3; not stated as MAU). GOOGLE-CLAIM [2][21] | **Partly.** It builds employee familiarity and bring-your-own-device pull, and the Gemini app is included in Workspace [6]. Consumer use is not enterprise-governed (HYPOTHESIS, M) |
| Search (AI Mode / AI Overviews) | AI Mode >1B MAU (Q2), GOOGLE-CLAIM [21]. AI Overviews user count not found | **Indirect.** Grounding with Google Search is a paid Agent Platform feature [R2]. Search reach does not translate into seat sales (HYPOTHESIS, M) |
| Chrome | Share not re-verified (gap) | **Yes, the most direct.** Gemini in Chrome and auto browse put Google AI on Windows desktops under Chrome Enterprise policy [22][23] (HYPOTHESIS, M) |
| Android | Not quantified this run | **Limited.** It provides an AI surface (the Gemini app), but management often runs through Intune [22] (HYPOTHESIS, M) |
| ChromeOS | About 1.5% of desktop traffic; about 5.7% of 2026 PC shipments [36][37] | **Small.** Mostly education and frontline workers (HYPOTHESIS, M) |
| YouTube | 150M+ Music/Premium subscribers, GOOGLE-CLAIM [2] | **Irrelevant** to Cloud's commercial execution, beyond brand and model data (HYPOTHESIS, M) |
| Workspace installed base | 13M+ customers; 3B+ users, GOOGLE-CLAIM [5] | **Yes.** It is the main enterprise channel for Gemini, but strongest in SMB, education and digital natives (HYPOTHESIS, M) |

---

## Main gaps for Google vs Microsoft (evidence-labelled)

1. **Identity control point.** In most large enterprises Google is a federated service provider to Entra [13][14]. Agent identity is GA only in narrow forms, such as 3LO for A2A [3]. FACT/HYPOTHESIS, M.
2. **Endpoint control point.** Google has no Windows or Intune equivalent. ChromeOS is about 1.5–6% depending on the metric [36][37]. INDEPENDENT, M.
3. **Developer-tool continuity and distribution.** Google retired four developer products in 2026 [R3][15][17][18]. GitHub and VS Code are Microsoft-owned. Antigravity has 2.4M weekly active users [21]. FACT/GOOGLE-CLAIM, H/M.
4. **Microsoft 365 surface.** No Google add-in for Outlook, Office or Teams was found. The M365 data store went GA only on 2026-11-19 [3]. FACT, M.
5. **Connector breadth.** Google advertises "over 100" integrations [33], against Microsoft IQ's 350+. FACT on the claims, M.
6. **Estate-wide compliance.** Google has no Purview equivalent. MIP integration in Chrome DLP and MIP-label preservation in migration are announced but not shipped [12][22]. FACT for status, M.
7. **Business apps.** No Dynamics or Power Platform; Google relies on partners [26][27]. FACT, H.
8. **Unstaged flagship.** The Gemini agent has no published GA or preview stage, editions or price. "Coworker agents" are announced only [1][3]. FACT for absence, M.
9. **Brand and packaging churn.** Google has two overlapping AI packages: Workspace with Gemini, and Gemini Enterprise. Product renames in sequence [3][R1]:
   - Agentspace → Gemini Enterprise → "Gemini for business";
   - NotebookLM Enterprise → Gemini Notebook for business;
   - Agent Designer → Workflow Builder.

   HYPOTHESIS, M: this raises procurement friction.
10. **Adoption opacity.** "100M seats across all AI services" and "~90% of Fortune 100 use" are not paid-seat counts [2]. Microsoft is equally opaque. FACT, H.

## Research gaps (not verified)

- **Workspace:** per-feature GA status for Gmail (AI Inbox), Docs, Sheets and Slides deck generation; the Workspace Intelligence GA date; Workspace Enterprise edition prices.
- **Gemini Enterprise:** the Gemini agent's GA date and editions; any Outlook, Teams or Office add-in; the Frontline price.
- **Security:** status of the SecOps Threat Hunting, Detection Engineering and Third-Party Context agents after April 2026; 2026 changes to Sensitive Data Protection and Mandiant; GA of SCC agent discovery.
- **Developer tools:** Colab; Gemini features in Android Studio; Google's GitHub code-review app after the Code Assist sunset; the final Gemini CLI shutdown date.
- **Data:** Spanner AI features; status of the BigQuery Data Science Agent.
- **Business apps:** GA scope of CX Agent Studio (its pricing came from a search excerpt); AppSheet changes in 2026.
- **Distribution:** Chrome browser share; Android enterprise device counts; AI Overviews user count.
- **Sovereign:** S3NS qualification date (secondary source only); GA of Google Cloud Dedicated in Germany; status of the T-Systems tiers.
- The October 2026 Workspace migration post was seen only as a search excerpt.

---

## Sources

New (fetched or seen 2026-12-05):
1. Google Cloud blog (T. Kurian), "Welcome to Gemini at Work 2026: Introducing the Gemini agent". https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026 — 2026-10-08
2. Alphabet, "2026 Q3 Earnings Call transcript". https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf — 2026-10-28
3. Google Cloud docs, "Gemini Enterprise release notes" (and RSS feed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes ; https://docs.cloud.google.com/feeds/gemini-enterprise-release-notes.xml — accessed 2026-12-05
4. Google Workspace blog (Y. Kwon Kim), "Introducing Workspace Intelligence". https://workspace.google.com/blog/product-announcements/introducing-workspace-intelligence — 2026-04-22
5. Google Workspace blog (Y. Kwon Kim), "10 more announcements for Workspace at Next 2026". https://workspace.google.com/blog/product-announcements/10-more-announcements-workspace-at-next-2026 — 2026-04-22
6. Google Workspace Knowledge Center, "AI features and pricing updates for Google Workspace Business editions". https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions — last updated 2026-12-03
7. Google Workspace Updates blog (weekly recap 2026-12-04; Meet Gemini 4 Live Translate 2026-12-03). https://workspaceupdates.googleblog.com/ — accessed 2026-12-05
8. Google Cloud blog (M. Gholami), "Gemini Enterprise for the agentic task force…". https://cloud.google.com/blog/products/ai-machine-learning/whats-new-in-gemini-enterprise — 2026-04-22
9. Google Workspace Updates, "Introducing data import: easier, faster and higher-fidelity migration to Google Workspace at no additional tool cost". https://workspaceupdates.googleblog.com/2026/04/introducing-data-import-easier-faster-and-higher-fidelity-migration-to-Google-Workspace-at-no-additional-tool-cost.html — 2026-04 (search excerpt)
10. Google Workspace Updates, "Introducing data import for Microsoft OneDrive…". https://workspaceupdates.googleblog.com/2026/08/introducing-data-import-for-microsoft-OneDrive-An-easier-faster-and-higher-fidelity-migration-to-Google-Workspace.html — 2026-08-25 (search excerpt)
11. Google Workspace Updates, "Seamlessly import your team and data from Microsoft to Google Workspace during setup". https://workspaceupdates.googleblog.com/2026/09/seamlessly-import-your-team-and-data-from-Microsoft-to-Google-Workspace-during-setup.html — 2026-09 (search excerpt)
12. Google Workspace blog, "Experience easier migration and collaboration between Google Workspace and Microsoft 365". https://workspace.google.com/blog/product-announcements/experience-easier-migration-and-collaboration-between-google-workspace-and-microsoft-365 — c. 2026-10 (search excerpt; M)
13. Google Cloud Architecture Center, "Federating Google Cloud with Microsoft Entra ID". https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory — accessed 2026-12-05
14. Google Cloud IAM docs, "Configure Workforce Identity Federation with Microsoft Entra ID". https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id — accessed 2026-12-05
15. TechRadar (C. Hale), "Google kills off Jules, its AI coding agent…". https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to — 2026-11-02
16. ProPakistani, "Google is shutting down its AI coding tool". https://propakistani.pk/2026/11/02/google-is-shutting-down-its-ai-coding-tool/ — 2026-11-02 (search excerpt)
17. Firebase docs, "Firebase Studio sunset and project migration". https://firebase.google.com/docs/studio/migrating-project — accessed 2026-12-05 (search excerpt)
18. Google Developers Blog, "An important update: transitioning Gemini CLI to Antigravity CLI". https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ — 2026-05-19 (search excerpt)
19. TechCrunch, "Google launches Antigravity 2.0 with an updated desktop app and CLI tool". https://techcrunch.com/2026/05/19/google-launches-antigravity-2-0-with-an-updated-desktop-app-and-cli-tool/ — 2026-05-19 (search result)
20. Semafor, "Google CEO says 75% of company's new code is AI-generated". https://www.semafor.com/article/04/24/2026/google-ceo-says-75-of-companys-new-code-is-ai-generated — 2026-04-24 (search excerpt)
21. Google blog, "Q2 2026 earnings call: Remarks from our CEO". https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/ — 2026-07-22
22. Google Cloud blog (D. Still, M. Berschadski), "New ways to navigate the AI era with Google's enterprise platforms and devices". https://cloud.google.com/blog/products/chrome-enterprise/new-ways-to-navigate-the-ai-era-with-googles-enterprise-platforms-and-devices — 2026-04-22
23. Google Workspace Updates, "Use Gemini in Chrome, your AI browsing assistant". https://workspaceupdates.googleblog.com/2025/10/use-gemini-in-chrome-ai-browsing-assistant.html — 2025-10-03 (search excerpt)
24. Google Cloud blog (F. deSouza), "Next '26: Redefining security for the AI era with Google Cloud and Wiz". https://cloud.google.com/blog/products/identity-security/next26-redefining-security-for-the-ai-era-with-google-cloud-and-wiz — 2026-04-22
25. Google Cloud, "CX Agent Studio pricing". https://cloud.google.com/products/gemini-enterprise-for-customer-experience/cx-agent-studio/pricing — accessed 2026-12-05 (search excerpt; page JS-rendered)
26. Salesforce press release, "Salesforce and Google Cloud launch new integrations…". https://www.salesforce.com/in/news/press-releases/2026/04/22/salesforce-google-cloud-launch-new-integrations-deep-context/ — 2026-04-22 (search excerpt)
27. Salesforce news, "Salesforce and Google Cloud unify infrastructure and agents". https://www.salesforce.com/ca/news/stories/salesforce-google-cloud-unify-infrastructure-and-agents/ — 2026-09-15 (search excerpt)
28. Futurum Group, "S3NS & Sovereignty: Can Thales-Google Venture Make AI Sovereignty Work at Scale?". https://futurumgroup.com/insights/s3ns-sovereignty-can-thales-google-venture-make-ai-sovereignty-work-at-scale/ — 2026 (search excerpt)
29. Google Cloud, "Google Cloud Dedicated" and "T-Systems Sovereign Cloud". https://cloud.google.com/products/dedicated ; https://cloud.google.com/t-systems-sovereign-cloud — accessed 2026-12-05 (search excerpts)
30. Google Cloud blog, "Looker Conversational Analytics now GA"; "Conversational Analytics API release notes". https://cloud.google.com/blog/products/business-intelligence/looker-conversational-analytics-now-ga ; https://docs.cloud.google.com/gemini/data-agents/conversational-analytics-api/release-notes — accessed 2026-12-05 (search excerpts)
31. Axios, "Google-backed agentic A2A protocol gets a new home". https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards — 2026-08-17 (search excerpt)
32. Linux Foundation, "A2A Protocol Surpasses 150 Organizations…". https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year — 2026-04-09
33. Google Cloud, "Gemini Enterprise" product page (Business from $21; Standard/Plus from $30; "over 100" integrations). https://cloud.google.com/gemini-enterprise — accessed 2026-12-05 (search excerpts)
34. TechCrunch, "Google ramps up its AI-in-the-workplace ambitions with Gemini Enterprise". https://techcrunch.com/2025/10/09/google-ramps-up-its-ai-in-the-workplace-ambitions-with-gemini-enterprise — 2025-10-09
35. Google Workspace Updates, "Workspace Studio"; Workspace Studio page. https://workspaceupdates.googleblog.com/2025/12/workspace-studio.html ; https://workspace.google.com/studio/ — 2025-12 / accessed 2026-12-05 (search excerpts)
36. StatCounter, "Desktop Operating System Market Share Worldwide". https://gs.statcounter.com/os-market-share/desktop/worldwide — accessed 2026-12-05 (search excerpt)
37. Databoks (citing Omdia), "Global Chromebook shipments decreased in Q2 2026". https://databoks.katadata.co.id/en/technology-telecommunications/statistics/6a7bc2bb77723/global-chromebook-shipments-decreased-in-q2-2026-lenovo-maintains-lead — 2026 (search excerpt)
38. FoneArena, "Google introduces Gemini agent as a universal AI agent for enterprise work". https://www.fonearena.com/blog/494521/google-gemini-universal-ai-agent-enterprise-work.html — 2026-10-08

Reused from the re:Invent study (verified 2026-12-05; cite these URLs):
- R1. Google Cloud docs, "Gemini Enterprise editions". https://docs.cloud.google.com/gemini/enterprise/docs/editions
- R2. Google Cloud docs, "Gemini Enterprise Agent Platform release notes". https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
- R3. Google Cloud docs, "Gemini Code Assist sunset". https://docs.cloud.google.com/gemini/docs/codeassist/sunset
- R4. Google, "Google Antigravity — Pricing". https://antigravity.google/pricing
- R5. Google Cloud docs, "BigQuery release notes". https://docs.cloud.google.com/bigquery/docs/release-notes
- R6. Google Cloud docs, "AlloyDB for PostgreSQL release notes". https://docs.cloud.google.com/alloydb/docs/release-notes
- R7. Google Cloud blog, "Gemini is now available anywhere" (GDC), 2025-08-28: https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere ; Google Distributed Cloud: https://cloud.google.com/distributed-cloud
- R8. Google Cloud, "Sovereign cloud". https://cloud.google.com/sovereign-cloud
- R9. Google Cloud, "Model Armor". https://cloud.google.com/security/products/model-armor
- R10. Google Cloud blog, "Google completes acquisition of Wiz". https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz — 2026-03-11
- R11. Google Cloud blog, "Announcing official MCP support for Google services". https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services — 2025-12-10; https://docs.cloud.google.com/mcp/release-notes
- R12. Google blog, "Q4 earnings call: Remarks from our CEO". https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/ — 2026-02-04
- R13. Alphabet, "2026 Q1 Earnings Call transcript". https://s206.q4cdn.com/479360582/files/doc_events/2026/Apr/29/2026_Q1_Earnings_Transcript.pdf — 2026-04-29
- R14. Google blog, "Q3 earnings call: Remarks from our CEO". https://blog.google/inside-google/message-ceo/alphabet-earnings-q3-2025/ — 2025-10-29
- R16. Developer surveys as compiled in `reinvent-2026/research/independent.md`:
  - Agentic Weekly on Stack Overflow 2026, 2026-11-09: https://www.agenticweeklyhq.com/posts/stack-overflow-2026-survey-ai-coding-agents-what-developers-use
  - Gigazine on JetBrains 2026, 2026-08-24: https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
- R18. Linux Foundation, "Linux Foundation announces the formation of the Agentic AI Foundation". https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation — 2025-12-09 (not re-fetched; M)
- R-ledger. `reinvent-2026/research/ledger-google.md`:
  - PD-G-010 (A2A): Credal, "What happened to A2A Protocol?", https://credal.ai/blog/what-happened-to-a2a-protocol
  - PD-G-013 (Project Mariner shutdown): Gigazine, https://gigazine.net/gsc_news/en/20260507-google-shuts-down-project-mariner
