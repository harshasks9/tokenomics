# Overview

As of 2026-12-05, MLPerf corrected 2026-12-06 · Independent analysis from public sources · Internal and confidential draft

## The six answers in brief

1. **What Google should worry about.** AWS has made "good enough inside my existing contract" the default for enterprise AI. That contract covers both leading labs, hard quotas, a 99.9% SLA, and spend that counts toward commitments customers have already signed. Google's price, lifecycle and capacity record gives risk committees reasons to accept that default. Google's growth engine (TPU sales) and its main model rival are also the same company: Anthropic.
2. **What AWS is getting right.** AWS has separated its cloud business from any single model. It rents frontier intelligence and secures demand with equity in the two leading labs. It grew 39% at a 38.7% margin without a frontier model of its own.
3. **What customers should scrutinize.**
   - Ergo's speed and benchmark claims.
   - Trainium cost-per-token claims and how much capacity is actually obtainable.
   - The agent trust stack, which is mostly in preview.
   - AI Factories, which have no published price, SLA or country list.
   - Undefined customer counts.
4. **Where AWS is structurally constrained.** The binding limits are roadmap control and model margin, not growth. Two labs account for about 40% of AWS's backlog. Its scale-up domain is 144 chips until Trainium4. Its capacity is short through 2027.
5. **What Google must fix now.**
   - Capacity, quota and SLA terms.
   - A price and lifecycle policy, including no silent model substitution from 2026-12-15.
   - Enterprise-ready Gemini 4.
   - Verification of the Claude cost-per-task gap.
   - TPU 8 GA, or a public reset of its date, by 2026-12-31.
   - Agentic and coding quality.
6. **The game Google should play.** Make Gemini the best agentic model, available at scale and not on Bedrock. Sell TPU capacity beyond Google Cloud before external Trainium sales begin in late 2027. Be the most dependable model supplier: offer version longevity, stable prices, in-country processing and the same weights on premises. AWS cannot promise these on Anthropic's or OpenAI's behalf.

## How to read this study

- **Where to start.** Read the executive readout, then the adversarial review, which holds the six direct answers in full. The ten deliverables follow the study mandate. The supporting analysis covers AWS's strategy, eight workload architectures with a cost model, and the consequences for customers, including JAPAC.
- **Evidence labels.** Every material claim carries a label and a dated source:
  - FACT: verified;
  - AWS-CLAIM, GOOGLE-CLAIM or OTHER-CLAIM: a vendor or third-party statement, not yet verified;
  - INDEPENDENT: an independent measurement or survey;
  - ESTIMATE: our calculation, with its method shown;
  - HYPOTHESIS: our judgment.
- **Like-for-like comparisons.** A GA product is never compared with a roadmap item. Missing adoption data is not read as failure.
- **Hostile review.** Four reviewers critiqued the whole study before publication: an AWS CEO, an AWS principal engineer, an enterprise CIO and an independent investor. Their 80 findings changed the framing of Google's commercial position, three claimed technical leads, the order of the bets and part of the P0 list.
- **Correction, 2026-12-06.** The study first said Ironwood had no MLPerf result. It has one: in MLPerf Training v6.1 (2026-11-16) Ironwood trained DeepSeek-V3 671B on 8,192 chips in 1.70 minutes, about the same accelerator-hours as NVIDIA's 10,240 GB300 GPUs (1.38 minutes) and about 42% fewer than Azure's 10,240 GB200 GPUs (2.36 minutes) (FACT, H for the times; ESTIMATE, M for the ratios). That is parity with NVIDIA's current generation, not a lead. Trainium still has no MLPerf result, and Ironwood has no MLPerf Inference result. The Trainium3 against Ironwood pre-training comparison (W7A) is unchanged: MLPerf reports time to train, not the utilization it rests on. Source: https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
- **Internal data.** Google-internal data appears only as [INPUT] placeholders. No internal owners, commitments or revenue figures are invented.
