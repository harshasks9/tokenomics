# Global context: AI startups, competing programs and unit economics

**Stage A, global brief. As of 2026-12-04.** Scope: worldwide context for growing Google Cloud's AI consumption revenue from JAPAC startups. All numbers are external. None are Google-internal.

**Labels.** F = FACT (sourced), E = ESTIMATE (method shown), Hyp = HYPOTHESIS, A = ASSUMPTION. Confidence: hi / med / lo. Items marked *(mj)* are cited from the repo's verified `data/anthropic-s1/market.json` and were not re-researched.

## Bottom line

1. **Only AWS lets startup credits pay for third-party models such as Claude.** Google [1] and Microsoft [6] exclude them from startup credits. Anthropic's own credits work only on its first-party API [10]. So component (b) (Claude on Vertex) gets no credit subsidy at Google, while the same spend on Bedrock can be credit-funded [2][3]. [F·hi]
2. **Google's AI tier ($350K) is the largest open package, and its second year is a co-pay.** Year 1 covers 100% of usage up to $250K. Year 2 covers 20% of usage, up to $100K [1]. Drawing the full Year-2 credit takes about $500K of usage, of which about $400K is paid. In effect, that is the conversion ramp. [F·hi on terms; E·med on the reading]
3. **AI capital is extremely concentrated.** AI took about $514B (about 76%) of venture funding in Q1–Q3 2026, and three US labs took about 71% of AI dollars in Q1 [16][17][18]. Asia excluding China was about 7% of global VC in Q3 2026; India was 1.5% [20]. [E·med]
4. **AI-native gross margins are about 50%, against about 77–80% for SaaS.** Inference's share of cost *rises* with scale [23][25][29]. [E·med]
5. **Token volume is growing much faster than token spend.** OpenRouter's 2026 tokens are up 44x and spend 7.6x. Price elasticity fell from about 5.5 in H1 to 1.2–1.6 in H2 [32]. Model revenue on spend, not tokens. [F·hi]
6. **Google's 2026 "price increases" are expiring 50% intro promotions.** List prices did not change (Gemini 4 Carbon $4/$20; Flash $0.75→$1.50 input on 2027-01-01) [35][36]. Meanwhile, GPU rents are *rising*: the neocloud H100 index on 10 Nov was 48% above its Q3-2025 average [40]. [F·hi]

## 1. Competing startup programs (current terms)

| Program | Headline credits | Eligibility | AI / model coverage | 2025–26 changes | Conf. |
|---|---|---|---|---|---|
| **Google for Startups Cloud** [1][14][15] | Start $2K. Scale up to $200K (Y1 100% ≤$100K + Y2 20% ≤$100K). **Scale AI up to $350K** (Y1 100% ≤$250K + Y2 20% ≤$100K), over 2 years. | Pre-seed to Series A with verifiable VC funding, founded ≤3–5 years. Start tier: ≤2 years with an MVP. | 1P pay-as-you-go products incl. Gemini and Gemma. **Excludes 3P Model Garden models and Marketplace.** | AI Agents Challenge ($500 credits, $90K prizes, Apr 2026). Gemini API *Contributor Tier*: up to 50% off in exchange for data use (invite-only). | hi |
| **AWS Activate** [2][3] | Founders $1K–5K. Portfolio ≤$200K. "AI Startups" $200K+ by invitation ("thousands into the millions"). | Pre-Series B, ≤10 years. Portfolio tier via an Activate Provider (VC or accelerator) Org ID. | Bedrock **including 3P models (Anthropic)** since Apr 2024. Kiro credits. | Portfolio ceiling now $200K. Expiry not shown on page. | hi |
| **AWS Generative AI Accelerator** [4] | Up to **$1M** | 2025 cohort: 40 companies (incl. APAC), <2% accepted | Gen-AI and agentic | Up from 21 companies and $300K in 2024. No 2026 cohort found. | med |
| **Microsoft for Startups** [5][6] | Investor-network path starts at $100K (up to $150K). Open path up to $5K. | Investor referral code, or business verification | Azure-sold models incl. Azure OpenAI. **3P models incl. Anthropic not covered.** | Jul 2025 split into investor-gated and open paths; "Founders Hub" brand retired. | hi |
| **NVIDIA Inception** [7][11] | No direct credits. Partner credits (e.g., Lambda $7.5K). | Free, any stage, no equity | Hardware/software discounts, VC Alliance | — | hi / lo |
| **OpenAI for Startups** [8][9][11] | Unpublished, VC-gated. **Australia: up to $50K** + 10 ChatGPT Business seats. Grove: $50K. | Partner-VC referral code | 1P API only | No open application. Australia cap raised from $15K (Mar 2026). | hi |
| **Anthropic Claude for Startups** [10] | Up to $100K API credits via partner VCs. Up to $45K in perks. | Partner VC | **1P API only; not Vertex, Bedrock or Azure** | **New applications closed ("cohort full"), Dec 2026** | hi |
| **Others** [11][57] | Together $15K/$30K/$50K by capital raised. Fireworks unpublished (≥$500K raised). Modal $500–50K. Baseten ≤$25K. | Varies | Open-weight serving | Mistral: no active program found. xAI: none found. | lo |

