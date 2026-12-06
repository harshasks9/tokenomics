# Complete announcement inventory

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

This document lists every announcement found for AWS re:Invent 2026 (2026-11-30 to 2026-12-04) and the pre:Invent weeks before it. It classifies each item by status, novelty and readiness, and pairs it with the Google Cloud capability it competes with. Nineteen items are assessed in depth against the eight questions in the study mandate.

**Bottom line.**

- AWS shipped a broad, mostly real program. 74 of 135 announcements are GA (FACT, from the inventories). Most of the GA items are infrastructure, data and operations updates.
- The AI and agent news is weighted toward previews. Only 16 of the 51 AI, agent, coding and productivity items are GA.
- The items that matter most to Google are about distribution and control, not models:
  - OpenAI and Claude in the AWS contract, including OpenAI GPT-6.2 GA and Anthropic's agent harness run by AWS;
  - controls for agent identity, provable policy and AI spend;
  - AWS consoles that reach into Google Cloud estates.
- Amazon's own model, Ergo, is a credible low-price option. It is not a frontier challenger.

## How to read this

### Scope and sources

- **Window.** Announcements dated from about 2026-11-16 (pre:Invent) to 2026-12-05. Two cross-check items dated 11-17 and 12-01 that the inventories missed are shown as X rows and kept out of the counts.
- **Venues.**
  - Developer keynote, 11-30.
  - CEO keynote, 12-01, with Ergo and silicon presented inside it.
  - Data & AI keynote, 12-02.
  - Partner keynote, 12-02.
  - Technical Innovations keynote, 12-03.
  - AWS What's New posts, AWS and About Amazon blogs, and Amazon press releases.
- **Primary inputs.** The study's three inventories:
  - AI, agents, coding and applications: 65 records.
  - Infrastructure, data, security, silicon and regions: 81 records. This team pulled 600 What's New posts through the AWS API.
  - JAPAC: 5 records.
- **Cross-checks.** The Google portfolio brief (what Google ships today), the pricing brief, the independent-evidence brief and the AWS delivery ledger. No new web searches were run for this document, and no URL was re-fetched.
- **Source order.** Each row cites its primary AWS source first. Trade press and transcripts appear where AWS published no primary page.

### Coverage limits recorded by the research

The shared search quota ran out during research. The inventories record these specific gaps:

- **Keynotes only partly captured.**
  - No primary recap of the Technical Innovations keynote (12-03) was found. Its items (Trainium4 targets, data-center build times, the carbon target) rely on secondary summaries.
  - The Partner keynote was captured only in part.
  - No What's New posts dated 12-03 had appeared at retrieval time.
- **Pages that could not be read.**
  - The AWS Marketplace agentic-procurement blog body could not be retrieved.
  - The AI Factories What's New page linked from AWS's official briefing returned HTTP 404.
  - DCD returned 403.
- **Missing commercial details.**
  - No price, Regions or GA date for Bedrock Gateway and smart routing.
  - No price, Regions or gating details for Greenlight.
  - No Trainium3SR or Trainium4 absolute specifications.
  - No P7 on-demand price.
  - No Ops Agent GA date or price.
  - Kiro Crew's status and price are not labeled by AWS.
- **Items not found or not fetched.**
  - "Security Threat Check" and "Package Hound" were not found in primary sources.
  - CloudWatch Observations and several Amazon Connect pages were not fetched.
  - Searches for Nova updates were not possible. No in-window items were found for Q Developer, Q Business, HealthScribe, Supply Chain or Amazon One. This is "no evidence found", not proof of absence.
- **Unverified Ergo details.**
  - The Ergo license's revenue threshold above $20M is reported but not verified in a primary text.
  - The two model cards give different knowledge cutoffs (May versus June 2026).
  - No independent Ergo Turbo benchmark exists.
- **Lower-confidence sources and dates.**
  - The Strands Box release date is not pinned.
  - On-stage numbers come from third-party transcripts (The Singju Post), so their confidence is M.
- **No primary sources for these infrastructure claims:** the "shuffle box", the data-center build-time claims and the 65% carbon-intensity target.
- **Google equivalents.**
  - The inventories' own Google fields came from pre-mid-2026 knowledge.
  - This document replaces them with the Google portfolio brief's 12-05 statuses wherever that brief covers the capability. Where it does not, the cell says "not verified" or "not assessed".

### Classification scheme

**Status** uses the study vocabulary:

- **GA.**
- **Public preview.**
- **Private preview.** Gated, limited or sign-up previews.
- **Announced (dated).**
- **Announced (undated).**
- **Not verified.** The research could not establish a status. Five records are in this group.
- **n/a.** One record is a recorded absence: no new Region.

**Novelty** is one of three values:

- **Net-new.** A capability AWS did not offer before.
- **Incremental.** An extension of an existing service.
- **Rebrand/repackage.** A renamed product or a restated earlier commitment.

**Readiness** is judged on three separate axes, written as tech / commercial / production. The codes:

| Axis | Code | Meaning |
|---|---|---|
| Technical | Y | Any customer can use it now, in at least one Region |
| Technical | P | Public preview, open to sign-up |
| Technical | G | Gated: eligible customers, limited preview or allow-list |
| Technical | N | Not yet usable |
| Technical | ? | Not verified |
| Commercial | Y | Price and Regions published |
| Commercial | P | Partial: Regions without a price, quote-only, a reservation route only, or free in preview |
| Commercial | N | Neither price nor Regions published |
| Production | S | An established GA service's SLA and attestations apply; not verified separately for the new feature |
| Production | V | Production use is claimed by AWS, a customer or a partner, without independent confirmation |
| Production | N | No production evidence found |
| Any | – | Not applicable, for example a partnership or a capacity statement |

Some rules applied when judging readiness:

- "Now available" in a What's New post counts as technical availability (FACT).
- A price counts only if it is on an AWS price page, in the Price List API or in the announcement itself.
- No production claim in this document has third-party corroboration. The study's independent-evidence review found no customer outcome tied to a re:Invent launch that a third party had confirmed.

**Price** quotes list prices on the main purchase route. "Not published" means the research found no price. "n/a" means the item is not sold.

**Google equivalent and its status.**

- This column uses the Google portfolio brief's status as of 12-05.
- A Google item that is announced but not GA is labeled as such. It is never treated as an equivalent of a shipped AWS capability.
- "None" means none was found. "Not verified" means the research did not check.

**Competitive relevance**:

- **High.** The item changes where AI consumption runs or who controls it, in a deal type Google competes for today.
- **Medium.** It strengthens AWS's position in a contested area without changing the decision.
- **Low.** It is a routine improvement or sits outside Google's main AI motions.

**Evidence labels.**

- Labels follow the study conventions: (FACT), (AWS-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE) and (HYPOTHESIS).
- AWS performance, adoption and savings numbers are AWS-CLAIM unless a third party measured them.
- A status or price on a vendor's own documentation page is treated as FACT for both vendors.

## The inventory in numbers

### Records and de-duplication

| Step | Count |
|---|---|
| Raw records (65 AI + 81 infrastructure + 5 JAPAC) | 151 |
| Merged as duplicates (12 infrastructure, 3 JAPAC) | 15 |
| Unique items | 136 |
| of which recorded absences (INF-076, no new Region) | 1 |
| Announcements counted below | 135 |
| Cross-check items shown but not counted (X-01, X-02) | 2 |

Merged pairs:

- INF-001 into AI-003.
- INF-020 and JAPAC-001 into AI-012.
- INF-053 into AI-038.
- INF-058 into AI-020.
- INF-059 into AI-021.
- INF-061 into AI-024.
- INF-066 into AI-051.
- INF-067 into AI-033.
- INF-069 into AI-018.
- INF-077 into AI-040.
- INF-078 into AI-039.
- INF-025 into AI-065.
- JAPAC-005 into AI-001.
- JAPAC-003 into INF-079.

Pairs that look alike but were not merged:

- AI-064 and INF-071 are different HyperPod features: node moves, versus Dynamo and a global inference gateway.
- INF-060 adds Continuum for threats beyond AI-035, AI-036 and AI-054.

Where merged records disagreed on status, the stronger primary source won. The conflicts are listed under "Conflicts between research files" below.

### By status

| Status | Items | Share |
|---|---|---|
| GA | 74 | 55% |
| Public preview | 34 | 25% |
| Private preview | 9 | 7% |
| Announced (dated) | 8 | 6% |
| Announced (undated) | 5 | 4% |
| Not verified | 5 | 4% |
| Total | 135 | 100% |

One further record (INF-076) is a recorded absence and has no status.

### By novelty

| Novelty | Items | Share |
|---|---|---|
| Net-new | 55 | 41% |
| Incremental | 74 | 55% |
| Rebrand/repackage | 6 | 4% |
| Total | 135 | 100% |

### By area

| Area | Items | GA | Public preview | Private preview | Announced | Not verified | High relevance |
|---|---|---|---|---|---|---|---|
| Models and model supply | 11 | 3 | 3 | 2 | 2 | 1 | 3 |
| Bedrock platform and AI spend control | 4 | 2 | 0 | 2 | 0 | 0 | 2 |
| Agent platform: runtime, identity, policy | 14 | 2 | 12 | 0 | 0 | 0 | 4 |
| Coding and software delivery | 10 | 6 | 2 | 1 | 0 | 1 | 1 |
| Knowledge work and contact center | 9 | 0 | 5 | 0 | 2 | 2 | 1 |
| ML platform | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| Silicon | 5 | 2 | 0 | 1 | 2 | 0 | 3 |
| Compute, capacity and data centers | 18 | 9 | 4 | 1 | 3 | 1 | 1 |
| Networking | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| Storage | 9 | 9 | 0 | 0 | 0 | 0 | 0 |
| Databases and vector stores | 12 | 8 | 4 | 0 | 0 | 0 | 0 |
| Data and analytics | 6 | 5 | 1 | 0 | 0 | 0 | 2 |
| Security and compliance | 9 | 6 | 1 | 2 | 0 | 0 | 2 |
| Operations and observability | 7 | 5 | 2 | 0 | 0 | 0 | 0 |
| Serverless and developer tools | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| Sovereign, hybrid and regions | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| Partners, marketplace and customers | 6 | 4 | 0 | 0 | 2 | 0 | 2 |
| Physical AI, sustainability and other | 3 | 1 | 0 | 0 | 2 | 0 | 0 |
| Total | 135 | 74 | 34 | 9 | 13 | 5 | 21 |

### The mix

The headline is a GA-heavy program, but the GA share is not even across areas.

- **AI items lag infrastructure.** Of the 51 items in the models, Bedrock, agent, coding, productivity and ML-platform areas, 16 are GA. Of the 84 other items, 58 are GA. Most of those 58 are incremental releases from Graviton, storage, databases and networking.
- **Net-new means preview.** Of the 55 net-new items, 24 are GA, 21 are in public or private preview, 9 are announced only and 1 is not verified.
- **Rebrands are few but visible.** Only 6 items are rebrands or restatements: Ops Agent, Ops Agent for FinOps, Continuum penetration testing, Amplify, the 2M GPU figure and the lab-capacity restatement. Several items classed as incremental also extend 2024–2025 launches under new names (see the rebrands section below).
- **Prices are often missing.**
  - 75 of the 135 announcements have no published price in the research. 47 have a price or explicit free terms; 13 are not sold.
  - Of the 21 items rated High relevance, 12 have no published price. These include Bedrock Gateway, Greenlight, IAM agent identity, Trainium3SR, Trainium4, Quick Docs, Continuum for agents, Athena on DuckDB, Claude on premises, Kiro Crew, P7 on-demand and AgentCore payments (price page not captured).
  - ITPro made the same observation: many announcements "lack pricing, GA dates, or availability details" (INDEPENDENT) [1].

### Conflicts between research files and how they were resolved

| Topic | What the files say | Resolution in this document |
|---|---|---|
| Claude Managed Agents price | Pricing brief: $0.08 per session-hour, billed by AWS. AWS What's New: no additional charge beyond Claude tokens and AWS resources [11]. Anthropic's pricing page applies $0.08 to its own platform and says its rates do not apply on Bedrock [12] | No extra charge on Bedrock during the preview. The pricing brief misread Anthropic's page. The GA price is unknown |
| AI Factories with Claude | AI inventory: Announced (undated); the What's New link in AWS's briefing returned 404. Infrastructure inventory: GA, from a What's New entry found through the API whose wording is "now deliver", with no price, SLA or Region list. JAPAC: dated 12-01 | Announced (undated), dated 12-02. No price, SLA, country list or production customer found |
| OpenAI models in AI Factories | AWS says OpenAI models can run on premises. iTWire calls it an intention | Announced (undated); readiness N / N / N |
| OpenAI model status on Bedrock | Doc history (12-01) lists Daybreak Blue GPT-6 Sol and GPT-6 Luna for eligible customers. The Price List shows ungated list prices for GPT-6 Sol and Luna. The ledger shows GPT-6.2 Astra and Sol GA on 11-17 | GPT-6.2 GA (X-01). The Daybreak security variants are gated (Private preview). Base GPT-6 Sol and Luna are likely GA (HYPOTHESIS, M) |
| Marketplace for agents | AI inventory: not verified (blog unreadable). Infrastructure inventory: GA from What's New posts dated 11-19 | GA for agent mode, Data as a Service and Express Checkout. Budget-bounded autonomous buying is not verified |
| IBM APAC Center of Excellence | Infrastructure inventory: GA. JAPAC: Announced (undated) | Counted as launched (GA); it is a five-year collaboration |
| Gemini on Google Distributed Cloud | Google portfolio: GDC air-gapped with Gemini GA. JAPAC: Preview | Both hold. GDC air-gapped is GA. The KDDI-hosted Japan offering is in trial |
| Ergo throughput | Independent brief: OpenRouter median 147 at launch, rising to 188–209; Artificial Analysis 164 at launch and 300 on 12-05. AWS claims 400+ | Both series shown with dates and sources, as the conventions now require |
| Kiro Crew status | Inventory says GA; AWS's wording is "starting today", with no label | Counted as GA and flagged |
| AWS AI revenue | No AI run-rate was given at re:Invent. AWS's last figure is more than $25B, from Q2 2026 earnings | No re:Invent figure. The Q2 figure is cited as AWS-CLAIM [2][3] |

## Strategically material announcements

### Selection rule

An item is material if it passes all three tests:

1. It changes where enterprise AI consumption runs, or who controls and governs it.
2. It touches a live Google opportunity in at least one of the mandate's eight workloads:
   - W1: AI-native startup inference.
   - W2: Coding agents.
   - W3: Knowledge work.
   - W4: Customer service and voice.
   - W5: Agentic commerce.
   - W6: Regulated, governed workflows.
   - W7: Training and fine-tuning.
   - W8: Activating the data estate.
3. It is usable now, or on a credible dated path, or its effect on buyer perception is large on its own.

Items are ordered by competitive significance. Related records are grouped when a buyer would meet them as one offer. Nineteen items pass.

**Readiness** is written as tech / commercial / production, with the codes defined above. **Urgent** answers whether Google's response is urgent.

