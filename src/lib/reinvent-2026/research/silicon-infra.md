# Silicon & infrastructure: AWS vs Google (as of 2026-12-05)

Brief id: `silicon-infra`. Independent analysis from public sources only; no AWS-internal or Google-internal data.
Every material claim carries a label (FACT / AWS-CLAIM / GOOGLE-CLAIM / OTHER-CLAIM / INDEPENDENT / ESTIMATE / HYPOTHESIS)
and a confidence (H/M/L). Numbered sources are at the end. Structured records are in `silicon-infra.json`.

> Method note: the shared web-search quota for this study ran out part-way through. After that point all evidence
> was gathered by fetching known primary URLs directly (AWS/Google pricing pages and docs, SEC EDGAR filings,
> MLCommons GitHub result repos, Artificial Analysis, SemiAnalysis public sections). Items that would have needed
> open-ended search are listed under **Gaps** rather than guessed.

## 0. Bottom line

- **AWS's demonstrated edge is cost-per-chip and committed scale for its own silicon, not peak capability.** Trainium2
  Capacity Blocks list at **$2.235/chip-hour** and Trainium3 UltraServer blocks at **$4.47/chip-hour** (FACT, AWS
  pricing page) [11]. AWS has ~1M Trainium2 chips serving Anthropic [12][13] plus contractual commitments of up to
  5 GW (Anthropic) and ~2 GW (OpenAI) of Trainium [14][15]. The first substantial independent evidence arrived only on
  2026-11-27: SemiAnalysis found Trn3 + vLLM beats GB300 on cost per token at TCO for GLM-5.3 across most of the
  interactivity curve, with weaker TTFT [16]. That study was done with AWS engineering support, and AWS still does
  not submit to MLPerf.
- **Google's demonstrated edge is end-to-end co-design and production use at frontier scale.** Gemini is trained on
  TPUs with JAX and Pathways (model cards) [17]. TPU external demand is large and contracted: Anthropic up to 1M TPUs
  (>1 GW in 2026), and from 2027 another ~3.5 GW via Broadcom, an SEC-filed figure [18][19]. Google Cloud revenue grew
  103% YoY in Q3 2026, with "TPU systems sales" named as a meaningful contributor (FACT, SEC exhibit) [20]. Ironwood
  has by far the largest scale-up domain (9,216 chips on ICI vs 144 on Trn3 and 72 on NVL72) [8]. Independent
  InferenceX data shows TPUv7 is the cheapest **FP8** option on several MoE models, but FP4 Blackwell systems still win
  tokens/$ at most speeds, and TTFT and prefill lag [21].
- **Theoretical on both sides:** Trainium4 ("10x" FP4, 2H 2027, not yet taped out per SemiAnalysis) [5][22],
  Trainium3SR (limited preview; 2,200 tok/s claim not independently measured) [4][22], TPU 8t/8i (announced
  2026-04-22 for "GA later this year"; **GA not confirmed as of 2026-12-05**) [9], and native FP4 on TPU (expected with
  v8) [21].
- **Evidence is thin or missing for:** frontier-scale *training* efficiency on Trainium by anyone other than
  Anthropic/Amazon; MLPerf results for Trainium (never submitted) or Ironwood/TPU 8 (none since Trillium in
  mid-2025) [23]; customer-verifiable cost per successful task for either stack.

## 1. Chips and systems

### 1.1 AWS silicon

| Chip / system | Per-chip compute | HBM / bandwidth | Scale-up / scale-out | Node | Status | Label |
|---|---|---|---|---|---|---|
| **Trainium2** (Trn2, Trn2 UltraServer) | ~1.3 PF FP8 dense (20.8 PF per 16-chip instance ÷ 16) | 96 GB HBM3; ~2.9 TB/s (46 TB/s per 16 chips) | 64-chip UltraServer (83.2 FP8 PF, 6 TB HBM, 185 TB/s); EFAv3 3.2 Tbps/instance, 12.8 Tbps/UltraServer; UltraCluster "tens of thousands" of chips | n/d | GA (Dec 2024) | FACT H [1] |
| **Trainium3** (Trn3 / Trn3 UltraServer) | 2.52 PF FP8 (MXFP8); ~2.52 PF MXFP4 (SemiAnalysis: 2,517 TF FP4, ~17% of Blackwell Ultra) | 144 GB HBM3e; 4.9 TB/s | Up to 144 chips (362 MXFP8 PF, 20.7 TB HBM, 706 TB/s); NeuronLink-v4 2 TB/s per chip via NeuronSwitch-v1; UltraCluster 3.0 "hundreds of thousands" of chips | 3 nm ("first 3nm AWS AI chip") | GA 2025-12-02; on-demand trn3.3xlarge/trn3.48xlarge in us-east-2; UltraServer blocks in us-east-2 and the South Bend LZ | FACT H (spec); perf ratios AWS-CLAIM [2][3][11] |
| **Trainium3SR** (Trn3 prefill + SRAM decode chip) | ~1 PF FP4 per SR chip (SemiAnalysis); 4 GB SRAM per package, ~400 TB/s SRAM BW | No HBM. 512 GB SRAM per 128-chip rack, 41 PB/s per system | 8 packages per sled, 16 sleds per rack; CXL DDR5 KV pools; EFA to Trn3 | 4× N5 dies per package (SemiAnalysis) | PRIVATE-PREVIEW ("limited preview"), announced 2026-12-01; unpriced | AWS-CLAIM M + INDEPENDENT (SemiAnalysis architecture) M [4][22] |
| **Trainium4** | AWS: 10x FP4 compute (up from the "6x" goal in Dec 2025), 5x memory BW, 2x capacity, 2x NeuronLink BW, 2x perf/W vs Trn3; CPTC 4-bit quantisation ("98% effective precision") | n/d. SemiAnalysis estimates ~4.6x BW (HBM4 pin-speed limits); The Register estimates ~288 GB | >1,000 chips (SemiAnalysis: NL1152 optical; 144-chip copper); NVLink Fusion + UALink reported | n/d | ANNOUNCED-DATED: UltraServers "in production 2H 2027"; per SemiAnalysis not yet taped out | AWS-CLAIM M [5][7][22] |
| **Inferentia2** (Inf2) | 190 TF FP16 (AWS launch spec) | 32 GB HBM per chip | Up to 12 chips per inf2.48xlarge | n/d | GA (2023); broadest regional footprint of AWS silicon | FACT M (not re-fetched; stale) [24] |

