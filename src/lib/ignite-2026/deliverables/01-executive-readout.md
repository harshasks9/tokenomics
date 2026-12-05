# Executive readout: Microsoft Ignite 2026 and the Google Cloud AI response

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## The answer in one paragraph

Microsoft is not trying to win the model race. It is building the system of work for people and agents, and the meter that bills it (HYPOTHESIS, M). It owns where work happens, who the actors are and what they know: Microsoft 365, GitHub, Entra, Agent 365 and Microsoft IQ. It sets the price: suites were repriced on 2026-07-01, E7 launched at $99, and Copilot Credits sit on top of the seat under one AI Flex Plan commitment (FACT, H) [1][2][3]. Models are inputs. Claude does much of Copilot's frontier work, GPT is licensed royalty-free to 2032, and Copilot's router runs on Google's open Gemma 4, which earns Google nothing (FACT, H) [4][5][6].

The commercial scoreboard is split. Azure grew 48% to $33.2B in the September quarter, and Microsoft 365 commercial cloud 17% (FACT, H) [7]. Google Cloud grew 103% to $30.7B, its operating margin rose from 23.7% to 36.2%, and its cloud share rose from 13% to 16% as Microsoft's slipped from 20% to 19% (FACT, H; Synergy, INDEPENDENT, H) [37][38][39]. Google Cloud includes Workspace and TPU system sales, so this is not like for like. But Google is losing the model and seat contests. Its share of enterprise LLM API spend fell from 21% to 9% (INDEPENDENT, M; Menlo is an Anthropic investor) [40], although Gemini 3 Pro led Artificial Analysis at launch [41]. In early 2026 Microsoft reported 15M paid Copilot seats and Google 8M+ paid Gemini Enterprise seats: vendor figures with different definitions, excluding Workspace's included Gemini (MSFT-CLAIM; GOOGLE-CLAIM) [42][43].

Google's technical leads are its own models, its silicon (on a par with NVIDIA's GB300, ahead of Azure's GB200) and AI inside BigQuery. Microsoft's advantages are mostly distribution and contract. Of the nine capabilities where Google is structurally disadvantaged, four are distribution (suite base, workforce identity, code host, enterprise agreement), one is contractual (OpenAI's models) and four are products Google lacks (business applications, endpoint OS, endpoint management, data governance) (`03-capability-matrix.md`). A model lead will not close them: Microsoft routes Copilot to the Claude and GPT models it holds. Google should compete where it is the manufacturer (TPUs and models for labs and AI-native builders, agents over BigQuery data, sovereign and air-gapped AI, Workspace-native firms), coexist in Microsoft 365 estates rather than displace them, and sell contractual price protection once its enterprise prices and spend caps are published.

## What Microsoft got right

- **A meter on top of repriced seats.** E3 rose from $36 to $39 and E5 from $57 to $60, and advanced Copilot features draw Copilot Credits (FACT, H) [1][3]. Folding AI into the suite and raising its price is how Microsoft monetizes included AI: each $1 across the base is about $6B a year (ESTIMATE, `05`). Microsoft Cloud gross margin fell from 68% to 66%, which management attributes to AI infrastructure and the Azure mix; operating margin rose from 48.9% to 49.7% (FACT, H) [7][8].
- **Model neutrality, with the exposure kept.** Claude lists at the same price on every cloud (FACT, H) [9]. After OpenAI exclusivity ended, Microsoft kept its equity, an IP license to 2032 and a revenue share to 2030 (FACT, H) [5]. GitHub Copilot lists five Gemini models as GA, so Microsoft earns when developers pick Gemini (FACT, H for the listing) [44]. Agent Platform has no OpenAI proprietary models.
- **Agents as governed identities.** Agent 365 has been GA at $15 per user-month since 2026-05-01 for Microsoft-estate agents (FACT, H). Cross-cloud discovery and Entra Agent IDs for Autopilot agents are in preview [2][10], as Google's Agent Gateway is.
- **A latency SLA, with gaps.** From December, provisioned and priority Foundry deployments get a financially backed latency SLA. Per-model targets and GPT-6.2 coverage are unpublished, the credit is 10%, and Claude may sit outside the 99.9% availability term (FACT, M) [11]. Google's latency SLO names only Gemini 2.5 [12], so neither has a verified latency term on its current flagship.
- **Large-enterprise reach.** Copilot is approved or in use at 73% of US firms with 5,000+ staff, against 47% for Gemini; both likely include free use (INDEPENDENT, M) [13].

## Where Google is genuinely behind

Comparisons are GA with GA, or preview with preview. `06-gap-register.md` holds 25 gaps: 2 Critical (one provisional), 15 High, 6 Medium and 2 Low.

1. **Enterprise-agreement bundling (Critical, provisional; G-MS-01).** The AI Flex Plan puts Copilot Credits, Foundry, GitHub AI and Security Copilot under one commitment (FACT, H) [3][16]. Each renewal signed before Google has a cross-product vehicle commits that budget for the term (HYPOTHESIS, M); no public deal record yet confirms a loss.
2. **Microsoft 365 coexistence (High, Critical if the gate finds a blocker; G-MS-02).** The Microsoft 365 data store went GA on 2026-11-19 [17], but Google has no Office add-in and no commitment to honor Purview labels on content left in Microsoft 365; its dated label promise covers migration into Workspace [51]. Regulated buyers also need supplier-risk review, eDiscovery and audit of Gemini interactions, and a Gemini Enterprise SLA.
3. **Agentic and coding quality (Critical, G-MS-03) and cost per task (High, G-MS-16).** On the Artificial Analysis (AA) index Claude Fable 5.2 scores 65, and GPT-6.2 Astra and Gemini 4 Neon 62. GPT-6.2 Sol scores 57 at $1.01 per index task (Max), against 54 at $3.16 for Gemini 4 Hydrogen (Xhigh) (INDEPENDENT, M) [18]: a value signal from long agentic runs, not a per-request cost. Agent Platform cannot sell Sol.
4. **Large-enterprise and developer distribution (High).** GitHub Copilot has 75M VS Code installs [19]; Antigravity has 2.4M weekly active users (GOOGLE-CLAIM) [45]. Google stopped selling Code Assist and is retiring Gemini CLI, Jules and Firebase Studio [20][21]; displaced developers can keep Gemini inside GitHub Copilot [44].
5. **Identity, endpoints and compliance (High; structurally disadvantaged),** plus the re:Invent gaps: price predictability, churn, gated models, capacity.

**Where Google is ahead:**
- **Training efficiency, over Azure's GB200 fleet.** In MLPerf Training v6.1, Ironwood used about 42% fewer accelerator-minutes than Azure's GB200 submission and about the same as NVIDIA's GB300 (FACT, H for results; ESTIMATE, M for ratios) [14][22]. The lead is Transient to Medium as Azure deploys GB300. For a pre-training job Azure costs 3.58x at list, mostly price (2.06x); a 72% Microsoft-only discount erases it, or 51% with no MLPerf credit (ESTIMATE, L; W7A).
- **Small-business suite price.** Workspace Business Standard with Gemini costs $14 a user-month, against $35 for Microsoft 365 Business Standard with Copilot Business ($23.50 on a current promotional bundle); both cap at 300 users [24][16]. That is 2.5x per seat (ESTIMATE; `12`, W3B), erased by a 60% Microsoft-only discount, and 1.00x once Google's buyer adds Gemini Enterprise Business for agents. Above 300 users Gemini Enterprise Standard's $30 matches Copilot's [46]. Including Gemini is a pricing choice: Google raised these plans 17–22%, against 5–8% for E3 and E5 [47][1].
- **First-party models.** Gemini 4 holds LMArena text #1–3, within 25 points of Claude Opus 5.5 (INDEPENDENT, M) [25], and no MAI or Phi model has an AA score [18]. The lead is over Microsoft's own models; Copilot buyers get Claude Fable 5.2 (65 against Neon's 62). It turns commercial only through spend share.
- **Air-gapped Gemini** has been GA on Google Distributed Cloud since 2025-08-28; its model version was not confirmed [26].

Do not use with customers: the 24-hour Microsoft 365 outage of 12–13 November [27][28], or the UK CMA and EU DMA cases [29][30].

Across 95 capabilities we rate Google ahead in 19 (16 potentially temporary), at parity in 20, behind in 29, and short of evidence in 27 (`03-capability-matrix.md`).

## What Microsoft is promising that customers should scrutinize

Microsoft rarely misses a dated commitment outright (1 of 15), but late items slip a median 18.1 months. 21.3% of its ledger is UNVERIFIABLE, against 8.8% of Google's; the rates are not directly comparable, because Google's vendor-only claims sit outside its ledger (`04-promise-delivery-ledger.md`).

- **Credits per persona.** Autopilot, Workspaces and Copilot Code are unpriced, and Autopilot consumption comes on top of its $1 monthly charge (FACT, H) [2][3][15].
- **Preview presented as shipping.** Cross-cloud agent discovery is preview; Autopilot, Workspaces, Today and business plugins are Frontier early access [2][15].
- **MAI and Maia.** MAI Code 2's "98% of the performance of GPT-6.1 Sol at 40% of the price" and Maia's "up to 1.7x more tokens per watt" lack independent measurement (MSFT-CLAIM) [4][23]. Maia was never offered for rent; Foundry and GitHub Copilot on Maia by end of year is the open promise.
- **Adoption.** Microsoft reported more than 30M paid seats in July (MSFT-CLAIM, H that it was said) and withheld the count in October (FACT) [8][31]. Google's ">100M seats" across its AI services is equally undefined [48].
- **Value.** Six public-sector evaluations found modest self-reported savings; none measured a productivity gain, and DBT found no evidence of one [32][33]. HMRC estimated about £50m a year net at 50,000 licenses, then bought more than 15,000 seats (MSFT-CLAIM for the purchase) [49][50]. None covers financial services or agents, and Gemini has no independent evaluation.
- **Dates.** Copilot in-country processing in Japan slipped from end-2025 to 2028 [35]; Windows 11 agents are "still coming" [34].

Apply the same test to Google: its "soon" has meant about a year, and it is retiring four developer products.

## Where Microsoft is structurally constrained

- **Frontier quality comes from suppliers.** That is a capital-light choice: royalty-free GPT rights to 2032, Anthropic as supplier and $30B Azure tenant, MAI for cost and a router. The constraint is concentration on Anthropic. Microsoft lacks an offset in knowledge work only if Gemini leads decisively and Google withholds it (HYPOTHESIS, M); today Fable outscores Neon.
- **Agents could replace seats.** If agents move the relationship to labs or rival assistants, Microsoft's share of each $100 of knowledge-work AI spend falls from about $81 to about $20 (ESTIMATE, L; `05-path-dependency.md`, B). Counting the suite seats it keeps, its revenue from the example account falls by about 40–50%. Google's per-seat revenue carries the same risk.
- **Capacity and capital.** Capacity has been short since mid-2025. 2026 capex is guided to about $170B, excluding $329.1B of leases not yet commenced (FACT, H) [8][52].
- **Concentration, on both sides.** OpenAI was about 10.8% of Microsoft's September-quarter revenue (FACT, M) [36] and about 45% of its $625B RPO at December 2025 (FACT, H) [42]. Anthropic-linked TPU deals may be up to about 55% of Google Cloud's $561B backlog (ESTIMATE, L, upper bound). Alphabet guides 2026 capex to $195–205B; its Q3 free cash flow was −$9.1B and TPU inventory rose to $13.3B (FACT, H) [48]. Each company depends on one lab.
- **Regulation.** The CMA's UK decision is due 2027-02-13 [29]; the EU's DMA case concerns Azure, not Microsoft 365 [30]. Regulation deters restricting rivals, not pricing them uniformly.

## The game Google should play

**Foundation move: win enterprise model spend, not only benchmarks.** Gemini must compete on agentic work and cost per task, on GA terms. Measure it by enterprise API spend share, paid seats and Agent Platform revenue by model family, with Pro-tier models GA on SLA terms within 30 days of launch; AA position is secondary. *Trade-off:* it competes for the TPUs that the quota fix and external sales need.

**Four bets, in order** (`08-asymmetric-bets.md`):

1. **TPU beyond Google Cloud (BET-3).** The only bet with FACT-grade revenue. Microsoft answers with NVIDIA capacity, not Maia, so defensibility is M; probability is M until P0-5 passes. Bid for OpenAI's incremental compute, Microsoft's real exposure, as well as Anthropic's. *Trade-off:* scarce TPUs; Anthropic sales may cut Claude's cost inside Copilot, and OpenAI sales strengthen Gemini's largest rival.
2. **Price-protected AI work (BET-1 extended).** Sell in Workspace estates, and offer switching only to firms of 300 users or fewer until Google publishes enterprise prices and overage rates, ships real-time spend caps and contracts a flat-seat term with a renewal cap (re:Invent CM-04; MS-CM-02). Defensibility is L in Microsoft 365 firms, M in Workspace estates: Microsoft can fold basic agents into a suite price rise within a quarter. *Trade-off:* a flat seat moves usage risk onto Google [INPUT: serving cost per Workspace user-month at the 90th usage percentile].
3. **Sovereign and air-gapped AI (BET-4).** Air-gapped Gemini on customer premises is the clearest lead. In APAC neither vendor processes its newest frontier model in-country; Microsoft has the only pay-as-you-go in-country frontier model (Australia East), and Google's Argon in Singapore is being retired on the Gemini API. Gemini Enterprise runs in-country in Japan, India and Singapore, but Japan's window is about one selling year and demand is unproven, so time to impact is L–M (HYPOTHESIS). *Trade-off:* published terms anchor every negotiation.
4. **Intelligence without migration (BET-2).** Lead where the data is in BigQuery: there Microsoft costs 1.32x at list (a 29% Microsoft-only discount erases it). Where it is in Fabric, Google costs 1.30x (a Google-only discount of 27% of its AI and cloud spend erases it) (ESTIMATE, M; W8A, W8B). *Trade-off:* AI revenue without the infrastructure revenue.

**An option, not a bet: Gemini as the agent layer over Microsoft 365 (MS-BET-1, gated P1).** Defensibility L, revenue potential M. Microsoft can answer cheaply. Metered symmetrically, W3A is level at list (1.00x), and for E5-bound buyers about 9% off E7 erases E7's 1.10x; every seat already includes Copilot Chat; and context access can be priced in Copilot Credits for every assistant alike. Google's enterprise seat costs Copilot's $30. About 94% of commercial seats had no paid Copilot in July (ESTIMATE, M), but many are frontline and the pool for Gemini is unsized. Start with mid-size firms outside regulated industries: in regulated estates a pilot follows two to three quarters of supplier review, and scale takes 18–30 months (HYPOTHESIS, M). Promote it only when the Outlook and Teams add-in is GA, label-aware retrieval, retention, eDiscovery and audit ship, and [INPUT: pilot-to-paid conversion] clears a set threshold for two quarters. *Trade-off:* the work raises the value of E5, E7 and Agent 365 before it earns Google revenue, so fund it in stages.

Segment by estate and contract: coexist, gated, in enterprise-agreement accounts; switch firms of 300 users or fewer; defend Workspace estates. Google concedes displacement in E5 and E7 estates, business applications, Windows and workforce identity, a Purview equivalent, code hosting, mainland China, OpenAI's models, AMD parity and matching JAPAC pledges.

## What Google must fix first

Seven P0s and one P0 decision (`09-action-plan.md`). Six carry over from the re:Invent plan: capacity, quota and reliability terms, still the gating P0, with a latency commitment as a P1 element (P0-1); price and lifecycle predictability (P0-2); enterprise-ready frontier models (P0-3); Claude cost per task, where Google's endpoint was dearest on every AA setting for unexplained reasons (P0-4); TPU 8 GA or a public reset by 2026-12-31 (P0-5); and agentic and coding quality, now measured by the foundation move's commercial targets (P0-6).

- **New P0: developer-tool continuity (MS-P0-1).** Commit in contracts to Antigravity continuity for the longer of 36 months or the customer's contract term plus 12 months; name the Code Assist replacement and publish an Antigravity parity statement on data use, IP indemnity and private-repository customization; migrate holders by 2027-03-31, extending to contract end on request. *Trade-off:* longer support cost, less freedom to consolidate.
- **P0 decision by 2027-01-04: whether one AI commitment spans Google's products (MS-D3).** The AI Flex Plan commits AI budgets at each renewal. *Trade-off:* lower price realization and less visibility of product-level losses. Execution (MS-CM-01) is P1, and P0 if the 30-day review finds deals lost to bundling.
- **Microsoft 365 coexistence (MS-PE-01) is P1.** It becomes P0 if the 2027-01-04 review (opportunities lost, stalled, disqualified at security or architecture review, or not pursued, plus regulated design partners' input) shows coexistence or labels as a blocker. Missing data is unknown, not "no loss".

| By | Decision or date | Trade-off |
|---|---|---|
| 2026-12-15 | Antigravity continuity; the re:Invent Argon rule | Locks roadmap and serving cost |
| 2026-12-31 | TPU 8 GA or reset; Code Assist replacement and parity statement; migration label promise met or reset (MS-PE-03a). Jules shuts down; Microsoft's $18 promotion ends | Credibility now against a larger loss in January |
| 2027-01-04 | MS-D3; coexistence and bundling reviews | Price realization against renewals lost for a full term |
| 2027-03-31 | MS-D1 re-rank: keep Gemini out of Microsoft 365 Copilot and Foundry only while it leads on an agentic index or cost per task | Token revenue forgone |

The 2027 capacity allocation (re:Invent D1, 2026-12-19) and MS-D2, MS-D4 and MS-D5 are in `09-action-plan.md`. [INPUT: Gemini Enterprise opportunities in Microsoft 365 estates by outcome and reason code; a committed date for Purview label-aware retrieval (MS-PE-03b); Code Assist migration status.]

## What would change this assessment

- **Microsoft proves value:** a paid-seat disclosure, a measured productivity gain from agents, or an MAI model on independent indexes.
- **Microsoft closes Google's openings:** basic agents folded into a suite price rise, uniform pricing of context access, restricted third-party access, or GB300 sold at a published price.
- **Google converts its technology:** spend share recovers after Gemini 4, or enterprise prices, spend caps and a label-aware retrieval date are published.
- **Regulation bites:** CMA or DMA remedies change licensing in 2027.

The adversarial review, what it changed and the six direct answers are in `14-adversarial-review.md`.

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
14. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17 (results published 2026-11-16). https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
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
37. Alphabet Form 8-K Ex. 99.1, Q3 2026 results — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
38. Cloud Market Growth Rate Surges to Well Over 50% per Year; Q3 Revenues Reach $168 Billion — Synergy Research Group, 2026-10-29. https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion
39. Cloud Market Growth Rate Rises Again in Q3; Biggest Ever Sequential Increase — Synergy Research Group, 2025-10-31. https://www.srgresearch.com/articles/cloud-market-growth-rate-rises-again-in-q3-biggest-ever-sequential-increase
40. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
41. Gemini 3 Pro: everything you need to know — Artificial Analysis, 2025-11-18. https://artificialanalysis.ai/articles/gemini-3-pro-everything-you-need-to-know
42. Microsoft FY26 Q2 earnings conference call — Microsoft IR, 2026-01-28. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2
43. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
44. Supported AI models in GitHub Copilot — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/reference/ai-models/supported-models
45. Q2 2026 earnings call: Remarks from our CEO — Google, 2026-07-22. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
46. Gemini Enterprise (product page) — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/gemini-enterprise
47. Google Workspace price increase 2025 — 9to5Google, 2025-01-15. https://9to5google.com/2025/01/15/google-workspace-price-increase-2025/
48. 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
49. Evaluating the impact of Microsoft Copilot in HMRC (Phase 3) — HM Revenue and Customs, 2026-07-09. https://www.gov.uk/government/publications/evaluation-report-phase-3-trial-of-microsoft-copilot/evaluating-the-impact-of-microsoft-copilot-in-hmrc
50. Microsoft FY26 Q1 earnings conference call — Microsoft IR, 2025-10-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q1
51. Experience easier migration and collaboration between Google Workspace and Microsoft 365 — Google Workspace blog, 2026-10. https://workspace.google.com/blog/product-announcements/experience-easier-migration-and-collaboration-between-google-workspace-and-microsoft-365
52. Microsoft 2026 Annual Report (including FY26 10-K financial statements) — Microsoft IR, 2026-10. https://www.microsoft.com/investor/reports/ar26/index.html
