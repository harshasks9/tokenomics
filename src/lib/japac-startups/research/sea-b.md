# SEA-B: Vietnam, Philippines, Thailand. AI startup consumption, Stage A

**As of:** 2026-12-04. **Scope:** VN, PH and TH, each treated as its own market. **Data quality:** thin in all three markets. No country publishes AI funding by quarter. Only Vietnam has an AI funding series, and it is annual. AI-specific funding data for the Philippines and Thailand does not exist in public sources. Where a number is missing, this brief says so and leaves it null rather than filling it.

**Labels:** `F` = FACT (sourced), `E` = ESTIMATE (method shown), `H` = HYPOTHESIS, `A` = ASSUMPTION. After the dot, `H`/`M`/`L` is confidence: [F·H] means a fact held with high confidence. A standalone [H] means HYPOTHESIS. Citations are [n]; sources dated before 2025-06 are marked *stale*.

---

## Headline read-across

| Metric | VN | PH | TH | Label |
|---|---|---|---|---|
| AI startup funding, 2025 | $130M, 23 deals [1] | n/a (all startups: ~$120M [31][32]) | n/a (all startups: ~$80M [31]) | F·M / F·L |
| Bain digital-economy private funding, 2025 (includes data centres) | $0.2B, 32 deals [3] | ~$0.3B, 20 deals [4] | ~$0.2B, 21 deals [5] | F·M (read from charts) |
| GenAI users, % of working population, 2026 | 65% [3] | 53% [4] | 63% [5] | F·H |
| AI conversations in the local language | 80% [3] | 21% [4] | 78% [5] | F·H |
| Google Cloud region in country | none [23] | none [23] | Bangkok, live 2026-01-21 [42][23] | F·H |
| Startups in Google for Startups Accelerator SEA 2026 (24 visible) | 2 [22] | 0 [22] | 0 [22] | F·M |

The two funding series are not comparable: Do Ventures/NIC counts all VC into Vietnamese tech startups ($509M, 103 deals in 2025 [1]); Bain uses a narrower digital-economy definition [3]. [F·H]

---

## 1. Vietnam (VN)

### a. Formation and funding
- **AI funding by year:** $10M (12 deals) in 2023, $80M (13 deals) in 2024 and $130M (23 deals) in 2025. That is 13x growth over two years [1]. [F·H]
- **Quarterly data:** none. Only all-sector VC halves exist: $393M (H1 2025), about $116M (H2 2025) [1]. [F·M]
- **All-sector VC stage mix, 2025:** 70 Pre-A, 23 A, about 4 B, 6 C+ [1]. [F·M]
- **Named 2025 AI deals:** AI Hay, LEXengine, NamiTech, MovianAI (VinAI), Mirai Labs; seed rounds for Fastrak AI and Bootloader Studio. Vietnam-founded global startups raised a record $51M [1]. [F·H]
- **2026 deals found:** NamiTech $4M (Jan) [10]; N2TP seed (Aug) [14]; Drylab $3M seed (Oct; Singapore/San Francisco) [13]; Vucar pre-A (Nov, AI-enabled) [15]. [F·M]
- **Trend (Bain):** digital private funding still falling: $0.2B/32 deals (2025) to about $0.1B/11 deals (H1 2026) [3]. [F·M]
- **AI-native share:** about 0.6 (0.4–0.75). Method: share of ~10 named AI deals whose core product is a model or agent [1][10][13][14][15]. [E·L]

### b. Top AI startups (8–15 requested; 9 meet the bar of public evidence)

