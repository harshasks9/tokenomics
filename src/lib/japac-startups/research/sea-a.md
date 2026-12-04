# SEA-A: Singapore, Indonesia, Malaysia — AI startup demand (Stage A)

As of 2026-12-04 · agent `sea-a` · scope SG, ID, MY (VN/PH/TH are covered by another analyst).

**Legend:** **F** = FACT (cited) · **E** = ESTIMATE (method shown) · **H** = HYPOTHESIS · **A** = ASSUMPTION · confidence **h/m/l**. A source marked *stale* was published before 2025-06.

**Two caveats on the data.**
- **Trackers disagree by 2–3×.**
  - Tracxn counts "native-AI" SEA funding at $869M in 2024, $2.0B in 2025 and $4.1B in Jan–Jul 2026 [4].
  - e-Conomy SEA (11th ed.) says AI-core companies took 80% of $3.2B of private funding in H1-2026 [2].
- **China-founded companies booked as "Singapore" dominate the 2026 totals.**
  - Kling AI: $2.8B Series D in Jul-26 [4][6], then $2.98B in Oct-26 [8] (this may be the same round recorded twice).
  - MiniMax: $1.2B [4].
  - Manus: $500M in Oct-26 [8].
  - Without Kling, SEA native-AI funding for 2026 to date was about $1.3B [4].
  - Singapore figures below are therefore shown both with and without these rounds (**F, m**).

---

## 1. Singapore

### a. Formation and funding

| Metric | Value | Label | Src |
|---|---|---|---|
| Active SEA AI startups; AI funding in the 12 months to H1-25 | >680 startups; >$2.3B, which is >30% of private funding value | F, m | [1] |
| Singapore-based AI startups (e-Conomy 2025, as reported) | 495 startups; $1.31B raised | F, l–m | [3] |
| AI-core share of SEA private funding value | 30% in H2-24 → 80% of $3.2B in H1-26 | F, m | [2] |
| Singapore share of SEA startup funding | 92% in H1-26 ($6.7B / 145 deals out of $7.25B / 217) | F, m | [7] |
| Singapore share of SEA startup funding | 90% in 9M-26 ($12.4B out of $13.8B / 222 rounds) | F, m | [6] |
| SEA stage mix, 9M-26 | Seed/angel $270M (90 deals) · Series A+B $3.0B (80) · late stage $10.2B | F, m | [6] |
| Oct-26 | Singapore $3,660M of SEA $3,683M (13 rounds); $703M excluding Kling | F, m | [8] |
| Nov-26 | SEA total $27.1M (9 rounds) | F, m | [9] |
| Singapore AI funding per quarter, excluding CN-origin megadeals | ≈$0.5B per quarter (Q4-24–Q2-25) · ≈$0.45B (H2-25) · ≈$1.15B (H1-26) · Q3-26 unknown (≥$2.8B if Kling is included) · Q4-26 to date ≈$0.2B ($3.65B with CN deals) | E, l | method in JSON |
| Singapore AI startups funded in the last 24 months | Seed ~70 · Series A ~40 · Series B ~15 · Series C+ ~10 | E, l | JSON |
| AI-native share of funded AI startups | ~0.65 (range 0.45–0.85). The raw sample of 22 gives 0.86, but the AI-first accelerator cohort biases it upward. Indonesia ~0.45; Malaysia ~0.2 (hardware-heavy) | E, l | JSON |

Singapore's funding pattern is barbell-shaped.
- At the top, a few CN-origin or global rounds of $150M–$3B.
- At the bottom, a thin base of $1–20M rounds:
  - Agnes AI: $10M Series A [14]
  - Graas: $17M Series B [16b]
  - Ailytics: $7.4M Series A [8]
  - Dyna.AI: eight-figure Series A [13]
  - Staera: $4.6M pre-seed [16a]
  - Akro: $0.7M [15]

### b. Top startups (22 in JSON; selected here)

| Startup | Founder origin | Funding | Scale | Documented models / cloud | Inference |
|---|---|---|---|---|---|
| Manus (Butterfly Effect) | **CN** | Series B $75M, Apr-25 [10]; $500M, Oct-26 [8] | $125M run-rate, Dec-25 [11] | Relied on US models [11]; no cloud documented | high |
| Kling AI | **CN** | $2.8B Series D (Tracxn) [4] | — | — | high (H: own or China-based compute) |
| MiniMax | **CN** | $1.2B (Tracxn) [4] | — | Own models | high (H) |
| Supabase | NZ/UK founders; Tracxn lists Singapore | $150M, Oct-26 [8] | — | — | medium |
| Agnes AI | SG | $10M Series A, Feb-26 [14] | ~$20M ARR (company claim); "millions" of users | Own Agnes-1.5 models [14] | high |
| Graas | SG | $17M Series B, Aug-26 [16b] | — | — | medium |
| Dyna.AI | — | Eight-figure Series A, Mar-26 [13] | Bank customers | — | medium |
| Ailytics | SG | $7.4M Series A, Oct-26 [8] | — | — | medium |
| GfS SEA 2026 cohort (19 of the 24 listed startups are Singapore-based) | SG | Up to $350K in Google credits [18] | — | Early access to Gemini 3.5 offered [18] | low–med |

