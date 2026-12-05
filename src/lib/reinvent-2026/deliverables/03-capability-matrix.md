# Competitive capability matrix: AWS vs Google across the AI stack

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## How to read this matrix

- **Scope.** 12 layers and 83 capabilities. Each row rates Google's position against AWS as an enterprise buyer could buy it on 2026-12-05, after AWS re:Invent 2026 (2026-11-30 to 12-04).
- **Comparison basis.** Every Basis cell opens with what is being compared: "GA vs GA", "Preview vs preview", or the actual mismatch (for example "GA vs Announced (dated)"). Where one side has only a roadmap item, the row says so. A roadmap item never earns a position on its own.
- **Status.** Availability uses GA, Public preview, Private preview, Announced (dated), Announced (undated), Rebrand/repackage and Net-new. Unless a row says otherwise, "GA" means technical and commercial availability (an API with a published price). It does not mean production readiness (SLA, attestations, named production customers).
- **Position scale.** Structurally ahead · Ahead today, potentially temporary · At parity · Behind but recoverable · Materially behind · Structurally disadvantaged · Insufficient evidence. Every "Ahead today, potentially temporary" row says why the lead could go and how fast AWS could close it.
- **No double counting.** Gemini's agentic and coding quality is rated once, in Models. It is not repeated in Coding.
- **Labels.** (FACT), (AWS-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE, with method) and (HYPOTHESIS), with confidence H, M or L where it is not obvious. Menlo Ventures, cited in several rows, is an Anthropic investor.
- **Names.** Vertex AI is now Gemini Enterprise Agent Platform ("Agent Platform" below). Agent Engine is now Agent Runtime.

---

## 1. Silicon

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| Scale-up domain (chips in one high-bandwidth fabric) | Trn3 UltraServer, 144 chips: GA since 2025-12-02. Trainium4 with about 1,152-chip scale-up: Announced (dated), UltraServers "in production 2H 2027"; not yet taped out per SemiAnalysis | Ironwood (TPU7x) pod, 9,216 chips on ICI with optical circuit switching: GA since 2026-03-31 (TPU release notes). TPU 8t superpod, 9,600 chips: Announced (dated), GA not verified | Structurally ahead | GA vs GA: 9,216 vs 144 chips (FACT, H). The topology rests on several TPU generations of optical switching (INDEPENDENT, M). Trn4 is a roadmap item; on AWS's own figures it would cut the ratio from 64x to 8x, not remove it (ESTIMATE: 9,216 ÷ 1,152). Decisive for large training runs and big mixture-of-experts serving; minor for small-model inference | [1] [2] [3] [4] [5] |
| Frontier model training on own silicon | Trn2 and Trn3 GA. About 1M Trn2 chips serve Anthropic (AWS-CLAIM). Independent Trn2 training test: 30.5% MFU on Qwen3-32B. Amazon's own model, Ergo, scores 38 on the AA index | Gemini 4 family trained on TPU with JAX and Pathways (GOOGLE-CLAIM, model card). Gemini 4 holds LMArena text #1–3 | Ahead today, potentially temporary | GA vs GA. Google has shipped frontier models trained end to end on its own chips; public evidence of frontier training on Trainium outside Anthropic is thin (INDEPENDENT, M). Temporary: Anthropic (up to 5 GW) and OpenAI (about 2 GW) are both committed to Trainium. A frontier model trained mainly on Trainium would close the gap within 12–24 months | [6] [7] [8] [9] [10] [11] |
| Inference tokens per dollar on current custom silicon | Trn3 GA. AWS-CLAIM: more than 2x tokens per dollar vs GB300. SemiAnalysis: Trn3 with vLLM beats every accelerator except Vera Rubin on GLM-5.3 cost per token at TCO, with weaker TTFT; AWS engineers assisted | Ironwood GA. SemiAnalysis InferenceX: the cheapest FP8 option on GLM at 1.2–2.7x the tokens per dollar of B200, B300 and MI355X; FP4 GB300 still wins at most speeds; several TPU results were submitted by Google or partners | At parity | GA vs GA (INDEPENDENT, M). On the one benchmark both appear in, neither is clearly ahead; the studies use different models and both had vendor help. Neither vendor submits its current chip to MLPerf. Both trail NVIDIA on prefill and TTFT | [12] [4] [13] |
| List price per chip-hour and per FP8 PFLOP-hour | Trn3: $10.75 per chip-hour on demand (us-east-2); $4.47 in 64-chip UltraServer Capacity Blocks. Trn2 Capacity Blocks: $2.235 | Ironwood (us-central1): $12 on demand, $6 DWS flex, $8.40 1-year CUD, $5.40 3-year CUD | At parity | GA vs GA, list prices (FACT, H). ESTIMATE (list price ÷ peak dense FP8 PF; Ironwood 4.614, Trn3 2.52): Ironwood $1.17 (3-year CUD), $1.30 (DWS), $2.60 (on demand) per PF-hour; Trn3 $1.77 (Capacity Block), $4.27 (on demand); Trn2 $1.72 (Capacity Block). AWS is cheaper per chip on short reservations. Google is cheaper per peak FLOP on long commitments. Peak FLOPs are not delivered FLOPs | [14] [3] [15] [1] |
| Developer software stack | Neuron SDK 2.34.0. TorchNeuron still Beta. 131 open GitHub issues, including reports of silent wrong results | JAX native and mature. PyTorch/XLA deprecated and its repository archived 2026-11-15, replaced by TorchTPU (stage not captured). vLLM and SGLang TPU backends. Meta runs SGLang-TorchTPU on TPUv7 in production (INDEPENDENT, M) | Ahead today, potentially temporary | Mature path vs Beta path. Temporary: both now converge on native PyTorch plus vLLM, and SemiAnalysis reports AWS hired the lead of Google's Torch-on-TPU work (M). A TorchNeuron GA could close most of the gap in 12–18 months. Google's own PyTorch path was just migrated, a churn cost for its users | [16] [17] [18] [4] [5] |
| Custom silicon sold outside the home cloud | External Trainium sales planned by end-2027 (AWS-CLAIM): Announced (dated) | TPU systems placed in customers' own and third-party data centers since Q2 2026, including via Oracle and Crux AI; nearly 100 TPU customers (GOOGLE-CLAIM). TPU system sales a meaningful contributor to Q3 Cloud growth (FACT) | Ahead today, potentially temporary | Shipping vs Announced (dated). Meta is reported to be nearing about 375 MW of TPU leases from Crux AI plus a similar Google Cloud deal, neither signed (INDEPENDENT, L–M). Temporary: if AWS sells Trainium externally on its 2027 schedule, the lead lasts about 12 months | [19] [20] [21] [5] |
| Anchor-lab committed capacity | Anthropic up to 5 GW of Trainium; OpenAI about 2 GW (FACT). Trainium revenue commitments above $225B (AWS-CLAIM, Q1 2026) | Anthropic up to 1M TPUs, more than 1 GW in 2026, plus about 3.5 GW via Broadcom from 2027, "dependent on Anthropic's continued commercial success" (FACT, SEC filing) | Behind but recoverable | Contracted vs contracted: about 7 GW vs about 4.5 GW of named lab capacity (ESTIMATE: sum of disclosed figures). A signed Meta deal or a second lab would close it. AWS's figure rests on two labs that also buy elsewhere | [8] [9] [22] [23] [24] |
| Next-generation custom silicon | Trainium3SR: limited preview, unpriced, 2,200 tokens/s claim not independently measured. Trainium4: Announced (dated), 2H 2027 | TPU 8t and 8i: Announced (dated) 2026-04-22 for "GA later this year"; not on the price sheet, zone list or release notes on 2026-12-05. TPU 8tx and 8i Max: Announced (undated), 2026-11-09 | Insufficient evidence | Roadmap vs roadmap. No independent performance data on either side. Google's dated GA promise for TPU 8 falls due by 2026-12-31 | [25] [26] [27] [15] [28] [29] |

**Verdict.** Silicon is Google's strongest layer. The scale-up domain is a structural lead built over several generations. Google also leads today on frontier training, software maturity and selling chips outside its own cloud. Each of those three can close within 12–24 months: two frontier labs are now committed to Trainium, TorchNeuron is converging on the same PyTorch path, and AWS plans external Trainium sales by end-2027. On current inference economics and list prices the two are at parity, and the evidence is vendor-assisted. AWS leads on named anchor capacity. The 2027 generation is a roadmap contest. Google's specific exposure is TPU 8: a dated GA promise with 26 days left and no public sign of GA.

---

