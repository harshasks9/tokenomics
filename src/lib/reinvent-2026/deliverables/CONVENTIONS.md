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
  - Independent measurement puts median throughput at about 147 tokens/s on Bedrock, against a 400 tokens/s claim.
  - Turbo mode (about 2,200 tokens/s claimed on Trainium3SR) is in limited preview.
  - Nova got no announcement at re:Invent.
- **Google naming changes.**
  - Vertex AI became Gemini Enterprise Agent Platform on 2026-04-22.
  - Gemini Code Assist stopped selling on 2026-10-09 in favor of Antigravity.
  - Gemini 4 Argon was deprecated on the Gemini API about 10 weeks after launch.
- **Google price increases.**
  - Gemini 4 Carbon and Argon doubled to $4/$20 on 2026-12-01.
  - Gemini 3.6–3.8 Flash doubles on 2027-01-01.
  - Gemini 4 starts charging for cache writes from 2027-01-12.
- **TPU 8t and 8i** were announced 2026-04-22 for "GA later this year". GA had not been verified as of 2026-12-05.
- **Ironwood GA:** 2026-03-31 per Google's TPU release notes (see below).
- **Trainium3.**
  - AWS claims more than 2x the tokens per dollar of GB300 on GLM-5.3 (AWS-CLAIM).
  - SemiAnalysis found Trainium3 with vLLM beats GB300 on cost per token at TCO across most of the curve, with weaker time to first token. That study had AWS engineering support (INDEPENDENT, M).
  - AWS does not submit Trainium to MLPerf.
- **Enterprise LLM API spend** (Menlo, Sept 2026): Anthropic 55%, OpenAI 31%, Google 9% (down from 21%). Menlo is an Anthropic investor; say so whenever you cite it.
- **Model rankings** (2026-12-04/05): Gemini 4 holds LMArena text #1–3. On the Artificial Analysis index, Claude Fable 5.2 scores 65, GPT-6.2 Astra 62 and Gemini 4 Neon 62.
- **Delivery-ledger totals, after the re-ratings in `04-promise-delivery-ledger.md`. Use these, not the research totals.**
  - AWS, 50 entries: 19 DELIVERED, 11 DEPRECATED-REPOSITIONED, 6 LIMITED-AVAILABILITY, 4 PARTIAL, 4 DELAYED, 3 UNVERIFIABLE, 2 DELIVERED-LIMITED-ADOPTION, 1 ASPIRATIONAL-NOT-COMMITMENT, 0 MISSED-EXPLICIT.
  - Google, 34 entries: 14 DELIVERED, 6 DEPRECATED-REPOSITIONED, 4 PARTIAL, 4 UNVERIFIABLE, 3 LIMITED-AVAILABILITY, 2 DELAYED, 1 DELIVERED-LIMITED-ADOPTION, 0 MISSED-EXPLICIT.
  - Dated commitments: AWS 9 (4 on time, 3 late with a median slip of 5.1 months, 1 preview only, 1 unverifiable); Google 10 (5 on time, 2 late with a median slip of 2.3 months, 1 pending, 2 unverifiable).

## Conflicts already resolved

- **Claude Managed Agents on Bedrock:** no extra charge during the preview. The $0.08 per session-hour is Anthropic's own-platform price; Anthropic's pricing page says it does not apply on Bedrock. The pricing brief was wrong on this. Both pages are cited in `04-promise-delivery-ledger.md`.
- **Ironwood GA:** Google's TPU release notes give 2026-03-31; Google's 2025-11-06 announcement said "GA in coming weeks". Use 2026-03-31, citing the release notes.
- **OpenAI on Bedrock:** GPT-6.2 is GA; the Daybreak (cyber) models are gated to eligible customers; the base Sol and Luna models are probably GA (HYPOTHESIS). See `02-announcement-inventory.md`.
- **AWS AI revenue disclosures:** none at re:Invent; more than $25B run-rate at Q2 2026 earnings.
- **Trainium2 availability:** launched in one region and is still sold out, so the ledger now rates it LIMITED-AVAILABILITY.
