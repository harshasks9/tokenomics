# Australia and New Zealand — Stage A market brief

As of 2026-12-04 · Independent analysis from public sources · Not Google data · Labels: FACT (sourced), ESTIMATE (derived), HYPOTHESIS (untested), ASSUMPTION (judgement or unverified), RECOMMENDATION; confidence H/M/L. Sources before 2025-06-04 are marked **stale**. Scope: Australia (AU) and New Zealand (NZ); Japan excluded. Currency conversion: AUD/USD 0.64 (2025), 0.67 (H1-2026), 0.70 (Q3-2026); NZD/USD 0.58 [ASSUMPTION·M] [1].

## Bottom line

- **AU startup capital is concentrated in a few companies.** The top 10 deals took 93% of Q3-2026 capital [FACT·M] [2]. Excluding Firmus, a GPU (graphics processor) cloud provider that competes with Google, AU AI funding was about US$1.5B in Q1–Q3 2026 [ESTIMATE·L] [1].
- **Data residency is Google's biggest gap, in AU's strongest vertical [HYPOTHESIS·M].** Vertex AI processes only Flash-tier Gemini in Sydney; no Gemini 4 or Claude model [FACT·H] [3]. Bedrock keeps Claude in Australia [FACT·H] [4]. Health leads AU AI [HYPOTHESIS·M] [5].
- **OpenAI holds the venture capital (VC) channel [HYPOTHESIS·M].** Its startup programme runs with Blackbird, Square Peg and AirTree [FACT·H] [6].
- **About 30% (20–40%) of top AU AI startups have a US legal headquarters (HQ)** [ESTIMATE·L] [1] and probably bill in North America [HYPOTHESIS·M]. Counting by founder origin lifts the AU base for financial year (FY) 2029 from US$157.8M to US$168.6M [ESTIMATE·L] [7].
- **Most of the modelled AU book is a placeholder.** About 70% of the AU base grows from a placeholder share of today's book [ESTIMATE·L] [7][8]. NZ is thin data and small: US$8.0M base at FY2029 exit [ESTIMATE·L] [7].

## a. AI startup formation and funding

**Australia**

- AU startups raised A$5.1B across 390 deals in 2025, revised to A$5.4B; capital rose 24% and deals fell 17% [FACT·H] [5][9].
- Startups with AI in their stack took A$3.1B across 214 deals (61% of capital), of which about A$830M went to Firmus [FACT·H] [5]. Firmus is a competitor, not a customer, so we also show funding without it.
- AI's share kept rising: about 75% of capital and 81% of seed rounds in Q2-2026 [FACT·M] [10].
- Early capital is thin. Q2-2026 had only 64 venture rounds and 31 rounds under A$5M, both record lows [FACT·M] [10]. AI rounds are larger: A$15M median at Series A against A$11M for all deals [FACT·H] [5].

Quarterly AI funding, US$m (ranges in brackets). Method: reported AI shares applied to quarter totals [ESTIMATE; confidence by row] [1][2][10][11][12].

| Quarter | AI capital incl. Firmus | AI capital ex-Firmus | AI deals | Confidence |
|---|---|---|---|---|
| Q1-25 | 390 (300–480) | 390 (300–480) | 62 (55–70) | M; ex-Firmus L; stale base data |
| Q2-25 | 410 (300–520) | 410 (300–520) | 50 (40–60) | L |
| Q3-25 | 450 (350–560) | 240 (170–320) | 51 (40–60) | L |
| Q4-25 | 745 (550–900) | 425 (300–550) | 51 (40–60) | L |
| Q1-26 | 770 (620–900) | 770 (620–900) | 52 (45–58) | M; ex-Firmus L |
| Q2-26 | 855 (750–950) | 370 (300–450) | 43 (40–46) | M; ex-Firmus L |
| Q3-26 | 2,370 (1,800–2,700) | 370 (250–450) | 50 (40–58) | L |

- Dealroom puts AU AI at about $3.4B for Q1–Q3 2026, below the ~US$4.0B above [FACT·L] [13]. Treat Q3-2026 as low confidence.
- The Q2-2026 ex-Firmus figure probably includes much of Airwallex's A$460M round [HYPOTHESIS·M] [10]; Airwallex is described as Singapore-based [FACT·M] [14].
- About 35% (12–55%) of AI-in-stack deals are AI-native; the rest are older companies adding AI [ESTIMATE·L] [5][10].

