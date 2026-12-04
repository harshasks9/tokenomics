# India — Stage A market brief

As of 2026-12-04 · Independent analysis from public sources · Not Google data · Labels: FACT / ESTIMATE / HYPOTHESIS / ASSUMPTION / RECOMMENDATION, confidence H/M/L

Scope: India-founded AI startups, including those billing through US entities. JAPAC = Japan and Asia-Pacific; Japan is out of scope. ARR = annual recurring revenue. 9M = January–September. ₹1 crore = ₹10 million; ₹88 = US$1 [ASSUMPTION·L].

## Bottom line

- **India's model number is mostly today's book, grown from a placeholder.** Run rate at FY2029 exit: $97M / $240M / $684M (conservative / base / aggressive), counted by billing country [m2] [ESTIMATE·L]. About 83% of the base is the existing book, grown from a placeholder $56M, not Google data [m1][m2] [ASSUMPTION·L].
- **Capital is concentrated.** India AI startups raised $1.6B in 9M 2026 across 87 rounds; the top 10 took 90%. The largest, Neysa's $600M, funds a GPU (graphics processing unit) cloud that rivals Google for accelerator spend [r3] [FACT·H].
- **Most Indian-founded AI value bills from the US.** 58% of top Indian-founded AI startups have a US legal entity [r54] [ESTIMATE·M]. Emergent, the largest known spender, runs on Claude [r10] [FACT·H] and probably bills from the US [ESTIMATE·M].
- **Google has a residency gap.** Only three Flash-class Gemini models process data in India; OpenAI now offers GPT-6 Luna there [r13][r12] [FACT·H].
- [RECOMMENDATION] Cover the top ~30 accounts and US-entity founders by name, run the tail self-serve, and make India residency for a frontier Gemini tier the first product request.

## a. AI startup formation and funding

Tracxn's totals include GPU clouds such as Neysa and Yotta [r3] [FACT·H]; Inc42's include US-domiciled Emergent [r1] [ESTIMATE·M]. Tracxn also backfills: in Dec 2025 it put all of 2025 at $643M [r4], later 9M 2025 alone at $822M [r3] [FACT·M]. Do not mix the series.

| Period | Inc42 $M (deals) | Tracxn $M (rounds) | Label |
|---|---|---|---|
| Q4-2024 | n/a | n/a | gap |
| H1-2025 | 162 (30) [r2] | AI-native 339 [aim] | FACT·H / FACT·M, not opened |
| Q3-2025 | ~120 (26) | — | ESTIMATE·M; method: 438 ÷ 3.65 (Q3-2026 rose 265%) [r1] |
| Q4-2025 | ~380 | — | ESTIMATE·L; method: H2 "over $500M" [r2] minus Q3 |
| FY2025 | ~660 | 643 (~100) [r4]; later 9M-2025: 822 (149) [r3] | ESTIMATE·M / FACT·M |
| H1-2026 | 676 (57) [r2] | AI-native 981 [aim] | FACT·H / FACT·M, not opened |
| Q3-2026 | 438 (35) [r1] | ~620; method: 1,600 − 981 | FACT·H / ESTIMATE·L |
| 9M-2026 | 1,100+ [r1] | 1,600 (87) [r3] | FACT·H |

- **8-quarter total (Q4-2024 to Q3-2026):** about $1.8–2.6B across 200–320 rounds [ESTIMATE·L]. Method: sum of each series.
- **Fewer new companies.** First-time-funded AI companies fell from 60 to 24 year on year in 9M 2026 [r3] [FACT·H]. Peak XV says the Series A bar "has gone up pretty significantly" [r43] [FACT·H].
- **The trend depends on the tracker.** Inc42 deals rose (57 vs 30 in H1); Tracxn rounds fell (87 vs 149 in 9M) [r2][r3] [FACT·H].
- **Context.** 1,700+ AI-native companies have raised about $5.5B in total [r5] [FACT·M]. AI is about 15.5% of India's 9M-2026 tech funding [r7][r3] [ESTIMATE·M].

