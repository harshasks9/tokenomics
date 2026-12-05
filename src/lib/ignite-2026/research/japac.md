# JAPAC: Microsoft vs Google in AI (Ignite 2026 study, brief `japac`)

As of 2026-12-05. Independent analysis from public sources only. Scope: Japan (JP), India (IN), Korea (KR), Singapore (SG),
Indonesia (ID), Malaysia (MY), Thailand (TH), Vietnam (VN), Philippines (PH), Australia (AU), New Zealand (NZ), and Greater
China: Hong Kong (HK), Taiwan (TW) and mainland China via 21Vianet (CN).

**Method and limits.**
- Evidence comes from about 30 web searches plus direct fetches of Microsoft Learn pages, Microsoft Source Asia releases,
  government sites and the public Azure Retail Prices API (queried 2026-12-05 for APAC regions).
- Google facts and JAPAC regulation are reused from the sibling re:Invent study
  (`src/lib/reinvent-2026/research/japac.md`, as of 2026-12-05). Those items cite the sibling's underlying URLs and are
  marked **[sib]**.
- Labels follow `SCHEMA.md`. Investment figures are vendor claims (MSFT-CLAIM / GOOGLE-CLAIM) unless stated. Period
  definitions differ (capex only vs capex plus opex), so totals are indicative.
- Ignite 2026 (17–20 Nov) produced **no JAPAC-specific announcement** in any source consulted, and no update on Microsoft
  365 Copilot in-country processing. This matches sibling `inventory-infra.md` (IG-INF-061).

---

## 0. Bottom line

1. **Microsoft's 2025–26 JAPAC capital pledges dwarf Google's, except in Malaysia.** In 16 months Microsoft announced:
   - India: US$17.5B for CY2026–29 (2025-12-09), now presented as US$20.5B including an earlier US$3B [1][2].
   - Australia: A$25B (US$18B) to end-2029 (2026-04-23) [11].
   - Japan: US$10B for 2026–29 (2026-04-03) [10].
   - Singapore: US$5.5B for 2025–29 (2026-04-01) [27].
   - Thailand: more than US$1B for 2026–28 (2026-03-31) [18].
   - Already running: Indonesia US$1.7B and Malaysia US$2.2B (2024–28) [26].

   All are MSFT-CLAIM; confidence H only that they were announced.
   - ESTIMATE: about **US$56B** of Microsoft pledges across these seven markets, against about **US$34B** for Google
     (India US$15B; Malaysia US$2B + US$15B; Thailand US$1B; Australia A$1B) [sib: 3, 4, 22, 36].
     Method: sum of headline figures, with A$ converted at 0.65–0.72 US$. Periods and scopes differ.
     Google's ¥100B Japan figure is excluded because the sibling rated it L.
   - **Korea is the exception for Microsoft:** no 2026 Microsoft Korea investment figure was found [21].
2. **Azure has more APAC regions than Google, in more countries.** Azure lists 16 generally available APAC regions,
   plus the restricted Australia Central 2. Two more are in preview: Taiwan North and Southeast Asia 3 (Johor, Malaysia)
   (FACT, H) [24]. Google has 12 [sib: 39].
   - Azure is live in Malaysia and NZ, where Google has no region, and has four Indian regions including India South
     Central (Hyderabad, GA dated 2026-08-06) [2][3][24].
   - **Google is live in Thailand and Taiwan, where Azure is not** [sib: 3, 39][24].
3. **Azure's in-country frontier AI is thinner than its region map.**
   - Foundry's Azure OpenAI models deploy in only five APAC regions: Australia East, Japan East, Korea Central,
     Southeast Asia and South India [6].
   - A current frontier model (gpt-5.6-sol) is processed in-country on pay-as-you-go only in **Australia East** [6].
   - Japan, Korea and India get GPT-5.x in-country only through **Regional Provisioned** throughput, at US$2.28–2.72 per
     PTU-hour against US$1.00 for Global [6][7].
   - No GPT-6.x model can be deployed in-country anywhere in APAC (FACT, H) [6].
4. **Microsoft now has an APAC Data Zone; Google has no APAC equivalent.**
   - Data Zone deployments keep processing "within any Asia Pacific nation" [5][6]. That is a regional bloc, not
     in-country processing.
   - The APAC zone carries GPT-6.2 Astra/Sol, GPT-6.1, GPT-5.6-sol and GPT-5.4 on pay-as-you-go at **1.2x Global**. The
     EU zone is also 1.2x; the US zone is 1.1x (FACT, H) [6][7].
   - Google's multi-region endpoints exist only for `us` and `eu`. In-country Gemini processing outside the US and EU
     requires Single Zone Provisioned Throughput [sib: 11, 47].
5. **Microsoft's Copilot sovereignty promise slipped in JAPAC.**
   - The promise (2025-11-04): in-country processing for Microsoft 365 Copilot in Australia, India and Japan by end-2025,
     and in Malaysia in 2026 [4].
   - An editor's note of 2026-04-03 changed it (FACT, H) [4]:
     - Japan moved to **2028**.
     - Australia and India were retargeted to end-2026.
     - Malaysia was dropped.
   - The Japan slip was published on the same day Microsoft announced its US$10B Japan plan [10].
   - At the roadmap's last update (2026-09-23), the Australia/India feature was still "In development", with a December
     2026 target [46].
   - Google offers Gemini Enterprise in-country locations in JP, IN and SG today (GA with allowlist) [sib: 33].
6. **Claude on Microsoft does not reach much of JAPAC.**
   - Claude in Foundry is limited to Global Standard and a **US** Data Zone [8].
   - Two subscription types are excluded: "Enterprise accounts in South Korea" and Cloud Solution Provider (CSP)
     subscriptions (FACT, H) [8].
   - Google Vertex AI commits Claude processing in Singapore [sib: 11].
7. **Microsoft wins the seat and SI channel.**
   - Infosys, TCS and Wipro each scaled Microsoft 365 Copilot past 100,000 employees by 2026-06-03, more than 300,000
     seats combined (MSFT-CLAIM; confidence H that this was announced) [44].
   - Microsoft says 94% of Nikkei 225 firms use Microsoft 365 Copilot (MSFT-CLAIM, M) [10].
   - Australia's Volume Sourcing Arrangement includes Copilot. It is a five-year whole-of-government deal led by the DTA
     (FACT, H) [16].
   - Google's largest JAPAC seat deal of the year is Tech Mahindra's 50,000 Gemini Enterprise users (2026-12-03)
     [sib: 21].
8. **Sovereign national programmes bypass both companies.**
   - Japan's GENAI trial runs domestic LLMs on SAKURA Cloud [sib: 23].
   - On Japan's Government Cloud, Azure has 0 municipalities and Google has 8 [sib: 6, 7].
   - Korea's National AI Computing Center went to a Samsung SDS consortium (Naver Cloud, Kakao, KT, Samsung Electronics),
     with 15,000+ GPUs by 2028. The agreement was signed 2026-05-11 [23].
   - Microsoft's answer is partner-run sovereignty:
     - KT Secure Public Cloud on Azure, launched 2025-11-12 [22].
     - SoftBank GPUs "through Azure" in Japan, with SAKURA only "exploring" the same [10].
     - Sovereign Public Cloud and Sovereign Private Cloud in India [1].
