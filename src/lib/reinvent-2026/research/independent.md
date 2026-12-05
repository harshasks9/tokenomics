# Independent evidence layer — AWS re:Invent 2026 vs Google Cloud AI

Agent: `independent` · As of 2026-12-05 · Public sources only · Labels follow `SCHEMA.md`.
Everything here is **INDEPENDENT** (third-party benchmark, survey, registry count, journalist or
developer observation) unless marked otherwise. Vendor statements are labelled **AWS-CLAIM** or
**GOOGLE-CLAIM**, and figures computed here are labelled **ESTIMATE** with the method shown.

**Method note.** The shared web-search budget ran out part-way through this brief. Later evidence
comes from direct fetches of known pages: leaderboards, package registries, status pages, Hacker
News front pages and named articles. Several items in the brief could not be checked as a result,
and they are listed under Gaps (§9). Model names such as Gemini 4, Claude Opus 5.5 / Fable 5.2,
GPT-6.x and Amazon Ergo are given as the leaderboards list them on 2026-12-05.

---

## Evidence balance at a glance

| Favours AWS | Favours Google | Favours neither / third parties |
|---|---|---|
| Amazon Ergo is the top **US** open-weights model on the Artificial Analysis (AA) index (38) and among the fastest per task (7.8 min) [1][2][5] | Gemini 4 models hold LMArena text #1–#3 (4 Dec 2026) [7] | Anthropic holds 55% of enterprise LLM API spend and OpenAI 31% (Sept 2026) [36] |
| Strands Agents has ~3.3× the PyPI downloads of Google ADK [27] | Gemini 4 Neon ties for #2 on the AA index (62) and leads AA's Finance and Legal capability rankings [1][3] | On AA cost-per-task, every point on the Pareto frontier is an OpenAI, Anthropic or Meta model [1] (ESTIMATE) |
| AWS is the most-used cloud among developers (41.8%) [20] | Gemini 4 Live is the best hyperscaler model on AA's speech-to-speech index (#4), and Nova 2 Sonic is unranked [13] | Claude Code leads every developer survey: SO 66%, JetBrains 39%, Pragmatic Engineer #1 [16][23][22] |
| No AWS post-event summary has been issued for any 2026 event [55] | Gemini Code Assist has ~3× the VS Code installs of Amazon Q [28] | Enterprises are still "stuck in pilot mode" [46], and 95% of pilots show no P&L impact [38] |
| Gartner names AWS (Bedrock) a Leader in the 2025 MQ for AI Application Development Platforms [41] | | Google's enterprise LLM API share fell from 21% to 9% [36], and Amazon is not tracked as a model provider at all [36][19] |

---

## 1. Model benchmarks

### 1.1 Artificial Analysis Intelligence Index v5.0.2 (methodology updated 24 Nov; accessed 2026-12-05)

Index v5.0.2 combines nine evaluations: AA-Briefcase v1.1, AutomationBench-AA, Terminal-Bench 4.1,
FrontierCode-AA 2.0, AA-Omniscience v1.1, GDP.pdf, HLE-Diamond, CritPt v2 and Terminal-Bench-Science 0.1 [3].
It **no longer reports GPQA, SWE-bench Verified or tau-bench** as headline components, and Ergo's AA page
lists no scores for them [2].

| Rank | Model (setting) | Index | Cost / index task | Time / task | Time to first answer token |
|---|---|---|---|---|---|
| 1 | Claude Fable 5.2 Max (Anthropic) | 65 | $26.54 | 41.9 min | 214.7 s |
| 2 | GPT-6.2 Astra Max (OpenAI) | 62 | $4.00 | 18.5 min | 202.8 s |
| 3 | **Gemini 4 Neon Xhigh (Google)** | 62 | $6.44 | 27.5 min | 59.9 s |
| 4 | **Gemini 4 Carbon High** | 60 | $7.76 | 40.1 min | 86.0 s |
| 5 | Claude Opus 5.5 Max | 59 | $10.04 | 25.5 min | 324.8 s |
| 6 | GPT-6.2 Sol Max | 57 | $1.01 | 12.7 min | 133.2 s |
| 7 | Claude Sonnet 5.5 Max | 55 | $10.02 | 32.1 min | 233.5 s |
| 8 | **Gemini 4 Hydrogen Xhigh** | 54 | $3.16 | 15.3 min | 44.0 s |
| 9 | GPT-6.1 Terra Max | 51 | $0.96 | 20.3 min | 245.7 s |
| 10 | **Gemini 4 Argon High** | 51 | $7.06 | 24.9 min | 34.4 s |
| 12–13 | MiniMax-M4 / Kimi K3.1 Pro (open) | 47 | $1.74 / $3.68 | 16.9 / 39.1 min | — |
| 17 | Step 5 (StepFun, open) | 40 | $1.48 | 7.8 min | 26.6 s |
| **18** | **Amazon Ergo (open weights)** | **38** | **$1.67** | **7.8 min** | **16.7 s** |
| 19 | Claude Haiku 5.5 Max | 37 | $0.41 | 15.5 min | 189.9 s |
| 20 | Meta Muse Ember Max | 36 | $0.14 | 4.4 min | 6.7 s |

Source: [1]. INDEPENDENT, confidence H for the ranking and M for exact values, which move daily.

- **Amazon Ergo** (launched 1 Dec 2026): 1.1T-parameter MoE with 55B active parameters, 1M context, text only.
  It ranks **#2 of 36 open-weights models** (class median 24) behind Kimi K3.1 Pro (47) and leads every
  US open-weights model; the next is Thinking Machines' Inkling 2 Small at 31 [2][5].
  - Sub-scores: Terminal-Bench 4.1 49.0%, HLE-Diamond 20.5%, AA-Omniscience accuracy 34% with a 77.4%
    non-hallucination rate, AutomationBench-AA 69.0%, FrontierCode-AA 2.0 28.8% [2].
  - It is **very verbose**: 171M output tokens to run the index, #34 of 36 [2]. At launch AA measured
    about 139k output tokens per task, against about 11k for GPT-6.1 Terra (medium) at the same score [5].
  - AA paraphrased: Ergo's "biggest strengths are in coding" [5].
