# Microsoft Ignite 2026: infrastructure, data, security and sovereign announcements (non-model layers)

Agent: `inventory-infra` · As of 2026-12-05 · Window: about 3 Nov to 5 Dec 2026 (Ignite ran 17–20 Nov 2026) · Companion data: `inventory-infra.json` (68 announcement records `IG-INF-001…068`, 36 facts, 20 gaps).

**Scope.** This inventory covers the layers below the model and app layer:
- silicon and compute
- Kubernetes and agent infrastructure
- databases, Fabric and OneLake
- storage and networking
- security, identity and governance
- sovereign and hybrid
- regions and capacity
- operations

Models, Foundry, Microsoft 365 Copilot, Copilot Studio, GitHub Copilot and Windows AI belong to the sibling `inventory-ai` agent. They appear here only where an infrastructure, data or security item depends on them.

**Pre-window items.** A few items predate the window but were restated at Ignite or condition how Ignite should be read. They are kept as **status checks** and flagged `where: "pre-ignite"`:
- Maia 300 (12 Oct)
- the sovereignty package (20 Oct)
- the re-scoped Microsoft 365 Copilot in-country processing (3 Apr)
- ND MI455X v7 (20 Jul)
- Security Copilot in E5

**Labels.** Labels follow `SCHEMA.md`. Every performance, adoption or scale figure from Microsoft is **MSFT-CLAIM** unless stated otherwise.

**Method and limits.** Primary sources:
- the Ignite 2026 Book of News [1]
- the Azure, Security and database hero blogs [2][3][4][5][6]
- Microsoft's pre-Ignite Maia and sovereignty posts [9][14]
- Azure Updates notices (via the mc.merill.net mirror) [24][27][28]

These were cross-checked against InfoQ [8], an independent consultant's full roundup [7], The Register [10][19] and NVIDIA [12]. Several pages returned HTTP 403 and were not bypassed:
- Fabric hero blog
- SecurityWeek
- Petri
- HPCwire
- Redmond Magazine

No English keynote transcript was retrieved. Stage numbers come from a Microsoft Korea recap [20] and are rated confidence M. Google equivalents come from the sibling re:Invent study's verified `google-portfolio` research or are marked "not re-verified". The Google agent owns those.

---

## 0. Bottom line

**The ten most material items for AI competitiveness:**

1. **Maia 300 and multi-gigawatt Maia from 2027** (IG-INF-002, pre-Ignite, restated on stage).
   - Microsoft now says Maia will become "the primary inference system for Microsoft products and services" [9].
   - Claimed: 40% more tokens per MW than unnamed "leading GPU-based systems", and 7x Maia 200 rack throughput (MSFT-CLAIM) [9].
   - Maia 200 is in internal production. Neither chip is sold as customer capacity [9][47].
2. **Microsoft Perception GA plus ISOC in Defender** (IG-INF-042/043).
   - A GA agentic SOC with six GA agents.
   - Sentinel SIEM capability is bundled into E5/E7 and Defender Suite [5][1].
3. **Azure HorizonDB GA** (IG-INF-019). Microsoft's own cloud-native PostgreSQL engine and its answer to AlloyDB/Aurora, one year after preview. One named production customer (LSEG) [6].
4. **Azure Cobalt 200 GA** (IG-INF-001). 132-core Arm Neoverse V3 on 3nm, "up to 50%" faster than Cobalt 100 (MSFT-CLAIM), in 14 regions [4].
5. **Azure AI Gateway GA as a standalone service** (IG-INF-039). Model- and MCP-agnostic AI traffic control in 17 regions, free until 1 Jan 2027 [24][26].
6. **Defender runtime protection for local AI agents, GA** (IG-INF-044). Covers Claude Code, Copilot CLI, Claude Desktop, Ollama and ChatGPT desktop [1].
7. **Entra Agent ID and Agent 365 discovery for third-party and multicloud agents** (IG-INF-047/048). 60 local agent types, including agents on AWS and Google Cloud [5].
8. **Foundry-to-AKS path plus Agent Sandbox, Agent Grid and Flex nodes, all in preview** (IG-INF-009..013). Microsoft's open-model and agent runtime on Kubernetes [1][3].
9. **Azure Databricks native storage in OneLake, plus OneLake Iceberg writes** (IG-INF-028/029). Makes OneLake the default lake on Azure [7].
10. **Sovereign Private Cloud: Foundry Local on Azure Local and GitHub Enterprise Local GA** (IG-INF-056/057). Disconnected AI and developer stack on customer hardware [14][8].

**What Microsoft got right**, recorded as carefully as the gaps:
- **Shipping discipline in data and security.** HorizonDB, Cobalt 200, Perception, ISOC core, Fabric apps, Database Hub and AI Gateway all moved from preview to GA on stage.
- **Breadth of agent governance.** Endpoint, identity, network, data and SOC are each covered, a span no other vendor can match because Microsoft owns Windows, Entra, Intune and Defender.
- **A credible two-track inference strategy.** Maia handles first-party cost; NVIDIA covers customers, with Vera Rubin running in Azure and MLPerf results reported by NVIDIA [12].
- **Openness concessions.** Iceberg writes, Databricks on OneLake, Fabric IQ exposed to ChatGPT and Claude, and LiteLLM support in Agent 365.

