# Stage A, Phase 1: first principles of startup AI consumption

**Google Cloud AI · JAPAC (ex-Japan) startups · 4 Dec 2026 · Internal and confidential**
Independent analysis from public sources. No Google-internal figures are used; any placeholders are marked [INPUT]. Model numbers are base-case FY2029 exit run rates from `public/japac-startups/japac-startup-ai-model.xlsx`.

**Labels:** FACT (sourced), ESTIMATE (method shown or in the model), HYPOTHESIS, ASSUMPTION. Confidence is H, M or L. Sources are in `research/*.md`, keyed by region; sources older than 18 months are flagged there as stale.

---

## Part 1. The brief

### 1. Model the workload, not the logo

A startup's AI bill is roughly: end users × tasks per user × tokens per task × price per token, plus training and fine-tuning compute and the infrastructure around them. Each term behaves differently.

- **Users and tasks** follow the startup's product success. Across a portfolio that is a power law: a few companies produce most of the dollars [ESTIMATE·M].
- **Tokens per task** are rising because of reasoning models and agents. OpenRouter's token volume grew 44x in 2026 [FACT·H].
- **Price per token** falls for a fixed capability. At the frontier it moves both ways: Google's flagship went from Gemini 3.1 Pro Preview at $2/$12 to Gemini 4 Carbon at $4/$20, and Flash input doubles to $1.50 on 1 Jan 2027, while OpenAI and Anthropic cut flagship prices [FACT·H]. The model assumes −20% a year (range −10% to −30%) [ESTIMATE·M].
- **Price elasticity** was 1.2–1.6 in the second half of 2026, down from about 5.5 in the first half [FACT·H]. At 1.5, ten times the tokens means only about 2.2x the dollars. The book has to be modelled on dollars, not tokens.

So the dollar book is company success × AI intensity × Google's share of wallet. Google directly controls only the last term.

### 2. Spend moves from R&D to cost of goods, and margin pressure follows it

| Stage | Where AI spend sits | Typical scale | Who decides, and on what |
|---|---|---|---|
| Seed | R&D: prototypes and evaluations, mostly on credits | Tens of $K a year [ESTIMATE·L] | Founder or CTO. Developer experience, credits, the model that works first |
| Series A | Inference moves into cost of goods sold (COGS) as paying users arrive | About $250K a year (model C5, range $150–350K) [ESTIMATE·L] | First ML hire. Framework, evaluations, routing |
| Series B–C | COGS dominates. Inference is about 20–30% of revenue; gross margin is about 50% vs about 80% for SaaS | About $2.5M a year (model C4) [ESTIMATE·L] | CTO with finance. Cost per task at a quality bar: routing, caching, batch, fine-tuned open models |

Model training stays in R&D, and so does most accelerator spend, component (c) [FACT·M: ICONIQ, Bessemer, the Anthropic S-1 treatment]. The key consequence: **the provider decision is made twice.** At seed, it follows convenience and credits. At Series B, it follows cost per task. A programme that wins only the first decision loses at the second [HYPOTHESIS·M].

### 3. Lock-in sits below the model

The model API is the least sticky layer:
- Endpoints are OpenAI-compatible.
- Routers make switching cheap.
- Most scaled AI apps already use several models; Korean consumer apps are an example [FACT·M].

The sticky layers are:
1. **Where data and logs live.** That means residency and compliance: India's Digital Personal Data Protection Act (DPDP), Korea's cloud security certification (CSAP), and Australian health rules.
2. **Fine-tuned weights and evaluation harnesses.**
3. **Accelerator reservations and committed-use contracts.**
4. **The billing account, and whose credits pay for which model.**

Google's durable revenue therefore lies in:
- (c) accelerators and (d) infrastructure.
- (a) Gemini wherever it leads on price and quality for the task.

(b) Partner models are rentable but contested. AWS credits pay for Claude on Bedrock; Google credits do not pay for Claude on Vertex [FACT·H].

### 4. Startups, digital natives and enterprises buy differently

| | Startup (seed–C) | Digital native (scaled internet company) | Enterprise |
|---|---|---|---|
| Buyer | Founder or CTO | Engineering leadership and FinOps | CIO, procurement, risk |
| Decision time | Days | Weeks | Months |
| Deciding factors | Model quality, developer experience, credits | Price-performance, capacity, commit discounts | Compliance, residency, the incumbent vendor |
| Multi-model | Yes, from day one | Yes, through routing | Less |
| Credit sensitivity | High | Low | None |
| Failure risk | 15–25% a year (model C5) | Low | Very low |

[ESTIMATE·M] Startups churn, but the survivors grow fastest. The model's scaleup usage growth is 60–120% a year.

### 5. What is different in JAPAC (ex-Japan)

- **Willingness to pay.** Spend per company runs at 0.15–0.9x the US level for the same stage. Google list prices are global, and regional endpoints carry a +10% premium [FACT·H]. Lower willingness to pay therefore shows up as **smaller bills per company**, not as a lower price per token [ESTIMATE·L].
- **Language.** Under the Gemini-proxy tokenizer, the same text costs 1.1–1.8x the English token count. Telugu and Tagalog are the highest at about 1.8x. Voice is a large share of AI usage in India [FACT·H, measured].
- **Residency and capacity.** Only the Flash models are processed in-country in India, Korea and Australia. Singapore is the only Southeast Asian region that serves Gemini. Ironwood TPUs are not listed in any in-scope region [FACT·H/M]. OpenAI launched in-country inference in India on 12 Nov 2026 [FACT·H].
- **Sovereign and local competition.** It differs by market:
  - Korea: a government sovereign-model programme, subsidised B200 capacity sold through local operators, and CSAP.
  - India: IndiaAI compute and Sarvam.
  - SEA: SEA-LION, built on Gemma.
  - GCR: legal gating.
- **Billing leakage.** The largest region-founded spenders often bill in the US: Emergent, Genspark, HeyGen, Plaud and Twelve Labs [FACT·H].
- **A small funded pool.** About 1,315 seed–A and 285 Series B+ AI startups were funded in the past 24 months. India, Korea, Singapore and Australia hold 80% of the base book [ESTIMATE·L].

### 6. What follows for the model and the strategy

- **Retention matters most.** Accounts Google already has produce $709M of the $910M base FY2029 book. Net revenue retention matters more than new logos [ESTIMATE·L, model].
- **Win the cost-of-goods decision.** New-logo value comes from the roughly 9 customers that reach $10M+ a year. Winning the Series A–B cost-of-goods decision is worth more than winning the seed credit decision.
- **Measure consumption.** Track dollars per account at months 12 and 24, share of wallet and net revenue retention. Events, credits issued and startups onboarded count only where they are shown to lead to these.

---

## Part 2. One-line answers to Q1–Q12

Each question gets a global answer first, then the regional differences that matter.

**Q1. What drives AI consumption in a startup?**
- **Global:** Paying end-user usage × tokens per task (rising with agents) × price per token. Product success is the dominant term, so consumption is power-law across a portfolio [ESTIMATE·M].
- **Regional:** In India and SEA, low revenue per user means only high-volume products such as voice and consumer apps become large bills. In Korea and AUNZ, consumer subscriptions and B2B pricing support larger bills per user.

**Q2. How is selling to startups different from selling to enterprises and digital natives?**
- **Global:**
  - Startups decide in days on model quality, developer experience and credits, and switch often.
  - Digital natives decide on price-performance and capacity, and route across vendors.
  - Enterprises decide in months on compliance and incumbency, and stay [ESTIMATE·M].
- **Regional:** In Korea (CSAP) and AU health, regulated-sector startups buy like enterprises on residency. India and SEA are more sensitive to credits and price.

**Q3. Where does AI spend sit in the P&L, from seed to Series C?**
- **Global:** At seed it sits in R&D, on credits. At Series A, inference moves into COGS. At Series B–C, inference is about 20–30% of revenue and the largest variable cost, with gross margin about 50% vs about 80% for SaaS. Training stays in R&D [FACT·M on margins; ESTIMATE·L on the stage path].
- **Regional:** Model builders (Sarvam, Upstage, Twelve Labs) are R&D-heavy and buy mainly (c). App companies (Wrtn, Heidi, Gnani) are COGS-heavy and buy (a) and (b).

