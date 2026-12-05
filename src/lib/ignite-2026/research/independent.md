# Independent evidence layer — Microsoft Ignite 2026 vs Google Cloud AI

Agent: `independent` · As of 2026-12-05 · Public sources only · Labels follow `SCHEMA.md` · Structured records: `independent.json` (IN-001 … IN-061).

Everything here is **INDEPENDENT** (third-party evaluation, survey, benchmark, journalist, analyst or developer
observation) unless it is marked otherwise. Vendor statements are labelled **MSFT-CLAIM**, **GOOGLE-CLAIM** or
**OTHER-CLAIM**. Figures computed here are labelled **ESTIMATE**, with the method shown.

**Method note.**
- **Reuse.** This brief reuses what the sibling re:Invent study already settled, citing its underlying URLs. That
  covers model leaderboards, developer surveys, registry counts, Google Cloud incidents and Menlo's spend shares.
  New work concentrates on the Microsoft side.
- **Search budget.** About 38 web searches were used, plus direct fetches. Gartner, Reuters, Bloomberg and Reddit
  originals were blocked or paywalled; where so, they are cited through syndication or press summaries and the
  confidence is lowered.
- **Hacker News.** HN data comes from the public Algolia API: stories since 2026-11-10 with more than 60 points.
- **Model names.** GPT-6.x, Gemini 4, Claude Fable/Opus 5.5 and MAI Code 2 are named as the leaderboards list them
  on 2026-12-05.

---

## Evidence balance at a glance

| Favours Microsoft | Favours Google | Cuts against both, or favours third parties |
|---|---|---|
| Copilot is approved or in use at **73% of US firms with 5,000+ staff**, against 47% for Gemini and 44% for ChatGPT (Morning Consult, Jul 2026, n=500 in that segment) [15] | Gemini is the most common AI platform **across all US businesses**: 55%, against 48% for ChatGPT and 45% for Copilot [15] | Developers pick tools by model lab. Claude Code is used by 65.5% of AI-tool users, against 58.7% for GitHub Copilot (SO 2026). JetBrains shows Copilot falling from 29% to 21% at work [19][21] |
| Morgan Stanley's CIO survey calls Microsoft the "clearest public beneficiary" of incremental GenAI spend. Google ranks behind LLM labs, Amazon and Salesforce [14] | No MAI or Phi model has an Artificial Analysis index score. The AA top 10 is all Anthropic, OpenAI and Google [29] | Gartner (2025): only 5% of organisations that finished Copilot pilots were moving to larger deployment [10] |
| UK DWP and HMRC evaluations measured time savings: 19 min/day, and 2–3% of the working week. Satisfaction was high, and HMRC estimates ~£50m a year net at 50k licences [5][6] | Forrester AI Platforms Wave, Q3 2026: Google is a Leader with the top Strategy score. Microsoft's placement is not public [39][40] | UK DBT: "did not find evidence that time savings have led to improved productivity" [1] |
| Gartner's 2025 MQ for AI Application Development Platforms names Microsoft a **Leader**, alongside Google, AWS and IBM [35] | Microsoft 365 suffered a **~24-hour global outage (12–13 Nov 2026)**, and Azure Front Door ~8–9 h (Oct 2025). No Google incident of that length in 2025–26 was found [42][46][48][51] | Three one-click or zero-click data-exfiltration chains have hit Copilot since June 2025 (EchoLeak, Reprompt, SearchLeak). All were fixed, and none was exploited in the wild [53][54] |
| GitHub Copilot has by far the largest VS Code install base: 75M, against 31.7M for Claude Code and 5.8M for Gemini Code Assist [23] | Azure faces a proposed UK SMS designation and EU DMA gatekeeper proceedings for cloud. Google Cloud faces neither [59][62][63] | Google has its own trust signal: a Vertex budget alert fired 10 h late on a $76k bill (HN, 602 points) [52]. Google's enterprise LLM API share fell from 21% to 9% (Menlo, an Anthropic investor) [79] |
| MAI-Code-2.1 ranks #13 on Arena WebDev (AutoEval, provisional), above Gemini 4 Hydrogen [30] | Microsoft stopped disclosing Copilot seats in Oct 2026. Kurian claimed >100M "knowledge work" seats the same day (GOOGLE-CLAIM, different scope) [11] | Cursor (>$2B ARR by Feb 2026) and Claude Code (~$2.5B run-rate, OTHER-CLAIM) are capturing coding spend outside both hyperscalers [26][27] |

---

## 1. Microsoft 365 Copilot: adoption and value

### 1.1 Public-sector evaluations (the best controlled evidence available)

| Evaluation | Fieldwork / sample | Headline finding | Weaknesses | Src |
|---|---|---|---|---|
| **UK DBT** (published Sep 2025) | Oct 2024–Mar 2025; ~1,000 licences; control group | 72% satisfied. Time savings were real for drafting and writing, but some tasks took longer. **No evidence of improved productivity.** Helped neurodiverse staff and non-native speakers | Productivity was not the main aim; value-for-money work was "ongoing" | [1][2] |
| **UK GDS cross-government** (Jun 2025) | 30 Sep–31 Dec 2024; ~20,000 civil servants | 26 min/day saved, self-reported | No control group | [3][4] |
| **UK DWP** (published 2026-01-29) | Oct 2024–Mar 2025; 3,549 licences. Treatment n=1,716 against a stratified comparison n=2,535 | **19 min/day** (95% CI 17–22; unadjusted 10). Job satisfaction +0.56 and work quality +0.49 on 7-point scales | Self-selected licensees "may lead to an overestimation". No cost or VfM analysis | [5] |
| **UK HMRC Phase 3** (published 2026-07-09) | Sep–Dec 2024; 3,000 random + 500 directed licences; survey n=1,364 | **2–3% of the working week** (~60 min/week per FTE) after a ~20% haircut. 83% used it; satisfaction 7.1/10; 61% would be disappointed to lose it. **~£50m a year net benefit** estimated at 50k licences | No cost figures. 46% of non-users cited security or privacy concerns | [6] |
| **Australian Treasury** (published 2025-02-11) | 14 weeks in 2024; 218 volunteers | Less useful than expected; most used it ≤2–3×/week; "not appropriate for more complex tasks, mostly due to the limitations of the product itself". **Break-even ≈13 min/week** for mid-level staff | Small volunteer sample; stale | [7][8] |
| **Australian DTA whole-of-government** (Oct 2024) | Jan–Jun 2024 | 77% optimistic at the end; about one in three used it daily; integration gaps with non-Microsoft apps | Stale; pre-agent product | [9] |

**Reading (INDEPENDENT synthesis, confidence M).**
- **Where the studies agree.** All six report the same pattern: modest self-reported time savings (10–26 min/day,
  or ~12 min/day at HMRC), high satisfaction, and **no measured productivity or cost-benefit result**.
- **Fair to Microsoft (ESTIMATE).** Treasury's break-even is about 13 min/week. HMRC's ~60 min/week clears that
  ~4.5×, and DWP's 19 min/day clears it ~7×. The salary bases differ across countries, so this is an order-of-magnitude
  check only.
- **What is still unproven** is whether saved time becomes output, which is DBT's finding. Every one of these
  studies predates Copilot agents, Cowork and the 2026 model upgrades.
- **Commercial follow-through.** The most positive UK evaluator, HMRC, bought >15,000 seats (MSFT-CLAIM on the
  FY26 Q1 call). That suggests positive evaluations can convert to purchases.

### 1.2 Surveys, disclosure and preference

- **Gartner, 2025 M365 & Copilot survey** (n=187 IT leaders; reported 2025-06-26) [10]:
  - 40% were piloting and 19% planned to.
  - Of those that had finished pilots, only **5%** were moving to larger deployment in 2025.
  - About half of 127 adopters rated Copilot "some value, shows promise".
  - Analyst Dan Wilson called ROI "quite challenging". He also noted that Microsoft's default adoption metric is
    "one use for 28 days".
  - Gartner's 2026 survey and "Assessing Impact and Value in 2026" exist but are paywalled (see Gaps).
- **Seat disclosure stopped.**
  - Paid seats were disclosed as 15M (Jan 2026), >20M (Apr 2026) and >30M (Jul 2026) (MSFT-CLAIM).
  - On 2026-10-28 Amy Hood said: "We did not disclose ... an update on the Copilot number this quarter." Management
    pointed instead to usage multiples with no base: daily users up about 50% QoQ and more than 5× YoY [11][12].
  - Forrester's J.P. Gownder had called 15M "disappointing uptake". Directions on Microsoft (Lane Shelton) said E7's
    $99 is "only the down payment" [11].
  - **ESTIMATE:** CNBC put 15M at about 3% of commercial seats, which implies a base of ~500M. On that base, 30M is
    **about 6% paid penetration**.
  - **HYPOTHESIS:** the halt reflects Microsoft's shift to "per-seat-plus-consumption" metrics, a deceleration, or
    both. No public evidence distinguishes them.
- **Breadth versus depth: Morning Consult** (21–24 Jul 2026; 3,003 US decision makers; ±4 pts per enterprise
  segment; self-published, with no sponsor named) [15]:

  | Platform approved or in use | 5,000+ staff | 1,000–4,999 | All businesses |
  |---|---|---|---|
  | Microsoft Copilot | **73%** | **82%** | 45% |
  | Google Gemini | 47% | 74% | **55%** |
  | ChatGPT / Enterprise | 44% | 72% | 48% |
  | Claude | 20% | n/r | n/r |

  - Only **27%** of 5,000+ firms have a single primary platform, and **36%** expect to replace a primary platform
    within 12 months.
  - "Copilot" probably includes free Copilot Chat, so this measures distribution, not paid depth.
  - INDEPENDENT, H. This is the strongest independent evidence of Microsoft's large-enterprise distribution lead,
    and of Google's breadth among smaller firms.
- **Employee preference.**
  - Bloomberg (2025-06-24) reported that Amgen bought 20,000 Copilot seats but that staff still gravitated to ChatGPT
    13 months later [13]. This is anecdotal; no 2026 dataset on swaps from Copilot to ChatGPT Enterprise was found.
  - A Google-commissioned study (Hypothesis Group, Jan 2026) has 54% of Gemini users rating its ROI high, against 39%
    for Copilot users [16]. That is **GOOGLE-CLAIM**, the mirror image of Microsoft-commissioned TEI and GigaOm
    studies.
- **CIO intent.** Morgan Stanley's Q2 2026 CIO survey (fieldwork 8 May–8 Jun 2026) [14]:
  - Microsoft is "the clearest public beneficiary" of incremental GenAI spend. The next group, in order, is LLM
    providers, then Amazon, Salesforce and **Google**.
  - 62% of CIOs expect higher Azure spend (57% a year earlier), and 65% expect higher M365 spend (55%).
  - The sample size is not published in the coverage. Confidence M.
- **Admin friction.**
  - Microsoft paused forced installs of the M365 Copilot app after admins complained, then resumed them [17].
  - From 15 Apr 2026, unlicensed Copilot Chat users lost direct Copilot access inside Office apps [18].
  - Confidence M (dates come from secondary coverage).

---

## 2. Developer tools

- **Survey shares**, reused from the re:Invent study (INDEPENDENT, H/M):
  - **Stack Overflow 2026** (published 2026-10-06; AI-tool users n=12,255): Claude Code 65.5%, GitHub Copilot 58.7%.
    For LLM providers, Microsoft is used by 26.4%, against Google 54.5%, OpenAI 74.3% and Anthropic 74.6% [19][20].
  - **JetBrains 2026** (May–Jul; 15k+ developers): Claude Code 39%, GitHub Copilot **21% (down from 29%)**,
    Codex 16%, Antigravity 15% (possibly India-only), Cursor 12% [21].
  - **Pragmatic Engineer** (Jan–Feb 2026; ~1,000 readers): "most loved" Claude Code 46%, Cursor 19%, Copilot 9% [22].
- **Install base still favours Microsoft** [23]:
  - VS Code installs: GitHub Copilot 75.0M and Copilot Chat 79.6M, against Claude Code 31.7M, Codex 17.5M and
    Gemini Code Assist 5.83M.
  - These are cumulative and include bundled installs. Momentum indicators point the other way: 30-day npm downloads
    are Claude Code 71M, Codex 117M and the Copilot CLI 7.8M.
- **Pricing backlash.**
  - GitHub moved every Copilot plan to usage-based "AI Credits" on **2026-06-01**.
  - Developers reported a month's credits gone in hours, and some reported increases of up to 100× [24][25].
  - In the Ignite HN thread, one team said it had cancelled because it was "hard to even justify the 19,- dollar
    tier" [77].
  - No cancellation data exists. Confidence M.
- **Competitor revenue.**
  - Cursor passed **$2B ARR in Feb 2026** (Bloomberg) and reportedly >$4B by June [26][27].
  - Anthropic reports Claude Code at ~$2.5B run-rate (OTHER-CLAIM) [27].
  - Microsoft does not disclose GitHub Copilot revenue. It claims 50M users and 4.7M paid (MSFT-CLAIM; see
    `msft-strategy`).
- **Microsoft's own tool choice.** There are reports that Microsoft told its Experiences and Devices engineers to
  drop most internal Claude Code licences by 2026-06-30, for cost reasons, and move to the Copilot CLI [28].
  Secondary source; confidence L.
- **Google comparison.**
  - Gemini Code Assist and Gemini CLI have far smaller measurable footprints than GitHub Copilot.
  - Antigravity's 15% (JetBrains) is the only survey signal for a Google coding tool. Neither hyperscaler's
    first-party agent leads any developer survey (HYPOTHESIS, consistent with [19][21][22]).

---

## 3. Models: independent rankings

- **Artificial Analysis Intelligence Index** (accessed 2026-12-05) [29]:
  - **Top 10:** Claude Fable 5.2 Max 65; GPT-6.2 Astra Max 62; **Gemini 4 Neon 62**; **Gemini 4 Carbon 60**; Claude
    Opus 5.5 59; GPT-6.2 Sol 57; Sonnet 5.5 55; Gemini 4 Hydrogen 54; GPT-6.1 Terra 51; Gemini 4 Argon 51.
  - **No MAI or Microsoft-\* model has an index score.** Phi-4 variants are listed without scores.
  - An HN commenter asked, "Why are these new models not on Artificial Analysis?" [76].
  - **Implication (INDEPENDENT, H):** Microsoft's frontier position on the AA index rests entirely on OpenAI models
    (and on Anthropic models it resells). Google's rests on its own.
- **MAI Code 2 / 2.1, the only independent signals found:**
  - **Arena WebDev** (AutoEval, provisional, no CI) [30]: MAI-Code-2.1 scores **1,717, rank #13**, which makes
    Microsoft AI the 6th lab on the board. It beats Gemini 4 Hydrogen (xHigh) and Kimi K3.1 Pro and trails Claude
    Fable 5.2 (1,822) by 105 points. An earlier MAI Code 2 build scored 1,742, against 1,816 for Opus 5.5.
  - **Audit of Microsoft's "96% of Opus 5.5 at 5% of the price" claim** [31]:
    - Three of the four benchmarks ran on Microsoft's internal MSBench.
    - "5%" uses a 50% launch promotion that ends 2027-05-17. At list price MAI Code 2 costs **~10% of Opus per task**
      and **~81% of GPT-6.1 Sol**, not the claimed 40%.
    - It trails Opus on SWE Atlas (43.1% against 57.5%).
    - Opus was run at max effort, and the parameter specifications are inconsistent.
    - Confidence M; the arithmetic can be checked against Microsoft's own price list.
  - **One developer's replay test** (6 changes × 20 runs) [31]:
    - All tests passed in 8 of 20 MAI runs, against 13 for Opus 5.5 and 11 each for Sonnet 5.5 and GPT-6.1 Sol.
    - MAI "broke an old test" in 5 runs, against 0 for Opus.
    - Total cost was $5.29 at promotional prices, against $38.45 for Opus.
    - Confidence L.
  - **BenchLM** lists 0 independent runs [32].
  - **Copilot Fusion's** "above Opus 5.5 on Terminal-Bench at under half the cost" is **MSFT-CLAIM**. No independent
    run was found [72].
  - **Developer reception on HN** [76][77] was mixed but engaged:
    - Positive: "quite good for my usual work … on par with Opus or Sol".
    - Critical: comparisons called "useless", and "no Pricing page … nor way to create API keys".
- **Same model, different cloud** (AA provider pages, updated ~2026-11-26; INDEPENDENT, M) [33][34]:

  | Model (max effort) | Azure: $/task · min/task · first answer token | Google: $/task · min/task · first answer token | AA headline listing |
  |---|---|---|---|
  | Claude Opus 5.5 | $11.43 · 25.0 · 327 s | $11.79 · 25.2 · 320 s | $10.04 · 25.5 · 325 s |
  | Claude Sonnet 5.5 | $8.91 · 30.8 · 246 s | $14.47 · 31.4 · 234 s | $10.02 · 32.1 · 234 s |

  - Speed is effectively identical across the two clouds.
  - The per-task cost gaps reflect token-count variance between runs as much as list price.
  - **GPT-6.2 had no Azure row on AA at access time.**
  - On Google, Gemini 4 Argon (high) took 38.1 min/task on Vertex against 25.5 min on AI Studio.

---

## 4. Analyst positioning (public summaries only)

| Report | Microsoft | Google | Basis |
|---|---|---|---|
| Gartner MQ, AI Application Development Platforms (2025-11-17) | **Leader**. Furthest on Vision, per Microsoft's own claim | **Leader** | Vendor reprints, plus Visual Studio Magazine [35][36][37] (FACT, H) |
| Same MQ, 2026 edition (abstract dated 2026-11-03) | Covered | Covered | Placements not public (gap) |
| Gartner MQ, Strategic Cloud Platform Services 2023–2026 | Leader (MSFT-CLAIM) | Not re-verified for 2026 | [38] |
| Forrester Wave, AI Platforms, Q3 2026 (2026-08-10; 15 vendors) | Evaluated; **placement not found** | **Leader**, with the highest Strategy score | Forrester blog; Google reprint [39][40] (M) |
| Forrester Wave, Public Cloud Platforms, Q3 2026 | Leader | Leader, with the top "current offering" score | Vendor blogs [38][41] (M) |

Forrester's framing: "Agentic AI has redefined the category". Frontier labs get a separate Wave in Q1 2027 [39].
Placements in the Gartner MQs for Data Science & ML Platforms, Conversational AI, Data Integration, Analytics & BI,
and SIEM were **not verified** (see Gaps).

---

## 5. Reliability and security

### 5.1 Outages