| # | Item | Records | Status | Workloads | Advantage type | Urgent |
|---|---|---|---|---|---|---|
| 1 | OpenAI frontier models on Bedrock | AI-005, 006, 007, 008; X-01, X-02 | GA (GPT-6.2); gated (Daybreak) | W1, W6 | Product, distribution | Yes |
| 2 | Claude Managed Agents for Bedrock | AI-014 | Public preview | W2, W6 | Product via partner | Yes |
| 3 | Claude and OpenAI on premises in AI Factories | AI-012, AI-013 | Announced (undated) | W6 | Perception now; product later | Yes |
| 4 | Amazon Ergo 1.0 | AI-001, 002, 004 | GA | W1, W2 | Perception, price | No |
| 5 | Trainium3 cost claim and Trainium4 roadmap | INF-003, 002, 021 | GA; Announced (dated) | W1, W7 | Product, perception | Yes |
| 6 | Trainium3SR and Ergo Turbo | AI-003 | Private preview | W1, W2 | Perception | No |
| 7 | P7-VeraRubin and P7-Rubin | INF-004 | GA | W7, W1 | Product (availability) | Yes |
| 8 | AI spend governance | AI-016, 017, 018 | GA (billing); gated (Gateway) | All | Product, perception | Yes |
| 9 | IAM for agents | AI-020, 021, 022, 023 | Public preview | W6 | Product, distribution | Yes |
| 10 | AWS Greenlight | AI-024 | Public preview | W6 | Product | Yes |
| 11 | AWS control planes reaching into Google Cloud | AI-035, INF-063, INF-068 | GA and Private preview | W6 | Distribution | No |
| 12 | AWS Context | AI-038 | GA | W8 | Product, commercial | Yes |
| 13 | Athena on DuckDB and Redshift express | INF-051, 052 | Public preview; GA | W8 | Product | No |
| 14 | Quick Docs, Sheets, Slides and the Kiro–Quick pooled license | AI-055, 056, 048 | Public preview; Announced (dated) | W3 | Commercial, perception | No |
| 15 | Shared Kiro Crew and Kiro enterprise controls | AI-041, 043, 045 | GA | W2 | Distribution | No |
| 16 | AgentCore payments | AI-026 | GA | W5 | Product | No |
| 17 | Marketplace for agents and forward-deployed engineering | AI-039, 040, 008 | GA; Announced (undated) | All | Distribution, commercial | Yes |
| 18 | Amazon Connect Customer agentic capabilities | AI-061 | Not verified (parts GA) | W4 | Product, installed base | No |
| 19 | MUFG names AWS a primary AI provider | JAPAC-002 | GA (customer decision) | W6, W4 | Perception, distribution | Yes |

### 1. OpenAI frontier models on Bedrock, with a same-day pledge for cyber models

**Records.** AI-005, AI-006, AI-007, AI-008, plus X-01 and X-02 from the cross-checks.

**Status.**

- OpenAI GPT-6.2 Astra and GPT-6.2 Sol are GA on Bedrock since 11-17 (FACT) [4].
- GPT-6 Cyber (Daybreak Red) and the Daybreak Blue variants are for eligible customers only (FACT) [5].
- OpenAI says future cyber models will launch on Bedrock the same day (OTHER-CLAIM) [6].
- Bedrock Managed Agents for OpenAI entered public preview (OTHER-CLAIM) [7].

**Readiness: Y / Y / V.**

- Technical: Y for GPT-6.2; gated for the Daybreak models.
- Commercial: list prices are published. GPT-6.2 Astra costs $8 / $40 per 1M tokens and GPT-6 Cyber $20 / $100 (FACT) [8].
- Production: on stage, OpenAI's CEO named JPMorgan Chase's security team as a user of the cyber models on Bedrock (OTHER-CLAIM) [6].

**The eight questions.**

- **Customer problem.** Enterprises committed to AWS want OpenAI's frontier and security models without a second cloud contract, data boundary or bill.
- **Economic buyer.** The CIO and the platform team that owns the Bedrock contract. For GPT-6 Cyber, the CISO.
- **Google opportunity at risk.** Multi-model platform deals in which Agent Platform offers Gemini, Claude and open models.
  - Agent Platform carries no OpenAI proprietary models (FACT) [9].
  - Menlo Ventures, an Anthropic investor, puts Anthropic at 55% and OpenAI at 31% of enterprise LLM API spend, and Google at 9% (INDEPENDENT, M) [10]. The fieldwork ran 8–26 September 2026, before any Gemini 4 release.
  - AWS can now sell both of the two largest, as Microsoft Foundry already does. Google can sell one of them.
- **Changes the platform decision?** Yes, where a buyer requires OpenAI models in its primary cloud. It removes the main reason an AWS-first enterprise added Azure for AI.
- **Type of advantage.** Product (catalog breadth) and distribution (one contract, one bill).
- **More AI consumption on AWS?** Yes. OpenAI token spend can now draw down AWS commitments. AWS says OpenAI models grew faster on Bedrock than any other provider's within six months (AWS-CLAIM) [6].
- **Google response urgent? Yes.** The gap is contractual, not technical. It widens with each OpenAI release, and engineering effort cannot close it. [INPUT: deals in which OpenAI availability was a stated requirement, from win-loss records.]
- **What would change this view.**
  - Eligible-only access staying narrow for many months.
  - OpenAI models arriving on Agent Platform.
  - Win-loss data showing that OpenAI availability is rarely decisive.

### 2. Claude Managed Agents for Bedrock

**Records.** AI-014.

**Status.** Public preview in 14 AWS Regions (FACT) [11].

**Readiness: P / P / N.**

- Technical: public preview.
- Commercial: no extra charge during the preview.
  - AWS says there is no additional charge beyond Claude token prices and the AWS resources used (FACT) [11].
  - The $0.08 per session-hour on Anthropic's pricing page is Anthropic's own-platform price. The page says those rates do not apply on Bedrock (FACT) [12].
  - The GA price is unknown.
- Production: none named.

**The eight questions.**

- **Customer problem.** Teams that build Claude agents want Anthropic's own agent harness: sessions, tools and sandboxes. They also need agent data, tool calls and code to stay in their AWS account under IAM, CloudTrail and CloudWatch (AWS-CLAIM) [11].
- **Economic buyer.** The head of platform engineering or the CTO. The CISO signs off on the data boundary.
- **Google opportunity at risk.** "Run your Claude agents on Google Cloud."
  - Claude is GA on Agent Platform, with launches on the same day as Anthropic's API (FACT) [9].
  - Agent Runtime is GA (FACT) [13].
  - The research found no managed Claude harness on Google Cloud.
