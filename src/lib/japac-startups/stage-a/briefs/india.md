# India — Stage A market brief

As of 2026-12-04 · Independent analysis from public sources · Not Google data · Labels: FACT / ESTIMATE / HYPOTHESIS / ASSUMPTION / RECOMMENDATION, confidence H/M/L

Scope: AI startups founded in India, including those that bill through a US entity. JAPAC means Japan and Asia-Pacific; Japan is out of scope. Money is in US$. Exchange rate ₹88 = US$1 [ASSUMPTION·L], not checked for 4 Dec 2026. One crore = ₹10 million. "9M" means January to September; H1 and H2 are half-years. ARR means annual recurring revenue. FY2029 exit means the run rate at the end of fiscal 2029.

## Bottom line

- **India's model number is mostly today's book, and its starting point is a placeholder.** The model puts India at $97M / $240M / $684M (conservative / base / aggressive) run rate at FY2029 exit, counted by billing country [1] [ESTIMATE·L]. In the base case about 83% of that is the existing book, grown from a placeholder $56M (28% of the assumed $200M), not Google data [2][1] [ASSUMPTION·L].
- **The money sits in a few accounts.** Tracxn counts $1.6B of India AI equity funding in 9M 2026 across 87 rounds, and the 10 largest rounds took 90% [3] [FACT·H]. The largest, Neysa's $600M, went to a GPU (graphics processing unit) cloud that competes with Google for accelerator spend [3] [FACT·H].
- **Most Indian-founded AI value bills from the US.** 58% of 19 top Indian-founded AI startups have a US legal entity, 79% at the application layer [4] [ESTIMATE·M]. Emergent, the largest known spender, probably bills from the US [ESTIMATE·M] and was "built entirely with Claude" [5] [FACT·H]. Counting by founder origin lifts India's base FY2029 figure from $240M to $275M [1] [ESTIMATE·L].
- **Google has a data-residency gap that rivals are closing.** Only three Gemini Flash-class models process data in India [6] [FACT·H]. OpenAI launched in-India inference for GPT-6 Luna on 12 Nov 2026 [7] [FACT·H].
- **IndiaAI compute is both rival and channel.** No hyperscaler is directly empanelled, yet Google TPUs (tensor processing units) reach the scheme through a provider [8][9] [FACT·H]. [RECOMMENDATION] Cover the top ~30 accounts and US-entity founders by hand, serve the tail self-serve, and close the residency gap for a frontier Gemini tier.

## a. AI startup formation and funding

The two trackers define "India AI" differently. Tracxn's totals include GPU clouds such as Neysa and Yotta [3] [FACT·H]. Inc42's include the US-domiciled Emergent, while Tracxn leaves out some such companies [10][3] [ESTIMATE·M]. Tracxn also backfills: in Dec 2025 it reported all of 2025 as $643M across ~100 deals [11], then restated 9M 2025 alone as $822M across 149 rounds [3] [FACT·M]. Do not mix the series. Neither tracker publishes Q1 and Q2 splits (thin data).

| Period | Inc42 $M (deals) | Tracxn $M (rounds) | Label |
|---|---|---|---|
| Q4-2024 | n/a | n/a | gap |
| H1-2025 | 162 (30) [12] | AI-native 339 [13] | FACT·H / FACT·M, secondary, not opened |
| Q3-2025 | ~120 (26) | — | ESTIMATE·M; method: 438 ÷ 3.65, as Q3-2026 rose 265% [10] |
| Q4-2025 | ~380 | — | ESTIMATE·L; method: H2 "over $500M" [12] minus Q3 |
| FY2025 | ~660 | 643 (~100) [11]; restated 9M-2025: 822 (149) [3] | ESTIMATE·M / FACT·M |
| H1-2026 | 676 (57) [12] | AI-native 981 [13] | FACT·H / FACT·M, secondary, not opened |
| Q3-2026 | 438 (35) [10] | ~620; method: 1,600 − 981 | FACT·H / ESTIMATE·L |
| 9M-2026 | 1,100+ [10] | 1,600 (87) [3] | FACT·H |

- **8-quarter total (Q4-2024 to Q3-2026):** about $1.8–2.6B across about 200–320 rounds [ESTIMATE·L]. Method: sum of the series under each definition.
- **Fewer, later rounds.** 24 of 87 rounds in 9M 2026 were Series A or later (36 of 149 a year earlier), and first-time-funded AI companies fell from 60 to 24 [3] [FACT·H]. About 72–76% of rounds are seed-stage [ESTIMATE·M]. Peak XV says the Series A bar "has gone up pretty significantly" [14] [FACT·H].
- **The trend depends on the tracker.** Inc42 deals rose (57 vs 30 in H1) while Tracxn rounds fell (87 vs 149 in 9M) [12][3] [FACT·H].
- **Weight.** AI is about 15.5% of India's $10.3B of 9M-2026 tech funding [15][3] [ESTIMATE·M]. Tracxn counts 1,700+ AI-native companies that have raised about $5.5B in total [16] [FACT·M]. 27% of operator-founded startups started in 2023–25 are AI companies [17] [FACT·M].
- **Sentiment.** 63% of investors surveyed by Inc42 see froth in AI valuations; 39% expect vertical AI to capture most value, against 14% for Indian-language or sovereign models [10] [FACT·M].
- **Largest rounds.** Neysa $600M Series B (Feb 2026, 37% of 9M-2026 AI funding) and Yotta $150M (Jul 2026), both GPU clouds [3]; Sarvam $234M Series B (Jun 2026; Tracxn records $255M plus $90.4M in Aug) [18][3]; Emergent $130M Series C at a $1.5B valuation (Jul 2026) [19] [FACT·H].

