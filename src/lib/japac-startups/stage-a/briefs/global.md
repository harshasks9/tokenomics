# Global context — Stage A brief

As of 2026-12-04 · Independent analysis from public sources · Not Google data · Labels: FACT (sourced), ESTIMATE (method shown), HYPOTHESIS, ASSUMPTION, RECOMMENDATION; confidence H/M/L · **stale** = dated before 2025-06-04.

Scope: AI startups in JAPAC (Japan and Asia-Pacific) excluding Japan. AI consumption = (a) first-party Gemini, (b) partner models such as Claude, (c) TPU (Tensor Processing Unit) and GPU (graphics processing unit) accelerators, (d) AI-attributable infrastructure.

## Bottom line

The goal, a tenfold rise to a $2B run rate by exit fiscal year (FY) 2029, needs about 115% growth a year for three years [ESTIMATE·H: 10^(1/3) − 1]. Google Cloud grew 103% year on year in Q3 2026, to $30.7B of quarterly revenue [1] [FACT·H].

1. **Credits do not reach Claude on Vertex.** Google and Microsoft credits exclude third-party models [2][3] [FACT·H]; AWS credits cover Claude on Bedrock [4] [FACT·M, stale source]. *So what for the JAPAC book:* component (b) gets no credit help; credit-funded Claude builders will start on Bedrock [HYPOTHESIS·M].
2. **Google's $350K AI tier ends in a co-pay.** Year-2 credits pay 20% of usage, so the full $100K takes about $400K of paid usage [2] [ESTIMATE·M]. *So what for the JAPAC book:* Year 2 is the conversion ramp; Year-1 usage is credit, not revenue [ESTIMATE·M].
3. **Venture money sits far from JAPAC ex-Japan.** AI took about 76% of global venture capital (VC) in Q1–Q3 2026; Asia excluding China took about 7% of Q3 VC [5][6][7][8] [ESTIMATE·M]. *So what for the JAPAC book:* a few scaled and China-founded global companies, not mass credits, will carry the $2B [HYPOTHESIS·M].
4. **AI-native apps run at about 50% gross margin; software as a service (SaaS) runs at 77–80%** [9][10][11][12] [ESTIMATE·M; SaaS FACT·M]. *So what for the JAPAC book:* about 30% of their revenue goes on inference [ESTIMATE·L]; expect them to shift to cheaper models as they scale [HYPOTHESIS·M].
5. **Tokens grow faster than spend.** On OpenRouter in 2026, tokens rose 44x and spend 7.6x [13] [FACT·H]. *So what for the JAPAC book:* forecast dollars, not tokens; at elasticity 1.5, 10x the tokens brings about 2.2x the spend [ESTIMATE·M].
6. **Google's prices rise in Q1 2027 while capacity tightens.** Carbon's 50% introductory credit-back ended on 30 Nov, and Flash 3.6/3.8 doubles on 2027-01-01 [14][15] [FACT·H]. No in-scope JAPAC region lists Ironwood or Trillium TPUs [16] [FACT·M]. *So what for the JAPAC book:* prices rise as the book must compound; in-region chips gate component (c) [HYPOTHESIS·M].

## 1. Where AI venture money goes

| Period | Global VC | AI dollars (share) | Label · source |
|---|---|---|---|
| 2025 | $425B | $211B (~50%). OECD $258.7B (61%); CB Insights $226B (48%) | FACT·M [17][18][19] |
| Q1 2026 | ~$297–305B | ~$242B (~80%) | FACT·M [5] |
| Q2 2026 | $212B (first reported $205B) | ~$170B (~80%) | FACT·M [6]; AI dollars ESTIMATE·M |
| Q3 2026 | $159B (KPMG $170.9B) | $102B (64%) | FACT·M [7][8] |
| **Q1–Q3 2026** | $679B (KPMG $728.3B) | **~$514B ($485–530B), ~76%** | ESTIMATE·M: sum of quarters |

