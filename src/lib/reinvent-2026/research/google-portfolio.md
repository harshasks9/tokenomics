# Google Cloud + Google DeepMind AI portfolio — inventory as of 2026-12-05

Agent id: `google-portfolio`. Independent analysis from public sources only. Labels: FACT / GOOGLE-CLAIM / OTHER-CLAIM / INDEPENDENT / ESTIMATE / HYPOTHESIS, with confidence H/M/L. Only shipped capability is credited; roadmap items are marked as such.

**Naming note (FACT, H).** On 2026-04-22 Vertex AI was folded into **Gemini Enterprise Agent Platform** ("Agent Platform"). Vertex AI Studio became Agent Studio, Agent Engine became **Agent Runtime**, and Agent Builder Sessions/Memory Bank became Agent Platform Sessions/Memory Bank [7]. The legacy Vertex AI release-notes page stops at 2026-05-26 [8]. Gemini Enterprise (formerly Agentspace) is now marketed as "Gemini for business" (cloud.google.com/gemini-enterprise redirects to cloud.google.com/gemini) [39]. NotebookLM Enterprise became "Gemini Notebook Enterprise" and then "Gemini Notebook for business" (2026-11-12) [35]. Older names appear below only for orientation.

**Method and limits.** Most facts come from Google pricing pages, product docs and release notes fetched on 2026-12-05, plus Alphabet's SEC 8-K exhibits. Partway through, the shared web-search budget for this run ran out. After that only known URLs were fetched directly, so some items (Workspace seat prices, LMArena, SWE-bench, Jules) could not be verified. They are listed under Gaps.

---

## Executive read-out

- **Shipping and strong.** The Gemini 4 family has been released fast: Argon (2026-09-30), Carbon (10-28), Hydrogen (11-12 GA on Agent Platform), Neon (11-18 GA) and Gemini 4 Live (12-02/03, Gemini API). Each text model has a 1M-token unified context and long decodes up to 1M output tokens [3][4][6][7]. List prices undercut frontier Claude on Vertex at the high end. Neon is $3/$15 per 1M tokens, against $8/$40 for Claude Fable 5.2 and $4/$20 for Opus 5.5 on the same platform [1][2]. Google Cloud revenue reached $30.7B in Q3 2026 (+103% y/y) with a 36% operating margin, and first-party APIs process about 32B tokens/min [31][32].
- **Gated, preview or missing.** Gemini 4 Neon is GA but documented as "available to verified enterprise customers in select regions", with only the global, us and eu endpoints [6]. Gemini 3.1 Pro has been in Preview since 2026-02-19 [5][8]. The 8th-gen TPUs (8t, 8i, 8tx, 8i Max) have no public price or zone [13][14][19]. Ironwood public zones exist only in us-central1 [14]. A5X (Vera Rubin) and A4X Max are reservation-only [15]. Gemini 4 Live is not listed on Agent Platform [5]. The Provisioned Throughput latency SLA names only Gemini 2.5 models [9].
- **Surprises.** Gemini Code Assist stopped selling on 2026-10-09 and is being sunset in favour of Google Antigravity (app, CLI, IDE extensions, SDK). Gemini CLI users are told to migrate to the Antigravity CLI [36][38]. Gemini 4 Argon was deprecated on the Gemini API about 10 weeks after launch [4]. Introductory prices doubled on 2026-12-01 for Argon and Carbon, and Flash 3.6–3.8 prices double on 2027-01-01 [1][3]. TPUs are now sold and placed in customer and third-party data centres, with Oracle and Crux AI named [32].

---

## 1. Silicon and infrastructure

### TPUs on Google Cloud (public price sheet, per chip-hour, USD) [13][14]

| Generation | Public zones (2026-12-02) | On-demand | DWS Flex-start | DWS Calendar | 1-yr CUD | 3-yr CUD | Status |
|---|---|---|---|---|---|---|---|
| Ironwood (TPU7x) | us-central1-ai1a, us-central1-c only (pricing page also lists europe-west2 London at $13.20) | $12.00 (us-central1) | $6.00 | $8.40 | $8.40 | $5.40 | GA. GA date conflicts: Google announced GA on 2025-11-06 [52]; one independent tracker gives 2026-03-31 [19] (M) |
| Trillium (v6e) | us-central1/us-east1/us-east5/us-south1, europe-west4, asia-northeast1, southamerica-west1 | $2.70 (US) to $3.24 (Tokyo) | $1.35 | $1.89 | $1.89 | $1.22 | GA |
| v5p | us-central1, us-east5, europe-west4 | $4.20 | $2.10 | $2.94 | $2.94 | $1.89 | GA |
| v5e | us-central1, us-south1, us-west1, us-west4, europe-west4 | $1.20 to $1.56 | $0.60 | $0.84 | $0.84 | $0.54 | GA |
| TPU 8t / 8i | none published | not published | — | — | — | — | ANNOUNCED-DATED: "generally available later this year" (said 2026-04-22) [16]; not on price sheet or zone list at 2026-12-05 (FACT, H) |
| TPU 8tx / 8i Max | none | not published | — | — | — | — | ANNOUNCED-UNDATED (2026-11-09) [17][18] |

- **Ironwood specs (GOOGLE-CLAIM, M, from 2025 launch material).** Superpods of 9,216 chips. 4x per-chip performance versus v6e and 10x peak versus v5p [52].
- **TPU 8t (GOOGLE-CLAIM).** Superpod of 9,600 chips with 2 PB shared HBM, about 121 EFLOPS per superpod, about 3x Ironwood compute per pod, and up to 2x perf/watt. Google targets >97% goodput and near-linear scaling to 1M chips with the Virgo network [16][21].
- **TPU 8i (GOOGLE-CLAIM).** 288 GB HBM, 384 MB on-chip SRAM (3x prior), 19.2 Tb/s interconnect, Boardfly topology with 1,152-chip pods, and "80% better perf/$" for inference [16][21].
- **TPU 8tx and 8i Max (announced 2026-11-09).** 8tx pairs TPU 8t with AMD EPYC hosts for confidential inference. 8i Max puts two 8i dies in one package, which Google says doubles compute, SRAM and HBM bandwidth. No GA date or price has been given (OTHER-CLAIM/INDEPENDENT, M) [17][18].
- **Independent read (INDEPENDENT, M).** None of the four 8th-gen systems had a public hourly price as of 2026-11-22 [19].
- **TPU placement outside Google Cloud (GOOGLE-CLAIM, H that it was said).** On the Q3 call Google said "TPU systems are now being placed in customers' own data centres and in third-party facilities" and named new partnerships with Oracle and Crux AI (a Google/Blackstone TPU cloud venture). It cited nearly 100 TPU customers (100+ "significant" in Q&A) and inventory of $13.3B, up from $2.4B, driven by TPU system builds [32]. The Q3 8-K says TPU system sales were "a meaningful contributor" to Cloud revenue growth (FACT, H) [31].
- **Meta TPU leases (INDEPENDENT, L–M).** Bloomberg, as reported 2026-12-03, says Meta is *nearing* two deals: about 375 MW of TPU capacity leased from Crux AI, plus a similar-sized Google Cloud deal. Neither was signed as of the reports [33].
- **Anthropic.** Google describes Anthropic as a TPU partner "both directly and via Broadcom" (GOOGLE-CLAIM) [32]. The 2025 Ironwood material says up to 1M TPUs and more than 1 GW in 2026 (GOOGLE-CLAIM, M) [52].