- **Microsoft 365, 12–13 Nov 2026, ~24 h** (FACT, H) [42][43][44][45][46]:
  - **Scope:** Exchange Online, Outlook, Teams, SharePoint, Copilot and Defender. The outage started at 18:26 GMT on
    12 Nov, and Microsoft still could not fully restore service after more than 13 h.
  - **Cause, per EVP Charles Lamanna** [42]:
    - A latent defect in a fix for M365 networking gateway servers. It first shipped in a July 2026 update, and load
      testing missed it.
    - Teams had failed over to the same gateway about 15 h earlier, adding load.
    - About 14% of gateway capacity was already out.
    - "In less than two hours, the previously unknown defect was encountered across our fleet … more than 80% of
      servers were unresponsive."
  - **Code Red (Reuters, 2026-11-24)** [46]:
    - Microsoft declared a "Code Red" and set a target to resolve future worldwide failures **within an hour**. This
      is an internal target, not an SLA.
    - An urgent fix took 5–6 days to reach every region.
    - Responders exchanged ~11,000 messages across 11 Teams chats in a "fog of war".
  - **Dependency concern** [45]: UK MP Dame Chi Onwurah said the outage shows "the lack of resilience in the UK's
    digital infrastructure".
- **Azure Front Door, 29–30 Oct 2025, ~8–9 h** (FACT, H) [48][49][50]:
  - **Cause:** "An inadvertent tenant configuration change", plus a defect that let deployments "bypass safety
    validations".
  - **Impact:** Microsoft 365, Entra sign-in, the Azure Portal, Xbox and thousands of customer sites.
  - **Pattern:** it followed an earlier AFD incident on 9 Oct 2025, and came nine days after the AWS us-east-1 outage.
- **Google, for symmetry** (FACT, H; reused) [51][52]:
  - **12 Jun 2025:** a global Service Control crash loop with ~3 h of core impact, hitting Vertex/Gemini API and
    Workspace.
  - **27 Feb 2026:** the Vertex Gemini API global endpoint had elevated errors for 1 h 58 min.
  - **Aug–Oct 2026:** regional incidents.
  - **No Google incident of comparable duration in 2025–26 was found.**
  - Google's live trust issue is **spend controls**: a 10-hour-late Vertex budget alert on a $76k bill (HN, 602 points,
    2026-12-04).

### 5.2 Security

- **Copilot exfiltration chains (FACT, H)** [53][54][55]:

  | Disclosure | Finder | Product | Severity | Fix |
  |---|---|---|---|---|
  | **EchoLeak**, CVE-2025-32711 (Jun 2025) | Aim Security | M365 Copilot (zero-click) | CVSS 9.3 | Server-side |
  | **Reprompt** (Jan 2026) | Varonis | Copilot Personal | — | Jan 2026 Patch Tuesday |
  | **SearchLeak**, CVE-2026-42824 (Jun 2026) | Varonis | M365 Copilot Enterprise Search | Microsoft "critical"; CVSS 6.5 | Server-side; no exploitation seen |
  | **CoSnitch**, CVE-2026-24301 | Varonis | Copilot Personal | CVSS 8.8 | Fixed 2026-08-18 (M) |

  - Each chain was patched quickly, and none was exploited in the wild.
  - **Fair reading:** the cadence shows that agentic assistants grounded in enterprise data are a durable attack
    surface. Google's equivalent products (Gemini in Workspace, Gemini Enterprise) were not audited in this brief, so
    no comparative claim is made.
- **SharePoint "ToolShell"** (CVE-2025-53770 and related; FACT, H) [56][57]:
  - Exploitation began around **7 Jul 2025**, and CISA added it to the KEV catalogue on 20 Jul.
  - Microsoft attributed the activity to Linen Typhoon, Violet Typhoon and Storm-2603 (ransomware).
  - **400+ servers** were compromised, including US government victims.
  - It affected on-premises SharePoint only.
- **Secure Future Initiative.**
  - The July 2026 report says 3 of 18 objectives reached target state and gives 99.97% phishing-resistant MFA coverage
    (MSFT-CLAIM) [58].
  - **No independent 2025–26 assessment was found.** The counter-evidence above (Copilot chains, ToolShell, an outage
    caused by a defect that passed load testing) is the closest independent check.

---

## 6. Regulatory and competition

- **UK CMA** (FACT, H) [59][60]:
  - **July 2025:** the cloud market investigation's final decision found Microsoft licensing reduces competition in
    cloud.
  - **2026-03-31:** a package of actions, including an SMS investigation into Microsoft's business-software ecosystem
    and egress and interoperability steps by Microsoft and AWS.
  - **2026-05-14:** the SMS investigation was launched.
  - **2026-10-16:** the CMA **proposed SMS designation**.
  - **2027-02-13:** the statutory deadline for the final decision.
  - Google is a complainant-side beneficiary, not a subject.
- **EU** (FACT, H) [61][62][63][64]:
  - **2025-09-12:** the Commission accepted Microsoft's **Teams commitments**, with no fine. They require suites
    without Teams at a lower price, and interoperability and data portability for 10 years.
  - **2025-11-18:** the Commission opened **DMA market investigations** into whether **AWS and Azure** are cloud
    gatekeepers.
  - **2026-06-25:** it preliminarily found both should be designated. Final decisions are still pending.
  - **2025-11-28:** Google withdrew its 2024 complaint about Microsoft licensing, deferring to the DMA process.
- **US FTC** (INDEPENDENT, M) [65][66]:
  - The broad Microsoft investigation dates from Nov 2024.
  - In Feb 2026 Bloomberg reported civil investigative demands to rivals covering cloud licensing, Copilot/AI bundling,
    and whether the OpenAI relationship is an undisclosed merger.
  - No enforcement action had been taken as of 2026-12-05.
- **Symmetry.**
  - **Google Cloud** faces no cloud-specific DMA or CMA action in this period. Alphabet's exposure is in search and
    ad tech, which is outside this brief.
  - **Wiz** cleared US and EU review unconditionally (reused from `ledger-google`).
  - **HYPOTHESIS:** regulatory pressure on Microsoft licensing, egress and bundling is a medium-term tailwind for
    Google Cloud's multicloud pitch. Remedies are not due before 2027.

---

## 7. Investor and analyst commentary

- **OpenAI concentration (FACT, H)** [67]:
  - FY26 Q2 RPO was $625B, about **45% of it from OpenAI**.
  - Capex was >$37.5B, about two-thirds of it short-lived assets.
  - Shares fell ~6% after hours on 2026-01-28.
  - Hood: "Much of that risk … isn't there."
  - For the full RPO and capex series, see `msft-strategy`, which settles them from the filings.
