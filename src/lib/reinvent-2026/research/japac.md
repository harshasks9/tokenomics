# JAPAC: AWS vs Google Cloud in AI (re:Invent 2026 study, brief `japac`)

As of 2026-12-05. Independent analysis from public sources only. Scope: Japan (JP), India (IN), Korea (KR),
Singapore (SG), Indonesia (ID), Malaysia (MY), Thailand (TH), Vietnam (VN), Philippines (PH), Australia (AU),
New Zealand (NZ), Hong Kong (HK) and Taiwan (TW). Mainland China is covered only where it constrains the others.

**Method and limits.** About 60 web searches ran before the shared search budget for this run ran out. After that,
evidence came only from direct fetches of primary pages: AWS and Google documentation, pricing pages, press rooms
and government sites. Claims that rest on earlier knowledge and could not be re-fetched today are marked
**"not re-verified"** and get confidence M or L. Labels follow `SCHEMA.md`.

---

## 0. Bottom line

1. **AWS leads on footprint and public-sector incumbency.** AWS runs 14 Asia Pacific regions outside China (FACT, H) [1]
   and 9 APAC Local Zones (FACT, H) [2]. Google runs 12 APAC regions. Its only 2026 addition is Bangkok (21 Jan 2026),
   and its Malaysia and Auckland regions are still "upcoming" (FACT, H) [3][4][5]. On Japan's Government Cloud,
   1,564 municipalities use AWS, 461 use OCI, 8 use Google and 0 use Azure. About 85% of national systems ran on
   AWS on 31 Mar 2026 (INDEPENDENT reporting of a Digital Agency briefing, H) [6][7].
2. **AWS has more regions than it has in-country frontier AI.** For the newest Claude models on Bedrock, Sonnet 5.5
   has a geography-bound (geo) inference profile only for Australia. Opus 5.5 adds Japan. Every other APAC region,
   including Seoul, Singapore, Mumbai, Hyderabad, Jakarta, Malaysia, Thailand, Taipei and New Zealand, gets these
   models only through **Global** cross-Region inference, which routes worldwide (FACT, H) [8][9]. AWS lists Seoul and
   Singapore in-Region inference among profiles with **"limited model selection"**, where new models "might not be
   released" (FACT, H) [10].
3. **Google commits to in-country ML processing in more APAC countries, at a higher entry cost.** Gemini 3.5 Flash
   is committed to process in AU, IN, JP and SG. Gemini 2.5 Flash adds KR. Gemini 3.8 Flash and 2.5 Pro are covered
   in JP, and Gemini 4 Argon in SG. However, "regional online ML processing outside the US and EU requires Single Zone
   Provisioned Throughput", which is a capacity commitment rather than pay-as-you-go (FACT, H) [11]. For Claude on
   Vertex AI, the only APAC processing commitment is Singapore (FACT, H) [11].
4. **re:Invent 2026 (30 Nov – 4 Dec) brought no new APAC region.** The material APAC items were:
   - Claude on-premises through **AWS AI Factories**. This is a sovereignty play; models, dates and pricing were not
     disclosed (OTHER-CLAIM/INDEPENDENT, M) [12][13].
   - **MUFG** named AWS "one of its primary AI providers" (AWS-CLAIM, H) [14].
   - Thai retail and banking customers: The Mall Group, Central, CLICX and LINE MAN Wongnai (AWS-CLAIM) [15][16].
   - An **IBM–AWS APAC Center of Excellence** (AWS-CLAIM) [17].
5. **Google's 2026 APAC moves:**
   - Bangkok region (Jan) [3].
   - Strategic partnership with and investment in **Sakana AI** (Jan) [18].
   - **Gemini on Google Distributed Cloud at KDDI's Osaka-Sakai data center**, a sovereign on-premises option in trial [19][20].
   - **US$15B Malaysia** commitment for 2027–28 (Nov) [4].
   - Expanded **Tech Mahindra** partnership: Gemini Enterprise for 50,000 staff (Dec 3) [21].
   - These build on its US$15B India AI hub announced in Oct 2025 [22].
6. **Local models live mostly off the hyperscaler catalogs.**
   - Japan's Digital Agency is trialling domestic LLMs (NTT DATA tsuzumi 2, Fujitsu Takane 32B, PFN PLaMo 2.0 Prime)
     on **SAKURA Cloud** for 180,000 government staff (FACT, H) [23].
   - SAKURA became the first fully certified domestic Government Cloud provider on 27 Mar 2026 [24].
   - Bedrock Marketplace lists only older versions of local models: EXAONE 3.0, SEA-LION v2.1, Solar Pro/Mini,
     PLaMo API, CALM3, KARAKURI, Stockmark and VARCO (FACT, H) [25].
7. **Hong Kong is shut to both frontier model families.** Neither Anthropic nor Google's Gemini API lists HK as a
   supported territory [26][27]. Bedrock's Claude model cards include no Hong Kong (ap-east-1) row (FACT, H) [8][9].

---

## 1. Footprint by market

Region codes, AZ counts and existence come from the AWS regions table [1] (FACT, H). AWS launch years are from
earlier knowledge (FACT, M, not re-verified unless cited).