**JAPAC variants found.** Google's India accelerator took 20 AI-first startups from about 2,500 applicants (Jul 2026) [12]. Google also ran an ANZ AI cohort (Aug 2026) [13]. OpenAI raised its Australian credit cap [9]. The AWS GAIA cohort includes APAC startups [4]. **Implications:**
- Every major lab and Microsoft now *gates* credits through VC partners [5][8][10]. In JAPAC, the VC channel is therefore the access point. [F·hi]
- Google's credits fund (a), (c) and (d) but not (b). AWS funds (b). [F·hi] *Hyp:* credit-funded startups building on Claude default to Bedrock.

## 2. AI venture investment, 2025–2026

| Period | Global VC | AI $ | AI share | Source |
|---|---|---|---|---|
| FY2025 | $425B | **$211B** | ~50% | Crunchbase [19] (F·med) |
| FY2025, alternatives | $427.1B | $258.7B / $226B | 61% / 48% | OECD [21] / CB Insights [22] (F·med) |
| Q1 2026 | ~$297–305B | ~$242B | ~80% | Crunchbase [17] (F·med) |
| Q2 2026 | $205B, revised to $212B | ~$170B (E) | ~80% | Crunchbase [18] (F·med) |
| Q3 2026 | $159B (KPMG: $170.9B) | $102B | 64% | Crunchbase [16], KPMG [20] (F·med) |
| **Q1–Q3 2026** | $679B (KPMG: $728.3B) | **~$514B (range $485–530B)** | **~76%** | E·med: sum of quarters |

- **Layers.** Foundation-model companies took about 40% of AI funding in 2025 (Crunchbase, interim figure) [19]. In Q1 2026, OpenAI ($122B), Anthropic ($30B) and xAI ($20B) together were about 71% of AI dollars [17] (E·med). The OECD counts $109.3B to AI infrastructure and hosting in 2025 [21]. No reliable 2026 split of the application layer was found.
- **Geography.** US companies took 79% of 2025 AI funding [19]. In Q3 2026, Asia raised $39.8B (23% of global) [20]:
  - China: $27.2B
  - India: $2.6B, a six-quarter low
  - Japan: $1.2B

  Asia's $1B+ rounds that quarter were Moonshot ($3.5B), Kling ($3B) and Firmus, an Australian AI infrastructure company ($2B) [20]. [F·hi]
- *Hyp:* With the long tail thin, the $2B target depends on a few scaled JAPAC companies and China-founded global companies, not on mass credit distribution.

## 3. AI-native business economics