**AWS-CLAIMs for Trn3 vs Trn2:** up to 4.4x performance, 3.9x memory bandwidth, 4x perf/W, ">5x higher output tokens
per megawatt at similar per-user latency", and "up to 3x faster than Trainium2" on Bedrock [2][3].

**Keynote AWS-CLAIMs (2026-12-01):** Trn3 "powers the majority of customer usage in Amazon Bedrock". On InferenceX for
GLM-5.3, Trn3 UltraServers give ">2x the tokens per dollar of GB300 at the same performance and interactivity". AWS
says it is "installing an AI chip in our data centers every 14 seconds" [7]. (§3 compares the GB300 claim with what
SemiAnalysis published.)

**Odyssey (AWS keynote, 2026-12-03):** Odyssey-3 world model trained on Trn3 with custom kernels, ">85% of peak chip
compute" in the most demanding phases, "3.5x performance-per-dollar" (OTHER-CLAIM via AWS stage; L–M) [5].

### 1.2 Google silicon

| Chip / system | Per-chip compute | HBM / bandwidth | Scale-up / scale-out | Status | Label |
|---|---|---|---|---|---|
| **TPU v5e** | 197 TF BF16 / 394 TOPS INT8 | 16 GB, 819 GB/s | 256-chip pod | GA (2023) | FACT M (Google docs, not re-fetched; stale) [25] |
| **TPU v5p** | 459 TF BF16 | 95 GB, 2.76 TB/s | 8,960-chip pod | GA (2023-12) | FACT M (stale) [25] |
| **Trillium (v6e)** | 918 TF BF16 / 1,836 TOPS INT8 | 32 GB, 1.64 TB/s | 256-chip pod; multislice over DCN | GA (2024-12) | FACT M (stale) [25] |
| **Ironwood (TPU7x)** | **2,307 TF BF16; 4,614 TF FP8**; no native FP4 | **192 GiB HBM3e, 7.38 TB/s** | **9,216 chips per pod** (3D torus + OCS); ICI 1.2 TB/s bidirectional per chip; DCN 100 Gbps per chip; slices above 2,048 chips via account team; "hundreds of thousands" of chips over Jupiter | GA (announced 2025-11-06 as "GA in coming weeks"); "All Capacity" reservations; zones us-central1 per docs | FACT H (specs) [8][26] |
| **TPU 8t** (training) | 12.6 PF FP4 | 216 GB HBM3e, 6.5 TB/s; 128 MB SRAM | 9,600-chip superpod (121 FP4 EF, 2 PB HBM); Virgo network 134k chips non-blocking; "near-linear scaling up to 1M chips" across sites | ANNOUNCED-DATED ("GA later this year", 2026-04-22). **GA not verified by 2026-12-05**; not in the TPU regions doc | GOOGLE-CLAIM M [9][10][27] |
| **TPU 8i** (inference) | 10.1 PF FP4 | 288 GB HBM3e, 8.6 TB/s; 384 MB SRAM | 1,152-chip pod (Boardfly topology); ICI 19.2 Tb/s | ANNOUNCED-DATED; GA not verified | GOOGLE-CLAIM M [9][10] |

**GOOGLE-CLAIMs:** TPU 8i "80% better performance-per-dollar" than Ironwood on large MoE at low-latency targets. Both
v8 chips give "up to 2x better performance-per-watt" than Ironwood. TPU 8t targets ">97% goodput". Both were
"designed in partnership with Google DeepMind" [9]. Ironwood: "more than 4X better performance per chip" than Trillium
and "10X" peak over v5p [26]. Design partners: Broadcom (8t; LTA through 2031 per SEC filing) and MediaTek (8i) [10][19].

### 1.3 NVIDIA on each cloud (as of 2026-12-05)

| GPU system | AWS | Google Cloud |
|---|---|---|
| H100 | P5 (on-demand + Capacity Blocks), broad incl. Tokyo, Seoul, Jakarta, Mumbai, Sydney [11][28] | A3 High / A3 Mega; A3 Mega in Tokyo, Singapore, Sydney (limited) [29] |
| H200 | P5e / P5en; Tokyo, Seoul, Jakarta, Mumbai [11][28] | A3 Ultra; Mumbai, Delhi [29] |
| B200 | P6-B200; us-east-1/2, us-west-2, Mumbai, Hyderabad, Paris, Stockholm [28] | A4; incl. Tokyo, Singapore [29] |
| B300 | P6-B300; incl. Tokyo, Seoul, Jakarta, Malaysia, Hyderabad, London [28] | not listed as a separate series in the GPU zones doc [29] |
| GB200 NVL72 | P6e-GB200 UltraServers via Capacity Blocks, Dallas Local Zone only [11] | A4X; US and europe-west4 [29] |
| GB300 NVL72 | Not on the Capacity Block price list or the regional instance list fetched 2026-12-05 (status not verified) | A4X Max; us-central1, us-east4, us-east5 [29] |
| Vera Rubin | P7-VeraRubin UltraServers and P7-Rubin announced 2026-12-01 as available (us-east-1 blocks; us-west-2 instances) [6][7][11][28] | A5X in us-west1-b [29] |

AWS-CLAIM: AWS has "the world's largest fleet of NVIDIA GPUs" and plans 2M more over 2 years. Vera Rubin
UltraServers give "2.5x better inference and nearly 2x better training than GB300 UltraServers" [7].

## 2. Prices (list prices checked 2026-12-05)

Per-accelerator-hour figures are derived as instance price ÷ accelerators (ESTIMATE where derived). Large buyers
negotiate private pricing that is not public.

### 2.1 AWS: on-demand (Linux; AWS public price map published 2026-12-03) [30]

| Instance | Region | $/instance-hr | $/accelerator-hr |
|---|---|---|---|
| trn3.48xlarge (16× Trn3) | us-east-2 | 171.928 | 10.75 |
| trn3.3xlarge (1× Trn3) | us-east-2 | 10.7455 | 10.75 |
| trn2.48xlarge (16× Trn2) | ap-south-2 Hyderabad (only region with a public on-demand rate) | 103.157 | 6.45 |
| inf2.48xlarge (12× Inf2) | us-east-1 | 12.98127 | 1.08 |
| inf2.48xlarge | ap-northeast-1 Tokyo | 19.4719 | 1.62 |
| p5.48xlarge (8× H100) | us-east-1 | 55.04 | 6.88 |
| p5en.48xlarge (8× H200) | us-east-1 | 63.296 | 7.91 |
| p6-b200.48xlarge (8× B200) | us-east-1 | 113.9328 | 14.24 |
| p6-b300.48xlarge (8× B300) | us-east-1 | 142.416 | 17.80 |
| p6-b300.48xlarge | Tokyo / Seoul / Jakarta | 209.17 / 209.17 / 230.93 | 26.1 / 26.1 / 28.9 |