### NVIDIA GPU instances [15][20]

| Series | GPU | Consumption | Status |
|---|---|---|---|
| A5X (bare metal) | Vera Rubin NVL72; 4 Rubin GPUs / 1,152 GB HBM4 per a5x-highgpu-4g-metal | Capacity-block future reservations only; "contact your account team" | Documented. NVIDIA said on 2026-10-21 that the first instances were live with one customer and GA was planned for November 2026. Broad self-serve availability is not evidenced (LIMITED-AVAILABILITY, M) |
| A4X Max (bare metal) | GB300 NVL72 | Capacity blocks only | GA/shipping (FACT, M) |
| A4X | GB200 NVL72 | Capacity blocks only | GA |
| A4 | B200 | Reservations, Flex-start, Spot | GA |
| A3 Ultra / Mega / High / Edge | H200 / H100 | Reservations, Flex-start, Spot | GA |
| G4 | RTX PRO 6000 | Includes on-demand | GA |

- Unreserved on-demand capacity is **not available** for A5X, A4X Max, A4X, A4, A3 Ultra, or for A3 High below 8 GPUs (FACT, H) [15].
- Google plans to scale Vera Rubin to "as many as 960,000 Rubin GPUs across multiple sites" (GOOGLE-CLAIM/OTHER-CLAIM, M) [20].
- Next '26 also announced: Axion N4A GA; the Virgo Network; Managed Lustre at 10 TB/s (GOOGLE-CLAIM); "AI zones" (specialised accelerator zones within about 5 ms of standard zones) [14][21].
- **Dynamic Workload Scheduler.** Flex-start gives 50% off on-demand TPU rates, and Calendar mode gives 30% off on the price sheet (FACT) [13].
- **Capacity (GOOGLE-CLAIM, H that it was said).** Google says it is "supply constrained". Third-party capacity came online at the end of Q3, with near-term Cloud margin headwinds expected. Q3 capex was $51.4B and 2026 guidance is $195–205B [32].

## 2. Models

### Gemini line-up on Agent Platform and the Gemini API (list prices per 1M tokens, global endpoint, ≤200K context)

| Model | Status (Agent Platform) | Context / max output | Input / output | Cached read | Notes |
|---|---|---|---|---|---|
| Gemini 4 Carbon | GA 2026-11-10 [7] | 1,048,576 unified / up to 1M (long decode) | $4.00 / $20.00 from 2026-12-01 (was $2/$10 intro) | $0.20 | Strongest Gemini (GOOGLE-CLAIM). Cyber variant allowlisted via Fairwind. Implicit caching only [1][3][24][25] |
| Gemini 4 Neon | GA 2026-11-18, but "verified enterprise customers in select regions"; global/us/eu only [6] | 1M unified; 65,536 per foreground segment; up to 1M with continuation tokens | $3.00 / $15.00 | $0.15 | Cache write $3.75 from 2027-01-12. Temperature/top-p fixed. Tuning not supported. PT at 345 tok/s per GSU [1][6][7] |
| Gemini 4 Hydrogen | GA 2026-11-12 | 1M unified | $1.50 / $7.50 | $0.075 | Has a free tier on the Gemini API [3]. PT at 685 tok/s per GSU [7] |
| Gemini 4 Argon | GA 2026-10-13 on Agent Platform. **Deprecated on the Gemini API**: from 2026-12-15 requests auto-route to Carbon at Carbon rates [4] | 1M | $4.00 / $20.00 from 12-01 | $0.20 | Launched 2026-09-30 [23] |
| Gemini 4 Live / Live Translate | Gemini API only (launched about 2026-12-02/03); **not listed on Agent Platform models page** (2026-12-04) [4][5][28] | 128K / 64K (Live); 16K (Translate) | Live: $0.75 text in, $3.00 audio in ($0.005/min), $4.50 text out, $12.00 audio out | — | Claimed 0.39 s to first audio (secondary source, L) [28] |
| Gemini 3.8 Flash | GA 2026-09-02; tuning GA 11-20; also Canada/Japan regions | 1M | $0.75 / $3.75 intro to 2026-12-31, then $1.50 / $7.50 | $0.075 to $0.15 | Default CodeMender model [1][7] |
| Gemini 3.7 / 3.6 Flash | GA 2026-08-13 / 07-21 | 1M | same as 3.8 Flash | — | [1][7] |
| Gemini 3.5 Flash / Flash-Lite | GA 2026-05-19 / 07-21 | 1M | $1.50 / $9.00; $0.30 / $2.50 | $0.15; $0.03 | [1] |
| Gemini 3.1 Flash-Lite | GA 2026-05-07 | — | $0.25 / $1.50 | $0.025 | [1][7] |
| Gemini 3.1 Pro | **Preview** since 2026-02-19 | 1M | $2.00 / $12.00 (≤200K); $4 / $18 above | $0.20 | No GA "Pro" SKU in the 3.x line [1][5][8] |
| Gemini 2.5 Pro / Flash / Flash-Lite | GA; retirement date was set for 2026-10-16. 2.5 is restricted to prior users on the Gemini API [4][8] | 1M | $1.25 / $10; $0.30 / $2.50; $0.10 / $0.40 | — | Only models named in the PT latency SLA [9] |

Consumption modifiers (FACT, H) [1][3][7]:
- **Priority PayGo** costs 1.8x standard (e.g. Neon $5.40/$27).
- **Flex/Batch** is 50% off, and so is the **Deferred** tier, which went GA on 2026-11-16 with a 24-hour target window.
- **Non-global (regional or multi-region) endpoints** cost 10% more for GA Gemini 3+ models from 2026-07-01.
- **Long context above 200K** doubles the price on 3.1 Pro.
- **Grounding with Google Search/Maps**: 5,000 queries/month free, then $14 per 1,000 queries.

