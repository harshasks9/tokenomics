# Silicon, infrastructure and inference economics: Microsoft vs Google (as of 2026-12-05)

Agent: `silicon-infra` · Independent analysis from public sources only. No Microsoft-internal or Google-internal data.
Labels follow `SCHEMA.md` (FACT / MSFT-CLAIM / GOOGLE-CLAIM / OTHER-CLAIM / INDEPENDENT / ESTIMATE / HYPOTHESIS), each
with a confidence of H / M / L. Numbered sources are at the end. Structured records are in `silicon-infra.json`
(ids SI-001 onward).

> **Method note.** Google facts already verified on 2026-12-05 in the re:Invent study (`reinvent-2026/research/silicon-infra.md`,
> `google-portfolio.md`, `pricing.json`) are reused and cited by their underlying URLs, not re-researched. Microsoft
> earnings quotes, Maia 300, Cobalt 200 and Ignite infrastructure items overlap with the sibling files `msft-strategy.md` and
> `inventory-infra.json`. This brief re-fetched the primary sources it relies on. Azure GPU prices come from Microsoft's
> public Retail Prices API, queried on 2026-12-05. MLPerf v6.1 results come from MLCommons and its public GitHub result
> repositories. The **one material correction to the re:Invent study** is that Google **did** submit Ironwood (TPU7x)
> to MLPerf Training v6.1, published 2026-11-16, after that study's last MLPerf check (v6.0).

## 0. Bottom line

**Microsoft: demonstrated**
- **NVIDIA fleet at frontier scale.** Azure posted a 10,240-GPU GB200 NVL72 result in MLPerf Training v6.1:
  DeepSeek-V3 671B in 2.36 min. That was the joint-largest scale in the round (FACT, H) [33]. Microsoft's own
  MAI-Base-2 (2.8T total / 80B active MoE) was pre-trained on 16,000 GB200 GPUs in 38 days. Microsoft reports 21% MFU
  and 89% goodput, figures that no one has verified independently (MSFT-CLAIM, M) [25].
- **Public GPU list prices.** Microsoft publishes a GB200 price, which Google does not. Azure ND GB200 v6 is $27.04 per
  GPU-hour on-demand and $11.90 on a 3-year reservation. It also publishes H100, H200 and MI300X prices (FACT, H) [39].
- **Cobalt 200 is GA.** It is generally available in 14 regions, with 23 targeted by end-2026 (FACT, H) [6].

**Microsoft: claimed, not yet independently shown**
- **Maia 200** has been in production for Microsoft Copilot since January 2026. Microsoft claims "up to 1.7x more tokens
  per watt" and "30% better performance per dollar" (MSFT-CLAIM, M) [1][3][17].
- **No independent measurement of Maia exists.** Maia has no MLPerf, InferenceX or Artificial Analysis entry. Microsoft
  publishes no rentable Maia SKU or price.

**Microsoft: theoretical**
- **Maia 300** has production deployments starting in 2027.
- **Multi-gigawatt Maia** is due "starting in 2027", with Maia as "the primary inference system for Microsoft
  products" [3].
- **Rights to OpenAI's data-centre hardware IP** exist on paper, but there is no evidence they have been used [12][13][14].
- **Microfluidic cooling** has been shown only at lab scale [15].

**Google: demonstrated**
- **Gemini runs on its own stack.** Gemini is trained on TPU with JAX and Pathways [44].
- **Ironwood is rentable at a published price.** It is $12.00/chip-hr on-demand and $5.40 on a 3-year CUD [40].
- **Ironwood entered MLPerf.** In its MLPerf debut it trained DeepSeek-V3 in 1.70 min on 8,192 chips (FACT, H) [33].
  That took about 42% fewer accelerator-minutes than Azure's GB200 run. At list prices it cost roughly 3.8–3.9x less
  per run (ESTIMATE, L–M; see §5.1).
- **External TPU demand is contracted.** Anthropic has up to 1M TPUs plus ~3.5 GW via Broadcom [45]. About 100 TPU
  customers are reported, and TPUs are being placed in third-party data centres [46].

**Google: theoretical**
- **TPU 8t/8i** were said in April 2026 to be "GA later this year". GA was still unconfirmed on 2026-12-05 [42].
- **Native FP4 and TPU 8i Max** have no date.

**Shared constraint**
- **Both companies say demand exceeds supply.** Microsoft dropped its "unconstrained by" date after October 2025. In
  October and November 2026 it reported third-party GPU deliveries slipping and stepped back from some neocloud
  contracts [17][30][31].
- **Google** says it is "supply constrained" [46].

**Cost per successful task**
- **Neither company publishes this for its own silicon.**
- **Third-party models on Azure lag elsewhere.** On Artificial Analysis, Azure-hosted third-party models are no cheaper
  per task than other providers and are sometimes slower or more error-prone. For GPT-6 Luna (max), Azure took 14.6 min
  per task against OpenAI's 8.8 min, with time to first token of 89 s vs 53 s, a 0.9% vs 0% error rate, and 524k vs
  1M context (INDEPENDENT, M) [37][38].

## 1. Microsoft silicon

### 1.1 Accelerators: Maia vs TPU

| Chip | Process | BF16 | FP8 | FP4 | HBM / BW | SRAM | Power | Scale-up | Status | Label |
|---|---|---|---|---|---|---|---|---|---|---|
| **Maia 100** (announced 2023-11) | TSMC N5, 820 mm² | 800 TF | n/a | n/a | 64 GB HBM2E, 1.8 TB/s | — | 500 W | 0.6 TB/s | Internal only; no public deployment scale | FACT M (Hot Chips 2024 data via heise; historical) [2] |
| **Maia 200** (2026-01-26) | TSMC 3nm, >140B transistors | 1,268 TF | 5,072 TF (">5 PF") | 10,145 TF (">10 PF") | 216 GB HBM3e, 7 TB/s | 272 MB | 750 W SoC (heise estimates 880 W) | 2.8 TB/s bidirectional per chip on two-tier Ethernet; 4 chips per tray directly linked; collectives up to 6,144 chips | In production for Microsoft workloads. **No rentable SKU or price** (Retail Prices API returns nothing for "Maia"); SDK preview by sign-up | Specs MSFT-CLAIM H [1][2][39] |
| **Maia 300** (2026-10-12) | TSMC N2P compute chiplets | n/d | n/d | "enhanced MXFP4", n/d | 8× HBM4, 18.0 TB/s peak; ~288 GB per chip (ESTIMATE: 27.6 TB ÷ 96) | n/d | 950 W | 96-chip rack at 167 kW, 27.6 TB HBM, 1.7 PB/s; custom transport on Ethernet | ANNOUNCED-DATED: production deployments in 2027 | MSFT-CLAIM M [3][4] |
| **Ironwood / TPU7x** | n/d | 2,307 TF | 4,614 TF | no native FP4 | 192 GiB (~206 GB) HBM3e, 7.38 TB/s | n/d | heise estimates ~1 kW | 9,216-chip ICI pod (3D torus + OCS); ICI 1.2 TB/s bidirectional | GA, public price, CUDs; zones us-central1 (+ europe-west2 on price list) | FACT H [41][40] |
| **TPU 8t** | n/d | — | — | 12.6 PF | 216 GB HBM3e, 6.5 TB/s | 128 MB | n/d | 9,600-chip superpod; Virgo network | ANNOUNCED-DATED ("GA later this year", 2026-04-22); GA not confirmed at 2026-12-05 | GOOGLE-CLAIM M [42] |
| **TPU 8i** | n/d | — | — | 10.1 PF | 288 GB HBM3e, 8.6 TB/s | 384 MB | n/d | 1,152-chip pod (Boardfly) | As TPU 8t; 8i Max (two dies, "doubles HBM bandwidth") announced 2026-11-09 with no date | GOOGLE-CLAIM M [42][52] |