**Weaknesses and open questions:**
- **No capacity numbers at Ignite.** There were no gigawatt, GPU or token figures, and no Fairwater news. Three weeks earlier Microsoft had said demand exceeded supply and some third-party GPU deliveries had slipped to H2 FY27 [22].
- **Many agent-infrastructure items are previews,** while Google's equivalents went GA months earlier: Agent Gateway (Jun 2026) and sandboxes (Sep 2026) [49].
- **Sovereign AI processing promise was narrowed.** Japan slipped from end-2025 to 2028, and eight countries' in-country commitments were folded into an EU-regional approach or dropped [15].
- **Reliability.** Ignite opened in the shadow of a roughly 24-hour global Microsoft 365 outage on 12–13 Nov, traced to a latent networking-gateway bug [38][19].

## 1. Event frame and headline numbers

**Event.** Ignite ran 17–20 Nov 2026 in San Francisco and online. The Book of News is dated 17 Nov [1]. Satya Nadella gave the opening keynote. He opened by acknowledging the previous week's Microsoft 365 outage, calling it "a reminder of how critical digital infrastructure is as the dial tone for the world" [19].

**Bylines** (Microsoft titles as published):
- Arun Ulag, EVP Microsoft Azure: Azure hero blog [2]
- Jeremy Winter: AI infrastructure and Azure Catalyst [3]
- Rani Borkar and Arun Kishan: Cobalt 200 [4]
- Aleš Holeček: Security [5]
- Shireesh Thota: Databases [6]

No standalone Russinovich or Guthrie infrastructure keynote content was retrieved. A Russinovich session is referenced in [2].

| Headline number | Value | Label | Source |
|---|---|---|---|
| Capacity added | "More capacity in the last 18 months than in Azure's first decade" (no figure) | MSFT-CLAIM | [2] |
| Footprint | >500 datacenters, 80 Azure regions | MSFT-CLAIM (M) | [20] |
| Datacenters added in Q1 FY27 | 24, across five continents; GB300 dock-to-live time down ~20% QoQ | MSFT-CLAIM (M) | [22] |
| Azure revenue, Q1 FY27 | $33,165M, +48% (first dollar disclosure) | FACT | [21] |
| PP&E additions, Q1 FY27 | $39,367M vs $19,394M a year earlier; ~$45.2B including finance leases (secondary) | FACT / M | [21][23] |
| Q2 FY27 guidance | Azure +49–50% cc; capex >$50B | MSFT-CLAIM (M) | [23] |
| Security telemetry | ~165 trillion signals/day; sensors for 1.6M customers | MSFT-CLAIM | [5][20] |
| Fabric | >40,000 paid customers, +60% YoY (FY26 Q4); no updated number at Ignite | MSFT-CLAIM | [40] |
| Microsoft IQ | ~60,000 customers; 350+ connectors | MSFT-CLAIM | [2] |
| Agent 365 | >50 million agents managed | MSFT-CLAIM (M) | [20] |
| Rayfin / Fabric apps | >100,000 apps in five months of preview | MSFT-CLAIM | [6] |
| Azure Catalyst | 1.4M applications modernised | MSFT-CLAIM | [3] |

No token-throughput, GPU-count or gigawatt figure was found for Ignite 2026 (see Gaps).

## 2. Silicon and compute

**Azure Cobalt 200 GA, 17 Nov (IG-INF-001; INCREMENTAL; high).**

| Item | Detail [4] |
|---|---|
| Chip | 132 Arm Neoverse V3 cores, TSMC 3nm, 192 MB system-level cache, 12-channel DDR5 with memory encryption on by default |
| Clock modes | 3.2 GHz deterministic; up to 3.6 GHz opportunistic |
| Families | Dpsv7, Dplsv7, Epsv7, plus new Mpsv4 (high memory) and Lpsv5 (up to 23 TB local NVMe) |
| Regions now (14) | Australia East, Canada Central, Central US, East US, East US 2, Indonesia Central, Italy North, Korea Central, South Central US, Spain Central, Sweden Central, UK South, West US 2, West US 3 |
| Region target | 23 by end of 2026 per the launch blog; the Book of News says 24 [1] |

Claims (all MSFT-CLAIM) versus Cobalt 100 [4]:
- Up to 50% faster overall.
- Database workloads up to 1.9x.
- Agent tool execution up to 1.5x.
- Azure Boost: +15% network bandwidth and +20% remote-storage IOPS.

Customer evidence [4]:
- Amadeus reports more than 30% higher flight-search throughput.
- OpenAI, Databricks, Snowflake, InMobi and Xbox are quoted mostly without numbers.

Gaps: no independent benchmark and no published prices in the announcement.

Nearest Google equivalent: Axion C4A/N4A (not re-verified here).

**Maia 200 in production; Maia 300 for 2027 (IG-INF-002/003; high).** Scott Guthrie, 12 Oct [9]:
- **Maia 200 deployment.** Maia 200 serves Microsoft Copilot in the US, Europe and Australia, with GitHub Copilot and Foundry to follow "by end of year".
- **Maia 200 efficiency.** Up to 1.7x tokens per watt versus "leading GPU infrastructure" for built-in AI features (MSFT-CLAIM).
- **Maia 300 chip.** TSMC N2P, 8× HBM4, 18.0 TB/s peak, 950 W.
- **Maia 300 rack.** 96 accelerators at 167 kW, with 27.6 TB HBM.
- **Maia 300 claims.** Up to 7x Maia 200 rack throughput and 40% more tokens per MW than "leading GPU-based systems" (MSFT-CLAIM). Production deployments start in 2027, scaling to multiple gigawatts.
- **On stage at Ignite.** Maia 300 was presented as "40% more AI compute per unit of power" [20].
- **Independent view.** The Register notes the unnamed baseline, the use of a peak bandwidth figure, and the contrast with Microsoft's 2024 criticism of Google's vertical integration [10]. Jon Peddie Research restates the claims without measuring them [46].
- **Foundry access.** A French consultancy report (low confidence) says direct Maia access for customer workloads via Foundry is not GA, and could slip to 2027 [47]. Delivery against the end-2026 date is **unverified**.