**Other first-party generative models on Agent Platform [1][5]:**
- **Images.** Nano Banana 2.1 ($30/1M image-output tokens, about $0.034–$0.113 per image). Gemini 3.1 Flash Image (Nano Banana 2). 3.1 Flash-Lite Image. 3 Pro Image (Nano Banana Pro, about $0.134–$0.24 per image). Imagen 4 / 4 Ultra / 4 Fast at $0.04 / $0.06 / $0.02 per image.
- **Video.** Veo 3.1 at $0.40/s with audio for 720p–1080p and $0.60/s for 4K. Veo 3.1 Fast. Veo 3.1 Lite (preview). **Gemini Omni 1.2 Flash** (video generation and editing, GA, $12 per 1M video-output tokens) replaced Veo 3.1 inside Gemini Enterprise on 2026-11-06 [35].
- **Music.** Lyria 3 / 3 Pro ($0.04 / $0.08 per clip or song). Lyria 3.5 is on the Gemini API [3].
- **Speech.** Gemini 3.8 Flash TTS and Flash-Lite TTS, GA 2026-10-26 [7]. Gemini 3.5 Transcribe / Transcribe Live. Gemini 3.5 Live Translate (70+ languages). Gemini 3.8 Live.
- **Embeddings.** Gemini Embedding ($0.15 per 1M tokens online) and Gemini Embedding 2, a unified multimodal model in Preview ($0.20 per 1M text tokens). EmbeddingGemma 2 (740M parameters, open) [27].
- **Agents and science.** Gemini Deep Research Agent ($2/$12 per 1M; $1/$6 deferred). CodeMender (security-fix agent, public preview from 2026-07-21, priced at the underlying model rate). AlphaEvolve. AlphaFold 3 ($2 per GPU-hour access fee, GA 2026-08-15). AlphaGenome (no allowlist from 2026-11-17).
- **Robotics and world models.** Gemini Robotics ER 2 (preview). Genie 4 (real-time world model, paid Gemini API) [3]. Gemini 4 Argon for Robotics [27].
- **Gemma (open).** Gemma 4 (26B A4B on MaaS at $0.15/$0.60; PT supported from 2026-05-11). Gemma 3/3n. MedGemma and others [1][5][7].
- **Computer use.** The computer-use tool went GA on 2026-10-30. Gemini 4 Hydrogen, Neon and Carbon support it natively. Computer Use and Shell sandboxes went GA on 2026-09-09 [6][7].

**Benchmarks.**
- GOOGLE-CLAIM: Carbon was "#1 on Artificial Analysis Intelligence Index v5.0 at 59" (2026-10-28) [24].
- Three weeks later Google described **Neon at 61 as "#3 overall"** on the same index, plus #1 on the AA Coding Agent Index (58.6), Terminal-Bench 4.1 at 65.2%, and SEC-bench Pro at 90.5% (GOOGLE-CLAIM, 2026-11-18) [26]. By Google's own account, then, Gemini did not hold #1 on the AA Intelligence Index after mid-November.
- Argon claims: DeepSWE v1.1 77.9%; AutomationBench 51.3% [23].
- INDEPENDENT (Artificial Analysis Capability Index, accessed 2026-12-05): Claude Fable 5.2 ranks #1 in 4 of 6 professional domains (Strategy, Healthcare, Engineering, Economics). Gemini 4 Neon (xhigh) ranks #1 in Finance and Legal and #2 elsewhere. Gemini 4 Carbon ranks 3rd–5th. GPT-6.2 Astra is generally 3rd–4th [49].
- LMArena (403) and SWE-bench (not parseable) could not be checked (see Gaps).

**Usage (GOOGLE-CLAIM, H that it was said).** First-party model APIs processed >16B tokens/min in Q1 2026 [29], 22B/min in Q2 [30] and ~32B/min in Q3, 4x+ y/y [31]. ESTIMATE: 32B/min × 60 × 24 × 30 ≈ 1.4 quadrillion tokens/month. Gemini app: 950M MAU in Q2 [30] and 1B users in Q3 [31]. Google says Argon's first-week developer usage ramped 3.5x faster than Gemini 3's [32].

## 3. Model platform (Agent Platform / Model Garden)

**Third-party MaaS catalogue (FACT, H; prices global per 1M input/output) [2][7]:**
- **Anthropic.** Claude Fable 5.2 ($8/$40), Opus 5.5 ($4 input per the table; table formatting is irregular, M), Sonnet 5.5 ($2/$10), Haiku 5.5 ($0.10/$0.50 at ≤100K), Opus 5 ($5/$25), Sonnet 5, Fable 5/5.1, Opus 4.5–4.8, Sonnet 4.5/4.6, Haiku 4.5.
  - Fast mode GA (2026-11-09). Batch at 50% off. 5-minute and 1-hour cache writes. Regional endpoints cost 10% more. Web search at $10 per 1,000.
  - Anthropic's Cyber Verification Program is in Preview on the platform (2026-09-14).
- **xAI.** Grok 4.7 ($2/$6), 4.6, 4.20, 4.3, 4.1 Fast.
- **Meta.** Muse Spark 1.3, Muse Ember 1.0 and Muse Wonder 1.0 (Preview 2026-11-09, served via the OpenAI-compatible Responses API); Llama 4 Scout/Maverick; Llama 3.3.
- **DeepSeek.** V4.1-Flash (and the -1017 update, Preview), V3.2, V3.1, R1, OCR.
- **Others.** Qwen3 (Next-80B, Coder-480B, 235B); Moonshot Kimi-K2-Thinking; MiniMax-M2; Zhipu GLM-4.7/5/5.2; OpenAI gpt-oss-120b/20b; Mistral Medium 3, Small 3.1, OCR, Codestral 2.
- **Absent.** No OpenAI proprietary GPT-6.x models and no AI21 in the public catalogue (FACT for absence on the pricing page, M).

**Claude launch-timing parity (FACT, H).** Agent Platform release-note dates match Anthropic announcement dates for Opus 5.5 (09-22), Sonnet 5.5 (09-28), Haiku 5.5 (10-07) and Fable 5.2 (11-09) [7][50]. Earlier launches also landed day-of: Opus 4.7 (04-14), Opus 4.8 (05-28), Fable 5 (06-09), Sonnet 5 (06-30), Opus 5 (07-24) and Fable 5.1 (09-01) [7][8]. Anthropic announced **Claude Mythos 5.2** with Fable 5.2 on 2026-11-09, but it does **not** appear on the public Vertex partner price list. It is referenced only in abuse-monitoring docs (FACT for absence, M) [2][7][50].

