# Executive readout: AWS re:Invent 2026 and the Google Cloud AI response

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## The answer in one paragraph

AWS has separated its cloud business from any single model, and re:Invent 2026 showed that the strategy works. It rents frontier intelligence and holds equity in the two labs that take most enterprise API spend. It competes on cost per token, capacity, neutrality and governance (HYPOTHESIS, M). It grew 39.3% in Q3 2026 at a 38.7% margin without a frontier model of its own (FACT) [1].

Google Cloud is winning a different contest. It added $15.5B of revenue and $7.5B of operating income year on year, against AWS's $13.0B and $6.4B. It gained two points of share while AWS lost two (FACT; INDEPENDENT) [1][2][3][4]. Part of that is lumpy TPU hardware tied to Anthropic.

Google is losing the model-vendor contest, mostly for reasons of its own: gated frontier models, thin default headroom, unpredictable prices and lifecycles, and a gap in agentic and coding quality. Pricing, lifecycle and access are policy choices that can change within two quarters. Model quality and capacity cannot change that fast.

Google should not try to out-AWS AWS. Its first move is to make Gemini the best model for agentic work, available at scale on GA terms and not on Bedrock. AWS cannot answer that through its catalog, procurement or price.

## What AWS got right

- **Neutrality.** Claude is on Bedrock at the same list price as everywhere else, and AWS is OpenAI's "exclusive third-party cloud distribution provider for OpenAI Frontier" (FACT, H) [5]. Microsoft Foundry also carries both labs. Google's Agent Platform has no OpenAI proprietary models [6].
- **Demand secured with equity.** Amazon has invested $18B in Anthropic, which it carries at about $238.7B (ESTIMATE, H), and $50B in OpenAI. The two labs' commitments are roughly 40% of AWS's $578B backlog (ESTIMATE, M) [7][8][9].
- **Terms buyers can plan around.** Bedrock offers:
  - hard published quotas (30M tokens per minute for Claude Opus 5.5) [10];
  - a 99.9% uptime SLA, against 99.5% for Google's Gemini inference [11][12];
  - priced Capacity Blocks;
  - silicon delivered on its announced dates.

  On reserved windows, Trainium3 is at price parity with Ironwood (ESTIMATE) [13][14].
- **The incumbent contract.** For an AWS-primary buyer, Bedrock spend draws down commitments the customer has already signed. MUFG named AWS "one of its primary AI providers" (AWS-CLAIM, H) [15]. In Japan's Government Cloud, AWS hosts 1,564 municipalities against Google's 8 (INDEPENDENT, H) [16][17].

## Where Google is genuinely behind

The comparisons are GA with GA. Detail is in `06-gap-register.md`.

1. **Agentic and coding quality (Critical).** Claude Fable 5.2 scores 65 on the Artificial Analysis index, against 62 for Gemini 4 Neon [18]. Claude Code leads every developer survey found [19]. Gemini 4 holds LMArena text #1–3 [20].
2. **Share of enterprise API spend (High).** Google's share is 9%, down from 21%, against 55% for Anthropic (INDEPENDENT, M) [21]. The source, Menlo, is an Anthropic investor. Its fieldwork predates every Gemini 4 release, so it cannot separate quality from availability.
3. **Capacity and quota.** Google's Pro-class thresholds are indicatively 3x to 60x below Bedrock's Opus default, depending on spend tier (ESTIMATE; different mechanisms) [10][22]. The real evidence is documented 429 errors and management's own "supply constrained" (GOOGLE-CLAIM, H) [23].
4. **Price and lifecycle predictability.**
   - The Carbon and Argon launch promotion ended on 2026-11-30.
   - Flash list prices double on 2027-01-01.
   - Failed long outputs are billed.
   - From 2026-12-15, Gemini API requests to Argon will be routed silently to Carbon [24][25].
5. **Enterprise-ready frontier models.** Neon is gated to "verified enterprise customers in select regions" [26]. There is no Gemini 4 latency SLO, and Gemini 4 Live is not on Agent Platform.
6. **Churn.** Code Assist stopped selling, Argon was deprecated on the Gemini API after about 10 weeks, and Vertex AI was renamed [27].

Google is ahead in:
- scale-up domain size: 9,216-chip pods against 144 chips [28][13];
- shipped on-premises Gemini [29];
- 50% Claude batch pricing [30];
- in-country Gemini in India and Singapore.

It has no general latency lead and no lead in available silicon. Across 83 capabilities we rate Google ahead in {AHEAD}, at parity in {PARITY}, behind in {BEHIND}, with insufficient evidence for {INSUFF} (`03-capability-matrix.md`).

## What AWS is promising that customers should scrutinize

AWS rarely misses a dated commitment outright. Where its narrative runs ahead of delivery (`04-promise-delivery-ledger.md`):

- **Ergo.** AWS claims more than 400 tokens/s. Artificial Analysis measured about 300 on 2026-12-05, and OpenRouter's launch-week median was 147 (INDEPENDENT, M) [31][32]. Its coding benchmarks are AWS's own, and Turbo mode is in limited preview [33].
- **Trainium.** The ">2x tokens per dollar against GB300" claim rests on one AWS-assisted study [34]. Trainium3 is "nearly fully subscribed" (AWS-CLAIM) [35].
- **Agent trust.** IAM agent identity, Greenlight and Bedrock Gateway are mostly in preview, and mostly unpriced [36][37].
- **AI Factories.** No price, SLA or country list has been published [38]. Google has not published these for its on-premises Gemini either.

## Where AWS is structurally constrained

- **Roadmap control and model margin, not growth.** The labs set the price, lifecycle and availability of the models customers most want. Lab features can reach other clouds first [39]. Whether AWS ends up as wholesale compute is unresolved (HYPOTHESIS, L).
- **Concentration and capital.** About $220B of capex, and trailing free cash flow of −$42.4B [1][7]. Google carries a similar Anthropic concentration: up to about 55% of its backlog (ESTIMATE, L), and a 2027 Broadcom ramp "dependent on Anthropic's continued commercial success" [40].
- **Scale-up and capacity.** AWS's largest domain is 144 chips until Trainium4 arrives in H2 2027. Capacity is short through 2027.
- **No office suite.** AWS reaches knowledge workers through Quick and through Claude seats sold in its Marketplace.

## The game Google should play

**Foundation move:** a Gemini lead on agentic work, available at scale, on GA terms, and not on Bedrock. *Trade-off:* it competes for the same TPUs as the quota fix and external TPU sales.

**Five bets, in order** (`08-asymmetric-bets.md`):

1. **TPUs beyond Google Cloud,** before external Trainium sales (end-2027). *Trade-off:* uses scarce TPUs, and sales to Anthropic fund a rival.
2. **Knowledge workers in existing Workspace estates.** The defined anchor is 8M+ paid seats, about $2.9B a year at list (ESTIMATE) [41]. *Trade-off:* the real rival is Microsoft 365.
3. **Cost per successful task as the price basis.** *Trade-off:* caps per-token revenue; credible only once Gemini reaches the cost frontier.
4. **Sovereign and on-premises AI on Gemini weights.** This is a 6–12 month lead, not a structural one. *Trade-off:* published prices anchor every negotiation.
5. **Intelligence without migration in multicloud estates.** *Trade-off:* AWS bills the egress [42], and Google earns AI revenue without the infrastructure revenue.

**Google concedes:**
- OpenAI's proprietary models;
- a large open-weight model;
- on-demand prices for older GPUs;
- Japan municipal infrastructure migration;
- replacing Amazon Connect;
- infrastructure in Vietnam and the Philippines.

Real-time voice drops from a bet to a P1 product play.

## What Google must fix first

Six P0s (`09-action-plan.md`):

1. **Capacity, quota and reliability terms.** This is the gating P0. Publish per-model quotas, a 429 rate and an uptime SLA that matches 99.9%.
2. **Price and lifecycle policy.** No silent substitution, no billing for failed outputs, six months' notice, and price changes only on new versions.
3. **Enterprise-ready frontier models.** Publish dates to ungate Neon, a Gemini 4 latency SLO, and Gemini 4 Live GA on Agent Platform.
4. **Claude cost per task: verify, then fix.** Artificial Analysis measured Google's endpoint at 1.17x Bedrock at Opus Max effort and 2.7x other providers at low effort, in one five-day window, with identical cache prices (INDEPENDENT, M) [43][44]. Reproduce it before conceding on price.
5. **TPU 8 GA or a public reset by 2026-12-31.** TPU 8 was promised for "GA later this year" [45] and is not in the release notes [28].
6. **Agentic and coding quality.** There is no 90-day fix, so fund it.