**Manus status (F, m)** [11][12]:
- Meta's acquisition was announced Dec-25.
- China's NDRC **blocked** it on 27-Apr-26.
- Meta cut ties on 15-Jun-26, and Manus declared itself independent on 11-Aug-26.
- Tracxn then records a $500M Manus round in Oct-26 [8].
- Manus is now Singapore-based, has CN founders and spends heavily on inference, which makes it a live target. It is tagged CN-GG for joint coverage with the GCR analyst.

No startup in this set publicly documents production use of Gemini or Vertex (gap).

### c. VC landscape (all three countries)

| VC | AI activity in the last 12 months (documented) | Cloud ties | Src |
|---|---|---|---|
| Vertex Ventures SEA & India | $1.5B AUM; led GreatAsic's $6.9M pre-Series A (MY, Jun-26); co-led FusionAP | None found | [53][48] |
| Openspace Capital (renamed from Openspace Ventures) | $800M across 6 funds; led Staera's $4.6M AI-chip pre-seed (Nov-26) | None found | [52][16a] |
| East Ventures | Led Sxored (AI credit, ID, Jul-25); published an "AI-first" white paper in 2025 | None found | [47][54] |
| Antler | $7.4M into SEA AI startups in H1-25; 14-company Disrupt AI portfolio; 116 rounds in 2026 (global) | None found | [50][51] |
| Tin Men Capital | Led Ailytics (Series A) and nanoSkunkWorkX (seed); joined Graas | None found | [8][48] |
| Kadan Capital | AI-native VC launched 2024; invested in Ringkas | None found | [47] |
| Sitara Capital (new) | $40M first close of a $100M vertical-AI fund (anchors Prosus and Jelawang); targets SG, MY and AU | Prosus | [49] |
| LemmaTree (Temasek-founded) | Led Graas's $17M Series B | None found | [16b] |
| Lion X (OCBC-advised) | Led Dyna.AI's Series A | None found | [13] |
| Alpha JWC, Golden Gate, Jungle, Monk's Hill, Insignia, AC Ventures, Wavemaker, Granite Asia, Peak XV/Surge, B Capital, EDBI, SEEDS, Khazanah/Dana Impak, Cradle, MDV, Kumpul, Iterative | No AI deal in the last 12 months verified in this pass; portfolio sites render with JavaScript | None found | gap |

**Finding (F, m):** none of the in-scope VCs shows a public partnership with AWS, Azure, OpenAI, Anthropic or Google on its own site. VC-led cloud deals in SEA appear to be bilateral and undisclosed (**H**). The funding supply is also shrinking: only one SEA-focused fund reached a final close in H1-26 ($8M), against 36 funds and $5B in 2022 (DealStreetAsia, cited in [49]) (**F, m**).

### d. Government and sovereign AI

| Item | Detail | Class for Google | Src |
|---|---|---|---|
| Budget 2026 (12-Feb-26) | National AI missions in 4 sectors (manufacturing, logistics, finance, healthcare); National AI Council chaired by the PM; "Champions of AI"; AI spend qualifies under the Enterprise Innovation Scheme for YA2027–28 (S$50K cap); larger one-north AI park; +S$1B for Startup SG Equity; RIE2030 S$37B | **Tailwind**; missions are a partner channel | [25] F,h |
| NAIS 2.0 and the "S$1B+ over 5 years" compute/talent pledge (2024) | Not re-verified | Tailwind | A, *stale* |
| AI Singapore SEA-LION | v4 27B was built on Gemma 3 in collaboration with Google [21]. **v5 (Nov-26) puts its flagship on Qwen 3.5 397B**; only the edge E2B model uses Gemma 4, and one model uses NVIDIA Nemotron [20] | Partner channel, **weakening toward Alibaba and NVIDIA** | F,h |
| Anthropic | Singapore office opened Oct-26 with a government AI-safety MOU | Competitor gaining a government channel | [43] F,m |