## 2. Infrastructure

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| Rack-scale NVIDIA Vera Rubin | P7-VeraRubin UltraServers and P7-Rubin: GA 2026-12-01, Capacity Blocks only, one region each, $28.93 and $25.83 per GPU-hour | A5X (Vera Rubin NVL72): reservation-only through the account team, no public price. First instances live 2026-10-21; NVIDIA said GA was planned for November (not confirmed) | Behind but recoverable | GA with published price vs limited availability (FACT, M). Both are reservation-based; the difference is commercial availability (a self-serve published block). Google was live first. Closable within a quarter by publishing block pricing | [30] [14] [31] [32] |
| On-demand GPU access and price | Broad on-demand GPU access; H100 on demand $6.88 per GPU-hour. Plan for 2M more NVIDIA GPUs over two years (AWS-CLAIM) | No unreserved on-demand capacity for A5X, A4X Max, A4X, A4 or A3 Ultra. H100 on demand $11.68. Cheaper on flex, spot and commitments: B200 DWS flex $8.06; H200 3-year $4.65 | Behind but recoverable | GA vs GA, list prices (FACT, H). Behind on on-demand access and price; competitive on committed and flexible capacity. A pricing and supply decision, not a technical gap | [31] [33] [34] |
| Capacity supply | Amazon's CEO said demand exceeds capacity in 2026 and will in 2027. 2026 capex about $220B. Lease-to-ready time cut from about 30 to about 12 months (AWS-CLAIM) | Management said Google is "compute constrained" and revenue "would have been higher" (Q1 2026). Third-party bridging capacity from the end of Q3 brings a margin headwind. 2026 capex $195–205B | Insufficient evidence | Both are constrained by their own account (FACT, management statements). Neither discloses company-wide AI capacity in comparable units | [35] [36] [20] [34] |
| Inference serving systems | ElastiCache distributed KV cache GA in 13 regions (AWS-CLAIM: up to 40% lower inference cost). SageMaker HyperPod with NVIDIA Dynamo and a Global Inference Gateway | GKE Inference Gateway; llm-d with day-0 TPUv7 support; TPU KV offload (stages not re-verified) | Insufficient evidence | Both ship serving components; no independent end-to-end comparison | [37] [38] [4] |
| Serverless GPU | Lambda GPU functions on Lambda Managed Instances (11-18), with vLLM and SGLang images, 30-minute timeout and scale to zero | Cloud Run GPUs (stage and pricing not captured in this research) | Insufficient evidence | AWS's launch is framed as its answer to Cloud Run GPUs; the Google side was not priced or tested | [39] |
| Scale-out networking | EFA. "Resilient Network Graph" (AWS-CLAIM). Independent Trn3 test: cross-rack all-to-all reached about 8 GB/s vs about 31 GB/s inside the rack (INDEPENDENT, M) | Jupiter data-center network; Virgo network, "134k chips non-blocking" (GOOGLE-CLAIM, not re-verified) | Insufficient evidence | Claim vs claim at the scale that matters; one independent AWS data point and none for Virgo | [12] [27] |
| Custom accelerators in APAC regions | Trn2 instance types listed in Tokyo, Mumbai, Hyderabad and Melbourne (AWS region table). The study's delivery ledger rates Trainium2 LIMITED-AVAILABILITY because capacity remains sold out | Trillium in Tokyo; v5e in Singapore; no Ironwood zone in APAC | Behind but recoverable | GA vs GA (FACT, M; the zone table may be incomplete). Previous-generation silicon on both sides; AWS lists broader custom-silicon reach, though a listing is not obtainable capacity. NVIDIA GPU coverage in APAC is broadly comparable | [40] [28] [15] |

**Verdict.** Infrastructure is mostly unmeasured. The two clear differences are commercial, not technical. AWS publishes self-serve prices for Rubin blocks and keeps cheaper, broader on-demand GPU capacity. Google is cheaper on commitments and flexible capacity. Both companies say they are capacity constrained, so the layer will be decided by who lands power and chips faster, which neither discloses in comparable terms. APAC custom-silicon reach favors AWS today.

---

