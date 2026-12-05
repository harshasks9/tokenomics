# Executive readout: AWS re:Invent 2026 and the Google Cloud AI response

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## The answer in one paragraph

AWS did not try to win the frontier-model race at re:Invent 2026, and it does not need to. It is building an AI utility: the cheapest and largest place to run other companies' frontier models, with governance, data and procurement wrapped around them (HYPOTHESIS, M). The strategy is working commercially. AWS grew 39.3% in Q3 2026 at a 38.7% operating margin (FACT) [1]. Google Cloud grew faster, 103% to $30.7B, with TPU system sales a meaningful contributor (FACT) [4], but AWS still holds 26% of the market against Google's 16% (INDEPENDENT) [31]. Bedrock now carries both leading closed labs plus a cheap open-weight model of its own [12][13]. Google is still ahead in model latency and multimodality, in silicon that is available today (Ironwood), in on-premises frontier models that have already shipped, and in knowledge-worker distribution. But Google is losing ground where enterprise AI money is being decided now: agentic and coding quality, quota headroom, price predictability and enterprise-ready access to its newest models. Most of those gaps are self-inflicted and fixable within two quarters. Google should not try to out-AWS AWS. It should move the contest to ground where its own model, TPUs, BigQuery and Workspace count and AWS's installed base counts for less, and fix the six P0s first, because no bet works without them.

## What AWS got right

- **Neutrality as a product.** Claude is on Bedrock at the same list price as everywhere else. OpenAI's GPT-6 family is on Bedrock too, and AWS is OpenAI's "exclusive third-party cloud distribution provider for OpenAI Frontier" (FACT, H) [13]. No other hyperscaler catalog has both leading closed labs (FACT for absence, M).
- **Demand secured with equity.** Amazon has invested $18B in Anthropic and $50B in OpenAI. The labs committed more than $238B of compute spend in return, roughly 40% of AWS's $578B backlog (ESTIMATE, M; method in `11-aws-strategy.md`) [2][14][15]. AWS last put its AI business above a $25B run-rate at Q2 2026 earnings and gave no new figure at re:Invent (AWS-CLAIM) [3].
- **Silicon economics.** Trainium3 is GA. SemiAnalysis found it beats GB300 on cost per token at TCO across most of the curve, with weaker time to first token. AWS engineers supported that study, and AWS does not submit Trainium to MLPerf (INDEPENDENT, M) [16].
- **Day-one headroom.** Bedrock's default for Claude Opus 5.5 is 30M tokens per minute cross-region (FACT) [9]. That is what a proof of concept actually meets.
- **Measured cost per task.** List prices are identical, but Artificial Analysis measured higher cost per task on Google's Claude endpoint. At max effort it measured 1.17x Bedrock for Opus 5.5 ($11.79 against $10.04) and 1.62x for Sonnet 5.5 ($14.47 against $8.91). At low effort, Opus 5.5 on Google cost 2.7x other providers ($2.64 against $0.98). Artificial Analysis attributes most of the gap to how caching is priced and handled (INDEPENDENT, M) [7][8].
- **Incumbency converted into AI.** MUFG named AWS "one of its primary AI providers" at re:Invent (AWS-CLAIM, H) [17]. In Japan, AWS hosts 1,564 municipalities on Government Cloud against Google's 8 (INDEPENDENT, H) [18][32].

## Where Google is genuinely behind

These are like-for-like comparisons (GA with GA), not roadmap against roadmap. Full detail is in `06-gap-register.md`.

1. **Agentic and coding model quality (Behind but recoverable; rated Critical).** Claude Fable 5.2 leads the Artificial Analysis index at 65; Gemini 4 Neon and GPT-6.2 Astra score 62 (INDEPENDENT, H) [6]. Gemini 4 holds LMArena text #1–3 [19], but developers choose coding agents by model lab, and Claude Code leads every survey found (INDEPENDENT, H) [20].
2. **Enterprise LLM API spend (Materially behind).** Menlo, an Anthropic investor, puts Google at 9%, down from 21%, against Anthropic 55% and OpenAI 31% (INDEPENDENT, M) [5].
3. **Quota headroom.** A new Google customer starts with Pro-class headroom 15x to 60x below Bedrock's Opus default (ESTIMATE: 30M ÷ 2M to 500K tokens per minute; different models, so indicative only) [9][10]. Google's management itself says it is "supply constrained" (GOOGLE-CLAIM, H) [21].
4. **Price predictability.** Gemini 4 Carbon and Argon doubled to $4/$20 on 2026-12-01. Gemini 3.6–3.8 Flash doubles on 2027-01-01, and Gemini 4 cache writes are charged from 2027-01-12 (FACT, H) [11]. Claude prices are flat or falling on both clouds over the same weeks.
5. **Enterprise-ready frontier models.** Gemini 4 Neon is "available to verified enterprise customers in select regions", on the global, US and EU endpoints only (FACT, H) [22]. No Gemini 4 model is processed in Japan.
6. **Churn.** Gemini Code Assist stopped selling on 2026-10-09, Gemini 4 Argon was deprecated about 10 weeks after launch, and Vertex AI was renamed (FACT, H) [23].