**Platform features (FACT unless noted) [7][10][11]:**
- **Consumption.** Standard PayGo with spend-based Usage Tiers. Priority PayGo (GA 2026-05-14; us/eu from 09-09; ramp limits removed 09-10). Flex/Batch. Deferred tier (GA 11-16). Provisioned Throughput (PT).
- **PT terms.** Commitments from 1 week to 1 year. PT now carries a tokens-per-second latency SLA (05-19), and PT covers fine-tuned models (GA 11-04).
- **Tuning.** Supervised fine-tuning for Gemini 3 is GA (10-19) and for 3.8 Flash is GA (11-20). RL fine-tuning for 3.5 Flash is in preview. The Gemini Distillation Service is in Early Access (05-08). Gemini 4 models do **not** support tuning [6].
- **Evaluation.** Gen AI evaluation covers partner models (03-12). Agent Simulation, Evaluation and Observability are part of the Next '26 suite; Agent Observability went GA on 06-18.
- **Safety.** Model Armor is GA inline on Agent Gateway (06-24). End-user `safety_identifier` labels went GA on 11-11.
- **Data residency.** Neon and Hydrogen offer data residency, CMEK, VPC-SC and Access Transparency on online, batch and caching paths, with ML processing confined to us or eu multi-regions [6]. Gemini 3.8 Flash has in-region ML processing in Canada and Japan (11-09) and in the UK and Singapore [35].
- **SLA [9].** 99.5% monthly uptime for generateContent and streamGenerateContent, with 10/25/50% credits. The PT latency SLO is 99% of 5-minute intervals, but its covered-model table lists **only Gemini 2.5 Pro (60 TPS), 2.5 Flash (80) and 2.5 Flash-Lite (110)**. Gemini 3.x and 4 are not named (FACT, H; gap).

**Quotas (FACT, H) [10][12].** Standard PayGo uses organisation-level TPM thresholds measured in burndown-adjusted tokens:

| Tier | 30-day spend | Pro / Neon / Carbon / Argon models | Flash / Flash-Lite / Hydrogen models |
|---|---|---|---|
| Tier 1 | $10–250 | 500K TPM | 2M TPM |
| Tier 2 | $250–2K | 1M TPM | 4M TPM |
| Tier 3 | $2K–50K | 2M TPM | 10M TPM |
| Tier 4 (added 2026-09-10) | >$50K | 10M TPM | 50M TPM |

- Tiers apply only on the **global** endpoint. The us and eu multi-regions run from separate pools without tiers, so data-residency traffic gets less headroom. There is no per-tier RPM limit.
- Agent Runtime defaults are low: **90 queries/min per project per region**, 500 session writes/min, 1,000 session events/min, 300 Memory Bank reads/min and 60 A2A posts/min [12].

## 4. Agents

**Agent Development Kit (ADK).** Open source; `google-adk` 2.16.0 was released 2026-12-03, its 103rd release since 2025-03 (FACT, H) [42]. ADK agents can be scheduled on the 50%-discounted Deferred tier from v2.10.0 (GA 2026-11-16) [7].

**Agent Runtime** (formerly Agent Engine), GA [7][11]:
- **Runtime.** Long-running operations up to 7 days. Sub-second cold starts and provisioning under 1 minute (GOOGLE-CLAIM). Custom containers. Revisions and traffic splitting (05-19).
- **Sessions and Memory Bank.** Global and multi-region endpoints GA (06-17). Memory profiles GA (07-15). IngestEvents GA (07-08). Dedicated console (11-06).
- **Sandboxes.** Code execution. Computer Use and Shell sandboxes GA (09-09) with VPC-SC, PSC and CMEK.
- **Other.** Skill Registry (05-19). Managed Agents API (Preview 05-19; on the Gemini API, compute is free during preview [3]).
- **Pricing [11].** Agent Compute $0.085/vCPU-h; Agent Memory $0.009/GiB-h; Agent Storage $0.30/GiB-month. Idle time between turns is not billed.
  - Sessions, Memory Bank and Skill Registry: 1 vCPU-h per 3M reads or per 1M writes, billed from 2026-09-01.
  - Agent Gateway: 1 vCPU-h per 15,000 calls, billed from 2026-07-13.
  - Semantic governance policies: 1 vCPU-h per 15,000 evaluations, billing "later in 2026".
  - The Gemini Enterprise Flexible Savings Plan gives 10% (1-year) or 20% (3-year) off these SKUs.

**Builders.**
- Agent Studio (low-code, formerly Vertex AI Studio) [21]. Its App Builder needed two SSRF/confused-deputy security fixes, on 2026-07-20 and 2026-11-30. The later fix requires regenerating apps built before 2026-09-02 (FACT, H; gap) [7].
- Gemini Enterprise **Workflow Builder** (formerly Agent Designer) went GA on 2026-09-03. It can import A2A and ADK agents and connect to Workspace, Slack, Jira, ServiceNow, Confluence, SharePoint and Outlook [35].

**Governance.**
- Agent Gateway, Agent Registry and Agent Observability went GA on 2026-06-18. The Agent Identity API launched the same day; its exact status was not captured (M) [7].
- Semantic governance policies: Public Preview from 06-29; later added VPC-SC (Preview), cross-project hub-and-spoke (11-10) and more model providers.
- **Agent Gateway for GKE** entered Preview on 11-12 in europe-west1 and us-central1 only.
- **Agent Gateway for cross-cloud** entered Limited Preview on 11-11. It governs agents on EKS, AKS, OpenShift and bare metal, including MCP and A2A traffic [7].

**Protocols.**
- **A2A**: v1.0 specification, hosted by the Linux Foundation (site copyright "The Linux Foundation", 2026). `a2a-sdk` 1.4.0 was released 2026-11-30 (FACT, H) [40][42].
- **AP2 (Agent Payments Protocol)**: v0.2 released and **donated to the FIDO Alliance**. Standardisation continues in FIDO working groups. Supports "pull" card payments and has a UCP integration guide (FACT, M; donation date not captured) [41].
- **MCP**: remote Google Cloud MCP servers (e.g. Security Operations MCP GA [21]), the MCP Toolbox for Databases (AlloyDB 08-17) and custom MCP data stores in Gemini Enterprise (08-07) [35][44].
- **A2UI**: v0.9 agent registration is GA in Gemini Enterprise (08-17) [35].

**Computer use / Project Mariner.** The computer-use tool is GA on Agent Platform (10-30) and in Gemini 4 models [6][7]. Project Mariner's current standalone status was not verified (gap).

**Marketplace.** Gemini Enterprise includes an Agent Marketplace (all editions except Frontline) [34]. Semantic search in Google Cloud Marketplace is in Preview (09-08) [35].

## 5. Data

