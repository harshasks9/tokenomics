# Korea market brief: AI startups (Stage A)

**As of:** 2026-12-04 · **Region:** KR · **Scope:** Korean AI startups as consumers of Google Cloud AI (Gemini/Vertex, Model Garden, TPU/GPU, AI-attributable infrastructure). Japan revenue is out of scope and is not sized here.

**Labels:** FACT (sourced), ESTIMATE (derived; method shown), HYPOTHESIS, ASSUMPTION. Confidence is shown as H/M/L. FX ASSUMPTION: KRW 1,400 = USD 1 (±7%; 2026 sources imply rates from 1,330 to 1,500).

**Bottom line:** Korean AI funding is rising fast but is concentrated in chips and sovereign model builders. Those companies supply compute or compete for it. They do not buy much of it. The inference-heavy startups are consumer AI apps (Wrtn, Zeta), and they already run several models at once. Google's main blockers are structural, not model quality:
- Seoul in-country processing is limited to an older Gemini model.
- Every hyperscaler is stuck at CSAP Low.
- The government sells subsidised B200 capacity through local operators.
- AWS and Anthropic hold the SK/Upstage/Twelve Labs axis.

---

## a. AI startup formation and funding

| Period | All-sector startup investment | Deals | AI share | AI $ (USD m) | Source |
|---|---|---|---|---|---|
| 2025 (full year) | KRW 6.57T | 1,155 (down >30% YoY) | 23.6% of amount | ≈1,110 (ESTIMATE) | [1] FACT H; AI $ ESTIMATE M |
| Q1 2026 | ≈KRW 2.17T | 258 | n/a | null | [2] derived FACT M |
| Q2 2026 | KRW 5.63T (incl. Dunamu share sale, KRW 2.2T) | 282 | n/a | null | [2] FACT M |
| H1 2026 | KRW 7.80T | 540 | AI and robotics KRW 2.685T (≈34%) | ≈1,920 (AI and robotics) | [2] FACT M |
| Oct 2026 | KRW 1.02T | 86 | AI and robotics 53% (37% excluding FuriosaAI) | ≈390 | [3] FACT M |
| Jan–Oct 2026 | KRW 11.7T (up 91% YoY) | 1,008 (down 28% YoY) | n/a | null | [3] FACT M |

- **FACT (M):** The VC later restated full-year 2025 at KRW 6.94T [2]. Its counts are revised after the fact, and the H1 and Jan–Oct deal growth rates do not reconcile. Treat quarterly deal counts as ±10%.
- **Concentration (FACT, M):** The top three AI companies took 55.8% of AI startup funding in H1 2026, up from 29.6% in 2025. AI chips plus model developers rose from 25.6% to 60.2% of AI funding. AI services and applications fell from 54.3% to 21% (SPRi via [3]).
- **Rounds are getting larger (FACT, M):** H1 2026 median round KRW 7B (2× YoY). Deals of KRW 10B or more made up 93% of the amount [2]. AI and robotics took 91.5% of H1 seed investment by amount, driven by mega-seeds: Asteromorph KRW 42B, Config Intelligence KRW 40B, Realworld KRW 39B [2].
- **OECD comparison (FACT, M):** A KCCI analysis of OECD data puts Korea at USD 1.57B of AI VC through Q3 2025, about 1% of the global total [4]. Its definition differs from The VC's.
- **Top 2026 rounds (FACT, M):**
  - Rebellions: KRW 640B pre-IPO (Mar) [34][35]
  - FuriosaAI: KRW 260B counted in October [3]; Bloomberg reports USD 620M at a USD 2.9B valuation [36]
  - Upstage: KRW 180B Series C first close (Apr) [32]
  - Wrtn: KRW 100B Series C (Aug) [29]
  - Twelve Labs (US HQ): USD 100M Series B (Jul) [31]
- **AI-native vs AI-enabled:** no Korean source splits the two. Value is null (gap).
- **Q4-2024 to Q4-2025 quarterly AI split:** not public in sources reached. Value is null.

## b. Top AI startups (documented model and cloud choices only)

The full list of 31 is in `korea.json`. "n/v" means not verified in this session.