**Q4. What makes consumption compound?**
- **Global:** Spend compounds through more users, more workflows and more tokens per task, net of price falls at an elasticity of about 1.2–1.6. Data gravity (logs, fine-tunes, evaluations) raises switching costs. Compounding stalls when finance starts optimising cost per task at Series B–C [ESTIMATE·M].
- **Regional:** It compounds fastest where the model a startup uses is processed in-country. Today that means only Flash in India, Korea and Australia.

**Q5. Which lifecycle decisions shape long-term spend?**
- **Global:** In order of lasting effect:
  1. Data location, and the cloud the billing account sits in.
  2. The inference provider, and whether credits pay for it.
  3. Fine-tuning or building an own model, which moves spend to (c).
  4. The framework.

  The first model choice is the *least* sticky [HYPOTHESIS·M].
- **Regional:** Residency dominates in Korea (CSAP), India (DPDP and sector rules) and AU (health). In GCR, legal permission decides first.

**Q6. Who influences those decisions, and when?**
- **Global:**
  - The founder, at seed: credits, peers, developer experience.
  - The first ML hire, at Series A: framework, evaluations, routing.
  - VC platform teams, throughout: every major lab and Microsoft now hand out credits only through VCs.
  - Developer communities: they set defaults [FACT·H on the credit gating; HYPOTHESIS·M on timing].
- **Regional:**
  - India: accelerators carry weight. Google's India accelerator took 20 of about 2,500 applicants.
  - Korea: government programmes (the sovereign model programme, subsidised GPUs).
  - Singapore: AI Singapore and SEA-LION.
  - AUNZ: US co-investors [HYPOTHESIS·L].

**Q7. What does Google have that competitors cannot easily replicate? (tested)**
- **Indic and SEA language quality: supported.**
  - Gemini 2.5 led IndicParam at 58%, vs 45% for GPT-5 [FACT·M].
  - Gemini leads SEA-HELM for Thai, Indonesian and Malay, ties for Vietnamese, and is second for Tagalog [FACT·M].
  - Korean and Traditional Chinese are **untested**: no 2025–26 Gemini score was found.
- **TPU price-performance: plausible.** One third party measured up to about 50% better performance per dollar than B200 [FACT·L]. But TPUs are not listed in-region.
- **Long-context and multimodal models: a likely edge** for video and voice startups [ESTIMATE·M]. But Twelve Labs chose AWS.
- **Android, Play, YouTube, Search, Maps and Google Pay India: real assets, unproven levers.** No programme sends AI-startup demand to Vertex [FACT·H on the absence of one].
- **Enterprise customer base: a plausible co-sell lever** through the Gemini Enterprise Marketplace and commit drawdown [HYPOTHESIS·M].
- **Regional residency: a weakness, not a moat.** Only Flash is processed in-country [FACT·H].

**Q8. Why would a founder choose Google over the alternatives?**
- **Global:** When Gemini gives the best quality per dollar for their task and language, credits and capacity are available, and their customers' data rules can be met in-region. Otherwise founders default to where their investors' credits pay for the model (AWS for Claude, Azure for OpenAI), or to open weights on the cheapest GPUs [HYPOTHESIS·M].
- **Regional:**
  - **India:** Indic quality, Flash pricing, TPUs in the IndiaAI pool. Loses on in-country frontier models (OpenAI) and on coding agents (Claude).
  - **Korea:** The hardest market. Local clouds hold CSAP and subsidised GPUs, and AWS and Anthropic hold the SK–Upstage–Twelve Labs axis. Google wins multi-sourcing consumer apps.
  - **SEA:** Language quality, Gemma-based SEA-LION, and Gemini served from Singapore (Bangkok is live but is not listed for Gemini). Weak where there is no region (VN, PH, MY) and against Alibaba Cloud's pricing.
  - **AUNZ:** The Sydney region and Claude on Vertex. AWS is the incumbent, and OpenAI offers $50K of credits in Australia.
  - **GCR:** Taiwan is unconstrained. Hong Kong gets Gemini only through Vertex, with no Claude. PRC-controlled firms can buy Gemini and infrastructure but not Claude.

