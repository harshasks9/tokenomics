# Silicon, infrastructure and inference economics: Microsoft vs Google (as of 2026-12-05)

Agent: `silicon-infra` · STATUS: INTERIM SAVE (research in progress)

## Interim notes (verified so far)

- Maia 200 (2026-01-26, Guthrie blog): TSMC 3nm, >140B transistors, >10 PF FP4, >5 PF FP8, 750 W, 216 GB HBM3e at 7 TB/s, 272 MB SRAM; Ethernet two-tier scale-up, 2.8 TB/s bidirectional per accelerator, collectives up to 6,144 accelerators; US Central first, then US West 3; serves GPT-5.2 for Foundry and M365 Copilot; SDK preview (PyTorch, Triton). Claims: 3x FP4 of Trainium3, FP8 above TPU v7, 30% better perf/$ than latest fleet hardware (MSFT-CLAIM).
- Maia 200/300 (2026-10-12, Guthrie blog): Maia 200 in production for Microsoft Copilot; GitHub Copilot and Foundry "by end of year"; US, Europe, Australia; "up to 1.7x more tokens per watt" vs leading GPU infra. Maia 300: TSMC N2P chiplets, 8 HBM4 stacks, 18.0 TB/s, 950 W; 96-accelerator 167 kW rack, 27.6 TB HBM, 1.7 PB/s; 40% more tokens/MW vs GPU systems; 7x Maia 200 rack throughput; production 2027; multi-GW Maia from 2027; "primary inference system for Microsoft products".
- OpenAI agreement 2025-10-28: Microsoft keeps non-research IP incl. "any IP related to data center hardware and software"; excludes consumer hardware. 2026-04-27 amendment: licence non-exclusive through 2032; "collaborating on next-generation silicon".
- Capacity: FY27 Q1 call (2026-10-28) Hood "demand that exceeds supply"; 3P GPU-as-a-service contracts delayed to H2 FY27; CY2026 capex ~$170B; ~3/4 short-lived assets. No unconstrained date given since Oct 2025 ("through at least the end of our fiscal year").
- Azure list prices (Retail Prices API, 2026-12-05): ND H100 v5 $98.32/hr eastus ($12.29/GPU); ND H200 v5 $84.80 ($10.60/GPU); ND GB200 v6 $108.16 per 4-GPU VM ($27.04/GPU); ND MI300X v5 $48.00 ($6.00/GPU). No public price for ND GB300 v6, MI355X, Vera Rubin or Maia.
