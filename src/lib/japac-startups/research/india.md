# India market brief: AI startups (Stage A)

**As of:** 2026-12-04 · **Region:** IN · **Scope:** Indian-founded AI startups, including those with US-domiciled entities. Japan is out of scope.
**Labels:** FACT (sourced), EST (my derivation, with the method shown), HYP (hypothesis), ASSUMP (assumption). Confidence is shown as H/M/L. **FX ASSUMP:** ₹88 per US$ (I did not verify the 4 Dec 2026 rate).

## Key takeaways

1. **The capital is small and concentrated.** FACT: Tracxn puts India AI equity funding at $1.6B in 9M 2026, across 87 rounds, and the 10 largest rounds account for 90% of it [3]. Inc42 uses a narrower definition and puts the same period at $1.1B+ [1]. This is a market of a few large accounts and a long tail. (H)
2. **The largest Indian-founded inference spender is billed through a US entity and runs on Claude.** FACT: Emergent had $120M ARR in July 2026, and India is only 8–9% of its revenue [9]. Anthropic says Emergent was "built entirely with Claude" [10]. Google also showcased Emergent as a user of its AI stack [23]. (H)
3. **Google has an India data-residency gap.** FACT: as of 4 Dec 2026, Vertex AI offers ML processing in India (asia-south1) only for Gemini 3.5 Flash, Gemini 3.5 Flash-Lite and Gemini 2.5 Flash. The Gemini 4 models, Claude, the MaaS open models and Chirp 3 speech are not available with India residency [13][14]. OpenAI launched in-country API inference for GPT-6 Luna on 12 Nov 2026 [12]. (H)
4. **IndiaAI compute is both a partner channel and a competitor.** FACT: the scheme has 38,000+ GPUs onboarded and +20,000 announced [17]. No hyperscaler is directly empanelled [15]. Even so, **Google TPUs are in the pool through Ishan Infotech**, and one awardee was approved for 2,080 TPUs [18]. (H)

---

## a. AI startup formation and funding

**Quarterly series.** Inc42 and Tracxn define "India AI" differently: Tracxn includes GPU clouds and Inc42 includes Emergent. Do not mix the two series.

| Period | Inc42 $M (deals) | Tracxn $M (rounds) | Label / conf. |
|---|---|---|---|
| Q4-2024 | n/a | n/a | gap |
| H1-2025 | 162 (30) [2] | AI-native 339 (AIM, citing Tracxn; not opened) | FACT H / M |
| Q3-2025 | ~120 (26) | — | EST from 438/3.65 [1], M |
| Q4-2025 | ~380 | — | EST: H2-25 "over $500M" [2] minus Q3, L |
| FY2025 | ~660 (EST: 162 + ~500) | 643 (~100) as of Dec 2025 [4]; later restated 9M-25 = 822 (149) [3] | Inc42 EST M; Tracxn FACT M (Tracxn backfills) |
| H1-2026 | 676 (57) [2] | AI-native 981 (AIM, citing Tracxn) | FACT H / M |
| Q3-2026 | 438 (35) [1] | ~620 (EST: 1,600 − 981) | FACT H / EST L |
| 9M-2026 | 1,100+ [1] | 1,600 (87) [3] | FACT H |

- **8-quarter total (Q4-24 to Q3-26):** about **$1.8–2.6B across about 200–320 rounds**. EST, method: sum of the series above under each definition. (L–M)
- **Stage mix:** FACT: 24 of the 87 rounds in 9M-26 were Series A or later (36/149 in 9M-25). First-time-funded AI companies fell from 60 to 24 [3]. EST: about 72–76% of rounds are seed-stage. (M)
- **Weighting:** FACT: AI is about 15.5% of India's $10.3B of 9M-26 tech funding [7][3], and 27% of operator-founded startups started in 2023–25 are AI companies [6]. Tracxn counts **1,700+ AI-native companies** that have raised about $5.5B in total [5]. (M)
- **Sentiment:** FACT: 63% of investors surveyed see froth in AI valuations. They favour vertical AI (39%) over sovereign or Indic models (14%) [1]. Peak XV says the Series A bar "has gone up pretty significantly" [43]. (M)

**Top rounds (last 8 quarters, verified):**