Nearest Google equivalent: TPU 8i/8i Max (announced) and Ironwood (GA since 2025-11-06; sibling study [56]). Unlike TPU, Maia is not sold as customer capacity.

**NVIDIA Vera Rubin NVL72: expanded preview, 19 Nov (IG-INF-004; high).**
- **What NVIDIA announced.** Azure is "expanding access" to VMs on Vera Rubin NVL72 systems "running in Azure data centers" [12].
- **What is missing.** No SKU, regions, price or GA date [13].
- **Microsoft's earlier claims.** First cloud to validate Vera Rubin NVL72, and Fairwater sites in Wisconsin and Atlanta designed to take it [45].
- **MLPerf results** (OTHER-CLAIM via NVIDIA; MLCommons pages not checked) [12]:
  - Azure ran 10,240 GB200 GPUs in MLPerf Training v6.1, the largest scale in the round.
  - Azure GB300 NVL72 led cloud submissions in MLPerf Inference v6.1 on DeepSeek-R1 interactive throughput by more than 10%.
- **Google comparison.** Google's A5X Vera Rubin has been in private preview since 2026-10-21, with GA planned for November [48].

**Confidential AI at rack scale (IG-INF-005; preview; medium).**
- Multi-GPU confidential computing on VR72 [1].
- A technology preview of Confidential Bare Metal on Vera Rubin [12].

Related confidential items (IG-INF-006) [1][8]:
- Confidential Enclaves with AKS Kata CoCo (preview).
- Confidential Clean Room (preview).
- Confidential VM node pools on Azure Container Linux (GA).
- AMD v6 confidential compute for PostgreSQL (GA).

**AMD MI455X: status check (IG-INF-007; ANNOUNCED-UNDATED).** ND MI455X v7 on AMD Helios was announced 20 Jul [31]. Ignite brought booth and session promotion only [32]. There is still no GA date, region list or price.

**Windows Server 2028 preview (IG-INF-008; medium).**
- Adds inference as a new pillar: on-premises "token factories", per an MVP quoted in [8].
- Supports AMD MI350P and NVIDIA GB300 Grace Blackwell Ultra Desktop Superchip hardware.
- Adds post-quantum cryptography and NVMe-oF.
- Hybrid-intelligence features are in early access for a limited number of customers [1][3].

**Fairwater.** No new Fairwater site, status or capacity figure was announced at Ignite 2026 in any source consulted. History:
- Atlanta began operation in October 2025 and was linked with Wisconsin as an "AI superfactory" [43].
- Wisconsin was reported live ahead of schedule in April 2026 [44].
- August 2026 engineering post [11]: Multipath Reliable Connection for training across more than 100,000 GPUs, 800 VDC power, and Mt. Diablo disaggregated rack power (MSFT-CLAIM).

## 3. Kubernetes and agent infrastructure

Jeremy Winter's post and the Book of News describe an "infrastructure foundation for production AI applications and agents" [3][1]. Status is preview unless noted.

- **Foundry-to-AKS (IG-INF-009, high).**
  - Deploy open-weight models and agents from Foundry onto customer AKS clusters.
  - Customers choose GPUs and regions by cost, latency and residency.
  - Supports vLLM and Ray.
  - Rockwell Automation is cited in production on Azure AI [3].
  - Google analogue: Model Garden to GKE (not re-verified).
- **Agent Sandbox for AKS (IG-INF-010).**
  - VM-level isolation per session, pre-warmed pools and a serverless option.
  - Microsoft claims a 1-second agent-runtime start [20].
  - Google's managed sandboxes have been GA since 2026-09-09 [49].
- **Agent Grid (IG-INF-011).**
  - Identity-based, encrypted, default-deny connectivity between agents, models and tools.
  - Google's Agent Gateway went GA on 2026-06-18. Its cross-cloud variant, in private preview since 2026-11-11, already claims to govern agents on AKS [49].
- **Flex nodes (IG-INF-012).** Extend AKS clusters to customer servers outside Azure.
- **AKS AI Manager (IG-INF-013, status not stated).** Places deployments "where GPU capacity exists", which tacitly acknowledges GPU scarcity [3].
- **Managed GPU node pools (IG-INF-014).**
  - Already GA before Ignite, per AKS newsletters [30].
  - Ignite added GB200/GB300 support, GPU metrics in Azure Monitor (GA) and mixed MIG (preview) [8].
- **Context caching for long-running agents (IG-INF-015, status not stated).** Cached context stays durable inside the customer's tenant [3].
- **Edge (IG-INF-016)** [12][8]:
  - Azure Local on arm64 / Jetson Thor (public preview).
  - RTX PRO 6000 Blackwell support on Azure Local.
  - Nemotron 3.5 in Foundry Local.
- **Operations tooling.**
  - Windows Admin Center vMode GA: 1,000 hosts and 25,000 VMs, at no cost (IG-INF-017) [8].
  - Chaos Studio Workspaces GA (IG-INF-018) [1].

## 4. Databases

Shireesh Thota's post [6] and the Book of News [1] are the primary sources. James Serra's roundup [7] gives the most precise GA/preview split.

