# Silicon & infrastructure: AWS vs Google (as of 2026-12-05)

Brief id: `silicon-infra`. Independent analysis from public sources only. Every material claim carries a label
(FACT / AWS-CLAIM / GOOGLE-CLAIM / OTHER-CLAIM / INDEPENDENT / ESTIMATE / HYPOTHESIS) and a confidence (H/M/L).
Numbered sources are at the end. Status: DRAFT IN PROGRESS (saved progressively).

## 0. Bottom line (draft)

_To be completed after sections 1–8._

## 1. Chips and systems

### 1.1 AWS

| Chip / system | Per-chip compute | HBM / bandwidth | Scale-up domain | Status | Label |
|---|---|---|---|---|---|
| Trainium2 (Trn2 / Trn2 UltraServer) | ~1.3 PFLOPS FP8 dense (20.8 PF per 16-chip instance ÷ 16) | 96 GB HBM3, ~2.9 TB/s (46 TB/s per 16 chips) | 64 chips (UltraServer, 83.2 FP8 PF, 6 TB HBM, 185 TB/s); EFAv3 3.2 Tbps/instance, 12.8 Tbps/UltraServer | GA since Dec 2024 | FACT (AWS spec page) H [1] |
| Trainium3 (Trn3 / Trn3 UltraServer "Gen2") | ~2.52 PFLOPS FP8 (362 MXFP8 PF ÷ 144) | 144 GB HBM3e, 4.9 TB/s | up to 144 chips, NeuronLink-v4 2 TB/s per chip via NeuronSwitch-v1; 20.7 TB HBM, 706 TB/s per UltraServer; UltraCluster 3.0 "hundreds of thousands" of chips | GA (announced 2025-12-02) | FACT (spec) H; performance ratios AWS-CLAIM [2][3] |
| Trainium3SR (Trn3 + new SRAM decode chip) | not disclosed; 512 GB SRAM, 41 PB/s per system (reported) | no HBM on SR chip | system-level, chip count undisclosed | PRIVATE-PREVIEW ("limited preview"), announced 2026-12-01 | AWS-CLAIM M [4][5] |
| Trainium4 | AWS: 10x FP4 compute, 5x memory bandwidth, 2x capacity, 2x NeuronLink BW, 2x perf/W vs Trn3; >1,000 tightly connected chips; CPTC 4-bit quantisation | not disclosed (Register estimate ~288 GB, ~24.5 TB/s, ~25 PF FP4 dense — ESTIMATE by third party) | >1,000 chips; NVLink Fusion + UALink reported | ANNOUNCED-DATED: UltraServers "in production 2H 2027" | AWS-CLAIM M [4][5][6] |
| Inferentia2 (Inf2) | 190 TFLOPS FP16 (AWS) | 32 GB HBM | 12 chips/inf2.48xlarge | GA since 2023 | FACT H (stale but current SKU) |

Key AWS-CLAIMs for Trn3 vs Trn2 (spec page): up to 4.4x performance, 3.9x memory bandwidth, 4x perf/W,
">5x higher output tokens per megawatt at similar per-user latency"; on Bedrock "up to 3x faster than Trainium2" [2].
At the 2026-12-01 keynote AWS said Trainium3 "powers the majority of customer usage in Amazon Bedrock" and that,
on SemiAnalysis's InferenceX benchmark for GLM-5.3, Trn3 UltraServers deliver ">2x the tokens per dollar of GB300 at
the same performance and interactivity" (AWS-CLAIM; see §3 for independent check) [7].

### 1.2 Google