| Company | Tag | Latest round | Users / ARR | Documented model / cloud | Label |
|---|---|---|---|---|---|
| AI Hay | AI-native consumer search/chat app | Series A, $10M (2025-07, Argor); total >$18M [11] | 10M+ downloads; 100M+ queries/month [11] | Proprietary Vietnamese language engine; picked for Amazon's startup programme in 2024 [12, *stale*] | F·M |
| Zalo AI (VNG) | **Digital native** | n/a | Zalo has 77.8M MAU [16, *stale*] | Own LLM (KiLM, built from scratch, 13B parameters); GreenNode GPU cloud in Bangkok [16, *stale*] | F·M |
| FPT AI / FPT AI Factory | **Corporate** | n/a | n/a | NVIDIA Cloud Partner [17]; $200M AI factory [18, *stale*]; G42 consortium with up to $1B consumption commitments [19] | F·H |
| Viettel AI | **Corporate (state-owned)** | n/a | n/a | Fine-tunes NVIDIA Nemotron 3 Super; Viettel Solutions is an NVIDIA Cloud Partner [17] | F·H |
| NamiTech | AI-enabled CRM; FPT spin-off | $4M (2026-01; Toho Gas, TVS) [10] | n/a | n/a | F·M |
| MovianAI | VinAI spin-off | 2025 deal; reportedly bought by Qualcomm (not re-verified) | n/a | n/a | F·L |
| Drylab | AI-native lab agents | $3M seed (2026-10; Vertex Ventures, PatSnap) [13] | n/a | Not named; can deploy on customer infrastructure [13] | F·M |
| Life AI | Healthcare AI cloud | n/a | n/a | Google for Startups Accelerator SEA 2026 cohort [22] | F·M |
| Enfarm Agritech | AI crop advisory | n/a | n/a | Google for Startups Accelerator SEA 2026 cohort [22] | F·M |

**Not verified this round:** MoMo AI, Trusting Social, Got It, Cinnamon AI and VinAI's current state. I found no public documentation of their model or cloud choices (see Gaps).

### c. VCs and accelerators
- **Named AI investors:** Do Ventures (report co-author), Argor (AI Hay lead), Square Peg, AVV, Qualcomm [1][11]; TVS (NamiTech) [10]; Touchstone (N2TP) [14].
- **Other analyst's firms, active here:** Vertex (Drylab) [13]; Monk's Hill and Antler (Vucar) [15].
- **Ties to AWS, Azure, OpenAI, Anthropic or Google:** none documented. [F·L, absence of evidence]

### d. Government and sovereign AI
- **AI Law (No. 134/2025/QH15):** passed 2025-12-10, in force 2026-03-01 [57][6][7].
  - High/medium/low risk tiers; certified high-risk providers need a local presence [6].
  - Creates an AI sandbox, a national AI database and portal, and national AI compute [7].
  - **"Important" AI in essential sectors must run on national AI infrastructure** [7]. [F·H] → **Headwind** in regulated sectors; **partner channel** via Viettel or FPT [H].
  - Existing systems get 12 months; health, education and finance get 18 (to 2027-09-01) [6].
- **Digital Technology Industry Law (No. 71/2025/QH15):** AI provisions still apply [7]. → **Tailwind** (incentives).
- **Other programmes:** National AI Development Fund, compute investment, 8,000 specialist graduates a year by 2030 [3]. → **Tailwind**. [F·M]
- **NVIDIA:** FPT and Viettel are NVIDIA Cloud Partners; FPT built the Nemotron-Personas-Vietnam dataset [17]. → **Competitor** for GPU spend and startup credits.

### e. Regulation
- **Personal Data Protection Law (Law 91/2025):** in force 2026-01-01 with implementing Decree 356/2025 [8][9].
  - Cross-border transfers need an impact assessment, filed within 60 days.
  - Fines reach up to 5% of the prior year's revenue [8][9].
  - [F·H]
- **Decree 53 (data localisation):** not re-verified this round (Gap).

### f. Competition for startup workloads
- **Local GPU clouds:** FPT, Viettel and VNG's GreenNode (Bangkok cluster, Singapore/Thailand entities) [16][17]. [F·M]
- **AWS:** reaches startups via programmes, e.g. AI Hay [12].
- **Google:** no VN region [23]; Vertex Gemini served from Singapore in SEA [24]. [F·M]
- **Market share:** no public data.

### g. Talent
- 530–600k software engineers in a 1.2M+ ICT workforce [21]. [F·L]
- AI engineers are the hardest hire; pay VND 30–60M a month, about 1.5x standard engineers [20]. [F·M]

### h. Cross-border
- Singapore is the main VC investor base [1]. Global-facing startups operate offshore: Drylab (SG/SF) [13], NamiTech (Japanese investor) [10], GreenNode (SG/TH entities) [16]. [F·M]
- **Implication:** some VN AI spend bills via SG or US entities [H].

### i. Google's position
- No VN region [23]; 2 of 24 in the visible SEA 2026 accelerator cohort [22]; VN leads SEA in study-related Gemini prompts (17%) [2][3]; no publicly named VN startup customer found. [F·M]