**Reading the table (ESTIMATE / INDEPENDENT, M)**
- **Maia 200 vs Ironwood on paper.** Maia 200 is roughly Ironwood-class:
  - FP8 is +10% (5.07 vs 4.61 PF).
  - HBM capacity is about the same (216 GB vs ~206 GB), and bandwidth is slightly lower (7.0 vs 7.38 TB/s).
  - BF16 is about 55% of Ironwood.
  - Maia adds native FP4, which Ironwood lacks.
- **Where Ironwood leads.** Ironwood's ICI domain (9,216 chips) is larger and more mature. Maia's 6,144-chip
  "collective" domain runs over two-tier Ethernet. Ironwood is also rentable and benchmarked; Maia is neither.
- **The per-dollar claim is unverifiable.** Microsoft's "3x FP4 of Trainium3, FP8 above TPU v7" claim [1] is accurate
  on peak specs. heise called the Trainium comparison "imprecise" because Trn3 targets training [2]. The "30% better
  perf/$" is measured against "the latest-generation hardware in our fleet", which is unnamed, and outsiders cannot
  check it.
- **Maia 300 vs TPU 8i.** Both are on paper. Maia 300 claims 18 TB/s of HBM bandwidth per chip, about 2.1x TPU 8i
  (8.6 TB/s), at similar capacity (~288 GB). TPU 8i Max would roughly close that gap if Google's "doubles HBM bandwidth"
  claim holds. That would be ~17 TB/s (ESTIMATE). Neither part has a public ship date that can be verified. The
  Register notes that the Maia 300 figures are peak values against an unnamed GPU baseline [4].

**Delays (INDEPENDENT, M)**
- **The Information (reported 2025-06-27/30):** "Braga" (Maia 200) mass production slipped at least six months into
  2026. The cited causes were late OpenAI-requested features that made the design unstable in simulation, staff
  turnover, and the chip still trailing Blackwell. Microsoft declined to comment [10]. Follow-on parts "Braga-R"
  (possibly "Maia 280") and "Clea" were reported at risk of slipping (L) [11].
- **Outcome:** Maia 200 was announced 2026-01-26 and Nadella said it was "brought online" that week [1][19]. That is
  consistent with a 2026 slip.
- **Rollout to Microsoft services.** Foundry and GitHub Copilot serving on Maia was promised "by end of year" on
  2026-10-12 [3]. No confirmation was found by 2026-12-05. The Ignite infrastructure blog of 2026-11-20 mentions Maia 200
  only as a baseline for Maia 300 [5] (status UNVERIFIABLE).

**Workloads (MSFT-CLAIM, M–H that it was said)**
- **January 2026:** Maia 200 serves "multiple models including GPT-5.2" for Foundry and Microsoft 365 Copilot, and the
  superintelligence team uses it for synthetic data and RL [1].
- **October 2026:** In production for Microsoft Copilot in the US, Europe and Australia. It runs OpenAI models, MAI
  models and open-source families, at "up to 1.7x more tokens per watt" than "leading GPU infrastructure" for Teams,
  Copilot and Cowork [3][17].
- **Build 2026:** MAI models were "co-designed with Maia 200" with a claimed 1.4x efficiency. In July 2026 Microsoft
  claimed "40% better performance per watt when running MAI models on Maia 200" [27][18].
- **What is not disclosed:** Microsoft has not said which share of Copilot or Foundry tokens Maia serves.

**Customer access**
- **No public SKU or price.** Maia has no published VM size or price (FACT, H) [39]. Customers reach it only indirectly,
  through Microsoft services and possibly Foundry endpoints.
- **SDK preview.** The SDK (PyTorch integration, Triton compiler, kernel library, low-level language, simulator, cost
  calculator) is a sign-up preview for "developers, AI startups and academics" [1].
- **Conflicting report.** heise wrote that Maia is rentable "only in the form of cloud instances", with no price [2].
  We found no SKU that confirms this (gap).

### 1.2 OpenAI chip IP (verified)

- **2025-10-28 agreement (FACT, H).** Microsoft keeps non-research IP rights, which "include any IP related to data center
  hardware and software". Its IP rights "now exclude OpenAI's consumer hardware". Model and product IP runs through
  2032, and research IP until AGI is verified or 2030 [12].
- **Nadella's reading (OTHER-CLAIM as reported, M).** He said Microsoft gets OpenAI's system-level and chip work, "we get
  access to all of it", and will use it in its own silicon effort. Bloomberg reported this on 2025-11-12, and the
  Dwarkesh podcast aired the same day [14].
- **2026-04-27 amendment (FACT, H).** The licence to "models and products through 2032" is now non-exclusive. The
  companies are "collaborating on next-generation silicon". No hardware-IP term was restated [13].
- **Assessment (HYPOTHESIS, M).** Microsoft holds the rights, but there is no public evidence that OpenAI/Broadcom IP is
  in Maia 300. OpenAI itself now spreads its compute across Azure, AWS Trainium (~2 GW from 2027), Broadcom custom chips
  and reportedly Google TPUs. That makes the OpenAI–Microsoft co-design loop looser than Google–DeepMind's.

### 1.3 Cobalt, Azure Boost, HSM, cooling

**Cobalt 200 (FACT spec, H) [6]**
- **Specs:** 132 Arm Neoverse V3 cores on TSMC 3nm, 3 MB L2 per core, 192 MB SLC, 12-channel DDR5 encrypted by default,
  3.2/3.6 GHz. It has an integrated HSM and compression/crypto accelerators.
- **Availability:** GA on 2026-11-17 in 14 regions. The target is 23 by end-2026; the Book of News says 24 [8].
- **Performance claim (MSFT-CLAIM):** "up to 50%" faster than Cobalt 100.
- **Named results:** Amadeus +30%, Teams media 1.65x and EDA 1.3–4.15x. OpenAI, Databricks and Snowflake gave no
  figures.