**Q9. What must be true for Google to become the default AI partner?**
- **Global:** All of the following, together [HYPOTHESIS·M]:
  1. Frontier Gemini is processed in-country in India, Korea and Australia, plus one more SEA region.
  2. There is a credit answer for partner models, or an explicit decision to cede (b).
  3. In-region accelerator capacity exists.
  4. Google wins the Series A–B cost-per-task decision.
  5. VC-channel coverage is strong in the four large markets.
  6. Success is measured in consumption per account.
- **Regional:** In Korea, a CSAP path or a local partner is also needed. In GCR, the answer depends on the legal layer.

**Q10. What would we do differently from zero?**
- **Global:**
  - Start from retention of the existing book, not logo counts.
  - Pick about 150 Series A–C accounts and engineer for their cost-of-goods decision.
  - Make credits a consumption-gated co-pay ramp.
  - Fix residency and capacity before generating demand.
  - Adopt one crediting rule from day one [HYPOTHESIS·M].
- **Regional:** Serve ID, VN, PH, TH and MY (and NZ) through partners and digital programmes. The five SEA markets together hold about 85 funded AI startups and $82M of the base FY2029 book, too thin for dedicated VC coverage.

**Q11. Is Google's tokeniser cheaper for non-Latin scripts?**
- **Global:** **Modestly, and unproven for production Gemini** [measured on FLORES-200, 1,012 identical sentences per language].
  - **Against GPT's o200k encoding, the Gemini proxy (Gemma 4) uses fewer tokens** for: Hindi −16%, Bengali −28%, Tamil −25%, Telugu −7%, Thai −17%, Traditional Chinese −20%, Korean −6% and Vietnamese −7%.
  - It uses more for Tagalog (+9%).
  - Against Qwen3 and EXAONE on Indic scripts, it uses 2–4x fewer tokens.
  - Llama 4, Mistral and EXAONE match or beat it on Korean.
- **Verdict:** A 5–30% token edge over GPT is smaller than the list-price gaps between flagship tiers (Gemini 4 Carbon $4/$20 vs GPT-6.1 Sol $2/$10 per 1M tokens), so it is not decisive.
- **Caveats:**
  - Gemini's production tokenizer is assumed to match Gemma [ASSUMPTION: Google's 2025 statement on Gemma 3 and Gemini 2.0, stale].
  - Claude was not measured.
  - Both can be closed with the countTokens APIs.
- **Regional:** The edge is largest in India (Bengali, Tamil, Hindi) and smallest in Korea and the Philippines.

**Q12. How does willingness to pay differ, and what does it do to the price assumptions?**
- **Global:** Google list prices are global, so willingness to pay changes **spend per company**, not the price per token. The model uses one global elasticity (1.0 / 1.3 / 1.6) and a token-price change of −10% / −20% / −30% a year [ESTIMATE·M].
- **Regional:** Spend per company vs the US for the same stage (base) [ESTIMATE·L]:

  | Market | Level vs US |
  |---|---|
  | India | 0.45 (consumer AI about 0.2) |
  | Indonesia, Vietnam, Thailand | 0.25 |
  | Malaysia | 0.30 |
  | Philippines | 0.15 |
  | Korea | 0.55 |
  | Taiwan | 0.60 |
  | New Zealand | 0.65 |
  | Australia, Hong Kong | 0.70 |
  | Singapore | 0.90 |

  - **India and SEA:** Startups probably route to Flash and open weights sooner, so their effective elasticity is likely higher [HYPOTHESIS·L]. This is the price lever to test before Stage B.
- **Model consequence:** The price change × elasticity lever moves base FY2029 by −$149M to −$9M. Neither end of its range adds dollars, because cheaper tokens at elasticity 1.0–1.6 barely raise spend.
