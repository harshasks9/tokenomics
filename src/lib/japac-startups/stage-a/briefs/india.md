# India — Stage A market brief

As of 2026-12-04 · Independent analysis from public sources · Not Google data · Labels: FACT / ESTIMATE / HYPOTHESIS / ASSUMPTION / RECOMMENDATION, confidence H/M/L

Scope: India-founded AI startups, including those billing through US entities. JAPAC = Japan and Asia-Pacific; Japan is out of scope. ARR = annual recurring revenue. FY = fiscal year; H1/H2 = half-years; 9M = January–September. ₹1 crore = ₹10 million; ₹88 = US$1 [ASSUMPTION·L]. "(gap)" marks missing data, not a claim.

## Bottom line

- **India's model number is mostly today's book, grown from a placeholder.** Run rate at FY2029 exit: $96M / $219M / $504M (conservative / base / aggressive), counted by billing country [1] [ESTIMATE·L]. About 91% of the base is the existing book, grown from a placeholder $56M, not Google data [2][1] [ASSUMPTION·L].
- **Capital is concentrated.** India AI startups raised $1.6B in 9M 2026 across 87 rounds; the top 10 took 90% [3] [FACT·H]. The largest, Neysa's $600M, funds a GPU (graphics processing unit) cloud that rivals Google for accelerator spend [3] [FACT·H].
- **Most Indian-founded AI value bills from the US.** 58% of top Indian-founded AI startups have a US legal entity [4] [ESTIMATE·M]. Emergent, the largest known spender, was "built entirely with Claude" [5] [FACT·H] and probably bills from the US [ESTIMATE·M].
- **Google has a residency gap.** Only three Flash-class Gemini models process data in India; OpenAI now offers GPT-6 Luna there [6][7] [FACT·H].
- [RECOMMENDATION] Cover the top ~30 accounts and US-entity founders by name, run the tail self-serve, and make India residency for a frontier Gemini tier the first product request.

## a. AI startup formation and funding

Tracxn's totals include GPU clouds such as Neysa and Yotta [3] [FACT·H]; Inc42's include US-domiciled Emergent [8] [ESTIMATE·M]. Tracxn also backfills: in Dec 2025 it put all of 2025 at $643M [9], then later put 9M 2025 alone at $822M [3] [FACT·M]. Do not mix the series.

| Period | Inc42 $M (deals) | Tracxn $M (rounds) | Label |
|---|---|---|---|
| Q4-2024 | n/a | n/a | gap |
| H1-2025 | 162 (30) [10] | AI-native 339 [11] | FACT·H / FACT·M, not opened |
| Q3-2025 | ~120 (26) | — | ESTIMATE·M; method: 438 ÷ 3.65 (Q3-2026 rose 265%) [8] |
| Q4-2025 | ~380 | — | ESTIMATE·L; method: H2 "over $500M" [10] minus Q3 |
| FY2025 | ~660 | 643 (~100) [9]; later 9M-2025: 822 (149) [3] | ESTIMATE·M / FACT·M |
| H1-2026 | 676 (57) [10] | AI-native 981 [11] | FACT·H / FACT·M, not opened |
| Q3-2026 | 438 (35) [8] | ~620; method: 1,600 − 981 | FACT·H / ESTIMATE·L |
| 9M-2026 | 1,100+ [8] | 1,600 (87) [3] | FACT·H |

- **8-quarter total (Q4-2024 to Q3-2026):** about $1.8–2.6B across 200–320 rounds [ESTIMATE·L]. Method: sum of each series.
- **Fewer new companies.** First-time-funded AI companies fell from 60 to 24 year on year in 9M 2026 [3] [FACT·H]. Peak XV says the Series A bar "has gone up pretty significantly" [12] [FACT·H].
- **The trend depends on the tracker.** Inc42 deals rose (57 vs 30 in H1); Tracxn rounds fell (87 vs 149 in 9M) [10][3] [FACT·H].
- **Context.** 1,700+ AI-native companies have raised about $5.5B in total [13] [FACT·M]; AI is ~15.5% of 9M-2026 tech funding [14][3] [ESTIMATE·M].

## b. Top AI startups (leads)