**New Zealand (thin data)**

- 2025: NZ$754M across 166 deals, 47 new companies funded [FACT·H] [15][16]. Seven AI deals made up 9% of H2-2025 funding [FACT·M] [15].
- The NZ dataset leaves out offshore-led rounds, so it understates AI funding to NZ founders [FACT·H] [16]. Ivo's A$82M Blackbird-led Series B is the clearest case [FACT·H] [17].

## b. Top AI startups (leads)

These names are leads, not facts. ARR is annual recurring revenue. "None documented" means no public evidence of a cloud or model choice was found. Billing entities are hints unless sourced.

| Company | What it does | Stage / scale signal | Documented cloud / models | Billing entity | Why it matters |
|---|---|---|---|---|---|
| Heidi (AU) | Clinical AI scribe and agents | US$100M Series C (Blackbird lead) plus US$240M General Catalyst Customer Value Fund; US$900M valuation, Sep-26 [FACT·H] [18]. ~US$50M ARR, Mar-26 [ESTIMATE·L] [19] | None documented | AU likely, not verified [HYPOTHESIS·L]; expanding in US [FACT·H] [18] | Inference on every consult; health residency |
| Harrison.ai (AU) | Radiology vision-language model | US$112M Series C, Feb-25 [FACT·H] [20] | Own model, Harrison.rad.1; cloud not documented [FACT·H] [20] | Sydney HQ, Boston office [FACT·H] [20] | Regulated diagnostic AI |
| Lorikeet (AU) | Customer-service agents | US$35M Series A (QED lead), Aug-25 [FACT·H] [21] | None documented | Sydney; billing not documented | Usage scales with its customers |
| Relevance AI (AU→US) | Agent-building platform | US$24M Series B (Bessemer lead), May-25 [FACT·H] [22] | None documented | San Francisco and Sydney [FACT·H] [22]; US billing likely [HYPOTHESIS·M] | Counts only under founder origin |
| Sphere (AU) | Tax compliance AI | US$21M Series A (Andreessen Horowitz, a16z, lead), 2025 [FACT·M] [5] | None documented | US likely [HYPOTHESIS·L] | Possible US flip; model counts it in AU |
| Leonardo.Ai (AU) | Image and video generation | 29M+ registered users [FACT·H] [23] | Google Cloud inference clusters, Vertex AI, Gemini [FACT·H] [23] | Canva, its parent [FACT·M] [23] | Google's main documented win; strategic, not startup book |
| Ivo (NZ→US) | Contract-review AI | A$82M (~US$55M) Series B (Blackbird lead), Jan-26; ARR up 500% in a year [FACT·H] [17] | None documented | Founders in San Francisco [FACT·H] [17]; US entity likely [HYPOTHESIS·M] | NZ's top AI name bills outside Japan and Asia-Pacific (JAPAC) |
| Halter (NZ) | AI-enabled cattle collars | Series E at US$2B valuation, Mar-26, unverified [HYPOTHESIS·L] | None documented | Auckland | Possible strategic case |
| Ideally (NZ) | AI market research | $13.4M Series A, Apr-26, currency unconfirmed [FACT·M] [24] | None documented | NZ | Next-tier NZ name |
| Maincode (AU) | Builds the Matilda large language model | Founder-funded; A$30M GPU facility [FACT·M] [25] | Own AMD GPUs; no hyperscaler [FACT·M] [25][26] | AU | Sovereign-model competitor |
| Firmus (AU) | GPU cloud provider | US$2B from Nvidia and Blackstone, Aug-26; stock-exchange listing pulled [FACT·M] [2] | Own Nvidia GPU data centres [FACT·M] [2] | n/a | **Competitor, not a customer** |

Also: Optain and Andromeda Robotics raised A$26M and A$23M in Q3-2025 [FACT·M] [12]. Sterling (NZ) raised NZ$3.8M led by Blackbird [FACT·M] [27]. Soul Machines (NZ) entered receivership in Feb-2026 [FACT·H] [28]. Eleven more leads could not be verified [1].

## c. VC landscape