Google is ahead in model latency and multimodality, available accelerators (Ironwood GA on 2026-03-31 [24]), on-premises Gemini on Google Distributed Cloud (GA since 2025-08-28 [25]), 50% batch pricing on every current Claude model [26], and in-country Gemini in India and Singapore (`13-customer-consequences.md`). In 83 capabilities we rate Google ahead in 19, at parity in 17, behind in 21, and lack evidence for 26 (`03-capability-matrix.md`).

## What AWS is promising that customers should scrutinize

AWS rarely misses a dated commitment outright: none of its 50 ledger entries is MISSED-EXPLICIT, and silicon dates have held (`04-promise-delivery-ledger.md`). Its narrative runs ahead of delivery in specific places:

- **Ergo's speed and benchmarks.** AWS claims more than 400 tokens/s. Independent measurements put the median at 147 on OpenRouter at launch and about 300 on Artificial Analysis by 12-05 (INDEPENDENT, M) [34][35]. Turbo mode is in limited preview. Ergo is verbose: $1.67 per index task against $0.41 for Claude Haiku 5.5, which scores about the same (INDEPENDENT, H) [6][12].
- **Agent trust, mostly in preview.** IAM agent identity, Greenlight, Bedrock Gateway budgets and agent discovery are preview or gated preview, mostly without prices or Region lists (FACT, H) [27][28].
- **AI Factories.** Claude can run on premises, but pricing, country list and SLA are unpublished, and named customers are only exploring (FACT for the announcement) [29].
- **Trainium access.** Trainium2 is still LIMITED-AVAILABILITY, and AWS calls Trainium3 "nearly fully subscribed". AWS says "much of" Trainium4 is already reserved (AWS-CLAIM, M) [33].
- **Undefined metrics.** The ">300,000 Bedrock customers" figure has no published definition.

Google can hold AWS to this proof standard (GA date, regions, price, quotas, lifecycle, independent benchmarks) only if it meets the standard itself. On renames, gated frontier models, TPU timing and price direction, Google's record is no better.

## Where AWS is structurally constrained

- **It does not own the frontier model.** Its fourth first-party model strategy in four years, Ergo, ranks 18th on the Artificial Analysis index (INDEPENDENT, H) [6]. The labs AWS hosts own the customer relationship, the agent runtime and the roadmap, and could leave AWS with wholesale compute (HYPOTHESIS, M; `05-path-dependency.md`).
- **The capital cycle is heavy.** Amazon guides about $220B of 2026 capex, and trailing-twelve-month free cash flow is −$42.4B (FACT) [1][2]. About 40% of the backlog depends on two labs (ESTIMATE, M).
- **It has no knowledge-worker surface at scale.** Quick Docs is in preview, with Sheets and Slides due in January 2027. Google already has Workspace.
- **APAC moves slowly.** No new region was announced, new services reach APAC late, and Ergo is served only through global or US routing (FACT, H) [12].

## The game Google should play

Six asymmetric bets, in order (`08-asymmetric-bets.md`). Each would force AWS to reverse a path dependency to respond, not just ship a feature:

1. Knowledge workers build agents in Gemini Enterprise, starting from Workspace. *Trade-off:* it competes with Microsoft as much as with AWS, and it depends on agent quality customers do not yet credit Google with.
2. Intelligence without migration: Gemini and BigQuery working on data that stays on AWS or Azure. *Trade-off:* Google earns AI and data revenue without the infrastructure revenue.
3. TPUs beyond Google Cloud, sold as systems and capacity. *Trade-off:* it draws on the same TPUs the quota fix needs.
4. Sovereign and on-premises AI on Google's own weights. *Trade-off:* published GDC prices anchor every sovereign negotiation.
5. Real-time voice and multimodal agents through contact-center partners. *Trade-off:* it shares margin and the account relationship.
6. Cost per successful task as the price basis, funded by model and silicon co-design. *Trade-off:* it caps per-token revenue while volumes grow.