- **Share of capacity:** Microsoft expects Cobalt 200 to be "a significant share of new Azure Compute capacity" from
  2027.
- **Price (FACT, H) [39]:** D4ps_v7 (Cobalt 200) lists at $0.196/hr against $0.14 for D4ps_v6 (Cobalt 100) in eastus2.
  That is +40% per vCPU-hour for a claimed ≤50% gain (ESTIMATE).
- **Cobalt 100 adoption (MSFT-CLAIM):** It runs Azure SQL, PostgreSQL, Azure DevOps, Microsoft 365, Xbox and GitHub Arm
  runners. No fleet share is disclosed [6].
- **Google equivalent:** Axion (C4A, N4A GA) [40].

**Azure Boost DPU and Integrated HSM**
- **Announced at Ignite 2024 (historical, stale).** The DPU was Microsoft's first in-house DPU, with claims of "4x"
  performance at "3x less power". The HSM was to go "in every new server" from 2025 [16].
- **2026 status (MSFT-CLAIM, M).** Azure Boost is "included in every Cobalt 200 VM" and adds +15% network bandwidth,
  +20% IOPS and +10% storage throughput vs Cobalt 100 [5][6]. Guest RDMA for Azure Boost reached public preview at
  Ignite 2026 [8].
- **Integrated HSM.** It is on every Cobalt 200 server [6].
- **What is missing:** No 2026 DPU specs or fleet share were published [9].

**Microfluidic cooling (MSFT-CLAIM, M)**
- **Lab results, September 2025:** heat removal "up to three times better than cold plates", with a 65% reduction in the
  peak temperature rise of GPU silicon. Partner: Corintis [15].
- **Status:** In August 2026 it was still described as a "path" for future first-party chips [9]. It is not deployed at
  scale. Theoretical.

## 2. Microsoft GPU fleet and capacity

### 2.1 Fleet

**GB200 / GB300 (MSFT-CLAIM unless noted)**
- **First GB300 cluster.** On 2025-10-09 Microsoft announced the first at-scale GB300 NVL72 production cluster, with
  ">4,600" Blackwell Ultra GPUs, for OpenAI [24].
- **ND GB300 v6.** At GA, Microsoft said "tens of thousands" of GB300 GPUs were deployed. **No public price** exists
  (none in the Retail Prices API) [24][39].
- **Fairwater.** The Wisconsin site (2025-09-18) and Atlanta (2025-11-12) hold "hundreds of thousands" of GB200/GB300.
  Racks draw about 140 kW (about 1,360 kW per row) with 800 Gbps GPU-to-GPU Ethernet and a single flat network. Wisconsin
  plus Atlanta are joined by an "AI WAN", and Microsoft cites ">120,000 new fiber miles" [22][23]. Nadella confirmed the
  AI-WAN link on 2026-01-28 [19].
- **What Fairwater does not disclose:** No GPU count, MW figure or go-live date for each site has been published. The
  sibling file cites a secondary report that Wisconsin went live in April 2026 (L) [53].
- **Independent scale check (FACT, H).** Azure's MLPerf Training v6.1 entry used 10,240 GB200 (160 NVL72 racks). Its
  public repo also lists GB200 x288/x72 and GB300 x72 inference systems [33][34].

**Next generation (ANNOUNCED or PREVIEW)**
- **Vera Rubin.** Nadella said "We have docked our first NVIDIA Vera Rubin GPUs" (2026-10-28) [17]. Expanded preview
  access to Vera Rubin NVL72 VMs and rack-scale confidential computing on VR72 came at Ignite [8][53]. There is no
  price, region or GA date.
- **AMD.** ND MI300X v5 is GA and priced (see §6). ND MI455X v7 on AMD Helios was announced 2026-07-20 with no GA or
  region [53]. Nadella said Microsoft will be "among the first" to deploy Helios and Vera Rubin rack-scale systems
  (2026-07-29) [18].

### 2.2 Neocloud leases

| Provider | Microsoft contract | Announced | Hardware / site | 2026 status | Label |
|---|---|---|---|---|---|
| Nebius | ~$17.4B through 2031, up to ~$19.4B with options (Nebius filings) | ~2025-09-08 | Vineland, NJ; Bloomberg says >100,000 GB300 | Bloomberg (2026-11-05): Microsoft "tightened oversight" | FACT (filing via press) M [28][30][31] |
| Nscale | Up to ~$43.8B of SOWs through Dec 2033 (Nscale S-1, 2026-09-18); earlier reported at ~$23B for ~200,000 GB300 (UK, Norway, Portugal, Texas) | 2025-10 | Barstow, TX campus ~104,000 GB300 | Microsoft declined a ~700 MW Texas expansion option (FT), dropped a 1.35 GW West Virginia LOI, and withdrew from the ~$3B Loughton UK anchor (Bloomberg) | FACT (S-1 via press) M; pullback INDEPENDENT M [29][30][31] |
| IREN | ~$9.7B over 5 years, 20% prepaid | 2025-11-03 | GB300, Childress, TX | Revised timeline agreed after cabling issues and an April generator fire (Bloomberg) | FACT M; INDEPENDENT M [30][31] |
| Lambda | "Multibillion-dollar", value undisclosed | 2025-11-03 | GB300 (reported) | No pullback reported | OTHER-CLAIM L [31] |
| CoreWeave | Microsoft was ~67% of CoreWeave's 2025 revenue (10-K); top-customer share fell to 36% in the June-2026 quarter | 2023 onward | GPU-as-a-service | Not part of the reported pullback | FACT (filing via press) M [31] |

- **Aggregates.** Neocloud commitments were ~$33B by 2025-10-02 and >$60B by late 2025 [28][29]. The three
  filing-disclosed contracts (Nscale, Nebius, IREN) total up to ~$70.9B [30].
- **Microsoft's response (reported).** Its approach is "built on flexibility and optionality". It says it added ">$200
  billion of new data center lease commitments over the past year, mostly for facilities it will run itself" (OTHER as
  reported, M) [31].
- **Leases signed but not yet started (FACT, H).** These totalled $329.1B at 2026-06-30 (AR26, via sibling) [48].
- **Earlier lease pullbacks are historical.** The TD Cowen reports of February and March 2025 described ~200 MW of US
  lease cancellations and ~2 GW of US/EU projects walked away from [32]. **No 2026 report of Microsoft pausing its own
  self-build leases was found.** The 2026 pullback concerns third-party GPU-as-a-service contracts (INDEPENDENT, M).

### 2.3 Capacity statements: the "unconstrained" date has slipped and then disappeared

