# AWS re:Invent 2026: infrastructure, data and platform announcements (outside the GenAI layer)

Agent: `inventory-infra` · As of 2026-12-05 · Window: pre:Invent (about 15 Nov 2026) to 5 Dec 2026 · Companion data: `inventory-infra.json` (81 announcement records, 33 facts, 16 gaps).

This inventory covers the layers outside the generative-AI and agents stack (Bedrock, Nova, AgentCore, Kiro, Q, Quick, Connect and SageMaker AI are covered by a sibling agent). It includes silicon, accelerated compute, AI capacity and power, networking, storage, databases, analytics, security, operations, serverless and containers, hybrid and sovereign, regions, physical AI, partners and sustainability. A few products sit on the border between the two inventories: Greenlight, AWS Context, AI cost governance, AI Factories and HyperPod. They appear here from the infrastructure, data or security angle and are flagged in the JSON.

Evidence labels follow `SCHEMA.md`. Every performance or adoption figure from AWS is an **AWS-CLAIM** unless it is stated otherwise.

**How the research was done.** The main primary source was AWS's public What's New directory API. It returned 600 posts dated 30 Oct–4 Dec 2026, about 447 of them dated 16 Nov–4 Dec [118]. That set was cross-checked against the Amazon re:Invent news briefing [1], the AWS News Blog recap posts [6][87], product and spec pages, and keynote write-ups and a keynote transcript [7][8][9][10].

**Search limit.** The web-search budget, which is shared across agents, ran out partway through the work. After that point, independent press coverage could not be searched systematically; see Gaps.

---

## 1. Event frame

- **Dates and keynotes [2].** re:Invent ran 30 Nov–4 Dec 2026 in Las Vegas.
  - Marc Brooker gave the developer keynote (30 Nov).
  - Matt Garman gave the CEO keynote (1 Dec). Peter DeSantis appeared inside it to present Trainium3SR and Ergo Turbo [7].
  - Swami Sivasubramanian gave the Data & AI keynote (2 Dec).
  - Ruba Borno gave the partner keynote (2 Dec).
  - Matt Wood gave the Technology & Innovations keynote (3 Dec), with Ron Diamant (Trainium), Colm MacCárthaigh (networking and storage) and CISO Amy Herzog [9].
  - DeSantis had no standalone infrastructure keynote, and Werner Vogels was not on the keynote list. The JSON therefore uses `keynote-wood` for 3 Dec items.
- **Scale claims (all AWS-CLAIM).** AWS made the following scale claims during the week:
  - AWS custom silicon (Trainium, Graviton and Nitro) passed a $25B annual run rate in Q2 2026 and grew at triple-digit rates year on year in Q3 [3].
  - AWS installs an AI chip "every 14 seconds" [3][7]. One analyst converts that to about 2.25M chips a year (ESTIMATE) [12].
  - AWS builds more than 50,000 racks a week [3].
  - Graviton has more than 180,000 customers [3].
  - Bedrock has more than 300,000 customers [7].

## 2. Custom silicon

**Trainium3SR (1 Dec; limited preview; NET-NEW; materiality high).**
- *What it is.* AWS's first chip built specifically for decode. A Trainium3 handles prefill, and a new SRAM-based chip generates tokens over EFA, while Graviton runs tool calls [3][9]. The AWS News Blog calls the server "the Trn3SR system… powered by AWS Trainium3SR, a new chip" [6].
- *AWS claim.* Amazon's Ergo model (about 1.1T total parameters, about 55B active [9]) runs at up to 2,200 output tokens/s on Trainium3 plus Trainium3SR, against just over 400 on Trainium3 alone ("nearly 5x"). Turbo pricing is "to be announced" [3][6].
- *Not disclosed.* SRAM capacity, process node, chips per rack, regions, GA date and power [12]. The Trainium product page still lists the chip as "Coming Soon" [4].
- *Independent scrutiny.* i10x estimates that, at assumed output lengths, faster decode saves only about 2–24% of an average 14.3-minute Ergo task, because reading context and running tools dominate [12]. It also notes that AWS's March 2026 deal with Cerebras (Trainium prefill, CS-3 decode) has not been publicly wound down [12].
- *Why it matters.* AWS is now building disaggregated inference in-house and competing on tokens per second, not just tokens per dollar.

**Trainium4 roadmap (keynote update; ANNOUNCED-DATED: UltraServers in production in H2 2027; materiality high).** AWS raised its own targets [3][4][7]:

| Trainium4 vs Trainium3 | Dec 2025 target | Dec 2026 claim |
|---|---|---|
| Compute | ≥6x | 10x MXFP4 · 5x MXFP8 · 9x BF16 |
| Memory bandwidth | 4x | 5x |
| Memory capacity | – | 2x |
| NeuronLink bandwidth | – | 2x |
| Power efficiency | – | 2x |

- *Not published.* No absolute FLOPS, HBM gigabytes, bandwidth or process node [4][11].
- *Precision caveat.* Neoteo stresses that each multiplier must be quoted with its precision format [11].
- *Scale-up domain.* Trainium4 is designed to connect more than 1,000 chips in one scale-up domain (AWS-CLAIM via [11]).
- *New quantization technique.* Diamant introduced Computed Permutation Trellis Coding (CPTC). It quantizes up to 256 values together, with hardware dequantization for 1–6-bit types. AWS claims 98% "effective precision" at 4 bits, against 78% uniform, 84% non-uniform, MXFP4 74% and NVFP4 75%, and 3.5x KV-cache compression (AWS-CLAIM) [9][3].
- *AI-assisted design.* AWS says agents helped design a Trainium4 circuit that is about 30% more energy-efficient [3][10].

**Trainium3 positioning (materiality high).**

| Trn3 UltraServer specs [5] | |
|---|---|
| Chips | 144 Trainium3 |
| Compute | 362 MXFP8 PFLOPS |
| HBM3e | 20.7 TB at 706 TB/s |
| Per chip | 144 GB HBM3e at 4.9 TB/s |
| Process node | 3nm |