| Company | Round | Date | Lead / notes | Src |
|---|---|---|---|---|
| Neysa (GPU cloud) | $600M Series B | Feb-2026 | 37% of 9M-26 AI funding | [3] |
| Sarvam | $234M (Tracxn: $255M) Series B + $90.4M | Jun/Aug-2026 | HCLTech $150M; Bessemer, Khosla, Peak XV | [8][3] |
| Yotta | $150M | Jul-2026 | GPU cloud | [3] |
| Emergent | $130M Series C at $1.5B; $70M Series B in Jan-2026 | Jul-2026 | Creaegis; Khosla, SoftBank VF2, Lightspeed, YC | [9] |
| Composio | $25M Series A | Jul-2025 | Lightspeed; Elevation, Together | [50] |
| Rocket.new | $15M seed | Sep-2025 | Salesforce Ventures; Accel, Together | [53] |
| Gnani.ai | $10M Series B (tranche 1) | Mar-2026 | Aavishkaar; Info Edge | [52] |
| Lyzr | $8M Series A | Oct-2025 | Rocketship.vc | [51] |

## b. Top AI startups and their probable inference spend

The full table of 41 companies is in `india.json`. The table below lists those with the highest probable inference spend. A model or cloud appears only where a public source documents it.

| Startup | Category | Legal HQ | Scale (public) | Models / cloud documented | Inference |
|---|---|---|---|---|---|
| Emergent | coding agent | US (YC S24, SF; EST) | $120M ARR, 200k+ paying (Jul-26) [9] | Claude [10]; Google stack showcase [23] | High |
| Rocket.new | coding agent | US (Rocket USA Inc) [54] | $4.5M ARR, 400k users (Sep-25) [53] | Claude [10] | High |
| Sarvam | model builder | IN (Axonwise Pvt Ltd) | 10M API calls/day; 500k audio hrs/month [8] | Own 30B/105B on IndiaAI compute [30][18] | High |
| Gnani.ai | voice | IN | 30M+ calls/day, 200+ enterprises [52] | Own voice model; IndiaAI ₹177 cr [18] | High |
| Soket AI | model builder | IN | — | IndiaAI ₹163 cr [18] | High |
| Zenteiq | model builder | IN | — | **Google Cloud TPUs + GKE** [24]; 2,080 TPUs via IndiaAI [18] | High |
| VideoSDK | voice/video infra | IN (Zujo Tech) | infra cost −40% on GCP | **Gemini Live API** [24] | High |
| SpotDraft | legal | IN parent | latency −70%, cost −80% | **Gemini + Chrome on-device** [24] | Med |
| Invideo / PocketFM | gen-media | n/v | — | Gemini Omni / Google Cloud inference [23] | High |
| Smallest AI / Hyperbots / Stimuler | voice / fin / edu | Smallest: US-DE | — | AWS GenAI Accelerator credits [42] | Med |
| Composio, Lyzr, Pipeshift | agent infra | all US | Lyzr $1.5M ARR [51] | — | Med |
| Gupshup, Yellow.ai, Uniphore, Observe.AI | CX | **all US** [54] | not verified | — | High |
| Neysa, Yotta, E2E, Krutrim | GPU cloud | IN | — | IndiaAI empanelled (not Krutrim) [15] | Competitors |

The IndiaAI foundation-model awardees are Sarvam, Soket, Gnani and Gan.AI (phase 1), and Tech Mahindra, Fractal, Avataar, Zenteiq, Genloop, NeuroDX, Shodh AI and BharatGen (phase 2) [19]. FACT, H.

## c. VC landscape

