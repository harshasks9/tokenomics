# AWS re:Invent 2026 — infrastructure, data and platform inventory (non-GenAI layer)

DRAFT IN PROGRESS — as of 2026-12-05.

## Working notes (to be restructured)

- Event: 30 Nov – 4 Dec 2026, Las Vegas. Keynotes: Brooker (dev, 30 Nov), Garman (CEO, 1 Dec, DeSantis segment on Trainium3SR/Ergo Turbo), Sivasubramanian (data & AI, 2 Dec), Borno (partner, 2 Dec), Matt Wood (technology & innovations, 3 Dec; Ron Diamant on Trainium4/CPTC, MacCárthaigh networking/EBS, Herzog security). No Vogels keynote listed.
- Trainium3SR (1 Dec, limited preview): Trn3 prefill + new SRAM decode chip; Ergo 2,200 OTPS vs ~400 on Trn3; no SRAM size/node/regions/price.
- Trainium4 (update): 10x MXFP4, 5x MXFP8, 9x BF16, 5x mem BW, 2x mem capacity, 2x NeuronLink BW, 2x perf/W vs Trn3; H2 2027 UltraServers; CPTC quantization (98% effective precision at 4-bit; 3.5x KV-cache compression). Prior target Dec 2025: >=6x compute, 4x BW.
- Trn3: 144 chips/UltraServer, 362 MXFP8 PF, 144 GB HBM3e @4.9 TB/s per chip, 3nm; Garman claim >2x tokens/$ vs GB300 on InferenceX.
- Graviton5: six new instances 1 Dec (C9gn preview us-east-1; X9g/X9gd, X9gdz, I9g/I9ge). M9g/M9gd GA 10 Jun 2026. 192 cores, 3nm.
- Nitro v7: 1.6 Tbps/card (4x v6), +50% PPS, 10x message rate, EFAv5.
- P7-VeraRubin UltraServers (us-east-1) & P7-Rubin (us-west-2) GA 1 Dec via Capacity Blocks; 2.3x compute/2.4x mem BW vs P6e-GB300; 2.6x/2x vs P6-B300; 115.2 Tbps EFAv5 per UltraServer. 2M more NVIDIA GPUs over 2 years.
- Scale: custom silicon >$25B run rate Q2 2026; AI chip installed every 14s; >50k racks/week; Graviton 180k customers; Anthropic >1M Trn2; OpenAI 2 GW Trainium from 2027.