- **OpenAI's startup programme** runs with Blackbird, Square Peg and AirTree and offers up to US$15K in model-usage (API) credits [FACT·H] [6]. These are probably the three largest AU VCs, which gives OpenAI first contact with top founders [HYPOTHESIS·M] [1]. No comparable Google–VC programme was found [FACT·M] [1].
- **Blackbird** closed a record A$1.05B fund in Aug-2026, is "more cautious around AI" applications, and has about 25% of its portfolio US-headquartered [FACT·H] [29]. It led Heidi [18], Ivo [17] and Sterling [27] [FACT·H].
- **Square Peg** raised over A$1B in Oct-2026 [FACT·H] [30]. **AirTree**'s fund size is unverified; it publishes a US "flip" guide [FACT·M] [31]. Both backed Lorikeet [FACT·H] [21].
- **Foreign investors fund the big rounds:** Point72 and General Catalyst (Heidi), QED (Lorikeet), Bessemer (Relevance AI), a16z (Sphere) [FACT·H] [5][18][21][22]. In 2025, 66% of deals had an international investor [FACT·H] [5].
- **NZ:** Icehouse Ventures and GD1 co-invested in Ivo [FACT·H] [17].

## d. Government and sovereign AI

- **AU National AI Plan (Dec 2025):** no standalone AI Act; mandatory guardrails dropped; about A$29.9M for an AI Safety Institute; a GovAI platform for the public service; a "sovereign compute" focus [FACT·H] [32].
- **OpenAI for Australia (Dec 2025):** a memorandum of understanding with NEXTDC for a Sydney AI campus with OpenAI as first customer [FACT·H] [6], targeting about 550MW and A$7B, first phase H2-2027 [FACT·M] [33].
- **Anthropic** announced a Sydney office in Mar-2026, citing data-residency demand, and is assessing local compute [FACT·H] [34][35]. It is both competitor and partner (Claude on Vertex AI) [HYPOTHESIS·M].
- **Sovereign compute:** Maincode runs its own GPUs, Sovereign Australia AI uses Nvidia GPUs at NEXTDC, and Firmus raised US$2B for GPU capacity [FACT·M] [2][25][36]. They compete with Google for the "sovereign" story [HYPOTHESIS·M].
- **NZ AI Strategy (Jul 2025):** "light-touch", focused on adoption [FACT·H] [37].

## e. Regulation and data residency

**Caveat:** Australian government websites timed out during research, so ASSUMPTION items below are prior knowledge, not re-verified [1].

Where models process data — the most decision-relevant fact in this brief:

| Provider and model | Processing inside Australia? |
|---|---|
| Vertex AI: Gemini 3.5 Flash, Gemini 2.5 Flash (128k), text-embedding-004 | Yes, Sydney [FACT·H] [3] |
| Vertex AI: Gemini 4 family, Gemini 3.8 Flash, Gemini 2.5 Pro | No; Gemini 4 Argon has this commitment in the UK and Singapore [FACT·H] [3] |
| Vertex AI: Claude (all versions) | No; its only Asia-Pacific processing is in Singapore and Taiwan [FACT·H] [3] |
| Amazon Bedrock: Claude Opus 4.6, Sonnet 4.6, Sonnet 4.5, Haiku 4.5 | Yes, Sydney–Melbourne only [FACT·H] [4]; Auckland is a source region [FACT·M] [38] |
| Gemini Enterprise (seats; outside the consumption definition [39]) | Lists an Australian multi-region [FACT·M] [3] |

- **Health:** section 77 of the My Health Records Act requires My Health Record data to be held and processed in Australia [ASSUMPTION·M]. The Therapeutic Goods Administration likely regulates diagnostic AI as a medical device; scribes probably not [HYPOTHESIS·L].
- **Government:** hosting needs an Information Security Registered Assessors Program (IRAP) assessment and Hosting Certification Framework certification. AWS, Microsoft and Google hold IRAP PROTECTED assessments; certification tiers by provider are unverified [ASSUMPTION·L].
- **Finance:** the prudential regulator's standards CPS 230 and CPS 234 push third-party checks onto AI vendors to banks [ASSUMPTION·M].
- **Privacy:** automated-decision transparency duties start about Dec-2026 [ASSUMPTION·M]; a second reform bill was released in draft in Aug-2026 and is not yet in Parliament [FACT·M] [40]. NZ rules are principles-based [ASSUMPTION·M].

So what: a health or government startup needing frontier quality in-country can run Claude on Bedrock today, but only Flash-tier Gemini on Vertex AI [HYPOTHESIS·M].

[RECOMMENDATION] Ask product teams for Australian processing of frontier Gemini and Claude on Vertex AI. Meanwhile, sell Flash-tier in-country processing where it fits, and never offer non-resident models for data that must stay in Australia.