- **Azure HorizonDB GA (IG-INF-019, high, NET-NEW engine).**
  - PostgreSQL-compatible, with built-in vector indexing and multi-zone replication.
  - Security: Entra ID, private endpoints, and service- or customer-managed keys.
  - Serra notes that customer-managed keys remain preview and cannot yet be combined with geo-backup [7]. This conflicts with the Book of News.
  - Claims: "millisecond latency" and "8x faster" on stage, baseline not stated (MSFT-CLAIM) [2][20].
  - LSEG runs its API services and MCP layer on HorizonDB [6].
  - Google analogue: AlloyDB AI, GA 2026-10-28 [50].
- **HorizonDB AI features, preview (IG-INF-020).** Model management, AI Functions and Pipelines, Apache AGE graph, and mirroring to Fabric. The PostgreSQL database agent is in limited preview [1][7].
- **Fabric HorizonDB, public preview (IG-INF-021).**
  - Serverless PostgreSQL inside Fabric: provisions in seconds, pauses after 5 idle minutes.
  - Translytical queries, reverse ETL, and a backend for Fabric apps.
  - Claim: analytical queries "an order of magnitude faster" than native PostgreSQL (MSFT-CLAIM) [6][7].
- **Database Hub in Fabric GA (IG-INF-022).** One control plane across Azure, on-premises and Fabric databases. Database agents and Copilot in Database Hub are in preview [1][6].
- **Cosmos DB (IG-INF-023).**
  - GA: semantic reranker, vault-based immutable backup, Rust SDK.
  - Preview: automatic embeddings, AI data modeler.
  - Agent Memory Toolkit (status not stated).
  - LSEG moved Oracle databases of record to Cosmos DB [6].
- **DocumentDB (IG-INF-024).** Arc-enabled and Azure Local deployments in preview, for sovereign and hybrid use [1][6].
- **Managed Redis 8 (IG-INF-025).** Preview per the Book of News, "now available" per the database blog. Claim: "double the throughput" (MSFT-CLAIM).
- **Azure SQL (IG-INF-026).**
  - A free local SQL Database container with vector support and AI_GENERATE_EMBEDDINGS (public preview).
  - Managed Instance zone redundancy and multi-database MI link (GA).
  - Hyperscale cross-database queries (limited preview).
  - The only SQL Server items found: SQL Server 2025 on Ubuntu 26.04 (preview) and SSMS 22.12.1 [7].
- **PostgreSQL and migration (IG-INF-027).**
  - Cobalt 200 and AMD v6 confidential compute for Azure Database for PostgreSQL (GA).
  - Oracle-to-PostgreSQL migration in DMS with AI-assisted application conversion via GitHub Copilot (preview).
  - A DMS path to HorizonDB (preview) [1][6].

## 5. Microsoft Fabric and OneLake

The Fabric hero blog returned 403. Sources are the Book of News [1], Ulag [2] and Serra [7].

- **Azure Databricks native storage in OneLake (IG-INF-028, high).** GA in Fabric and preview in Azure Databricks. It reduces the risk of Databricks bypassing Fabric on Azure [7].
- **OneLake Iceberg writes and credential vending GA (IG-INF-029).** The table-metadata API is in preview [7].
- **Salesforce Data 360 zero-copy (IG-INF-030).** Querying OneLake from Salesforce is GA; sharing Salesforce data into OneLake is in preview [7]. Google has a GA BigQuery equivalent (2026-11-25) [51].
- **Semantic views in OneLake on Apache Ossie (IG-INF-031, public preview)** [7].
- **Fabric IQ (IG-INF-032).**
  - Preview: AI-assisted ontology creation, Fabric IQ in Excel, ChatGPT and Claude, and catalog discovery in Foundry.
  - Fabric IQ in Copilot Chat is GA, but rollout is pending.
  - No new SKU for Microsoft IQ [1][7].
- **Fabric apps / Rayfin GA (IG-INF-033).**
  - More than 100,000 apps built in preview (MSFT-CLAIM).
  - Thomson Reuters runs its Monthly Business Review as a Fabric app [6].
- **Commercial (IG-INF-034).**
  - Copilot Credits become a Fabric billing option.
  - Warehouse on-demand billing (preview) and an "AI Flex Plan".
  - Rates were not published [2][7].
- **Governance consolidation (IG-INF-035, REBRAND-REPACKAGE).** Purview data-governance products retire on 12 Nov 2027 in favour of OneLake catalog governance. No automatic migration path was announced [7].
- **Engineering and Real-Time Intelligence updates (IG-INF-036).**
  - Project Osmos data-engineering agent (preview).
  - Business events across Eventstream and Activator (GA).
  - Dataflow Gen2 destinations for BigQuery and S3 (preview).
  - No headline Real-Time Intelligence launch was found [7].

## 6. Storage and networking

- **Blob Storage Turbo tier, public preview (IG-INF-037, medium).**
  - An SSD-backed access tier inside standard LRS accounts, for AI training, inference and analytics.
  - Available in selected regions, subject to capacity [28][29].
  - Google analogue: Rapid Storage (not re-verified).
  - Session-based authentication for Blob and ADLS is also in preview (IG-INF-038) [7].
  - No Ignite 2026 Managed Lustre or ANF item was verified.
- **Azure AI Gateway GA, 17 Nov (IG-INF-039, high, REBRAND-REPACKAGE).**
  - Spun out of API Management as a standalone service, in 17 regions; the preview ran in only East US 2 and Sweden Central.
  - Private Link and VNet integration remain preview [24][25].
  - Billing starts 1 Jan 2027, with 10,000 free requests per gateway per month. A secondary Japanese source cites $500 per gateway per month beyond that and notes Microsoft's pages disagree on whether the free tier is per gateway or per subscription (low confidence) [26].
  - Agent 365 integration with API Management and AI Gateway is GA. MCP governance via the gateway and LiteLLM is in preview (IG-INF-040) [27][1].
