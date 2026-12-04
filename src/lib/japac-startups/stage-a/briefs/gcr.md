# GCR (Hong Kong, Taiwan, China-founded going global) — Stage A market brief

As of 2026-12-04 · Independent analysis from public sources · Not Google data · Not legal advice · Labels: FACT (sourced), ESTIMATE (derived, method shown), HYPOTHESIS, ASSUMPTION (judgement), RECOMMENDATION; confidence H/M/L · **[COUNSEL]** = counsel must confirm before anyone relies on it · Startup names are leads, not facts · US$

Scope: GCR (Greater China region) here means Hong Kong (HK; Macau where noted), Taiwan (TW) and China-founded companies operating outside the People's Republic of China (PRC) mainland (CN-GG), within the JAPAC (Japan and Asia-Pacific) startup book, which excludes Japan. The model runs GCR as a layer that can be switched off. Components: (a) first-party Gemini, (b) partner models such as Claude, (c) TPU/GPU accelerators, (d) AI infrastructure.

## Bottom line

- **Taiwan is open; Hong Kong and PRC-controlled firms are partly closed.** Taiwan can buy all four components [FACT·H] [1][2][3]. Hong Kong can probably buy Gemini only through Agent Platform (formerly Vertex AI) [ESTIMATE·M] [1][4][5][2] and cannot buy Claude [FACT·H] [3]. PRC-controlled firms abroad cannot buy Claude, and large accelerator footprints need a US export licence [FACT·H] [3][6].
- **The sellable pool is small:** about $570M a year ($250M–1.2B) of all-provider AI spend at the 2026 run rate, and about $300M ($120–650M) without PRC-controlled firms and trust-and-safety (T&S) verticals [ESTIMATE·L] [7].
- **GCR adds $31M / $87M / $287M** to the JAPAC exit-FY2029 run rate (conservative / base / aggressive), or $19M / $57M / $198M with all constraints on. It cannot carry the $2B [ESTIMATE·L] [8].
- **The biggest Chinese-founded spenders bill from the US.** Genspark, Plaud and HeyGen count only under founder-origin attribution, which adds $26M to GCR in the base case [ESTIMATE·L] [8].
- **Two things unlock the layer:** Google's written confirmation that HK customers may buy Gemini on Agent Platform, and counsel's answers on the new US remote-access rule before its licence deadline (~2027-02-17) [RECOMMENDATION].

## Part 1 — What Google can sell, to whom (legal, policy, product verification)

This is research, not legal advice. Nothing here recommends restructuring, steering customers between regions, or routing PRC-controlled demand through third parties to reach Claude or compute.