### 2.2 AWS: EC2 Capacity Blocks (reserved by the block; next update January 2027) [11]

| Offer | Region(s) | $/hr | $/accelerator-hr |
|---|---|---|---|
| trn2.48xlarge | us-east-2, ap-south-2 | 35.7608 | **2.235** |
| u-trn3x64 (64× Trn3 UltraServer) | us-east-2, South Bend LZ | 286.08 | **4.47** |
| p5.48xlarge | 12 regions incl. Tokyo, Jakarta, Mumbai, Sydney | 47.757 | 5.97 |
| p5en.48xlarge | incl. Tokyo, Seoul, Jakarta, Mumbai | 63.158 | 7.895 |
| p6-b200.48xlarge | us-east-1/2, us-west-2, Mumbai, Hyderabad, Paris, Stockholm | 113.666 | 14.21 |
| p6-b300.48xlarge | incl. Seoul, Jakarta, Hyderabad | 129.168 | 16.15 |
| u-p6e-gb200x72 (GB200 NVL72) | Dallas LZ | 761.904 | 10.58 |
| u-p7-verarubinx72 | us-east-1 | 2,082.96 | 28.93 |
| p7-rubin.48xlarge | us-west-2 | 206.67 | 25.83 |

AWS does not publish Savings Plan or RI rates for Trn2 or Trn3 on the public price map. Third-party trackers show
Trn2 spot near $8.60/instance-hr in us-east-2 in Nov 2026 (INDEPENDENT, L).

### 2.3 Google Cloud TPU (per chip-hour; TPU pricing page fetched 2026-12-05) [31]

| TPU | Region | On-demand | DWS Flex-start | DWS Calendar | 1-yr CUD | 3-yr CUD |
|---|---|---|---|---|---|---|
| Ironwood | us-central1 | **12.00** | 6.00 | 8.40 | 8.40 | **5.40** |
| Ironwood | europe-west2 | 13.20 | 6.00 | 8.40 | 9.24 | 5.94 |
| Trillium | us-east1 / us-east5 | 2.70 | 1.35 | 1.89 | 1.89 | 1.22 |
| Trillium | asia-northeast1 Tokyo | 3.24 | 1.35 | 1.89 | 2.27 | 1.46 |
| v5p | us-east5 / us-east1 | 4.20 | 2.10 | 2.94 | 2.94 | 1.89 |
| v5e | us-central1 | 1.20 | 0.60 | 0.84 | 0.84 | 0.54 |
| v5e | asia-southeast1 Singapore | 1.56 | 0.60 | 0.84 | 1.092 | 0.702 |

TPU 8t/8i: no public price.

### 2.4 Google Cloud GPUs (us-central1; accelerator-optimized pricing page fetched 2026-12-05) [32]

| Machine | On-demand $/hr ($/GPU) | DWS Flex-start | DWS Calendar | Spot | 1-yr CUD | 3-yr CUD |
|---|---|---|---|---|---|---|
| a4-highgpu-8g (8× B200) | N/A (not sold on-demand) | 64.44 (8.06) | 90.22 (11.28) | 43.60 (5.45) | 88.93 (11.12) | 56.71 (7.09) |
| a3-ultragpu-8g (8× H200) | 84.81 (10.60) | 42.40 (5.30) | 59.36 (7.42) | 50.87 | 58.47 | 37.21 (4.65) |
| a3-megagpu-8g (8× H100) | 93.40 (11.68) | 40.32 (5.04) | 44.00 (5.50) | 50.11 | 64.21 | 40.65 (5.08) |

A4X (GB200), A4X Max (GB300) and A5X (Vera Rubin) have **no public list price**; they are reservation or sales-led.

### 2.5 Neocloud references (pages fetched 2026-12-05; no effective date shown)

- CoreWeave on-demand: HGX H100 $64.56 per 8-GPU instance-hr ($8.07/GPU), H200 $8.14, B200 $14.38, B300 $18.80,
  GB200 NVL72 $13.77/GPU-hr; GB300 contact sales [33].
- Lambda on-demand: B200 $7.69/GPU-hr (8×), H100 $4.59/GPU-hr (8×); 1-Click Clusters B200 $8.87–9.86, H100
  $5.54–6.16 [34].

### 2.6 Price-normalised view (ESTIMATE, list prices, peak dense FP8; ignores MFU and utilisation)

| Accelerator / offer | $/chip-hr | Peak FP8 PF | **$ per FP8 PF-hr** | HBM TB/s | **$ per TB/s-hr** |
|---|---|---|---|---|---|
| Trn2 Capacity Block | 2.235 | ~1.3 | **1.72** | ~2.9 | 0.77 |
| Trn3 UltraServer Capacity Block | 4.47 | 2.52 | **1.77** | 4.9 | 0.91 |
| Ironwood 3-yr CUD | 5.40 | 4.61 | **1.17** | 7.38 | 0.73 |
| Ironwood DWS Flex-start | 6.00 | 4.61 | 1.30 | 7.38 | 0.81 |
| Ironwood on-demand | 12.00 | 4.61 | 2.60 | 7.38 | 1.63 |
| Trn3 on-demand | 10.75 | 2.52 | 4.26 | 4.9 | 2.19 |
| GB200 (AWS Capacity Block) | 10.58 | ~5 (B200 class, NVIDIA spec) | ~2.1 | ~8 | ~1.3 |
| B200 (AWS P6 on-demand) | 14.24 | ~4.5 | ~3.2 | ~8 | ~1.8 |
| B200 (Lambda on-demand) | 7.69 | ~4.5 | ~1.7 | ~8 | ~1.0 |

