# Synthesis conventions: AWS re:Invent 2026 competitive study

As of 2026-12-05. Independent analysis from public sources. Every drafting and review agent follows these rules.

## Inputs

- The mandate is `/tmp/claude-0/-home-user-tokenomics/f5db536d-86ef-5f7f-9e87-31915599183a/scratchpad/mandate.md`. Read the sections named in your brief in full; they define what "done" means.
- Evidence is in `src/lib/reinvent-2026/research/`. Each brief has a `.md` narrative with numbered sources and a `.json` file of structured records (see `research/SCHEMA.md`). The briefs are:
  - `inventory-ai`: re:Invent AI, agents, coding, apps.
  - `inventory-infra`: re:Invent infrastructure, data, security, silicon, regions.
  - `aws-strategy`: AWS financials, Anthropic and OpenAI deals, strategy.
  - `silicon-infra`: chips, systems, capacity, benchmarks.
  - `pricing`: prices, quotas and limits on both clouds.
  - `google-portfolio`: what Google actually ships today.
  - `ledger-aws` and `ledger-google`: promise-to-delivery records, 2020–2026.
  - `independent`: benchmarks, surveys, developer signals.
  - `japac`: Japan, India, Korea, ASEAN, ANZ and GCR.
- Use only this evidence. Do not run web searches; the shared search quota is exhausted. You may fetch a known primary URL to check a specific disputed fact, and you must cite it if you do. Never bypass paywalls or bot protection.

## Output

- Write Markdown to `src/lib/reinvent-2026/deliverables/<file>.md`. Do not commit; the lead commits.
- The first line is `# <Title>`. The second paragraph reads: `As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft`.
- Use `##` for sections and `###` for subsections, with no deeper headings unless needed.
- **Renderer limits.** The site's renderer supports headings, paragraphs, bold, italic, inline code, links, bare URLs, pipe tables, blockquotes, horizontal rules, fenced code and nested lists. It has three hard limits:
  - No HTML and no footnote syntax.
  - **Never put a `|` character inside a table cell.**
  - **Never use `*` as a multiplication sign.** Write `x` or `×` instead.
- Use American spelling, as the mandate does.
- Style: first-principles, executive and matter-of-fact. Use short sentences and plain words. No marketing language, superlatives or rhetorical flourishes. Every recommendation names its trade-off.

## Evidence discipline

- Every material factual claim carries a label and a source reference.
  - Labels: `(FACT)`, `(AWS-CLAIM)`, `(GOOGLE-CLAIM)`, `(OTHER-CLAIM)`, `(INDEPENDENT)`, `(ESTIMATE)` (show the method) and `(HYPOTHESIS)`. Add confidence H, M or L where it is not obvious.
  - Number sources per document as `[1]`, `[2]` and so on. End each document with a `## Sources` section listing `1. Title — Publisher, YYYY-MM-DD. https://...`. Copy titles, dates and URLs from the research files; never invent a URL.
- Keep four things separate:
  - verified facts;
  - vendor claims (AWS's and Google's are both claims);
  - independent observations;
  - your own hypotheses.
- Status vocabulary:
  - Availability: GA, Public preview, Private preview, Announced (dated), Announced (undated), Rebrand/repackage, Net-new.
  - Technical availability (an API exists), commercial availability (published price, regions, quotas) and production readiness (SLA, attestations, production customers) are three different things. Say which one you mean.
- **Symmetry.**
  - Never compare an AWS GA capability with a Google roadmap item as if they were equivalent.
  - Never infer failure from missing adoption metrics.
  - Apply the same tests to Google as to AWS.
- **No invented internal data.** Do not invent owners, commitments, revenue figures, win rates or pipeline. Where Google-internal data is needed, write `[INPUT: what is needed]`. You may name accountable *functions*, such as "Cloud AI product management", but never individuals.
- **This repository is public.** Include no confidential information, and do not disparage named individuals.

## Classification scales

- **Google position per capability:**
  - Structurally ahead
  - Ahead today, potentially temporary
  - At parity
  - Behind but recoverable
  - Materially behind
  - Structurally disadvantaged
  - Insufficient evidence
- **Ledger verdicts:** DELIVERED, DELAYED, PARTIAL, LIMITED-AVAILABILITY, DELIVERED-LIMITED-ADOPTION, DEPRECATED-REPOSITIONED, MISSED-EXPLICIT, ASPIRATIONAL-NOT-COMMITMENT, UNVERIFIABLE.
- **Gap response:** Build, Buy, Partner, Improve distribution, Deliberately concede.
- **Action priority:** P0 (actively losing material business), P1, P2, Deliberately concede.

