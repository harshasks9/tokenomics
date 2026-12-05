# Executive readout: Microsoft Ignite 2026 and the Google Cloud AI response

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## The answer in one paragraph

Microsoft is not trying to win the model race. It is building the system of work for people and agents, and the meter that bills it (HYPOTHESIS, M). It owns where work happens (Microsoft 365, Teams, Windows, GitHub). It owns who the actors are (Entra, Entra Agent ID, Agent 365) and what they know (Microsoft IQ over Microsoft 365 data). It also sets how work is paid for: suites were repriced on 2026-07-01, E7 launched at $99, and Copilot Credits at $0.01 now sit on top of the seat under one AI Flex Plan commitment (FACT, H) [1][2][3]. Models are inputs. Claude does much of Copilot's frontier work, GPT models are licensed royalty-free to 2032, and Copilot's own router is built on Google's open Gemma 4 (FACT, H) [4][5][6]. The strategy is working commercially: Azure grew 48% to $33.2B in the September 2026 quarter (FACT) [7].

Google's advantages over Microsoft are mostly technology:
- its own frontier model and its own silicon;
- a measured training-efficiency lead on the same MLPerf benchmark;
- Workspace with Gemini included at a lower list price;
- AI inside BigQuery.

Microsoft's advantages are mostly distribution and contract. Of the nine capabilities on which we rate Google structurally disadvantaged, eight are distribution: the suite base, identity, endpoints, data governance, GitHub and the enterprise agreement among them. The ninth is contractual: OpenAI's models (`03-capability-matrix.md`). No Google product release closes them quickly. Google cannot win E5 accounts on Gemini benchmark leads. It should do three things:
- win where AI resets the stack;
- coexist inside the Microsoft estate rather than try to displace it;
- make transparent pricing the contrast to seat-plus-credits.

## What Microsoft got right

- **A meter on top of repriced seats.** Microsoft is layering consumption on the seat, not replacing it. E3 rose from $36 to $39 and E5 from $57 to $60. Advanced Copilot features and frontier models in Copilot Chat now draw Copilot Credits, and an Autopilot agent carries $1 a month plus consumption (FACT, H) [1][3]. The cost shows in margin: Microsoft Cloud gross margin fell from 68% to 66%, guided to about 65% (FACT) [8]. Microsoft does not have to choose between seats and consumption yet.
- **Model neutrality, with the financial exposure kept.** Foundry and Copilot carry OpenAI and Anthropic models side by side. Claude lists at the same price on Foundry as on Agent Platform, Bedrock and Anthropic's API (FACT, H) [9]. OpenAI exclusivity ended on 2026-04-27, but Microsoft kept its equity, a model and product IP license to 2032 and a revenue share from OpenAI to 2030. It also stopped paying OpenAI a revenue share (FACT, H) [5]. Google's Agent Platform has no OpenAI proprietary models.
- **Agents as governed identities.** Agent 365 has been GA at $15 per user-month since 2026-05-01. It now discovers agents running on AWS and Google Cloud, and every Autopilot agent gets its own Entra Agent ID (FACT, H) [2][10]. Google's cross-cloud agent gateway is in Limited Preview.
- **Contract terms a risk committee can sign.** Foundry Models and Foundry Agent Service carry 99.9% availability. From December 2026, Microsoft adds a financially backed latency SLA for provisioned and priority deployments (FACT, H) [11]. Google's Gemini inference SLA is 99.5%, and its latency SLO names only Gemini 2.5 models [12].
- **Large-enterprise reach.** Copilot is approved or in use at 73% of US firms with 5,000 or more staff, against 47% for Gemini (INDEPENDENT, M) [13].
- **Fleet scale.** Azure made the joint-largest submission in MLPerf Training v6.1: 10,240 GB200 GPUs (FACT, H) [14].
- **Openness as a hedge.** Business plugins can be used by ChatGPT and Claude, and Salesforce and Genesys are integrated rather than displaced (MSFT-CLAIM; GA status of the plugins is disputed) [2][15].

## Where Google is genuinely behind

