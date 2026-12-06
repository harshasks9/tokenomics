# AWS strategy, reverse-engineered

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

This document infers AWS's AI strategy from what AWS shipped, priced, funded and said at re:Invent 2026 (2026-11-30 to 2026-12-04) and in the 12 months before it. Facts, vendor claims, independent observations and our own hypotheses are labelled separately. Every estimate shows its method. Where an inference about intent cannot be tested against public evidence, it is labelled HYPOTHESIS.

## Bottom line

- AWS is building an AI utility, not an AI model company. Its capital, contracts and silicon all point at the same goal: be the cheapest and largest place to run other people's frontier models, and own the governance and data layers around them (HYPOTHESIS, M).
- The financial engine is Trainium plus owned capacity. AWS says owned capacity earns "about 3,500 basis points better operating margins" than colocation or neocloud capacity, and that Trainium "powers the majority of customer usage in Bedrock" (AWS-CLAIM) [3][7].
- The demand engine is two frontier labs, secured with equity. Amazon has invested $18B in Anthropic and $50B in OpenAI. In return the labs committed more than $238B of compute spend, roughly 40% of AWS's $578B backlog (ESTIMATE, M; method in the economic architecture section) [2][9][11][12].
- Most new revenue pools announced at re:Invent are in preview. Near-term revenue stays infrastructure-led: compute, storage and tokens served on AWS silicon (HYPOTHESIS, M).
- The main strategic risk to AWS is not a weak first-party model. It is that the labs it hosts own the model roadmap and, increasingly, the agent harness. Customer ownership is shared for now: AWS holds billing, identity and procurement. Whether AWS ends up with only wholesale compute is unresolved (HYPOTHESIS, L). Document 05 models this.
- For Google, the strongest read-across is that AWS has separated its cloud strategy from any single model. It rents frontier intelligence, holds equity in the two labs that take about 86% of measured enterprise API spend, and competes on cost per token, capacity, neutrality and governance (HYPOTHESIS, M; the 86% is Menlo's September 2026 survey, and Menlo is an Anthropic investor) [65]. Google's response cannot rest on model quality alone.
- AWS is not ahead on every financial measure. Year on year to Q3 2026, Google Cloud added more revenue ($15.5B against $13.0B) and more operating income ($7.5B against $6.4B), and between Q1 and Q3 2026 gained two points of share while AWS lost two (FACT; INDEPENDENT) [1][75][73][107]. Google is winning the compute contest and losing the model-vendor contest. Two caveats apply to Google's side: up to 14–19% of its Q3 Cloud revenue may be lumpy TPU system sales (ESTIMATE, L), and both clouds' backlogs lean on Anthropic. The economic architecture section sets out both sides.

## What AWS is trying to become over 3–5 years

HYPOTHESIS (M): AWS wants to become the default utility for AI, in the way it became the default utility for general compute. That means the lowest-cost and largest-capacity supplier of AI compute, built on its own silicon, power and buildings. It also means the neutral exchange where enterprises buy any leading model under one bill, one identity system and one security perimeter. Finally, it means the control plane that governs, audits and pays for agents, wherever they run. The plan does not depend on owning the best model; the price is less control over the model roadmap and model margin. It needs the labs to keep filling its capacity, the enterprise to keep its data and procurement on AWS, and Trainium to keep its unit costs below the GPU market. Jassy's statement that "there has never been a trillion dollar revenue business, and we may have two of them in the next 5-10 years" (AWS-CLAIM, M, machine-assisted transcript) [3] describes the scale of the ambition. AWS's run-rate was $184B in Q3 2026 (FACT) [1].

Evidence for this reading:

1. **Capital is the strategy.**
   - Amazon guides about $220B of 2026 capex. Trailing-twelve-month free cash flow fell to −$42.4B in Q3 2026 (FACT, H) [1][2].
   - The 10-Q discloses $883.6B of total commitments and a loan facility of up to about $80B for infrastructure purchases from Q1 2027 (FACT, H) [2].
   - AWS sold 75% of two joint ventures holding 13 powered shells to Blackstone for about $5B and leased them back (FACT, H) [28]. This recycles capital into more build-out.
   - Jassy plans to double 2025 power capacity by the end of 2027, and says demand will exceed capacity in 2026 and 2027 (AWS-CLAIM, H) [4][3].
2. **Silicon is the margin engine.**
   - "At scale, we expect Trainium will save us tens of billions of capex dollars per year" (AWS-CLAIM) [6].
   - Jassy reported "over $225 billion in revenue commitments for Trainium" and said Trainium3 is "nearly fully subscribed" (AWS-CLAIM, M) [5].
   - The custom-chip business (Graviton, Trainium and Nitro) passed a $25B run-rate in Q2 2026 (AWS-CLAIM, H) [4]. AWS plans to "begin external sales of Trainium by the end of 2027" (AWS-CLAIM, M) [3].
3. **Labs are the anchor tenants.**
   - Anthropic committed more than $100B over 10 years and up to 5 GW (FACT, H) [9].
   - OpenAI committed about $100B over 8 years, including about 2 GW of Trainium from 2027, on top of an earlier $38B deal (FACT, H) [11][12].
4. **Bedrock is positioned as an exchange, not a showcase for Amazon models.**
   - Claude, OpenAI's GPT-6 family, open-weight models and Amazon's own Ergo all sit on Bedrock [8][15].
   - Jassy says Bedrock could become "a pillar business comparable in scale to EC2" (AWS-CLAIM, M) [3].
   - At re:Invent AWS launched Bedrock Gateway with smart routing, which also works with external models (gated preview) [39].
5. **Governance and data are the lock.**
   - Agent identity in IAM, Credential Broker, Greenlight, Continuum for agents and AI cost governance were all launched or extended at re:Invent (mostly preview) [40][41][42][43][44].
   - AWS Context, its free context-graph service, went GA, and Athena moved to a DuckDB engine (preview) [47][48].
   - Security Hub and Systems Manager automation now reach into Google Cloud, and Systems Manager into Azure (FACT, H) [82][86].
6. **AWS stopped resetting its own frontier-model line and pivoted to an open-weight showcase.**
   - The Nova flagships were reported as winding down in July 2026 (INDEPENDENT, M) [21].
   - There was no Nova announcement at re:Invent. Ergo launched as an open-weight model priced at $1/$3 per 1M tokens (FACT, H) [16][17].
   - Amazon has not left model research. Ergo comes from Amazon Frontier Model Research, inside an AGI and silicon organization that reports to the Amazon CEO, and OpenAI builds custom models for Amazon applications (FACT, H) [16][74][11].

Evidence against, or complicating, this reading:

- AWS still ships apps above the developer: Kiro, Quick, Connect, Transform and Ops Agent [49][50][77][81]. This suggests it does not want to be only a utility.
- AWS's AI margins are "still lower than the core business" (AWS-CLAIM, M) [3]. A utility strategy only works if those margins converge.
- AWS is growing more slowly than the market. It grew 39.3% in Q3 2026 while the market grew about 55%. Its share fell from 28% in Q1 2026 to 26%, while Google's rose from 14% to 16% (FACT and INDEPENDENT, H) [1][73][107]. A utility can win on cost and still lose share.
- The utility goal needs capacity AWS does not yet have. Jassy says demand exceeds supply through 2027 (AWS-CLAIM) [4].

## Area by area

Each area gives what AWS did, then the inferred intent. "Before" covers roughly the 12 months to re:Invent.

### Foundation models

- **At re:Invent.** Ergo 1.0: open weights, 1.1T total and 55B active parameters, $1/$3 per 1M tokens on Bedrock (FACT, H) [16][17]. Ergo was presented as "co-designed with Trainium" [16]. Turbo mode, claimed at about 2,200 tokens/s on Trainium3SR, is in limited preview (AWS-CLAIM) [25]. Daybreak Red (GPT-6 Cyber), Daybreak Blue (GPT-6 Sol) and GPT-6 Luna were listed for eligible customers only (FACT, H) [15]. The price list shows ungated prices for base GPT-6 Sol and Luna, which are probably GA (HYPOTHESIS, M) [38].
- **Before.** Claude Opus 5.5 and Fable 5.2 launched the same day on all three clouds (FACT, H) [33]. OpenAI's GPT-5.6, GPT-6 Astra and GPT-6.2 Astra and Sol reached Bedrock during 2026 [14][15].
- **Independent read.** Ergo scores 38 on the Artificial Analysis index, rank 18. Fable 5.2 scores 65, GPT-6.2 Astra 62 and Gemini 4 Neon 62 (INDEPENDENT; H for rank order, M for exact values) [18]. Ergo is the top US open-weights model on that index (INDEPENDENT, H) [19]. eWeek noted the launch came with few independent performance details [70].
- **Intent (HYPOTHESIS, M).** AWS has chosen to rent frontier intelligence and own the substrate. Its own model work now serves three narrower aims: a cheap open-weight option for agentic coding, a proof point for Trainium, and protection of "enterprise exhaust" from rival labs, in TechCrunch's framing [93].

### Bedrock and aggregation

- **At re:Invent.**
  - Bedrock Gateway and smart routing (gated preview; works with external models) [39].
  - AI cost governance in Billing and Cost Management (GA) [40].
  - Trusted-access programs that formalize provider-specific retention rules (FACT, H) [15].
  - Claude Managed Agents for Bedrock (public preview, 14 Regions), with no additional charge during the preview [36]. Anthropic's $0.08 per session-hour applies only on its own platform, and its pricing page says those rates do not apply on Bedrock (FACT, H) [37]. Managed Agents for OpenAI (public preview) [14].
- **Before.** Bedrock spend grew 170% quarter on quarter in Q1 2026. In Q3 2026, Fortune 500 Bedrock spend was up about 7x year on year and tokens about 17x (AWS-CLAIM, H) [5][1]. At re:Invent AWS claimed more than 300,000 Bedrock customers (AWS-CLAIM) [7].
- **Independent read.** SemiAnalysis estimates Bedrock at about a $5.5B run-rate in Q1 2026, about 37% of AWS AI revenue, with 80–90% or more of customers using Anthropic models. It models Bedrock EBIT at about 55% (INDEPENDENT, M) [22].
- **Pricing.** Claude list prices are identical on Anthropic's API, Bedrock and Google's Agent Platform. Bedrock has no batch tier for the newest Claude models, but sells a Reserved tier (FACT, H) [37][38].
- **Intent (HYPOTHESIS, M).** Bedrock is meant to be the place where the model choice is made and billed. Smart routing moves the selection decision from the developer to AWS. That raises AWS's leverage over every model supplier, its own included.

### Amazon's own models

- **At re:Invent.** Ergo only. No Nova, Nova Forge or Nova Act announcement was found in the window (FACT, H for "not found") [8].
- **Before.** Titan, then Nova (2024-12), then Nova 2 and Nova Forge (2025-12). July 2026 reports said Nova Premier, Omni, Reel and Canvas were being retired while Nova 2 Lite, Nova 2 Sonic and Forge continued (INDEPENDENT, M) [21]. A December 2025 reorganization put AGI, Nova, custom silicon and quantum under one leader reporting to the Amazon CEO (FACT, H) [74].
- **Independent read.** The Ergo licence drew criticism. Third-party hosts on OpenRouter undercut Bedrock's Ergo price, and structured-output error rates of 35–51% were reported there (INDEPENDENT, M) [20].
- **Intent (HYPOTHESIS, M).** AWS's first-party model line resets every 12 to 18 months. Ergo signals a narrower ambition: open weights that run best on Trainium, aimed at cost-sensitive agentic coding.

### Anthropic dependency

- **At re:Invent.** Claude through Bedrock in AWS AI Factories, on premises (status ambiguous; named customers only "exploring"); Claude Managed Agents for Bedrock (preview) [34][35][36].
- **Before.**
  - The April 2026 deal: more than $100B over 10 years, up to 5 GW, "nearly 1 GW" by the end of 2026, and a "Claude Platform on AWS" that was "coming soon" (FACT, H) [9].
  - Amazon has invested $18B [2][10]. The Q3 2026 10-Q carries the stake at $238.7B: $146.2B of convertible notes at fair value plus $92.5B of preferred stock (ESTIMATE, H; sum of two 10-Q lines) [2].
  - The commercial agreement includes "obligations tied to AWS chip performance" (FACT, H) [2].
- **Anthropic's other clouds.** Google supplies up to 1M TPUs, "well over a gigawatt" in 2026 [29], plus "multiple gigawatts" via Broadcom from 2027 [30]. Microsoft and NVIDIA have $30B of Azure compute and up to 1 GW [31]. Anthropic still calls Amazon its "primary cloud provider and training partner" (OTHER-CLAIM, H) [30]. In September 2025 SemiAnalysis said "most of Anthropic's inference is believed to run on Google Cloud" (INDEPENDENT, L–M) [23]. No public figure on the current split was found.
- **Feature parity.** Claude models launch the same day on all three clouds. The Fable 5.2 fast mode was listed for Anthropic's platform, Google Cloud and Microsoft Foundry, but not AWS (FACT as stated, M) [33].
- **Google's exposure is similar.** By the same quarter-jump method used for AWS below, Google's backlog rose $85B in Q4 2025, the quarter of Anthropic's TPU deal, and $222B in Q1 2026, which Google said included TPU hardware deals. Together that is $307B, up to about 55% of its $561B backlog (ESTIMATE, L, upper bound) [106][108][101][105]. Broadcom's 3.5 GW of TPU supply from 2027 is "dependent on Anthropic's continued commercial success" (FACT, H) [110]. Alphabet's equity in Anthropic is not in this evidence base (Not in evidence).
- **Intent (HYPOTHESIS, M).** AWS has hedged its dependency through ownership, not exclusivity. If Anthropic wins, Amazon wins through equity gains and through compute revenue. The cost is that AWS controls neither the Claude roadmap nor where Anthropic places incremental capacity. Anthropic is a shared concentration risk for both clouds, not a constraint for AWS and a hedge for Google. Amazon's exposure is partly offset by its equity; Google's offset is not in evidence.

### OpenAI

- **At re:Invent.** GPT-6 Cyber and the Daybreak variants for eligible customers; base GPT-6 Sol and Luna probably GA (HYPOTHESIS, M). Same-day launches promised for future cyber models, starting with GPT-6.2 Cyber ("coming soon"). Managed Agents for OpenAI (public preview). OpenAI on premises through AI Factories (status unresolved). Joint forward-deployed engineering. Up to $25M in OpenAI-funded AWS credits (FACT and OTHER-CLAIM, H) [14][15].
- **Before.** gpt-oss on Bedrock (2025-08). A $38B GPU deal (2025-11) [12]. A $50B Amazon investment and about $100B of added commitments (2026-02), which made AWS the "exclusive third-party cloud distribution provider for OpenAI Frontier" (FACT, H) [11]. GPT-6.2 Astra and Sol were GA on Bedrock by 2026-11-17 (FACT, H) [15].
- **Open question.** Microsoft keeps "Azure API exclusivity until AGI" [13]. We found no public explanation of how OpenAI's proprietary models reach Bedrock under that term (gap).
- **Intent (HYPOTHESIS, M).** OpenAI is AWS's second anchor tenant and its hedge against Anthropic leverage. It also gives Bedrock the two most-used enterprise model families. Microsoft Foundry carries both as well; Google's Agent Platform carries Claude but not OpenAI's proprietary models (FACT, M) [31].

### Silicon

- **At re:Invent.**
  - Trainium3SR, an SRAM-heavy decode chip (limited preview) [25].
  - Trainium4 targets raised to 10x FP4 performance, with UltraServers in H2 2027 (AWS-CLAIM) [7].
  - Graviton5 and Nitro v7 [25]. A restatement of "2 million more NVIDIA GPUs", first announced in August 2026 [27].
- **Before.** Trainium2 and Trainium3 are shipping. Trainium2 met its date but is rated LIMITED-AVAILABILITY in this study's delivery ledger: it reached GA in one region through Capacity Blocks [104], and AWS called it "largely sold out" in April 2026 (AWS-CLAIM) [5]. Project Rainier runs about 500,000 Trainium2 chips; Anthropic says it uses "over one million" (AWS-CLAIM and OTHER-CLAIM) [9].
- **Independent read.**
  - SemiAnalysis (2026-11-27, with AWS engineering support) finds Trainium3 with vLLM beats GB300 on cost per token at TCO across most of the curve. Time to first token is weaker (INDEPENDENT, M) [24].
  - i10x estimates Trainium3SR saves only 2–24% of agent task time, because decode is only part of a task (INDEPENDENT, L–M) [26].
  - Only Google has an MLPerf result for its current chip. In MLPerf Training v6.1 (2026-11-16), Ironwood trained DeepSeek-V3 671B on 8,192 chips in 1.70 minutes, about the same accelerator-hours as NVIDIA's 10,240 GB300 GPUs in 1.38 minutes (FACT, H for the times; ESTIMATE, M for the ratio) [112]. AWS has never submitted Trainium, and no Ironwood MLPerf Inference result exists (FACT, H) [111]. Both vendors took part in the SemiAnalysis studies of their chips [24].
- **Intent (HYPOTHESIS, H).** Trainium exists to take NVIDIA's margin out of AWS's cost base, and to give AWS a price floor no GPU reseller can match. Selling racks externally from 2027 would extend this from a cost lever into a product.

### Agents

- **At re:Invent.**
  - AgentCore payments (GA), Connections (preview), fleet cost visibility, cheaper evaluations [45].
  - IAM agent and workload identity (preview), Credential Broker (preview) and Greenlight (automated reasoning for agents, preview) [41][42][43].
  - Managed Agents for Claude and OpenAI (preview) [36][14].
  - The AgentCore harness defaults to Strands with Claude Opus 5 (FACT, H) [45].
- **Before.** AgentCore went GA on 2025-10-13 in 9 Regions [102]. Bedrock Agents Classic entered maintenance on 2026-07-30, with customers told to move to AgentCore (FACT, H) [54]. AWS cites "tens of thousands" of AgentCore customers (AWS-CLAIM) [7].
- **Independent read.** Strands, AWS's open-source SDK, had 38.7M PyPI downloads in 30 days, against 11.6M for Google's ADK and 7.6M for bedrock-agentcore (INDEPENDENT, H for counts; downloads are not usage) [67].
- **Intent (HYPOTHESIS, M).** AWS gives the framework away (Strands supports many model providers [46]) and charges for the runtime, identity, policy and tokens underneath. Hosting the labs' own managed-agent harnesses concedes the harness to the labs but keeps execution, identity and billing on AWS.

### Coding and the SDLC

- **At re:Invent.** Kiro Crew (a shared team agent), memory import from Claude Code and Codex, enterprise management, a VS Code extension, KiroBench, and a shared Kiro and Quick licence [79][103][80][51]. Transform for mainframe, with Cognition's Devin inside it [78]. Ops Agent, renamed from DevOps Agent [77].
- **Before.** Q Developer IDE plugins reach end of support on 2027-04-30, with users moved to Kiro (FACT, H) [53].
- **Independent read.** Claude Code is used by 65.5% of Stack Overflow respondents. Amazon is not listed among LLM providers. AWS is the most-used cloud at 41.8% (INDEPENDENT, H) [66]. Menlo, an Anthropic investor, puts lab-built products at 70% of coding-app spend (INDEPENDENT, M) [65]. On KiroBench, AWS's own benchmark, the best result was Claude Opus 5.5 at 73.6%; Ergo was not reported (FACT, H) [80].
- **Intent (HYPOTHESIS, M).** AWS is not trying to win the developer's editor against Claude Code or Codex. It is trying to own the enterprise SDLC control points: team memory, governance, review, legacy modernization and operations. Importing Claude Code and Codex memory into Kiro concedes the individual tool and competes for the team layer.

### Knowledge workers

- **At re:Invent.** Quick Docs (preview), with Sheets and Slides due in January 2027. Industry versions of Quick, proactive capabilities, and the Kiro licence bundle [50][51]. Six months of Quick free for attendees (AWS-CLAIM) [7]. Anthropic listed a Claude Enterprise seat in AWS Marketplace and Claude Desktop running through Bedrock [35].
- **Before.** Q Business went into maintenance on 2026-07-30, with migration to Quick (FACT, H) [52]. Quick Suite user tiers run from $3 to $40 per user-month, plus a $250 monthly account fee (FACT, H) [99].
- **Independent read.** Corey Quinn notes AWS's record of retired productivity apps and the multiple prior names of today's Quick [68][69]. Named customers include Allianz, with about 100,000 users through Quick (AWS-CLAIM) [8]. MUFG named AWS "one of its primary AI providers" (AWS-CLAIM) [62].
- **Intent (HYPOTHESIS, L–M).** AWS keeps a first-party seat product but distributes a rival's seat (Claude Enterprise) in its own marketplace. The seat is not where AWS expects to make money. The tokens and the AWS-billed procurement behind the seat are.

### Data

- **At re:Invent.** AWS Context GA with free graph creation (us-east-1, us-west-2 and eu-west-1 only; Snowflake and Databricks connectors in preview) [47]. Athena powered by DuckDB (preview), with EMR and Redshift to follow "through 2027" [48]. Also S3 Vectors hybrid search [97], Aurora PostgreSQL branching (preview) [96], OpenSearch Memory (GA) [94] and ExtendDB, which runs the DynamoDB API anywhere [95].
- **Before.** A June 2026 batch of service changes put several older AI and search services, including Kendra and Q Business, into maintenance (FACT, H) [55].
- **Intent (HYPOTHESIS, M).** AWS makes the semantic layer free and adopts an open engine (DuckDB) so that agents find enterprise data on AWS without a migration project. The money is in storage, compute and the tokens the context drives. The product overlap is real: OpenSearch Memory and AgentCore Memory solve the same problem.

### Inference economics

- **At re:Invent.** Trainium3SR for fast decode; Bedrock Gateway smart routing; AI cost governance; ElastiCache distributed KV cache for self-hosted models; Lambda GPU functions [25][39][40][8].
- **Before.** Bedrock cut Sonnet 5.5 cache-read prices by 50%. Ergo's Flex and Batch tiers are priced the same as Standard (FACT, H) [38].
- **Intent (HYPOTHESIS, M).** AWS competes on cost per task, not list price per token. List prices on Claude are fixed by Anthropic and identical across clouds [37]. So AWS's levers are caching, routing, reserved capacity and silicon cost, all of which favor the customer who stays inside AWS.

### Security and governance

- **At re:Invent.** Greenlight [41]; IAM for agents [42]; Credential Broker, which issues OAuth tokens for Snowflake, Databricks, Salesforce, Azure and Google Cloud [43]; Continuum for agents (gated preview), which uses Anthropic and OpenAI cyber models [44]; WAF discovery and protection of LLM, MCP and A2A endpoints [98].
- **Before.** Continuum GA in October 2026 [44]. Security Hub extended to Google Cloud (2026-11-17) [82].
- **Independent read.** SiliconANGLE's takeaway was that "provable security could unlock enterprise agents" (INDEPENDENT, M) [91].
- **Intent (HYPOTHESIS, M).** Security is AWS's argument for why agents should run on AWS even when the model comes from a lab. It is also being extended across clouds so that AWS stays the control plane when workloads do not.

### Marketplace and partners

- **At re:Invent.** About 6,000 AI agents and tools listed (AWS-CLAIM) [8]. Agent mode, Express Checkout for buyers without an AWS account, and Data-as-a-Service [84]. A Forward Deployed Engineering competency with 22 partners [57]. Salesforce reports more than $8B of Marketplace sales (OTHER-CLAIM) [8].
- **Before.** Listing fees of 3% for SaaS public offers and 1.5–3% for private offers (FACT, H) [56]. Amazon reported a $1B commitment to AWS forward-deployed engineering in Q2 2026 (AWS-CLAIM) [4].
- **Intent (HYPOTHESIS, M).** Procurement is AWS's quiet moat. A model or agent bought through Marketplace draws down an enterprise's committed AWS spend. That keeps AWS in the transaction even when a lab or ISV owns the product.

### Sovereign AI

- **At re:Invent.** Claude and OpenAI models in AI Factories, in customer data centers, with Nitro "zero operator access" (AWS-CLAIM). There is no published price or SLA, a reported 3–6 month lead time, and named customers only "exploring" (INDEPENDENT, M) [34][14]. The Register summarized the pitch as running Claude "so you don't have to trust Anthropic with your data" [58]. No new Region (FACT, H) [59].
- **Before.** The AWS European Sovereign Cloud gained services such as CloudFront, but we found no Bedrock or AI accelerators in it (FACT, H for "not found") [60]. In August 2026 AWS and NVIDIA announced 100,000-GPU, IL6+ AI factories for the US government (AWS-CLAIM) [27]. On Japan's Government Cloud, 1,564 municipalities use AWS and 8 use Google (INDEPENDENT, H) [61].
- **Intent (HYPOTHESIS, M).** AWS answers sovereignty by extending its stack into the customer's building, rather than by building more sovereign Regions. The pitch is "frontier models without trusting the lab", which Google Distributed Cloud cannot make for Claude or OpenAI today on the evidence we have.

### Physical AI

- **At re:Invent.** G7 bare-metal instances for physical-AI simulation [64]. Amazon Discovery Labs: up to $100M for AI-driven robotic materials research with Lila Sciences, internal at first, with customer access planned for H2 2027 [63]. DoorDash presented its Dot robot on stage (OTHER-CLAIM) [7].
- **Before.** The August 2026 NVIDIA agreement framed the 2M additional GPUs as infrastructure "for agentic and physical AI" [27].
- **Intent (HYPOTHESIS, L).** Physical AI is a compute-demand category for AWS, not a platform play. AWS has no robotics foundation model. Google ships robotics variants of Gemini [83].

### AI-native startups

- **At re:Invent.** No startup-specific program was found. The $25M of OpenAI-funded credits targets essential-services customers, not startups [14].
- **Before.** AWS names startups training or serving on Trainium, including Decart, Cartesia, poolside and others (AWS-CLAIM) [85]. AWS Activate terms were not captured (gap). Google offers up to $350K of credits for AI startups over two years (FACT, H) [76].
- **Independent read.** In Menlo's survey, open-source models are 19% of tokens but 4% of spend (INDEPENDENT, M; Menlo is an Anthropic investor) [65]. Stack Overflow's 2026 survey does not list Amazon among LLM providers [66].
- **Intent (HYPOTHESIS, L–M).** AWS courts AI-native startups mainly as compute buyers, through Trainium capacity, rather than as model or agent-platform customers.

## Economic architecture

### Stance by layer

| Layer | AWS stance | Evidence | Revenue pool defended or created |
|---|---|---|---|
| Power and data centers | Monetize. Owned capacity is the core margin source. | "About 3,500 basis points" better margins on owned capacity (AWS-CLAIM) [3]; Blackstone sale-leaseback [28]; power to double by end-2027 [4] | Defends the EC2 and infrastructure pool; creates lab-scale capacity contracts |
| Silicon | Monetize and use as a cost lever. Commoditize NVIDIA where possible. | Chips run-rate above $25B [4]; "save us tens of billions of capex dollars per year" [6]; external rack sales by end-2027 [3] | Defends compute margin; creates a merchant-silicon pool from 2027 (promised) |
| Compute (GPU and Trainium instances) | Monetize. GPUs at lower margin; Trainium at higher margin (HYPOTHESIS). | 2M more NVIDIA GPUs [27]; Trainium3 "nearly fully subscribed" [5] | Defends; the largest share of AI revenue today (HYPOTHESIS, M) |
| Model hosting (Bedrock) | Monetize through an infrastructure fee and revenue share. Do not compete on list price. | Identical Claude list prices [37]; Bedrock about 37% of AWS AI revenue (INDEPENDENT, M) [22]; Reserved tier [38] | Creates a token pool, partly a toll on lab revenue |
| Models | Commoditize. Neutral catalog; open-weight first-party model at low price. | Ergo at $1/$3 [17]; smart routing [39]; no frontier first-party model | Neither. Model margin accrues to labs, offset by equity gains [2] |
| Agent runtime and tools | Monetize the runtime, identity and policy. Commoditize the framework. | Strands is open source and multi-provider [46]; AgentCore metered per vCPU-hour, call and authorization [45] | Creates a new pool, mostly in preview |
| Data | Commoditize the semantic layer. Monetize storage, compute and queries. | AWS Context free graph creation [47]; DuckDB in Athena [48] | Defends the storage and analytics pool |
| Apps (Kiro, Quick, Connect, Transform) | Subsidize to pull consumption; monetize by seat or credit. | Kiro free tier and $20 Pro [49]; Quick free for six months for attendees [7]; shared Kiro and Quick credits [51] | Creates small seat pools; defends against lab apps pulling spend off AWS |
| Marketplace | Monetize through fees and committed-spend drawdown. | 3% public and 1.5–3% private offer fees [56]; about 6,000 agents and tools [8] | Defends procurement control; creates an agent-commerce pool |

### Where does AWS expect to capture revenue?

In infrastructure first, tokens second and governance third (HYPOTHESIS, M).

- **Compute and capacity.** AWS says inference is "more than half" of AWS AI revenue (AWS-CLAIM, M) [3]. The labs' committed spend is mostly compute. The backlog grew from $200B in Q3 2025 to $578B in Q3 2026 (FACT, H) [1].
- **Tokens on Bedrock.** This is AWS's share of lab revenue, earned as an infrastructure fee and revenue share rather than as a model margin [22].
- **Agent runtime, identity, policy and observability.** Small per unit and largely in preview. It matters because it decides where agents execute.
- **Equity in the labs.** Not AWS revenue, but a material return to Amazon. The Anthropic position was carried at $238.7B against $18B invested (ESTIMATE, H) [2].

**ESTIMATE: lab share of the backlog (M).**

- Method: attribute quarterly backlog jumps to the deals signed in each quarter.
  - Q4 2025: +$44B, the quarter of the $38B OpenAI deal [12].
  - Q1 2026: +$120B, the quarter of the roughly $100B OpenAI expansion [11]. Amazon said its Q1 backlog of $364B excluded the Anthropic deal [5].
  - Q2 2026: +$132B, the quarter of the more-than-$100B Anthropic deal [9].
  - Lab commitments therefore total at least $238B: $38B + $100B + more than $100B.
- Result: $238B ÷ $578B ≈ 41%.
- Range: 30–45%. The low end allows for capacity commitments that are "up to" amounts not fully booked in RPO, and for consumption since signing. The high end allows the Anthropic commitment to exceed $100B.
- Cross-check: the non-lab backlog would be about $340B ($578B − $238B), against a total backlog of $200B a year earlier. That suggests strong non-lab growth too, unless earlier backlog already held older lab commitments.
- Revenue view: 40% of backlog is not 40% of revenue. Straight-lined, the lab commitments ($38B over 7 years, about $100B over 8 and more than $100B over 10) are about $28B a year, roughly 15% of AWS's $184B run-rate (ESTIMATE, M) [1][9][11][12].
- Jassy calls the backlog "well diversified" (AWS-CLAIM) [3]. RPO excludes contracts terminable without substantive penalty, and Amazon does not disclose the mix.
- Google: the same method gives up to about 55% of Google's backlog tied to the Anthropic TPU deal and TPU hardware deals (ESTIMATE, L; see Anthropic dependency).

**ESTIMATE: Bedrock contribution margin on Claude (L).**

- Structure (INDEPENDENT, M): Anthropic is the seller of record. AWS earns a flat infrastructure fee plus a revenue share with performance hurdles [22].
- Parameters:
  - Infrastructure fee F, as a share of each $100 of Claude billings, at 30–45. Grounding: SemiAnalysis modeled serving margins of 73.5% for Trainium3 and 53% for GB300 at third-party token prices [24]. That puts compute at roughly 26–47% of token revenue.
  - Revenue share r: unknown. We bound it at 0–20%. This is a stated parameter, not a fact.
  - AWS cost to serve C: 15–25 per $100, assuming owned Trainium capacity with the margin advantage AWS claims [3].
- Formula: AWS revenue = F + r × (100 − F). Contribution margin = (AWS revenue − C) ÷ AWS revenue.
- Cases:
  - Low: F = 30, r = 0, C = 25. AWS revenue $30; margin 17%.
  - Mid: F = 35, r = 10%, C = 20. AWS revenue $41.50; margin 52%.
  - High: F = 45, r = 20%, C = 15. AWS revenue $56; margin 73%.
- Result: the range is wide, 17–73%. SemiAnalysis's modeled EBIT of about 55% [22] sits near our mid case, which is plausible only if the revenue share is material and the cost base is mostly Trainium. Shared operating costs (sales, support) are excluded, so true EBIT would be lower than these contribution margins.
- What would narrow it: Anthropic's S-1 and first 10-K disclosure of cloud costs and revenue-share terms [32].

### The compute contest, both sides

| Q3 2025 to Q3 2026 | Google Cloud | AWS |
|---|---|---|
| Revenue added | $15.5B ($15.16B to $30.7B) | $13.0B ($33.0B to $46.0B) |
| Operating income added | $7.5B ($3.59B to $11.1B) | $6.4B ($11.4B to $17.8B) |
| Operating margin | 23.7% to 36.2% (+12.5 points) | 34.6% to 38.7% (+4.1 points) |
| Backlog | $155B to $561B (3.6x); just over 55% expected within 24 months | About $200B to $578B (2.9x); 6.1-year weighted life |

Sources: [1][2][75][105][106] (FACT). Synergy puts Google's share at 16% in Q3 2026, up from 14% in Q1, and AWS's at 26%, down from 28% (INDEPENDENT) [73][107].

Reading (HYPOTHESIS, M): Google Cloud is winning the infrastructure P&L and losing the model-vendor contest. AWS is growing more slowly, from a larger base and at a higher margin. Three caveats stop this from being a clean Google win:

- **ESTIMATE: TPU system sales in Google Cloud's Q3 revenue (L).** Google does not disclose them. Method: extend Google Cloud's sequential trend before Q2 2026 (about +$2.4B a quarter linear, or about 15% a quarter compounded) to Q3 2026, and attribute the excess to TPU system sales. Result: up to $4.2–5.9B of Q3 revenue (14–19%), or 27–38% of the $15.5B year-on-year increase. This is a ceiling, because Google says growth excluding TPU systems was also strong [105]. TPU system revenue is hardware recognized on delivery, mostly in 2027. It is evidence of TPU demand, not of Agent Platform consumption. [INPUT: TPU system revenue and gross margin by quarter]
- **Concentration.** Both backlogs lean on Anthropic (see Anthropic dependency).
- **Capital.** Both companies are in a heavy capital cycle (see bet 3).

### Where does AWS commoditize one layer to monetize another?

1. **Models, to monetize compute and the exchange.** A neutral catalog, smart routing and a $1/$3 open-weight model keep model suppliers interchangeable at the point of purchase. The compute underneath stays AWS's (HYPOTHESIS, M) [17][39].
2. **Agent frameworks, to monetize the runtime and tokens.** Strands is free, open source and multi-provider [46]. AgentCore, IAM for agents and the tokens are metered [45].
3. **The semantic layer, to monetize data gravity.** AWS Context graph creation is free [47], and DuckDB is an open engine [48]. Both make it cheaper to point agents at data already on AWS.
4. **Apps, to monetize consumption.** Kiro's free tier and the shared Kiro and Quick credits subsidize seats that drive tokens and compute [49][51].
5. **NVIDIA, to monetize silicon.** Trainium caps the share of AI spend that flows to the GPU supplier [6]. AWS still buys large GPU volumes [27].
6. **Multi-cloud plumbing, to monetize the control plane.** Interconnect with Azure (GA), Security Hub on Google Cloud, Systems Manager automation on Azure and Google Cloud, and Credential Broker make AWS the hub for governance across clouds [88][82][86][43].

### Which announcements defend existing pools, and which create new ones?

| Defends existing pools | Creates new pools |
|---|---|
| Graviton5 and Nitro v7 (general compute) [25] | Trainium3SR and Trainium4 (inference-specialized and merchant silicon) [25][7] |
| P7 instances and 2M more NVIDIA GPUs (GPU compute) [27] | Ergo and Turbo mode (open-weight model serving) [16] |
| Athena on DuckDB, Redshift express, S3 Tables and Vectors (analytics and storage) [48] | Bedrock Gateway and smart routing (routing as a service) [39] |
| AWS Context free (data gravity) [47] | IAM for agents, Credential Broker and Greenlight (agent identity and assurance) [41][42][43] |
| Aurora branching, ExtendDB, OpenSearch Memory (databases) [96][95][94] | AgentCore payments and Marketplace agent commerce [45][84] |
| Security Hub and Systems Manager on other clouds (control plane) [82][86] | AI Factories with Claude and OpenAI (on-premises frontier AI) [34] |
| Q Developer to Kiro and Q Business to Quick migrations (seat retention) [52][53] | Managed Agents for Claude and OpenAI (hosted lab runtimes) [36][14] |
| | Continuum for agents (agent security) [44] |

HYPOTHESIS (M): most of the "creates" column is in preview, gated preview or of ambiguous status. ITPro noted that many announcements "lack pricing, GA dates, or availability details" [71]. Most of the "defends" column is GA or near it. Revenue in 2027 will therefore come mainly from existing pools fed by AI demand, not from the new pools.

## The strategic bets, ranked

Ranking rule: capital and contracts at stake, multiplied by how hard the bet would be to reverse. Status means technical and commercial availability, not production readiness, unless stated.

| Rank | Bet | Status | Signal to watch, and by when |
|---|---|---|---|
| 1 | Trainium becomes AWS's AI cost base | Shipped (Trainium2 and 3), but access is limited: Trainium2 is LIMITED-AVAILABILITY and Trainium3 "nearly fully subscribed"; Trainium4 promised for H2 2027 | AWS AI margin converges with core AWS margin by end-2028 |
| 2 | Frontier labs as equity-secured anchor tenants | Contracted | Lab capacity ramps on schedule; no renegotiation through 2027 |
| 3 | Owned power and buildings at unprecedented scale | In progress | Capacity constraint eases in 2027 while operating margin holds near 38–40% |
| 4 | Bedrock as the neutral multi-lab exchange | Shipped; Gateway in gated preview | Bedrock revenue disclosed and growing; lab-direct channels on AWS stay small through 2027 |
| 5 | Agent identity, policy and assurance as the control plane, across clouds | Mostly preview | IAM for agents, Greenlight and Bedrock Gateway GA by mid-2027 |
| 6 | Owning the data context agents use | AWS Context GA in 3 Regions; DuckDB in preview | Context reaches APAC and Snowflake and Databricks connectors GA in 2027 |
| 7 | Turnkey agents and apps, with forward-deployed engineering | Mixed GA and preview | Kiro or Quick appear in independent surveys by end-2027 |
| 8 | Sovereign and on-premises frontier AI | Ambiguous; no price or SLA | First named production AI Factories deployment with Claude or OpenAI by end-2027 |
| 9 | Ergo as an open-weight Trainium showcase | GA on Bedrock (US and global routing only); Turbo in limited preview | A successor model within 12 months that closes on the top 10 |

### 1. Trainium becomes AWS's AI cost base

- **The bet.** AWS can serve most AI workloads, its own and the labs', on Trainium at a cost GPUs cannot match, and turn the saving into margin and price.
- **Evidence.** Trainium "powers the majority of customer usage in Bedrock" (AWS-CLAIM) [7]. "Over $225 billion in revenue commitments for Trainium" (AWS-CLAIM, M) [5]. SemiAnalysis's Trainium3 study supports the cost-per-token claim, with AWS assistance and weaker time to first token (INDEPENDENT, M) [24]. Anthropic's deal ties some obligations to "AWS chip performance" (FACT) [2].
- **Status.** Trainium2 and Trainium3 shipped, but most customers cannot buy them freely. Trainium2 is rated LIMITED-AVAILABILITY: one region at launch and still sold out [104][5]. Trainium3SR is in limited preview. Trainium4 UltraServers are promised for H2 2027 [7][25].
- **Right or wrong.** Right if AWS AI operating margin converges with core AWS margin by end-2028, Trainium4 ships in H2 2027, and an independent study without vendor support confirms the TCO lead. Wrong if Trainium4 slips into 2028, if Anthropic or OpenAI shift incremental capacity to GPUs or TPUs, or if a study without vendor support finds no TCO lead.
- **Implication for Google.** TPU's demonstrated lead is in training co-design and pod scale. The inference cost contest is open (see document 05, hypothesis D). Option: publish verifiable inference TCO for Ironwood and TPU 8i, including MLPerf Inference, where neither vendor has results for its current chip (Ironwood has a training result only). Trade-off: it invites direct comparison where FP4 GPUs currently win at many operating points.

### 2. Frontier labs as equity-secured anchor tenants

- **The bet.** Two frontier labs will fill AWS's new capacity for a decade, and Amazon's equity makes that relationship durable.
- **Evidence.** $18B invested in Anthropic and $50B in OpenAI (FACT, H) [2][11]. More than $238B of lab commitments, about 40% of backlog (ESTIMATE, M; method above).
- **Status.** Contracted. Ramps through 2027 and beyond.
- **Right or wrong.** Right if AWS grows more than 40% in 2027 as it projects [1], with lab capacity delivered on schedule. Wrong if a lab renegotiates, defers capacity or shifts its incremental growth elsewhere. Anthropic's 10-K disclosures of cloud commitments will be the first test.
- **Implication for Google.** Google also supplies Anthropic, with more than 1 GW in 2026 and multiple GW from 2027 [29][30]. The contest is over incremental gigawatts. Option: compete for lab capacity on TPU availability and price. Trade-off: margin on TPU system sales, and further concentration on one customer.

### 3. Owned power and buildings at unprecedented scale

- **The bet.** Owning the physical layer gives AWS a durable cost and availability advantage over neoclouds and rivals.
- **Evidence.** About $220B of 2026 capex. A claimed 3,500 basis points margin advantage. Lease-to-ready time reportedly cut from about 30 to about 12 months (AWS-CLAIM via secondary report) [100]. A $5B sale-leaseback (FACT and AWS-CLAIM) [1][3][28]. Rosenblatt expects AWS operating margins to approach 40% by 2028 (INDEPENDENT, M) [72].
- **Status.** In progress. Free cash flow is negative on a trailing basis (FACT) [1].
- **Right or wrong.** Right if the capacity constraint eases in 2027 while AWS operating margin holds near 38–40%. Wrong if trailing free cash flow stays deeply negative into 2028 and margins compress.
- **Implication for Google.** Alphabet's capital cycle is similar: 2026 capex guidance of $195–205B, Q3 2026 free cash flow of −$9.1B (one quarter, so not directly comparable with Amazon's trailing twelve months) and $924B of future purchase commitments against Amazon's $883.6B (FACT; definitions may differ) [75][105][2]. Only "just over half" of Alphabet's 2026 ML compute goes to Cloud (GOOGLE-CLAIM) [109], so Alphabet's total capex overstates Cloud's capital intensity. Amazon also holds an Anthropic stake carried at about $238.7B (ESTIMATE, H) [2], a funding source; Alphabet's equivalent is not in evidence. Google has said its "Cloud revenue would have been higher if we were able to meet the demand" (FACT) [101]. Near-term, available capacity decides more deals than model quality. Option: prioritize Cloud's share of new capacity. Trade-off: less capacity for consumer products.