## Facts used across documents

Use these consistently. If you find a better-sourced figure in the research, use it and note the conflict.

- **re:Invent 2026** ran 2026-11-30 to 2026-12-04 in Las Vegas.
  - Keynotes:
    - Developer keynote, 11-30.
    - CEO keynote by Matt Garman, 12-01. Peter DeSantis presented Ergo and silicon inside it.
    - Data & AI keynote by Swami Sivasubramanian, 12-02.
    - Partner keynote, 12-02.
    - Technical Innovations keynote led by Matt Wood, 12-03.
  - There was no Werner Vogels keynote.
  - The inventories hold 65 AI records and 81 infrastructure records, about 146 in total; some overlap.
- **AWS, Q3 2026** (FACT):
  - Revenue $46.0B, up 39.3% y/y; operating income $17.8B (38.7% margin).
  - Remaining performance obligations about $578B, with a 6.1-year weighted life.
  - Amazon 2026 capex guidance is about $220B. Trailing-twelve-month free cash flow is −$42.4B.
  - AWS said its AI run-rate passed $25B in Q2 2026 (AWS-CLAIM). No new run-rate was given at re:Invent.
- **Google Cloud, Q3 2026** (FACT):
  - Revenue $30.7B, up 103% y/y, with TPU system sales a meaningful contributor. Operating margin about 36%.
  - Backlog $561B. Alphabet 2026 capex guidance is $195–205B.
- **Market share** (Synergy, INDEPENDENT): AWS 26% and Google 16% in Q3 2026; the market grew about 55%.
- **Anthropic sits on both sides.**
  - Amazon invested $18B; Anthropic committed more than $100B over 10 years and up to 5 GW of Trainium capacity.
  - Google supplies up to 1M TPUs (more than 1 GW in 2026), with about 3.5 GW more via Broadcom from 2027 (SEC-filed).
  - Claude list prices are identical on Anthropic's API, Bedrock and Vertex/Agent Platform. Regional or residency endpoints cost +10% on both clouds.
  - Vertex offers 50% batch pricing on every current Claude model. Bedrock has no batch tier for the newest Claude models but sells a Reserved tier.
- **OpenAI on AWS.** Amazon invested $50B; OpenAI committed about $100B over 8 years and about 2 GW of Trainium. GPT-6 family models are on Bedrock. Check each model's exact availability (eligible customers only or GA) in `inventory-ai` and `ledger-aws` before stating it.
- **Amazon Ergo 1.0:**
  - Open weights; 1.1T total and 55B active parameters; $1/$3 per 1M tokens on Bedrock.
  - Scores 38 on the Artificial Analysis index (rank 18).
  - Throughput: AWS claims more than 400 tokens/s. Artificial Analysis measured about 164 at launch and about 300 on 2026-12-05; OpenRouter's launch-week median was 147, rising to 188–209 (INDEPENDENT, M). Always give both series with dates.
  - Ergo is verbose and costs $1.67 per AA index task against $0.41 for Haiku 5.5 at a similar score, but finishes tasks in about half the time (7.8 against 15.5 minutes). By the same test no Gemini 4 model is on AA's cost frontier either. Apply verbosity and cost-per-task tests to both vendors' models.
  - Turbo mode (about 2,200 tokens/s claimed on Trainium3SR) is in limited preview.
  - Nova got no announcement at re:Invent.
- **Google naming changes.**
  - Vertex AI became Gemini Enterprise Agent Platform on 2026-04-22.
  - Gemini Code Assist stopped selling on 2026-10-09 in favor of Antigravity.
  - Gemini 4 Argon was deprecated on the Gemini API about 10 weeks after launch.
- **Google price increases.**
  - Gemini 4 Carbon and Argon list at $4/$20 (the same as Opus 5.5). Their launch promotion (50% credit-back, effectively $2/$10) ended on 2026-11-30, so effective prices doubled for early adopters on 2026-12-01. This is the end of a promotion, not a list increase; say so.
  - Gemini 3.6–3.8 Flash list price doubles on 2027-01-01, to $1.50/$7.50 (the same as Gemini 4 Hydrogen). This is a genuine list increase.
  - Gemini outputs over 32K tokens are billed even when the request fails, from 2026-11-13. This is the clearly customer-hostile change.
  - The +10% regional premium and cache writes at 1.25x input match Claude's terms on all channels; they are not Google-specific increases.
  - Gemini 4 starts charging for cache writes from 2027-01-12.