| Company | HQ | Category | Latest round / scale | Models (documented) | Cloud (documented) | Inference |
|---|---|---|---|---|---|---|
| Wrtn Technologies | KR | Consumer chat and character (Crack, OOC) | Series C KRW 100B, valuation >KRW 1T (Aug 2026); 2025 revenue KRW 47.1B (15×); 2026 guidance >KRW 200B; OOC (N. America) KRW 10B a month within 3 months [28][29] | Gemini 2.5 [16]; Claude [19] | n/v | High |
| Scatter Lab (Zeta) | KR | AI companion | Japan revenue KRW 1.1B in Dec 2025; KRW 75M a day in early 2026; Japan DAU >200k [30] | n/v | n/v | High |
| Upstage | KR | Model builder (Solar) | Series C KRW 180B (Apr 2026), >KRW 1T valuation, ~KRW 400B raised; National Growth Fund (NGF) KRW 100B; IPO targeted for end-2026 at KRW 3.5–5T [9][32][33] | Own Solar | Amazon investor (aggregator, L) | Medium (trains on own GPUs) |
| Twelve Labs | US (SF) | Video foundation models | Series B USD 100M (Jul 2026), >USD 207M raised [31] | Own (Marengo, Pegasus) | **AWS preferred; Trainium commitment; launches on AWS first** [31] | High |
| Channel Corp | KR | AI CX SaaS | 230k customers across KR, JP and US [19] | **Claude** [19] | n/v | Medium |
| Law&Company | KR | Legal | n/v | Claude [19] | n/v | Medium |
| Motif Technologies | KR | Model builder | Cut from sovereign programme in Aug 2026 [6] | Own | n/v | Medium |
| NC AI | KR | Model builder (VARCO) | Cut from sovereign programme in Jan 2026 [5] | Own | Google Cloud showcase customer [16] | Medium |
| Rebellions | KR | AI chips (supplier) | KRW 640B pre-IPO at KRW 3.4T; 2025 revenue KRW 32B; KOSDAQ listing targeted for H1 2027 [34] | – | – | Low (supplier) |
| FuriosaAI | KR | AI chips (supplier) | USD 620M Series D at USD 2.9B (L–M); IPO late 2028 [36][34] | – | – | Low |
| DeepX | KR | Edge AI chips (supplier) | Series D KRW 300–350B in progress [34] | – | – | Low |
| Lunit, Vuno | KR (KOSDAQ) | Medical imaging | n/v | n/v | n/v | Medium |
| Liner, Mathpresso, Riiid, Allganize, Sionic, Konan, Saltlux, Nota | KR (Allganize may be JP/US) | Mixed | n/v | n/v | n/v | – |
| Moloco, Sendbird | US | Ad-tech ML; chat API | n/v | n/v | n/v | – |

- **HYPOTHESIS:** Wrtn's KRW 61.1B of 2025 "platform operating fees" (130% of revenue) [28] is mostly model-API and cloud spend. That makes Wrtn the largest documented Korean startup inference buyer.

## c. VC landscape

| VC | Type | AI activity (FACT unless noted) | Cloud or model ties |
|---|---|---|---|
| Kakao Ventures | CVC (Kakao) | 2025: 27 deals, KRW 20.7B; first institutional cheque in ~90% of new deals; 2026 focus is AI [38] | Indirect: Kakao is allied with OpenAI and Google [23][24] |
| SBVA | Regional (SoftBank lineage) | 2025: 17 companies, KRW 126.7B; AUM KRW 2.9T; KRW 150B "Alpha Korea Sovereign AI Fund" (Dec 2025); early Upstage investor [39][33] | SoftBank/OpenAI lineage (HYPOTHESIS: no direct tie documented) |
| Sazze Partners (Primer Sazze) | US/KR | Led Upstage Series C [32] | – |
| Bass Ventures | Local | 2025: 31 startups, KRW 28.1B [40] | **Anthropic:** co-hosted Claude Build Day [19] |
| Korea Investment Partners | Local | Twelve Labs investor [31] | **Anthropic:** co-hosting Push to Prod hackathon [19] |
| Naver Ventures | CVC | Co-led Twelve Labs Series B [31] | Naver Cloud; yet Twelve Labs chose AWS |
| Mirae Asset | Financial / VC | Co-led Rebellions pre-IPO; in Upstage C [35][32] | – |
| KDB (Korea Development Bank) | Policy bank | Wrtn, Rebellions (KRW 50B), Upstage [29][9] | – |
| National Growth Fund | Gov FoF + direct | KRW 150T; up to KRW 30T for AI; KRW 10T to AI and semis in 2026; ~KRW 2T executed in AI by May 2026 [41][52] | Funds domestic chips, models and the National AI Computing Center |
| Hyundai/Kia, Amazon, Coreline, Goodwater | CVC / global | Upstage C; Twelve Labs B; Wrtn C [32][31][29] | **Amazon: AWS** |