## f. Competitive dynamics

- **AWS** plans A$20B of Sydney and Melbourne data centres over 2025–2029 [FACT·H] [41], runs a live Auckland region [FACT·M] [38], and has the only in-country Claude [FACT·H] [4].
- **Microsoft** committed about A$5B to Australian data centres in 2023 [ASSUMPTION·M; stale, not re-verified].

Who wins startups today [HYPOTHESIS·M]: (1) AWS by default, through footprint, credits and in-country Claude; (2) OpenAI on mindshare and VCs; (3) Google on media workloads and cost-sensitive Flash inference [23][42]; (4) GPU providers on sovereign capacity. The research puts Google's share of AI-startup cloud spend at about 15% (10–25%) in AU and 10% (5–20%) in NZ — a judgement, not a measurement [ASSUMPTION·L] [1].

## g. Talent and developers

- One investor says AU applied AI talent costs 50–70% of US rates [FACT·L] [5].
- Founders start sooner: the median pre-seed company was 1.2 years old in Q3-2026 [FACT·M] [2].
- Canva and Atlassian alumni probably form the core founder pool [HYPOTHESIS·L]. No developer counts were found.

## h. Cross-border: US flips and billing

- About 25% of Blackbird's portfolio is US-headquartered [FACT·H] [29]; founders go offshore mainly for bigger rounds [FACT·H] [5].
- A US "flip" costs about US$30K and takes 4–6 weeks; the Australian company usually keeps the intellectual property [FACT·M] [31] (stale source).
- About 30% of top AU (range 20–40%) and NZ (15–50%) AI startups have a US legal HQ [ESTIMATE·L] [1][29]. Method: Blackbird's 25%, plus Relevance AI, Ivo and probably Sphere among about 15 names.
- Flipped companies probably contract through the US parent, so spend bills in North America while engineering stays local [HYPOTHESIS·M]. Google billing data is needed to confirm this.

[RECOMMENDATION] Agree in writing with North American coverage who covers and who gets credit for AU/NZ-founded, US-billed companies. Report them as a separate influence line, outside the JAPAC total, as the model's crediting rule requires [39].

## i. Google's current position

- Regions in Sydney and Melbourne; an NZ region announced in 2022 has no confirmed launch [FACT·H] [43] (stale source).
- The 2026 accelerator cohort has 14 AU/NZ AI startups; their Google Cloud use is undocumented [FACT·H] [44].
- Leonardo.Ai runs on Google Cloud inference clusters and Vertex AI [FACT·H] [23] (stale source). Canva uses Veo 3, reportedly via Vertex AI, and Canva design works in the Gemini app [FACT·M] [42][45].
- No public Gemini, Vertex AI or Tensor Processing Unit (TPU) customer was found among Heidi, Harrison.ai, Lorikeet or Relevance AI [FACT·M] [1].

## AUNZ questions

**1. Fewer startups, higher spend each, many US flips?** Yes on all three. AU deals fell 17% in 2025 and hit record lows in 2026 [FACT·H] [9][10]; NZ had seven AI deals in H2-2025 [FACT·M] [15]. AI rounds are larger and capital is concentrated (see a) [FACT·M] [2][5]. About 30% of top names have a US legal HQ [ESTIMATE·L] (see h).

**2. Vertical strengths and sovereignty.** Health is the deepest AI vertical (Heidi, Harrison.ai, Optain) [HYPOTHESIS·M]; biotech and medtech led 2025 deal count [FACT·H] [5]. Design and media, customer-service agents and legal are next [HYPOTHESIS·M]; developer tools are small (A$71M in 2025) [FACT·H] [5]. Health and government need in-country processing [ASSUMPTION·M], which today favours Bedrock for Claude and limits Google to Flash-tier Gemini [FACT·H] [3][4].

**3. Boundary with strategic coverage (proposal).** A company moves to strategic coverage if any of these hold: ARR of US$100M or more; cloud spend of US$5M or more a year across all providers; a public listing; or an HQ outside AU/NZ, which routes it to that region [ASSUMPTION·M] [1]. The model estimates Heidi's current AI spend at about US$15M a year across all providers [ESTIMATE·L] [39]. If most of that is cloud spend, Heidi is already above the trigger, although the research calls it borderline.

| Coverage | Companies |
|---|---|
| Above the threshold | Canva (with Leonardo.Ai), Atlassian, Xero, SafetyCulture, Employment Hero, Culture Amp, Linktree, Rokt; Immutable to verify [ASSUMPTION·M] |
| Route to Singapore | Airwallex [FACT·M] [14] |
| Borderline: startup coverage with a spend trigger | Heidi, Harrison.ai, Halter; Ivo (to North America if US-billed) [ASSUMPTION·M] |
| Exclude: competitor, not customer | Firmus [FACT·M] [2] |

[RECOMMENDATION] Decide Heidi's coverage now, on measured spend.

**4. Willingness to pay versus the US.** About 0.7 (0.55–0.85) for AU and 0.65 (0.5–0.8) for NZ, US = 1 [ESTIMATE·L] [1]. AU Series A rounds of A$15–18.6M equal about US$10–13M [FACT·M] [5][10]. But scaled leads sell into the US [FACT·H] [17][18], so their spend per inference probably nears US levels [HYPOTHESIS·M].

**5. Google's real strengths and weaknesses.** Strengths: Gemini and Veo in AU's top consumer AI products [FACT·H] [23][42], Flash-tier residency [FACT·H] [3] and the accelerator [FACT·H] [44]. Weaknesses: no frontier-model residency, OpenAI's VC channel and no confirmed NZ region [FACT·H] [3][6][43]; AWS is engineers' default [HYPOTHESIS·M].

[RECOMMENDATION] In likely order of speed: (1) Australian processing for frontier Gemini and Claude on Vertex AI; (2) a credits programme run with AU/NZ VCs; (3) inference offers for media and health-scribe workloads that meet residency rules.

## What the model assumes for AUNZ

The model starts from a placeholder share of today's US$200M book and adds new customers by cohort [7][39].

| Parameter | AU (cons / base / aggr) | NZ (cons / base / aggr) | Label | Conf. | Source / method |
|---|---|---|---|---|---|
| Share of today's US$200M book | 16% (all) | 1% (all) | INPUT placeholder | L | Google-internal; not data |
| AI startups at pre-seed–Series A, last 24 months | 205 / 270 / 345 | 10 / 18 / 33 | ESTIMATE | L | AU: ~410 AI deals ÷ 1.15 repeat raises; NZ: from 7 deals [1] |
| New pre-seed–Series A per year | 100 / 135 / 170 | 5 / 9 / 16 | ESTIMATE | L | [1] |
| AI startups at Series B–D, last 24 months | 45 / 70 / 95 | 1 / 2 / 5 | ESTIMATE | L | AU includes Firmus; NZ is Ivo and Halter [1] |
| New Series B–D per year | 22 / 35 / 48 | 0.5 / 1 / 2.5 | ESTIMATE | L | [1] |
| Formation growth per year | 0% / 3% / 8% | 3% (all) | AU ESTIMATE; NZ ASSUMPTION | L | Deals −17% in 2025; AI share rising |
| Spend level vs US | 0.6 / 0.7 / 0.85 | 0.5 / 0.65 / 0.8 | ESTIMATE | L | Question 4 |
| Eligibility for Google AI | 0.9 (all) | 1.0 (all) | AU ESTIMATE; NZ ASSUMPTION | AU M; NZ L | AU: Flash-only residency. NZ: no method recorded |
| Win-rate modifier vs JAPAC average | 0.7 / 0.8 / 0.9 | 0.7 (all) | ESTIMATE | L | OpenAI VC channel; Bedrock Claude; AWS Auckland |
| Coverage modifier | 1.0 (all) | 0.5 (all) | ASSUMPTION | L | No method recorded |
| Spend billed outside JAPAC | 30% (all) | 30% (all) | ESTIMATE | L | Section h; research ranges not carried into scenarios |
| Of that, engineering in region | 60% (all) | 50% (all) | AU ESTIMATE; NZ ASSUMPTION | L | Engineering-location rule only |
| Local language; token premium | 0%; 1.0× | 0%; 1.0× | FACT | H | English |

Named leads (ESTIMATE·L; spend is annual AI spend across all providers, from ARR × inference share where ARR is public) [7][39]:

| Lead | Cohort | Current spend, US$m/yr | FY2029 spend, cons / base / aggr | Google win chance, cons / base / aggr | FY2029 counted, base: billing / founder origin, US$m |
|---|---|---|---|---|---|
| Heidi | Breakout; flagged as crossing threshold | 15 | 30 / 50 / 80 | 10% / 20% / 30% | 3.5 / 3.5 |
| Harrison.ai | Breakout | 4 | 8 / 15 / 25 | 10% / 20% / 30% | 0.9 / 0.9 |
| Lorikeet | Distribution platform | 2 | 5 / 10 / 20 | 10% / 20% / 30% | 0.5 / 0.5 |
| Relevance AI | Billed outside JAPAC | 4 | 10 / 20 / 35 | 10% / 15% / 25% | 0.0 / 0.72 |
| Sphere | Breakout | 1 | 2 / 5 / 10 | 15% / 25% / 35% | 0.31 / 0.31 |
| Ivo (NZ) | Billed outside JAPAC | 2 | 5 / 10 / 20 | 5% / 10% / 20% | 0.0 / 0.24 |

Run rate at exit FY2029, US$m [ESTIMATE·L] [7]:

| Region and attribution | Cons | Base | Aggr |
|---|---|---|---|
| AU, billing country (default) | 57.6 | 157.8 | 518.4 |
| AU, founder origin (R3) | 58.2 | 168.6 | 627.1 |
| NZ, billing country (default) | 3.4 | 8.0 | 21.8 |
| NZ, founder origin (R3) | 3.5 | 8.4 | 26.3 |

**What drives it [ESTIMATE·L] [7][8].** AU starts from a placeholder US$32.0M (NZ US$2.0M); in the base case about US$113M of AU's US$157.8M is that book growing, new customers add about US$39M (mostly Series B–D scaleups, US$25M; only the ~70% of founder-counted startups that bill in AU count here) and named leads about US$5M. Founder-origin counting adds US$11M in base and about US$109M in aggressive, almost all from the allowance for unnamed US-billed flips. NZ is about 89% placeholder book, so its result reflects an input, not a finding.

## Thin data and gaps

- **NZ is thin:** no quarterly AI series, offshore-led rounds excluded, and model inputs built from seven deals [FACT·H] [15][16].
- **AU regulation** items are ASSUMPTION because government sites timed out [1].
- **Not public:** model and cloud choices of Heidi, Harrison.ai (cloud), Lorikeet, Relevance AI and Sphere [FACT·M] [1].
- **Conflicting totals:** AU 2025 is A$5.1B or A$5.4B [5][9]; Q3-2026 is A$4.2B in the Forbes text but A$1.7B in its summary box, and $3.1B in Dealroom [FACT·M] [2][13].
- **Unverified:** Halter's 2026 round, eleven startup leads, thirteen AU/NZ VC funds, Google's NZ region status, Microsoft's post-2023 investment.
- **No source:** failure rates, developer counts, and where flipped startups bill.
- **Scope leaks:** the AU Series B–D count includes Firmus; the NZ count includes Ivo, also a named US-billed lead, and Halter, which is AI-enabled with an unverified round [FACT·H] [1][39].

## Sources

1. Stage A AUNZ research file (aunz.md and aunz.json): estimates, methods and gaps. This analysis. src/lib/japac-startups/research/aunz.md · 2026-12-04
2. "Firmus absorbed 70% Australian startup funding before attempted IPO". Forbes Australia. https://www.forbes.com.au/news/entrepreneurs/firmus-absorbed-70-startup-funding-before-ipo/ · 2026-10-12
3. Vertex AI data residency (ML-processing tables), last updated 2026-12-04; and Gemini Enterprise locations, https://docs.cloud.google.com/gemini/enterprise/docs/locations (accessed 2026-12-04, undated). Google Cloud documentation. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency · 2026-12-04
4. "Introducing Amazon Bedrock cross-Region inference for Claude Sonnet 4.5 and Haiku 4.5 in Japan and Australia". AWS Machine Learning Blog. https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-cross-region-inference-for-claude-sonnet-4-5-and-haiku-4-5-in-japan-and-australia · ~2025-10-31
5. State of Australian Startup Funding 2025 (report). Cut Through Venture & Folklore Ventures. https://2025.australianstartupfunding.com/ · ~2026-02-03
6. "OpenAI for Australia". OpenAI. https://openai.com/global-affairs/openai-for-australia/ · 2025-12-04
7. Stage A model results (summary.json): variants default (billing country), R3 (founder origin), graduates_leave. This analysis. src/lib/japac-startups/model/summary.json · 2026-12-04
8. Stage A model code (model.py), run on params.json to split AU and NZ results by cohort. This analysis. scripts/japac-startups/model.py · run 2026-12-04
9. "AI hides a drop in startup investments in 2025 as funding rose to $5.1 billion". Startup Daily. https://www.startupdaily.net/topic/venture-capital/ai-hides-a-drop-in-startup-investments-in-2025-as-funding-rose-to-5-1-billion/ · 2026-02-03
10. "AI made founding a startup easier than ever – but VC data shows funding is getting harder". Forbes Australia. https://www.forbes.com.au/news/entrepreneurs/ai-made-founding-a-startup-easier-than-ever-but-vc-data-shows-funding-is-getting-harder/ · 2026-07-23
11. "Q1 funding rebounds as AI leads and sovereign risk weighs on investors' minds". Capital Brief. https://www.capitalbrief.com/briefing/q1-funding-rebounds-as-ai-leads-and-sovereign-risk-weighs-on-investors-minds-03a37365-bdf7-4f19-98c2-357e0bfc8454/ · 2025-04-15 · **stale**
12. "Australian start-up funding rebounds to over $1 billion across Q3". Forbes Australia. https://www.forbes.com.au/news/investing/australian-start-up-funding-rebounds-to-over-1-billion-across-q3/ · 2025-10-15
13. Australia deep-dive (search snippet only). Dealroom. https://dealroom.co/deep-dives/australia/ · ~2026-10; date not verified
14. "Singapore-based Airwallex props up Australian startup data in Q2 as deal count falls" (headline only). Business News Australia. https://www.businessnewsaustralia.com/articles/airwallex-props-up-australian-startup-data-in-q2-as-deal-count-falls.html · date not verified
15. Report on the NZGCP/AANZ Young Company Finance Autumn 2026 data. B2B News NZ. https://b2bnews.co.nz/?p=73884 · 2026-04-29
16. "Start-ups need more support". University of Auckland. https://www.auckland.ac.nz/en/news/2026/05/26/start-ups-need-more-support.html · 2026-05-26
17. "AI contract review firm Ivo raises $82m Series B". Forbes Australia. https://www.forbes.com.au/news/entrepreneurs/ai-contract-review-firm-ivo-raises-82m-series-b/ · 2026-01-21
18. "Heidi raises $340M to expand clinical AI into supervised agentic workflows". HLTH. https://hlth.com/insights/news/heidi-raises-340m-to-expand-clinical-ai-into-supervised-agentic-workflows · 2026-09-23
19. Heidi Health company profile (ARR estimate as of Mar-2026; third-party estimate). Sacra. https://sacra.com/c/heidi-health/ · accessed 2026-12-04; publication date not shown
20. "Australian healthtech startup Harrison.ai scores $112M Series C". TechCrunch. https://techcrunch.com/2025/02/11/australian-healthtech-startup-harrison-ai-scores-112m-series-c · 2025-02-11 · **stale**
21. "Lorikeet raises $35 million USD Series A…". PR Newswire. https://www.prnewswire.com/apac/news-releases/lorikeet-raises-35-million-usd-series-a-to-deliver-ai-powered-universal-customer-concierges-able-to-solve-real-challenges-not-just-chatbots-302522834.html · 2025-08-06
22. "Relevance AI raises $24M Series B to help anyone build teams of AI agents". TechCrunch. https://techcrunch.com/2025/05/06/relevance-ai-raises-24m-series-b-to-help-anyone-build-teams-of-ai-agents/ · 2025-05-06 · **stale**
23. "Leonardo.AI Selects Google Cloud to Scale AI Image Generation Amid Booming User Growth". Google Cloud Press Corner. https://www.googlecloudpresscorner.com/2025-01-13-Leonardo-AI-Selects-Google-Cloud-to-Scale-AI-Image-Generation-Amid-Booming-User-Growth · 2025-01-13 · **stale**
24. "Ideally raises $13.4 million". AdNews. https://www.adnews.com.au/news/ideally-raises-13-4-million · 2026-04
25. "Maincode announces $30 million investment to build Australia's most advanced AI factory, powered by AMD". iTWire. https://itwire.com/business-it-news/data/maincode-announces-$30-million-investment-to-build-australia's-most-advanced-ai-factory,-powered-by-amd.html · 2025; exact date not verified · possibly stale
26. "Maincode debuts Matilda AI after ditching 'sovereign' label". ACS Information Age. https://ia.acs.org.au/article/2025/maincode-debuts-matilda-ai-after-ditching--sovereign--label.html · 2025; exact date not verified · possibly stale
27. "New Zealand AI startup Sterling raises NZ$3.8m in Blackbird-led round". Crowdfund Insider. https://www.crowdfundinsider.com/2026/08/297583-new-zealand-ai-startup-sterling-raises-nz3-8m-in-blackbird-led-round/ · 2026-08
28. "Soul Machines owes $19.5m in receivership". NBR. https://www.nbr.co.nz/tech/soul-machines-owes-19-5m-in-receivership · 2026-02 (receivers appointed 2026-02-05)
29. "Blackbird closes record $1.05B sixth fund, grows cautious on AI". Dealroom. https://dealroom.co/news/145227-blackbird-closes-record-1-05b-sixth-fund-grows-cautious-on-ai/ · 2026-08-16
30. "Square Peg raises over $1 billion for new funds amid AI bonanza". Forbes Australia. https://www.forbes.com.au/news/investing/square-peg-raises-over-1-billion-for-new-funds-amid-ai-bonanza/ · 2026-10-08
31. "Aussie startups: the Delaware flip-up". AirTree. https://airtree.vc/open-source-vc/aussie-startups-delaware-flip-up · last reviewed 2024-05-20 · **stale**
32. "Australia introduces a National AI Plan: four things leaders need to know". MinterEllison. https://www.minterellison.com/insights/2025/12/australia-introduces-a-national-ai-plan-four-things-leaders-need-to-know · 2025-12-03
33. "NEXTDC to build AI campus and GPU supercluster in Sydney". iTnews. https://www.itnews.com.au/news/nextdc-to-build-ai-campus-and-gpu-supercluster-in-sydney-622380 · 2025-12-08
34. "Sydney: our fourth office in Asia-Pacific". Anthropic. https://www.anthropic.com/news/sydney-fourth-office-asia-pacific · 2026-03-10
35. "Theo Hourmouzis, General Manager, Australia and New Zealand". Anthropic. https://www.anthropic.com/news/theo-hourmouzis-general-manager-australia-new-zealand · 2026-04-27
36. Sovereign Australia AI copyright fund and GPU order. Business News Australia. https://www.businessnewsaustralia.com/articles/sovereign-australia-ai-copyright-fund-to-train-models.html · 2025–26; date not verified
37. "Government unveils its first-ever national artificial intelligence strategy". RNZ. https://www.rnz.co.nz/news/top/566320/government-unveils-its-first-ever-national-artificial-intelligence-strategy · 2025-07-08
38. "Run generative AI inference with Amazon Bedrock in Asia Pacific (New Zealand)". AWS Machine Learning Blog. https://aws.amazon.com/blogs/machine-learning/run-generative-ai-inference-with-amazon-bedrock-in-asia-pacific-new-zealand/ · 2026; date not verified
39. Stage A model parameters and named watchlist (params.json). This analysis. src/lib/japac-startups/model/params.json · 2026-12-04
40. "The draft tranche 2 Privacy Act reforms: what's there, what's new and what's missing". HSF Kramer. https://www.hsfkramer.com/en_US/insights/2026-09/the-draft-tranche-2-privacy-act-reforms-whats-there-whats-new-and-whats-missing · 2026-09
41. "AWS to expand data centres in Sydney and Melbourne". iTnews. https://www.itnews.com.au/news/aws-to-expand-data-centres-in-sydney-and-melbourne-617878 · 2025-06-16
42. "Google's Veo 3 video model is now live in Canva". Tom's Guide. https://www.tomsguide.com/ai/googles-veo-3-video-model-is-now-live-in-canva-heres-how-to-try-it · 2025; exact date not verified · possibly stale
43. "Google Cloud Announces First Cloud Region in New Zealand". Google Cloud Press Corner. https://www.googlecloudpresscorner.com/2022-08-09-Google-Cloud-Announces-First-Cloud-Region-in-New-Zealand · 2022-08-09 · **stale**
44. "Google for Startups Accelerator: introducing our 2026 Australia & New Zealand AI cohort". Google Australia blog. https://blog.google/intl/en-au/company-news/google-for-startups-accelerator-introducing-our-2026-australia-new-zealand-ai-cohort/ · 2026-08-31
45. Canva integration in the Gemini app. Fast Company. https://www.fastcompany.com/91545081/canva-gemini-integration · 2026; exact date not verified (page returned 403; claim from search snippet)