- **TPU 8t and 8i** were announced 2026-04-22 for "GA later this year". GA had not been verified as of 2026-12-05.
- **Ironwood GA:** 2026-03-31 per Google's TPU release notes (see below).
- **Trainium3.**
  - AWS claims more than 2x the tokens per dollar of GB300 on GLM-5.3 (AWS-CLAIM).
  - SemiAnalysis found Trainium3 with vLLM beats GB300 on cost per token at TCO across most of the curve, with weaker time to first token. That study had AWS engineering support (INDEPENDENT, M).
  - MLPerf (corrected 2026-12-06; the earlier text said Ironwood had no result): Ironwood has an MLPerf Training v6.1 result (2026-11-16): DeepSeek-V3 671B on 8,192 chips in 1.70 minutes, about the same accelerator-hours as NVIDIA's 10,240 GB300 GPUs in 1.38 minutes, and about 42% fewer than Azure's 10,240 GB200 GPUs in 2.36 minutes (FACT, H for the times; ESTIMATE, M for the ratios; mlcommons.org/2026/11/mlperf-training-v6-1-insights/). Say parity with GB300, never a lead over current NVIDIA hardware. AWS has never submitted Trainium, and no Ironwood MLPerf Inference result exists (FACT, H). Both vendors took part in the SemiAnalysis studies of their chips.
- **Enterprise LLM API spend** (Menlo, published 2026-11-03): Anthropic 55%, OpenAI 31%, Google 9% (down from 21%). Label it (INDEPENDENT, M) everywhere. Menlo is an Anthropic investor; say so whenever you cite it. The fieldwork ran 8–26 September 2026, before any Gemini 4 release, when Google's newest Pro-tier model was in Preview. It cannot separate model quality from enterprise availability, and it predates the Gemini price changes.
- **Model rankings** (2026-12-04/05): Gemini 4 holds LMArena text #1–3. On the Artificial Analysis index, Claude Fable 5.2 scores 65, GPT-6.2 Astra 62 and Gemini 4 Neon 62. Use H for AA rank order and M for exact AA values (cost, latency, throughput), which move daily.
- **Delivery-ledger totals, after the re-ratings in `04-promise-delivery-ledger.md`. Use these, not the research totals.**
  - AWS, 50 entries: 19 DELIVERED, 11 DEPRECATED-REPOSITIONED, 6 LIMITED-AVAILABILITY, 4 PARTIAL, 4 DELAYED, 3 UNVERIFIABLE, 2 DELIVERED-LIMITED-ADOPTION, 1 ASPIRATIONAL-NOT-COMMITMENT, 0 MISSED-EXPLICIT.
  - Google, 34 entries: 14 DELIVERED, 6 DEPRECATED-REPOSITIONED, 4 PARTIAL, 4 UNVERIFIABLE, 3 LIMITED-AVAILABILITY, 2 DELAYED, 1 DELIVERED-LIMITED-ADOPTION, 0 MISSED-EXPLICIT.
  - Dated commitments: AWS 9 (4 on time, 3 late with a median slip of 5.1 months, 1 preview only, 1 unverifiable); Google 10 (5 on time, 2 late with a median slip of 2.3 months, 1 pending, 2 unverifiable).

## Conflicts already resolved

- **Claude Managed Agents on Bedrock:** no extra charge during the preview. The $0.08 per session-hour is Anthropic's own-platform price; Anthropic's pricing page says it does not apply on Bedrock. The pricing brief was wrong on this. Both pages are cited in `04-promise-delivery-ledger.md`.
- **Ironwood GA:** Google's TPU release notes give 2026-03-31; Google's 2025-11-06 announcement said "GA in coming weeks". Use 2026-03-31, citing the release notes.
- **OpenAI on Bedrock:** GPT-6.2 is GA; the Daybreak (cyber) models are gated to eligible customers; the base Sol and Luna models are probably GA (HYPOTHESIS). See `02-announcement-inventory.md`.
- **AWS AI revenue disclosures:** none at re:Invent; more than $25B run-rate at Q2 2026 earnings.
- **Trainium2 availability:** launched in one region (Ohio) through Capacity Blocks only, and AWS called it "largely sold out" in April 2026 (AWS-CLAIM), so the ledger rates it LIMITED-AVAILABILITY. It is now listed in eight regions, four of them in APAC (Tokyo, Mumbai, Hyderabad, Melbourne). Never write that Trn2 has no APAC presence.

## Corrections adopted after the adversarial review (2026-12-05)

These supersede anything above or in a draft that conflicts with them. Details and finding IDs are in the reviewers' files and `DECISIONS.md` in the lead's scratchpad.

- **Commercial position, both sides.** Google Cloud is winning the infrastructure P&L and losing the model-vendor contest. Say both.
  - Year on year to Q3 2026, Google Cloud added $15.5B of revenue ($15.16B to $30.7B) and $7.5B of operating income ($3.59B to $11.1B). AWS added $13.0B ($33.0B to $46.0B) and $6.4B ($11.4B to $17.8B) (FACT).
  - Operating margin: Google Cloud 23.7% to 36.2%; AWS 34.6% to 38.7% (FACT).
  - Share (Synergy): Google 14% to 16% and AWS 28% to 26% between Q1 and Q3 2026 (INDEPENDENT).
  - Backlog: Google $155B to $561B (3.6x), just over 55% expected within 24 months; AWS about $200B to $578B (2.9x), 6.1-year weighted life (FACT).
  - TPU system sales are not disclosed. Ceiling ESTIMATE (L): extending the pre-Q2 2026 sequential trend gives up to $4.2–5.9B of Q3 2026 revenue (14–19%), or 27–38% of the year-on-year increase. Hardware revenue is lumpy, recognized on delivery and mostly in 2027. It is evidence of TPU demand, not of Agent Platform consumption. [INPUT: TPU system revenue and gross margin by quarter]
- **Concentration and capital, both sides.**
  - AWS: lab commitments are about 40% of backlog (ESTIMATE, M). Straight-lined they are about $28B a year, roughly 15% of AWS's $184B run-rate (ESTIMATE, M).
  - Google: by the same quarter-jump method, Q4 2025 (+$85B, the Anthropic TPU deal) and Q1 2026 (+$222B, "incl. TPU hardware deals") total $307B, up to about 55% of backlog (ESTIMATE, L, upper bound). The Broadcom 3.5 GW ramp from 2027 is "dependent on Anthropic's continued commercial success" (FACT). Treat Anthropic as a shared concentration risk for both clouds, not a constraint for AWS and a hedge for Google.
  - Amazon carries its Anthropic stake at about $238.7B against $18B invested (ESTIMATE, H). Alphabet's Q3 2026 free cash flow was −$9.1B (one quarter; FACT), with $924B of future purchase commitments against Amazon's $883.6B (FACT; definitions may differ). Alphabet's equity in Anthropic is not in this evidence base (write "Not in evidence", not [INPUT]).
