# GCR (Hong Kong, Taiwan, China-founded going-global): legal/product verification, market brief, sizing

As of 2026-12-04. Agent id: `gcr`. This is research, not legal advice. Items marked **[COUNSEL]** need confirmation from counsel before the model or the strategy relies on them.

Labels: **FACT** (has a source), **ESTIMATE** (method shown), **HYPOTHESIS**, **ASSUMPTION**. Confidence: H, M or L.

---

## Part 1: Legal, policy and product verification

### Verdict (summary)

| Who / what | Gemini API & AI Studio (a) | Gemini on Agent Platform (Vertex) (a) | Claude on Vertex (b) | TPU/GPU (c) | AI infra (d) |
|---|---|---|---|---|---|
| **Taiwan** companies | Yes (FACT, H) [1] | Yes (FACT, H) [4][6] | Yes (FACT, H) [8] | Yes (no licence needed for a TW end user who is not PRC-controlled) (FACT, M) [13] | Yes |
| **Hong Kong** companies / users | **No**: HK is not on the list (FACT, H) [1] | **Yes, probably**: no published restriction by customer location (ESTIMATE, M) [1][4][6][7] | **No** (FACT, H) [6][8] | Licence needed above 12M aggregate TPP from non-US data centres (FACT on the rule text, H; how it applies, M) [13][19] **[COUNSEL]** | Yes |
| **Macau** | No (FACT, H) [1] | Probably yes, as for HK (ESTIMATE, L) | No (FACT, H) [8] | Licence needed above 12M TPP (FACT, H) [13] | Yes |
| **PRC-parented companies operating abroad** (SG/US entities with mainland HQ or control) | Depends on where the entity is (SG/US are listed) [1] | No published Google prohibition. Google reportedly serves Singapore subsidiaries of Alibaba, Baidu and Tencent (FACT that it was reported, L–M) [56] | **No**: majority-owned or controlled by persons in unsupported regions (FACT, H) [8][9] | Licence needed above 12M TPP when the ultimate parent is HQ'd in China or Macau (FACT, H) [13] | Yes |
| **Entity List parties** (e.g. Zhipu, BAAI) | No sales of items subject to the EAR without a licence (FACT, H) [20][21] **[COUNSEL]** on services | as left | as left | as left | as left |

The overall verdict, in three parts:
- Taiwan is unconstrained.
- In Hong Kong, Google can sell Gemini only through Agent Platform (Vertex), and cannot sell Claude.
- For PRC-controlled firms abroad, Google can sell Gemini and infrastructure but not Claude, and large accelerator footprints now need a BIS licence.

### 1. Gemini API / AI Studio availability
- FACT (H): the official list includes **Taiwan** and does **not** include **Hong Kong**, **Macau** or mainland China. The page tells users outside the listed regions to "try the Gemini API in Gemini Enterprise Agent Platform" [1].
- FACT (H): the *consumer* Gemini web app does list Hong Kong and Macau (and "Mainland China (Workspace only)") [2]. Google opened the app to Hong Kong on 2026-03-16 [3]. This change does not extend to the API.

### 2. Gemini on Agent Platform (formerly Vertex AI) and Model Garden
- FACT (H): Vertex AI became **Gemini Enterprise Agent Platform** on 2026-04-22 [5].
- FACT (H), from Google's own locations table [4]:
  - **asia-east2 (Hong Kong)** and **asia-east1 (Taiwan)** serve only embedding models.
  - **No Gemini generative model, Veo, Claude or MaaS model is served in-region** in either location.
  - Tokyo serves Gemini 3.8 Flash, 3.5 Flash and 2.5 Pro, plus Claude Haiku, Sonnet and Opus 5.5. Singapore serves Gemini 4 Argon and 3.5 Flash.
  - Current models, including DeepSeek V4.1 Flash and GLM 5.2 MaaS, are on the **global** endpoint. Google warns that the global endpoint gives no control over the processing region [4].
- FACT (H): the Service Specific Terms (last modified 2026-11-24) contain **no restriction by customer location for Gemini** and no mention of China, Hong Kong or Taiwan. They do **require Claude to be used in line with Anthropic's Supported Regions Policy** and OpenAI-model use to follow OpenAI's supported-countries list [6].
- ESTIMATE (M): `vertex_gemini_available_hk = 1`. Method: there is a Google Cloud HK region; nothing in the terms excludes HK customers; and Google's own Gemini API page redirects users in unlisted regions to Agent Platform [1][4][6]. A secondary source says the same [60]. **Implication:** HK and TW regulated customers (banks, insurers) cannot keep Gemini ML processing in-region. **[Google product/legal to confirm HK eligibility in writing.]**