| Company type | Gross margin | Inference / cost signal | Source | Label |
|---|---|---|---|---|
| AI products at software companies (n≈300) | 45% (2025) → 53% (2026P) → 59% (2027P) | Inference's share of cost rises with scale while talent's share falls. Consumption pricing rose from 35% to 42% of companies in 6 months. | ICONIQ, Jul 2026 [23] | F·med |
| Scaling AI B2B | — | Inference ≈23% of revenue; does not fall with scale | ICONIQ via SaaStr [24] | F·lo |
| "Supernova" AI apps (hyper-growth) | ~25%, often negative | ARR per employee $1.13M | Bessemer, Aug 2025 [25] | F·med |
| "Shooting star" AI apps (mostly B2B or vertical) | ~60% | — | Bessemer [25] | F·med |
| Coding agents (2025) | Replit ~23%, Lovable ~35%, Cursor ≈ −30% (est.) | Cursor's API bill ~$650M vs ~$500M revenue (est.) | TechCrunch / The Information [26] | F·lo |
| Consumer apps | No 2026 disclosure found | — | — | gap |
| Inference platform (China) | SiliconFlow: 83% (2023) → −24% (2025) | Compute was 86.9% of cost of sales | HKEX prospectus [28] | F·med |
| Frontier lab (reference) | Anthropic ≈85.5% implied (9M 2026) | Training is booked in R&D | S-1/A [27] | E·med |
| SaaS benchmark | Median 80% (software), 77% (public) | — | Benchmarkit [29], SaaSRise [30] | F·med |

**Model parameters (E).** Gross margin of AI-native apps: **0.50** (range 0.25–0.60). Inference cost as a share of revenue: **0.30** (range 0.20–0.65).
- Method: Bessemer's "shooting star" companies have about 60% gross margin, so about 40% of revenue is cost of goods. Assuming inference is about 75% of that cost gives roughly 30%.
- The high end applies "supernova" economics: about 75% cost of goods, about 85% of it inference.
- Margin accrues to the model layer (about 85%), not the app layer (about 50%). *Hyp:* startups will route aggressively to cheaper or open models as they scale. One example is Cursor's Kimi-based in-house model *(mj)*.

## 4. Token prices and how volume responds

- **Fixed capability.** The price of a given capability level falls about 47% per quarter, roughly 13x per year (E: about 92% per year). At the frontier, the decline is about 66% per quarter, slowing to about 32% two years later [31](mj). [F·hi]
- **Flagship list price per token moved in both directions in 2026.** OpenAI Sol fell from $5/$30 to $2/$10 [37](mj); Anthropic Opus 5 to 5.5 fell from $5/$25 to $4/$20 [38](mj). Google went from Gemini 3.1 Pro Preview at $2/$12 to Gemini 4 Carbon at $4/$20 [35]. Vertex listed Carbon and Argon at $2/$10 until 30 Nov only as "promotional pricing via 50% credits back" [36]. Flash 3.6/3.8 doubles to $1.50/$7.50 on 2027-01-01, as do TTS, embeddings and robotics models [35]. Google gives no stated rationale. [F·hi]
  - *Hyp, drivers:* capacity scarcity (GPU rents up, CoreWeave repricing Hopper +30–50% [40]); intro pricing used to win share and then normalised; price discrimination through service tiers.
  - Model parameter: flagship price per token declines **~20% per year** (range −100% to +67%) (E·lo).
- **How volume responds to price.** [F·hi/med]
  - OpenRouter, 2026: tokens up 44x, spend up 7.6x. Quarterly elasticity was 5.4, 5.5, 1.6, then 1.2 in Q4 to date. Enterprises pocket more of the savings than AI-native scale-ups do [32].
  - Ramp: volume up 11.1x against spend up 4.7x (elasticity about 4.3) [33].
  - Bain: price halved while tokens grew 450%, an implied elasticity of about 2.5 [34].
  - Google's own first-party API runs at 32B tokens per minute, up 40% quarter on quarter [49](mj).
  - **Model parameter: elasticity 1.5 (range 1.0–2.5) (E·med).** At 1.5, a 10x rise in tokens yields only about 2.2x spend.

## 5. Accelerator pricing (per GPU or chip-hour, late 2026)