| Date | Speaker | Statement | Src |
|---|---|---|---|
| 2025-07-30 | Hood | "remain capacity constrained through the first half of our fiscal year" (to Dec 2025) | [21] |
| 2025-10-29 | Hood | "capacity constrained through at least the end of our fiscal year" (to Jun 2026) | [20] |
| 2026-01-28 | Hood | "Our customer demand continues to exceed our supply" (no date) | [19] |
| 2026-07-29 | Hood / Nadella | "There are still constraints in the system"; "on track to roughly double our overall capacity in just two years"; dock-to-live "nearly 50%" faster | [18] |
| 2026-10-28 | Hood / Nadella | "demand that exceeds supply"; "3P GPU as a service contracts that have been delayed to H2" (FY27); CY2026 capex "approximately $170 billion due to the 3P capacity delays"; ~3/4 of capex on short-lived assets; dock-to-live −20% QoQ | [17] |
| 2026-11-17 | Ulag (Ignite) | "added more datacenter capacity in 18 months than in Azure's first decade" (no figure) | [7] |

**Verdict.** The expected end of the constraint moved from December 2025 to June 2026. Since January 2026 Microsoft has
given no date, and by October 2026 deliveries were slipping into H2 FY27 (Jan–Jun 2027) (FACT that it was said, H).
**Google** also says it is "supply constrained", with 2026 capex guided to $195–205B [46]. Microsoft's CY2026 capex of
~$170B includes finance leases, so the two are not like-for-like.

## 3. Google additions relevant to Microsoft

The rest of Google's silicon position is settled in the re:Invent study. Additions here:

- **MLPerf Training v6.1 (published 2026-11-16) [33][34][35]**
  - Ironwood made its MLPerf debut. Google submitted four tpu7x systems: 4x4x8 (128 chips), 8x16x16 (2,048), 8x16x32
    (4,096) and 8x32x32 (8,192).
  - DeepSeek-V3 on 8,192 chips: **1.70 min** (Result 6.1-0026; FACT, H).
  - Google claims 96% scaling efficiency to 4,096 chips. On the new agentic-RL benchmark (Qwen3.5-397B GRPO), 640
    Ironwood chips reached the target in 18.02 min with <3% idle (GOOGLE-CLAIM via secondary report, M).
  - Google also submitted GB200 and GB300 NVL72 systems. No Ironwood submission appears in Inference v6.1, where
    Google's visible systems are all NVIDIA [34].
- **Serving cost.** Google said Gemini serving unit cost fell 78% over 2025 (Q4 2025 remarks, 2026-02-04;
  GOOGLE-CLAIM, M) [47]. Microsoft has given no unit-cost figure. Its nearest metrics are Copilot throughput "4X since
  the start of the year" (2026-07-29) and ">50%" QoQ (2026-10-28) [17][18].
- **External TPU sales.** These are contracted and SEC-disclosed: Anthropic up to 1M TPUs and ~3.5 GW via Broadcom from
  2027 [45]. On the Q3 2026 call Google cited about 100 TPU customers and said TPUs are being placed in customer and
  third-party data centres (Oracle, Crux AI) [46]. **Microsoft has no equivalent external market for Maia.**

## 4. Co-design: models, compilers, silicon, networking, serving

| Layer | Google | Microsoft |
|---|---|---|
| Frontier model ↔ own silicon | Gemini trained on TPU with JAX + Pathways (model cards) [44]; TPU 8t/8i "designed in partnership with Google DeepMind" [42] | OpenAI frontier models trained and served mainly on **NVIDIA** in Azure; GPT-5.2 also served on Maia 200 (MSFT-CLAIM) [1][24]. MAI-Base-2 pre-trained on **16k GB200**, not Maia [25]. MAI-1-preview on ~15,000 H100 (2025-08) [26]. MAI models "co-designed with Maia 200" for inference and RL (MSFT-CLAIM) [27] |
| Compiler / framework | XLA, JAX, Pathways; TorchTPU replaced PyTorch/XLA (repo archived 2026-11-15); vLLM TPU, SGLang, llm-d [40][43] | CUDA/ROCm on GPUs; Maia SDK (PyTorch, Triton, kernel library) in sign-up preview [1]; MAI pre-training "model-infrastructure co-design" (MoE, Muon) on GPUs [25] |
| Networking | ICI + OCS (9,216-chip pods), Virgo, Jupiter [41][42] | Ethernet scale-up for Maia (6,144-chip collectives; Maia 300 custom transport); Fairwater two-tier Ethernet, AI WAN; MRC multipath for ">100,000 GPU" training; ESUN, 800 VDC (OCP) [1][3][9][22] |
| Serving | Gemini APIs ~32B tokens/min (Q3 2026) [46]; serving unit cost −78% in 2025 (GOOGLE-CLAIM) [47] | Maia 200 "1.7x tokens/W" on Copilot features (MSFT-CLAIM) [3]; Copilot throughput 4x in H1 2026 (MSFT-CLAIM) [18] |
| Measured outcome (independent) | Ironwood MLPerf Training; InferenceX TPUv7 results (cheapest FP8 on several MoE models; FP4 GB300 wins at most speeds) [33][43] | Azure GB200/GB300 MLPerf (NVIDIA silicon); **nothing independent for Maia** |

**Assessment (INDEPENDENT/HYPOTHESIS, M)**
- **Google's loop is closed and independently visible.** DeepMind → TPU → XLA/JAX/Pathways → Gemini training and
  serving can now also be seen in MLPerf.
- **Microsoft's loop is two-track.**
  - Frontier training (MAI-Base-2, OpenAI) runs on NVIDIA.
  - First-party silicon is confined to inference and RL/synthetic data for Microsoft's own products.
- **Microsoft co-designs at the system level** (Fairwater, AI WAN, Ethernet, power, cooling) more visibly than at the
  chip level. That suits a "fungible fleet" strategy, in Nadella's words: "I didn't want to get stuck for four or five
  years of depreciation on one generation" [20][53].
- **The cost of that choice is margin.** NVIDIA's margin stays in Microsoft's cost base for training and for most
  customer inference until Maia scales in 2027+ (HYPOTHESIS, M).

## 5. Independent measurements

### 5.1 MLPerf Training v6.1, DeepSeek-V3 671B (closed division) [33]

| Submitter / system | Accelerators | Time | Accelerator-hours (ESTIMATE) | List cost per run, on-demand (ESTIMATE) | List cost per run, 3-yr commit (ESTIMATE) |
|---|---|---|---|---|---|
| NVIDIA (Theia, 160x GB300 NVL72) | 10,240 GB300 | 1.38 min | 235.5 | n/a (no hyperscaler list price for GB300) | n/a |
| Google tpu7x-8x32x32 | 8,192 Ironwood | 1.70 min | 232.1 | $2,785 at $12.00 | $1,253 at $5.40 |
| Azure (160x GB200 NVL72) | 10,240 GB200 | 2.36 min | 402.8 | $10,891 at $27.04 | $4,793 at $11.90 |

**Method and caveats (ESTIMATE, L–M)**
- **Method.** Accelerator-hours = count × minutes ÷ 60, multiplied by public list $/accelerator-hour ([39][40]).
- **Precision differs.** MLCommons warns that cross-vendor ratios are not official. 116 of 250 results used 4-bit
  formats, others FP8 or BF16.