### 3. Google Cloud general restrictions and PRC-owned entities
- FACT (H): the Google Cloud Terms of Service (2026-11-18) contain no public country list. They prohibit use that breaches "Export Control Laws" (EAR, OFAC, ITAR) and allow Google to terminate for such breaches. Cryptocurrency mining needs Google's prior written approval [7].
- FACT: **we found no public Google or Google Cloud policy that restricts sales to PRC-owned or PRC-controlled entities outside the mainland.** We do not infer one.
- FACT (reported, L–M): the FT, via Invezz, reported that Google and OpenAI confirmed supplying AI services *legally* to Singapore subsidiaries of Alibaba, Baidu and Tencent [56]. Google's internal KYC or "know-your-customer-control" policy is not public (gap).

### 4. US export controls and related rules (as of 2026-12-04)
- **AI Diffusion rule:** published 2025-01-15 [18]. BIS announced the rescission in May 2025, and it was **formally rescinded by the IFR of 2026-11-19** [13]. The same IFR **removed the model-weights control (ECCN 4E091)** and the related foreign direct product rule [13]. FACT (H).
- **Remote-access rule, new §744.24 (IFR, effective 2026-11-19; comments close 2027-01-19)** [13]. FACT (H) unless noted:
  - **What it requires.** A licence is needed to export, reexport or transfer advanced AI chips (3A090, 4A090 and .z items) to a data centre *anywhere* that gives access to **more than 12,000,000 "aggregate TPP"** to companies HQ'd in China (D:5) or Macau, or whose ultimate parent is HQ'd there. The threshold applies to one data centre or to "linked data centres".
  - **Indirect provision is covered.** The rule also covers compute provided to non-D:5 customers who train or provide models *for* a D:5 company.
  - **Diligence.** Data centres must run KYC on "direct or indirect ownership or control". BIS says the aim is that companies "cannot circumvent new controls through corporate restructurings or spinoffs".
  - **Existing providers.** Anyone already providing such compute must get a licence within 90 days (about 2027-02-17).
  - **Narrow exemption.** Commercial recommender systems are exempt, but the exemption **excludes generative AI**.
  - **Clarification of §744.23(a)(3).** "For an entity" includes a D:5-HQ'd firm that is the "exclusive or primary (>50% of compute) remote end user" of a data centre.
  - **New destination licences.** A licence is now needed for advanced chips going to **Indonesia, Malaysia, Singapore, Thailand and Brazil**. US-HQ'd consignees, Google included, are exempt if they meet the reporting rules.
  - **Hong Kong is inside China for EAR purposes.** HK has not been a separate EAR destination since 2020 [19].
  - ESTIMATE (M): 12M TPP is about 760 H100-equivalents (assuming about 15.8k TPP per H100) or about 330 B200-class chips (assuming about 36k TPP each).
  - **[COUNSEL]**:
    - (i) whether per-token Gemini or MaaS API usage counts as "access to" compute, as opposed to dedicated TPU/GPU capacity;
    - (ii) whether data centres inside the US are outside the scope;
    - (iii) how the "ultimate parent HQ" test treats Cayman, Singapore or US holdcos whose operating control is in the PRC.
  - The strategy must **not** route PRC-HQ'd customers to particular regions to avoid this rule.
- **Affiliates Rule (50%)** [14][15][16]. FACT (H):
  - IFR published 2025-09-30.
  - Suspended for one year from 2025-11-10.
  - On 2026-11-09 the **suspension was extended through 2027-01-10**.
  - If it takes effect, subsidiaries ≥50% owned by Entity-Listed parties become restricted as well. Customer screening must look through ownership.
- **Chips to China:** H200-class chips moved to **case-by-case review for China and Macau** on 2026-01-15 [17]. FACT (H). This eases direct chip sales but leaves remote access unchanged.
- **IaaS KYC rule (EO 13984; proposed in January 2024):** a Federal Register search found **no final rule as of 2026-12-04**. FACT/ESTIMATE (M).
- **Entity List:**
  - **Zhipu** (and affiliates) was added 2025-01-16 [20] and **BAAI** 2025-03-28 [21]. FACT (H), stale but in force.
  - Google's Model Garden hosts **GLM 5.2** (Zhipu's open-weight model) as MaaS [4]. **[COUNSEL]**: is there any commercial flow (e.g. a revenue share) with an Entity-Listed party?
- **Outbound investment (31 CFR 850)** [22][24]. FACT (H):
  - Effective 2025-01-02. China, **including HK and Macau**, is the country of concern.
  - AI is **prohibited** for systems trained with >10^25 operations or for military or mass-surveillance end uses.
  - AI is **notifiable** above 10^23 operations.
- **COINS Act** [22][23]. FACT (H):
  - Enacted in the **FY2026 NDAA on 2025-12-18**.
  - Treasury issued an NPRM on **2026-10-22**, adding biotechnology. Comments are due 2026-12-07 and final regulations are due by about March 2027.
- **DOJ bulk-data rule (EO 14117)**, effective April 2025 [25] (stale), covers China, HK and Macau. **[COUNSEL]** only for US-person data flows involving PRC-controlled customers.

