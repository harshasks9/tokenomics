# Pricing, quotas and limits: AWS vs Google Cloud AI (as of 2026-12-05)

Agent: `pricing`. All prices are list prices in USD and were checked on 2026-12-05 against the official pricing pages, AWS Price List API offer files, or official docs. Machine-readable records are in `pricing.json`: 1,493 price records, 85 quota records, 39 facts and 17 gaps. Evidence label is FACT (official list price) unless marked otherwise. Base regions are us-east-1 and us-central1/global. APAC regions are shown where their prices differ. The WebSearch budget ran out partway through this run, so the later items come only from direct fetches of known official URLs. Anything not captured is listed under Gaps.

## Headline findings

1. **Claude list prices match across all three channels.** Anthropic 1P, the Bedrock global endpoint and the Vertex AI global endpoint charge the same per-token prices for every current Claude model [1][2][5]. Examples: Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, Haiku 5.5 $0.10/$0.50, Fable 5.2 $8/$40 per 1M input/output tokens.
2. **Both clouds charge the same +10% for residency.** Bedrock regional and geo cross-region endpoints and Vertex regional and US/EU multi-region endpoints cost 1.1x the global price. Anthropic 1P `inference_geo=us` is also 1.1x [1][2][5][26]. On Bedrock, global cross-region inference is described as "approximately 10% savings" [26].
3. **Bedrock charges the same in APAC; only availability differs.** Bedrock Claude prices are the same in us-east-1, Tokyo, Mumbai, Sydney, Singapore and Seoul [2]. Regional (+10%) SKUs for Opus 5.5 and Haiku 5.5 exist only in us-east-1, Tokyo and Sydney. Sonnet 5.5 has regional SKUs in us-east-1 and Sydney, and the Tokyo file has no Sonnet 5.5 SKU at all. Mumbai, Singapore and Seoul list only global SKUs for the newest models. On Vertex, the newest Claude models are offered only globally or in the US/EU multi-region. Regional Claude tabs exist only for older models, in us-east5, europe-west1, asia-southeast1 and asia-east1. Vertex has no Tokyo, Mumbai, Sydney or Seoul Claude pricing [5].
4. **Batch and reserved capacity are split between the clouds.**
   - Vertex offers 50% batch pricing, including batch cache write/hit prices, on every current Claude model, including Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.2 [5].
   - Bedrock lists Claude batch only for Haiku 4.5, Sonnet 4/4.5/4.6, Opus 4.5/4.6 and Opus 5 [2].
   - Bedrock has a Reserved tier for Claude 4.5/4.6, priced per 1M tokens-per-minute-hour on 1- or 3-month terms [2]. Vertex sells Provisioned Throughput instead; its prices were not captured.
5. **Vertex Opus 5.5 batch looks mispriced.** The global batch price is listed at $2.50/$12.50, above Anthropic's $2/$10 and above Vertex's own US multi-region batch price of $2.20/$11 [5]. Treat it as a probable page error (confidence M).
6. **Google prices for open-weight models are lower.** gpt-oss-120b costs $0.09/$0.36 on Vertex against $0.15/$0.60 on Bedrock, which is 40% lower. Qwen3 Coder 480B input costs $0.22 on Vertex against $0.45 on Bedrock [4][5].
7. **Gemini prices are rising.**
   - Gemini 4 Carbon and Argon doubled to $4/$20 on 2026-12-01 when the promotion ended.
   - Gemini 3.6/3.7/3.8 Flash double to $1.50/$7.50 on 2027-01-01.
   - Gemini 4 starts charging for cache writes on 2027-01-12.
   - Robotics-ER 2.0 and the Gemini 3.8 Flash/Flash-Lite TTS previews double on 2027-01-01 [29].
   - Since 2026-11-13, Gemini completions over 32K tokens are billed even when the request fails [6].
8. **Claude prices are flat or falling.** The Sonnet 5 increase to $3/$15 was cancelled [1]. Bedrock cut the Sonnet 5.5 cache-read price by 50% on 2026-10-07 [3].
9. **Agent runtime unit prices are close.**
   - AgentCore Runtime v1 costs $0.0895/vCPU-hr plus $0.00945/GB-hr. Google Agent Compute costs $0.085/vCPU-hr plus $0.009/GiB-hr [7][8].
   - AgentCore Runtime v2 (Graviton) costs more, at $0.1276/vCPU-hr.
   - Gateways cost about the same: AWS $5 per 1M calls, Google about $5.67 per 1M.