### e. Regulation
- **Agentic AI framework (F, h).** IMDA's Model AI Governance Framework for Agentic AI was launched 22-Jan-26 [22] and updated to v1.5 around May–June 2026, adding multi-agent risks and splitting obligations between platform providers and app developers [23]. It is guidance, not law.
- **MAS AI Risk Management Guidelines (F, h).** Issued 7-Oct-26 [24].
  - They take effect 7-Oct-27, with sections 5–6 by 7-Oct-28.
  - Financial institutions stay accountable for **third-party AI**.
  - MAS will consult on agentic AI in 2027.
  - **H:** BFSI startups selling to Singapore banks will need assurance documents from their model vendors, which favours vendors that provide in-region processing and audit artefacts.
- **PDPA.** No localisation requirement (A, *stale*).

### f. Competition
- **Clouds (F, h).**
  - AWS runs 3-AZ regions in Singapore, Jakarta, Malaysia and Thailand [40].
  - Google runs regions in Singapore, Jakarta and Bangkok, and **none in Malaysia** [37].
  - In SEA, only Singapore has Google A3/A4 GPUs [37], only Singapore offers in-region Gemini and MaaS processing [38], and there is **no public TPU zone** [39].
- **Model vendors (F, m).** OpenAI has had its Asia HQ in Singapore since late 2024, Anthropic opened in Oct-26, and Mistral opened its APAC HQ in Nov-26 [43]. Model vendors now sell direct to Singapore startups.
- **H:** AWS is the default for SEA startups because it got there first and has four full regions. Google wins on Gemini quality and credits. CN-origin startups favour Alibaba or their own infrastructure.

### g. Talent
- Budget 2026 adds AI SkillsFuture pathways and six months of free premium AI tools for selected courses [25] (**F, h**).
- A Singapore developer count was not found (gap).
- The e-Conomy 2026 report puts generative-AI use at 70% of Singapore's working population [2] (**F, m**).

### h. Cross-border
See Q1.

### i. Google's position
- **Infrastructure:** the Singapore region has A2/A3/A4 GPUs and in-region Gemini (**F, h**) [37][38].
- **Accelerator:** the GfS Accelerator SEA 2026 cohort is 25 startups with up to $350K in credits, run with EnterpriseSG and Komdigi [17][18] (**F, h**). Of the 24 startups named, 19 are in Singapore, 2 in Indonesia, 2 in Vietnam and **0 in Malaysia**.
- **Track record:** Google says 200+ alumni since 2018 have raised $6.6B [18].

---

## 2. Indonesia

### a. Formation and funding

| Metric | Value | Label | Src |
|---|---|---|---|
| Tracxn native-AI funding, Indonesia | $6M (period unclear; likely cumulative) vs Singapore $9.3B | F, m | [4][5] |
| Indonesian startup funding 2026 to 5-Oct | $392M, 69% of it Ajaib ($270M) | F, l | [57] |
| AI-labelled rounds documented 2025–26 | Elevarm $4.25M pre-A (Mar-25); Ringkas $5.1M pre-A (May-25); FancyTech B+ (CN, Apr-25); Sxored (East Ventures, Jul-25); SPUN $1.8M seed (Jan-26) | F, m | [47] |
| AI funding per quarter (Indonesia-domiciled) | Documented floor ≈$1–5M per quarter; estimate $2–8M | E, l | |
| AI startups funded in the last 24 months | Seed ~8 · Series A ~3 · Series B ~1 · Series C+ 0 | E, l | |

**H:** Indonesian-founder AI startups with a Singapore holdco appear in the Singapore figures, so Indonesia's own numbers understate founder activity.

### b. Top startups (11 in JSON)
- **Ringkas** (AI mortgage; Flourish, Kadan) [47].
- **SPUN** (AI visa infrastructure; Genesia) [47].
- **Sxored** (AI credit scoring; East Ventures) [47].
- **Majoo** (AI-native MSME platform) and **Dash Electric** (AI workforce platform), both in the GfS 2026 cohort [17].
- **Kata.ai** (reportedly >$20M raised [56], low confidence), **Analitica** (200K students), **DayaTani** and **Nexmedis**, all GfS alumni [18].
- **FancyTech** (`founder_origin: CN`) [47].
- None documents its model or cloud choice (gap).

### c. VCs
- Active in Indonesian AI: East Ventures, Genesia, Intudo, Kadan, and Cento (Monit) [47].
- Alpha JWC's visible 2026 activity is non-AI (Kopi Kenangan) [47].

### d. Government and sovereign AI

| Item | Detail | Class | Src |
|---|---|---|---|
| AI roadmap Perpres plus an ethics Perpres | Drafts finished; not confirmed signed as of Oct-26; no standalone AI law | Tailwind once signed | [29] F,l–m |
| Danantara–Telkom–PLN national AI data-centre hub | MoU signed late Oct-26; built on industrial estates | Partner channel / competitor | [27] F,m |
| Sovereign AI Fund | Targeted for 2027–29 (Komdigi): supercomputers, green data centres, cloud, talent | Potential partner | [28] F,l |
| Indosat–NVIDIA "AI Grid" | Mar-26: Lintasarta AI cloud; **next-gen Sahabat-AI built on NVIDIA Nemotron** | **Competitor** (sovereign GPU cloud) | [26] F,m |
| GfS SEA accelerator co-run with Komdigi | — | Partner channel | [18] F,h |