The comparisons are GA with GA. Detail is in `06-gap-register.md` (25 gaps: 3 Critical, 14 High, 6 Medium, 2 Low).

1. **Enterprise-agreement bundling (Critical, G-MS-01).** E5 and E7 bundle security, identity, compliance and Copilot. The AI Flex Plan puts Copilot Credits, Foundry, GitHub AI and Security Copilot under one commitment (FACT, H) [3][16]. In a Microsoft enterprise agreement, Google competes for incremental budget against spend the customer has already committed.
2. **Coexistence with the Microsoft 365 estate (Critical, G-MS-02).** Gemini Enterprise's full Microsoft 365 data store went GA on 2026-11-19, two days after Ignite opened (FACT, H) [17]. Google has no Outlook, Teams or Office add-in, does not yet honor sensitivity labels, and advertises "over 100" integrations against Microsoft IQ's 350+ (GOOGLE-CLAIM; MSFT-CLAIM) [17][15].
3. **Agentic and coding model quality, and cost per task (Critical, G-MS-03; High, G-MS-16).**
   - On the Artificial Analysis index, Claude Fable 5.2 scores 65, against 62 for both GPT-6.2 Astra and Gemini 4 Neon.
   - GPT-6.2 Sol scores 57 at $1.01 per index task, against 54 at $3.16 for Gemini 4 Hydrogen (INDEPENDENT, M) [18]. Agent Platform cannot offer Sol.
4. **Large-enterprise and developer distribution (High, G-MS-04, G-MS-06, G-MS-07).**
   - GitHub Copilot has 75M VS Code installs, against 5.8M for Gemini Code Assist (INDEPENDENT, M) [19].
   - Google stopped selling Code Assist on 2026-10-09 and is sunsetting Gemini CLI, Jules (2026-12-31) and Firebase Studio [20][21]. The default alternative for those developers sits inside Microsoft's editor.
5. **Identity, endpoints and compliance (High; structurally disadvantaged).** In Microsoft shops, Google federates to Entra. Google has no Purview equivalent and no endpoint management to match Intune.
6. **The re:Invent gaps also apply here:** price predictability, model and product churn, gated frontier models, and capacity and quota.

**Google is ahead in four places:**
- **Silicon and training efficiency.** In MLPerf Training v6.1, Ironwood trained DeepSeek-V3 in 1.70 minutes on 8,192 chips. Azure took 2.36 minutes on 10,240 GB200 GPUs (FACT, H) [14][22]. Ironwood used about 42% fewer accelerator-minutes and cost about 3.8–3.9x less per run at list prices (ESTIMATE, L–M). Ironwood is rentable at a published price; Maia has no rentable SKU and no independent measurement [23].
- **The price of AI in the suite.** Workspace Business plans include Gemini at $7, $14 and $22 a month on annual terms. Microsoft 365 E3 with Copilot costs $69 [24][1]. In a Workspace estate, Microsoft costs 2.5x per accepted task (ESTIMATE, `12-workload-architectures.md`, W3B).
- **First-party frontier models.** No MAI or Phi model has an Artificial Analysis index score. Gemini 4 holds LMArena text #1–3 (INDEPENDENT) [18][25].
- **Air-gapped Gemini.** It has been GA on Google Distributed Cloud since 2025-08-28 [26].

Two further points favor Google's position but should not be used in front of customers:
- the 12–13 November Microsoft 365 outage, which lasted about 24 hours and took Copilot down with Exchange, Teams and SharePoint [27][28];
- regulatory proceedings in the UK and EU, which name Microsoft and not Google Cloud [29][30].

Across 95 capabilities we rate Google ahead in 19 (15 of them potentially temporary), at parity in 20, behind in 29, and with insufficient evidence in 27 (`03-capability-matrix.md`).

## What Microsoft is promising that customers should scrutinize

Microsoft rarely misses a dated commitment outright: 1 of 15 in our ledger. When it is late, the median slip is 18.1 months. Its distinctive weakness is verifiability: 21.3% of its 47 entries are UNVERIFIABLE, against 8.8% for Google's combined record (`04-promise-delivery-ledger.md`).