| Mkt | AWS regions (code, launch) | AWS Local Zones / edge | Google Cloud regions | Investment commitments | Sovereign / government arrangements | 2026 items |
|---|---|---|---|---|---|---|
| JP | Tokyo ap-northeast-1 (4 AZ, 2011); Osaka ap-northeast-3 (3 AZ, full region 2021) | Outposts gen-2 supported in Osaka, 2026-11-20 [28] | Tokyo asia-northeast1; Osaka asia-northeast2 | AWS ¥2.26T 2023–27 (AWS-CLAIM, M, not re-verified); Google ¥100B (2024) for connectivity and DC (GOOGLE-CLAIM, L, not re-verified) | Government Cloud has five certified providers: AWS, Azure, OCI, Google and SAKURA (SAKURA certified 2026-03-27) [24]. Municipalities: AWS 1,564, OCI 461, Google 8, Azure 0 [6][7]. Digital Agency publicly flagged the concentration risk [6]. KDDI Osaka-Sakai DC (opened 2026-01-22) hosts Gemini on GDC (trial) [19][20] | MUFG–AWS (12-01); Sakana–Google (01-23); GENAI domestic-LLM trial on SAKURA [23] |
| IN | Mumbai ap-south-1 (2016); Hyderabad ap-south-2 (2022) | Delhi, Kolkata [2] | Mumbai asia-south1; Delhi asia-south2 | Amazon >US$35B across all businesses by 2030 (2025-12-10) [29], plus US$13B more for AWS DCs in Mumbai and Hyderabad, giving US$48B for 2026–30 (announced at a June 25 Jassy–Modi meeting; year inferred as 2026) (AWS-CLAIM, M) [30]. Google US$15B AI hub, Visakhapatnam (Oct 2025) (INDEPENDENT report, M) [22] | MeitY empanelment covers AWS, Google, Microsoft and Oracle (FACT, M, not re-verified). IndiaAI Mission GPUs come mainly from domestic providers (see §3) | Tech Mahindra–Google (12-03) [21]; Minfy–AWS to 2031; Dhan on Kiro [15] |
| KR | Seoul ap-northeast-2 (4 AZ, 2016) | — | Seoul asia-northeast3 | AWS–SK Group Ulsan AI DC: about KRW7T, 15-year partnership, construction began 2025-08-29, operations targeted for 2027, planned scale-out to 1 GW (OTHER-CLAIM, M) [31][32]. AWS KRW7.85T through 2027 (AWS-CLAIM, L, not re-verified) | CSAP certification status for both providers: **gap** | IBM–AWS CoE names KR clients [17]; Mirae Asset Securities (AWS) [15] |
| SG | Singapore ap-southeast-1 (2010) | — | Singapore asia-southeast1 | AWS S$12B through 2028 (AWS-CLAIM, L, not re-verified) | Gemini Enterprise `sg` in-country location has the fullest Sensitive Data Protection support of the in-country locations, though Claude is not offered there (FACT, H) [33] | LSEG World-Check SG deployment on AWS [15]; IBM–AWS CoE based in SG [17] |
| ID | Jakarta ap-southeast-3 (2021) | — | Jakarta asia-southeast2 | AWS US$5B over 15 years (AWS-CLAIM, L, not re-verified) | GR 71/2019 public-sector localisation (see §7) | — |
| MY | Malaysia ap-southeast-5 (2024) | — | **None live.** Region "upcoming", no date [4] | AWS ~US$6B through 2037 (AWS-CLAIM, L, not re-verified). Google US$2B (2024) **plus US$15B over 2027–28** (2026-11-04); Elmina DC live (GOOGLE-CLAIM, H) [4][34] | — | Google names AirAsia, Maxis, Hong Leong Bank, Bank Muamalat, Gamuda and AEON360 [4] |
| TH | Thailand ap-southeast-7 (2025) | Bangkok [2] | **Bangkok asia-southeast3, launched 2026-01-21**, part of US$1B [3] | AWS US$5B+ over 15 years (AWS-CLAIM, L, not re-verified). Google US$1B (GOOGLE-CLAIM, H) [3] | Google pitches the region for PDPA and Bank of Thailand alignment. Gemini is reached "through a high-speed connection" to other regions, so it is **not served in-region** at launch (GOOGLE-CLAIM, H) [3] | CLICX virtual bank and LINE MAN Wongnai migrate to the AWS Thailand region (12-04) [16]; The Mall Group, Central and Big C (AWS) [15]; KBTG and True quoted at the Google launch [3] |
| VN | — | **Hanoi Local Zone GA 2026-06-19**, with S3 and local EBS snapshots for residency [35] | — | — | Decree 53 localisation (see §7) | — |
| PH | — | Manila [2] | — | — | — | — |
| AU | Sydney ap-southeast-2 (2012); Melbourne ap-southeast-4 (2023) | Perth [2] | Sydney australia-southeast1; Melbourne australia-southeast2 | AWS AU$20B 2025–29 (AWS-CLAIM, M, not re-verified). Google A$1B five-year Digital Future Initiative (GOOGLE-CLAIM, H; still on Google AU blog) [36] | AWS Top Secret cloud with ASD/ASIO (~AU$2B, 2024) (FACT, M, not re-verified). IRAP PROTECTED for both providers (FACT, M, not re-verified) | ANZ data transformation (AWS) [15]; AWS Greenlight preview in Sydney [37] |
| NZ | New Zealand ap-southeast-6 (3 AZ, 2025) | Auckland [2] | **None live.** Auckland announced Aug 2022, no date [5] | AWS NZ$7.5B over 15 years (AWS-CLAIM, L, not re-verified) | — | — |
| HK | Hong Kong ap-east-1 (2019) | — | Hong Kong asia-east2 | — | Claude and Gemini API not supported in HK [26][27] | IBM–AWS CoE names HK clients [17] |
| TW | Taipei ap-east-2 (3 AZ, 2025) | Taipei [2] | Taiwan asia-east1 (Changhua) | AWS US$5B+ over 15 years (AWS-CLAIM, L, not re-verified) | — | IBM–AWS CoE names TW clients [17] |