## 3. Models

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| First-party frontier model vs AWS's first-party model | Amazon Ergo 1.0: GA on Bedrock, open weights, AA index 38 (rank 18). Nova 2 Pro still in preview; no Nova announcement at re:Invent | Gemini 4 Neon (AA 62), Carbon (60), Hydrogen (54), Argon (51): GA on Agent Platform (Neon gated, see below) | Structurally ahead | GA vs GA (INDEPENDENT, H). A 24-point gap. Closing it would take a frontier training program, which AWS has chosen to rent from Anthropic and OpenAI instead. The commercial weight is smaller than the gap, because AWS sells those labs' models | [10] [41] [42] [43] |
| Human preference (LMArena text) | No Amazon model among 118 ranked entries. Bedrock sells Claude Opus 5.5 (1514.1) | Gemini 4 Carbon 1538.9, Argon 1527.7 and Neon 1522.9: ranks #1–3 | Ahead today, potentially temporary | GA vs GA (INDEPENDENT, H for the ranking). Arena leads change with each release; a new Claude or GPT model on Bedrock can retake #1 within weeks. Preference is not task success | [11] |
| Agentic and coding capability vs the best models sold on Bedrock | Claude Fable 5.2 (AA 65; Arena Agent Index 1435.3), Opus 5.5 (1350.7) and GPT-6.2 Astra (AA 62): GA on Bedrock | Gemini 4 Neon (AA 62; Agent Index 1313.3) and Carbon (1305.2). WebDev Arena is led by Claude and GPT; the best Gemini found was Hydrogen at 1692 (L). Alphabet's CEO said coding and agentic coding is an area where "we need to improve" (Q2 2026 call) | Behind but recoverable | GA vs GA (INDEPENDENT, M–H). The gap is 3 AA points to Fable and about 120 Agent Index points. It is not universal: Neon is #1 on AA's Finance (65) and Legal (64) indices. Recoverable: Gemini moved to within 3 points of the top in 2026. Claude is also sold on Agent Platform, so the gap hits Google's own model revenue more than its platform | [10] [44] [45] [46] [47] |
| Cost per task at the frontier | GPT-6.2 Astra on Bedrock: AA 62 at $4.00 per index task (list $8/$40). GPT-6.2 Sol: 57 at $1.01 | Gemini 4 Neon: AA 62 at $6.44 per task (list $3/$15). Hydrogen: 54 at $3.16 | Behind but recoverable | GA vs GA (INDEPENDENT, M). Astra matches Neon's score at about 62% of the cost per task, despite a list price more than twice as high. Token use, not list price, drives it. No Google or Amazon model sits on AA's cost-per-task Pareto frontier | [10] [48] [49] |
| Latency to first answer token | Ergo on Bedrock: median 147 tokens/s at launch (OpenRouter), about 300 on AA by 12-05, vs a 400+ claim. Claude latency on Bedrock is near parity with other hosts | Gemini 4 Argon (34.4 s) and Hydrogen (44 s) have the lowest time to first answer token among AA's top 10. Neon is slow at 59.9 s | Ahead today, potentially temporary | GA vs GA (INDEPENDENT, M). The lead is in mid-tier reasoning models, not the flagship. Any lab release with a faster reasoning mode, sold on Bedrock, would erase it | [10] [41] [50] [51] |
| Speech-to-speech | Nova 2 Sonic: GA; not ranked on AA's speech-to-speech index (no full-duplex results). $3 in / $12 out per 1M audio tokens | Gemini 4 Live: #4 on AA's index at 84.7, the best hyperscaler model; launched about 12-02 on the Gemini API only, not on Agent Platform. Gemini 3.8 Live (#9) is on both, at the same $3/$12 audio price | Ahead today, potentially temporary | Launched (stage not confirmed) vs GA; on the enterprise platform the comparison is Gemini 3.8 Live (#9) vs an unranked Nova 2 Sonic (INDEPENDENT, M). OpenAI's GPT-Live-1 Astra scores 83.3; if it reaches Bedrock, AWS closes the gap in one release | [52] [53] [43] |
| Generative media (image, video, music) | Nova Canvas and Nova Reel reached end of life 2026-09-30; no first-party replacement announced. Third-party media models on Bedrock not inventoried | Veo 3.1, Nano Banana, Imagen 4, Lyria 3 and Gemini Omni 1.2 Flash: GA | Ahead today, potentially temporary | GA vs none first-party (FACT for catalog). No independent quality comparison was captured, so this is an availability lead, not a measured quality lead (M). AWS can close it within a quarter by adding third-party media models to Bedrock | [43] [54] |
| Large open-weight model | Ergo 1.0: 1.1T total, 55B active, open weights, $1/$3; #2 of 36 open models on AA and the top US open model. Reported license clause: hosts above $20M revenue need a separate agreement (M). Structured-output error rates of 35–51% (INDEPENDENT, M) | Gemma 4 (26B A4B on Agent Platform MaaS at $0.15/$0.60). No large open-weight model | Behind but recoverable | GA vs GA. Google's open line stops at small models by choice. Demand for a 1T-class open model is unproven: third-party hosts already undercut Bedrock on Ergo (Chutes $0.85/$2.65) | [41] [55] [56] [57] [50] [58] |
| Open access to the newest frontier model | Claude Fable 5.2, Opus 5.5 and GPT-6.2 Astra: GA on Bedrock with published prices and quotas. Some OpenAI cyber variants for eligible customers only | Gemini 4 Neon: GA but "available to verified enterprise customers in select regions"; global, us and eu endpoints only; no tuning; fixed temperature and top-p. Gemini 3.1 Pro in Preview since 2026-02-19; no 3.x Pro model reached GA | Behind but recoverable | GA vs gated GA (FACT, H). Buyers who need open access and in-region endpoints get the newest Gemini later than the newest Claude or GPT on Bedrock. Policy, not technology: recoverable in one release cycle | [59] [43] [60] [48] |

**Verdict.** Against Amazon's own models, Google is far ahead. Against the models AWS actually sells, it is behind where enterprise spend is concentrated: agentic work, coding and cost per task. Google's leads are real but narrow and fast-moving: human preference, mid-tier latency, speech and media. Each of those can be erased by one lab release on Bedrock. The most fixable gap is self-inflicted: Neon is GA in name but gated in practice.

---

## 4. Model platforms

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| Claude catalog and launch timing | Same-day Claude launches; identical list prices (Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, Fable 5.2 $8/$40). Mythos 5.2 listed (11-09). Fable 5.2 fast mode not listed for AWS (M) | Same-day launches and identical list prices. Fable 5.2 fast mode GA (11-09). Mythos 5.2 not on the public price list | At parity | GA vs GA (FACT, H). Each side has one Claude variant the other lacks publicly. Regional endpoints cost +10% on both | [61] [58] [48] [62] |
| Measured Claude cost per task | AA provider runs: Opus 5.5 (max effort) $10.04, matching Anthropic, with a 3.2% error rate; Sonnet 5.5 (max) $8.91, below Anthropic's $10.02 | AA provider runs: Opus 5.5 (max) $11.79; Opus 5.5 (low) $2.64 vs $0.98 elsewhere; Sonnet 5.5 (max) $14.47 | Behind but recoverable | GA vs GA (INDEPENDENT, M). Same list price, but Google's endpoint costs 1.2–2.7x more per task, mostly from cache pricing and cache handling. Speed is near parity. Fixable through cache policy and configuration | [51] [63] |
| OpenAI frontier models | GA: GPT-5.6 (2026-07-09), GPT-6 Astra (09-08), GPT-6.2 Astra and Sol (11-17). Daybreak cyber models: eligible customers only. Base GPT-6 Sol and Luna: probably GA (HYPOTHESIS). GPT-6.2 Cyber "coming soon". AWS is the "exclusive third-party cloud distribution provider for OpenAI Frontier" | gpt-oss open-weight models only | Structurally disadvantaged | GA vs none (FACT, H). Contractual, not technical: Azure keeps API exclusivity and AWS holds third-party cloud distribution, backed by a $50B Amazon investment. OpenAI holds 31% of enterprise LLM API spend (Menlo, an Anthropic investor) | [60] [9] [54] [58] [64] |
| Third-party open-weight model prices | gpt-oss-120b $0.15/$0.60; Qwen3 Coder input $0.45. Bedrock is cheaper on Llama 4 Maverick; GLM-5 and Grok 4.7 cost the same on both | gpt-oss-120b $0.09/$0.36 (−40%); Qwen3 Coder input $0.22 (−51%); DeepSeek V3.2 about 10% lower | Ahead today, potentially temporary | GA vs GA, list prices (FACT, H). AWS could match these in a day; it has chosen not to | [58] [48] |
| Batch discount on current Claude models | Claude batch only for older models (Haiku 4.5; Sonnet 4, 4.5 and 4.6; Opus 4.5, 4.6 and 5). None for Opus 5.5, Sonnet 5.5 or Fable 5.2 | 50% batch on every current Claude model. Opus 5.5 global batch is listed at $2.50/$12.50, which looks like a page error (M) | Ahead today, potentially temporary | GA vs not offered (FACT, H). Nothing blocks AWS: Anthropic sells batch on its own API. AWS can add it whenever it chooses | [58] [48] [61] |
| Reserved and provisioned capacity for Claude | Reserved tier for Claude 4.5/4.6 and Haiku 4.5 on 1- or 3-month terms, priced per 1M tokens-per-minute-hour (unit to confirm, M). Claude 5.x provisioned throughput is "contact sales" | Provisioned Throughput exists; Claude prices and model coverage not captured | Insufficient evidence | GA vs GA on paper, but neither side publishes a price for reserved Claude 5.x capacity. Whether Agent Platform PT covers Claude 5.x was not captured | [48] [65] [58] |
| Inference SLA | Bedrock SLA not captured | Gemini Online Inference API SLA: 99.5% uptime. The Provisioned Throughput latency SLO names only Gemini 2.5 models | Insufficient evidence | One side not captured. Google's latency SLO does not yet cover Gemini 4 (FACT, M) | [66] |
| Spend controls | AI cost governance in Billing: GA, free; spend blocking for Bedrock at account level. Bedrock Gateway per-user dollar budgets with blocking: gated preview | Spend caps GA 2026-10-30 per HN commenters (INDEPENDENT, M); "real-time spend caps" announced at Gemini at Work (GOOGLE-CLAIM). A reported Agent Platform budget alert arrived about 10 hours late on a $76K bill | Insufficient evidence | GA vs GA on paper. Enforcement latency is untested on both sides. The HN thread (578 points) is a trust signal, not a measurement | [67] [68] [69] [70] |
| Model tuning | Nova 2 Lite supervised fine-tuning at $3.78 per 1M training tokens. Ergo fine-tunable via SageMaker. Custom Model Import in US regions and Frankfurt only | Gemini 3 SFT GA (10-19); Gemini 3.8 Flash tuning GA (11-20); RL fine-tuning Preview; distillation early access. Gemini 4 cannot be tuned | At parity | GA vs GA (FACT, M). Both tune mid-tier first-party models; neither tunes its newest closed frontier model. AWS's tunable open-weight 1T model offsets Google's RL preview | [71] [48] [42] |

**Verdict.** On Claude, the platforms are at parity on access and list price, but not on measured cost. Google wins on batch and loses on cost per task at interactive use, which is where most agent traffic runs. The OpenAI gap is contractual and permanent on current terms. Google's open-weight price lead is real and easy for AWS to copy. Reserved capacity, SLA and spend-control enforcement are not comparable on public evidence.

---

## 5. Agents

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| Managed agent runtime | AgentCore Runtime: GA (2025-10-13). $0.0895 per vCPU-hour (v2 on Graviton $0.1276). 8-hour maximum session; 5,000 active sessions; 25 new sessions per second | Agent Runtime: GA. $0.085 per vCPU-hour, idle time not billed. Long-running operations up to 7 days; default 90 queries per minute per project per region | At parity | GA vs GA (FACT, H). Prices within 5%. Google allows longer runs; AWS publishes higher default concurrency. No independent reliability data | [72] [73] [74] [75] |
| Agent memory | AgentCore Memory: GA | Memory Bank: GA | At parity | GA vs GA. Availability parity only; no independent quality comparison | [76] [71] |
| Code, shell, browser and computer-use sandboxes | AgentCore code interpreter and browser, billed at the runtime rate: GA. Strands Box open-source sandbox; AgentCore support for it in Public preview | Computer Use and Shell sandboxes GA (09-09) with VPC-SC, PSC and CMEK. Computer-use tool GA (10-30), native in Gemini 4 models | At parity | GA vs GA. Native computer use in Google's own models is a modest edge; AWS relies on Claude's and OpenAI's computer use | [72] [76] [71] |
| Agent identity | IAM agent and workload identity (SPIFFE), all commercial regions: Public preview. CloudTrail agent attribution: Preview | Agent Identity API launched 2026-06-18; launch stage not captured | Insufficient evidence | Preview vs unknown stage | [77] [71] |
| Deterministic policy enforcement for agents | Greenlight (automated reasoning, enforced outside the agent): Public preview, no price or regions. Bedrock Guardrails Automated Reasoning checks: GA at $0.17 per 1K text units | Semantic governance policies: Public preview since 06-29, billing "later in 2026". Model Armor (content screening): GA | Behind but recoverable | Preview vs preview for agent policy; GA vs none for automated-reasoning checks (FACT, H). Analyst coverage called Greenlight the most important launch of the week (OTHER-CLAIM); no production customer is named yet. AWS has a decade of automated-reasoning work, which is hard to copy quickly (HYPOTHESIS, M) | [78] [79] [48] [71] [80] |
| Agent gateway, registry and observability | AgentCore Gateway: GA, $5 per 1M calls. Agent Registry: priced, with new features in Public preview. Continuum for agents (discovers agents across AWS, Azure and Google Cloud): gated preview | Agent Gateway, Registry and Observability: GA (06-18). Gateway about $5.67 per 1M calls (ESTIMATE: 1 vCPU-hour per 15,000 calls at $0.085). Agent Gateway for GKE: Preview in two regions. Cross-cloud Agent Gateway for EKS and AKS: limited preview | At parity | GA vs GA for the core; preview vs preview for cross-cloud reach. Each now reaches into the other's cloud | [72] [81] [71] [74] |
| Agent framework adoption | Strands Agents: 38.7M PyPI downloads in 30 days; 9.4k GitHub stars. bedrock-agentcore SDK: 7.6M downloads | ADK: 11.6M PyPI downloads in 30 days; 22.5k GitHub stars; 103 releases | Behind but recoverable | Open source vs open source (INDEPENDENT, M). 3.3x behind on downloads, 2.4x ahead on stars. Downloads include CI and dependency installs, so they measure deployed footprint more than developer choice. Stars measure interest | [82] [83] |
| Agent interoperability protocols | MCP supported widely. A2A only in AgentCore Runtime; broader A2A support "coming soon" for more than 14 months | Authored A2A (v1.0, now under the Agentic AI Foundation at the Linux Foundation); AP2 donated to the FIDO Alliance; MCP supported | At parity | GA vs GA. MCP became the de facto standard and both support it. A2A adoption is limited, so authorship has not produced an advantage | [84] [85] [76] |
| Managed agent payments | AgentCore payments: GA (11-29) in 5 regions, with Stripe, PayPal and Amazon Pay; x402 GA since August | AP2 open protocol (v0.2); no managed payments service found | Behind but recoverable | GA product vs open protocol (FACT, M). Agent-initiated payments are an early market; the gap matters for commerce use cases only | [86] [85] |
| Lab-built agent harness as a managed service | Claude Managed Agents for Bedrock: Public preview, 14 regions, "no additional charge" beyond Claude tokens and AWS resources (FACT, primary page checked 2026-12-05) | Google's own Managed Agents API: Preview (05-19), compute free during preview on the Gemini API. Whether Claude Managed Agents runs on Agent Platform was not verified | Insufficient evidence | Preview vs preview, different harnesses. The question that matters, whether Anthropic's harness reaches Google's platform, is open | [87] [61] [71] |

**Verdict.** The agent plumbing is at parity: runtime, memory, sandboxes, gateways and protocols are GA on both sides at similar prices. AWS's differentiation is trust and control. Greenlight and IAM agent identity are previews, but automated-reasoning checks are already GA, and Google has no formal-methods equivalent. Strands' download lead suggests more agents are being deployed on AWS's default path, though the metric is noisy. Payments matter for a narrow set of buyers.

---

## 6. Data

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| Warehouse-native AI (SQL AI functions, zero setup) | Redshift Serverless express configuration (12-01), aimed at zero-setup use. Athena powered by DuckDB: Preview | BigQuery AI functions GA; AI.SEARCH Preview (11-19); hybrid vector search; Data Engineering Agent GA | Ahead today, potentially temporary | GA vs newly launched and preview (FACT for stages). AWS's launches target BigQuery's setup advantage directly (HYPOTHESIS, M). No independent benchmark. AWS can close the setup gap within 12 months | [88] [89] [90] |
| Cross-cloud data access | Glue catalog federation with Snowflake and Databricks. AWS Context connectors for Snowflake and Databricks: Preview. No federation into Google Cloud or Azure found in the research | BigQuery cross-cloud connections to AWS, Azure and Salesforce: GA (2026-11-25) | Ahead today, potentially temporary | GA vs GA, different reach (FACT, M). Google queries data inside rival clouds; AWS federates with data platforms. Technically easy for AWS to copy; commercially awkward for the largest cloud, because it invites data out | [88] [91] |
| Semantic context layer for agents | AWS Context: GA in us-east-1, us-west-2 and eu-west-1; graph creation free. BBVA reports accuracy up from 54% to 89% (OTHER-CLAIM) | Knowledge Catalog: live, with AlloyDB integration GA (06-16); pricing not captured | Insufficient evidence | GA vs partly GA. No independent comparison | [91] [92] [93] |
| Vector search at scale | S3 Vectors hybrid search ($0.06 per GB-month). OpenSearch trillion-scale vectors in 12 regions | BigQuery hybrid vector search; AlloyDB AI: GA | At parity | GA vs GA. Availability parity; no independent benchmark of cost or recall | [94] [88] [93] |
| Operational database for AI applications | Aurora DSQL intercontinental multi-region clusters (11-19). Aurora branching: Preview | Spanner; AlloyDB AI: GA | At parity | GA vs GA. DSQL's intercontinental option removes the most visible gap against Spanner (OTHER-CLAIM, M) | [95] [93] |
| Web grounding | AgentCore web search $7 per 1K calls; Bedrock web search tool $12 per 1K; Nova grounding $0.03 per request | Google Search grounding $14 per 1K after 5K free; grounding on your own data $2.50 per 1K | Insufficient evidence | GA vs GA. Google's list price is higher than AgentCore's. No independent grounding-quality data. Search quality is Google's presumed strength, unproven here | [72] [48] [49] |

**Verdict.** Google leads where BigQuery already leads: zero-setup analytics with AI in SQL, and reach into data held in other clouds. AWS's re:Invent data launches are aimed squarely at those two points. Its free context graph is the more interesting move for agents. Vectors and operational databases are at parity. Grounding quality, where Google should be strongest, has no independent evidence.

---

## 7. Enterprise AI

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| Employee agent suite | AWS Quick: GA. Essentials $3, Professional $20, Enterprise $40 per user per month, plus $250 per account per month. Allianz runs about 100,000 users through the Quick front door (OTHER-CLAIM). Its predecessor, Amazon Q Business, is in maintenance | Gemini Enterprise: GA in Business, Standard, Plus ($30), Pay-as-you-go (GA 08-01) and Frontline editions. Workflow Builder GA; Microsoft 365 data store (11-19); Claude Opus 5.5 and Sonnet 5.5 selectable. About 90% of the Fortune 100 use it (GOOGLE-CLAIM) | At parity | GA vs GA. Features overlap and seat prices sit in the same range. Adoption claims on both sides are vendor-reported and not comparable | [96] [34] [97] [98] [20] |
| Office suite with embedded AI | Quick Docs: Public preview from December 2026 in 5 regions. Quick Sheets and Slides: Announced (dated), preview January 2027. No pricing. AWS previously shut WorkDocs | Google Workspace with Gemini: GA | Structurally ahead | GA vs preview and announced (FACT, H). An office suite's installed base takes years to build and is costly for customers to migrate. AWS is entering against two incumbents | [99] [100] [101] |
| Contact center AI | Amazon Connect agentic capabilities (11-30); Connect AI at $0.038 per minute; MUFG plans 2,500 seats (OTHER-CLAIM) | Gemini Enterprise for Customer Experience: GA status and pricing not verified | Insufficient evidence | GA vs unknown. Connect is an established product; the Google side was not researched in depth | [102] |
| Bundled coding and knowledge-work license | Kiro and Quick shared license: each $20 Kiro seat adds 500 pooled credits usable in Quick (Public preview, two regions) | Gemini Code Assist entitlement in Gemini Enterprise ends 2027-03-31; Antigravity bundling with Gemini Enterprise not captured | Insufficient evidence | Preview vs unknown. Google is retiring one bundle as AWS tests another; the effect on deals is unmeasured | [103] [104] |

**Verdict.** Google's productivity suite is a structural lead that AWS cannot close by shipping previews. At the agent-suite level the two are at parity on features and price, and neither side's adoption claims can be checked. Contact center and license bundling are open questions.

---

## 8. Coding

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| First-party coding agent and IDE | Kiro: GA (2025-11-17); Kiro for VS Code GA (11-20); Kiro Crew team workspace GA (11-30). From $20 a month. Models from Anthropic, OpenAI, xAI, Moonshot and Amazon. Absent from the Stack Overflow, JetBrains and Pragmatic Engineer surveys; the top GitHub issue is throttling | Antigravity: app, CLI, IDE extensions and SDK, GA. Gemini 4 and Claude on Pro and Ultra plans; /swarm Preview. 15% workplace use in JetBrains survey coverage (L; may cover one country). 1.5M weekly active users (GOOGLE-CLAIM, February 2026) | Ahead today, potentially temporary | GA vs GA (INDEPENDENT, L–M). Antigravity shows up in independent surveys; Kiro does not. Both trail lab-built tools: among AI coding-tool users, 65.5% use Claude Code and 58.7% use Copilot (Stack Overflow). Temporary: Google is forcing migrations from Code Assist and Gemini CLI, which can shed users, and Kiro's model choice is broader | [103] [105] [106] [107] [108] [109] [110] |
| Migration off the legacy coding assistant | Amazon Q Developer IDE plugins: end of support 2027-04-30. 1.90M VS Code installs | Gemini Code Assist: no new subscriptions since 2026-10-09; model frozen at Gemini 3.x; 5.83M VS Code installs. Gemini CLI (109.6k stars, 2.19M npm downloads) users told to move to the Antigravity CLI | At parity | Both are retiring their 2024–25 assistants within about six months of each other (FACT, H). Google has about 3x the installed base to move: more reach, and more to lose | [111] [112] [104] |
| Team and SDLC agents | Kiro Crew: shared agent workspace with its own identity, permissions and inference budget per crew; GA | Antigravity /swarm multi-agent: Preview. Antigravity enterprise controls (08-21) | Insufficient evidence | GA vs preview on features; no adoption or quality evidence on either side | [105] [113] [114] |
| Legacy code modernization | AWS Transform mainframe build agent: Preview, no charge. Cognition's Devin available inside Transform | Not researched | Insufficient evidence | Google offering not captured | [34] |
| Security-fix agents | Project C2 (LLMs with Lean proofs for concurrency bugs): limited access. AWS-CLAIM: more than 800 bugs found across 22 open-source projects | CodeMender: Public preview since 2026-07-21, near-weekly releases | Insufficient evidence | Limited preview vs public preview; no independent results on either | [34] [71] |

**Verdict.** The coding market belongs to lab-built tools, not to either cloud's own product. Between the two clouds, Google has the larger installed base and some independent survey presence. It is spending that lead on a forced migration. Gemini's quality as a coding model is the bigger issue and is rated in Models.

---

## 9. Security

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| Multicloud cloud security (CNAPP) with AI coverage | Security Hub extended to Google Cloud (11-17). Continuum GA (October 2026). AWS Assurance GA | Wiz, part of Google Cloud since 2026-03-11 ($32B); still sold on AWS, Azure and OCI. More than 95% of Wiz customers adopting AI features (GOOGLE-CLAIM) | Ahead today, potentially temporary | GA vs GA (FACT for dates). Wiz is an established multicloud product; AWS's reach into Google Cloud is weeks old. No independent coverage comparison. AWS can narrow the gap over 12–24 months, but multicloud neutrality is harder for the largest cloud to sell | [115] [20] [116] |
| Guardrail filtering price | Bedrock Guardrails content filter: $0.15 per 1M characters per policy | Model Armor: $0.10 per 1M tokens after 2M free | Ahead today, potentially temporary | GA vs GA, list prices. ESTIMATE (about 4 characters per token): Bedrock costs about $0.60 per 1M tokens per policy, about 6x Model Armor. AWS could close it with a price cut overnight | [48] [80] |
| AI asset discovery and posture | WAF discovery of LLM, MCP and A2A endpoints. Continuum for agents: gated preview | Model Armor inline on Agent Gateway: GA. Wiz AI-APP and AI-BOM (stage not stated) | Insufficient evidence | Mixed stages; no independent comparison | [81] [34] [71] [117] |
| Sovereign, on-premises and air-gapped AI | AI Factories with Claude (Opus, Sonnet and Haiku; Fable varies by geography) and OpenAI models on premises: announced 12-02 with "now delivers" wording; no price, SLA or country list; lead time about 3–6 months (INDEPENDENT, M). OpenAI on-premises status unresolved. No Bedrock found in the European Sovereign Cloud | Gemini on Google Distributed Cloud air-gapped: GA since 2025-08-28, accredited to DoD IL6. Google Cloud Dedicated (partner-operated, for example S3NS; up to 12 months disconnected). KDDI on-premises Gemini | Ahead today, potentially temporary | GA vs Announced (FACT, H for stages). Google has shipped for over a year. AWS's offer carries Claude, which some regulated buyers may prefer (OTHER-CLAIM). If AI Factories deliver on a 3–6 month lead time, AWS closes the gap by mid-2027 | [118] [119] [120] [121] [122] [123] [124] |
| Operator-access controls on accelerators | Nitro v7 "zero operator access" extended to Trainium, GPUs and Bedrock inference (AWS-CLAIM) | TPU 8tx confidential inference: Announced (undated), 2026-11-09 | Insufficient evidence | AWS claim vs Google roadmap item. The AWS claim is not independently verified; the Google item has no date. Not comparable today | [125] [29] |
| Compliance attestations for the newest models | Attestation coverage for Ergo and the newest Claude versions not captured | Attestation coverage for Gemini 4 not captured | Insufficient evidence | Neither side's list was captured | — |

**Verdict.** Google's security position rests on Wiz and on sovereign AI that has been GA for over a year. Both leads are real, and both are temporary. AWS has extended Security Hub into Google Cloud and announced on-premises Claude, which regulated buyers want. Google's guardrail price lead is easy to copy. A production-readiness note applies to Google: Agent Studio App Builder needed two server-side request forgery fixes (07-20 and 11-30), and apps built before 09-02 must be regenerated (FACT, M). AWS's equivalent record was not researched, so this is not a comparative finding.

---

## 10. Commercial

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| Price predictability for first-party models | Ergo at $1/$3 with no announced change. Claude prices on Bedrock flat or falling: a Sonnet 5 increase was cancelled, and Bedrock cut the Sonnet 5.5 cache-read price 50% (10-07). Claude prices are the same on Agent Platform | Gemini 4 Carbon and Argon doubled to $4/$20 (12-01, from $2/$10). Gemini 3.6–3.8 Flash doubles to $1.50/$7.50 (2027-01-01). Gemini 4 cache writes billed at 1.25x input (from 2027-01-12). Gemini 4 output over 32K tokens billed even when the request fails or times out (from 11-13). Regional endpoints +10% (07-01). Partial offset: 50% credit-back promotions on Argon and Flash | Materially behind | GA vs GA list-price history (FACT, H). Five price-raising changes to Google's own models take effect between July 2026 and January 2027. The cause is pricing policy, not structure, but the trust cost outlasts a reversal. Budget owners plan on annual cycles | [49] [126] [71] [61] [54] |
| Commitment and consumption tiers | Priority (+75%); Flex and Batch (−50%, not for current Claude). Reserved tier for Claude 4.5/4.6 on 1- or 3-month terms. Capacity Blocks and Savings Plans for compute | Priority (1.8x); Flex, Batch and Deferred (all −50%; Deferred GA 11-16). Provisioned Throughput from 1 week to 1 year at $7.14 to $2.74 per GSU-hour. CUDs and DWS for compute | At parity | GA vs GA (FACT, H). Shapes differ; neither is cheaper across all workloads | [48] [49] [14] [15] |
| Residency and regional surcharges | Geo and regional endpoints +10% on Claude | Regional and residency endpoints +10% on Claude and on Google models | At parity | GA vs GA (FACT, H) | [61] [49] |
| Default quota headroom and throttling | Bedrock defaults: Opus 5.5 30M tokens per minute cross-region, 15M in-region; Sonnet 5.5 6M; Haiku 5.5 and Fable 5.2 10M | Standard PayGo organization limits for Pro-class models: 500K (Tier 1), 1M, 2M, 10M (Tier 4, above $50K spend in 30 days); Flash-class 2M to 50M. Tiers apply on the global endpoint only. Shared-pool 429 errors documented, including failures at low production volume | Behind but recoverable | GA vs GA, different models (FACT for quotas; INDEPENDENT, L–M for 429 frequency). A new customer's frontier headroom on Gemini starts 15–60x below Bedrock's Opus default (ESTIMATE: 30M ÷ 2M to 500K). Management says Google is compute constrained. Recoverable as capacity lands; Provisioned Throughput is the workaround | [127] [128] [129] [36] |
| Contracted backlog | Remaining performance obligations about $578B, with a 6.1-year weighted life (FACT) | Backlog $561B (FACT) | At parity | FACT, H. Similar scale. Google Cloud grew faster in Q3 (revenue +103% y/y vs AWS +39.3%). Both backlogs are concentrated in a few AI labs (ESTIMATE, M) | [130] [131] [19] |

**Verdict.** The commercial instruments are at parity. Predictability is not. Google has raised its own model prices repeatedly and started billing failed long requests, while Claude prices on both clouds held or fell. That is a policy choice and can be reversed, but trust takes longer to rebuild than a price sheet. Quota headroom for new customers is the other weak point, and it is tied to capacity.

---

## 11. Ecosystem

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| Enterprise LLM API spend the platform can sell | Bedrock sells frontier models from Anthropic (55% of measured spend) and OpenAI (31%). Amazon's own models are not tracked | Agent Platform sells Anthropic (55%) and Google (9%, down from 21% a year earlier). No OpenAI proprietary models | Materially behind | Menlo Ventures, September 2026 (INDEPENDENT, M; Menlo is an Anthropic investor). ESTIMATE (sum of the shares of vendors whose frontier models each platform sells): about 86% on Bedrock vs about 64% on Google. Menlo measures vendor spend, some of which goes through the labs' own APIs. Menlo says Google "has not matched" the flagships since Gemini 3 Pro and its spend skews to Flash | [64] |
| Developer cloud mindshare | AWS used by 41.8% of developers (Stack Overflow 2026) | Google Cloud about one point behind Azure (25.1%) | Materially behind | INDEPENDENT, H. A long-standing gap of about 17 points. Survey use is not revenue | [132] [133] |
| Developer mindshare for first-party models | Amazon absent from Stack Overflow's list of LLM providers; no Amazon model in OpenRouter's top 10 | Google models used by 54.5% of developers (Anthropic 74.6%, OpenAI 74.3%); Stack Overflow calls Google "a distant third". Gemini 4 Neon #9 on OpenRouter | Ahead today, potentially temporary | INDEPENDENT, M–H. Ahead of Amazon, behind both labs. Ergo, as the top US open-weight model, could gain share quickly on channels like OpenRouter | [134] [133] [135] |
| Analyst positioning | Leader in the Gartner 2025 Magic Quadrant for AI Application Development Platforms (FACT) | Placement in the same report not verified (L) | Insufficient evidence | One side captured; 2026 reports not captured | [136] |
| GSI and forward-deployed engineering | FDE Competency with 22 partners; $1B FDE investment (AWS-CLAIM); a joint FDE offer with OpenAI; IBM–AWS APAC Center of Excellence | Tech Mahindra rolling Gemini Enterprise out to 50,000 staff; NTT DATA partnership. Partner programs not researched | Insufficient evidence | The Google side was not researched in depth | [137] [60] [138] |
| Marketplace for agents and AI software | About 6,000 agents and tools (AWS-CLAIM). Salesforce reports more than $8B sold through AWS Marketplace (OTHER-CLAIM). Agent mode and Express Checkout. Fees: 3% for SaaS, 1.5–3% for private offers | Google Cloud Marketplace transactions up more than 7x y/y (GOOGLE-CLAIM, Q2 2026). Agent Marketplace inside Gemini Enterprise. Absolute scale and fees not captured | Insufficient evidence | A scale claim vs a growth claim; not comparable. Missing scale data is not evidence of small scale | [139] [140] [34] [47] |
| Startup programs | AWS Activate terms not captured | Google for Startups Cloud Program: up to $350K in credits for AI startups over two years (FACT) | Insufficient evidence | One side captured | [141] |

**Verdict.** Ecosystem is where Google's position is weakest after commercial predictability. AWS reaches more developers, and its catalog covers more of measured enterprise API spend because it sells both leading labs. Google's own share of that spend has fallen by more than half in a year (Menlo, an Anthropic investor). Google's model mindshare is real against Amazon, but it is third behind the two labs. Partner, marketplace, analyst and startup comparisons need data the research did not capture.

---

## 12. Delivery

| Capability | AWS offering and status | Google offering and status | Google position | Basis | Src |
|---|---|---|---|---|---|
| Promise-to-delivery record (2020–2026) | 50 promises: 19 DELIVERED, 11 DEPRECATED-REPOSITIONED, 6 LIMITED-AVAILABILITY, 4 PARTIAL, 4 DELAYED, 3 UNVERIFIABLE, 2 DELIVERED-LIMITED-ADOPTION, 1 ASPIRATIONAL-NOT-COMMITMENT, 0 MISSED-EXPLICIT. Of 9 dated commitments: 4 on time, 3 late (median slip 5.1 months), 1 preview only, 1 unverifiable | 34 promises: 14 DELIVERED, 6 DEPRECATED-REPOSITIONED, 4 PARTIAL, 4 UNVERIFIABLE, 3 LIMITED-AVAILABILITY, 2 DELAYED, 1 DELIVERED-LIMITED-ADOPTION, 0 MISSED-EXPLICIT. Of 10 dated commitments: 5 on time, 2 late (median slip 2.3 months), 1 pending, 2 unverifiable | At parity | The study's re-rated promise-to-delivery ledger, `04-promise-delivery-ledger.md` (FACT for counts; the sample is judgmental). Delivered: 38% AWS vs 41% Google. Repositioned: 22% vs 18%. Delayed: 8% vs 6%. Google is slightly better on dated commitments, but with 9 and 10 cases one commitment moves the rate by 10 points, so the samples cannot separate them. Neither has an explicit miss | — |
| Preview-to-GA speed | Median preview-to-GA about 4.5 months (2023–25 AI and data software) | Median announcement-to-GA about 7–8 months (n=10) | Insufficient evidence | The two medians measure different intervals (preview start vs announcement) on different samples. Not comparable | — |
| Infrastructure GA on the promised date | Trn3 GA on its launch day (2025-12-02). P7-VeraRubin and P7-Rubin GA on their launch day (2026-12-01). Trainium3SR: limited preview, unpriced | Ironwood: "GA in coming weeks" (2025-11-06); release notes show Preview 2025-11-24 and GA 2026-03-31, about 5 months later. TPU 8t and 8i: "GA later this year" (2026-04-22); not on the price sheet, zone list or release notes on 2026-12-05 | Behind but recoverable | GA at launch vs delayed and pending (FACT, H). TPU is Google's core infrastructure differentiator, so slips cost more there than anywhere else. Recoverable: TPU 8 on a public price sheet resets the record | [3] [30] [142] [2] [27] [15] [28] |
| Model lifecycle and product churn | Q Business and Bedrock Agents Classic in maintenance (2026-07-30). Q Developer IDE end of support 2027-04-30. Nova Canvas, Reel and Sonic v1 end of life. DevOps Agent renamed Ops Agent; Security Agent folded into Continuum. CodeCatalyst and Cloud9 closed to new customers. Bedrock now allows 45-day Legacy periods for models launched from 2026-09-07; Ergo carries a 45-day end-of-life notice | Gemini 4 Argon deprecated on the Gemini API about 10 weeks after launch, auto-routed to Carbon from 12-15. Flash 3.6 and 3.7 retire 2027-01-28, after 5–6 months. Gemini 2.5 retired October 2026. Project Mariner shut 2026-05-04. Vertex AI and Agentspace renamed. Vertex AI Extensions shut. Code Assist sunset | Behind but recoverable | Realized churn vs permitted churn (FACT, H). Both churn. Google's churn hits production model endpoints on a clock of weeks to months, which forces re-validation. AWS's has mostly hit apps and tools, though its new 45-day policy permits the same pace. Recoverable with a published minimum support window | [143] [53] [71] [104] [54] [42] [111] |
| Newest-model in-region availability in APAC | Claude Opus 5.5 geo profiles for Japan and Australia; Sonnet 5.5 for Australia only. Seoul and Singapore in-region with "limited model selection". Elsewhere global routing only; no Hong Kong | Gemini 4 Neon, Hydrogen and Carbon are global-only in Gemini Enterprise; Neon has global, us and eu endpoints only. In-country processing for Gemini 3.5 Flash (AU, IN, JP, SG), Argon (SG) and 2.5 Flash (also KR), but outside the US and EU it requires Single Zone Provisioned Throughput. Claude on Agent Platform in APAC: Singapore only | Behind but recoverable | GA vs GA (FACT, M–H). Mixed by market: AWS leads for the newest frontier models in Japan and Australia; Google leads on in-country processing of older models in India and Singapore. For regulated buyers who want the newest model in country, AWS leads today | [144] [145] [146] [59] [147] |
| APAC public-sector incumbency | Japan Government Cloud: 1,564 municipalities on AWS. 14 APAC regions | Japan Government Cloud: 8 municipalities on Google (OCI 461). 12 APAC regions; Bangkok opened 2026-01-21; Malaysia and New Zealand pending | Materially behind | FACT, H (press data). Public-sector incumbency compounds through accreditation and migration cost. Specific to Japan and ANZ; not a pan-APAC verdict | [148] [149] [150] |
| Service reliability | us-east-1 outage in October 2025, about 14.5 hours, which also hit Amazon Connect. AWS post-event summaries list no 2026 events | Global outage in June 2025, about 3 hours, which hit Gemini on Vertex. Gemini API global endpoint outage on 2026-02-27, 1 hour 58 minutes | Insufficient evidence | Incident lists are not availability rates. Neither publishes per-service AI uptime | [151] [152] |

**Verdict.** The long-run delivery records are similar. The differences are in what gets churned and when. Google churns production model endpoints on short clocks and has slipped its two most recent TPU generations. AWS churns apps and tools, ships infrastructure on launch day, and now permits fast model retirements too. In APAC, AWS's public-sector incumbency in Japan is a durable advantage. Newest-model availability is split by market.

---

## Summary heat table

Counts of capabilities by Google position. Each capability counts once.

| Layer | Structurally ahead | Ahead today, potentially temporary | At parity | Behind but recoverable | Materially behind | Structurally disadvantaged | Insufficient evidence | Total |
|---|---|---|---|---|---|---|---|---|
| Silicon | 1 | 3 | 2 | 1 | 0 | 0 | 1 | 8 |
| Infrastructure | 0 | 0 | 0 | 3 | 0 | 0 | 4 | 7 |
| Models | 1 | 4 | 0 | 4 | 0 | 0 | 0 | 9 |
| Model platforms | 0 | 2 | 2 | 1 | 0 | 1 | 3 | 9 |
| Agents | 0 | 0 | 5 | 3 | 0 | 0 | 2 | 10 |
| Data | 0 | 2 | 2 | 0 | 0 | 0 | 2 | 6 |
| Enterprise AI | 1 | 0 | 1 | 0 | 0 | 0 | 2 | 4 |
| Coding | 0 | 1 | 1 | 0 | 0 | 0 | 3 | 5 |
| Security | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 6 |
| Commercial | 0 | 0 | 3 | 1 | 1 | 0 | 0 | 5 |
| Ecosystem | 0 | 1 | 0 | 0 | 2 | 0 | 4 | 7 |
| Delivery | 0 | 0 | 1 | 3 | 1 | 0 | 2 | 7 |
| **Total** | **3** | **16** | **17** | **16** | **4** | **1** | **26** | **83** |

**Reading the table.**

- Google's three structural leads are the TPU scale-up domain, its own frontier models against Amazon's, and Workspace against a preview office suite.
- Most of Google's leads (16) are of the temporary kind. AWS has a credible path to close at least half of them within 12 months, mostly through partner model releases on Bedrock and price moves.
- Google's material deficits are commercial and go-to-market, not technical: price predictability, measured API spend, developer mindshare and Japan's public sector. Its one structural disadvantage, OpenAI access, is contractual.
- Insufficient evidence (26) mostly reflects research depth on specific Google products and AWS's SLA, not a finding about either vendor.

---

## Where the matrix could mislead

### Benchmark volatility

- The model rows use an AA Intelligence Index v5.0.2 and LMArena snapshot from 2026-12-04/05. Frontier rankings change with each release. A single Claude, GPT or Gemini launch can flip three or four rows within weeks.
- Throughput readings move fast. Ergo measured 147 tokens/s median on OpenRouter at launch, 188–209 over three days, and about 300 on AA by 12-05, against a 400+ claim.
- The silicon rows rest on SemiAnalysis studies that had vendor help on both sides (AWS engineers for Trainium3; Google and partner submissions for TPU). Neither vendor submits current chips to MLPerf.
- Download counts (PyPI, npm, VS Code installs) include automated installs and measure footprint, not active use.

### List price versus negotiated price

- Every price comparison uses list prices, mostly in US regions. Enterprise buyers pay negotiated rates: committed-use and private-pricing discounts, credits, and promotions such as Google's 50% credit-back on Argon and Flash. Effective prices could reverse a row. [INPUT: distribution of negotiated discounts on Gemini, Claude-on-Agent-Platform and TPU deals versus list]
- Per-FLOP silicon prices use peak dense FP8, not delivered throughput, and compare different purchase shapes (1–3 year commitments vs short reserved blocks).
- Cost per task depends on the workload. AA's index tasks and its 7:2:1 blend of input, output and cache tokens are one workload, not every customer's.

### Preview-versus-GA asymmetries

- Much of what AWS announced at re:Invent is preview: Greenlight, IAM agent identity, Bedrock Gateway, Continuum for agents, Claude Managed Agents, Quick Docs, Trainium3SR and AI Factories with Claude. Much of what Google launched earlier in 2026 is GA. A count of re:Invent launches overstates AWS's shipped position. The matrix compares stage with stage where it can.
- The reverse also applies. Google labels Gemini 4 Neon GA, but access is limited to verified enterprise customers in select regions. A GA label on a gated model overstates Google's shipped position.
- Technical availability is not production readiness. Several Google GA items (Gemini 4 models) lack a latency SLO. Several AWS GA items have no captured SLA.

### Regional differences

- Most rows describe the US. Ironwood's public zones are in us-central1 only (the price sheet also lists europe-west2). P7 Rubin capacity is in one region per instance type. Gemini 4's newest models are global, US or EU only.
- In APAC the picture splits by country: AWS leads on the newest models in Japan and Australia and on Japan's public sector; Google leads on in-country processing in India and Singapore. One APAC rating would mislead.

### Structural cautions

- Rows are not equally weighted. One structural lead in scale-up silicon is not offset by one temporary lead in guardrail pricing. The heat table counts; it does not weigh.
- Anthropic sits on both sides. Several "At parity" rows hold because Anthropic sets Claude's prices and launch dates for both clouds. A change in Anthropic's distribution terms would move several rows at once.
- Menlo Ventures, the source for enterprise API spend shares, is an Anthropic investor.
- Vendor adoption claims (Gemini Enterprise's Fortune 100 share, AWS Marketplace listings, Quick usage) are not comparable and were not used to set positions.

---

## Evidence conflicts resolved

1. **Claude Managed Agents pricing on Bedrock.** The pricing brief gave $0.08 per session-hour plus tokens; the AI inventory said no extra charge. The AWS What's New page (checked 2026-12-05) says: "There's no additional charge for Claude Managed Agents: you pay only for the Claude models and AWS resources your agents use." Anthropic's pricing page applies its $0.08 session-hour fee to its own platform and says that on Bedrock "AWS bills Claude Managed Agents usage, and the rates in this section don't apply." **Resolution (shared across the study):** no extra charge on Bedrock during the preview; the $0.08 session-hour fee is Anthropic's own-platform price. Post-preview Bedrock pricing is unannounced. [87] [61]
2. **OpenAI models on Bedrock.** **Resolution (shared across the study):** GA for GPT-5.6, GPT-6 Astra, GPT-6.2 Astra and GPT-6.2 Sol. The Daybreak cyber models are gated to eligible customers. The base GPT-6 Sol and Luna models are probably GA (HYPOTHESIS); one research brief listed them as eligible-only. GPT-6.2 Cyber is "coming soon". OpenAI models in AI Factories are unresolved: About Amazon says they can run on premises "for the first time"; iTWire calls it a stated intention. [60] [54] [153]
3. **Ironwood GA date.** Google's blog said on 2025-11-06 that GA would come "in the coming weeks". Cloud TPU release notes show Preview on 2025-11-24 and GA on 2026-03-31, the date an independent tracker also gives. **Resolution (shared across the study):** GA on 2026-03-31, per the release notes. Either date puts Ironwood GA well before re:Invent 2026, so no position depends on the choice. [142] [2] [154]
4. **AWS AI revenue.** AWS gave no AI revenue figure at re:Invent. The "more than $25B" AI run-rate is from the Q2 2026 call (AWS-CLAIM). It is separate from the chips business (Graviton, Trainium and Nitro), which AWS also put above $25B a year. [35]
5. **Trainium in APAC and Trainium2 availability.** The JAPAC brief found no source for Trainium in APAC. The AWS instance-by-region table lists Trn2 in Tokyo, Mumbai, Hyderabad and Melbourne. Separately, the study's delivery ledger now rates Trainium2 LIMITED-AVAILABILITY: it launched in one region and remains sold out. **Resolution:** the matrix cites the region table for where Trn2 is listed and the ledger rating for whether capacity can be bought. [40]
6. **AI Factories status.** One research pass got a 404 on the What's New page; another cites it. **Resolution:** treated as announced with "now delivers" wording, with no published price, SLA or country list, and a reported lead time of about 3–6 months. [121] [124]
7. **Claude Fable 5.2 fast mode.** Anthropic's announcement lists it for Google Cloud and not for AWS (M). The pricing brief's "first-party only" note refers to Anthropic's own price list. [62]
8. **Bedrock Reserved tier.** It covers Claude 4.5/4.6 and Haiku 4.5, not Claude 5.x, which narrows the shared fact that "Bedrock sells a Reserved tier". [48]
9. **TPU 8t and 8i.** One brief marks them delayed; the Google ledger marks them unverifiable until the "later this year" window closes. **Resolution:** "GA not verified; due by 2026-12-31". [27]
10. **Smaller items.** The Gemini 2.5 retirement date is given as 10-16 and 10-20 in different sources, so this document says "October 2026". Agent Platform's Opus 5.5 global batch price ($2.50/$12.50) is treated as a probable page error.

---

## Sources

1. TPU7x (Ironwood) — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/tpu7x
2. Cloud TPU release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
3. Amazon EC2 Trn3 UltraServers — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/instance-types/trn3/
4. The Iron(wood) Throne — SemiAnalysis, 2026-11-05. https://newsletter.semianalysis.com/p/tpu-strikes-the-king
5. The Everything Store Now Sells Annapurna Silicon — SemiAnalysis, 2026-12-04. https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna
6. Gemini 4 Argon model card — Google DeepMind, 2026-10-13. https://deepmind.google/models/model-cards/gemini-4-argon/
7. Amazon's Trainium Takes a Strike at the Training King — SemiAnalysis, 2026-10-23. https://newsletter.semianalysis.com/p/amazons-trainium-takes-a-strike-at
8. Anthropic and Amazon expand collaboration for up to 5 GW — Anthropic, 2026-04-20. https://www.anthropic.com/news/anthropic-amazon-compute
9. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
10. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
11. LMArena text results — Pydantic AI Model Registry, 2026-12-04. https://pydantic.dev/models/benchmarks/lmarena/
12. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
13. MLCommons inference results v6.0 — GitHub, 2026-12-05 (accessed). https://github.com/mlcommons/inference_results_v6.0/tree/main/closed
14. Amazon EC2 Capacity Blocks for ML pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/capacityblocks/pricing/
15. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
16. AWS Neuron SDK release notes — AWS, 2026-11-30. https://awsdocs-neuron.readthedocs-hosted.com/en/latest/release-notes/index.html
17. AWS Neuron SDK issues — GitHub, 2026-12-05 (accessed). https://github.com/aws-neuron/aws-neuron-sdk/issues
18. Run a calculation on a Cloud TPU VM using PyTorch (deprecation notice) — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/run-calculation-pytorch
19. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
20. Alphabet (GOOGL) Q3 2026 Earnings Call Transcript — The Motley Fool, 2026-10-29. https://www.fool.com/earnings/call-transcripts/2026/10/29/alphabet-googl-q3-2026-earnings-call-transcript/
21. Google TPU Lease: Meta Nears Deal for 75% of Blackstone-Backed Crux AI Capacity — Tech Times (citing Bloomberg), 2026-12-03. https://www.techtimes.com/articles/332116/20261203/google-tpu-lease-meta-nears-deal-75-blackstone-backed-crux-ai-capacity-not-yet-online.htm
22. Amazon (AMZN) Q1 2026 Earnings Call Transcript — The Motley Fool, 2026-04-29. https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/
23. Expanding our use of Google Cloud TPUs and services — Anthropic, 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
24. Broadcom Form 8-K — SEC, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
25. Amazon unveils Trainium3SR — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
26. Analysis: Trainium3SR — i10x, 2026-12-02. https://i10x.ai/news/analysis-amazon-trainium3sr-sram-decode-chip-cerebras
27. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
28. TPU regions and zones — Google Cloud docs, 2026-12-02. https://docs.cloud.google.com/tpu/docs/regions-zones
29. Google Marks First 4-TPU Year with 8tx and 8i Max — TrendForce, 2026-11-10. https://www.trendforce.com/news/2026/11/10/news-google-marks-first-ever-4-tpu-year-with-8tx-and-8i-max-as-8i-max-doubles-hbm-bandwidth-to-tackle-memory-wall/
30. EC2 P7-VeraRubin and P7-Rubin GA — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-p7-verarubin-rubin-available/
31. GPU machine types — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/compute/docs/gpus
32. Google Cloud and NVIDIA Announce General Availability of NVIDIA Vera Rubin Infrastructure — NVIDIA, 2026-10-21. https://blogs.nvidia.com/blog/google-cloud-vera-rubin-infrastructure/
33. Accelerator-optimized pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/compute/pricing/accelerator-optimized
34. 2026 AWS re:Invent News Briefing — About Amazon, 2026-12-03. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
35. Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/
36. 2026 Q1 Earnings Call transcript — Alphabet, 2026-04-29. https://s206.q4cdn.com/479360582/files/doc_events/2026/Apr/29/2026_Q1_Earnings_Transcript.pdf
37. ElastiCache distributed KV caching — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/announcing-distributed-kv-caching-for-self-hosted-llms-with-amazon-elasticache/
38. Amazon SageMaker HyperPod introduces Global Inference Gateway — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/sagemaker-hyperpod-global-gateway/
39. Lambda GPU on Managed Instances — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-lambda-gpu-managed-instances/
40. Amazon EC2 instance types by Region — AWS docs, 2026-12-05 (accessed). https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-regions.html
41. Amazon Ergo — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
42. Amazon Ergo-1.0 model card — AWS Bedrock User Guide, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
43. Google models (Agent Platform) — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models
44. Artificial Analysis homepage (Capability Index) — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/
45. LMArena Agent Index — BenchLeader, 2026-12-05 (accessed). https://www.benchleader.com/benchmarks/lmarena_agent_index
46. WebDev Arena November ranking — Neoteo, 2026-11. https://www.neoteo.com/en/claude-opus-55-leads-the-reported-november-webdev-arena-ranking
47. 2026 Q2 Earnings Call transcript — Alphabet, 2026-07-22. https://s206.q4cdn.com/479360582/files/doc_events/2026/Jul/22/2026_Q2_Earnings_Transcript.pdf
48. Amazon Bedrock pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/bedrock/pricing/
49. Agent Platform pricing (Google models) — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
50. Amazon Ergo 1.0 providers — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/amazon/ergo-1.0
51. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
52. Speech to Speech leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/speech-to-speech
53. Models (Gemini API) — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/models
54. Document history for the Amazon Bedrock User Guide — AWS, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html
55. Amazon-FMR/Ergo — Hugging Face, 2026-12-01. https://huggingface.co/Amazon-FMR/Ergo
56. Amazon Ergo: A fast, cost-effective open-weights model — Hacker News, 2026-12-01. https://news.ycombinator.com/item?id=50718402
57. Amazon Ergo 1.0 Review: Benchmarks, Pricing and Our Tests vs Claude Opus 5.5 — AI/ML API blog (a reseller), 2026-12-01. https://aimlapi.com/blog/amazon-ergo-review
58. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
59. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
60. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
61. Pricing — Claude API Docs — Anthropic, 2026-12-05 (accessed; re-checked for the Managed Agents conflict). https://platform.claude.com/docs/en/about-claude/pricing
62. Claude Fable 5.2 and Mythos 5.2 — Anthropic, 2026-11-09. https://www.anthropic.com/news/claude-fable-and-mythos-5-2
63. Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
64. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
65. AWS Price List API, AmazonBedrockFoundationModels — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/region_index.json
66. Gemini Online Inference API SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
67. AI cost governance — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/
68. Amazon Bedrock Gateway and smart routing (gated preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
69. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
70. Welcome to Gemini at Work 2026 — Google Cloud blog, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
71. Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
72. AWS Price List API, AmazonBedrockAgentCore — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockAgentCore/current/region_index.json
73. Quotas for Amazon Bedrock AgentCore — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/bedrock-agentcore-limits.html
74. Gemini Enterprise Agent Platform pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
75. Agent quotas — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas
76. Release notes for Amazon Bedrock AgentCore — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html
77. AWS IAM agent and workload identity (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/
78. AWS Greenlight (Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview
79. AWS re:Invent takeaways: provable security could unlock agents — SiliconANGLE, 2026-12-04. https://siliconangle.com/2026/12/04/aws-re-invent-takeaways-provable-security-could-unlock-agents-awsreinvent/
80. Model Armor — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/security/products/model-armor
81. AWS Continuum for agents (gated preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-continuum-for-agents-gated-preview/
82. pypistats: strands-agents — pypistats.org, 2026-12-05 (accessed). https://pypistats.org/api/packages/strands-agents/recent
83. google-adk — PyPI, 2026-12-03. https://pypi.org/project/google-adk/
84. A2A Protocol — Linux Foundation, 2026-12-05 (accessed). https://a2a-protocol.org/latest/
85. Agent Payments Protocol — AP2, 2026-12-05 (accessed). https://ap2-protocol.org/
86. AgentCore payments supports agentic e-commerce — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/
87. Claude Managed Agents for Amazon Bedrock is now available in preview — AWS What's New, 2026-12-01 (fetched 2026-12-05 to settle the pricing conflict). https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
88. BigQuery release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
89. Redshift Serverless express configuration — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/redshift-serverless-express-configuration/
90. Athena powered by DuckDB (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb
91. AWS Context is now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/
92. AWS re:Invent 2026 Data & AI Keynote transcript — The Singju Post, 2026-12-02. https://singjupost.com/aws-reinvent-2026-data-ai-keynote-w-dr-swami-sivasubramanian-transcript/
93. AlloyDB release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/alloydb/docs/release-notes
94. S3 Vectors hybrid search — AWS What's New, 2026-11-16. https://aws.amazon.com/about-aws/whats-new/2026/11/s3-vectors-hybrid-search/
95. Aurora DSQL intercontinental — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aurora-dsql-intercontinental-multi-region-clusters/
96. Amazon Quick Suite pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/quick/pricing/
97. Gemini Enterprise editions — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/enterprise/docs/editions
98. Gemini Enterprise release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
99. Quick Docs (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-docs-preview/
100. AWS Quick's new AI-native productivity tools — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work
101. Amazon wants you to forget it killed its last office suite so you'll try its new office suite — The Register, 2026-11-30. https://www.theregister.com/saas/2026/11/30/amazon-wants-you-to-forget-it-killed-its-last-office-suite-so-youll-try-its-new-office-suite/5313451
102. Amazon Connect Customer new agentic AI capabilities — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/amazon-connect-new-agentic-ai-capabilities
103. Kiro pricing — AWS, 2026-12-05 (accessed). https://kiro.dev/pricing/
104. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
105. Shared Kiro Crew — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/kiro-crew-shared-ai-agent-enterprise
106. kirodotdev/Kiro issues — GitHub, 2026-12-05 (accessed). https://github.com/kirodotdev/Kiro/issues?q=is%3Aissue%20sort%3Areactions-%2B1-desc
107. Google Antigravity — Pricing — Google, 2026-12-05 (accessed). https://antigravity.google/pricing
108. JetBrains Developer Ecosystem 2026 coverage — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
109. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
110. Stack Overflow 2026 survey: the AI coding agents devs use — Agentic Weekly, 2026-11-09. https://www.agenticweeklyhq.com/posts/stack-overflow-2026-survey-ai-coding-agents-what-developers-use
111. Amazon Q Developer — AWS, 2026-12-05 (accessed). https://aws.amazon.com/q/developer/
112. Amazon Q extension — Visual Studio Code Marketplace, 2026-12-05 (accessed). https://marketplace.visualstudio.com/items?itemName=AmazonWebServices.amazon-q-vscode
113. Shared Kiro Crew: what it costs and lacks — i10x.ai, 2026-12-01. https://i10x.ai/news/shared-kiro-crew-aws-team-coding-agent-memory-skills-costs
114. Expanding Google Antigravity for enterprise customers — Google Cloud blog, 2026-08-21. https://cloud.google.com/blog/products/ai-machine-learning/expanding-google-antigravity-for-enterprise-customers
115. Google completes acquisition of Wiz — Google Cloud blog, 2026-03-11. https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz
116. Security Hub extends to Google Cloud — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/security-hub-gcp/
117. 7 highlights and announcements from Google Cloud Next '26 — Google, 2026-04-24. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-next-26-recap/
118. Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
119. Google Distributed Cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/distributed-cloud
120. Sovereign cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/sovereign-cloud
121. AWS AI Factories now bring Anthropic and OpenAI models on-premises — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/
122. AWS and Anthropic extend partnership (Claude on-premises) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
123. AWS will let you run Claude on-prem so you don't have to trust Anthropic with your data — The Register, 2026-12-02. https://www.theregister.com/ai-and-ml/2026/12/02/aws-will-let-you-run-claude-on-prem-so-you-dont-have-to-trust-anthropic-with-your-data/5314063
124. AWS re:Invent 2026 day 3: Claude goes on-premises, Aurora learns to branch — iTWire, 2026-12-03. https://itwire.com/business-it-news/data/aws-re-invent-2026-day-3-claude-goes-on-premises-aurora-learns-to-branch-and-swami-sivasubramanian-says-agents-are-built-on-data
125. Transcript: AWS re:Invent 2026 CEO Keynote — The Singju Post, 2026-12-01. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/
126. Gemini Developer API pricing — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/pricing
127. Standard PayGo — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
128. Amazon Bedrock endpoints and quotas — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/general/latest/gr/bedrock.html
129. Google Vertex not suitable for small production workloads in practice? Error 429 — Google Developer forums, 2026-02-19. https://discuss.google.dev/t/google-vertex-not-suitable-for-small-production-workloads-in-practice-error-429-resources-exhausted/332643
130. Amazon Form 10-Q Q3 2026 — SEC, 2026-10-30. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm
131. Amazon.com Announces Third Quarter Results — Amazon IR, 2026-10-29. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
132. Stack Overflow Survey: AWS Leads Cloud Usage, Azure and Google Nearly Tied — Virtualization Review, 2026-10-06. https://virtualizationreview.com/articles/2026/10/06/stack-overflow-survey-aws-leads-cloud-usage-azure-and-google-nearly-tied.aspx
133. Stack Overflow Developer Survey 2026 — Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
134. The results of the 2026 Developer Survey are here — Stack Overflow, 2026-10-06. https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/
135. OpenRouter Rankings — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/rankings
136. AWS analyst reports (Gartner 2025 Magic Quadrant for AI Application Development Platforms) — AWS, 2025. https://aws.amazon.com/resources/analyst-reports/
137. FDE Competency — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/fde-competency-services-partners/
138. Tech Mahindra and Google Cloud expand strategic partnership — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
139. Marketplace agent mode — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace/aws-marketplace-agent-mode-expansion
140. Understanding listing fees for AWS Marketplace sellers — AWS docs, 2026-12-05 (accessed). https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html
141. Google for Startups Cloud Program — AI — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/startup/ai
142. Announcing Ironwood TPUs General Availability and new Axion VMs — Google Cloud blog, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
143. Model versions and lifecycle — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
144. Claude Opus 5.5 model card — AWS Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html
145. Inference profiles with limited model selection — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-limited-model-selection.html
146. Gemini Enterprise locations — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/locations
147. Data residency — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
148. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
149. Google Cloud launches new cloud region in Thailand — Google Cloud Press Corner, 2026-01-21. https://www.googlecloudpresscorner.com/2026-01-21-Google-Cloud-Launches-New-Cloud-Region-in-Thailand,-Bolstering-its-Commitment-to-Advancing-the-Countrys-AI-Driven-Digital-Economy
150. Google announces US$15B Malaysia investment — Google Cloud Press Corner, 2026-11-04. https://www.googlecloudpresscorner.com/2026-11-04-Google-Announces-Digital-Infrastructure-Expansion-Local-Jobs-Water-Replenishment-and-Clean-Energy-Initiatives-with-US-15-Billion-Malaysia-Investment
151. Summary of the Amazon DynamoDB Service Disruption — AWS, 2025-10. https://aws.amazon.com/message/101925/
152. Google Cloud Service Health summary — Google, 2026-12-05 (accessed). https://status.cloud.google.com/summary
153. AWS re:Invent 2026 wrap: AI agents get a home, a budget, a rulebook and a security guard — iTWire, 2026-12-04. https://itwire.com/business-it-news/data/aws-re-invent-2026-wrap-ai-agents-get-a-home-a-budget-a-rulebook-and-a-security-guard
154. Google TPU pricing vs Nvidia GPUs — Vitna, 2026-11-22. https://vitna.ai/posts/google-tpu-pricing