9. **Greater China splits three ways.**
   - **Mainland.** Microsoft is the only US hyperscaler selling OpenAI models there, through 21Vianet. ByteDance is
     reportedly on track to spend more than US$1B on Microsoft AI and cloud in 2026 (INDEPENDENT reporting of Bloomberg,
     M) [29].
   - **Hong Kong.** Microsoft kept Azure OpenAI for HK customers, processed outside HK [33][36]. Google opened the consumer
     Gemini app to HK on 2026-03-16 [34]. The Gemini API still does not list HK [sib: 27].
   - **Taiwan.** Google's region is long-standing; Azure Taiwan North is still in preview [24].
10. **In-region GPUs cost much more in APAC.** List prices for NVIDIA GB200 VMs run 15–51% above East US 2; H200 VMs run
    17–55% above it. Indonesia and Malaysia are the cheapest APAC locations. No GB300 VM is priced in any region (FACT, H) [7].

---

## 1. Microsoft investment and capacity by market

Region status is from the Azure regions list (updated 2026-11-22) [24]. Google columns reuse the sibling study [sib].

| Mkt | Microsoft commitment (date, period) | Azure regions (status) | Google regions and commitment [sib] |
|---|---|---|---|
| JP | US$10B (~¥1.6T), 2026–29, announced 2026-04-03, on top of US$2.9B (Apr 2024). SoftBank to offer its AI compute "from within the Microsoft Azure environment"; SAKURA internet "exploring". GitHub Enterprise Cloud data residency in Japan. 1M engineers by 2030 with Fujitsu, Hitachi, NEC, NTT Data and SoftBank [10] | Japan East (Tokyo/Saitama, 3 AZ), Japan West (Osaka, 3 AZ) GA | Tokyo, Osaka. Sakana investment (2026-01-23); Gemini on GDC at KDDI Osaka-Sakai (trial) |
| IN | US$17.5B, CY2026–29 (2025-12-09), "largest investment in Asia". Microsoft now cites US$20.5B including the earlier US$3B [1][2]. Sovereign Public Cloud and Sovereign Private Cloud (Azure Local) launched for India [1] | Central India (Pune), South India (Chennai), West India (Mumbai), **India South Central (Hyderabad, 3 AZ, GA 2026-08-06; launched as "strategic hub for Asia and the Global South" 2026-09-21)** [2][3][24]. H100 VMs also priced in partner regions `jioindiacentral`/`jioindiawest` [7] | Mumbai, Delhi. US$15B Visakhapatnam AI hub (Oct 2025) |
| KR | **No 2026 figure found.** KT five-year "multibillion-dollar" partnership (2024-09-29) [20] | Korea Central (Seoul, 3 AZ), Korea South (Busan) GA | Seoul |
| SG | US$5.5B, 2025–29, "on track to spend" (2026-04-01). Free Microsoft 365 Premium with Copilot for 12 months for every tertiary student (200,000+) [27] | Southeast Asia (Singapore, 3 AZ) GA | Singapore |
| ID | US$1.7B, 2024–28; reaffirmed Nov 2025 [26] | Indonesia Central (Jakarta, 3 AZ) GA 2025-05-27 [25] | Jakarta |
| MY | US$2.2B, 2024–28 [26] | Malaysia West (KL, 3 AZ) GA 2025-05; **Southeast Asia 3 (Senai/Johor) preview** [24] | **None live** ("upcoming"); US$2B + US$15B for 2027–28 (2026-11-04) |
| TH | >US$1B, 2026–28 (2026-03-31). Partners Gulf, AIS, CP Group, True/True IDC. Region first promised May 2024 [18][19] | **No region listed** [24] | **Bangkok live 2026-01-21**; US$1B. Gemini not served in-region at launch |
| VN | none found | none | none |
| PH | none found | none | none |
| AU | A$25B (US$18B) to end-2029 (2026-04-23); footprint +140%. The 2023 A$5B grew Microsoft to 29 sites in 3 regions [11][13] | Australia East, Southeast, Central GA; Central 2 restricted | Sydney, Melbourne; A$1B Digital Future Initiative |
| NZ | none new found | New Zealand North (Auckland, 3 AZ) GA [24] | **None live** (announced 2022) |
| HK | none found | East Asia (Hong Kong, 3 AZ) GA, but no Foundry OpenAI models listed there [6][24] | Hong Kong |
| TW | none found | **Taiwan North preview** (with restricted Taiwan Northwest) [24]. First announced 2020 (FACT, M, not re-verified) | Changhua (asia-east1) |
| CN | Azure operated by 21Vianet ("physically separated instance", run by Shanghai Blue Cloud) [31] | China North/East regions (21Vianet) | none |

**GPU availability (price-meter evidence; availability is an ESTIMATE).** A published list price shows that a VM SKU is
sold in a region, not that capacity is free. On 2026-12-05 the Retail Prices API showed the following for APAC regions [7].

- **GB200 (ND128isr GB200 v6).** Priced in Australia East and Southeast, Korea Central and South, South India and
  Indonesia Central. Price per VM-hour, Linux pay-as-you-go:

  | Region | US$/VM-hour | vs East US 2 |
  |---|---|---|
  | East US 2 (baseline) | 108.16 | — |
  | Korea South | 124.40 | +15% |
  | Indonesia Central | 126.54 | +17% |
  | Korea Central | 146.00 | +35% |
  | Australia East | 156.84 | +45% |
  | South India | 163.32 | +51% |

- **H200 (ND96isr H200 v5).** Priced in Japan East and West, Southeast Asia, Malaysia West, Indonesia Central, Korea
  South, and Australia East and Southeast. Prices per VM-hour:
  - East US 2: $84.80.
  - Indonesia Central and Malaysia West: $99.22.
  - Japan East: $106.00.
  - Southeast Asia: $110.24.
  - Australia East: $122.96.
  - Japan West: $131.44.
- **H100.** Priced in most APAC regions, including Central India and the Jio partner regions.
- **GB300.** No meter in any region.
- **Capacity constraint.** Microsoft says demand still exceeds supply and that some third-party capacity deliveries slipped
  (sibling `msft-strategy.md`). No APAC-specific capacity figure was found.
- **Google comparison.** Google's public TPU table lists only Tokyo (v6e) in APAC [sib: 49].

---

## 2. Where frontier models can run in-region (Foundry vs Vertex)

**Microsoft Foundry deployment types** [5][6]:

- **Global**: processing may occur in any Azure region.
- **Data Zone**: processing stays inside the US, EU or **APAC** zone.
  - APAC Data Zone deployments are offered in Australia East, Japan East, Korea Central, Southeast Asia and South India.
  - Microsoft "can add regions to either data zone without prior notice" [5].
- **Standard / Regional Provisioned**: processing stays in the customer's Azure geography.
- **Launch order.** New models arrive Global first, then Data Zone, then geography-based. Geography-based types have "no
  guaranteed availability date" [5].