- **Scale and tuning differ.** Submitters tuned differently and ran at different scales. A larger cluster usually
  costs more per run.
- **List prices only.** Large buyers negotiate.
- **Reading.** On this one benchmark, Ironwood used ~42% fewer accelerator-hours than Azure GB200. At list price it was
  ~3.8–3.9x cheaper per run. Against NVIDIA's own GB300 it was roughly at parity in accelerator-hours.

**Other MLPerf v6.1 items**
- **Azure Inference v6.1.** Azure's systems are GB200 NVL72 (x72, x288) and GB300 NVL72 (x72) [34]. NVIDIA, citing
  Signal65, says Azure GB300 led cloud submissions on DeepSeek-R1 interactive throughput by >10% (OTHER-CLAIM, M; numbers
  not extracted) [36].
- **Maia** has never appeared in MLPerf.

### 5.2 Artificial Analysis: same model, different host

Data are live 5-day windows to about 2026-12-05 [37][38]. "Cost per success" is an ESTIMATE: cost per task ÷ (1 − error
rate), which assumes failed tasks are billed and retried.

| Model (effort) | Provider | Cost/task | Time/task (min) | First answer token (s) | Error rate | Context | Cost per success (ESTIMATE) |
|---|---|---|---|---|---|---|---|
| GPT-6 Luna (max) | OpenAI | $0.15 | 8.8 | 52.55 | 0.0% | 1M | $0.150 |
| | **Microsoft Azure** | $0.16 | **14.6** | **89.34** | 0.9% | **524k** | $0.161 |
| Claude Opus 5.5 (max) | Anthropic | $10.04 | 25.5 | 321.44 | 0.0% | 1M | $10.04 |
| | Amazon Bedrock | $10.04 | 25.8 | 318.42 | 3.0% | 1M | $10.35 |
| | Google | $11.79 | 25.2 | 319.66 | 0.0% | 1M | $11.79 |
| | **Microsoft Azure** | $11.43 | 25.0 | 327.22 | 1.6% | 1M | $11.62 |
| Claude Sonnet 5.5 (max) | Amazon Bedrock | $8.91 | 32.1 | 231.02 | 3.8% | 1M | $9.26 |
| | Google | $14.47 | 31.4 | 234.26 | 1.3% | 1M | $14.66 |
| | **Microsoft Azure** | $8.91 | 30.8 | 245.81 | **6.2%** | 1M | $9.50 |
| Claude Sonnet 5.5 (low) | Anthropic / Bedrock / Google / **Azure** | $0.51 / $0.48 / $1.03 / $0.48 | 2.5 / 2.4 / 2.5 / 2.4 | 2.56 / 3.58 / 3.13 / 2.65 | 0 / 0 / 0 / 0% | 1M | — |

**Reading (INDEPENDENT, M)**
- **OpenAI on Azure lags OpenAI direct.** For GPT-6 Luna (max), Azure is ~66% slower per task and ~70% slower to first
  token, with half the context.
- **Claude prices.** For Claude, Azure's cost per task sits between Bedrock (cheapest) and Google Vertex (dearest).
  Vertex is the most expensive Claude host on cost per task, as in the re:Invent study.
- **Reliability.** Azure's Sonnet 5.5 (max) error rate (6.2%) is the highest of the hosts measured.
- **Hardware is not disclosed.** No endpoint names the hardware behind it, so these figures measure hosting and
  pricing policy, not silicon.
- **Gaps.** We found no Azure rows for GPT-6.1 Sol or GPT-6.2. No open-weight model has both an Azure and a Vertex row.

### 5.3 InferenceX / SemiAnalysis

- **TPUv7** has been in InferenceX since September 2026 [43].
- **Maia** is not in InferenceX. We found no SemiAnalysis Maia TCO study (gap).
- **AMD.** MI300X/MI355X appear in InferenceX as chips, not as Azure endpoints.

## 6. Accelerator prices: Azure vs Google

### 6.1 Azure list prices

Source: Azure Retail Prices API, queried 2026-12-05. Linux, pay-as-you-go. Reservation per hour = term price ÷ hours [39].

| VM (accelerators) | Region | On-demand $/hr ($/acc-hr) | 1-yr RI ($/acc-hr) | 3-yr RI ($/acc-hr) | Spot ($/VM-hr) | Effective since |
|---|---|---|---|---|---|---|
| ND96isr H100 v5 (8× H100) | eastus / eastus2 / westus3 | 98.32 (**12.29**) | 62.93 (7.87) | 43.16 (**5.40**) | 18.17 | 2023-12 |
| ND96isr H100 v5 | swedencentral | 127.82 (15.98) | 81.80 (10.23) | 56.11 (7.01) | 23.62 | 2023-12 |
| ND96isr H100 v5 | japaneast | 142.56 (17.82) | 91.24 (11.41) | 62.59 (7.82) | 26.35 | 2023-12 |
| ND96isr H200 v5 (8× H200) | eastus2 / westus3 | 84.80 (**10.60**) | 46.52 (5.82) | 42.22 (**5.28**) | none (spot = on-demand) | 2025-04; RIs re-priced 2026-08-01 |
| ND128isr GB200 v6 (4× GB200) | eastus / eastus2 / westus3 | 108.16 (**27.04**) | 69.22 (17.31) | 47.59 (**11.90**) | none | 2025-04/05 |
| ND128isr GB200 v6 | centralus | 133.04 (33.26) | 85.14 (21.29) | 58.54 (14.63) | none | 2025-04 |
| ND96isr MI300X v5 (8× MI300X) | eastus2 / westus3 | 48.00 (**6.00**) | 30.72 (3.84) | 21.07 (**2.63**) | 8.87 | 2025-10 |
| ND96amsr A100 v4 (8× A100 80GB) | eastus / eastus2 | 32.77 (4.10) | 20.97 (2.62) | 14.42 (1.80) | 8.44 | 2021-12 |
| ND GB300 v6, MI355X / MI455X, Vera Rubin, Maia | — | **not published** | — | — | — | — |

GB200 v6 has public price meters in 19 regions, including Korea Central/South, Indonesia Central, South India, UAE Central and Brazil South. A price meter does not prove that capacity is available.

The H100 v5 1-yr/3-yr per-hour figures for Sweden and Japan are derived from the API's total-term prices. Japan East:
799,271 ÷ 8,760 = 91.24 and 1,644,749 ÷ 26,280 = 62.59 (ESTIMATE, H on arithmetic).

### 6.2 Same accelerator class, Azure vs Google (us-east / us-central)

Google rates are from the re:Invent `pricing.json` (PR-1419…1441) and `silicon-infra.md` §2.4 [40].