## 1. Model inference

### 1a. Claude: same model, three channels (per 1M tokens, global endpoint unless noted)

| Model | Anthropic 1P in/out | Bedrock global in/out | Bedrock regional/geo | Vertex global | Vertex US/EU multi-region | Cache hit (1P = BR = VX) | Batch in/out: 1P / Bedrock / Vertex |
|---|---|---|---|---|---|---|---|
| Fable 5.2 (Mythos 5.2 same) | 8 / 40 | 8 / 40 | 8.80 / 44 | 8 / 40 | 8.80 / 44 | 0.20 | 4/20 · n/a · 4/20 |
| Fable 5.1 | 10 / 50 | 10 / 50 | 11 / 55 | 10 / 50 | 11 / 55 | 0.25 | 5/25 · n/a · 5/25 |
| Opus 5.5 | 4 / 20 | 4 / 20 | 4.40 / 22 | 4 / 20 | 4.40 / 22 | 0.20 | 2/10 · **n/a** · **2.50/12.50 (anomaly)** |
| Opus 5 (= 4.5–4.8 list) | 5 / 25 | 5 / 25 | 5.50 / 27.50 | 5 / 25 | 5.50 / 27.50 | 0.50 | 2.5/12.5 · 2.5/12.5 · 2.5/12.5 |
| Sonnet 5.5 | 2 / 10 | 2 / 10 | 2.20 / 11 | 2 / 10 | 2.20 / 11 | 0.10 | 1/5 · **n/a** · 1/5 |
| Sonnet 5 | 2 / 10 | 2 / 10 | 2.20 / 11 | 2 / 10 | 2.20 / 11 | 0.20 | 1/5 · n/a · 1/5 |
| Sonnet 4.6 | 3 / 15 | 3 / 15 | 3.30 / 16.50 | 3 / 15 | regional only | 0.30 | 1.5/7.5 · 1.5/7.5 · 1.5/7.5 |
| Haiku 5.5 (≤100K) | 0.10 / 0.50 | 0.10 / 0.50 | 0.11 / 0.55 | 0.10 / 0.50 | 0.11 / 0.55 | 0.01 | 0.05/0.25 · n/a · 0.05/0.25 |
| Haiku 5.5 (>100K) | 0.50 / 2.50 | 0.50 / 2.50 | 0.55 / 2.75 | 0.50 / 2.50 | 0.55 / 2.75 | 0.05 | — |
| Haiku 4.5 | 1 / 5 | 1 / 5 | 1.10 / 5.50 | 1 / 5 | regional only | 0.10 | 0.5/2.5 · 0.5/2.5 · 0.5/2.5 |

Sources: [1][2][5]. Notes:
- **Cache writes** cost 1.25x input for the 5-minute TTL and 2x input for the 1-hour TTL on all three channels.
- **Fast mode (1P only):** Fable/Mythos 5.2 $16/$80; Opus 5.5 $8/$40; Opus 5 $10/$50 (research preview) [1].
- **Long context:** Claude 4.6+ models, except Haiku 5.5, get the full 1M context at the standard price.
- **Bedrock-only models:** Mythos Preview is regional only at $27.50/$137.50, and Mythos 5 is regional only at $11/$55 [2].
- **Bedrock Reserved tier** (per 1M TPM-hour, global; geo +10%):
  - Sonnet 4.5/4.6: 1-month $0.18 input / $0.90 output; 3-month $0.162 / $0.81.
  - Opus 4.5/4.6: 1-month $0.30 / $1.50; 3-month $0.27 / $1.35.
  - Haiku 4.5: 1-month $0.06 / $0.30; 3-month $0.054 / $0.27 [2]. The unit label needs confirming (confidence M).
- **Tools:**
  - The web search tool costs $10/1K on 1P and on Vertex. Bedrock's own web search tool costs $12/1K calls [1][3][5].
  - Code execution: 1,550 free container-hours per org per month, then $0.05/hr [1].
  - Claude Managed Agents cost $0.08 per session-hour plus tokens. On Bedrock, AWS bills this [1].