- **By layer.** Foundation-model companies took about 40% of 2025 AI funding (Crunchbase interim figure) [17]; OpenAI, Anthropic and xAI took about 71% in Q1 2026 [5] [ESTIMATE·M]. The OECD counts $109.3B to AI infrastructure and hosting in 2025 [18] [FACT·M]. No 2026 split for the application layer was found.
- **By geography.** US companies took 79% of 2025 AI funding [17] [FACT·M]. In Q3 2026 Asia raised $39.8B of $170.9B globally: China $27.2B, India $2.6B (a six-quarter low), Japan $1.2B. Its $1B+ rounds were Moonshot ($3.5B), Kling ($3B) and Firmus, an Australian AI infrastructure firm ($2B) [8] [FACT·H].
- **So what for the JAPAC book.** The funded long tail is thin; plan for a book concentrated in large accounts and infrastructure builders [HYPOTHESIS·M].

## 2. AI-native economics

| Company type | Gross margin | Cost signal | Label · source |
|---|---|---|---|
| AI products at software firms (n≈300) | 45% (2025) → 53% (2026, projected) → 59% (2027, projected) | Inference share of cost rises with scale | FACT·M [9] |
| Scaling AI business-to-business firms | — | Inference ≈23% of revenue; flat with scale | FACT·L [20] |
| Bessemer "supernovas" / "shooting stars" | ~25% (often negative) / ~60% | — | FACT·M [10] |
| Coding agents, 2025 (press estimates) | Replit ~23%, Lovable ~35%, Cursor ≈ −30% | Cursor: ~$650M model bill vs ~$500M revenue | FACT·L [21] |
| SiliconFlow, Chinese inference platform | 83% (2023) → −24% (2025) | Compute 86.9% of cost of sales | FACT·M [22] |
| Anthropic, 9 months 2026 | ≈85.5% implied | Training booked in R&D | ESTIMATE·M [23] |

**Model parameters and method.**
- Gross margin, AI-native app: **0.50 (0.25–0.60)** [ESTIMATE·M]. ICONIQ's 53%, discounted because its sample includes established software firms; Bessemer sets the range.
- Inference cost / revenue: **0.30 (0.20–0.65)** [ESTIMATE·L]. Mid: "shooting stars" spend ~40% of revenue on cost of goods, ~75% of it assumed to be inference [ASSUMPTION·L]. Low: ICONIQ's ~23%. High: "supernovas" (~75% cost of goods, ~85% of it inference). The share rises with scale [9] [FACT·M].

*So what for the JAPAC book:* margin sits with the model maker, not the app [ESTIMATE·M]. Startups will route traffic to cheaper or open models as they scale [HYPOTHESIS·M]. Cursor already runs a model built on Moonshot's open-weight Kimi [24] [FACT·M]. [RECOMMENDATION] Offer the cost-down path inside Google Cloud (Flash-class models, Batch/Flex, Gemma).

## 3. Token prices and volume

- **Fixed capability gets much cheaper:** about 47% a quarter; at the frontier about 66%, slowing to about 32% two years later [25] [FACT·H]. Annualised: about 92% a year (79–99%) [ESTIMATE·H].
- **Flagship list prices moved both ways in 2026** (per million input/output tokens): OpenAI Sol $5/$30 → $2/$10 [26]; Anthropic Opus 5 → 5.5 $5/$25 → $4/$20 [27]; Google Gemini 3.1 Pro Preview $2/$12 → Gemini 4 Carbon $4/$20 [14] [FACT·H]. Parameter: price change about −20% a year (range +100% to −67%) [ESTIMATE·L].
- **Elasticity is falling.** Elasticity is the % rise in tokens per 1% price cut. OpenRouter's 2026 quarters ran 5.4, 5.5, 1.6 and 1.2 (Q4 to date; paid usage only) [13] [FACT·H]. A Ramp spending panel gives about 4.3 [28] [FACT·M]; Bain's data imply about 2.5 [29] [ESTIMATE·M]. **Research parameter: 1.5 (1.0–2.5)** [ESTIMATE·M], weighting the slowdown. **The model uses 1.3 (1.0 / 1.3 / 1.6)**, anchored on the latest two OpenRouter quarters (1.2–1.6) [ESTIMATE·M]. Spend grows as volume^(1 − 1/elasticity). Measured values mix price cuts with model-mix shifts.

| Google price change | Date | Label · source |
|---|---|---|
| Vertex "promotional pricing" (50% credits back) on Carbon and Argon ends; Carbon now $4/$20 | 30 Nov 2026 | FACT·H [15] |
| Argon deprecated; routes to Carbon | 15 Dec 2026 | FACT·H [14] |
| Flash 3.6/3.8: $0.75/$3.75 → $1.50/$7.50 (provisioned-throughput credit-back ends 31 Dec) | 1 Jan 2027 | FACT·H [14][15] |
| Vertex cache writes at 1.25x input | 12 Jan 2027 | FACT·H [15] |
| Standing levers: Batch/Flex 0.5x; Priority 1.8x; cache reads 0.1x input; Contributor Tier up to 50% off for data use (invite-only) | Now | FACT·H [14][30] |