- **Ergo cost and speed have moved since launch.**
  - At launch, AA measured $1.64 per task, 14.1 min per task, 164 tok/s and an 18.6 s first-token time [4][6].
  - On 2026-12-05 the AA page shows $1.67 per task, 7.8 min per task, 300 tok/s and 16.7 s [2].
  - Amazon's headline claim is 400+ tok/s, with Turbo mode at about 2,200 tok/s in limited preview with no
    published price (AWS-CLAIM) [4][6].
- **Nova.** None of the Nova 2.0 models (Omni, Pro Preview, Lite, Micro, Premier) has an index v5 score [1].
  Nova 2.0 Pro is still listed as "Preview" a year after re:Invent 2025, and no AA score was ever published
  for it. Nova 2.0 Lite (high) scored 18 on an older index version [14]. The Register reports that Ergo is
  positioned as Nova's successor [4]. *Confidence M.*

### 1.2 Price against intelligence (ESTIMATE from [1])

Method: take AA cost per index task against index score. A model sits on the Pareto frontier when no model
is both cheaper per task and higher-scoring.

- **The frontier is** Muse Ember ($0.14, 36) → Claude Haiku 5.5 ($0.41, 37) → GPT-6.1 Terra ($0.96, 51)
  → GPT-6.2 Sol ($1.01, 57) → GPT-6.2 Astra ($4.00, 62) → Claude Fable 5.2 ($26.54, 65).
- **No Google or Amazon model is on it.**
  - GPT-6.2 Astra matches Gemini 4 Neon's score at about 62% of the cost per task.
  - GPT-6.2 Sol beats Gemini 4 Hydrogen and Ergo on both score and cost.
  - OfficeChai, reporting AA's chart, likewise notes that Ergo "is not on the cost Pareto frontier" [5].
- **Where Google stands out is latency.** Gemini 4 Argon (34 s) and Hydrogen (44 s) have the shortest
  first-answer-token times among the top-10 models. The Anthropic and OpenAI max-effort settings take
  133–325 s [1].
- **Where AWS stands out is time per task.** Ergo's 7.8 min per task ties Step 5 for the fastest of any
  model scoring above 36 [1].

### 1.3 Human-preference and agentic arenas

- **LMArena text** (scores updated 2026-12-04, via the Pydantic registry; arena.ai returned 403):
  1. Gemini 4 Carbon 1538.9
  2. Gemini 4 Argon 1527.7
  3. Gemini 4 Neon 1522.9
  4. Claude Opus 5.5 1514.1
  5. Claude Fable 5.1 1511.8

  **No Amazon model appears among the 118 entries** [7]. INDEPENDENT, confidence M.
- **Arena Agent Index** (real user agentic sessions, as of 2026-12-05):
  1. Claude Fable 5.2 (max) 1435.3
  2. Claude Opus 5.5 (max) 1350.7
  3. Gemini 4 Neon (xhigh) 1313.3
  4. Gemini 4 Carbon (high) 1305.2
  5. GPT-6 Astra (max) 1283.3

  No Amazon model appears among the 60 shown [8]. Confidence M.
- **WebDev / Code Arena.** The latest snapshot found (23 Nov 2026) ranks Claude Fable 5.2 (xHigh) at 1,933,
  Claude Opus 5.5 (Max) at 1,915 and GPT-6.2 Sol (Max) at 1,869. The only Gemini 4 entry found was Hydrogen
  (High) at 1,692, on an undated page [9]. Confidence L: these come from secondary snippets, and arena.ai
  blocked direct fetch.
- **Vision arena:** not retrieved (see Gaps).

### 1.4 Coding and agentic benchmarks

- **SWE-Bench Pro (Scale, public set) looks stale.** Its leaders are Muse Spark 1.1 at 61.5%, GPT-5.4 (xHigh)
  at 59.1%, Claude Opus 4.6 (thinking) at 51.9% and Gemini 3.1 Pro (thinking) at 46.1% [10]. There are no
  Amazon entries and no 2026-generation frontier models. Epoch AI rates SWE-Bench Pro "Flawed", noting audits
  that found ≥30% of tasks broken [11]. SWE-bench Verified is no longer a useful discriminator and has been
  dropped from AA's index [3].
- **Terminal-Bench.**
  - tbench.ai v2.1: Codex CLI with GPT-5.5 led at 83.4% (2026-05-01) [12].
  - DataCamp reports Claude Opus 5.5 top on Snorkel's Terminal-Bench 4.0 in early November 2026 [12].
  - In AA's Terminal-Bench 4.1 component, Ergo scores 49.0% [2]. Commenters called Ergo's terminal-bench
    numbers "sadly low" [51].
  - Results depend on the harness, so cross-board comparisons are invalid. Confidence L–M.
- **Amazon's own numbers (AWS-CLAIM, not independently reproduced):**
  - Ergo scores 65.4 on Amazon's internal SWE set, against 85.3 for Claude Opus 5.5 and 80.8 for OpenAI's
    latest [43][44].
  - Amazon reports Ergo at 74.2 on DeepSWE against 71.3 for Opus, but 20.5 against 60.1 on "Ultra Long
    Horizon" [6].
  - The "3.5× faster at one-tenth the cost of Opus" claim rests on a single SWE task: 14.3 min and $1.41
    against 49.9 min and $14.12 [6].
- **Small third-party tests.**
  - AI/ML API (a reseller) found Ergo passed 40 of 41 code checks against 41 of 41 for Opus 5.5, at about
    2.2× lower cost [6].
  - A voxel test posted on X cost $2.53 on Ergo against $9.80 on Claude Fable 5.2 [6].
- **Ergo in production-like use** [6][51]:
  - OpenRouter measured a median of **147 tok/s on Bedrock**, rising to 188–209 tok/s over three days. That
    is well below the 400+ tok/s claim.
  - Structured-output error rates were **35–51%**.
  - HN users reported throughput dropping ("down to 35 tok/s now") and no tool-use endpoints at first.

  INDEPENDENT, confidence M.

### 1.5 Speech and voice (AA Speech-to-Speech Index, accessed 2026-12-05) [13]

- **Overall ranking:**
  - #1 Phonic 1.1 (90.1)
  - #3 Grok Voice 3.0 (85.5)
  - **#4 Gemini 4 Live (High), 84.7**, with the lowest time-to-first-audio among the top 15 (0.39 s)
  - #5 GPT-Live-1 Astra (83.3)
- **Other Google models:** Gemini 3.8 Live Extended Thinking #8 and Gemini 3.8 Live #9. Gemini 3.8 Live
  costs $0.84 per hour on the benchmark.
- **Amazon Nova 2.0 Sonic** (Mar 2026) is **not ranked**: it has no Full-Duplex or τ-Voice results. It scores
  88.1% on Big Bench Audio with 1.14 s TTFA and the lowest vendor input price listed ($0.27 per hour).
- **Speech Agent Arena:** Nova 2.0 Sonic scores 917 with a 57.1% task success rate, against 91.5% for
  GPT-Realtime-2.1 High. The arena figures come from a search snippet; confidence M.

---

## 2. Coding agents: adoption and sentiment

### 2.1 Surveys

- **Stack Overflow Developer Survey 2026** (published 2026-10-06; >30k respondents; fielded over 7 weeks)
  [16][17][18][19]:
  - Among AI coding-assistant and agent users (n=12,255), **Claude Code is used by 65.5% and GitHub Copilot
    by 58.7%** [21]. The published pages break out no other tools, so Cursor, Codex, Gemini CLI, Kiro and
    Amazon Q Developer have no reported shares.
  - **LLM providers used** (n=11,895): Anthropic 74.6%, OpenAI 74.3%, **Google AI 54.5%**, Microsoft 26.4%,
    DeepSeek 18.9%. **Amazon is not in the list of 25 providers** [19].
  - 49% want to work with Claude next year, against 32% for OpenAI [19].
  - Stack Overflow summarises Google as "a distant third" [16].
  - 26.2% of all respondents use AI agents or automated workflows at work (n=17,464) [18].
  - Orchestration tools: Make 39%, n8n 33%, LangChain 30%, OpenAI Agents SDK 24% [17]. Strands and ADK are
    not reported.

  INDEPENDENT, confidence H.
- **JetBrains Developer Ecosystem 2026** (May–Jul 2026, 15k+ professional developers) [23][24]:
  - Workplace use: Claude Code 39% (up from 18% in Jan 2026; 47% in the US), Copilot 21% (down from 29%),
    Codex 16%, Cursor 12% (down from 18%), OpenCode 7%.
  - **Google Antigravity is reported at 15%** (up from 10%). One secondary source says this figure is for
    India only. Confidence L until the JetBrains original is read; the JetBrains blog returned 403.
  - **Kiro, Amazon Q, Gemini CLI and Jules are not reported.**
  - 90% use coding agents at least weekly, and 68% daily.
- **Pragmatic Engineer AI tooling 2026** (27 Jan–17 Feb 2026, ~1,000 readers) [22]:
  - Claude Code is the most used tool and the "most loved": 46%, against 19% for Cursor and 9% for Copilot.
  - Codex already had about 60% of Cursor's usage.
  - **Kiro does not appear in the reported results.** Confidence M (from the article summary).

### 2.2 Usage proxies (registry counts, accessed 2026-12-05; INDEPENDENT, H for the counts, L–M as an adoption proxy)

| Tool | GitHub stars [25] | npm downloads, 30 days to 2026-12-03 [26] | VS Code Marketplace installs [28] |
|---|---|---|---|
| Claude Code | 158.1k | 71.0M | 31.7M |
| OpenAI Codex | 137.3k | 117.3M | 17.5M (`openai.chatgpt`) |
| Gemini CLI | 109.6k | **2.19M** | 1.18M (IDE companion) |
| GitHub Copilot | — | 7.8M (`@github/copilot` CLI) | 75.0M / 79.6M (chat) |
| Gemini Code Assist | — | — | **5.83M** |
| Amazon Q Developer | — | — | **1.90M** |
| Kiro | 4.5k (issue tracker only; **1.8k open issues**) | not on npm | 9.5k (`kiro.kiro-for-vscode`, launched 2026-11-20) |
| Cline / Kilo Code | — | — | 6.1M / 1.8M |
| OpenCode | — | 15.6M | — |

**Caveats on these proxies.** npm counts include CI and automated reinstalls, and Claude Code also ships a
native installer, which npm does not count. Kiro and Antigravity are mainly standalone IDE downloads with no
public counter.

### 2.3 Platform-reported and token-share signals

- **OpenRouter daily app ranking** [34]: Claude Code is #1 at 2.1T tokens, Kilo Code #4 and Codex #7 at 373B.
  Kiro does not appear, which is structural: Kiro routes through Bedrock, not OpenRouter.
- **Kiro (AWS-CLAIM):**
  - Monthly users grew "nearly ninefold" year on year. No absolute figure was given.
  - Kiro Crew, which began as the internal tool MeshClaw, was adopted by 39,000+ Amazon builders before its
    public release [29].
  - The kiro.dev blog publishes no user numbers. Kiro is multi-model: Claude Opus 5.5, Sonnet 5.5, Haiku 5.5,
    Fable 5.1, GPT-5.6, Grok 4.7, Kimi K3 and Ergo [30].
- **Antigravity (GOOGLE-CLAIM context):** Google's August 2026 enterprise post gives no adoption numbers. Its
  seven partner testimonials contain no metrics [61].
- **Amazon Q Developer:** AWS will end support for the Q Developer IDE plugins on **2027-04-30** and points
  users to Kiro (FACT) [31].

### 2.4 Complaint and praise patterns