Altos, Strong, KB Investment, Hashed, Kakao Investment, Naver D2SF, Samsung Next, SK, LG Tech Ventures, IBK and KVIC: AI deal counts were not verified (gap).

## d. Government and sovereign AI

| Programme | Status (FACT) | For Google |
|---|---|---|
| Sovereign foundation model ("Dokpamo") | Jan 15 2026: Naver Cloud dropped (frozen external encoder failed the independence test) and NC AI dropped; LG, SKT and Upstage passed [5]. Motif added, then cut Aug 18 2026; scoring is benchmark 40, expert 35, user 25 [6]. Third round by end-2026 picks 1–2 teams; no result found as of 2026-12-04 | **Competitor** at the model layer. **Partner channel** for the eliminated teams (NC AI, Motif, Naver) |
| NVIDIA 260k GPUs (Oct 2025) | Allocation: Samsung 50k, SK 50k, Hyundai 50k, Naver Cloud 60k, government 50k (35k direct plus 15k via the computing center). ~21k B200-equivalent secured; the rest due early 2027. Reaffirmed after Jensen Huang resigned (Nov 2026). NVIDIA bought 4.13% of Naver for KRW 1.34T [7] | **Competitor** (owned capacity displaces cloud accelerators) |
| Government GPU leasing | ~2,000 B200 offered to SMEs and startups in 2026; KRW 6.4M per 8-GPU server-month vs ≈KRW 50M at market rates (≈87% subsidy), 50% further off for youth firms; 2–16 servers per project [8] | **Competitor** for startup GPU spend |
| National AI Computing Center | Samsung SDS consortium (with Naver Cloud, Kakao, KT, Samsung Electronics) confirmed May 2026; Haenam site; 15k GPUs by 2028; SPC equity KRW 400B plus up to KRW 2T loans via the NGF [9][10] | **Competitor** (local stack) |
| AI Basic Act | In force Jan 22 2026: notice and labelling for generative and high-impact AI; high-impact risk duties; fines up to KRW 30M; at least a 1-year grace period on fines and fact-finding [17] | **Neutral to mild tailwind** (compliance favours mature platforms) |

## e. Regulation

- **CSAP (FACT, H):** Google Cloud holds CSAP **Low (Group C)** for Seoul-region IaaS and PaaS. "Generative AI on Vertex AI" is in scope [11]. AWS and Azure hold the same tier [12][13]. Low tier excludes systems that process personal data [13].
  - April 2026: the government decided to wind down CSAP grading in favour of a single NIS-led framework [14] (FACT, M).
  - HYPOTHESIS: this could reopen Medium/High-equivalent public workloads to hyperscalers.
- **Finance (FACT, M):**
  - SaaS on internal business networks was regularised in April 2026. Generative AI runs under sandbox, with regularisation planned for 2026.
  - The FSC said on Jul 15 2026 it will scrap network separation entirely and legislate a Digital Finance Safety Act [18].
  - 53% of 150 surveyed financial institutions name AWS as their primary cloud (AWS/IDC survey, vendor-sponsored, M) [42].
- **PIPA (FACT, H):**
  - An amendment creating an AI-development special provision (law no. 21910) was promulgated Sep 8 2026 and takes effect Mar 9 2027. It allows original (non-pseudonymised) personal data with PIPC review [46].
  - The PIPC's 3rd Basic Plan (2027–29) shifts to "flexible AI rules" [46].
  - Cross-border transfer and medical-data cloud rules for 2025–26 were not verified (gap).

## f. Local competitive dynamics