- **Tokens per text:** the 4.7+ tokenizer uses about 30% more tokens for the same text [1]. This affects cross-model comparisons, not cross-cloud ones.

### 1b. Amazon Nova and Amazon models on Bedrock (per 1M tokens; global; regional +10%)

| Model | Input | Output | Other |
|---|---|---|---|
| Nova 2.0 Pro | 1.25 | 10.00 | Priority 2.1875/17.50; batch 0.625/5 |
| Nova 2.0 Lite | 0.30 | 2.50 | Cache read 0.075; cache write $0; Flex/batch −50%; Priority +75% (0.525/4.375) |
| Nova 2.0 Omni (text) | 0.30 | 2.50 | Image output $40/1M |
| Amazon Ergo 1.0 (new) | 1.00 | 3.00 | Cache read 0.03; 30-min cache write 1.25; **Flex and batch listed at the same price as Standard** |
| Nova Premier / Pro / Lite / Micro | 2.50 / 0.80 / 0.06 / 0.035 | 12.50 / 3.20 / 0.24 / 0.14 | Nova Pro latency-optimized 1.00/4.00 |
| Nova 2 Sonic & Nova 2.5 Sonic (speech) | 3.00 | 12.00 | Text in 0.33, text out 2.75; Sonic v1 3.40/13.60 |
| Nova Multimodal Embeddings | 0.135 (text) | — | Audio $0.00014/s; video $0.0007/s; image $0.00006 |
| Nova Canvas / Reel | — | — | $0.04–0.08/image; $0.08/video-second |
| Nova web grounding | — | — | $0.03/request |

Sources: [4][3]. Bedrock service tiers: Priority +75%, Flex −50%, Batch −50%. Claude does not get Priority or Flex [3].

### 1c. Gemini on Vertex AI / Agent Platform (per 1M tokens; global; non-global +10%; Priority 1.8x; Batch/Flex/Deferred 0.5x)

| Model | Input | Output | Cached in | Notes and changes |
|---|---|---|---|---|
| Gemini 4 Neon (and Neon Cyber) | 3.00 | 15.00 | 0.15 | Cache write $3.75 from **2027-01-12**; Priority 5.40/27 |
| Gemini 4 Hydrogen | 1.50 | 7.50 | 0.075 | Cache write $1.875 from 2027-01-12 |
| Gemini 4 Carbon / Argon | **4.00** | **20.00** | 0.20 | **Promo $2/$10 ended 2026-11-30**; Priority 7.20/36; Batch 2/10 |
| Gemini 3.1 Pro Preview | 2.00 | 12.00 | 0.20 | >200K: 4/18; Batch 1/6 |
| Gemini 3.8 / 3.7 / 3.6 Flash | 0.75 | 3.75 | 0.075 | **Rise to $1.50/$7.50 on 2027-01-01** |
| Gemini 3.5 Flash | 1.50 | 9.00 | 0.15 | Batch 0.75/4.50 |
| Gemini 3.5 / 3.1 Flash-Lite | 0.30 / 0.25 | 2.50 / 1.50 | 0.03 / — | |
| Gemini 2.5 Pro / Flash / Flash-Lite | 1.25 / 0.30 / 0.10 | 10 / 2.50 / 0.40 | — | 2.5 Pro >200K 2.50/15 |
| Gemini 3.8 Live API (non-global) | text 0.75; audio 3.00; image/video 1.00 | text 4.50; audio 12.00 | — | 25 audio tokens/s; context re-billed every turn |
| Gemini 3.5 Live Translate | audio 3.50 | audio 21.00 | — | Transcribe Live ≈ $0.0089/min; sync ≈ $0.0051/min |
| Deep Research Agent | 2.00 | 12.00 | 0.20 | Deferred 1/6 |
| Gemini Embedding | 0.15 | — | — | Batch 0.12; legacy $0.025/1M chars |
| Nano Banana Pro (image out) | — | 120.00 | — | ≈ $0.134/image |

Source: [6]. Grounding with Google Search for Gemini 3/4: 5,000 free queries/month, then $14/1K. Grounding with your data costs $2.50/1K [6]. Tuned-model endpoints cost 1.5x base when not global [6].