Japan in-country Gemini moves to P1: MUFG is an AWS win, and nothing shows that Google competed.

| By | Decision | Trade-off |
|---|---|---|
| 2026-12-15 | Make the Argon auto-route opt-in, or defer it | Higher serving cost |
| 2026-12-19 | D1: allocate 2027 capacity by margin per accelerator-hour, with a lab tranche and floors for committed customers | Strategic uses without revenue lose priority |
| 2026-12-28 | D2: decide the Flash price on December data | Margin and rationing now, against trust later |
| 2026-12-31 | D3: ship TPU 8 GA, or reset the date publicly | Credibility now, against a larger loss in January |

[INPUT: quota approval times, 429 rates, pipeline lost on capacity or price, December retention at list, TPU 8 schedule.]

## What would change this assessment

- **Recovery on independent measures:** Gemini closing the agentic gap, or a post-Gemini 4 spend survey showing recovery.
- **The Claude cost-per-task gap:** an independent reproduction, or refutation.
- **The labs:** Anthropic or OpenAI moving spend away from AWS, or Anthropic's growth slowing, which would also hit Google's TPU revenue.

The four-perspective adversarial review, the explicit items and the six direct answers are in `14-adversarial-review.md`.

## Sources

1. Amazon.com Announces Third Quarter Results — Amazon IR, 2026-10-29. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
2. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
3. Cloud Infrastructure Services Market, Q3 2026 Update — Synergy Research / TechInsights, 2026-10-30. https://techinsights.com/blog/global-cloud-market-q3-2026-growth
4. Worldwide market share of leading cloud infrastructure service providers (Synergy Q1 2026) — Statista, accessed 2026-12-05. https://www.statista.com/chart/18819/worldwide-market-share-of-leading-cloud-infrastructure-service-providers/
5. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
6. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Microsoft, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
7. Amazon.com Form 10-Q for the quarter ended 2026-09-30 — SEC EDGAR, 2026-10-30. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm
8. Anthropic and Amazon expand collaboration for up to 5 GW of new compute — Anthropic, 2026-04-20. https://www.anthropic.com/news/anthropic-amazon-compute
9. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
10. Amazon Bedrock endpoints and quotas — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/general/latest/gr/bedrock.html
11. Amazon Bedrock Service Level Agreement — AWS, page dated 2023-10-04 (fetched 2026-12-05). https://aws.amazon.com/bedrock/sla/
12. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
13. Amazon EC2 Trn3 UltraServers — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/instance-types/trn3/
14. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
15. MUFG works with AWS to drive transformation toward an AI-native financial group — Amazon press release, 2026-12-01. https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption
16. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
17. Government cloud provider counts (column) — issoh, accessed 2026-12-05. https://www.issoh.co.jp/md/column/16643
18. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
19. The results of the 2026 Developer Survey are here! — Stack Overflow, 2026-10-06. https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/
20. LMArena text results — Pydantic AI Model Registry, 2026-12-04. https://pydantic.dev/models/benchmarks/lmarena/
21. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
22. Standard PayGo — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
23. 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
24. Agent Platform pricing: Gemini and Google models — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
25. Models (Gemini API) — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/models
26. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
27. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
28. Cloud TPU release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
29. Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
30. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
31. Amazon Ergo 1.0 providers — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/amazon/ergo-1.0
32. Amazon Ergo — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
33. Amazon Ergo-1.0 model card — AWS Bedrock User Guide, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
34. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
35. Amazon (AMZN) Q1 2026 Earnings Call Transcript — The Motley Fool, 2026-04-29. https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/
36. AWS Greenlight (Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview
37. Amazon Bedrock Gateway and smart routing (gated preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
38. AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
39. Claude Fable 5.2 and Mythos 5.2 — Anthropic, 2026-11-09. https://www.anthropic.com/news/claude-fable-and-mythos-5-2
40. Broadcom Inc., Form 8-K — SEC, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
41. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
42. BigQuery release notes — Google Cloud docs, fetched 2026-12-05 (entries 2026-11-02 and 2026-11-25). https://docs.cloud.google.com/bigquery/docs/release-notes
43. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
44. Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
45. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