| VC | Verified AI holdings | Notes and ties |
|---|---|---|
| Peak XV | Sarvam; Surge 12 (18 cos, >$50M) | Surge cap raised to $5M [43][8]. A reported OpenAI event tie is **unverified**. |
| Lightspeed | Emergent, Composio (lead), Sarvam (2023, stale) | [9][50] |
| Accel | Rocket.new | [53] |
| Elevation | Composio, Nanonets, Sprinto | [47][50] |
| Z47 | Krutrim, Neysa, Atomicwork, Murf, GreyLabs, Confido, Dashverse, Scalekit | Backs **both Indian GPU clouds** [45] |
| Stellaris | Arrowhead (voice BFSI), Kombai, Limechat, Pibit.AI, Pinegap, Signzy, CARPL | Idea/seed AI-native book [46] |
| Together Fund | Emergent, Composio, Rocket, Runable, Wispr Flow (Series B, 2026) | AI-only fund focused on the US–India corridor; $1–10M cheques, 8–10 deals a year [44] |
| Info Edge Ventures; 3one4; Kalaari | Gnani; Smallest AI; Haptik | [52][47] |
| US direct investors | Khosla (Sarvam, Emergent), Bessemer (Sarvam), SoftBank VF2 and YC (Emergent) | [8][9] |
| CVCs | HCLTech ($150M into Sarvam), Salesforce Ventures (Rocket lead) | [8][53] |
| Antler India | — | **Google Immersion Program partner**. This is the only documented VC–hyperscaler tie I found [23]. |
| Government | Startup India FoF 2.0: ₹10,000 cr via SIDBI and AIFs, approved Feb-26, guidelines Apr-26; no AI earmark [48][49] | |

I could not verify AI deal counts for Blume, Nexus, Speciale, Prosus, General Catalyst or a16z/Sequoia US (gap). I found **no documented VC-wide credit partnerships with AWS, Azure, OpenAI or Anthropic** in this pass.

## d. Government and sovereign AI

- **Compute.** FACT (H): 38,000+ GPUs onboarded, a headline price of about ₹65/hr, and +20,000 GPUs announced in Feb 2026, for 58,000+ in total [17]. Portal on-demand rates on 13 Mar 2026: H100 SXM 8x at ₹1,224/hr (**₹153/GPU-hr ≈ $1.74**), H200 at ₹140/hr, B200 at ₹323/hr, L40S at ₹67.5/hr [16]. Requests under 5,000 GPU-hours are auto-approved, and the subsidy is applied on top [15]. EST: about $1.04/H100-hr after a 40% subsidy. The 40% figure comes from a 2025 draft and was not re-verified (M).
- **Providers (13).** CMS, Cyfuture, E2E, Ishan Infotech, Jio, Locuz, NTT/Neysa, NxtGen, Orient, Sify, Tata Comms, Vensysco and Yotta. **Google Cloud is not directly empanelled** [15]. FACT (H).
- **Allocation.** FACT (H): of ₹1,275 cr committed across 304 approvals, foundation-model builders take 83% and researchers 0.8%. Sarvam's whole ₹246.72 cr bill is subsidised [18]. EST: startups and MSMEs outside the FM programme get about 4% (the residual).
- **Google TPUs inside IndiaAI.** FACT (H): Ishan Infotech offered Google TPUs. Pool TPU capacity was 1,050 in Dec 2025. Zenteiq was approved for 2,080 TPUs (₹162.86 cr) through Mar 2027 [18].
- **Google investments.** FACT (H): about $15B over 2026–30 for a gigawatt-scale Vizag AI hub with TPUs and Gemini, built with AdaniConneX and Nxtra, with ground broken in Apr 2026 [20][21]. Google also supports the AI4Bharat Indic LLM-Arena [27].

| Item | Classification for Google |
|---|---|
| IndiaAI GPU subsidy (Indian clouds) | **Competitor** for (c) during training. It is also a **tailwind**, because subsidised model builders later need inference and distribution. |
| IndiaAI TPU route via Ishan Infotech | **Partner channel**, already proven with Zenteiq |
| FM awardees (Sarvam, Gnani, Soket and others) | **Partner** for Model Garden/MaaS (b) **or competitor** to Gemini (a) for Indic and voice workloads |
| Vizag hub | **Tailwind**, but it reaches startups only if Gemini 4 and MaaS models are given India residency |
| OpenAI–TCS HyperVault (100MW → 1GW) [11] | **Competitor** |

## e. Regulation