### 1d. Third-party and open models (per 1M input/output)

| Model | Bedrock | Vertex MaaS | Difference |
|---|---|---|---|
| gpt-oss-120b | 0.15 / 0.60 | 0.09 / 0.36 | Vertex −40% |
| gpt-oss-20b | 0.07 / 0.30 | 0.07 / 0.25 | Vertex output −17% |
| DeepSeek V3.2 | 0.62 / 1.85 | 0.56 / 1.68 | Vertex −10% |
| Qwen3 Coder 480B | 0.45 / 1.80 | 0.22 / 1.80 | Vertex input −51% |
| Llama 4 Maverick | 0.24 / 0.97 | 0.35 / 1.15 | **Bedrock cheaper** |
| GLM-5 | 1.00 / 3.20 | 1.00 / 3.20 | Same |
| Grok 4.7 | 2.00 / 6.00 | 2.00 / 6.00 | Same |

- **OpenAI proprietary models (Bedrock only)** [2]: GPT-6.2 Astra 8/40, GPT-6.2 Sol 2/10, GPT-6.1 Terra 1/5, GPT-6 Luna 0.10/0.50, GPT-5.6 Sol 5/30. Regional is +10%. Long context is 2x input and 1.5x output. Confidence M.
- **Vertex-only models** [5]: Meta Muse Spark 1.3 1.25/4.25, Kimi K2 Thinking 0.60/2.50, DeepSeek V4.1 Flash 0.30/1.20.

## 2. Agent platforms

| Component | AWS (us-east-1) | Google (us-central1) |
|---|---|---|
| Agent runtime CPU | AgentCore Runtime v1 $0.0895/vCPU-hr; v2 Graviton $0.1276; v2 x86 $0.1505; committed-baseline v2 $0.0997 | Agent Compute $0.085/vCPU-hr (1-yr FSP $0.0765, 3-yr $0.068) |
| Runtime memory | $0.00945/GB-hr (v1); $0.0169 (v2) | $0.009/GiB-hr |
| Idle/I/O-wait billing | Active CPU only | Idle time between turns not billed |
| Browser / code sandbox | $0.0895/vCPU-hr + $0.00945/GB-hr | Same Agent Compute rates (Code Execution, Computer Use) |
| Gateway | $5 per 1M invocations; search $25/1M; $0.0002/tool-month | $0.085 per 15,000 calls (≈ $5.67/1M), billed since 2026-07-13 |
| Memory | STM events $0; STM ingest $1/GB, read $0.20/GB, store $0.10/GB-mo; LTM $0.00075/memory-month (built-in), retrieval $0.0005/memory | Memory Bank/Sessions: storage $0.30/GiB-mo, reads $0.085/3M, writes $0.085/1M (since 2026-09-01) + model tokens |
| Policy / governance | $25 per 1M authorizations; policy generation $130/1M tokens | Semantic Governance $0.085 per 15,000 evaluations ("later 2026") |
| Evaluations | Built-in tier 1 $2.40/$12 per 1M tokens; tier 2 $1.80/$9; custom $0.0015/eval | Autorater tokens + $0.00003/1K chars |
| Web search for agents | $7/1K queries (global tool: first 5,000 free) | Search grounding $14/1K after 5,000 free/month |
| Registry | Agent Registry: 5,000 records free then $0.0004; search 1M free then $0.00002 | Skill Registry: same as Memory Bank |
| Browser agent | Nova Act $4.75/agent-hour (us-east-1 only) | Computer Use at model token rates + sandbox compute |
| Ops/security agents | DevOps Agent $30/hr; Security Agent pen-test and threat-model $50/hr | — |

Sources: [7][8][9]. Bedrock Flows cost $0.035 per 1K node transitions and Intelligent Prompt Routing $1 per 1K requests [3][4]. Classic Bedrock Agents have no separate charge beyond model and Knowledge Base usage (not re-verified).

## 3. Retrieval and data