**Pending regions.** AWS's only announced-but-unopened regions are in Saudi Arabia and Chile, so it has none
pending in APAC (FACT, H) [38]. Google's pending APAC regions are Malaysia and NZ. Google's locations page shows
43 regions worldwide (last updated 27 Mar 2026) [39].

---

## 2. In-region AI availability (as documented 2026-12-05)

### 2a. Amazon Bedrock: Claude, Nova, features

Bedrock has three inference scopes:
- **In-Region** keeps processing in one region.
- **Geo cross-Region (CRIS)** stays within a named geography, for example AU = Sydney + Melbourne, or JP = Tokyo + Osaka.
- **Global CRIS** routes to any commercial region.

AWS warns that geo-profile destination lists can differ by source region, so the prefix alone should not be relied
on (FACT, H) [40].

| Model (launch) | In-Region in APAC | Geo profiles touching APAC | Global-only APAC regions |
|---|---|---|---|
| Claude Opus 5.5 (2026-09-22) | none on `bedrock-runtime`. `bedrock-mantle` in-region in **Melbourne** | `au.` (Syd↔Mel), `jp.` (Tok↔Osa) | Seoul, Mumbai, Hyderabad, Singapore, Jakarta, Malaysia, NZ, Thailand, Taipei [9] |
| Claude Sonnet 5.5 (2026-09-28) | none | `au.` only | Tokyo, Osaka, Seoul, Mumbai, Hyderabad, Singapore, Jakarta, Malaysia, NZ, Thailand, Taipei [8] |
| Claude Haiku 5.5 | none | geo in Tokyo, Osaka, Sydney, Melbourne | rest of APAC [41] |
| Claude Sonnet 4.6 (2026-02-17) | none | `au.` (NZ as source, routes Syd/Mel/NZ), `jp.` | Seoul, Mumbai, Hyderabad, Singapore, Jakarta, Malaysia, Thailand, Taipei [42] |
| Claude Haiku 4.5 (2025-10-16) | `bedrock-mantle` in-region Tokyo and Melbourne | `au.` (incl. NZ source), `jp.`, **`in.` (Mumbai↔Hyderabad)** | Seoul, Singapore, Jakarta, Malaysia, Thailand, Taipei [43] |
| Amazon Nova (Lite/Micro/Pro/2 Lite/2 Sonic) | Tokyo: Nova Lite, 2 Sonic, 2.5 Sonic. Sydney: Lite/Micro/Pro. Jakarta: Lite/Pro | APAC geo for Nova Lite/Micro/Pro in Seoul, Mumbai, Singapore; Nova Pro in MY, TH, Taipei, Melbourne; Nova 2 Lite geo only in Tokyo | Nova 2 Lite global elsewhere [41] |

- **No Hong Kong (ap-east-1) row** appears in any Claude model card's availability table [8][9][42][43] (FACT, H).
- **Limited model selection.** In-Region inference in Seoul and Singapore is designated "limited model selection",
  meaning "new models, and new versions of existing models, might not be released" (FACT, H) [10].
- **AgentCore (APAC).**
  - Gateway, Identity, built-in tools, Observability, Policy and Evaluations run in Malaysia, Mumbai, Hyderabad,
    Singapore, Sydney, Thailand, Tokyo and Seoul.
  - Memory and Runtime Instances run only in Mumbai, Singapore, Sydney, Tokyo and Seoul.
  - Agent Registry and Web Search run only in Sydney and Tokyo. Payments run in Singapore and Sydney.
  - None of these run in Osaka, Jakarta, Melbourne, Taipei, NZ or HK (FACT, H) [44].
- **re:Invent 2026 rollouts in APAC.** New launches reach Tokyo, Sydney, Mumbai and Singapore first:
  - Greenlight preview: Sydney.
  - Ops Agent networking: Mumbai, Singapore, Sydney and Tokyo.
  - Quick Docs preview: Sydney.
  - Several previews are US/EU only, such as Guardrails stateful, AgentCore payments for agentic commerce and the
    Kiro shared licence (FACT, H) [37][45].
  - Claude Managed Agents for Bedrock (preview, 12-01) is in 14 regions "including Asia Pacific", which are not
    named (FACT, H) [46].

### 2b. Google Vertex AI ("Gemini Enterprise Agent Platform" in current docs)

- Multi-region endpoints exist only for `us` and `eu`. "Endpoints don't guarantee data residency or in-region ML
  processing" (FACT, H) [47].
- **In-country ML-processing commitments** (FACT, H) [11]:

| Gemini model | AU | IN | JP | SG | KR |
|---|---|---|---|---|---|
| Gemini 3.5 Flash | ✔ | ✔ | ✔ | ✔ | |
| Gemini 3.5 Flash-Lite | | ✔ | | | |
| Gemini 3.8 Flash | | | ✔ | | |
| Gemini 2.5 Pro (64k) | | | ✔ | | |
| Gemini 2.5 Flash (128k) | ✔ | ✔ | ✔ | ✔ | ✔ |
| Gemini 4 Argon | | | | ✔ | |

- **Condition:** "Regional online ML processing outside the US and EU requires Single Zone Provisioned Throughput."
  Global endpoints carry no residency guarantee [11].
- **Claude on Vertex AI.** ML processing in APAC is committed only in **Singapore**, for Opus 5.5, Sonnet 5.5,
  Opus 5, Sonnet 5, Fable 5/5.1 and Opus 4.6. There are no JP, AU, IN, KR or TW commitments [11]. Anthropic's pricing
  page says Google-managed Claude 4.5+ uses global and multi-region endpoints, with regional endpoints only for Sonnet
  4.6 and earlier [48].
  - The Singapore checkmark and the "no regional endpoint" statement have not been reconciled: **gap**.