Method: $/chip-hr ÷ vendor peak dense FP8 PFLOPS (or HBM TB/s). NVIDIA peaks are approximate public figures. The
estimate excludes FP4: Blackwell's FP4 throughput, about 2× its FP8, materially favours GPUs on FP4-quantised serving,
and Ironwood has no native FP4. Reading: on list prices Ironwood (committed) and Trainium (Capacity Blocks) are the two
cheapest sources of FP8 FLOPs and HBM bandwidth from a hyperscaler. **On-demand Trn3 is not cheap per FLOP.** AWS's
cost advantage therefore depends on Capacity Blocks or private pricing (ESTIMATE, M).

## 3. Independent performance evidence

**MLPerf (MLCommons result repos, checked 2026-12-05)** [23]:
- **AWS has never submitted Trainium or Inferentia to MLPerf Training or Inference.** No `AWS` or `Amazon` submitter
  directory appears in Training v5.0, v5.1 or v6.0 or in Inference v5.0, v5.1 or v6.0 (FACT, H).
- **Google's last TPU submissions were Trillium:** `trillium_x4_flax` in Inference v5.0 (Apr 2025) and
  `cloud-tpu-trillium-256-maxdiffusion` in Training v5.0 (Jun 2025). In Inference v5.1, Inference v6.0 and Training
  v6.0, Google submitted **only NVIDIA systems** (B200, H200, GB200 NVL72). **Ironwood and TPU 8 have no MLPerf
  results** (FACT, H; directory listings may be truncated, M on completeness).

**SemiAnalysis InferenceX / AgentX (INDEPENDENT, with vendor participation):**
- InferenceX lists **TPUv7 Ironwood as officially supported since Sept 2026**. Trainium3 appears on the live dashboard
  as a new entry [21][35].
- *TPUv7 (2026-11-05)* [21]. On GLM-5.2/5.3 FP8 (vLLM), TPUv7 is "the cheapest FP8 option" at 1.2–2.7x the tokens/$ of
  B200, B300 and MI355X at 60–300 tok/s/user. **FP4 GB300 and GB200 still win tokens/$ at most speeds** (3.6x and
  3.5x TPUv7 at 100 tok/s/user). On Qwen3.5-397B, Google's own submission showed 1.67x the perf/$ of GB300 FP4, but
  end-to-end results trail GB300 TRT-LLM FP4. On Kimi K3, GB300 FP4 now leads by 1.5–2.6x after NVIDIA software
  updates. Caveats: several TPU results were submitted by Google or ecosystem partners (RadixArk, Inferact); cost
  bases vary; prefill and TTFT lag.
- *Trainium3 (2026-11-27)* [16]. On multi-user GLM-5.3, "Trainium3 is better than every accelerator except Vera
  Rubin" across the TCO-vs-p90-interactivity curve. At p90 135 tok/s/user, Trn3 + vLLM reaches a 73.5% modelled
  profit margin vs 53% for GB300 + SGLang (3-yr rental pricing, Z.ai token prices, 60% utilisation). Trn3 offers "61%
  of GB300's memory bandwidth at ~30% of the TCO". Caveats: TTFT lags because prefill is compute-bound and Trn3 has
  ~17% of Blackwell Ultra's FP4 FLOPs; MXFP8 throttles on power (68.6% MFU); cross-rack EFA all-to-all reached only
  ~8 GB/s vs ~31 GB/s intra-rack. AWS engineers are acknowledged contributors.
  **Assessment:** this broadly supports AWS's keynote ">2x tokens/$ vs GB300" claim on one model, but it is one model,
  one analyst, AWS-assisted, and uses modelled TCO, not list price (INDEPENDENT, M).
- *Trainium training (2026-10-23)* [36]. Trn2 trained Qwen3-32B with TorchTitan at **30.5% MFU compiled (23.9%
  eager)** on 16 chips; first-step compile took 30–55x the step time; gpt-oss-20B ran out of the box with NKI kernels.
  Trn3 passed 89/96 FlexAttention tests; all failures were compile-budget, none numerical. SemiAnalysis: "Historically,
  Trainium has been stronger for inference than for research training" (INDEPENDENT, M).