| Item | AWS | Google |
|---|---|---|
| Serverless vector store | S3 Vectors: $0.06/GB-mo storage; $0.20/GB PUT; $2.50/1M queries; data processed from $0.004/TB | Vector Search: build $3/GiB; streaming $0.45/GiB; e2-standard-2 node $0.0938/hr (2M×128-d at 100 QPS ≈ $68/mo) |
| Managed retrieval service | AgentCore Knowledge Base: $5/GB-mo; $0.001/query; $0.004/agentic query | Agent Retrieval: storage-optimized CU $2.30/hr; performance-optimized CU $0.065/hr; write $0.45/GiB |
| Search engine | OpenSearch Serverless $0.24/OCU-hr (Tokyo $0.334, Mumbai $0.2472, Sydney $0.281, Singapore $0.283, Seoul $0.293) | Agent Search (Vertex AI Search): Standard $1.50/1K queries, Enterprise $4.00/1K (core generative answers included), advanced answers +$4/1K; 10K free queries/month [28] |
| Enterprise index | Kendra GenAI Enterprise $0.32/hr base (+$0.25 storage, +$0.07 query units); Enterprise edition $1.40/hr | — |
| Document parsing | Bedrock Data Automation $0.010/page (standard), $0.040 (custom) | — |
| Embeddings | Nova MME $0.135/1M text tokens | Gemini Embedding $0.15/1M ($0.12 batch) |

Sources: [4][7][15][28]. OpenSearch Serverless costs 39% more in Tokyo than in us-east-1. Its minimum OCU floor was not re-verified.

## 4. Coding tools

| Product | Plans (per user-month) |
|---|---|
| Kiro (AWS) [10] | Free (50 credits); Pro $20 (1,000); Pro+ $40 (2,000); Pro Max $100 (5,000); Power $200 (10,000); overage $0.04/credit; team credit-pooling seat $20 (500 pooled credits). No separate price for the autonomous agent; credits apply. |
| Amazon Q Developer Pro [13] | $19 |
| Gemini Code Assist [11] | Standard $19 (annual) / $22.80 (monthly); Enterprise $45 (annual) / $54 (monthly); Gemini CLI included, with higher limits on Enterprise |
| Claude plans incl. Claude Code [27] | Pro $17 (annual) / $20 (monthly); Max $100; **Ultra $200** (new: 10x Pro usage, $200/month API credits); Team standard $20/$25, premium $100/$125 per seat; Enterprise $20/seat **plus usage at API rates** (20-seat minimum) |
| GitHub Copilot, Cursor, Jules, Antigravity | Not fetched (see Gaps) |

## 5. Knowledge-worker suites

| Product | Price |
|---|---|
| Amazon Quick Suite (org) [12] | Essentials $3, Professional $20, Enterprise $40 per user-month, **plus $250/account/month infrastructure fee**. Included agent-hours: 1 for Essentials (3 until 2027-01-31), 8 for Professional, 18 for Enterprise. Overage $3/agent-hour; index $5/GB-month. |
| Amazon Quick (self-serve) [12] | Free; Plus $20 (annual) / $25 (monthly); Max $100 / $125 |
| Amazon Q Business [13] | Lite $3; Pro $20; index $0.264/unit-hr (starter $0.14) |
| Gemini Enterprise, Workspace with Gemini, M365 Copilot | Not captured. The Gemini Enterprise pricing URL returns 404, and the product page offers only a 30-day Plus trial or "contact sales". |

## 6. Contact centre and voice

| Item | AWS | Google |
|---|---|---|
| Voice channel | Connect standard $0.018/min + telephony; **Connect AI ("unlimited AI") $0.038/min**, which bundles Contact Lens, forecasting, evaluations and AI agents | CES / CCAI pricing not captured |
| Chat / email / tasks | Standard $0.004 / $0.05 / $0.04; AI $0.010 / $0.08 / $0.07 | — |
| Analytics | Contact Lens $0.015/min voice, $0.0015/chat message | — |
| Real-time speech model | Nova 2 Sonic speech in $3, speech out $12 per 1M tokens | Gemini 3.8 Live audio in $3, audio out $12 per 1M tokens (**identical**); Gemini 2.5 Flash Live same |
| Text-to-speech | Polly Generative $30, Neural $16, Standard $4, Long-form $100 per 1M characters | Chirp 3 HD $30, Neural2 $16, Standard/WaveNet $4, Studio $160 per 1M characters (**identical tiers**); Gemini 3.8 Flash TTS $0.50 in / $9 out per 1M tokens, **doubling on 2027-01-01** [29] |
| Speech-to-text | Transcribe batch $0.006/min, streaming $0.01/min (price-list SKUs; confidence M) | Gemini 3.5 Transcribe ≈ $0.0051/min; Transcribe Live ≈ $0.0089/min; Chirp STT not captured |