- **Gemini Enterprise in-country.** Locations are JP (`asia-northeast1`), IN (`in`), SG (`sg`), CA, UK and BR, all
  "GA with allowlist".
  - Claude is not offered in IN or SG.
  - Gemini 4 Argon and 2.5 Pro are not offered in JP, IN or SG.
  - Gemini 4 Neon, Hydrogen and Carbon, Grounding with Google Search and video generation are **global-only**.
  - Turning on an unsupported model routes traffic to `global` after a warning (FACT, H) [33].
  - An earlier version of the page listed `au` and `in` multi-regions; the current page does not list AU (conflict, M).

### 2c. Accelerators

- **Google TPUs:** the public TPU zone table lists only **asia-northeast1-b (Tokyo)** in APAC, with TPU v6e (Trillium).
  No Ironwood (TPU7x) appears in APAC (FACT, M; the table may be incomplete) [49].
- **AWS Trainium:** Trn2 launched in US East (Ohio) in Dec 2024 [50]. No public source found shows Trn2 or Trn3 in an
  APAC region (**gap**).
  - At re:Invent 2026, AWS announced **Trainium3SR** and the open-weights **Amazon Ergo** model "served on Trainium3".
  - Ergo's Global CRIS "can route to Regions in the EU and Asia Pacific" (FACT, H) [37][51].
  - Implication (HYPOTHESIS): APAC customers can get Trainium-economics inference through global routing, but not
    in-country.

### 2d. Who offers in-country frontier AI where (ESTIMATE from §2a–2b; method: in-country or geo processing for the newest frontier models)

| Market | AWS Bedrock: in-country Claude | Google Vertex: in-country Gemini | Google Vertex: in-country Claude | Net |
|---|---|---|---|---|
| JP | Opus 5.5, Sonnet 4.6, Haiku 4.5/5.5 via `jp.` (no Sonnet 5.5) | 3.5 Flash, 3.8 Flash, 2.5 Pro (needs PT) | none | contested; AWS is the only route to in-country Claude Opus |
| AU | Opus 5.5, Sonnet 5.5, Haiku via `au.` | 3.5 Flash, 2.5 Flash (needs PT) | none | **AWS** |
| NZ | Sonnet 4.6 and Haiku 4.5 route into AU+NZ; 5.5 models global-only | none (no region) | none | AWS (trans-Tasman) |
| IN | Haiku 4.5 only via `in.` | 3.5 Flash, 3.5 Flash-Lite, 2.5 Flash | none | **Google** for frontier tier |
| SG | none (in-region limited selection) | 3.5 Flash, 4 Argon, 2.5 Flash | Opus/Sonnet 5.5 | **Google** |
| KR | none (in-region limited selection) | 2.5 Flash only | none | weak on both; slight Google edge |
| ID, MY, TH, TW | none (Global CRIS only) | none | none | neither offers in-country; AWS has more regions and agent services |
| VN, PH | no region | no region | — | neither |
| HK | Claude not offered | Gemini API not supported | — | neither |

---

## 3. Local model ecosystems and hosting

**Japan**
- The **Digital Agency GENAI** pilot (FY2026) puts tsuzumi 2 (NTT DATA), Takane 32B (Fujitsu) and PLaMo 2.0 Prime
  (PFN) on **SAKURA Cloud**. The pilot reaches 180,000 government employees, includes A/B tests against incumbent
  models, and feeds next-year procurement (FACT, H) [23]. The page names no AWS or Google models.
- **Sakana AI and Google:** strategic partnership plus a Google investment (amount undisclosed) on 2026-01-23 [18].
  Sakana's "Fugu" multi-agent system runs on Google Cloud with Gemini as a core model, and Sakana stays multi-model
  (INDEPENDENT, M).