| Class | Azure on-demand | Google on-demand | Azure 1-yr | Google 1-yr CUD | Azure 3-yr | Google 3-yr CUD | Google DWS Flex |
|---|---|---|---|---|---|---|---|
| H100 (per GPU) | 12.29 | 11.06 (A3 High) / 11.68 (A3 Mega) | 7.87 | 8.03 (A3 Mega) | 5.40 | 5.08 (A3 Mega) | 5.04 |
| H200 (per GPU) | 10.60 | 10.60 (A3 Ultra) | **5.82** | 7.31 | 5.28 | **4.65** | 5.30 |
| B200 / GB200 (per GPU) | 27.04 (GB200) | not sold on-demand (A4 B200) | 17.31 | 11.12 (A4) | 11.90 | 7.09 (A4) | 8.06 |
| GB200 / GB300 NVL72 | GB200 public; GB300 not | A4X / A4X Max not public | | | | | |
| Custom silicon | Maia: no price | Ironwood 12.00 | — | 8.40 | — | **5.40** | 6.00 |
| AMD | MI300X 6.00 | none | 3.84 | — | **2.63** | — | — |

### 6.3 Price per unit of peak capability (ESTIMATE, M)

Method: list $/accelerator-hour ÷ vendor peak dense FP8 PFLOPS, or ÷ HBM TB/s. Peak figures are approximate public
specs: H100/H200 1.98 PF and 3.35/4.8 TB/s; GB200 ~5 PF per GPU and ~8 TB/s; MI300X 2.61 PF and 5.3 TB/s; Ironwood 4.61
PF and 7.38 TB/s. The estimate ignores MFU, software maturity and FP4.

| Offer | $/acc-hr | $ per FP8 PF-hr | $ per HBM TB/s-hr |
|---|---|---|---|
| Azure MI300X 3-yr RI | 2.63 | **~1.01** | ~0.50 |
| Google Ironwood 3-yr CUD | 5.40 | **~1.17** | ~0.73 |
| Google A3 Ultra H200 3-yr CUD | 4.65 | ~2.35 | ~0.97 |
| Azure GB200 3-yr RI | 11.90 | ~2.38 | ~1.49 |
| Azure H200 3-yr RI | 5.28 | ~2.67 | ~1.10 |
| Azure H100 3-yr RI | 5.40 | ~2.73 | ~1.61 |
| Google Ironwood on-demand | 12.00 | ~2.60 | ~1.63 |
| Azure GB200 on-demand | 27.04 | ~5.41 | ~3.38 |

**Reading**
- **Paper price leaders.** Among public hyperscaler list prices, the cheapest peak FP8 FLOPs and HBM bandwidth are
  Azure's MI300X on 3-year reservation and Google's Ironwood on 3-year CUD.
- **MI300X caveats.** Its delivered tokens per dollar have lagged NVIDIA in independent tests, and it is a 2023-generation
  part.
- **GB200 is expensive at list.** Azure's GB200 list price is high relative to Google's committed A4 B200. Microsoft's
  GB200/GB300 economics for OpenAI and its own services are set by private contracts, not list prices.
- **Maia cannot be compared.** It has no price.

## 7. Synthesis: demonstrated vs theoretical

| Dimension | Microsoft | Google | Evidence quality |
|---|---|---|---|
| **Cost per successful task** | Demonstrated: none on own silicon. Third-party models on Azure are near-parity to slightly dearer, with more errors and slower GPT-6 Luna [37][38]. Theoretical: Maia 200 "30% perf/$", "1.7x tokens/W" | Demonstrated: none public per task. Claimed: Gemini serving unit cost −78% (2025) [47]. Vertex is the dearest Claude host per task [37] | **Insufficient** for both |
| **Training efficiency** | Demonstrated at scale on NVIDIA: 10,240-GB200 MLPerf run; MAI-Base-2 on 16k GB200 at 21% MFU / 89% goodput (self-reported) [25][33] | Demonstrated: Gemini on TPU [44]; Ironwood 8,192-chip MLPerf with ~42% fewer accelerator-hours than Azure GB200 on DeepSeek-V3 [33] | **Moderate** (one benchmark, mixed precision) |
| **Inference throughput / latency** | Demonstrated only for GPU hosting; Azure GB300 MLPerf Inference claims (via NVIDIA) [36]. Maia unmeasured | TPUv7 in InferenceX: cheapest FP8 on several MoE models, but FP4 GB300 wins at most speeds; prefill/TTFT lag [43] | **Weak** for Microsoft silicon, **moderate** for TPU |
| **Developer accessibility** | GPUs: broad, public prices, GB200 price meters in 19 regions. Maia: no SKU, SDK preview by sign-up [1][39] | TPU rentable with public prices and CUDs; JAX native; TorchTPU; vLLM TPU; but Ironwood zones are US-only plus London [40][41] | **Moderate**. Microsoft leads on GPU breadth; Google leads on rentable custom silicon |
| **Model portability** | High for customers (CUDA/ROCm). MAI models ship on third-party GPU clouds (Fireworks, Baseten, OpenRouter) [27] | Customer workloads need the JAX/TorchTPU/vLLM-TPU path; gap narrowing | Moderate |
| **Capacity scalability** | Demonstrated: largest public GPU training run in the Training v6.1 round (tied); $329B of leases not yet started; ~$170B CY2026 capex. Constraint: demand > supply; neocloud slippage and pullback [17][30][48] | Demonstrated: SEC-filed multi-GW TPU contracts; TPUs placed in third-party DCs. Constraint: "supply constrained"; TPU 8 GA unconfirmed [42][45][46] | Moderate (filings plus press) |
| **Next-gen silicon** | Maia 300 (2027): 18 TB/s HBM4, 96-chip racks, "40% tokens/MW vs GPUs", all MSFT-CLAIM [3] | TPU 8t/8i (announced; GA unconfirmed), 8i Max, 8tx (undated) [42][52] | **Theoretical on both sides** |

**Neutral reading for Google leadership**
- **Google's lead in first-party silicon is now independently visible.** It is rentable, priced, in MLPerf and
  InferenceX, and contracted to outside labs at GW scale. Microsoft's first-party silicon remains internal,
  unbenchmarked and priced only implicitly.
- **Microsoft competes on breadth of NVIDIA and AMD supply instead.** It has public GB200 pricing, GB200 price meters in 19
  regions and multi-10k-GPU clusters, plus a stated strategy of a "fungible" fleet. Maia is to become its primary
  inference system only from 2027.
- **The 2027 contest is theoretical on both sides.** Maia 300 has an HBM-bandwidth lead on paper over TPU 8i. TPU 8i
  Max could erase it.
- **Google's specific exposures:**
  - TPU 8 GA slippage.
  - US-centric Ironwood zones.
  - The fact that, on Artificial Analysis, Vertex is the most expensive place to run Claude per task.
- **Microsoft's specific exposures:**
  - No independent Maia evidence.
  - Third-party capacity slippage.
  - Slower and less reliable hosting of OpenAI models than OpenAI's own API on Artificial Analysis.

## Gaps