AWS claims (all AWS-CLAIM):
- Versus Trn2 UltraServers: 4.4x performance, 4x performance per watt, and more than 5x tokens per MW [5].
- Trainium "powers the majority of customer usage in Amazon Bedrock" [7].
- On InferenceX, Trainium3 delivers "more than 2 times the tokens per dollar versus GB300" [7]. This could not be verified: the InferenceX page reached lists a Trainium3 result but no comparison with GB300 [13].

Named Trainium3 workloads are RunwayML's Praxis-1 and Odyssey-3. Odyssey claims more than 85% MFU and 3.5x better performance per dollar (OTHER-CLAIM) [3][10].

**Frontier-lab demand (restated; no new deal).**
- Claude runs on more than 1M Trainium2 chips (AWS-CLAIM) [3].
- OpenAI's roughly 2 GW Trainium commitment (announced Feb 2026) now "starting in 2027" [3][38].
- Anthropic's April 2026 deal covers up to 5 GW of Trainium and more than $100B of AWS spend over ten years [39].
- No new compute-volume deal was announced at re:Invent.

**Graviton5 (materiality medium).**
- *Chip.* 192 cores, 3nm, 5x L3 cache, DDR5-8800 [18].
- *Previously launched.* M9g and M9gd went GA on 10 Jun 2026 [18].
- *Launched in the window:*
  - T9g burstable, GA 20 Nov [24].
  - On 1 Dec, AWS called these "six new instances" [3]:
    - C9gn: up to 600 Gbps, first on Nitro v7, preview in us-east-1 [19][20].
    - X9g and X9gd: up to 3 TiB, GA in us-east-1 and us-west-2 [21].
    - X9gdz: high-frequency chips for EDA, preview in us-west-2 [22].
    - I9g and I9ge: up to 45 TB and 120 TB NVMe, 300 Gbps, GA in two US regions [23].
- *Regional roll-out.* Graviton5 reached Seoul and Sydney among others on 25 Nov [25][127][128].
- *AWS claim.* Up to 25% better compute than Graviton4.
- *Isolation.* Graviton5 instances carry the formally verified "Nitro Isolation Engine" [21].
- *Why it matters for AI.* AWS frames Graviton as the CPU for the work around model calls, such as compiling and running tests [6]. Meta uses "tens of millions" of Graviton cores for its Muse agent (AWS-CLAIM) [3].

**Nitro v7 (NET-NEW; materiality high).**
- *AWS claim.* 1.6 Tbps per card (4x v6), +50% packets per second and 10x message rate, carrying fifth-generation EFA [3][7].
- *Why it matters.* It is the scale-out fabric under P7 and future Trainium clusters.
- *Gap.* There is no standalone spec sheet.

## 3. Accelerated compute and capacity

**EC2 P7-VeraRubin UltraServers and P7-Rubin (GA 1 Dec; materiality high) [14][15].** Specs from AWS's page (FACT):

| | P7-VeraRubin UltraServer | P7-Rubin instance |
|---|---|---|
| GPUs | 72 Rubin, one NVLink domain (18 × 4-GPU instances) | 8 Rubin |
| HBM4 | 288 GB/GPU; 20.7 TB and 1,400 TB/s per UltraServer | 252 GB/GPU; 2 TB per instance |
| FP4 dense | 2,520 PFLOPS | 270 PFLOPS |
| CPU | NVIDIA Vera (2 per instance, 176 cores) | Intel Xeon 6 |
| Scale-out | EFAv5, 1,600 Gbps/GPU, 115.2 Tbps per UltraServer | 800 Gbps/GPU, 6.4 Tbps |
| Region at launch | US East (N. Virginia) | US West (Oregon) |
| Purchase | Capacity Blocks only; no on-demand or Savings Plans price published | same |

- *AWS claims.* The UltraServer gives up to 2.5x inference, 1.9x pretraining, 2.3x compute and 2.4x memory bandwidth versus P6e-GB300. P7-Rubin gives 2.6x compute and 2x memory bandwidth versus P6-B300 [15].
- *Comparison with Trn3 (ESTIMATE).* A Trn3 UltraServer (144 chips) and a P7-VeraRubin UltraServer (72 GPUs) carry the same 20.7 TB of HBM per rack, but the P7 has about 2x the memory bandwidth (1,400 vs 706 TB/s) [5][15].
- *Also available on-premises.* P7 is offered in AWS AI Factories [14].

**Two million more NVIDIA GPUs in 2027–2028.** Garman restated this on 1 Dec [6][7], but it was first announced with NVIDIA on 26 Aug 2026 [16][17]. That August announcement also covered:
- Vera-CPU infrastructure
- NVLink Fusion plus custom NVHBM memory for Trainium
- 100,000-GPU, IL6+ AI factories for the US government

The "world's largest fleet of NVIDIA GPUs" is an AWS-CLAIM.

**Other compute in the window:**
- Capacity Blocks search across instance types and Regions [31].
- G7 bare-metal (8× RTX PRO 4500) for physical-AI simulation and agent sandboxes [30].
- Lambda GPU Event Functions on Lambda Managed Instances, with vLLM, SGLang and PyTorch images, plus a 30-minute timeout and scale-to-zero [32][120]. This is AWS's serverless-GPU answer to Cloud Run GPUs.
- x86 previews: M9i (Intel Diamond Rapids, up to 67% faster CPU inference than M8i) and C9a (6th-gen AMD EPYC) [26][27].
- U8inh, 48 TB for SAP HANA [28].
- Apple M6 / M5 Pro Mac previews [29].
- EC2 at the edge, gated preview [33].
- Nitro Sandboxes (9 Nov, just before the window): hardware-isolated VMs per pod or task for running LLM-generated code [34].