- **KDDI** (ELYZA's parent) offers Gemini on GDC from Osaka-Sakai (trial). SmartDB began a trial on 2026-04-30 [19][20].
- **On AWS:** Bedrock Marketplace lists PFN "PLaMo API", CyberAgent CALM3-22B, KARAKURI LM 8x7b and Stockmark-LLM-13b
  (FACT, H) [25]. KARAKURI is cited as an early Trainium3 user (INDEPENDENT, L).
- **Not re-verified, from earlier knowledge:** SoftBank SB Intuitions' Sarashina runs on SoftBank's own NVIDIA
  clusters. SoftBank's main frontier alignment is with **OpenAI** (SB OAI Japan / "Crystal Intelligence", 2025).
  Rakuten AI is aligned with OpenAI and Japan's GENIAC programme (L–M).

**Korea**
- **On AWS:** Bedrock Marketplace lists Upstage Solar Pro/Mini (including Japanese-language variants), LG
  "EXAONE_v3.0 7.8B" (an old version) and NCSOFT VARCO [25].
- SK Group anchors AWS's Ulsan AI zone [31][32].
- **Not re-verified:** SK Telecom invested in Anthropic (2023) and co-develops telco LLMs. KT is aligned with
  Microsoft (2024). Naver runs HyperCLOVA X on Naver Cloud.
- The national "sovereign AI foundation model" programme (consortia led by LG AI Research, SKT, Upstage, Naver Cloud
  and NC AI in 2025, with a first-round cut in Jan 2026) could not be re-verified: **gap** (L).

**India**
- **Not re-verified:** under the IndiaAI Mission, compute (tens of thousands of GPUs) is supplied mainly by domestic
  providers such as Yotta, E2E, Jio, CtrlS, NxtGen and Tata Communications, not by AWS or Google. Sarvam was
  selected in 2025 to build a sovereign LLM. Krutrim runs on Ola's own cloud. BharatGen is government-led (M).
- Google's Visakhapatnam hub (US$15B) [22] and AWS's US$13B data-centre expansion [30] compete for this compute
  market from outside the subsidised GPU pool (HYPOTHESIS).

**SEA**
- **On AWS:** Bedrock Marketplace lists AI Singapore "Llama3 8B SEA-Lion v2.1" (an old version) [25].
- **Not re-verified:** SEA-LION v4 (2025) was built on Google Gemma; GoTo/Indosat Sahabat-AI runs on Indosat's
  NVIDIA sovereign cloud; YTL's ILMU (MY) runs on YTL/NVIDIA infrastructure; SCB 10X Typhoon (TH) is open-weights
  (M–L).
- Google is the more visible base-model supplier through Gemma (HYPOTHESIS, M).

**Taiwan**
- **Not re-verified:** TAIDE (government) and Foxconn FoxBrain (2025) are trained on NVIDIA infrastructure, with no
  hyperscaler anchoring found (L).

**ANZ**
- No material sovereign foundation-model programme was found. Buying is model-agnostic through the hyperscalers
  (HYPOTHESIS, M).

**Pattern (HYPOTHESIS, M).** Sovereign and national models anchor on domestic or telco GPU clouds: SAKURA, KDDI,
SoftBank, Indosat, YTL, Yotta. Both hyperscalers compete to be the *distribution and agent layer* on top. Google's
open-weights Gemma has become a base for regional models (SEA-LION, Sahabat-AI). AWS's Marketplace listings of
local models are mostly stale versions [25].

---

## 4. Buying patterns, partners and named deployments

- **GSIs and SIs (2026 evidence):**
  - IBM–AWS APAC CoE (12-03): Singapore-based, five-year; Bedrock and AgentCore; clients in HK, KR and TW; teams in
    ASEAN, AU and IN; Allcargo named (AWS-CLAIM, H) [17].
  - Tech Mahindra–Google (12-03): Gemini Enterprise for 50,000 employees; "Client Zero" (GOOGLE-CLAIM, H) [21].
  - NTT DATA co-markets Gemini for Healthcare (2026-11-10) (GOOGLE-CLAIM, H) [52].
  - Minfy (Indian AWS partner) extended its collaboration to 2031 (AWS-CLAIM, M) [15].
- **Telcos:**
  - KDDI–Google: sovereign on-premises Gemini (trial) [19][20].
  - SK Group–AWS: Ulsan AI DC [31].
  - Not re-verified: SoftBank–OpenAI; KT–Microsoft; Reliance Jio–Google (2025 Gemini consumer bundle); Airtel and
    AdaniConneX as partners in Google's Visakhapatnam hub (M).
- **Named enterprise deployments, 2025–2026:**
  - **MUFG (JP), AWS, 2026-12-01.**
    - In production: a secure Bedrock API environment and Claude Code via Bedrock.
    - Planned: a 2,500-seat Amazon Connect Customer contact centre and new Japan cloud infrastructure.
    - In development: an agent architecture (Neptune + Strands).
    - Proof of concept: a mainframe migration with AWS Transform.
    - "One of its primary AI providers" implies other providers (AWS-CLAIM, H) [14].
  - **Thailand, AWS:** CLICX virtual bank built end-to-end on AWS, and LINE MAN Wongnai (10M users) migrating to the
    AWS Thailand region (12-04) [16]. The Mall Group, Central and Big C are agentic-AI pilots or production
    (AWS-CLAIM) [15].
  - **Malaysia, Google:** AirAsia, Maxis, Hong Leong Bank, Bank Muamalat, Gamuda and AEON360 are named as customers;
    production stage unclear (GOOGLE-CLAIM, M) [4].
  - **Thailand, Google:** 15 PanyaThAI charter members, including SET, TISCO and True Digital [3].
  - **Japan, Google:** Sakana (Fugu) [18]; SmartDB (trial) [20].
- **APAC customers at re:Invent 2026:** MUFG, The Mall Group, Central Department Store, Big C, ANZ, Mirae Asset
  Securities, Dhan and LSEG (Singapore deployment) appear on Amazon's re:Invent news hub [15].

---

## 5. Pricing sensitivity

- **Regional premium for Claude: +10% on both clouds.** "Regional and multi-region endpoints include a 10 percent
  premium over global endpoints" on Bedrock and Google-managed Vertex for Claude 4.5+ (FACT, H) [48].
  - Global list prices: Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, Haiku 5.5 $0.10/$0.50 (≤100k), Haiku 4.5 $1/$5 per
    1M input/output tokens [48].
  - ESTIMATE: in-Japan Claude Opus 5.5 on Bedrock (`jp.`) costs **$4.40 / $22.00** per 1M tokens.
- **Open-weight models on Bedrock in APAC regions** (FACT, H) [53]:
  - Sydney runs about **+3%** over US for DeepSeek v3.2, Mistral Large 3, Kimi K2.5, GLM 5, Qwen3 Coder Next and
    others.
  - Tokyo, Mumbai and Jakarta run about **+20%**. Examples: DeepSeek v3.2 at $0.74/$2.22 vs $0.62/$1.85 in the US;
    GLM 5 at $1.20/$3.84 vs $1.00/$3.20.
  - US-geo CRIS runs about **+10% over Global CRIS** (GLM 5.4: $1.54 vs $1.40 input).
- **Google:** Vertex price tables could not be fetched (rendered dynamically), so the regional Gemini premium is a
  **gap**. In-country Gemini processing outside US/EU needs **Provisioned Throughput** [11], which raises the entry
  ticket for mid-market buyers in IN and SEA (HYPOTHESIS, M).
- **Currency:** Anthropic first-party billing is USD-only [48]. Local-currency billing for AWS and Google in APAC was
  not re-verified (**gap**).
- **Evidence of price sensitivity.** Bedrock's catalogue now carries low-cost Chinese and open-weights models (Kimi,
  GLM, MiniMax, Qwen, DeepSeek) plus OpenAI GPT-6.x and Gemma 4 [54].
  - AWS launched **Amazon Ergo**, a low-cost open-weights model, at re:Invent 2026 [51].
  - The ~20% Tokyo/Mumbai/Jakarta premium on open-weight models creates an incentive to use Global CRIS where
    residency allows (HYPOTHESIS, M).
  - AWS's OpenAI deal includes "up to $25 million in credits" for GPT-6 Cyber (AWS-CLAIM) [15].
  - APAC-specific startup credit programmes were not re-verified (**gap**).