These names are leads to qualify, not facts about spend or vendor choice. A cloud or model appears only where a source documents it. Cells are [FACT·H] unless marked; "why it matters" is [HYPOTHESIS·M]. TPU = tensor processing unit; API = application programming interface; GKE = Google Kubernetes Engine.

| Company | What it does | Stage / scale signal | Documented cloud / models | Billing entity | Why it matters |
|---|---|---|---|---|---|
| Emergent | Coding agent | Series C; $120M ARR, India 8–9% (Jul 2026) [15] | Claude [5]; Google showcase, Gemini use not detailed [16] | US [ESTIMATE·M], from Y Combinator listing [4] | Largest known spender, ~$40–60M a year [ESTIMATE·L] |
| Rocket.new | Coding agent | Seed; $4.5M ARR (Sep 2025) [17] | Claude [5] | Rocket USA Inc [4] | Second coding-agent lead |
| Sarvam AI | Sovereign models | Series B (2026); ~10M API calls a day [18] | Own models on IndiaAI compute [19] | Indian company [4] | Partner or Indic rival |
| Gnani.ai | Voice AI | Series B; 30M+ calls a day [20] | Own model; IndiaAI ₹177 crore [21] | India [ASSUMPTION·M] | Largest voice volume |
| Zenteiq | Small and edge models | IndiaAI awardee [22] | Google TPUs and GKE [23]; 2,080 TPUs via IndiaAI [21] | Indian company [4] | Proves the TPU subsidy route |
| VideoSDK | Voice and video agent platform | Infra cost −40% on Google Cloud [23] | Gemini Live API [23] | Indian company [4] | Existing customer; grows with its users |
| SpotDraft | Legal AI | Cost −80% (Google's figure) [23] | Gemini, on-device in Chrome [23] | Indian company [4] | On-device use earns no cloud revenue [2] [ASSUMPTION·M] |
| Uniphore; Observe.AI; Gupshup; Yellow.ai | Contact-centre AI | Revenue not verified | None documented | US entities [4] | Likely large inference users; unverified |
| Composio; Lyzr; Smallest AI | Agent tools; voice | Composio $25M Series A [24]; Lyzr ~90% US clients [25] | Smallest: AWS credits [26] | US entities [4] | US-corridor pattern |
| Neysa; Yotta | GPU clouds | $600M; $150M (2026) [3] | Own clouds; IndiaAI-empanelled [27] | Indian companies [4] | Accelerator rivals |

Emergent method: 45–50% cost of revenue (from Rocket's reported margin; secondary, unverified) times its ARR [15]. Invideo and Pocket FM also use Google [16] [FACT·H].

## c. VC landscape

- **Corridor venture capital (VC) funds back the US-billed app layer.** Together Fund invests only in AI, targets the US–India corridor and backs Emergent, Composio and Rocket [28] [FACT·M]. So do Lightspeed, Accel and Y Combinator [15][24][17] [FACT·H]. Y Combinator's US-incorporation norm likely moves billing to the US [HYPOTHESIS·M].
- **Sovereign models draw global and corporate money.** Peak XV, Khosla, Bessemer and HCLTech ($150M) backed Sarvam [18] [FACT·H]. Z47 backs Neysa and Krutrim, both compute rivals [29] [FACT·M].
- **Seed books.** Peak XV's latest Surge cohort put >$50M into 18 companies [12] [FACT·H].
- **Cloud ties are thin.** The only documented fund–hyperscaler tie is Antler India in Google's Immersion Program [16] [FACT·H]. The research found no fund-wide credit deals with AWS, Azure, OpenAI or Anthropic [FACT·L].
- **Government.** The ₹10,000 crore Startup India Fund of Funds 2.0 has no AI earmark [30][31] [FACT·H].
- [RECOMMENDATION] Offer portfolio-wide programmes to corridor funds and seed books while no rival has a documented tie.

## d. Government and sovereign AI

- **Scale and price.** IndiaAI has 38,000+ GPUs onboarded and 20,000 more announced [32] [FACT·H]. An H100 cost ₹153 (~$1.74) per GPU-hour before subsidy in Mar 2026, and small requests are approved automatically [33] [FACT·H]. A 40% subsidy, from an unverified 2025 draft, would bring that to ~$1.04 [ESTIMATE·M].
- **Allocation.** Foundation-model builders take 83% of the ₹1,275 crore committed; Sarvam's whole ₹246.72 crore bill is covered [21] [FACT·H]. Other startups get about 4% [ESTIMATE·M].
- **Google's position.** Google Cloud is not one of the 13 empanelled providers [27] [FACT·H]. But Ishan Infotech, an empanelled provider, offers Google TPUs; Zenteiq was approved for 2,080 of them (₹162.86 crore) [21] [FACT·H]. Google is spending ~$15B over 2026–30 on a gigawatt-scale AI hub in Visakhapatnam [34][35] [FACT·H]. OpenAI is the first customer of a Tata data-centre build of 100 MW, scalable to 1 GW [36] [FACT·H].
- **Read-across.** The subsidy competes on training compute but creates builders who later need inference [HYPOTHESIS·M]. The Visakhapatnam hub helps startups only if frontier models gain India residency [HYPOTHESIS·M].
- [RECOMMENDATION] Extend the TPU route to other awardees within the scheme's rules, and court awardees as partners for Model Garden, Google's catalogue of third-party models.

## e. Regulation and data residency

Rows are [FACT·H] unless marked.

| Rule | Status | Implication |
|---|---|---|
| DPDP (Digital Personal Data Protection) Act and Rules | Notified Nov 2025; core duties from ~13 May 2027 [37][38] | Consent, notice and breach duties |
| RBI (Reserve Bank of India) payment data | Stored only in India; copies processed abroad deleted within 24 hours [39] (2018, **stale**, in force) | Pulls inference into India |
| RBI FREE-AI (Framework for Responsible and Ethical Enablement of AI) | Aug 2025: 26 recommendations [40] | Audit checks on banks' AI vendors |
| SEBI (Securities and Exchange Board of India) | Final AI rules pending, per a headline [41][42] [FACT·L] | Uncertainty for broking AI |
| IT Rules on synthetic content | In force Feb 2026; AI audio and video must be labelled [43] | Cost for media generators |
| MeitY (IT ministry) guidelines | Nov 2025; no AI law [44] | Low regulatory drag |

**Gemini residency.** Vertex AI processes data inside India for 4 of 36 listed models: Gemini 3.5 Flash, 3.5 Flash-Lite, 2.5 Flash and an embedding model [6] [FACT·H]. Gemini 4, Chirp 3 speech and Claude have no India residency [6] [FACT·H]. The Mumbai region serves no partner models, and the Delhi region is not listed for generative AI [45] [FACT·H]. OpenAI processes GPT-6 Luna in India for zero-data-retention customers [7] [FACT·H]. Regulated buyers will favour in-India models, where Google offers only Flash-class Gemini [ESTIMATE·M].

[RECOMMENDATION] Ask for India residency for a frontier Gemini tier, Chirp speech and the main partner models.

## f. Competitive dynamics

- **Anthropic.** India is Claude.ai's second-largest market; Anthropic's India run-rate doubled from Oct 2025 to Feb 2026 [5] [FACT·H]. It names Emergent, Rocket, Razorpay and CRED as users and admits an Indic-language gap [5] [FACT·H]. TechCrunch reports it cut off its newest models for foreign nationals under a US order in Jun 2026 [18] [FACT·M]. That could push Indian builders toward Gemini or open models [HYPOTHESIS·L].
- **OpenAI.** ChatGPT has 100M+ weekly users in India, and OpenAI offers in-India API inference [36][7] [FACT·H]. Its named Indian partners are digital natives such as PhonePe and Cars24, not AI startups [36] [ESTIMATE·M].
- **AWS and Azure.** AWS gave up to $1M in credits each to Hyperbots, Smallest AI and Stimuler in 2025 [26] [FACT·H]. The research found no Azure startup evidence (gap).
- **Indian GPU clouds.** IndiaAI-empanelled Neysa and Yotta raised $600M and $150M in 2026 [3][27] [FACT·H].
- **Open weights.** Indic-tuned Sarvam-M 24B beat Gemma 2 27B, Qwen and Llama on Indian cultural and safety tests [46] [FACT·M].
- **Signals.** Documented model choices: Gemini or Gemma 7, Claude 6, own models 6, mostly from vendor case studies that favour Google in this sample [16][23][5][21] [ESTIMATE·L]. Weighted by spend, Claude probably leads through coding agents [HYPOTHESIS·L].
- **Why startups choose.** Coding agents follow the best coding model; voice builders follow price and Indic quality; model builders follow the subsidy [HYPOTHESIS·M].

## g. Talent and developers

India added 5.2M+ GitHub developers in 2025, the most of any country, and is projected to have the largest community by 2030, at 57.5M [47] [FACT·H]. Google's AI Startup School has trained 35,000+ founders [16] [FACT·H]. The model assumes 80% of US-billed Indian-founded firms keep their main engineering in India [2] [ESTIMATE·L]. The research found no count of AI engineers (gap).

## h. Cross-border: companies billed outside JAPAC

- **By count.** 11 of 19 top Indian-founded AI companies have a US legal entity (58%): 11 of 14 at the application layer, 0 of 5 in infrastructure and sovereign models [4] [ESTIMATE·M]. Method: legal pages; Emergent inferred from Y Combinator.
- **By value.** Over 70% of known revenue bills from the US [ESTIMATE·L]. Method: Emergent's $120M dominates, and North America and Europe each provide about a third of its revenue [15].
- **No AI reverse flips.** Consumer and fintech firms such as Meesho and Razorpay are moving holding companies to India before listing [48] [FACT·M]; no AI startup was found doing so [FACT·L].
- **Attribution.** By founder origin, India's FY2029 exit rises from $219M to $239M (base) and from $504M to $679M (aggressive) [1] [ESTIMATE·L]. The model reports these dollars as a separate influence line, never added to JAPAC without written agreement from the billing region [2] [FACT·H].
- [RECOMMENDATION] Cover US-entity founders from Bengaluru together with North America teams, and agree shared credit in writing first.

## i. Google's current position

**Strengths** [FACT·H unless marked]: documented users SpotDraft, VideoSDK, Zenteiq, Invideo and Pocket FM [23][16]; an accelerator with ~2,500 applicants for 20 places [49]; Gemini 2.5 led the IndicParam test across 11 low-resource languages, 58% against GPT-5's 45% [50] [FACT·M]; Gemini inside Google Pay [51]; the TPU route into IndiaAI [21].

**Weaknesses** [FACT·H unless marked]: the residency gap, including Chirp speech [6]; no direct IndiaAI empanelment [27]; both coding-agent leads on Claude [5]; evidence of wins comes mostly from Google's own case studies [ESTIMATE·M]; no Play or Google Pay programme found that routes startup demand to Vertex AI (gap).

## India questions

**1. Can a low-touch, high-volume motion pay?** Only if fully self-serve [ESTIMATE·L]. Seed companies spend ~$0.05–0.2M a year on AI, Series A companies $0.4–1.1M [ESTIMATE·L]; method: average rounds of $1.4M and $8.4M [52] times an assumed 10–25% of burn. About 1,500 tail startups at ~$50k each make ~$75M a year; each top-30 account could spend $1–50M [ESTIMATE·L].

**2. Is IndiaAI compute a rival or a partner?** Both: it undercuts on training GPUs, yet carries Google TPUs (section d) [33][21] [FACT·H]. The application tail gets only ~4% of the subsidy [ESTIMATE·M].

**3. How big is voice demand, and how good is Gemini in Indic languages?** Demand is voice-led: Gnani handles 30M+ calls a day, Sarvam 2M interactions [20][18] [FACT·M]. Gemini 2.5 led IndicParam [50] [FACT·M]; Sarvam's ~90% Indic win rate is self-run [19] [FACT·M]. No independent 2026 frontier test exists (gap).

**4. What do DPDP, RBI and SEBI mean for fintech AI?** Fintech buyers will favour models that run in India (section e) [ESTIMATE·M]. OpenAI already offers GPT-6 Luna there; Google offers Flash-class Gemini only [7][6] [FACT·H].

**5. How much value bills from the US?** 58% of top companies [ESTIMATE·M] and over 70% of known revenue [ESTIMATE·L] (section h). A target counted on Indian billing entities misses most of it [ESTIMATE·M].

**6. Can Android, Play and Google Pay drive distribution?** The assets exist: Gemini in Google Pay and a 20-app Play Accelerator [51][53] [FACT·H]. Nothing yet routes them to Vertex AI (gap). Bundling Play places with Gemini API credits and UPI (India's instant-payment system) billing is untested [HYPOTHESIS·L].

**7. How price-sensitive is India?** ChatGPT Go was free for a year, then ₹399 a month [54] [FACT·H]. Consumer willingness to pay is ~0.2× the US (range 0.1–0.35) [ESTIMATE·M]; method: ₹399 (~$4.5) against $20. API buyers pay US-dollar list prices, so Google Cloud's payers are exporters and model builders, not consumers [ESTIMATE·M].

## What the model assumes for India

All rows come from [2]. The model labels the book share INPUT: a placeholder for a Google-internal figure.

| Parameter | Cons / base / aggr | Label | Conf. | Source / method |
|---|---|---|---|---|
| Share of current $200M book | 28% | ASSUMPTION (INPUT placeholder) | L | Not Google data |
| Spend level vs US, same stage | 0.35 / 0.45 / 0.55× | ESTIMATE | L | Seed and A rounds ~0.4–0.5× US |
| Local-language share of traffic | 25% | ASSUMPTION | L | Business traffic mostly English |
| Token premium vs English | 1.38× | FACT | M | FLORES-200 test set |
| Eligibility for Google AI | 95% | ASSUMPTION | L | Residency gap; RBI rule |
| Win-rate modifier | 0.9 / 1.0 / 1.1× | ESTIMATE | L | Gemini leads Indic tests; Claude, app builders |
| Coverage modifier | 1.0× | ASSUMPTION | L | In-country team |
| Pre-seed–Series A: 24-month stock; new a year | 190 / 340 / 480; 95 / 170 / 240 | ESTIMATE | L | 192 × 1.0 / 1.8 / 2.5; new = half the stock |
| Series B–D: 24-month stock; new a year | 25 / 45 / 65; 12 / 22 / 32 | ESTIMATE | L | 21 Series B+ plus older AI-first firms |
| Growth in startup formation | 0 / 10 / 20% a year | ESTIMATE | L | Trackers disagree |
| Spend billed outside JAPAC | 55% | ESTIMATE | M | 58% have US entities |
| Of that, engineering in India | 80% | ESTIMATE | L | Engineering stays in India |
| China-policy shares | 0 | ASSUMPTION | H | Not a Greater China region |

The startup counts were scaled from a narrow AI-native definition (about 192 companies funded at pre-seed to Series A in 24 months, per Tracxn and Inc42) to the broader "AI in product" definition used for Korea and Australia [2] [ASSUMPTION·L].

India run rate at FY2029 exit, US$M [1] [ESTIMATE·L]:

| Attribution | Cons | Base | Aggr |
|---|---|---|---|
| Billing country (default) | 95.6 | 219.0 | 503.6 |
| Founder origin (R3) | 97.7 | 238.5 | 679.0 |

What drives it [ESTIMATE·L; method: India lines of the same model run]. In the base case, $199M of the $219M is the existing book, grown at model-wide rates from the $56M placeholder. New logos add about $20M: scaleups $9.5M, emerging startups $4.1M and workloads won from competitors $3.4M. Only the 45% of founder-counted startups that bill in India count here; the rest sit in the founder-origin line. Named India-billed leads (Sarvam, Gnani, Qure.ai, SpotDraft) add $3.4M; US-billed names count zero, including Emergent ($3.6M expected Google run rate) [2][1]. Founder origin adds $20M (base) to $175M (aggressive), mostly an allowance for unnamed US-billed Indian-founded companies.

## Thin data and gaps

- The 28% book share is a placeholder. Replace it before quoting any India number.
- Funding trackers conflict and backfill. Neither gives Q1 or Q2 splits; Tracxn's half-year figures come from an unopened secondary article.
- Counts of startups by ARR band are order-of-magnitude estimates; no census exists.
- Cloud and model signals lean on Google's case studies; no Azure or OpenAI startup cases were collected. No independent frontier Indic benchmark exists.
- Unverified: contact-centre revenue, Emergent's and Gnani's legal entities, SEBI's status (one headline), the 40% subsidy and the ₹88/$ rate.
- The IndiaAI pool held 1,050 TPUs in Dec 2025, fewer than the 2,080 approved for Zenteiq in Feb 2026 [21] [FACT·H]; the research does not explain this.

## Sources

Sources dated before 2025-06-04 are marked **stale**. Undated pages show the access date.

1. This analysis, "Stage A model outputs, summary.json (variants default and R3, India)", 2026-12-04. src/lib/japac-startups/model/summary.json (this repository)
2. This analysis, "Stage A model assumptions, params.json (India region parameters, named watchlist, crediting rule)", 2026-12-04. src/lib/japac-startups/model/params.json (this repository)
3. People Matters / PTI, "India AI funding nearly doubles to USD 1.6 billion in Jan-Sept 2026: Tracxn", 2026-11-24. https://www.peoplematters.in/news/ai-and-emerging-tech/india-ai-funding-nearly-doubles-to-usd-16-billion-in-jan-sept-2026-tracxn-53503
4. Company websites; Y Combinator, "Company legal and privacy pages and the YC company page (per-company URLs in india.json)", accessed 2026-12-04; e.g. Uniphore updated 2026-08-25, Observe.AI 2026-10-19. https://www.rocket.new/privacy · https://www.uniphore.com/privacy-policy/ · https://www.observe.ai/privacy-policy · https://www.pipeshift.com/privacy-policy · https://www.spotdraft.com/privacy-policy · https://www.ycombinator.com/companies/emergent
5. Anthropic, "Anthropic opens Bengaluru office and announces new partnerships across India", 2026-02-16. https://www.anthropic.com/news/bengaluru-office-partnerships-across-india
6. Google Cloud documentation, "Vertex AI generative AI: data residency", 2026-12-04 (page updated). https://cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
7. Inc42, "OpenAI Brings API Inference Residency To India", 2026-11-12. https://inc42.com/?p=580012
8. Inc42, "Indian AI Startup Funding Surges 265% YoY In Q3, Will Momentum Continue?", 2026-10-09. https://inc42.com/features/indian-ai-startup-funding-surges-265-yoy-in-q3-will-momentum-continue/
9. TechCrunch, "India startup funding hits $11B in 2025 as investors grow more selective", 2025-12-27. https://techcrunch.com/2025/12/27/india-startup-funding-hits-11b-in-2025-as-investors-grow-more-selective
10. Inc42, "Indian AI Startup Funding Soars Over 4X YoY In H1 2026", 2026-07-03. https://inc42.com/features/indian-ai-startup-funding-soars-over-4x-yoy-in-h1-2026-but-is-it-enough-to-compete-globally/
11. AIM, citing Tracxn (as recorded in the research file), "H1-2025 and H1-2026 India AI-native funding figures", not recorded. URL not recorded in the research file — secondary; article not opened by the research agent; thin
12. TechCrunch, "Peak XV ups Surge seed investment ceiling to $5M, unveils 18-startup cohort", 2026-09-28. https://techcrunch.com/2026/09/28/peak-xv-goes-bigger-at-seed-with-new-surge-cohort-as-series-a-bar-rises/
13. Entrepreneur India, "Sovereign AI Push Gains Pace as India's AI-Native Startup Funding Reaches USD 5.5 Bn (Tracxn)", 2026-02-25. https://india.entrepreneur.com/news-and-trends/sovereign-ai-push-gains-pace-with-usd-55-bn-invested-in/502972
14. Outlook Business, "India Tech Funding Rises 7% To $10.3 Billion In Jan-Sep 2026 (Tracxn)", 2026-09-24. https://www.outlookbusiness.com/news/india-tech-funding-rises-7-to-103-billion-in-jan-sep-2026
15. TechCrunch, "Indian AI coding startup Emergent becomes a unicorn just over a year after launch", 2026-07-15. https://techcrunch.com/2026/07/15/indian-ai-coding-startup-emergent-becomes-a-unicorn-just-over-a-year-after-launch/
16. Google (blog), "A Full-Stack Engine for India's Startups", 2026-07-14. https://blog.google/intl/en-in/company-news/a-full-stack-engine-for-indias-startups/
17. TechCrunch, "Rocket.new, one of India's first vibe-coding startups, snags $15M from Accel, Salesforce Ventures", 2025-09-22. https://techcrunch.com/2025/09/22/rocket-new-one-of-indias-first-vibe-coding-startups-snags-15m-from-accel-salesforce-ventures/
18. TechCrunch, "Sarvam becomes India's newest AI unicorn with $234 million funding round led by HCLTech", 2026-06-15. https://techcrunch.com/2026/06/15/sarvam-becomes-indias-newest-ai-unicorn-with-234-million-funding-round-led-by-hcltech/
19. Sarvam AI (blog), "Sarvam 30B and Sarvam 105B", 2026-03-06. https://www.sarvam.ai/blogs/sarvam-30b-105b
20. Business Today, "Gnani.ai raises $10 million in funding from Aavishkaar Capital", 2026-03-31. https://www.businesstoday.in/technology/story/gnaniai-raises-10-million-in-funding-from-aavishkaar-capital-to-scale-global-voice-ai-push-523218-2026-03-31
21. ThePrint, "IndiaAI Mission: 9 model builders get Rs 1,058 cr of govt's compute subsidy, researchers only Rs 10 cr", 2026-10-20. https://theprint.in/tech/indiaai-mission-9-model-builders-get-rs-1058-cr-of-govts-compute-subsidy-researchers-only-rs-10-cr/3076401/
22. Inc42, "IndiaAI Mission: Fractal, Tech Mahindra Among 8 New Players Picked To Build LLMs", 2025-09-18. https://inc42.com/buzz/indiaai-mission-fractal-tech-mahindra-among-8-new-players-picked-to-build-llms
23. Google (blog), "Momentum: Deepening Google's commitment to India's startups", 2026-11-23. https://blog.google/intl/en-in/company-news/momentum-deepening-googles-commitment-to-indias-startups/
24. Entrepreneur India, "Composio Raises USD 25 Mn from Lightspeed", 2025-07-23. https://india.entrepreneur.com/?p=83788
25. Inc42, "Lyzr Secures $8 Mn To Help Enterprises Build Custom AI Agents", 2025-10-29. https://inc42.com/buzz/lyzr-secures-8-mn-to-help-enterprises-build-custom-ai-agents/
26. Amazon (press release), "AWS selects 40 promising AI startups for the 2025 Generative AI Accelerator", 2025-10-07. https://press.aboutamazon.com/aws/2025/10/aws-selects-40-promising-ai-startups-from-around-the-world-for-the-2025-generative-ai-accelerator
27. IndiaAI / MeitY, "IndiaAI Compute Portal (home, empanelled providers, FAQ)", 2026-11-14 (last updated). https://compute.indiaai.gov.in/
28. Together Fund, "Together Fund website (portfolio and thesis)", undated; accessed 2026-12-04. https://www.together.fund/
29. Z47, "Z47 portfolio", undated; accessed 2026-12-04. https://z47.com/portfolio
30. Inc42, "Centre Approves Startup India FoF 2.0 With An Outlay Of Rs 10,000 Cr", 2026-02-13. https://inc42.com/buzz/centre-approves-startup-india-fof-2-0-with-an-outlay-of-%e2%82%b910000-cr/
31. News On Air, "DPIIT issues operational guidelines for Rs 10,000 crore Startup India Fund of Funds 2.0", 2026-04-25. https://newsonair.gov.in/dpiit-issues-operational-guidelines-for-rs-10000-crore-startup-india-fund-of-funds-2-0/
32. PIB, Government of India, "India's AI Moment: 20,000 additional GPUs power India's next phase of AI leadership", 2026-02-17. https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc2026217795001.pdf
33. IndiaAI / MeitY, "Ready Reckoner for Compute Users (on-demand prices as of 13 Mar 2026)", 2026-03-13. https://compute.indiaai.gov.in/files/Ready-Reckoner.pdf
34. Google (blog), "Our first AI hub in India, powered by a $15 billion investment", 2025-10-14. https://blog.google/intl/en-in/company-news/our-first-ai-hub-in-india-powered-by-a-15-billion-investment/
35. Google (blog), "Google AI Hub - Scaling India's AI Infrastructure and Community Impact", 2026-04-28. https://blog.google/intl/en-in/google-ai-hub-scaling-indias-ai-infrastructure-and-community-impact/
36. OpenAI, "Introducing OpenAI for India", 2026-02-18. https://openai.com/index/openai-for-india/
37. PIB, Government of India, "DPDP Rules 2025 backgrounder", 2025-11-17. https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf
38. SCC Online, "Digital Personal Data Protection Rules 2025: key highlights", 2025-12-26. https://www.scconline.com/blog/post/2025/12/26/digital-personal-data-protection-rules-2025-key-highlights/
39. Reserve Bank of India, "Storage of Payment System Data (circular) and FAQ", 2018-04-06; FAQ undated. https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11244 · https://www.rbi.org.in/Scripts/FAQView.aspx?Id=130 — **stale** (still in force)
40. Reserve Bank of India, "Framework for Responsible and Ethical Enablement of AI (FREE-AI) committee report", 2025-08-13. https://website.rbi.org.in/documents/d/rbi/rbi-free-ai-committee-report_13082025
41. Business Standard, "SEBI proposes AI/ML guidelines for market participants", 2025-06-20. https://www.business-standard.com/markets/news/sebi-proposes-ai-ml-guidelines-for-market-participants-125062001137_1.html
42. YourStory, "Sebi to issue AI usage guidelines for investor protection (headline only)", 2026-11 (day not available). https://yourstory.com/2026/11/sebi-issue-ai-usage-guidelines-investor-protection — page not readable to the research agent; thin
43. Business Today, "Govt tightens rules on AI-generated content, mandates labels and faster takedowns", 2026-02-10. https://www.businesstoday.in/technology/story/govt-tightens-rules-on-ai-generated-content-mandates-labels-and-faster-takedowns-515505-2026-02-10
44. PIB, Government of India, "MeitY unveils India AI Governance Guidelines", 2025-11-05. https://pib.gov.in/PressReleasePage.aspx?PRID=2186639
45. Google Cloud documentation, "Vertex AI generative AI: locations", 2026-12-04 (page updated). https://cloud.google.com/vertex-ai/generative-ai/docs/learn/locations
46. arXiv (2607.25375), "Inspect India Evals", 2026-07-28. https://arxiv.org/abs/2607.25375
47. GitHub, "Octoverse: A new developer joins GitHub every second as AI leads TypeScript to #1", 2025-10-28. https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/
48. India Briefing (Dezan Shira), "Reverse Flipping in India: Why Startups Are Returning Home", 2025-08-28. https://india-briefing.com/news/reverse-flipping-india-2025-startup-guide-39504.html
49. Google (blog), "Announcing the 2026 cohort of Google for Startups Accelerator: India", 2026-07-08. https://blog.google/intl/en-in/announcing-the-2026-cohort-of-google-for-startups-accelerator-india/
50. arXiv (2512.00333, v3), "IndicParam", 2026-09-26. https://arxiv.org/abs/2512.00333
51. Google (blog), "Introducing Ask Google Pay, and expanding everyday credit", 2026-07-29. https://blog.google/intl/en-in/products/explore-communicate/introducing-ask-google-pay-and-expanding-everyday-credit/
52. Entrepreneur India, "One fourth startups in India is now an AI company: Tracxn/RTP Global report", 2026-07-22. https://india.entrepreneur.com/technology/one-fourth-startups-in-india-is-now-an-ai-company-tracxn-report-2026
53. Google (blog), "Announcing the 2026 cohort of Google Play Accelerator India", 2026-08-03. https://blog.google/intl/en-in/announcing-the-2026-cohort-of-google-play-accelerator-india/
54. Business Today, "ChatGPT Go, Gemini Pro, Perplexity Pro: When India's free AI offers end and what they cost after", 2026-12-01. https://www.businesstoday.in/technology/photo/chatgpt-go-gemini-pro-perplexity-pro-when-indias-free-ai-offers-end-and-what-they-cost-after-570545-2026-12-01