- **AWS and frontier models.** Do not write that AWS "conceded the frontier-model race" or "does not need a frontier model". AWS has separated its cloud strategy from any single model: it rents frontier intelligence, holds equity in the two labs that take about 86% of measured enterprise API spend, and competes on cost per token, capacity, neutrality and governance (HYPOTHESIS, M). Its constraint is roadmap control and model margin, not growth: AWS grew 39% at a 38.7% margin without a frontier model.
- **Catalog.** Bedrock and Microsoft Foundry both carry Claude and OpenAI models. Agent Platform carries Claude but not OpenAI's proprietary models. Never write that Bedrock is the only hyperscaler catalog with both labs.
- **Disintermediation.** The labs own the model roadmap and increasingly the agent harness. Customer ownership is shared: AWS holds billing, identity and procurement. Whether AWS is left with wholesale compute is unresolved (HYPOTHESIS, L).
- **Knowledge workers.** AWS has no office suite (Quick Docs preview; Sheets and Slides due January 2027). It reaches knowledge workers through Quick (GA; Allianz about 100,000 users, OTHER-CLAIM) and Claude seats sold through AWS Marketplace. Workspace is the distribution asset AWS has chosen not to match, not one it cannot match. Google's defined seat anchor is 8M+ paid Gemini Enterprise seats (2026-02-04); ">100M seats across all AI services" is undefined.
- **Latency.** Do not claim a general Google latency lead. AA first-token figures are not effort-matched (Gemini at High or Xhigh, others at Max), and Ergo (16.7 s) and Opus at low effort (4.8–6.5 s) are faster. Defensible: Gemini 4 Live reaches first audio in 0.39 s (Gemini API only, not Agent Platform); Hydrogen is fast among mid-tier reasoning models. No Gemini 4 latency SLO is published.
- **Silicon availability and price.** Do not claim Google leads on available accelerators. Both clouds have current-generation custom silicon GA in US regions only: Trainium3 in us-east-2 since 2025-12-02, Ironwood in us-central1 since 2026-03-31 (slices above 2,048 chips via the account team). Both say capacity is constrained. Apply "a listing is not obtainable capacity" to both or neither. Google's lead is scale-up domain size (9,216-chip pods against 144-chip UltraServers), decisive for large dense training; for MoE serving the evidence is insufficient. On reserved windows prices are at parity: Trainium3 Capacity Blocks $1.77 against Ironwood DWS Calendar $1.82 per FP8 PF-hour (ESTIMATE). Ironwood's 3-year commitment ($1.17) has no published AWS counterpart and needs continuous use.
- **Quota.** The mechanisms differ and do not reduce to one ratio. Bedrock publishes hard per-account defaults (Opus 5.5: 30M tokens per minute cross-region, 15M in-region). Google publishes organization-level priority thresholds for Pro-class Gemini of 500K (Tier 1) to 10M (Tier 4) tokens per minute by spend tier, global endpoint only, in burndown-adjusted tokens, and says they are "not a hard cap". Indicative range 3x to 60x lower depending on tier (ESTIMATE; different models). Neither is assured capacity. The evidence of a real problem is documented shared-pool 429 errors (INDEPENDENT, L–M) and management's "supply constrained" (GOOGLE-CLAIM, H). The quota applied to a new account was not verified on either cloud.
- **SLA.** Bedrock: 99.9% monthly regional uptime, credits of 10/25/100% (https://aws.amazon.com/bedrock/sla/, fetched 2026-12-05, page dated 2023-10-04). Google Gemini Online Inference: 99.5%, credits 10/25/50%. Neither commits to latency for current frontier models; Google's PT latency SLO names only Gemini 2.5 models.
- **Claude cost per task (AA).** Same list prices, cache prices included, on all three channels. AA measured Google's endpoint at 1.17x Bedrock at Opus 5.5 Max ($11.79 against $10.04), 1.62x for Sonnet 5.5 Max ($14.47 against $8.91), and 2.7x other providers at Opus low effort ($2.64 against $0.98), in one five-day window. The cause is unexplained; AA's harness or price table is a candidate (Bedrock also beat Anthropic's own API on Sonnet). In the same runs Bedrock had a 3.2% error rate at Opus Max against 0% on Google. Rate it Insufficient evidence until reproduced. Never write "1.2x to 2.7x" without effort levels and comparators.
- **Cost ratios and commitments.** Every workload ratio is list against list. For AWS-primary buyers Bedrock spend draws down signed commitments, and Marketplace purchases count toward them (AWS-CLAIM). Quote the AWS-only discount that erases each Google lead (1 − 1/ratio). Weeks to production exclude procurement and third-party-risk onboarding; say so wherever weeks are quoted.
- **Cross-cloud data.** BigQuery cross-cloud queries can move data out of AWS and incur AWS egress, which AWS prices. Google's BigQuery release notes (2026-11-02) say Lakehouse cross-cloud caching "helps reduce cross-cloud egress costs" and is "disabled by default". W8 Option A's 1.09x holds only if no scanned data leaves AWS. "Inference is network-light" applies to model tokens, not warehouse scans.
- **Japan.** MUFG is an AWS win (AWS-CLAIM, H), not a documented Google loss; nothing shows Google competed. FSA supervision and FISC guidelines govern Japanese financial institutions' cloud and AI use; this study did not research them (research gap).
- **Revised priorities.** P0-1 Capacity, quota and reliability terms (gating; D1). P0-2 Price and lifecycle predictability policy (Flash level decided by D2 on December data). P0-3 Enterprise-ready frontier models. P0-4 Claude cost per task: reproduce within 30 days and fix the Opus 5.5 batch page; concessions only if reproduced. P0-5 TPU 8 GA or public reset by 2026-12-31 (D3), raised from P1. P0-6 Agentic and coding model quality (a contributing cause of GAP-02, not the root cause). Japan in-country processing (formerly P0-5) is now P1 with a 30-day verification gate. GAP-02 is High, not Critical.
- **Revised bets.** A foundation move comes first: a Gemini lead on agentic work, available at scale on GA terms and not on Bedrock (P0-6 with P0-1 and P0-3). Then five bets: 1. TPU beyond Google Cloud (was BET-3); 2. knowledge workers in existing Workspace estates (was BET-1); 3. cost per successful task (was BET-6); 4. sovereign and on-premises AI on Gemini weights (was BET-4), a 6–12 month delivery lead; 5. intelligence without migration, rescoped to multicloud estates (was BET-2). Real-time voice (was BET-5) becomes a P1 product play. Keep the original BET-n IDs as stable identifiers and state the new rank next to them.