## b. Top AI startups (leads)

These names are leads to qualify, not facts about spend or vendor choice. A cloud or model appears only where a source documents it. Cells are [FACT·H] unless marked; "why it matters" is [HYPOTHESIS·M]. TPU = tensor processing unit; API = application programming interface; GKE = Google Kubernetes Engine.

| Company | What it does | Stage / scale signal | Documented cloud / models | Billing entity | Why it matters |
|---|---|---|---|---|---|
| Emergent | Coding agent | Series C; $120M ARR, India 8–9% (Jul 2026) [r9] | Claude [r10]; Google showcase, Gemini use not detailed [r23] | US [ESTIMATE·M], from Y Combinator listing [r54] | Largest known spender, ~$40–60M a year [ESTIMATE·L] |
| Rocket.new | Coding agent | Seed; $4.5M ARR (Sep 2025) [r53] | Claude [r10] | Rocket USA Inc [r54] | Second coding-agent lead |
| Sarvam AI | Sovereign models | Series B (2026); ~10M API calls a day [r8] | Own models on IndiaAI compute [r30] | Indian company [r54] | Partner or Indic rival |
| Gnani.ai | Voice AI | Series B; 30M+ calls a day [r52] | Own model; IndiaAI ₹177 crore [r18] | India [ASSUMPTION·M] | Largest voice volume |
| Zenteiq | Small and edge models | IndiaAI awardee [r19] | Google TPUs and GKE [r24]; 2,080 TPUs via IndiaAI [r18] | Indian company [r54] | Proves the TPU subsidy route |
| VideoSDK | Voice and video agent platform | Infra cost −40% on Google Cloud [r24] | Gemini Live API [r24] | Indian company [r54] | Existing customer; grows with its users |
| SpotDraft | Legal AI | Cost −80% (Google's figure) [r24] | Gemini, on-device in Chrome [r24] | Indian company [r54] | On-device use earns no cloud revenue [m1] [ASSUMPTION·M] |
| Uniphore; Observe.AI; Gupshup; Yellow.ai | Contact-centre AI | Revenue not verified | None documented | US entities [r54] | Likely large inference users; unverified |
| Composio; Lyzr; Smallest AI | Agent tools; voice | Composio $25M Series A [r50]; Lyzr ~90% US clients [r51] | Smallest: AWS credits [r42] | US entities [r54] | US-corridor pattern |
| Neysa; Yotta | GPU clouds | $600M; $150M (2026) [r3] | Own clouds; IndiaAI [r15] | Indian companies [r54] | Accelerator rivals |

Emergent method: 45–50% cost of revenue (from Rocket's reported margin; secondary, unverified) times its ARR [r9]. Invideo and Pocket FM also use Google [r23].

## c. VC landscape

- **Corridor venture capital (VC) funds back the US-billed app layer.** Together Fund invests only in AI, targets the US–India corridor and backs Emergent, Composio and Rocket [r44] [FACT·M]. So do Lightspeed, Accel and Y Combinator [r9][r50][r53] [FACT·H], whose US-incorporation norm likely moves billing to the US [HYPOTHESIS·M].
- **Sovereign models draw US and corporate money.** Peak XV, Khosla, Bessemer and HCLTech ($150M) backed Sarvam [r8] [FACT·H]. Z47 backs Neysa and Krutrim, both compute rivals [r45] [FACT·M].
- **Seed books.** Peak XV's latest Surge cohort got >$50M across 18 companies [r43] [FACT·H]; Stellaris and Elevation hold AI-native seed portfolios [r46][r47] [FACT·M].
- **Cloud ties are thin.** The only documented fund–hyperscaler tie is Antler India in Google's Immersion Program [r23] [FACT·H]. The research found no fund-wide credit deals with AWS, Azure, OpenAI or Anthropic [FACT·L].
- **Government.** The ₹10,000 crore Startup India Fund of Funds 2.0 has no AI earmark [r48][r49] [FACT·H].
- [RECOMMENDATION] Offer portfolio-wide programmes to corridor funds and seed books while no rival has a documented tie.

## d. Government and sovereign AI

- **Scale and price.** IndiaAI has 38,000+ GPUs onboarded and 20,000 more announced [r17] [FACT·H]. An H100 costs ₹153 (~$1.74) per GPU-hour before subsidy, and small requests are approved automatically [r16] [FACT·H]. A 40% subsidy, from an unverified 2025 draft, would bring that to ~$1.04 [ESTIMATE·M].
- **Allocation.** Foundation-model builders take 83% of the ₹1,275 crore committed; Sarvam's whole ₹246.72 crore bill is covered [r18] [FACT·H]. Other startups get about 4% [ESTIMATE·M]. Awardees include Sarvam, Soket, Gnani and Zenteiq [r19] [FACT·H].
- **Google's position.** Google Cloud is not one of the 13 empanelled providers [r15] [FACT·H]. One of them, Ishan Infotech, offers Google TPUs, and Zenteiq was approved for 2,080 of them (₹162.86 crore) to Mar 2027 [r18] [FACT·H]. Google is spending ~$15B over 2026–30 on a gigawatt-scale AI hub in Visakhapatnam [r20][r21] [FACT·H]. OpenAI anchors a Tata data-centre build of 100 MW, scalable to 1 GW [r11] [FACT·H].
- **Read-across.** The subsidy competes on training compute but creates builders who later need inference [HYPOTHESIS·M]. The Visakhapatnam hub helps startups only if frontier models gain India residency [HYPOTHESIS·M].
- [RECOMMENDATION] Extend the TPU route to other awardees within the scheme's rules, and court awardees as partners for Model Garden, Google's catalogue of third-party models.

## e. Regulation and data residency

Rows are [FACT·H] unless marked.

| Rule | Status | Implication |
|---|---|---|
| DPDP (Digital Personal Data Protection) Act and Rules | Notified Nov 2025; core duties from ~13 May 2027 [r31][r32] | Consent, notice and breach duties |
| RBI (Reserve Bank of India) payment data | Stored only in India; copies processed abroad deleted within 24 hours [r34] (2018, **stale**, in force) | Pulls inference into India |
| RBI FREE-AI (Framework for Responsible and Ethical Enablement of AI) | Aug 2025: 26 recommendations [r33] | Audit checks on banks' AI vendors |
| SEBI (Securities and Exchange Board of India) | Final AI rules pending, per a headline [r37][r38] [FACT·L] | Uncertainty for broking AI |
| IT Rules on synthetic content | In force Feb 2026; AI audio and video must be labelled [r35] | Cost for media generators |
| MeitY (IT ministry) guidelines | Nov 2025; no AI law [r36] | Low regulatory drag |

**Gemini residency.** Vertex AI processes data inside India for 4 of 36 listed models: Gemini 3.5 Flash, 3.5 Flash-Lite, 2.5 Flash and an embedding model. Gemini 4, Chirp 3 speech and Claude have no India residency [r13] [FACT·H]. The Mumbai region serves no partner models, and the Delhi region is not listed for generative AI [r14] [FACT·H]. OpenAI processes GPT-6 Luna in India for zero-data-retention customers [r12] [FACT·H]. Regulated buyers will favour in-India models, where Google offers only Flash-class Gemini [ESTIMATE·M].

[RECOMMENDATION] Ask for India residency for a frontier Gemini tier, Chirp speech and the main partner models.

## f. Competitive dynamics

- **Anthropic.** India is Claude.ai's second-largest market; Anthropic's India run-rate doubled from Oct 2025 to Feb 2026. It names Emergent, Rocket, Razorpay and CRED as users and admits an Indic-language gap [r10] [FACT·H]. TechCrunch reports it cut off its newest models for foreign nationals under a US order in Jun 2026 [r8] [FACT·M]. That could push Indian builders toward Gemini or open models [HYPOTHESIS·L].
- **OpenAI.** It has 100M+ weekly users in India and in-India inference [r11][r12] [FACT·H]. Its named Indian partners are digital natives such as PhonePe and Cars24, not AI startups [r11] [ESTIMATE·M].
- **AWS and Azure.** AWS gave up to $1M in credits each to Hyperbots, Smallest AI and Stimuler in 2025 [r42] [FACT·H]. The research found no Azure startup evidence (gap).
- **Indian GPU clouds.** Neysa ($600M) and Yotta ($150M) raised two of 2026's largest rounds [r3], and both are IndiaAI-empanelled [r15] [FACT·H].
- **Open weights.** Indic-tuned Sarvam-M 24B beat Gemma 2 27B, Qwen and Llama on Indian cultural and safety tests [r29] [FACT·M].
- **Signals.** Documented model choices: Gemini or Gemma 7, Claude 6, own models 6, mostly from Google's own case studies [r23][r24][r10][r18] [ESTIMATE·L]. Weighted by spend, Claude probably leads through coding agents [HYPOTHESIS·L].
- **Why startups choose.** Coding agents follow the best coding model. Voice builders follow price and Indic quality. Model builders follow the subsidy [HYPOTHESIS·M].

## g. Talent and developers

India added 5.2M+ GitHub developers in 2025, the most of any country, and is projected to have the largest community by 2030, at 57.5M [r41] [FACT·H]. Google's AI Startup School has trained 35,000+ founders [r23] [FACT·H]. The model assumes 80% of US-billed Indian-founded firms keep their main engineering in India [m1] [ESTIMATE·L]. The research found no count of AI engineers (gap).

## h. Cross-border: companies billed outside JAPAC

- **By count.** 11 of 19 top Indian-founded AI companies have a US legal entity (58%). The share is 11 of 14 at the application layer and 0 of 5 in infrastructure and sovereign models [r54] [ESTIMATE·M]. Method: each company's legal pages; Emergent inferred from Y Combinator.
- **By value.** Over 70% of known revenue bills from the US [ESTIMATE·L]. Method: Emergent's $120M dominates, and North America and Europe each give a third of it [r9].
- **No AI reverse flips.** Consumer and fintech firms such as Meesho and Razorpay are moving holding companies to India before listing [r56] [FACT·M]; no AI startup was found doing so [FACT·L].
- **Attribution.** By founder origin, India's FY2029 exit rises from $240M to $275M (base) and from $684M to $1,037M (aggressive) [m2] [ESTIMATE·L]. The model reports these dollars as a separate influence line, never added to JAPAC without written agreement from the billing region [m1] [FACT·H].
- [RECOMMENDATION] Cover US-entity founders from Bengaluru together with North America teams, and agree shared credit in writing first.

## i. Google's current position

**Strengths** [FACT·H unless marked]: documented users SpotDraft, VideoSDK, Zenteiq, Invideo and Pocket FM [r24][r23]; an accelerator with ~2,500 applicants for 20 places [r22]; Gemini 2.5 led the IndicParam test across 11 low-resource languages, 58% against GPT-5's 45% [r28] [FACT·M]; Gemini inside Google Pay [r25]; the TPU route into IndiaAI [r18].

**Weaknesses** [FACT·H unless marked]: the residency gap, including Chirp speech [r13]; no direct IndiaAI empanelment [r15]; both coding-agent leads on Claude [r10]; evidence of wins comes mostly from Google's own case studies [ESTIMATE·M]; no Play or Google Pay programme found that routes startup demand to Vertex AI (gap).

## India questions

**1. Can a low-touch, high-volume motion pay?** Only if fully self-serve. Seed companies spend ~$0.05–0.2M a year on AI, Series A companies $0.4–1.1M [ESTIMATE·L]; method: average rounds of $1.4M and $8.4M [r6] times an assumed 10–25% of burn. About 1,500 tail startups make ~$75M a year; each top-30 account could spend $1–50M [ESTIMATE·L].

**2. Is IndiaAI compute a rival or a partner?** Both. It undercuts on training GPUs, yet already carries Google TPUs [r16][r18] [FACT·H]. The application tail gets only about 4% of the subsidy [ESTIMATE·M].

**3. How big is voice demand, and how good is Gemini in Indic languages?** Demand is voice-led: Gnani handles 30M+ calls a day, Sarvam 2M interactions [r52][r8] [FACT·M]. Gemini 2.5 led IndicParam [r28]; Sarvam's ~90% Indic win rate is self-run against similar open models [r30] [FACT·M]. No independent 2026 frontier test exists (gap).

**4. What do DPDP, RBI and SEBI mean for fintech AI?** In-India inference will win regulated deals (section e) [ESTIMATE·M]. OpenAI already offers GPT-6 Luna there; Google offers Flash-class Gemini only [r12][r13] [FACT·H].

**5. How much value bills from the US?** 58% of top companies and over 70% of known revenue (section h). A target counted on Indian billing entities misses most of it [ESTIMATE·M].

**6. Can Android, Play and Google Pay drive distribution?** The assets exist: Gemini in Google Pay and a 20-app Play Accelerator [r25][r26] [FACT·H]. Nothing yet routes them to Vertex AI (gap). Bundling Play places with Gemini API credits and UPI (India's instant-payment system) billing is untested [HYPOTHESIS·L].

**7. How price-sensitive is India?** ChatGPT Go was free for a year, then ₹399 a month [r39] [FACT·H]. Consumer willingness to pay is ~0.2× the US (range 0.1–0.35); API buyers pay US-dollar list prices. Google Cloud's payers are exporters and model builders, not consumers [ESTIMATE·M].

## What the model assumes for India

All rows come from [m1]. The model labels the book share INPUT: a placeholder for a Google-internal figure.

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

The startup counts were scaled from a narrow AI-native definition (about 192 companies funded at pre-seed to Series A in 24 months, per Tracxn and Inc42) to the broader "AI in product" definition used for Korea and Australia [m1] [ASSUMPTION·L].

India run rate at FY2029 exit, US$M [m2] [ESTIMATE·L]:

| Attribution | Cons | Base | Aggr |
|---|---|---|---|
| Billing country (default) | 96.7 | 239.9 | 684.3 |
| Founder origin (R3) | 99.3 | 274.6 | 1,036.5 |

What drives it [ESTIMATE·L; method: India lines of the same model run]. In the base case, $199M of the $240M is the existing book, grown at model-wide rates from the $56M placeholder. New logos add about $41M, mostly scaleups ($21M) and emerging startups ($9M); named India-billed leads add $3.4M [m1][m2]. Founder origin adds $35M (base) to $352M (aggressive), mostly an allowance for unnamed US-billed Indian-founded companies.

## Thin data and gaps

- The 28% book share is a placeholder. Replace it before quoting any India number.
- Funding trackers conflict and backfill. Neither gives Q1 or Q2 splits; Tracxn's half-year figures come from an unopened secondary article.
- Counts of startups by ARR band are order-of-magnitude estimates; no census exists.
- Cloud and model signals lean on Google's case studies. No Azure or OpenAI startup cases were collected.
- Revenue for the contact-centre companies, and the legal entities of Emergent and Gnani, are unverified.
- No independent frontier Indic benchmark exists. SEBI's status rests on a headline; the 40% subsidy is unverified.
- The IndiaAI pool held 1,050 TPUs in Dec 2025, fewer than the 2,080 approved for Zenteiq in Feb 2026; the research does not explain this.
- The ₹88/$ rate is unverified.