### e. Regulation
- **PDP Law and GR 33/2026 (F, m).** The PDP Law is in force, and its implementing rule, **GR 33/2026**, was promulgated 16-Jul-26 [30]:
  - 3×24-hour breach notice;
  - cross-border transfers left to future DPA rules;
  - DPA establishment unconfirmed.
- **US–Indonesia trade deal (F, l–m).** The Agreement on Reciprocal Trade (19-Feb-26) includes commitments on data transfers to the US [31].
- **Data localisation (A).** GR 71/2019 requires public-scope electronic system operators to localise; private-scope operators may host offshore.
- **BFSI rules.** OJK's AI rules were not verified (gap).

### f. Competition
- **Google Jakarta (F, h):** live, but GPUs are limited to G4 (no A3/A4), and there is **no in-region Gemini processing and no TPU** [37][38][39].
- **AWS Jakarta (F, h):** 3 AZs [40].
- **Microsoft Indonesia Central (F, h):** opened May-25, backed by a $1.7B commitment for 2024–28 [41].
- **H:** Gemini workloads with residency constraints go to Lintasarta or Indosat, or to Azure and AWS, unless they route to Singapore.

### g. Talent
Indonesia has **6.34M GitHub developers** (Sep-26), the 7th-largest base worldwide [46] (**F, h**).

### i. Google's position
- Jakarta region (no GPUs beyond G4).
- Komdigi accelerator partnership.
- Google AI Plus launched at Rp75,000 [45].
- Alumni named in [18].

---

## 3. Malaysia

### a. Formation and funding

| Metric | Value | Label | Src |
|---|---|---|---|
| Tracxn native-AI funding, Malaysia | $8M | F, m | [4][5] |
| AI-labelled rounds 2026 | respond.io $62.5M Series B (Jun-26; AI customer platform; Malaysia-founded) · GreatAsic $6.9M pre-A (AI chip design) · nanoSkunkWorkX $2M seed (AI chip packaging) | F, m | [48] |
| AI startups funded in the last 24 months | Seed ~6 · Series A ~3 · Series B ~1 · Series C+ 0 | E, l | |

Malaysian AI funding skews toward **semiconductors and hardware**, not model-consuming applications (**F, m**) [48].

### b. Top startups
- respond.io, GreatAsic, nanoSkunkWorkX [48].
- **Wise AI** (eKYC, eight-figure Series A; *stale*) [55].
- **Mesolitica** (Malay LLMs; listed as an ILMU partner) [35].
- Only 5 startups meet the evidence bar, against the 8–15 targeted (gap).
- YTL AI Labs (ILMU) is a corporate, not a startup.

### c. VCs
- Vertex SEA & India, Tin Men, Gobi, Golden Gate (3cat) and Sitara [48][49].

### d. Government and sovereign AI

| Item | Detail | Class | Src |
|---|---|---|---|
| National AI Office (NAIO) AI Governance Bill | Consultation 10–31 Jul-26. Three risk tiers; a Central AI Authority; covers AI "regardless of where hosted"; tabling unconfirmed | Neutral / tailwind | [33] F,m |
| Johor data-centre buildout | **1,110 MW live, 0.7% vacancy, 8,542 MW pipeline** (Knight Frank, H1-26); Johor committee screens water and power use | Tailwind (infrastructure) | [34] F,m |
| YTL AI Cloud / ILMU | Sovereign platform with "100% data residency"; ILMU models built with **NVIDIA** | Competitor / possible partner | [35] F,m |
| Google's US$2B Malaysia data centre and region | Announced 2024; **no Malaysia region listed as of 3-Dec-26** | Gap | [36] *stale*; [37] F,h |

### e. Regulation
- **PDPA amendments (F, m)** [32]:
  - phased in from 2025;
  - breach notification from Jun-25;
  - cross-border transfer guidelines issued 29-Apr-25, replacing the whitelist with a risk-based test.
- **BFSI rules.** BNM RMiT was not verified (gap).

### f. Competition
- AWS Malaysia region is live [40].
- Microsoft Malaysia West has been GA since May-25, with a Johor region planned [42].
- Google is the only one of the three hyperscalers **without a live Malaysian region** (**F, h**).

### i. Google's position
- No Malaysia region yet.
- 0 Malaysian startups in the 2026 accelerator cohort [17].
- No Malaysian partner agency named for the accelerator [18].

---