| Rule | Status | Startup implication |
|---|---|---|
| DPDP Act and Rules 2025 | Notified 13–14 Nov 2025. Board provisions took effect at once; consent managers ~Nov 2026; core obligations **~13 May 2027** [31][32] | Consent, notice and breach duties. Transfers abroad follow a negative-list model. |
| RBI payment data | All payment data stored only in India. Processing abroad is allowed only if the data is deleted there and returned within 24h/one business day [34] (2018, stale but in force) | Fintech prompts that include payment data push providers toward in-India inference |
| RBI FREE-AI | 13 Aug 2025: 7 sutras, 26 recommendations (board AI policy, inventory, audit, incident reporting) [33] | Procurement checklists for banks and NBFCs and their vendors |
| SEBI AI/ML | Consultation Jun 2025 [37]. Final rules (kill switches, human oversight, data controls) still pending as of Nov 2026 [38] | Uncertainty for wealth-tech and broking AI |
| IT Rules (synthetic content) | Notified 10 Feb 2026, in force 20 Feb. Audio and visual SGI must be labelled; text is excluded [35] | Compliance cost for video and voice-gen startups |
| MeitY AI Governance Guidelines | 5 Nov 2025. Principle-based, no AI law; sector regulators enforce [36] | Low regulatory drag |
| ABDM (health) | Not re-verified this pass (gap) | — |

## f. Local competitive dynamics

- **Anthropic.** FACT: India is Claude.ai's second-largest market, and Anthropic's India run-rate doubled between Oct 2025 and Feb 2026. It opened a Bengaluru office and has wins with the coding-agent leaders (Emergent, Rocket) and Razorpay [10]. TechCrunch reports that Anthropic cut off its newest models for foreign nationals under a US order in Jun 2026 [8] (FACT, M). HYP: this pushes Indian builders toward Gemini or open models for their frontier tier.
- **OpenAI.** FACT: 100M+ weekly users, ChatGPT Go free for 12 months, the Tata/HyperVault build, API inference residency for GPT-6 Luna (ZDR customers only), and partners such as PhonePe, Pine Labs, CRED and Cars24 [11][12][39]. OpenAI is strongest with digital natives and enterprises rather than AI-native startups.
- **AWS.** FACT: its GenAI Accelerator offers up to $1M in credits. The 2025 Indian picks were Hyperbots, Smallest AI and Stimuler [42]. I found no 2026 India cohort (gap).
- **Indian GPU clouds.** Neysa ($600M) and Yotta ($150M) raised the two largest AI rounds of 2026 [3], backed by IndiaAI demand.
- **Open-weight models.** In an open-weight evaluation, the Indic-tuned Sarvam-M 24B beat Gemma 2 27B, Qwen and Llama on Indian cultural and safety tests [29]. Shunya builds on Gemma [24].
- **Why startups choose a provider (HYP, M):** the strongest coding model wins agent builders (Claude). Price and Indic voice quality win voice and CX builders (own or open models on cheap GPUs, plus Gemini Live). Subsidy wins model builders (IndiaAI).

## g. Talent and developer ecosystem

FACT (H): India added 5.2M+ GitHub developers in 2025, the most of any country, and is projected to reach 57.5M by 2030, the largest community [41]. FACT: Google's AI Startup School has trained 35,000+ founders, and the Google for Startups Accelerator drew about 2,500 applications for 20 places [23][22]. Nearly half of Indian Claude.ai usage is computer and math tasks [10]. Gaps: Nasscom AI-engineer counts and Octoverse 2026.

## h. Cross-border billing

- EST (M): **58% of top Indian-founded AI startups have US legal entities**, and **79% of the application layer** does. Method: entity names taken from their own legal pages [54]. US: Emergent, Rocket USA Inc, Composio, Lyzr Inc, Smallest Inc, Pipeshift/Infercloud Inc, Uniphore, Observe.AI, Yellow.ai/Bitonic, Gupshup Inc and Dodo Payments Inc, 11 of 19. India: Sarvam, SpotDraft, Qure.ai, Neysa, VideoSDK, Zenteiq, Yotta and E2E. The pattern is that **infrastructure and sovereign models are Indian-domiciled, while revenue-generating SaaS is US-domiciled**.
- **Reverse flipping:** documented for consumer and fintech companies (Meesho, Flipkart, Razorpay, Zepto) as they prepare to list in India [56]. FACT (M). I found no AI-startup reverse flips (gap/absence, L). HYP: AI exporters with US-majority revenue have little reason to flip until they plan an Indian IPO.
- EST: weighted by ARR, more than 70% of Indian-founded AI startup revenue is billed from the US. Method: Emergent's $120M dominates the known ARR, and India is only 8–9% of its revenue [9]. (L)