### 4. Bedrock as the neutral multi-lab exchange

- **The bet.** Enterprises want every leading model under one AWS bill and security perimeter, and will pay for the convenience without demanding lower list prices.
- **Evidence.** Claude and OpenAI's GPT-6 family on one platform [14][15]. More than 300,000 customers (AWS-CLAIM) [7]. Smart routing across models [39]. "A pillar business comparable in scale to EC2" (AWS-CLAIM) [3].
- **Status.** Core Bedrock is GA. Gateway is in gated preview. Several OpenAI models are for eligible customers only [15].
- **Right or wrong.** Right if Bedrock revenue is disclosed and keeps growing faster than AWS, and lab-direct channels inside AWS, such as Claude Platform on AWS and Managed Agents, stay small. Wrong if the labs move the customer relationship to their own platforms and Bedrock becomes a wholesale pipe.
- **Implication for Google.** Google cannot offer OpenAI's proprietary models. Its exchange offer is Gemini plus Claude plus open models. Option: compete on depth (batch pricing, Gemini-native features) rather than breadth. Trade-off: a multi-model buyer that needs OpenAI will default to AWS or Azure.

### 5. Agent identity, policy and assurance as the control plane, across clouds

- **The bet.** Enterprises will choose where agents run based on trust and governance, and AWS can make its identity and policy layer the standard, including for agents on other clouds.
- **Evidence.** IAM for agents, Credential Broker, Greenlight, Continuum for agents and AI cost governance [40][41][42][43][44]. Security Hub, Systems Manager and Interconnect reaching other clouds [82][86].
- **Status.** Mostly preview. AI cost governance is GA.
- **Right or wrong.** Right if these reach GA by mid-2027 and named customers standardize on them for agents not hosted on AWS. Wrong if lab-hosted runtimes (Claude Managed Agents, OpenAI Managed Agents) become the de facto control plane, or if standards bodies settle identity elsewhere.
- **Implication for Google.** Google's Agent Gateway, Registry and Observability went GA in June 2026; its cross-cloud gateway is in Limited Preview (FACT, H) [87]. This race is open. AWS's posture and operations tools already reach into Google Cloud and Azure: Security Hub on Google Cloud since 2026-11-17, Systems Manager automation, Credential Broker and Interconnect [82][86][43][88]. Google wins only if it reaches GA first on agent-specific controls. Option: move cross-cloud governance to GA quickly. Trade-off: engineering investment in governing workloads that run on rival clouds.