**What these rules mean:**
- (i) **HK and TW companies:** cloud and AI sales to TW are unaffected. HK-HQ'd companies count as D:5, so the remote-access licence applies to large accelerator footprints.
- (ii) **PRC-parented companies abroad:** the same licence trigger applies (ultimate parent in China). Claude is excluded by contract. Gemini and infrastructure are not prohibited by any rule we found.
- (iii) **Investment:** Google, GV, CapitalG and US VCs are US persons. Equity in HK or PRC AI startups needs OISP and COINS screening. Treasury reportedly examined Manus's US$75M round in May 2025 (secondary report, M) [46]. Cloud credits and commercial contracts are not "covered transactions" under the current rule **[COUNSEL, especially for credits-for-equity programmes]**.

### 5. Competitor and model-provider policies
- **Anthropic.** FACT (H):
  - The 2025-09-04 update barred entities more than 50% owned by companies HQ'd in unsupported regions [9].
  - The current policy (effective **2026-11-12**) covers persons physically located in unsupported regions, entities incorporated or HQ'd there, and entities "majority-owned or controlled, directly or indirectly" by such persons. It applies "including… Claude models offered through cloud platforms and authorized resellers" [8].
  - **HK, Macau and China are not supported; Taiwan is.** Google's terms bind Vertex customers to this policy [6]. We did not read Bedrock's terms; Anthropic's policy text covers all cloud channels [8].
- **OpenAI:** HK, Macau and China are not on the supported list; Taiwan is. "Accessing or offering access" from elsewhere may lead to account blocking (FACT, H) [10].
- **Azure OpenAI:** HK is not a deployment region. HK organisations deploy in nearby regions. This comes from a community answer on Microsoft Q&A (FACT that it was stated, L–M) [11].
- **AWS Bedrock:** live in **Taipei** since Sept 2025 [12]. No Bedrock availability in the HK region was found (ESTIMATE, M) [61].
- **Chinese clouds:** see Part 2f. FACT (M): the leading HK alternatives are Chinese models (DeepSeek, Qwen, Kimi, GLM, MiniMax), which work in HK without restriction [60].

### 6. Hong Kong and Taiwan local regulation
- **Taiwan, AI Basic Act:** promulgated **2026-01-14**. It sets principles and NSTC coordination, asks for liability, relief and insurance mechanisms for high-risk AI (Art. 17), and gives a 2-year window to align sector laws (Art. 18). There are no direct penalties (FACT, H) [26].
- **Taiwan, PDPA amendments:** promulgated 2025-11-11. They create an independent PDPC and mandatory breach reporting. The effective date is set by the Executive Yuan (FACT, M) [27].
- **Taiwan, restrictions on PRC AI:**
  - DeepSeek has been banned in government agencies since early 2025 [29] (stale).
  - On 2025-11-16 the NSB flagged DeepSeek, Doubao, Yiyan, Tongyi/Qwen and Yuanbao for security risks [28].
  - A government-wide ban on these models was reported on 2025-11-20 (M).
  - **Implication:** TW startups selling to government or regulated buyers face pressure to avoid PRC models. This favours Gemini and Claude.
- **HK, PCPD:**
  - The AI Model Framework (2024) and the GenAI employee checklist (March 2025) apply.
  - On 2026-05-19 the PCPD finished compliance checks on 60 organisations' AI use [30].
  - This is guidance, not hard law (FACT, M–H).
- **HK, HKMA/SFC/IA/MPFA GenA.I. Sandbox++:**
  - Launched 2026-03-05 [31].
  - The first cohort was announced 2026-08-27: 36 use cases, 30 FIs and 27 tech partners, with an agentic focus [32].
  - This is a channel for Gemini to reach HK FSI (FACT, H).