- **SKT (FACT, M):** Anthropic stake booked at KRW 3.51T (Jun 2026); joined the USD 65B Series H; member of Project Glasswing with Claude Mythos access [20][21]. SK–AWS 15-year Ulsan AI data centre: 41MW by Nov 2027, 103MW by Feb 2029 [22]. **AWS/Anthropic-aligned.**
- **Kakao (FACT, H):** ChatGPT for Kakao reached 13M cumulative sign-ups (Q2 2026) [23]. Kakao also signed a Google strategic partnership (Feb 2026) on on-device AI, infrastructure and glasses [24]. **Dual-aligned.**
- **Samsung (FACT, H):** Device eXperience (DX) division adopting Gemini Enterprise company-wide (Jul 2026) [25]. Samsung SDS is also rolling Claude across Samsung Electronics [19]. Leads the computing-centre consortium [10].
- **Naver (FACT, H):** Own HyperCLOVA X and Naver Cloud; 60k NVIDIA GPUs; NVIDIA equity [7]. Yet it deployed Claude Code company-wide [19]. **Competitor.**
- **LG (FACT, H):** K-EXAONE is a sovereign finalist. LG CNS is rolling out Claude to thousands of staff [19].
- **KT:** Microsoft partnership. The 2026 status was not verified (gap; the 2024 deal is stale).
- **Anthropic (FACT, H):** Seoul office opened Jun 17 2026, with an MSIT public-sector MOU, Claude for Startups, and VC-hosted founder events. Korea is a top-12 Claude.ai country [19].
- **OpenAI (FACT, M, stale):** Korea is No. 2 globally for ChatGPT paid subscribers (OpenAI, May 2025) [27].
- **Who is winning startups (ESTIMATE, M):**
  - AWS wins on infrastructure, through credits, investor-linked commitments (Amazon in Upstage and Twelve Labs) and financial-sector references.
  - Anthropic and OpenAI win the model API. Developer pull for Claude Code; consumer pull for ChatGPT.
  - Google wins on price and performance at the margin (Wrtn cited Gemini 2.5's cost-effectiveness [16]).

## g. Talent and developer ecosystem

- Anthropic reports Claude meetups drawing hundreds of developers since Sep 2025. It is giving Claude access to 60 researchers at the National AI Research Lab (KAIST, Korea University, Yonsei, POSTECH) [19] (FACT, H).
- Startup Alliance counts 165 Korean-founded startups headquartered in the US; 85.5% were founded there and 14.5% flipped [37] (FACT, M).
- No 2025–26 count of AI engineers or ML PhDs was found (gap).

## h. Cross-border

- **US (FACT, H):**
  - Twelve Labs is San Francisco-headquartered and runs on AWS [31].
  - Wrtn's North American OOC hit KRW 10B a month, and overseas revenue now exceeds domestic [29].
  - Channel Talk serves KR, JP and US customers [19].
- **Japan (FACT, H):** Zeta has more users in Japan than in Korea [30]. Wrtn operates in Japan [28]. Allganize moved its headquarters to Tokyo (search snippet; L).
- **Attribution (ASSUMPTION):** Spend billed to a US parent books to North America, and Japan subsidiaries book to Japan (out of scope). The stage-B model needs a founder-origin rule. Otherwise the fastest-growing Korean inference buyers (Wrtn OOC, Zeta) will leak out of KR.

## i. Google's current position

- **Seoul region and residency (FACT, H):** Google launched Gemini in-country processing in Jul 2025 [16]. As of 2026-12-04, Google's residency table lists **only Gemini 2.5 Flash (128k)** as supported for ML processing in Seoul. No Gemini 3.x or later model is listed, while Gemini 3.5 Flash is supported in Japan, Singapore, India and Australia [15]. This is the biggest gap for regulated startups.
- **Named Korean customers (FACT, H/M):**
  - Startup: Wrtn (Gemini 2.5) [16].
  - Showcase: NC AI, LG U+, Kakao Mobility, Nol Universe [16].
  - Enterprise (2026): KakaoBank, CJ Olive Young, Daewon Pharma, Weverse, Samsung DX, Hankook & Company [25][26][47].
- **TPU (FACT, M):** Google is reported to be exploring priority TPU supply to Korea, including outside GCP [48].
- **Google for Startups Korea:** 2025–26 programme details and startup counts were not found (gap).

---

## Korea questions

**1. Partner choices and room for Google**

| Player | Chosen | Room for Google |
|---|---|---|
| SKT (A.X) | Anthropic equity; AWS Ulsan | Low |
| Upstage (Solar) | Amazon investor (L); NGF | Low–medium (Model Garden listing) |
| LG (K-EXAONE) | LG CNS on Claude; LG CNS a Google partner (L) | Medium (channel) |
| Naver | Own cloud; NVIDIA | Low |
| Kakao | OpenAI (consumer) **and Google** | **High:** infrastructure and on-device under the Feb 2026 partnership |
| Samsung | Gemini Enterprise (DX); Claude (SDS) | High (already in) |
| NC AI, Motif (eliminated) | Unaligned; NC AI is a past Google Cloud showcase | **High:** TPU and Model Garden |
| KT | Microsoft | Low |

**2. Local cloud and CSAP:** All three hyperscalers are capped at CSAP Low [11–13]. Government compute flows to local operators: the computing center and Naver Cloud's 60k GPUs [7][10]. Subsidised B200 leasing at ~13% of market price [8] undercuts paid GPU spend by startups (accelerator component c). The NIS-led replacement for CSAP [14] and the FSC's planned end to network separation [18] are the two openings to watch in 2027.

**3. Korean-language quality:**

| Benchmark | Result | Label |
|---|---|---|
| KMMLU-Pro (LG/OneLineAI, Jul 2025) [43] | o1 78.1; Claude 3.7 Sonnet (thinking) 77.7; o3 73.6; EXAONE 4.0 32B (thinking) 67.7 | FACT H. Gemini not tested |
| K-EXAONE 2.0 tech report (Aug 2026) [44] | KMMLU-Pro: K-EXAONE 2.0 69.1 vs DeepSeek V4 Pro 80.5, Qwen3.5 77.4 | FACT H (vendor report) |
| BenchLM KMMLU-Pro (self-reported, Dec 2026) [45] | A.X K2 80.5; Solar Pro 4 79.2; Solar Open 2 78.4 | FACT M (self-reported) |

- No 2025–26 Gemini KMMLU, HAE-RAE, KoBEST or Horangi score was found (gap).
- **HYPOTHESIS (M):** Local models no longer hold a decisive Korean-language edge. Even LG's own report shows Chinese open models ahead. Gemini is likely at frontier parity, so Google's sales case should rest on price, residency and multimodality rather than Korean fluency.

**4. Subsegment inference spend:**
- Consumer AI apps are highest: Wrtn spent ~KRW 61B on platform fees in 2025 [28]; Zeta's Japan run-rate is ≈KRW 27B a year [30].
- AI SaaS is medium.
- AI chip companies are suppliers. They took the largest share of 2026 funding (SPRi [3]) but spend little on inference, and they compete with GPUs and TPUs in Korean data centres (Rebellions serving A.X K1; KT Cloud ATOM [34]).

**5. US and Japan expansion:**
- The highest-growth inference buyers' revenue is moving offshore: Wrtn's overseas revenue now exceeds domestic, and Zeta has more users in Japan than in Korea [29][30].
- The model should tag accounts by founder origin and split JP billing out.

**6. CVCs and FoFs:**
- Amazon's equity in Twelve Labs came with an explicit preferred-cloud and Trainium commitment [31]. Amazon is also a reported Upstage investor (L).
- SKT's Anthropic stake [20] and VC-hosted Anthropic events (Bass, Korea Investment Partners [19]) steer founders toward Claude.
- NGF direct investments favour domestic chips and models [9].
- **HYPOTHESIS:** Google has no equivalent VC/CVC co-programme in Korea. This is the most actionable gap.

**7. Willingness to pay:**
- Consumer:
  - Korea is No. 2 in ChatGPT paid subscribers (2025) [27].
  - 13M ChatGPT-for-Kakao sign-ups [23].
  - Wrtn went from a free chatbot to monetised character content (15× revenue growth) [28].
- B2B: only 19% of Korean firms run advanced AI use cases vs 38% in Taiwan (IDC, 2025) [16].
- `wtp_index_vs_us` ESTIMATE ≈0.55 (0.40–0.75; L): GDP-per-capita ratio of ≈0.42 (ASSUMPTION), uplifted for high consumer paid adoption and discounted for slower B2B adoption.

---

## Sources

1. The VC via Asia Business Daily, "Average Investment in Korean Startups Surges…", https://view.asiae.co.kr/en/article/2026010209360325566 (2026-01-02)
2. Seoul Economic Daily, "Korea Startup Funding Skews to Mega Deals and AI", https://en.sedaily.com/finance/2026/07/03/korea-startup-funding-skews-to-mega-deals-and-ai (2026-07-03)
3. Korea Times, "Korea's AI startup funding boom benefits select few", https://www.koreatimes.co.kr/business/companies/20261118/koreas-ai-startup-funding-boom-benefits-select-few (2026-11-18)
4. Seoul Economic Daily, "Korea Attracts Just $1.57 Billion in AI Venture Funding", https://en.sedaily.com/finance/2025/12/17/korea-attracts-just-157-billion-in-ai-venture-funding-173rd (2025-12-17)
5. Newsis, Sovereign AI first evaluation (Naver Cloud and NC AI eliminated), https://www.newsis.com/view/NISX20260115_0003478743 (2026-01-15)
6. YTN, Sovereign AI second evaluation (Motif eliminated), https://www.ytn.co.kr/_ln/0105_202608181113010376 (2026-08-18)
7. Korea Times, "Gov't says Nvidia's Korea pledges remain intact…", https://www.koreatimes.co.kr/business/tech-science/20261115/govt-says-nvidias-korea-pledges-remain-intact-despite-jensen-huangs-exit (2026-11-15)
8. Digital Daily, Government GPU support programme for startups, https://www.ddaily.co.kr/page/view/2026031717505948541 (2026-03-18)
9. Digital Daily, "AI computing center KRW 2T, AI startups KRW 1T", https://www.ddaily.co.kr/page/view/2026050823382643627 (2026-05-10)
10. MTN, Samsung SDS consortium confirmed for National AI Computing Center, https://news.mtn.co.kr/news-detail/2026051116505976891 (2026-05-11)
11. Google Cloud, CSAP "Low Level" for Group C, https://cloud.google.com/security/compliance/csap (accessed 2026-12-04)
12. AWS, CSAP compliance page, https://aws.amazon.com/compliance/csap/ (accessed 2026-12-04)
13. Microsoft Learn, Korea CSAP offering (certified 2024-11-20), https://learn.microsoft.com/en-us/azure/compliance/offerings/offering-korea-csap (accessed 2026-12-04; event stale)
14. Yulchon LLC, "Unification of Public Cloud Security Policy in Korea", https://yulchonllc.com/legal/2026/202604/TECC/legalupdate-eng-260430/PDF/260430_YC_LU_TECC_Eng.pdf (2026-04-30)
15. Google Cloud docs, Generative AI data residency, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency (last updated 2026-12-04)
16. eToday, Google Cloud Day Seoul (Gemini in Seoul region; Wrtn adopts Gemini 2.5), https://www.etoday.co.kr/news/view/2485780 (2025-07-08)
17. Cooley, "South Korea's AI Basic Act: overview and key takeaways", https://www.cooley.com/news/insight/2026/2026-01-27-south-koreas-ai-basic-act-overview-and-key-takeaways (2026-01-27)
18. Digital Daily, FSC plans full removal of network separation, https://www.ddaily.co.kr/page/view/2026071517443276094 (2026-07-15)
19. Anthropic, Seoul office and partnerships, https://www.anthropic.com/news/seoul-office-partnerships-korean-ai-ecosystem (2026-06-17)
20. UPI, Anthropic IPO and SK Telecom, https://www.upi.com/Top_News/World-News/2026/10/02/sk-telecom-anthropic-ipo/6271790978006/ (2026-10-02)
21. Seoul Economic Daily, SKT joins Project Glasswing, https://en.sedaily.com/news/2026/06/04/sk-telecom-officially-joins-anthropics-project-glasswing (2026-06-04)
22. SK Group, SK and AWS AI data centre in Ulsan, https://eng.sk.com/news/sk-group-and-aws-team-up-to-build-cloud-computing-infrastructure-to-support-ai-innovation (2025-06-22)
23. Money Today, Kakao Q2 call: ChatGPT for Kakao at 13M sign-ups, https://www.mt.co.kr/tech/2026/08/06/2026080609391789556 (2026-08-06)
24. iNews24, Kakao–Google strategic partnership; 8M ChatGPT users, https://www.inews24.com/view/1938954 (2026-02-12)
25. Korea JoongAng Daily, Google full-stack AI and Korean partners, https://www.koreajoongangdaily.com/business/google-touts-fullstack-ai-as-it-deepens-partnerships-with-korean-businesses/12773051 (2026-07-14)
26. Seoul Economic Daily, Google targets Korea enterprise AI, https://en.sedaily.com/technology/2026/07/15/google-targets-korea-enterprise-ai-market-with-full-stack (2026-07-15)
27. Daum/Korea JoongAng Daily, "Seoul becomes OpenAI's latest hub…" (Korea No. 2 in paid subscribers), https://v.daum.net/v/20250526140923787 (2025-05-26; **stale**)
28. Hankyung, Wrtn revenue KRW 3.1B to 47.1B, https://www.hankyung.com/article/202604149833i (2026-04-14)
29. MTN, Wrtn KRW 100B Series C, https://news.mtn.co.kr/news-detail/2026082606521087869 (2026-08-26)
30. Unicorn Factory, Zeta Japan revenue, https://www.unicornfactory.co.kr/article/2026011312565534662 (2026-01-13)
31. SiliconANGLE, TwelveLabs raises $100M, https://siliconangle.com/2026/07/01/twelvelabs-raises-100m-bring-superintelligence-ai-video-models/ (2026-07-01)
32. Startup Recipe, "Upstage Becomes Korea's First Generative AI Unicorn", https://en.startuprecipe.co.kr/archives/26280 (2026-04-15)
33. Herald Business, Upstage eyes $3.3B valuation and year-end IPO, https://mbiz.heraldcorp.com/article/10781271 (2026-06-15)
34. Korea Times, Korean NPU makers build track records, https://www.koreatimes.co.kr/path/A2026080514370001285 (2026-08-05)
35. SiliconANGLE, Rebellions lands $400M, https://siliconangle.com/2026/03/30/rebellions-inc-lands-400m-funding-lead-south-korean-revolt-nvidia-chips/ (2026-03-30)
36. Bloomberg Government, FuriosaAI valuation $2.9B, https://news.bgov.com/private-equity/furiosaai-quadruples-valuation-to-2-9-billion-in-nvidia-chase (2026-10; not fetched)
37. Asia Business Daily, "Korean VCs focus on 'born global' startups" (Startup Alliance data), https://view.asiae.co.kr/en/article/2026073115315599309 (2026-08-02)
38. Wowtale, Kakao Ventures 2025: 27 deals, KRW 20.7B, https://wowtale.net/2026/01/20/253534/ (2026-01-20)
39. Wowtale, SBVA 2025: KRW 126.7B in 17 companies, https://wowtale.net/2026/01/22/253668/ (2026-01-22)
40. Wowtale, Bass Ventures 2025: 31 startups, KRW 28.1B, https://wowtale.net/2026/02/13/254587/ (2026-02-13)
41. Unicorn Factory, NGF KRW 10T to AI and semis in 2026, https://www.unicornfactory.co.kr/article/2026031715012868605 (2026-03-17)
42. Digital Daily, AWS/IDC Korean financial-sector cloud survey, https://www.ddaily.co.kr/page/view/2025071612150178701 (2025-07-16)
43. Hong et al. (LG AI Research), "From KMMLU-Redux to KMMLU-Pro", https://arxiv.org/html/2507.08924v2 (2025-07-18)
44. LG AI Research, K-EXAONE 2.0 Technical Report, https://www.alphaxiv.org/abs/2608.04505 (2026-08-05)
45. BenchLM, KMMLU-Pro leaderboard (self-reported rows), https://benchlm.ai/benchmarks/kmmluPro (verified 2026-12-04)
46. Lawtimes, PIPA amendment creating an AI-development special provision, https://www.lawtimes.co.kr/news/articleView.html?idxno=226510 (2026-09-17); ZDNet Korea, PIPC 3rd Basic Plan, https://zdnet.co.kr/view/?no=20260703093935 (2026-07-03)
47. Digital Daily, Hankook & Company adopts Gemini Enterprise, https://www.ddaily.co.kr/page/view/2026042410274031642 (2026-04-24)
48. Seoul Economic Daily (Korean edition), Google explores priority TPU supply to Korea, https://www.sedaily.com/article/20094163 (2026-09-22)
49. OECD, "Venture capital investments in AI through 2025", https://www.oecd.org/en/publications/venture-capital-investments-in-artificial-intelligence-through-2025_a13752f5-en/full-report.html (2026-02)
50. Korea Times, Anthropic opens Seoul office, https://www.koreatimes.co.kr/business/tech-science/20260618/anthropic-opens-seoul-office-to-expand-ties-with-korean-ai-ecosystem (2026-06-18)
51. Digital Daily, PIPC AI special provisions, https://www.ddaily.co.kr/page/view/2026030416215088191 (2026-03-04)
52. Daum/News, "NGF AI investment passes KRW 2T", https://v.daum.net/v/20260512143138476 (2026-05-12)