### 6. Owning the data context agents use

- **The bet.** Agents need context, and AWS can make the context layer free so that agents read enterprise data where it already lives on AWS.
- **Evidence.** AWS Context GA with free graph creation [47]; DuckDB as the analytics engine [48]; S3 Vectors and Tables [8].
- **Status.** Context is GA in three Regions. DuckDB in Athena is in preview, with other services "through 2027".
- **Right or wrong.** Right if Context expands beyond US and EU Regions and the Snowflake and Databricks connectors reach GA in 2027. Wrong if the semantic layer consolidates in Snowflake, Databricks or the labs' own connectors.
- **Implication for Google.** BigQuery runs AI functions and vector search inside the warehouse, and its cross-cloud connections to AWS went GA on 2026-11-25 (FACT, H) [89]. Option: sell BigQuery as the context layer for data that stays on AWS. Trade-off: it concedes the storage revenue to AWS.

### 7. Turnkey agents and apps, with forward-deployed engineering

- **The bet.** Many enterprises cannot assemble agents themselves. AWS can sell them finished agents for code, operations, contact centers and office work, and staff the gap with forward-deployed engineers.
- **Evidence.** Kiro, Quick, Connect, Transform and Ops Agent [49][50][77][78][81]. A $1B FDE commitment (AWS-CLAIM) [4] and a 22-partner FDE competency [57].
- **Status.** Mixed GA and preview. Q Business and Q Developer are being retired in favor of Quick and Kiro [52][53].
- **Right or wrong.** Right if Kiro or Quick appear in independent surveys with material share by end-2027. Wrong if lab-built apps keep about 70% of coding spend [65] and Quick follows earlier AWS productivity apps into retirement.
- **Implication for Google.** Google's Workspace and Gemini Enterprise give it a larger installed seat base than AWS has (see document 05, hypothesis G). Option: lead with Workspace-native agents. Trade-off: it ties Cloud AI growth to Workspace renewal cycles and bundle pricing, and does little for buyers on Microsoft 365.