- **Entra Global Secure Access (IG-INF-041).** Agentic traffic acquisition is GA. The MCP Firewall and controls for unsanctioned agents are in preview [1][8].
- **AI WAN.** No Ignite 2026 announcement was found.

## 7. Security, identity and governance for AI

The security hero post by Aleš Holeček [5] and the Book of News [1] are primary.

- **Microsoft Perception GA (IG-INF-042, high, NET-NEW).** Successor to "Project Perception" (July 2026) [33].
  - GA agents: Alert Triage, Attack Investigation, Detection Authoring, Threat Intelligence, Recon and Posture Prioritization.
  - Preview: Risk Reduction Agent (public), Web App Pen Test Agent, and SIEM/SOAR/ITSM and AWS/Okta/Salesforce integrations.
  - AI Readiness Initiatives arrive in preview in January 2027 [5][1].
  - Claims: the Triage Agent covers about 80% of alerts in a typical Defender queue (MSFT-CLAIM) [1]. On stage, the cost of finding a high-quality vulnerability fell from about $300,000 to under $5 (MSFT-CLAIM, M) [20].
  - **Not stated:** pricing, beyond cost dashboards and an estimator, and the relationship to Security Copilot. Security Copilot is already included in E5/E7 with 400 SCUs per month per 1,000 users, capped at 10,000 (IG-INF-055) [35].
- **ISOC in Defender (IG-INF-043, high).**
  - Core is GA; full Sentinel SIEM breadth and 90-day Defender retention are in preview.
  - Eligible E5/E7 and Defender Suite customers get Sentinel SIEM features, more than 500 connectors, reduced ingestion rates and a built-in data lake [5].
  - Sentinel leaves the Azure portal after 31 Mar 2027 [34].
  - This is a bundling attack on standalone SIEM, including Google SecOps.
- **Defender runtime protection for local AI agents, GA on Windows (IG-INF-044, high).**
  - Agent-native coverage for Claude Code, GitHub Copilot CLI, Claude Desktop and VS Code extensions.
  - Network-based coverage for OpenClaw, Ollama Desktop and ChatGPT desktop.
  - Requires Defender for Endpoint P2 [1].
- **Vulnerability shielding, preview (IG-INF-045).**
  - Temporary compensating controls on known-vulnerable systems during active attacks [5].
  - Microsoft cites 96,000 CVEs published in 2026, more than double 2024 (MSFT-CLAIM).
- **Codename MDASH, expanded preview, and MAI-Cyber models (IG-INF-046).**
  - 5 GB repositories; runs in regulated clouds [5].
  - On stage: patch volume about 10x higher over eight months (MSFT-CLAIM) [20].
  - Google analogue: CodeMender (preview).
- **Entra Agent ID for discovered local agents and Autopilot agents, preview (IG-INF-047)** [1][5].
- **Agent 365 / Entra Suite discovery (IG-INF-048).** 35 new local agent types (60 in total), including OpenAI Codex and agents on AWS and Google Cloud [5].
- **Dynamic Agent Risk, preview (IG-INF-049).** Takes partner signals from Check Point, Cyera, Darktrace and Zenity [1].
- **Agent 365 governance operations (IG-INF-050).**
  - GA: tools registry and skills governance; management insights for Microsoft agents, without an Agent 365 licence.
  - Private preview in December: Action Center.
  - Full governance requires Agent 365 or E7. E7 is $99 per user per month list, per a reseller source [36].
- **Intune local-agent governance, preview (IG-INF-051).** Non-compliance marking, Conditional Access blocks and Execution Containers [1].
- **Purview (IG-INF-052, ANNOUNCED-DATED).** Most items are dated January 2027, not shipped [5]:
  - enhanced classification GA
  - grounding protection for Copilot (preview)
  - expanded DLP for prompts and Windows local agents (preview)
- **Other identity items (IG-INF-053).** Microsoft MCP Server for Enterprise is GA. Several Entra governance features are in limited preview [1].
- **AI Transparency Initiative (IG-INF-054).** More than 40 organisations, aligned with NIST [5].
- **Secure Future Initiative.** No November 2026 progress report was found. The latest is July 2026: three objectives at target state, three nearing completion, twelve with significant progress (MSFT-CLAIM) [37].

## 8. Sovereign and regulated

**Pre-Ignite package (20 Oct) by Douglas Phillips, Microsoft Specialized Clouds [14]:**
- **GA:** external key management with Managed HSM, confidential VMs on Azure Local, and SQL Server on Azure Local.
- **Rolling out to EU/EFTA:** Data Guardian and Production Touch Ledger.
- **Preview:** connected-to-disconnected operations; DocumentDB and Blob on Azure Local; Microsoft 365 Local for approved customers.
- **Partners:** 33, including Bleu and Delos Cloud.

**At Ignite:**
- **Foundry Local on Azure Local, GA (IG-INF-056, high).** Runs connected or fully disconnected.
- **GitHub Enterprise Local, GA (IG-INF-057).** A validated appliance on Azure Local; per-seat pricing, with AI priced separately.
  - Both GAs are confirmed only by InfoQ citing an MVP newsletter. Microsoft Learn still labels GitHub Enterprise Local as preview [8][17][16].
  - Google analogue: GDC air-gapped with Gemini has been GA since 2025 [53]. Google has no sovereign coding-assistant appliance.