See `gaps` in the JSON. The most material:
- No independent Maia 200 measurement of any kind, and no Maia price or SKU.
- No confirmation that Foundry or GitHub Copilot run on Maia by end-2026.
- ND GB300 v6 and Vera Rubin prices are unpublished.
- Fairwater GPU counts and MW per site are not disclosed.
- No Ironwood results in MLPerf Inference v6.1.
- Gemini training MFU is not public, so only MAI-Base-2's self-reported MFU exists.
- Use of OpenAI hardware IP in Maia is unverified.
- Lambda and CoreWeave contract values with Microsoft are unknown.
- No Azure Artificial Analysis rows for GPT-6.1 Sol or GPT-6.2.
- No SemiAnalysis Maia analysis was found.

## Sources

1. Microsoft (S. Guthrie), "Maia 200: The AI accelerator built for inference", 2026-01-26. https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/
2. heise online / c't (C. Windeck), "Microsoft Azure: AI accelerator Maia 200 aims to surpass Google TPU v7", 2026-01-26. https://heise.de/-11152641
3. Microsoft (S. Guthrie), "Microsoft to expand Azure Maia system to multi-gigawatt deployments", 2026-10-12. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
4. The Register, Maia 300 analysis, 2026-10-13. https://www.theregister.com/a/5302802 (via sibling `inventory-infra.json` F-INF-012; not re-fetched)
5. Microsoft Tech Community (A. Kishan), "Ignite 2026: The next era of AI starts with the infrastructure beneath it", 2026-11-20 (updated 11-30). https://techcommunity.microsoft.com/blog/AzureCompute/ignite-2026-the-next-era-of-enterprise-ai-starts-with-the-infrastructure-beneath/4574943
6. Azure Blog (R. Borkar, A. Kishan), "Azure Cobalt 200 VMs now available…", 2026-11-17. https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/
7. Azure Blog (A. Ulag), "Microsoft Ignite 2026: What's new in Azure, the platform purpose-built for AI", 2026-11-17. https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/
8. Microsoft, "Microsoft Ignite 2026 Book of News", 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/ ; community index of Ignite 2026 items: https://github.com/matthansen0/matts-ignite-2026-list (accessed 2026-12-05)
9. Microsoft Tech Community (G. Waqar, S. Gupta), "From Silicon to Systems: Bending the Cost and Complexity Curves of AI", 2026-08-12. https://techcommunity.microsoft.com/blog/azureinfrastructureblog/from-silicon-to-systems-bending-the-cost-and-complexity-curves-of-ai/4545207
10. DatacenterDynamics (citing The Information), "Microsoft delays production of Maia AI chip to 2026 – report", 2025-06 (reported 2025-06-27/30). https://www.datacenterdynamics.com/en/news/microsoft-delays-production-of-maia-100-ai-chip-to-2026-report/ ; The Decoder https://the-decoder.com/microsofts-ai-chip-braga-is-delayed-gap-to-nvidia-is-growing/ ; Tom's Hardware https://www.tomshardware.com/tech-industry/semiconductors/microsofts-own-ai-chip-delayed-six-months-in-major-setback-in-house-chip-now-reportedly-expected-in-2026-but-wont-hold-a-candle-to-nvidia-blackwell
11. Wccftech, "Microsoft's In-House AI Chip Delayed…" (Braga-R/Clea), 2025-07. https://wccftech.com/microsofts-in-house-ai-chip-delayed-as-firm-worried-about-losing-to-nvidia-in-competitiveness/ (L)
12. Microsoft, "The next chapter of the Microsoft–OpenAI partnership", 2025-10-28. https://blogs.microsoft.com/blog/2025/10/28/the-next-chapter-of-the-microsoft-openai-partnership/
13. Microsoft, "The next phase of the Microsoft-OpenAI partnership", 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
14. Bloomberg, "Microsoft to Use OpenAI's Custom Chip Work to Help In-House Effort", 2025-11-12. https://www.bloomberg.com/news/articles/2025-11-12/microsoft-to-use-openai-s-custom-chip-work-to-help-in-house-effort ; Dwarkesh Podcast, "Satya Nadella — How Microsoft is preparing for AGI", 2025-11-12. https://www.dwarkesh.com/p/satya-nadella-2 ; TechCrunch, 2025-11-13. https://techcrunch.com/2025/11/13/microsofts-plan-to-fix-its-chip-problem-is-partly-to-let-openai-do-the-heavy-lifting
15. Microsoft Source, "Microfluidics: liquid cooling inside AI chips", 2025-09-23. https://news.microsoft.com/source/features/innovation/microfluidics-liquid-cooling-ai-chips/ ; HPCwire, 2025-09-25. https://www.hpcwire.com/2025/09/25/microfluidics-offers-3x-better-cooling-than-cold-plates-microsoft-says/
16. TechCrunch, "New in-house chips round out Microsoft's portfolio" (Azure Boost DPU, Integrated HSM), 2024-11-19 (stale; historical). https://techcrunch.com/2024/11/19/new-in-house-chips-round-out-microsofts-portfolio
17. Microsoft IR, FY27 Q1 earnings call, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
18. Microsoft IR, FY26 Q4 earnings call, 2026-07-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4
19. Microsoft IR, FY26 Q2 earnings call, 2026-01-28. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2
20. Microsoft IR, FY26 Q1 earnings call, 2025-10-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q1 (quote via sibling `msft-strategy.md`)
21. Microsoft IR, FY25 Q4 earnings call, 2025-07-30. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q4 (quote via sibling `msft-strategy.md`)
22. Microsoft (S. Guthrie), "Infinite scale: The architecture behind the Azure AI superfactory", 2025-11-12. https://blogs.microsoft.com/blog/2025/11/12/infinite-scale-the-architecture-behind-the-azure-ai-superfactory/
23. Microsoft, "Inside the world's most powerful AI datacenter", 2025-09-18. https://blogs.microsoft.com/blog/2025/09/18/inside-the-worlds-most-powerful-ai-datacenter/
24. Azure Blog, "Microsoft Azure delivers the first large scale cluster with NVIDIA GB300 NVL72 for OpenAI workloads", 2025-10-09. https://azure.microsoft.com/en-us/blog/microsoft-azure-delivers-the-first-large-scale-cluster-with-nvidia-gb300-nvl72-for-openai-workloads/
25. Microsoft AI, "Frontier Pre-training at Microsoft AI" (MAI-Base-2), 2026-10-15. https://microsoft.ai/news/frontier-pre-training-at-microsoft-ai/ ; Le Monde Informatique, 2026-10-19. https://www.lemondeinformatique.fr/donnees-ia/2026-10-19-microsoft-muscle-ses-modeles-ia-avec-mai-base-2
26. Dataconomy, "Microsoft trained MAI-1 on 15,000 Nvidia H100 GPUs", 2025-08-29. https://dataconomy.com/2025/08/29/microsoft-trained-mai-1-on-15000-nvidia-h100-gpus/ ; The Verge, 2025-08-28. https://www.theverge.com/news/767809/microsoft-in-house-ai-models-launch-openai
27. Microsoft AI (M. Suleyman), "Building a hillclimbing machine: launching seven new MAI models", 2026-06-02. https://microsoft.ai/news/building-a-hillclimbing-machine-launching-seven-new-mai-models/ (via sibling `msft-strategy.md` [20])
28. Bloomberg, "Microsoft Bets $33 Billion on Neoclouds like Nebius to Ease AI Crunch", 2025-10-02. https://www.bloomberg.com/news/articles/2025-10-02/microsoft-neocloud-deals-a-strategy-for-ai-supply-crunch ; DCD, Nebius 100,000 GB300. https://www.datacenterdynamics.com/en/news/microsoft-to-get-100000-nvidia-gb300s-under-nebius-deal-has-signed-more-than-33bn-in-capacity-agreements-with-neoclouds/
29. Bloomberg Law, "Microsoft Neocloud Deals Cross $60 Billion in AI Spending Frenzy", 2025-11. https://news.bloomberglaw.com/artificial-intelligence/microsoft-neocloud-deals-cross-60-billion-in-ai-spending-frenzy
30. AI News Weekly (summarising Bloomberg, "Microsoft Steps Away From Risky Neocloud Deals With IREN, Nebius and Nscale…"), 2026-11-05. https://aiweekly.co/alerts/microsoft-pulls-back-from-neocloud-bets-with-nscale-nebius-iren
31. MLQ.ai, "Microsoft is renting less AI capacity, and the neoclouds that built on its contracts are exposed", 2026-11-07. https://mlq.ai/news/microsoft-is-renting-less-ai-capacity-and-the-neoclouds-that-built-on-its-contracts-are-exposed/
32. Fortune, "Microsoft cancels leases for AI data centers, analyst says", 2025-02-24. https://fortune.com/2025/02/24/microsoft-cancels-leases-for-ai-data-centers-analyst-says/ ; Bloomberg, 2025-03-26. https://www.bloomberg.com/news/articles/2025-03-26/microsoft-abandons-more-data-center-projects-td-cowen-says (historical)
33. MLCommons, "MLPerf Training v6.1: Bigger Clusters, Broader Hardware", 2026-11-17 (results published 2026-11-16). https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
34. MLCommons GitHub result repositories (accessed 2026-12-05): https://github.com/mlcommons/training_results_v6.1/tree/main/Google/systems , https://github.com/mlcommons/training_results_v6.1/tree/main/Azure/systems , https://github.com/mlcommons/inference_results_v6.1/tree/main/closed/Azure/systems , https://github.com/mlcommons/inference_results_v6.1/tree/main/closed/Google/systems
35. Google (blog.google), MLPerf Training v6.1 results for Ironwood, 2026-11-16. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus/ (read via LavX summary, https://news.lavx.hu/article/google-cloud-reports-mlperf-v6-1-training-results-for-ironwood-tpus-and-grace-blackwell-gpus; M)
36. NVIDIA blog, Azure and MLPerf v6.1 / Vera Rubin on Azure, 2026-11-19. https://blogs.nvidia.com/?p=100047 (via sibling `inventory-infra.json` F-INF-015)
37. Artificial Analysis, "Claude Opus 5.5 – providers". https://artificialanalysis.ai/models/claude-opus-5-5/providers (accessed 2026-12-05)
38. Artificial Analysis, "API providers leaderboard". https://artificialanalysis.ai/leaderboards/providers (accessed 2026-12-05)
39. Microsoft, Azure Retail Prices API (queried 2026-12-05), e.g. https://prices.azure.com/api/retail/prices?$filter=serviceName%20eq%20'Virtual%20Machines'%20and%20armSkuName%20eq%20'Standard_ND96isr_H100_v5' ; human-readable: https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/
40. Google Cloud pricing, reused from the re:Invent study `pricing.json` (PR-1419–PR-1441) and `silicon-infra.md` §2.3–2.4: https://cloud.google.com/tpu/pricing ; https://cloud.google.com/products/compute/pricing/accelerator-optimized (accessed 2026-12-05). TorchTPU / PyTorch-XLA deprecation: https://docs.cloud.google.com/tpu/docs/run-calculation-pytorch
41. Google Cloud docs, "TPU7x (Ironwood)". https://docs.cloud.google.com/tpu/docs/tpu7x ; "TPU regions and zones". https://docs.cloud.google.com/tpu/docs/regions-zones (accessed 2026-12-05, via re:Invent study)
42. Google (A. Vahdat), "Our eighth generation TPUs: two chips for the agentic era", 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
43. SemiAnalysis, "The Iron(wood) Throne: Google's TPU Stakes Its Claim on Inference", 2026-11-05 (public portion). https://newsletter.semianalysis.com/p/tpu-strikes-the-king ; InferenceX https://inferencex.semianalysis.com/
44. Google DeepMind, "Gemini 4 Argon model card", 2026-10-13. https://deepmind.google/models/model-cards/gemini-4-argon/
45. Anthropic, "Expanding our use of Google Cloud TPUs and services", 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services ; Broadcom Form 8-K, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
46. Alphabet Q3 2026 Ex. 99.1, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm ; The Motley Fool, Alphabet Q3 2026 call transcript, 2026-10-29. https://www.fool.com/earnings/call-transcripts/2026/10/29/alphabet-googl-q3-2026-earnings-call-transcript/
47. Alphabet, "Q4 2025 earnings: CEO remarks", 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/ (via re:Invent `ledger-google.md`)
48. Microsoft 2026 Annual Report (FY26 10-K financials), 2026-10. https://www.microsoft.com/investor/reports/ar26/index.html (via sibling `msft-strategy.md` [34])
49. (reserved)
50. (reserved)
51. (reserved)
52. TrendForce, "Google Marks First 4-TPU Year with 8tx and 8i Max", 2026-11-10. https://www.trendforce.com/news/2026/11/10/news-google-marks-first-ever-4-tpu-year-with-8tx-and-8i-max-as-8i-max-doubles-hbm-bandwidth-to-tackle-memory-wall/
53. Sibling records in `src/lib/ignite-2026/research/inventory-infra.json`: IG-INF-004 (Vera Rubin preview; https://blogs.nvidia.com/?p=100047 , 2026-11-19), IG-INF-007 (ND MI455X v7; https://blogs.microsoft.com/blog/2026/07/20/microsoft-expands-azure-ai-and-hpc-infrastructure-with-amd/ , 2026-07-20), F-INF-034 (Fairwater history; https://news.microsoft.com/source/features/ai/from-wisconsin-to-atlanta-microsoft-connects-datacenters-to-build-its-first-ai-superfactory/ , 2025-11-12). Nadella "fungible fleet" quotes via `msft-strategy.md` [24].