- **Trust & safety verticals** (for the model's L2 layer; HYPOTHESIS/ASSUMPTION):
  - **AI companions and face/video generation** carry deepfake and NCII risk. They also run into the Google GenAI Prohibited Use Policy and age restrictions, which are part of the Service Specific Terms [6].
  - **Digital assets:** HK has licensed VATP and stablecoin regimes, so licensed firms are legal. They still carry reputational and AML risk.
  - **Gambling-adjacent gaming** (gacha and social casino) is a risk in both markets.
  - **Crypto mining** needs Google's approval [7].
  - The SFC's AI-specific circular was not re-verified (gap).

### Constraint table

| # | Rule | What it restricts | Applies to | Status / date | Source | Model implication |
|---|---|---|---|---|---|---|
| C1 | Gemini API/AI Studio region list | Self-serve Gemini API | HK, Macau, CN (TW allowed) | Current; checked 2026-12-04 | [1] | No self-serve funnel in HK; `gemini_available_hk=0` |
| C2 | Agent Platform locations | In-region generative processing | HK and TW regions (embeddings only) | Updated 2026-12-04 | [4] | Gemini sellable via global/Tokyo/SG endpoints; residency gap for FSI |
| C3 | Google Cloud SST (Anthropic/OpenAI pass-through) | Claude and OpenAI models on Vertex | HK, Macau, CN location; HQ or majority control there | SST 2026-11-24; Anthropic policy 2026-11-12 | [6][8][10] | Component (b) = 0 for HK and PRC-controlled CN-GG |
| C4 | Google Cloud ToS | Export-control breaches; crypto mining | All | 2026-11-18 | [7] | No policy on PRC ownership; screening only |
| C5 | EAR §744.24 remote access | >12M aggregate TPP from non-US data centres to D:5/Macau-HQ'd firms (or ultimate parent) | HK- and PRC-HQ'd, incl. their overseas subsidiaries | Effective 2026-11-19; licence by about 2027-02-17 | [13][19] | Component (c) licence-gated for large HK/PRC customers; MaaS scope **[COUNSEL]** |
| C6 | EAR §744.23(a)(3) as clarified | Chips "for" D:5-HQ'd entities, incl. >50% remote users | HK/PRC-HQ'd | Clarified 2026-11-19 | [13] | Same as C5 |
| C7 | Destination licence, 5 countries | Advanced chips to ID/MY/SG/TH/BR | Non-US-HQ'd data centres | 2026-11-19 | [13] | US clouds keep SG capacity (with reporting); Chinese clouds abroad constrained |
| C8 | Affiliates Rule | ≥50%-owned subsidiaries of listed parties | Any | Suspended to 2027-01-10 | [14][16] | Ownership look-through from 2027-01-11 if not extended |
| C9 | Entity List (Zhipu, BAAI, …) | EAR items to listed parties | Named parties | 2025-01-16 / 2025-03-28 | [20][21] | Exclude; check the GLM MaaS relationship |
| C10 | AI Diffusion / 4E091 | Rescinded | n/a | Rescinded 2026-11-19 | [13][18] | No model-weights constraint |
| C11 | OISP / COINS | US-person investments in CN/HK/Macau AI | Google, GV, US VCs | In force since 2025-01-02; COINS NPRM 2026-10-22 | [22][23][24] | Limits investment-linked go-to-market; no effect on sales |
| C12 | IaaS KYC rule | US IaaS KYC | n/a | Not finalised (found none) | FR search | No constraint yet |
| C13 | TW AI Basic Act / PDPA | Principles; PDPC | TW | 2026-01-14 / 2025-11-11 | [26][27] | Low friction |
| C14 | TW government ban on PRC AI | PRC models in agencies | TW public sector | Since 2025 | [28][29] | Upside for Gemini in TW B2G |
| C15 | HK PCPD / HKMA guidance | Governance expectations | HK | 2024–2026 | [30][31] | Residency and governance asks; sandbox channel |

---

## Part 2: Market brief

**a. Funding**
- **Taiwan:**
  - 601 AI deals worth **US$2.12B** from 2015 to H1 2025, about 11% of all startup funding (FACT, M) [50].
  - In 2024, **75 early-stage AI deals, about US$284M**, with total startup investment of US$3.34B (FACT, M) [50].
- **Hong Kong:**
  - Tracxn counts 257 AI companies, 75 of them funded, with $3.19B raised over their lifetimes and about $220M in 2026 to October (FACT that Tracxn reports this, L) [51].
  - Most AI capital went through IPOs: Insilico (2025-12-30, HK$2.28B) [52], Zhipu (2026-01-08, HK$4.35B) and MiniMax (2026-01-09, HK$4.82B) [43].
- **No clean 8-quarter series exists in free sources (gap).** ESTIMATE (L): about US$70M per quarter on average for each of HK and TW venture AI funding, excluding IPOs.

**b. Top AI startups** (providers listed only where publicly documented. Open-weight preference is ESTIMATE/L unless sourced.)

| Company | Region | Legal HQ / control | Providers documented | Spend evidence | Tag |
|---|---|---|---|---|---|
| MiniMax (Talkie, Hailuo) | CN-GG | Shanghai; HK-listed; **PRC-controlled** | none found | 2025 revenue $79M, **73% overseas** [42]; fell below IPO price 2026-10 [44] | Listed; T&S (companion) |
| Zhipu (Z.ai) | CN-GG | Beijing; **Entity List** [20] | own models; GLM on Vertex MaaS [4] | about 60% of revenue from government/SOEs [43] | Excluded |
| Manus (Butterfly Effect) | CN-GG | Moved to Singapore in 2025; Meta deal (Dec 2025) [45] blocked by China 2026-04-27 [46]; Tencent reported as largest holder and independent from 2026-09-01 [41]; **control uncertain** | none found | ARR $400M (June 2026) [41] | T1 |
| Genspark | CN-GG | Silicon Valley; Chinese founders; not shown to be PRC-controlled | multi-model (unnamed) [41] | ARR $250M by mid-2026; $645M Series B [41] | T1 |
| Plaud | CN-GG | San Francisco (Delaware); APAC HQ Singapore, 2026-09 [47] | none confirmed | ARR >$250M (reported) [48] | T1 (hardware) |
| HeyGen | CN-GG | US; Chinese founders | none confirmed | about $200M ARR [49] | T1; deepfake-adjacent |
| PixVerse (AIsphere) | CN-GG | Beijing; **PRC-controlled** (ESTIMATE, M) | none found | ARR >$40M; $300M Series C (March 2026) [41] | T2; T&S video |
| Meshy | CN-GG | Founders Chinese; HQ not stated | none found | ARR $60M, 85% gross margin [41] | T2 |
| VAST/Tripo | CN-GG | PRC (ESTIMATE); Alibaba-led round [41] | none found | ARR about $12M; >80% of users overseas [41] | T2 |
| Kling (Kuaishou); miHoYo, Lilith, FunPlus; Shein, Temu/PDD, TikTok/ByteDance | CN-GG | Corporates / digital natives | n/a | n/a | **Out of startup book** |
| SenseTime | HK-listed | **Mainland HQ** (noted, not re-verified) | n/a | n/a | Corporate |
| Insilico Medicine | HK | HK-listed 2025-12-30 [52] | none found | n/a | Vertical-health |
| Appier | TW | **Listed in Japan**; Taipei roots | none found | FY2025 revenue ¥43.7B, +28% [53] | Public / digital native |
| iKala | TW | Taipei | **Google Cloud Partner of the Year 2025** [38] | n/a | Partner-ISV |
| Gorilla, Profet AI, Taiwan AI Labs | TW | TW | none found | not verified | T2–T3 |

ESTIMATE (L): **about 60%** of CN-GG AI companies prefer Chinese open-weight models as their primary or secondary model. Method: Chinese models had 50–61% of OpenRouter tokens in 2026 snapshots [54][55]. However, on one gateway open-weight models were about 29% of tokens but under 4% of spend [55]. The dollar-weighted preference is therefore far lower.

**c. VCs**
- **Hong Kong:**
  - **HKIC** manages US$8B and targets AI and fintech [58]. It has a partnership with **BAAI**, which is on the Entity List [21][59]. US persons co-investing alongside it need to screen that link.
  - The HK$3B AI Subsidy Scheme works as a compute-for-R&D subsidy (see d).
  - Horizons, Gobi, the Alibaba Entrepreneurs Fund, the HKSTP Venture Fund and the Cyberport Macro Fund were not profiled from sources in this pass (gap).
- **Taiwan:** AppWorks, Taiwania, the National Development Fund, iSeed and Darwin were not verified in this pass (gap).
- **CN-GG:**
  - BlueRun led Genspark's seed round; Alibaba led VAST's round; Tencent is Manus's largest holder [41].
  - **Implication:** going-global rounds led by Chinese corporates move companies into the "PRC-controlled" bucket. US co-investors face OISP/COINS review [22][23].

**d. Government programmes**
- **Hong Kong:**
  - The Cyberport AI Supercomputing Centre has been live since December 2024, delivers **3,000 PFLOPS** and runs at about 80% average utilisation (FACT, M) [33].
  - The **HK$3B AI Subsidy Scheme** has approved about 30 R&D projects (FACT, M) [34].
  - Because Hong Kong subsidises local compute, this displaces some HK cloud-accelerator demand (HYPOTHESIS).
- **Taiwan:**
  - The NCHC sovereign-AI cloud centre opened on 2025-12-12 [40].
  - **More than NT$40B (US$1.26B) is planned for 2027** across ten major AI projects [39].
  - TAIDE and the Foxconn/NVIDIA status were not refreshed (gap).

**e. Regulation:** see Part 1 (C1–C15).

**f. Competitive dynamics**
- FACT (M): Alibaba Cloud's AI cloud revenue grew about 45% year on year (August 2026 report), and it runs 29 regions [57].
- **Why US clouds have the advantage for compute** (HYPOTHESIS, M):
  - Chinese clouds are D:5-HQ'd, so they already need licences for advanced US chips anywhere [13]. Their overseas GPU capacity is therefore limited.
  - That should push compute-heavy PRC-HQ'd going-global firms towards US clouds. §744.24 now gates large footprints there too.
  - Non-PRC-controlled going-global firms (Genspark, HeyGen, Plaud) can buy freely and are the contestable core.
- AWS has Bedrock in Taipei [12]. Azure serves HK from nearby regions [11]. Hong Kong developers fall back on Chinese models [60].

**g. Talent:**
- Google's Taipei AI-infrastructure hardware hub has hundreds of staff (opened 2025-11-20), and Google added 60% more Taiwan office space in September 2026 (FACT, H/M) [35][36].
- HKIC and BAAI run an AI-talent hub [59].
- Quantitative talent data is a gap.

**h. Cross-border**
- Holdcos are in Singapore and the US: Manus moved to Singapore [45], Plaud is in SF with an SG APAC HQ [47], and Genspark is in Silicon Valley [41].
- **Where a company is incorporated or bills from does not settle eligibility.** Anthropic's test covers HQ *and* majority ownership or control [8]. BIS's test covers HQ *or ultimate parent* and expects KYC on control [13].
- The model should tag each account by *control*, not by billing entity.

**i. Google's position**
- **Regions:** Taiwan (asia-east1, Changhua, since 2013) and Hong Kong (asia-east2) exist, but **neither serves Gemini in-region** [4][35].
- **Taiwan customers and partners:** momo, Trend Micro (on Agent Platform, 35% lower latency) and Wavenet are named customers. Startups get up to **$350K in credits**, and Google aims to bring 100+ startups onto Agent Platform [37]. iKala is a partner [38].
- **Hong Kong:** the Gemini app has been open since March 2026 [3], but there is no API or AI Studio [1].

---

## Sizing by constraint layer

**Method (ESTIMATE, L):**
- **What is counted:** annual AI-consumption spend across *all* providers, at the 2026 run rate, covering components (a)–(d).
- **Tiers:** T1 above $10M per year (top-5 CN-GG average about $50M, the rest about $15M); T2 $1–10M (about $3M); T3 $0.1–1M (about $0.3M); T4 below $0.1M (about $0.03M).
- **Counts and spend are triangulated from:**
  - named ARR [41][42][48][49] multiplied by an assumed 10–35% of revenue spent on inference/compute (Meshy's 85% gross margin sets the low end [41]);
  - Tracxn's HK count [51];
  - Findit's TW deal counts [50].
- **Layer haircuts:**
  - L0 removes licence-gated accelerator spend: PRC-HQ'd T1 spend × 30% accelerator share.
  - L1 removes PRC-controlled spend at 45% for CN-GG, 40% for HK and 3% for TW.
  - L2 removes T&S verticals at 20%, 20% and 7% respectively.
  - L3 removes HK.

| Region | Companies T1/T2/T3/T4 | Raw pool $M | L0 legal | L1 excl. PRC-controlled | L2 excl. T&S | L3 excl. HK |
|---|---|---|---|---|---|---|
| HK | 1 / 5 / 30 / 200 | 55 (12–155) | 48 | 29 | 23 | 0 |
| TW | 1 / 6 / 35 / 250 | 61 (12–170) | 61 | 59 | 55 | 55 |
| CN-GG | 12 / 35 / 110 / 450 | 506 (250–1,000) | 463 | 278 | 222 | 222 |
| **Total** | **14 / 46 / 175 / 900** | **622** | **~570 (250–1,200)** | **~365 (150–800)** | **~300 (120–650)** | **~275 (110–600)** |

- **Claude (component b)** is sellable only within TW and non-PRC-controlled CN-GG, which is about $280M of the L2 pool.
- **L3 note:** Gemini on Vertex appears available in HK. The strict L3 haircut is therefore the downside case. The realistic HK loss is the AI Studio self-serve share, which is unquantified.
- **FY2029 illustration** (ASSUMPTION, L): the pool grows 3–5× and Google takes a 20–35% share. That gives **$180–525M at L2** or **$340M–1.0B at L0**. On these numbers, GCR alone cannot deliver most of the $2B target. Over half of GCR's upside sits with PRC-controlled firms, where Claude is excluded and large compute needs a licence.

---

## Sources
1. Google AI for Developers, "Available regions for Google AI Studio and Gemini API", https://ai.google.dev/gemini-api/docs/available-regions (accessed 2026-12-04)
2. Google, "Where you can use the Gemini web app", https://support.google.com/gemini/answer/13575153 (accessed 2026-12-04)
3. Caixin Global, "Google to open Gemini to all users in Hong Kong", https://www.caixinglobal.com/2026-03-17/google-to-open-gemini-to-all-users-in-hong-kong-102423987.html (2026-03-17)
4. Google Cloud, Agent Platform "Deployments and endpoints" (locations), https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations (updated 2026-12-04)
5. Google Cloud Blog, "Introducing Gemini Enterprise Agent Platform", https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform (2026-04-22)
6. Google Cloud Service Specific Terms, https://cloud.google.com/terms/service-terms (modified 2026-11-24)
7. Google Cloud Terms of Service, https://cloud.google.com/terms (modified 2026-11-18)
8. Anthropic, Supported Regions Policy, https://www.anthropic.com/legal/supported-regions (effective 2026-11-12)
9. Anthropic, "Updating restrictions of sales to unsupported regions", https://www.anthropic.com/news/updating-restrictions-of-sales-to-unsupported-regions (2025-09-04)
10. OpenAI Help, "ChatGPT and OpenAI API supported countries and territories", https://help.openai.com/en/articles/7947663-chatgpt-and-openai-api-supported-countries-and-territories (updated ~2026-12-01)
11. Microsoft Q&A, "Providing solution in Hong Kong using OpenAI foundation model", https://learn.microsoft.com/en-gb/answers/questions/5813396/providing-solution-in-hong-kong-using-openai-found (2026-03-09; community answer)
12. AWS, "Amazon Bedrock now available in the Asia Pacific (Thailand, Malaysia, and Taipei) Regions", https://aws.amazon.com/about-aws/whats-new/2025/09/amazon-bedrock-thailand-malaysia-taipei-regions/ (2025-09)
13. BIS, "Addressing Remote Access to Advanced Semiconductors" (IFR), 91 FR 74970, https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors ; text https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm (2026-11-19)
14. BIS, "Expansion of End-User Controls To Cover Affiliates of Certain Listed Entities", https://www.federalregister.gov/documents/2025/09/30/2025-19001/expansion-of-end-user-controls-to-cover-affiliates-of-certain-listed-entities (2025-09-30)
15. BIS, "One Year Suspension of Expansion of End-User Controls…", https://www.federalregister.gov/documents/2025/11/12/2025-19846/one-year-suspension-of-expansion-of-end-user-controls-for-affiliates-of-certain-listed-entities (2025-11-12)
16. BIS, "Extension of the Suspension of Expansion of End-User Controls…", https://www.federalregister.gov/documents/2026/11/09/2026-22793/extension-of-the-suspension-of-expansion-of-end-user-controls-for-affiliates-of-certain-listed (2026-11-09)
17. BIS, "Revision to License Review Policy for Advanced Computing Commodities", https://www.federalregister.gov/documents/2026/01/15/2026-00789/revision-to-license-review-policy-for-advanced-computing-commodities (2026-01-15)
18. BIS, "Framework for Artificial Intelligence Diffusion", https://www.federalregister.gov/documents/2025/01/15/2025-00636/framework-for-artificial-intelligence-diffusion (2025-01-15; stale)
19. BIS, "Removal of Hong Kong as a Separate Destination Under the EAR", https://www.federalregister.gov/documents/2020/12/23/2020-28101/removal-of-hong-kong-as-a-separate-destination-under-the-export-administration-regulations (2020-12-23; stale, in force)
20. BIS, Entity List additions (incl. Zhipu), https://www.federalregister.gov/documents/2025/01/16/2025-00704/addition-of-entities-to-and-revision-of-entry-on-the-entity-list (2025-01-16; stale, in force)
21. BIS, Entity List additions (incl. BAAI), https://www.federalregister.gov/documents/2025/03/28/2025-05427/additions-to-the-entity-list (2025-03-28; stale, in force)
22. US Treasury, Outbound Investment Security Program, https://home.treasury.gov/policy-issues/international/outbound-investment-program (accessed 2026-12-04)
23. US Treasury, press release sb0667 (COINS Act NPRM), https://home.treasury.gov/news/press-releases/sb0667 (2026-10-22)
24. eCFR, 31 CFR 850.217 and 850.224, https://www.ecfr.gov/current/title-31/subtitle-B/chapter-VIII/part-850 (as of 2026-12-01)
25. DOJ, "Preventing Access to U.S. Sensitive Personal Data…", https://www.federalregister.gov/documents/2025/01/08/2024-31486/preventing-access-to-us-sensitive-personal-data-and-government-related-data-by-countries-of-concern (2025-01-08; stale)
26. Taiwan MOJ, Artificial Intelligence Basic Act, https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=H0160093 (2026-01-14)
27. Jones Day, "Taiwan Passes Major Amendments to the Personal Data Protection Act", https://www.jonesday.com/en/insights/2025/12/taiwan-passes-major-amendments-to-the-personal-data-protection-act (2025-12)
28. Focus Taiwan, NSB on China-made GenAI models, https://focustaiwan.tw/cross-strait/202511160005 (2025-11-16)
29. Taipei Times, DeepSeek government ban, https://taipeitimes.com/News/taiwan/archives/2025/03/13/2003833354 (2025-03-13; stale)
30. PCPD, compliance checks on AI use (60 organisations), https://www.pcpd.org.hk/english/news_events/media_statements/press_20260519.html (2026-05-19)
31. HKMA, "Regulators launch GenA.I. Sandbox++", https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/03/20260305-3 (2026-03-05)
32. HKMA, "First cohort of GenA.I. Sandbox++", https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/08/20260827-3/ (2026-08-27)
33. news.gov.hk, "Supercomputing sparks AI innovation", https://www.news.gov.hk/eng/2026/01/20260102/20260102_152131_799.html (2026-01-02)
34. HKSAR Budget 2026, https://www.budget.gov.hk/2026/eng/budget07.html (2026-02)
35. Google, "Taipei engineering hub", https://blog.google/around-the-globe/google-asia/taipei-engineering-hub/ (2025-11-20)
36. Focus Taiwan, Google to expand Taiwan office space 60%, https://focustaiwan.tw/business/202609020013 (2026-09-02)
37. Google Taiwan Blog, Google Cloud Day Taipei, https://blog.google/intl/zh-tw/products/cloud/google-cloud-day-taipei/ (2026-07-09)
38. iKala, company site, https://ikala.ai/ (accessed 2026-12-04)
39. Taipei Times, NT$40bn+ for 10 AI projects, https://www.taipeitimes.com/News/front/archives/2026/09/01/2003863468 (2026-09-01)
40. The Star (Reuters), Taiwan opens new cloud centre for sovereign AI, https://www.thestar.com.my/tech/tech-news/2025/12/12/taiwan-opens-new-cloud-centre-to-bolster-039sovereign-ai039-effort (2025-12-12)
41. 36Kr / TideAI, "Top 15 Rising Chinese AI Stars Going Global", https://eu.36kr.com/en/p/3967780055308167 (2026-09-04)
42. Seoul Economic Daily, "MiniMax Heads to Shanghai…", https://en.sedaily.com/international/2026/06/01/minimax-heads-to-shanghai-after-400-percent-hong-kong-surge (2026-06-01)
43. 36Kr, "Zhipu and MiniMax's IPOs on the Hong Kong Stock Exchange", https://eu.36kr.com/en/p/3631042586395657 (2026-01)
44. BigGo Finance, "MiniMax Breaks IPO Price…", https://finance.biggo.com/news/6c60bbbc-0606-4df4-804a-042744506198 (2026-10-22)
45. TechCrunch, "Meta just bought Manus", https://techcrunch.com/2025/12/29/meta-just-bought-manus-an-ai-startup-everyone-has-been-talking-about (2025-12-29)
46. SiliconANGLE, "China blocks Meta's acquisition of AI agent developer Manus", https://siliconangle.com/2026/04/27/china-blocks-metas-acquisition-ai-agent-developer-manus/ (2026-04-27)
47. EDB Singapore, "Plaud opens Asia Pacific headquarters in Singapore", https://www.edb.gov.sg/en/news-and-insights/plaud-opens-asia-pacific-headquarters-in-singapore-doubles-investment-to-sgd20m (2026-09)
48. SOTA2, "Top 30 consumer AI companies by revenue (2026)", https://www.sota2.com/top/ai-b2c (2026; accessed 2026-12-04)
49. Unique Research, "The Global AI Company Revenue Ranking Is Updated", https://uniqueresearch.substack.com/p/the-global-ai-company-revenue-ranking (2026)
50. Findit (NDC Taiwan), research library, https://findit.org.tw/en/Res (2025)
51. Tracxn, "AI startups in Hong Kong", https://tracxn.com/d/artificial-intelligence/ai-startups-in-hong-kong-in-china/__ZQxRmtTM4J0EfR1v2j8sJ1avJzlQ8u1-lIETEc8hPqQ (Oct 2026 data)
52. Cooley, "Insilico Medicine Announces HK$2.28 Billion IPO", https://www.cooley.com/news/coverage/2025/2025-12-30-insilico-medicine-announces-hk$2-28-billion-ipo (2025-12-30)
53. TechNews, Appier FY2025 results, https://finance.technews.tw/2026/02/13/appier-q4-2025-earnings/ (2026-02-13)
54. Dataconomy, "Chinese AI models hit 61% market share on OpenRouter", https://dataconomy.com/2026/02/25/chinese-ai-models-hit-61-market-share-on-openrouter/ (2026-02-25)
55. Level Up Coding, "Chinese open-weight won token volume, not dollars", https://levelup.gitconnected.com/chinese-open-weight-won-token-volume-not-dollars-token-share-in-2026-20cd0fc073e5 (2026)
56. Invezz (citing FT), "OpenAI and Google AI model access for Chinese firms sparks policy debate", https://invezz.com/news/2026/07/10/openai-and-google-ai-model-access-for-chinese-firms-sparks-policy-debate/ (2026-07-10)
57. Alibaba Group, quarterly results release (AI cloud +45%), https://www.alibabagroup.com/document-2027233133950140416 (2026-08)
58. Crowdfund Insider, "Hong Kong's $8B Wealth Fund Targets Fintech, AI", https://www.crowdfundinsider.com/2026/02/259175-hong-kongs-8b-wealth-fund-targets-fintech-ai-for-strategic-growth/ (2026-02)
59. The Standard, "HKIC BAAI partnership…", https://www.thestandard.com.hk/innovation/article/309964/HKIC-BAAI-partnership-to-boost-artificial-intelligence-development-in-Hong-Kong (2025; date not confirmed)
60. Hong Kong AI Podcast, "The Hong Kong AI Wall (November 2026)", https://hongkongaipodcast.com/blog/hk-ai-wall-november-2026 (2026-11-17; secondary)
61. AWS, Bedrock "Regional availability by models", https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html (accessed 2026-12-04)