Google gives no reason; scarce capacity, introductory pricing and price discrimination by tier are possible drivers [HYPOTHESIS·L]. *So what:* if elasticity above 1 also holds for rises, doubling Flash's price cuts Flash spend, to about 0.71x at 1.5 [ESTIMATE·L: assumes a symmetric response, which no source tests]. [RECOMMENDATION] Move price-sensitive startup traffic to Batch/Flex or Flash-Lite before 1 Jan rather than lose it.

**Tokenizers.** On FLORES-200 parallel text (1,012 sentences), with Gemma 4 as a proxy for Gemini [31], OpenAI's o200k encoding needs more tokens than Gemma for most JAPAC languages: Bengali +39%, Tamil +34%, Marathi +29%, Traditional Chinese +25%, Thai +21%, Hindi +19%, Simplified Chinese +15%, Telugu and Vietnamese +8%, Indonesian +7%, Korean and Malay +6%. Tagalog needs 8% fewer. Qwen3 needs 3.4x for Hindi [FACT·H, measured]. Caveats: Gemini's production tokenizer is unpublished. Google said in 2025 that Gemma 3 shares Gemini 2.0's [32] (stale); equivalence for current Gemini is an [ASSUMPTION·L] until checked with its countTokens API (application programming interface). Claude was not measured. Token count is one driver of cost per task, alongside price, output length and quality. *So what:* a modest edge over OpenAI in Indic, Thai and Chinese, and a large one over Qwen in Indic [ESTIMATE·M]; verify before pitching it [RECOMMENDATION].

## 4. Competing startup programmes

| Programme | Headline credits | Eligibility | Models covered | 2025–26 changes | Label · source |
|---|---|---|---|---|---|
| **Google for Startups Cloud** | Scale AI ≤$350K (Y1 100% ≤$250K; Y2 20% of usage ≤$100K). Scale ≤$200K. Start $2K | VC-funded, pre-seed to Series A, ≤3–5 years old | Google first-party incl. Gemini, Gemma. **Not third-party Model Garden models** | AI Agents Challenge (Apr 2026); Contributor Tier | FACT·H [2][33][30] |
| **AWS Activate** | Founders $1K–5K. Portfolio ≤$200K. "AI Startups" $200K+ by invitation | Pre-Series B, ≤10 years. Portfolio via a VC or accelerator | Bedrock, **including Claude** | Portfolio cap now $200K | FACT·H [34]; Claude FACT·M, stale [4] |
| **AWS Generative AI Accelerator** | ≤$1M | 40 firms (2025) incl. Asia-Pacific; <2% accepted | Generative and agentic AI | Up from 21 firms and $300K (2024) | FACT·M [35] |
| **Microsoft for Startups** | Investor path $100K–150K. Open path ≤$5K | Investor referral, or business verification | Azure models incl. Azure OpenAI. **Not Anthropic** | Jul 2025 split into two paths | FACT·H [36][3] |
| **NVIDIA Inception** | None direct; partner credits (e.g. Lambda $7.5K) | Free, any stage | Hardware and software discounts | — | FACT·H [37]; Lambda FACT·L [38] |
| **OpenAI for Startups** | Unpublished; Australia ≤$50K | Partner-VC referral | OpenAI API only | Australia cap up from $15K (Mar 2026) | FACT·H [39][40] |
| **Anthropic Claude for Startups** | ≤$100K API credits + ≤$45K perks | Partner VC | Anthropic API only; **not Vertex, Bedrock or Azure** | **New applications closed, Dec 2026** | FACT·H [41] |
| **Others** | Together $15K–50K; Modal ≤$50K; Baseten ≤$25K | Varies | Open-weight serving | Mistral, xAI: none found | FACT·L [38] |