| Chip / system | Per-chip compute | HBM / bandwidth | Scale-up domain | Status | Label |
|---|---|---|---|---|---|
| TPU v5e | 197 TF BF16 / 394 TOPS INT8 | 16 GB HBM2e, 819 GB/s | 256 chips | GA (2023) | FACT H (stale, still sold) |
| TPU v5p | 459 TF BF16 | 95 GB HBM2e, 2.76 TB/s | 8,960 chips | GA (2023-12) | FACT H (stale) |
| Trillium (v6e) | 918 TF BF16 / 1,836 TOPS INT8 | 32 GB, 1.64 TB/s | 256 chips; multi-slice over DCN | GA (2024-12) | FACT H (stale) |
| Ironwood (TPU7x) | 2,307 TF BF16; 4,614 TF FP8 | 192 GiB HBM3e, 7.38 TB/s | 9,216 chips per pod (3D torus, OCS); ICI 1.2 TB/s bidirectional per chip; DCN 100 Gbps/chip; >2,048-chip slices via account team | GA (Nov 2025); access via "All Capacity" reservations | FACT H (Google docs) [8] |
| TPU 8t (training) | 12.6 PF FP4 (Google deep-dive, via Tom's) | 216 GB HBM3e, 6.5 TB/s; 128 MB SRAM | 9,600-chip superpod, 121 FP4 EF, 2 PB HBM; Virgo network 134k chips non-blocking; "near-linear scaling up to 1M chips" | ANNOUNCED-DATED ("GA later this year", 2026-04-22); GA not confirmed as of 2026-12-05 | GOOGLE-CLAIM M [9][10] |
| TPU 8i (inference) | 10.1 PF FP4 | 288 GB HBM3e, 8.6 TB/s; 384 MB SRAM | 1,152-chip pod (Boardfly); 11.6 FP8 EF per pod; ICI 19.2 Tb/s | ANNOUNCED-DATED (same); GA not confirmed | GOOGLE-CLAIM M [9][10] |

GOOGLE-CLAIMs: TPU 8i "80% better performance-per-dollar" than Ironwood on large MoE at low-latency targets; both chips
"up to 2x better performance-per-watt" vs Ironwood; TPU 8t ">97% goodput" target; co-designed with Google DeepMind [9].
Design partners: Broadcom (8t), MediaTek (8i); TSMC N3 family (reported) [10].

### 1.3 NVIDIA on each cloud

_In progress — see §2 for SKU-level availability and price._

## 2. Prices

_In progress._

## 3. Independent performance evidence

_In progress._

## 4. Software and developer accessibility

_In progress._

## 5. Adoption

_In progress._

## 6. Co-design

_In progress._

## 7. Third-party model serving

_In progress._

## 8. Capacity

_In progress._

## 9. Synthesis

_In progress._

## Sources

1. AWS, "Amazon EC2 Trn2 instances" product page. https://aws.amazon.com/ec2/instance-types/trn2/ (accessed 2026-12-05)
2. AWS, "Amazon EC2 Trn3 UltraServers" product page. https://aws.amazon.com/ec2/instance-types/trn3/ (accessed 2026-12-05)
3. AWS What's New, "Announcing Amazon EC2 Trn3 UltraServers…", 2025-12-02. https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-ec2-trn3-ultraservers
4. Tech Times, "Amazon Unveils Trainium3SR Inference Chip…", 2026-12-02. https://www.techtimes.com/articles/331998/20261202/amazon-unveils-trainium3sr-inference-chip-512-gb-sram-per-system-falls-short-ergo-model-weights.htm
5. Investing.com, "AWS at re:Invent 2026: betting on faster AI infrastructure" (Technical Innovations keynote transcript summary), 2026-12-03. https://www.investing.com/news/transcripts/aws-at-reinvent-2026-betting-on-faster-ai-infrastructure-93CH-5065213
6. Amazon, "2026 AWS re:Invent News Briefing", 2026-12-01/04. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
7. The Singju Post, "Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman", 2026-12-01. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/
8. Google Cloud docs, "TPU7x (Ironwood)". https://docs.cloud.google.com/tpu/docs/tpu7x (accessed 2026-12-05)
9. Google (Amin Vahdat), "Our eighth generation TPUs: two chips for the agentic era", 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
10. Tom's Hardware, "Google splits its TPU into two chips…", 2026-04-27. https://www.tomshardware.com/tech-industry/semiconductors/google-splits-its-tpu-into-two-chips-for-the-first-time-with-training-and-inference-variants