---

## 2. Philippines (PH)

### a. Formation and funding
- **AI-specific funding:** no data by quarter, year or stage.
- **All startups:** about $120M in 2025 (DealStreetAsia) [32]; "close to 300 million" in 2026 YTD, mostly growth (Gobi) [31]. [F·L]
- **Bain digital private funding:** about $0.3B/20 deals (2025); about $0.2B/8 deals (H1 2026) [4]. [F·M]
- **Kickstart (Globe's VC arm) backs foreign AI companies:** Featherless.ai $20M (2026-05) [35]; Sprouts.ai $9M pre-A, US HQ (2026-07) [36]. [F·M]

### b. Top AI startups (fewer than 8 meet the evidence bar; this market is genuinely thin)

| Company | Tag | Evidence | Model / cloud | Label |
|---|---|---|---|---|
| Thinking Machines Data Science | Headquartered in PH; AI services and agent builder | Temus strategic investment (2026-08) [34] | **OpenAI Advanced Partner** covering PH, SG and TH; first OpenAI services partner in APAC (2025-09) [33] | F·H |
| Senti AI | Local NLP | Has raised institutional rounds, amounts undisclosed | n/a | F·L |
| NMBLR.ai | Filipino-founded enterprise AI; regional hub in Makati | Profitable; growing more than 50% a year (secondary; date not retrieved) | n/a | H |
| Featherless.ai / Sprouts.ai | Foreign companies with a PH investor | [35][36] | n/a | F·M |

### c. VCs and accelerators
- **Kickstart:** deals above [35][36]. **Gobi:** Manila office [31]. **Temus (Temasek-founded):** Thinking Machines [34]. **Foxmont, IdeaSpace:** no 2025–26 AI deals found. [F·L]
- **Ties to frontier labs and hyperscalers:** none documented.

### d. Government
- **National AI Strategy Roadmap 2.0** (DTI, 2024) [41, *stale*]; **NAICRI** (national AI research and compute centre) rolling out in 2026 [4]. → **Tailwind/partner**. [F·M]
- **No AI law enacted:** a House substitute bill merges 26 bills into a phased AI Commission under DICT [37][40]; rights-based bills pending [38][39]. → **Neutral for now**. [F·H]

### e. Regulation
- Data Privacy Act and National Privacy Commission frameworks apply; no AI-specific regime [38][4]. [F·H]

### f. Competition
- **Contact-centre AI:** PH BPOs mostly evaluate Microsoft Copilot for Service and Google CCAI for agent assist [56]. [F·L, vendor source]
- **Consumer use:** "driven by first-moving Western apps" [4]. No hyperscaler region found [23].
- **GPU capacity:** Aolani/NVIDIA plan 22,000 GPUs across MY and PH from early 2027 [2]. [F·M]

### g. Talent and the BPO workforce
- **IBPAP 2025:** IT-BPM $40.3B revenue, 1.89M FTE [27][26]; contact centre and business process services 1.68M FTE, $33.9B; buyers 65–70% North American; delivery 75–80% service providers vs 20–25% captive centres [27]. [F·H]
- **Outlook:** $42B and about 1.97M jobs targeted for 2026 [28]; 2028 upside cut to $50.5B/2.14M, downside 1.85M [30]. [F·M]

### h. Cross-border
- Thinking Machines is PH-HQ with regional offices [33]; Kickstart's AI bets are US-incorporated [36]. BPO AI spend is mostly contracted by global BPO HQs or US clients [27]. [H]

### i. Google's position
- No region; no PH startup in the visible 2026 cohort [22]; no named startup customers.
- **Demand signal:** customer-support Gemini prompts run at **nearly 3x the SEA average** in PH [4]. [F·H]

---

## 3. Thailand (TH)

### a. Formation and funding
- **AI-specific series:** none.
- **Amity:** $100M Series D (2026-03-25, EDBI lead), the largest GenAI round in SEA [49]; Krungsri Finnovate extended it to more than $100M (2026-11) [50]. [F·H]
- **Siam Digital Lending:** $7.8M Series A (2026-04-30), AI underwriting [51]. [F·M]
- **Totals:** Bangkok AI equity about $1M in 2025 through July (Tracxn) [55]; all Thai startups about $80M in 2025 [31]. [F·L] Bain digital private funding about $0.2B/21 deals in 2025, lifted by one data-centre deal [5]. [F·M]
- **Disclosed AI funding by quarter (lower bounds):** Q1 2026 ≥$100M; Q2 2026 ≥$7.8M. [F·M]

### b. Top AI startups and AI companies

| Company | Tag | Round / scale | Model / cloud | Label |
|---|---|---|---|---|
| Amity (Amity Solutions; Amity Accentix voice AI) | AI-enabled group moving to agents | Annualised revenue >$100M in 2025, mostly from European units (>75% of EBITDA); IPO targeted for 2027 [49] | Own vertical models (R&D centre in SG); no hyperscaler named [49] | F·H |
| Typhoon (SCB 10X) | **Corporate lab** | Typhoon-S is part of ThaiLLM [47] | Typhoon 2.1 is **fine-tuned from Gemma 3 12B** [48] | F·M |
| THaLLE (KBTG) | **Corporate** | Part of ThaiLLM [47] | KBTG is quoted as a customer of the Google Bangkok region [42] | F·H |
| Siam Digital Lending | AI-enabled fintech | $7.8M Series A [51] | n/a | F·M |
| Finnomena, Bitazza, Skooldio | Scale-ups | Charter members of Google's PanyaThAI programme [42] | Google | F·H |
| GreenNode TH (VNG) | GPU cloud | Bangkok GPU cluster [16, *stale*] | NVIDIA | F·M |

### c. VCs
- **Beacon VC (Kasikornbank's VC arm), 2026:** three direct deals, all non-Thai trust-infrastructure firms (Sepio, Solidus Labs, ConnectX), plus US and Chinese AI fund commitments [54]. [F·M]
- **SCB 10X** builds models (Typhoon); **Krungsri Finnovate** invested in Amity [50].
- **Signal:** Thai bank VC arms are not funding domestic AI-native startups at scale. [H]

### d. Government, sovereign AI and data centres
- **National AI Strategy:** newly endorsed; four pillars (digital sovereignty, governance, talent, industry), 12 working groups [5]. → **Tailwind**.
- **ThaiLLM (NSTDA):** 8B/30B parameters, 100B+ training tokens, runs on ThaiSC, OpenAI-compatible API [47]. → **Competitor** for government; **partner** via Gemma [48].
- **Data centres (BOI):** 2025 applications, 36 projects/THB 728B [44]; 2026-01 approvals, 7 projects/THB 96B/368 MW (True IDC 223 MW; GSA, the Gulf/Singtel/AIS JV, 120 MW) [44]; 2026-05 approvals, TikTok THB 842B (~$25B), Skyline/DAMAC 200 MW, Bridge 134 MW [46]; H1 2026 digital applications THB 1.115T [45]. [F·H]
- **Hyperscaler regions:** AWS since 2025-01-07 [43, *stale*]; Google since 2026-01-21 (~$1B) [42]. Microsoft not verified.

### e. Regulation
- **Draft AI Act (ETDA):** risk-based, extraterritorial; consultation 2026-07-09 to 08-14; enactment expected in 6–24 months [52]. [F·M]
- **Bank of Thailand AI guidelines (2025-09-12):** all financial-service providers, including third-party AI [53]. [F·H]
- **PDPA:** applies; Google markets its region as PDPA-aligned [42].

### f. Competition
- AWS and Google regions live [42][43]; GPU capacity from True IDC, GSA, GreenNode, Skyline [44][46][16].
- No documented startup model or cloud choices beyond PanyaThAI members and Typhoon on Gemma.

### g. Talent
- **ChaiyoGCP:** 110,000+ hands-on labs by Thai developers, over 70% AI-focused; target 125,000 in H1 2026 [42]. [F·H]

### h. Cross-border
- Amity: R&D centre HQ in Singapore, EDBI lead, revenue mostly European [49]. Thailand's largest AI company may bill much of its compute offshore [H].

### i. Google's position
- **Region:** asia-southeast3 (Bangkok) live [23].
- **Gemini processing:** Vertex AI generative-AI locations list Singapore as the only SEA region; **Bangkok is absent** [24]. [F·M] Launch release calls the region an "on-ramp" to AI in global regions [42].
- **Anchors:** 15 PanyaThAI charter members, plus KBTG and True [42]. No Thai startup in the visible 2026 cohort [22].

---

## 4. Questions

**Q1. Vietnam: is dedicated coverage justified?**
- **Partly.** Consumer pull (65% GenAI use, 80% in Vietnamese) [3], 530–600k engineers [21] and AI funding of $130M/23 deals in 2025 [1] all argue for it.
- **But startups alone are too small:** $130M a year raised × 15–25% spent on cloud and AI infrastructure [A] ≈ **$20–33M a year across all providers** [E·L]. The bigger pools are digital natives (VNG/Zalo, MoMo) and export-oriented Vietnamese-founded startups that often bill from SG or the US.
- **Recommendation:** pooled coverage of digital natives, export startups and partners, not a stand-alone startup team [H]. The AI Law's national-infrastructure rule favours Viettel and FPT [7].

**Q2. Philippines: does the shift from BPO to voice AI drive consumption?**
- **Pool:** contact centre and business process services, 1.68M FTE and $33.9B [27].
- **Illustrative inference estimate:** 50% of FTE on voice [A] × ~60k handled minutes per FTE a year [A] ≈ 50B minutes; × 10–25% AI-handled or assisted by FY2029 [A]; × $0.01–0.04 inference per minute [A] ≈ **$50–500M a year, midpoint about $175M** [E·L].
- **Who captures it:** probably not local startups. With 65–70% North American buyers and 75–80% service-provider delivery [27], BPO HQs and US vendors (contact-centre platforms; Copilot or CCAI [56]) take most of it; Thinking Machines is aligned with OpenAI [33]. [H]
- **Adoption evidence:** IBPAP names basic customer service as most exposed [29]; customer-support Gemini prompts run about 3x the SEA average [4]. No primary adoption rates; no funded local voice-AI startup.
- **Implication:** pursue through BPO majors' global accounts, not PH startup coverage [H].

**Q3. Thailand: data-centre buildout.**
- **Scale:** hundreds of MW and about THB 1T committed (TikTok alone ~$25B) [44][46].
- **Opportunities for Google:** regulated in-country inference for banks under BOT rules and the PDPA, **blocked today because Gemini is not served from Bangkok** [24] [F·M]; Gemma-based sovereign models such as Typhoon [48]; Amity as anchor ISV [49].
- **Risk:** startups go to GPU clouds (GreenNode, True and GSA tenants). [H]

**Q4. What replaces a VC-led motion?**
- **Corporate spin-outs and labs:** NamiTech (FPT) [10], MovianAI (VinAI) [1], Typhoon (SCB 10X), THaLLE (KBTG) [47].
- **Corporate VC arms:** Kickstart, Beacon, Krungsri [35][50][54]. **Government compute:** NAICRI, ThaiSC, Vietnam's national AI infrastructure [4][47][7].
- **Developer-led acquisition (strongest evidence):** ChaiyoGCP's 110,000+ labs [42]. **Services partners:** Thinking Machines, but with OpenAI [33].
- Google's accelerator under-indexes: 2 of 24 from these countries [22]. **Proposed motion:** labs → credits → partner-led ISV pipeline, anchored on corporate labs [H].

**Q5. Willingness to pay**
- **SEA-wide, not country-level:** 1–2% of the SEA-6 population pays for GenAI vs 3% of US households [2] [F·H]. Experience-led apps (Dola, Kimi, Doubao) are 3–3.5x cheaper per token; downloads rose from 27M to 85M in nine months [2] [F·M].
- **Country signals:** AI Hay keeps premium features free and pricing "extremely low" [12]; Amity earns most profit in Europe [49]; PH has the lowest daily use (14%) [4].
- **WTP index vs the US:** VN 0.2 (0.1–0.4), PH 0.15 (0.07–0.3), TH 0.25 (0.1–0.4). [E·L] Method: paid-penetration ratio (0.33–0.67) [2] × price-realisation 0.3–0.6 [A], adjusted for country usage depth [3][4][5]. API prices are global list prices, so WTP shows up as volume, not price.

**Q6. Language: Gemini versus alternatives**
- **SEA-HELM, updated 2026-11-24** [25] [F·H]:
  - **Thai:** Gemini 4 Carbon first (77.0); GPT-6 Astra 76.8; SEA-LION v5 75.6; Claude Opus 4.8 74.4.
  - **Vietnamese:** Gemini 3.8 Flash, Gemini 4 Hydrogen and GPT-6 Astra tie at 80.7; GLM 5.2 79.1.
  - **Tagalog:** GPT-6 Astra first (81.3); Gemini 3.1 Pro Preview 80.4; **Gemma 4 31B 78.9, best open-weights model.**
  - **Cheap tier:** Gemini 3.1 Flash-Lite scores 73.0 (Thai), 77.3 (Vietnamese), 77.5 (Tagalog).
- **Reading:** top models sit within 1–2 points, inside overlapping confidence intervals, so language quality won't separate them. Price, data residency and local-model ecosystems will (ThaiLLM, Zalo's KiLM, Viettel on Nemotron) [47][16][17]. [H] Typhoon evals, ThaiExam and VMLU not retrieved.

---

## Gaps
1. No quarterly or stage-level AI funding for any country; Tech in Asia and full DealStreetAsia reports are paywalled; Cento and NIC raw data not obtained.
2. No ARR for any startup except Amity's group revenue.
3. Not verified: MoMo AI, Trusting Social, Got It, Cinnamon AI, VinAI/VinBrain, NVIDIA's Dec-2024 Vietnam agreements, Decree 53.
4. No startup cloud share by provider; Microsoft Thailand region unverified; depa and NIA programmes not checked.
5. PH: no primary voice-AI adoption data; no funded voice-AI startups serving BPOs.
6. Unverified lead from a TNGlobal link title: "Google Labs applied AI lab in Vietnam".

## Sources
1. Do Ventures/NIC/VPCA/BCG, *Viet Nam Innovation & Private Capital Report 2026*, 2026-05-27. https://web-assets.bcg.com/cc/84/ed0559de455884b1f77e4e082f94/8pm-270526-final-vietnam-innovation-private-capital-report-2026-eng.pdf
2. Google/Temasek/Bain, *e-Conomy SEA 2026*, 2026-10-21. https://services.google.com/fh/files/misc/e_conomy_sea_2026_report.pdf
3. *e-Conomy SEA 2026: Vietnam*, 2026-11. https://services.google.com/fh/files/misc/vietnam_e_conomy_sea_2026_report.pdf
4. *e-Conomy SEA 2026: Philippines*, 2026-11. https://services.google.com/fh/files/misc/philippines_e_conomy_sea_2026_report.pdf
5. *e-Conomy SEA 2026: Thailand*, 2026-11. https://services.google.com/fh/files/misc/thailand_e_conomy_sea_2026_report.pdf
6. Baker McKenzie, Vietnam AI Law, 2026-02-24. https://www.bakermckenzie.com/en/insight/publications/2026/02/vietnam-artificial-intelligence-law-foundation-and-outlook
7. Allen & Gledhill, Vietnam AI Law in force, 2026-03-30. https://www.allenandgledhill.com/perspectives/publications/bulletins-vietnam/2026/vietnam-s-new-law-on-artificial-intelligence-risk-based-regulatory-framework-in-force-1-march-2026/
8. FPF, Vietnam data regime brief, 2026-01. https://fpf.org/wp-content/uploads/2026/01/January-2026-FPF-Issue-Brief-Making-Sense-of-Vietnams-Latest-Data-Protection-and-Governance-Regime-1.pdf
9. EY Vietnam, Decree 356/2025, 2026-03. https://www.ey.com/en_vn/technical/tax/tax-and-law-updates/legal-alert-march-2026-decree-no-356-2025-nd-cp-providing-detailed-guidance-for-implementation-of-personal-data-protection-law
10. DealStreetAsia, NamiTech raises $4m, 2026-01. https://www.dealstreetasia.com/stories/namitech-funding-469591
11. DealStreetAsia, AI Hay $10m Series A, 2025-07-02. https://dealstreetasia.com/stories/ai-hay-argor-capital-447525
12. VnExpress, AI Hay COO interview, 2025-05-11 (*stale*). https://e.vnexpress.net/news/business/vietnamese-ai-must-address-local-needs-to-compete-globally-ai-hay-coo-4884120.html
13. VietNamNet, Drylab raises $3m, 2026-10-13. https://vietnamnet.vn/en/vietnamese-founded-drylab-raises-3m-to-develop-self-improving-ai-2564385.html
14. Backscoop, N2TP raises funding, 2026-08. https://backscoop.com/startups/vietnams-n2tp-raises-funding-to-build-ai-for-scientific-research
15. VietNamNet, Vucar secures funding, 2026-11. https://vietnamnet.vn/en/vietnamese-ai-powered-used-car-startup-vucar-secures-fresh-funding-2576420.html
16. VNG, Annual Report 2024, 2025 (*stale*). https://investgame.net/wp-content/uploads/2026/02/2026-02-05-VNG_Annual_Report_2024-12-31_compressed.pdf
17. TNGlobal, FPT and Viettel join NVIDIA sovereign AI push, 2026-06-03. https://technode.global/2026/06/03/vietnams-tech-giant-fpt-viettel-join-nvidias-sovereign-ai-push/
18. VnExpress, FPT and Nvidia $200M AI factory, 2024-04 (*stale*). https://e.vnexpress.net/news/business/companies/fpt-and-nvidia-to-build-200m-ai-factory-in-vietnam-4737788.html
19. Abu Dhabi Media Office, G42 and the FPT/Viet Thai consortium, 2026-02-09. https://mediaoffice.abudhabi/en/technology/g42-signs-us1bn-agreement-with-vietnamese-consortium-to-deploy-national-ai-and-cloud-infrastructure-across-vietnam
20. VnExpress, AI engineer hiring and pay, 2026-10-08. https://e.vnexpress.net/news/tech/tech-news/vietnamese-firms-struggle-to-hire-ai-engineers-despite-salaries-50-above-other-tech-roles-5129806.html
21. e27, Vietnam's tech talent market (figures from search snippet; page fetch blocked), 2026-07-27. https://e27.co/vietnams-tech-talent-market-is-broken-and-most-companies-are-still-hiring-the-wrong-way-20260727/
22. Google for Startups Accelerator: Southeast Asia (2026 cohort), accessed 2026-12-04. https://startup.google.com/programs/accelerator/southeast-asia/
23. Google Cloud, Regions and zones, accessed 2026-12-04. https://cloud.google.com/compute/docs/regions-zones
24. Google Cloud, Vertex AI generative AI locations, updated 2026-12-04. https://cloud.google.com/vertex-ai/generative-ai/docs/learn/locations
25. AI Singapore, SEA-HELM leaderboard, data updated 2026-11-24. https://leaderboard.sea-lion.ai/
26. Philstar, IT-BPM revenues breach $40B, 2026-01-29. https://www.philstar.com/business/2026/01/29/2504140/it-bpm-revenues-breach-40-billion-mark/amp/
27. IBPAP, *Philippine IT-BPM Industry Overview 2026* (undated PDF), accessed 2026-12-04. https://admin.ibpap.org/storage/hub-resources/7Hv9U2uoLJVx2kxyRMObNm6W6L0MR57l9dZfrez7.pdf
28. SunStar, IT-BPM eyes $42B in 2026, 2026-01-05. https://www.sunstar.com.ph/cebu/it-bpm-eyes-42b-exports-near-2-million-jobs-in-2026
29. BusinessWorld, AI a "significant but manageable" threat to BPO, 2026-08-19. https://bworldonline.com/top-stories/2026/08/19/770985/ai-seen-as-significant-but-manageable-threat-to-philippine-bpo-industry/
30. BLVD, IBPAP cuts its 2028 targets (secondary), 2026. https://blvd.ph/article/ibpap-2028-forecast-bpo-workers
31. Manila Times, PH startups need more funding, 2026-11-15. https://www.manilatimes.net/2026/11/15/business/sunday-business-it/ph-startups-need-more-funding-regional-links/2470027
32. Thailand Business News (DealStreetAsia data), SEA funding of $5.4B in 2025, 2026-02-26. https://www.thailand-business-news.com/startups/289511-southeast-asia-startup-funding-hits-5-4-billion-in-2025
33. OpenAI, Thinking Machines Data Science partner page, accessed 2026-12-04; Manila Bulletin, 2025-09-16. https://openai.com/business/partners/thinking-machines-data-science/ and https://mb.com.ph/2025/09/16/thinking-machines-partners-with-openai-to-drive-ai-native-transformation-across-the-asia-pacific
34. Tribune, Temus invests in Thinking Machines, 2026-08-07. https://tribune.net.ph/2026/08/07/temus-invests-in-philippine-founded-thinking-machines
35. Manila Times, AI startup (Featherless.ai) raises $20M, 2026-05-04. https://www.manilatimes.net/2026/05/04/business/corporate-news/artificial-intelligence-startup-raises-20m/2334462
36. Incubees, Kickstart joins the Sprouts.ai $9M round, 2026-07. https://incubees.com/philippines-kickstart-ventures-join-ai-native-firm-sprout-ais-pre-series-a-9-m-funding-round/
37. Philstar, Proposed AI bill gains momentum, 2026-07-14. https://www.philstar.com/opinion/2026/07/14/2542095/proposed-ai-bill-gains-momentum-congress
38. House Bill 11007 (Yap), 2026-08-27. https://docs.congress.hrep.online/legisdocs/basic_20/HB11007.pdf
39. House Bill 10362 (Diokno et al.), 2026-07-29. https://docs.congress.hrep.online/legisdocs/basic_20/HB10362.pdf
40. UP CIDS, AI Regulation Act policy brief, 2026-07. https://cids.up.edu.ph/wp-content/uploads/2026/07/Policy_Brief_AI_Regulation_Act.pdf
41. OECD.AI, National AI Strategy Roadmap 2.0 (the roadmap is from 2024; *stale*). https://oecd.ai/en/dashboards/policy-initiatives/national-ai-strategy-roadmap-20-naisr-20
42. Google Cloud press release, Thailand region, 2026-01-21. https://www.googlecloudpresscorner.com/2026-01-21-Google-Cloud-Launches-New-Cloud-Region-in-Thailand,-Bolstering-its-Commitment-to-Advancing-the-Countrys-AI-Driven-Digital-Economy
43. AWS News Blog, Asia Pacific (Thailand) Region, 2025-01-07 (*stale*). https://aws.amazon.com/blogs/aws/announcing-the-new-aws-asia-pacific-thailand-region/
44. Nation Thailand, BOI approves THB 96bn of data-centre projects, 2026-01-15. https://www.nationthailand.com/business/tech/40061267
45. Nation Thailand, BOI first half of 2026, 2026-07-23. https://www.nationthailand.com/business/economy/40068948
46. Nation Thailand (Media OutReach), $29B approval wave, 2026-05-06. https://www.nationthailand.com/pr-news/40065898
47. Nation Thailand, ThaiLLM launched, 2026-04-20. https://www.nationthailand.com/business/tech/40065259
48. Google DeepMind Gemmaverse, Typhoon, accessed 2026-12-04. https://deepmind.google/models/gemma/gemmaverse/typhoon/
49. Amity, $100M Series D press release, 2026-03-25. https://www.amitysolutions.com/press-release/thai-tech-company-amity-announces-us-100-million-series-d
50. TNGlobal, Krungsri Finnovate invests in Amity, 2026-11-03. https://technode.global/2026/11/03/krungsri-finnovate-invests-in-thailands-ai-company-amity-series-d-funding-exceeds-100m/
51. EIN Presswire, Siam Digital Lending Series A, 2026-04-30. https://www.einnews.com/pr_news/909214080/thai-fintech-siam-digital-lending-raises-usd-7-8-million-in-series-a-funding-to-accelerate-ai-lending-in-thailand
52. Baker McKenzie, Thailand Draft AI Act, 2026-07. https://www.bakermckenzie.com/en/insight/publications/2026/07/thailand-draft-ai-act--seven-key-implications
53. Tilleke & Gibbins, BOT AI risk-management guidelines, 2025-09-24. https://www.tilleke.com/insights/thailand-issues-ai-risk-management-guidelines-for-financial-service-providers/
54. Brand Inside, Beacon VC's 2026 investments, 2026-12-01. https://brandinside.asia/?p=320344
55. Tracxn, AI startups in Bangkok, accessed 2026-12-04 (low confidence). https://tracxn.com/d/artificial-intelligence/ai-startups-in-bangkok-in-thailand/__FmLbkVpARmVF3oQWD3KONAkT2bgafjIYE8CleqChK1Q
56. Twilio (vendor blog), AI-powered agents for Philippine contact centres, undated (2026). https://www.twilio.com/en-us/blog/insights/AI-Powered-Agents-for-Contact-Centers-in-Philippines
57. VnExpress, National Assembly passes the AI Law, 2025-12-10. https://e.vnexpress.net/news/tech/vietnam-innovation/national-assembly-passes-first-ever-law-on-artificial-intelligence-4993094.html