- **VCs are the gate.** Microsoft, OpenAI and Anthropic issue credits through VC partners; Google's funded tiers need verifiable VC money [36][39][41][2] [FACT·H]. [RECOMMENDATION] Recruit JAPAC VCs and accelerators as the first channel.
- **JAPAC variants are few.** Google's India accelerator took 20 AI startups from about 2,500 applicants (Jul 2026; read via search extract) [42] [FACT·M]. Google ran an Australia–New Zealand AI cohort (Aug 2026; title and date only) [43] [FACT·L]. AWS's 2025 accelerator includes Asia-Pacific firms [35] [FACT·M].

## 5. Accelerator prices and capacity

| Per chip- or GPU-hour, late 2026 | Google Cloud | AWS / Azure | Neoclouds (GPU-specialist clouds) and index |
|---|---|---|---|
| H100 GPU | ≈$11.06 (secondary) [44] | AWS ≈$6.88; Azure ≤$12.29 (secondary) [44] | Lambda $4.59; CoreWeave $8.07 [45][46]. Index: hyperscaler $7.20; neocloud $3.06; 12-month term $2.40 [47] |
| B200 GPU | Not retrieved | AWS ≈$14.24 (secondary) [44] | Lambda $7.69; CoreWeave $14.38 [45][46] |
| Ironwood TPU | $12.00 on demand (us-central1; $13.20 London); Flex-start $6.00; 3-year $5.40 [16] | — | — |
| Trillium / v5e TPU | Trillium $2.70 (US), $3.24 (Tokyo), 3-year $1.22. v5e $1.20 (US), $1.56 (Singapore) [16] | — | — |

List prices FACT·H; secondary figures FACT·L.

- **Price and performance.** Per chip-hour, Ironwood lists about 16% below a B200 at AWS or CoreWeave and 56% above Lambda's [ESTIMATE·M]. Google claims over 4x Trillium's per-chip performance [48] [FACT·M, vendor claim]. SemiAnalysis (third party, read via search extract) finds up to ~50% better performance per dollar than B200 and B300 on one workload [49] [FACT·L].
- **Capacity is tightening.** Neocloud H100 rents are 48% above their Q3-2025 average; CoreWeave is repricing Hopper GPUs 30–50% higher on renewal [47] [FACT·H].
- **The JAPAC gap.** Ironwood is listed only in us-central1 and europe-west2; no in-scope JAPAC region lists Ironwood or Trillium; Singapore v5e costs 30% more than in the US [16] [FACT·M: the list may be incomplete]. Regional endpoints for Gemini 3 and later cost 10% more than global ones since 1 Jul 2026 [15] [FACT·H]. *So what:* startups bound by data-residency rules pay more for older chips [ESTIMATE·M]. [RECOMMENDATION] Confirm the in-region TPU roadmap before setting component (c) targets.

## 6. Lessons from past cloud startup motions

1. **AWS won early through investors and accelerators.** It says over 70% of Y Combinator companies run on AWS, and it had given over $6B of Activate credits by 2024 [4] [FACT·M, vendor claim, stale]. VC and accelerator IDs still gate its $200K tier [34] [FACT·H]. *Lesson:* own the channel that picks the winners [RECOMMENDATION].
2. **Logo share is not spend share.** Google says 60% of generative-AI startups use it [50] [FACT·M, vendor claim]. Yet its share of enterprise model API spend fell to 9% from 21% (Menlo Ventures, an Anthropic investor) [51] [FACT·M]. *Lesson:* logos overstate AI consumption [HYPOTHESIS·M]; measure AI dollars per account [RECOMMENDATION].
3. **Programmes are tightening, and credit-hopping is real.** Microsoft gated credits in Jul 2025; OpenAI is VC-only; Anthropic has closed applications [36][39][41] [FACT·H]. One Indian startup has run on Oracle, NVIDIA, Microsoft and then Google credits since 2019 [52] [FACT·M, anecdote]. *Lesson:* tie credits to milestones [RECOMMENDATION].
4. **Nobody publishes credit-to-paid conversion**, so the model treats it as a scenario lever [ASSUMPTION·L]. Only 18.7% of 2024 US seed companies raised a Series A within seven quarters (2022 seeds: 13.1%; 26.7% after 15 quarters) (Carta, read via search extract) [53] [FACT·M]. *Lesson:* most credit recipients never reach paid scale [HYPOTHESIS·M].

## Model parameters taken from this brief