**AI capacity, power and data centres:**
- **Blackstone deal (FACT, SEC filing) [40].** Blackstone Digital Infrastructure Trust agreed on 16 Nov to buy 75% of two AWS joint ventures that hold 13 new powered shells. The price is about $5B at a 7.0% cap rate. AWS leases the buildings back for 12–32 years. This is capital recycling to fund the build-out.
- **Wood keynote (AWS-CLAIM via secondary reports) [10][9]:**
  - Lease-to-ready time cut from about 30 to about 12 months.
  - 750 MW a year of usable capacity reclaimed in existing data centres.
  - "Resilient network graphs" with a passive "shuffle box": 33% faster throughput, 69% fewer routers and 40% lower power, with no baseline given.
- **US sites [41]:**
  - Pennsylvania: support for the Susquehanna nuclear plant and exploration of small modular reactors.
  - Texas: a campus next to the Comanche Peak nuclear plant.
  - Planned $15B for northwest Indiana campuses.
  - A $1B+ community fund.
- **Amazon Discovery Labs [42].** A $100M AI-plus-robotic materials lab run with Lila Sciences, internal to Amazon. AWS plans to offer the underlying system to outside customers in H2 2027.

**AWS AI Factories with Claude and OpenAI models on-premises (2 Dec; materiality high) [35][36][37].**
- *What it is.* Bedrock APIs serving Claude (Opus, Sonnet, Haiku, Fable) and OpenAI models in customer data centres, on Trainium or NVIDIA hardware. Nitro "zero operator access" is applied to the accelerators as well.
- *Status.* AI Factories themselves launched in 2025, so this is INCREMENTAL. AWS uses "now delivers" wording, but there is no published pricing, SLA or country list.
- *Customers.* Akbank, Forlex and Petrobras are all described as "looking" or "exploring", none in production.
- *Why it matters.* It is a direct challenge to the on-premises Gemini proposition in Google Distributed Cloud.

## 4. Networking

- **AWS Interconnect – multicloud GA with Azure (17 Nov) [43].** Google Cloud and OCI were already supported.
- **Interconnect – last mile GA** with AT&T (30 Nov) and Megaport (4 Dec) [44].
- **99.999% cross-Region SLA** via Multipath Resilience [45].
- **Network-security hardening.** Automated internet firewall (preview), explicit proxy, post-quantum TLS on S3 and Site-to-Site VPN, and CNSA 2.0 ALB policies [46].
- **Nitro v7 / EFAv5.** See section 2.

## 5. Storage

- **EBS Adaptive Volumes, gp3a and io2a (30 Nov; NET-NEW) [47].**
  - Billing is for data stored, not provisioned size. AWS calls it the "only cloud block storage" to do this (AWS-CLAIM).
  - AWS-CLAIM: up to 50% cheaper than gp3 for volumes over 250 GB, and 25% cheaper than io2.
  - TRIM is on by default.
  - AWS Transform migrates thin-provisioned VMware disks directly onto Adaptive Volumes.
- **EBS multi-AZ volumes [48].** RPO zero and 10-nines durability for io2. This closes a long-standing gap with Google regional persistent disks.
- **S3 Vectors [49].** Adds hybrid vector plus BM25 search with RRF fusion in a single query, and 40 KB of filterable metadata per vector. AWS repeats its claim of up to 90% lower cost than alternatives.
- **S3 Tables PutRows streaming ingestion [50].** Rows are queryable in about 1 minute. AWS claims up to 80% lower cost than self-managed streaming.
- **S3 read limit doubled [51].** 11,000 GET/HEAD per second per prefix (from 5,500), automatic and free. This helps ML training data loads.
- **S3 Files and EFS mountable by agents outside a VPC [52].** Covers AgentCore Runtime and Lambda MicroVMs.
- **Smaller S3 changes:**
  - Intelligent-Tiering can be set as the default class; AWS says customers have saved more than $10B with it [53].
  - S3 Metadata live-inventory fee removed [125].
  - GetPart lets applications read parts of a multipart upload while it is still in progress [126].
- **FSx for ONTAP gen-3.** Up to 216 GB/s and 8.6M IOPS [54].
- **AWS Backup for on-premises and self-managed workloads,** built with Cohesity [55].

## 6. Databases and vector capabilities

- **ElastiCache for Valkey distributed KV caching for self-hosted LLM inference (18 Nov; NET-NEW; materiality high) [56].**
  - A shared KV-cache tier on cache.i8ge.48xlarge nodes, connected to GPUs over RDMA/EFA.
  - Integrates with vLLM, SGLang and TensorRT-LLM through LMCache.
  - AWS-CLAIM: up to 40% lower inference cost and up to 80% lower time to first token, against GPU-local caches only.
  - Available in 13 Regions.
  - Of all the data-layer launches, this one bears most directly on inference cost.
- **Vectors and agent memory at scale:**
  - OpenSearch trillion-scale vectors per domain. AWS-CLAIM: p90 under 25 ms hot, recall above 90%, more than 40x lower cost per vector than default settings. Available in 12 Regions including Tokyo, Singapore, Sydney and Mumbai [57].
  - OpenSearch Memory GA: serverless agent memory, which overlaps AgentCore Memory [58].
  - DynamoDB vector search gains range and logical filters [59].
  - Neptune Graph Sessions: per-agent graphs that scale to zero [60].
- **Aurora DSQL [61][62].**
  - Intercontinental multi-Region clusters, which removes its most visible gap against Spanner.
  - Up to 50% higher write throughput.
  - PL/pgSQL support.
- **Aurora previews (2 Dec):**
  - PostgreSQL branching for developers and AI coding agents, using copy-on-write branches that scale to zero [63].
  - MySQL cluster groups, managed sharding with a routing layer [64].
  - Multi-tenant "data groups" [65].
  - Zero-ETL replication from Aurora PostgreSQL to S3 Tables (Iceberg) [66].
- **ExtendDB 1.0 [67].** An open-source, DynamoDB-API-compatible layer over PostgreSQL, SQLite, Cassandra or MongoDB that runs anywhere. It is an unusual portability concession from AWS.

## 7. Analytics and data integration