**Artificial Analysis (INDEPENDENT, live measurements, 5-day windows to ~2026-12-05):**
- **Amazon Ergo on Bedrock (Trn3): measured ~300 output tok/s**, TTFT 16.7 s, $1/$3 per 1M tokens, Intelligence Index
  38 (#2 of 36 open-weights) [37]. AWS's own figure is ">400 tok/s" [6]. The independent number is about 25% lower.
- No independent measurement of Trainium3SR or "Ergo Turbo" at 2,200 tok/s yet. No public AA hardware benchmark of
  TPU vs Trainium was found.

**Customer-published comparisons (OTHER-CLAIM):** Decart: "up to 4x higher frame throughput, 2x better cost
efficiency" on Trainium (early testing). Karakuri: ">50%" lower LLM training cost. poolside: 40% expected savings vs
P5 [1][38]. TPU: Citadel Securities is named by Google [9]. Anthropic (Kurian quoting): TPU chosen for "strong
price-performance and efficiency" [18]. None of these give independently reproducible numbers.

**Where no independent evidence exists:** Trainium4, Trainium3SR, TPU 8t/8i; frontier-scale training MFU on Trn3 or
Ironwood; cost per successful agentic task on either stack; any head-to-head TPU vs Trainium study at matched model,
precision and SLO.

## 4. Software and developer accessibility

| Area | AWS (Neuron) | Google (TPU) |
|---|---|---|
| PyTorch | **TorchNeuron** native backend (eager, `torch.compile`, DTensor/FSDP), still **Beta** in Neuron 2.34.0 (2026-11-30) [39]. Supports TorchTitan and HF Accelerate; BF16 focus; TorchAO MXFP8 not day-0 [36] | **PyTorch/XLA deprecated**, replaced by **TorchTPU**; the PyTorch/XLA repo was archived 2026-11-15 [40]. TorchTPU powers vLLM and SGLang backends on Ironwood [8]; GA status not stated |
| JAX | JAX NeuronX supports JAX 0.10.0–0.11.2 [39] | Native, first-class; Gemini is trained with JAX + Pathways [17] |
| Serving | vLLM Neuron 0.32; SGLang-Neuron in public preview (2.33.0) [39] | vLLM TPU plugin (`tpu-inference`, moving to `vllm-jax`, with `vllm-torchtpu` split out; 485★, 143 open issues) [41]; SGLang; llm-d day-0 TPUv7 support [21] |
| Kernels | NKI 0.8.0 + NKI Library; profiler praised by SemiAnalysis and Anthropic engineers [16][36] | Pallas/Mosaic (not re-verified here); open-sourced TPU-Sync KV offload [21] |
| Orchestration at scale | UltraClusters via EC2, EKS, SageMaker HyperPod (not re-verified) | Pathways on Cloud (GKE, Cluster Director/Slurm); GA/preview status not stated on docs page [42]; MaxText/MaxDiffusion |
| Developer friction (INDEPENDENT) | 131 open GitHub issues (2026-12-05). Recent ones cluster on runtime/collectives hangs on Trn3, silent wrong results (`a - a.T` returns zeros on neuronx-cc 2.28), >4 GiB tensor failures and undocumented runtime rules [43]. Compile-time-to-first-step is long [36] | vLLM TPU features such as multi-host and hybrid KV cache still marked untested [41]; head_dim-64 models pad ~25% of the systolic array [21] |

**Assessment.** Both vendors are converging on "native PyTorch + vLLM/SGLang + custom-kernel DSL". Google has the
longer production track record (JAX/XLA and Pathways run Gemini) and the larger outside-ecosystem pull (Meta PyTorch
team, vLLM/Inferact, SGLang/RadixArk) [21]. AWS's open issue tracker shows a less mature runtime for Trn3
multi-device work. AWS is investing heavily: 100k+ HF models in CI, up to 80,000 physical cores for QA [36], and it hired
the lead of Google's native Torch-on-TPU effort (per SemiAnalysis) [36]. Porting effort for non-JAX shops is falling
on both sides (INDEPENDENT, M). Developer-forum sentiment (HN/Reddit) could not be sampled because search ran out (gap).

## 5. Adoption

### 5.1 Trainium / Inferentia (outside Amazon)

| User | Evidence | Stage | Label |
|---|---|---|---|
| **Anthropic** | Project Rainier: ~500k Trn2 active Oct 2025, expected >1M Trn2 "by end of year" [12]. AWS page now says "almost a million Trainium2 chips" [38]. April 2026 deal: up to 5 GW of Trainium (Trn2–Trn4), >$100B AWS spend over 10 years, "nearly 1 GW" Trn2+Trn3 online by end-2026 [14][44]. SemiAnalysis: Anthropic runs production inference and RL rollouts on Trn2 and Trn3 [36] | production | FACT (deal terms) H; chip counts AWS-CLAIM M |
| **OpenAI** | ~2 GW of Trainium (Trn3 + Trn4) via AWS, ramping 2027; part of a $100B/8-yr expansion (2026-02-27) [15][44] | announced (2027) | FACT H |
| Odyssey, Decart, Cartesia, RadixArk, Prime Video | Named at the 2026 keynote [7] | production/pilot mix | AWS-CLAIM M |
| Uber, Pinterest, NEURA Robotics | Named in the Q2 2026 earnings release [45] | unclear | AWS-CLAIM M |
| poolside, Karakuri, Databricks, Ricoh, NinjaTech, Datadog, Itaú, Stockmark, Brave | Trn2 product/customer pages [1][38] | mostly unclear; Karakuri production-like | OTHER-CLAIM L–M |
| Bedrock end-users | "~80% of Fortune 100 use Trainium-powered models through Bedrock" [7] | indirect | AWS-CLAIM L |

Scale signals: AWS "landed 2.1M+ AI chips over the past 12 months, more than half of them Trainium" (Q1 2026 release),
and the chips business (Graviton + Trainium + Nitro) runs at >$25B/yr (Q2 2026) [44][45] (AWS-CLAIM in SEC exhibits; M).
Trainium3 external (merchant) sales are reportedly planned for 2027 [4][22].

### 5.2 TPUs outside Google

| User | Evidence | Stage | Label |
|---|---|---|---|
| **Anthropic** | Up to 1M TPUs, "tens of billions of dollars", "well over a gigawatt" in 2026 (2025-10-23) [18]; ~3.5 GW via Broadcom from 2027, "dependent on Anthropic's continued commercial success" (Broadcom 8-K, 2026-04-06) [19] | production (2026) + committed (2027+) | FACT H |
| **Meta** | Runs SGLang-TorchTPU on TPUv7 in production; Muse Spark InferenceX submission [21] | reported production | INDEPENDENT M |
| **OpenAI, Oracle** | Listed as TPU customers by SemiAnalysis [21] | unclear | INDEPENDENT L–M |
| **Apple** | AFM-server trained on 8,192 TPUv4; AFM-on-device on 2,048 TPUv5p (2024 paper) [46] | historical | FACT H (stale, historical) |
| Citadel Securities | Named in TPU 8 announcement [9] | unclear | GOOGLE-CLAIM M |
| Lightricks, Essential AI | Ironwood launch quotes [26] | pilot | GOOGLE-CLAIM M |
| SSI, Midjourney | Not re-verified in this session | — | gap |

Revenue signal: Google Cloud Q1/Q2/Q3 2026 revenue was $20.0B (+63%), $24.8B (+82%) and $30.7B (+103%). The Q2
release says product revenues come "primarily from TPU system sales", and the Q3 release says "TPU systems sales were
also a meaningful contributor to revenue growth" [20][47] (FACT H). Q1 2026 Cloud backlog was ">$460 billion" [47].

### 5.3 First-party models

- **Gemini on TPU (FACT, H):** the Gemini 4 Argon model card (2026-10-13) says "trained using Google's Tensor
  Processing Units… using JAX and ML Pathways" [17]. Serving hardware is not stated in model cards. Gemini 3 Pro's card
  also links TPU, JAX and Pathways [17].
- **Amazon models on Trainium (AWS-CLAIM, M):** "Ergo was trained and it's served on Trainium" (keynote) [7]. No
  technical report with chip counts or MFU was found on amazon.science [48]. Ergo is a 1.1T-total / 55B-active MoE,
  open weights, $1/$3 per 1M tokens [4][22]. **Nova**'s training hardware was not verified this session (gap).

## 6. Co-design

| Layer | Google | AWS |
|---|---|---|
| Model ↔ chip | TPU 8t/8i "designed in partnership with Google DeepMind": SRAM sized to reasoning-model KV caches, Boardfly sized to reasoning communication patterns [9] (GOOGLE-CLAIM) | Ergo "co-designed with Trainium" [5]. Anthropic engineers involved in Trainium kernel and perf work; Trainium4 CPTC quantisation for 4-bit [5][36][48] (AWS-CLAIM / INDEPENDENT M) |
| Compiler / framework | XLA, JAX, Pathways (Gemini production stack); TorchTPU [8][17][40] | Neuron compiler, NKI, TorchNeuron; JAX NeuronX secondary [39] |
| Networking | ICI + OCS 3D torus (9,216-chip pods); Virgo (134k chips non-blocking); Jupiter DCN [8][9] | NeuronLink/NeuronSwitch (144-chip), EFA; new "Resilient Network Graph": AWS claims 33% more throughput, 69% fewer routers, 27% lower cost, 40% less power [5] |
| Serving | GKE Inference Gateway, llm-d, TPU-Sync KV offload [21][26] | Bedrock on Trn3 ("majority of Bedrock usage"); Trn3SR prefill/decode disaggregation, CXL KV pools [7][22] |
| Measured outcomes | Gemini first-party APIs ~32B tokens/minute (Q3 2026) [20]; no public cost-per-token for Gemini on TPU | Ergo 300 tok/s measured on Bedrock vs >400 claimed [6][37]; no public Bedrock cost-per-token on Trn3 |

**Assessment.** Google's co-design loop (DeepMind → TPU → XLA/JAX/Pathways → Gemini serving) is older, proven in
production and covers every layer. AWS's loop is newer and has two pillars: Anthropic as design partner and anchor
tenant, and Amazon's own Ergo, released 2026-12-01. Neither company publishes a cost-per-token time series for its
own models on its own silicon, so measured co-design *outcomes* are mostly vendor claims (HYPOTHESIS that Google's
loop yields lower serving cost per token at equal quality: plausible but **untested** publicly).

## 7. Serving third-party models (Artificial Analysis, live data to ~2026-12-05)

| Model (effort) | Provider | Time/task (min) | First answer token (s) | Cost/task (USD) | Error rate |
|---|---|---|---|---|---|
| Claude Opus 5.5 (max) | Anthropic | 25.5 | 324.8 | 10.04 | 0.0% |
| | Amazon Bedrock | 25.8 | 321.6 | 10.04 | **3.2%** |
| | Google | 25.2 | 324.2 | 11.79 | 0.0% |
| Claude Opus 5.5 (low) | Anthropic / Bedrock / Google | 3.0 / 3.1 / 3.0 | 4.8 / **6.5** / 5.5 | 0.98 / 0.98 / **2.64** | 0 / 0 / 0 |
| Claude Sonnet 5.5 (max) | Anthropic / Bedrock / Google | 32.1 / 32.0 / 31.4 | 233.5 / 234.6 / 235.1 | 10.02 / **8.91** / **14.47** | 1.3 / 1.4 / 1.4% |
| Claude Sonnet 5.5 (low) | Anthropic / Bedrock / Google | 2.5 / 2.5 / 2.5 | 2.56 / 3.60 / 3.08 | 0.51 / 0.48 / 1.03 | 0 / 0 / 0 |

Source: [49][50]. List token prices are identical across the three for Opus 5.5 ($4/$20 per 1M). Cost-per-task
differences come mostly from cache pricing and treatment in AA's 7:2:1 blend: Google's endpoint costs 1.2–2.7x more per
task, Bedrock is cheapest on Sonnet. **Speed and latency are near-parity**; serving hardware behind each endpoint is
not disclosed (INDEPENDENT, M). No open-weight model was found on both Bedrock and Google in the AA provider
leaderboard capture (gap).

## 8. Capacity

| Signal | AWS | Google |
|---|---|---|
| Revenue (Q3 2026) | AWS $46.0B, +39% YoY; Q2 +37%; Q1 +28% [44][45][51] | Google Cloud $30.7B, +103% YoY; Q2 +82%; Q1 +63% [20][47] |
| Capex | Q3 2026 $77.3B; TTM $215.2B; 2026 cash capex "approximately $220 billion" (Q3 release; FACT H) [51] | Q1 $35.7B, Q2 $44.9B, Q3 $51.4B (Alphabet total; $132.0B YTD) [20][47] |
| Power / GW | Contracted Trainium GW: Anthropic up to 5 GW, OpenAI ~2 GW [14][15]. "Capacity Flow" adds 750 MW/yr of usable capacity; lease-to-operation cut from ~30 to ~12 months; fleet PUE 1.14; ">20 data-centre rooms weekly" in 2026 [5]. "AI chip installed every 14 seconds" ≈ 2.25M chips/yr (ESTIMATE: 31.5M s ÷ 14) [7] | Anthropic >1 GW TPU in 2026 + ~3.5 GW from 2027 [18][19]. "Six times more computing power per unit of electricity than five years ago" [9]. **No company-wide GW figure found in 2026 SEC releases** |
| Constraint statements | Not found in 2026 SEC releases; call transcripts not retrievable (gap) | Not found in releases (gap) |

**Accelerator regional availability, Asia-Pacific (FACT, H, from AWS instance-by-region doc and Google zone docs)**
[28][27][29]:

| Region | AWS | Google |
|---|---|---|
| Tokyo | Trn2, Inf2, P5, P5en, P6-B300 | TPU v6e (asia-northeast1-b); A4 B200; A3 Mega |
| Osaka | none (G4dn/G6e only) | none listed |
| Seoul | Inf2, P5, P5en, P6-B300 | none listed |
| Mumbai | Trn1, Trn2, Inf2, P5, P5en, P6-B200 | A3 Ultra (asia-south1) |
| Hyderabad / Delhi | Trn2, Trn2u, P6-B200, P6-B300 (Hyderabad) | A3 Ultra (Delhi, asia-south2) |
| Singapore | Inf2 only (+P4de) | A4 B200, A3 Mega; TPU v5e on price list (not in the TPU zones doc) |
| Sydney / Melbourne | Sydney: Trn1, Inf2, P5, P5e; Melbourne: Trn1, Trn2 | A3 Mega (Sydney, limited) |
| Jakarta | P5, P5e, P5en, P6-B300 | none listed |
| Malaysia | P6-B300 | — |

**Newest-generation custom silicon is US-only on both clouds:** Trn3 only in us-east-2, and TPU7x only in us-central1
per the zones doc (the pricing page also lists europe-west2). AWS offers its *previous* generation (Trn2) in Tokyo,
Mumbai, Hyderabad and Melbourne. Google offers only Trillium (Tokyo) and v5e (Singapore) in APAC. For APAC customers
who need custom silicon locally today, **AWS has the demonstrated edge (Trn2 in 4 APAC regions vs Google's
older-generation TPUs in 2)**. On NVIDIA GPUs in APAC, coverage is broadly comparable: AWS is stronger in Seoul and
Jakarta, Google in Singapore.

## 9. Synthesis

| Dimension | Demonstrated edge | Theoretical edge | Evidence quality |
|---|---|---|---|
| **Cost per successful task** | Neither. Claude cost/task is near-parity across clouds, driven by pricing policy, not silicon [49][50] | AWS (Trn3 TCO per SemiAnalysis; Trn3SR); Google (TPU 8i "+80% perf/$") | **Insufficient**: no public task-level cost study on own silicon |
| **Training efficiency** | **Google**: Gemini trained end-to-end on TPU/JAX/Pathways at frontier scale; 9,216-chip ICI pods [8][17] | AWS: Trn3/Trn4 scale-up to 144 and ~1,152; Odyssey >85% peak (vendor stage) | Weak for AWS outside Anthropic (Trn2 Qwen3-32B 30% MFU in an independent test) [36]; no MLPerf for either |
| **Inference throughput / $** | **Split**: Trn3 best non-Rubin perf/TCO on GLM-5.3 [16]; TPUv7 cheapest FP8 on GLM/Qwen [21]; FP4 GB300 still wins tokens/$ on several models | AWS Trn3SR; Google TPU 8i with native FP4 (2027) | **Moderate**: InferenceX, but vendor-assisted, few models |
| **Latency** | Neither silicon has shown a TTFT advantage (both lag GB300 on prefill) [16][21]. Ergo measured 300 tok/s [37] | **AWS**: Trn3SR 2,200 tok/s/user claim; Google TPU 8i SRAM/Boardfly | **Insufficient** for both |
| **Developer accessibility** | **Google**: JAX native; broad open-source engine support; larger outside contributor base | AWS: TorchNeuron (Beta) closing the gap; heavy CI investment | Moderate (docs, GitHub, analyst) |
| **Model portability** | Roughly even and improving: both now pitch native PyTorch + vLLM/SGLang; Google's TorchTPU replaced PyTorch/XLA in 2026 | — | Moderate |
| **Capacity scalability** | **AWS** on *named* custom-silicon GW commitments (7 GW across Anthropic + OpenAI) and APAC regional spread of Trn2; Google on growth rate (+103% Cloud) and contracted Anthropic TPU GW (~4.5 GW cumulative) | Both: multi-GW 2027+ builds | Moderate: SEC-grade for deals and revenue; no company-wide GW disclosure from either in 2026 |

**Neutral reading for Google leadership.** Google's lead in co-design, TPU pod scale and training maturity is
real and documented. AWS has now matched or beaten Google on the *commercial* side of custom silicon: list price per
chip, anchor-tenant GW commitments, and regional availability of the previous generation. On the single
independent inference benchmark both now appear in (InferenceX), neither is clearly ahead of the other, and both
trail FP4 Blackwell/Rubin on several models. The 2027 contest (Trainium4 + Trn3SR vs TPU 8t/8i) is entirely
theoretical today. Google's specific exposure is that TPU 8 "GA later this year" had not been confirmed by
2026-12-05.

## Gaps

See `gaps` in the JSON. The most material: no MLPerf data for current chips from either vendor; TPU 8t/8i GA status
unverified; Trn2/Trn3 Savings Plan pricing unpublished; A4X/A4X Max/A5X prices unpublished; no 2026 GW disclosures
from either company; earnings-call capacity-constraint quotes not retrieved; Nova training hardware, SSI and Midjourney
TPU use, Meta–Google TPU contract terms and HN/Reddit developer sentiment not verified (search quota exhausted).

## Sources

1. AWS, "Amazon EC2 Trn2 instances". https://aws.amazon.com/ec2/instance-types/trn2/ (accessed 2026-12-05)
2. AWS, "Amazon EC2 Trn3 UltraServers". https://aws.amazon.com/ec2/instance-types/trn3/ (accessed 2026-12-05)
3. AWS What's New, "Announcing Amazon EC2 Trn3 UltraServers…", 2025-12-02. https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-ec2-trn3-ultraservers
4. Tech Times, "Amazon Unveils Trainium3SR Inference Chip…", 2026-12-02. https://www.techtimes.com/articles/331998/20261202/amazon-unveils-trainium3sr-inference-chip-512-gb-sram-per-system-falls-short-ergo-model-weights.htm
5. Investing.com, "AWS at re:Invent 2026: betting on faster AI infrastructure" (Technical Innovations keynote), 2026-12-03. https://www.investing.com/news/transcripts/aws-at-reinvent-2026-betting-on-faster-ai-infrastructure-93CH-5065213 ; also GazeWire, 2026-12-04. https://gazewire.com/technology-innovation/ai-and-automation/aws-re-invent-2026-trainium4-capacity-flow-and-agentic-ai-infrastructure-push
6. Amazon, "2026 AWS re:Invent News Briefing", 2026-12-01. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
7. The Singju Post, "Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman", 2026-12-01. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/
8. Google Cloud docs, "TPU7x (Ironwood)". https://docs.cloud.google.com/tpu/docs/tpu7x (accessed 2026-12-05)
9. Google (A. Vahdat), "Our eighth generation TPUs: two chips for the agentic era", 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
10. Tom's Hardware, "Google splits its TPU into two chips…", 2026-04-27. https://www.tomshardware.com/tech-industry/semiconductors/google-splits-its-tpu-into-two-chips-for-the-first-time-with-training-and-inference-variants
11. AWS, "Amazon EC2 Capacity Blocks for ML pricing". https://aws.amazon.com/ec2/capacityblocks/pricing/ (accessed 2026-12-05)
12. Amazon, "AWS activates Project Rainier…", 2025-06-24, updated 2025-10-29. https://www.aboutamazon.com/news/aws/aws-project-rainier-ai-trainium-chips-compute-cluster
13. AWS Trainium customers page ("almost a million Trainium2 chips", see [38]) and Tech Times [4] ("over one million Trainium2 chips"), accessed 2026-12-05.
14. CNBC, "Amazon to invest up to another $25 billion in Anthropic…", 2026-04-20. https://www.cnbc.com/2026/04/20/amazon-invest-up-to-25-billion-in-anthropic-part-of-ai-infrastructure.html
15. Amazon press release, "OpenAI and Amazon Announce Strategic Partnership", 2026-02-27. https://press.aboutamazon.com/2026/2/openai-and-amazon-announce-strategic-partnership
16. SemiAnalysis, "AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive", 2026-11-27 (public portion). https://newsletter.semianalysis.com/p/trainium3-inferencex
17. Google DeepMind, "Gemini 4 Argon model card", 2026-10-13. https://deepmind.google/models/model-cards/gemini-4-argon/ ; Gemini 3 Pro model card PDF. https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf
18. Anthropic, "Expanding our use of Google Cloud TPUs and services", 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
19. Broadcom Inc., Form 8-K, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
20. Alphabet Inc., Q3 2026 earnings release (Ex. 99.1), 2026-10-28. https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm
21. SemiAnalysis, "The Iron(wood) Throne: Google's TPU Stakes Its Claim on Inference", 2026-11-05 (public portion). https://newsletter.semianalysis.com/p/tpu-strikes-the-king
22. SemiAnalysis, "The Everything Store Now Sells Annapurna Silicon" (re:Invent 2026 wrap), 2026-12-04 (public portion). https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna
23. MLCommons result repositories on GitHub: https://github.com/mlcommons/training_results_v5.0 , https://github.com/mlcommons/training_results_v5.1 , https://github.com/mlcommons/training_results_v6.0 , https://github.com/mlcommons/inference_results_v5.0/tree/main/closed/Google/systems , https://github.com/mlcommons/inference_results_v5.1/tree/main/closed , https://github.com/mlcommons/inference_results_v6.0/tree/main/closed (accessed 2026-12-05)
24. AWS, "Amazon EC2 Inf2 instances". https://aws.amazon.com/ec2/instance-types/inf2/ (spec not re-fetched; stale)
25. Google Cloud TPU docs (v5e, v5p, v6e system architecture). https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm (not re-fetched; stale)
26. Google Cloud blog, "Ironwood TPUs and new Axion-based VMs for your AI workloads", 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
27. Google Cloud docs, "TPU regions and zones". https://docs.cloud.google.com/tpu/docs/regions-zones (accessed 2026-12-05)
28. AWS docs, "Amazon EC2 instance types by Region". https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-regions.html (accessed 2026-12-05)
29. Google Cloud docs, "GPU regions and zones". https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones (accessed 2026-12-05)
30. AWS EC2 On-Demand pricing (public price map behind https://aws.amazon.com/ec2/pricing/on-demand/; publication 2026-12-03T19:01Z). https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(Ohio)/Linux/index.json (and the equivalent per-region files)
31. Google Cloud, "Cloud TPU pricing". https://cloud.google.com/tpu/pricing (accessed 2026-12-05)
32. Google Cloud, "Accelerator-optimized pricing". https://cloud.google.com/products/compute/pricing/accelerator-optimized (accessed 2026-12-05)
33. CoreWeave, "Pricing". https://www.coreweave.com/pricing (accessed 2026-12-05)
34. Lambda, "Pricing". https://lambda.com/pricing (accessed 2026-12-05)
35. SemiAnalysis, InferenceX GitHub repository. https://github.com/SemiAnalysisAI/InferenceX ; dashboard https://inferencex.semianalysis.com/ (accessed 2026-12-05)
36. SemiAnalysis, "Amazon's Trainium Takes a Strike at the Training King", 2026-10-23 (public portion). https://newsletter.semianalysis.com/p/amazons-trainium-takes-a-strike-at
37. Artificial Analysis, "Amazon Ergo". https://artificialanalysis.ai/models/amazon-ergo (accessed 2026-12-05)
38. AWS, "AWS Trainium customers". https://aws.amazon.com/ai/machine-learning/trainium/customers/ (accessed 2026-12-05)
39. AWS Neuron SDK release notes (2.34.0, 2026-11-30). https://awsdocs-neuron.readthedocs-hosted.com/en/latest/release-notes/index.html
40. Google Cloud docs, "Run a calculation on a Cloud TPU VM using PyTorch" (PyTorch/XLA deprecation notice). https://docs.cloud.google.com/tpu/docs/run-calculation-pytorch (accessed 2026-12-05)
41. vLLM project, `tpu-inference` repository. https://github.com/vllm-project/tpu-inference (accessed 2026-12-05)
42. Google Cloud docs, "Pathways on Cloud introduction". https://docs.cloud.google.com/ai-hypercomputer/docs/workloads/pathways-on-cloud/pathways-intro (accessed 2026-12-05)
43. AWS Neuron SDK GitHub issues. https://github.com/aws-neuron/aws-neuron-sdk/issues (accessed 2026-12-05)
44. Amazon.com, Q1 2026 earnings release (Ex. 99.1), 2026-04-29. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000012/amzn-20260331xex991.htm
45. Amazon.com, Q2 2026 earnings release (Ex. 99.1), 2026-07-30. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000024/amzn-20260630xex991.htm
46. Apple, "Apple Intelligence Foundation Language Models", arXiv:2407.21075, 2024-07. https://arxiv.org/html/2407.21075v1
47. Alphabet Inc., Q2 2026 (2026-07-22) and Q1 2026 (2026-04-29) earnings releases. https://www.sec.gov/Archives/edgar/data/1652044/000165204426000066/googexhibit991q22026.htm ; https://www.sec.gov/Archives/edgar/data/1652044/000165204426000043/googexhibit991q12026.htm
48. Amazon Science homepage (Trainium4 CPTC and TorchNeuron posts). https://www.amazon.science/ ; https://www.amazon.science/blog/aws-trainium4-delivers-the-full-value-of-4-bit-ai-with-almost-nothing-wasted
49. Artificial Analysis, "Claude Opus 5.5 – providers". https://artificialanalysis.ai/models/claude-opus-5-5/providers (accessed 2026-12-05)
50. Artificial Analysis, "Claude Sonnet 5.5 – providers" and "API providers leaderboard". https://artificialanalysis.ai/models/claude-sonnet-5-5/providers ; https://artificialanalysis.ai/leaderboards/providers (accessed 2026-12-05)
51. Amazon.com, Q3 2026 earnings release (Ex. 99.1), 2026-10-29. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm
