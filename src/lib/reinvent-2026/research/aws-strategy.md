# AWS AI strategy and economic architecture

**Brief id:** `aws-strategy` · **As of:** 2026-12-05 · **Scope:** public evidence only (filings, earnings releases, transcripts, company announcements, press and analyst excerpts). Nothing here comes from Google- or AWS-internal data.

**Labels** (see `SCHEMA.md`): FACT · AWS-CLAIM · OTHER-CLAIM · INDEPENDENT · ESTIMATE (method shown) · HYPOTHESIS. Each is paired with a confidence of H, M or L.

**Method note.** Primary sources were read where they could be: Amazon IR releases, the Q3 2026 10-Q on SEC EDGAR, and the Anthropic, OpenAI and Microsoft announcement pages. Quotes from earnings calls come from third-party transcripts. Motley Fool transcripts are machine-assisted. The Q3 2026 transcript on iTiger is an AI-assisted translation, so its wording is approximate and those quotes carry confidence M. The web-search budget ran out part-way through the work. Later items were checked by fetching known primary URLs directly, and every point that could not be checked is listed under Gaps.

---

## 0. Summary: what the evidence says AWS is doing

1. **AWS has re-accelerated, but it is still losing share.** AWS growth rose from 17% in Q1 2025 to 39% in Q3 2026, the sixth straight quarter of acceleration [1][6][16]. Over the same period the overall market grew faster: Synergy puts Q3 2026 market growth at +55%, with AWS share at 26%, down from 28% in Q1 2026 [30][31]. Both the "AWS is behind" story of 2025 and the "AWS is re-accelerating" story of 2026 are true at the same time. (FACT/INDEPENDENT, H)
2. **AWS is converting frontier-lab demand into long-dated backlog that its own equity stakes help secure.** Amazon has put $18B into Anthropic and $50B into OpenAI. In return each lab committed more than $100B in additional AWS spend, and each commitment includes Trainium capacity: up to 5 GW for Anthropic and about 2 GW for OpenAI [5][21][23]. Remaining performance obligations (RPO) went from $189B to about $578B in six quarters, with a weighted-average remaining life of 6.1 years [5][17]. (FACT, H)
3. **Trainium is the central bet.** It serves "the majority" of Bedrock traffic [24][27]. Trainium revenue commitments exceeded $225B (Q1 2026) [10]. AWS has said it will start selling Trainium outside AWS by the end of 2027 [3]. (AWS-CLAIM/FACT, M–H)
4. **Bedrock is run as a model-neutral token marketplace, and Amazon's own models are a sideshow.** Bedrock now carries Anthropic, OpenAI (GPT-6 family), SpaceXAI Grok, Gemma, Kimi, GLM and others [1][6]. Nova has dropped out of earnings materials. AWS's newest first-party model, Ergo, was launched as a low-cost open-weight model that showcases Trainium [24][26][27]. (FACT/HYPOTHESIS, M)
5. **AWS is betting on agent governance and trust as its differentiator,** for example AgentCore, IAM for agents, Greenlight, Bedrock Gateway, Continuum, Zero Operator Access and AI Factories on-premises. Much of this is still in preview [27][28][29]. (FACT, H)

---

## 1. Financials

### 1.1 AWS by quarter

| Quarter (reported) | AWS revenue | YoY | AWS op. income (margin) | Backlog / RPO | Amazon cash capex (qtr) | Notes |
|---|---|---|---|---|---|---|
| Q1 2025 (2025-05-01) | $29.3B | +17% | $11.5B (39.5%) | $189B | — | [16][17] |
| Q2 2025 (2025-07-31) | $30.9B | +17.5% | $10.2B (32.9%) | $195B | PP&E purchases $32.2B | [18][17] |
| Q3 2025 (2025-10-30) | $33.0B | +20.2% | $11.4B (34.6%) | $200B | $34.2B; FY25 guide ~$125B | 3.8 GW of power added over the trailing 12 months; $9.5B pre-tax Anthropic gain [19][13] |
| Q4 2025 (2026-02-05) | $35.6B | +24% | $12.5B (35.1%) | $244B (+40% YoY) | FY26 guide ~$200B | FY25 AWS revenue $128.7B, op. income $45.6B [11][12] |
| Q1 2026 (2026-04-29) | $37.6B | +28% | $14.2B (37.8%) | $364B (excludes the Anthropic deal) | $43.2B | $16.8B pre-tax Anthropic gain [9][10] |
| Q2 2026 (2026-07-30) | $42.2B | +36.7% | $16.6B (39.3%) | $496B (triple-digit YoY) | $53.1B; FY26 guide raised to ~$220B | $53.4B non-operating income, "primarily" Anthropic [6][7] |
| Q3 2026 (2026-10-29) | $46.0B | +39.3% | $17.8B (38.7%) | ~$578B (RPO, 6.1-yr weighted life) | $75.9B (PP&E purchases $77.3B) | $184B run-rate; AWS projects >40% growth in both 2027 and 2028 [1][2][3][5] |

Labels: FACT, H for revenue, operating income and RPO, which come from releases and the 10-Q. Backlog figures for Q1–Q2 2025 come from secondary reporting of the calls (FACT, M). Margins are ESTIMATE (operating income ÷ revenue).

**Capex and cash.**
- Amazon's 2026 cash capex guidance rose from about $200B (February 2026) to about $220B (July 2026) [12][7]. Jassy said 2027 capex will "increase significantly further" [3]. (FACT, H)
- Purchases of property and equipment for the first nine months of 2026 were $175.7B, against $92.3B a year earlier [5]. (FACT, H)
- Trailing-twelve-month free cash flow went from +$11.2B (Q4 2025) to −$7.6B (Q2 2026) to −$42.4B (Q3 2026) [11][6][1]. (FACT, H)
- The 10-Q shows $883.6B of total commitments, including $164.9B of leases not yet commenced. It also discloses a loan facility of up to about $80B for technology-infrastructure purchases, available from Q1 2027 to Q3 2028 [5]. (FACT, H)
- ESTIMATE: Q1–Q3 2026 cash capex totals $172.2B (43.2 + 53.1 + 75.9). Guidance of "approximately $220B" therefore implies roughly $48B in Q4 2026, a step down from Q3. Either Q4 spend falls or the guidance is conservative. (M)

**Capacity and power.**
- AWS added 3.8 GW of power in the 12 months to Q3 2025 and 1.2 GW in Q4 2025 alone [13][12]. (AWS-CLAIM, H)
- Jassy plans to double 2025 power capacity by the end of 2027 [7]. (AWS-CLAIM, H)
- In both Q2 2026 and Q3 2026 Jassy said demand exceeds capacity in 2026 and will in 2027 as well [7][3]. (AWS-CLAIM, H)

**AI and chip run-rates.** The figures below overlap and should not be added together.
- Custom-chips business (Graviton, Trainium, plus Nitro per Amazon's December 2026 definition): more than $10B run-rate in Q4 2025, more than $20B in Q1 2026 and more than $25B in Q2 2026, growing at triple-digit rates [12][10][7][24]. (AWS-CLAIM, H)
- In Q1 2026 Jassy said the chips business would be worth "$50 billion" as a standalone business [10]. (AWS-CLAIM, M)
- AWS's AI revenue run-rate passed $25B in Q2 2026, the first absolute AI figure Amazon has disclosed [7][8]. (AWS-CLAIM, H)
- Inference is "more than half" of AWS AI revenue, per Q3 2026 [3]. (AWS-CLAIM, M)
- AI margins are "still lower than the core business" but improving, per Q3 2026 [3]. (AWS-CLAIM, M)
- Bedrock milestones:
  - Q4 2025: a "multibillion-dollar" run-rate, with customer spend up 60% quarter-on-quarter [12].
  - Q1 2026: spend up 170% quarter-on-quarter; Bedrock processed more tokens in the quarter than in all prior years combined [9][10].
  - Q3 2026: Fortune 500 Bedrock spend up about 7x year-on-year and tokens up about 17x [1].
  - Jassy says Bedrock could become "a pillar business comparable in scale to EC2" [3].
  - (AWS-CLAIM, H for the metrics, M for the quote)

### 1.2 Microsoft and Google context (brief)

| Metric | Microsoft | Google Cloud |
|---|---|---|
| Growth | Azure +39% (Dec-2025 quarter) [32]; +43% (Jun-2026) [33]; +48% (Sep-2026) [34] | +34% (Q3 2025) [35]; +82% (Q2 2026) [36]; **+103% to $30.7B, op. income $11.1B** (Q3 2026) [37][38] |
| Backlog | Commercial RPO $625B (+110%) Dec-2025 [32]; $678B (+84%) Jun-2026 [33]; $677B (+73%) Sep-2026 [34] | $155B (Q3 2025) [35]; $240B (Q4 2025) [30a]; **$561B** (Q3 2026), >55% to be recognized within 2 years [38] |
| Capex | — | Alphabet 2026 guidance $195–205B [38] |

- **Comparability (INDEPENDENT, H).** The three backlog measures are defined differently:
  - Microsoft's commercial RPO includes Microsoft 365 and OpenAI's incremental $250B Azure commitment [40].
  - Google Cloud includes Workspace and TPU-system sales. Pichai cited "strong demand for our TPU systems" [37].
  - Amazon's RPO is company-wide, though "primarily" AWS [5].
- **Scale gap (ESTIMATE, M).** In Q3 2026 Google Cloud revenue was about 67% of AWS's ($30.7B ÷ $46.0B), up from about 46% a year earlier ($15.16B ÷ $33.0B).

### 1.3 Market-share estimates

| Source (period, published) | AWS | Microsoft | Google | Market |
|---|---|---|---|---|
| Synergy/TechInsights (Q3 2026, 2026-10-30) [30] | 26% | 19% | 16% | $167.7B, +55% YoY. AI-specific services are about one-third of the market. Neoclouds are gaining. SpaceX entered the top 10. |
| Synergy (Q1 2026, via Statista) [31] | 28% | 21% | 14% | $129B, +35% |
| Omdia (Q4 2025, 2026-03-26) [30a] | 32% | 22% | 12% | $110.9B, +29% |
| Gartner IaaS (CY2024, 2025-08-06) [39] | 37.7% | 23.9% | 9.0% | $171.8B. The CY2025 report (2026-04-23) is paywalled. |

Label: INDEPENDENT. Confidence is H for Synergy Q3 and Omdia, and M for the Synergy Q1 figure, which comes via Statista.

---

## 2. Leadership statements (dated)

**Andy Jassy, Amazon CEO**
- 2025-06-17, memo to staff [41]: "There will be billions of these agents, across every company and in every imaginable field." In the same memo he said generative AI "will reduce our total corporate workforce" over the next few years. (FACT that he said it, H)
- 2025-10-30, Q3 2025 call [13]: "AWS is growing at a pace we haven't seen since 2022" and "You're going to see us continue to be very aggressive in investing in capacity." (FACT, H)
- 2026-04-09, 2025 shareholder letter [42]:
  - "We're not investing approximately $200 billion in capex in 2026 on a hunch."
  - "At scale, we expect Trainium will save us tens of billions of capex dollars per year."
  - "it's quite possible we'll sell racks of them to third parties."
  - Bedrock "runs most of its inference on Trainium."
  - "we still have capacity constraints that yield unserved demand."
  - "85% of global IT spend remains on-premises."
  - (FACT that he said it, H. The claims themselves are AWS-CLAIM.)
- 2026-04-29, Q1 2026 call [10]:
  - "over $225 billion in revenue commitments for Trainium."
  - Trainium2 has "about 30% better price performance than comparable GPUs and is largely sold out."
  - Trainium3 is "nearly fully subscribed."
  - "much of Trainium4 … has already been reserved."
  - On NVIDIA: AWS will "continue to order substantial quantities."
  - (AWS-CLAIM, M because the transcript is machine-assisted)
- 2026-07-30, Q2 2026 call [7]:
  - "we will still not have enough capacity to meet all the demand we have in 2026 … also be true in 2027."
  - Servers and networking take "a little less than three years to break even" and have a useful life of "at least five to six years."
  - Jassy says the AI business is following "the same type of margin trajectory" as core AWS.
  - (AWS-CLAIM, M)
- 2026-10-29, Q3 2026 call and release [1][3]:
  - AWS projects ">40%" growth in 2027 and 2028, citing "relatively clear visibility into demand for the next eight to ten quarters."
  - "we plan to begin external sales of Trainium by the end of 2027."
  - Owned or long-term-leased capacity carries "about 3,500 basis points better operating margins" than colocation or neocloud capacity.
  - Customers "saved over $2 billion in the third quarter alone" by using custom chips.
  - "There has never been a trillion dollar revenue business, and we may have two of them in the next 5-10 years."
  - Implicitly contrasting AWS with Google's external TPU sales: "Our current approach differs from another company facing the same choice."
  - (AWS-CLAIM, M because of the translation)

**Matt Garman, AWS CEO**
- 2025-11-03 [20]: on the $38B OpenAI deal, AWS infrastructure "will serve as a backbone for their AI ambitions." (FACT, H)
- re:Invent 2025, as reported 2025-12-05 [43]: "I believe that the advent of AI agents has brought us to an inflection point in AI's trajectory." He acknowledged that enterprises have not yet seen a return on their AI investment. (FACT, H)
- re:Invent 2026 keynote, 2026-12-01 [27]:
  - "Trainium powers the majority of customer usage in Amazon Bedrock."
  - "over 300,000 customers are using Bedrock."
  - Bedrock is "the fastest growing multi-billion dollar service in the history of AWS."
  - Trainium3 delivers "more than 2x" tokens per dollar compared with GB300.
  - Trainium4 delivers "10 times higher FP4 compute," with UltraServers in H2 2027.
  - AWS plans "2 million more NVIDIA GPUs over the next two years."
  - On data isolation: "Promises simply aren't good enough."
  - (AWS-CLAIM, M because the transcript is third-party)
- 2026-07-15 [44]: on Dave Brown's departure, AWS "has never been in a stronger position." (FACT, M)

**On Amazon's own models.** Nova was launched by Rohit Prasad as SVP of AGI on 2024-12-03 [45] (stale, historical). On 2025-12-17 Jassy moved Nova, AGI research, custom silicon and quantum into one organization under Peter DeSantis, reporting directly to him. Prasad left at the end of 2025, and Pieter Abbeel took over frontier-model research [46]. (FACT, H) Nova is not mentioned in the Q2 or Q3 2026 releases [6][1]. Amazon's 2025 shareholder letter does not mention Nova [42]. (FACT, H)

---

## 3. Anthropic

**Amazon's investments and how they are carried** (Q3 2026 10-Q [5], FACT H unless noted)
- Convertible notes: $8.0B invested between Q3 2023 and Q4 2025. Estimated fair value was **$45.8B at 2025-12-31 and $146.2B at 2026-09-30**. The unrealized gain of $140.3B sits in other comprehensive income (AOCI), not in net income.
- Nonvoting preferred stock (164M shares): carrying value was $14.8B at 2025-12-31 and **$92.5B** at 2026-09-30.
- Q2 2026: Amazon invested $5.0B in Series G preferred and $5.0B in Series H. The Series H draw cut the milestone-linked facility from $20B to $15B. The facility expires 30 months after an Anthropic liquidity event.
- Ownership cap of 12%, which Amazon can waive. Uncapped, the notes would convert into about 184M preferred shares. On an IPO, the notes convert into N-class nonvoting common stock. Each preferred share converts into 10 common shares.
- Amazon's commercial agreement with Anthropic includes "obligations tied to AWS chip performance."
- Gains booked in the income statement: $9.5B pre-tax in Q3 2025 [19], $16.8B in Q1 2026 [9], and $53.4B of non-operating income in Q2 2026, "primarily" Anthropic [6]. Q3 2026 non-operating income was −$1.2B [1].
- ESTIMATE: the carrying value at 2026-09-30 was **$238.7B** ($146.2B + $92.5B) against **$18.0B** invested ($8B + $10B). (H)
- ESTIMATE: at Anthropic's IPO price of $83 (2026-11-18) [47], (164M + 184M preferred) × 10 × $83 ≈ **$289B** before the cap and lock-up. This assumes the 10:1 ratio applies to all of the position and ignores the 12% cap. The Q4 2026 gain is therefore likely to be large. (L–M)

**The 2026 compute agreement** (2026-04-20) [21][22]
- Anthropic commits more than $100B over 10 years to AWS. It secures up to 5 GW of capacity, covering Graviton and Trainium2 through Trainium4, with an option on later generations. "Nearly 1 GW" of Trainium2 and Trainium3 is due by the end of 2026. (FACT, H)
- Amazon invested $5B immediately, with up to $20B more "tied to certain commercial milestones." (FACT, H)
- A "Claude Platform on AWS" (Anthropic-native console, AWS billing) was "coming soon." Its status at 2026-12-05 was not verified. (FACT, H)
- Anthropic's run-rate revenue exceeded $30B, up from about $9B at the end of 2025. (OTHER-CLAIM, H)
- Amazon's Q1 2026 backlog of $364B excluded this deal [10].

**Project Rainier**
- About 500,000 Trainium2 chips across several US sites, including St. Joseph County, Indiana. Claude was expected to run on more than 1M Trainium2 chips by the end of 2025 [48]. (AWS-CLAIM, H)
- Anthropic said in April 2026 that it uses "over one million Trainium2" chips [21]. (OTHER-CLAIM, H)
- AWS had landed 1.4M Trainium2 chips in total by Q4 2025 [12]. (AWS-CLAIM, H)

**Anthropic's moves to other clouds**
- 2025-10-23, Google: up to 1M TPUs, "well over a gigawatt" in 2026, "worth tens of billions of dollars." Anthropic called Amazon "our primary training partner and cloud provider" [49]. (FACT, H)
- 2025-11-18, Microsoft and NVIDIA: Anthropic committed $30B to Azure compute, with additional capacity up to 1 GW. NVIDIA will invest up to $10B and Microsoft up to $5B. Claude comes to Foundry and Copilot. The announcement does not mention Amazon [50]. (FACT, H)
- 2026-04-06, Google/Broadcom: "multiple gigawatts" of next-generation TPU capacity, starting in 2027. Anthropic reaffirmed that "Amazon remains our primary cloud provider and training partner." It trains and serves on Trainium, TPUs and NVIDIA GPUs, and says Claude is "the only frontier AI model available … on all three" of the largest clouds [51]. (FACT/OTHER-CLAIM, H)
- 2026-10-26 to 2026-11-20, IPO: Anthropic filed its S-1, priced at $83 and listed on Nasdaq as "ANT," selling 1.127B shares including the option. ESTIMATE: about $93.5B gross (1.127B × $83). [47][52] (FACT, H; the estimate is H)

**How Anthropic's compute is split**
- No public figure was found. SemiAnalysis said in September 2025 that "most of Anthropic's inference is believed to run on Google Cloud" [53]. (INDEPENDENT, L–M)
- Committed new capacity, as announced:
  - AWS: up to 5 GW, ramping from 2026.
  - Google: more than 1 GW in 2026 plus "multiple GW" from 2027.
  - Azure: up to 1 GW.
  - HYPOTHESIS: AWS's share of Anthropic's incremental compute in 2027–2030 is roughly 40–60%. It cannot be pinned down without the S-1 commitments table (see Gaps).

**Claude on each cloud**
- Claude Opus 5.5 (2026-09-22) and Fable 5.2 (2026-11-09) were available "today on all platforms, including Amazon Web Services, Google Cloud, and Microsoft Azure" [54][55]. Same-day parity is now the norm. (FACT, H)
- The Fable 5.2 fast mode was listed for the Claude Platform, Google Cloud and Microsoft Foundry, but not AWS [55]. (FACT as stated on the page, M)
- Claude Mythos Preview was in gated research preview on Bedrock as of Q1 2026 [9]. (FACT, H)
- AWS-specific items from re:Invent 2026: Claude through Bedrock on AWS AI Factories running in customers' own data centers ("for the first time"), and Claude Managed Agents for Bedrock in preview [56]. Named customers were only "exploring" these. (FACT, H for the announcement; exclusivity unknown)

**Anthropic revenue through Bedrock**
- SemiAnalysis (2026-05-27, public section) [57] estimates Bedrock at about a $5.5B run-rate in Q1 2026, with 80–90%+ of customers using Anthropic models. It puts Bedrock at about 37% of AWS AI revenue, up from 9% in Q1 2025.
- In SemiAnalysis's reading of the deal structure, Anthropic is the seller of record. AWS earns a flat infrastructure fee plus a revenue share, with performance hurdles.
- SemiAnalysis models Bedrock EBIT margins at about 55%.
- (INDEPENDENT/ESTIMATE by a third party, M)

**Bargaining power**

| Points to Amazon's leverage | Points to Anthropic's leverage |
|---|---|
| Amazon is a top external investor ($18B), and its remaining funding ($15B facility) is tied to commercial milestones [5][22] | The IPO (November 2026, about $93B gross) reduces Anthropic's reliance on strategic funding [47] |
| Anthropic committed more than $100B over 10 years, through Trainium4 [21] | Anthropic has multi-GW TPU capacity from 2027, $30B on Azure and NVIDIA up to 1 GW [49][50][51] |
| "Primary training partner" status was reaffirmed in October 2025 and April 2026 [49][51] | Anthropic secured "obligations tied to AWS chip performance" [5] |
| Bedrock reaches more than 100k organizations running Claude [22] | Claude ships on all three clouds on the same day. Anthropic is building its own platform inside AWS ("Claude Platform on AWS"), which disintermediates Bedrock's UX layer [21] |
| AWS has diversified: OpenAI models, the Ergo open-weight model and many other models on Bedrock [1][26] | A feature gap exists (Fable 5.2 fast mode not listed on AWS) [55] |

HYPOTHESIS (M): leverage has moved toward Anthropic over 2025–2026. Amazon's response has been to lock in capacity and silicon (Trainium through Trainium4), not distribution, and to add OpenAI as a second anchor.

---

## 4. OpenAI and other labs

- **2025-08-05.** OpenAI's gpt-oss-120b and gpt-oss-20b came to Bedrock and SageMaker, the first OpenAI models on AWS. AWS claimed they were "10x more price-performant than the comparable Gemini model" [58]. (AWS-CLAIM, H)
- **2025-10-28.** OpenAI's restructured deal with Microsoft keeps "Azure API exclusivity until AGI." Non-API products may be served on any cloud. Microsoft's right of first refusal on compute ended. OpenAI made an incremental $250B Azure commitment [40]. (FACT, H)
- **2025-11-03, $38B deal.** A multi-year agreement growing over 7 years, on NVIDIA GB200/GB300. All capacity is targeted to be in place by the end of 2026 and can scale to "tens of millions of CPUs" [20]. (FACT, H)
- **2026-02-27, expansion** [23][5]:
  - Amazon invests $50B ($15B up front, then $35B on conditions). The 10-Q shows the full $50B in Series C preferred was funded by Q3 2026 ($15B in Q1, $13.7B in Q2, $21.3B in Q3).
  - The AWS commitment grows by $100B over 8 years, including about 2 GW of Trainium (Trainium3 and Trainium4, starting in 2027).
  - The two companies co-build a "Stateful Runtime Environment" on Bedrock.
  - AWS becomes the "exclusive third-party cloud distribution provider for OpenAI Frontier."
  - OpenAI builds custom models for Amazon applications.
  - (FACT, H)
- **2026 Bedrock rollout.** GPT-5.4 in limited preview (Q1) [9]. "Bedrock Managed Agents powered by OpenAI" and Codex on AWS announced 2026-04-28 [59]. GPT-5.6 (Q2) [6]. GPT-6 Astra, Sol and Luna, and GPT-6.1 Sol (Q3) [1]. At re:Invent 2026: GPT-6 Cyber, Managed Agents for OpenAI in public preview, OpenAI models on-premises through AI Factories, a joint forward-deployed engineering program, and up to $25M in OpenAI-funded AWS credits [60][61]. OpenAI says its models "have grown faster on Bedrock than any other provider's in under six months" [61]. (FACT/OTHER-CLAIM, H)
- **Gap.** The terms that let OpenAI's proprietary API models appear on Bedrock despite Azure API exclusivity were not found in public sources (see Gaps).
- **Other compute and model deals with AWS, 2025–2026.**
  - Meta: "tens of millions" of Graviton cores [9][10].
  - Uber: Trainium3 for training [9].
  - Pinterest: Trainium [6].
  - Cerebras: fast inference through Bedrock [9].
  - HUMAIN (Saudi Arabia): an AI Zone of up to 150k chips [62].
  - SpaceXAI: Grok 4.3 and 4.7 on Bedrock [6][1].
  - Moonshot (Kimi) and Zhipu (GLM): managed models on Bedrock [3][63].
  - (FACT/AWS-CLAIM, H–M)
- **ESTIMATE: concentration in RPO (M).** Backlog rose $120B in Q1 2026 (the quarter of the $100B OpenAI expansion) and $132B in Q2 2026 (the quarter of the >$100B Anthropic deal). The two labs' commitments ($38B + $100B + >$100B, at least $238B) would then be roughly 40% of the $578B RPO. Jassy describes the backlog as "well diversified" [3]. RPO excludes contracts terminable without substantive penalty, and the actual mix is not disclosed.

---

## 5. Amazon's own models (brief)

- **Timeline.**
  - 2024-12-03: Nova Micro, Lite and Pro launched, claimed "at least 75 percent less expensive" than the best models in their classes on Bedrock. Premier was slated for Q1 2025 [45].
  - 2025: Premier, Sonic and the Act SDK reported in Q1 2025 [16]; Premier launched on 2025-04-30 [64], after its Q1 2025 target.
  - re:Invent 2025: Nova 2 Lite, Pro and Sonic, Nova Forge (custom pre-training), and Nova Act as a service [11][65].
  - 2026-12-01: **Amazon Ergo**, built by Amazon Frontier Model Research. It is an open-weight agentic and coding model priced at $1 input and $3 output per 1M tokens, runs on Trainium3, reaches up to 2,200 tokens/s on Trainium3SR, and is available on Hugging Face and in Kiro [26][27][28][24].
  - (FACT, H; Premier's launch date M)
- **Positioning (AWS-CLAIM).** On Amazon's own page, Ergo ranks #2 on DeepSWE (74.2), behind Kimi K3.1 Pro (77.9) and ahead of Opus 5.5 (71.3). It trails Opus 5.5 and GPT-6 Astra by wide margins on Terminal-Bench Science and FMR-Bench [26]. RBC described the pricing as "meaningfully below frontier model pricing" [66]. eWeek noted that the Ergo launch gave few independent performance details [67].
- **ESTIMATE (H).** Opus 5.5 is priced at $4 input and $20 output [54]. Ergo is therefore about 4x cheaper on input and about 6.7x cheaper on output.
- **Independent benchmark placement.** Artificial Analysis and LMArena standings for Nova 2 and Ergo were not checked in this brief. The benchmarks agent covers them.
- **HYPOTHESIS (M).** AWS has shifted its first-party model effort from a broad proprietary Nova family competing at the frontier to (a) customisation (Forge), (b) agents (Act), and (c) a cheap open-weight showcase for Trainium (Ergo). The frontier slot on Bedrock is left to Anthropic and OpenAI. The evidence: Nova is absent from 2026 earnings materials, Ergo carries a separate brand and is open-weight, and the Nova, chips and AGI teams were consolidated under DeSantis.

---

## 6. Economic architecture

**In three sentences.**
1. AWS makes its AI money at the bottom of the stack. It earns on owned power and data centers, on custom silicon (Trainium, Graviton, Nitro) whose margin it keeps while pricing below NVIDIA-based alternatives, and on long-dated, take-or-pay compute commitments from frontier labs. Those commitments are partly secured by Amazon's equity stakes.
2. Bedrock is run as a neutral token marketplace that converts third-party model demand into Trainium utilisation and a distribution or revenue-share fee. Jassy hopes it becomes "comparable in scale to EC2."
3. AWS deliberately commoditises the layers above (open-source Strands, an open-weight Ergo at $1/$3, free context graphs, a free Kiro tier, 3% marketplace fees) to pull workloads and data onto AWS. It charges a premium for agent runtime, governance and security, sovereign or on-premises delivery, and a small set of turnkey agents (Connect, Transform, Kiro, Quick).

### 6.1 Where revenue is captured versus commoditised

| Layer | Monetised or commoditised | Evidence |
|---|---|---|
| Power, data centers, owned capacity | **Monetised (core)** | "3,500 bp" margin advantage of owned capacity over neoclouds [3]; capacity is "monetized as fast as installed" [42] (AWS-CLAIM) |
| Custom silicon | **Monetised, and also a cost lever** | Chips run-rate above $25B [24]; Trainium will "save us tens of billions of capex dollars per year" [42]; external rack sales planned by end-2027 [3] |
| NVIDIA GPUs | Monetised, lower margin (HYPOTHESIS) | P7 Rubin/Vera Rubin; 2M more GPUs over two years [27][28] |
| Model tokens (Bedrock) | **Monetised** through infrastructure plus revenue share; first-party models priced low | SemiAnalysis estimates about 55% Bedrock EBIT [57]; Ergo at $1/$3 [27] |
| Frontier labs | **Monetised** as anchor tenants; equity is used to secure them | Anthropic >$100B, OpenAI +$100B; Amazon equity $68B [5] |
| Agent runtime and governance | **Monetised** (new pool) | AgentCore has "tens of thousands" of customers [1]; IAM for agents, Greenlight and Gateway are in preview [28][29] |
| Agent frameworks and SDKs | **Commoditised** | Strands is open source, carries an AWS copyright, and supports Bedrock, OpenAI, Anthropic, Google, Ollama and others [68] |
| Semantic and data layer | **Free, used to defend the data estate** | AWS Context is GA with free graph creation over Aurora, RDS, DynamoDB, Athena, Redshift and S3 Tables [29] |
| Developer and knowledge-worker apps | Monetised by seat or credit, often heavily discounted | Kiro: free tier with 50 credits, Pro at $20 [69]; six months of Quick free for re:Invent attendees [27] |
| Marketplace | Low take-rate | 3% for SaaS and agentic commerce public offers; 1.5–3% for private offers; 20% for AMI and ML server products [70] |

### 6.2 re:Invent 2026: defending existing revenue pools versus creating new ones

| Defends existing pools (EC2, S3, databases, analytics, security) | Creates new pools |
|---|---|
| Graviton5 instances (C9gn, I9g, X9g), Nitro v7 [24]; Athena on DuckDB, with EMR and Redshift to follow [29]; S3 Intelligent-Tiering as the default, S3 Tables APIs, Aurora branching [29]; AWS Context for free (data gravity) [29]; P7 Rubin and Vera Rubin (keeps NVIDIA buyers) [28] | Trainium3SR inference (limited preview) and the Trainium4 roadmap [24]; Ergo models served on Trainium [26]; Bedrock Gateway with smart routing (gated preview) [29]; IAM for agents, Greenlight (preview) and AgentCore payments [28][29]; Claude and OpenAI models on-premises through AI Factories [56][60]; Claude Managed Agents and OpenAI Managed Agents [56][61]; Continuum agentic security [29]; Marketplace outcome-based pricing for about 6,000 agents and tools [29] |

HYPOTHESIS (M): most announcements that create new pools are in preview or gated preview [67][29]. In the near term, the revenue impact of re:Invent 2026 comes mainly from the infrastructure side: Trainium, Graviton and P7.

---

## 7. Analyst and investor commentary

**The "AWS is behind" narrative (2025)**
- Synergy data showed AWS share declining steadily from Q2 2022, while Azure and Google grew faster (INDEPENDENT, H) [30][71].
- SiliconANGLE (2025-08-09): AWS was being "outmarketed" by Microsoft on cloud momentum [72].
- SemiAnalysis (2025-09-03): AWS faced a "cloud crisis." It cited EFA networking lagging InfiniBand, ClusterMAX ratings, Trainium2 at roughly a 3.85x FP16 deficit to GB200 per chip, and Anthropic's cloud spend at less than half of OpenAI's (as of Q2 2025) [53]. (INDEPENDENT, M)
- Forrester's Naveen Chhabra after re:Invent 2025: "AWS is thinking ahead and maybe far too ahead … Most enterprises are still piloting" [43]. (INDEPENDENT, H)

**The "AWS is re-accelerating" narrative (late 2025 to 2026)**
- SemiAnalysis made an out-of-consensus call for an "AWS AI Resurgence" on 2025-09-03, which proved right on direction [53].
- In May 2026 SemiAnalysis wrote that AWS was "the only CSP with a true rising [margin] trend," driven by Anthropic and the Bedrock mix [57]. (INDEPENDENT, M)

**After re:Invent 2026** (sell-side, as reported, 2026-12-02 and 2026-12-03; INDEPENDENT, M)
- Rosenblatt (Scott Devitt, Buy, $360): Trainium was "the most incremental update" since the Q3 call. He sees AWS operating margins "approach[ing] 40% by 2028" [73].
- RBC (Brad Erickson, Outperform, $330): Ergo and Trainium drew the most interest. Trainium4 is now tracking 10x Trainium3 compute, up from a prior goal of 6x [66].
- Evercore ISI kept Outperform at $355 and Wells Fargo kept Overweight at $326, calling Trainium3 "a turning point" [74].
- The stock was roughly flat to down over 2026-12-02/03 amid a broader tech sell-off [74].

**Weaknesses and gaps, from independent observers**
- eWeek (2026-12-01) [67]:
  - Key governance products (Greenlight, Gateway, smart routing, Athena on DuckDB) are in preview.
  - The 40–50% inference-savings figures come from AWS's own tests.
  - There are no independent Ergo benchmarks and no published Greenlight pricing.
  - Customer evidence is thin (3M is the only example).
- Corey Quinn (The Register, 2026-04-29) [59]: AWS has an "application graveyard" (WorkMail, WorkDocs, Honeycode, Chime, QuickSight). Quick has had "four prior names." On the new apps: "the strongest customer is also the vendor." He treats Connect as the exception. On re:Invent 2026 he writes that switching costs make AWS's revenue "sticky": "If you're incensed by AWS, you're not going to migrate your complex workloads" (excerpt only) [75].
- Gartner, IDC and Forrester public statements on re:Invent 2026 were not found. Stratechery and The Information were not accessed (see Gaps).

---

## 8. Organisation and incentives (evidence-backed only)

- **2025-12-17.** DeSantis now leads a combined AGI, Nova, custom-silicon and quantum organization that reports to Jassy. Prasad left, and Abbeel leads frontier-model research [46]. (FACT, H) HYPOTHESIS: putting models and silicon in one organization is meant to co-design models with Trainium. Ergo's launch as a Trainium showcase fits that reading [24][26].
- **2026-07-15.** Dave Brown, SVP of AWS Compute and ML Services and a member of Amazon's senior leadership team (the "S-team"), left after about 19 years. Dave Treadwell, from eCommerce Foundation, took over on 2026-08-01 [44]. (FACT, M) The same internal memo was reported by Stocktwits; Bloomberg Law's headline matches.
- **Workforce.**
  - About 14,000 corporate roles were cut on 2025-10-28 [76].
  - Severance charges were $1.8B in Q3 2025 [19] and $730M in Q4 2025 [12]. AWS operating income in Q3 2025 included severance [19]. (FACT, H)
  - The number of AWS-specific cuts is not disclosed (gap).
  - Jassy's memo (2025-06-17) expects AI to shrink the corporate workforce [41].
- **Go-to-market.**
  - $1B invested in AWS Forward Deployed Engineering (Q2 2026) [6].
  - A joint FDE program with OpenAI and an FDE partner competency launched at re:Invent 2026 [60][29].
  - (FACT, H) HYPOTHESIS: AWS is moving AI adoption toward services-led deployment to convert pilots into production.
- **Sales compensation.** No public reporting on changes was found (gap).

---

## 9. Reliability and trust

- **2025-10-19/20, us-east-1** [77]. A latent race condition in DynamoDB's DNS automation left the regional endpoint with an empty DNS record.
  - Total impact lasted about 14.5 hours. DynamoDB itself was disrupted for about 2h50m.
  - The failure cascaded into EC2 launches, NLB, Lambda, ECS/EKS/Fargate, STS/IAM sign-in, Amazon Connect and Redshift.
  - AWS disabled the DNS automation worldwide pending fixes.
  - (FACT, H)
- AWS's post-event summary index lists **no 2026 events** as of 2026-12-05 [78]. This does not rule out smaller 2026 incidents, which could not be searched for.
- At re:Invent 2026 AWS emphasised "Zero Operator Access" on Nitro v7 for Trainium and GPUs and during Bedrock inference [27][56]. HYPOTHESIS: this is trust positioning aimed at regulated and sovereign buyers and at labs worried about their model weights.

---

## Gaps

1. **Anthropic S-1 not read.** EDGAR serves a 14.9 MB HTML file, which is above the fetch limit. Its disclosures on cloud commitments by provider, revenue through cloud partners, Amazon's and Google's ownership percentages, and supplier concentration are therefore not captured. This is the single highest-value open item.
2. How OpenAI's proprietary API models (GPT-5.x and GPT-6) are offered on Bedrock given Azure API exclusivity "until AGI" (October 2025 terms). No public amendment was found.
3. The actual split of Anthropic's compute across AWS, Google and Azure. There is no public number; the SemiAnalysis remark is a qualitative 2025 view.
4. The real share of Anthropic and OpenAI in Amazon's RPO. Only an estimate is given, by inference from timing.
5. Amazon's FY2025 actual cash capex. The ~$125B is Q3 2025 guidance.
6. Google Cloud revenue and backlog for Q4 2025, Q1 2026 and Q2 2026 (only Q2 growth of 82% was found).
7. Whether Claude Platform on AWS is generally available.
8. Artificial Analysis and LMArena standings for Nova 2 and Ergo (deferred to the benchmarks agent).
9. Gartner, IDC and Forrester public statements on re:Invent 2026. Stratechery, The Information and the paywalled parts of SemiAnalysis.
10. AWS-specific layoffs in 2026 and sales-compensation changes.
11. Reliability incidents in 2026 below the post-event-summary threshold.
12. The web-search budget was exhausted mid-task. Several items above therefore rest on one source.

---

## Sources

(Numbers 14, 15 and 25 are not used.)

1. Amazon.com Announces Third Quarter Results — Amazon IR — https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ — 2026-10-29
2. Amazon Q3 2026 earnings report — About Amazon — https://aboutamazon.com/news/company-news/amazon-earnings-q3-2026-report — 2026-10-29
3. Amazon Q3 Earnings Call Full Transcript (AI-assisted translation) — iTiger — https://www.itiger.com/news/1163291845 — accessed 2026-12-05 (call 2026-10-29)
4. Amazon.com Q3 earnings call highlights — MarketBeat — https://www.marketbeat.com/instant-alerts/transcript-amazoncom-q3-earnings-call-highlights-2026-10-29/ — 2026-10-29
5. Amazon.com Form 10-Q for quarter ended 2026-09-30 — SEC EDGAR — https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm — filed 2026-10-30
6. Amazon.com Announces Second Quarter Results — Amazon IR — https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Second-Quarter-Results/ — 2026-07-30
7. Amazon (AMZN) Q2 2026 Earnings Call Transcript — Motley Fool — https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/ — call 2026-07-30
8. Andy Jassy on AWS revenue growth, Q2 2026 — About Amazon — https://www.aboutamazon.com/md/news/company-news/amazon-ceo-andy-jassy-aws-revenue-growth-q2-2026-earnings — 2026-07-30
9. Amazon Q1 2026 earnings report — About Amazon — https://www.aboutamazon.com/md/news/company-news/amazon-earnings-q1-2026-report — 2026-04-29
10. Amazon (AMZN) Q1 2026 Earnings Call Transcript — Motley Fool — https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/ — 2026-04-29
11. Amazon Q4 2025 earnings report — About Amazon — https://aboutamazon.com/news/company-news/amazon-earnings-q4-2025-report — 2026-02-05
12. Amazon (AMZN) Q4 2025 Earnings Call Transcript — Motley Fool — https://www.fool.com/earnings/call-transcripts/2026/02/05/amazon-amzn-q4-2025-earnings-call-transcript/ — 2026-02-05
13. AWS revenue jumps to $33B — CIO Dive — https://www.ciodive.com/news/aws-revenue-jumps-33b/804450 — 2025-10-31
16. Amazon.com Announces First Quarter Results (2025) — Amazon IR — https://ir.aboutamazon.com/news-release/news-release-details/2025/Amazon-com-Announces-First-Quarter-Results/default.aspx — 2025-05-01
17. Amazon Q2 FY 2025 (backlog $195B per IR remarks) — Futurum — https://futurumgroup.com/insights/amazon-q2-fy-2025-revenue-tops-view-profit-outlook-disappoints-street/ — 2025-08; Q1 2025 backlog $189B per call coverage — Barchart — https://www.barchart.com/story/news/32214875/an-aws-backlog-and-strong-retail-business-signal-an-amazon-stock-rebound-is-coming — 2025-05
18. Amazon.com Announces Second Quarter Results (2025) — Amazon IR — https://ir.aboutamazon.com/news-release/news-release-details/2025/Amazon-com-Announces-Second-Quarter-Results/default.aspx — 2025-07-31
19. Amazon.com Announces Third Quarter Results (2025) — Amazon IR — https://ir.aboutamazon.com/news-release/news-release-details/2025/Amazon-com-Announces-Third-Quarter-Results/default.aspx — 2025-10-30
20. AWS and OpenAI announce multi-year strategic partnership ($38B) — About Amazon — https://www.aboutamazon.com/news/aws/aws-open-ai-workloads-compute-infrastructure — 2025-11-03
21. Anthropic and Amazon expand collaboration for up to 5 GW of new compute — Anthropic — https://www.anthropic.com/news/anthropic-amazon-compute — 2026-04-20 (updated 2026-04-21)
22. Amazon to invest additional $5 billion in Anthropic — About Amazon — https://aboutamazon.com/news/company-news/amazon-invests-additional-5-billion-anthropic-ai — 2026-04-20
23. OpenAI and Amazon partnership — OpenAI — https://openai.com/index/amazon-partnership/ — 2026-02-27
24. Amazon unveils Trainium3SR … Trainium, Graviton, Nitro advancements — About Amazon — https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip — 2026-12-01
26. Introducing Amazon Ergo — Amazon — https://www.aboutamazon.com/amazon-ergo — 2026-12-01
27. Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman — The Singju Post — https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/ — 2026-12-01
28. 31 Announcements from Matt Garman's AWS re:Invent 2026 Keynote — Logicata — https://www.logicata.com/blog/31-announcements-aws-reinvent-2026-keynote/ — 2026-12
29. AWS re:Invent 2026: AI innovations, AWS news and launches — About Amazon — https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates — 2026-12-03 (and news brief https://aboutamazon.com/aws-reinvent-news-updates)
30. Cloud Infrastructure Services Market, Q3 2026 Update — Synergy Research / TechInsights — https://techinsights.com/blog/global-cloud-market-q3-2026-growth — 2026-10-30
30a. Global cloud infrastructure spending rose 29% in Q4 2025 — Omdia — https://omdia.tech.informa.com/pr/2026/mar/global-cloud-infrastructure-spending-rose-29percent-in-q4-2025-as-hyperscalers-scaled-ai-infrastructure-investment — 2026-03-26
31. Worldwide market share of leading cloud infrastructure service providers (Synergy Q1 2026) — Statista — https://www.statista.com/chart/18819/worldwide-market-share-of-leading-cloud-infrastructure-service-providers/ — accessed 2026-12-05
32. Microsoft FY26 Q2 press release — Microsoft IR — https://www.microsoft.com/en-us/investor/earnings/fy-2026-q2/press-release-webcast — 2026-01-28
33. Microsoft FY26 Q4 press release — Microsoft IR — https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast — 2026-07-29
34. Microsoft FY27 Q1 press release — Microsoft IR — https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast — 2026-10-28
35. Google Cloud Q3 revenue surges 34% as backlog hits $155 billion — Constellation Research — https://www.constellationr.com/insights/news/google-cloud-q3-revenue-surges-34-backlog-hits-155-billion — 2025-10
36. Sundar Pichai, Alphabet cloud revenue — Motley Fool — https://fool.com/investing/2026/11/14/sundar-pichai-alphabet-cloud-revenue-gemini-search — 2026-11-14
37. Alphabet Q3 2026 earnings — 9to5Google — https://9to5google.com/2026/10/28/alphabet-q3-2026-earnings/ — 2026-10-28
38. Google Cloud revenue doubles to $30.7bn — The Next Web — https://thenextweb.com/news/google-cloud-revenue-doubles-q3-2026 — 2026-10-29
39. Gartner Says Worldwide IaaS Public Cloud Services Market Grew 22.5% in 2024 — Gartner — https://www.gartner.com/en/newsroom/press-releases/2025-08-06-gartner-says-worldwide-iaas-public-cloud-services-market-grew-22-point-5-percent-in-2024 — 2025-08-06
40. The next chapter of the Microsoft–OpenAI partnership — OpenAI — https://openai.com/index/next-chapter-of-microsoft-openai-partnership/ — 2025-10-28
41. Message from CEO Andy Jassy: Some thoughts on Generative AI — About Amazon — https://www.aboutamazon.com/news/company-news/amazon-ceo-andy-jassy-on-generative-ai — 2025-06-17
42. CEO Andy Jassy's 2025 Letter to Shareholders — About Amazon — https://www.aboutamazon.com/news/company-news/amazon-ceo-andy-jassy-2025-letter-to-shareholders — 2026-04-09
43. AWS re:Invent was an all-in pitch for AI. Customers might not be ready — TechCrunch — https://techcrunch.com/2025/12/05/aws-reinvent-was-an-all-in-pitch-for-ai-customers-might-not-be-ready — 2025-12-05
44. Amazon reshuffles AWS leadership as veteran Dave Brown exits — Stocktwits — https://stocktwits.com/news-articles/markets/equity/amzn-stock-rallies-amazon-reshuffles-aws-leadership-as-veteran-dave-brown-exits-dave-treadwell-takes-over/cZZPQGsR7rW — 2026-07-15 (also Bloomberg Law headline https://news.bloomberglaw.com/esg/amazons-cloud-losing-computing-chief-in-executive-shuffle)
45. Introducing Amazon Nova — About Amazon — https://www.aboutamazon.com/news/aws/amazon-nova-artificial-intelligence-bedrock-aws — 2024-12-03 (stale; historical)
46. Andy Jassy makes Amazon leadership announcement (DeSantis) — About Amazon — https://aboutamazon.com/news/company-news/andy-jassy-peter-desantis-amazon-leadership-update — 2025-12-17; also GeekWire https://geekwire.com/2025/amazon-ai-chief-rohit-prasad-leaving-infrastructure-exec-peter-desantis-to-lead-unified-ai-group
47. Anthropic prices initial public offering — Anthropic — https://www.anthropic.com/news/anthropic-prices-initial-public-offering — 2026-11-18
48. Project Rainier — About Amazon — https://www.aboutamazon.com/news/aws/aws-project-rainier-ai-trainium-chips-compute-cluster — 2025-06-24, updated 2025-10-29
49. Expanding our use of Google Cloud TPUs and services — Anthropic — https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services — 2025-10-23
50. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Microsoft — https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/ — 2025-11-18
51. Anthropic expands Google and Broadcom compute partnership — Anthropic — https://www.anthropic.com/news/google-broadcom-partnership-compute — 2026-04-06
52. Anthropic, PBC filings (S-1 2026-10-26; S-1/A; S-1MEF) — SEC EDGAR — https://www.sec.gov/cgi-bin/browse-edgar?company=anthropic&type=S-1&dateb=&owner=include&count=40&action=getcompany — accessed 2026-12-05; IPO close https://www.anthropic.com/news/ipo-close — 2026-11-20
53. Amazon's AI Resurgence: AWS & Anthropic's Multi-Gigawatt Trainium Expansion — SemiAnalysis (public section) — https://newsletter.semianalysis.com/p/amazons-ai-resurgence-aws-anthropics-multi-gigawatt-trainium-expansion — 2025-09-03
54. Claude Opus 5.5 — Anthropic — https://www.anthropic.com/news/claude-opus-5-5 — 2026-09-22
55. Claude Fable 5.2 and Mythos 5.2 — Anthropic — https://www.anthropic.com/news/claude-fable-and-mythos-5-2 — 2026-11-09
56. AWS and Anthropic extend partnership (Claude on-premises, Managed Agents) — About Amazon — https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents — 2026-12-02
57. Anthropic Growth and Bedrock Mix Drive AWS Margins Higher While Peers Lag — SemiAnalysis (public section) — https://newsletter.semianalysis.com/p/anthropic-growth-and-bedrock-mix — 2026-05-27
58. OpenAI open weight models on Amazon Bedrock and SageMaker — About Amazon — https://www.aboutamazon.com/news/aws/openai-models-amazon-bedrock-sagemaker — 2025-08-05
59. AWS's application graveyard (What's Next with AWS) — Corey Quinn, The Register — https://www.theregister.com/2026/04/29/aws_whats_next_application_graveyard_corey_quinn/ — 2026-04-29
60. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon — https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai — 2026-12-01 (updated 2026-12-02)
61. OpenAI and AWS expand partnership at re:Invent — OpenAI — https://openai.com/index/openai-aws-reinvent-2026/ — 2026-12-01
62. AWS re:Invent 2025 AI news and updates — About Amazon — https://www.aboutamazon.com/news/aws/aws-re-invent-2025-ai-news-updates — 2025-12-04
63. Amazon Bedrock pricing — AWS — https://aws.amazon.com/bedrock/pricing/ — accessed 2026-12-05
64. Amazon Nova Premier: our most capable model … — AWS News Blog — https://aws.amazon.com/blogs/aws/amazon-nova-premier-our-most-capable-model-for-complex-tasks-and-teacher-for-model-distillation/ — 2025-04-30 (date from prior knowledge; body not retrieved)
65. Amazon Nova product page — AWS — https://aws.amazon.com/nova/ — accessed 2026-12-05
66. Amazon stock rating reaffirmed by RBC Capital on AWS AI compute progress — Investing.com — https://www.investing.com/news/analyst-ratings/amazon-stock-rating-reaffirmed-by-rbc-capital-on-aws-ai-compute-progress-93CH-5061514 — 2026-12-02
67. AWS Steps Up to the Plate in AI at AWS re:Invent 2026 — eWeek (Corey Noles) — https://www.eweek.com/news/aws-reinvent-2026-keynote-ai/ — 2026-12-01
68. Strands Agents — AWS (open source) — https://strandsagents.com/ — accessed 2026-12-05
69. Kiro pricing — Kiro — https://kiro.dev/pricing/ — accessed 2026-12-05
70. Understanding listing fees for AWS Marketplace sellers — AWS Docs — https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html — accessed 2026-12-05
71. Global cloud wars see AWS increasingly under threat from Microsoft and Google — TechRadar — https://www.techradar.com/pro/global-cloud-wars-see-aws-increasingly-under-threat-from-microsoft-and-google — 2025
72. Cloud quarterly: Azure's AI pop, AWS supply pinch, Google's execution — SiliconANGLE — https://siliconangle.com/2025/08/09/cloud-quarterly-azures-ai-pop-aws-supply-pinch-googles-execution/ — 2025-08-09
73. Rosenblatt says Amazon re:Invent highlights cost advantage of AWS' owned compute — TipRanks/The Fly — https://www.tipranks.com/news/the-fly/rosenblatt-says-amazon-reinvent-highlights-cost-advantage-of-aws-owned-compute-thefly-news — 2026-12-02
74. Rosenblatt reiterates Buy on AMZN; Amazon debuts Trainium 3 and Ergo — GuruFocus — https://www.gurufocus.com/news/9234915/rosenblatt-reiterates-buy-on-amzn-with-360-target-after-reinvent ; https://www.gurufocus.com/news/9235620/amazon-amzn-debuts-trainium-3-chip-and-ergo-ai-model-at-reinvent ; IBTimes https://www.ibtimes.com.au/amazon-shares-fall-ai-chips-ergo-model-1879744 — 2026-12-02/03
75. re:Invent Keynote 2026: Analysis — Sticky Revenue, Unstoppable Growth, and the Behemoth That Is AWS — Corey Quinn, Last Week in AWS (excerpt via tag page) — https://www.lastweekinaws.com/blog/tag/revenue/ — 2026-12 (exact date not shown)
76. Amazon workforce reduction (Beth Galetti memo) — About Amazon — https://www.aboutamazon.com/news/company-news/amazon-workforce-reduction — 2025-10-28
77. Summary of the Amazon DynamoDB Service Disruption in US-EAST-1 — AWS — https://aws.amazon.com/message/101925/ — 2025-10 (event 2025-10-19/20)
78. AWS Post-Event Summaries — AWS — https://aws.amazon.com/premiumsupport/technology/pes/ — accessed 2026-12-05