- **DuckDB becomes AWS's analytics engine of choice (1 Dec; materiality high) [68][69][8].**
  - Amazon Athena powered by DuckDB is in preview. AWS-CLAIM: up to 2x faster and 50% cheaper than Athena engine v3 on queries of 100 GB or more.
  - AWS says DuckDB will be the common SQL dialect and engine across its analytics services, with EMR and Redshift support "through 2027".
  - DuckDB co-creator Hannes Mühleisen joined Garman on stage [7].
  - This is a strategic engine change, aligned with tools that developers and agents already run locally.
- **Redshift Serverless "express configuration" [70].** SQL in about 2 seconds with no compute or network setup, at Redshift Serverless prices. It targets BigQuery's zero-setup advantage directly. An open-source Redshift extension for DuckDB was also released [71].
- **AWS Context GA (1 Dec; borderline with the sibling inventory) [72][73].**
  - A context graph or semantic layer over AWS data stores and SaaS sources, which agents reach through MCP.
  - Graph creation is free for AWS analytics and database sources.
  - Snowflake and Databricks connectors are in preview.
  - AWS-CLAIM: 40% better agent accuracy. BBVA (OTHER-CLAIM): accuracy rose from 54% to 89%.
- **Glue Data Catalog [74][75]:**
  - Semantic search and automatic metadata ingestion.
  - Federation with Snowflake Horizon and Databricks Unity Catalog.
  - OpenLineage lineage.
- **Glue 6.1 with Graviton workers.** AWS-CLAIM: up to 40% lower cost [76][119].
- **Lakehouse hardening:**
  - EMR Serverless Flex on spare capacity, up to 60% cheaper [77].
  - Redshift Iceberg multi-statement transactions and time travel [78].
  - Kinesis queues [121].
  - System tables across 20 services.

## 8. Security and identity

- **IAM for agents (1 Dec; preview; materiality high) [79][80].**
  - SPIFFE-compliant identities for agents and workloads, layered on IAM roles and auditable in CloudTrail.
  - Supported in EKS Pod Identity, AgentCore Runtime and AgentCore Gateway.
  - Related credential tools:
    - IAM Credential Broker (preview), which issues OAuth tokens for Snowflake, Databricks, Salesforce, Azure and GCP [81].
    - STS GetScopedCredentials [82].
    - Sign-In enterprise-managed authorization (ID-JAG) for agents [123].
    - The open-source Credential Daemon [124].
- **AWS Continuum expansions (1 Dec) [83][84][85][86][87].** Continuum itself went GA in October 2026.
  - Continuum for agents (gated preview) discovers agents across AWS, Azure and Google Cloud, including unregistered ones.
  - Continuum for threats (gated preview) runs autonomous investigations and can quarantine credentials or isolate EC2 instances.
  - Continuum for software supply chain (preview) blocks malicious packages and MCP servers.
  - Continuous penetration testing and threat modelling are GA. The pen-testing product is "formerly AWS Security Agent" (REBRAND).
  - AWS-CLAIMs: more than 400 trillion network flows analysed per day, and more than 195,000 malicious-package reports contributed to OpenSSF (over 80% of the database) [87].
  - The service uses Anthropic and OpenAI cyber models [1].
- **AWS Greenlight (preview) [88].** Automated-reasoning rules enforced outside the agent. Delta "plans to use" it. Primarily in the sibling's scope.
- **AWS Assurance GA [89].** Continuous compliance evidence across 15+ frameworks and 4,000+ controls, with agents in scope.
- **Security Hub extends to Google Cloud (17 Nov; materiality high for Google) [90].** Covers posture, vulnerability and exposure management for GCP VMs, Artifact Registry, Cloud Run and identities. Azure was already supported.
- **AWS WAF AI-endpoint discovery and protection [91].** Covers LLM, MCP and A2A endpoints.
- **ACM plans [92].** ACM plans add central management, and public certificates are now free, including exportable ones.
- **MadPot research [116].** AWS-CLAIM: exploit attempts against AI software rose about 800% from Q1 to Q3 2026, and median time-to-first-exploit fell to 107 minutes.

## 9. Observability and operations

- **AWS Ops Agent [93][94].** AWS DevOps Agent has been renamed AWS Ops Agent, and AWS FinOps Agent is now Ops Agent for FinOps (REBRAND-REPACKAGE). New capabilities include cross-team "constellations", code-change risk analysis (GA), directed mitigation and a networking agent (preview).
- **CloudWatch Omni [95][96].** Adds agent experiments as CI gates, agent cost (preview), SLOs, Azure telemetry, Observations (preview) and OpenTelemetry profiles.
- **Systems Manager [97].** Automation runbooks now act on Azure and Google Cloud.
- **AI cost governance in Billing [98].** A free AI cost dashboard and AI budgets. Blocking new spend works only for Bedrock at account level at launch.
- **Multicloud Placement Advisor [99].** An open-source tool for deciding which provider each workload should run on.
- **SageMaker HyperPod infrastructure [100][101].** NVIDIA Dynamo for disaggregated prefill/decode inference on GPUs, and a Global Inference Gateway across clusters and Regions.

## 10. Serverless, containers and developer tools

- Lambda durable functions can orchestrate MicroVMs for agent-generated code [102].
- EKS Auto Mode can rightsize pods (preview) [103].
- ECR Public now sells premium images.
- Elastic Load Balancing for Envoy is GA.
- AWS Amplify was reintroduced on 30 Nov as a full-stack platform with a free basic plan; it is mostly in the sibling's scope [104].

## 11. Hybrid, sovereign and regions

- **AWS European Sovereign Cloud (Brandenburg, launched about Jan 2026) [105][106][107].** Gained CloudFront, second-generation Outposts racks, Managed Prometheus and Transcribe. No AI-accelerator or Bedrock availability in the sovereign cloud was found in the window.
- **Edge footprint.** Local Zone in Bogotá is GA [108], and second-generation Outposts racks can now attach to Osaka [109].
- **No new AWS Region was launched or announced.** AWS lists 39 Regions and 124 Availability Zones, with Saudi Arabia and Chile pending [110][111].
- **JAPAC items were service roll-outs only:**
  - Graviton5 in Seoul and Sydney.
  - OpenSearch vectors and Memory in Tokyo.
  - The Aurora cluster-groups preview in Tokyo, Malaysia and Thailand.
  - Outposts in Osaka.
  - An IBM–AWS APAC centre of excellence [122].