- **Kiro's public issue tracker, sorted by reactions** [32]:
  - throttling and slow responses (#413, 162 comments)
  - pricing ("Your Pricing Is a Wallet-Wrecking Tragedy", #2182, Jan 2026), plus requests for cheaper and
    higher tiers
  - bring-your-own Anthropic key (#695) and BYOM via Bedrock (#34), both open since July 2025
  - lag in new-model availability (#9341, "New Claude Fable Model", June 2026)
  - WSL support (#17, open since July 2025)

  INDEPENDENT, confidence M.
- **Shared Kiro Crew** [29]: an i10x.ai analysis criticises "shared memory before shared governance".
  Governance controls for crews are promised "soon", access is set per crew rather than per person, and skill
  approval is optional, which makes shared memory a shared attack surface.
- **No re:Invent coding launch reached the HN front page.** Across Hacker News front pages for 30 Nov–4 Dec,
  Ergo was the only re:Invent story [52].
- **Theme across surveys (HYPOTHESIS, consistent with [16][22][23]):** developers choose coding agents by model
  lab — Anthropic first, OpenAI second — not by cloud. Neither AWS's nor Google's first-party coding tool
  shows up as a top-three choice in any independent survey found. Google has more measurable presence
  (Antigravity 15% in JetBrains, if confirmed; Gemini Code Assist installs about 3× Amazon Q's) than AWS
  (Kiro is absent from all three surveys).

---

## 3. Agent platforms in production

- **Framework downloads, PyPI, 30 days to 2026-12-05** [27]:
  - langgraph 62.3M
  - claude-agent-sdk 41.8M
  - **strands-agents 38.7M**
  - openai-agents 20.4M
  - **google-adk 11.6M**
  - **bedrock-agentcore 7.6M**
  - pydantic-ai 6.8M
  - crewai 2.5M
  - Microsoft agent-framework-core 1.9M

  **ESTIMATE:** strands-agents ÷ google-adk = 38.7 / 11.6 ≈ **3.3×**. On npm: @strands-agents/sdk 3.29M against
  @google/adk 1.91M, and @openai/agents 10.1M [26]. **GitHub stars point the other way:** google/adk-python has
  22.5k against 9.4k for strands sdk-python, and bedrock-agentcore-sdk-python has 785 [25]. Downloads include CI
  and transitive installs (for example, Strands pulled in by AWS toolkits), so this is a usage-intensity proxy,
  not a count of production deployments. INDEPENDENT counts (H); interpretation (L).
- **Customer evidence for AgentCore, all vendor-authored** [40]: Cox Automotive went from 0 to 17 production
  agents in under a year, Druva resolves 68% of support issues autonomously, and Thomson Reuters reports 70%
  automation in platform engineering. The "5.2× faster deployment" figure comes from Signal65 research cited
  by AWS. Treat all of these as AWS-CLAIM / OTHER-CLAIM; no third-party corroboration was found.
- **Google's equivalent evidence is also vendor-authored.** Gemini at Work (2026-10-08) [60] cites about 500
  customers each processing more than 1T tokens a year and about 90% of the Fortune 100 using Gemini
  Enterprise. It also lists many named outcomes, for example Tata Steel with 300+ agents in 9 months, SOMPO
  with 10,000+ custom agents, and the US CDAO with 100,000+ agents built. All are GOOGLE-CLAIM.
  **Observation:** Google's event post carries many more quantified named-customer outcomes than the
  re:Invent 2026 keynote coverage reviewed here (§7).
- **Surveys on enterprise agent maturity:**
  - **Menlo Ventures 2026** (n≈400 US enterprise decision-makers, 8–26 Sep 2026) [36]:
    - 74% of builders use agents for workflows, up from 27% in 2025, and 32% use multiple agents.
    - Agents generate 80% of OpenRouter tokens.
    - **Bedrock, Vertex, AgentCore and Kiro are not mentioned at all.** The surveyed spend is organised by
      model lab and app, not by cloud platform.
  - **MIT NANDA "GenAI Divide"** (Aug 2025) [38]: about 95% of enterprise GenAI pilots showed no measurable
    P&L impact. Buying from specialised vendors succeeded about 67% of the time, against roughly a third as
    often for internal builds. Stale-ish but still widely cited.
  - **Gartner** (25 Jun 2025) [39]: more than 40% of agentic-AI projects will be cancelled by the end of 2027,
    and there is widespread "agent washing". The fetch returned 403, so the figure comes from the press
    release as previously reported; confidence M.
  - **Practitioners at re:Invent:**
    - theCUBE's Rebecca Knight: "A lot of companies are still stuck in experimentation mode, in pilot mode" [46].
    - AWS's Swami Sivasubramanian told the audience that difficulty moving agents to production is "not just
      you" [42].
    - Google's own November recap cites "only 5% of AI prototypes reach production" [62].
- **Gaps:** no independent survey found splits production agent deployments by AgentCore, Vertex AI Agent
  Engine or "Agents on Agent Platform", LangGraph Platform, CrewAI or the OpenAI Agents SDK. KPMG, McKinsey
  2025/26 and the a16z 2026 CIO survey were not retrievable (see Gaps).

---

## 4. Enterprise AI platform choice

- **Menlo Ventures, "2026: The State of Enterprise AI" (2026-11-03)** [36], INDEPENDENT (VC survey; Menlo is
  an Anthropic investor, so treat it as directional), confidence M–H.
  - **Enterprise LLM API share of spend:**

    | Provider | 2025 | Sept 2026 |
    |---|---|---|
    | Anthropic | 40% | **55%** |
    | OpenAI | 27% | 31% |
    | **Google** | 21% | **9%** |
    | All others | — | <5% |

  - **Amazon is not reported as a model provider.**
  - Menlo says Google "has not matched" the Anthropic and OpenAI flagships since Gemini 3 Pro (Nov 2025), and
    that its API spend skews towards Flash.
  - Coding apps account for $34.0B of spend, and lab-built coding products (Claude Code, Codex) take 70% of it.
  - Open source accounts for 19% of tokens but only 4% of spend, and Chinese models account for 89% of
    open-source spend (Kimi 61%).
- **What this means for the clouds (HYPOTHESIS).** Anthropic, the clear spend leader, is distributed through
  Bedrock (its primary cloud partner), Vertex AI and Azure. OpenAI models are now also on Bedrock (GPT-6
  Cyber; Sam Altman joined the keynote) [42][44]. Platform share therefore tracks *which lab's models a cloud
  can sell* more than first-party model quality. That favours AWS's distribution position and weakens the
  case that Gemini quality alone drives Vertex adoption.
- **Stack Overflow 2026 cloud usage** [20]: **AWS 41.8%**, Azure 25.1%, and Google Cloud within about one
  point of Azure. "Admired" scores: AWS 45.8%, Azure 43.2%, Google Cloud 42.6%, against Hetzner's 63.6%.
  Confidence M (read via Virtualization Review).
- **a16z CIO survey 2025** (published 2025-06-10, n=100, data as of 2025-05-08) [37]: OpenAI led, while Google
  and Anthropic made "considerable strides". 37% of CIOs use five or more models. **Amazon is not mentioned.**
  This is pre-Claude 4 and is superseded by Menlo 2026 for share.
- **OpenRouter token share** (week to 2026-12-05) [33]:
  - **Top 10 by tokens:** DeepSeek V4.1 Flash 1017 leads (106.9T, likely promotional), with Claude Opus 5.5
    #5 (8.2T), Kimi K3.1 Pro #8 (4.8T) and **Gemini 4 Neon #9 (4.6T)**.
  - **Amazon** has no model in the top 10. Ergo is available from 9 providers, and **third-party hosts undercut
    Bedrock** (Chutes at $0.85/$2.65 per 1M tokens, against Bedrock's $1/$3) [35].
  - **Bias:** OpenRouter skews towards developers, start-ups and open models.
  - **Not retrieved:** author-level share percentages for 2025–26.
- **Not retrieved:** Flexera State of the Cloud 2026, the Morgan Stanley CIO survey, Battery, Retool and KPMG
  (see Gaps).

---

## 5. Analyst evaluations

- **AWS is a Leader "for Amazon Bedrock" in the 2025 Gartner Magic Quadrant for AI Application Development
  Platforms** (11 vendors evaluated). AWS's reprint page lists these strengths: vertical/industry strategy,
  guardrails with Automated Reasoning, and viability. It lists no cautions, because the reprint is
  AWS-curated [41]. FACT (placement), confidence H.
- **Google's placements in the same and related MQs and Waves could not be verified.** Google's analyst page
  renders only through JavaScript, and a guessed blog URL returned 404. Prior reporting has Google as a Leader
  in Gartner's cloud AI developer and AI application development MQs, but this is unverified (confidence L).
- Strategic Cloud Platform Services 2025, Data Science & ML Platforms, Conversational AI / CCaaS 2025–26 and
  Forrester AI Foundation Models / AI Platforms Waves were **not verified** (see Gaps).

---

## 6. re:Invent 2026 reactions (independent commentary)

**What was praised**

- **Ergo as a credible return to models.**
  - The Register: "Amazon is back in the LLM race". Claburn judges it wise to aim just below the top tier
    on cost grounds [4].
  - AA congratulated AWS and placed Ergo in its "most attractive quadrant" [5].
  - HN gave it 1,824 points and 717 comments. Commenters wrote "Very cheap. Benchmarks look excellent" and
    "tps is almost as important as coding index" [51].
- **Greenlight.** theCUBE's John Furrier called it the week's most important launch: "That little feature
  could open the floodgates" [46].
- **Claude on-premises via AWS AI Factories.** The Register frames this as more convincing to regulated buyers
  than a zero-retention promise [50].

**What was criticised**

- **Ergo's licence.** Model-as-a-service providers with more than $20M revenue need a separate agreement, and
  acceptable-use clauses apply. This was the dominant HN theme ("This isn't an open-weight license"), and an
  uncensored fork appeared within days [4][51].
- **Ergo's benchmark framing.**
  - Amazon compared Ergo with Kimi K3.1 Pro and Opus 5.5 on its own tests, but AA puts it 9 points behind
    Kimi [4].
  - The 3.5× / one-tenth claim rests on one task [6].
  - Observed throughput was well below the claim [6][51].
- **Preview-heavy launches without prices or GA dates.**
  - ITPro: many announcements "lack pricing, GA dates, or availability details" [42].
  - Greenlight (public preview), Bedrock Gateway (gated), Athena on DuckDB (preview), Continuum (previews),
    IAM for agents (preview), Trainium3SR (limited preview) and Ergo Turbo (limited preview) [42][43][44][58].
  - The Register's Greenlight story names **no customers** and contains no independent assessment [48].
- **Credibility of AWS Quick.** Corey Quinn (The Register, 30 Nov) cites the WorkDocs shutdown and argues Amazon
  "can't be trusted to keep the software they build". He predicts Quick will be "either deprecated or a joke of
  an offering" within five years [49].
- **Productivity claims without evidence.** The developer keynote's "10× faster" internal claims came with no
  supporting study [45].
- **Absences.**
  - Werner Vogels gave no keynote this year [43][45].
  - Nova was not mentioned in the CEO keynote coverage [58][43].
  - AgentCore appeared only as incremental previews: external tool connections, agentic payments, managed
    knowledge base and web search [43][50].
- **Low developer resonance.** No Kiro, Quick, Greenlight or DuckDB/Athena story reached the HN front page
  between 30 Nov and 4 Dec [52].

**Comparisons with Google or Microsoft.** The coverage reviewed makes few direct comparisons. ITPro and others
frame Quick as a challenge to Microsoft 365 and Google Workspace [42][43]. A direct comparison with Google Cloud
Next '26 (22 Apr 2026) or Microsoft Ignite 2026 was not found; see Gaps.

Not found: Simon Willison has no December posts on AWS [63], and the Last Week in AWS blog has no posts after
24 Sep [63]. Commentary from Latent Space and Stratechery was not retrieved.

---

## 7. Customer evidence at re:Invent 2026

Classification: production at scale / production limited / pilot / announcement-only. The basis is the cited
coverage; no independent corroboration beyond it was found unless stated.

| Customer | Context | What was said | Classification | Basis |
|---|---|---|---|---|
| DoorDash (Tony Xu, on stage) | Autonomous delivery | Already uses AI in staff and driver operations; building an autonomous delivery platform | Production (AI ops) / **pilot** (autonomous delivery) | [42] |
| BBVA | AWS Context | Loan-risk agent accuracy 54% → 89%, and 97% "in testing" after corrections | **Pilot / testing** | Customer figure via Garman [44][43] |
| monday.com | Bedrock Gateway smart routing | 57% average cost reduction "on its own benchmark" | **Pilot** (gated preview) | [43][44] |
| Delta Air Lines, LoanLogics | Greenlight | "Plan to use" | **Announcement-only** | [44] |
| Salesforce, ServiceNow | Greenlight integration | Connecting their agent products | **Announcement-only** (partner) | [44] |
| Robinhood, IBM, TCS | Continuum | Co-design partner / named customers | **Pilot** (preview) | [44] |
| Allianz | AWS Quick | 100,000 colleagues referenced | **Unclear**: Quick Docs is preview-only, so scale applies to earlier Quick features at most | [58][59] |
| HERE Technologies | Kiro Crew | Estimated savings of up to 2 hours per engineer per week | **Pilot** (estimate) | [29] |
| Cox Automotive (Data & AI keynote guest) | AgentCore | 17 production agents in under a year (AWS page) | **Production limited** | [40][43] |
| Akbank, Forlex, Petrobras | Claude in AI Factories | Testimonials on confidentiality and sovereignty | **Announcement-only** | [50] |
| Nu | Ops Agent | "40 min complete disaster recovery tests" (slide caption) | **Unclear** | [59] |
| Amazon internal (39k Kiro Crew users; "dozens of teams 10× faster") | Kiro | No study shown | **Production (internal)**, unverified | [29][45] |

**Pattern (INDEPENDENT observation).**
- No customer outcome tied to a re:Invent 2026 *launch* came with third-party corroboration.
- Most outcomes are customer self-benchmarks on preview services.
- The comparable Google event post (Gemini at Work, Oct 2026) lists many more quantified customer outcomes on
  GA products, for example Bradesco, Commerzbank, Airwallex and Tata Steel. Those are also vendor-reported
  (GOOGLE-CLAIM) [60].

---

## 8. Reliability and trust

- **AWS us-east-1, 19–20 Oct 2025** [54], FACT, confidence H.
  - **Duration and cause:** about 14.5 h, from 23:48 PDT on 19 Oct to 14:20 PDT on 20 Oct. A latent race
    condition in DynamoDB's DNS management left an empty DNS record.
  - **Cascade:** errors spread to EC2 launches, NLB, Lambda, **Amazon Connect**, STS, IAM console sign-in,
    Redshift and ECS/EKS/Fargate.
  - The post-event summary does not name Bedrock or Amazon Q.
- **AWS PES list.** AWS's post-event-summary list shows **no 2026 entries** [55]. AWS publishes these only for
  broad-impact events, so smaller 2026 incidents may exist.
- **Google Cloud, 12 Jun 2025** [56], FACT, confidence H.
  - **Cause:** a global Service Control null-pointer crash loop, triggered by a policy change replicated
    through Spanner.
  - **Duration:** the core impact lasted about 3 h (10:49–13:49 PDT), and the status listing runs to 18:18 PDT.
  - **AI impact:** Vertex AI Online Prediction, the **Vertex Gemini API** and "Gemini on Agent Platform" were
    affected, along with Workspace.
- **Google Cloud 2026 status history** [57]:
  - **27 Feb 2026:** the Vertex AI Gemini API global endpoint had elevated errors for 1 h 58 min.
  - Regional multi-product incidents followed: us-west1 on 20 Aug, us-central1-b on 1 Sep and europe-west2 on
    19 Oct (6 h 8 min).
  - Google's status page now lists AI products under "… on Agent Platform".
- **Spend controls as a trust issue.** "Google sent me to collections: GCP's 20-min AI alert fired 10h late
  ($76K bill)" reached the HN front page on 4 Dec 2026 (578 points, 321 comments) [53].
  - A Vertex AI budget alert reportedly arrived about 10 h late.
  - Commenters say Google shipped spend caps (GA 30 Oct 2026), but enforcement "isn't instant".
  - A Bedrock retry-loop cost spike was also mentioned.
  - INDEPENDENT (user report, partly unverified), confidence M.
  - AWS's Bedrock Gateway per-user dollar limits, announced in gated preview, target the same pain [43][44],
    and Google announced "real-time spend caps" at Gemini at Work [60]. Neither has been independently tested.
- **Quotas and capacity:**
  - Kiro's most-discussed public issue is **throttling and slow responses** (#413) [32].
  - Ergo's early Bedrock throughput fell well short of the claim [6][51].
  - No systematic independent dataset on Bedrock or Vertex rate-limit complaints for 2026 was retrievable
    (see Gaps).

---

## 9. Gaps (summary; detail in JSON)

- The web-search budget was exhausted mid-brief. Reddit, Gartner, McKinsey, Reuters and arena.ai blocked direct
  fetch (403 or refused).
- **Not verified:**
  - Google's Gartner MQ and Forrester Wave positions
  - Flexera 2026, the Morgan Stanley CIO survey, KPMG pulse, McKinsey State of AI 2025/26 and a16z 2026
  - LMArena vision, and the current WebDev board directly
  - Gemini CLI or Antigravity user counts
  - Kiro's absolute user numbers
  - independent production surveys split by agent platform
  - Corey Quinn, Latent Space and Stratechery commentary on the keynotes
  - comparisons with Google Next '26 or Microsoft Ignite 2026
  - systematic 2026 status-page histories for Bedrock and Gemini API, and quota-complaint datasets

---

## Sources

1. Artificial Analysis — LLM Leaderboard (Intelligence Index v5.0.2, cost/time per task). https://artificialanalysis.ai/leaderboards/models — accessed 2026-12-05
2. Artificial Analysis — Amazon Ergo model page. https://artificialanalysis.ai/models/amazon-ergo — accessed 2026-12-05
3. Artificial Analysis — Home (Index v5.0.2 components; Capability Index). https://artificialanalysis.ai/ — accessed 2026-12-05
4. Thomas Claburn, "Amazon is back in the LLM race with open-weights Ergo", The Register. https://www.theregister.com/ai-and-ml/2026/12/02/amazon-is-back-in-the-llm-race-with-open-weights-ergo/5313855 — 2026-12-02
5. "Amazon Ergo Becomes Top US Open Model On Artificial Analysis Intelligence Index", OfficeChai. https://officechai.com/ai/amazon-ergo-becomes-top-us-open-model-on-artificial-analysis-intelligence-index/ — 2026-12-02
6. "Amazon Ergo 1.0 Review: Benchmarks, Pricing and Our Tests vs Claude Opus 5.5", AI/ML API blog (reseller). https://aimlapi.com/blog/amazon-ergo-review — 2026-12-01, updated 2026-12-03
7. Pydantic AI Model Registry — LMArena text results (updated 2026-12-04). https://pydantic.dev/models/benchmarks/lmarena/ — accessed 2026-12-05
8. BenchLeader — LMArena Agent Index (Dec 2026). https://www.benchleader.com/benchmarks/lmarena_agent_index — accessed 2026-12-05
9. Neoteo, "Claude Opus 5.5 leads the reported November WebDev Arena ranking"; arena.ai WebDev pages (403 on direct fetch). https://www.neoteo.com/en/claude-opus-55-leads-the-reported-november-webdev-arena-ranking ; https://arena.ai/leaderboard/code/webdev — Nov 2026 (search snippets)
10. Scale Labs — SWE-Bench Pro (public) leaderboard. https://labs.scale.com/leaderboard/swe_bench_pro_public — accessed 2026-12-05
11. Epoch AI — SWE-Bench Pro benchmark review. https://epoch.ai/benchmarks/swe-bench-pro/review — accessed via search snippet 2026-12-05
12. tbench.ai — terminal-bench@2.1 leaderboard; DataCamp, "Terminal-Bench 4". https://www.tbench.ai/leaderboard/terminal-bench/2.1 ; https://www.datacamp.com/blog/terminal-bench-4 — 2026 (search snippets)
13. Artificial Analysis — Speech to Speech leaderboard. https://artificialanalysis.ai/speech-to-speech — accessed 2026-12-05
14. Artificial Analysis — Nova 2.0 Lite (high) page. https://artificialanalysis.ai/models/nova-2-0-lite-reasoning — accessed via search snippet 2026-12-05
15. About Amazon — Amazon Nova guide (updated 2026-10-22). https://aboutamazon.com/news/aws/amazon-nova-foundation-models-guide — 2026-10-22
16. Stack Overflow, "The results of the 2026 Developer Survey are here!". https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/ — 2026-10-06
17. Stack Overflow Developer Survey 2026 — AI. https://survey.stackoverflow.co/2026/ai — 2026-10-06
18. Stack Overflow Developer Survey 2026 — AI tool usage data. https://survey.stackoverflow.co/2026/ai/data/ai-select — 2026-10-06
19. Stack Overflow Developer Survey 2026 — Technology (LLM providers). https://survey.stackoverflow.co/2026/technology — 2026-10-06
20. Virtualization Review, "Stack Overflow Survey: AWS Leads Cloud Usage, Azure and Google Nearly Tied". https://virtualizationreview.com/articles/2026/10/06/stack-overflow-survey-aws-leads-cloud-usage-azure-and-google-nearly-tied.aspx — 2026-10-06 (via search snippet)
21. Dipak Bhosale, "Stack Overflow 2026 survey: the AI coding agents devs use", Agentic Weekly. https://www.agenticweeklyhq.com/posts/stack-overflow-2026-survey-ai-coding-agents-what-developers-use — 2026-11-09
22. The Pragmatic Engineer, "AI tooling for software engineers in 2026". https://newsletter.pragmaticengineer.com/p/ai-tooling-2026 — 2026 (survey 27 Jan–17 Feb 2026; via search summary)
23. Gigazine, JetBrains Developer Ecosystem 2026 coding-agent adoption. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/ — 2026-08-24
24. @IT (ITmedia), "「毎日使う68%」 AIコーディングエージェントの現在地 … JetBrains調査". https://atmarkit.itmedia.co.jp/ait/articles/2609/21/news019.html — 2026-09-21
25. GitHub repository pages: anthropics/claude-code, openai/codex, google-gemini/gemini-cli, kirodotdev/Kiro, strands-agents/sdk-python, google/adk-python, langchain-ai/langgraph, crewAIInc/crewAI, openai/openai-agents-python, aws/bedrock-agentcore-sdk-python. https://github.com/ — accessed 2026-12-05
26. npm registry downloads API (last-month, 2026-11-04 to 2026-12-03). https://api.npmjs.org/downloads/point/last-month/@openai/codex (and other packages) — accessed 2026-12-05
27. pypistats.org recent downloads API. https://pypistats.org/api/packages/strands-agents/recent (and other packages) — accessed 2026-12-05
28. Visual Studio Marketplace item pages (GitHub.copilot, GitHub.copilot-chat, anthropic.claude-code, openai.chatgpt, Google.geminicodeassist, AmazonWebServices.amazon-q-vscode, saoudrizwan.claude-dev, kilocode.Kilo-Code, Google.gemini-cli-vscode-ide-companion, kiro.kiro-for-vscode). https://marketplace.visualstudio.com/items?itemName=AmazonWebServices.amazon-q-vscode (etc.) — accessed 2026-12-05
29. "Shared Kiro Crew Gives a Team One Coding Agent: What It Costs and Lacks", i10x.ai. https://i10x.ai/news/shared-kiro-crew-aws-team-coding-agent-memory-skills-costs — 2026-12-01
30. Kiro blog index. https://kiro.dev/blog/ — accessed 2026-12-05
31. AWS — Amazon Q Developer product page (IDE plugin end of support). https://aws.amazon.com/q/developer/ — accessed 2026-12-05
32. GitHub — kirodotdev/Kiro issues sorted by reactions. https://github.com/kirodotdev/Kiro/issues?q=is%3Aissue%20sort%3Areactions-%2B1-desc — accessed 2026-12-05
33. OpenRouter — Rankings. https://openrouter.ai/rankings — accessed 2026-12-05
34. OpenRouter — Apps. https://openrouter.ai/apps — accessed 2026-12-05
35. OpenRouter — Amazon Ergo 1.0 providers. https://openrouter.ai/amazon/ergo-1.0 — accessed 2026-12-05
36. Menlo Ventures, "2026: The State of Enterprise AI". https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/ — 2026-11-03
37. a16z, "How 100 Enterprise CIOs Are Building and Buying Gen AI in 2025". https://a16z.com/ai-enterprise-2025/ — 2025-06-10
38. Sheryl Estrada, "MIT report: 95% of generative AI pilots at companies are failing", Fortune. https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/ — 2025-08-18
39. Gartner press release, "Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027". https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027 — 2025-06-25 (fetch returned 403)
40. AWS — Amazon Bedrock AgentCore product page. https://aws.amazon.com/bedrock/agentcore/ — accessed 2026-12-05
41. AWS — Analyst reports; Gartner 2025 MQ for AI Application Development Platforms (AWS reprint landing page). https://aws.amazon.com/resources/analyst-reports/ ; https://pages.awscloud.com/GLOBAL-brand-awareness-content-download-25-gartner-ardm-ai-application-development-platforms-mq-learn.html — 2025
42. ITPro, "AWS re:Invent 2026: All the news, updates, and announcements" (live blog, Ross Kelly et al.). https://www.itpro.com/it-infrastructure/live/aws-re-invent-2026-all-the-news-updates-and-announcements-from-the-day-one-keynote — 2026-12-01/02
43. James M, "AWS re:Invent 2026: Announcement Tracker and Day-by-Day Keynote Guide". https://jamesm.blog/news/aws-reinvent-2026-announcements/ — accessed 2026-12-05
44. Abbas Jaffar Ali, "AWS re:Invent 2026: Key announcements from Matt Garman's keynote", tbreak. https://tbreak.com/aws-reinvent-2026-keynote-announcements-matt-garman/ — 2026-12-01, updated 2026-12-03
45. "re:Invent 2026 Developer Keynote Recap", manabi. https://www.getmanabi.ai/en/blog/reinvent-dev-keynote — 2026-12-01
46. Sloane Kali Faye, "AWS re:Invent takeaways: Provable security could unlock enterprise agents", SiliconANGLE. https://siliconangle.com/2026/12/04/aws-re-invent-takeaways-provable-security-could-unlock-agents-awsreinvent/ — 2026-12-04
47. Jonathan Anthony, "Agentic coding outruns the processes meant to govern it", SiliconANGLE. https://siliconangle.com/2026/12/04/agentic-coding-outruns-processes-meant-govern-it-awsreinvent/ — 2026-12-04
48. Jessica Lyons, "AWS presents a new way to rein in rogue agents", The Register. https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531 — 2026-12-01
49. Corey Quinn, "Amazon wants you to forget it killed its last office suite so you'll try its new office suite", The Register. https://www.theregister.com/saas/2026/11/30/amazon-wants-you-to-forget-it-killed-its-last-office-suite-so-youll-try-its-new-office-suite/5313451 — 2026-11-30
50. Thomas Claburn, "AWS will let you run Claude on-prem so you don't have to trust Anthropic with your data", The Register. https://www.theregister.com/ai-and-ml/2026/12/02/aws-will-let-you-run-claude-on-prem-so-you-dont-have-to-trust-anthropic-with-your-data/5314063 — 2026-12-02
51. Hacker News, "Amazon Ergo: A fast, cost-effective open-weights model" (1,824 points, 717 comments). https://news.ycombinator.com/item?id=50718402 — 2026-12-01
52. Hacker News front pages, 2026-11-30 to 2026-12-04. https://news.ycombinator.com/front?day=2026-12-01 (and adjacent days) — accessed 2026-12-05
53. Hacker News, "Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill)". https://news.ycombinator.com/item?id=50760520 — c. 2026-12-04
54. AWS, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region". https://aws.amazon.com/message/101925/ — October 2025
55. AWS — Post-Event Summaries index. https://aws.amazon.com/premiumsupport/technology/pes/ — accessed 2026-12-05
56. Google Cloud Service Health — incident ow5i3PPK96RduMcb1SsW (multiple products, 503s). https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW — 2025-06-12
57. Google Cloud Service Health — summary and incident 41E5S3mkTGDfkZuJZH5k (Vertex AI Gemini API). https://status.cloud.google.com/summary ; https://status.cloud.google.com/incidents/41E5S3mkTGDfkZuJZH5k — accessed 2026-12-05
58. Logicata, "31 Announcements from Matt Garman's AWS re:Invent 2026 Keynote". https://www.logicata.com/blog/31-announcements-aws-reinvent-2026-keynote/ — 2026-12-01
59. Alexander Smirnoff, "AWS re:Invent 2026 Data & AI Keynote: what was announced", AWS Builder Center (community). https://builder.aws.com/content/3MxF6Q3oUMigIelb03zsXYkaIxB/aws-reinvent-2026-data-and-ai-keynote-what-was-announced — 2026-12-03
60. Google Cloud blog, "Welcome to Gemini at Work 2026: Introducing the Gemini agent" (Thomas Kurian). https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026 — 2026-10-08
61. Google Cloud blog, "Expanding Google Antigravity for enterprise customers". https://cloud.google.com/blog/products/ai-machine-learning/expanding-google-antigravity-for-enterprise-customers — 2026-08-21
62. Google Cloud blog, "What Google Cloud announced in AI this month". https://cloud.google.com/blog/products/ai-machine-learning/what-google-cloud-announced-in-ai-this-month — 2026-11-03
63. Simon Willison's Weblog, December 2026 archive; Last Week in AWS blog index. https://simonwillison.net/2026/Dec/ ; https://www.lastweekinaws.com/blog/ — accessed 2026-12-05