## i. Google's current position

- **Regions:** Mumbai serves Gemini 3.8 Live, 3.5 Flash, 3.5 Flash-Lite, 2.5 Flash and embeddings. **Delhi (asia-south2) is not listed for generative AI**, and Claude and the MaaS models are not offered in Mumbai [14]. India residency covers only 3 Gemini models [13]. FACT (H).
- **Programmes:** the Google for Startups Accelerator India 2026 (20 companies, including Pipeshift, OnFinanceAI, Adalat AI, SuperBryn and Dodo) [22]. Also the Play Accelerator (20) [26], the Market Access Program, Antler and T-Hub partnerships [23], and "Momentum" (Nov 2026) [24].
- **Named customers:** SpotDraft, VideoSDK, Zenteiq (TPU), Phot.ai, AiSteth, Shunya Labs [24], plus Invideo, PocketFM, Emergent, Policybazaar, redBus, Adya, Sivi, Superjoin and Knit [23].

---

## India questions

**1. Can a low-touch, high-volume motion be profitable?**
For the tail, yes, but only if it is fully self-serve. EST, M–L: annual AI spend is about $0.05–0.2M per seed-stage company and $0.4–1.1M per Series A company. Method: Tracxn average rounds of $1.4M (seed) and $8.4M (Series A) [6], times an ASSUMPTION that 10–25% of burn goes to AI. Indian consumer ARPU is close to zero while the free offers run [39]. The value sits elsewhere. EST (L): about 1,500 tail startups at roughly $50k each come to about $75M a year. By comparison, the top ~30 accounts, mainly coding agents, voice/CX and model builders, could each spend $1–50M. Emergent alone could spend $40–60M a year on inference, assuming margins like Rocket's reported 50–55% (L). **Recommendation (HYP): use digital, credit-led self-serve for the tail, and pursue a high-touch "top-30 plus US-entity" motion for the value.**

**2. Is IndiaAI subsidised compute a competitor, partner or neutral?**
It is both a competitor and a partner. It competes on GPU training (component c): the pre-subsidy rate is about $1.74/H100-hr, foundation-model awardees can be fully subsidised, and none of the 13 providers is a hyperscaler [15][16][18]. It is also a partner channel, because Google TPUs already flow into it through Ishan Infotech (2,080 TPUs for Zenteiq) [18]. Net, it matters little to the application tail, which receives about 4% of the subsidy.

**3. Vernacular and voice demand, and Gemini's real quality in Indic languages.**
Demand is large and voice-led. FACT: Gnani handles 30M calls/day [52]. Sarvam handles 2M interactions/day and has reached 17M farmers and 45M policyholders [8]. On quality, Gemini 2.5 led IndicParam across 11 low-resource languages at 58%, ahead of GPT-5 (45%) and DeepSeek 3.2 (43%) [28] (FACT, M). Sarvam reports that its 105B model wins about 90% of pairwise Indic comparisons, but this is a self-run evaluation against similar-class open models, with Gemini 3 as the judge [30]. Anthropic concedes an Indic gap and is building evaluations with Karya [10]. I found no independent 2026 comparison of the frontier closed models (gap). **Caveat:** Chirp 3 speech is not served from Mumbai and lacks India residency [13][14], which is a real weakness for regulated voice use.

**4. DPDP and RBI/SEBI rules for fintech AI.**
DPDP's core obligations start around May 2027 [32]. RBI requires payment data to be stored in India and removed from any foreign processing within 24 hours [34]. FREE-AI sets governance expectations [33], and SEBI's final rules are pending [38]. Implication (EST, M): fintech AI buyers will favour models that run inside India. Today Google offers only Gemini 3.5/2.5 Flash-class models there [13], while OpenAI (GPT-6 Luna) [12] and the sovereign IndiaAI models offer in-country frontier or near-frontier options.

**5. How much Indian-founded AI value is billed from the US?**
See section h. EST: 58% of top companies by count and more than 70% of ARR are billed from the US (M/L). The Indian SaaS-to-US exporter cohort includes Emergent, Rocket, Lyzr (about 90% US customers [51]), Composio, Smallest, Gupshup, Yellow.ai, Uniphore and Observe.AI. **Implication: a JAPAC target measured on India billing entities misses most of the value unless US-billed consumption is attributed to the founders' region.**