Azure OpenAI availability in APAC, from Microsoft Learn (region page updated 2026-10-19; model list updated 2026-11-24)
(FACT, H) [6][9]:

| Deployment type | AU East | JP East | KR Central | SE Asia (SG) | S India |
|---|---|---|---|---|---|
| Global Standard | all current GPT-5.x/6.x incl. gpt-6.2-astra/sol (2026-11-17) | same | same | same | same, plus realtime/audio models |
| **APAC Data Zone Standard** | gpt-6.2-astra/sol, gpt-6.1-sol/terra, gpt-5.6-sol, gpt-5.4, gpt-5.4-mini, gpt-5.3-codex, gpt-5.2 | same | same | same | same |
| APAC Data Zone Provisioned | gpt-5.2, gpt-5.6-sol | same | same | same | same |
| **Standard (in-country, pay-as-you-go)** | **gpt-5.6-sol**, gpt-4.1-mini, gpt-4o | gpt-4.1-mini, gpt-4o | embeddings only | embeddings only | gpt-4.1-mini, gpt-4o, whisper |
| **Regional Provisioned (in-country, PTU)** | gpt-5, 5.1, 5.2, 5.4, 5.4-mini, **5.6-sol**, o3 | gpt-5, 5.1, 5.2, 5.4, 5.4-mini, o1, o4-mini | gpt-5, 5.2, 5.4, 5.4-mini | gpt-5.4-mini, gpt-4.x | gpt-5, 5.1, 5.4-mini |

- No Foundry OpenAI model is listed for Central India, India South Central, Japan West, Indonesia Central, Malaysia West,
  New Zealand North or East Asia (HK) [6].
- No GPT-6.x model has a Regional Provisioned listing in APAC. UAE North has gpt-6-sol [6].
- Partner models: Foundry's other directly sold models have Global and APAC Data Zone listings in APAC (for example
  Microsoft-Decision-1.1). Data Zone Provisioned for partner models is "Not available" in APAC [6].
- **Claude in Foundry** [8]:
  - Azure-hosted: Opus 5.5, Opus 5.5 Fast, Opus 5, Opus 4.8, Sonnet 5.5, Sonnet 5, Haiku 5.5 and Haiku 4.5, on Global
    Standard and a **US** Data Zone only.
  - Anthropic-hosted: Global only, and adds Fable and Mythos models.
  - Not supported: Enterprise accounts in South Korea and CSP subscriptions.
  - There is no APAC deployment option for Claude on Microsoft (FACT, H).

**Comparison with Google Vertex AI [sib: 11, 33, 47]:**

- Google commits in-country ML processing for several Gemini models:
  - Gemini 3.5 Flash in AU, IN, JP and SG.
  - Gemini 2.5 Flash in the same four, plus KR.
  - Gemini 3.8 Flash and 2.5 Pro in JP.
  - Gemini 4 Argon in SG.
- All of these require Single Zone Provisioned Throughput outside the US and EU.
- Claude on Vertex is processed in Singapore for Opus 5.5 and Sonnet 5.5.
- Google has no APAC multi-region endpoint.

**Net (ESTIMATE).** Method: who can process the newest frontier model in-country or within a regional bloc, and on what
commercial terms.

| Market | Microsoft in-country | Microsoft bloc (APAC DZ, PAYG) | Google in-country (PT required) | Edge |
|---|---|---|---|---|
| AU | gpt-5.6-sol PAYG and PTU | yes | Gemini 3.5 Flash, 2.5 Flash | **Microsoft** (only PAYG in-country frontier model in APAC) |
| JP | GPT-5.x via PTU only | yes | Gemini 3.5/3.8 Flash, 2.5 Pro | contested |
| KR | GPT-5.x via PTU only | yes | Gemini 2.5 Flash | contested; Claude blocked for Korean EA on Microsoft |
| IN | gpt-5/5.1 via PTU (South India) | yes | Gemini 3.5 Flash, Flash-Lite, 2.5 Flash | slight Google (newer model) |
| SG | gpt-5.4-mini PTU only | yes | Gemini 3.5 Flash, 4 Argon, 2.5 Flash; Claude 5.5 | **Google** |
| ID, MY, NZ, HK | none | yes, if the customer accepts APAC-wide processing | none | **Microsoft**: a residency-bounded option exists |
| TH, TW | no region | yes | none (Gemini not served in-region in TH) | neither in-country |

---

## 3. Microsoft 365 Copilot in-country processing vs Gemini Enterprise

| Country | Nov 2025 promise [4] | After 2026-04-03 editor's note [4] | Roadmap RM571886 (modified 2026-09-23) [46] | Google Gemini Enterprise in-country [sib: 33] |
|---|---|---|---|---|
| Australia | end-2025 | end-2026 | In development, GA target Dec 2026 | not listed on current page (earlier version listed `au`; conflict, M) |
| India | end-2025 | end-2026 | In development, GA target Dec 2026 | `in` (GA with allowlist) |
| Japan | end-2025 | **2028** | not on item | `asia-northeast1` (GA with allowlist) |
| Malaysia | 2026 | **not mentioned** (silently dropped) | not on item | no |
| Korea, Singapore, others | not promised | not promised | — | SG `sg` (GA with allowlist); KR no |

- **Scope.** The Nov 2025 promise covered "prompts and responses from Microsoft 365 Copilot large language models hosted
  on Azure OpenAI", processed "under normal operations" in-country. The April note re-scoped it to "local data
  inferencing" [4].
- **Ledger verdicts** (FACT, H):
  - Japan: **DELAYED** by about two years.
  - Australia and India: **DELAYED**. The Dec 2026 target is not yet shown as met.
  - Malaysia: **DEPRECATED-REPOSITIONED**. It was dropped from the list without an explicit statement.
- **Implication (HYPOTHESIS, M).** In Japan, the APAC market where Microsoft claims the deepest Copilot penetration,
  Google can offer in-country processing for agentic productivity AI about two years before Microsoft.

**Other productivity signals.**
- Microsoft 365 E7 "Frontier Suite" became GA in Korea and Hong Kong on 2026-05-01 [21][35].
- In Australia, Microsoft says Microsoft 365 with Copilot is in scope of its 2026 IRAP PROTECTED assessment. This is a
  MSFT-CLAIM; IRAP "is not a certification" [17].

---

## 4. Sovereignty and government

**Japan.**
- Azure is one of five certified Government Cloud providers [sib: 24]. Municipal adoption is AWS 1,564, OCI 461, Google 8
  and Azure 0 (INDEPENDENT, H) [sib: 6, 7].
- Microsoft's 2026 plan adds cyber cooperation with the National Cybersecurity Office and the National Police Agency, and
  puts SoftBank GPUs inside Azure [10].
- PM Takaichi called the SAKURA/SoftBank GPU access "highly significant" for "safeguarding data sovereignty" [10].
- The Digital Agency's GENAI trial for 180,000 staff uses domestic models on SAKURA, not hyperscaler models [sib: 23].

**Australia.**
- **MACS.** The Microsoft–ASD Cyber Shield dates from Oct 2023. Microsoft says it has secured 38,000+ government accounts
  and is being extended to more agencies (MSFT-CLAIM) [11].