## 4. Questions

**Q1. What share of SEA startup AI cloud spend is billed through Singapore?**
**E, l:** about **65%** (range 50–80%) of SEA startup AI cloud spend, excluding CN-origin megadeal companies.

Method:
1. Singapore holds about 73% of SEA AI startups by count (495 of ~680) [1][3].
2. It takes about 90–92% of funding value [6][7] and about 67% of deals [7].
3. Weight toward value, because inference spend tracks scale.
4. Discount for local-entity billing.
   - **H:** Indonesian and Vietnamese operating companies often contract cloud locally for VAT and withholding tax, rupiah billing, GR 71 public-scope hosting and OJK rules.
   - **H:** Tracxn's note on fundraising entities points the same way [5].
5. Exclude Kling and MiniMax, whose compute is likely captive.

For Indonesia-operating startups alone, **40–60%** is billed through Singapore holdcos (**H, l**).

**Crediting.** If revenue is credited by billing entity, most SEA startup AI revenue lands in Singapore. To avoid gaming and double counting:
- tag every account with *billing country* and *primary-market country*;
- set the SEA startup target as one pool with Singapore as the booking hub;
- give CN-GG accounts shared credit with GCR.

**Q2. Does Indonesia justify dedicated coverage?**
- **Talent is deep:** 6.34M developers [46].
- **Consumer scale is proven:** Indonesia was the first SEA market for both ChatGPT Go and Google AI Plus, each at Rp75,000 [44][45].
- **AI startup formation in-country is thin:** $6M of native-AI funding [5], about 5 documented AI rounds in 24 months [47], and 2 of the 24 accelerator places [17].

**H, m:** this does **not** justify a VC-led AI-startup team. It does justify a small Indonesia pod covering four things:
- digital natives;
- developer-led self-serve acquisition (Gemini API with rupiah payment);
- telco and sovereign channels (Indosat/Lintasarta, Telkom/Danantara);
- shadow credit for Indonesian-founder startups booked through Singapore.

**Q3. What does Malaysia's data-centre buildout mean for Google?**
Johor has 1,110 MW live at 0.7% vacancy, against Singapore's 4.9% [34]. That is regional overflow capacity, but Google has no Malaysian region [37].

Opportunities (**H, m**):
1. Bring the Malaysia region live with GPUs and in-country Gemini processing, since the AI Governance Bill reaches AI "regardless of where hosted" [33].
2. Use Johor capacity for Singapore-billed startups that need GPUs or TPUs. There is no SEA TPU zone today [39].
3. Co-sell Gemini and Model Garden through YTL AI Cloud.
4. Serve EDA and simulation workloads for Malaysia's AI-chip startups.

Revenue that Malaysian startups generate directly stays small (**E, l**).

**Q4. Where VC money is thin, what replaces it?**
- **Evidence of thin VC money:**
  - 9M-26 SEA seed funding was $270M across 90 deals [6].
  - Only one SEA fund reached a final close in H1-26 [49].
- **Replacements, with evidence:**
  1. **Accelerators co-run with government** (EnterpriseSG, Komdigi): Google's alumni have raised $6.6B [18].
  2. **Antler-style volume:** Antler invested $7.4M in SEA AI in H1-25 and did 116 rounds in 2026 [50][51].
  3. **Corporate and sovereign model teams:** Indosat/Sahabat-AI, YTL/ILMU, Telkom [26][35].
  4. **Developer-led acquisition:** Indonesia's 6.34M developers [46].
  5. **ISV and SI routes into enterprise:** enterprise workloads are 45–60% of AI usage in Singapore and Malaysia [2].

**Q5. Where is the line between startups and digital natives?**
**A, m:** a company is a *strategic/digital-native account* if any one of these is true:
- it is listed;
- it is majority-owned by a listed or strategic group;
- its trailing revenue or ARR is at least US$100M;
- its last valuation is at least US$1.5B and it was founded before 2020.