Terms: EAR = US Export Administration Regulations, run by BIS (the Commerce Department's Bureau of Industry and Security). TPP = total processing performance, BIS's chip metric. D:5 = the EAR group of US arms-embargoed countries, which includes China; HK counts as China under the EAR [FACT·H] [9]. MaaS = model-as-a-service. KYC = know-your-customer checks.

### Verdict table

| Who | (a) Gemini API & AI Studio | (a) Gemini on Agent Platform | (b) Claude on Agent Platform | (c) TPU/GPU | (d) AI infra |
|---|---|---|---|---|---|
| **Taiwan** | Yes [FACT·H] [1] | Yes [FACT·H] [4][2] | Yes [FACT·H] [3] | Yes; no licence if not PRC-controlled [FACT·M] [6] | Yes [FACT·M] [10] |
| **Hong Kong** | **No**: not listed [FACT·H] [1] | **Probably yes**: no published customer-location limit; confirm in writing [ESTIMATE·M] [1][4][2] | **No** [FACT·H] [2][3] | Licence above 12M aggregate TPP [FACT·H on rule text; application ESTIMATE·M] [6][9] **[COUNSEL]** | Yes [FACT·M] [10] |
| **Macau** | No [FACT·H] [1] | Probably yes, as HK [ESTIMATE·L] | No [FACT·H] [3] | Licence above 12M TPP [FACT·H] [6] | Yes [FACT·M] [10] |
| **PRC-parented companies abroad** (Singapore/US entities with mainland HQ or control) | By entity location (Singapore, US listed) [FACT·H] [1] | No published prohibition; reportedly serves Singapore subsidiaries of Alibaba, Baidu, Tencent [FACT·L] [11] | **No**: majority-owned or controlled from unsupported regions [FACT·H] [3][12] | Licence above 12M TPP if ultimate parent HQ'd in China or Macau [FACT·H] [6] | Yes [FACT·M] [10] |
| **Entity List parties** (e.g. Zhipu, Beijing Academy of AI (BAAI)) | No EAR items without a licence [FACT·H] [13][14]; services **[COUNSEL]** | As left | As left | As left | As left |

- No generative Gemini runs in the HK or TW regions, which serve embeddings only; it runs from Tokyo, Singapore or the global endpoint, with no control over processing region [FACT·H] [4]. Banks and insurers cannot keep Gemini processing in-region [ESTIMATE·M] [4].
- We found no public Google policy that restricts sales to PRC-owned firms outside the mainland, and we infer none [FACT·M] [2][10].
- 12M aggregate TPP is about 760 H100-equivalents or 330 B200-class chips [ESTIMATE·M; 12M ÷ ~15.8k TPP per H100, ~36k per B200] [6].

### Constraint table

Terms: IFR = interim final rule. OISP = US Treasury's Outbound Investment Security Program. COINS Act = Comprehensive Outbound Investment National Security Act. NPRM = proposed rule. PCPD = HK privacy regulator. HKMA = Hong Kong Monetary Authority. PDPA = Personal Data Protection Act.

| # | Rule | Restricts | Status / date | Source · label | Model implication |
|---|---|---|---|---|---|
| C1 | Gemini API region list | Self-serve API in HK, Macau, mainland | Checked 2026-12-04 | [1] · FACT·H | No self-serve funnel in HK |
| C2 | Agent Platform locations | Generative processing in HK, TW regions | 2026-12-04 | [4] · FACT·H | Residency gap for financial services |
| C3 | Service Specific Terms (Anthropic, OpenAI pass-through) | Claude, OpenAI models for HK/Macau/China-located, -HQ'd or -controlled customers | 2026-11-24; Anthropic 2026-11-12 | [2][3][15] · FACT·H | (b) = 0 for HK and PRC-controlled (L0) |
| C4 | Cloud Terms of Service | Export-control breaches; crypto mining | 2026-11-18 | [10] · FACT·H | Screening only |
| C5–6 | EAR §744.24; §744.23(a)(3) | >12M aggregate TPP to firms HQ'd (or ultimate parent) in China incl. HK, or Macau, incl. indirect | IFR 2026-11-19; licence by ~2027-02-17 | [6][9] · FACT·H | (c) licence-gated for large HK/PRC-HQ'd customers (L0); MaaS scope **[COUNSEL]** |
| C7 | Destination licence (Indonesia, Malaysia, Singapore, Thailand, Brazil) | Chips to non-US-HQ'd data centres | 2026-11-19 | [6] · FACT·H | Chinese clouds abroad constrained |
| C8 | Affiliates Rule (50%) | Subsidiaries ≥50% owned by listed parties | Suspended to 2027-01-10 | [16][17] · FACT·H | Look-through if not extended |
| C9 | Entity List | Zhipu, BAAI | 2025 | [13][14] · FACT·H | Exclude; GLM flow **[COUNSEL]** |
| C10, C12 | AI Diffusion rule; US cloud KYC rule | Nothing now | Rescinded; not final | [6][18] · FACT·H; ESTIMATE·M | None |
| C11 | OISP; COINS Act | US-person investment in China/HK/Macau AI | 2025-01-02; NPRM 2026-10-22 | [19][20][21] · FACT·H | Limits investment-linked go-to-market, not sales |
| C13–15 | TW AI Basic Act, PDPA, ban on PRC AI; HK PCPD/HKMA guidance | Principles; PRC models in TW agencies | 2024–2026 | [22][23][24][25][26][27] · FACT·M | Low friction; TW public-sector upside; HK sandbox channel |

### Open questions for counsel

1. **[COUNSEL]** §744.24: does per-token Gemini or MaaS API use count as "access to" compute, or only dedicated TPU/GPU capacity? [6]
2. **[COUNSEL]** §744.24: are data centres inside the US outside its scope? [6]
3. **[COUNSEL]** §744.24: how does the "ultimate parent HQ" test treat Cayman, Singapore or US holding companies whose operating control is in the PRC? [6]
4. **[COUNSEL]** How §744.24 applies to HK-headquartered customers, given HK counts as China under the EAR. [6][9]
5. **[COUNSEL]** Do Entity List restrictions reach cloud and API *services* for listed parties such as Zhipu and BAAI? [13][14]
6. **[COUNSEL]** Model Garden offers Zhipu's GLM 5.2 as MaaS. Is there any commercial flow, such as a revenue share, with an Entity-Listed party? [4][13]
7. **[COUNSEL]** US Justice Department bulk-data rule (Executive Order 14117): US-person data flows involving PRC-controlled customers. [28]
8. **[COUNSEL]** OISP/COINS: are cloud credits and commercial contracts outside "covered transactions", especially in credits-for-equity programmes? [19][21]

Also for Google product and legal (not marked [COUNSEL] in the research): written confirmation that HK and Macau customers may buy Gemini on Agent Platform, and whether a TW developer may serve HK users via the Gemini API [RECOMMENDATION].

## Part 2 — Market brief

**a. Funding and formation**

| Region | What the data show | Label | Source |
|---|---|---|---|
| TW | 601 AI deals worth $2.12B, 2015 to H1 2025 (~11% of startup funding); 75 early-stage AI deals, ~$284M, in 2024 | FACT·M | [29] |
| HK | 257 AI companies, 75 funded, $3.19B lifetime, ~$220M in Jan–Oct 2026 (coverage incomplete) | FACT·L | [30] |
| HK | Mostly IPOs: Insilico HK$2.28B, Zhipu HK$4.35B, MiniMax HK$4.82B (Dec 2025–Jan 2026) | FACT·M | [31][32] |
| HK, TW | Venture AI funding about $70M a quarter each, excluding IPOs (HK $30–150M; TW $50–120M) | ESTIMATE·L | [29][30] |

**b. Top startups (leads, not facts)**

Tags are copied from the research. Last column: base-case exit-FY2029 counted run rate in the model, US$M [ESTIMATE·L] [8][33]. "Founder-origin only" = billed outside JAPAC (Genspark, Plaud and HeyGen are US-headquartered), so zero under the default billing-country rule. ARR = annual recurring revenue.

| Lead | Region | HQ / control | Spend evidence | PRC_CONTROL / TS_RISK | Model |
|---|---|---|---|---|---|
| MiniMax | CN-GG | Shanghai; HK-listed | 2025 revenue $79M, >73% overseas [34] | yes / yes | Listed; no named line |
| Zhipu (Z.ai) | CN-GG | Beijing; Entity List [13] | ~60% of revenue from state buyers [32] | yes (Entity List) / no | Excluded |
| Manus | CN-GG | Singapore [35]; Tencent largest holder (reported) [36] | ARR $400M (Jun 2026) [36] | **uncertain** / no | 6.5; coded not PRC-controlled |
| Genspark | CN-GG | US; Chinese founders | ARR $250M [36] | no (not shown) / no | Founder-origin only: 4.8 |
| Plaud | CN-GG | US; Singapore Asia-Pacific HQ [37] | ARR >$250M [38] | no (not shown) / no | Founder-origin only: 2.9 |
| HeyGen | CN-GG | US; Chinese founders | ~$200M ARR [39] | no (not shown) / partial | Founder-origin only: 5.5 |
| PixVerse | CN-GG | Beijing (ESTIMATE·M) | ARR >$40M [36] | yes (estimate) / yes | 0.3; 0 under L1 |
| Meshy | CN-GG | Not stated | ARR $60M [36] | unknown / no | Founder-origin only: 0.7 |
| VAST (Tripo) | CN-GG | PRC (ESTIMATE) | ARR ~$12M [36] | likely (estimate) / no | 0.1; 0 under L1 |
| Kling; miHoYo, Lilith, FunPlus; Shein, Temu, TikTok | CN-GG | Corporates | — | yes / partial; likely / partial; mixed / no | Out of book |
| SenseTime; Insilico | HK-listed | Mainland; HK [31] | — | yes / no; unknown / no | No named line |
| iKala | TW | Google partner [40] | — | no / no | Existing Google book |
| Appier | TW roots | **Listed in Japan** | FY2025 revenue ¥43.7B [41] | no / no | **Japan: not counted** |
| Gorilla, Profet AI, Taiwan AI Labs | TW | TW | Not verified | no (Gorilla, Profet: not verified) / no | No named line |

- Only iKala (Google partner) and Zhipu (own models) have publicly documented providers [FACT·M] [40][4].
- About 60% of CN-GG companies use Chinese open-weight models as primary or secondary [ESTIMATE·L]. Chinese models had 51–61% of OpenRouter tokens in 2026 [42], but on one gateway open-weight models took 29% of tokens and under 4% of spend [FACT·L] [43]. The dollar share is therefore far lower [ESTIMATE·L].

**c. VCs**

| Investor | What matters for Google | Label | Source |
|---|---|---|---|
| HK Investment Corporation (HKIC) | ~$8B; targets AI and fintech; partners with Entity-Listed BAAI, so US co-investors must screen that link | FACT·M (BAAI link FACT·L) | [44][45][14] |
| Cyberport | Runs the AI Supercomputing Centre and the HK$3B AI Subsidy Scheme | FACT·M | [46][47] |
| BlueRun; Tencent; Alibaba | Led Genspark's seed; reported largest Manus holder; led VAST's round | FACT·M; FACT·L; FACT·M | [36] |

- Rounds led by Chinese corporates can move a company into the PRC-controlled bucket, which removes Claude [HYPOTHESIS·M] [36][3]. Most other VCs were not profiled (see gaps).

**d. Government programmes**
- HK: Cyberport's AI Supercomputing Centre delivers 3,000 PFLOPS at about 80% utilisation [FACT·M] [46]. The HK$3B AI Subsidy Scheme has approved about 30 R&D projects [FACT·M] [47]. Subsidised compute likely displaces some cloud-accelerator demand [HYPOTHESIS·L].
- TW: the national high-performance computing centre (NCHC) opened a sovereign-AI cloud centre on 2025-12-12 [FACT·M] [48]. More than NT$40B (about $1.26B) is planned for 2027 across ten AI projects [FACT·M] [49].

**e. Regulation**

- HK: PCPD AI guidance (2024–25) is not hard law; the PCPD checked 60 organisations' AI use by 2026-05-19 [FACT·M] [26]. The GenA.I. Sandbox++ (HKMA with the other financial regulators) launched on 2026-03-05; its first cohort (2026-08-27) has 36 use cases and 30 institutions. It is a channel for Gemini into HK financial services [FACT·H] [27][50].
- TW: the AI Basic Act (2026-01-14) sets principles with no direct penalties [FACT·H] [22]. PDPA amendments (2025-11-11) add an independent regulator and breach reporting [FACT·M] [23]. Both are low friction [HYPOTHESIS·M].
- TW ban on PRC AI: DeepSeek has been banned in agencies since early 2025; five PRC AI apps were flagged on 2025-11-16, and a government-wide ban was reported on 2025-11-20 [FACT·M] [24][25]. This favours Gemini and Claude with government and regulated buyers [HYPOTHESIS·M].

The L2 layer treats as T&S verticals: AI companions and face or video generation (deepfake risk; Google's GenAI Prohibited Use Policy applies [2]), digital assets, gacha and social-casino gaming, and crypto mining (needs Google approval [10]) [ASSUMPTION·M]. This is a policy choice, not a legal bar.

**f. Competitive dynamics**

| Player | Position | Label | Source |
|---|---|---|---|
| Chinese open models (DeepSeek, Qwen, Kimi, GLM, MiniMax) | Default in HK, where Claude and OpenAI are unavailable | FACT·L | [51] |
| Alibaba Cloud | AI cloud revenue +45% a year (Aug 2026); 29 regions | FACT·M | [52] |
| Tencent, Huawei clouds | International AI shares not quantified | Gap | — |
| Chinese clouds abroad | Need licences for advanced US chips anywhere, so thin overseas GPU capacity pushes PRC-HQ'd firms to US clouds, now gated by §744.24 | HYPOTHESIS·M | [6] |
| AWS Bedrock | Live in Taipei since Sept 2025; not found in HK | FACT·H; ESTIMATE·M | [53][54] |
| Azure OpenAI | HK served from nearby regions | FACT·L (community answer) | [55] |
| Contestable core | Non-PRC-controlled going-global firms (Genspark, HeyGen, Plaud) can buy every component | HYPOTHESIS·M | [36][3] |

**g. Talent**
- Google's Taipei AI-infrastructure hardware hub, its largest outside the US, opened on 2025-11-20 with hundreds of staff [FACT·H] [56]; Google added 60% more Taiwan office space in September 2026 [FACT·M] [57].
- HKIC and BAAI run an AI-talent hub [FACT·L] [45].

**h. Cross-border**
- Holding companies sit in Singapore and the US (Manus, Plaud, Genspark) [FACT·M] [36][35][37]. That does not settle eligibility: Anthropic tests HQ and majority control [3]; BIS tests HQ or ultimate parent and expects KYC on control [6] [FACT·H].
- Tag every GCR account by control for eligibility and by billing country for attribution [RECOMMENDATION].

**i. Google's current position**
- Google has regions in Taiwan (Changhua, since 2013) and Hong Kong, but neither serves generative Gemini [FACT·H] [4][56].
- Taiwan: momo, Trend Micro (35% lower inference latency on Agent Platform) and Wavenet are named customers [FACT·H] [58]. Startups get up to $350K in credits, and Google aims to bring 100+ startups onto Agent Platform [FACT·H] [58].
- Hong Kong: the consumer Gemini app opened on 2026-03-16 [59], but there is no Gemini API or AI Studio [1] [FACT·H].

## GCR questions

**1. Can Google sell Gemini to Hong Kong startups?** Not through the Gemini API or AI Studio [FACT·H] [1]. Probably through Agent Platform, which has no published customer-location limit and is where Google's own API page sends unlisted regions; processing would run outside HK [ESTIMATE·M] [1][4][2][51]. Get written confirmation first [RECOMMENDATION].

**2. Can Google sell Claude in GCR?** Yes in Taiwan [FACT·H] [3]. No for anyone located, incorporated or HQ'd in HK, Macau or China, or majority-owned or controlled from there, on any cloud; Google's terms pass this through [FACT·H] [2][3][12]. OpenAI models follow the same map [FACT·H] [15].

**3. Does Google restrict sales to PRC-owned companies abroad?** No public Google policy does; export-control screening applies to every customer [FACT·M] [2][10]. A secondary report, read only as a search snippet, says Google serves Singapore subsidiaries of Alibaba, Baidu and Tencent [FACT·L] [11].

**4. What do the new export controls mean for accelerators?** Since 2026-11-19, footprints above 12M aggregate TPP for firms HQ'd, or with an ultimate parent HQ'd, in China (including HK) or Macau need a licence. Indirect provision counts, and BIS expects KYC on control [FACT·H] [6][9]. Do not steer these customers between regions to avoid the rule [RECOMMENDATION].

**5. Do US investment rules limit Google's startup programmes?** Equity in HK or PRC AI startups by Google, GV, CapitalG or US VCs needs OISP and COINS screening [FACT·H] [19][21]. Treasury reportedly examined Manus's $75M round in May 2025 [FACT·M] [60]. Whether credits fall outside "covered transactions" is **[COUNSEL]** [19].

**6. How should going-global companies be counted?** Eligibility follows control; attribution follows billing country by default [ASSUMPTION·M] [33]. US-HQ'd Chinese-founded firms (Genspark, Plaud, HeyGen) are not shown to be PRC-controlled, so they can buy every component [FACT·M] [36], but the model counts them only under founder-origin attribution [33]. PRC-controlled firms can buy Gemini and infrastructure, not Claude [FACT·H] [3].

## Sizing by constraint layer

Research method [ESTIMATE·L] [7]: all-provider AI spend at the 2026 run rate. Tiers by annual spend: T1 >$10M, T2 $1–10M, T3 $0.1–1M, T4 <$0.1M. Tier counts × midpoints (T1: CN-GG top five ~$50M, others ~$15M, HK/TW ~$25M; T2 ~$3M; T3 ~$0.3M; T4 ~$0.03M), from named ARR × 10–35% compute share plus Tracxn and Findit counts. L0 cuts licence-gated accelerators (PRC- or HK-HQ'd T1 × 30%); L1 cuts PRC-controlled spend (CN-GG 45%, HK 40%, TW 3%); L2 cuts T&S (20%, 20%, 7%); L3 cuts HK.

| Region | Companies T1/T2/T3/T4 | Raw $M | L0 legal | L1 excl. PRC-controlled | L2 excl. T&S | L3 excl. HK |
|---|---|---|---|---|---|---|
| HK | 1 / 5 / 30 / 200 | 55 (12–155) | 48 | 29 | 23 | 0 |
| TW | 1 / 6 / 35 / 250 | 61 (12–170) | 61 | 59 | 55 | 55 |
| CN-GG | 12 / 35 / 110 / 450 | 506 (250–1,000) | 463 | 278 | 222 | 222 |
| **Total** | **14 / 46 / 175 / 900** | **622** | **~570 (250–1,200)** | **~365 (150–800)** | **~300 (120–650)** | **~275 (110–600)** |

- Claude (b) is sellable only in TW and non-PRC-controlled CN-GG: about $280M of the L2 pool [ESTIMATE·L] [7].
- TW's single T1 slot is Appier [ESTIMATE·L] [7], which is Japan-listed [FACT·H] [41] and out of scope. Dropping it removes about $25M from TW [ESTIMATE·L].
- The research's FY2029 illustration (pool grows 3–5×, Google takes 20–35%) gives $180–525M at L2 and $340M–1.0B at L0 [ASSUMPTION·L] [7]. It counts GCR spend wherever billed, so it is broader than the model [ESTIMATE·M].

Model result: exit-FY2029 run rate, US$M, billing-country attribution [ESTIMATE·L] [8]. Model layers [61]: L0 is always on (no partner models for HK or PRC-controlled customers; no accelerators for PRC-controlled companies, named or in the unnamed allowance, regardless of the 12M TPP threshold [COUNSEL]). L1 and L2 match the research. L3 drops only first-party Gemini (a) for HK, narrower than the research's L3.

| | Cons | Base | Aggr |
|---|---|---|---|
| HK | 10.3 | 24.9 | 68.3 |
| TW | 14.0 | 37.4 | 125.6 |
| CN-GG | 6.6 | 24.5 | 92.8 |
| **GCR contribution, default (with minus without GCR)** | **30.8** | **86.8** | **286.6** |
| JAPAC total with GCR | 354.5 | 907.7 | 2,637.7 |
| JAPAC total without GCR | 323.7 | 820.9 | 2,351.1 |
| JAPAC total, all constraints (L0–L3) | 342.8 | 877.7 | 2,549.5 |
| GCR, all constraints (HK / TW / CN-GG) | 19.1 (3.2 / 12.6 / 3.3) | 56.8 (7.5 / 33.9 / 15.4) | 198.3 (18.7 / 114.1 / 65.6) |
| GCR, founder-origin attribution | 36.8 | 112.9 | 386.3 |
| Founder-origin delta vs default (of which CN-GG) | +6.0 (+5.9) | +26.1 (+24.4) | +99.7 (+79.6) |

Regions may not sum to the contribution row because of rounding. The FY2026 exit values (HK 6.0, TW 8.0, CN-GG 2.0) are placeholder shares of the $200M base, not Google data [ASSUMPTION·L] [8][33]. In the base case, about 65% of GCR's FY2029 figure comes from that placeholder existing book and its growth [ESTIMATE·M, model line detail] [61].

GCR alone cannot carry the $2B: in the base case it adds $87M at exit FY2029, about 7% of the $1,179M gap the rest of JAPAC leaves, and only $57M with all constraints on [ESTIMATE·L] [8]. The aggressive case adds $287M, and it clears $2B even without GCR ($2,351M) [ESTIMATE·L] [8]. The reasons are structural: the legally sellable pool is about $570M across all providers today, over half of GCR's upside sits with PRC-controlled firms that cannot buy Claude and need a licence for large compute, and the biggest Chinese-founded spenders bill from the US, so they count only under founder-origin attribution [ESTIMATE·L] [7][8].

## Thin data and gaps

- HK eligibility for Gemini on Agent Platform is an inference. Gemini API terms on serving users in unsupported regions were not reviewed.
- No 8-quarter AI funding series exists for HK or TW in free sources; Tracxn coverage looks incomplete [29][30].
- Going-global revenue figures are mostly self-reported or third-party [36][38][39]; their providers are undocumented.
- Manus's control is unverified: China blocked Meta's purchase on 2026-04-27 [60], and Tencent is reported as largest holder [36]. The PRC-controlled spend share (CN-GG 45%, 30–65%) rests on ten named companies [7].
- Missing or not refreshed: most VC profiles (Horizons, Gobi, AppWorks, Taiwania, Hillhouse, HongShan and others), talent data, Tencent and Huawei shares, TW PDPA start date, HK securities regulator's AI circular. Azure's HK status rests on a community answer.
- Google's GCR baseline is unknown, so the research's 20–35% share assumption is unanchored.
- [42] is dated 2026-02-25 but is cited for April–May 2026 data; treat it as approximate.
- Six sources predate 2025-06-04 (**stale**); they back rules still in force or background facts.

## Sources

1. Google AI for Developers, "Available regions for Google AI Studio and Gemini API", https://ai.google.dev/gemini-api/docs/available-regions (accessed 2026-12-04)
2. Google Cloud Service Specific Terms, https://cloud.google.com/terms/service-terms (modified 2026-11-24)
3. Anthropic, Supported Regions Policy, https://www.anthropic.com/legal/supported-regions (effective 2026-11-12)
4. Google Cloud, Agent Platform "Deployments and endpoints" (locations), https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations (updated 2026-12-04)
5. Google Cloud Blog, "Introducing Gemini Enterprise Agent Platform", https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform (2026-04-22)
6. BIS, "Addressing Remote Access to Advanced Semiconductors" (IFR), 91 FR 74970, https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors ; text https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm (2026-11-19)
7. This repository (independent research), "GCR (Hong Kong, Taiwan, China-founded going-global): legal/product verification, market brief, sizing" (gcr.md, gcr.json), src/lib/japac-startups/research/gcr.md (2026-12-04)
8. This repository (independent model), "JAPAC AI startup book — Stage A model outputs" (summary.json, generated by scripts/japac-startups/summarise.py), src/lib/japac-startups/model/summary.json (2026-12-04)
9. BIS, "Removal of Hong Kong as a Separate Destination Under the EAR", https://www.federalregister.gov/documents/2020/12/23/2020-28101/removal-of-hong-kong-as-a-separate-destination-under-the-export-administration-regulations (2020-12-23) — **stale** (before 2025-06-04); rule still in force
10. Google Cloud Terms of Service, https://cloud.google.com/terms (modified 2026-11-18)
11. Invezz (citing FT), "OpenAI and Google AI model access for Chinese firms sparks policy debate", https://invezz.com/news/2026/07/10/openai-and-google-ai-model-access-for-chinese-firms-sparks-policy-debate/ (2026-07-10)
12. Anthropic, "Updating restrictions of sales to unsupported regions", https://www.anthropic.com/news/updating-restrictions-of-sales-to-unsupported-regions (2025-09-04)
13. BIS, Entity List additions (incl. Zhipu), https://www.federalregister.gov/documents/2025/01/16/2025-00704/addition-of-entities-to-and-revision-of-entry-on-the-entity-list (2025-01-16) — **stale** (before 2025-06-04); rule still in force
14. BIS, Entity List additions (incl. BAAI), https://www.federalregister.gov/documents/2025/03/28/2025-05427/additions-to-the-entity-list (2025-03-28) — **stale** (before 2025-06-04); rule still in force
15. OpenAI Help, "ChatGPT and OpenAI API supported countries and territories", https://help.openai.com/en/articles/7947663-chatgpt-and-openai-api-supported-countries-and-territories (updated ~2026-12-01)
16. BIS, "Expansion of End-User Controls To Cover Affiliates of Certain Listed Entities", https://www.federalregister.gov/documents/2025/09/30/2025-19001/expansion-of-end-user-controls-to-cover-affiliates-of-certain-listed-entities (2025-09-30)
17. BIS, "Extension of the Suspension of Expansion of End-User Controls…", https://www.federalregister.gov/documents/2026/11/09/2026-22793/extension-of-the-suspension-of-expansion-of-end-user-controls-for-affiliates-of-certain-listed (2026-11-09)
18. BIS, "Framework for Artificial Intelligence Diffusion", https://www.federalregister.gov/documents/2025/01/15/2025-00636/framework-for-artificial-intelligence-diffusion (2025-01-15) — **stale** (before 2025-06-04)
19. US Treasury, Outbound Investment Security Program, https://home.treasury.gov/policy-issues/international/outbound-investment-program (accessed 2026-12-04)
20. US Treasury, press release sb0667 (COINS Act NPRM), https://home.treasury.gov/news/press-releases/sb0667 (2026-10-22)
21. eCFR, 31 CFR 850.217 and 850.224, https://www.ecfr.gov/current/title-31/subtitle-B/chapter-VIII/part-850 (as of 2026-12-01)
22. Taiwan MOJ, Artificial Intelligence Basic Act, https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=H0160093 (2026-01-14)
23. Jones Day, "Taiwan Passes Major Amendments to the Personal Data Protection Act", https://www.jonesday.com/en/insights/2025/12/taiwan-passes-major-amendments-to-the-personal-data-protection-act (2025-12)
24. Focus Taiwan, NSB on China-made GenAI models, https://focustaiwan.tw/cross-strait/202511160005 (2025-11-16)
25. Taipei Times, DeepSeek government ban, https://taipeitimes.com/News/taiwan/archives/2025/03/13/2003833354 (2025-03-13) — **stale** (before 2025-06-04)
26. PCPD, compliance checks on AI use (60 organisations), https://www.pcpd.org.hk/english/news_events/media_statements/press_20260519.html (2026-05-19)
27. HKMA, "Regulators launch GenA.I. Sandbox++", https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/03/20260305-3 (2026-03-05)
28. DOJ, "Preventing Access to U.S. Sensitive Personal Data…", https://www.federalregister.gov/documents/2025/01/08/2024-31486/preventing-access-to-us-sensitive-personal-data-and-government-related-data-by-countries-of-concern (2025-01-08) — **stale** (before 2025-06-04)
29. Findit (NDC Taiwan), research library, https://findit.org.tw/en/Res (H1 2025 report; date approximate)
30. Tracxn, "AI startups in Hong Kong", https://tracxn.com/d/artificial-intelligence/ai-startups-in-hong-kong-in-china/__ZQxRmtTM4J0EfR1v2j8sJ1avJzlQ8u1-lIETEc8hPqQ (Oct 2026 data)
31. Cooley, "Insilico Medicine Announces HK$2.28 Billion IPO", https://www.cooley.com/news/coverage/2025/2025-12-30-insilico-medicine-announces-hk$2-28-billion-ipo (2025-12-30)
32. 36Kr, "Zhipu and MiniMax's IPOs on the Hong Kong Stock Exchange", https://eu.36kr.com/en/p/3631042586395657 (2026-01)
33. This repository (independent model), "Stage A model assumptions" (params.json; Google-internal values are placeholders), src/lib/japac-startups/model/params.json (2026-12-04)
34. Seoul Economic Daily, "MiniMax Heads to Shanghai…", https://en.sedaily.com/international/2026/06/01/minimax-heads-to-shanghai-after-400-percent-hong-kong-surge (2026-06-01)
35. TechCrunch, "Meta just bought Manus", https://techcrunch.com/2025/12/29/meta-just-bought-manus-an-ai-startup-everyone-has-been-talking-about (2025-12-29)
36. 36Kr / TideAI, "Top 15 Rising Chinese AI Stars Going Global", https://eu.36kr.com/en/p/3967780055308167 (2026-09-04)
37. EDB Singapore, "Plaud opens Asia Pacific headquarters in Singapore", https://www.edb.gov.sg/en/news-and-insights/plaud-opens-asia-pacific-headquarters-in-singapore-doubles-investment-to-sgd20m (2026-09)
38. SOTA2, "Top 30 consumer AI companies by revenue (2026)", https://www.sota2.com/top/ai-b2c (2026; accessed 2026-12-04)
39. Unique Research, "The Global AI Company Revenue Ranking Is Updated", https://uniqueresearch.substack.com/p/the-global-ai-company-revenue-ranking (2026)
40. iKala, company site, https://ikala.ai/ (accessed 2026-12-04)
41. TechNews, Appier FY2025 results, https://finance.technews.tw/2026/02/13/appier-q4-2025-earnings/ (2026-02-13)
42. Dataconomy, "Chinese AI models hit 61% market share on OpenRouter", https://dataconomy.com/2026/02/25/chinese-ai-models-hit-61-market-share-on-openrouter/ (2026-02-25)
43. Level Up Coding, "Chinese open-weight won token volume, not dollars", https://levelup.gitconnected.com/chinese-open-weight-won-token-volume-not-dollars-token-share-in-2026-20cd0fc073e5 (2026)
44. Crowdfund Insider, "Hong Kong's $8B Wealth Fund Targets Fintech, AI", https://www.crowdfundinsider.com/2026/02/259175-hong-kongs-8b-wealth-fund-targets-fintech-ai-for-strategic-growth/ (2026-02)
45. The Standard, "HKIC BAAI partnership…", https://www.thestandard.com.hk/innovation/article/309964/HKIC-BAAI-partnership-to-boost-artificial-intelligence-development-in-Hong-Kong (2025; date not confirmed) — date not confirmed; may be **stale**
46. news.gov.hk, "Supercomputing sparks AI innovation", https://www.news.gov.hk/eng/2026/01/20260102/20260102_152131_799.html (2026-01-02)
47. HKSAR Budget 2026, https://www.budget.gov.hk/2026/eng/budget07.html (2026-02)
48. The Star (Reuters), Taiwan opens new cloud centre for sovereign AI, https://www.thestar.com.my/tech/tech-news/2025/12/12/taiwan-opens-new-cloud-centre-to-bolster-039sovereign-ai039-effort (2025-12-12)
49. Taipei Times, NT$40bn+ for 10 AI projects, https://www.taipeitimes.com/News/front/archives/2026/09/01/2003863468 (2026-09-01)
50. HKMA, "First cohort of GenA.I. Sandbox++", https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/08/20260827-3/ (2026-08-27)
51. Hong Kong AI Podcast, "The Hong Kong AI Wall (November 2026)", https://hongkongaipodcast.com/blog/hk-ai-wall-november-2026 (2026-11-17; secondary)
52. Alibaba Group, quarterly results release (AI cloud +45%), https://www.alibabagroup.com/document-2027233133950140416 (2026-08)
53. AWS, "Amazon Bedrock now available in the Asia Pacific (Thailand, Malaysia, and Taipei) Regions", https://aws.amazon.com/about-aws/whats-new/2025/09/amazon-bedrock-thailand-malaysia-taipei-regions/ (2025-09)
54. AWS, Bedrock "Regional availability by models", https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html (accessed 2026-12-04)
55. Microsoft Q&A, "Providing solution in Hong Kong using OpenAI foundation model", https://learn.microsoft.com/en-gb/answers/questions/5813396/providing-solution-in-hong-kong-using-openai-found (2026-03-09; community answer)
56. Google, "Taipei engineering hub", https://blog.google/around-the-globe/google-asia/taipei-engineering-hub/ (2025-11-20)
57. Focus Taiwan, Google to expand Taiwan office space 60%, https://focustaiwan.tw/business/202609020013 (2026-09-02)
58. Google Taiwan Blog, Google Cloud Day Taipei, https://blog.google/intl/zh-tw/products/cloud/google-cloud-day-taipei/ (2026-07-09)
59. Caixin Global, "Google to open Gemini to all users in Hong Kong", https://www.caixinglobal.com/2026-03-17/google-to-open-gemini-to-all-users-in-hong-kong-102423987.html (2026-03-17)
60. SiliconANGLE, "China blocks Meta's acquisition of AI agent developer Manus", https://siliconangle.com/2026/04/27/china-blocks-metas-acquisition-ai-agent-developer-manus/ (2026-04-27)
61. This repository (independent model), "Stage A model code" (model.py: legal_keep and factor; line-level run), scripts/japac-startups/model.py (2026-12-04)