- **Sell-side skepticism** (INDEPENDENT, M) [68][69][70]:
  - Melius (Ben Reitzes) downgraded to Hold on 2026-02-09 with a $430 target. He argued Anthropic's Cowork could force
    Microsoft to "give Copilot away".
  - Stifel cut to Hold, moving its target from $540 to $392, and expects gross margin to fall to ~63% from ~67%.
  - At the trough the stock was about a third below its high, its worst drawdown since 2008. Even so, 33 of 36
    analysts still rated it Buy.
- **Recovery signal** (M) [12][14]: after FY27 Q1 (Azure +48%, RPO $677B, +73%), the stock rose ~3% to about $550.
  Morgan Stanley's CIO data is the strongest independent bull case.
- **Not accessed:** Stratechery, The Information and paywalled SemiAnalysis.

---

## 8. Ignite 2026 (17–20 Nov) reactions

**Analysts and press**
- **Forrester** (Gardner and Nost, 2026-11-24) [71]: "A promise to do better".
  - Customers were confused about whether they "needed to purchase all four products" in Microsoft IQ.
  - Most see the "frontier" as "aspirational and not currently achievable".
  - Attendees are increasingly worried about reliability.
  - The Salesforce tie-up is "overdue", and multiplayer Copilot "will take time to bear fruit".
  - Positive notes: the transparency initiative and Agent 365 observability were "welcome".
- **The Register** (Claburn, 2026-11-17) [72]:
  - Nadella opened with the outage ("we have work to do") and pitched "Copilot is the new operating system for work".
  - Trust "remains missing in action".
  - The human-centred message is a "tough sell" after buyout offers to 60,000 employees.
- **Constellation** (Dignan) [73]: context is the moat ("Models are a commodity … the value is in the context"), but
  "It remains to be seen whether Copilot becomes the linchpin."
- **Reworked** (Barry) [74]:
  - Usage charges for "free-to-try" Office-in-Copilot features "could strain budgets".
  - Autopilot and Workspaces are early-access only.
  - Microsoft's "84% cheaper than Claude" GigaOm comparison and its "~80% of the Fortune 500 use Cowork" figure are
    unverified (MSFT-CLAIM).
- **GeekWire** [75]: the removal of the M365 prerequisite for Copilot was not mentioned on stage.

**Developer community** (Hacker News, via the Algolia API; stories since 10 Nov with >60 points) [47][76][77]

| Story | Date | Points / comments |
|---|---|---|
| Service degradation on Microsoft 365 | 11-12 | **1,176 / 998** |
| Stalwart is now a drop-in replacement for Microsoft Exchange | 11-23 | 722 / 352 |
| How the European Commission rolled out Matrix to 40k+ staff | 11-19 | 719 / 372 |
| M365 outage leads to chlorine gas poisoning of 15 hotel guests (WDR) | 11-15 | 649 / 284 |
| **Seven new models at scalable price-performance** (microsoft.ai, Ignite) | 11-18 | **607 / 379** |
| Outlook/365 still down after 12 hours | 11-13 | 472 / 311 |
| The Register: outage blamed on defect from July fix | 11-16 | 450 / 356 |
| **MAI Code 2 and Code 2 Flash** | 11-17 | **422 / 172** |
| Reuters: Microsoft declares "Code Red" | 11-24 | 260 / 246 |
| Show HN: ExitPath, ways out of Slack, Notion and Microsoft 365 | 11-18 | 253 / 94 |

- **Reading (INDEPENDENT, M).**
  - The outage, not Ignite, dominated developer attention.
  - Microsoft's model launches did resonate. Compare re:Invent 2026: Amazon Ergo drew 1,824 points, and no AWS coding
    launch reached the front page (re:Invent study).
  - **No Copilot, E7, Agent 365 or Microsoft IQ story reached 60 points.** This was rechecked with ten further
    product-name queries; none of them matched an Ignite story above 40 points.
  - "Exit Microsoft" and sovereignty stories trended in the same week.
  - **Google comparison in the same window:** "Advancing science and engineering with Antigravity's /teamwork" drew
    215 points (2026-11-14) [47].
- **Sample bias.** HN skews toward developers, start-ups and Europe, and is structurally sceptical of Microsoft. M365
  buyers and admins are under-represented.
- **Reddit** (r/sysadmin, r/microsoft365) could not be fetched (see Gaps).

---

## 9. What this means (HYPOTHESIS, for the synthesis)

1. **Microsoft's moat is distribution, not model leadership.**
   - Evidence: 73% presence at 5,000+ firms [15], CIO spend intent [14], and GitHub's install base [23].
   - Independent benchmarks show no MAI model at the frontier [29][30][31].
   - Google leads on first-party models but trails on enterprise distribution in the largest firms.
2. **Copilot's value case is "time saved, productivity unproven".**
   - Public-sector evaluations support licence break-even on self-reported time [5][6][7]. They do not support
     measurable output gains [1].
   - Microsoft's halt on seat disclosure removes the main external adoption metric [11].
3. **Trust and reliability became Microsoft's Ignite narrative.**
   - The ~24 h M365 outage, the AFD outage, three Copilot exfiltration chains and ToolShell give Google a concrete,
     sourced resilience contrast.
   - Google's own spend-control incident [52] and its falling API share [79] limit how hard Google can press the point.
4. **The regulatory overhang falls on Azure, not Google Cloud** [59][62]. Remedies are due from 2027.

---

## 10. Gaps (detail in JSON)

- **Paywalled or blocked:**
  - Gartner's 2026 Copilot survey; the placements in the 2026 AI App Dev MQ; Microsoft's place in the Forrester AI
    Platforms Q3 2026 Wave.
  - MQs and Waves for DSML, Conversational AI, Data Integration, BI and SIEM.
- **Not retrieved:**
  - UBS and Jefferies CIO surveys.
  - Reddit threads.
  - Directions on Microsoft's Ignite analysis, Stratechery, The Information and The Ken.
- **No independent benchmarks** of MAI Code 2, Fusion or Phi on AA, SWE-bench, Terminal-Bench or tau-bench.
- **No independent SFI assessment.**
- **No named 2026 enterprise Copilot cancellation.**
- **Not systematically checked:** Azure OpenAI/Foundry-specific outages, and Google Workspace's incident history.
- **Not reviewed:** Microsoft-commissioned TEI and GigaOm studies. They would count as MSFT-CLAIM by construction.