- **BigQuery** [43]:
  - Generative AI functions (AI.GENERATE family, AI.TRANSLATE, AI.CAUSAL_EFFECT) updated repeatedly through 2026-11.
  - `CREATE AI INDEX` plus `AI.SEARCH` (natural-language search without managing embeddings) went to Preview on 2026-11-19.
  - Hybrid vector search (08-03). BigQuery Graph.
  - Conversational analytics agents can be published into Gemini Enterprise (09-22, 10-14).
  - The **Data Engineering Agent** is GA, including Tokyo, with agent observability GA (11-19).
- **Cross-cloud.** Cross-cloud connections that query AWS, Azure and Salesforce Data 360 "from all BigQuery regions with more feature availability than … BigQuery Omni" went **GA on 2026-11-25** (FACT, H). Lakehouse (BigLake successor naming) adds Iceberg, Delta and Iceberg CDC ingestion (Preview), SAP BDC federation (Preview, 07-20), Workday as a remote catalog, and row- and column-level security (11-18) [43]. This is the delivered form of the Next '26 "Cross-Cloud Lakehouse" [21].
- **AlloyDB AI** [44]. AI and vector-search features GA on 10-28 and 11-09. HNSW vector indexes cached in the Columnar Engine (GA 09-21). `ai.tune_sql` (11-02). Pre-registered Gemini models. BigQuery-to-AlloyDB sync GA (11-04). Lakehouse federation GA (10-19). Direct Iceberg access. MCP Toolbox support. AlloyDB Express (Preview).
- **Knowledge Catalog** (Next '26) is live: AlloyDB integration GA (06-16), and it replaced the BigQuery metadata-curation page (11-05) [43][44].
- **RAG Engine**: Serverless mode (Preview 04-03), metadata search (04-06), cross-corpus retrieval (Preview 04-17) [8]. Grounding with your data costs $2.50 per 1,000 prompts [1].
- **Not verified this run**: Spanner, Cloud SQL, Vector Search 2.0 and Looker or "Data Studio" (Looker Studio reverting to the Data Studio name was reported at Next '26 but not checked), Lightning Engine for Spark GA, Database Migration Service AI features.

## 6. Enterprise AI and knowledge work

- **Gemini Enterprise ("Gemini for business") editions** [34]:
  - **Business**: 1–500 users; SaaS at business.gemini.google.
  - **Standard** and **Plus**: 30 GiB and 75 GiB pooled storage per user.
  - **Pay-as-you-go**: GA 2026-08-01; one-seat minimum; consumption billing; prepaid credits from 11-05.
  - **Frontline**: 150+ users of Standard or Plus; can only use agents provisioned for them.
  - EDU and Emerging-Market variants are referenced [35].
- **Pricing (GOOGLE-CLAIM/FACT, M).** Google's Antigravity pricing page states "Standard/Plus plans starting at $30 USD per seat per month", with pooled seat credits of $10/month (Standard) or $15/month (Plus) covering first-party models [38]. A free 30-day Plus trial is offered [39]. Business-edition and Frontline list prices were not captured (gap).
- **Capabilities (FACT, H) [34][35]:**
  - Connectors: Microsoft 365 data store (11-19), Salesforce federated, GitHub, Datadog, Adobe (Preview), S&P Global, D&B and others; third-party data stores went GA in batches (11-20, 12-04).
  - Building and running agents: Workflow Builder, custom skills, Projects, Deep Research, Data Insights, Canvas web apps.
  - **Claude Opus 5.5 and Sonnet 5.5** can be selected in the app (GA 10-15, pay-as-you-go).
  - Gemini 4 Argon (10-13), Carbon (11-10), Hydrogen (11-12) and Neon (11-18) are available in the app.
  - Brazil region is GA with allowlist (10-28).
- **Adoption (GOOGLE-CLAIM).** About 90% of the Fortune 100 use Gemini Enterprise (Q2 and Q3). Customers that used it in Q3 2025 more than quadrupled their spend y/y. Paid MAU grew 40% q/q in Q1 2026. More than 100M seats have been sold for knowledge work "across all AI services", which mixes products [29][30][32].
- **Workspace with Gemini.** Next '26 brought "Workspace Intelligence": Ask Gemini in Chat, AI Inbox and AI Overviews in Gmail, Drive Projects and a Workspace agent [21]. Current Workspace seat prices are JS-rendered and were not captured (gap) [51]. No 2026 Workspace user-count figure was found.
- **Gemini Notebook for business** (formerly NotebookLM Enterprise) supports CMEK rotation GA and quizzes and flashcards [35].
- **Customer experience.** Next '26 rebranded Customer Engagement Suite as "Gemini Enterprise for Customer Experience", with Shopping and Food Ordering agents, an Omnichannel Gateway and Agent Assist. Current GA status and pricing were not verified (gap) [21].

## 7. Coding

- **Google Antigravity** is Google's agentic coding product line: Antigravity App, CLI, IDE extensions (VS Code and JetBrains) and Python SDK [36][38].
  - **Plans:** Free (Gemini 4 Hydrogen, weekly quota). Google AI Pro and Ultra (Neon, Carbon, the "Orchestrator" multi-agent mode, Claude Sonnet 5.5 and Opus 5.5). Business via Google Cloud (API consumption pricing, or included in eligible Gemini Enterprise editions) [38].
  - `/swarm` multi-agent coordination is in preview [25].
  - Antigravity for IDEs is in Gemini Enterprise AI developer tools (08-20) [35].
- **Gemini Code Assist is being sunset (FACT, H).** No new Standard or Enterprise subscriptions after **2026-10-09**. Annual subscriptions can auto-renew until 2027-01-31 and monthly until 2027-12-31. The Gemini Enterprise entitlement ends 2027-03-31. Model support is frozen at Gemini 3.x [36].
  - Last list prices (ESTIMATE from hourly SKUs × 730): Standard $22.80/user/month (monthly) or $19.00 (annual); Enterprise $54.00 or $45.00 [37].
- **Gemini CLI.** Google publishes a migration guide from Gemini CLI to Antigravity CLI [36]. Current Gemini CLI repo status was not fetched (GitHub returned 403; gap).
- **CodeMender** (agentic vulnerability fixing) is in Public Preview (2026-07-21), with near-weekly CLI releases (v0.26.0 on 12-03). It runs on Gemini 3.8 Flash by default, with Gemini 4 options [7].
- **Jules, Firebase Studio, Colab.** Current status not verified this run (gap). Android Studio is listed as a Gemini 4 surface [25].
- **Usage claim (GOOGLE-CLAIM).** Teams using Argon internally "shipped 35% more code with 30% fewer errors" [32].

## 8. Security and governance

- **Wiz.** "Wiz is now part of Google Cloud" as of Next '26, 2026-04-22 (FACT, H) [22]. The Q1 2026 cash flow shows $33.6B of acquisitions and goodwill up $24.4B, consistent with a Q1 close (HYPOTHESIS, M) [29]. More than 95% of Wiz customers are adopting AI features (GOOGLE-CLAIM) [32].
- **Wiz features announced at Next '26** [21]:
  - AI-APP, AI-BOM and Wiz Skills for coding agents (status not stated).
  - Lovable integration, stated as "GA in May" (not re-verified).
- **Google Security Operations agents.** Threat Hunting and Detection Engineering agents were in Preview at Next '26; Third-Party Context agent was "coming soon". The Security Operations remote MCP server is GA. Google Cloud Fraud Defense (the evolution of reCAPTCHA) is GA [21]. Current status of the preview agents was not re-verified.
- **Model Armor** (FACT, H) [47]:
  - Free up to 2M tokens/month, then $0.10 per 1M.
  - Included with Security Command Center Premium up to 3B tokens/month.
  - Inline on Agent Gateway (GA), Google MCP servers, Apigee and Firebase. Works with any LLM via REST.
- **Security dashboard.** Agent Platform AI security findings and posture views are GA, with agent-runtime threat monitoring in Preview (06-24) [7].
- **Sovereign offerings** (FACT, H that offered) [45][46]:
  - Google Cloud Data Boundary covers 25+ regional and regulatory boundaries with in-region ML processing.
  - **Google Cloud Dedicated** is partner-operated (e.g. S3NS in France) and designed to run up to 12 months disconnected.
  - **Google Distributed Cloud air-gapped**, accredited to DoD IL6, runs **Gemini**, Gemma, sovereign RAG search and AI APIs "entirely inside" classified environments.
- **Assured Workloads.** Federated data stores in Gemini Enterprise support Assured Workloads (08-31) [35]. A full list of Vertex/Agent Platform compliance attestations (FedRAMP High and others) was not captured (gap).

## 9. Commercial

- **Provisioned Throughput (FACT, H) [1].** Per GSU-hour: 1-week $7.14, 1-month $3.70, 3-month $3.29, 1-year $2.74 (global); non-global costs 10% more. ESTIMATE: that is about $1,200/week, $2,700/month, $2,400/month and $2,000/month per GSU.
- **Promotions.** 50% credits back on Gemini 4 Argon PT and on-demand from 2026-10-13 to 11-30. The same applies to Gemini 3.6–3.8 Flash from 08-13 to 12-31 [1].
- **Flexible Savings Plans.** Spend-based CUDs across eligible products. The Gemini Enterprise FSP gives 10% (1-year) or 20% (3-year) off agent SKUs [1][11].
- **TPU CUDs.** 1-year is 30% off and 3-year is 55% off on-demand Ironwood. DWS Flex-start is 50% off [13].
- **Startup credits (FACT, H) [48].** Google for Startups Cloud Program: up to $200K, or **up to $350K for AI startups** over 2 years (year 1 at 100% up to $250K for AI-first startups, year 2 at 20% up to $100K). Eligibility: pre-seed/seed within 5 years or Series A within 12 months.
- **Outcome or agent-based pricing.** No per-outcome price was found. The pricing that exists is resource-based: agent vCPU-h, per-operation Memory and Sessions, and the Deferred tier's 50% discount [7][11]. Gemini Enterprise Pay-as-you-go is consumption-based [35].
- **Price increases (FACT, H).**
  - Argon and Carbon doubled from $2/$10 to $4/$20 on 2026-12-01.
  - Flash 3.6/3.7/3.8 go from $0.75/$3.75 to $1.50/$7.50 on 2027-01-01.
  - Cache-write billing starts on 2027-01-12 at 1.25x input.
  - Gemini 4 output over 32K tokens is billed even if the request times out (from 2026-11-13).
  - Regional endpoints carry a 10% premium (from 2026-07-01).
  - Gemini 2.5 Flash Live input is $3.00 per 1M for image and video [1][3].

## 10. Ecosystem and delivery

- **Scale signals (FACT from 8-K, H).**
  - Google Cloud revenue: Q1 2026 $20.0B (+63%), Q2 $24.8B (+82%), Q3 $30.7B (+103%) [29][30][31].
  - Cloud operating margin: Q3 36.2% versus 23.7% a year earlier [32].
  - Backlog: over $460B in Q1 and $561B in Q3. Just over 55% is expected within 24 months (GOOGLE-CLAIM) [29][32].
  - Google says Cloud has generated "tens of billions" of AI revenue year to date [32].
- **Token-heavy customers (GOOGLE-CLAIM).** Over 12 months, more than 2,600 customers used at least 100B tokens and about 75 used at least 10T tokens [32].
- **Named customers (evidence quality: vendor keynote/blog, so GOOGLE-CLAIM).**
  - Next '26 named Home Depot (phone and in-store assistant), Papa John's (ordering agent), Mars and Citadel Securities (quant research), and Unilever (agents org-wide) [22].
  - Citadel Securities is quoted on TPU 8 [16].
  - Barclays expanded with Anthropic, not Google (OTHER-CLAIM, context only) [50].
  - No independent production verification was gathered this run.
- **Partner programs and GSIs.** Not researched in depth after the search budget ran out (gap). The Agent Marketplace, Model Armor partner integrations and Agent Gateway cross-cloud (EKS/AKS/OpenShift) indicate a multi-cloud agent-governance posture [7][34].

## 11. Google Cloud Next 2026 (Las Vegas, 22–24 April 2026) and autumn launches: delivery status at 2026-12-05

| Announcement (Next '26) | Delivery evidence | Status |
|---|---|---|
| Gemini Enterprise Agent Platform (Vertex AI rebrand + Agent Builder) | Initial release 2026-04-22 [7] | DELIVERED (REBRAND-REPACKAGE + INCREMENTAL) |
| Agent Runtime long-running (days), Memory Bank, Agent Studio, ADK upgrade | Runtime 7-day ops 04-22; Memory profiles GA 07-15; ADK 2.16.0 [7][42] | DELIVERED |
| Agent Identity / Registry / Gateway; Agent Observability | Gateway, Registry and Observability GA 06-18; Model Armor on Gateway GA 06-24 [7] | DELIVERED (Identity status M) |
| Agent Simulation / Evaluation | Evaluation exists; Simulation status not captured | UNVERIFIED |
| Gemini Enterprise: Agent Designer, long-running agents, Agent Inbox, Projects, M365 interop | Workflow Builder (ex-Agent Designer) GA 09-03; Projects 09-04; M365 data store 11-19 [35] | MOSTLY DELIVERED (Agent Inbox not verified) |
| TPU 8t / TPU 8i "GA later this year" | Not on price sheet or zones at 12-05; 8tx and 8i Max announced 11-09 without dates [13][14][17] | DELAYED / not publicly available (H that not public; L on whether private customers have access) |
| NVIDIA Vera Rubin NVL72 "among first" | A5X documented; first instances live 10-21; GA "planned November"; reservation-only [15][20] | LIMITED-AVAILABILITY |
| Axion N4A GA | Stated GA at Next [21] | DELIVERED |
| Virgo Network, Managed Lustre 10 TB/s | Not re-verified | UNVERIFIED |
| Agentic Data Cloud: Knowledge Catalog, Cross-Cloud Lakehouse, Lightning Engine, Data Agent Kit | Knowledge Catalog live; cross-cloud connections GA 11-25; Lightning Engine and Data Agent Kit not verified [43][44] | PARTIAL-VERIFIED |
| Agentic Defense: Threat Hunting and Detection Engineering agents (Preview), Third-Party Context (coming) | Preview at announcement; current status not re-verified [21] | PREVIEW (at last evidence) |
| Wiz in Lovable "GA in May"; Fraud Defense GA | Fraud Defense GA stated; Lovable not re-verified [21] | PARTIAL |
| Workspace Intelligence | Announced; GA scope not verified [21] | UNVERIFIED |
| Claude Opus 4.7 on platform | GA in Model Garden 04-14 [8] | DELIVERED |

**Autumn 2026 launches:**
- Gemini 4 Argon (09-30), Carbon (10-28, broad 11-10), Hydrogen (11-12), Neon (11-18) and Live (12-02/03).
- Genie 4 and EmbeddingGemma 2 (October).
- TPU 8tx and 8i Max (11-09).
- A5X Vera Rubin (GTC Berlin, 10-21).
- Code Assist sunset and the Antigravity transition (10-09).
- Deferred tier GA (11-16) and Agent Gateway cross-cloud (Limited Preview, 11-11) [4][7][17][20][23]–[27][36].

## Known Google gaps and limitations (evidence-labelled)

1. **Gated frontier access.** Gemini 4 Neon is "available to verified enterprise customers in select regions", only on the global, us and eu endpoints (FACT, H) [6]. Cyber variants are allowlisted via Fairwind [7].
2. **No GA Pro tier in Gemini 3.x.** Gemini 3.1 Pro has been in Preview for more than 9 months (FACT, H) [5].
3. **Deprecation churn.** Within 2026:
   - Gemini 4 Argon deprecated on the Gemini API about 10 weeks after launch.
   - Gemini 2.0 discontinued 06-01.
   - Gemini 2.5 retirement scheduled 10-16 and access restricted to prior users.
   - Vertex AI Extensions shut down after 11-26.
   - Imagen and Veo endpoint deprecations.
   - Gemini Code Assist sunset.
   - Gemini 2.5 Pro removed from Gemini Enterprise in Canada and Japan (10-20) (FACT, H) [4][7][8][35][36].
4. **Price increases**, listed in section 9 (FACT, H) [1][3].
5. **SLA coverage.** The latency SLO names only Gemini 2.5 models, and uptime is 99.5% (FACT, H) [9].
6. **Capacity.** Ironwood has public zones only in us-central1. 8th-gen TPUs have no public SKU. GPU rack-scale systems are reservation-only. Google itself says it is "supply constrained" (FACT/GOOGLE-CLAIM, H) [13][14][15][32].
7. **Quota asymmetry.** Usage-tier headroom applies only to the global endpoint. Residency-bound us and eu traffic runs from separate pools without tiers. Agent Runtime defaults to 90 QPM per region (FACT, H) [10][12].
8. **Gemini 4 feature limits.** No tuning, no explicit caching until 2027-01-12, fixed temperature and top-p, and long decodes only on v1beta1 (a known issue) (FACT, H) [6][7].
9. **Security fixes in Agent Studio App Builder.** SSRF/confused-deputy vulnerabilities (2026-07-20, 2026-11-30) required customers to regenerate apps (FACT, H) [7].
10. **Catalogue gaps.** Claude Mythos 5.2 is not on the public Vertex price list. There are no OpenAI proprietary models. Gemini 4 Live is not on Agent Platform (FACT for absence, M) [2][5].
11. **Preview-only governance at the edges.** Agent Gateway for GKE is in Preview in 2 regions, and Agent Gateway cross-cloud is in Limited Preview (FACT, H) [7].

## Gaps in this research (not verified)

- **Web-search budget exhausted mid-run.** After that only known URLs were fetched directly.
- **Not captured:**
  - Workspace and Gemini Enterprise Business or Frontline seat prices, which are JS-rendered.
  - LMArena (HTTP 403) and the SWE-bench leaderboard (not parseable).
  - Jules, Firebase Studio, Colab and Gemini CLI repo status.
  - Project Mariner standalone status.
  - Customer Engagement Suite / CX GA status and pricing.
  - Spanner, Cloud SQL, Looker / Data Studio, Lightning Engine and Data Agent Kit GA status.
  - The Vertex/Agent Platform compliance attestation list (FedRAMP High, IL levels for Gemini 4).
  - Partner program and GSI specifics.
  - Gemini API developer counts.
  - The exact Ironwood GA date (conflicting sources).
  - Whether A5X reached GA in November.
  - Wiz's exact closing date.
  - The AP2-to-FIDO donation date.
  - The Agent Identity API launch stage.

## Sources

1. Google Cloud, "Agent Platform Pricing" (Google models; served from cloud.google.com/model-garden/pricing). https://cloud.google.com/vertex-ai/generative-ai/pricing. Accessed 2026-12-05.
2. Google Cloud, "Partner models pricing" (Model Garden). https://cloud.google.com/model-garden/partner-models/pricing. Accessed 2026-12-05.
3. Google, "Gemini Developer API pricing". https://aistudio.google.com/docs/pricing. Accessed 2026-12-05.
4. Google, "Models" (Gemini API). https://aistudio.google.com/docs/models. Accessed 2026-12-05.
5. Google Cloud docs, "Google models" (Agent Platform). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models. Last updated 2026-12-04.
6. Google Cloud docs, "Gemini 4 Neon". https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon. Last updated 2026-12-04.
7. Google Cloud docs, "Gemini Enterprise Agent Platform release notes". https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes. Accessed 2026-12-05 (entries 2026-04-22 to 2026-12-03).
8. Google Cloud docs, "Vertex AI generative AI release notes" (legacy). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes. Accessed 2026-12-05 (entries to 2026-05-26).
9. Google Cloud, "Gemini Online Inference API on Gemini Enterprise Agent Platform SLA". https://cloud.google.com/vertex-ai/generative-ai/sla. Last modified 2026-06-30.
10. Google Cloud docs, "Standard PayGo". https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo. Accessed 2026-12-05.
11. Google Cloud, "Gemini Enterprise Agent Platform pricing". https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing. Accessed 2026-12-05.
12. Google Cloud docs, "Agent quotas". https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas. Accessed 2026-12-05.
13. Google Cloud, "Cloud TPU pricing". https://cloud.google.com/tpu/pricing. Accessed 2026-12-05.
14. Google Cloud docs, "TPU regions and zones". https://docs.cloud.google.com/tpu/docs/regions-zones. Last updated 2026-12-02.
15. Google Cloud docs, "GPU machine types". https://docs.cloud.google.com/compute/docs/gpus. Last updated 2026-12-04.
16. Google (blog.google), "Our eighth generation TPUs: two chips for the agentic era". https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/. 2026-04-22.
17. Google Cloud on X, "Meet TPU 8i Max and TPU 8tx…". https://x.com/googlecloud/status/2119792125197836330. 2026-11-09 (seen via search snippet only).
18. TrendForce, "Google Marks First 4-TPU Year with 8tx and 8i Max". https://www.trendforce.com/news/2026/11/10/news-google-marks-first-ever-4-tpu-year-with-8tx-and-8i-max-as-8i-max-doubles-hbm-bandwidth-to-tackle-memory-wall/. 2026-11-10.
19. Vitna, "Google TPU pricing vs Nvidia GPUs, and TPU 8tx and 8i Max". https://vitna.ai/posts/google-tpu-pricing. Read 2026-11-22.
20. NVIDIA blog, "Google Cloud and NVIDIA Announce General Availability of NVIDIA Vera Rubin Infrastructure". https://blogs.nvidia.com/blog/google-cloud-vera-rubin-infrastructure/. 2026-10-21.
21. Google Cloud blog, "Next '26 day 1 recap". https://cloud.google.com/blog/topics/google-cloud-next/next26-day-1-recap. 2026-04-23.
22. Google (blog.google), "7 highlights and announcements from Google Cloud Next '26". https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-next-26-recap/. 2026-04-24.
23. Google (blog.google), "Gemini 4 Argon". https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/. 2026-09-30.
24. Google (blog.google), "Gemini 4 Carbon: our next frontier model". https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/. 2026-10-28.
25. Google (blog.google), "Gemini 4 Carbon is now available". https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/. 2026-11-10.
26. Google (blog.google), "Introducing Gemini 4 Neon". https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/. 2026-11-18 (updated 2026-11-23).
27. Google (blog.google), "The latest AI news we announced in October 2026". https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-october-2026/. 2026-11-02.
28. KnowFlowHub, "Google ships Gemini 4 Live and Live Translate". https://www.knowflowhub.com/en/content/news/2026-12-04/gemini-4-live-2026-12-03. 2026-12-04 (secondary).
29. Alphabet, Form 8-K Ex. 99.1, Q1 2026 results. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000043/googexhibit991q12026.htm. 2026-04-29.
30. Alphabet, Form 8-K Ex. 99.1, Q2 2026 results. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000066/googexhibit991q22026.htm. 2026-07-22.
31. Alphabet, Form 8-K Ex. 99.1, Q3 2026 results. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm. 2026-10-28.
32. The Motley Fool, "Alphabet (GOOGL) Q3 2026 Earnings Call Transcript". https://www.fool.com/earnings/call-transcripts/2026/10/29/alphabet-googl-q3-2026-earnings-call-transcript/. 2026-10-29.
33. Tech Times (citing Bloomberg), "Google TPU Lease: Meta Nears Deal for 75% of Blackstone-Backed Crux AI Capacity". https://www.techtimes.com/articles/332116/20261203/google-tpu-lease-meta-nears-deal-75-blackstone-backed-crux-ai-capacity-not-yet-online.htm. 2026-12-03.
34. Google Cloud docs, "Gemini Enterprise editions". https://docs.cloud.google.com/gemini/enterprise/docs/editions. Last updated 2026-12-03.
35. Google Cloud docs, "Gemini Enterprise release notes". https://docs.cloud.google.com/gemini/enterprise/docs/release-notes. Accessed 2026-12-05.
36. Google Cloud docs, "Gemini Code Assist sunset". https://docs.cloud.google.com/gemini/docs/codeassist/sunset. Last updated 2026-12-03.
37. Google Cloud, "Gemini for Google Cloud pricing" (Code Assist SKUs). https://cloud.google.com/products/gemini/pricing. Accessed 2026-12-05.
38. Google, "Google Antigravity — Pricing". https://antigravity.google/pricing. Accessed 2026-12-05.
39. Google Cloud, "Gemini for business" (cloud.google.com/gemini-enterprise redirect). https://cloud.google.com/gemini. Accessed 2026-12-05.
40. A2A Project (Linux Foundation), "A2A Protocol". https://a2a-protocol.org/latest/. Accessed 2026-12-05.
41. AP2, "Agent Payments Protocol". https://ap2-protocol.org/. Accessed 2026-12-05.
42. PyPI, `google-adk` (2.16.0, 2026-12-03) and `a2a-sdk` (1.4.0, 2026-11-30). https://pypi.org/project/google-adk/ and https://pypi.org/project/a2a-sdk/. Accessed 2026-12-05.
43. Google Cloud docs, "BigQuery release notes". https://docs.cloud.google.com/bigquery/docs/release-notes. Accessed 2026-12-05.
44. Google Cloud docs, "AlloyDB for PostgreSQL release notes". https://docs.cloud.google.com/alloydb/docs/release-notes. Accessed 2026-12-05.
45. Google Cloud, "Google Distributed Cloud". https://cloud.google.com/distributed-cloud. Accessed 2026-12-05.
46. Google Cloud, "Sovereign cloud". https://cloud.google.com/sovereign-cloud. Accessed 2026-12-05.
47. Google Cloud, "Model Armor". https://cloud.google.com/security/products/model-armor. Accessed 2026-12-05.
48. Google Cloud, "Google for Startups Cloud Program — AI". https://cloud.google.com/startup/ai. Accessed 2026-12-05.
49. Artificial Analysis, homepage (Capability Index; Intelligence Index v5.0.2). https://artificialanalysis.ai/. Accessed 2026-12-05 (changelog 2026-12-04).
50. Anthropic, "Newsroom". https://www.anthropic.com/news. Accessed 2026-12-05.
51. Google Workspace, "Pricing". https://workspace.google.com/pricing. Accessed 2026-12-05 (prices not machine-readable).
52. Google Cloud blog, "Announcing Ironwood TPUs General Availability and new Axion VMs…". https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads. 2025-11-06 (seen via search result; not re-fetched).