- **Sovereign Control Panel, public preview (IG-INF-058).** Assessment only, not enforcement; European regions only, hosted in Sweden [8][14].
- **Azure Local additions (IG-INF-060).** Multitenancy, rehoming and connected-to-disconnected transitions, all in preview [8].
- **Sovereign Public Cloud controls (IG-INF-059).** Analysts quoted in coverage note that the "qualifying"/"in-scope" wording needs legal review, and that these measures do not change which jurisdiction's law reaches Microsoft as operator (summary of press coverage; not fetched).

**Status check: Microsoft 365 Copilot in-country processing (IG-INF-061, high).**
- **Original promise (Nov 2025).** 15 countries: four by end-2025, eleven more in 2026.
- **Editor's note of 3 Apr 2026 [15]:**
  - Re-scoped to "local data inferencing".
  - Australia, India, UAE, UK and US by end of 2026.
  - Canada in 2027; Japan in 2028, down from end-2025.
  - EU delivered regionally under the EU Data Boundary.
  - Germany, Italy, Malaysia, Poland, South Africa, Spain, Sweden and Switzerland no longer listed.
- **At Ignite.** No update was found.
- **Google comparison.** Google offers in-region ML processing in the US and EU multi-regions, and in Canada, Japan, the UK and Singapore for some models [sibling study, GC-027].

**Azure Government.** No Ignite-window AI availability change was found. The latest found is GPT-5.2 in the Secret and Top Secret clouds (January 2026).

## 9. Regions, capacity and reliability

- **Capacity framing (IG-INF-063).** Ignite offered qualitative scale claims only [2][20]. Quantitative context comes from the 28 Oct earnings call (Section 1) [21][22]:
  - Demand continued to exceed supply.
  - Some third-party GPU-as-a-service deliveries slipped to H2 FY27.
  - Microsoft expects fleet efficiency to offset part of the shortfall.
- **New regions (IG-INF-062).**
  - Saudi Arabia East (3 AZs) was due to open in November 2026. Go-live was not confirmed in this research [41].
  - East US 3 (Atlanta) is planned for early 2027 [42].
  - No new country datacenter-investment announcement was found in the window.
- **Reliability (fact F-INF-024).** Global Microsoft 365 outage:
  - **Duration:** 12 Nov 16:20 UTC to 13 Nov 16:10 UTC, about 24 hours [38]. Press accounts range from 12 to 36 hours.
  - **Root cause (preliminary PIR):** a latent bug in the networking gateway, introduced from July 2026.
  - **Triggers:** maintenance traffic shifts, Teams traffic moving onto the Exchange Online gateway, and North American peak demand [38][39].
  - **Final report:** due 20 Nov; not retrieved.

## 10. Observability and operations

- **Azure Monitor (IG-INF-064).** Health models and natural-language planning are GA [1][2].
- **Azure Copilot (IG-INF-065).** The deployment agent is GA; spaces and custom skills are in preview [1][2].
- **Azure SRE Agent (IG-INF-066).** The agent is "in production". New enterprise controls are in preview: customer-managed keys, Entra Agent ID, Agent 365, cross-agent communication, Teams, and multicloud investigations [1][2].
- **Workload Center for Oracle and SAP (IG-INF-067).** Limited preview [1].
- **Azure Catalyst GA (IG-INF-068, REBRAND-REPACKAGE).** Formerly Azure Migrate.
  - Claims: 1.4M apps modernised (MSFT-CLAIM) [3].
  - Customers: Levi Strauss is deploying more than 1,000 agents [3]; UBS is cited on mainframe-archive modernisation [6].

## 11. Gaps (summary; full list in JSON)

- **Keynote numbers.** No English keynote transcript was retrieved. No gigawatt, GPU or token figure was found, and there was no Fairwater news.
- **Vera Rubin and MI455X.** No SKU, region list, price or GA date for either.
- **Maia 200 on Foundry/GitHub by end-2026.** Unverified.
- **Perception.** Pricing and its relationship to Security Copilot are unclear.
- **Inaccessible pages.** The Fabric hero blog and several press pages returned 403.
- **Not covered or not found:**
  - AI WAN, Container Apps serverless GPU, Azure AI Search, Managed Lustre and ANF
  - Databricks' own announcements
  - SQL Server vNext
  - a November 2026 SFI report
  - Azure Government AI updates in the window
- **Unconfirmed launches.** Saudi Arabia East go-live, and Ignite-era delivery of local data inferencing.
- **Financial and incident documents.** The earnings call transcript and the final outage PIR were not fetched.
- **Pricing pages.** Not checked for Cobalt 200, HorizonDB, Blob Turbo or Fabric HorizonDB.
- **Unresolved status conflicts:**
  - Cobalt 200 region target: 23 vs 24
  - HorizonDB customer-managed keys: GA vs preview
  - Redis 8: preview vs "now available"
  - Foundry Local / GitHub Enterprise Local GA: secondary confirmation only

## Sources