## 12. Partners and marketplace (partner keynote, 2 Dec)

- **Forward Deployed Engineering Competency [112].** Launched with 22 partners, building on a $1B FDE investment. AWS-CLAIM: engagements reach production in 45–90 days. There is also a joint AWS–OpenAI FDE offer [37].
- **AWS Marketplace [113][114][115][1]:**
  - Agent mode can assess, buy and deploy products.
  - Data-as-a-Service is a new product type.
  - Express Checkout lets businesses without an AWS account buy SaaS.
  - About 6,000 agents and tools are listed (AWS-CLAIM).
  - Salesforce cites more than $8B of Marketplace sales (OTHER-CLAIM).

## 13. Sustainability, quantum and IoT

- **Wood keynote commitments (AWS-CLAIM via secondary reports) [9][10]:**
  - Cut electricity carbon intensity 65% by 2030 against 2019. This is an intensity target, not an absolute one.
  - More than 70 water-replenishment projects.
  - More than $1B for data-centre communities.
- **Quantum and IoT.** No quantum-hardware news. Braket and IoT Core changes were minor [117].

---

## Top 10 for AI competitiveness (judgement; see JSON `why_it_matters`)

1. **Trainium4 targets raised, with a date (H2 2027).** It anchors the OpenAI and Anthropic multi-GW commitments, although no absolute specs are published [3][4].
2. **Trainium3SR.** In-house disaggregated decode; limited preview and almost no specs [3][12].
3. **P7-VeraRubin and P7-Rubin GA on launch day,** in two US Regions and through Capacity Blocks only [14][15].
4. **AI Factories with Claude and OpenAI on-premises.** Two frontier model families in customer data centres; no named production customer [35][36].
5. **Nitro v7 and EFAv5.** 4x network offload per card, underpinning GPU and Trainium scale-out [3].
6. **ElastiCache distributed KV cache.** Better economics for self-hosted open-weight inference on GPUs [56].
7. **DuckDB as the analytics engine, plus Redshift zero-setup.** Aimed squarely at BigQuery's serverless simplicity [68][70].
8. **IAM for agents.** Agent identity built into the dominant cloud authorisation system [79].
9. **Continuum expansions.** Autonomous security operations, with agent discovery that extends into Google Cloud [83][87].
10. **Multicloud control-plane push.** Security Hub, Systems Manager, CloudWatch Omni, Credential Broker and Interconnect all now reach into GCP and Azure [90][97][95][81][43].

## What AWS got right (neutral reading)

- **Concrete dates and specs.**
  - P7 shipped GA on day one, with full spec sheets [15].
  - Trainium4 carries a dated delivery window and AWS raised its own targets publicly [3].
  - Most storage, database and analytics launches came with prices, Regions and GA status in primary posts.
- **Credible inference economics across layers.**
  - Silicon: Trainium3SR.
  - Caching: the ElastiCache KV tier.
  - Serving: HyperPod with Dynamo, and Lambda GPUs.
  - Storage: the S3 read-rate increase and S3 Vectors.
  Together these show a system-level approach rather than a chip-only one.
- **Pragmatic openness.** DuckDB, ExtendDB, catalog federation with Snowflake and Databricks, and multicloud operations tooling all lower switching-cost objections.

## Weak points and open questions

- **Missing silicon numbers.** Trainium3SR and Trainium4 have no absolute specs, and Trainium3SR has no price.
- **Unverified benchmark.** The ">2x tokens/$ vs GB300" claim is not independently verified [13].
- **Limited Rubin footprint.** One Region per P7 SKU, and Capacity Blocks only.
- **Rebrand churn.** Security Agent became Continuum for penetration testing; DevOps Agent became Ops Agent.
- **Overlapping products.** AWS now has two agent-memory products (OpenSearch Memory and AgentCore Memory).
- **No geographic or sovereign-AI expansion news.** Many keynote metrics (chips every 14 s, $25B run rate, build times) are AWS-CLAIMs without independent verification.

## Biggest surprises

1. AWS's first decode-specific chip, built in-house only months after the Cerebras decode partnership.
2. DuckDB replacing the Trino lineage as AWS's analytics engine.
3. The breadth of AWS tooling that manages Google Cloud resources.
4. An open-source DynamoDB-compatible adapter that runs outside AWS.
5. No standalone DeSantis or Vogels keynote.

## Gaps (summary; full list in JSON)

- **Search budget.** The web-search budget ran out, so independent press could not be searched systematically, and DCD returned HTTP 403.
- **Silicon unknowns.** No Trainium3SR or Trainium4 absolute specs; no P7 on-demand pricing.
- **Missing primary sources.** None found for the shuffle box, the build-time claims or the 65% carbon target.
- **Partner keynote.** Content was only partly captured.
- **Missing 3 Dec posts.** No What's New posts dated 3 Dec had appeared at retrieval.
- **Google equivalents.** Left to the Google research agent.

---

## Sources