- **MAI models.** "98% of the performance of GPT-6.1 Sol at 40% of the price" for MAI Code 2 has no independent benchmark (MSFT-CLAIM) [4]. No MAI model appears on the Artificial Analysis index [18].
- **Maia.** "Up to 1.7x more tokens per watt" is vendor-run. There is no rentable SKU. Foundry and GitHub Copilot on Maia "by end of year" is still open, and Maia 300 is due in 2027 (MSFT-CLAIM) [23].
- **Adoption figures.** Microsoft stopped disclosing paid Copilot seats in October 2026 after reporting more than 30M in July (FACT) [8][31].
  - "Nearly 80% of the Fortune 500 use Cowork" is the latest in a series of Fortune 500 metrics whose definition has changed each time (MSFT-CLAIM) [15].
  - "50 million agents" comes from a stage recap (MSFT-CLAIM, M).
- **Frontier-only features.** Autopilot, Workspaces, Today and business plugins are early access. Copilot Code is due in December. No price is published for Autopilot, Workspaces or Copilot Code (FACT, H) [2][15].
- **Copilot's measured value.** Six public-sector evaluations found modest self-reported time savings (19 minutes a day at DWP) and high satisfaction. None measured a productivity or cost-benefit gain, and the UK's DBT found none [32][33]. All of them predate Copilot's agents.
- **Windows agents and in-country processing.**
  - Agents in Windows 11, promised at Ignite 2025, are "still coming" [34].
  - Microsoft 365 Copilot in-country processing in Japan slipped from end-2025 to 2028, and Malaysia was dropped [35].

Google's own record argues for one proof standard for both companies. When Google says "soon" about Workspace and agent features, the wait has been about a year. Google renames products about as often as Microsoft, and it is retiring four developer products.

## Where Microsoft is structurally constrained

- **It rents frontier intelligence.** Claude carries much of Copilot's frontier work, and Anthropic depends on all three clouds. Microsoft is hedged if OpenAI wins and partly hedged if Anthropic wins, but not if Gemini becomes the assistant (HYPOTHESIS, M).
- **Agents could replace seats.** An Autopilot agent account lists at $1 a month; an E7 seat at $99. If agents move the customer relationship to labs or rival assistants, Microsoft's take of each $100 of knowledge-work AI spend falls from about $81 to about $21 (ESTIMATE, L; `05-path-dependency.md`, B).
- **Margin and capacity.** Capacity has been constrained since mid-2025, and each catch-up date has slipped. Calendar-2026 capex is guided to about $170B, three-quarters of it on short-lived assets (FACT, H) [8].
- **OpenAI concentration.** OpenAI supplied about 10.8% of Microsoft's revenue in the September quarter (FACT, M) [36]. It accounted for about 45% of the $625B commercial RPO at December 2025 (FACT, H).
- **Regulatory exposure.**
  - The UK CMA proposed designating Microsoft's business-software ecosystem with strategic market status, with a final decision due 2027-02-13 [29].
  - The EU has preliminarily found Azure (and AWS) to be cloud gatekeepers [30].
  - Remedies are not due before 2027.

## The game Google should play

**Foundation move:** a Gemini lead on agentic work, available at scale on GA terms. This is the same as in the re:Invent study, with one addition: against Microsoft it must also win on cost per task, because GPT-6.2 Sol leads there today. *Trade-off:* it competes for the same TPUs as the quota fix and external TPU sales.

**Five bets, in order** (`08-asymmetric-bets.md`):