---

## 6. Market share and positioning

- **Only one hard public number in scope: Japan's Government Cloud.** AWS has about 80% of municipalities (1,564)
  and about 85% of national systems. Google has 8 municipalities (INDEPENDENT/FACT, H) [6][7].
- Country-level IaaS/PaaS share estimates (Synergy, IDC, Gartner, Canalys) for JP, IN, KR, AU and SEA **could not be
  retrieved** after the search budget ran out (**gap**).
- Positioning (HYPOTHESIS, M):
  - AWS is the incumbent across most APAC enterprise and public-sector estates.
  - Google is strongest where a sovereign or on-prem Gemini story (KDDI), an anchor investment (MY, TH, IN) or
    in-country Gemini processing (IN, SG, JP) matters.
  - Local players hold sovereign niches: SAKURA (JP gov), Naver Cloud and KT Cloud (KR public sector, CSAP), and
    domestic GPU clouds (IN).
  - Alibaba and Huawei matter in HK and parts of SEA.
  - OCI is the clear #2 in Japan's municipal Government Cloud (461) [7].

---

## 7. Regulation and sovereignty that changes the platform decision

| Market | Instrument (status) | Platform effect |
|---|---|---|
| JP | **AI Promotion Act**: promulgated 2025-06-04, fully in force 2025-09-01; promotion-oriented (FACT, H) [55]. Government Cloud certification; SAKURA certified 2026-03-27 [24]. ISMAP (FACT, M, not re-verified) | Soft-law AI regime. The decisive factors are Government Cloud and ISMAP plus the GENAI domestic-model push, which favours SAKURA and Japanese models for government. AWS's municipal dominance is now a stated policy concern [6] |
| IN | **DPDP Act 2023**; DPDP Rules notified Nov 2025 with phased commencement over about 12–18 months; cross-border transfer by negative list (FACT, M, not re-verified). RBI payment-data localisation (FACT, M) | BFSI keeps processing onshore. That favours whichever cloud offers in-India frontier processing: today Google Gemini (3.5 Flash), while Bedrock offers only Haiku 4.5 via `in.` [11][43] |
| KR | **AI Basic Act**, in force 2026-01-22: high-impact AI duties, generative-AI labelling, domestic-agent requirement for large foreign providers, fines grace period (FACT, M, not re-verified). CSAP for public cloud (FACT, M) | Neither hyperscaler offers in-country Claude, and Seoul in-region Bedrock is "limited model selection" [10]. Public-sector AI tilts to CSAP-certified local clouds (Naver, KT, NHN) (HYPOTHESIS, M) |
| AU | Privacy Act amendments (2024), with automated-decision transparency duties from Dec 2026 (FACT, M, not re-verified). IRAP; Hosting Certification Framework | AU is the best-served APAC geography on Bedrock (`au.` for all newest Claude) [8][9], which reinforces AWS |
| SG | PDPA; IMDA agentic-AI governance framework (2026) (M, not re-verified) | Model availability, not localisation, is the binding constraint. Google offers in-SG Claude and Gemini processing [11][33] |
| ID | PDP Law (in force Oct 2024); GR 71/2019 public-sector localisation (M, not re-verified) | AWS and Google both have Jakarta regions, but neither offers in-country frontier models; Bedrock has only Nova in Jakarta [41] |
| VN | Cybersecurity Law and Decree 53/2022 localisation; PDP Law in force 2026-01-01 (M, not re-verified) | No region from either; AWS Hanoi Local Zone is positioned for residency [35] |
| MY / TH / PH / TW | PDPA-style regimes; MY Cyber Security Act 2024; TW AI Basic Act status **gap** | Region presence matters (AWS live in MY, TH, TW; Google live in TH, TW) but no in-country frontier AI exists from either |
| HK | Anthropic and Google Gemini API exclude HK [26][27]; mainland-China-controlled entities excluded by Anthropic's terms [26] | HK workloads cannot legally use Claude or Gemini first-party, and Bedrock Claude is absent from ap-east-1, which pushes them to Chinese or open-weights models |

---

## 8. Per-market summary: who leads and why