Above the line (status from public knowledge, A/*stale* unless cited):
- Grab, Sea/Shopee, GoTo, Bukalapak, Blibli (listed).
- Lazada (Alibaba); Tokopedia (ByteDance/GoTo).
- Traveloka, Carousell, Carsome, Ninja Van, Kredivo/FinAccel, Akulaku, Xendit, Ajaib (valuation or revenue).
- **Manus** ($125M run-rate [11]); Kling AI and MiniMax (CN-GG, captive).

**Q6. What is the evidence on willingness to pay?**
- **Consumer price points (F, h):** ChatGPT Go and Google AI Plus cost Rp75,000 (about $4.50) in Indonesia [44][45], about 0.22× the US Plus price.
- **Usage (F, m):** AI usage per capita in SEA is about 10% of US levels [2].
- **ARPU (E, l):** Agnes AI's roughly $20M ARR [14] spread over "millions" of users implies single-digit dollars per user per year.
- **H:** both vendors launched sub-$5 tiers in Indonesia first, which suggests high price elasticity.
- No measured elasticity study exists for these markets (gap).

**Q7. How does Gemini compare on Indonesian and Malay?**
Source: the SEA-HELM leaderboard, updated 24-Nov-26, 111 models [19] (**F, h**). Confidence intervals are about ±0.5, so the top cluster is statistically tight.

| Language | #1 | Best of the rest | Best open-weight | Gemma 4 31B | Google in top 10 |
|---|---|---|---|---|---|
| Indonesian | Gemini 4 Carbon 83.60 | GPT 6 Astra 83.47; Claude Opus 4.8 82.04 (#9) | SEA-LION v5 (Qwen) 80.43 (#14) | 79.07 (#25) | 6 |
| Malay | Gemini 3.1 Pro Preview 81.54 | GPT 5.6 Sol 80.96; Opus 4.8 78.97 (#21) | SEA-LION v5 (Qwen) 79.74 (#11) | 78.32 (#24) | 6 |

- **Gemini leads both languages.** Even Gemini 3.1 Flash-Lite scores 79.5 in both.
- **Open models trail by only 2–3 points.** That gap narrows Google's quality advantage for price-sensitive buyers (**H**).
- **ILMU is not on the leaderboard.** YTL reports a Malay MMLU score of 87.2 for ILMU (vendor claim) [35].

---

## 5. Gaps
- No quarterly AI funding by country from DealStreetAsia, Cento or Enterprise Singapore; e27 and SCMP are behind bot protection.
- No startup in SG, ID or MY publicly documents production use of Gemini, AWS or Azure.
- VC portfolio pages render client-side, so AI deal counts and cloud ties for 17 VCs are unverified.
- OJK and BNM RMiT AI rules; Indonesia's DPA status; Singapore and Malaysia developer counts; AWS investment amounts (not re-verified).
- Kling AI's Singapore domicile and whether its two rounds are one; MiniMax's classification.

## Sources
1. Google, "ASEAN's $300B digital economy enters the AI reality" (e-Conomy SEA 2025) — https://blog.google/around-the-globe/google-asia/sea-economy-2025/ — 2025-11-11
2. DealStreetAsia, "SE Asia's AI applications capture 80% of $3.2b private funding in H1 26" — https://www.dealstreetasia.com/stories/se-asia-digital-economy-2035-498691 — 2026-10-21 (also Crowdfund Insider, https://www.crowdfundinsider.com/?p=319735, 2026-10-21)
3. SCMP, "Singapore-based AI start-ups draw most funding…" (as reported in search; page 403) — https://www.scmp.com/week-asia/economics/article/3332375/singapore-based-ai-start-ups-draw-most-funding-southeast-asia-report — 2025-11
4. Crowdfund Insider, "Southeast Asia AI Startup Funding Hits $4.1bn in 2026" (Tracxn) — https://www.crowdfundinsider.com/2026/08/297239-southeast-asia-ai-startup-funding-hits-4-1bn-in-2026/ — 2026-08-15
5. Eco-Business, "Singapore dominates Southeast Asia AI funding" (Tracxn) — https://www.eco-business.com/id/news/singapore-dominates-southeast-asia-ai-funding-as-investment-surges/ — 2026-08-17
6. Hyphen Partners EP-205 (Tracxn 9M-26) — https://hyphenpartners.substack.com/p/ep-205-southeast-asias-tech-funding — 2026-10-08
7. e27, "SEA startup funding jumps to US$7.25B" (Kickstart/DealStreetAsia; via search, page bot-protected) — https://e27.co/sea-startup-funding-jumps-to-us7-25b-but-most-founders-are-still-waiting-20260924/ — 2026-09-24
8. TNGlobal, "SEA startup funding surges to $3.68B in October 2026" — https://technode.global/2026/11/04/southeast-asia-startup-funding-surges-to-3-68b-in-october-2026-up-1665-from-september/ — 2026-11-04
9. TNGlobal, "SEA startup funding drops to $27.1M in November 2026" — https://technode.global/2026/12/04/southeast-asia-startup-funding-drops-to-27-1m-in-november-2026-down-96-from-october/ — 2026-12-04
10. TechCrunch, "Meta just bought Manus" — https://techcrunch.com/2025/12/29/meta-just-bought-manus-an-ai-startup-everyone-has-been-talking-about — 2025-12-29
11. Wikipedia, "Manus (AI agent)" (citing WSJ 2026-04-27, TechCrunch 2026-04-27, Nikkei 2026-04-28) — https://en.wikipedia.org/wiki/Manus_(AI_agent) — accessed 2026-12-04
12. TechCrunch, "China blocks Meta's $2B Manus deal" — https://techcrunch.com/2026/04/27/china-vetoes-metas-2b-manus-deal-after-months-long-probe/ — 2026-04-27
13. Dyna.AI, Series A release — https://dyna.ai/release/dyna-ai-series-a-raises-to-scale-agentic-ai/ — 2026-03-03
14. The AI Insider, "Agnes AI… confirms Series A" — https://theaiinsider.tech/2026/04/13/singapores-own-ai-company-agnes-ai-expands-ai-infrastructure-platform-and-confirms-series-a-funding/ — 2026-04-13
15. DealStreetAsia, "Singapore AI startup Akro raises $700K" — https://www.dealstreetasia.com/stories/se-asia-deals-30-june-487217 — 2026-06-30
16. TNGlobal search listings: (a) Staera, Ailytics, Botsync — https://technode.global/?s=Singapore+AI+raises — items dated 2026-10-26 to 2026-11-18; (b) Graas $17M Series B — https://technode.global/?s=AI+startup+Singapore+Series — item dated 2026-08-13
17. Google for Startups Accelerator: Southeast Asia (2026 cohort) — https://startup.google.com/programs/accelerator/southeast-asia/ — accessed 2026-12-04
18. Google Indonesia blog, AI startup corridor — https://blog.google/intl/id-id/company-news/outreach-initiatives/google-cloud-luncurkan-koridor-inovasi-startup-ai-dari-asia-tenggara-ke-silicon-valley/ — 2026-06-10
19. AI Singapore, SEA-HELM leaderboard — https://leaderboard.sea-lion.ai/ — data updated 2026-11-24
20. AI Singapore, SEA-LION README and v5 model pages — https://github.com/aisingapore/sealion — v5 released 2026-11
21. Google DeepMind Gemmaverse, SEA-LION v4 — https://deepmind.google/models/gemma/gemmaverse/sea-lion-v4/ — 2025-08
22. MDDI, "Singapore launches new Model AI Governance Framework for Agentic AI" — https://www.mddi.gov.sg/newsroom/singapore-launches-new-model-ai-governance-framework-for-agentic-ai--/ — 2026-01-22
23. Baker McKenzie, "IMDA updates MGF for Agentic AI" — https://www.bakermckenzie.com/en/insight/publications/2026/06/singapore-imda-updates-model-ai-governance-framework-for-agentic-ai — 2026-06
24. MAS, "MAS sets out supervisory expectations on responsible AI adoption" — https://www.mas.gov.sg/news/media-releases/2026/mas-sets-out-supervisory-expectations-on-responsible-ai-adoption-by-financial-institutions — 2026-10-07
25. Frontier Enterprise, "Key enterprise tech takeaways from Singapore Budget 2026" — https://www.frontier-enterprise.com/key-enterprise-tech-takeaways-from-singapore-budget-2026/ — 2026-02-13
26. DataCenterNews Asia, "Indosat, Nvidia build AI Grid to power Sahabat-AI" — https://datacenternews.asia/story/indosat-nvidia-build-ai-grid-to-power-sahabat-ai — 2026-03-19
27. Katadata, "Telkom, Danantara, PLN Kembangkan Hub Pusat Data AI" — https://katadata.co.id/digital/teknologi/6ae46777acc34/telkom-danantara-pln-kembangkan-hub-pusat-data-ai-berbasis-kawasan-industri — 2026-10 (late October)
28. Bisnis.com, "Komdigi ungkap peluang Danantara dukung pendanaan data center AI" (via search; page 403) — https://teknologi.bisnis.com/read/20260618/101/1981581/komdigi-ungkap-peluang-danantara-dukung-pendanaan-data-center-ai-lewat-dana-abadi — 2026-06-18
29. regulations.ai, "Indonesia AI Regulation Overview" / HKTDC — https://regulations.ai/regulations/indonesia-summary — accessed 2026-12-04 (secondary)
30. Rödl & Partner, "Indonesia enacts implementing regulation for the PDP Law (GR 33/2026)" — https://www.roedl.com/en/insights/major-data-privacy-development-indonesia-enacts-implementing-regulation-for-the-pdp-law-gr33-2026/ — 2026-11-03
31. Rajah & Tann, "Indonesia's PDP Law updates: DPA, U.S. trade-related data transfers" (via search; page 403) — https://www.rajahtannasia.com/viewpoints/indonesias-pdp-law-updates-dpa-u-s-trade‑related-data-transfers-and-recent-court-rulings/ — 2026
32. Mayer Brown, "Key amendments to Malaysia's PDPA and cross-border transfer guidelines" — https://www.mayerbrown.com/ja/insights/publications/2025/07/from-legislative-reform-to-practical-guidance-key-amendments-to-malaysias-pdpa-and-the-launch-of-cross-border-transfer-guidelines — 2025-07
33. Baker McKenzie, "Malaysia: Public Consultation on the AI Governance Bill" — https://www.bakermckenzie.com/en/insight/publications/2026/07/malaysia-public-consultation-on-the-ai-governance-bill — 2026-07
34. The Edge Malaysia (Knight Frank), "Johor leads APAC data centre pipeline" — https://theedgemalaysia.com/node/812609 — 2026-07-30
35. YTL AI Labs (ILMU) — https://www.ytlailabs.com/ — accessed 2026-12-04
36. FutureCIO, "Google announces 1st data centre and cloud region in Malaysia" — https://futurecio.tech/google-announces-development-of-1st-data-centre-and-cloud-region-in-malaysia/ — 2024-06-04 (*stale*)
37. Google Cloud, "Regions and zones" — https://docs.cloud.google.com/compute/docs/regions-zones — updated 2026-12-03
38. Google Cloud, "Generative AI on Vertex AI locations" — https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations — updated 2026-12-04
39. Google Cloud, "Cloud TPU regions and zones" — https://docs.cloud.google.com/tpu/docs/regions-zones — updated 2026-12-02
40. AWS, "AWS Regions" — https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html — accessed 2026-12-04
41. Microsoft, "Microsoft opens Indonesia Central" — https://news.microsoft.com/source/asia/2025/05/27/microsoft-opens-indonesia-central/ — 2025-05-27 (*stale* by 3 days)
42. Microsoft, "First cloud region in Malaysia" / "Johor Bahru region" — https://news.microsoft.com/source/asia/features/microsoft-announces-its-first-cloud-region-in-malaysia-empowering-more-malaysian-organizations-to-accelerate-ai-innovation/ — 2025-05-28
43. Computer Weekly, "Anthropic opens Singapore office" — https://www.computerweekly.com/news/366652182/Anthropic-opens-Singapore-office-signs-AI-safety-pact-with-government — 2026-10; Fortune — https://fortune.com/2026/09/16/anthropic-open-singapore-office-october-chasing-openai-southeast-asia/ — 2026-09-16
44. TechCrunch, "OpenAI launches ChatGPT Go in Indonesia" — https://techcrunch.com/2025/09/22/after-india-openai-launches-its-affordable-chatgpt-go-plan-in-indonesia/ — 2025-09-22
45. TechCrunch, "ChatGPT Go expands to 16 countries in Asia" — https://techcrunch.com/2025/10/09/openais-affordable-chatgpt-go-plan-expands-to-16-new-countries-in-asia — 2025-10-09
46. GitHub, "Octoverse 2026" — https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/ — 2026-10-28
47. TNGlobal search listing, "Indonesia AI funding" (Ringkas, SPUN, Sxored, FancyTech, Elevarm, Kopi Kenangan) — https://technode.global/?s=Indonesia+AI+funding — items 2025-03-13 to 2026-09-24
48. TNGlobal search listing, "Malaysia AI raises" (respond.io, GreatAsic, nanoSkunkWorkX, FusionAP, 3cat) — https://technode.global/?s=Malaysia+AI+raises — items 2026-03-17 to 2026-11-18
49. FundMomentum, "Sitara Capital $40M first close" — https://fundmomentum.vc/blog/sitara-capital-40m-first-close-100m-debut-fund-2026 — 2026
50. TNGlobal, "Antler backs 14 AI startups" — https://technode.global/2025/12/17/antler-backs-14-startups-with-early-commercial-traction/ — 2025-12-17
51. e27, "The 50 VCs that kept SEA startups funded in 2026" (via search) — https://e27.co/who-is-still-writing-cheques-the-50-vcs-that-kept-southeast-asias-startups-funded-in-2026-20261123/ — 2026-11-23
52. Openspace Capital homepage — https://www.openspacecapital.com/ — accessed 2026-12-04
53. Vertex Ventures SEA & India homepage — https://www.vertexventures.sg/ — accessed 2026-12-04
54. East Ventures homepage — https://east.vc/ — accessed 2026-12-04
55. Wise AI Series A (*stale*) — https://www.digitalnewsasia.com/startups/malaysian-startup-wise-ai-raises-8-figure-series-mtdc-vt-sbi-and-sunway-group — 2024
56. Indonesia AI startups (Kata.ai, Omen AI) — https://beststartup.asia/top-10-southeast-asia-ai-startups-2026/ — 2026 (low quality; Kata.ai only)
57. Soedja, "Indonesia Startup Funding 2026: US$392M" — https://soedja.com/blog/indonesia-startup-funding-2026 — 2026-10 (low quality)