1. **TPU beyond Google Cloud (BET-3, unchanged).** Microsoft cannot answer with Maia, which has no rentable SKU and no independent result. *Trade-off:* it uses scarce TPUs.
2. **Price-transparent AI work (BET-1, extended).** Sell Workspace with Gemini included against seat-plus-credits, in Workspace estates and in small and mid-sized firms without a Microsoft enterprise agreement. *Trade-off:* Google must keep a flat-price promise, and Microsoft can respond by folding agents into E3 or E5.
3. **Gemini as the agent layer over Microsoft 365 estates (MS-BET-1, new).** Coexist with the suite, not displace it. About 94% of Microsoft 365 commercial seats had no paid Copilot in July (ESTIMATE, M). In this outcome Google captures about $80 of each $100 of knowledge-work AI spend, and Microsoft has no financial offset (ESTIMATE, L). The odds are low until Google ships Outlook and Teams integration, Entra-federated agent identity and label handling. *Trade-off:* it helps customers stay on Microsoft 365, and it depends on Microsoft's continued API access.
4. **Sovereign, air-gapped and in-country Gemini (BET-4, unchanged).** Microsoft's in-country slips widen the window. *Trade-off:* published terms anchor every negotiation.
5. **Intelligence without migration (BET-2, unchanged).** Where the data sits in BigQuery, Microsoft costs 1.32x. Where it sits in Fabric, Google costs 1.30x (ESTIMATE, W8A and W8B). *Trade-off:* Google earns AI revenue without the infrastructure revenue.

**The rule for the tension between bets 2 and 3:** segment by estate and contract. Coexist in enterprise-agreement accounts, offer the flat-price switch where Copilot Credits create budget friction, and defend Workspace estates.

**Google concedes:**
- head-on displacement of Microsoft 365 and E5 security in E5 and E7 estates;
- Dynamics and Power Platform equivalents;
- Windows, endpoint and workforce identity;
- a Purview equivalent;
- code hosting;
- mainland China;
- OpenAI's models;
- AMD parity;
- matching JAPAC investment pledges.

## What Google must fix first

Seven P0s (`09-action-plan.md`). Six carry over from the re:Invent plan with unchanged priority:

1. **Capacity, quota and reliability terms (re:Invent P0-1).** This is still the gating P0. A latency commitment to answer Microsoft's SLA is added as a P1 element.
2. **Price and lifecycle predictability (P0-2).** It is also the base for a flat-seat commitment.
3. **Enterprise-ready frontier models (P0-3).**
4. **Claude cost per task: verify, then fix (P0-4).** Foundry is added as a third channel.
5. **TPU 8 GA, or a public reset, by 2026-12-31 (P0-5).**
6. **Agentic and coding quality (P0-6).** It is now also measured against GPT-6.2 Sol's cost per task.

One P0 is new: **developer-tool continuity (MS-P0-1).**
- Publish a 24-month Antigravity commitment by 2026-12-15.
- Name the entitlement that replaces Code Assist by 2026-12-31.
- Migrate every holder before 2027-03-31.

Microsoft 365 coexistence is P1, with a 30-day gate. It becomes P0 if Google's deal records show losses.

| By | Decision or date | Trade-off |
|---|---|---|
| 2026-12-15 | Antigravity continuity commitment; the re:Invent Argon rule | Locks roadmap and serving cost |
| 2026-12-19 | re:Invent D1, 2027 capacity allocation, now with latency headroom and APAC serving as claimants | Strategic uses without revenue lose priority |
| 2026-12-31 | TPU 8 GA or reset; Code Assist replacement named; label-preservation promise delivered or reset. Jules shuts down and Microsoft's $18 Copilot Business promotion ends | Credibility now against a larger loss in January |
| Q1 2027 | MS-D1 to MS-D5: Gemini inside Microsoft's surfaces, posture toward Agent 365 and Entra, one AI commitment, a flat-seat commitment, Gemini in Workspace data regions | See `09-action-plan.md` |

[INPUT: deals lost to Copilot in Microsoft 365 estates, Code Assist migration status, Workspace churn to Microsoft 365, quota approval times.]

## What would change this assessment

- **Microsoft proves the value case:** a paid-seat disclosure, an evaluation of Copilot agents that measures productivity, or an MAI model on independent indexes.
- **Microsoft closes Google's openings:** it folds agents into E3 or E5 at no extra charge, restricts third-party access to Microsoft 365 content, or ships a rentable Maia with an independent result.
- **Google closes its gaps:** Gemini closes the agentic and cost-per-task gap, or a post-Gemini 4 spend survey shows recovery.
- **Regulation bites:** CMA or DMA remedies change licensing or bundling in 2027.