| Parameter | Value (range) | Label | Conf. |
|---|---|---|---|
| AI share of global VC, Q1–Q3 2026 | 0.76 (0.64–0.80) | ESTIMATE | M |
| Asia ex-China share of global VC, Q3 2026 | 0.07 (Asia 0.23; India 0.015) | ESTIMATE | H |
| Gross margin: AI-native app; SaaS | 0.50 (0.25–0.60); 0.77 (0.75–0.80) | ESTIMATE; FACT | M; M |
| Inference cost / revenue, AI-native app | 0.30 (0.20–0.65) | ESTIMATE | L |
| Price decline at fixed capability | 92%/yr (79–99%) | ESTIMATE | H |
| Flagship list price per token, change | −20%/yr (+100% to −67%) | ESTIMATE | L |
| Volume elasticity to price | Research 1.5 (1.0–2.5); model 1.3 (1.0–1.6) | ESTIMATE | M |
| Credit-to-paid conversion | None published | ASSUMPTION | L |
| Google AI-tier credits; paid usage to draw full Year 2 | $350K; ~$400K | FACT; ESTIMATE | H; M |
| Gemini price multipliers | Priority 1.8x; Batch/Flex 0.5x; regional +10%; Flash 2.0x from 2027-01-01 | FACT | H |
| Accelerator price per hour | Ironwood $12.00 ($5.40–13.20); Trillium $2.70 ($1.22–3.24); H100 $7.20 ($3.06–11.06); B200 ~$14.3 ($7.69–14.38) | FACT | H (TPU); M (GPU) |
| Seed-to-Series A graduation (US) | 0.187 (0.131–0.267) | FACT | M |
| o200k ÷ Gemma tokens, JAPAC languages | 0.92 (Tagalog) to 1.39 (Bengali) | FACT (measured); Gemini equivalence ASSUMPTION | H; L |

## Gaps

- **No public data:** credit-to-paid conversion; credits' share of startup cloud spend; outcomes of Google's 2016–2020 startup credits.
- **Not found:** AI share of Asian VC by country; a 2026 split by layer; 2026 consumer-app margins; failure rates by stage and JAPAC graduation rates; JAPAC variants of AWS and Microsoft programmes; Google Cloud and Azure B200 prices; reasons for Google's price changes.
- **Not measured:** production Gemini and Claude tokenizers.
- **Read via search extract only:** sources so marked below. Crunchbase, Carta and OECD blocked automated access.

## Sources

"Accessed" pages were read on 2026-12-04 and carry no publication date. "~" marks an approximate date. "(repo)" marks items cited from the verified file `data/anthropic-s1/market.json`, not re-researched.