Sources: [4][6][14][29][30]. Connect rates are the same in all six regions checked. Global Resiliency AI voice costs $0.055/min.

## 7. Training, fine-tuning and accelerators

| Item | AWS | Google |
|---|---|---|
| Managed fine-tuning | Nova 2.0 Lite SFT $3.78/1M training tokens; RFT $80/hr; storage $1.95/model-month; PT $60.50 (no commit), $55 (1-mo), $30.25 (6-mo) per model-unit-hr | Gemini tuning not captured |
| Custom model hosting | Custom Model Import $0.05718/CMU-min (v1), $0.1433 (v2) | Tuned endpoints at 1.5x base (non-global) |
| Newest custom chip | Trn3 UltraServer (64 chips) Capacity Block $286.08/hr = **$4.47/chip-hr** (us-east-2); Trn2 CB $2.235/chip-hr | **Ironwood $12.00/chip-hr** on-demand, $8.40 (1-yr), $5.40 (3-yr), DWS flex $6.00 |
| Previous custom chip | trn1.32xlarge $21.50/hr on-demand | Trillium v6e $2.70/chip-hr (Tokyo $3.24); v5e $1.20 (Singapore $1.56); v5p $4.20 |
| 8× H100 | p5.48xlarge $55.04 on-demand (Tokyo $68.80); Capacity Block $47.757 | a3-highgpu-8g $88.49; a3-megagpu-8g $93.40 on-demand |
| 8× H200 | p5en $63.296 on-demand | a3-ultragpu-8g $84.81 on-demand; 3-yr $37.21 |
| 8× B200 | p6-b200 $113.93 on-demand; CB $113.666 | a4-highgpu-8g: no on-demand price; DWS flex $64.44; spot $43.60; 3-yr $56.71 |
| 8× B300 / GB200 | p6-b300 $142.42 (Tokyo $209.17); GB200 NVL72 CB $10.58/GPU-hr | A4X not listed |

Sources: [4][16][17][18][19]. Chip-hour prices are not normalised for performance. GPU on-demand list prices on Google are well above AWS for H100/H200, while Google's committed and DWS prices are much lower. GPU VMs on Google are not eligible for sustained-use or flexible CUDs [19].

## 8. Guardrails and security

| Item | AWS | Google |
|---|---|---|
| Content / topic filters | $0.15 per 1K text units (1 unit = 1,000 characters), i.e. $0.15 per 1M characters per policy | **Model Armor $0.10 per 1M tokens after 2M free/month** (≈ $0.025 per 1M characters); 3B tokens/month included with SCC Enterprise/Premium subscriptions [31] |
| Grounding / hallucination checks | Contextual grounding $0.10/1K TU; **Automated Reasoning $0.17/1K TU** | — |
| PII | Regex $0.10/1K TU; PII detection and word filters free | SDP inside Model Armor at no extra charge; standalone SDP not captured |
| Image filters | $0.75/1K images | — |
| Per-check API (new) | GuardrailChecks: content $0.00007/TU, prompt attack $0.00008/TU, sensitive info $0.0001/TU | — |

Sources: [4][31]. At list price, a single Bedrock content-filter policy costs about 6x more per character than Model Armor. This is an estimate, because the units differ.

## 9. Platform economics