The four-perspective adversarial review and the six direct answers are in `14-adversarial-review.md`.

## Sources

1. Packaging and pricing updates for Microsoft 365 commercial suites — Microsoft, 2026-02-16. https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates
2. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
3. Microsoft Copilot Credits Guide, December 2026 — Microsoft, 2026-12-01. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
4. Seven new world-class models at scalable price-performance — Microsoft AI, 2026-11-17. https://microsoft.ai/news/microsoft-ignite-2026/
5. The next phase of the Microsoft-OpenAI partnership — Official Microsoft Blog, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
6. Microsoft-Decision-1.1 is now generally available for fast, low-cost decision making — Microsoft, 2026-11-17. https://commandline.microsoft.com/microsoft-decision-model-ga/
7. FY27 Q1 earnings press release — Microsoft Investor Relations, 2026-10-28. https://www.microsoft.com/en-us/investor/earnings/FY-2027-Q1/press-release-webcast
8. Microsoft FY27 Q1 earnings conference call — Microsoft IR, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
9. Azure OpenAI Service pricing — Microsoft, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
10. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026 (accessed 2026-12-05). https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
11. Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx
12. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
13. The State of Enterprise AI: Budgets Are Growing and Platform Lineups Remain in Flux — Morning Consult, 2026-08-03. https://morningconsult.com/articles/state-of-enterprise-ai
14. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
15. Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work — Microsoft, 2026-11-17. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
16. Microsoft 365 Copilot pricing — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
17. Gemini Enterprise release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
18. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
19. Visual Studio Marketplace listings for GitHub Copilot, Claude Code and Gemini Code Assist — Microsoft, 2026-12-05 (accessed). https://marketplace.visualstudio.com/items?itemName=GitHub.copilot
20. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
21. Google kills off Jules, its AI coding agent — TechRadar, 2026-11-02. https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to
22. MLPerf Training v6.1 results for Ironwood — Google, 2026-11-16. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus/
23. Microsoft to expand Azure Maia system to multi-gigawatt deployments — Official Microsoft Blog, 2026-10-12. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
24. AI features and pricing updates for Google Workspace Business editions — Google Workspace Knowledge Center, 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
25. LMArena text results — Pydantic AI Model Registry, 2026-12-04. https://pydantic.dev/models/benchmarks/lmarena/
26. Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
27. Microsoft 365 outage: Company exec lifts lid on the 'cascading failure' that caused lengthy disruption — ITPro, 2026-11-16. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption
28. Satya sorry for SaaS-y SNAFU - look over there, more AI! — The Register, 2026-11-17. https://www.theregister.com/ai-and-ml/2026/11/17/satya-sorry-for-saas-y-snafu-look-over-there,more-ai/5310594
29. Microsoft's business software ecosystem (case page) — UK Competition and Markets Authority, updated 2026-12-02. https://www.gov.uk/cma-cases/microsofts-business-software-ecosystem
30. Commission launches market investigations on cloud computing services under the Digital Markets Act — European Commission, 2025-11-18. https://digital-markets-act.ec.europa.eu/commission-launches-market-investigations-cloud-computing-services-under-digital-markets-act-2025-11-18_en
31. Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
32. An evaluation of DWP's Microsoft 365 Copilot trial — UK Department for Work and Pensions, 2026-01-29. https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial/an-evaluation-of-dwps-microsoft-365-copilot-trial
33. Microsoft 365 Copilot pilot: DBT evaluation report — UK Department for Business and Trade, 2025-09. https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report
34. Ignite 2026: Agents Are Still Coming to Windows 11 — Thurrott, 2026-11-17. https://www.thurrott.com/?p=343991
35. Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot (editor's note 2026-04-03) — Microsoft 365 Blog, 2025-11-04. https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
36. Microsoft made $10bn from OpenAI last quarter, 11% of its revenue — The Next Web, 2026-10-29. https://thenextweb.com/news/microsoft-openai-revenue-10bn-quarter