| Accelerator | Google Cloud | AWS / Azure | Neoclouds | Market index |
|---|---|---|---|---|
| H100 | ≈$11.06 on demand (a3-highgpu-8g, secondary) [43] | AWS ≈$6.88; Azure ≤$12.29 (secondary) [43] | Lambda $4.59 (8x); CoreWeave $8.07 [41][42] | Hyperscaler index $7.20 (30 Sep); neocloud $3.06 (10 Nov, +48% vs Q3-2025 avg); 12-month term $2.40 [40] |
| H200 | not retrieved | not retrieved | CoreWeave $8.14 [41] | Neocloud $3.37 (30 Sep) [40] |
| B200 | not retrieved | AWS ≈$14.24 (secondary) [43] | Lambda $7.69; CoreWeave $14.38; Lambda clusters $8.87–9.86 [41][42] | — |
| GB200 / B300 | — | — | CoreWeave GB200 $13.77, B300 $18.80 [41] | — |
| **TPU7x Ironwood** | **$12.00 on demand** (us-central1); Flex-start $6.00; 1-yr $8.40; **3-yr $5.40** [39] | — | — | — |
| TPU v6e Trillium / v5e | $2.70 on demand US ($3.24 Tokyo), 3-yr $1.22. v5e: $1.20 US, **$1.56 Singapore** [39] | — | — | — |

- **Claims are labelled by who makes them.**
  - *Vendor (Google):* Ironwood has 10x the peak of v5p and more than 4x the per-chip performance of Trillium [45]. TPU 8i has "80% better performance per dollar" for inference than the prior generation [14].
  - *Third party (SemiAnalysis InferenceX):* Ironwood shows up to about 50% better performance per dollar than B200 and B300 [44] (lo).
  - *Specifications:* 4.6 PF FP8 for Ironwood vs 4.5 PF for B200. Blackwell's FP4 support narrows the gap [46].
- **(E) Price per chip-hour.** On list price, Ironwood is about 16% below hyperscaler B200 and about 56% above Lambda's B200.
- **JAPAC gap.** The public TPU price list shows Ironwood only in us-central1 and europe-west2. No in-scope JAPAC region shows Ironwood or Trillium. Singapore v5e carries a 30% premium [39]. [F·med: the list may be incomplete]

## 6. Lessons from how clouds have courted startups

1. **AWS built its startup lead through accelerators and investors.** More than 70% of YC companies run on AWS. AWS had given over $6B in Activate credits, and over $125M to YC companies in three years [3]. Activate Provider Org IDs still gate its $200K tier [2]. [F·med, stale 2024]
2. **Google already wins startup logos; it does not win model spend.** Google says 9 of the top 10 labs, "nearly all" GenAI unicorns and 60% of GenAI startups use it [47][1]. But its share of enterprise LLM API spend fell to 9% from 21% [48](mj), and ICONIQ builders cite Anthropic most (81%) [23]. *Hyp:* infrastructure "logo share" overstates AI consumption share.
3. **Credit programs are being tightened.** Microsoft moved to investor gating in Jul 2025 [5]. OpenAI is VC-only [8], and Anthropic has closed new applications [10]. Credit-hopping is documented: one Indian startup has run on Oracle → NVIDIA → Microsoft → Google credits since 2019 [50]. *Hyp:* tightening is a response to credit tourism.
4. **No public data on credit-to-paid conversion.** No provider or third party publishes it. Google's Year-2 20% co-pay [1] is the only structural conversion lever visible. `credit_to_paid_conversion` = null (A).
5. **Startup survival (US, Carta).** 18.7% of 2024 seeds raised a Series A within 7 quarters, vs 13.1% for 2022 seeds. 26.7% of 2022 seeds had raised one after 15 quarters [51] (F·med). No 2026 failure rates by stage were found.
6. **Google's 2016–2020 credit history:** no source located (gap).

## 7. Tokenizers for non-Latin scripts (published evidence only)

- **Official statements.** "Gemma 3 uses the same tokenizer as Gemini 2.0" (SentencePiece, 262k vocabulary) [52] [F·hi, stale]. The Gemma 4 model card lists a 262K vocabulary but makes no link to Gemini 3 or 4 [53]. No statement on the current Gemini tokenizer was found.
- **Tokka-Bench (Mar 2026)** [54]:
  - Hindi: Gemma 3 averages 9.3 bytes per token, vs 1.7 for GPT-2.
  - Thai: Gemma 3 uses 0.37 tokens per character.
  - Chinese: Kimi K2 uses 0.67 tokens per character; Qwen3 and Kimi K2 are strongest on Chinese.
  - Claude and Gemini 4 were not tested.