- **MOU.** Signed with the Australian Government on 2026-06-09 [12].
- **Volume Sourcing Arrangement (VSA).** A five-year, DTA-led deal covering Copilot, M365, Azure and Dynamics, announced
  2026-02-26.
  - Microsoft says it gives "confidence for whole-of-government Copilot adoption" [16].
  - Secondary reporting gives a start date of 1 July 2026 (M).
- **2024 DTA Copilot trial** (FACT, stale-historical) [14]: 7,769 licences across about 60 agencies; 77% of users were
  optimistic and 1 in 3 used it daily.
- **GovAI Chat.** The APS AI Plan (2025-11-12) builds a government-run platform with onshore processing for every public
  servant [15].
  - Alpha trial April 2026; beta July 2026.
  - The model supplier is not disclosed (**gap**).
  - The plan also permits public ChatGPT, Claude and Gemini for information up to OFFICIAL [15].

**India.**
- Microsoft offers Sovereign Public Cloud, Sovereign Private Cloud (Azure Local, connected or disconnected) and Microsoft
  365 Local [1].
- The Ministry of Labour's e-Shram and National Career Service platforms integrate Azure OpenAI, targeting 310M+
  informal workers (MSFT-CLAIM) [1].
- No Microsoft role in IndiaAI Mission GPU supply was found (**gap**). The sibling notes IndiaAI compute is mainly
  domestic [sib].

**Korea.**
- **KT Secure Public Cloud (SPC).** Built with Microsoft on Azure, with confidential computing. Launched 2025-11-12, first
  for finance and manufacturing (INDEPENDENT, H) [22].
- **National AI Computing Center.** Awarded to a Samsung SDS-led consortium in Haenam; KT and Naver Cloud are members
  (FACT, H) [23].
  - Agreement signed 2026-05-11; 15,000+ GPUs by 2028.
  - Neither Microsoft nor Google is a member.
- CSAP status of Azure or KT SPC for the public sector: **gap**.

**Singapore.**
- GovTech's whole-of-government LaunchPad was built on Azure OpenAI (MSFT-CLAIM) [28].
- A 2026 GovTech presentation lists MS Copilot, Claude, ChatGPT and Gemini as "productivity surfaces". This suggests a
  multi-vendor posture (FACT, M) [28].

**Hong Kong.**
- After OpenAI's API curbs, Microsoft said in 2024 there was "no change to our Azure OpenAI service offerings in Hong
  Kong" (INDEPENDENT, M) [33].
- City University of Hong Kong lists Azure OpenAI as a staff service (FACT, H) [36].

---

## 5. Partnerships and local models

| Market | Microsoft | Google [sib unless cited] |
|---|---|---|
| JP | SoftBank and SAKURA (GPUs through Azure) [10]. NTT DATA **tsuzumi 2 on Foundry from 2026-05-20**: evaluation/verification purpose, managed compute, no tuning; production use expected on NTT DATA private environments (FACT, H) [38]. tsuzumi v1 on Models-as-a-Service from 2024-11-20 [39]. SoftBank's frontier alignment is with OpenAI (not re-verified) | Sakana partnership and investment; KDDI GDC sovereign Gemini; NTT DATA co-marketing Gemini for Healthcare |
| IN | Cognizant, Infosys, TCS and Wipro "Frontier Firms" (2025-12-11), 200,000+ Copilot licences, rising to 300,000+ across Infosys, TCS and Wipro by 2026-06-03. Wipro reports >95% and Infosys >91% monthly active usage (MSFT-CLAIM) [44][45]. **Sarvam-105B in Foundry (2026-03-30)**, English plus 22 Indian languages [37]. Reliance Jio partner regions carry Azure GPU SKUs [7] | Tech Mahindra 50,000 Gemini Enterprise (2026-12-03); US$15B Vizag hub with Airtel/AdaniConneX (not re-verified). Sarvam on Vertex: **not found** [48] |
| KR | KT: SPC, M365 Copilot internally, AX centre [20][21][22]. Hyundai Department Store's Azure OpenAI assistant "HEYDI" (80,000 uses/month); Hyundai AutoEver on GitHub Copilot (MSFT-CLAIM) [21] | SK Telecom–Anthropic, Naver HyperCLOVA X on Naver Cloud (not re-verified); Upstage/EXAONE on Bedrock (old versions) |
| SEA | Thai region partners Gulf, AIS, CP and True [18]. No SEA local model found in Foundry (gap) | **SEA-LION v4 built on Gemma 3 27B with Vertex Training Clusters support** (GOOGLE-CLAIM, M) [47]. Gemma as base for regional models [sib] |
| AU/NZ | MACS, VSA [11][16] | no sovereign model programme in either market |

**Pattern (HYPOTHESIS, M).**
- Microsoft *distributes* local models through the Foundry catalogue (Sarvam, tsuzumi). It *monetises* local champions
  through telco and SI partnerships (KT, SoftBank, the Indian IT majors).