1. Microsoft Ignite 2026 Book of News. Microsoft. https://news.microsoft.com/events/ignite/2026/book-of-news/ (2026-11-17)
2. Microsoft Ignite 2026: What's new in Azure, the platform purpose-built for AI (Arun Ulag). Azure Blog. https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/ (2026-11-17)
3. Introducing Azure Catalyst agentic modernization and new AI infrastructure innovations (Jeremy Winter). Azure Blog. https://azure.microsoft.com/en-us/blog/introducing-azure-catalyst-agentic-modernization-and-new-ai-infrastructure-innovations/ (2026-11-17)
4. Azure Cobalt 200 VMs now available, proven on real workloads and built for the agentic era (Rani Borkar, Arun Kishan). Azure Blog. https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/ (2026-11-17)
5. Security for the agentic era, powered by Microsoft Perception (Aleš Holeček). Microsoft Security Blog. https://microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception (2026-11-17)
6. What's new in databases at Microsoft Ignite 2026: AI-ready data for apps and agents (Shireesh Thota). Microsoft Tech Community. https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-databases-at-microsoft-ignite-2026-ai-ready-data-for-apps-and-agent/4570764 (2026-11-17)
7. Microsoft Ignite Announcements Nov 2026 (James Serra). SQLServerCentral. https://www.sqlservercentral.com/?p=5107146 (2026-12-01)
8. Recap of Microsoft Ignite 2026: Copilot as the Work OS and Agent Governance (Steef-Jan Wiggers). InfoQ. https://infoq.com/news/2026/11/microsoft-ignite-2026-recap (2026-11-26)
9. Microsoft to expand Azure Maia system to multi-gigawatt deployments (Scott Guthrie). Official Microsoft Blog. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/ (2026-10-12)
10. Microsoft plans multi-gigawatt rollout of next-gen Azure Maia AI accelerator racks (Dan Robinson). The Register. https://www.theregister.com/a/5302802 (2026-10-13)
11. From Silicon to Systems: Bending the Cost and Complexity Curves of AI. Azure Infrastructure Blog. https://techcommunity.microsoft.com/blog/azureinfrastructureblog/from-silicon-to-systems-bending-the-cost-and-complexity-curves-of-ai/4545207 (2026-08-12)
12. NVIDIA and Microsoft Expand Accelerated Computing From Azure to Windows PCs (Dave Salvator). NVIDIA Blog. https://blogs.nvidia.com/?p=100047 (2026-11-19)
13. NVIDIA and Microsoft Expand Azure Vera Rubin and Foundry Offerings. Let's Data Science. https://letsdatascience.com/news/nvidia-and-microsoft-expand-azure-vera-rubin-and-foundry-off-8f6764af (2026-11-19)
14. Advancing digital sovereignty with greater control and choice (Douglas Phillips). Official Microsoft Blog. https://blogs.microsoft.com/blog/2026/10/20/advancing-digital-sovereignty-with-greater-control-and-choice/ (2026-10-20)
15. Microsoft offers in-country data processing to 15 countries… (with editor's note of 2026-04-03). Microsoft 365 Blog. https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/ (2025-11-04; updated 2026-04-03)
16. Microsoft brings GitHub Copilot, Foundry and databases into Sovereign Private Cloud. Visual Studio Magazine. https://visualstudiomagazine.com/articles/2026/10/28/microsoft-brings-github-copilot-foundry-and-databases-into-sovereign-private-cloud.aspx (2026-10-28)
17. GitHub Enterprise Local overview. Microsoft Learn. https://learn.microsoft.com/azure/azure-sovereign-clouds/private/github-local/github-local-overview (accessed 2026-12-05)
18. Microsoft Ignite 2026: Nadella makes the case (Chris Paoli). RCP Magazine. https://rcpmag.com/articles/2026/11/17/microsoft-ignite-2026-nadella-makes-the-case.aspx (2026-11-17)
19. Satya sorry for SaaS-y SNAFU – look over there, more AI! (Thomas Claburn). The Register. https://www.theregister.com/ai-and-ml/2026/11/17/satya-sorry-for-saas-y-snafu-look-over-there,more-ai/5310594 (2026-11-17)
20. Ignite 2026 keynote recap (Korean). Microsoft Azure Korea blog. https://microsoft.github.io/azurekorea/ignite-2026-keynote-recap/ (2026-11-18)
21. FY27 Q1 earnings press release. Microsoft Investor Relations. https://www.microsoft.com/en-us/investor/earnings/FY-2027-Q1/press-release-webcast (2026-10-28)
22. Microsoft reports Azure capacity delays as demand outpaces supply. Neoteo. https://www.neoteo.com/en/microsoft-reports-azure-capacity-delays-as-demand-outpaces-supply (2026-10-29)
23. Azure grew 48% in fiscal Q1 2027 as capex doubled to $39 billion. 24/7 Wall St. https://247wallst.com/cards/microsoft-q1-2027-earnings-msft-01m6223bcjxyqzvby9cw8yzzqb (2026-10-29)
24. AZ580080 – Generally Available: Azure AI Gateway (Azure Updates mirror). https://mc.merill.net/message/AZ580080 (2026-11-17)
25. Azure AI Gateway GA. InfoQ. https://infoq.com/news/2026/11/azure-ai-gateway-ga/ (2026-11)
26. Azure AI Gateway: differences from API Management, pricing (Japanese). issoh.co.jp. https://www.issoh.co.jp/tech/details/20004/ (2026-11)
27. AZ580055 – Generally Available: Microsoft Agent 365 integration with Azure API Management and Azure AI Gateway. https://mc.merill.net/message/AZ580055 (2026-11-17)
28. AZ579031 – Public Preview: Azure Blob Storage turbo tier. https://mc.merill.net/message/AZ579031 (2026-11-17)
29. Azure Blob Storage Turbo preview adds SSD performance for AI and analytics. WindowsForum. https://windowsforum.com/news/azure-blob-storage-turbo-preview-adds-ssd-performance-for-ai-and-analytics.452895/ (2026-11)
30. AKS Newsletter – October 2026. https://buttondown.com/aksnewsletter/archive/aks-newsletter-october-2026/ (2026-10)
31. Microsoft expands Azure AI and HPC infrastructure with AMD. Official Microsoft Blog. https://blogs.microsoft.com/blog/2026/07/20/microsoft-expands-azure-ai-and-hpc-infrastructure-with-amd/ (2026-07-20)
32. Visit Azure and AMD at Microsoft Ignite and SC26. Azure Infrastructure Blog. https://techcommunity.microsoft.com/blog/azureinfrastructureblog/visit-azure-and-amd-at-microsoft-ignite-and-sc26/4570345 (2026-11)
33. What's new in Microsoft Security: July 2026 (Alym Rayani). Microsoft Security Blog. https://www.microsoft.com/en-us/security/blog/?p=148838 (2026-07-30)
34. Microsoft sets new timeline for Sentinel transition to Defender portal. Help Net Security. https://www.helpnetsecurity.com/2026/01/30/microsoft-transitioning-sentinel-to-defender-timeline/ (2026-01-30)
35. MC1478465 – Security Copilot is now included as part of your Microsoft 365 E5/E7 plan. https://mc.merill.net/message/MC1478465 (2026)
36. M365 E7 is here! SHI. https://blog.shi.com/business-of-it/software-licensing/m365-e7/ (2026)
37. Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative. Microsoft Security Blog. https://microsoft.com/en-us/security/blog/2026/07/10/securing-our-future-july-2026-progress-report-on-microsofts-secure-future-initiative (2026-07-10)
38. Microsoft 365 preliminary post-incident report (PDF). Hosted by Next INpact. https://next.ink/wp-content/uploads/2026/11/PostIncidentReport.pdf (2026-11)
39. Microsoft says months-old bug caused global Microsoft 365 outage. BleepingComputer. https://bleepingcomputer.com/news/microsoft/microsoft-says-months-old-bug-caused-global-microsoft-365-outage (2026-11)
40. Microsoft FY26 Q4 earnings call transcript. Microsoft. https://microsoft.com/en-us/investor/earnings/FY-2026-Q4/Document/DownloadDocument/33/TranscriptFY26Q4.docx (2026-07)
41. Microsoft announces that Saudi Arabia East datacenter region will be available in November 2026. Microsoft Source EMEA. https://news.microsoft.com/source/emea/2026/08/microsoft-announces-saudi-arabia-east-datacenter-region-will-be-available-in-november-2026/ (2026-08-31)
42. Microsoft's commitment to supporting cloud infrastructure demand in the United States. Azure Blog. https://azure.microsoft.com/en-us/blog/microsofts-commitment-to-supporting-cloud-infrastructure-demand-in-the-united-states/ (2026)
43. From Wisconsin to Atlanta: Microsoft connects datacenters to build its first AI superfactory. Microsoft Source. https://news.microsoft.com/source/features/ai/from-wisconsin-to-atlanta-microsoft-connects-datacenters-to-build-its-first-ai-superfactory/ (2025-11-12; historical)
44. Microsoft Fairwater AI datacenter goes live early, powered by NVIDIA Blackwell GPUs. Wccftech. https://wccftech.com/microsoft-fairwater-ai-datacenter-live-early-100s-1000s-of-nvidia-blackwell-gpus/ (2026-04)
45. Microsoft's strategic AI datacenter planning enables seamless, large-scale NVIDIA Rubin deployments. Azure Blog. https://azure.microsoft.com/en-us/blog/microsofts-strategic-ai-datacenter-planning-enables-seamless-large-scale-nvidia-rubin-deployments/ (2026-01)
46. Microsoft builds Maia 300 for inference. Jon Peddie Research. https://www.jonpeddie.com/news/microsoft-builds-maia-300-for-inference/ (2026-10)
47. Microsoft Maia 200 mass production at Ignite 2026 (French). Ayi NEDJIMI Consultants. https://ayinedjimi-consultants.fr/news/microsoft-maia-200-mass-production-ignite-2026 (2026-11; low confidence)
48. Google Cloud GPU machine types (A5X, A4X Max). Google Cloud docs. https://docs.cloud.google.com/compute/docs/gpus (accessed 2026-12-05, via sibling re:Invent study `google-portfolio`)
49. Gemini Enterprise Agent Platform release notes (Agent Gateway, sandboxes, Memory Bank). Google Cloud docs. https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes (accessed 2026-12-05, via sibling study)
50. AlloyDB release notes. Google Cloud docs. https://docs.cloud.google.com/alloydb/docs/release-notes (accessed 2026-12-05, via sibling study)
51. BigQuery release notes. Google Cloud docs. https://docs.cloud.google.com/bigquery/docs/release-notes (accessed 2026-12-05, via sibling study)
52. Google Cloud sovereign cloud. https://cloud.google.com/sovereign-cloud (accessed 2026-12-05, via sibling study)
53. Google Distributed Cloud. https://cloud.google.com/distributed-cloud (accessed 2026-12-05, via sibling study)
54. Next '26 day 1 recap (SecOps agents). Google Cloud Blog. https://cloud.google.com/blog/topics/google-cloud-next/next26-day-1-recap (2026-04-22, via sibling study)
55. Model Armor. Google Cloud. https://cloud.google.com/security/products/model-armor (accessed 2026-12-05, via sibling study)
56. Cloud TPU pricing (Ironwood). Google Cloud. https://cloud.google.com/tpu/pricing (accessed 2026-12-05, via sibling study)