- **Indic scripts.** A question costs 6.0x the English token count in Telugu (8.7x under Llama's tokenizer) and 5.4x in Tamil. Hindi needs 2.64 tokens per word under Llama 3.3 and 4.53 under Qwen3 [55] (lo). Llama's tokenizer needs about 7.9 tokens per word for Bengali vs 1.35 for English [56] (lo).
- No published 2025–26 measurements exist for Gemini or Claude on Korean, Vietnamese or Indonesian. The direct measurement under way should fill this.

## 8. Google-specific pricing levers for a startup GTM

| Lever | Current terms |
|---|---|
| Lineup (per 1M tokens, in/out) | Carbon $4/$20. Neon $3/$15. Hydrogen $1.50/$7.50 (has a free tier). 3.8 Flash $0.75/$3.75, rising to $1.50/$7.50 on 2027-01-01. 3.5 Flash-Lite $0.30/$2.50. Argon is deprecated and routes to Carbon from 15 Dec [35] |
| Service tiers | Batch and Flex = 0.5x. **Priority = 1.8x.** Implicit cache reads = 0.1x input. Vertex cache writes = 1.25x input from 12 Jan 2027 [35][36] |
| Contributor Tier | Up to 50% off in exchange for data use. Invite-only; Argon and Hydrogen only [15] |
| **Regional price difference** | **Non-global (regional) endpoints cost +10%** for Gemini 3+ since 1 Jul 2026, including provisioned throughput [36]. Matters wherever data-residency rules force a regional endpoint. |
| Provisioned throughput | Per GSU-hour: $7.14 (1 week), $3.70 (1 month), $3.29 (3 months), $2.74 (1 year) [36] |
| Promotions | 50% credit-back: Argon (13 Oct–30 Nov 2026); Flash 3.6–3.8 (13 Aug–31 Dec 2026) [36] |
| Distribution | Gemini Enterprise Marketplace lets customers draw down existing Google Cloud commits; $750M partner fund [14] |

## Gaps

- **Missing data:**
  - Credit-to-paid conversion, and credits' share of startup cloud spend.
  - Google's 2016–2020 startup program outcomes.
  - Consumer AI app margins for 2026.
  - AI share of Asia VC by country.
  - The 2026 split of funding by layer.
  - On-demand B200/GB200 prices at GCP and Azure.
  - Failure rates by stage, and JAPAC graduation rates.
  - Measurements of the Gemini 4 and Claude tokenizers on non-Latin scripts.
  - Google's rationale for the price normalisations.
  - JAPAC variants of the AWS and Microsoft programs.
- **Read from search extracts only:** Crunchbase, Carta and OECD blocked automated access (403 or challenge pages), so their figures come from search extracts.

## Sources

Pages marked "accessed" were read on 2026-12-04 and carry no publication date. Dates marked "~" are approximate.

1. Google Cloud, Google for Startups Cloud Program (page, FAQ and footnotes). https://cloud.google.com/startup (accessed 2026-12-04)
2. AWS, Activate Credits. https://aws.amazon.com/startups/credits (accessed 2026-12-04)
3. AWS Startups Blog, "AWS Activate credits now accepted for third-party models on Amazon Bedrock". https://aws.amazon.com/blogs/startups/aws-activate-credits-now-accepted-for-third-party-models-on-amazon-bedrock/ (2024-04-02, **stale**)
4. AWS, Generative AI Accelerator (2025 cohort). https://aws.amazon.com/startups/generative-ai/accelerator (~2025-10)
5. Microsoft Learn, "Changes to the Microsoft for Startups program – July 2, 2025". https://learn.microsoft.com/en-us/startups/changes-microsoft-for-startups (updated 2026-04-14)
6. Microsoft Learn, Microsoft for Startups Azure benefit. https://learn.microsoft.com/en-gb/microsoft-for-startups/benefits/azure (updated 2026-11-05)
7. NVIDIA, Inception. https://www.nvidia.com/en-us/startups/ (accessed 2026-12-04)
8. OpenAI, Startups. https://openai.com/startups (accessed 2026-12-04)
9. IT Brief Australia, "OpenAI boosts Australian startups credits to USD $50,000". https://itbrief.com.au/story/openai-boosts-australian-startups-credits-to-usd-50-000 (2026-03-18)
10. Anthropic, Claude for Startups. https://claude.com/programs/startups (accessed 2026-12-04)
11. Fin.ai, "AI credits for startups in 2026" (aggregator). https://fin.ai/learn/ai-credits-for-startups (verified Sept 2026)
12. Google India Blog, 2026 cohort of Google for Startups Accelerator: India. https://blog.google/intl/en-in/announcing-the-2026-cohort-of-google-for-startups-accelerator-india/ (2026-07-08)
13. Google Australia Blog, 2026 ANZ AI cohort. https://blog.google/intl/en-au/company-news/google-for-startups-accelerator-introducing-our-2026-australia-new-zealand-ai-cohort/ (2026-08-31)
14. Google Cloud Blog, "Top announcements for startups from Next '26". https://cloud.google.com/blog/topics/startups/the-top-startup-announcement-from-next26 (2026-04-29)
15. Google AI for Developers, Gemini API logs policy: Contributor Tier. https://ai.google.dev/gemini-api/docs/logs-policy (accessed 2026-12-04)
16. Crunchbase News, Q3 2026 global funding. https://news.crunchbase.com/venture/q3-2026-global-startup-funding-ai-billion-dollar-rounds-exits-data/ (~2026-10-05; via search extracts)
17. Crunchbase News, Q1 2026 record funding. https://news.crunchbase.com/venture/record-breaking-funding-ai-global-q1-2026/ (~2026-04-01; via extracts)
18. Crunchbase News, Q2/H1 2026. https://news.crunchbase.com/venture/global-startup-exits-ipo-ma-soar-ai-q2-h1-2026/ (~2026-07-02; via extracts)
19. Dataconomy, citing Crunchbase/HumanX 2025 AI Funding Report. https://dataconomy.com/2026/02/02/global-ai-funding-hits-211-billion-in-2025/ (2026-02-02)
20. KPMG, Venture Pulse Q3'26 press release. https://kpmg.com/xx/en/media/press-releases/2026/10/ai-megadeals-dominate-venture-capital-as-investors-pour-billions-into-fewer-startups.html (2026-10-14)
21. OECD, "AI firms capture 61 percent of global venture capital in 2025". https://www.oecd.org/en/about/news/announcements/2026/02/ai-firms-capture-61-percent-of-global-venture-capital-in-2025.html (~2026-02; via extract)
22. CB Insights, State of Venture 2025. https://cbinsights.com/research/report/venture-trends-2025/ (date unknown, 2026; via extract)
23. ICONIQ, 2026 State of AI: The Builder's Economy. https://www.iconiq.com/growth/insights/state-of-ai-2026 (~2026-07)
24. SaaStr, "Inference costs average 23% of revenue at AI B2B companies". https://saastr.com/inference-costs-average-23-of-revenue-at-ai-b2b-companies-how-will-you-pay-for-it (date unknown; via extract)
25. Bessemer, The State of AI 2025. https://www.bvp.com/atlas/the-state-of-ai-2025 (~2025-08)
26. TechCrunch, "The high costs and thin margins threatening AI coding startups". https://techcrunch.com/2025/08/07/the-high-costs-and-thin-margins-threatening-ai-coding-startups/ (2025-08-07)
27. VentureBeat, Anthropic S-1 filing; implied gross margin from repo `data/anthropic-s1/evidence.json` (gm-9m). https://venturebeat.com/ai/anthropic-files-to-go-public-on-nasdaq-as-ant-with-16-3b-in-revenue-for-first-six-months-of-2026 (~2026-10-26)
28. HKEX, SiliconFlow listing document. https://www1.hkexnews.hk/app/sehk/2026/108701/a134761/sehk26063002977.pdf (~2026-06-30; via extract)
29. Aleph, "2026 SaaS Benchmarks" (Benchmarkit, n=342). https://www.getaleph.com/blog/2026-saas-benchmarks-takeaways (2026-06-22)
30. SaaSRise, SaaS Benchmark Report 2026. https://saasrise.com/blog/saas-benchmark-report-2026 (date unknown; via extract)
31. Epoch AI, "The plunging price of thought" *(mj)*. https://epoch.ai/publications/the-plunging-price-of-thought (2026-09-22)
32. OpenRouter, "Is Jevons Paradox holding?". https://openrouter.ai/blog/insights/is-jevons-paradox-holding (2026-11-26)
33. T. Tunguz, "Will AI Deflate Like Lightbulbs or Compound Like Copper?". https://tomtunguz.com/jevons-works-on-tokens-not-on-dollars/ (2026-11-24)
34. Fortune, on Bain's Jevons analysis. https://fortune.com/2026/06/17/why-is-ai-spending-increasing-as-tokens-get-cheaper-jevons-paradox/ (2026-06-17)
35. Google AI for Developers, Gemini Developer API pricing. https://ai.google.dev/gemini-api/docs/pricing (accessed 2026-12-04)
36. Google Cloud, Agent Platform (Vertex AI) generative AI pricing. https://cloud.google.com/vertex-ai/generative-ai/pricing (accessed 2026-12-04)
37. OpenAI, "Introducing GPT-6.1 Sol" *(mj)*. https://openai.com/index/introducing-gpt-6-1-sol/ (2026-09-29)
38. Anthropic, Claude Opus 5.5 overview *(mj)*. https://platform.claude.com/docs/en/models/opus-5-5/overview (2026-09-22)
39. Google Cloud, Cloud TPU pricing. https://cloud.google.com/tpu/pricing (accessed 2026-12-04)
40. Silicon Data, "Hopper and Ampere rents are rising…". https://www.silicondata.com/blog/hopper-ampere-gpu-rents-coreweave-repricing (2026-11-16)
41. CoreWeave, Pricing. https://www.coreweave.com/pricing (accessed 2026-12-04)
42. Lambda, GPU cloud pricing. https://lambda.ai/pricing (accessed 2026-12-04)
43. FourWeekMBA, H100/B200 rental prices (read 26 Nov 2026; secondary). https://fourweekmba.com/ai-how-much-does-it-cost-to-rent-an-h100-or-b200-gpu-per-hour/ (2026-11-26; via extract)
44. SemiAnalysis, "TPU InferenceX: Full Steam". https://newsletter.semianalysis.com/p/tpu-inferencex-full-steam (date unknown; via extract)
45. Google Cloud Blog, Ironwood TPUs (vendor claim). https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads/ (~2025-11-06)
46. The Register, on Ironwood vs Blackwell. https://www.theregister.com/2025/11/06/googles_ironwood_tpus_ai/ (2025-11-06)
47. TechCrunch, "Google Cloud is flooding the zone". https://techcrunch.com/2025/09/24/it-isnt-your-imagination-google-cloud-is-flooding-the-zone/ (2025-09-24)
48. Menlo Ventures, 2026 State of Enterprise AI *(mj)*. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/ (2026-11-03)
49. Alphabet Q3 2026 earnings remarks *(mj)*. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q3-2026/ (2026-10-28)
50. Analytics India Magazine, "India's AI founders stare at the credit cliff". https://analyticsindiamag.com/ai-startups/indias-ai-founders-stare-at-the-credit-cliff (2026-02-20)
51. SaaStr, citing Carta Q3 2026 data. https://www.saastr.com/5-interesting-learnings-from-cartas-q3-2026-data-100b-raised-in-six-months-21-fewer-deals-and-1-in-3-series-a-rounds-is-a-bridge/ (date unknown, after Q3 2026; via extract)
52. Gemma 3 Technical Report, arXiv 2503.19786. https://arxiv.org/html/2503.19786v1 (2025-03-25, **stale**)
53. Google, Gemma 4 model card. https://ai.google.dev/gemma/docs/core/model_card_4 (accessed 2026-12-04)
54. Tokka-Bench, arXiv 2610.08794. https://arxiv.org/abs/2610.08794 (2026-03-25)
55. IndicDBBench, arXiv 2604.13686. https://arxiv.org/pdf/2604.13686 (~2026-04; via extract)
56. PARAM-1 BharatGen, arXiv 2507.13390. https://arxiv.org/pdf/2507.13390 (~2025-07; via extract)
57. Perkstack, Together AI and Fireworks startup programs. https://perkstack.co/blog/together-ai-fireworks-startup-programs (2026-10-17)