| Market | Leader (Dec 2026) | Decisive factors | Confidence |
|---|---|---|---|
| JP | **AWS leads; contested in AI** | Government Cloud incumbency (1,564 vs 8 municipalities), MUFG, `jp.` Claude Opus 5.5. Google counters with sovereign on-prem Gemini (KDDI), Sakana and in-JP Gemini processing. The government is steering toward domestic models on SAKURA | M–H |
| IN | **Contested** | Google: in-India Gemini processing, US$15B Vizag hub, Tech Mahindra. AWS: largest footprint, US$48B Amazon plan, `in.` only for Haiku 4.5. IndiaAI GPUs mostly domestic. Price sensitivity is high | M |
| KR | **AWS leads infrastructure; AI contested and weak** | SK–AWS Ulsan; neither offers in-country frontier models; local clouds and CSAP dominate the public sector; AI Basic Act compliance overhead | L–M |
| SG | **Contested; Google ahead on in-country AI** | Google commits in-SG processing for Claude 5.5 and Gemini; Bedrock SG in-region is "limited". AWS is the regional hub (IBM CoE, LSEG) | M |
| ID | **AWS leads** | Both have regions; Bedrock offers Nova in-region; no frontier AI in-country from either | L–M |
| MY | **AWS leads now; Google investing to catch up** | AWS region live since 2024 with AgentCore; Google region "upcoming", backed by US$15B | M |
| TH | **Contested** | AWS region (2025) with AgentCore and many 2026 wins; Google Bangkok (Jan 2026), US$1B, PanyaThAI. Gemini not served in-region | M |
| VN | **AWS (edge only)** | Hanoi Local Zone; no hyperscaler region | L |
| PH | **AWS (edge only)** | Manila Local Zone | L |
| AU | **AWS leads** | Two regions, `au.` geo for every new Claude model, Melbourne mantle in-region, sovereign defence cloud | M–H |
| NZ | **AWS leads** | Only AWS has an NZ region; Google's Auckland is still pending since 2022 | H |
| HK | **Neither in frontier AI** | Claude and Gemini unsupported; Chinese and open-weights models fill the gap | H |
| TW | **Contested** | Google's long-standing Changhua region vs AWS Taipei (2025); no in-country frontier AI from either | L–M |

---

## 9. Gaps

See `japac.json` → `gaps` for the full list. The main ones:
- Country market-share estimates.
- Korea CSAP status and the sovereign foundation-model programme outcome.
- India DPDP Rules timeline (primary source returned 403).
- Vertex AI APAC pricing.
- Trainium and Ironwood APAC availability.
- AWS investment figures that could not be re-fetched today.

---

## Sources