1. AWS re:Invent 2026: AI innovations, AWS news and launches (News Briefing). Amazon. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates (updated 2026-12-03)
2. AWS re:Invent 2026: dates, keynotes, sessions. Amazon. https://www.aboutamazon.com/news/aws/what-is-aws-reinvent (accessed 2026-12-05)
3. Amazon unveils Trainium3SR, a faster AI inference chip, plus new Trainium, Graviton, and Nitro advancements. Amazon. https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip (2026-12-01)
4. AWS Trainium product page. AWS. https://aws.amazon.com/ai/machine-learning/trainium/ (accessed 2026-12-05)
5. Amazon EC2 Trn3 instances. AWS. https://aws.amazon.com/ec2/instance-types/trn3/ (accessed 2026-12-05)
6. AWS builds for more ambitious agents. AWS News Blog. https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/ (2026-12-01)
7. Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman. The Singju Post. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/ (accessed 2026-12-05)
8. 31 Announcements from Matt Garman's AWS re:Invent 2026 Keynote. Logicata. https://www.logicata.com/blog/31-announcements-aws-reinvent-2026-keynote/ (accessed 2026-12-05)
9. AWS re:Invent 2026 Tech Innovations Keynote. Cloudelligent. https://cloudelligent.com/blog/ai-agent-infrastructure-reinvent-2026-keynote (accessed 2026-12-05)
10. Amazon.com Speeds Data Center Builds, Boosts Trainium4 AI Chip Target at AWS re:Invent. MarketBeat via TradingView. https://www.tradingview.com/news/marketbeat:3fac0dc2d094b:0-amazon-com-speeds-data-center-builds-boosts-trainium4-ai-chip-target-at-aws-re-invent/ (2026-12-03)
11. AWS Trainium4 re:Invent update: what the figures mean. Neoteo. https://www.neoteo.com/en/awss-trainium4-figures-vary-by-precision-format (accessed 2026-12-05)
12. Analysis: Amazon Trainium3SR Brings Fast Decode In-House, Months After Cerebras Deal. i10x. https://i10x.ai/news/analysis-amazon-trainium3sr-sram-decode-chip-cerebras (2026-12-02)
13. InferenceX (page self-describes as an unofficial copy). https://inferencex.semianalysis.com/ (accessed 2026-12-05)
14. Amazon EC2 P7-VeraRubin UltraServers and P7-Rubin instances are now generally available. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-p7-verarubin-rubin-available/ (2026-12-01)
15. Amazon EC2 P7 instances. AWS. https://aws.amazon.com/ec2/instance-types/p7/ (accessed 2026-12-05)
16. AWS and NVIDIA to Deliver 2 Million Additional GPUs and Next-Generation Infrastructure for Agentic and Physical AI. NVIDIA Newsroom. https://nvidianews.nvidia.com/news/aws-and-nvidia-to-deliver-2-million-additional-gpus-and-next-generation-infrastructure-for-agentic-and-physical-ai (2026-08-26)
17. AWS and NVIDIA to deploy 2 million more GPUs in 2027-2028, bringing Vera CPUs and custom NVHBM to Trainium. StorageReview. https://www.storagereview.com/news/aws-and-nvidia-to-deploy-2-million-more-gpus-in-2027-2028-bringing-vera-cpus-and-custom-nvhbm-to-trainium (2026-08-27)
18. AWS Graviton5 (published 2025-12-04, updated 2026-06-10). Amazon. https://www.aboutamazon.com/news/aws/aws-graviton-5-cpu-amazon-ec2 (2026-06-10)
19. Amazon EC2 C9gn instances powered by AWS Graviton5 now in preview. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/ec2-c9gn-instances-preview/ (2026-12-01)
20. Amazon EC2 C9g instances. AWS. https://aws.amazon.com/ec2/instance-types/c9g/ (accessed 2026-12-05)
21. Introducing memory-optimized Amazon EC2 X9g and X9gd instances. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/memory-optimized-ec2-x9g-x9gd-instances/ (2026-12-01)
22. Introducing High-Frequency Graviton5-based Amazon EC2 X9gdz instances. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/high-frequency-graviton5-ec2-x9gdz/ (2026-12-01)
23. Introducing storage-optimized Amazon EC2 I9g and I9ge instances. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-i9g-and-i9ge-instances/ (2026-12-01)
24. Introducing Amazon EC2 T9g instances based on Graviton5. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/ec2-t9g-instances-ga/ (2026-11-20)
25. Amazon EC2 M9g instances now available in additional regions. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ec2-m9g-instances-additional-regions/ (2026-11-25)
26. Announcing Amazon EC2 M9i instances (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/ec2-m9i-instances-preview/ (2026-11-29)
27. Announcing new Amazon EC2 compute optimized C9a instances (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/ec2-c9a-instances-preview/ (2026-11-29)
28. Announcing Amazon EC2 High Memory U8inh instances. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ec2-high-memory-u8inh-instances/ (2026-11-29)
29. Amazon EC2 M6 and Amazon EC2 M5 Pro Mac instances now in preview. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/ec2-m6-m5-pro-mac-preview/ (2026-12-01)
30. Announcing metal size for Amazon EC2 G7 instances. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-g7-metal-size/ (2026-11-23)
31. Amazon EC2 Capacity Blocks for ML now supports search across multiple instance types and AWS Regions. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/ec2-capacity-blocks-ml-flex-search/ (2026-11-23)
32. AWS Lambda adds support for GPU instances on Lambda Managed Instances. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-lambda-gpu-managed-instances/ (2026-11-18)
33. AWS announces gated preview of Amazon EC2 at the edge. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/announces-amazon-ec2-at-the-edge-preview/ (2026-11-29)
34. Introducing AWS Nitro Sandboxes on Amazon EKS, ECS and EC2. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/nitro-sandboxes-eks-ecs-ec2/ (2026-11-09)
35. AWS AI Factories now bring Anthropic and OpenAI models to customers' own data centers. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/ (2026-12-02)
36. AWS and Anthropic extend partnership to help even more organizations expand their use of AI. Amazon. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents (2026-12-02)
37. AWS and OpenAI partner to help enterprises secure, build, and scale AI. Amazon. https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai (2026-12-01)
38. OpenAI and Amazon Announce Strategic Partnership. Business Wire. https://www.businesswire.com/news/home/20260227557827/en/OpenAI-and-Amazon-Announce-Strategic-Partnership (2026-02-27)
39. Amazon announces $5B Anthropic investment, up to $20B more. Amazon. https://www.aboutamazon.com/news/company-news/amazon-invests-additional-5-billion-anthropic-ai (2026-04-20)
40. Blackstone Digital Infrastructure Trust, Form 8-K Exhibit 99.1. SEC EDGAR. https://www.sec.gov/Archives/edgar/data/0002100161/000119312526461954/d115778dex991.htm (2026-11-16)
41. Amazon data center communities: what's happening near data centers across the US in 2026. Amazon. https://www.aboutamazon.com/news/aws/amazon-data-centers-locations-news (2026-12-04)
42. Amazon launches Discovery Labs to find new materials faster. Amazon. https://www.aboutamazon.com/news/aws/amazon-discovery-labs-ai-robotics-materials-research (2026-12-01)
43. AWS announces general availability of AWS Interconnect - multicloud connectivity with Microsoft Azure. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-announces-AWS-interconnect-multicloud-azure-ga/ (2026-11-17)
44. AWS Interconnect - last mile is now generally available with AT&T. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/interconnect-last-mile-ga-att/ (2026-11-30)
45. Amazon VPC, AWS Transit Gateway, and AWS Cloud WAN now offer a 99.999% availability SLA for cross-Region traffic. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/vpc-tgw-cloudwan-99999-sla/ (2026-11-17)
46. AWS Network Firewall introduces automated Internet firewall (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/network-firewall-automated-internet/ (2026-11-20)
47. Amazon EBS announces Adaptive Volumes. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/ebs-adaptive-volumes (2026-11-30)
48. Amazon EBS now supports multi-Availability Zone volumes. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/ebs-multi-az-volumes (2026-11-30)
49. Amazon S3 Vectors now supports hybrid search. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/s3-vectors-hybrid-search/ (2026-11-16)
50. Amazon S3 Tables now support writing rows directly into Apache Iceberg tables. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-direct-streaming-ingestion/ (2026-11-29)
51. Amazon S3 increases the read request rate for general purpose buckets by up to 2x. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-increases-read-request-rate/ (2026-11-20)
52. Amazon S3 Files now supports mounting from agents outside your VPC. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-files-mount-agents-outside-vpc/ (2026-11-29)
53. Amazon S3 now supports setting S3 Intelligent-Tiering as the default storage class. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-intelligent-tiering-default-storage-class/ (2026-11-29)
54. Amazon FSx for NetApp ONTAP launches a new generation of file systems. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-fsx-for-netapp-ontap-third-generation/ (2026-11-20)
55. AWS Backup now protects on-premises and self-managed workloads. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-backup-on-premises-self-managed-workloads/ (2026-11-29)
56. Amazon ElastiCache now supports distributed KV caching for self-hosted LLM inference. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/announcing-distributed-kv-caching-for-self-hosted-llms-with-amazon-elasticache/ (2026-11-18)
57. Amazon OpenSearch Service now supports trillion-scale vector search. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/opensearch-trillion-scale-vectors/ (2026-11-29)
58. Amazon OpenSearch Memory is now generally available. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-opensearch-memory-generally-available/ (2026-11-18)
59. Amazon DynamoDB vector search now supports new inline filter operators. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/dynamodb-vector-filters/ (2026-11-20)
60. Amazon Neptune introduces Neptune Graph Sessions. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-neptune-graph-sessions-generally-available (2026-11-27)
61. Amazon Aurora DSQL now supports multi-Region peering across continents. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aurora-dsql-intercontinental-multi-region-clusters/ (2026-11-19)
62. Amazon Aurora DSQL now delivers up to 50% higher write throughput. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aurora-dsql-higher-write-throughput/ (2026-11-19)
63. Announcing database branching for Amazon Aurora PostgreSQL (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-branching-preview/ (2026-12-02)
64. Announcing database cluster groups for Amazon Aurora MySQL (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/announcing-database-cluster-groups-amazon-aurora-mysql-preview/ (2026-12-02)
65. Announcing data groups to simplify multi-tenancy in Amazon Aurora (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-aurora-data-groups/ (2026-12-02)
66. Aurora PostgreSQL now supports integration with Amazon S3 Tables (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-s3-tables-preview/ (2026-12-02)
67. AWS announces ExtendDB 1.0. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-extenddb-1-0/ (2026-11-18)
68. Amazon Athena powered by DuckDB, now available in preview. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb (2026-12-01)
69. AWS goes all in on DuckDB to power analytics for the agentic era. Amazon. https://www.aboutamazon.com/news/aws/amazon-athena-duckdb-faster-analytics-queries (2026-12-01)
70. Amazon Redshift Serverless now lets you run SQL within seconds with no setup. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/redshift-serverless-express-configuration/ (2026-12-01)
71. Amazon Redshift extension for DuckDB brings warehouse scale to local SQL. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-redshift-duckdb-extension/ (2026-12-01)
72. AWS Context is now generally available. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/ (2026-12-01)
73. AWS Context now generally available with free graph creation. Amazon. https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation (2026-12-01)
74. AWS Glue Data Catalog now supports automatic metadata ingestion, annotation, and semantic search. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-semantic-search/ (2026-11-29)
75. AWS Glue Data Catalog adds Snowflake and Databricks integrations for search and query. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-third-party-catalog-integrations/ (2026-11-29)
76. AWS Glue 6.1 delivers up to 40% lower costs. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-61-lower-costs-lineage-iceberg/ (2026-11-29)
77. Amazon EMR Serverless introduces Flex execution. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-emr-serverless/ (2026-11-17)
78. Amazon Redshift now supports multi-statement transactions, conflict resolution, and time travel for Apache Iceberg. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/redshift-time-travel-multi-statement (2026-11-16)
79. AWS IAM announces support for agent and workload identity (preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/ (2026-12-01)
80. Amazon EKS announces support for agent and workload identity (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/eks-supports-iam-for-agents-preview/ (2026-12-01)
81. AWS announces the public preview of AWS IAM Credential Broker. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-iam-credential-broker-preview/ (2026-11-29)
82. AWS STS announces GetScopedCredentials. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/sts-getscopedcredentials/ (2026-11-19)
83. Introducing AWS Continuum for agents (Gated Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-continuum-for-agents-gated-preview/ (2026-12-01)
84. Introducing AWS Continuum for threats (Gated Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-continuum-for-threats-gated-preview/ (2026-12-01)
85. Introducing AWS Continuum for software supply chain (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/continuum-software-supply-chain-preview/ (2026-12-01)
86. AWS Continuum for penetration testing: continuous penetration testing and threat modeling now generally available. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/continuum-continuous-pentest-ga/ (2026-12-01)
87. AWS is making a higher standard of security possible. AWS News Blog. https://aws.amazon.com/blogs/aws/aws-is-making-a-higher-standard-of-security-possible/ (2026-12-01)
88. AWS Greenlight (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview (2026-12-01)
89. Announcing AWS Assurance. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-assurance-ga/ (2026-12-01)
90. AWS Security Hub extends unified security management to Google Cloud Platform. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/security-hub-gcp/ (2026-11-17)
91. AWS WAF announces automated discovery and protection for LLM, MCP, and A2A endpoints. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/waf-ai-endpoint-discovery-protection/ (2026-11-23)
92. AWS Certificate Manager announces Essentials and Pro plans. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-certificate-manager-essentials-pro-plans/ (2026-11-29)
93. AWS Ops Agent adds constellations for cross-team incident response. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-constellations/ (2026-12-02)
94. AWS Ops Agent code change risk analysis is now generally available. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/ops-agent-code-change-analysis/ (2026-12-02)
95. Amazon CloudWatch Omni now includes agent experiments, agent cost, and SLOs. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/cloudwatch-omni-agent-observability-v2/ (2026-12-01)
96. Observations in Amazon CloudWatch for proactive incident detection (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-observations-preview/ (2026-11-29)
97. AWS Systems Manager Automation now automates operational tasks in Azure and Google Cloud. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/systems-manager-multicloud-automation/ (2026-11-23)
98. AWS announces AI cost governance in AWS Billing and Cost Management. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/ (2026-12-01)
99. AWS announces the Multicloud Placement Advisor. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/multicloud-placement-advisor/ (2026-11-29)
100. Amazon SageMaker HyperPod Inference now supports NVIDIA Dynamo. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/sagemaker-hyperpod-nvidia-dynamo/ (2026-11-17)
101. Amazon SageMaker HyperPod introduces Global Inference Gateway. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/sagemaker-hyperpod-global-gateway/ (2026-11-20)
102. AWS Lambda now supports orchestrating MicroVMs with Lambda durable functions. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/lambda-durable-microvm/ (2026-11-25)
103. Amazon EKS Auto Mode now rightsizes Pods (Preview). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/eks-auto-mode-pod-rightsizing-preview/ (2026-11-17)
104. Reintroducing AWS Amplify for web apps that go live in under a minute. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/reintroducing-aws-amplify-for-web-apps/ (2026-11-30)
105. Amazon CloudFront is now available in the AWS European Sovereign Cloud. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/cloudfront-european-sovereign-cloud (2026-11-23)
106. Second-generation AWS Outposts racks now supported in the AWS European Sovereign Cloud (Germany) Region. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-outposts-thf-european-sovereign/ (2026-11-19)
107. AWS European Sovereign Cloud. AWS. https://aws.eu/ (accessed 2026-12-05)
108. Announcing the general availability of a new AWS Local Zone in Bogotá, Colombia. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-local-zone-bogota-colombia/ (2026-11-20)
109. Second-generation AWS Outposts racks now supported in the AWS Asia Pacific (Osaka). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-outposts-racks-osaka/ (2026-11-20)
110. AWS Global Infrastructure: Regions and Availability Zones. AWS. https://aws.amazon.com/about-aws/global-infrastructure/regions_az/ (accessed 2026-12-05)
111. Amazon Press Center: AWS press releases. Amazon. https://press.aboutamazon.com/aws (accessed 2026-12-05)
112. AWS introduces Forward Deployed Engineering Competency for Services Partners. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/fde-competency-services-partners/ (2026-11-29)
113. AWS Marketplace agent mode now helps you assess, buy, and deploy solutions. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace/aws-marketplace-agent-mode-expansion (2026-11-19)
114. Announcing Data as a Service for AWS Marketplace. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace-data-as-a-service/ (2026-11-19)
115. AWS Marketplace now offers Express Checkout for buyers without an AWS account. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace-express-checkout/ (2026-11-19)
116. New AWS research shows that AI systems are the fastest-growing target for threat actors. Amazon. https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence (2026-12-03)
117. Amazon Braket adds PAUSED device status. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/braket-new-device-state/ (2026-11-18)
118. AWS What's New directory API (whats-new-v2), 600 posts 30 Oct to 4 Dec 2026. AWS. https://aws.amazon.com/api/dirs/items/search?item.directoryId=whats-new-v2&sort_by=item.additionalFields.postDateTime&sort_order=desc&size=100&item.locale=en_US (accessed 2026-12-05)
119. AWS Glue now offers AWS Graviton-based workers. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-graviton-processors-lower-costs/ (2026-11-29)
120. AWS Lambda now supports a 30-minute timeout for on-demand Event Functions. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-lambda-30-minute-ondemand-event-functions/ (2026-11-19)
121. Amazon Kinesis Data Streams announces queues. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/kinesis-data-streams-queues/ (2026-11-17)
122. IBM and AWS Launch APAC Center of Excellence. Amazon Press Center. https://press.aboutamazon.com/aws/2026/12/ibm-and-aws-launch-apac-center-of-excellence-to-help-enterprises-scale-ai-and-modernize-core-systems (2026-12-03)
123. AWS Sign-In now supports Enterprise-Managed Authorization for AI agents. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-sign-in-ema-idjag/ (2026-11-17)
124. AWS announces preview of AWS Credential Daemon. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-credential-daemon/ (2026-12-01)
125. Amazon S3 Metadata removes the monthly fee for live inventory tables. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-metadata-removes-monthly-fee-live-inventory-tables/ (2026-11-29)
126. Amazon S3 now supports reading parts of multipart uploads in progress. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-supports-reading-parts-multipart-uploads/ (2026-11-29)
127. Amazon EC2 C9g instances are now available in additional regions. AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ec2-c9g-instances-additional-regions/ (2026-11-25)
128. Amazon EC2 M9gd instances are now available in Asia Pacific (Seoul). AWS What's New. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ec2-m9gd-asiapacific-seoul/ (2026-11-25)