**6. Android, Play and Google Pay as distribution assets.**
FACT (H): Ask Google Pay (Gemini, Jul 2026) [25], the Play Accelerator India 2026 (20 AI apps) [26], and a third-party estimate that Play and Android generated ₹5.3 lakh crore for publishers in 2024–25 [23]. The Jio deal gave Google AI Pro free for 18 months [39]. I found no Play policy or Google Pay programme that sends AI-startup demand to Vertex AI (gap). HYP: bundling Play Accelerator places with Gemini API credits and UPI-based billing is an untested lever.

**7. Price elasticity and willingness to pay.**
FACT: ChatGPT Go was free for a year and costs ₹399/month afterwards. Jio–Google AI Pro is worth ₹35,100 over 18 months. Airtel offered Perplexity Pro free for a year [39]. ChatGPT has 73M daily users in India, twice its US base [40]. EST: the willingness-to-pay index versus the US is **about 0.2** (range 0.1–0.35), based on ₹399 (about $4.5) against $20 (M). B2B API buyers pay USD list prices, so their index is about 1.0. EST: the elastic consumer layer generates volume and data, but Google Cloud's paying customers are the US-billed exporters and the model builders.

---

## Main gaps
- No primary quarterly split for several quarters, and the trackers' definitions conflict.
- Bain/IVCA 2026, Nasscom and Venture Intelligence were not retrieved.
- ARR-threshold counts are order-of-magnitude estimates only.
- The cloud and model share signals are biased toward Google case studies; I collected no Azure or OpenAI startup cases.
- Revenue for the CX majors was not re-verified.
- No independent frontier Indic benchmark for 2026.
- SEBI's final status rests on a press headline.
- The 2026 IndiaAI subsidy percentage was not re-verified.
- FX is assumed at ₹88/$.