### 8. Sovereign and on-premises frontier AI

- **The bet.** Regulated buyers want frontier models without sending data to a lab or a public Region. AWS can deliver Claude and OpenAI in their buildings.
- **Evidence.** AI Factories with Claude and OpenAI (AWS-CLAIM) [34][14]. Nitro "zero operator access". AWS dominance of Japan's Government Cloud [61].
- **Status.** Ambiguous. No price, SLA or country list. A reported 3–6 month lead time. No named production customer.
- **Right or wrong.** Right if a named production deployment with Claude or OpenAI is announced by end-2027. Wrong if none appears and AI Factories stays a government-only offer.
- **Implication for Google.** Gemini on Google Distributed Cloud air-gapped is delivered (FACT, H) [90]. Google is ahead today on delivered on-premises frontier AI, but only for Gemini. That lead may be temporary. Option: add Claude to Google Distributed Cloud. Trade-off: it requires Anthropic's agreement and dilutes the Gemini-first message.

### 9. Ergo as an open-weight Trainium showcase

- **The bet.** An open-weight model that runs best on Trainium will draw cost-sensitive agentic workloads and prove the silicon.
- **Evidence.** Ergo at $1/$3 [17]; Turbo mode on Trainium3SR [25]; Ergo in Kiro at a 1.2x credit multiplier (FACT, H) [92].
- **Status.** GA on Bedrock through US geo or global cross-Region inference only, with no EU geo (FACT, H) [17]. Turbo is in limited preview.
- **Right or wrong.** Right if a successor model ships within 12 months and closes on the top 10 of the Artificial Analysis index. Wrong if there is no update in 2027, repeating the Titan and Nova pattern.
- **Implication for Google.** Gemma and Flash already serve this segment. Ergo is not a frontier threat. Option: deliberately concede the open-weight Trainium showcase. Trade-off: none of substance, unless Ergo's Turbo speed becomes the reference for agentic coding latency.

## What AWS is not doing

| Absence | Evidence | Reading | Implication for Google |
|---|---|---|---|
| No frontier first-party model | Ergo ranks 18th on Artificial Analysis [18]; Nova flagships reported winding down [21] | Deliberate (HYPOTHESIS, M). AWS rents frontier intelligence and holds equity in the two leading labs [2][11]. | Gemini is a differentiator AWS cannot copy quickly. It wins only where buyers choose by model. |
| No Nova news | No Nova, Forge or Act announcement found in the window [8] | Deliberate repositioning (HYPOTHESIS, M) | AWS's own-model roadmap risk is lower than it was; its lab-dependency risk is higher. |
| No new Region | 39 Regions, 124 Availability Zones; Saudi Arabia and Chile pending [59] | Capacity is going to existing sites and lab campuses (HYPOTHESIS, M) | Google's 2026 additions (Bangkok; Malaysia investment) are a footprint argument in APAC. |
| No AI revenue figure at re:Invent | Last disclosed: AI run-rate above $25B at Q2 2026 (AWS-CLAIM) [4] | Normal for re:Invent; numbers come at earnings | None. Do not infer weakness from the absence. |
| No MLPerf Inference results for current chips | AWS has never submitted Trainium to any MLPerf round. Ironwood has an MLPerf Training v6.1 result, at about the same accelerator-hours as NVIDIA's GB300, but no inference result [112] | Both vendors avoid head-to-head public inference benchmarks on current chips and rely on SemiAnalysis studies they took part in (HYPOTHESIS, M) [24] | An opening for whichever vendor publishes first. Trade-off for Google: a direct comparison where FP4 GPUs win at many operating points. |
| No new lab compute deal | None announced in the window | Labs already contracted | None. |
| No batch tier for the newest Claude models | Bedrock pricing [38]; Vertex has 50% batch on all current Claude [37] | Capacity rationing or a different sales motion (Reserved tier) (HYPOTHESIS, L) | A concrete Claude price advantage on Google for batch workloads. |
| No Gemini proprietary models on Bedrock | Only Gemma is listed [15] | Google's choice as much as AWS's | Gemini remains a reason to use Google Cloud. |
| No EU geo routing for Ergo; no Bedrock found in the European Sovereign Cloud | Ergo model card [17]; sovereign cloud service additions [60] | US-first launch pattern (HYPOTHESIS, M) | EU sovereign AI is contestable. |
| No list-price competition on Claude | Identical list prices across clouds [37] | Anthropic sets the price; AWS competes on caching, routing and reservations | Price competition on Claude happens below list price (batch, caching, commits). |
| No Werner Vogels keynote | Conference schedule [8] | Unknown. We draw no inference. | None. |