1. AWS Regions table, AWS Docs, https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html (accessed 2026-12-05)
2. AWS Local Zones locations, AWS, https://aws.amazon.com/about-aws/global-infrastructure/localzones/locations/ (accessed 2026-12-05)
3. Google Cloud Launches New Cloud Region in Thailand, Google Cloud Press Corner, https://www.googlecloudpresscorner.com/2026-01-21-Google-Cloud-Launches-New-Cloud-Region-in-Thailand,-Bolstering-its-Commitment-to-Advancing-the-Countrys-AI-Driven-Digital-Economy (2026-01-21)
4. Google announces US$15B Malaysia investment, Google Cloud Press Corner, https://www.googlecloudpresscorner.com/2026-11-04-Google-Announces-Digital-Infrastructure-Expansion-Local-Jobs-Water-Replenishment-and-Clean-Energy-Initiatives-with-US-15-Billion-Malaysia-Investment (2026-11-04)
5. Bringing our first cloud region to Aotearoa New Zealand, Google NZ blog, https://blog.google/intl/en-nz/company-news/2022_08_bringing-our-first-cloud-region-to-nz/ (2022-08; stale but historical)
6. 政府クラウド、AWSが8割超を独占, ITmedia Business, https://www.itmedia.co.jp/business/articles/2606/17/news021.html (2026-06-17)
7. Government cloud provider counts (column), issoh, https://www.issoh.co.jp/md/column/16643 (2026, accessed 2026-12-05)
8. Claude Sonnet 5.5 model card, Amazon Bedrock User Guide, https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-5.html (accessed 2026-12-05)
9. Claude Opus 5.5 model card, Amazon Bedrock User Guide, https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html (accessed 2026-12-05)
10. Inference profiles with limited model selection, Amazon Bedrock User Guide, https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-limited-model-selection.html (accessed 2026-12-05)
11. Data residency (Where your data lives and is processed), Google Cloud Docs, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency (accessed 2026-12-05)
12. Claude available on-premises, not just cloud (AWS–Anthropic), DigitalToday (KR), https://www.digitaltoday.co.kr/en/view/133441/claude-available-on-premises-not-just-cloud-aws-anthropic-alliance (2026-12-02)
13. AWS puts Anthropic's Claude in customer data centres for first time, Dealroom news, https://dealroom.co/news/177644-aws-puts-anthropic-s-claude-in-customer-data-centres-for-first-time/ (2026-12)
14. MUFG works with AWS to drive transformation toward an AI-native financial group, AWS press release, https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption (2026-12-01)
15. AWS re:Invent 2026 news briefing, About Amazon, https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates (2026-11-30 to 12-04)
16. AWS press room (DailiTech/LINE MAN Wongnai; CLICX), https://press.aboutamazon.com/aws/2026/12/dailitech-migrates-line-man-wongnais-services-for-10-million-users-to-the-aws-thailand-region and https://press.aboutamazon.com/aws/2026/12/clicx-builds-thailands-first-virtual-bank-end-to-end-on-aws-to-extend-financial-inclusion-to-gig-economy-and-informal-workers-through-secure-and-accessible-services (2026-12-04)
17. IBM and AWS Launch APAC Center of Excellence, AWS press release, https://press.aboutamazon.com/aws/2026/12/ibm-and-aws-launch-apac-center-of-excellence-to-help-enterprises-scale-ai-and-modernize-core-systems (2026-12-03)
18. Google Invests in Sakana AI to Boost Gemini's Presence in Japan, Bloomberg, https://www.bloomberg.com/news/articles/2026-01-23/google-invests-in-sakana-ai-to-boost-gemini-s-presence-in-japan (2026-01-23); Sakana AI, https://sakana.ai/google/
19. KDDI news release (Osaka Sakai DC), KDDI, https://newsroom.kddi.com/english/news/detail/kddi_nr-916_4323.html (2026-01)
20. KDDI news release (Gemini on GDC trial), KDDI, https://newsroom.kddi.com/english/news/detail/kddi_nr-1103_4634.html (2026); @IT, https://atmarkit.itmedia.co.jp/ait/articles/2604/06/news107.html (2026-04-06)
21. Tech Mahindra and Google Cloud Expand Strategic Partnership, Google Cloud Press Corner, https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises (2026-12-03)
22. Amazon to invest $35B in India by 2030 (mentions Google's $15B India AI hub, Oct 2025), SiliconANGLE, https://siliconangle.com/2025/12/10/amazon-invest-35b-india-2030-focus-ai-logistics/ (2025-12-10)
23. Government AI "GENAI" starts trial use of Domestic Foundation Models on a Domestic Cloud Platform, Digital Agency, https://www.digital.go.jp/en/news/7eef939d-1c58-4229-b210-7b5adc9af590 (c. 2026-07-10)
24. さくらのクラウド ガバメントクラウド正式採択, Impress Internet Watch, https://internet.watch.impress.co.jp/docs/news/2097089.html (2026-03); ITmedia, https://www.itmedia.co.jp/news/article/2602/05/1260205066/ (2026-02-05)
25. Bedrock Marketplace model compatibility list, Amazon Bedrock User Guide, https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-marketplace-model-reference.html (accessed 2026-12-05)
26. Supported countries and regions, Anthropic, https://www.anthropic.com/supported-countries (accessed 2026-12-05)
27. Available regions for Gemini API and Google AI Studio, Google, https://aistudio.google.com/docs/available-regions (accessed 2026-12-05)
28. Pre re:Invent 2026 roundup, Classmethod DevelopersIO, https://dev.classmethod.jp/en/articles/pre-invent-2026/ (2026-11)
29. Amazon to invest additional $35B in India by 2030, TechCrunch, https://techcrunch.com/2025/12/10/amazon-to-invest-additional-35b-in-india-by-2030-taking-total-planned-spending-to-75b (2025-12-10)
30. Amazon India investment ($13B AWS, $48B 2026–2030), About Amazon, https://www.aboutamazon.com/md/news/company-news/amazon-india-investment (2026, accessed 2026-12-05)
31. SK, AWS break ground for AI data center in Ulsan, Korea Times, https://www.koreatimes.co.kr/business/tech-science/20250829/sk-aws-break-ground-for-ai-data-center-in-ulsan (2025-08-29)
32. SK Group AI data center (launch 2027), Korea Herald, https://www.koreaherald.com/article/10514856 (2025)
33. Gemini Enterprise data residency and ML regional processing, Google Cloud Docs, https://docs.cloud.google.com/gemini/enterprise/docs/locations (accessed 2026-12-05)
34. Google Elmina data centre is now live, SoyaCincau, https://soyacincau.com/2026/11/04/google-elmina-data-centre-live-puncak-alam-serendah-port-dickson/amp/ (2026-11-04)
35. New AWS Local Zone in Hanoi, Vietnam, AWS What's New, https://aws.amazon.com/about-aws/whats-new/2026/06/aws-local-zones-hanoi-vietnam/ (2026-06-19)
36. Google Australia blog (Digital Future Initiative A$1B), https://blog.google/intl/en-au/ (accessed 2026-12-05)
37. AWS What's New feed (Greenlight, Ops Agent, Ergo, Quick Docs, Connect), https://aws.amazon.com/about-aws/whats-new/recent/feed/ (2026-11-29 to 12-02)
38. AWS Global Infrastructure, Regions & AZs, https://aws.amazon.com/about-aws/global-infrastructure/regions_az/ (accessed 2026-12-05)
39. Google Cloud locations, https://cloud.google.com/about/locations (updated 2026-03-27)
40. Supported Regions and models for inference profiles, Amazon Bedrock User Guide, https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html (accessed 2026-12-05)
41. Regional availability by models, Amazon Bedrock User Guide, https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html (accessed 2026-12-05; first 100k chars)
42. Claude Sonnet 4.6 model card, Amazon Bedrock User Guide, https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-4-6.html (accessed 2026-12-05)
43. Claude Haiku 4.5 model card, Amazon Bedrock User Guide, https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-4-5.html (accessed 2026-12-05)
44. Amazon Bedrock AgentCore supported Regions, AWS Docs, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html (accessed 2026-12-05)
45. AWS Ops Agent adds domain expertise, AWS What's New, https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-adds-domain-expertise/ (2026-12-02)
46. Claude Managed Agents for Amazon Bedrock (preview), AWS What's New, https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/ (2026-12-01)
47. Generative AI locations, Google Cloud Docs, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations (accessed 2026-12-05)
48. Pricing, Claude Platform Docs (Anthropic), https://platform.claude.com/docs/en/about-claude/pricing (accessed 2026-12-05)
49. TPU regions and zones, Google Cloud Docs, https://docs.cloud.google.com/compute/docs/regions-zones/tpu-regions-zones (accessed 2026-12-05)
50. Amazon EC2 Trn2 instances are generally available, AWS What's New, https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-ec2-trn2-instances-available (2024-12; stale, historical)
51. Amazon Ergo open weight foundation model on Amazon Bedrock, AWS What's New, https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ergo-open-weight-foundation-model-amazon-bedrock/ (2026-12-01)
52. Google Cloud Press Corner index (NTT DATA Gemini for Healthcare, 2026-11-10), https://www.googlecloudpresscorner.com/ (accessed 2026-12-05)
53. Amazon Bedrock pricing, AWS, https://aws.amazon.com/bedrock/pricing/ (accessed 2026-12-05)
54. Models at a glance, Amazon Bedrock User Guide, https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html (accessed 2026-12-05)
55. AI法 (Act on the Promotion of R&D and Utilization of AI-Related Technologies), Cabinet Office Japan, https://www8.cao.go.jp/cstp/ai/ai_act/ai_act.html (accessed 2026-12-05)