---

## Sources

1. UK DBT, "Microsoft 365 Copilot pilot: DBT evaluation report". https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report — 2025-09 (PDF: https://assets.publishing.service.gov.uk/media/68adbe409e1cebdd2c96a19d/dbt-microsoft-365-copilot-evaluation.pdf)
2. The Register, "UK government trial of M365 Copilot finds no clear productivity boost". https://www.theregister.com/2025/09/04/m365_copilot_uk_government — 2025-09-04
3. GDS, "Microsoft 365 Copilot experiment: cross-government findings report". https://www.gov.uk/government/publications/microsoft-365-copilot-experiment-cross-government-findings-report — 2025-06
4. The Register, "What will UK government workers do with an extra 26 minutes a day?". https://www.theregister.com/2025/06/03/uk_government_study_ai_time_savings — 2025-06-03
5. DWP, "An evaluation of DWP's Microsoft 365 Copilot trial". https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial/an-evaluation-of-dwps-microsoft-365-copilot-trial — 2026-01-29
6. HMRC, "Evaluating the impact of Microsoft Copilot in HMRC" (Phase 3). https://www.gov.uk/government/publications/evaluation-report-phase-3-trial-of-microsoft-copilot/evaluating-the-impact-of-microsoft-copilot-in-hmrc — 2026-07-09
7. Australian Treasury / Australian Centre for Evaluation, "Evaluation of a trial of generative AI (Copilot) in The Treasury". https://evaluation.treasury.gov.au/publications/evaluation-generative-artificial-intelligence — 2025-02-11 (stale; historical)
8. Simon Sharwood, "After Copilot trial, government staff rated Microsoft's AI less useful than expected", The Register. https://www.theregister.com/2025/02/12/australian_treasury_copilot_pilot_assessment — 2025-02-12
9. Digital Transformation Agency, "Evaluation of the whole-of-government trial of Microsoft 365 Copilot". https://www.digital.gov.au/initiatives/copilot-trial — 2024-10 (stale; historical)
10. Techpartner.news, "Gartner: Microsoft Copilot hype offset by ROI and readiness realities". https://www.techpartner.news/news/gartner-microsoft-copilot-hype-offset-by-roi-and-readiness%20realities-618118 — 2025-06-26
11. Marcus Law, "Microsoft Q1: Copilot usage jumps, seat count goes missing", UC Today. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing — 2026-10-29
12. CRN Asia, "Microsoft Q1 Earnings: CEO Nadella Touts AI Consumption, Usage-Based Billing Growth". https://www.crnasia.com/news-network/2026/microsoft-q1-earnings-ceo-nadella-touts-ai-consumption-usage-based-billing-growth — 2026-10-29
13. Bloomberg, "ChatGPT Wows Office Workers. That's a Problem for Microsoft". https://www.bloomberg.com/news/articles/2025-06-24/chatgpt-vs-copilot-inside-the-openai-and-microsoft-rivalry — 2025-06-24 (paywalled; via TechRadar/Tom's Guide summaries)
14. Sam Boughedda, "Morgan Stanley's Q2 CIO survey shows these names are winning the race", Investing.com. https://www.investing.com/news/stock-market-news/morgan-stanleys-q2-cio-survey-shows-these-names-are-winning-the-race-4795684 — 2026-07-16
15. Nick Laughlin, "The State of Enterprise AI: Budgets Are Growing & Platform Lineups Remain in Flux", Morning Consult. https://morningconsult.com/articles/state-of-enterprise-ai — 2026-08-03
16. Google / Hypothesis Group, "Google Workspace vs Microsoft 365 AI report" (vendor-commissioned). https://services.google.com/fh/files/misc/gws_v_m365_ai_report_jan2026.pdf — 2026-01
17. The Register, "Microsoft 365 pauses Copilot creep after admins cry foul". https://www.theregister.com/2026/03/18/automatic_deployment_copilot/ — 2026-03-18; PCWorld, "Microsoft is force-installing M365 Copilot again after a brief pause". https://pcworld.com/article/3160796/microsoft-is-force-installing-m365-copilot-again-after-a-brief-pause.html — 2026
18. Windows Central, "Microsoft 365 is paywalling most of Copilot in Office apps". https://www.windowscentral.com/microsoft/microsoft-office/microsoft-365-is-paywalling-most-of-copilot-in-office-apps-whats-changing — 2026
19. Stack Overflow Developer Survey 2026, Technology. https://survey.stackoverflow.co/2026/technology — 2026-10-06 (via re:Invent study)
20. Dipak Bhosale, "Stack Overflow 2026 survey: the AI coding agents devs use", Agentic Weekly. https://www.agenticweeklyhq.com/posts/stack-overflow-2026-survey-ai-coding-agents-what-developers-use — 2026-11-09
21. Gigazine, JetBrains Developer Ecosystem 2026 coding-agent adoption. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/ — 2026-08-24
22. The Pragmatic Engineer, "AI tooling for software engineers in 2026". https://newsletter.pragmaticengineer.com/p/ai-tooling-2026 — 2026
23. Visual Studio Marketplace (GitHub.copilot, GitHub.copilot-chat, anthropic.claude-code, Google.geminicodeassist) and npm downloads API, as collected in the re:Invent study. https://marketplace.visualstudio.com/items?itemName=GitHub.copilot ; https://api.npmjs.org/downloads/point/last-month/@github/copilot — accessed 2026-12-05
24. The Register, "GitHub Copilot users threaten exit as metered billing kicks in". https://www.theregister.com/ai-and-ml/2026/06/02/github-copilot-users-threaten-exit-as-metered-billing-kicks-in/5249826 — 2026-06-02
25. Visual Studio Magazine, "Copilot billing shock hits developers". https://visualstudiomagazine.com/articles/2026/06/04/copilot-billing-shock-hits-developers.aspx — 2026-06-04; Tom's Hardware, up to 100-fold price hikes. https://www.tomshardware.com/tech-industry/artificial-intelligence/github-copilot-customers-suffer-from-sticker-shock-as-microsoft-switches-to-usage-based-pricing-customers-report-up-to-100-fold-price-hikes — 2026-06
26. Bloomberg, "AI Coding Startup Cursor Hits $2 Billion Annual Sales Rate". https://www.bloomberg.com/news/articles/2026-03-02/cursor-recurring-revenue-doubles-in-three-months-to-2-billion — 2026-03-02
27. TechCrunch, "Cursor has reportedly surpassed $2B in annualized revenue". https://techcrunch.com/2026/03/02/cursor-has-reportedly-surpassed-2b-in-annualized-revenue — 2026-03-02
28. People Matters, "Microsoft cancels Claude Code licences after engineers use it too much". https://www.peoplematters.in/news/ai-and-emerging-tech/microsoft-cancels-claude-code-licences-after-engineers-use-it-too-much-49918 — 2026
29. Artificial Analysis, LLM Leaderboard. https://artificialanalysis.ai/leaderboards/models — accessed 2026-12-05
30. AlphaSignal, "Microsoft's MAI-Code-2.1 hits Arena's top 13 at 5% of Claude's price". https://alphasignal.ai/news/microsoft-s-mai-code-2-1-hits-arena-s-top-13-at-5-of-claude-s-price — 2026-11-25
31. Botmonster, "MAI Code 2 is 96% of Opus 5.5, but 5% is a promo price" (cites a paddo.dev replay test). https://botmonster.com/ai/mai-code-2-is-96-of-opus-5-5-but-5-is-a-promo-price/ — 2026-11-30
32. BenchLM, MAI Code 2 / MAI Code 2 Flash. https://benchlm.ai/models/mai-code-2 — data as of 2026-11-17
33. Artificial Analysis, provider page: Microsoft Azure. https://artificialanalysis.ai/providers/azure — updated ~2026-11-26
34. Artificial Analysis, provider page: Google. https://artificialanalysis.ai/providers/google — updated ~2026-11-26
35. Visual Studio Magazine, "Microsoft again named a Leader in AI application development platforms research". https://visualstudiomagazine.com/articles/2025/12/18/microsoft-again-named-a-leader-in-ai-application-development-platforms-research.aspx — 2025-12-18
36. Microsoft Azure blog, "Microsoft named a Leader in Gartner Magic Quadrant for AI Application Development Platforms". https://azure.microsoft.com/en-us/blog/microsoft-named-a-leader-in-gartner-magic-quadrant-for-ai-application-development-platforms/ — 2025-11
37. Google Cloud, "2025 Gartner Magic Quadrant for AI Application Development Platforms" (reprint). https://cloud.google.com/resources/content/2025-gartner-mq-cc-ai-application-development-platforms — 2025-11
38. Microsoft Azure blog, "Enterprise AI transformation relies on the end-to-end platform Azure was built for this moment". https://azure.microsoft.com/en-us/blog/enterprise-ai-transformation-relies-on-the-end-to-end-platform-azure-was-built-for-this-moment/ — 2026-09-03
39. Mike Gualtieri and Rowan Curran, "The Forrester Wave: AI Platforms, Q3 2026 Is Live: Prepare To Recalibrate", Forrester. https://www.forrester.com/blogs/the-forrester-wave-ai-platforms-q3-2026-is-live-prepare-to-recalibrate/ — 2026-08-10
40. Google Cloud, "Google Cloud named a leader in The Forrester Wave: AI Platforms, Q3 2026" (reprint). https://cloud.google.com/resources/content/forrester-wave-aiplatforms-2026 — 2026-08
41. Google Cloud blog, "Google is a leader in The Forrester Wave: Public Cloud Platforms, Q3 2026". https://cloud.google.com/blog/products/compute/forrester-wave-public-cloud-platforms-q3-2026-report — 2026-09
42. Ross Kelly, "Microsoft 365 outage: Company exec lifts lid on the 'cascading failure' that caused lengthy disruption", ITPro. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption — 2026-11-16
43. Computerworld, "Microsoft struggles to get M365 services back online after widespread outage". https://www.computerworld.com/?p=4248253 — 2026-11-13
44. The Register, "Microsoft blames monster email outage on software defect introduced in July fix". https://www.theregister.com/saas/2026/11/16/microsoft-blames-monster-email-outage-on-software-defect-introduced-in-july-fix/5310026 — 2026-11-16
45. Richard Speed, "Microsoft outage gives customers a crash course in dependence on Redmond", The Register. https://www.theregister.com/saas/2026/11/13/microsoft-outage-gives-customers-a-crash-course-in-dependence-on-redmond/5309805 — 2026-11-13
46. Reuters, "Microsoft declares 'Code Red' after historic outage, internal memos show" (via BNN Bloomberg syndication). https://www.bnnbloomberg.ca/business/company-news/2026/11/24/microsoft-declares-code-red-after-historic-outage-internal-memos-show-reuters-exclusive/ ; original https://www.reuters.com/business/microsoft-declares-code-red-after-historic-outage-internal-memos-show-2026-11-24/ — 2026-11-24
47. Hacker News, via the Algolia search API (stories created after 2026-11-10 with >60 points). https://hn.algolia.com/api/v1/search ; e.g. https://news.ycombinator.com/item?id=50471731 , https://news.ycombinator.com/item?id=50620349 , https://news.ycombinator.com/item?id=50558533 , https://news.ycombinator.com/item?id=50509411 , https://news.ycombinator.com/item?id=50631157 , https://news.ycombinator.com/item?id=50547980 — accessed 2026-12-05
48. InfoQ, "Azure Front Door control plane failure". https://www.infoq.com/news/2025/11/azure-afd-control-plane-failure — 2025-11-05
49. ThousandEyes, "Microsoft Azure Front Door outage analysis, October 29, 2025". https://www.thousandeyes.com/blog/microsoft-azure-front-door-outage-analysis-october-29-2025 — 2025-10
50. Microsoft Azure Networking blog, lessons from the 9 Oct and 29 Oct AFD incidents. https://techcommunity.microsoft.com/blog/azurenetworkingblog/-/4479416 — 2025-12-19
51. Google Cloud Service Health, incident ow5i3PPK96RduMcb1SsW (2025-06-12), and the 2026 summary. https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW ; https://status.cloud.google.com/summary — via re:Invent study
52. Hacker News, "Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill)". https://news.ycombinator.com/item?id=50760520 — 2026-12-04
53. The Next Web, "Microsoft 365 Copilot SearchLeak: one-click data exfiltration" (also covers EchoLeak). https://thenextweb.com/news/microsoft-365-copilot-searchleak-one-click-data-exfiltration — 2026-06-15
54. Pieter Arntz, "'Reprompt' attack lets attackers steal data from Microsoft Copilot", Malwarebytes. https://www.malwarebytes.com/blog/news/2026/01/reprompt-attack-lets-attackers-steal-data-from-microsoft-copilot — 2026-01-15
55. Dark Reading, "'CoSnitch' Attack Tricked Copilot into Mapping Out Architecture". https://darkreading.com/vulnerabilities-threats/cosnitch-attack-copilot-mapping-out-architecture — 2026-08 (search snippet)
56. SecurityWeek, "ToolShell Attacks Hit 400+ SharePoint Servers, US Government Victims Named". https://www.securityweek.com/toolshell-attacks-hit-400-sharepoint-servers-us-government-victims-named/ — 2025-07
57. TechCrunch, "Google, Microsoft say Chinese hackers are exploiting SharePoint zero-day". https://techcrunch.com/2025/07/22/google-microsoft-say-chinese-hackers-are-exploiting-sharepoint-zero-day — 2025-07-22
58. Microsoft Security blog, "Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative". https://microsoft.com/en-us/security/blog/2026/07/10/securing-our-future-july-2026-progress-report-on-microsofts-secure-future-initiative — 2026-07-10
59. CMA, "Microsoft's business software ecosystem" (case page). https://www.gov.uk/cma-cases/microsofts-business-software-ecosystem — updated 2026-12-02
60. CMA, "CMA announces package of actions on business software and cloud services". https://www.gov.uk/government/news/cma-announces-package-of-actions-on-business-software-and-cloud-services — 2026-03-31
61. TechCrunch, "Microsoft slips unscathed through EU competition probe after promising to unbundle Teams". https://techcrunch.com/2025/09/12/microsoft-slips-unscathed-through-eu-competition-probe-after-promising-to-unbundle-teams — 2025-09-12
62. European Commission, "Commission launches market investigations on cloud computing services under the Digital Markets Act". https://digital-markets-act.ec.europa.eu/commission-launches-market-investigations-cloud-computing-services-under-digital-markets-act-2025-11-18_en — 2025-11-18
63. Computing, "AWS and Azure edge closer to EU 'gatekeeper' status". https://www.computing.co.uk/news/2026/legislation-regulation/aws-azure-edge-closer-gatekeeper-status — 2026-06; EC press release IP/26/1444 https://europa.eu/newsroom/ecpc-failover/pdf/ip-26-1444_en.pdf
64. SiliconANGLE, "Google drops EU antitrust complaint against Microsoft amid cloud probe". https://siliconangle.com/2025/11/28/google-drops-eu-antitrust-complaint-microsoft-amid-cloud-probe/ — 2025-11-28
65. Bloomberg Law, "FTC Ratchets Up Microsoft Probe, Queries Rivals on Cloud, AI". https://news.bloomberglaw.com/antitrust/ftc-ratchets-up-microsoft-probe-queries-rivals-on-cloud-ai — 2026-02
66. InfoWorld, "Microsoft's Copilot push irks customers, stirs FTC". https://www.infoworld.com/article/4136202/microsofts-copilot-push-irks-customers-stirs-ftc.html — 2026
67. Tobias Mann, "Microsoft investors sweat cloud giant's OpenAI exposure", The Register. https://www.theregister.com/2026/01/29/microsoft_earnings_q2_2026/ — 2026-01-29
68. Finviz, "Melius Downgrades Microsoft (MSFT) to Hold, Flags AI Capex and Cash Flow Risks". https://finviz.com/news/305283/melius-downgrades-microsoft-msft-to-hold-flags-ai-capex-and-cash-flow-risks — 2026-02-09
69. Barchart, "This Analyst Has Finally Had Enough of AI CapEx at Microsoft". https://www.barchart.com/story/news/113979/this-analyst-has-finally-had-enough-of-ai-capex-at-microsoft-should-you-be-done-with-msft-stock-too — 2026
70. Motley Fool, "Microsoft pulled back: buying opportunity or warning?". https://www.fool.com/investing/2026/04/08/microsoft-pulled-back-buying-opportunity-or-warnin — 2026-04-08
71. Chris Gardner and Erik Nost, "Microsoft Ignite 2026 — A Promise To Do Better", Forrester. https://www.forrester.com/blogs/microsoft-ignite-2026-a-promise-to-do-better/ — 2026-11-24
72. Thomas Claburn, "Satya sorry for SaaS-y SNAFU - look over there, more AI!", The Register. https://www.theregister.com/ai-and-ml/2026/11/17/satya-sorry-for-saas-y-snafu-look-over-there,more-ai/5310594 — 2026-11-17
73. Larry Dignan, "At Ignite 2026, Microsoft makes case to be your work operating system, intelligence layer", Constellation Research. https://www.constellationr.com/insights/news/ignite-2026-microsoft-makes-case-be-your-work-operating-system-intelligence-layer — 2026-11-17
74. David Barry, "Nadella once again makes the case for Copilot as the OS for work", Reworked. https://www.reworked.co/digital-workplace/microsoft-ignite-nadella-once-again-makes-the-case-for-copilot-as-the-os-for-work/ — 2026-11-20
75. GeekWire, "Copilot without M365 and more news you didn't hear (but maybe should have) at Microsoft Ignite". https://geekwire.com/2026/copilot-without-m365-and-more-news-you-didnt-hear-but-maybe-should-have-at-microsoft-ignite — 2026-11 (search snippet)
76. Hacker News, "Seven new models at scalable price-performance" (607 points, 379 comments). https://news.ycombinator.com/item?id=50548021 — 2026-11-18
77. Hacker News, "MAI Code 2 and Code 2 Flash" (422 points, 172 comments). https://news.ycombinator.com/item?id=50535885 — 2026-11-17
78. Synergy Research Group, "Cloud Market Growth Rate Surges to Well Over 50% per Year; Q3 Revenues Reach $168 Billion" (AWS 26%, Microsoft 19%, Google 16%). https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion — 2026-10-29 (via re:Invent `ledger-google`)
79. Menlo Ventures, "2026: The State of Enterprise AI" (Google's enterprise LLM API share fell from 21% to 9%; Menlo is an Anthropic investor). https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/ — 2026-11-03 (via re:Invent study)