## Sources

1. Amazon.com Announces Third Quarter Results — Amazon IR, 2026-10-29. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
2. Amazon.com Form 10-Q for the quarter ended 2026-09-30 — SEC EDGAR, 2026-10-30. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm
3. Amazon Q3 Earnings Call Full Transcript (AI-assisted translation) — iTiger, 2026-10-29. https://www.itiger.com/news/1163291845
4. Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/
5. Amazon (AMZN) Q1 2026 Earnings Call Transcript — The Motley Fool, 2026-04-29. https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/
6. CEO Andy Jassy's 2025 Letter to Shareholders — About Amazon, 2026-04-09. https://www.aboutamazon.com/news/company-news/amazon-ceo-andy-jassy-2025-letter-to-shareholders
7. Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman — The Singju Post, 2026-12-01. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/
8. 2026 AWS re:Invent News Briefing: AI innovations, AWS news and launches — About Amazon, 2026-12-03. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
9. Anthropic and Amazon expand collaboration for up to 5 GW of new compute — Anthropic, 2026-04-20. https://www.anthropic.com/news/anthropic-amazon-compute
10. Amazon to invest additional $5 billion in Anthropic — About Amazon, 2026-04-20. https://aboutamazon.com/news/company-news/amazon-invests-additional-5-billion-anthropic-ai
11. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
12. AWS and OpenAI announce multi-year strategic partnership — About Amazon, 2025-11-03. https://www.aboutamazon.com/news/aws/aws-open-ai-workloads-compute-infrastructure
13. The next chapter of the Microsoft–OpenAI partnership — OpenAI, 2025-10-28. https://openai.com/index/next-chapter-of-microsoft-openai-partnership/
14. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
15. Document history for the Amazon Bedrock User Guide — AWS, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html
16. Introducing Amazon Ergo — About Amazon, 2026-12-01. https://www.aboutamazon.com/amazon-ergo
17. Amazon Ergo-1.0 model card — AWS Bedrock User Guide, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
18. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
19. Amazon Ergo model page — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
20. Amazon Ergo 1.0 providers — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/amazon/ergo-1.0
21. Amazon Overhauls AI Strategy as Flagship Nova Models Wind Down — GuruFocus via Yahoo Finance, 2026-07-28. https://finance.yahoo.com/technology/ai/articles/amazon-overhauls-ai-strategy-flagship-174413868.html
22. Anthropic Growth and Bedrock Mix Drive AWS Margins Higher While Peers Lag — SemiAnalysis, 2026-05-27. https://newsletter.semianalysis.com/p/anthropic-growth-and-bedrock-mix
23. Amazon's AI Resurgence: AWS & Anthropic's Multi-Gigawatt Trainium Expansion — SemiAnalysis, 2025-09-03. https://newsletter.semianalysis.com/p/amazons-ai-resurgence-aws-anthropics-multi-gigawatt-trainium-expansion
24. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
25. Amazon unveils Trainium3SR, a faster AI inference chip, plus new Trainium, Graviton, and Nitro advancements — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
26. Analysis: Amazon Trainium3SR Brings Fast Decode In-House, Months After Cerebras Deal — i10x, 2026-12-02. https://i10x.ai/news/analysis-amazon-trainium3sr-sram-decode-chip-cerebras
27. AWS and NVIDIA to Deliver 2 Million Additional GPUs and Next-Generation Infrastructure for Agentic and Physical AI — NVIDIA Newsroom, 2026-08-26. https://nvidianews.nvidia.com/news/aws-and-nvidia-to-deliver-2-million-additional-gpus-and-next-generation-infrastructure-for-agentic-and-physical-ai
28. Blackstone Digital Infrastructure Trust 8-K Exhibit 99.1 (AWS JV) — SEC filing, 2026-11-16. https://www.sec.gov/Archives/edgar/data/0002100161/000119312526461954/d115778dex991.htm
29. Expanding our use of Google Cloud TPUs and services — Anthropic, 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
30. Anthropic expands Google and Broadcom compute partnership — Anthropic, 2026-04-06. https://www.anthropic.com/news/google-broadcom-partnership-compute
31. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Microsoft, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
32. Anthropic prices initial public offering — Anthropic, 2026-11-18. https://www.anthropic.com/news/anthropic-prices-initial-public-offering
33. Claude Fable 5.2 and Mythos 5.2 — Anthropic, 2026-11-09. https://www.anthropic.com/news/claude-fable-and-mythos-5-2
34. AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
35. New ways to build with Claude on AWS — Anthropic, 2026-12-02. https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws
36. Claude Managed Agents for Amazon Bedrock now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
37. Pricing — Claude API Docs — Anthropic, 2026-12-05 (accessed). https://platform.claude.com/docs/en/about-claude/pricing
38. Amazon Bedrock pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/bedrock/pricing/
39. New cost controls and smart routing in Amazon Bedrock — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs
40. AI cost governance in AWS Billing and Cost Management — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/
41. AWS Greenlight lets organizations trust AI agents with their most complex work — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents
42. AWS IAM agent and workload identity (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/
43. AWS announces the public preview of AWS IAM Credential Broker — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-iam-credential-broker-preview/
44. AWS Continuum now provides end-to-end security for AI agents and software at machine speed — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents
45. Release notes for Amazon Bedrock AgentCore — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html
46. Strands Agents — AWS (open source), 2026-12-05. https://strandsagents.com/
47. AWS Context is now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/
48. AWS goes all in on DuckDB to power analytics for the agentic era — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-athena-duckdb-faster-analytics-queries
49. Kiro pricing — AWS, 2026-12-05 (accessed). https://kiro.dev/pricing/
50. AWS Quick's new AI-native productivity tools transform how work gets done — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work
51. AWS Quick and Kiro integration and a shared license — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-kiro-integration-shared-license/
52. Amazon Q Business availability change (migration to Amazon Quick) — AWS documentation, 2026-12-05. https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qbusiness-availability-change.html
53. Amazon Q Developer IDE plugins end of support — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html
54. Amazon Bedrock Agents Classic maintenance mode — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html
55. AWS Service Availability Updates (June 2026) — AWS What's New, 2026-06-30. https://aws.amazon.com/about-aws/whats-new/2026/06/aws-service-availability/
56. Understanding listing fees for AWS Marketplace sellers — AWS Docs, 2026-12-05 (accessed). https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html
57. AWS Forward Deployed Engineering Competency for Services Partners — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/fde-competency-services-partners/
58. AWS will let you run Claude on-prem so you don't have to trust Anthropic with your data — The Register, 2026-12-02. https://www.theregister.com/ai-and-ml/2026/12/02/aws-will-let-you-run-claude-on-prem-so-you-dont-have-to-trust-anthropic-with-your-data/5314063
59. AWS Global Infrastructure: Regions and Availability Zones — AWS, 2026-12-05. https://aws.amazon.com/about-aws/global-infrastructure/regions_az/
60. Amazon CloudFront is now available in the AWS European Sovereign Cloud — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/cloudfront-european-sovereign-cloud
61. 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
62. MUFG works with AWS to drive transformation toward an AI-native financial group — Amazon press release, 2026-12-01. https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption
63. Amazon launches Discovery Labs to find new materials faster — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-discovery-labs-ai-robotics-materials-research
64. Announcing metal size for Amazon EC2 G7 instances — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-g7-metal-size/
65. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
66. Stack Overflow Developer Survey 2026 — Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
67. pypistats: strands-agents — pypistats.org, 2026-12-05 (accessed). https://pypistats.org/api/packages/strands-agents/recent
68. AWS's application graveyard (What's Next with AWS) — The Register, 2026-04-29. https://www.theregister.com/2026/04/29/aws_whats_next_application_graveyard_corey_quinn/
69. Amazon wants you to forget it killed its last office suite so you'll try its new office suite — The Register, 2026-11-30. https://www.theregister.com/saas/2026/11/30/amazon-wants-you-to-forget-it-killed-its-last-office-suite-so-youll-try-its-new-office-suite/5313451
70. AWS Steps Up to the Plate in AI at AWS re:Invent 2026 — eWeek, 2026-12-01. https://www.eweek.com/news/aws-reinvent-2026-keynote-ai/
71. AWS re:Invent 2026: All the news, updates, and announcements (live blog) — ITPro, 2026-12-02. https://www.itpro.com/it-infrastructure/live/aws-re-invent-2026-all-the-news-updates-and-announcements-from-the-day-one-keynote
72. Rosenblatt says Amazon re:Invent highlights cost advantage of AWS' owned compute — TipRanks, 2026-12-02. https://www.tipranks.com/news/the-fly/rosenblatt-says-amazon-reinvent-highlights-cost-advantage-of-aws-owned-compute-thefly-news
73. Cloud Infrastructure Services Market, Q3 2026 Update — TechInsights, 2026-10-30. https://techinsights.com/blog/global-cloud-market-q3-2026-growth
74. Andy Jassy makes Amazon leadership announcement — About Amazon, 2025-12-17. https://aboutamazon.com/news/company-news/andy-jassy-peter-desantis-amazon-leadership-update
75. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm
76. Google for Startups Cloud Program — AI — Google Cloud, 2026-12-05. https://cloud.google.com/startup/ai
77. AWS Ops Agent (formerly AWS DevOps Agent) supports constellations — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-constellations/
78. Cognition launches Devin in AWS Transform to help enterprises modernize more software at scale — Amazon press release, 2026-12-02. https://press.aboutamazon.com/aws/2026/12/cognition-launches-devin-in-aws-transform-to-help-enterprises-modernize-more-software-at-scale
79. Shared Kiro Crew — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/kiro-crew-shared-ai-agent-enterprise
80. Benchmarking coding agents on the work developers bring to Kiro (KiroBench) — Kiro (AWS), 2026-11-25. https://kiro.dev/blog/kirobench/
81. Amazon Connect Customer new agentic AI capabilities — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/amazon-connect-new-agentic-ai-capabilities
82. AWS Security Hub extends unified security management to Google Cloud Platform — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/security-hub-gcp/
83. The latest AI news we announced in October 2026 — Google, 2026-11-02. https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-october-2026/
84. AWS Marketplace agent mode now helps you assess, buy, and deploy solutions — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace/aws-marketplace-agent-mode-expansion
85. AWS Trainium customers — AWS, 2026-12-05. https://aws.amazon.com/ai/machine-learning/trainium/customers/
86. AWS Systems Manager Automation now automates operational tasks in Azure and Google Cloud — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/systems-manager-multicloud-automation/
87. Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
88. AWS announces general availability of AWS Interconnect - multicloud connectivity with Microsoft Azure — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-announces-AWS-interconnect-multicloud-azure-ga/
89. BigQuery release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
90. Google Distributed Cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/distributed-cloud
91. AWS re:Invent takeaways: provable security could unlock agents — SiliconANGLE, 2026-12-04. https://siliconangle.com/2026/12/04/aws-re-invent-takeaways-provable-security-could-unlock-agents-awsreinvent/
92. Amazon Ergo is now available in Kiro — Kiro (AWS), 2026-12-01. https://kiro.dev/blog/ergo/
93. Amazon releases its first open-weight model, Ergo — TechCrunch, 2026-12-01. https://techcrunch.com/2026/12/01/amazon-releases-its-first-open-weight-model-ergo-to-protect-enterprise-exhaust/
94. Amazon OpenSearch Memory is now generally available — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-opensearch-memory-generally-available/
95. AWS announces ExtendDB 1.0 — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-extenddb-1-0/
96. Announcing database branching for Amazon Aurora PostgreSQL (Preview) — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-branching-preview/
97. Amazon S3 Vectors now supports hybrid search — AWS What's New, 2026-11-16. https://aws.amazon.com/about-aws/whats-new/2026/11/s3-vectors-hybrid-search/
98. AWS WAF announces automated discovery and protection for LLM, MCP, and A2A endpoints — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/waf-ai-endpoint-discovery-protection/
99. Amazon Quick Suite pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/quick/pricing/
100. Amazon.com Speeds Data Center Builds, Boosts Trainium4 AI Chip Target at AWS re:Invent — MarketBeat via TradingView, 2026-12-03. https://www.tradingview.com/news/marketbeat:3fac0dc2d094b:0-amazon-com-speeds-data-center-builds-boosts-trainium4-ai-chip-target-at-aws-re-invent/
101. 2026 Q1 Earnings Call transcript — Alphabet, 2026-04-29. https://s206.q4cdn.com/479360582/files/doc_events/2026/Apr/29/2026_Q1_Earnings_Transcript.pdf
102. Amazon Bedrock AgentCore is now generally available — AWS What's New, 2025-10-13. https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available
103. Kiro changelog — Kiro, 2026-12-04. https://kiro.dev/changelog/
104. AWS Trainium2 Instances Now Generally Available — Amazon press release, 2024-12-03. https://press.aboutamazon.com/2024/12/aws-trainium2-instances-now-generally-available
105. Alphabet 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
106. Q3 earnings call: Remarks from our CEO — Google, 2025-10-29. https://blog.google/inside-google/message-ceo/alphabet-earnings-q3-2025/
107. Worldwide market share of leading cloud infrastructure service providers (Synergy Q1 2026) — Statista, 2026-05-01. https://www.statista.com/chart/18819/worldwide-market-share-of-leading-cloud-infrastructure-service-providers/
108. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
109. Cloud Next '26: Momentum and innovation at Google scale — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/
110. Broadcom Inc. Form 8-K — SEC EDGAR, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
111. MLCommons result repositories on GitHub (training and inference results) — MLCommons, 2026-12-05 (accessed). https://github.com/mlcommons/training_results_v5.0
112. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