## b. Top AI startups (leads)

The names below are leads to qualify, not established facts about spend or vendor choice. A cloud or model appears only where a public source documents it. Columns 2–5 are [FACT·H] unless marked; "why it matters" is [HYPOTHESIS·M] unless marked. The research file lists 41 companies [20].

| Company | What it does | Stage / scale signal | Documented cloud / models | Billing entity | Why it matters |
|---|---|---|---|---|---|
| Emergent | Coding agent, app builder | Series C; $120M ARR; 200k+ paying customers; India 8–9% of revenue (Jul 2026) [19] | Claude [5]; Google showcased it as a user of its AI stack, Gemini use not detailed [21] | US [ESTIMATE·M], from its Y Combinator (YC) listing [4] | Largest known Indian-founded inference spender, ~$40–60M a year [ESTIMATE·L] |
| Rocket.new | Coding agent | $15M seed; $4.5M ARR; 400k users (Sep 2025) [22] | Claude [5] | Rocket USA Inc [4] | Second coding-agent lead; US-billed |
| Sarvam AI | Sovereign models, inference platform, apps | Series B (Jun 2026); ~10M API (programming interface) calls a day [18] | Own 30B and 105B models trained on IndiaAI compute; Gemini 3 used as evaluation judge [23] | Axonwise Pvt Ltd, India [4] | Model Garden partner or Gemini rival for Indic work |
| Gnani.ai | Voice AI | $10M Series B tranche (Mar 2026); 30M+ calls a day; 200+ enterprises [24] | Own voice model on IndiaAI compute, ₹177 crore [25][9] | India [ASSUMPTION·M], not documented | Largest documented voice volume |
| Zenteiq | Small and edge models | IndiaAI phase-2 awardee [25] | Google Cloud TPUs and GKE (Google Kubernetes Engine) [26]; 2,080 TPUs via IndiaAI [9] | Indian private company [4] | Proof that subsidy can flow to Google TPUs |
| VideoSDK | Real-time voice and video agent infrastructure | Infra cost −40% on Google Cloud (Google's figure) [26] | Gemini Live API [26] | Zujo Tech Pvt Ltd, India [4] | Existing customer whose use grows with its own customers |
| Invideo; Pocket FM | Video generation; audio series | Not verified | Invideo: Gemini Omni; Pocket FM: Google Cloud inference [21] | Not verified | Existing Google users |
| SpotDraft | Legal AI | Latency −70%, cost −80% (Google's figures) [26] | Gemini with Chrome on-device AI [26] | Draftspotting Technologies Pvt Ltd, India [4] | On-device use earns no cloud revenue [2] [ASSUMPTION·M] |
| Uniphore; Observe.AI; Gupshup; Yellow.ai | Contact-centre and conversational AI | Revenue not verified | None documented | All US entities [4] | Likely large inference users; unverified |
| Composio; Lyzr; Pipeshift | Agent and inference infrastructure | Composio $25M Series A (Jul 2025) [27]; Lyzr $8M Series A, $1.5M ARR, ~90% US clients [28] | None documented | All US entities [4] | The US-corridor pattern |
| Smallest AI | Voice models | Not verified | AWS accelerator credits, up to $1M [29] | Smallest Inc, US [4] | AWS-seeded voice lead |
| Neysa; Yotta | GPU clouds | $600M Series B; $150M (2026) [3] | Own GPU clouds, IndiaAI-empanelled [8] | India [4] | Rivals for accelerator spend |

Emergent spend method: 45–50% cost of revenue (from Rocket's reported 50–55% gross margin; secondary, unverified) applied to Emergent's ARR [19].

## c. VC landscape

- **Corridor funds back the US-billed app layer.** Among venture capital (VC) firms, Together Fund invests only in AI, focuses on the US–India corridor, writes $1–10M cheques and does 8–10 deals a year; it backs Emergent, Composio, Rocket, Runable and Wispr Flow [30] [FACT·M]. Lightspeed backs Emergent and led Composio's Series A; Accel backs Rocket; YC backed Emergent [19][27][22] [FACT·H]. YC's US-incorporation norm moves Indian founders' billing to the US [HYPOTHESIS·M].
- **US funds and corporates back the sovereign layer.** Peak XV, Khosla and Bessemer invested in Sarvam, and HCLTech put in $150M [18] [FACT·H]. Khosla, SoftBank Vision Fund 2 and lead investor Creaegis are in Emergent [19] [FACT·H].
- **Local seed books.** Peak XV's Surge 12 cohort put >$50M into 18 companies [14] [FACT·H]. Stellaris holds AI-native seed companies such as Arrowhead (voice AI for financial services), Kombai and Pibit.AI [31]; Elevation holds Composio and Nanonets [32] [FACT·M]. Z47 backs both Neysa and Krutrim, Google rivals for compute [33] [FACT·M].
- **Cloud ties are thin.** The only documented fund–hyperscaler tie is Antler India as a partner in Google's Immersion Program [21] [FACT·H]. The research found no fund-wide credit deals with AWS, Azure, OpenAI or Anthropic; a reported Peak XV–OpenAI tie is unverified [FACT·L].
- **Government.** Startup India Fund of Funds 2.0 puts ₹10,000 crore through SIDBI (Small Industries Development Bank of India) and registered funds, with no AI earmark [34][35] [FACT·H].
- [RECOMMENDATION] Offer portfolio-wide programmes first to corridor funds (Together, Lightspeed, Accel) and seed books (Peak XV Surge, Stellaris), where no rival has a documented tie.

## d. Government and sovereign AI

- **Scale.** IndiaAI had 38,000+ GPUs onboarded at a headline ~₹65 an hour, and announced 20,000 more in Feb 2026 [36] [FACT·H].
- **Price.** On 13 Mar 2026 an 8×H100 node cost ₹1,224 an hour: ₹153 (~$1.74) per GPU-hour before subsidy. Requests under 5,000 GPU-hours are approved automatically [37] [FACT·H]. A 40% subsidy would cut this to ~$1.04 [ESTIMATE·M]; the 40% comes from a 2025 draft the research did not re-check (thin).
- **Who gets it.** Of ₹1,275 crore committed across 304 approvals (Oct 2026), foundation-model builders take 83% and researchers 0.8%. Sarvam's whole ₹246.72 crore bill is covered [9] [FACT·H]. Startups outside the model programme get roughly the 4% residual [ESTIMATE·M].
- **Awardees.** Sarvam, Soket, Gnani and Gan.AI (phase 1); Tech Mahindra, Fractal, Avataar, Zenteiq, Genloop, NeuroDX, Shodh AI and BharatGen (phase 2) [25] [FACT·H].
- **Google's position.** Google Cloud is not one of the 13 empanelled providers [8] [FACT·H]. One of them, Ishan Infotech, offers Google TPUs, and Zenteiq was approved for 2,080 of them (₹162.86 crore) to Mar 2027 [9] [FACT·H]. Google plans ~$15B over 2026–30 for a gigawatt-scale AI hub in Visakhapatnam with AdaniConneX and Nxtra, and broke ground in Apr 2026 [38][39] [FACT·H]. OpenAI is the first customer of HyperVault capacity from Tata Consultancy Services (100 MW, scalable to 1 GW) [40] [FACT·H].
- **Read-across.** The subsidy competes with Google on training compute, but subsidised builders later need inference and distribution [HYPOTHESIS·M]. The Visakhapatnam hub helps startups only if frontier Gemini and partner models get India residency [HYPOTHESIS·M].
- [RECOMMENDATION] Extend the Ishan Infotech TPU route to other awardees within the scheme's rules, and court awardees as Model Garden partners.

## e. Regulation and data residency

Rows are [FACT·H] unless marked.

| Rule | Status | Startup implication |
|---|---|---|
| DPDP (Digital Personal Data Protection) Act and Rules 2025 | Notified Nov 2025; core duties from ~13 May 2027 [41][42] | Consent, notice and breach duties; transfers abroad allowed except to restricted countries |
| RBI (Reserve Bank of India) payment data | Payment data stored only in India; foreign processing allowed if deleted abroad and returned within 24 hours [43] (2018, **stale** but in force) | Prompts with payment data push toward in-India inference |
| RBI FREE-AI (Framework for Responsible and Ethical Enablement of AI) | Aug 2025: 26 recommendations, incl. board AI policy, AI inventory, audit, incident reporting [44] | Vendor checklists for banks and lenders |
| SEBI (Securities and Exchange Board of India) AI rules | Consultation Jun 2025 [45]; final rules pending in Nov 2026, per a headline only [46] [FACT·L] | Uncertainty for broking and wealth-tech AI |
| IT Rules on synthetic content | In force 20 Feb 2026; AI audio and video must be labelled; text excluded [47] | Cost for video and voice generators |
| MeitY (Ministry of Electronics and IT) AI governance guidelines | Nov 2025; no AI law; sector regulators enforce [48] | Low regulatory drag |

**Gemini residency.** Vertex AI processes data inside India (Mumbai region) for only 4 of 36 listed models: Gemini 3.5 Flash, 3.5 Flash-Lite, 2.5 Flash and one embedding model. Gemini 4, Gemini 3.8 Flash, Chirp 3 speech and all Claude models have no India residency [6] [FACT·H]. Mumbai serves no partner models (Claude, Llama, DeepSeek and others), and the Delhi region is not listed for generative AI [49] [FACT·H]. OpenAI offers in-India processing for GPT-6 Luna to zero-data-retention customers [7] [FACT·H].

Regulated fintech and health buyers will favour models that run in India; Google can offer them only Flash-class Gemini there today [ESTIMATE·M]. [RECOMMENDATION] Make India residency for a frontier Gemini tier, Chirp speech and the main partner models the first India product request.

## f. Competitive dynamics

- **Anthropic.** India is Claude.ai's second-largest market, and Anthropic's India run-rate doubled between Oct 2025 and Feb 2026 [5] [FACT·H]. It names Emergent, Rocket, Enterpret, Adalat AI, Razorpay and CRED as users, and admits an Indic-language gap [5] [FACT·H]. TechCrunch reports that Anthropic cut off its newest models for foreign nationals under a US order in Jun 2026 [18] [FACT·M], a single source. This may push Indian builders toward Gemini or open models for their top tier [HYPOTHESIS·L].
- **OpenAI.** 100M+ weekly ChatGPT users, a Tata data-centre deal, in-India API inference, and partners such as PhonePe, Pine Labs, CRED and Cars24 [40][7] [FACT·H]. Its named partners are digital natives and large firms, not AI startups [ESTIMATE·M].
- **AWS.** Its 2025 Generative AI Accelerator gave up to $1M in credits each to Hyperbots, Smallest AI and Stimuler [29] [FACT·H]. No 2026 India cohort was found (gap).
- **Azure.** No Indian AI-startup case was found, and Microsoft's India programmes were not checked (gap).
- **Indian GPU clouds.** Neysa raised 2026's largest AI round ($600M) and Yotta raised $150M [3] [FACT·H].
- **Open weights.** In one open-weight test, Indic-tuned Sarvam-M 24B beat Gemma 2 27B, Qwen and Llama on Indian cultural and safety tasks [50] [FACT·M]. Shunya Labs builds on Gemma [26] [FACT·H].
- **Documented signals.** Clouds: Google 10, IndiaAI or Indian GPU clouds 5, AWS 3, Azure 0. Models: Gemini or Gemma 7, Claude 6, own models 6 [21][26][29][9][5] [ESTIMATE·L]. These come mostly from Google's own case studies and overstate Google. Weighted by spend, Claude probably leads because of coding agents [HYPOTHESIS·L].
- **Why startups choose.** Coding-agent builders follow the best coding model. Voice and contact-centre builders follow price and Indic voice quality. Model builders follow the subsidy [HYPOTHESIS·M].

## g. Talent and developers

India added 5.2M+ GitHub developers in 2025, more than any other country, and is projected to have the largest community by 2030, at 57.5M [51] [FACT·H]. Google's AI Startup School has trained 35,000+ founders, and its India accelerator drew ~2,500 applications for 20 places [21][52] [FACT·H]. Nearly half of Indian Claude.ai use is computing and maths tasks [5] [FACT·H]. The model assumes 80% of US-billed Indian-founded companies keep their main engineering in India [2] [ESTIMATE·L]. This base is large enough to feed a self-serve motion [HYPOTHESIS·L]. No count of AI engineers or 2026 GitHub data was found (gap).

## h. Cross-border: companies billed outside JAPAC

- **By count.** Of 19 top Indian-founded AI companies, 11 have a US legal entity (58%). At the application layer it is 11 of 14 (79%); infrastructure and sovereign-model companies are 0 of 5 [4] [ESTIMATE·M]. Method: entity names from each company's legal pages; Emergent's is inferred from its YC listing.
- **By value.** More than 70% of known Indian-founded AI startup revenue is billed from the US [ESTIMATE·L]. Method: Emergent's $120M dominates known revenue, and North America and Europe each provide about a third of it, India 8–9% [19].
- **No AI reverse flips yet.** Meesho, Flipkart, Razorpay and Zepto moved, or announced moving, their holding companies to India before local listings [53] [FACT·M]. The research found no AI startup doing so [FACT·L]. AI exporters with mostly US revenue have little reason to move until they plan an Indian listing [HYPOTHESIS·M].
- **Attribution.** Counted by billing country, these companies add nothing to JAPAC. Counted by founder origin, India's FY2029 exit rises from $240M to $275M (base) and from $684M to $1,037M (aggressive) [1] [ESTIMATE·L]. The model's crediting rule reports founder-origin dollars as a separate influence line, never added to the JAPAC total without written agreement from the billing region [2] [FACT·H].
- [RECOMMENDATION] Cover US-entity founders from Bengaluru jointly with North America teams, and agree any shared credit in writing first.

## i. Google's current position

**Strengths** [FACT·H unless marked]
- Named Indian startups on Google AI: SpotDraft, VideoSDK, Zenteiq, Phot.ai, AiSteth and Shunya Labs [26]; Invideo, Pocket FM, Policybazaar and redBus [21].
- Programmes: the 2026 accelerator (20 startups), the Play Accelerator (20 AI apps), AI Startup School, Antler and T-Hub partnerships, and "Momentum" (Nov 2026) [52][54][21][26].
- Indic quality: Gemini 2.5 led the IndicParam benchmark across 11 low-resource languages at 58%, ahead of GPT-5 at 45% [55] [FACT·M].
- Reach: Ask Google Pay runs on Gemini [56], and Jio users got Google AI Pro free for 18 months [57].
- Infrastructure: the Visakhapatnam hub and the TPU route into IndiaAI [38][9].

**Weaknesses** [FACT·H unless marked]
- The residency gap, including no Chirp speech in Mumbai [6][49].
- No direct IndiaAI empanelment [8].
- Both coding-agent leads run on Claude [5].
- Google's own case studies supply most of the evidence of wins, so they overstate its share [ESTIMATE·M].
- No Play or Google Pay programme was found that sends AI-startup demand to Vertex AI (gap).

## India questions

**1. Can a low-touch, high-volume motion pay?** Only if fully self-serve. Seed companies spend about $0.05–0.2M a year on AI, Series A companies $0.4–1.1M [ESTIMATE·L]. Method: average rounds of $1.4M and $8.4M [17] times an assumed 10–25% of burn on AI. About 1,500 tail startups at ~$50k come to ~$75M a year, while each of the top ~30 accounts could spend $1–50M [ESTIMATE·L]. [RECOMMENDATION] Credit-led self-serve for the tail; named coverage for the top 30.

**2. Is IndiaAI compute a rival, partner or neutral?** Both rival and partner. It undercuts on training GPUs (~$1.74 an H100-hour before subsidy, full cover for some awardees), yet already carries Google TPUs [37][9] [FACT·H]. It matters little to the application tail, which gets about 4% of the subsidy [ESTIMATE·M].

**3. How big is voice demand, and how good is Gemini in Indic languages?** Demand is large and voice-led: Gnani handles 30M+ calls a day and Sarvam 2M interactions a day [24][18] [FACT·M]. Gemini 2.5 led IndicParam [55] [FACT·M]. Sarvam says its 105B model wins ~90% of Indic comparisons, but against similar open models and with Gemini 3 as judge [23] [FACT·M]. No independent 2026 test of frontier models exists (gap). Chirp 3 lacks India residency, a real weakness for regulated voice [6] [FACT·H].

**4. What do DPDP, RBI and SEBI rules mean for fintech AI?** DPDP core duties start ~May 2027, RBI keeps payment data in India, and SEBI's final rules are pending [42][43][46] [FACT·M]. Buyers will favour in-India models. OpenAI (GPT-6 Luna) and the sovereign models offer frontier or near-frontier options in India; Google offers Flash-class only [7][6] [ESTIMATE·M].

**5. How much Indian-founded AI value bills from the US?** 58% of top companies by count [ESTIMATE·M] and over 70% by revenue [ESTIMATE·L] (section h). A JAPAC target counted on Indian billing entities misses most of this value [ESTIMATE·M].

**6. Can Android, Play and Google Pay drive distribution?** The assets exist: Ask Google Pay, the Play Accelerator, and a third-party estimate that Play and Android generated ₹5.3 lakh crore (₹5.3 trillion) for publishers in 2024–25 [56][54][21] [FACT·M]. No programme links them to Vertex AI yet (gap). Bundling Play Accelerator places with Gemini API credits and UPI (India's instant-payment system) billing is untested [HYPOTHESIS·L].

**7. How price-sensitive is India?** ChatGPT Go was free for a year, then ₹399 a month; Jio's Google AI Pro offer was worth ₹35,100 over 18 months [57] [FACT·H]. ChatGPT has 73M daily users in India, twice its US base [58] [FACT·M]. Consumer willingness to pay is ~0.2× the US (range 0.1–0.35), while business API buyers pay US-dollar list prices (~1.0×) [ESTIMATE·M]. Google Cloud's paying customers here are the US-billed exporters and model builders, not consumers [ESTIMATE·M].

## What the model assumes for India

Source for every row: [2]. "Base share" is labelled INPUT in the model: a placeholder for a Google-internal figure.

| Parameter | Cons / base / aggr | Label | Conf. | Source / method |
|---|---|---|---|---|
| Share of current $200M book in India | 28% (all) | ASSUMPTION (INPUT placeholder) | L | Placeholder, not Google data |
| Spend level vs US, same stage | 0.35 / 0.45 / 0.55× | ESTIMATE | L | Seed and A rounds ~0.4–0.5× US; consumer AI ~0.2× |
| Local-language share of traffic | 25% | ASSUMPTION | L | Business traffic mostly English; Indic rising with voice |
| Token premium vs English | 1.38× | FACT | M | Measured on the FLORES-200 test set (Hindi 1.31, Telugu 1.78) |
| Eligibility for Google AI | 95% | ASSUMPTION | L | Residency gap; RBI payment-data rule |
| Win-rate modifier vs JAPAC | 0.9 / 1.0 / 1.1× | ESTIMATE | L | Gemini leads IndicParam; Claude leads app builders |
| Coverage modifier | 1.0× | ASSUMPTION | L | In-country startup team and accelerator |
| Pre-seed–A startups, 24-month stock | 190 / 340 / 480 | ESTIMATE | L | Narrow count 192 × 1.0 / 1.8 / 2.5 |
| New pre-seed–A startups a year | 95 / 170 / 240 | ESTIMATE | L | Half the stock |
| Series B–D startups, 24-month stock | 25 / 45 / 65 | ESTIMATE | L | 21 Series B+ AI companies plus older AI-first firms |
| New Series B–D a year | 12 / 22 / 32 | ESTIMATE | L | — |
| Growth in startup formation | 0 / 10 / 20% a year | ESTIMATE | L | Inc42 deals up; Tracxn rounds down |
| Spend billed outside JAPAC | 55% | ESTIMATE | M | 58% of top companies have US entities |
| Of that, engineering in India | 80% | ESTIMATE | L | US-registered firms mostly keep engineering in India |
| China-related policy shares | 0 | ASSUMPTION | H | Not a Greater China region |

The startup counts were scaled from a narrow AI-native definition (about 192 companies funded at pre-seed to Series A in 24 months, per Tracxn and Inc42) to the broader "AI in product" definition used for Korea and Australia, at ×1.0 / 1.8 / 2.5 [2] [ASSUMPTION·L].

Model result for India, run rate at FY2029 exit, US$M [1] [ESTIMATE·L]:

| Attribution | Cons | Base | Aggr |
|---|---|---|---|
| Billing country (default) | 96.7 | 239.9 | 684.3 |
| Founder origin (R3) | 99.3 | 274.6 | 1,036.5 |

What drives it [ESTIMATE·L; method: India lines of the same model run]. In the base case, $199M of the $240M is the existing book grown at model-wide rates from the $56M placeholder; new logos add about $41M, mostly scaleups ($21M) and emerging startups ($9M) [2][1]. Named leads billed in India (Sarvam, Gnani, Qure.ai, SpotDraft) add only $3.4M; US-billed names count zero, and Invideo and VideoSDK sit inside the existing book [1]. Founder origin adds $35M (base) to $352M (aggressive), mostly an allowance for unnamed US-billed Indian-founded companies.

## Thin data and gaps

- India's share of the current book (28%) is a placeholder. Replace it with Google data before using any India number.
- Funding: no Q1 or Q2 splits; Tracxn's half-year AI-native figures come from a secondary article that was not opened; the trackers conflict and backfill.
- Counts of startups above $1M, $10M and $50M ARR are order-of-magnitude estimates; no census exists.
- Cloud and model signals come mostly from vendor case studies, biased toward Google. No Azure or OpenAI startup cases were collected.
- Revenue for Uniphore, Observe.AI, Gupshup, Yellow.ai, Qure.ai and Krutrim was not re-checked. Emergent's and Gnani's legal entities are inferred.
- No independent 2026 Indic benchmark of frontier models.
- SEBI's status rests on a headline. The 40% IndiaAI subsidy is unverified. The IndiaAI pool held 1,050 TPUs in Dec 2025, fewer than the 2,080 approved for Zenteiq in Feb 2026; the research does not explain the gap.
- Not retrieved: Bain/IVCA 2026, Nasscom, Venture Intelligence, and 2025–26 AI deals for Blume, Nexus, Speciale, Prosus and General Catalyst.
- The ₹88/$ rate is unverified.

## Sources

Sources dated before 2025-06-04 are marked **stale**. Undated pages show the access date.

1. This analysis, "Stage A model outputs, summary.json (variants default and R3, India)", 2026-12-04. src/lib/japac-startups/model/summary.json (this repository)
2. This analysis, "Stage A model assumptions, params.json (India region parameters, named watchlist, crediting rule)", 2026-12-04. src/lib/japac-startups/model/params.json (this repository)
3. People Matters / PTI, "India AI funding nearly doubles to USD 1.6 billion in Jan-Sept 2026: Tracxn", 2026-11-24. https://www.peoplematters.in/news/ai-and-emerging-tech/india-ai-funding-nearly-doubles-to-usd-16-billion-in-jan-sept-2026-tracxn-53503
4. Company websites; Y Combinator, "Company legal and privacy pages and the YC company page (per-company URLs in india.json)", accessed 2026-12-04; e.g. Uniphore updated 2026-08-25, Observe.AI 2026-10-19. https://www.rocket.new/privacy · https://www.uniphore.com/privacy-policy/ · https://www.observe.ai/privacy-policy · https://www.pipeshift.com/privacy-policy · https://www.spotdraft.com/privacy-policy · https://www.ycombinator.com/companies/emergent
5. Anthropic, "Anthropic opens Bengaluru office and announces new partnerships across India", 2026-02-16. https://www.anthropic.com/news/bengaluru-office-partnerships-across-india
6. Google Cloud documentation, "Vertex AI generative AI: data residency", 2026-12-04 (page updated). https://cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
7. Inc42, "OpenAI Brings API Inference Residency To India", 2026-11-12. https://inc42.com/?p=580012
8. IndiaAI / MeitY, "IndiaAI Compute Portal (home, empanelled providers, FAQ)", 2026-11-14 (last updated). https://compute.indiaai.gov.in/
9. ThePrint, "IndiaAI Mission: 9 model builders get Rs 1,058 cr of govt's compute subsidy, researchers only Rs 10 cr", 2026-10-20. https://theprint.in/tech/indiaai-mission-9-model-builders-get-rs-1058-cr-of-govts-compute-subsidy-researchers-only-rs-10-cr/3076401/
10. Inc42, "Indian AI Startup Funding Surges 265% YoY In Q3, Will Momentum Continue?", 2026-10-09. https://inc42.com/features/indian-ai-startup-funding-surges-265-yoy-in-q3-will-momentum-continue/
11. TechCrunch, "India startup funding hits $11B in 2025 as investors grow more selective", 2025-12-27. https://techcrunch.com/2025/12/27/india-startup-funding-hits-11b-in-2025-as-investors-grow-more-selective
12. Inc42, "Indian AI Startup Funding Soars Over 4X YoY In H1 2026", 2026-07-03. https://inc42.com/features/indian-ai-startup-funding-soars-over-4x-yoy-in-h1-2026-but-is-it-enough-to-compete-globally/
13. AIM, citing Tracxn (as recorded in the research file), "H1-2025 and H1-2026 India AI-native funding figures", not recorded. URL not recorded in the research file — secondary; article not opened by the research agent; thin
14. TechCrunch, "Peak XV ups Surge seed investment ceiling to $5M, unveils 18-startup cohort", 2026-09-28. https://techcrunch.com/2026/09/28/peak-xv-goes-bigger-at-seed-with-new-surge-cohort-as-series-a-bar-rises/
15. Outlook Business, "India Tech Funding Rises 7% To $10.3 Billion In Jan-Sep 2026 (Tracxn)", 2026-09-24. https://www.outlookbusiness.com/news/india-tech-funding-rises-7-to-103-billion-in-jan-sep-2026
16. Entrepreneur India, "Sovereign AI Push Gains Pace as India's AI-Native Startup Funding Reaches USD 5.5 Bn (Tracxn)", 2026-02-25. https://india.entrepreneur.com/news-and-trends/sovereign-ai-push-gains-pace-with-usd-55-bn-invested-in/502972
17. Entrepreneur India, "One fourth startups in India is now an AI company: Tracxn/RTP Global report", 2026-07-22. https://india.entrepreneur.com/technology/one-fourth-startups-in-india-is-now-an-ai-company-tracxn-report-2026
18. TechCrunch, "Sarvam becomes India's newest AI unicorn with $234 million funding round led by HCLTech", 2026-06-15. https://techcrunch.com/2026/06/15/sarvam-becomes-indias-newest-ai-unicorn-with-234-million-funding-round-led-by-hcltech/
19. TechCrunch, "Indian AI coding startup Emergent becomes a unicorn just over a year after launch", 2026-07-15. https://techcrunch.com/2026/07/15/indian-ai-coding-startup-emergent-becomes-a-unicorn-just-over-a-year-after-launch/
20. This analysis, "Stage A India research file, india.md / india.json", 2026-12-04. src/lib/japac-startups/research/india.json (this repository)
21. Google (blog), "A Full-Stack Engine for India's Startups", 2026-07-14. https://blog.google/intl/en-in/company-news/a-full-stack-engine-for-indias-startups/
22. TechCrunch, "Rocket.new, one of India's first vibe-coding startups, snags $15M from Accel, Salesforce Ventures", 2025-09-22. https://techcrunch.com/2025/09/22/rocket-new-one-of-indias-first-vibe-coding-startups-snags-15m-from-accel-salesforce-ventures/
23. Sarvam AI (blog), "Sarvam 30B and Sarvam 105B", 2026-03-06. https://www.sarvam.ai/blogs/sarvam-30b-105b
24. Business Today, "Gnani.ai raises $10 million in funding from Aavishkaar Capital", 2026-03-31. https://www.businesstoday.in/technology/story/gnaniai-raises-10-million-in-funding-from-aavishkaar-capital-to-scale-global-voice-ai-push-523218-2026-03-31
25. Inc42, "IndiaAI Mission: Fractal, Tech Mahindra Among 8 New Players Picked To Build LLMs", 2025-09-18. https://inc42.com/buzz/indiaai-mission-fractal-tech-mahindra-among-8-new-players-picked-to-build-llms
26. Google (blog), "Momentum: Deepening Google's commitment to India's startups", 2026-11-23. https://blog.google/intl/en-in/company-news/momentum-deepening-googles-commitment-to-indias-startups/
27. Entrepreneur India, "Composio Raises USD 25 Mn from Lightspeed", 2025-07-23. https://india.entrepreneur.com/?p=83788
28. Inc42, "Lyzr Secures $8 Mn To Help Enterprises Build Custom AI Agents", 2025-10-29. https://inc42.com/buzz/lyzr-secures-8-mn-to-help-enterprises-build-custom-ai-agents/
29. Amazon (press release), "AWS selects 40 promising AI startups for the 2025 Generative AI Accelerator", 2025-10-07. https://press.aboutamazon.com/aws/2025/10/aws-selects-40-promising-ai-startups-from-around-the-world-for-the-2025-generative-ai-accelerator
30. Together Fund, "Together Fund website (portfolio and thesis)", undated; accessed 2026-12-04. https://www.together.fund/
31. Stellaris Venture Partners, "Stellaris portfolio", undated; accessed 2026-12-04. https://stellarisvp.com/portfolio/
32. Elevation Capital; 3one4 Capital; Kalaari Capital, "Portfolio pages", undated; accessed 2026-12-04. https://www.elevationcapital.com/portfolio · https://www.3one4capital.com/portfolio · https://kalaari.com/portfolio/
33. Z47, "Z47 portfolio", undated; accessed 2026-12-04. https://z47.com/portfolio
34. Inc42, "Centre Approves Startup India FoF 2.0 With An Outlay Of Rs 10,000 Cr", 2026-02-13. https://inc42.com/buzz/centre-approves-startup-india-fof-2-0-with-an-outlay-of-%e2%82%b910000-cr/
35. News On Air, "DPIIT issues operational guidelines for Rs 10,000 crore Startup India Fund of Funds 2.0", 2026-04-25. https://newsonair.gov.in/dpiit-issues-operational-guidelines-for-rs-10000-crore-startup-india-fund-of-funds-2-0/
36. PIB, Government of India, "India's AI Moment: 20,000 additional GPUs power India's next phase of AI leadership", 2026-02-17. https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc2026217795001.pdf
37. IndiaAI / MeitY, "Ready Reckoner for Compute Users (on-demand prices as of 13 Mar 2026)", 2026-03-13. https://compute.indiaai.gov.in/files/Ready-Reckoner.pdf
38. Google (blog), "Our first AI hub in India, powered by a $15 billion investment", 2025-10-14. https://blog.google/intl/en-in/company-news/our-first-ai-hub-in-india-powered-by-a-15-billion-investment/
39. Google (blog), "Google AI Hub - Scaling India's AI Infrastructure and Community Impact", 2026-04-28. https://blog.google/intl/en-in/google-ai-hub-scaling-indias-ai-infrastructure-and-community-impact/
40. OpenAI, "Introducing OpenAI for India", 2026-02-18. https://openai.com/index/openai-for-india/
41. PIB, Government of India, "DPDP Rules 2025 backgrounder", 2025-11-17. https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf
42. SCC Online, "Digital Personal Data Protection Rules 2025: key highlights", 2025-12-26. https://www.scconline.com/blog/post/2025/12/26/digital-personal-data-protection-rules-2025-key-highlights/
43. Reserve Bank of India, "Storage of Payment System Data (circular) and FAQ", 2018-04-06; FAQ undated. https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11244 · https://www.rbi.org.in/Scripts/FAQView.aspx?Id=130 — **stale** (still in force)
44. Reserve Bank of India, "Framework for Responsible and Ethical Enablement of AI (FREE-AI) committee report", 2025-08-13. https://website.rbi.org.in/documents/d/rbi/rbi-free-ai-committee-report_13082025
45. Business Standard, "SEBI proposes AI/ML guidelines for market participants", 2025-06-20. https://www.business-standard.com/markets/news/sebi-proposes-ai-ml-guidelines-for-market-participants-125062001137_1.html
46. YourStory, "Sebi to issue AI usage guidelines for investor protection (headline only)", 2026-11 (day not available). https://yourstory.com/2026/11/sebi-issue-ai-usage-guidelines-investor-protection — page not readable to the research agent; thin
47. Business Today, "Govt tightens rules on AI-generated content, mandates labels and faster takedowns", 2026-02-10. https://www.businesstoday.in/technology/story/govt-tightens-rules-on-ai-generated-content-mandates-labels-and-faster-takedowns-515505-2026-02-10
48. PIB, Government of India, "MeitY unveils India AI Governance Guidelines", 2025-11-05. https://pib.gov.in/PressReleasePage.aspx?PRID=2186639
49. Google Cloud documentation, "Vertex AI generative AI: locations", 2026-12-04 (page updated). https://cloud.google.com/vertex-ai/generative-ai/docs/learn/locations
50. arXiv (2607.25375), "Inspect India Evals", 2026-07-28. https://arxiv.org/abs/2607.25375
51. GitHub, "Octoverse: A new developer joins GitHub every second as AI leads TypeScript to #1", 2025-10-28. https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/
52. Google (blog), "Announcing the 2026 cohort of Google for Startups Accelerator: India", 2026-07-08. https://blog.google/intl/en-in/announcing-the-2026-cohort-of-google-for-startups-accelerator-india/
53. India Briefing (Dezan Shira), "Reverse Flipping in India: Why Startups Are Returning Home", 2025-08-28. https://india-briefing.com/news/reverse-flipping-india-2025-startup-guide-39504.html
54. Google (blog), "Announcing the 2026 cohort of Google Play Accelerator India", 2026-08-03. https://blog.google/intl/en-in/announcing-the-2026-cohort-of-google-play-accelerator-india/
55. arXiv (2512.00333, v3), "IndicParam", 2026-09-26. https://arxiv.org/abs/2512.00333
56. Google (blog), "Introducing Ask Google Pay, and expanding everyday credit", 2026-07-29. https://blog.google/intl/en-in/products/explore-communicate/introducing-ask-google-pay-and-expanding-everyday-credit/
57. Business Today, "ChatGPT Go, Gemini Pro, Perplexity Pro: When India's free AI offers end and what they cost after", 2026-12-01. https://www.businesstoday.in/technology/photo/chatgpt-go-gemini-pro-perplexity-pro-when-indias-free-ai-offers-end-and-what-they-cost-after-570545-2026-12-01
58. Khaleej Times / Reuters, "With freebies, OpenAI, Google vie for Indian users and training data", 2025-12-17. https://www.khaleejtimes.com/business/tech/with-freebies-openai-google-vie-for-indian-users-and-training-data-2