| Item | AWS | Google |
|---|---|---|
| Internet egress (base region) | us-east-1 $0.09/GB first 10 TB (100 GB free), $0.05 >150 TB | Premium tier from NA $0.12/GiB to 1 TiB, $0.11 to 10 TiB, $0.08 after; Standard tier $0.085 (200 GiB free) |
| APAC egress | Tokyo $0.114, Mumbai $0.1093, Sydney $0.114, Singapore $0.12, Seoul $0.126 | NA→Australia/Korea $0.19 (APAC-source table not captured) |
| Inter-region | us-east-1→other $0.02; Tokyo→other $0.09 | Within NA $0.02; NA–EU $0.05; NA–Asia $0.08; Oceania $0.10 |
| Commitments | Bedrock Reserved (Claude) 1/3-month; Nova PT 1/6-month (−9% / −50%); EC2 Capacity Blocks | Flexible Savings Plans 10% (1-yr) / 20% (3-yr) on agent SKUs; TPU 1-yr −30%, 3-yr −55%; DWS Flex −50% |
| Marketplace, EDP/PPA, startup credits | Not captured | Not captured |

Sources: [7][18][20][21].

## 10. Quotas and limits

| Limit | AWS Bedrock (defaults, adjustable unless noted) | Google Vertex / Agent Platform |
|---|---|---|
| Claude Opus 5.5 | 30M TPM geo and global cross-region; 15M TPM in-region (not adjustable); mantle endpoint 20M input / 2M output TPM | Per-model Claude quota not found on fetched docs |
| Claude Sonnet 5.5 / 5 / 4.6 | 6M TPM cross-region | — |
| Claude Haiku 5.5 / Fable 5.2 | 10M TPM cross-region | — |
| Nova 2 Lite | 8M TPM, 2,000 RPM cross-region; 11.52B tokens/day global | — |
| Gemini (Standard PayGo) | — | Spend-based **org-level** prioritised throughput on the global endpoint. Pro/Neon/Carbon/Argon: 500K / 1M / 2M / 10M TPM for Tiers 1–4 ($10 to >$50K 30-day spend). Flash/Hydrogen: 2M / 4M / 10M / 50M TPM. Not a hard cap. Multi-region and regional endpoints get no tiers and separate pools. |
| Flex / Deferred | Bedrock Flex tier (not Claude) | 3,000 RPM per project per base model |
| Agent runtime | AgentCore: 5,000 active sessions (us-east-1), 8-hr max session, 2 vCPU/8 GB default (8/32 max), 25 TPS new sessions, 1,000 TPS data plane | Agent Runtime: 90 query RPM, 100 runtimes/project, 500 session writes/min, Memory Bank 100 write / 300 read RPM, sandbox 1,000 executes/min |
| Data residency | Geo cross-region profiles stay within US/EU/APAC; global profiles route worldwide (~10% cheaper); priced by source region; CloudTrail logs the processing region | Multi-region (us/eu) constrains processing; global gives the best throughput; +10% for non-global |

Sources: [22][23][24][25][26].

## Gaps

The WebSearch budget ran out during this run. The items below were attempted only through direct fetches of known official URLs, or not at all:
- Seat prices for Gemini Enterprise editions (pricing URL returns 404), Workspace with Gemini (prices render client-side), M365 Copilot, GitHub Copilot, Cursor, Jules, Antigravity, and Gemini CLI free-tier limits.
- Google CES, Conversational Agents and CCAI Platform; Google Speech-to-Text (Chirp); Connect telephony.
- Standalone Sensitive Data Protection; RAG Engine prices, BigQuery AI/vector, AlloyDB AI, Aurora pgvector; the OpenSearch Serverless minimum OCU floor.
- Vertex Provisioned Throughput (GSU) prices; Bedrock Claude provisioned throughput (contact sales); Gemini tuning prices.
- A4X/A4X Max VM prices; Trn2/Trn3 on-demand prices.
- Marketplace fees, EDP/PPA terms, Savings Plans for Bedrock/SageMaker, flexible CUD rates, AWS Activate and Google for Startups credit tiers, and whether credits cover Claude.
- Default Claude-on-Vertex quotas; the unit of the Bedrock Reserved tier.

## Sources