What Google concedes: OpenAI's proprietary models, a large open-weight model, on-demand list prices for older GPUs, Japan municipal infrastructure migration, replacing Amazon Connect as a platform, and infrastructure in Vietnam and the Philippines.

## What Google must fix first

Six P0s, all fixes rather than bets (`09-action-plan.md`):

1. Capacity and quota headroom.
2. Price predictability before 2027-01-01.
3. Enterprise-ready frontier models: Neon ungated, a latency SLO, Gemini 4 Live GA.
4. Claude cost per task on Agent Platform.
5. Gemini 4 processed in Japan.
6. Agentic and coding model quality and efficiency.

Three decisions have dates that cannot be recovered once they pass. Letting a date pass silently is itself a decision, and the worst one:

- **D1, the 2027 capacity allocation, by 2026-12-19.** TPU and GPU supply is shared by quotas, Japan, model training, external TPU sales and cost-per-task pricing. *Trade-off:* every allocation starves something.
- **D2, a pricing doctrine, before 2027-01-01.** Either hold or phase the Flash increase for committed customers, or explain it in public. *Trade-off:* margin now against trust later.
- **D3, TPU 8 GA or a public reset, by 2026-12-31.** TPU 8t and 8i were promised for "GA later this year" on 2026-04-22 [30] and are not in the release notes [24]. *Trade-off:* a reset admits the slip; silence lets AWS tell the story.

[INPUT: current quota-increase approval times, 429 rates, Gemini pipeline lost to Bedrock on capacity or price, and TPU 8 schedule.]

## What would change this assessment

- Gemini closing the agentic and coding gap on independent indexes and in developer surveys.
- Bedrock's shared-pool reliability or throttling turning out worse than Google's in independent measurement.
- Ergo Turbo or Trainium3 reaching self-serve volume in many regions.
- Anthropic or OpenAI moving material spend or customer relationships away from AWS.
- Google publishing quota, 429 and price-lifecycle terms that match or beat Bedrock's.

The six direct answers and the four-perspective adversarial review are in `14-adversarial-review.md`.

## Sources

1. Amazon.com Announces Third Quarter Results — Amazon IR, 2026-10-29. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
2. Amazon.com Form 10-Q for the quarter ended 2026-09-30 — SEC EDGAR, 2026-10-30. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm
3. Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/
4. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
5. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
6. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
7. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
8. Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
9. Amazon Bedrock endpoints and quotas — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/general/latest/gr/bedrock.html
10. Standard PayGo — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
11. Agent Platform pricing: Gemini and Google models — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
12. Amazon Ergo-1.0 model card — AWS Bedrock User Guide, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
13. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
14. Anthropic and Amazon expand collaboration for up to 5 GW of new compute — Anthropic, 2026-04-20. https://www.anthropic.com/news/anthropic-amazon-compute
15. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
16. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
17. MUFG works with AWS to drive transformation toward an AI-native financial group — Amazon press release, 2026-12-01. https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption
18. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
19. LMArena text results — Pydantic AI Model Registry, 2026-12-04. https://pydantic.dev/models/benchmarks/lmarena/
20. The results of the 2026 Developer Survey are here! — Stack Overflow, 2026-10-06. https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/
21. 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
22. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
23. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
24. Cloud TPU release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
25. Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
26. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
27. AWS Greenlight (Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview
28. Amazon Bedrock Gateway and smart routing (gated preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
29. AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
30. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
31. Cloud Market Growth Rate Surges to Well Over 50% per Year; Q3 Revenues Reach $168 Billion — Synergy Research Group, 2026-10-29. https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion
32. Government cloud provider counts (column) — issoh, accessed 2026-12-05. https://www.issoh.co.jp/md/column/16643
33. Amazon (AMZN) Q1 2026 Earnings Call Transcript — The Motley Fool, 2026-04-29. https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/
34. Amazon Ergo 1.0 providers — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/amazon/ergo-1.0
35. Amazon Ergo — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