## Sources
1. Inc42, "Indian AI Startup Funding Surges 265% YoY In Q3", 2026-10-09. https://inc42.com/features/indian-ai-startup-funding-surges-265-yoy-in-q3-will-momentum-continue/
2. Inc42, "Indian AI Startup Funding Soars Over 4X YoY In H1 2026", 2026-07-03. https://inc42.com/features/indian-ai-startup-funding-soars-over-4x-yoy-in-h1-2026-but-is-it-enough-to-compete-globally/
3. PTI via People Matters, "India AI funding nearly doubles to USD 1.6 bn in Jan–Sept 2026: Tracxn", 2026-11-24. https://www.peoplematters.in/news/ai-and-emerging-tech/india-ai-funding-nearly-doubles-to-usd-16-billion-in-jan-sept-2026-tracxn-53503
4. TechCrunch, "India startup funding hits $11B in 2025", 2025-12-27. https://techcrunch.com/2025/12/27/india-startup-funding-hits-11b-in-2025-as-investors-grow-more-selective
5. Entrepreneur India, Tracxn "India and the Sovereign AI Shift", 2026-02-25. https://india.entrepreneur.com/news-and-trends/sovereign-ai-push-gains-pace-with-usd-55-bn-invested-in/502972
6. Entrepreneur India, RTP Global/Tracxn operator-led startups, 2026-07-22. https://india.entrepreneur.com/technology/one-fourth-startups-in-india-is-now-an-ai-company-tracxn-report-2026
7. Outlook Business, Tracxn India Tech 9M 2026, 2026-09-24. https://www.outlookbusiness.com/news/india-tech-funding-rises-7-to-103-billion-in-jan-sep-2026
8. TechCrunch, "Sarvam becomes India's newest AI unicorn", 2026-06-15. https://techcrunch.com/2026/06/15/sarvam-becomes-indias-newest-ai-unicorn-with-234-million-funding-round-led-by-hcltech/
9. TechCrunch, "Emergent becomes a unicorn", 2026-07-15. https://techcrunch.com/2026/07/15/indian-ai-coding-startup-emergent-becomes-a-unicorn-just-over-a-year-after-launch/
10. Anthropic, "Anthropic opens Bengaluru office…", 2026-02-16. https://www.anthropic.com/news/bengaluru-office-partnerships-across-india
11. OpenAI, "Introducing OpenAI for India", 2026-02-18. https://openai.com/index/openai-for-india/
12. Inc42, "OpenAI Brings API Inference Residency To India", 2026-11-12. https://inc42.com/?p=580012
13. Google Cloud docs, Vertex AI data residency, updated 2026-12-04. https://cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
14. Google Cloud docs, Vertex AI locations, updated 2026-12-04. https://cloud.google.com/vertex-ai/generative-ai/docs/learn/locations
15. IndiaAI Compute Portal, last updated 2026-11-14. https://compute.indiaai.gov.in/
16. IndiaAI, Ready Reckoner (prices as of 2026-03-13). https://compute.indiaai.gov.in/files/Ready-Reckoner.pdf
17. PIB, "20,000 additional GPUs…", 2026-02-17. https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc2026217795001.pdf
18. ThePrint, "IndiaAI Mission: 9 model builders get Rs 1,058 cr…", 2026-10-20. https://theprint.in/tech/indiaai-mission-9-model-builders-get-rs-1058-cr-of-govts-compute-subsidy-researchers-only-rs-10-cr/3076401/
19. Inc42, "Fractal, Tech Mahindra among 8 new players picked to build LLMs", 2025-09-18. https://inc42.com/buzz/indiaai-mission-fractal-tech-mahindra-among-8-new-players-picked-to-build-llms
20. Google, "Our first AI hub in India, powered by a $15 billion investment", 2025-10-14. https://blog.google/intl/en-in/company-news/our-first-ai-hub-in-india-powered-by-a-15-billion-investment/
21. Google, "Google AI Hub – Scaling India's AI Infrastructure", 2026-04-28. https://blog.google/intl/en-in/google-ai-hub-scaling-indias-ai-infrastructure-and-community-impact/
22. Google, "2026 cohort of Google for Startups Accelerator: India", 2026-07-08. https://blog.google/intl/en-in/announcing-the-2026-cohort-of-google-for-startups-accelerator-india/
23. Google, "A Full-Stack Engine for India's Startups", 2026-07-14. https://blog.google/intl/en-in/company-news/a-full-stack-engine-for-indias-startups/
24. Google, "Momentum: Deepening Google's commitment to India's startups", 2026-11-23. https://blog.google/intl/en-in/company-news/momentum-deepening-googles-commitment-to-indias-startups/
25. Google, "Introducing Ask Google Pay…", 2026-07-29. https://blog.google/intl/en-in/products/explore-communicate/introducing-ask-google-pay-and-expanding-everyday-credit/
26. Google, "2026 cohort of Google Play Accelerator India", 2026-08-03. https://blog.google/intl/en-in/announcing-the-2026-cohort-of-google-play-accelerator-india/
27. AI4Bharat, "Indic LLM-Arena", 2025-11-10. https://ai4bharat.iitm.ac.in/blog/indic-llm-arena/
28. arXiv 2512.00333, "IndicParam" (v3), 2026-09-26. https://arxiv.org/abs/2512.00333
29. arXiv 2607.25375, "Inspect India Evals", 2026-07-28. https://arxiv.org/abs/2607.25375
30. Sarvam AI, "Sarvam 30B and 105B", 2026-03-06. https://www.sarvam.ai/blogs/sarvam-30b-105b
31. PIB, DPDP Rules 2025 backgrounder, 2025-11-17. https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf
32. SCC Online, "DPDP Rules 2025: key highlights", 2025-12-26. https://www.scconline.com/blog/post/2025/12/26/digital-personal-data-protection-rules-2025-key-highlights/
33. RBI, FREE-AI Committee Report, 2025-08-13. https://website.rbi.org.in/documents/d/rbi/rbi-free-ai-committee-report_13082025
34. RBI, "Storage of Payment System Data", 2018-04-06 (stale: true; still in force), and FAQ (undated). https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11244 · https://www.rbi.org.in/Scripts/FAQView.aspx?Id=130
35. Business Today, IT Rules amendment on AI content, 2026-02-10. https://www.businesstoday.in/technology/story/govt-tightens-rules-on-ai-generated-content-mandates-labels-and-faster-takedowns-515505-2026-02-10
36. PIB, India AI Governance Guidelines, 2025-11-05. https://pib.gov.in/PressReleasePage.aspx?PRID=2186639
37. Business Standard, "SEBI proposes AI/ML guidelines", 2025-06-20. https://www.business-standard.com/markets/news/sebi-proposes-ai-ml-guidelines-for-market-participants-125062001137_1.html
38. YourStory, "Sebi to issue AI usage guidelines…", 2026-11 (day not available; page not readable to this agent). https://yourstory.com/2026/11/sebi-issue-ai-usage-guidelines-investor-protection
39. Business Today, "When India's free AI offers end…", 2026-12-01. https://www.businesstoday.in/technology/photo/chatgpt-go-gemini-pro-perplexity-pro-when-indias-free-ai-offers-end-and-what-they-cost-after-570545-2026-12-01
40. Reuters via Khaleej Times, "With freebies, OpenAI, Google vie for Indian users", 2025-12-17. https://www.khaleejtimes.com/business/tech/with-freebies-openai-google-vie-for-indian-users-and-training-data-2
41. GitHub, Octoverse 2025, 2025-10-28. https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/
42. Amazon, AWS Generative AI Accelerator 2025, 2025-10-07. https://press.aboutamazon.com/aws/2025/10/aws-selects-40-promising-ai-startups-from-around-the-world-for-the-2025-generative-ai-accelerator
43. TechCrunch, Peak XV Surge 12, 2026-09-28. https://techcrunch.com/2026/09/28/peak-xv-goes-bigger-at-seed-with-new-surge-cohort-as-series-a-bar-rises/
44. Together Fund website, accessed 2026-12-04. https://www.together.fund/
45. Z47 portfolio, accessed 2026-12-04. https://z47.com/portfolio
46. Stellaris portfolio, accessed 2026-12-04. https://stellarisvp.com/portfolio/
47. Elevation, 3one4 and Kalaari portfolio pages, accessed 2026-12-04. https://www.elevationcapital.com/portfolio · https://www.3one4capital.com/portfolio · https://kalaari.com/portfolio/
48. Inc42, "Centre approves Startup India FoF 2.0", 2026-02-13. https://inc42.com/buzz/centre-approves-startup-india-fof-2-0-with-an-outlay-of-%e2%82%b910000-cr/
49. News On Air, FoF 2.0 guidelines, 2026-04-25. https://newsonair.gov.in/dpiit-issues-operational-guidelines-for-rs-10000-crore-startup-india-fund-of-funds-2-0/
50. Entrepreneur India, "Composio raises USD 25 Mn", 2025-07-23. https://india.entrepreneur.com/?p=83788
51. Inc42, "Lyzr secures $8 Mn", 2025-10-29. https://inc42.com/buzz/lyzr-secures-8-mn-to-help-enterprises-build-custom-ai-agents/
52. Business Today, "Gnani.ai raises $10 million", 2026-03-31. https://www.businesstoday.in/technology/story/gnaniai-raises-10-million-in-funding-from-aavishkaar-capital-to-scale-global-voice-ai-push-523218-2026-03-31
53. TechCrunch, "Rocket.new snags $15M", 2025-09-22. https://techcrunch.com/2025/09/22/rocket-new-one-of-indias-first-vibe-coding-startups-snags-15m-from-accel-salesforce-ventures/
54. Company legal pages and the YC page, accessed 2026-12-04 (URLs listed per company in `india.json`; e.g. https://www.rocket.new/privacy, https://www.uniphore.com/privacy-policy/ (updated 2026-08-25), https://www.observe.ai/privacy-policy (2026-10-19), https://www.pipeshift.com/privacy-policy (2026-08-14), https://www.spotdraft.com/privacy-policy (2026-09-15), https://www.ycombinator.com/companies/emergent).
55. Inc42, "Top 10 Funded AI Startups In Gurugram 2026", undated. https://inc42.com/lists/top-10-funded-ai-startups-in-gurugram-2026
56. India Briefing, "Reverse Flipping in India: Why Startups Are Returning Home", 2025-08-28. https://india-briefing.com/news/reverse-flipping-india-2025-startup-guide-39504.html