1. Pricing — Claude API Docs. Anthropic. https://platform.claude.com/docs/en/about-claude/pricing (accessed 2026-12-05)
2. AWS Price List API, offer AmazonBedrockFoundationModels (publication 2026-12-05T01:37Z; region files for us-east-1, ap-northeast-1, ap-south-1, ap-southeast-2, ap-southeast-1, ap-northeast-2). AWS. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/region_index.json (accessed 2026-12-05)
3. Amazon Bedrock pricing. AWS. https://aws.amazon.com/bedrock/pricing/ (accessed 2026-12-05)
4. AWS Price List API, offers AmazonBedrock and AmazonBedrockService. AWS. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrock/current/region_index.json (accessed 2026-12-05)
5. Partner model pricing (Claude and open models on Vertex / Agent Platform). Google Cloud. https://cloud.google.com/model-garden/partner-models/pricing (accessed 2026-12-05)
6. Agent Platform pricing: Gemini and Google models. Google Cloud. https://cloud.google.com/vertex-ai/generative-ai/pricing (redirects to https://cloud.google.com/model-garden/pricing; accessed 2026-12-05)
7. Gemini Enterprise Agent Platform pricing. Google Cloud. https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing (accessed 2026-12-05)
8. AWS Price List API, offer AmazonBedrockAgentCore. AWS. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockAgentCore/current/region_index.json (accessed 2026-12-05)
9. AWS Price List API, offers NovaAct, DevOpsAgent, SecAgent, awsagentregistry. AWS. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/index.json (accessed 2026-12-05)
10. Kiro pricing. AWS. https://kiro.dev/pricing/ and Price List offer "Kiro" (publication 2026-11-19) (accessed 2026-12-05)
11. Gemini for Google Cloud pricing (Gemini Code Assist). Google Cloud. https://cloud.google.com/products/gemini/pricing (accessed 2026-12-05)
12. Amazon Quick Suite pricing. AWS. https://aws.amazon.com/quick/pricing/ and Price List offer AmazonQuickSuite (accessed 2026-12-05)
13. AWS Price List API, offer AmazonQ. AWS. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonQ/current/region_index.json (accessed 2026-12-05)
14. Amazon Connect pricing. AWS. https://aws.amazon.com/connect/pricing/ and Price List offers AmazonConnect, ContactLensAmazonConnect (accessed 2026-12-05)
15. AWS Price List API, offers AmazonS3 (S3 Vectors), AmazonES (OpenSearch Serverless), AmazonKendra. AWS. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/index.json (accessed 2026-12-05)
16. EC2 on-demand pricing JSON (publication 2026-12-03). AWS. https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia)/Linux/index.json (accessed 2026-12-05)
17. Amazon EC2 Capacity Blocks for ML pricing. AWS. https://aws.amazon.com/ec2/capacityblocks/pricing/ (accessed 2026-12-05)
18. Cloud TPU pricing. Google Cloud. https://cloud.google.com/tpu/pricing (accessed 2026-12-05)
19. Accelerator-optimized VM pricing. Google Cloud. https://cloud.google.com/products/compute/pricing/accelerator-optimized (accessed 2026-12-05)
20. AWS Price List API, offer AWSDataTransfer. AWS. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/region_index.json (accessed 2026-12-05)
21. VPC network pricing. Google Cloud. https://cloud.google.com/vpc/network-pricing (accessed 2026-12-05)
22. Amazon Bedrock endpoints and quotas. AWS. https://docs.aws.amazon.com/general/latest/gr/bedrock.html (accessed 2026-12-05)
23. Quotas for Amazon Bedrock AgentCore. AWS. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/bedrock-agentcore-limits.html (accessed 2026-12-05)
24. Generative AI on Agent Platform quotas and system limits. Google Cloud. https://cloud.google.com/vertex-ai/generative-ai/docs/quotas (accessed 2026-12-05)
25. Standard PayGo. Google Cloud. https://cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota (accessed 2026-12-05)
26. Increase throughput with cross-Region inference. AWS. https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html (accessed 2026-12-05)
27. Plans & Pricing. Anthropic. https://claude.com/pricing (accessed 2026-12-05)
28. Agent Search (Vertex AI Search) pricing. Google Cloud. https://cloud.google.com/generative-ai-app-builder/pricing (accessed 2026-12-05)
29. Text-to-Speech pricing. Google Cloud. https://cloud.google.com/text-to-speech/pricing (accessed 2026-12-05)
30. AWS Price List API, offers AmazonPolly and transcribe. AWS. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonPolly/current/region_index.json (accessed 2026-12-05)
31. Security Command Center pricing (Model Armor section). Google Cloud. https://cloud.google.com/security-command-center/pricing (accessed 2026-12-05)