- Google *seeds* local models (Gemma behind SEA-LION; Sakana) and offers on-premises Gemini through telcos (KDDI).
- National flagship programmes (GENAI on SAKURA, Korea's National AI Computing Center, IndiaAI) run on domestic clouds in
  all three markets.
- Neither company's catalogue was found to carry Sarashina, PLaMo, EXAONE, HyperCLOVA X or Krutrim as first-party
  serverless models. This is a **gap**: the catalogues were not checked exhaustively.

---

## 6. Enterprise buying patterns and pricing

**Channel.**
- Claude in Foundry is not available on CSP subscriptions [8]. This matters wherever SMB and mid-market customers buy
  Microsoft through CSP resellers. That pattern is common in JAPAC, but no country-level EA/CSP split was found (**gap**).
- Korean EA accounts are also excluded from Claude in Foundry [8]. HYPOTHESIS (not verified): the cause is how Korean EA
  contracts are billed through Azure Marketplace.

**Copilot seat price, Japan.**
- Microsoft 365 Copilot Business lists at **¥3,148** per user-month (annual, ex-tax), discounted to **¥2,698** (FACT, M) [40].
  - The USD equivalents are $21 list and $18 promo, for 1–300 seats. The promo runs to 2026-12-31.
  - ESTIMATE: ¥3,148 / $21 ≈ ¥150 per US$, close to the market rate. No Japan-specific discount beyond the global
    promotion was found.
- New "with Copilot" suites from 2026-07-01: Business Standard with Copilot $23.50; Business Premium with Copilot $32 [40].
- Enterprise Microsoft 365 Copilot prices in JPY and INR were not verified (**gap**).
- Google comparison (sibling `pricing.md`): Workspace Business Standard ($14) includes Gemini. The Microsoft equivalent,
  Business Standard plus Copilot Business, lists at $35.

**Workspace position.** Japanese groupware surveys put Microsoft first and Google third (INDEPENDENT, M):

| Survey | Sample | Microsoft | Cybozu | Google Workspace | Source |
|---|---|---|---|---|---|
| BOXIL, Jun 2025 | 1,704 | 14.72% | 12.86% | 7.21% | [42] |
| PIGNUS, Jul 2024 | 3,558 | 25.21% | 14.67% | 9.0% | [43] |

No comparable public data was found for India or Indonesia (**gap**).

**Developers (GitHub, Microsoft-owned).**
- India (FACT/MSFT-CLAIM, H) [41]:
  - 21.9M+ developers, after adding 5.2M in a year (about 14% of all new accounts).
  - Projected to reach 57.5M by 2030.
  - Now the largest open-source contributor base.
- Korea: 2.72M developers (GitHub Innovation Graph, cited by Microsoft Korea) [21].
- Other country counts were not retrieved (**gap**).

**Model token pricing in APAC.** Azure Retail Prices API, short-context, per 1M input / output tokens (FACT, H) [7]:

| Model | Global | APAC Data Zone | US Data Zone |
|---|---|---|---|
| gpt-6.2-astra | $8.00 / $40.00 | **$9.60 / $48.00** (1.2x) | $8.80 / $44.00 (1.1x) |
| gpt-6.2-sol | $2.00 / $10.00 | $2.40 / $12.00 | — |
| gpt-5.6-sol | $4.00 / $20.00 | $4.80 / $24.00 | — |

- The Southeast Asia input meter for gpt-5.6-sol shows $4.40, an anomaly.
- Provisioned throughput per PTU-hour:

  | Deployment | US$/PTU-hour |
  |---|---|
  | Global | 1.00 |
  | APAC Data Zone | 1.20 |
  | Regional: Australia East | 2.28 |
  | Regional: South India | 2.28 |
  | Regional: Japan East | 2.46 |
  | Regional: Korea Central | 2.46 |
  | Regional: Southeast Asia | 2.72 |

- ESTIMATE of the minimum entry cost for in-Japan GPT-5.x: 50 PTU × $352 monthly reservation ≈ **$17,600/month**. The
  Global minimum is 15 × $260 = $3,900/month. Reservation prices and minimums are from sibling `pricing.md`.
- Google's Vertex premium for non-global endpoints is +10% [sib pricing]. In-country processing on Vertex still requires
  Provisioned Throughput.

---

## 7. Greater China specifics

**Mainland (21Vianet).**
- Azure in China is operated by Shanghai Blue Cloud (21Vianet). Microsoft's stated goal is to "match service availability
  in Azure" [31]. The Learn page has no Azure OpenAI model table for China (**gap**).
- June 2026 reporting of a Bloomberg story (INDEPENDENT, M) [29][30]:
  - Microsoft sells OpenAI models through Azure in China.
  - ByteDance is its largest customer and is on track to spend more than US$1B in 2026.
  - Anthropic and OpenAI do not sell directly in China.
- Google has no cloud presence on the mainland.
- HYPOTHESIS: this business is exposed to US export-control or political action. For Google it is a reputational lever,
  not a competitive gap.

**China AI staff.**
- In May 2024 the WSJ reported that Microsoft offered relocation to 700–800 China-based staff, mostly in machine learning
  and cloud. Destinations were the US, Ireland, Australia and NZ (INDEPENDENT, H; stale-historical) [32].
- Microsoft called it "an optional internal transfer opportunity with a subset of employees" [32].
- No 2025–26 follow-up (lab closures, further moves) was verified (**gap**).

**Hong Kong.**
- Microsoft: Azure OpenAI continues for HK customers, deployed outside HK [33][36]. Microsoft 365 E7 has been GA in HK
  since 2026-05-01 [35].
- Google: the consumer Gemini app opened to all HK users on 2026-03-16 [34]. The developer API page still excludes HK
  [sib: 27].
- Anthropic excludes HK [sib: 26].
- Net: Microsoft is the only one of the two with an enterprise frontier-model route.

**Taiwan.**
- Azure Taiwan North is in preview [24]; Google's Changhua region is live [sib: 39].
- Neither offers in-country processing for frontier models.

---

## 8. Market-by-market verdict

| Market | Microsoft advantage (evidence) | Google advantage (evidence) | Contested (evidence) | Net call (confidence) |
|---|---|---|---|---|
| JP | Productivity incumbency: "94% of Nikkei 225" use M365 Copilot (MSFT-CLAIM) [10]; M365 leads groupware surveys [42] | In-country Gemini Enterprise and Gemini processing today, while Copilot local inferencing slipped to **2028** [4][sib: 33] | Sovereign compute: SoftBank GPUs in Azure [10] vs Gemini on KDDI GDC [sib: 19]; government prefers domestic LLMs on SAKURA [sib: 23] | **Microsoft (seats); Google opening on residency** (M) |
| IN | 300,000+ Copilot seats at Infosys/TCS/Wipro [44]; US$17.5B + Hyderabad region [1][2] | Newer in-country Gemini (3.5 Flash) vs Microsoft GPT-5/5.1 PTU-only [6][sib: 11] | Copilot local inferencing due Dec 2026, still "In development" [46] | **Microsoft** (M) |
| KR | KT alliance: SPC on Azure, KT on M365 Copilot [21][22] | Claude in Foundry excludes Korean EA accounts [8]; Gemini 2.5 Flash in-KR [sib: 11] | National AI Computing Center went to Samsung SDS consortium, neither hyperscaler [23] | **Microsoft (via KT), weak** (L–M) |
| SG | US$5.5B; GovTech LaunchPad on Azure OpenAI [27][28] | In-SG processing for Claude 5.5 and Gemini; Gemini Enterprise `sg` [sib: 11, 33]; SEA-LION v4 on Gemma [47] | GovTech lists Copilot, Claude, ChatGPT and Gemini [28] | **Contested, Google ahead on in-country AI** (M) |
| ID | Indonesia Central live with GB200/H200 priced at lowest APAC premium [7][25] | — | Both have Jakarta regions; neither serves frontier models in-country [6][sib] | **Contested** (L–M) |
| MY | Malaysia West live; SEA 3 (Johor) in preview [24] | US$15B pledge for 2027–28 [sib: 4] | Copilot in-country promise for MY dropped [4] | **Microsoft now** (M) |
| TH | >US$1B pledge [18] | **Bangkok region live**; Azure has none [sib: 3][24] | Gemini not served in-region [sib: 3] | **Google (infrastructure)** (M) |
| VN / PH | — | — | No region from either; no evidence | **Neither / gap** (L) |
| AU | A$25B; whole-of-government VSA incl. Copilot; only APAC PAYG in-country frontier model (gpt-5.6-sol) [6][11][16] | — | GovAI Chat (government-run, supplier undisclosed) [15] | **Microsoft** (H) |
| NZ | New Zealand North live [24] | Google Auckland pending since 2022 [sib: 5] | No Foundry OpenAI models in NZ North [6] | **Microsoft** (M–H) |
| HK | Azure OpenAI maintained for HK customers [33][36] | Consumer Gemini app opened 2026-03-16 [34] | API and enterprise routes restricted for Google and Anthropic [sib: 26, 27] | **Microsoft** (M) |
| TW | — | Changhua region live vs Azure Taiwan North preview [24][sib: 39] | No in-country frontier models from either | **Google (infrastructure)** (M) |
| CN | Sells OpenAI models via 21Vianet; ByteDance >US$1B [29] | — | Geopolitical exposure | **Microsoft (unique, high-risk)** (M) |

---

## 9. Implications for a Google response (all HYPOTHESIS)

1. **Japan residency window (2026–28).**
   - Microsoft cannot process Copilot prompts in Japan until 2028 [4].
   - Google could lead with regulated Japanese accounts (finance, public sector, healthcare), offering Gemini Enterprise
     `asia-northeast1`, KDDI's on-premises Gemini and Sakana.
   - It could also publish a dated Japan residency commitment for the agentic features that are global-only today
     (Grounding, the Gemini 4 family) [sib: 33].
2. **Match the APAC Data Zone without the 20% markup.**
   - Microsoft now offers pay-as-you-go processing bounded to APAC, at 1.2x Global [6][7].
   - Google has only `us` and `eu` multi-regions, and requires Provisioned Throughput for in-country processing outside
     them [sib: 11, 47].
   - An `asia` multi-region at +10% would undercut Microsoft and remove the PT barrier for mid-market customers.
3. **Lower the in-country PT entry cost.** Microsoft's in-Japan GPT-5.x starts at about $17,600/month (ESTIMATE). A smaller
   Single Zone PT minimum in JP, IN, AU and SG would make Google the cheaper sovereign option.
4. **Use Microsoft's Claude gaps.**
   - Claude in Foundry excludes Korean EA accounts and CSP subscriptions, and has no APAC option [8].
   - Google already commits Claude processing in Singapore [sib: 11].
   - Extending Claude-on-Vertex residency to JP, KR, AU and IN, and making it resellable, would target that gap.
5. **India SI channel.**
   - Microsoft holds 300,000+ Copilot seats across three of the four largest Indian IT firms [44]. Google has Tech
     Mahindra [sib: 21].
   - A "Client Zero" offer to HCLTech, Cognizant or LTIMindtree, plus INR pricing, would contest the channel where
     Microsoft is entrenched.
6. **Turn live regions into in-country AI.**
   - Thailand and Taiwan are the only markets in scope where Google has a live region and Azure does not [24].
   - Serving Gemini in-region in Bangkok (not served there today [sib: 3]) and in Changhua would turn that infrastructure
     lead into an AI lead.
   - Opening the pending NZ and Malaysia regions would remove Microsoft's corresponding leads.
7. **Local models as a wedge.**
   - Microsoft distributes Sarvam-105B and tsuzumi 2 in Foundry [37][38]. Google could list them, along with Gemma-based
     regional models such as SEA-LION, in Model Garden with managed in-region serving.
   - Google could also bid to supply models or tooling to national compute programmes (Korea's Samsung SDS consortium,
     Japan's GENAI). Microsoft has won neither.
8. **Korea.**
   - Korea is the least-defended Microsoft market in North Asia: no 2026 Microsoft investment, no Copilot residency plan,
     and Claude restrictions.
   - KT is Microsoft's anchor. Naver and Samsung SDS are aligned with neither company.

---

## 10. Gaps

- No country-level share data for Azure vs Google Cloud in any JAPAC market; no EA vs CSP split by country.
- The model supplier for Australia's GovAI Chat; Singapore's public-service Copilot licence decision.
- Korea CSAP status for Azure or KT SPC; any Microsoft role in IndiaAI.
- Whether Australia/India Copilot local inferencing reached GA in December 2026 (roadmap last seen 2026-09-23).
- The Azure OpenAI model list for 21Vianet China regions (not on Learn); Microsoft China staffing changes in 2025–26.
- Enterprise Microsoft 365 Copilot prices in JPY, INR, KRW and AUD; regional discounts beyond the global SMB promo.
- GitHub developer counts for JP, ID, AU and SG (Octoverse country tables not retrieved).
- Whether local models (Sarashina, PLaMo, EXAONE, HyperCLOVA X, Krutrim, SEA-LION) are in the Foundry or Model Garden
  catalogues: not checked exhaustively.
- Actual Azure GPU capacity by APAC region (as opposed to list-price meters); Google TPU coverage beyond Tokyo.
- Vietnam and Philippines: no Microsoft or Google investment or region evidence gathered.
- The original announcement date (2020) of Microsoft's Taiwan region was not re-verified.

---

## Sources

1. Microsoft invests US$17.5 billion in India to drive AI diffusion at population scale. Microsoft Source Asia. https://news.microsoft.com/source/asia/2025/12/09/microsoft-invests-us17-5-billion-in-india-to-drive-ai-diffusion-at-population-scale/ (2025-12-09)
2. AI ambition into action: Microsoft … establishes India South Central region as a strategic hub for Asia and Global South. Microsoft Source Asia. https://news.microsoft.com/source/asia/2026/09/21/ai-ambition-into-action-microsoft-brings-ai-ready-capabilities-across-its-india-cloud-infrastructure-establishes-india-south-central-region-as-a-strategic-hub-for-asia-and-global-south/ (2026-09-21)
3. Microsoft brings fourth India cloud region online in Hyderabad. Unite.AI. https://www.unite.ai/microsoft-brings-fourth-india-cloud-region-online-in-hyderabad/ (2026-08)
4. Microsoft offers in-country data processing to 15 countries … for Microsoft 365 Copilot (with editor's note of 2026-04-03). Microsoft 365 Blog. https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/ (2025-11-04; updated 2026-04-03)
5. Understanding deployment types in Microsoft Foundry Models. Microsoft Learn. https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/deployment-types (updated 2026-08-12)
6. Region availability for Foundry Models sold by Azure. Microsoft Learn. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability (updated 2026-10-19)
7. Azure Retail Prices API (queries for japaneast, australiaeast, koreacentral, southeastasia, southindia, eastus2, swedencentral; Foundry Models and Virtual Machines). Microsoft. https://prices.azure.com/api/retail/prices (accessed 2026-12-05)
8. Compare hosting options for Claude models in Microsoft Foundry. Microsoft Learn. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison (updated 2026-11-24)
9. Foundry Models sold by Azure. Microsoft Learn. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure (updated 2026-11-24)
10. Microsoft deepens its commitment to Japan with $10 billion investment in AI infrastructure, cybersecurity, and workforce. Microsoft Source Asia. https://news.microsoft.com/source/asia/2026/04/03/microsoft-deepens-its-commitment-to-japan-with-10-billion-investment-in-ai-infrastructure-cybersecurity-workforce/ (2026-04-03)
11. Microsoft deepens commitment to Australia with A$25 billion investment in AI infrastructure, security, and skills. Microsoft Source Asia. https://news.microsoft.com/source/asia/2026/04/23/investing-in-australias-ai-future/ (2026-04-23)
12. Microsoft and Australian Government deepen collaboration to strengthen nation's digital and economic resilience. Microsoft Source Asia. https://news.microsoft.com/source/asia/2026/06/09/microsoft-au-government-resiliency-mou/ (2026-06-09; search result, not fetched)
13. Microsoft announces A$5 billion investment in computing capacity and capability. Microsoft Australia. https://news.microsoft.com/en-au/features/microsoft-announces-a5-billion-investment-in-computing-capacity-and-capability-to-help-australia-seize-the-ai-era/ (2023-10-24; stale, historical)
14. Evaluation of the whole-of-government trial of Microsoft 365 Copilot. Digital Transformation Agency. https://www.digital.gov.au/initiatives/copilot-trial (2024-10-23; stale, historical)
15. GovAI Chat alpha trial now open; Whole of government AI plan released. Department of Finance. https://www.finance.gov.au/about-us/news/2026/govai-chat-alpha-trial-now-open-sign-now (2026) and https://ministers.finance.gov.au/financeminister/media-release/2025/11/12/whole-government-ai-plan-released (2025-11-12)
16. Enabling the next phase of digital government in Australia (Volume Sourcing Arrangement). Microsoft Source Asia. https://news.microsoft.com/source/asia/2026/02/26/enabling-the-next-phase-of-digital-government-in-australia/ (2026-02-26)
17. Now Available: 2026 Independent IRAP Assessments of Microsoft's Azure, Dynamics365 and Microsoft 365. Microsoft Source Asia. https://news.microsoft.com/source/asia/2026/03/26/irap-au-2026/ (2026-03-26); Copilot blueprint overview, Microsoft Learn. https://learn.microsoft.com/compliance/anz/blueprint-copilot-overview (accessed 2026-12-05; search result)
18. Microsoft Deepens Thailand Partnership with more than US$1 billion Investment. Microsoft Source Asia. https://news.microsoft.com/source/asia/2026/03/31/microsoft-deepens-thailand-partnership-with-more-than-us1-billion-investment-spanning-technology-trust-and-talent/ (2026-03-31)
19. Microsoft announces landmark strategic commitment to accelerate Thailand's AI-powered growth. Microsoft Source Asia. https://news.microsoft.com/source/asia/2025/11/18/microsoft-announces-landmark-strategic-commitment-to-accelerate-thailands-ai-powered-growth-and-inclusive-innovation/ (2025-11-18); Microsoft announces Thai datacenter region, Hürriyet Daily News. https://www.hurriyetdailynews.com/microsoft-announces-thai-datacenter-region-ai-training-193006 (2024-05; stale, historical)
20. KT Corporation and Microsoft take 'giant step' to accelerate AI innovation in Korea. Microsoft Source Asia. https://news.microsoft.com/source/asia/2024/09/28/kt-corporation-and-microsoft-take-giant-step-to-accelerate-ai-innovation-in-korea-2/ (2024-09-29; stale, historical)
21. 마이크로소프트, 대한민국을 '글로벌 AI 허브'로 (AI Tour Seoul). Microsoft Source Asia (Korean). https://news.microsoft.com/source/asia/2026/03/26/%EB%A7%88%EC%9D%B4%ED%81%AC%EB%A1%9C%EC%86%8C%ED%94%84%ED%8A%B8-%EB%8C%80%ED%95%9C%EB%AF%BC%EA%B5%AD%EC%9D%84-%EA%B8%80%EB%A1%9C%EB%B2%8C-ai-%ED%97%88%EB%B8%8C/?lang=ko (2026-03-26)
22. KT, MS 협업으로 국내 특화 '시큐어 퍼블릭 클라우드' 출시. Herald Corp. https://www.heraldk.com/article/2025111116092840322 (2025-11-11); 보안뉴스. https://m.boannews.com/html/detail.html?idx=140299 (2025-11)
23. 국가 AI컴퓨팅센터 민간참여자로 '삼성SDS 컨소시엄' 확정. MTN. https://news.mtn.co.kr/news-detail/2026051116505976891 (2026-05-11); Daum/News1. https://v.daum.net/v/20260511184501169 (2026-05-11)
24. List of Azure Regions. Microsoft Learn. https://learn.microsoft.com/en-us/azure/reliability/regions-list (updated 2026-11-22)
25. Microsoft opens its first cloud region in Indonesia. Microsoft Source Asia. https://news.microsoft.com/source/asia/2025/05/27/microsoft-opens-indonesia-central/?lang=id (2025-05-27)
26. Microsoft's commitment to supporting cloud infrastructure demand in Asia (Indonesia, Malaysia). Azure Blog. https://azure.microsoft.com/en-us/blog/microsofts-commitment-to-supporting-cloud-infrastructure-demand-in-asia/ (2025-05); Microsoft expands AI infrastructure in Indonesia. https://news.microsoft.com/source/asia/2025/11/25/microsoft-expands-ai-infrastructure-and-cloud-services-in-indonesia-empowering-more-organizations-to-innovate-locally/ (2025-11-25)
27. Microsoft announces $5.5 billion spend and new Microsoft Elevate programs … Singapore. Microsoft Source Asia. https://news.microsoft.com/source/asia/2026/04/01/microsoft-announces-5-5-billion-spend-and-new-microsoft-elevate-programs-to-support-every-tertiary-student-educator-and-nonprofit-to-power-singapores-ai-future/ (2026-04-01)
28. GovTech's LaunchPad ignites AI innovation across Singapore's Public Sector. Microsoft Singapore. https://news.microsoft.com/en-sg/?p=33179 (date not shown; search result); GovTech IE 2026 AI Presentation. GovTech. https://isomer-user-content.by.gov.sg/85/b5112a0f-b943-426b-a35a-e877d414349d/GovTech%20IE%202026_AI%20Presentation%20(Chang%20Sau%20Sheong).pdf (2026; search result)
29. Microsoft is OpenAI's China reseller (citing Bloomberg). Verse Studio / Control Plane. https://buttondown.com/versestudio/archive/microsoft-is-openai-s-china-reseller/ (2026-06-21)
30. Microsoft Azure China offers Chinese businesses a loophole to OpenAI's departure. Tom's Hardware. https://www.tomshardware.com/tech-industry/artificial-intelligence/microsoft-azure-china-offers-chinese-businesses-a-loophole-to-openais-departure (2024; search result, not fetched)
31. Service availability and roadmaps for Azure in China. Microsoft Learn. https://learn.microsoft.com/en-us/azure/reliability/sovereign-cloud-china (updated 2026-11-04)
32. Microsoft asks some China staff to relocate. The Register. https://www.theregister.com/2024/05/17/microsoft_china_staff_relocate/ (2024-05-17); SiliconANGLE. https://siliconangle.com/2024/05/16/microsoft-offers-overseas-transfers-china-based-cloud-ai-staff-amid-geopolitical-tensions/ (2024-05-16) (stale, historical)
33. Microsoft maintains AI services in Hong Kong, as OpenAI curbs API access from China. South China Morning Post. https://www.scmp.com/tech/big-tech/article/3268233/microsoft-maintains-ai-services-hong-kong-openai-curbs-api-access-china (2024-07; search result, stale)
34. Google to open Gemini to all users in Hong Kong. Caixin Global. https://www.caixinglobal.com/2026-03-17/google-to-open-gemini-to-all-users-in-hong-kong-102423987.html (2026-03-17)
35. From AI experiments to Frontier Success: Microsoft Brings Agentic AI to Hong Kong Organizations. Microsoft Source Asia. https://news.microsoft.com/source/asia/2026/04/22/from-ai-experiments-to-frontier-success-microsoft-brings-agentic-ai-to-hong-kong-organizations/ (2026-04-22; search result)
36. Microsoft Azure OpenAI (service page). City University of Hong Kong. https://www.cityu.edu.hk/its/services-facilities/list-of-services-facilities/m/microsoft-azure-openai (updated 2026-06; search result)
37. Now in Foundry: NVIDIA Nemotron 3 Super, IBM Granite 4.0 … Sarvam-105B. Microsoft Foundry Blog. https://techcommunity.microsoft.com/t5/microsoft-foundry-blog/now-in-foundry-nvidia-nemotron-3-super-120b-a12b-ibm-granite-4-0/ba-p/4506917 (2026-03-30)
38. Microsoft Azure上で「tsuzumi 2」の提供開始. NTT DATA. https://www.nttdata.com/global/ja/news/topics/2026/052001 (2026-05-20)
39. Microsoft Azure上でNTT版LLM「tsuzumi」を2024年11月20日に提供開始. NTT DATA. https://www.nttdata.com/global/ja/news/topics/2024/112000 (2024-11-20; stale, historical)
40. Microsoft 365 additional services plans and pricing (Japan). Microsoft. https://www.microsoft.com/ja-jp/microsoft-365/business/additional-services-plans-and-pricing (accessed 2026-12-05, via search); Introducing Microsoft 365 Copilot Business. Windows Blog Japan. https://blogs.windows.com/japan/2025/12/11/introducing-microsoft-365-copilot-business-empowering-small-and-medium-businesse/ (2025-12-11); Advancing Microsoft 365: new capabilities and pricing update. https://blogs.windows.com/japan/2025/12/05/advancing-microsoft-365-new-capabilities-and-pricing-update/ (2025-12-05)
41. Octoverse: A new developer joins GitHub every second. GitHub Blog. https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/ (2025-10-28); GitHub projects India to have over 57.5 million developers by 2030. Business Standard. https://www.business-standard.com/industry/news/github-india-57-million-developers-2030-ai-growth-125102801381_1.html (2025-10-28)
42. グループウェアのシェア・市場規模. BOXIL Magazine. https://boxil.jp/mag/a7630/ (2025)
43. グループウェア、「Microsoftシリーズ」「サイボウズOffice」「Google Workspace」がシェア上位に【PIGNUS調べ】. Web担当者Forum. https://webtan.impress.co.jp/n/2024/07/15/47329 (2024-07-15; stale)
44. Infosys, TCS and Wipro scale Microsoft 365 Copilot to over 300,000 employees. Microsoft Source Asia. https://news.microsoft.com/source/asia/2026/06/03/infosys-tcs-and-wipro-scale-microsoft-365-copilot-to-over-300000-employees (2026-06-03)
45. Cognizant, Infosys, TCS and Wipro emerge as Frontier Firms with Microsoft. Microsoft Source Asia. https://news.microsoft.com/source/asia/2025/12/11/cognizant-infosys-tcs-and-wipro-emerge-as-frontier-firms-with-microsoft-deploying-copilot-and-agentic-ai-across-the-enterprise/ (2025-12-11)
46. RM571886 – Microsoft Copilot (Microsoft 365): Local inferencing (Microsoft 365 Roadmap mirror). mc.merill.net. https://mc.merill.net/message/RM571886 (modified 2026-09-23)
47. SEA-LION v4 (Gemmaverse). Google DeepMind. https://deepmind.google/models/gemma/gemmaverse/sea-lion-v4/ (2025; search result, not fetched)
48. Indian AI lab Sarvam's new models are a major bet on open-source AI. TechCrunch. https://techcrunch.com/2026/02/18/indian-ai-lab-sarvams-new-models-are-a-major-bet-on-the-viability-of-open-source-ai/ (2026-02-18; search result)

**Reused from the sibling re:Invent study ([sib: n] = that file's source n; URLs below):**
- [sib: 3] Google Cloud Thailand region. https://www.googlecloudpresscorner.com/2026-01-21-Google-Cloud-Launches-New-Cloud-Region-in-Thailand,-Bolstering-its-Commitment-to-Advancing-the-Countrys-AI-Driven-Digital-Economy (2026-01-21)
- [sib: 4] Google US$15B Malaysia. https://www.googlecloudpresscorner.com/2026-11-04-Google-Announces-Digital-Infrastructure-Expansion-Local-Jobs-Water-Replenishment-and-Clean-Energy-Initiatives-with-US-15-Billion-Malaysia-Investment (2026-11-04)
- [sib: 5] Google NZ region announcement. https://blog.google/intl/en-nz/company-news/2022_08_bringing-our-first-cloud-region-to-nz/ (2022-08)
- [sib: 6, 7] Japan Government Cloud provider counts. https://www.itmedia.co.jp/business/articles/2606/17/news021.html (2026-06-17); https://www.issoh.co.jp/md/column/16643 (2026)
- [sib: 11] Vertex AI data residency. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency (accessed 2026-12-05)
- [sib: 19, 20] KDDI Osaka-Sakai DC and Gemini on GDC trial. https://newsroom.kddi.com/english/news/detail/kddi_nr-916_4323.html ; https://newsroom.kddi.com/english/news/detail/kddi_nr-1103_4634.html (2026)
- [sib: 21] Tech Mahindra and Google Cloud expand partnership. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises (2026-12-03)
- [sib: 22] Google US$15B India AI hub (in SiliconANGLE). https://siliconangle.com/2025/12/10/amazon-invest-35b-india-2030-focus-ai-logistics/ (2025-12-10)
- [sib: 23] Digital Agency GENAI domestic LLMs on SAKURA. https://www.digital.go.jp/en/news/7eef939d-1c58-4229-b210-7b5adc9af590 (c. 2026-07-10)
- [sib: 24] SAKURA Government Cloud certification (five certified providers). https://internet.watch.impress.co.jp/docs/news/2097089.html (2026-03)
- [sib: 26] Anthropic supported countries. https://www.anthropic.com/supported-countries (accessed 2026-12-05)
- [sib: 27] Gemini API available regions. https://aistudio.google.com/docs/available-regions (accessed 2026-12-05)
- [sib: 33] Gemini Enterprise locations. https://docs.cloud.google.com/gemini/enterprise/docs/locations (accessed 2026-12-05)
- [sib: 36] Google Australia blog (A$1B DFI). https://blog.google/intl/en-au/ (accessed 2026-12-05)
- [sib: 39] Google Cloud locations. https://cloud.google.com/about/locations (updated 2026-03-27)
- [sib: 47] Vertex generative AI locations. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations (accessed 2026-12-05)
- [sib: 49] TPU regions and zones. https://docs.cloud.google.com/compute/docs/regions-zones/tpu-regions-zones (accessed 2026-12-05)
- [sib pricing] Vertex non-global +10%; Workspace prices: `src/lib/ignite-2026/research/pricing.md` sources [23] and [30]; https://cloud.google.com/vertex-ai/generative-ai/pricing (accessed 2026-12-05)