- **Changes the platform decision?** In part. For Claude-first enterprises, AWS now offers the model and Anthropic's own runtime under one contract. Google offers the model with Google's runtime. The difference matters to teams that want Anthropic's harness behavior.
- **Type of advantage.** Product, through partnership. It also helps AWS's perception as Anthropic's home cloud.
- **More AI consumption on AWS?** Yes. It moves the agent runtime, tool execution and storage into AWS accounts, not only tokens.
- **Google response urgent? Yes.** Claude has the largest share of enterprise LLM API spend in Menlo's survey (INDEPENDENT, M; Menlo is an Anthropic investor; fielded in September 2026) [10]. If Anthropic's harness is managed only on AWS, Google keeps the Claude tokens but loses the runtime layer above them. [INPUT: Anthropic's plans, if any, for Claude Managed Agents on Agent Platform.]
- **What would change this view.**
  - Claude Managed Agents offered on Agent Platform.
  - A published AWS price at GA.
  - The preview staying a beta service for a long time.

### 3. Claude and OpenAI on premises in AWS AI Factories

**Records.** AI-012 (merged with INF-020 and JAPAC-001) and AI-013.

**Status: Announced (undated).**

- About Amazon says AWS "now delivers" Claude on premises (AWS-CLAIM) [14].
- The What's New link in AWS's official briefing returned 404 [15]. The entry itself, found through the What's New API, also says AI Factories "now bring" the models, but gives no price, SLA or country list (FACT) [16].
- iTWire reports a lead time of about 3–6 months and per-customer pricing (INDEPENDENT, M) [17].
- For OpenAI models in AI Factories, iTWire describes a stated intention only (INDEPENDENT, M) [18].

**Readiness: ? / N / N.** Akbank, Forlex and Petrobras are named as exploring or assessing. None is deployed (AWS-CLAIM) [14].

**The eight questions.**

- **Customer problem.** Regulated and sovereign buyers cannot send data to a public cloud but want frontier models. They also need isolation they can explain to a regulator. AWS says Nitro v7 blocks access by AWS operators and by model providers (AWS-CLAIM) [14].
- **Economic buyer.** Government and defense CIOs, banks, and national champions in sovereign programs.
- **Google opportunity at risk.** Sovereign and air-gapped deals.
  - Google Distributed Cloud air-gapped with Gemini is GA (FACT) [19].
  - KDDI's Japan-hosted Gemini offering is in trial (OTHER-CLAIM) [20].
  - On delivered product, Google is ahead today.
- **Changes the platform decision?** Yes, where the buyer names Claude. Google can put Gemini on premises but not Claude. The Register judges an on-premises Claude more convincing to regulated buyers than a zero-retention promise (INDEPENDENT) [21].
- **Type of advantage.** Perception today. Product once AWS delivers it.
- **More AI consumption on AWS?** Yes, over time. It extends Bedrock, Trainium and Nitro into customer data centers.
- **Google response urgent? Yes, but bounded.** Google has a delivered product; AWS has a strong partner and no date. The exposure is in sovereign deals where Claude is a requirement. [INPUT: sovereign and air-gapped pipeline in which Claude was requested.]
- **What would change this view.**
  - A dated GA with a price and a country list.
  - A named production deployment.
  - Anthropic offering Claude on Google Distributed Cloud.

### 4. Amazon Ergo 1.0 on Bedrock and as open weights

**Records.** AI-001 (merged with JAPAC-005), AI-002 and AI-004.

**Status.** GA on Bedrock and on Hugging Face since 12-01 (FACT) [22][23].

**Readiness: Y / Y / S.**

- Commercial: $1 / $3 per 1M tokens on global cross-Region inference, with US routing 10% higher (FACT) [22].
  - There is no batch discount.
  - There is no EU or Asia-Pacific geographic profile.
- Production: Bedrock's service terms apply. The model card promises only "at least 45-day" end-of-life notice, a weaker commitment than Bedrock's usual minimum (FACT) [22].

**Evidence.**

- **Quality.**
  - Artificial Analysis scores Ergo 38, rank 18 overall. That is #2 of 36 open-weight models, behind Kimi K3.1 Pro at 47. Gemini 4 Neon scores 62 (INDEPENDENT; H for rank, M for exact values) [24][25].
  - On AWS's own coding benchmark Ergo scores 65.4, against 85.3 for Claude Opus 5.5 (AWS-CLAIM) [26].
- **Speed.**
  - AWS claims more than 400 tokens/s (AWS-CLAIM) [26].
  - OpenRouter measured a median of 147 tokens/s at launch, rising to 188–209 tokens/s over three days (INDEPENDENT, M) [27][28].
  - Artificial Analysis measured 164 tokens/s at launch and 300 on 12-05 (INDEPENDENT, M) [29].
- **Reliability.** Structured-output error rates were 35–51% (INDEPENDENT, M) [27].
- **AWS's cost claim.** The "3.5x faster at one-tenth the cost of Opus 5.5" claim rests on one task (INDEPENDENT) [27].
- **Verbosity.** Ergo is very verbose: #34 of 36 for output tokens used (INDEPENDENT, M) [29].

**The eight questions.**

- **Customer problem.** A low-price, fast model for high-volume agentic coding and automation, which customers can also run themselves.
- **Economic buyer.** Engineering leaders who run agent fleets and own the token bill. Sovereign buyers who want an open model of US origin.
- **Google opportunity at risk.** Price-sensitive agent workloads.
  - Google's low-price answer there is Gemini 4 Hydrogen, GA at $1.50 / $7.50 (FACT) [30][31].
  - For open-weight deals, Google offers Gemma 4, which is far smaller (FACT) [31].
  - Per task, Ergo costs $1.67 at a score of 38; Hydrogen costs $3.16 at 54 (INDEPENDENT, M) [24]. The scores differ too much for a like-for-like comparison. Neither model is on Artificial Analysis's cost frontier: Claude Haiku 5.5 scores 37 at $0.41 per task [24].
- **Changes the platform decision?** No, not on its own. It is a cost tier inside Bedrock, not a reason to choose AWS.
- **Type of advantage.** Perception first: The Register's verdict was "Amazon is back in the LLM race" (INDEPENDENT) [32]. Price second.
- **More AI consumption on AWS?** Modestly. It adds a first-party margin layer on Trainium. Because the weights are open, Ergo also runs elsewhere, including on Google Cloud.
- **Google response urgent? No.** Gemini models lead Ergo by a wide margin on independent indexes, and Google has its own low-price tiers. Urgency would rise if Ergo Turbo (item 6) delivers its claimed speed at a similar price.
- **What would change this view.**
  - Independent cost-per-task results that beat Hydrogen on coding.
  - A steady release cadence. AWS's earlier first-party line, Nova, got no news at re:Invent (see the absences below).
  - Enterprise adoption data.

AWS deserves credit here. Ergo is the strongest open-weight model of US origin on the Artificial Analysis index, at a low list price (INDEPENDENT) [25].

### 5. Trainium3 cost claim and Trainium4 roadmap

**Records.** INF-003, INF-002 and INF-021.

**Status.**

- Trainium3 is GA (launched December 2025) (FACT) [33].
- Trainium4 is Announced (dated): UltraServers are due in production in the second half of 2027 (AWS-CLAIM) [34].

**Readiness for Trainium3: Y / P / V.**

- Commercial: Capacity Blocks for Trn3 UltraServers cost $4.47 per chip-hour (FACT) [35].
- Production: AWS says Trainium3 serves the majority of Bedrock usage (AWS-CLAIM) [33].

**Evidence.**

- **AWS's cost claim.** Trainium3 UltraServers deliver more than 2x the tokens per dollar of GB300 on InferenceX (AWS-CLAIM) [33].
- **SemiAnalysis.** Trainium3 with vLLM beats GB300 on cost per token at total cost of ownership across most of the curve, with a weaker time to first token. AWS engineering supported the study (INDEPENDENT, M) [36].
- **MLPerf: Ironwood has a training result; Trainium has none.** Only Google has an MLPerf result for its current chip. In MLPerf Training v6.1 (2026-11-16), Ironwood trained DeepSeek-V3 671B on 8,192 chips in 1.70 minutes, about the same accelerator-hours as NVIDIA's 10,240 GB300 GPUs in 1.38 minutes (FACT, H for the times; ESTIMATE, M for the ratio) [197]. AWS has never submitted Trainium, and no Ironwood MLPerf Inference result exists (FACT, H) [37]. Both vendors took part in the SemiAnalysis studies of their chips.
- **Trainium4 targets.**
  - AWS now targets 10x MXFP4, 5x MXFP8 and 9x BF16 compute versus Trainium3, and 5x the memory bandwidth (AWS-CLAIM) [38].
  - No absolute specifications were published (INDEPENDENT) [38].
  - SemiAnalysis reports that Trainium4 had not yet taped out (INDEPENDENT, M) [39].
- **Restated lab capacity.** AWS repeated the OpenAI 2 GW Trainium commitment from 2027 and said Claude runs on more than 1M Trainium2 chips (AWS-CLAIM) [40].

**The eight questions.**

- **Customer problem.** Lower cost per token for large inference and training estates.
- **Economic buyer.** AI labs and AI-native companies with large inference bills. Bedrock is also a large internal buyer.
- **Google opportunity at risk.** TPU's position as the proven non-NVIDIA accelerator at scale, and TPU capacity deals with labs and AI-native companies.
  - Ironwood is GA at $12.00 per chip-hour on demand and $5.40 on a three-year commitment in us-central1 (FACT) [41].
  - Ironwood reached GA on 2026-03-31, according to Google's Cloud TPU release notes [43]. Google's 2025-11-06 post said it would be "generally available in the coming weeks" [42].
  - TPU 8t and 8i were announced on 2026-04-22 for GA later in 2026. GA was not verified by 12-05 (FACT) [44].
- **Changes the platform decision?** For labs and AI-native companies, yes, because they choose on silicon economics. For most enterprises, no, because they use Trainium indirectly through Bedrock.
- **Type of advantage.** Product (cost) and perception: a credible second non-NVIDIA stack.
- **More AI consumption on AWS?** Yes. Cheaper inference lets Bedrock price aggressively, as with Ergo at $1 / $3, and keeps lab compute on AWS.
- **Google response urgent? Yes, for TPU go-to-market.**
  - AWS now makes a public tokens-per-dollar claim with partial independent support, while TPU 8 GA is unverified.
  - Chip-hour list prices cannot be compared across architectures; only cost per token on a shared workload can.
  - One response is for Google to publish comparable cost-per-token data. The trade-off is exposure to selective counter-benchmarks.
- **What would change this view.**
  - An independent benchmark run without vendor support.
  - An MLPerf Inference result from either vendor, and any MLPerf result for Trainium.
  - Trainium4 tape-out and absolute specifications.
  - TPU 8 GA with a price.

### 6. Trainium3SR and Ergo Turbo

**Records.** AI-003 (merged with INF-001).

**Status: Private preview (limited).** AWS claims about 2,200 output tokens/s, nearly 5x standard Ergo (AWS-CLAIM) [34]. AWS says the price "will be announced later" (FACT) [34].

**Readiness: G / N / N.**

- No independent throughput measurement was found.
- SemiAnalysis describes an SRAM decode chip with about 4 GB of SRAM per package (INDEPENDENT, M) [39].
- i10x reads it as AWS bringing fast decode in-house, months after a Cerebras deal (INDEPENDENT) [45].

**The eight questions.**

- **Customer problem.** Very fast token generation for interactive agents and coding loops, where latency limits how many steps an agent can take.
- **Economic buyer.** Developer-tool vendors and teams that run agent loops; labs that serve fast tiers.
- **Google opportunity at risk.** Fast-inference tiers and TPU 8i positioning. Google has no shipped SRAM-decode equivalent, and TPU 8i GA is unverified (FACT) [44]. Neither side has a GA product here.
- **Changes the platform decision?** Not yet. It is a gated preview with no price.
- **Type of advantage.** Perception today. Product if it ships at volume.
- **More AI consumption on AWS?** Potentially, for agent workloads limited by latency.
- **Google response urgent? No, not yet.** Nothing is GA and no price is published. This is still the item most likely to become urgent, because AWS has generally delivered silicon on its stated cadence (HYPOTHESIS, M, based on this study's AWS delivery ledger).
- **What would change this view.**
  - A dated GA and a price per token for Turbo.
  - Independent speed tests.
  - Turbo extended to third-party models.

### 7. P7-VeraRubin UltraServers and P7-Rubin instances

**Records.** INF-004.

**Status: GA.** P7-VeraRubin UltraServers are in US East (N. Virginia) and P7-Rubin in US West (Oregon). Full specifications are published (FACT) [46][47].

**Readiness: Y / P / N.** Capacity Blocks are the named purchase route. No on-demand or Savings Plans price is published (FACT) [46].

**The eight questions.**

- **Customer problem.** Access to NVIDIA's newest rack-scale systems for frontier training and large inference.
- **Economic buyer.** AI labs, AI-native companies, enterprises that train models, and the procurement teams that buy GPU capacity.
- **Google opportunity at risk.** A5X Vera Rubin.
  - NVIDIA said on 10-21 that the first Google instances were live with one customer and that GA was planned for November (OTHER-CLAIM) [48].
  - Google's documentation shows A5X capacity only through future reservations via the account team (FACT) [49].
  - Broad self-serve availability is not evidenced. Google's status is limited availability (M).
- **Changes the platform decision?** For GPU buyers, possibly. Time to capacity decides many training deals.
- **Type of advantage.** Product (availability) and the perception of reaching GA first.
- **More AI consumption on AWS?** Yes, for training and large inference.
- **Google response urgent? Yes.** AWS has a GA label, published specifications and two Regions, while A5X is reservation-only. If A5X has reached GA since the research cut-off, the answer becomes No. [INPUT: A5X GA status and delivered capacity.]
- **What would change this view.**
  - Confirmation that A5X is GA.
  - Evidence that P7 capacity is not in practice available to customers outside the anchor accounts.
  - An on-demand P7 price.

### 8. AI spend governance: AI cost governance, Bedrock Gateway and smart routing

**Records.** AI-018 (merged with INF-069), AI-016 and AI-017.

**Status.**

- **AI cost governance is GA**, free, in all commercial Regions (FACT) [50].
  - Budgets per user and per group are still in preview.
  - Spend blocking covers Bedrock only, at account level (FACT) [50].
- **Bedrock Gateway and smart routing are in gated preview**, with no price, Regions or GA date (FACT) [51].

**Readiness.** Y / Y / S for cost governance; G / N / N for Gateway and routing.

**Claims.**

- Smart routing gives comparable quality at 40–50% lower inference cost (AWS-CLAIM) [52].
- monday.com reports 57% lower average cost on an internal benchmark, and Bundesliga 35% (OTHER-CLAIM) [52].
- The Gateway will govern models outside Bedrock, including other providers' models through customer credentials and self-hosted models (AWS-CLAIM) [51].

**The eight questions.**

- **Customer problem.** Finance and platform teams cannot see or cap AI spend by user, team or model across tools, and alerts arrive late.
- **Economic buyer.** The CFO and the FinOps lead, with the platform owner.
- **Google opportunity at risk.** Any Agent Platform or Gemini Enterprise deal where cost control is a buying criterion.
  - Google announced "real-time spend caps" at Gemini at Work on 10-08 (GOOGLE-CLAIM) [53].
  - Hacker News commenters say the caps went GA on 10-30 but that enforcement "isn't instant" (OTHER-CLAIM, L) [54].
  - In the same week as re:Invent, a widely read Hacker News thread described a 20-minute Google Cloud AI budget alert that fired 10 hours late, followed by a $76K bill (OTHER-CLAIM, unverified) [54].
- **Changes the platform decision?** Not alone. It removes an objection and gives AWS a CFO-level message in a week when a Google billing story was circulating.
- **Type of advantage.** Product: the billing part is GA and free. Perception from the timing.
- **More AI consumption on AWS?** Indirectly. If the Gateway ships with support for outside models, it puts AWS in the control path of AI spend that runs elsewhere, including on Gemini.
- **Google response urgent? Yes.**
  - The GA part is live and free.
  - The spend-control perception gap costs competitors little to exploit.
  - Proof that spend caps are enforced matters more than new features. [INPUT: spend-cap GA date, enforcement latency, and the incident review for the reported case.]
- **What would change this view.**
  - Google publishing its spend-cap enforcement latency.
  - Bedrock Gateway staying gated through 2027.
  - Independent tests of smart-routing quality.

### 9. IAM for agents: identity, attribution and credential broker

**Records.**

- AI-020 (merged with INF-058).
- AI-021 (merged with INF-059).
- AI-022 and AI-023.

**Status: Public preview.**

- IAM agent and workload identity is available in all commercial Regions for supported integrations. The price is not published (FACT) [55].
- The IAM Credential Broker is in preview (FACT) [56].

**Readiness: P / P / N.**

**The eight questions.**

- **Customer problem.** Agents act with borrowed human or service credentials. Security teams cannot tell what an agent did, or for whom, and cannot limit it. AWS offers per-agent identities that follow the SPIFFE standard, with short-lived credentials (AWS-CLAIM) [55].
- **Economic buyer.** The CISO and the identity team.
- **Google opportunity at risk.** Regulated agent deployments (W6), where Google sells Agent Identity, Agent Gateway and Model Armor.
  - Agent Gateway and Agent Registry are GA (FACT) [13].
  - Google's Agent Identity API launched on 06-18. Its stage was not captured (FACT, M) [13].
- **Changes the platform decision?** Yes, for estates centered on AWS. Agent identity inside the IAM that security teams already run is hard to displace. The Credential Broker also issues credentials for Azure and Google Cloud (AWS-CLAIM) [56].
- **Type of advantage.** Product, plus distribution through the IAM installed base.
- **More AI consumption on AWS?** Indirectly. Identity is where control of agent traffic starts.
- **Google response urgent? Yes.** Agent identity is becoming a gate for regulated rollouts, and the stage of Google's offering is not clearly documented. Any response that relies on GA status should first confirm that stage. [INPUT: Agent Identity API stage and roadmap.]
- **What would change this view.**
  - AWS slipping to GA beyond mid-2027.
  - Evidence that Google's Agent Identity is GA with equivalent standards support.

### 10. AWS Greenlight

**Records.** AI-024 (merged with INF-061).

**Status: Public preview**, with no price, Regions or gating details (FACT) [57].

**Readiness: P / N / N.** ServiceNow plans to integrate Greenlight into its AI Control Tower (OTHER-CLAIM) [57].

**What AWS claims and what others said.**

- Greenlight compiles natural-language business rules into deterministic rules, enforced outside the agent.
- It gives a mathematical proof that agents do not break those rules, without testing every case (AWS-CLAIM) [57].
- theCUBE called it the week's most important launch (INDEPENDENT) [58].
- The Register's story named no customers and offered no independent assessment (INDEPENDENT) [59].

**The eight questions.**

- **Customer problem.** Enterprises will not let agents act on money, data or customers without a guarantee that the rules hold, and testing cannot cover every case.
- **Economic buyer.** The chief risk officer, CISO and compliance function, with the business owners of high-stakes workflows.
- **Google opportunity at risk.** Regulated, governed workflows (W6). Google offers semantic governance policies in public preview (FACT) [13]. The research found no formal-verification equivalent at Google.
- **Changes the platform decision?** Potentially, yes. "Provable" policy is a new buying criterion that Google cannot meet today. AWS has a decade of automated-reasoning products behind the claim, including IAM Access Analyzer (AWS-CLAIM) [57].
- **Type of advantage.** Product (differentiated technology) and perception.
- **More AI consumption on AWS?** Indirectly. It makes AWS look like the safer place to run high-stakes agents.
- **Google response urgent? Yes.** This is the most differentiated technical launch of the week. If "provable" becomes a line in requests for proposal, Google loses on paper before the product is even GA. There are three response paths, each with a trade-off:
  - Partner: faster, but creates a dependency.
  - Build: takes time.
  - Reframe the criterion: costs credibility if buyers already value proofs.
- **What would change this view.**
  - An independent evaluation showing narrow coverage or hard rule authoring.
  - Pricing that limits use.
  - A Google formal-methods offering.

### 11. AWS control planes reaching into Google Cloud

**Records.** AI-035, INF-063, INF-068 and AI-021.

**Status.**

- Security Hub posture and exposure management for Google Cloud is GA since 11-17. It discovers GCP VMs, images, functions and identities, with a 30-day free trial (FACT) [60].
- Systems Manager runbooks that act on Google Cloud and Azure are GA (FACT) [61].
- Continuum for agents is in gated preview in four Regions. It discovers agents, including unregistered "shadow" agents, across AWS, Azure and Google Cloud (FACT) [62].
- The Credential Broker, which also issues credentials for Azure and Google Cloud, is in preview (FACT) [56].

**Readiness.** Y / P / S for Security Hub; G / N / N for Continuum.

**The eight questions.**

- **Customer problem.** Multicloud estates want one security and operations console.
- **Economic buyer.** The CISO and the head of cloud operations.
- **Google opportunity at risk.** Security and operations for Google Cloud workloads at customers whose primary cloud is AWS.
  - Google sells Security Command Center and Wiz, which has been part of Google Cloud since Next '26 (FACT) [63].
  - Google's Agent Gateway for cross-cloud reaches the other way, into EKS and AKS, in limited preview (FACT) [13].
- **Changes the platform decision?** Not the platform choice. It does decide whose console governs the Google Cloud estate.
- **Type of advantage.** Distribution, through the installed base of AWS security tools.
- **More AI consumption on AWS?** Little directly. It captures the control point and the data about Google Cloud estates. AWS says "thousands of customers" have used Continuum (AWS-CLAIM) [64].
- **Google response urgent? No.** Wiz gives Google a GA multicloud answer, and Google's own cross-cloud agent governance points the other way. The exposure is limited to accounts where the AWS security console already rules.
- **What would change this view.**
  - Evidence that AWS-first customers drop third-party posture tools for Security Hub.
  - Continuum for agents reaching GA with wide Google Cloud coverage.

### 12. AWS Context

**Records.** AI-038 (merged with INF-053).

**Status: GA in three Regions** (us-east-1, us-west-2, eu-west-1, per a secondary summary) [65]. Creating and storing context graphs for eligible AWS sources is free (FACT) [66][67].

**Readiness: Y / Y / N.** BBVA and 3M are named as preview users (OTHER-CLAIM) [67].

**Claims.** BBVA's loan-risk answer accuracy rose from 54% to 89%, and to 97% with feedback (OTHER-CLAIM) [67].

**The eight questions.**

- **Customer problem.** Agents query the wrong tables and dashboards because business meaning is not written down anywhere they can read.
- **Economic buyer.** The chief data officer and the head of the data platform.
- **Google opportunity at risk.** Activating the data estate (W8).
  - BigQuery with Knowledge Catalog is live (FACT) [68].
  - Cross-cloud connections that query AWS, Azure and Salesforce data from BigQuery went GA on 11-25 (FACT) [68].
- **Changes the platform decision?** At the margin, yes. A free semantic layer over AWS data raises the cost of moving that data, or the agents that use it, to Google.
- **Type of advantage.** Product, and commercial (free).
- **More AI consumption on AWS?** Yes. Agents built on Context run where the graph is.
- **Google response urgent? Yes.** Context targets the same layer as Knowledge Catalog, and it is free. Google's counter, cross-cloud BigQuery, reaches AWS data without moving it. [INPUT: Knowledge Catalog pricing and usage.]
- **What would change this view.**
  - Slow Region expansion.
  - Customer evidence that the accuracy gains hold outside AWS's examples.

### 13. Athena powered by DuckDB, and Redshift Serverless express configuration

**Records.** INF-051 and INF-052.

**Status.** Athena on DuckDB is in public preview with no price. Redshift Serverless express configuration is GA (FACT) [69][70].

**Readiness.** P / N / N and Y / Y / S.

**Claims.**

- Athena on DuckDB is up to 2x faster and up to 50% cheaper than Athena engine v3 on large datasets (AWS-CLAIM) [69].
- DuckDB is to become the common engine across AWS analytics through 2027 (AWS-CLAIM) [40].

**The eight questions.**

- **Customer problem.** Simple, fast, serverless SQL with no cluster sizing. That is BigQuery's core strength.
- **Economic buyer.** The head of the data platform, and analytics teams.
- **Google opportunity at risk.** BigQuery's simplicity advantage in accounts whose primary cloud is AWS, and BigQuery cross-cloud deals.
- **Changes the platform decision?** Modestly. It weakens one reason to add BigQuery.
- **Type of advantage.** Product.
- **More AI consumption on AWS?** It keeps analytics, and the agents that query it, on AWS.
- **Google response urgent? No.** Athena on DuckDB is a preview without a price, and the common-engine plan runs over years. BigQuery is GA and mature.
- **What would change this view.**
  - GA at a price below BigQuery on-demand.
  - Benchmarks at scale.

### 14. AWS Quick Docs, Sheets and Slides, and the Kiro–Quick pooled license

**Records.** AI-055, AI-056 and AI-048.

**Status.**

- Quick Docs is in public preview in five Regions. The price is not published, and re:Invent attendees were offered six months of Quick free (FACT) [71].
- Sheets and Slides are due in preview in January 2027 (AWS-CLAIM) [72].
- The Kiro–Quick pooled license is in public preview. Each $20 Kiro seat adds 500 credits a month to a pool shared with Quick (FACT) [73].

**Readiness: P / P / N.**

**The eight questions.**

- **Customer problem.** Knowledge workers want agents that co-edit documents and act on mail and meetings. Buyers want one AI license across developers and business users.
- **Economic buyer.** The CIO and the head of the digital workplace.
- **Google opportunity at risk.** Workspace and Gemini Enterprise seats (W3).
  - Docs, Sheets and Slides are GA (FACT) [74].
  - Gemini Enterprise Standard and Plus start at $30 per seat with pooled credits and include Antigravity (FACT) [75].
- **Changes the platform decision?** Unlikely. Office suites have high switching costs, and the research found no customer replacing one. A columnist in The Register, citing the WorkDocs shutdown, argued that Amazon "can't be trusted to keep the software they build" (INDEPENDENT, opinion) [76].
- **Type of advantage.** Commercial (bundling) and perception.
- **More AI consumption on AWS?** Little in the near term. The pooled license is the part to watch: it puts developer and knowledge-worker AI spend inside one AWS commitment.
- **Google response urgent? No.** Workspace is the incumbent, and Quick is a preview without a price.
- **What would change this view.**
  - Published Quick pricing below Gemini Enterprise.
  - A large customer moving seats.
  - Evidence that the pooled license is winning developer-plus-business bundles.

### 15. Shared Kiro Crew and Kiro enterprise controls

**Records.** AI-041, AI-043 and AI-045.

**Status.**

- Kiro Crew launched "starting today" with no GA or preview label. It is counted as GA here and flagged (FACT on the wording) [77].
- Kiro enterprise management is GA (FACT) [78].
- Kiro for VS Code has been GA since 11-20 and had about 9,500 installs by 12-05 (INDEPENDENT) [79].

**Readiness: Y / P / V.**

- No crew-specific price is stated beyond Kiro credits [78].
- HERE Technologies is named as a production user (OTHER-CLAIM) [78].
- AWS says Kiro monthly users grew about 9x year on year (AWS-CLAIM) [78].

**The eight questions.**

- **Customer problem.** Teams want coding agents that share memory, skills and budgets, under enterprise policy and with cost telemetry.
- **Economic buyer.** The VP of engineering and the platform engineering team.
- **Google opportunity at risk.** Coding agents (W2).
  - Antigravity is GA (FACT) [80].
  - Gemini Code Assist stopped new sales on 10-09 in favor of Antigravity (FACT) [81].
  - Customers going through that transition are open to re-evaluating.
- **Changes the platform decision?** Not on its own.
  - Independent developer surveys show Claude Code leading, and Kiro does not appear in the reported results (INDEPENDENT, M) [82][83].
  - Strands, AWS's open-source agent framework, has about 3.3x the PyPI downloads of Google's ADK (INDEPENDENT, ESTIMATE from download counts) [84]. AWS's developer reach is real even where Kiro's is not.
- **Type of advantage.** Distribution, through the AWS account, IAM and pooled credits.
- **More AI consumption on AWS?** Yes. Kiro usage consumes Bedrock tokens and AWS commitments.
- **Google response urgent? No.** Kiro's independent traction is weak and Antigravity is GA. In coding, the larger risk to Google is Claude Code and Codex, not Kiro. The exception is Code Assist customers who must migrate. [INPUT: Code Assist renewal base and migration status.]
- **What would change this view.**
  - Kiro appearing with meaningful share in independent surveys.
  - Enterprise wins credited to Crew.

### 16. AgentCore payments for agentic commerce

**Records.** AI-026.

**Status: GA since 11-29** in five Regions, in US dollars and euros (FACT) [85]. It extends the agent-to-API payments that went GA in August to merchant checkout through Stripe, PayPal and Amazon Pay (FACT) [86].

**Readiness: Y / P / N.** The price is on the AgentCore pricing page, which the research did not capture.

**The eight questions.**

- **Customer problem.** Shopping agents need to complete purchases without exposing card data, and with a signed record of the buyer's approval (AWS-CLAIM) [85].
- **Economic buyer.** The head of digital commerce and the payments lead at retailers and marketplaces.
- **Google opportunity at risk.** Agentic commerce (W5).
  - Google's Agent Payments Protocol (AP2), version 0.2, was donated to FIDO and is in preview (FACT) [87].
  - Google's strength is the protocol and its consumer surfaces. The research found no managed checkout service on Google Cloud.
- **Changes the platform decision?** For merchants that build agents on AWS, it removes integration work. It does not decide the platform for consumer surfaces.
- **Type of advantage.** Product: a GA managed service against a protocol in preview.
- **More AI consumption on AWS?** Modestly: agent runtime and transaction handling.
- **Google response urgent? No.** Agentic checkout volumes are still small, and AP2 is a standard that AWS could adopt. Urgency rises if a major payments provider ties agent checkout to AgentCore.
- **What would change this view.**
  - Transaction-volume data.
  - AWS adopting or rejecting AP2.
  - A Google managed checkout.

### 17. Marketplace for agents and forward-deployed engineering

**Records.**

- AI-039 (merged with INF-078).
- AI-040 (merged with INF-077).
- AI-008.

**Status.**

- **Marketplace.** Agent mode, the Data as a Service product type and Express Checkout are GA, per What's New posts of 11-19 (FACT) [88].
  - AWS claims about 6,000 agents and tools are listed (AWS-CLAIM) [88].
  - Budget-bounded autonomous purchasing is not verified, because the blog body could not be read [89].
- **Partner engineering.** The Forward Deployed Engineering Competency is GA, with 22 partners, and AWS says its engagements reach production in 45–90 days (AWS-CLAIM) [90].
- **AWS and OpenAI.** The joint AWS–OpenAI forward-deployed engineering offer is announced, with no date (AWS-CLAIM) [6].

**Readiness: Y / P / V.**

- The listing fee is 3% for public SaaS offers and 1.5–3% for private offers (FACT) [91].
- Salesforce cites more than $8B of sales through AWS Marketplace (OTHER-CLAIM) [88].

**The eight questions.**

- **Customer problem.** Buying third-party AI software is slow, and customers want to spend committed cloud budgets on it. The Devin listing in AWS Transform, for example, counts toward AWS commitments (AWS-CLAIM) [92].
- **Economic buyer.** Procurement and the CIO. ISVs on the selling side.
- **Google opportunity at risk.** Gemini Enterprise's Agent Marketplace, which is GA (FACT) [93], Google Cloud Marketplace, and partner-sourced AI deals.
- **Changes the platform decision?** It reinforces an existing AWS commitment rather than creating a new one.
- **Type of advantage.** Distribution and commercial.
- **More AI consumption on AWS?** Yes. It turns third-party AI spend into AWS commitment drawdown (HYPOTHESIS, M, generalized from the Devin terms).
- **Google response urgent? Yes.** Commitment drawdown is a main reason ISVs list and buyers buy, and AI agents are the fastest-growing category. [INPUT: Google Cloud Marketplace AI-agent sales and commitment-drawdown terms.]
- **What would change this view.**
  - Evidence that agent-mode purchasing is rarely used.
  - Google matching on drawdown and fees.

### 18. Amazon Connect Customer agentic capabilities

**Records.** AI-061.

**Status: not verified overall.**

- Manager Assist ("chat with your data") went GA on 11-29 (FACT) [94].
- Evaluation scores for each AI agent are available in nine Regions (FACT) [95].
- The status of predictive insights and Resolutions is not stated [96].

**Readiness: ? / P / V.**

- Connect's AI voice bundle costs $0.038 per minute (FACT) [97].
- AWS claims predictive insights identify a caller's intent with more than 90% accuracy (AWS-CLAIM) [96].
- Affirm is a pilot user. Flybuys and MUFG are announced (OTHER-CLAIM) [96].

**The eight questions.**

- **Customer problem.** Contact centers want agents that resolve issues from end to end, and want to measure them.
- **Economic buyer.** The head of customer service or customer experience.
- **Google opportunity at risk.** Customer service and voice (W4). Google renamed its customer engagement suite "Gemini Enterprise for CX". The research did not verify its status.
- **Changes the platform decision?** Connect is a SaaS contact center. Existing Connect customers get these features without a new platform decision.
- **Type of advantage.** Product, plus the Connect installed base.
- **More AI consumption on AWS?** Yes, through per-minute AI charges.
- **Google response urgent? No, on this evidence.** The Connect items are incremental and partly unverified. This assessment is weak because Google's own CX status was not verified. [INPUT: Gemini Enterprise for CX status and pipeline.]
- **What would change this view.**
  - GA of Resolutions with independent outcome data.
  - Large Connect seat wins tied to agentic features.

### 19. MUFG names AWS one of its primary AI providers

**Records.** JAPAC-002.

**Status.** A customer announcement on 12-01 (FACT) [98].

- MUFG uses Bedrock, Claude Code, Connect (2,500 seats planned), Neptune and Strands.
- MUFG expects its agent architecture to cut staff-handled tasks by 90% (AWS-CLAIM, forward-looking) [98].

**Readiness.** – / – / V.

**The eight questions.**

- **Customer problem.** Group-wide AI adoption at a megabank, with one primary provider for models, agents and contact center.
- **Economic buyer.** The group CIO or CDO.
- **Google opportunity at risk.** Japanese financial services, where Google pitches Gemini on Google Distributed Cloud with KDDI (OTHER-CLAIM) [20].
- **Changes the platform decision?** For MUFG, yes. "One of" its primary providers leaves room for others.
- **Type of advantage.** Perception and distribution: a reference customer.
- **More AI consumption on AWS?** Yes.
- **Google response urgent? Yes, in Japanese financial services.** A megabank reference shapes its peers. [INPUT: Google's position at MUFG and the other Japanese megabanks.]
- **What would change this view.**
  - Peer banks naming Google as a primary AI provider.
  - MUFG naming a second provider.

## Full inventory

Every de-duplicated record, grouped by area.

- Dates are 2026 and written as month-day.
- Readiness is tech / commercial / production, using the codes defined at the start of this document.
- "Src" numbers refer to the source list at the end.
- X rows are cross-check items that the inventories missed. They are not counted.

### Models and model supply

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-001 + JAPAC-005 | Amazon Ergo 1.0 on Bedrock (1.1T MoE, 55B active, 1M context) | 12-01, CEO keynote | GA | Net-new | Y / Y / S | $1 / $3 per 1M tokens (global); US route +10%; no batch discount | Gemma 4 open weights (GA, far smaller); Gemini 4 Hydrogen $1.50 / $7.50 (GA) | High: low-price anchor for agentic coding; AA index 38 vs 62 for Gemini 4 Neon | [26][22][29] |
| AI-002 | Ergo open weights on Hugging Face under a custom license | 12-01, CEO keynote | GA | Net-new | Y / Y / N | Free; separate deal reported for model hosts above $20M revenue | Gemma 4 open weights (GA) | Medium: US-origin open model for sovereign and self-hosted builds | [23][32] |
| AI-004 | Ergo inside Kiro (experimental) | 12-01, blog | Public preview | Incremental | P / Y / N | Paid Kiro tiers; 1.2x credit multiplier | Gemini 4 models in Antigravity (GA) | Low: Kiro's defaults remain Claude | [99] |
| AI-005 | OpenAI GPT-6 Cyber (Daybreak Red) for eligible customers; same-day pledge for future cyber models | 12-01, CEO keynote | Private preview | Net-new | G / P / V | $20 / $100 per 1M tokens (gated) | Gemini 4 cyber variants, allowlisted (gated) | High: OpenAI security models sold inside the AWS contract | [6][5][8] |
| AI-006 | Daybreak Blue: GPT-6 Sol, and GPT-6 Luna, for eligible customers | 12-01, Bedrock doc history | Private preview | Incremental | G / P / N | List $2 / $10 (Sol), $0.10 / $0.50 (Luna); gating unclear | None: no OpenAI proprietary models on Agent Platform | Medium: widens the OpenAI catalog gap | [5][8] |
| X-01 (cross-check) | OpenAI GPT-6.2 Astra and GPT-6.2 Sol GA on Bedrock (cross-check only) | 11-17, What's New | GA | Incremental | Y / Y / N | $8 / $40 (Astra); $2 / $10 (Sol) | None: no OpenAI proprietary models on Agent Platform | High: frontier OpenAI models GA on AWS before the event | [4][8] |
| AI-009 | Private Safety Processing for OpenAI models (safety data in customer S3 and KMS) | 12-01, Bedrock doc history | Public preview | Net-new | P / N / N | Not published | Not verified; Agent Platform CMEK and residency (GA) are adjacent | Medium: removes a regulated-buyer objection to OpenAI models | [5] |
| AI-010 | Bedrock trusted access programs; Anthropic EFS and EDC controls | 11-23, pre:Invent | Public preview | Net-new | P / N / N | Not published | Anthropic Cyber Verification Program on Agent Platform (Preview) | Medium: provider safeguards inside the cloud contract | [5] |
| AI-011 | Bedrock watermarking extended to Claude and OpenAI models | 11-19 to 11-29, pre:Invent | GA | Incremental | Y / Y / S | No extra charge stated | SynthID (not re-verified) | Low | [5] |
| AI-012 + INF-020 + JAPAC-001 | Claude on premises in AWS AI Factories (Opus, Sonnet, Haiku; Fable by geography) | 12-02, Data & AI keynote | Announced (undated) | Net-new | ? / N / N | Not published; quoted per customer (reported) | Gemini on GDC air-gapped (GA, IL6); no on-prem Claude from Google | High: sovereign buyers get Claude without public cloud | [14][16][17] |
| AI-013 | OpenAI models in AWS AI Factories | 12-01, press release | Announced (undated) | Net-new | N / N / N | Not published | None | Medium: readiness disputed (iTWire: an intention) | [6][18] |
| AI-015 | Claude Desktop, Cowork and Claude Code via Bedrock; Claude Enterprise in Marketplace; Claude in GovCloud | 12-02, Anthropic blog | Not verified | Incremental | ? / ? / ? | Not published | Claude in Gemini Enterprise app (GA); Claude on Agent Platform (GA) | Medium: Claude seats bought through AWS | [100] |

### Bedrock platform and AI spend control

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-016 | Bedrock Gateway: per-user dollar budgets, model allow-lists, external and self-hosted models | 12-01, CEO keynote | Private preview | Net-new | G / N / N | Not published | Agent Gateway (GA) for agent traffic; real-time spend caps announced Oct (status unverified) | High: a CFO control point that can sit over non-AWS models | [51] |
| AI-017 | Smart routing within Anthropic and OpenAI families, with shadow mode | 12-01, CEO keynote | Private preview | Incremental | G / N / N | Not published | Not verified this run | Medium: claims 40 to 50% savings; customers report 35 to 57% | [51][52] |
| AI-018 + INF-069 | AI cost governance in Billing: AI cost dashboard, AI budgets, Bedrock spend blocking | 12-01, What's New | GA | Net-new | Y / Y / S | Free | Billing budgets; spend caps GA 10-30 per user reports, enforcement lag reported | High: arrives as a late Google AI-budget alert trended on HN | [50][54] |
| AI-019 | Org-wide distribution of accepted Marketplace private offers for third-party models | 11-16, pre:Invent | GA | Incremental | Y / – / S | n/a | Marketplace private offers (not verified) | Low | [5] |

### Agent platform: runtime, identity, policy

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-014 | Claude Managed Agents for Bedrock (Anthropic's harness, run by AWS), 14 Regions | 12-01, What's New | Public preview | Net-new | P / P / N | No extra charge in preview; Anthropic's $0.08 per session-hour applies only on its own platform | Claude on Agent Platform (GA) plus Agent Runtime (GA); no managed Claude harness verified | High: Anthropic's own runtime inside the AWS boundary | [11][12] |
| X-02 (cross-check) | Bedrock Managed Agents for OpenAI (cross-check only) | 12-01, OpenAI blog | Public preview | Incremental | P / ? / N | Not captured | None | Medium: OpenAI's agent runtime also lands on AWS first | [7] |
| AI-020 + INF-058 | IAM agent and workload identity (SPIFFE, short-lived credentials) | 12-01, CEO keynote | Public preview | Net-new | P / P / N | Not published (EKS integration no extra charge) | Agent Identity API (launched 06-18; stage not captured) | High: agent identity inside the IAM estate buyers already run | [55] |
| AI-021 + INF-059 | Agent credentials: IAM Credential Broker, STS GetScopedCredentials, Sign-In EMA, Credential Daemon | 11-17 to 12-01, pre:Invent | Public preview | Net-new | P / P / N | Not published | Not verified | Medium: Broker issues tokens for Azure and GCP too | [56] |
| AI-022 | CloudTrail attribution of actions to the agent identity | 12-01, CEO keynote | Public preview | Incremental | P / N / N | Not published | Cloud Audit Logs (agent attribution not verified) | Medium: audit trail is the regulated buyer's gate | [86] |
| AI-023 | EKS identity for agents | 12-01, What's New | Public preview | Incremental | P / Y / N | No extra charge | GKE Workload Identity (not re-verified); Agent Gateway for GKE (Preview) | Low | [101] |
| AI-024 + INF-061 | AWS Greenlight: natural-language rules compiled by automated reasoning, enforced outside the agent | 12-01, CEO keynote | Public preview | Net-new | P / N / N | Not published | No formal-verification equivalent; semantic governance policies (Preview) | High: provable agent policy becomes a buying criterion | [57][102] |
| AI-025 | Strands Box: open-source sandbox for Claude Code, Codex and Kiro CLI | Nov (exact date not pinned), pre:Invent | Public preview | Net-new | Y / Y / N | Free, open source | Agent Platform sandboxes (GA) | Medium: governs rival coding agents too | [103] |
| AI-026 | AgentCore payments: Stripe, PayPal and Amazon Pay checkout in agents | 11-29, pre:Invent | GA | Incremental | Y / P / N | AgentCore pricing page (not captured) | AP2 protocol v0.2 (Preview, donated to FIDO); no managed checkout verified | High for agentic commerce | [85] |
| AI-027 | AgentCore harness Connections: admin-approved tool catalog | 11-29, pre:Invent | Public preview | Incremental | P / N / N | Not stated | Gemini Enterprise connectors (GA batches) | Medium | [104] |
| AI-028 | AgentCore cost per session, trace and span; Evaluations price cut | 12-01, CEO keynote | Public preview | Incremental | P / P / N | Evaluations 10x (built-in) and 3x (custom) cheaper | Agent Observability (GA); per-session cost not verified | Medium | [105] |
| AI-029 | AgentCore Evaluations: datasets, scenario generation, failure insights | 11-30, pre:Invent | Public preview | Incremental | P / N / N | Not stated | Gen AI evaluation service (GA) | Low | [86] |
| AI-030 | AgentCore Policy: third-party guardrail providers | 12-01, release notes | Public preview | Incremental | P / P / N | Policy $25 per 1M authorizations (existing) | Model Armor (GA); partner integrations not verified | Medium | [86] |
| AI-031 | Agent Registry: quarantine, auto-detection, entitlement-based discovery | 12-01, release notes | Public preview | Incremental | P / P / N | 5,000 records free, then $0.0004 each | Agent Registry (GA) | Medium | [86] |
| AI-032 | AgentCore Runtime and Gateway hardening (more Regions, 10 GB images, 2,000 TPS default) | 11-30, release notes | GA | Incremental | Y / Y / V | Runtime v1 $0.0895 per vCPU-hr; Gateway $5 per 1M calls | Agent Runtime (GA; default 90 queries per minute per region) | Medium: default limits now well above Google's | [86] |

### Coding and software delivery

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-041 | Shared Kiro Crew: team agent workspace with shared memory, identity and budget | 11-30, Developer keynote | GA | Net-new | Y / P / V | Kiro credits; crew price not stated | Antigravity (GA); /swarm multi-agent (Preview) | High: team coding agent inside the AWS account | [78] |
| AI-042 | Kiro memory sync; imports memories from Claude Code and Codex | 11-30, blog | GA | Incremental | Y / Y / N | In Kiro plans | Not verified | Low | [78] |
| AI-043 | Kiro enterprise management: policy-as-code, OpenTelemetry cost telemetry | 11-30, blog | GA | Incremental | Y / P / N | Not stated | Antigravity via Gemini Enterprise (GA); admin controls not verified | Medium: enterprise controls gate coding-agent rollouts | [78] |
| AI-044 | Kiro reviewer: review before the pull request | 12-01, changelog | Public preview | Incremental | P / P / N | Preview limits per day and per review | Not verified | Low | [106] |
| AI-045 | Kiro for VS Code (extension, not a forked IDE) | 11-20, pre:Invent | GA | Incremental | Y / Y / N | In every Kiro plan | Antigravity IDE extensions (GA); Code Assist no new sales since 10-09 | Medium: removes the IDE switch; 9.5K installs so far | [107][79] |
| AI-046 | Kiro batch: Crew conductor mode, remote workspaces, multi-day CLI runs | 11-19 to 11-23, pre:Invent | Not verified | Incremental | ? / ? / N | Not verified | Antigravity CLI (GA) | Low | [108] |
| AI-047 | KiroBench: private 300-task coding-agent benchmark | 11-25, blog | GA | Net-new | Y / – / – | n/a | None | Low: Opus 5.5 tops it; Ergo not reported | [109] |
| AI-037 | Project C2: LLMs plus Lean proofs to find concurrency bugs | 11-30, blog | Private preview | Net-new | G / N / N | Not published | CodeMender (Public preview) | Medium: extends the automated-reasoning brand to code | [110] |
| AI-049 | Transform for mainframe build agent, callable over MCP from rival agents | 11-29, pre:Invent | Public preview | Incremental | P / P / N | No charge in preview | Not verified | Medium: mainframe exits feed AWS migration | [111] |
| AI-050 | Cognition Devin inside AWS Transform, sold via Marketplace | 12-02, press release | GA | Incremental | Y / P / V | Not published; counts toward AWS commits | Not verified | Low: Mercedes-Benz claims 8 months of scope in 8 days | [92] |

### Knowledge work and contact center

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-055 | AWS Quick Docs: documents co-edited by people and agents | 11-29, What's New | Public preview | Net-new | P / P / N | Not published; 6 months free for attendees | Google Docs in Workspace (GA) | High: AWS's first office suite since WorkDocs | [71][76] |
| AI-056 | Quick Sheets and Quick Slides | 11-30, blog | Announced (dated) | Net-new | N / N / N | Not published | Sheets and Slides in Workspace (GA) | Medium: preview due January 2027 | [72] |
| AI-048 | Quick plus Kiro integration and pooled license | 11-30, What's New | Public preview | Incremental | P / P / N | Each $20 Kiro seat adds 500 pooled credits | Gemini Enterprise Standard or Plus with Antigravity, pooled credits (from $30 per seat) | Medium: one bundle for developers and knowledge workers | [73] |
| AI-057 | Quick Assist: proactive follow-ups across mail, meetings, docs | 11-30, What's New | Public preview | Incremental | P / N / N | Not published | Workspace Intelligence (announced Next '26; GA scope unverified) | Medium | [112] |
| AI-058 | Quick industry solutions with partner plugins (FactSet, Harvey, S&P) | 11-29, What's New | Public preview | Incremental | P / P / N | Not published | Gemini Enterprise third-party connectors (GA) | Medium | [113] |
| AI-059 | Quick voice mode; Quick on HP AI PCs in 2027 | 11-30, blog | Announced (dated) | Net-new | P / N / N | Not published | Not verified | Low | [72] |
| AI-060 | WorkSpaces agentic capabilities: a governed agent in each desktop | 11-29, What's New | Public preview | Net-new | P / P / N | No charge in preview; us-east-2 only | None verified | Low | [114] |
| AI-061 | Connect Customer agentic: predictive insights, Resolutions, Manager Assist, per-agent evaluations | 11-30, blog | Not verified | Incremental | ? / P / V | Connect AI voice $0.038 per minute (existing bundle) | Gemini Enterprise for CX, ex-CES (status not verified) | Medium: MUFG plans 2,500 seats | [96][97] |
| AI-062 | Connect Customer: AI case assistance, agent workspace, guides | 11-29, pre:Invent | Not verified | Incremental | ? / ? / N | Not verified | Agent Assist (status not verified) | Low | [15] |

### ML platform

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-063 | SageMaker AI asset catalog in Glue Data Catalog, with lineage | 11-29, What's New | GA | Incremental | Y / P / S | Not stated | Not verified | Low | [115] |
| AI-064 | HyperPod node moves and cluster-operation tracking | 11-16 and 11-20, release notes | GA | Incremental | Y / Y / S | No extra charge | Not verified | Low | [116] |
| INF-071 | HyperPod inference: NVIDIA Dynamo, Global Inference Gateway, health checks | 11-17, What's New | GA | Incremental | Y / N / S | Not published | Not verified | Medium: disaggregated GPU serving across Regions | [117] |

### Silicon

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-003 + INF-001 | Trainium3SR SRAM decode chip with Trainium3; Ergo Turbo at about 2,200 tok/s (claimed) | 12-01, CEO keynote | Private preview | Net-new | G / N / N | Not published | No shipped equivalent; TPU 8i announced, GA unverified | High: opens a tokens-per-second contest | [34][45] |
| INF-002 | Trainium4 targets raised to 10x MXFP4 vs Trainium3; UltraServers in H2 2027 | 12-01, CEO keynote; 12-03, Tech Innovations | Announced (dated) | Incremental | N / N / N | Not published | TPU 8t and 8i (announced 04-22 for 2026 GA; unverified) | High: anchors the 5 GW and 2 GW lab commitments | [34][38] |
| INF-003 | Trainium3 positioning: majority of Bedrock usage; over 2x tokens per dollar vs GB300 | 12-01, CEO keynote | GA | Incremental | Y / P / V | Trn3 UltraServer block $4.47 per chip-hour | Ironwood (GA 2026-03-31): $12 on demand, $5.40 3-yr | High: cost claim partly backed by AWS-assisted SemiAnalysis study | [33][35][36] |
| INF-006 | Nitro v7 (1.6 Tbps per card) with EFAv5 | 12-01, CEO keynote | GA | Net-new | Y / – / N | n/a (embedded in instances) | Virgo network (announced Next '26; not re-verified) | Medium: scale-out fabric for P7 and Trainium | [34] |
| INF-021 | Lab capacity restated: OpenAI 2 GW Trainium from 2027; Claude on over 1M Trainium2 | 12-01, CEO keynote | Announced (dated) | Rebrand/repackage | – / – / – | n/a | Anthropic: up to 1M TPUs, plus about 3.5 GW via Broadcom from 2027 | Medium: no new volume announced | [34] |

### Compute, capacity and data centers

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| INF-004 | P7-VeraRubin UltraServers (72 Rubin) and P7-Rubin (8 Rubin) GA | 12-01, CEO keynote | GA | Incremental | Y / P / N | Capacity Blocks only; no on-demand price | A5X Vera Rubin (limited availability, reservation only) | High: GA on day one with full specs | [46][47] |
| INF-005 | 2M more NVIDIA GPUs in 2027 and 2028 (first announced 08-26) | 12-01, CEO keynote | Announced (dated) | Rebrand/repackage | – / – / – | n/a | Up to 960,000 Rubin GPUs planned (GOOGLE-CLAIM) | Low: restatement | [118] |
| INF-007 | C9gn: Graviton5 with Nitro v7, up to 600 Gbps | 12-01, What's New | Public preview | Incremental | G / N / N | Not published | Axion N4A (GA); like-for-like not verified | Low | [119] |
| INF-008 | X9g and X9gd memory-optimized Graviton5 (up to 3 TiB) | 12-01, What's New | GA | Incremental | Y / P / S | Rates not captured | Axion VMs (GA); like-for-like not verified | Low | [120] |
| INF-009 | X9gdz high-frequency Graviton5 for chip design | 12-01, What's New | Public preview | Net-new | G / N / N | Not published | Not verified | Low | [121] |
| INF-010 | I9g and I9ge storage-optimized Graviton5 | 12-01, What's New | GA | Incremental | Y / P / S | Not published | Not verified | Low | [122] |
| INF-011 | T9g GA; Graviton5 instances added in Seoul, Sydney and others | 11-20 to 11-25, pre:Invent | GA | Incremental | Y / P / S | Not published | Axion VMs (GA) | Low | [123] |
| INF-012 | M9i (Intel) and C9a (AMD) previews | 11-29, pre:Invent | Public preview | Incremental | P / N / N | Not published | Not verified | Low | [124] |
| INF-013 | U8inh 48 TB high-memory instances for SAP HANA | 11-29, pre:Invent | GA | Incremental | Y / P / S | Not published | Not verified | Low | [125] |
| INF-014 | M6 and M5 Pro Mac instances | 12-01, What's New | Public preview | Incremental | P / N / N | Not published | None | Low | [126] |
| INF-015 | G7 metal size (8x RTX PRO 4500) | 11-23, pre:Invent | GA | Incremental | Y / P / S | On-demand, Spot, Savings Plans | G4 with RTX PRO 6000 (GA) | Low: simulation and sandboxes | [127] |
| INF-016 | Capacity Blocks search across instance types and Regions | 11-23, pre:Invent | GA | Incremental | Y / P / S | Not published | Dynamic Workload Scheduler Flex-start and Calendar (GA) | Medium: eases GPU procurement | [128] |
| INF-017 | Lambda GPU functions on Managed Instances (vLLM, SGLang images; scale to zero) | 11-18, pre:Invent | GA | Net-new | Y / N / S | Not published | Cloud Run GPUs (not re-verified) | Medium: serverless serving for open models | [129] |
| INF-018 | EC2 at the edge (gated) | 11-29, pre:Invent | Private preview | Net-new | G / N / N | Not published | Not verified | Low | [130] |
| INF-019 | Nitro Sandboxes: hardware-isolated VMs for LLM-generated code | 11-09 (pre-window), cited in CEO keynote | GA | Net-new | Y / N / S | Not published | Agent Platform sandboxes (GA) | Medium: isolation for agent-written code | [131] |
| INF-022 | Blackstone buys 75% of two AWS data-center JVs (about $5B), leased back | 11-16, SEC filing | Announced (dated) | Net-new | – / – / – | About $5B at a 7.0% cap rate | Crux AI, a Google and Blackstone TPU venture | Medium: capital recycling for the build-out | [132] |
| INF-023 | Faster data-center builds (lease-to-ready about 30 to 12 months; 750 MW a year reclaimed) | 12-03, Tech Innovations | Not verified | Net-new | – / – / – | n/a | Not assessed | Medium: capacity binds both clouds | [133] |
| INF-024 | US data-center and power sites (nuclear in PA and TX, $15B in Indiana) | 12-04, blog | Announced (undated) | Incremental | – / – / – | n/a | Not assessed | Low | [134] |

### Networking

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| INF-026 | Interconnect multicloud GA with Azure (Google Cloud and OCI already supported) | 11-17, pre:Invent | GA | Incremental | Y / N / S | Not captured | Cross-Cloud Interconnect (not verified) | Low: neutral; eases multicloud | [135] |
| INF-027 | Interconnect last mile GA with AT&T and Megaport | 11-30 and 12-04, What's New | GA | Incremental | Y / N / S | Not captured | Not assessed | Low | [136] |
| INF-028 | 99.999% SLA for cross-Region traffic via Multipath Resilience | 11-17, pre:Invent | GA | Net-new | Y / N / S | Not captured | Not assessed | Low | [137] |
| INF-029 | Network security bundle: automated internet firewall (preview), post-quantum TLS | 11-20, pre:Invent | GA | Incremental | Y / N / S | Not captured | Not assessed | Low | [138] |

### Storage

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| INF-030 | EBS Adaptive Volumes: pay for data stored, not size provisioned | 11-30, What's New | GA | Net-new | Y / Y / S | gp3 and io2 per-GB rates; up to 28% lower above 500 GB | Hyperdisk (not verified) | Low | [139] |
| INF-031 | EBS multi-AZ volumes | 11-30, What's New | GA | Net-new | Y / P / S | Not published | Regional PD and Hyperdisk Balanced HA (GA) | Low: closes a gap with Google | [140] |
| INF-032 | S3 Vectors hybrid search (vector plus BM25) | 11-16, pre:Invent | GA | Incremental | Y / Y / S | Existing S3 Vectors rates | Vector Search (GA); BigQuery hybrid vector search | Medium: low-cost retrieval store | [141] |
| INF-033 | S3 Tables PutRows streaming into Iceberg | 11-29, pre:Invent | GA | Net-new | Y / N / S | Not published | BigQuery Lakehouse Iceberg CDC ingestion (Preview) | Medium | [142] |
| INF-034 | S3 read rate doubled to 11,000 GET per second per prefix | 11-20, pre:Invent | GA | Incremental | Y / Y / S | No extra charge | Not assessed | Low: helps training data loads | [143] |
| INF-035 | S3 Files and EFS mountable by agents outside a VPC | 11-29, pre:Invent | GA | Incremental | Y / Y / S | No extra charge | Not assessed | Low | [144] |
| INF-036 | S3 Intelligent-Tiering as default; Metadata fee removed; GetPart | 11-29, pre:Invent | GA | Incremental | Y / Y / S | No extra charge | Not assessed | Low | [145] |
| INF-037 | FSx for NetApp ONTAP third generation (216 GB/s) | 11-20, pre:Invent | GA | Incremental | Y / P / S | Not published | Not assessed | Low | [146] |
| INF-038 | AWS Backup for on-premises workloads (with Cohesity) | 11-29, pre:Invent | GA | Incremental | Y / N / S | Not published | Not assessed | Low | [147] |

### Databases and vector stores

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| INF-039 | ElastiCache distributed KV cache for self-hosted LLM inference (RDMA over EFA) | 11-18, pre:Invent | GA | Net-new | Y / Y / S | Node rates for cache.i8ge.48xlarge | No managed equivalent verified | Medium: claims up to 40% lower self-hosted inference cost | [148] |
| INF-040 | OpenSearch trillion-scale vector search | 11-29, pre:Invent | GA | Incremental | Y / P / S | Not published | AlloyDB AI vector search (GA) | Medium | [149] |
| INF-041 | OpenSearch Memory GA: serverless agent memory | 11-18, pre:Invent | GA | Net-new | Y / P / S | On OpenSearch pricing page (not captured) | Memory Bank (GA) | Medium: overlaps AgentCore Memory | [150] |
| INF-042 | DynamoDB vector filters; caching via ElastiCache Serverless | 11-20, pre:Invent | GA | Incremental | Y / P / S | No extra charge for the caching link | Not assessed | Low | [151] |
| INF-043 | Neptune Graph Sessions: per-agent graphs that scale to zero | 11-27, pre:Invent | GA | Net-new | Y / N / S | Not published | BigQuery Graph (status not stated) | Low | [152] |
| INF-044 | Aurora DSQL intercontinental multi-Region clusters; 50% more write throughput | 11-19, pre:Invent | GA | Incremental | Y / P / S | No extra charge for throughput gain | Spanner (GA) | Medium: removes DSQL's visible gap with Spanner | [153] |
| INF-045 | Aurora PostgreSQL branching for developers and coding agents | 12-02, What's New | Public preview | Net-new | P / Y / N | No charge for branching; pay compute and changed data | Not verified | Medium: databases shaped for agents | [154] |
| INF-046 | Aurora MySQL cluster groups (managed sharding) | 12-02, What's New | Public preview | Net-new | P / N / N | Not published | Not verified | Low | [155] |
| INF-047 | Aurora data groups for multi-tenancy | 12-02, What's New | Public preview | Net-new | P / N / N | Not published | Not assessed | Low | [156] |
| INF-048 | Aurora PostgreSQL zero-ETL to S3 Tables (Iceberg) | 12-02, What's New | Public preview | Incremental | P / N / N | Not published | Not verified | Low | [157] |
| INF-049 | ExtendDB 1.0: DynamoDB API over PostgreSQL and others, runs anywhere | 11-18, pre:Invent | GA | Net-new | Y / Y / N | Free (Apache 2.0) | None | Low: blunts the DynamoDB lock-in objection | [158] |
| INF-050 | Relational updates: Aurora Serverless to 384 ACUs, MySQL 9.7, R9g | 11-18, pre:Invent | GA | Incremental | Y / N / S | Not published | Not assessed | Low | [159] |

### Data and analytics

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-038 + INF-053 | AWS Context: free context graph so agents query the right business data | 12-01, CEO keynote | GA | Net-new | Y / Y / N | Free graph creation for AWS sources; 3 Regions | Knowledge Catalog (live); BigQuery cross-cloud connections (GA 11-25) | High: a free data-gravity layer for agents | [66][67] |
| INF-051 | Athena powered by DuckDB; DuckDB as the common engine across analytics through 2027 | 12-01, CEO keynote | Public preview | Net-new | P / N / N | Not published | BigQuery (GA) | High: aimed at BigQuery's simplicity | [69] |
| INF-052 | Redshift Serverless express configuration; Redshift extension for DuckDB | 12-01, CEO keynote | GA | Net-new | Y / Y / S | Redshift Serverless rates; nothing when idle | BigQuery (GA) | Medium | [70] |
| INF-054 | Glue Data Catalog semantic search; Snowflake and Databricks federation; OpenLineage | 11-29, pre:Invent | GA | Incremental | Y / N / S | Not published | Knowledge Catalog (live); federation not verified | Medium | [160] |
| INF-055 | Glue 6.1 with Graviton workers by default | 11-29, pre:Invent | GA | Incremental | Y / Y / S | Graviton workers 10% cheaper than x86 | Not verified | Low | [161] |
| INF-056 | Spark and streaming bundle: EMR Serverless Flex, Kinesis queues, Redshift Iceberg transactions | 11-16 to 11-17, pre:Invent | GA | Incremental | Y / P / S | EMR Serverless Flex up to 60% cheaper | Lightning Engine for Spark (not verified) | Low | [162] |

### Security and compliance

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-035 | Continuum for agents: finds agents, including shadow agents, across AWS, Azure and Google Cloud | 12-01, CEO keynote | Private preview | Net-new | G / N / N | Not published | Wiz (GA, part of Google Cloud); Agent Gateway cross-cloud (Limited preview) | High: AWS inventories agents inside Google estates | [62][64] |
| AI-036 | Continuum for software supply chain: blocks malicious packages and MCP servers | 12-01, CEO keynote | Public preview | Incremental | P / N / N | Not published | Not verified | Low | [64] |
| AI-054 | Security Agent folded into Continuum (penetration testing, threat modeling GA) | 12-01, CEO keynote | GA | Rebrand/repackage | Y / P / V | Security Agent list price was $50 per agent-hour | SecOps agents (Preview at last evidence); Wiz (GA) | Medium: brand churn within a year | [64][163][164] |
| INF-060 | Continuum for threats: autonomous investigation, credential quarantine (other parts in AI-035, 036, 054) | 12-01, CEO keynote | Private preview | Net-new | G / N / N | Not published | SecOps Threat Hunting agent (Preview at last evidence) | Medium | [165][166] |
| INF-057 | Trusted identity propagation via IAM federation and Roles Anywhere | 11-25, pre:Invent | GA | Incremental | Y / N / S | Not published | Not assessed | Low | [167] |
| INF-062 | AWS Assurance: continuous compliance evidence, agents in scope | 12-01, CEO keynote | GA | Net-new | Y / N / N | Not published | Not verified | Medium: evidence for regulated agent rollouts | [168] |
| INF-063 | Security Hub extends posture and exposure management to Google Cloud | 11-17, pre:Invent | GA | Incremental | Y / P / S | 30-day free trial for GCP coverage | Security Command Center and Wiz (GA) | High: AWS console as the security view of GCP estates | [60] |
| INF-064 | WAF discovery and protection for LLM, MCP and A2A endpoints | 11-23, pre:Invent | GA | Net-new | Y / P / S | WAF fees plus Guardrails checks | Model Armor (GA) on Apigee and Agent Gateway | Medium | [169] |
| INF-065 | Security and PKI updates; free exportable public certificates | 11-16 to 11-29, pre:Invent | GA | Incremental | Y / P / S | ACM public certificates free | Not assessed | Low | [170] |

### Operations and observability

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-051 + INF-066 | AWS Ops Agent (formerly DevOps Agent) GA; constellations; directed mitigation | 12-02, Data & AI keynote | GA | Rebrand/repackage | Y / P / V | DevOps Agent list $30 per agent-hour; Ops Agent rates not published | Not verified | Medium: Nubank cites full DR test in under 40 minutes | [171][172] |
| AI-052 | Ops Agent code change risk analysis | 12-02, What's New | GA | Incremental | Y / P / N | Free until 2027-02-02 | Not verified | Low | [173] |
| AI-053 | Ops Agent for FinOps (formerly FinOps Agent) and for networking | 12-02, What's New | Public preview | Rebrand/repackage | P / N / N | Not published | Not verified | Low | [174] |
| AI-033 + INF-067 | CloudWatch Omni for agents: experiments as CI gate, cost, SLOs; OpenTelemetry profiles | 12-01, CEO keynote | GA | Incremental | Y / P / S | Not stated; profiles free in preview | Agent Observability (GA) | Medium | [175] |
| AI-034 | CloudWatch Observations: proactive incident detection | 11-29, What's New | Public preview | Incremental | P / ? / N | Not verified | Not verified | Low | [176] |
| INF-068 | Systems Manager runbooks act on Azure and Google Cloud | 11-23, pre:Invent | GA | Incremental | Y / N / S | Not published | Not assessed | Medium: AWS operations console reaches into GCP | [61] |
| INF-070 | Multicloud Placement Advisor (open source) | 11-29, pre:Invent | GA | Net-new | Y / Y / – | Free (Apache 2.0) | None | Low | [177] |

### Serverless and developer tools

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| INF-072 | Serverless and container updates: Lambda MicroVM orchestration, EKS pod rightsizing | 11-17 to 11-25, pre:Invent | GA | Incremental | Y / N / S | Not published | Not verified | Low | [178] |
| INF-073 | AWS Amplify reintroduced; AWS Emulator; CDK Blocks | 11-30, What's New | GA | Rebrand/repackage | Y / P / S | Free basic plan; flat-rate tiers | Firebase (not verified) | Low | [179] |

### Sovereign, hybrid and regions

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| INF-074 | European Sovereign Cloud adds CloudFront, Outposts, Prometheus, Transcribe (no Bedrock) | 11-19 to 11-23, pre:Invent | GA | Incremental | Y / N / S | Not published | Google Cloud Dedicated (e.g. S3NS) and Data Boundary (GA) | Medium: still no sovereign AI service | [180] |
| INF-075 | Local Zone in Bogota; Outposts racks in Osaka | 11-20, pre:Invent | GA | Incremental | Y / N / S | Not published | Google Distributed Cloud (GA) | Low | [181] |
| INF-076 | No new Region launched or announced (39 Regions; Saudi Arabia and Chile pending) | Window to 12-05 | n/a | n/a | – / – / – | n/a | Google Bangkok region launched 2026-01-21 | Low: a recorded absence | [182] |
| JAPAC-004 | Thailand wins: CLICX virtual bank and LINE MAN Wongnai on the AWS Thailand Region | 12-04, press release | GA | Incremental | Y / – / V | n/a | Google Bangkok region (GA 2026-01-21) | Medium: the Thai region race is live | [183] |

### Partners, marketplace and customers

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-007 | OpenAI-funded AWS credits for cyber models (up to $25M) | 12-01, CEO keynote | Announced (undated) | Net-new | N / P / – | $50K per eligible customer | No like-for-like; startup credits up to $350K (GA) | Low: small sums; signals OpenAI co-selling through AWS | [6] |
| AI-008 | Joint AWS and OpenAI forward-deployed engineering | 12-01, CEO keynote | Announced (undated) | Net-new | N / N / – | Not published | Not verified | Medium: puts OpenAI engineers in AWS deals | [6] |
| AI-040 + INF-077 | Forward Deployed Engineering Competency: 22 partners, 45 to 90 days to production | 11-29, Partner keynote | GA | Net-new | Y / – / – | n/a (partner program) | Partner specializations (not verified) | Medium: services capacity for agent projects | [90] |
| AI-039 + INF-078 | Marketplace for agents: agent mode, Data as a Service, Express Checkout; about 6,000 agents and tools | 11-19 to 11-30, Partner keynote | GA | Net-new | Y / P / V | Listing fee 3% (public SaaS); 1.5 to 3% (private offers) | Gemini Enterprise Agent Marketplace (GA); Marketplace semantic search (Preview) | High: purchases burn down AWS commitments | [88][89][91] |
| INF-079 + JAPAC-003 | IBM and AWS APAC Center of Excellence (Singapore, five years) | 12-03, press release | GA | Net-new | – / – / – | n/a | Tech Mahindra and Google Cloud expansion, same day | Low | [184] |
| JAPAC-002 | MUFG names AWS one of its primary AI providers (Bedrock, Claude Code, Connect) | 12-01, press release | GA | Incremental | Y / – / V | n/a | n/a: MUFG says 'one of' its providers | High in Japanese financial services | [98] |

### Physical AI, sustainability and other

| ID | Announcement | Date / venue | Status | Novelty | Readiness T / C / P | Price | Google equivalent (status) | Relevance | Src |
|---|---|---|---|---|---|---|---|---|---|
| AI-065 + INF-025 | Amazon Discovery Labs: $100M materials research with Lila Sciences | 12-01, blog | Announced (dated) | Net-new | N / N / N | Not published | AlphaFold 3 access (GA); AlphaEvolve | Low: customer access H2 2027 | [185] |
| INF-080 | Sustainability: 65% cut in electricity carbon intensity by 2030 vs 2019 | 12-03, Tech Innovations | Announced (dated) | Net-new | – / – / – | n/a | Not assessed | Low: intensity target, not absolute | [186] |
| INF-081 | Braket device status; IoT Core quota visibility (no quantum hardware news) | 11-18, pre:Invent | GA | Incremental | Y / N / S | Not published | Not assessed | Low | [187] |


## Rebrands, restatements and absences

### Rebrands and repackaging

- **Ops Agent.** AWS DevOps Agent, launched as one of the "frontier agents" at re:Invent 2025, became AWS Ops Agent. The FinOps Agent became Ops Agent for FinOps (FACT) [171][174].
- **Continuum.** The Security Agent's penetration testing and threat modeling now sit inside Continuum (FACT) [64].
- **Frontier agents.** The three "frontier agents" from re:Invent 2025 (Kiro autonomous agent, Security Agent and DevOps Agent) have each been renamed or absorbed. The ledger rates the frontier-agent program PARTIAL [188].
- **Amplify.** AWS Amplify was "reintroduced" with an emulator and CDK Blocks (FACT) [179].
- **Smart routing.** Smart routing evolves 2024's Intelligent Prompt Routing, which is still listed as a separate Bedrock feature (FACT) [52].
- **AI Factories.** AI Factories launched at re:Invent 2025. What is new is the models offered on them.
- **Renames before re:Invent that shape this year's products.**
  - Bedrock Agents became "Agents Classic", in maintenance (FACT) [189].
  - Q Developer users are moving to Kiro, with IDE plugin end of support in 2027 (FACT) [190].
  - Q Business points customers to Quick (FACT) [191].

### Restatements presented as news

- **2M GPUs.** "2M more NVIDIA GPUs in 2027 and 2028" was first announced with NVIDIA on 2026-08-26 (FACT) [118].
- **Lab capacity.** OpenAI's 2 GW of Trainium dates from February 2026 [192], and Anthropic's up to 5 GW from April 2026 [193]. Claude on more than 1M Trainium2 chips is an earlier figure. No new volume was announced (FACT) [40].
- **Trainium cadence.**
  - Trainium3 launched in December 2025.
  - Trainium4 was first announced in December 2025. This year AWS raised its targets (AWS-CLAIM) [38].
  - "An AI chip every 14 seconds" and the custom-silicon business figures repeat earnings-call material (AWS-CLAIM) [40].
- **Pre-keynote launches.** Nitro Sandboxes launched on 11-09, before the window (FACT) [131]. Strands Box was released in November [103]. Both were presented in keynotes.
- **Interconnect.** Interconnect multicloud already supported Google Cloud. The news is Azure GA (FACT) [135].
- **Bedrock customers.** "More than 300,000 Bedrock customers" is an October figure, repeated on stage. The ledger rates Bedrock adoption claims UNVERIFIABLE because "customer" is not defined (AWS-CLAIM) [52].

### Notable absences

- **No Nova news.** The newest Amazon model in the Bedrock catalog before Ergo was Nova 2.5 Sonic, launched on 10-05 (FACT) [194]. Nova 2 Pro is still listed as preview-only (OTHER-CLAIM) [195].
- **No new Region.** AWS has 39 Regions, with Saudi Arabia and Chile pending (FACT) [182].
- **No Werner Vogels keynote.**
- **No AI revenue figure.** AWS gave no AI run-rate at re:Invent. The last figure, more than $25B, came with Q2 2026 earnings (AWS-CLAIM) [2].
- **No new compute-volume deal** with a lab.
- **No Bedrock in the European Sovereign Cloud.** This year's sovereign additions are CloudFront, Outposts, Prometheus and Transcribe [180].
- **No SageMaker headline and no Amazon Q news.**
- **No MLPerf submission** for Trainium. Ironwood has an MLPerf Training v6.1 result, at about the same accelerator-hours as NVIDIA's GB300; it has no MLPerf Inference result, and TPU 8 has none (FACT) [197].
- **Missing silicon details.** No absolute Trainium4 specifications, no Trainium3SR specification or price, and no P7 on-demand price.
- **No EU or in-country Bedrock route for Ergo** (FACT) [22].
- **A2A support** beyond the AgentCore Runtime is still "coming soon" (FACT) [196].
- **No quantum hardware news.** The only Braket item was a device-status feature [187].
- **No named production customer** for Greenlight, IAM for agents, Continuum for agents or Bedrock Gateway.

## Open questions

1. **Claude Managed Agents pricing.**
   - What will AWS charge at GA? The preview has no extra charge, and Anthropic's $0.08 per session-hour applies only on its own platform.
   - Does the Bedrock version keep parity with Anthropic's own platform, for example built-in web search?
2. **AI Factories.**
   - Is Claude on premises orderable now?
   - What are the price, lead time, minimum size and country list?
   - Is the OpenAI on-premises offer real or an intention?
3. **OpenAI on Bedrock.**
   - What are the eligibility criteria for the Daybreak models, and when do they reach GA?
   - Are base GPT-6 Sol and Luna ungated, as the price list suggests?
   - What is the status of Bedrock Managed Agents for OpenAI beyond preview?
4. **Bedrock Gateway and smart routing.** What are the price, Regions and GA date? When will models in other clouds be supported, as AWS has described?
5. **Greenlight.** What are the price, Regions and gating? How hard is rule authoring, and which policies can it actually prove?
6. **Ergo.**
   - What does the final license text say about the revenue threshold?
   - Will AWS lengthen the 45-day end-of-life notice?
   - Will there be an EU or Asia-Pacific route, and a release cadence?
   - What do Ergo Turbo's price and speed look like when measured independently?
7. **Silicon.**
   - What are Trainium3SR's specifications, Regions and price?
   - What are Trainium4's absolute specifications, and when has it taped out?
   - How much Trainium4 capacity is open to customers other than the anchor labs?
8. **Quick.** What are the pricing and lifecycle commitments for Quick Docs, Sheets and Slides?
9. **Kiro Crew.** What are the formal status and the crew-level price?
10. **Ops Agent.** What are the GA date and price after the rename?
11. **Event coverage.** What was in the Technical Innovations and Partner keynotes? What did the What's New posts dated 12-03 contain?
12. **Google side.**
    - Are TPU 8t and 8i GA?
    - Is A5X GA, and is it self-serve?
    - Are spend caps GA, and what is their enforcement latency?
    - What stage is the Agent Identity API at?
    - What is the status of Gemini Enterprise for CX?
    - What are current Workspace seat prices?
    - [INPUT: product management confirmation of each.]

## Sources

1. AWS re:Invent 2026: All the news, updates, and announcements (live blog) — ITPro, 2026-12-02. https://www.itpro.com/it-infrastructure/live/aws-re-invent-2026-all-the-news-updates-and-announcements-from-the-day-one-keynote
2. Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/
3. Andy Jassy on AWS revenue growth, Q2 2026 — About Amazon, 2026-07-30. https://www.aboutamazon.com/md/news/company-news/amazon-ceo-andy-jassy-aws-revenue-growth-q2-2026-earnings
4. OpenAI GPT-6.2 Astra and GPT-6.2 Sol are now generally available on Amazon Bedrock — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/openai-gpt-6-2-astra-sol-amazon-bedrock/
5. Document history for the Amazon Bedrock User Guide — AWS, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html
6. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
7. OpenAI and AWS expand partnership at re:Invent — OpenAI, 2026-12-01. https://openai.com/index/openai-aws-reinvent-2026/
8. AWS Price List API, AmazonBedrockFoundationModels — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/region_index.json
9. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
10. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
11. Claude Managed Agents for Amazon Bedrock now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
12. Pricing — Claude API Docs — Anthropic, 2026-12-05 (accessed). https://platform.claude.com/docs/en/about-claude/pricing
13. Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
14. AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
15. 2026 AWS re:Invent News Briefing: AI innovations, AWS news and launches — About Amazon, 2026-12-03. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
16. AWS AI Factories now bring Anthropic and OpenAI models on-premises — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/
17. AWS re:Invent 2026 day 3: Claude goes on-premises, Aurora learns to branch, and Swami Sivasubramanian says agents are built on data — iTWire, 2026-12-03. https://itwire.com/business-it-news/data/aws-re-invent-2026-day-3-claude-goes-on-premises-aurora-learns-to-branch-and-swami-sivasubramanian-says-agents-are-built-on-data
18. AWS re:Invent 2026 wrap: AI agents get a home, a budget, a rulebook and a security guard — iTWire, 2026-12-04. https://itwire.com/business-it-news/data/aws-re-invent-2026-wrap-ai-agents-get-a-home-a-budget-a-rulebook-and-a-security-guard
19. Google Distributed Cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/distributed-cloud
20. Claude available on-premises, not just cloud — DigitalToday, 2026-12-02. https://www.digitaltoday.co.kr/en/view/133441/claude-available-on-premises-not-just-cloud-aws-anthropic-alliance
21. AWS will let you run Claude on-prem so you don't have to trust Anthropic with your data — The Register, 2026-12-02. https://www.theregister.com/ai-and-ml/2026/12/02/aws-will-let-you-run-claude-on-prem-so-you-dont-have-to-trust-anthropic-with-your-data/5314063
22. Amazon Ergo-1.0 model card — AWS Bedrock User Guide, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
23. Amazon-FMR/Ergo — Hugging Face, 2026-12-01. https://huggingface.co/Amazon-FMR/Ergo
24. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
25. Amazon Ergo Becomes Top US Open Model On Artificial Analysis Intelligence Index — OfficeChai, 2026-12-02. https://officechai.com/ai/amazon-ergo-becomes-top-us-open-model-on-artificial-analysis-intelligence-index/
26. Introducing Amazon Ergo — About Amazon, 2026-12-01. https://www.aboutamazon.com/amazon-ergo
27. Amazon Ergo 1.0 Review: Benchmarks, Pricing and Our Tests vs Claude Opus 5.5 — AI/ML API (reseller), 2026-12-01 (updated 2026-12-03). https://aimlapi.com/blog/amazon-ergo-review
28. Amazon Ergo: A fast, cost-effective open-weights model (discussion thread) — Hacker News, 2026-12-01. https://news.ycombinator.com/item?id=50718402
29. Amazon Ergo model page — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
30. Agent Platform pricing: Gemini and Google models — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
31. Google models (Agent Platform) — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models
32. Amazon is back in the LLM race with open-weights Ergo — The Register, 2026-12-02. https://www.theregister.com/ai-and-ml/2026/12/02/amazon-is-back-in-the-llm-race-with-open-weights-ergo/5313855
33. AWS Trainium product page — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ai/machine-learning/trainium/
34. Amazon unveils Trainium3SR, a faster AI inference chip, plus new Trainium, Graviton, and Nitro advancements — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
35. Amazon EC2 Capacity Blocks for ML pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/capacityblocks/pricing/
36. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
37. MLCommons result repositories on GitHub (training and inference results) — MLCommons, 2026-12-05 (accessed). https://github.com/mlcommons/training_results_v5.0
38. AWS Trainium4 re:Invent update: what the figures mean — Neoteo, 2026-12-05 (accessed). https://www.neoteo.com/en/awss-trainium4-figures-vary-by-precision-format
39. The Everything Store Now Sells Annapurna Silicon — SemiAnalysis, 2026-12-04. https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna
40. Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman — The Singju Post, 2026-12-01. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/
41. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
42. Announcing Ironwood TPUs General Availability and new Axion VMs — Google Cloud blog, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
43. Cloud TPU release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
44. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
45. Analysis: Amazon Trainium3SR Brings Fast Decode In-House, Months After Cerebras Deal — i10x, 2026-12-02. https://i10x.ai/news/analysis-amazon-trainium3sr-sram-decode-chip-cerebras
46. Amazon EC2 P7-VeraRubin UltraServers and P7-Rubin instances are now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-p7-verarubin-rubin-available/
47. Amazon EC2 P7 instances — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/instance-types/p7/
48. Google Cloud and NVIDIA Announce General Availability of NVIDIA Vera Rubin Infrastructure — NVIDIA, 2026-10-21. https://blogs.nvidia.com/blog/google-cloud-vera-rubin-infrastructure/
49. GPU machine types — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/compute/docs/gpus
50. AI cost governance in AWS Billing and Cost Management — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/
51. Amazon Bedrock Gateway and smart routing are now available in gated preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
52. New cost controls and smart routing in Amazon Bedrock — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs
53. Welcome to Gemini at Work 2026: Introducing the Gemini agent — Google Cloud blog, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
54. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
55. AWS IAM agent and workload identity (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/
56. AWS announces the public preview of AWS IAM Credential Broker — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-iam-credential-broker-preview/
57. AWS Greenlight lets organizations trust AI agents with their most complex work — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents
58. AWS re:Invent takeaways: provable security could unlock agents — SiliconANGLE, 2026-12-04. https://siliconangle.com/2026/12/04/aws-re-invent-takeaways-provable-security-could-unlock-agents-awsreinvent/
59. AWS presents a new way to rein in rogue agents — The Register, 2026-12-01. https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531
60. AWS Security Hub extends unified security management to Google Cloud Platform — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/security-hub-gcp/
61. AWS Systems Manager Automation now automates operational tasks in Azure and Google Cloud — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/systems-manager-multicloud-automation/
62. AWS Continuum for agents (gated preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-continuum-for-agents-gated-preview/
63. 7 highlights and announcements from Google Cloud Next '26 — Google, 2026-04-24. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-next-26-recap/
64. AWS Continuum now provides end-to-end security for AI agents and software at machine speed — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents
65. AWS re:Invent 2026: Key announcements from Matt Garman's keynote — tbreak, 2026-12-01 (updated 2026-12-03). https://tbreak.com/aws-reinvent-2026-keynote-announcements-matt-garman/
66. AWS Context is now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/
67. AWS Context now generally available with free graph creation — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation
68. BigQuery release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
69. Amazon Athena powered by DuckDB, now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb
70. Amazon Redshift Serverless now lets you run SQL within seconds with no setup — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/redshift-serverless-express-configuration/
71. Quick Docs (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-docs-preview/
72. AWS Quick's new AI-native productivity tools transform how work gets done — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work
73. AWS Quick and Kiro integration and a shared license — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-kiro-integration-shared-license/
74. Google Workspace pricing (prices not machine-readable) — Google Workspace, 2026-12-05 (accessed). https://workspace.google.com/pricing
75. Gemini Enterprise editions — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/enterprise/docs/editions
76. Amazon wants you to forget it killed its last office suite so you'll try its new office suite — The Register, 2026-11-30. https://www.theregister.com/saas/2026/11/30/amazon-wants-you-to-forget-it-killed-its-last-office-suite-so-youll-try-its-new-office-suite/5313451
77. Shared Kiro Crew: one AI agent workspace for your whole team — Kiro blog (AWS), 2026-11-30. https://kiro.dev/blog/crew-for-teams/
78. Shared Kiro Crew — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/kiro-crew-shared-ai-agent-enterprise
79. Visual Studio Marketplace item pages (Amazon Q, Kiro for VS Code and others) — Microsoft, 2026-12-05 (accessed). https://marketplace.visualstudio.com/items?itemName=AmazonWebServices.amazon-q-vscode
80. Google Antigravity — Pricing — Google, 2026-12-05 (accessed). https://antigravity.google/pricing
81. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
82. AI tooling for software engineers in 2026 — The Pragmatic Engineer, 2026. https://newsletter.pragmaticengineer.com/p/ai-tooling-2026
83. JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
84. pypistats: strands-agents — pypistats.org, 2026-12-05 (accessed). https://pypistats.org/api/packages/strands-agents/recent
85. Amazon Bedrock AgentCore payments supports agentic e-commerce — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/
86. Release notes for Amazon Bedrock AgentCore — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html
87. Agent Payments Protocol — AP2, 2026-12-05 (accessed). https://ap2-protocol.org/
88. AWS Marketplace agent mode now helps you assess, buy, and deploy solutions — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace/aws-marketplace-agent-mode-expansion
89. AWS Marketplace helps humans and agents buy, deploy, and transact (body not retrievable) — AWS Marketplace blog, 2026-11-30. https://aws.amazon.com/blogs/awsmarketplace/aws-marketplace-helps-humans-and-agents-buy-deploy-and-transact/
90. AWS Forward Deployed Engineering Competency for Services Partners — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/fde-competency-services-partners/
91. Understanding listing fees for AWS Marketplace sellers — AWS Docs, 2026-12-05 (accessed). https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html
92. Cognition launches Devin in AWS Transform to help enterprises modernize more software at scale — Amazon press release, 2026-12-02. https://press.aboutamazon.com/aws/2026/12/cognition-launches-devin-in-aws-transform-to-help-enterprises-modernize-more-software-at-scale
93. Gemini Enterprise release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
94. Amazon Connect Customer chat with your data (manager assist) GA — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-connect-customer-chat-with-data-ga/
95. Amazon Connect Customer attributes evaluation scores to self-service AI agents — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-connect-customer-attributes-evaluation-scores-self-service-ai-agents/
96. Amazon Connect Customer new agentic AI capabilities — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/amazon-connect-new-agentic-ai-capabilities
97. Amazon Connect pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/connect/pricing/
98. MUFG works with AWS to drive transformation toward an AI-native financial group — Amazon press release, 2026-12-01. https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption
99. Amazon Ergo is now available in Kiro — Kiro (AWS), 2026-12-01. https://kiro.dev/blog/ergo/
100. New ways to build with Claude on AWS — Anthropic, 2026-12-02. https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws
101. Amazon EKS supports IAM for agents (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/eks-supports-iam-for-agents-preview/
102. AWS Greenlight (Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview
103. Strands Box — Strands Agents (AWS), 2026-11-05. https://strandsagents.com/box/
104. Simplified external tool integration for AgentCore harness (public preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-connections-preview/
105. Amazon Bedrock AgentCore adds cost visibility — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/
106. Kiro changelog — Kiro, 2026-12-04. https://kiro.dev/changelog/
107. Introducing Kiro for VS Code — Kiro (AWS), 2026-11-20. https://kiro.dev/blog/kiro-for-vs-code/
108. Kiro blog index — Kiro (AWS), 2026-12-05. https://kiro.dev/blog/
109. Benchmarking coding agents on the work developers bring to Kiro (KiroBench) — Kiro (AWS), 2026-11-25. https://kiro.dev/blog/kirobench/
110. Project C2: new AWS technique spots the rare bugs the most advanced models miss — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss
111. AWS Transform for mainframe modernization build agent (preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-transform-mainframe-build-agent/
112. AWS Quick proactive capabilities (preview) — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-proactive-capabilities/
113. AWS Quick for industry verticals (preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-for-industry-verticals-preview/
114. Amazon WorkSpaces agentic capabilities (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-workspaces-agentic-preview/
115. Amazon SageMaker AI asset cataloging in AWS Glue Data Catalog — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/sagemaker-ai-asset-cataloging/
116. Amazon SageMaker HyperPod release notes — AWS documentation, 2026-11-20. https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-release-notes.html
117. Amazon SageMaker HyperPod Inference now supports NVIDIA Dynamo — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/sagemaker-hyperpod-nvidia-dynamo/
118. AWS and NVIDIA to deploy 2 million more GPUs in 2027-2028, bringing Vera CPUs and custom NVHBM to Trainium — StorageReview, 2026-08-27. https://www.storagereview.com/news/aws-and-nvidia-to-deploy-2-million-more-gpus-in-2027-2028-bringing-vera-cpus-and-custom-nvhbm-to-trainium
119. Amazon EC2 C9gn instances powered by AWS Graviton5 now in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ec2-c9gn-instances-preview/
120. Introducing memory-optimized Amazon EC2 X9g and X9gd instances — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/memory-optimized-ec2-x9g-x9gd-instances/
121. Introducing High-Frequency Graviton5-based Amazon EC2 X9gdz instances — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/high-frequency-graviton5-ec2-x9gdz/
122. Introducing storage-optimized Amazon EC2 I9g and I9ge instances — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-i9g-and-i9ge-instances/
123. Introducing Amazon EC2 T9g instances based on Graviton5 — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/ec2-t9g-instances-ga/
124. Announcing Amazon EC2 M9i instances (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/ec2-m9i-instances-preview/
125. Announcing Amazon EC2 High Memory U8inh instances — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ec2-high-memory-u8inh-instances/
126. Amazon EC2 M6 and Amazon EC2 M5 Pro Mac instances now in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ec2-m6-m5-pro-mac-preview/
127. Announcing metal size for Amazon EC2 G7 instances — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-g7-metal-size/
128. Amazon EC2 Capacity Blocks for ML now supports search across multiple instance types and AWS Regions — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/ec2-capacity-blocks-ml-flex-search/
129. AWS Lambda adds support for GPU instances on Lambda Managed Instances — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-lambda-gpu-managed-instances/
130. AWS announces gated preview of Amazon EC2 at the edge — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/announces-amazon-ec2-at-the-edge-preview/
131. Introducing AWS Nitro Sandboxes on Amazon EKS, ECS and EC2 — AWS What's New, 2026-11-09. https://aws.amazon.com/about-aws/whats-new/2026/11/nitro-sandboxes-eks-ecs-ec2/
132. Blackstone Digital Infrastructure Trust 8-K Exhibit 99.1 (AWS JV) — SEC filing, 2026-11-16. https://www.sec.gov/Archives/edgar/data/0002100161/000119312526461954/d115778dex991.htm
133. Amazon.com Speeds Data Center Builds, Boosts Trainium4 AI Chip Target at AWS re:Invent — MarketBeat via TradingView, 2026-12-03. https://www.tradingview.com/news/marketbeat:3fac0dc2d094b:0-amazon-com-speeds-data-center-builds-boosts-trainium4-ai-chip-target-at-aws-re-invent/
134. Amazon data center communities: what's happening near data centers across the US in 2026 — About Amazon, 2026-12-04. https://www.aboutamazon.com/news/aws/amazon-data-centers-locations-news
135. AWS announces general availability of AWS Interconnect - multicloud connectivity with Microsoft Azure — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-announces-AWS-interconnect-multicloud-azure-ga/
136. AWS Interconnect - last mile is now generally available with AT&T — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/interconnect-last-mile-ga-att/
137. Amazon VPC, AWS Transit Gateway, and AWS Cloud WAN now offer a 99.999% availability SLA for cross-Region traffic — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/vpc-tgw-cloudwan-99999-sla/
138. AWS Network Firewall introduces automated Internet firewall (Preview) — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/network-firewall-automated-internet/
139. Amazon EBS announces Adaptive Volumes that charge for the storage you use, not the volume size you provision — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/ebs-adaptive-volumes
140. Amazon EBS now supports multi-Availability Zone volumes — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/ebs-multi-az-volumes
141. Amazon S3 Vectors now supports hybrid search — AWS What's New, 2026-11-16. https://aws.amazon.com/about-aws/whats-new/2026/11/s3-vectors-hybrid-search/
142. Amazon S3 Tables now support writing rows directly into Apache Iceberg tables at up to 80% lower cost — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-direct-streaming-ingestion/
143. Amazon S3 increases the read request rate for general purpose buckets by up to 2x — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-increases-read-request-rate/
144. Amazon S3 Files now supports mounting from agents outside your VPC — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-files-mount-agents-outside-vpc/
145. Amazon S3 now supports setting S3 Intelligent-Tiering as the default storage class — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-intelligent-tiering-default-storage-class/
146. Amazon FSx for NetApp ONTAP launches a new generation of file systems — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-fsx-for-netapp-ontap-third-generation/
147. AWS Backup now protects on-premises and self-managed workloads — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-backup-on-premises-self-managed-workloads/
148. Amazon ElastiCache now supports distributed KV caching for self-hosted LLM inference — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/announcing-distributed-kv-caching-for-self-hosted-llms-with-amazon-elasticache/
149. Amazon OpenSearch Service now supports trillion-scale vector search — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/opensearch-trillion-scale-vectors/
150. Amazon OpenSearch Memory is now generally available — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-opensearch-memory-generally-available/
151. Amazon DynamoDB vector search now supports new inline filter operators — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/dynamodb-vector-filters/
152. Amazon Neptune introduces Neptune Graph Sessions — AWS What's New, 2026-11-27. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-neptune-graph-sessions-generally-available
153. Amazon Aurora DSQL now supports multi-Region peering across continents — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aurora-dsql-intercontinental-multi-region-clusters/
154. Announcing database branching for Amazon Aurora PostgreSQL (Preview) — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-branching-preview/
155. Announcing database cluster groups for Amazon Aurora MySQL (Preview) — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/announcing-database-cluster-groups-amazon-aurora-mysql-preview/
156. Announcing data groups to simplify multi-tenancy in Amazon Aurora (Preview) — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-aurora-data-groups/
157. Aurora PostgreSQL now supports integration with Amazon S3 Tables (Preview) — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-s3-tables-preview/
158. AWS announces ExtendDB 1.0 — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-extenddb-1-0/
159. Amazon Aurora serverless for MySQL now supports up to 384 ACUs — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/aurora-serverless-mysql-supports-384-acu/
160. AWS Glue Data Catalog now supports automatic metadata ingestion, annotation, and semantic search — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-semantic-search/
161. AWS Glue 6.1 delivers up to 40% lower costs — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-61-lower-costs-lineage-iceberg/
162. Amazon EMR 8.2 is now available — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-emr-8.2/
163. AWS Continuum for penetration testing: continuous penetration testing and threat modeling now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/continuum-continuous-pentest-ga/
164. Price List API, offer SecAgent — AWS, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/SecAgent/current/region_index.json
165. Introducing AWS Continuum for threats (Gated Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-continuum-for-threats-gated-preview/
166. AWS is making a higher standard of security possible — AWS blog, 2026-12-01. https://aws.amazon.com/blogs/aws/aws-is-making-a-higher-standard-of-security-possible/
167. AWS IAM extends trusted identity propagation to IAM federation and IAM Roles Anywhere — AWS What's New, 2026-11-25. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-iam/
168. Announcing AWS Assurance — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-assurance-ga/
169. AWS WAF announces automated discovery and protection for LLM, MCP, and A2A endpoints — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/waf-ai-endpoint-discovery-protection/
170. AWS Security Hub now detects when vulnerable software is running on Amazon EC2 instances — AWS What's New, 2026-11-16. https://aws.amazon.com/about-aws/whats-new/2026/11/security-hub-detects-vulnerable-software/
171. AWS Ops Agent (formerly AWS DevOps Agent) supports constellations — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-constellations/
172. Price List API, offer DevOpsAgent — AWS, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/DevOpsAgent/current/region_index.json
173. AWS Ops Agent code change risk analysis is now generally available — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/ops-agent-code-change-analysis/
174. AWS Ops Agent for FinOps (preview), formerly AWS FinOps Agent — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-finops/
175. Amazon CloudWatch Omni: agent experiments, agent cost and SLOs — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/cloudwatch-omni-agent-observability-v2/
176. Amazon CloudWatch Observations (preview) — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-observations-preview/
177. AWS announces the Multicloud Placement Advisor — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/multicloud-placement-advisor/
178. AWS Lambda now supports orchestrating MicroVMs with Lambda durable functions — AWS What's New, 2026-11-25. https://aws.amazon.com/about-aws/whats-new/2026/11/lambda-durable-microvm/
179. Reintroducing AWS Amplify for web apps that go live in under a minute — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/reintroducing-aws-amplify-for-web-apps/
180. Amazon CloudFront is now available in the AWS European Sovereign Cloud — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/cloudfront-european-sovereign-cloud
181. Announcing the general availability of a new AWS Local Zone in Bogota, Colombia — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-local-zone-bogota-colombia/
182. AWS Regions — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html
183. DailiTech migrates LINE MAN Wongnai's services for 10 million users to the AWS Thailand Region — Amazon press release, 2026-12-04. https://press.aboutamazon.com/aws/2026/12/dailitech-migrates-line-man-wongnais-services-for-10-million-users-to-the-aws-thailand-region
184. IBM and AWS Launch APAC Center of Excellence to Help Enterprises Scale AI and Modernize Core Systems — Amazon press release, 2026-12-03. https://press.aboutamazon.com/aws/2026/12/ibm-and-aws-launch-apac-center-of-excellence-to-help-enterprises-scale-ai-and-modernize-core-systems
185. Amazon launches Discovery Labs to find new materials faster — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-discovery-labs-ai-robotics-materials-research
186. AWS re:Invent 2026 Tech Innovations Keynote — Cloudelligent, 2026-12-05 (accessed). https://cloudelligent.com/blog/ai-agent-infrastructure-reinvent-2026-keynote
187. Amazon Braket adds PAUSED device status — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/braket-new-device-state/
188. AWS frontier agents (product page) — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ai/frontier-agents
189. Amazon Bedrock Agents Classic maintenance mode — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html
190. Amazon Q Developer IDE plugins end of support — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html
191. Amazon Q Business availability change (migration to Amazon Quick) — AWS documentation, 2026-12-05. https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qbusiness-availability-change.html
192. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
193. Anthropic and Amazon expand collaboration for up to 5 GW of new compute — Anthropic, 2026-04-20. https://www.anthropic.com/news/anthropic-amazon-compute
194. Nova 2.5 Sonic model card — AWS documentation (Bedrock User Guide), 2026-10-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html
195. Amazon Bedrock Model Catalog 2026 (notes Nova 2 Pro preview-only) — hidekazu-konishi.com, 2026-12-05 (accessed). https://hidekazu-konishi.com/entry/amazon_bedrock_model_catalog_2026.html
196. Amazon Bedrock AgentCore FAQs (A2A 'broader support coming soon') — AWS, 2026-12-05 (accessed). https://aws.amazon.com/bedrock/agentcore/faqs/
197. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