1. Alphabet Inc. *Q3 2026 earnings release* (Exhibit 99.1, SEC EDGAR; repo, id goog-cloud-q3; company-reported). https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm (2026-10-28)
2. Google Cloud. *Google for Startups Cloud Program* (page, FAQ and footnotes). https://cloud.google.com/startup (accessed 2026-12-04)
3. Microsoft Learn. *Microsoft for Startups: Azure benefit*. https://learn.microsoft.com/en-gb/microsoft-for-startups/benefits/azure (updated 2026-11-05)
4. AWS Startups Blog. *AWS Activate credits now accepted for third-party models on Amazon Bedrock* (vendor claim). https://aws.amazon.com/blogs/startups/aws-activate-credits-now-accepted-for-third-party-models-on-amazon-bedrock/ (2024-04-02, **stale**)
5. Crunchbase News. *Record-breaking funding: AI, global Q1 2026*. https://news.crunchbase.com/venture/record-breaking-funding-ai-global-q1-2026/ (~2026-04-01; read via search extract)
6. Crunchbase News. *Global startup exits, IPO and M&A soar: AI, Q2/H1 2026*. https://news.crunchbase.com/venture/global-startup-exits-ipo-ma-soar-ai-q2-h1-2026/ (~2026-07-02; read via search extract)
7. Crunchbase News. *Q3 2026 global startup funding*. https://news.crunchbase.com/venture/q3-2026-global-startup-funding-ai-billion-dollar-rounds-exits-data/ (~2026-10-05; read via search extract)
8. KPMG International. *AI megadeals dominate venture capital as investors pour billions into fewer startups* (Venture Pulse Q3'26). https://kpmg.com/xx/en/media/press-releases/2026/10/ai-megadeals-dominate-venture-capital-as-investors-pour-billions-into-fewer-startups.html (2026-10-14)
9. ICONIQ. *2026 State of AI: The Builder's Economy*. https://www.iconiq.com/growth/insights/state-of-ai-2026 (~2026-07)
10. Bessemer Venture Partners. *The State of AI 2025*. https://www.bvp.com/atlas/the-state-of-ai-2025 (~2025-08)
11. Aleph. *2026 SaaS Benchmarks: takeaways* (Benchmarkit, n=342). https://www.getaleph.com/blog/2026-saas-benchmarks-takeaways (2026-06-22)
12. SaaSRise. *SaaS Benchmark Report 2026*. https://saasrise.com/blog/saas-benchmark-report-2026 (2026, exact date unknown; read via search extract)
13. OpenRouter. *Is Jevons Paradox holding?* https://openrouter.ai/blog/insights/is-jevons-paradox-holding (2026-11-26)
14. Google AI for Developers. *Gemini Developer API pricing*. https://ai.google.dev/gemini-api/docs/pricing (accessed 2026-12-04)
15. Google Cloud. *Agent Platform (Vertex AI) generative AI pricing*. https://cloud.google.com/vertex-ai/generative-ai/pricing (accessed 2026-12-04)
16. Google Cloud. *Cloud TPU pricing*. https://cloud.google.com/tpu/pricing (accessed 2026-12-04)
17. Dataconomy, citing the Crunchbase x HumanX 2025 AI Funding Report. *Global AI funding hits $211 billion in 2025*. https://dataconomy.com/2026/02/02/global-ai-funding-hits-211-billion-in-2025/ (2026-02-02)
18. OECD. *AI firms capture 61 percent of global venture capital in 2025*. https://www.oecd.org/en/about/news/announcements/2026/02/ai-firms-capture-61-percent-of-global-venture-capital-in-2025.html (~2026-02; read via search extract)
19. CB Insights. *State of Venture 2025*. https://cbinsights.com/research/report/venture-trends-2025/ (2026, exact date unknown; read via search extract)
20. SaaStr (secondary, citing ICONIQ). *Inference costs average 23% of revenue at AI B2B companies*. https://saastr.com/inference-costs-average-23-of-revenue-at-ai-b2b-companies-how-will-you-pay-for-it (2026, exact date unknown; read via search extract)
21. TechCrunch. *The high costs and thin margins threatening AI coding startups*. https://techcrunch.com/2025/08/07/the-high-costs-and-thin-margins-threatening-ai-coding-startups/ (2025-08-07)
22. HKEX. *SiliconFlow listing document*. https://www1.hkexnews.hk/app/sehk/2026/108701/a134761/sehk26063002977.pdf (~2026-06-30; read via search extract)
23. VentureBeat. *Anthropic files to go public on Nasdaq* (S-1); implied margin from repo `data/anthropic-s1/evidence.json` (gm-9m). https://venturebeat.com/ai/anthropic-files-to-go-public-on-nasdaq-as-ant-with-16-3b-in-revenue-for-first-six-months-of-2026 (~2026-10-26)
24. Dealroom. *Cursor tops $4B annualized revenue* (repo, id cursor-arr; press-reported). https://dealroom.co/news/134107-cursor-tops-4b-annualized-revenue/ (2026-06)
25. Epoch AI. *The plunging price of thought* (repo). https://epoch.ai/publications/the-plunging-price-of-thought (2026-09-22)
26. OpenAI. *Introducing GPT-6.1 Sol* (repo). https://openai.com/index/introducing-gpt-6-1-sol/ (2026-09-29)
27. Anthropic. *Claude Opus 5.5 overview* (repo). https://platform.claude.com/docs/en/models/opus-5-5/overview (2026-09-22)
28. Tomasz Tunguz. *Will AI deflate like lightbulbs or compound like copper?* https://tomtunguz.com/jevons-works-on-tokens-not-on-dollars/ (2026-11-24)
29. Fortune, on Bain's analysis. *Why is AI spending increasing as tokens get cheaper?* https://fortune.com/2026/06/17/why-is-ai-spending-increasing-as-tokens-get-cheaper-jevons-paradox/ (2026-06-17)
30. Google AI for Developers. *Gemini API logs policy: Contributor Tier*. https://ai.google.dev/gemini-api/docs/logs-policy (accessed 2026-12-04)
31. This project. *Tokenizer efficiency on parallel text* — token counts on the FLORES-200 devtest split (CC BY-SA 4.0, https://dl.fbaipublicfiles.com/nllb/flores200_dataset.tar.gz). `src/lib/japac-startups/research/tokenisation.json` (2026-12-04)
32. Google DeepMind. *Gemma 3 Technical Report*, arXiv 2503.19786. https://arxiv.org/html/2503.19786v1 (2025-03-25, **stale**)
33. Google Cloud Blog. *The top announcements for startups from Next '26*. https://cloud.google.com/blog/topics/startups/the-top-startup-announcement-from-next26 (2026-04-29)
34. Amazon Web Services. *AWS Activate Credits*. https://aws.amazon.com/startups/credits (accessed 2026-12-04)
35. Amazon Web Services. *AWS Generative AI Accelerator* (2025 cohort). https://aws.amazon.com/startups/generative-ai/accelerator (~2025-10)
36. Microsoft Learn. *Changes to the Microsoft for Startups program – July 2, 2025*. https://learn.microsoft.com/en-us/startups/changes-microsoft-for-startups (updated 2026-04-14)
37. NVIDIA. *NVIDIA Inception*. https://www.nvidia.com/en-us/startups/ (accessed 2026-12-04)
38. Fin.ai (secondary aggregator). *AI credits for startups in 2026*. https://fin.ai/learn/ai-credits-for-startups (last verified ~2026-09)
39. OpenAI. *OpenAI for Startups*. https://openai.com/startups (accessed 2026-12-04)
40. IT Brief Australia. *OpenAI boosts Australian startups credits to USD $50,000*. https://itbrief.com.au/story/openai-boosts-australian-startups-credits-to-usd-50-000 (2026-03-18)
41. Anthropic. *Claude for Startups*. https://claude.com/programs/startups (accessed 2026-12-04)
42. Google India Blog. *Announcing the 2026 cohort of Google for Startups Accelerator: India*. https://blog.google/intl/en-in/announcing-the-2026-cohort-of-google-for-startups-accelerator-india/ (2026-07-08; read via search extract)
43. Google Australia Blog. *Google for Startups Accelerator: introducing our 2026 Australia & New Zealand AI cohort*. https://blog.google/intl/en-au/company-news/google-for-startups-accelerator-introducing-our-2026-australia-new-zealand-ai-cohort/ (2026-08-31; title and date only)
44. FourWeekMBA (secondary). *How much does it cost to rent an H100 or B200 GPU per hour?* https://fourweekmba.com/ai-how-much-does-it-cost-to-rent-an-h100-or-b200-gpu-per-hour/ (2026-11-26; read via search extract)
45. Lambda. *GPU cloud pricing*. https://lambda.ai/pricing (accessed 2026-12-04)
46. CoreWeave. *Pricing*. https://www.coreweave.com/pricing (accessed 2026-12-04)
47. Silicon Data. *Hopper and Ampere rents are rising, but the 30-50% is a reset, not a quarter*. https://www.silicondata.com/blog/hopper-ampere-gpu-rents-coreweave-repricing (2026-11-16)
48. Google Cloud Blog (vendor claim). *Ironwood TPUs and new Axion-based VMs for your AI workloads*. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads/ (~2025-11-06)
49. SemiAnalysis (third-party benchmark). *TPU InferenceX: Full Steam*. https://newsletter.semianalysis.com/p/tpu-inferencex-full-steam (2026, exact date unknown; read via search extract)
50. TechCrunch. *It isn't your imagination: Google Cloud is flooding the zone*. https://techcrunch.com/2025/09/24/it-isnt-your-imagination-google-cloud-is-flooding-the-zone/ (2025-09-24)
51. Menlo Ventures (an Anthropic investor). *2026: The State of Enterprise AI* (repo). https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/ (2026-11-03)
52. Analytics India Magazine. *India's AI founders stare at the credit cliff*. https://analyticsindiamag.com/ai-startups/indias-ai-founders-stare-at-the-credit-cliff (2026-02-20)
53. SaaStr, citing Carta. *5 interesting learnings from Carta's Q3 2026 data*. https://www.saastr.com/5-interesting-learnings-from-cartas-q3-2026-data-100b-raised-in-six-months-21-fewer-deals-and-1-in-3-series-a-rounds-is-a-bridge/ (after Q3 2026, exact date unknown; read via search extract)
