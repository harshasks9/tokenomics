# Research appendix: sources, method, assumptions and unresolved questions

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

This appendix records how the study was built and how far its evidence reaches. It covers the method, the coverage limits, every source, the assumptions behind the numbers, the questions still open and the conflicts found along the way. It is mostly compilation and quality control. It adds no new conclusions about AWS or Google.

**The evidence base in numbers.**

- **Research.** Ten research briefs produced 2,617 structured records and 171 recorded gaps, counted from the briefs' JSON files.
- **Sources.** 729 distinct URLs across the research files and the deliverables, after de-duplication. 519 of them are cited in at least one deliverable.
- **Assumptions.** 169 explicit assumptions: 127 in the workload cost workbook and 42 model and method assumptions stated in the deliverables.
- **Open questions.** 112 unresolved questions after de-duplication, 54 of which need Google-internal data.
- **Conflicts.** 26 evidence conflicts were found. 21 were resolved and 5 were deliberately left open with a re-check. A further 15 inconsistencies between the deliverables were found while compiling this appendix. The correction pass resolved them (section 8.3).

**Scope of this compilation.** It reads the ten research briefs, the conventions file and deliverables 01 to 09 and 11 to 13 as they stood on 2026-12-05. It was then updated in the correction pass that followed the adversarial review (deliverable 14; section 1.7). That pass updated the source register, the assumptions and open questions, and the status of every item in section 8.3. Section 2.5's descriptions of other deliverables are as first compiled, except where marked.

## 1. Method

### 1.1 Research before synthesis

The mandate asks for research to be substantially complete before any conclusions are written (mandate §2). The study ran in three stages.

1. **Ten parallel research briefs.**
   - Each brief had a fixed scope, listed in section 3, and was run by a separate research agent.
   - Each brief wrote two files:
     - a narrative with numbered, dated sources;
     - a JSON file of structured records under a shared schema: announcements, capabilities, ledger entries, prices, quotas, facts and gaps.
   - Every record carries an evidence label, a confidence level and its sources.
2. **Synthesis.**
   - Drafting agents wrote deliverables 02 to 06 and 11 to 13 from the ten briefs. Deliverables 07, 08 and 09 build on those documents, and 01 summarizes the set.
   - They followed a shared conventions file. It fixes the figures every document uses, the label and status vocabularies, the renderer limits and the conflicts already resolved.
   - Drafting agents could not run new searches. They could fetch a known primary URL to settle a disputed fact, and had to cite it if they did. Deliverables 03 and 04 record such checks, for example on the Claude Managed Agents price [1][2].
3. **Adversarial review.**
   - The mandate requires the whole analysis to be attacked from four seats before it is final: the AWS CEO, an AWS principal engineer, an enterprise CIO and an independent investor (mandate §13). That review is deliverable 14.
   - Its corrections were applied to every deliverable, this appendix included, in a correction pass on 2026-12-05 (section 1.7).
   - Reviews inside individual deliverables also happened. The clearest case is the six ledger re-ratings in deliverable 04 (section 8.1).

### 1.2 Evidence labels and confidence

Every material claim carries one label. AWS's and Google's statements about themselves are both claims, never facts.

| Label | Meaning | Typical sources |
|---|---|---|
| FACT | Verified from a primary source, or from two or more reliable independent sources | Documentation, price lists, filings, release notes, official announcements of things that exist |
| AWS-CLAIM | AWS's own assertion, not independently verified | Keynote performance, cost, adoption and customer-count claims |
| GOOGLE-CLAIM | Google's own assertion, not independently verified | The same, for Google |
| OTHER-CLAIM | Another vendor's, partner's or customer's unverified assertion | Anthropic, NVIDIA, customer press releases, single user reports |
| INDEPENDENT | A third-party observation | Benchmarks, analyst notes, journalism, developer feedback |
| ESTIMATE | Calculated by the study; the method is shown | Ratios, cost models, sums of filing lines |
| HYPOTHESIS | An inference not yet tested | Interpretations of strategy or intent |

**Confidence (H, M or L)** is the author's judgment of how likely a statement is to survive a check against a better source. In practice the deliverables used it this way:

- **H:** a primary source, or two reliable sources that agree.
- **M:** one reliable source, a primary source with a known gap, or a measurement that moves over time.
- **L:** secondary sources only, an inference, or sources that conflict.

**Staleness.** Sources dated before 2025-06-05, more than 18 months old, are flagged stale unless the point is historical. Section 5 lists where stale material still carries weight.

### 1.3 Status and novelty vocabulary

| Research schema | Deliverable wording | Meaning |
|---|---|---|
| GA | GA | Generally available to any customer |
| PUBLIC-PREVIEW | Public preview | Open preview, no sign-up gate |
| PRIVATE-PREVIEW | Private preview | Gated, waitlisted, allow-listed or limited to eligible customers |
| ANNOUNCED-DATED | Announced (dated) | Announced with a delivery date or quarter |
| ANNOUNCED-UNDATED | Announced (undated) | Announced with no delivery commitment |
| DEPRECATED | Deprecated | Retired, closed to new customers or replaced |
| UNKNOWN | Not verified | The research could not establish a status |
| NET-NEW | Net-new | A material capability the vendor did not offer before |
| INCREMENTAL | Incremental | An extension of an existing service |
| REBRAND-REPACKAGE | Rebrand/repackage | A renamed or bundled capability, or a restated commitment |

Two further scales are used.

- **Ledger verdicts** (deliverable 04): DELIVERED, DELAYED, PARTIAL, LIMITED-AVAILABILITY, DELIVERED-LIMITED-ADOPTION, DEPRECATED-REPOSITIONED, MISSED-EXPLICIT, ASPIRATIONAL-NOT-COMMITMENT and UNVERIFIABLE.
- **Google position per capability** (deliverables 03 and 06): Structurally ahead; Ahead today, potentially temporary; At parity; Behind but recoverable; Materially behind; Structurally disadvantaged; Insufficient evidence.

### 1.4 Three kinds of availability

The study keeps three things apart.

- **Technical availability.** An API or product exists and a customer can use it. A What's New post that says "now available" counts.
- **Commercial availability.** A published price, Regions and quotas. A price counts only if it appears on a price page, in a price-list API or in the announcement itself.
- **Production readiness.** An SLA, compliance attestations, documented limits and evidence of customers in production.

Deliverable 02 writes these as three codes per announcement:

- **Technical:** Y (any customer, now), P (public preview), G (gated), N (not usable yet) or ? (not verified).
- **Commercial:** Y (price and Regions published), P (partial) or N (neither).
- **Production:** S (an established service's SLA and attestations apply), V (production use claimed but not confirmed), N (no evidence) or – (not applicable).

No production claim in the study has third-party confirmation. The independent-evidence brief found no customer outcome tied to a re:Invent 2026 launch that a third party had confirmed (INDEPENDENT, M).

### 1.5 Symmetry rules

- An AWS GA capability is never compared with a Google roadmap item as if the two were equivalent. Status is shown on both sides of every comparison.
- Missing adoption data never counts as failure, for either company. It is recorded as "no public evidence found".
- Google is held to the same tests as AWS. The ledger audits Google's promises from 2020 to 2026 by the same rules as AWS's, and deliverable 05 applies the path-dependency lens to Google as well.
- Vendor documentation is FACT for a status or a list price, for both vendors. Vendor performance and adoption numbers are claims, for both vendors.

### 1.6 Public sources only

- The study uses public sources only. It contains no Google-internal or AWS-internal data.
- Where a conclusion needs Google-internal data, the text says `[INPUT: …]` and names the data. Accountable parties are named as functions, never as individuals.
- Paywalls and bot protection were never bypassed. Where a page was blocked, the study used the headline, an official summary or another source, and says so (section 2.2).
- The repository is public, so the documents contain no confidential information.

### 1.7 Adversarial review as a method step

- **Four seats.** After the first drafts, four reviewers attacked the whole study from hostile perspectives: the AWS CEO, an AWS principal engineer, an enterprise CIO and an independent investor. Each worked alone from the same brief and checked claims against the research files, not against the drafts' own reasoning.
- **Findings.** Each finding names the file and section, the claim, the problem, the evidence, the correction and a severity. There were 80: 10 Critical, 52 Major and 18 Minor. The 15 items in section 8.3 joined the same queue.
- **Decisions.** The study lead accepted, modified or rejected each finding and wrote the resulting shared facts into the conventions file. Where a reviewer's wording conflicted with the conventions, the conventions won.
- **Corrections.** Four correction agents applied the findings to their assigned documents. Each checked every number against the research file the reviewer cited before using it, and logged each finding as applied, modified or not applied.
- **New evidence.** Reviewers fetched two primary pages to settle disputed facts: the Amazon Bedrock SLA [45] and Google's BigQuery release notes, whose 2026-11-02 entry covers cross-cloud caching [46]. Both are in the register (section 4). The correction pass also re-fetched the AWS China page [34] (Q-07).
- **What changed.** Deliverable 14 records it. In short: Google's commercial position is stated on both sides, winning the infrastructure P&L and losing the model-vendor contest. The P0 list was renumbered and the bets re-ranked. The claimed general Google latency lead and the claim that Bedrock is the only hyperscaler catalog with both labs were withdrawn. The Gemini 4 "price increase" is now the end of a launch promotion. Bedrock's 99.9% uptime SLA is now set against Google's 99.5%.
- **Limit.** The reviewers shared the study's evidence base and search limits. The review tests reasoning, symmetry and labels, not coverage.

## 2. Coverage and limits

### 2.1 The search quota ran out mid-brief

All ten briefs shared one web-search quota. Every brief recorded that it ran out partway through.

- The JAPAC brief ran out after about 60 searches. The Google ledger brief records a shared limit of 200 calls per turn.
- After that, agents could only fetch URLs they already knew: official pages, price lists, What's New feeds and links from AWS's own briefing.
- The effects are uneven.
  - Official AWS and Google pages are well covered, because their URLs are predictable.
  - Open-ended discovery suffered most: news, forums, analyst commentary, local-press Region announcements and minor What's New items.
  - The absence of an item therefore means "no public evidence found", not proof that it does not exist.

### 2.2 Sources blocked, paywalled or truncated

None of these was bypassed.

| Source | What happened | What the study used instead | Effect |
|---|---|---|---|
| Bloomberg, "Amazon Rushes Out Latest AI Chip" [3] | Paywalled | Headline and search snippet only | Used as context in 04 and 06, not as evidence for a verdict |
| GeekWire, Ergo and Trainium3SR article [4] | HTTP 403 | Search snippet only | Context only (04) |
| Business Insider, Trainium customer experience | English original not fetched | Business Insider Japan's translation [5] | The only customer-experience evidence on Trainium; confidence M at best |
| Anthropic S-1 on EDGAR | About 15 MB, too large to fetch | Press coverage and Anthropic's own posts | Cloud commitments, revenue by channel and ownership stakes not captured |
| The Information, Stratechery, SemiAnalysis | Paywalled sections | Public text only | SemiAnalysis cost-per-token charts not seen |
| LMArena (arena.ai) | HTTP 403 | Third-party mirrors (Pydantic, BenchLeader) | Text and agent boards captured; Vision board not retrieved |
| SWE-bench leaderboard | Not parseable | Scale's SWE-Bench Pro board, which is stale | No current SWE-bench standings |
| Reddit, Reuters, Gartner | Blocked | Hacker News and GitHub issues for developer sentiment | Developer sentiment skews to Hacker News |
| McKinsey State of AI (503); a16z CIO survey (404) | Unavailable | Other surveys | Fewer enterprise surveys |
| JetBrains 2026 survey | HTTP 403 | Secondary figures | The Antigravity 15% figure is ambiguous |
| DCD | HTTP 403 | Other infrastructure press | Data-center coverage thinner |
| S&P Global Market Intelligence | HTTP 403 | Not used | None |
| Nature, AlphaFold 3 paper | Login redirect | GitHub repository terms | One Google ledger entry has confidence M |
| India MeitY DPDP page | HTTP 403 | Secondary reporting | DPDP Rules timeline not verified |
| Several AWS News Blog posts | Truncated by the fetch tool | What's New pages, AWS docs and secondary reports | Some ledger dates have confidence M |
| AWS AI Factories What's New page | HTTP 404 | About Amazon wording and iTWire reporting | AI Factories status, price and countries unknown |
| AWS Marketplace agentic-procurement blog | Page shell only | What's New posts | Budget-bounded agent buying not verified |
| Gemini Enterprise pricing page | HTTP 404 | "Standard/Plus starting at $30" from another Google page | Seat prices are assumptions in deliverable 12 |
| Workspace and Agent Platform price pages | Rendered client-side | Price-list entries where available | Workspace seats not captured; APAC Gemini price premiums unknown |
| GitHub, Gemini CLI repository | HTTP 403 | Google documentation | Repository status not verified |

### 2.3 Secondary recaps and transcripts

Some primary material was only available second-hand.

- **Keynote numbers** come from third-party transcripts (The Singju Post) [6], not official AWS transcripts. They carry confidence M.
- **Earnings calls.**
  - Amazon's Q3 2026 call quotes come from a machine-translated transcript (iTiger) [7], so the wording is approximate.
  - A Q1 2026 transcript renders product names inconsistently ("Quro", "Qwik"). The mapping to Kiro and Quick is uncertain.
- **re:Invent statuses.** Several came from recaps (ITPro [8], iTWire, Logicata, tbreak, TechCrunch). The ledger brief did not fetch AWS's primary posts for Ergo, Trainium3SR, Greenlight, Bedrock Gateway or AWS Context. The inventory briefs did, and the deliverables cite the primary posts first.
- **Infrastructure claims without a primary source:** the "shuffle box" network, data-center build time falling from about 30 to 12 months, 750 MW a year reclaimed, and the 65% carbon-intensity target. Deliverable 02 marks them Not verified.

### 2.4 Keynote coverage

| Keynote | Date | Captured | Gap |
|---|---|---|---|
| Developer keynote | 11-30 | Announcements captured through What's New and About Amazon | Minor items may be missing |
| CEO keynote (Matt Garman; Ergo and silicon presented inside it) | 12-01 | Primary posts plus a third-party transcript [6] | Stage numbers at confidence M |
| Data & AI keynote (Swami Sivasubramanian) | 12-02 | Primary posts plus a third-party transcript | Same |
| Partner keynote | 12-02 | FDE Competency, Marketplace and partner press releases only | Partner Network blog posts truncated |
| Technical Innovations keynote (Matt Wood) | 12-03 | Secondary summaries only | No primary recap or transcript. No What's New posts dated 12-03 at retrieval |

There was no Werner Vogels keynote, so nothing is missing there.

### 2.5 What this means for each deliverable

| Deliverable | Main exposure to these limits | Effect on confidence |
|---|---|---|
| 01 Executive readout | Summarizes the other deliverables and inherits their limits. Rewritten after the adversarial review; the Ergo citation (Q-05) and the pointer to deliverable 14 (Q-15) are resolved | Confidence follows the cited deliverables |
| 02 Announcement inventory | Two keynotes partly captured; no What's New posts dated 12-03; five records Not verified | The 135-announcement count is a floor. Statuses of GA items are H. Statuses of Technical Innovations items are L |
| 03 Capability matrix | Gemini Enterprise, Workspace and contact-center prices missing; one benchmark source for cost per task; 28 of 84 rows rated Insufficient evidence after the correction pass | Position ratings are M on average. Commercial rows are L where prices are missing |
| 04 Promise-to-delivery ledger | Built on historical sources by design (81 of the 91 stale sources); nine AWS entries rest only on stale sources for current status; truncated AWS blog pages; samples of 50 and 34 entries chosen differently | Verdicts are H where well documented and L for UNVERIFIABLE entries. Cross-vendor comparisons are M |
| 05 Path dependency | Anthropic S-1 not captured; no revenue by channel; key economics are estimates | Verdicts are M. The outcome (i) and (ii) economics are L |
| 06 Gap register | List prices only; no Google win/loss data; 23 gaps after the correction pass (2 Critical, 10 High, 9 Medium, 2 Low), seven of which rest on thin evidence | Severities are M. GAP-02, -03, -07, -08, -11, -16 and -21 are L |
| 07 Rebuttal playbook | Built on 02 to 04, 06 and 11 to 13. Google has no good answer today to six AWS claims. 33 `[INPUT]` proof items. Rebuttals that set a Google GA product against an AWS preview expire on dated re-checks | Use only rebuttals whose proof exists. Each re-check date in 07 is a hard expiry |
| 08 Asymmetric bets | Built on 03, 05, 06 and 12; Google-internal sizing absent (19 `[INPUT]` items) | Prioritization is M at best. Sizing waits on `[INPUT]` items |
| 09 Action plan | Built mainly on 06 and 08. Most P0 baselines and targets are `[INPUT]` (28 items) | Priorities are M. Targets are provisional until baselines exist |
| 11 AWS strategy | Machine-translated earnings transcript; paywalled analysts; backlog composition is an estimate on both sides; TPU system sales are not disclosed, so the compute-contest comparison carries a ceiling estimate | M. The Google backlog and TPU estimates are L |
| 12 Workload architectures | 127 assumptions; key Google prices unverified (Gemini Enterprise, contact center, Provisioned Throughput) | W1, W2 and the W6 US variant are H on prices. W3 and W4 are L. Volumes are illustrative |
| 13 Customers and JAPAC | Country market shares missing; APAC Region dates from earlier knowledge; APAC price pages did not render; FSA and FISC rules not researched | M overall. Country rows are L where marked |

## 3. Research inventory

Record counts and gap counts are computed from each brief's JSON file. Distinct URLs are counted across the brief's narrative and JSON after normalizing URLs (scheme, `www.`, trailing slash and fragment removed). Numbered sources are the entries in the narrative's source list.

| Brief | Scope | Records in JSON | Distinct URLs | Numbered sources | Gaps | Main limitations |
|---|---|---|---|---|---|---|
| inventory-ai | re:Invent AI, agents, coding and applications | 65 announcements, 42 facts | 73 | 73 | 23 | Technical Innovations and Partner keynotes not captured. AI Factories page 404. Stage numbers from third-party transcripts. Google equivalents from pre-mid-2026 knowledge |
| inventory-infra | re:Invent infrastructure, data, security, silicon and Regions | 81 announcements, 33 facts | 162 | 128 | 16 | DCD 403. No What's New posts dated 12-03. Trainium3SR and Trainium4 specifications absent. Build-time claims secondary only |
| aws-strategy | AWS financials, Anthropic and OpenAI deals, strategy | 121 facts | 83 | 75 (numbers 14, 15 and 25 unused) | 14 | Anthropic S-1 too large to fetch. Q3 call from a machine-translated transcript. Paywalled analysts. Reorganization report not fetched |
| silicon-infra | Chips, systems, capacity, benchmarks | 12 capabilities, 46 prices, 77 facts | 63 | 51 | 15 | No MLPerf for Trainium. Ironwood's MLPerf Training v6.1 result was missed and is corrected (2026-12-06). SemiAnalysis charts paywalled and its Trainium3 study AWS-assisted. No Trainium3SR measurement |
| pricing | Prices, quotas and limits on both clouds | 1,493 prices, 85 quotas, 39 facts | 41 | 31 | 17 | Gemini Enterprise, Workspace, contact-center and Provisioned Throughput prices not captured. Bedrock Reserved unit unclear. Misread the Managed Agents fee, since corrected |
| google-portfolio | What Google actually ships today | 58 capabilities, 60 prices, 16 quotas, 37 facts | 53 | 52 | 13 | LMArena 403. SWE-bench not parseable. Workspace prices render client-side. Several GA statuses unverified |
| ledger-aws | AWS promise-to-delivery, 2020–2026 | 50 ledger entries, 39 facts | 119 | 119 | 18 | Truncated AWS blog pages. Bloomberg and GeekWire headlines only. Business Insider via Japanese translation. Nine entries rest on stale sources |
| ledger-google | Google promise-to-delivery, 2020–2026 | 34 ledger entries, 46 facts | 83 | 79 | 20 | Nature login redirect. S&P 403. Gemini 4 launch details conflict. TPU 8 status unverifiable |
| independent | Benchmarks, surveys, developer signals | 94 facts | 68 | 63 | 17 | LMArena via mirrors. JetBrains 403. Reddit, McKinsey and a16z unavailable. No current SWE-bench or GPQA standings. Ergo throughput volatile |
| japac | Japan, India, Korea, ASEAN, ANZ and GCR | 5 announcements, 18 capabilities, 8 prices, 45 facts, 13 market summaries | 60 | 55 | 18 | Search ran out after about 60 searches. APAC price pages did not render. MeitY 403. Investment figures and Region dates from earlier knowledge |
| **Total** | | **2,617 records** | **727 distinct across briefs** | **726** | **171** | |

When this appendix was first compiled, 1,373 numbered source entries across the twelve deliverables were checked. Every in-text citation resolved to a listed source, no list had numbering gaps, every entry had a URL and every listed source was cited in the text. Every deliverable URL traced to a research file except an AWS China page cited by deliverable 13; the correction pass re-fetched it and confirmed its claims (Q-07). The 1,373 count predates the correction pass, which added sources to several deliverables. The only new URL outside the research files is the Bedrock SLA, fetched by the review (section 1.7).

## 4. Consolidated source register

**Method.**

- Every URL in the ten research narratives, the ten JSON files and the twelve deliverables was extracted and normalized. The correction pass added one URL, the Bedrock SLA. Normalizing lowercases the URL, drops the scheme, `www.` and any fragment, trims trailing punctuation and slashes, and strips leading zeros from SEC company IDs.
- Duplicates were merged. Titles, publishers and dates come from the deliverables' source lists first, then the JSON records, then the research narratives.
- "(title not recorded)" or "(date not recorded)" means no file recorded that field. "(accessed)" means the page was undated and the date is the retrieval date.
- Parentheses inside three URLs are written as `%28` and `%29` so the links render. `|` and `*` were removed from titles for the same reason.
- Groups are by publisher type. Alphabet's SEC filings sit under filings, not Google primary.

| Group | Distinct URLs | What it covers |
|---|---|---|
| AWS primary | 349 | Amazon and AWS pages: What's New, News Blog, About Amazon, documentation, pricing pages and the AWS Price List API. |
| Google primary | 104 | Google, Google Cloud, Google DeepMind and Alphabet pages, documentation and price lists (Alphabet SEC filings sit under filings). |
| Anthropic, OpenAI and NVIDIA primary | 18 | The labs' and NVIDIA's own pages and releases. |
| SEC and financial filings | 37 | EDGAR filings, investor-relations releases (Amazon, Alphabet, Microsoft, Broadcom) and earnings-call transcripts, including third-party and machine-translated transcripts. |
| Independent benchmarks, surveys and usage data | 43 | Artificial Analysis, SemiAnalysis, MLCommons, OpenRouter, LMArena and its mirrors, Epoch AI, SWE-bench and Terminal-Bench boards, developer surveys and package-download statistics. |
| Analysts and press | 138 | News outlets, trade press, analyst and research firms (including Synergy, Menlo Ventures and Gartner pages), keynote recaps and transcripts, and investor-news sites. |
| Developer community | 29 | Hacker News, GitHub issues, developer forums, community blogs and builder posts. |
| Other primary: governments, standards bodies and other vendors | 11 | Government and regulator pages, standards bodies and vendors other than the five above. |
| **Total** | **729** | |

Ten URLs have no recorded title and eight have no recorded date. 137 sources are undated pages dated by retrieval, mostly documentation and price lists. The list is long by design.

### AWS primary (349)

Amazon and AWS pages: What's New, News Blog, About Amazon, documentation, pricing pages and the AWS Price List API.

- (title not recorded) — About Amazon, (date not recorded). https://aboutamazon.com/aws-reinvent-news-updates
- 2026 AWS re:Invent News Briefing: AI innovations, AWS news and launches — About Amazon, 2026-12-03. https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
- Amazon Connect Customer new agentic AI capabilities — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/amazon-connect-new-agentic-ai-capabilities
- Amazon data center communities: what's happening near data centers across the US in 2026 — About Amazon, 2026-12-04. https://www.aboutamazon.com/news/aws/amazon-data-centers-locations-news
- Amazon India investment ($13B AWS, $48B 2026–2030) — About Amazon, 2026-12-05 (accessed). https://www.aboutamazon.com/md/news/company-news/amazon-india-investment
- Amazon launches Discovery Labs to find new materials faster — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-discovery-labs-ai-robotics-materials-research
- Amazon Nova foundation models guide — About Amazon, 2026-10-22. https://aboutamazon.com/news/aws/amazon-nova-foundation-models-guide
- Amazon to invest additional $5 billion in Anthropic — About Amazon, 2026-04-20. https://www.aboutamazon.com/news/company-news/amazon-invests-additional-5-billion-anthropic-ai
- Amazon unveils Trainium3SR, a faster AI inference chip, plus new Trainium, Graviton, and Nitro advancements — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
- Amazon workforce reduction — About Amazon, 2025-10-28. https://www.aboutamazon.com/news/company-news/amazon-workforce-reduction
- Andy Jassy makes Amazon leadership announcement — About Amazon, 2025-12-17. https://aboutamazon.com/news/company-news/andy-jassy-peter-desantis-amazon-leadership-update
- AWS activates Project Rainier: one of the world's largest AI compute clusters — About Amazon, 2025-10-29. https://www.aboutamazon.com/news/aws/aws-project-rainier-ai-trainium-chips-compute-cluster
- AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
- AWS and OpenAI announce multi-year strategic partnership — About Amazon, 2025-11-03. https://www.aboutamazon.com/news/aws/aws-open-ai-workloads-compute-infrastructure
- AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
- AWS Context now generally available with free graph creation — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation
- AWS Continuum now provides end-to-end security for AI agents and software at machine speed — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents
- AWS goes all in on DuckDB to power analytics for the agentic era — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-athena-duckdb-faster-analytics-queries
- AWS Graviton5: most powerful and efficient CPU (updated: M9g/M9gd GA) — About Amazon, 2025-12-04. https://www.aboutamazon.com/news/aws/aws-graviton-5-cpu-amazon-ec2
- AWS Greenlight lets organizations trust AI agents with their most complex work — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents
- AWS Quick's new AI-native productivity tools transform how work gets done — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work
- AWS re:Invent 2025 AI news and updates — About Amazon, 2025-12-04. https://www.aboutamazon.com/news/aws/aws-re-invent-2025-ai-news-updates
- CEO Andy Jassy's 2025 Letter to Shareholders — About Amazon, 2026-04-09. https://www.aboutamazon.com/news/company-news/amazon-ceo-andy-jassy-2025-letter-to-shareholders
- Introducing Amazon Ergo — About Amazon, 2026-12-01. https://www.aboutamazon.com/amazon-ergo
- Introducing Amazon Ergo (About Amazon, markdown edition) — About Amazon, 2026-12-01. https://www.aboutamazon.com/md/amazon-ergo
- Introducing Amazon Nova — About Amazon, 2024-12-03. https://www.aboutamazon.com/news/aws/amazon-nova-artificial-intelligence-bedrock-aws
- Message from CEO Andy Jassy: Some thoughts on Generative AI — About Amazon, 2025-06-17. https://www.aboutamazon.com/news/company-news/amazon-ceo-andy-jassy-on-generative-ai
- New AWS research shows that AI systems are the fastest-growing target for threat actors (About Amazon) — About Amazon, 2026-12-03. https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence
- New cost controls and smart routing in Amazon Bedrock — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs
- OpenAI models on Amazon Bedrock — About Amazon, 2026-04-28. https://www.aboutamazon.com/news/aws/bedrock-openai-models
- OpenAI open weight models now available on AWS — About Amazon, 2025-08-05. https://www.aboutamazon.com/news/aws/openai-models-amazon-bedrock-sagemaker
- Project C2: new AWS technique spots the rare bugs the most advanced models miss — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss
- Shared Kiro Crew — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/kiro-crew-shared-ai-agent-enterprise
- Amazon - OpenAI and Amazon Announce Strategic Partnership — Amazon, 2026-02-27. https://press.aboutamazon.com/2026/2/openai-and-amazon-announce-strategic-partnership
- Amazon Press Center: AWS press releases — Amazon, 2026-12-05 (accessed). https://press.aboutamazon.com/aws
- AWS re:Invent 2026: dates, keynotes, sessions — Amazon (aboutamazon.com), 2026-12-05. https://www.aboutamazon.com/news/aws/what-is-aws-reinvent
- Bedrock Marketplace model compatibility list — Amazon Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-marketplace-model-reference.html
- Claude Haiku 4.5 model card — Amazon Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-4-5.html
- Claude Sonnet 4.6 model card — Amazon Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-4-6.html
- Models at a glance — Amazon Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html
- Regional availability by models — Amazon Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/models-region-compatibility.html
- Supported Regions and models for inference profiles — Amazon Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html
- 3M expands its collaboration with AWS to scale enterprise AI (Amazon press release) — Amazon press release, 2026-12-03. https://press.aboutamazon.com/aws/2026/12/3m-expands-its-collaboration-with-aws-to-scale-enterprise-ai
- AWS Announces Amazon Q to Reimagine the Future of Work — Amazon press release, 2023-11-28. https://press.aboutamazon.com/2023/11/aws-announces-amazon-q-to-reimagine-the-future-of-work
- AWS Trainium2 Instances Now Generally Available — Amazon press release, 2024-12-03. https://press.aboutamazon.com/2024/12/aws-trainium2-instances-now-generally-available
- AWS Unveils Next Generation AWS-Designed Chips (Graviton4, Trainium2) — Amazon press release, 2023-11-28. https://press.aboutamazon.com/2023/11/aws-unveils-next-generation-aws-designed-chips
- Cognition launches Devin in AWS Transform to help enterprises modernize more software at scale — Amazon press release, 2026-12-02. https://press.aboutamazon.com/aws/2026/12/cognition-launches-devin-in-aws-transform-to-help-enterprises-modernize-more-software-at-scale
- DailiTech migrates LINE MAN Wongnai's services for 10 million users to the AWS Thailand Region — Amazon press release, 2026-12-04. https://press.aboutamazon.com/aws/2026/12/dailitech-migrates-line-man-wongnais-services-for-10-million-users-to-the-aws-thailand-region
- IBM and AWS Launch APAC Center of Excellence to Help Enterprises Scale AI and Modernize Core Systems — Amazon press release, 2026-12-03. https://press.aboutamazon.com/aws/2026/12/ibm-and-aws-launch-apac-center-of-excellence-to-help-enterprises-scale-ai-and-modernize-core-systems
- Introducing Amazon Nova, a new generation of foundation models — Amazon press release, 2024-12-03. https://press.aboutamazon.com/2024/12/introducing-amazon-nova-a-new-generation-of-foundation-models
- MUFG works with AWS to drive transformation toward an AI-native financial group — Amazon press release, 2026-12-01. https://press.aboutamazon.com/aws/2026/12/mufg-works-with-aws-to-drive-transformation-toward-an-ai-native-financial-group-where-all-employees-use-ai-to-accelerate-generative-ai-adoption
- TUI puts agentic AI to work across its business with AWS Quick and Kiro (Amazon press release) — Amazon press release, 2026-11-30. https://press.aboutamazon.com/aws/2026/11/tui-puts-agentic-ai-to-work-across-its-business-with-aws-quick-and-kiro
- Amazon Science - Trainium4 CPTC blog — Amazon Science, 2026-12-05. https://www.amazon.science/blog/aws-trainium4-delivers-the-full-value-of-4-bit-ai-with-almost-nothing-wasted
- Amazon Science homepage (Trainium4 CPTC and TorchNeuron posts) — Amazon Science, (date not recorded). https://www.amazon.science/
- Amazon Web Services in China — Amazon Web Services (China), 2026-12-05 (accessed). https://www.amazonaws.cn/en/about-aws/china/
- Amazon Aurora DSQL now supports PL/pgSQL functions and procedures — AWS, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aurora-dsql-plpgsql-support/
- Amazon Bedrock AgentCore FAQs (A2A 'broader support coming soon') — AWS, 2026-12-05 (accessed). https://aws.amazon.com/bedrock/agentcore/faqs/
- Amazon Bedrock AgentCore product page — AWS, 2026-12-05. https://aws.amazon.com/bedrock/agentcore/
- Amazon Bedrock endpoints and quotas — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/general/latest/gr/bedrock.html
- Amazon Bedrock pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/bedrock/pricing/
- Amazon Bedrock Service Level Agreement — AWS, 2023-10-04 (fetched 2026-12-05). https://aws.amazon.com/bedrock/sla/
- Amazon CloudWatch now supports profiles (preview) — AWS, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-profiles-preview/
- Amazon CloudWatch Omni now supports Microsoft Azure platform logs, metrics and traces — AWS, 2026-11-21. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-omni-microsoft-azure
- Amazon CodeCatalyst product page (closed to new customers 11/7/2025) — AWS, 2026-12-05 (accessed). https://aws.amazon.com/codecatalyst/
- Amazon Connect pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/connect/pricing/
- Amazon DynamoDB caching is now available with Amazon ElastiCache Serverless for Valkey — AWS, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/dynamodb-caching-elasticache/
- Amazon EBS adds TRIM support for all volume types — AWS, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/ebs-trim-command-all-volume-types/
- Amazon EC2 C9g instance page — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/instance-types/c9g/
- Amazon EC2 Capacity Blocks for ML pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/capacityblocks/pricing/
- Amazon EC2 Inf2 instances — AWS, (date not recorded). https://aws.amazon.com/ec2/instance-types/inf2/
- Amazon EC2 On-Demand pricing — AWS, 2026-12-03. https://aws.amazon.com/ec2/pricing/on-demand/
- Amazon EC2 P7 instances — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/instance-types/p7/
- Amazon EC2 Trn3 UltraServers — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/instance-types/trn3/
- Amazon Lookout for Vision FAQs (end of support 2025-10-31) — AWS, 2026-12-05 (accessed). https://aws.amazon.com/lookout-for-vision/faqs
- Amazon Managed Service for Prometheus now available in the AWS European Sovereign Cloud (Germany) region — AWS, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/amp-aws-european-sovereign-cloud/
- Amazon Neptune Serverless now delivers up to 30% better performance — AWS, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-neptune-serverless-r8g-generally-available
- Amazon Nova product page — AWS, 2026-12-05 (accessed). https://aws.amazon.com/nova/
- Amazon Q Developer — AWS, 2026-12-05 (accessed). https://aws.amazon.com/q/developer/
- Amazon Quick Suite pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/quick/pricing/
- Amazon RDS for MySQL now supports MySQL major version 9.7 — AWS, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-rds-mysql-974-available/
- Amazon S3 adds post-quantum TLS key exchange support to additional S3 endpoints — AWS, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-post-quantum-tls-key-exchange-support/
- Amazon S3 Vectors raises the filterable metadata limit to 40 KB per vector — AWS, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-vectors-raises-filterable-metadata-40kb-per-vector/
- Amazon SageMaker HyperPod deep health check now validates training correctness — AWS, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-sagemaker-hyperpod-training-validation/
- Amazon Transcribe now available in AWS European Sovereign Cloud — AWS, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-transcribe-germany/
- Amazon VPC SSE connect helps secure network access — AWS, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-vpc-sse-connect-ga/
- AWS - Amazon EC2 Trn2 instances — AWS, 2026-12-05. https://aws.amazon.com/ec2/instance-types/trn2/
- AWS analyst reports (Gartner 2025 Magic Quadrant for AI Application Development Platforms) — AWS, 2025. https://aws.amazon.com/resources/analyst-reports/
- AWS builds for more ambitious agents (AWS News Blog) — AWS, 2026-12-01. https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/
- AWS CloudFormation makes resource coverage comprehensive with 206 new types — AWS, 2026-11-24. https://aws.amazon.com/about-aws/whats-new/2026/11/cloudformation-coverage-expansion/
- AWS DevOps Agent achieves FedRAMP Class D Certification in AWS GovCloud (US-West) — AWS, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-devops-agent-fedramp-class-d/
- AWS Emulator is now available — AWS, 2026-11-11. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-emulator-now-available/
- AWS European Sovereign Cloud (aws.eu) — AWS, 2026-12-05 (accessed). https://aws.eu/
- AWS expands system tables to 20 AWS services — AWS, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-expands-system-tables-20-services/
- AWS frontier agents (product page) — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ai/frontier-agents
- AWS Global Infrastructure: Regions and Availability Zones — AWS, 2026-12-05. https://aws.amazon.com/about-aws/global-infrastructure/regions_az/
- AWS Glue Data Catalog now supports built-in lineage for data and AI assets — AWS, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-lineage/
- AWS Interconnect - last mile is now generally available with Megaport — AWS, 2026-12-04. https://aws.amazon.com/about-aws/whats-new/2026/12/interconnect-last-mile-ga-megaport/
- AWS IoT Core quotas and usage are now visible in AWS Service Quotas console — AWS, 2026-11-25. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-iot-core-quota-usage-monitoring/
- AWS KMS now supports key sharing with AWS Resource Access Manager — AWS, 2026-11-16. https://aws.amazon.com/about-aws/whats-new/2026/11/kms-key-sharing-resource-access-manager/
- AWS Lambda now supports GPU instances for Event Functions on Lambda Managed Instances (AWS News Blog) — AWS, 2026-11-18. https://aws.amazon.com/blogs/aws/aws-lambda-now-supports-gpu-instances-for-event-functions-on-lambda-managed-instances/
- AWS Lambda now supports scale to and from zero for Lambda Managed Instances — AWS, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-lambda-managed-instances-scale-to-zero/
- AWS Local Zones locations — AWS, 2026-12-05 (accessed). https://aws.amazon.com/about-aws/global-infrastructure/localzones/locations/
- AWS Neuron SDK release notes — AWS, 2026-11-30. https://awsdocs-neuron.readthedocs-hosted.com/en/latest/release-notes/index.html
- AWS Post-Event Summaries — AWS, 2026-12-05. https://aws.amazon.com/premiumsupport/technology/pes/
- AWS Price List API index (S3 Vectors, OpenSearch Serverless, Kendra and agent offers) — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/index.json
- AWS Price List API, AmazonBedrockAgentCore — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockAgentCore/current/region_index.json
- AWS Price List API, AmazonBedrockFoundationModels — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/region_index.json
- AWS Price List API, offer AmazonQ — AWS, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonQ/current/region_index.json
- AWS Price List API, offer AWSDataTransfer — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/region_index.json
- AWS Price List API, offers AmazonBedrock and AmazonBedrockService — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrock/current/region_index.json
- AWS Price List API, offers AmazonPolly and transcribe — AWS, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonPolly/current/region_index.json
- AWS simplifies trusted identity propagation (TIP) and extends it to IAM federation across analytics and storage — AWS, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-simplifies-tip-iam-analytics-and-storage/
- AWS Site-to-Site VPN now supports post-quantum key exchanges — AWS, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/site-to-site-vpn-post-quantum/
- AWS Systems Manager Cloud Extensions is now generally available — AWS, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/systems-manager-cloud-extensions-ga/
- AWS Trainium customers — AWS, 2026-12-05. https://aws.amazon.com/ai/machine-learning/trainium/customers/
- AWS Trainium product page — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ai/machine-learning/trainium/
- AWS What's New directory API — AWS, 2026-12-05. https://aws.amazon.com/api/dirs/items/search?item.directoryId=whats-new-v2&sort_by=item.additionalFields.postDateTime&sort_order=desc&size=100&item.locale=en_US
- AWS What's New feed (Greenlight, Ops Agent, Ergo, Quick Docs, Connect) — AWS, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/recent/feed/
- Copy data server-side between Amazon S3 buckets and Amazon FSx with S3 Access Points — AWS, 2026-11-22. https://aws.amazon.com/about-aws/whats-new/2026/11/s3-access-points-server-side-copy-fsx/
- Cross-Region inference / Standard PayGo — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html
- Document history for the Amazon Bedrock User Guide — AWS, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html
- EC2 on-demand pricing JSON (publication 2026-12-03) — AWS, 2026-12-03. https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20%28N.%20Virginia%29/Linux/index.json
- Elastic Load Balancing for Envoy is now generally available — AWS, 2026-11-25. https://aws.amazon.com/about-aws/whats-new/2026/11/elastic-load-balancing-for-envoy-generally-available
- Find, buy, and pull premium container content on Amazon ECR Public — AWS, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ecr-public-premium-content
- Inference profiles with limited model selection — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-limited-model-selection.html
- Kiro pricing — AWS, 2026-12-05 (accessed). https://kiro.dev/pricing/
- Price List API, offer DevOpsAgent — AWS, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/DevOpsAgent/current/region_index.json
- Price List API, offer SecAgent — AWS, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/SecAgent/current/region_index.json
- Quotas for Amazon Bedrock AgentCore — AWS, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/bedrock-agentcore-limits.html
- Release notes for Amazon Bedrock AgentCore — AWS, 2026-12-05. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html
- Summary of the Amazon DynamoDB Service Disruption — AWS, 2025-10. https://aws.amazon.com/message/101925/
- AWS positioned as Leader in 2025 Gartner MQ for AI Application Development Platforms — AWS (Gartner reprint landing page), 2025-01-01. https://pages.awscloud.com/GLOBAL-brand-awareness-content-download-25-gartner-ardm-ai-application-development-platforms-mq-learn.html
- Strands Agents — AWS (open source), 2026-12-05. https://strandsagents.com/
- AWS EC2 On-Demand pricing (public price map), Asia Pacific (Tokyo) — AWS (public price map), 2026-12-05 (accessed). https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/Asia%20Pacific%20%28Tokyo%29/Linux/index.json
- AWS EC2 On-Demand pricing (public price map; publication 2026-12-03T19:01Z) — AWS (public price map), 2026-12-03. https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20%28Ohio%29/Linux/index.json
- Amazon Ergo-1.0 model card — AWS Bedrock User Guide, 2026-12-01. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Claude Opus 5.5 model card — AWS Bedrock User Guide, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html
- AWS is making a higher standard of security possible — AWS blog, 2026-12-01. https://aws.amazon.com/blogs/aws/aws-is-making-a-higher-standard-of-security-possible/
- Amazon Q Developer end of support announcement (body not retrievable; dates via ITmedia and AWS Japan blog) — AWS DevOps Blog, 2026-04-30. https://aws.amazon.com/blogs/devops/amazon-q-developer-end-of-support-announcement/
- AWS CodeCommit returns to general availability — AWS DevOps Blog, 2025-11-24. https://aws.amazon.com/blogs/devops/aws-codecommit-returns-to-general-availability
- Amazon EC2 instance types by Region — AWS docs, 2026-12-05 (accessed). https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-regions.html
- Amazon models in Amazon Bedrock — AWS Docs, 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards-amazon.html
- Document history for the Amazon Nova 2.0 Developer Guide — AWS Docs, 2026-08-06. https://docs.aws.amazon.com/nova/latest/nova2-userguide/doc-history.html
- Understanding listing fees for AWS Marketplace sellers — AWS Docs, 2026-12-05 (accessed). https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html
- Amazon Bedrock AgentCore supported Regions — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html
- Amazon Bedrock Agents Classic maintenance mode — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html
- Amazon Pinpoint end of support — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/pinpoint/latest/userguide/migrate.html
- Amazon Q Business availability change (migration to Amazon Quick) — AWS documentation, 2026-12-05. https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qbusiness-availability-change.html
- Amazon Q Developer IDE plugins end of support — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html
- Amazon SageMaker HyperPod release notes — AWS documentation, 2026-11-20. https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-release-notes.html
- AWS IoT Analytics end of support — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/iotanalytics/latest/userguide/iotanalytics-end-of-support.html
- AWS IoT Events end of support — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/iotevents/latest/developerguide/iotevents-end-of-support.html
- AWS Lifecycle Changes (Maintenance / Sunset / Full Shutdown definitions) — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/general/latest/gr/service-lifecycle.html
- AWS Regions — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html
- Claude Sonnet 5.5 model card (Amazon Bedrock User Guide) — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-5.html
- Considerations when using zero-ETL integrations with Amazon Redshift — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/redshift/latest/mgmt/zero-etl.reqs-lims.html
- Model lifecycle (Legacy) - Amazon Bedrock — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html
- Model lifecycle - Amazon Bedrock (models launched on/after 2026-09-07) — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html
- Use Custom model import to import a customized open-source model into Amazon Bedrock — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html
- What Is AWS App Mesh? (end-of-support notice) — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/app-mesh/latest/userguide/what-is-app-mesh.html
- What is AWS Cloud9? (notice: no longer available to new customers) — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/cloud9/latest/user-guide/welcome.html
- Zero-ETL integrations - AWS Glue — AWS documentation, 2026-12-05 (accessed). https://docs.aws.amazon.com/glue/latest/dg/zero-etl-using.html
- Nova 2.5 Sonic model card — AWS documentation (Bedrock User Guide), 2026-10-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html
- Reimagine business intelligence: Amazon QuickSight evolves to Amazon Quick Suite (body not retrievable) — AWS Japan Blog, 2025-10. https://aws.amazon.com/jp/blogs/news/reimagine-business-intelligence-amazon-quicksight-evolves-to-amazon-quick-suite
- AWS Marketplace helps humans and agents buy, deploy, and transact (body not retrievable) — AWS Marketplace blog, 2026-11-30. https://aws.amazon.com/blogs/awsmarketplace/aws-marketplace-helps-humans-and-agents-buy-deploy-and-transact/
- Update on support for Amazon Chime — AWS Messaging Blog, 2025-02. https://aws.amazon.com/blogs/messaging-and-targeting/update-on-support-for-amazon-chime
- Native PyTorch (TorchNeuron) overview - public beta — AWS Neuron documentation, 2026-12-05 (accessed). https://awsdocs-neuron.readthedocs-hosted.com/en/latest/frameworks/torch/pytorch-native-overview.html
- Amazon Nova Premier: our most capable model … — AWS News Blog, 2025-04-30. https://aws.amazon.com/blogs/aws/amazon-nova-premier-our-most-capable-model-for-complex-tasks-and-teacher-for-model-distillation/
- Amazon Q Business, now generally available, helps boost workforce productivity with generative AI (body not retrievable by fetch) — AWS News Blog, 2024-04-30. https://aws.amazon.com/blogs/aws/amazon-q-business-now-generally-available-helps-boost-workforce-productivity-with-generative-ai/
- Majority of Alexa now running on faster, more cost-effective Amazon EC2 Inf1 instances — AWS News Blog, 2020-11. https://aws.amazon.com/blogs/aws/majority-of-alexa-now-running-on-faster-more-cost-effective-amazon-ec2-inf1-instances/
- CLICX builds Thailand's first virtual bank end-to-end on AWS — AWS press release, 2026-12-04. https://press.aboutamazon.com/aws/2026/12/clicx-builds-thailands-first-virtual-bank-end-to-end-on-aws-to-extend-financial-inclusion-to-gig-economy-and-informal-workers-through-secure-and-accessible-services
- AWS Price List API, offer AmazonES — AWS Price List API, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonES/current/region_index.json
- AWS Price List API, offer AmazonKendra — AWS Price List API, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonKendra/current/region_index.json
- AWS Price List API, offer AmazonS3 — AWS Price List API, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/region_index.json
- AWS Price List API, offer awsagentregistry — AWS Price List API, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/awsagentregistry/current/region_index.json
- AWS Price List API, offer Kiro — AWS Price List API, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/Kiro/current/region_index.json
- AWS Price List API, offer NovaAct — AWS Price List API, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/NovaAct/current/region_index.json
- AWS Price List API, offer transcribe — AWS Price List API, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/transcribe/current/region_index.json
- Amazon Bedrock AgentCore payments supports agentic e-commerce — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/
- AI cost governance in AWS Billing and Cost Management — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-cost-governance/
- Amazon Athena powered by DuckDB, now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb
- Amazon Aurora DSQL is now generally available — AWS What's New, 2025-05-27. https://aws.amazon.com/about-aws/whats-new/2025/05/amazon-aurora-dsql-generally-available/
- Amazon Aurora DSQL now delivers up to 50% higher write throughput — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aurora-dsql-higher-write-throughput/
- Amazon Aurora DSQL now supports multi-Region peering across continents — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aurora-dsql-intercontinental-multi-region-clusters/
- Amazon Aurora serverless for MySQL now supports up to 384 ACUs — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/aurora-serverless-mysql-supports-384-acu/
- Amazon Aurora Serverless v2 is generally available — AWS What's New, 2022-04-21. https://aws.amazon.com/about-aws/whats-new/2022/04/amazon-aurora-serverless-v2
- Amazon Aurora Serverless v2 supports scaling to zero capacity — AWS What's New, 2024-11-20. https://aws.amazon.com/about-aws/whats-new/2024/11/amazon-aurora-serverless-v2-scaling-zero-capacity
- Amazon Bedrock AgentCore adds cost visibility — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/
- Amazon Bedrock AgentCore is now generally available — AWS What's New, 2025-10-13. https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available
- Amazon Bedrock AgentCore now available in four additional AWS Regions — AWS What's New, 2026-06. https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-bedrock-agentcore-four-additional-regions/
- Amazon Bedrock Custom Model Import now generally available — AWS What's New, 2024-10-21. https://aws.amazon.com/about-aws/whats-new/2024/10/amazon-bedrock-custom-model-import
- Amazon Bedrock Gateway and smart routing are now available in gated preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
- Amazon Bedrock is now generally available — AWS What's New, 2023-09-28. https://aws.amazon.com/about-aws/whats-new/2023/09/amazon-bedrock-generally-available/
- Amazon Bedrock Model Distillation is now available in preview — AWS What's New, 2024-12-03. https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-bedrock-model-distillation-preview
- Amazon Bedrock Model Distillation is now generally available — AWS What's New, 2025-05-01. https://aws.amazon.com/about-aws/whats-new/2025/05/amazon-bedrock-model-distillation-generally-available
- Amazon Bedrock now supports multi-agent collaboration (GA) — AWS What's New, 2025-03-10. https://aws.amazon.com/about-aws/whats-new/2025/03/amazon-bedrock-multi-agent-collaboration
- Amazon Bedrock now supports multi-agent collaboration (preview) — AWS What's New, 2024-12-03. https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-bedrock-multi-agent-collaboration
- Amazon Braket adds PAUSED device status — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/braket-new-device-state/
- Amazon CloudFront is now available in the AWS European Sovereign Cloud — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/cloudfront-european-sovereign-cloud
- Amazon CloudWatch Observations (preview) — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-observations-preview/
- Amazon CloudWatch Omni: agent experiments, agent cost and SLOs — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/cloudwatch-omni-agent-observability-v2/
- Amazon Connect Customer attributes evaluation scores to self-service AI agents — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-connect-customer-attributes-evaluation-scores-self-service-ai-agents/
- Amazon Connect Customer chat with your data (manager assist) GA — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-connect-customer-chat-with-data-ga/
- Amazon DynamoDB vector search now supports new inline filter operators — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/dynamodb-vector-filters/
- Amazon EBS announces Adaptive Volumes that charge for the storage you use, not the volume size you provision — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/ebs-adaptive-volumes
- Amazon EBS now supports multi-Availability Zone volumes — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/ebs-multi-az-volumes
- Amazon EC2 C9g instances are now available in additional regions — AWS What's New, 2026-11-25. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ec2-c9g-instances-additional-regions/
- Amazon EC2 C9gn instances powered by AWS Graviton5 now in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ec2-c9gn-instances-preview/
- Amazon EC2 Capacity Blocks for ML is now available in several new regions — AWS What's New, 2025-02. https://aws.amazon.com/about-aws/whats-new/2025/02/amazon-ec2-capacity-blocks-ml-new-regions
- Amazon EC2 Capacity Blocks for ML now supports search across multiple instance types and AWS Regions — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/ec2-capacity-blocks-ml-flex-search/
- Amazon EC2 Inf2 instances, optimized for generative AI, are now generally available — AWS What's New, 2023-04-13. https://aws.amazon.com/about-aws/whats-new/2023/04/amazon-ec2-inf2-instances-generative-ai-generally-available
- Amazon EC2 M6 and Amazon EC2 M5 Pro Mac instances now in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/ec2-m6-m5-pro-mac-preview/
- Amazon EC2 M9g instances now available in additional regions — AWS What's New, 2026-11-25. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ec2-m9g-instances-additional-regions/
- Amazon EC2 M9gd instances are now available in Asia Pacific (Seoul) — AWS What's New, 2026-11-25. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ec2-m9gd-asiapacific-seoul/
- Amazon EC2 Trn2 instances are generally available — AWS What's New, 2024-12-03. https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-ec2-trn2-instances-available
- Amazon EKS Auto Mode — AWS What's New, 2024-12-01. https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-eks-auto-mode/
- Amazon EKS Auto Mode now rightsizes Pods (Preview) — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/eks-auto-mode-pod-rightsizing-preview/
- Amazon EKS supports IAM for agents (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/eks-supports-iam-for-agents-preview/
- Amazon ElastiCache now supports distributed KV caching for self-hosted LLM inference — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/announcing-distributed-kv-caching-for-self-hosted-llms-with-amazon-elasticache/
- Amazon EMR 8.2 is now available — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-emr-8.2/
- Amazon EMR Serverless introduces Flex execution — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-emr-serverless/
- Amazon Ergo open weight foundation model on Amazon Bedrock — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ergo-open-weight-foundation-model-amazon-bedrock/
- Amazon FSx for NetApp ONTAP launches a new generation of file systems — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-fsx-for-netapp-ontap-third-generation/
- Amazon Kinesis Data Streams announces queues — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/kinesis-data-streams-queues/
- Amazon Neptune introduces Neptune Graph Sessions — AWS What's New, 2026-11-27. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-neptune-graph-sessions-generally-available
- Amazon Nova Premier, our most capable model for complex tasks and teacher for model distillation — AWS What's New, 2025-04-30. https://aws.amazon.com/about-aws/whats-new/2025/04/amazon-nova-premier-complex-tasks-model-distillation
- Amazon Nova Sonic speech-to-speech model available in Amazon Bedrock — AWS What's New, 2025-04-08. https://aws.amazon.com/about-aws/whats-new/2025/04/amazon-nova-sonic-speech-to-speech-conversations-bedrock/
- Amazon OpenSearch Memory is now generally available — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-opensearch-memory-generally-available/
- Amazon OpenSearch Serverless slashes entry cost in half for all collection types — AWS What's New, 2024-06. https://aws.amazon.com/about-aws/whats-new/2024/06/amazon-opensearch-serverless-entry-cost-half-collection-types
- Amazon OpenSearch Service now supports trillion-scale vector search — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/opensearch-trillion-scale-vectors/
- Amazon RDS for MySQL zero-ETL integration with Amazon Redshift is now generally available — AWS What's New, 2024-09-12. https://aws.amazon.com/about-aws/whats-new/2024/09/amazon-rds-mysql-zero-etl-integration-redshift-generally-available
- Amazon Redshift extension for DuckDB brings warehouse scale to local SQL — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-redshift-duckdb-extension/
- Amazon Redshift now supports multi-statement transactions, conflict resolution, and time travel for Apache Iceberg — AWS What's New, 2026-11-16. https://aws.amazon.com/about-aws/whats-new/2026/11/redshift-time-travel-multi-statement
- Amazon Redshift Serverless now offers 4-RPU Minimum Capacity in 7 additional AWS Regions — AWS What's New, 2026-05. https://aws.amazon.com/about-aws/whats-new/2026/05/amazon-redshift-serverless-4-rpu-seven-regions
- Amazon Redshift Serverless now supports 4 RPU Minimum Capacity Option — AWS What's New, 2025-06-30. https://aws.amazon.com/about-aws/whats-new/2025/06/amazon-redshift-serverless-4-rpu-capacity-option
- Amazon S3 Files now supports mounting from agents outside your VPC — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-files-mount-agents-outside-vpc/
- Amazon S3 increases the read request rate for general purpose buckets by up to 2x — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-increases-read-request-rate/
- Amazon S3 Metadata removes the monthly fee for live inventory tables — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-metadata-removes-monthly-fee-live-inventory-tables/
- Amazon S3 now supports reading parts of multipart uploads in progress — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-supports-reading-parts-multipart-uploads/
- Amazon S3 now supports setting S3 Intelligent-Tiering as the default storage class — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-intelligent-tiering-default-storage-class/
- Amazon S3 Tables now support writing rows directly into Apache Iceberg tables at up to 80% lower cost — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-direct-streaming-ingestion/
- Amazon S3 Vectors now supports hybrid search — AWS What's New, 2026-11-16. https://aws.amazon.com/about-aws/whats-new/2026/11/s3-vectors-hybrid-search/
- Amazon SageMaker AI asset cataloging in AWS Glue Data Catalog — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/sagemaker-ai-asset-cataloging/
- Amazon SageMaker HyperPod Inference now supports NVIDIA Dynamo — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/sagemaker-hyperpod-nvidia-dynamo/
- Amazon SageMaker HyperPod introduces Global Inference Gateway — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/sagemaker-hyperpod-global-gateway/
- Amazon SageMaker Unified Studio is now generally available — AWS What's New, 2025-03-13. https://aws.amazon.com/about-aws/whats-new/2025/03/amazon-sagemaker-unified-studio-generally-available
- Amazon VPC, AWS Transit Gateway, and AWS Cloud WAN now offer a 99.999% availability SLA for cross-Region traffic — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/vpc-tgw-cloudwan-99999-sla/
- Amazon WorkSpaces agentic capabilities (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-workspaces-agentic-preview/
- Announcing Amazon EC2 High Memory U8inh instances — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ec2-high-memory-u8inh-instances/
- Announcing Amazon EC2 M9i instances (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/ec2-m9i-instances-preview/
- Announcing Amazon EC2 Trn1 instances for high-performance, cost-effective deep learning training — AWS What's New, 2022-10-10. https://aws.amazon.com/about-aws/whats-new/2022/10/ec2-trn1-instances-high-performance-cost-effective-deep-learning-training/
- Announcing Amazon EC2 Trn3 UltraServers for faster, lower-cost generative AI training — AWS What's New, 2025-12-02. https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-ec2-trn3-ultraservers
- Announcing Amazon Nova 2 foundation models now available in Amazon Bedrock — AWS What's New, 2025-12-02. https://aws.amazon.com/about-aws/whats-new/2025/12/nova-2-foundation-models-amazon-bedrock
- Announcing AWS Assurance — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-assurance-ga/
- Announcing AWS Neuron SDK 2.27.0 (TorchNeuron private beta, vLLM on Trn3) — AWS What's New, 2025-12. https://aws.amazon.com/about-aws/whats-new/2025/12/announcing-aws-neuron-2-27
- Announcing Data as a Service for AWS Marketplace — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace-data-as-a-service/
- Announcing data groups to simplify multi-tenancy in Amazon Aurora (Preview) — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-aurora-data-groups/
- Announcing database branching for Amazon Aurora PostgreSQL (Preview) — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-branching-preview/
- Announcing database cluster groups for Amazon Aurora MySQL (Preview) — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/announcing-database-cluster-groups-amazon-aurora-mysql-preview/
- Announcing lower data warehouse base capacity configuration for Amazon Redshift Serverless (8 RPU) — AWS What's New, 2023-03. https://aws.amazon.com/about-aws/whats-new/2023/03/lower-data-warehouse-base-capacity-configuration-amazon-redshift-serverless
- Announcing metal size for Amazon EC2 G7 instances — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-g7-metal-size/
- Announcing new Amazon EC2 compute optimized C9a instances (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/ec2-c9a-instances-preview/
- Announcing the general availability of a new AWS Local Zone in Bogota, Colombia — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-local-zone-bogota-colombia/
- Announcing up to 45% price reduction for Amazon EC2 NVIDIA GPU-accelerated instances — AWS What's New, 2025-06-05. https://aws.amazon.com/about-aws/whats-new/2025/06/pricing-usage-model-ec2-instances-nvidia-gpus/
- Aurora PostgreSQL now supports integration with Amazon S3 Tables (Preview) — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-s3-tables-preview/
- AWS AI Factories now bring Anthropic and OpenAI models on-premises — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/
- AWS announces Amazon EC2 Inf2 instances (Preview) — AWS What's New, 2022-11-29. https://aws.amazon.com/about-aws/whats-new/2022/11/aws-announces-amazon-ec2-inf2-instances-preview
- AWS announces ExtendDB 1.0 — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-extenddb-1-0/
- AWS announces gated preview of Amazon EC2 at the edge — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/announces-amazon-ec2-at-the-edge-preview/
- AWS announces general availability of Amazon Aurora MySQL zero-ETL integration with Amazon Redshift — AWS What's New, 2023-11-07. https://aws.amazon.com/about-aws/whats-new/2023/11/aws-general-availability-amazon-aurora-mysql-zero-etl-integration-redshift/
- AWS announces general availability of Amazon Q Developer — AWS What's New, 2024-04-30. https://aws.amazon.com/about-aws/whats-new/2024/04/amazon-q-developer-generally-available/
- AWS announces general availability of AWS Interconnect - multicloud connectivity with Microsoft Azure — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-announces-AWS-interconnect-multicloud-azure-ga/
- AWS announces preview of AWS Credential Daemon — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-credential-daemon/
- AWS announces the Multicloud Placement Advisor — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/multicloud-placement-advisor/
- AWS announces the public preview of AWS IAM Credential Broker — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-iam-credential-broker-preview/
- AWS Backup now protects on-premises and self-managed workloads — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-backup-on-premises-self-managed-workloads/
- AWS Certificate Manager announces Essentials and Pro plans — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-certificate-manager-essentials-pro-plans/
- AWS Cloud WAN Policy Dry Run with AWS Ops Agent for networking (preview) (AWS What's New) — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/announcing-AWS-ops-agent-for-networking-preview/
- AWS Context is now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/
- AWS Continuum for agents (gated preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-continuum-for-agents-gated-preview/
- AWS Continuum for penetration testing: continuous penetration testing and threat modeling now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/continuum-continuous-pentest-ga/
- AWS Forward Deployed Engineering Competency for Services Partners — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/fde-competency-services-partners/
- AWS Glue 6.1 delivers up to 40% lower costs — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-61-lower-costs-lineage-iceberg/
- AWS Glue Data Catalog adds Snowflake and Databricks integrations for search and query — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-third-party-catalog-integrations/
- AWS Glue Data Catalog now supports automatic metadata ingestion, annotation, and semantic search — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-semantic-search/
- AWS Glue now offers AWS Graviton-based workers — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-graviton-processors-lower-costs/
- AWS Greenlight (Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview
- AWS IAM agent and workload identity (preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-iam-agent-workload-identity/
- AWS IAM extends trusted identity propagation to IAM federation and IAM Roles Anywhere — AWS What's New, 2026-11-25. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-iam/
- AWS Interconnect - last mile is now generally available with AT&T — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/interconnect-last-mile-ga-att/
- AWS Lambda adds support for GPU instances on Lambda Managed Instances — AWS What's New, 2026-11-18. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-lambda-gpu-managed-instances/
- AWS Lambda now supports a 30-minute timeout for on-demand Event Functions — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-lambda-30-minute-ondemand-event-functions/
- AWS Lambda now supports orchestrating MicroVMs with Lambda durable functions — AWS What's New, 2026-11-25. https://aws.amazon.com/about-aws/whats-new/2026/11/lambda-durable-microvm/
- AWS Marketplace agent mode now helps you assess, buy, and deploy solutions — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace/aws-marketplace-agent-mode-expansion
- AWS Marketplace now offers Express Checkout for buyers without an AWS account — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace-express-checkout/
- AWS Network Firewall introduces automated Internet firewall (Preview) — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/network-firewall-automated-internet/
- AWS Ops Agent (formerly AWS DevOps Agent) supports constellations — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-constellations/
- AWS Ops Agent adds domain expertise — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-adds-domain-expertise/
- AWS Ops Agent code change risk analysis is now generally available — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/ops-agent-code-change-analysis/
- AWS Ops Agent for FinOps (preview), formerly AWS FinOps Agent — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-finops/
- AWS Quick and Kiro integration and a shared license — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-kiro-integration-shared-license/
- AWS Quick for industry verticals (preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-for-industry-verticals-preview/
- AWS Quick proactive capabilities (preview) — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-proactive-capabilities/
- AWS Security Hub extends unified security management to Google Cloud Platform — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/security-hub-gcp/
- AWS Security Hub now detects when vulnerable software is running on Amazon EC2 instances — AWS What's New, 2026-11-16. https://aws.amazon.com/about-aws/whats-new/2026/11/security-hub-detects-vulnerable-software/
- AWS Service Availability Updates (June 2026) — AWS What's New, 2026-06-30. https://aws.amazon.com/about-aws/whats-new/2026/06/aws-service-availability/
- AWS Service Availability Updates (October 2025) — AWS What's New, 2025-10-07. https://aws.amazon.com/about-aws/whats-new/2025/10/aws-service-availability
- AWS service changes (May 2025) — AWS What's New, 2025-05-20. https://aws.amazon.com/about-aws/whats-new/2025/05/aws-service-changes
- AWS Sign-In now supports Enterprise-Managed Authorization for AI agents — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-sign-in-ema-idjag/
- AWS STS announces GetScopedCredentials — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/sts-getscopedcredentials/
- AWS Systems Manager Automation now automates operational tasks in Azure and Google Cloud — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/systems-manager-multicloud-automation/
- AWS Transform for mainframe modernization build agent (preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-transform-mainframe-build-agent/
- AWS WAF announces automated discovery and protection for LLM, MCP, and A2A endpoints — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/waf-ai-endpoint-discovery-protection/
- Boost generative AI application development with Agents for Amazon Bedrock — AWS What's New, 2023-11-28. https://aws.amazon.com/about-aws/whats-new/2023/11/boost-generative-ai-development-agents-bedrock
- Claude Managed Agents for Amazon Bedrock now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
- Custom Model Import for Amazon Bedrock (preview) — AWS What's New, 2024-04. https://aws.amazon.com/about-aws/whats-new/2024/04/custom-model-import-amazon-bedrock
- Amazon EC2 P7-VeraRubin UltraServers and P7-Rubin instances are now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-p7-verarubin-rubin-available/
- Enable generative AI applications to complete tasks in just a few clicks (Agents for Amazon Bedrock preview) — AWS What's New, 2023-07. https://aws.amazon.com/about-aws/whats-new/2023/07/enable-generative-ai-applications-complete-tasks
- Introducing AI agents and tools in AWS Marketplace — AWS What's New, 2025-07-16. https://aws.amazon.com/about-aws/whats-new/2025/07/ai-agents-tools-aws-marketplace
- Introducing Amazon EC2 Inf1 Instances, high performance and the lowest cost machine learning inference in the cloud — AWS What's New, 2019-12-03. https://aws.amazon.com/about-aws/whats-new/2019/12/introducing-amazon-ec2-inf1-instances-high-performance-and-the-lowest-cost-machine-learning-inference-in-the-cloud
- Introducing Amazon EC2 T9g instances based on Graviton5 — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/ec2-t9g-instances-ga/
- Introducing Amazon Nova 2 Omni in Preview — AWS What's New, 2025-12-02. https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-nova-2-omni-preview
- Introducing AWS Continuum for software supply chain (Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/continuum-software-supply-chain-preview/
- Introducing AWS Continuum for threats (Gated Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-continuum-for-threats-gated-preview/
- Introducing AWS Nitro Sandboxes on Amazon EKS, ECS and EC2 — AWS What's New, 2026-11-09. https://aws.amazon.com/about-aws/whats-new/2026/11/nitro-sandboxes-eks-ecs-ec2/
- Introducing High-Frequency Graviton5-based Amazon EC2 X9gdz instances — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/high-frequency-graviton5-ec2-x9gdz/
- Introducing memory-optimized Amazon EC2 X9g and X9gd instances — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/memory-optimized-ec2-x9g-x9gd-instances/
- Introducing storage-optimized Amazon EC2 I9g and I9ge instances — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-i9g-and-i9ge-instances/
- Introducing the next generation of Amazon SageMaker — AWS What's New, 2024-12-03. https://aws.amazon.com/about-aws/whats-new/2024/12/next-generation-amazon-sagemaker
- Introducing the next version of Amazon Aurora Serverless in preview — AWS What's New, 2020-12-01. https://aws.amazon.com/about-aws/whats-new/2020/12/introducing-the-next-version-of-amazon-aurora-serverless-in-preview/
- New AWS Local Zone in Hanoi, Vietnam — AWS What's New, 2026-06-19. https://aws.amazon.com/about-aws/whats-new/2026/06/aws-local-zones-hanoi-vietnam/
- OpenAI GPT-5.6 Sol, Terra, and Luna now generally available on Amazon Bedrock — AWS What's New, 2026-07-09. https://aws.amazon.com/about-aws/whats-new/2026/07/openai-gpt-sol-terra/
- OpenAI GPT-6.2 Astra and GPT-6.2 Sol are now generally available on Amazon Bedrock — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/openai-gpt-6-2-astra-sol-amazon-bedrock/
- Quick Docs (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-docs-preview/
- Amazon Redshift Serverless now lets you run SQL within seconds with no setup — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/redshift-serverless-express-configuration/
- Reintroducing AWS Amplify for web apps that go live in under a minute — AWS What's New, 2026-11-30. https://aws.amazon.com/about-aws/whats-new/2026/11/reintroducing-aws-amplify-for-web-apps/
- Second-generation AWS Outposts racks now supported in the AWS Asia Pacific (Osaka) Region — AWS What's New, 2026-11-20. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-outposts-racks-osaka/
- Second-generation AWS Outposts racks now supported in the AWS European Sovereign Cloud (Germany) Region — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-outposts-thf-european-sovereign/
- Simplified external tool integration for AgentCore harness (public preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-connections-preview/
- The next generation of Amazon OpenSearch Serverless is now generally available — AWS What's New, 2026-05-28. https://aws.amazon.com/about-aws/whats-new/2026/05/amazon-opensearch-serverless-next-generation-generally-available/
- Amazon-FMR/Ergo — Hugging Face, 2026-12-01. https://huggingface.co/Amazon-FMR/Ergo
- Kiro changelog — Kiro, 2026-12-04. https://kiro.dev/changelog/
- Amazon Ergo is now available in Kiro — Kiro (AWS), 2026-12-01. https://kiro.dev/blog/ergo/
- Benchmarking coding agents on the work developers bring to Kiro (KiroBench) — Kiro (AWS), 2026-11-25. https://kiro.dev/blog/kirobench/
- Introducing Kiro for VS Code — Kiro (AWS), 2026-11-20. https://kiro.dev/blog/kiro-for-vs-code/
- Kiro blog index — Kiro (AWS), 2026-12-05. https://kiro.dev/blog/
- Kiro is generally available: Build with your team in the IDE and terminal — Kiro (AWS), 2025-11-17. https://kiro.dev/blog/general-availability/
- Shared Kiro Crew: one AI agent workspace for your whole team — Kiro blog (AWS), 2026-11-30. https://kiro.dev/blog/crew-for-teams/
- Strands Box — Strands Agents (AWS), 2026-11-05. https://strandsagents.com/box/

### Google primary (104)

Google, Google Cloud, Google DeepMind and Alphabet pages, documentation and price lists (Alphabet SEC filings sit under filings).

- Agent Payments Protocol — AP2, 2026-12-05 (accessed). https://ap2-protocol.org/
- Gemini 4 Carbon: our next frontier model — blog.google, 2026-10-28. https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/
- 7 highlights and announcements from Google Cloud Next '26 — Google, 2026-04-24. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-next-26-recap/
- Available regions for Gemini API and Google AI Studio — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/available-regions
- Bard becomes Gemini: Try Ultra 1.0 and a new mobile app today — Google, 2024-02-08. https://blog.google/products/gemini/bard-gemini-advanced-app/
- Cloud Next '26: Momentum and innovation at Google scale — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/
- Gemini Developer API pricing — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/pricing
- Gemini image generation got it wrong. We'll do better. — Google, 2024-02-23. https://blog.google/products/gemini/gemini-image-generation-issue/
- Gemini update, August 2024 — Google, 2024-08-28. https://blog.google/products/gemini/google-gemini-update-august-2024/
- Google agreement to acquire Wiz — Google, 2025-03-18. https://blog.google/inside-google/company-announcements/google-agreement-acquire-wiz/
- Google Antigravity — Pricing — Google, 2026-12-05 (accessed). https://antigravity.google/pricing
- Google Cloud Service Health summary — Google, 2026-12-05 (accessed). https://status.cloud.google.com/summary
- Introducing Gemini 2.0: our new AI model for the agentic era — Google, 2024-12-11. https://blog.google/technology/google-deepmind/google-gemini-ai-update-december-2024/
- Introducing Gemini 4 Neon — Google, 2026-11-18. https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
- Ironwood: The first Google TPU for the age of inference — Google, 2025-04-09. https://blog.google/products/google-cloud/ironwood-tpu-age-of-inference/
- Jules is now available — Google, 2025-08-06. https://blog.google/technology/google-labs/jules-now-available/
- Models (Gemini API) — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/models
- Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
- The latest AI news we announced in October 2026 — Google, 2026-11-02. https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-october-2026/
- Gemini 4 Argon — Google (blog.google), 2026-09-30. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/
- Gemini 4 Carbon is now available — Google (blog.google), 2026-11-10. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
- Google Australia blog (Digital Future Initiative A$1B) — Google (The Keyword), 2026-12-05 (accessed). https://blog.google/intl/en-au/
- PaLM API deprecation — Google AI for Developers, 2026-12-05 (accessed). https://ai.google.dev/palm_docs/deprecation
- Accelerator-optimized pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/compute/pricing/accelerator-optimized
- Agent Platform pricing: Gemini and Google models — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
- Agent Platform pricing: Gemini and Google models (redirect target) — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/pricing
- Agent Search (Vertex AI Search) pricing — Google Cloud, 2026-12-05. https://cloud.google.com/generative-ai-app-builder/pricing
- BigQuery release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
- Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
- Cloud TPU release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
- Gemini 3.1 Pro (Vertex AI model page) — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/3-1-pro
- Gemini 3.1 Pro on Gemini CLI, Gemini Enterprise and Vertex AI — Google Cloud, 2026-02-19. https://cloud.google.com/blog/products/ai-machine-learning/gemini-3-1-pro-on-gemini-cli-gemini-enterprise-and-vertex-ai
- Gemini Enterprise Agent Platform (Agent Builder) release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/agent-builder/release-notes
- Gemini Enterprise Agent Platform pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
- Gemini Enterprise editions — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/enterprise/docs/editions
- Gemini Enterprise release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
- Gemini for business — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/gemini
- Gemini for Google Cloud pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/gemini/pricing
- Gemini Online Inference API SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
- Generative AI locations — Google Cloud, 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations
- Generative AI on Agent Platform quotas and system limits — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/docs/quotas
- Generative AI on Vertex AI release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes
- GKE on AWS deprecation announcement — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/kubernetes-engine/multi-cloud/docs/aws/deprecations/deprecation-announcement
- Google Cloud locations — Google Cloud, 2026-03-27. https://cloud.google.com/about/locations
- Google Cloud MCP servers release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/mcp/release-notes
- Google Cloud Press Corner index (NTT DATA Gemini for Healthcare) — Google Cloud, 2026-11-10. https://www.googlecloudpresscorner.com/
- Google Cloud Service Health incident 41E5S3mkTGDfkZuJZH5k (Vertex AI Gemini API) — Google Cloud, 2026-02-27. https://status.cloud.google.com/incidents/41E5S3mkTGDfkZuJZH5k
- Google Cloud Service Health incident ow5i3PPK96RduMcb1SsW — Google Cloud, 2025-06-12. https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
- Google Distributed Cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/distributed-cloud
- Google for Startups Cloud Program — AI — Google Cloud, 2026-12-05. https://cloud.google.com/startup/ai
- Model Armor — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/security/products/model-armor
- Next '26 day 1 recap — Google Cloud, 2026-04-23. https://cloud.google.com/blog/topics/google-cloud-next/next26-day-1-recap
- Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
- Security Command Center pricing (Model Armor section) — Google Cloud, 2026-12-05. https://cloud.google.com/security-command-center/pricing
- Sovereign cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/sovereign-cloud
- Standard PayGo — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota
- Standard PayGo / dynamic shared quota — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota
- Text-to-Speech pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/text-to-speech/pricing
- TPU regions and zones — Google Cloud, 2026-12-05. https://docs.cloud.google.com/compute/docs/regions-zones/tpu-regions-zones
- Vertex AI deprecations — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/docs/deprecations
- Vertex AI legacy models — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/docs/legacy/legacy-models
- VPC network pricing — Google Cloud, 2026-12-05. https://cloud.google.com/vpc/network-pricing
- Announcing Ironwood TPUs General Availability and new Axion VMs — Google Cloud blog, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
- Announcing official MCP support for Google services — Google Cloud blog, 2025-12-10. https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services
- Expanding Google Antigravity for enterprise customers — Google Cloud blog, 2026-08-21. https://cloud.google.com/blog/products/ai-machine-learning/expanding-google-antigravity-for-enterprise-customers
- Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
- GKE Enterprise is now generally available (with Sep 2025 editor's note) — Google Cloud blog, 2023. https://cloud.google.com/blog/products/containers-kubernetes/gke-enterprise-is-now-ga/
- Google completes acquisition of Wiz — Google Cloud blog, 2026-03-11. https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz
- Introducing Looker Modeler — Google Cloud blog, 2023-03-29. https://cloud.google.com/blog/products/data-analytics/introducing-looker-modeler
- Introducing Trillium, sixth-generation TPUs — Google Cloud blog, 2024-05-15. https://cloud.google.com/blog/products/compute/introducing-trillium-6th-gen-tpus
- Looker: the next evolution of business intelligence (Data Studio is now Looker Studio) — Google Cloud blog, 2022-10-11. https://cloud.google.com/blog/products/data-analytics/looker-next-evolution-business-intelligence-data-studio
- Run Gemini and AI on-prem with Google Distributed Cloud — Google Cloud blog, 2025-04-09. https://cloud.google.com/blog/products/ai-machine-learning/run-gemini-and-ai-on-prem-with-google-distributed-cloud
- Welcome to Gemini at Work 2026: Introducing the Gemini agent — Google Cloud blog, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
- What Google Cloud announced in AI this month — Google Cloud blog, 2026-11-03. https://cloud.google.com/blog/products/ai-machine-learning/what-google-cloud-announced-in-ai-this-month
- Agent quotas — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas
- AlloyDB release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/alloydb/docs/release-notes
- Data residency — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
- Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
- Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
- Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
- Gemini Enterprise locations — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/locations
- Google Cloud docs - Pathways on Cloud — Google Cloud docs, 2026-12-05. https://docs.cloud.google.com/ai-hypercomputer/docs/workloads/pathways-on-cloud/pathways-intro
- Google Cloud TPU docs (v5e, v5p, v6e system architecture) — Google Cloud docs, (date not recorded). https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm
- Google models (Agent Platform) — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models
- GPU machine types — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/compute/docs/gpus
- GPU regions and zones — Google Cloud Docs, 2026-12-05 (accessed). https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones
- Model versions and lifecycle — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
- Run a calculation on a Cloud TPU VM using PyTorch (deprecation notice) — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/run-calculation-pytorch
- Standard PayGo — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
- TPU regions and zones — Google Cloud docs, 2026-12-02. https://docs.cloud.google.com/tpu/docs/regions-zones
- TPU7x (Ironwood) — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/tpu7x
- Meet TPU 8i Max and TPU 8tx… — Google Cloud on X, 2026-11-09. https://x.com/googlecloud/status/2119792125197836330
- Google Announces Digital Infrastructure Expansion, Local Jobs, Water Replenishment and Clean Energy Initiatives with US$15 Billion Malaysia Investment — Google Cloud Press Corner, 2026-11-04. https://www.googlecloudpresscorner.com/2026-11-04-Google-Announces-Digital-Infrastructure-Expansion-Local-Jobs-Water-Replenishment-and-Clean-Energy-Initiatives-with-US-15-Billion-Malaysia-Investment
- Google Cloud Launches New Cloud Region in Thailand — Google Cloud Press Corner, 2026-01-21. https://www.googlecloudpresscorner.com/2026-01-21-Google-Cloud-Launches-New-Cloud-Region-in-Thailand,-Bolstering-its-Commitment-to-Advancing-the-Countrys-AI-Driven-Digital-Economy
- Tech Mahindra and Google Cloud Expand Strategic Partnership to Scale Agentic AI Across Global Enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
- Gemini 3 Pro model card PDF — Google DeepMind, (date not recorded). https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf
- Gemini 4 Argon model card — Google DeepMind, 2026-10-13. https://deepmind.google/models/model-cards/gemini-4-argon/
- Gemini 2.5: Updates to our family of thinking models — Google Developers Blog, 2025-06-17. https://developers.googleblog.com/en/gemini-2-5-thinking-model-updates/
- Google Cloud donates A2A to Linux Foundation — Google Developers Blog, 2025-06. https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/
- The next chapter of the Gemini era for developers — Google Developers Blog, 2024-12-11. https://developers.googleblog.com/en/the-next-chapter-of-the-gemini-era-for-developers/
- Bringing our first cloud region to Aotearoa New Zealand — Google NZ blog, 2022-08-09. https://blog.google/intl/en-nz/company-news/2022_08_bringing-our-first-cloud-region-to-nz/
- Google Workspace pricing (prices not machine-readable) — Google Workspace, 2026-12-05 (accessed). https://workspace.google.com/pricing
- Duet AI for Google Workspace now generally available — Google Workspace blog, 2023-08-29. https://workspace.google.com/blog/product-announcements/duet-ai-in-workspace-now-available
- (title not recorded) — Google Workspace Updates, 2024-02. https://workspaceupdates.googleblog.com/2024/02/gemini-for-google-workspace.html

### Anthropic, OpenAI and NVIDIA primary (18)

The labs' and NVIDIA's own pages and releases.

- Anthropic and Amazon expand collaboration for up to 5 GW of new compute — Anthropic, 2026-04-20. https://www.anthropic.com/news/anthropic-amazon-compute
- Anthropic expands Google and Broadcom compute partnership — Anthropic, 2026-04-06. https://www.anthropic.com/news/google-broadcom-partnership-compute
- Anthropic newsroom — Anthropic, 2026-12-05 (accessed). https://www.anthropic.com/news
- Anthropic prices initial public offering — Anthropic, 2026-11-18. https://www.anthropic.com/news/anthropic-prices-initial-public-offering
- Claude Fable 5.2 and Mythos 5.2 — Anthropic, 2026-11-09. https://www.anthropic.com/news/claude-fable-and-mythos-5-2
- Claude Opus 5.5 — Anthropic, 2026-09-22. https://www.anthropic.com/news/claude-opus-5-5
- Expanding our use of Google Cloud TPUs and services — Anthropic, 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
- IPO close — Anthropic, 2026-11-20. https://www.anthropic.com/news/ipo-close
- New ways to build with Claude on AWS — Anthropic, 2026-12-02. https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws
- Plans & Pricing — Anthropic, 2026-12-05 (accessed). https://claude.com/pricing
- Pricing — Claude API Docs — Anthropic, 2026-12-05 (accessed). https://platform.claude.com/docs/en/about-claude/pricing
- Supported countries and regions — Anthropic, 2026-12-05 (accessed). https://www.anthropic.com/supported-countries
- OpenAI and Amazon Announce Strategic Partnership — Business Wire, 2026-02-27. https://www.businesswire.com/news/home/20260227557827/en/OpenAI-and-Amazon-Announce-Strategic-Partnership
- Google Cloud and NVIDIA Announce General Availability of NVIDIA Vera Rubin Infrastructure — NVIDIA, 2026-10-21. https://blogs.nvidia.com/blog/google-cloud-vera-rubin-infrastructure/
- AWS and NVIDIA to Deliver 2 Million Additional GPUs and Next-Generation Infrastructure for Agentic and Physical AI — NVIDIA Newsroom, 2026-08-26. https://nvidianews.nvidia.com/news/aws-and-nvidia-to-deliver-2-million-additional-gpus-and-next-generation-infrastructure-for-agentic-and-physical-ai
- OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
- OpenAI and AWS expand partnership at re:Invent — OpenAI, 2026-12-01. https://openai.com/index/openai-aws-reinvent-2026/
- The next chapter of the Microsoft–OpenAI partnership — OpenAI, 2025-10-28. https://openai.com/index/next-chapter-of-microsoft-openai-partnership/

### SEC and financial filings (37)

EDGAR filings, investor-relations releases (Amazon, Alphabet, Microsoft, Broadcom) and earnings-call transcripts, including third-party and machine-translated transcripts.

- Amazon Q1 2026 earnings report — About Amazon, 2026-04-29. https://www.aboutamazon.com/md/news/company-news/amazon-earnings-q1-2026-report
- Amazon Q3 2026 earnings report — About Amazon, 2026-10-29. https://aboutamazon.com/news/company-news/amazon-earnings-q3-2026-report
- Amazon Q4 2025 earnings report — About Amazon, 2026-02-05. https://aboutamazon.com/news/company-news/amazon-earnings-q4-2025-report
- Andy Jassy on AWS revenue growth, Q2 2026 — About Amazon, 2026-07-30. https://www.aboutamazon.com/md/news/company-news/amazon-ceo-andy-jassy-aws-revenue-growth-q2-2026-earnings
- AWS growth and AI demand: Q3 2026 earnings — About Amazon, 2026-10-30. https://www.aboutamazon.com/news/company-news/aws-growth-ai-demand-q3-2026-earnings
- 2026 Q1 Earnings Call transcript — Alphabet, 2026-04-29. https://s206.q4cdn.com/479360582/files/doc_events/2026/Apr/29/2026_Q1_Earnings_Transcript.pdf
- 2026 Q2 Earnings Call transcript — Alphabet, 2026-07-22. https://s206.q4cdn.com/479360582/files/doc_events/2026/Jul/22/2026_Q2_Earnings_Transcript.pdf
- Alphabet 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
- Alphabet Q1 2026 results (8-K Ex. 99.1) — Alphabet Q1 2026 earnings release, 2026-04-29. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000043/googexhibit991q12026.htm
- Alphabet Q2 2026 results (8-K Ex. 99.1) — Alphabet Q2 2026 earnings release, 2026-07-22. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000066/googexhibit991q22026.htm
- Amazon.com Announces First Quarter Results (2025) — Amazon IR, 2025-05-01. https://ir.aboutamazon.com/news-release/news-release-details/2025/Amazon-com-Announces-First-Quarter-Results/default.aspx
- Amazon.com Announces Second Quarter Results — Amazon IR, 2026-07-30. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Second-Quarter-Results/
- Amazon.com Announces Second Quarter Results (2025) — Amazon IR, 2025-07-31. https://ir.aboutamazon.com/news-release/news-release-details/2025/Amazon-com-Announces-Second-Quarter-Results/default.aspx
- Amazon.com Announces Third Quarter Results — Amazon IR, 2026-10-29. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
- Amazon.com Announces Third Quarter Results (2025) — Amazon IR, 2025-10-30. https://ir.aboutamazon.com/news-release/news-release-details/2025/Amazon-com-Announces-Third-Quarter-Results/default.aspx
- Q3 2024 earnings call remarks — Google, 2024-10-29. https://blog.google/inside-google/message-ceo/alphabet-earnings-q3-2024/
- Q3 earnings call: Remarks from our CEO — Google, 2025-10-29. https://blog.google/inside-google/message-ceo/alphabet-earnings-q3-2025/
- Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
- AWS at re:Invent 2026: betting on faster AI infrastructure (Technical Innovations keynote) — Investing.com, 2026-12-03. https://www.investing.com/news/transcripts/aws-at-reinvent-2026-betting-on-faster-ai-infrastructure-93CH-5065213
- Amazon Q3 Earnings Call Full Transcript (AI-assisted translation) — iTiger, 2026-10-29. https://www.itiger.com/news/1163291845
- Amazon.com Q3 earnings call highlights — MarketBeat, 2026-10-29. https://www.marketbeat.com/instant-alerts/transcript-amazoncom-q3-earnings-call-highlights-2026-10-29/
- Microsoft FY26 Q2 press release — Microsoft IR, 2026-01-28. https://www.microsoft.com/en-us/investor/earnings/fy-2026-q2/press-release-webcast
- Microsoft FY26 Q4 press release — Microsoft IR, 2026-07-29. https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast
- Microsoft FY27 Q1 press release — Microsoft IR, 2026-10-28. https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast
- Alphabet Q2 2025 earnings call transcript — Motley Fool, 2025-07-23. https://www.fool.com/earnings/call-transcripts/2025/07/23/alphabet-googl-q2-2025-earnings-call-transcript/
- Amazon (AMZN) Q4 2025 Earnings Call Transcript — Motley Fool, 2026-02-05. https://www.fool.com/earnings/call-transcripts/2026/02/05/amazon-amzn-q4-2025-earnings-call-transcript/
- Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
- Amazon Q1 2026 earnings release — SEC EDGAR, 2026-04-29. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000012/amzn-20260331xex991.htm
- Amazon Q2 2026 earnings release — SEC EDGAR, 2026-07-30. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000024/amzn-20260630xex991.htm
- Amazon Q3 2026 earnings release — SEC EDGAR, 2026-10-29. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm
- Amazon.com Form 10-Q for the quarter ended 2026-09-30 — SEC EDGAR, 2026-10-30. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm
- Anthropic, PBC filings (S-1 2026-10-26; S-1/A; S-1MEF) — SEC EDGAR, 2026-11-20. https://www.sec.gov/cgi-bin/browse-edgar?company=anthropic&type=S-1&dateb=&owner=include&count=40&action=getcompany
- Broadcom Inc. Form 8-K — SEC EDGAR, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
- Blackstone Digital Infrastructure Trust 8-K Exhibit 99.1 (AWS JV) — SEC filing, 2026-11-16. https://www.sec.gov/Archives/edgar/data/0002100161/000119312526461954/d115778dex991.htm
- Alphabet (GOOGL) Q3 2026 Earnings Call Transcript — The Motley Fool, 2026-10-29. https://www.fool.com/earnings/call-transcripts/2026/10/29/alphabet-googl-q3-2026-earnings-call-transcript/
- Amazon (AMZN) Q1 2026 Earnings Call Transcript — The Motley Fool, 2026-04-29. https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/
- Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/

### Independent benchmarks, surveys and usage data (43)

Artificial Analysis, SemiAnalysis, MLCommons, OpenRouter, LMArena and its mirrors, Epoch AI, SWE-bench and Terminal-Bench boards, developer surveys and package-download statistics.

- Amazon Ergo model page — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
- API providers leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/providers
- Artificial Analysis homepage (Capability Index) — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/
- Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
- Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
- Gemini 3 Pro: everything you need to know — Artificial Analysis, 2025-11-18. https://artificialanalysis.ai/articles/gemini-3-pro-everything-you-need-to-know
- LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
- Nova 2.0 Lite (high) model page — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/models/nova-2-0-lite-reasoning
- Speech to Speech leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/speech-to-speech
- Apple Intelligence Foundation Language Models (arXiv 2407.21075) — arXiv:2407.21075, 2024-07-29. https://arxiv.org/html/2407.21075v1
- LMArena Agent Index — BenchLeader, 2026-12-05 (accessed). https://www.benchleader.com/benchmarks/lmarena_agent_index
- SWE-Bench Pro benchmark review — Epoch AI, 2026-12-05. https://epoch.ai/benchmarks/swe-bench-pro/review
- MLCommons inference results v6.0 — GitHub, 2026-12-05 (accessed). https://github.com/mlcommons/inference_results_v6.0/tree/main/closed
- WebDev Arena pages (403 on direct fetch; search snippets) — LMArena, 2026-11. https://arena.ai/leaderboard/code/webdev
- Visual Studio Marketplace item pages (Amazon Q, Kiro for VS Code and others) — Microsoft, 2026-12-05 (accessed). https://marketplace.visualstudio.com/items?itemName=AmazonWebServices.amazon-q-vscode
- MLCommons result repositories on GitHub (training and inference results) — MLCommons, 2026-12-05 (accessed). https://github.com/mlcommons/training_results_v5.0
- MLCommons inference_results_v5.0 Google systems — MLCommons (GitHub), 2026-12-05. https://github.com/mlcommons/inference_results_v5.0/tree/main/closed/Google/systems
- MLCommons result repositories on GitHub — MLCommons (GitHub), 2026-12-05 (accessed). https://github.com/mlcommons/inference_results_v5.1/tree/main/closed
- MLCommons result repositories on GitHub — MLCommons (GitHub), 2026-12-05 (accessed). https://github.com/mlcommons/training_results_v5.1
- MLCommons results repos (training v5.0-v6.0, inference v5.0-v6.0) — MLCommons (GitHub), 2026-12-05. https://github.com/mlcommons/training_results_v6.0
- MLCommons training_results_v5.0 Google systems — MLCommons (GitHub), 2026-12-05. https://github.com/mlcommons/training_results_v5.0/tree/main/Google/systems
- npm registry downloads API (last month) — npm, 2026-12-05. https://api.npmjs.org/downloads/point/last-month/@openai/codex
- Amazon Ergo 1.0 providers — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/amazon/ergo-1.0
- OpenRouter Apps — OpenRouter, 2026-12-05. https://openrouter.ai/apps
- OpenRouter Rankings — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/rankings
- LMArena text results — Pydantic AI Model Registry, 2026-12-04. https://pydantic.dev/models/benchmarks/lmarena/
- google-adk — PyPI, 2026-12-03. https://pypi.org/project/google-adk/
- PyPI a2a-sdk — PyPI, 2026-11-30. https://pypi.org/project/a2a-sdk/
- pypistats: strands-agents — pypistats.org, 2026-12-05 (accessed). https://pypistats.org/api/packages/strands-agents/recent
- SWE-Bench Pro (public) leaderboard — Scale Labs, 2026-12-05. https://labs.scale.com/leaderboard/swe_bench_pro_public
- Amazon's AI Resurgence: AWS & Anthropic's Multi-Gigawatt Trainium Expansion — SemiAnalysis, 2025-09-03. https://newsletter.semianalysis.com/p/amazons-ai-resurgence-aws-anthropics-multi-gigawatt-trainium-expansion
- Amazon's Trainium Takes a Strike at the Training King — SemiAnalysis, 2026-10-23. https://newsletter.semianalysis.com/p/amazons-trainium-takes-a-strike-at
- Anthropic Growth and Bedrock Mix Drive AWS Margins Higher While Peers Lag — SemiAnalysis, 2026-05-27. https://newsletter.semianalysis.com/p/anthropic-growth-and-bedrock-mix
- AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
- The Everything Store Now Sells Annapurna Silicon — SemiAnalysis, 2026-12-04. https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna
- The Iron(wood) Throne — SemiAnalysis, 2026-11-05. https://newsletter.semianalysis.com/p/tpu-strikes-the-king
- SemiAnalysis InferenceX GitHub — SemiAnalysis (GitHub), 2026-12-05. https://github.com/SemiAnalysisAI/InferenceX
- InferenceX (page self-describes as unofficial copy) — SemiAnalysis InferenceX, 2026-12-05 (accessed). https://inferencex.semianalysis.com/
- Stack Overflow Developer Survey 2026 - AI — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/ai
- Stack Overflow Developer Survey 2026 - AI tool usage data — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/ai/data/ai-select
- Stack Overflow Developer Survey 2026 — Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
- The results of the 2026 Developer Survey are here! — Stack Overflow, 2026-10-06. https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/
- terminal-bench@2.1 leaderboard — tbench.ai, 2026-05-01. https://www.tbench.ai/leaderboard/terminal-bench/2.1

### Analysts and press (138)

News outlets, trade press, analyst and research firms (including Synergy, Menlo Ventures and Gartner pages), keynote recaps and transcripts, and investor-news sites.

- Alphabet Q3 2026 earnings — 9to5Google, 2026-10-28. https://9to5google.com/2026/10/28/alphabet-q3-2026-earnings/
- Android XR glasses pre-order — 9to5Google, 2026-11-05. https://9to5google.com/2026/11/05/android-xr-glasses-pre-order/
- Gemini Live camera & screen sharing widely available — 9to5Google, 2025-05-30. https://9to5google.com/2025/05/30/gemini-live-camera-screen-wide/
- Gemini Live camera and screen sharing free — 9to5Google, 2025-04-16. https://9to5google.com/2025/04/16/gemini-live-camera-free/
- Google Agentspace — 9to5Google, 2024-12-13. https://9to5google.com/2024/12/13/google-agentspace/
- Google launches Gemini Enterprise — 9to5Google, 2025-10-09. https://9to5google.com/2025/10/09/google-gemini-enterprise/
- Google Workspace price increase 2025 — 9to5Google, 2025-01-15. https://9to5google.com/2025/01/15/google-workspace-price-increase-2025/
- Google Workspace: Duet AI becomes Gemini — 9to5Google, 2024-02-21. https://9to5google.com/2024/02/21/google-workspace-gemini/
- @IT: KDDI Sakai DC uses Google sovereign cloud — @IT (ITmedia), 2026-04-06. https://atmarkit.itmedia.co.jp/ait/articles/2604/06/news107.html
- JetBrains survey: AI coding agents at work (68% daily) — @IT (ITmedia), 2026-09-21. https://atmarkit.itmedia.co.jp/ait/articles/2609/21/news019.html
- Amazon Ergo 1.0 Review: Benchmarks, Pricing and Our Tests vs Claude Opus 5.5 — AI/ML API (reseller), 2026-12-01 (updated 2026-12-03). https://aimlapi.com/blog/amazon-ergo-review
- How 100 Enterprise CIOs Are Building and Buying Gen AI in 2025 — Andreessen Horowitz, 2025-06-10. https://a16z.com/ai-enterprise-2025/
- Samsung Android XR smart glass pre-order — Android Authority, 2026. https://androidauthority.com/samsung-android-xr-smart-glass-pre-order-3734248
- Google-backed agentic A2A protocol gets a new home — Axios, 2026-08-17. https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards
- An AWS backlog and strong retail business signal an Amazon stock rebound — Barchart, 2025-05-05. https://www.barchart.com/story/news/32214875/an-aws-backlog-and-strong-retail-business-signal-an-amazon-stock-rebound-is-coming
- Amazon Rushes Out Latest AI Chip to Take On Nvidia, Google (headline/snippet only; paywalled, not bypassed) — Bloomberg, 2025-12-02. https://www.bloomberg.com/news/articles/2025-12-02/amazon-rushes-latest-ai-chip-to-market-to-take-on-nvidia-google
- Google Invests in Sakana AI to Boost Gemini's Presence in Japan — Bloomberg, 2026-01-23. https://www.bloomberg.com/news/articles/2026-01-23/google-invests-in-sakana-ai-to-boost-gemini-s-presence-in-japan
- (title not recorded) — Bloomberg Law, (date not recorded). https://news.bloomberglaw.com/esg/amazons-cloud-losing-computing-chief-in-executive-shuffle
- Startups find Amazon's AI chips 'less competitive' than Nvidia GPUs, internal document shows (BI Japan translation of Business Insider report by Eugene Kim) — Business Insider Japan, 2025-11-10. https://www.businessinsider.jp/article/startups-amazon-ai-chips-less-competitive-nvidia-gpus-trainium-aws-2025-11/
- Amazon echoes rival Microsoft, says it can't keep up with AI demand — Business Standard (Bloomberg), 2025-02-07. https://www.business-standard.com/technology/tech-news/amazon-echoes-rival-microsoft-says-it-can-t-keep-up-with-ai-demand-125020700097_1.html
- AWS revenue jumps to $33B — CIO Dive, 2025-10-31. https://www.ciodive.com/news/aws-revenue-jumps-33b/804450
- AWS stops selling Snowmobile truck for cloud migrations — CNBC, 2024-04-17. https://www.cnbc.com/2024/04/17/aws-stops-selling-snowmobile-truck-for-cloud-migrations.html
- CNBC - Amazon to invest up to another $25B in Anthropic — CNBC, 2026-04-20. https://www.cnbc.com/2026/04/20/amazon-invest-up-to-25-billion-in-anthropic-part-of-ai-infrastructure.html
- Google faces controversy over edited Gemini AI demo video — CNBC, 2023-12-08. https://www.cnbc.com/2023/12/08/google-faces-controversy-over-edited-gemini-ai-demo-video.html
- Alphabet plots massive CapEx increase for 2026 / Q4 CEO remarks — Constellation Research, 2026-02-04. https://www.constellationr.com/insights/news/alphabet-plots-massive-capex-increase-2026
- AWS enters the open model game with launch of Ergo (Constellation Research, Larry Dignan) — Constellation Research, 2026-12-01. https://www.constellationr.com/insights/news/aws-enters-open-model-game-launch-ergo
- AWS fires up Project Rainier, Trainium2 cluster for Anthropic — Constellation Research, 2025-10-29. https://www.constellationr.com/blog-news/insights/aws-fires-project-rainier-trainium2-cluster-anthropic
- Google Cloud Q3 revenue surges 34% as backlog hits $155 billion — Constellation Research, 2025-10-29. https://www.constellationr.com/insights/news/google-cloud-q3-revenue-surges-34-backlog-hits-155-billion
- Terminal-Bench 4 (search snippets) — DataCamp, 2026. https://www.datacamp.com/blog/terminal-bench-4
- AWS puts Anthropic's Claude in customer data centres for first time — Dealroom news, 2026-12. https://dealroom.co/news/177644-aws-puts-anthropic-s-claude-in-customer-data-centres-for-first-time/
- Muted response speaks volumes as AWS scraps low-code Honeycode — DevClass, 2023-08-30. https://www.devclass.com/development/2023/08/30/muted-response-speaks-volumes-as-aws-scraps-low-code-honeycode/1631004
- Claude available on-premises, not just cloud — DigitalToday, 2026-12-02. https://www.digitaltoday.co.kr/en/view/133441/claude-available-on-premises-not-just-cloud-aws-anthropic-alliance
- Inside Amazon's struggle to crack Nvidia's AI chip dominance (syndicated Business Insider report; 0.5% adoption figure) — Entrepreneur, 2026-12-05 (accessed). https://www.entrepreneur.com/business-news/inside-amazons-struggle-to-crack-nvidias-ai-chip-dominance/474792
- AWS Steps Up to the Plate in AI at AWS re:Invent 2026 — eWeek, 2026-12-01. https://www.eweek.com/news/aws-reinvent-2026-keynote-ai/
- MIT report: 95% of generative AI pilots at companies are failing — Fortune (Sheryl Estrada), 2025-08-18. https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/
- Amazon Q2 FY 2025: Revenue Tops View; Profit Outlook Disappoints Street — Futurum, 2025-08-01. https://futurumgroup.com/insights/amazon-q2-fy-2025-revenue-tops-view-profit-outlook-disappoints-street/
- Alphabet Q2 FY 2026: Google Cloud Leads Growth Amid Rising AI Investment — Futurum Group, 2026-07-23. https://futurumgroup.com/insights/alphabet-q2-fy-2026-google-cloud-leads-growth-amid-rising-ai-investment/
- Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027 — Gartner, 2025-06-25. https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
- Gartner Says Worldwide IaaS Public Cloud Services Market Grew 22.5% in 2024 — Gartner, 2025-08-06. https://www.gartner.com/en/newsroom/press-releases/2025-08-06-gartner-says-worldwide-iaas-public-cloud-services-market-grew-22-point-5-percent-in-2024
- (title not recorded) — GazeWire, 2026-12-04. https://gazewire.com/technology-innovation/ai-and-automation/aws-re-invent-2026-trainium4-capacity-flow-and-agentic-ai-infrastructure-push
- (title not recorded) — GeekWire, (date not recorded). https://geekwire.com/2025/amazon-ai-chief-rohit-prasad-leaving-infrastructure-exec-peter-desantis-to-lead-unified-ai-group
- Amazon shifts AI strategy with new open-weights Ergo model and faster Trainium3SR system (fetch blocked 403; search snippet only) — GeekWire, 2026-12-01. https://geekwire.com/2026/amazon-shifts-ai-strategy-with-new-open-weights-ergo-model-and-faster-trainium3sr-system
- Google quietly shuts down its browser AI agent, Project Mariner — Gigazine, 2026-05-07. https://gigazine.net/gsc_news/en/20260507-google-shuts-down-project-mariner
- JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
- (title not recorded) — GuruFocus, 2026-12-02. https://www.gurufocus.com/news/9235620/amazon-amzn-debuts-trainium-3-chip-and-ergo-ai-model-at-reinvent
- Rosenblatt Reiterates Buy on AMZN With $360 Target After re:Invent — GuruFocus, 2026-12-02. https://www.gurufocus.com/news/9234915/rosenblatt-reiterates-buy-on-amzn-with-360-target-after-reinvent
- Amazon Overhauls AI Strategy as Flagship Nova Models Wind Down — GuruFocus via Yahoo Finance, 2026-07-28. https://finance.yahoo.com/technology/ai/articles/amazon-overhauls-ai-strategy-flagship-174413868.html
- Analysis: Amazon Trainium3SR Brings Fast Decode In-House, Months After Cerebras Deal — i10x, 2026-12-02. https://i10x.ai/news/analysis-amazon-trainium3sr-sram-decode-chip-cerebras
- Shared Kiro Crew: what it costs and lacks — i10x.ai, 2026-12-01. https://i10x.ai/news/shared-kiro-crew-aws-team-coding-agent-memory-skills-costs
- (title not recorded) — IBTimes Australia, 2026-12-02. https://www.ibtimes.com.au/amazon-shares-fall-ai-chips-ergo-model-1879744
- Gemini benchmark analysis — IEEE Spectrum, 2023-12. https://spectrum.ieee.org/amp/google-gemini-2666582939
- さくらのクラウド ガバメントクラウド正式採択 — Impress Internet Watch, 2026-03. https://internet.watch.impress.co.jp/docs/news/2097089.html
- AWS announces OpenSearch Serverless (minimum-capacity criticism) — InfoQ, 2022-12. https://www.infoq.com/news/2022/12/aws-opensearch-serverless
- AWS discontinues services without announcement — InfoQ, 2024-08. https://www.infoq.com/news/2024/08/aws-discontinue-services/
- AWS to discontinue Amazon QLDB — InfoQ, 2024-07. https://www.infoq.com/news/2024/07/aws-kill-qldb
- Amazon stock rating reaffirmed by RBC Capital on AWS AI compute progress — Investing.com, 2026-12-02. https://www.investing.com/news/analyst-ratings/amazon-stock-rating-reaffirmed-by-rbc-capital-on-aws-ai-compute-progress-93CH-5061514
- (title not recorded) — ITmedia, 2026-02-05. https://www.itmedia.co.jp/news/article/2602/05/1260205066/
- AWS announces end of support for Amazon Q Developer; migration to Kiro — ITmedia @IT, 2026-07-03. https://atmarkit.itmedia.co.jp/ait/articles/2607/03/news056.html
- 政府クラウド、AWSが8割超を独占 — ITmedia Business, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
- AWS re:Invent 2026: All the news, updates, and announcements (live blog) — ITPro, 2026-12-02. https://www.itpro.com/it-infrastructure/live/aws-re-invent-2026-all-the-news-updates-and-announcements-from-the-day-one-keynote
- AWS unveils Amazon Ergo, a new open-weight AI model for agentic coding tasks (ITPro, Ross Kelly) — ITPro, Ross Kelly, 2026-12-01. https://www.itpro.com/artificial-intelligence/generative-ai/aws-unveils-amazon-ergo-a-new-open-weight-ai-model-for-agentic-coding-tasks
- AWS re:Invent 2026 day 3: Claude goes on-premises, Aurora learns to branch, and Swami Sivasubramanian says agents are built on data — iTWire, 2026-12-03. https://itwire.com/business-it-news/data/aws-re-invent-2026-day-3-claude-goes-on-premises-aurora-learns-to-branch-and-swami-sivasubramanian-says-agents-are-built-on-data
- AWS re:Invent 2026 wrap: AI agents get a home, a budget, a rulebook and a security guard — iTWire, 2026-12-04. https://itwire.com/business-it-news/data/aws-re-invent-2026-wrap-ai-agents-get-a-home-a-budget-a-rulebook-and-a-security-guard
- SK Group AI data center (launch 2027) — Korea Herald, 2025. https://www.koreaherald.com/article/10514856
- SK, AWS break ground for AI data center in Ulsan — Korea Times, 2025-08-29. https://www.koreatimes.co.kr/business/tech-science/20250829/sk-aws-break-ground-for-ai-data-center-in-ulsan
- Last Week in AWS blog index — Last Week in AWS, 2026-12-05 (accessed). https://www.lastweekinaws.com/blog/
- Last Week in AWS blog index — Last Week in AWS, 2026-12-05 (accessed). https://www.lastweekinaws.com/blog/tag/revenue/
- 31 Announcements from Matt Garman's AWS re:Invent 2026 Keynote — Logicata, 2026-12-01. https://www.logicata.com/blog/31-announcements-aws-reinvent-2026-keynote/
- Amazon.com Speeds Data Center Builds, Boosts Trainium4 AI Chip Target at AWS re:Invent — MarketBeat via TradingView, 2026-12-03. https://www.tradingview.com/news/marketbeat:3fac0dc2d094b:0-amazon-com-speeds-data-center-builds-boosts-trainium4-ai-chip-target-at-aws-re-invent/
- 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
- Sundar Pichai, Alphabet cloud revenue, Gemini, Search — Motley Fool, 2026-11-14. https://fool.com/investing/2026/11/14/sundar-pichai-alphabet-cloud-revenue-gemini-search
- AWS Trainium4 re:Invent update: what the figures mean — Neoteo, 2026-12-05 (accessed). https://www.neoteo.com/en/awss-trainium4-figures-vary-by-precision-format
- WebDev Arena November ranking — Neoteo, 2026-11. https://www.neoteo.com/en/claude-opus-55-leads-the-reported-november-webdev-arena-ranking
- Amazon Ergo Becomes Top US Open Model On Artificial Analysis Intelligence Index — OfficeChai, 2026-12-02. https://officechai.com/ai/amazon-ergo-becomes-top-us-open-model-on-artificial-analysis-intelligence-index/
- Google's Gemini 3 becomes top AI model on all major LMArena leaderboards — OfficeChai, 2025. https://officechai.com/ai/googles-gemini-3-becomes-top-ai-model-on-all-major-lmarena-leaderboards
- Global cloud infrastructure spending rose 29% in Q4 2025 — Omdia, 2026-03-26. https://omdia.tech.informa.com/pr/2026/mar/global-cloud-infrastructure-spending-rose-29percent-in-q4-2025-as-hyperscalers-scaled-ai-infrastructure-investment
- Google couldn't sell AI for Workspace, so it upped the price and bundled it — PCWorld, 2025-01-15. https://www.pcworld.com/article/2578255/google-couldnt-sell-ai-for-workspace-so-it-upped-the-price-and-bundled.html
- Graviton5 CPU Benchmarks: 30% Geo Mean Improvement Over Graviton4 — Phoronix, 2026-12-05 (accessed). https://www.phoronix.com/review/aws-graviton5
- Amazon's Q has 'severe hallucinations' and leaks confidential data in public preview, employees warn — Platformer, 2023-12-01. https://platformer.news/amazons-q-has-severe-hallucinations
- AWS Unveils AI Agent Marketplace as 'One-Stop Shop' for Enterprise Deployment — PYMNTS, 2025-07. https://www.pymnts.com/artificial-intelligence-2/2025/aws-unveils-ai-agent-marketplace-as-one-stop-shop-for-enterprise-deployment/
- Wiz joins Google Cloud as landmark acquisition closes — SecurityWeek, 2026-03-11. https://www.securityweek.com/wiz-joins-google-cloud-as-landmark-acquisition-closes/
- (title not recorded) — SiliconANGLE, 2025-12-10. https://siliconangle.com/2025/12/10/google-debuts-managed-mcp-servers-bigquery-cloud-services/
- Agentic coding outruns the processes meant to govern it — SiliconANGLE, 2026-12-04. https://siliconangle.com/2026/12/04/agentic-coding-outruns-processes-meant-govern-it-awsreinvent/
- Amazon to invest $35B in India by 2030 (mentions Google's $15B India AI hub) — SiliconANGLE, 2025-12-10. https://siliconangle.com/2025/12/10/amazon-invest-35b-india-2030-focus-ai-logistics/
- AWS debuts Graviton5 — SiliconANGLE, 2025-12-04. https://siliconangle.com/2025/12/04/aws-debuts-graviton5-powerful-efficient-custom-cpu-cloud-workloads/
- AWS launches Kiro general availability with team features and CLI support — SiliconANGLE, 2025-11-17. https://siliconangle.com/2025/11/17/aws-launches-kiro-general-availability-team-features-cli-support/
- AWS re:Invent takeaways: provable security could unlock agents — SiliconANGLE, 2026-12-04. https://siliconangle.com/2026/12/04/aws-re-invent-takeaways-provable-security-could-unlock-agents-awsreinvent/
- Cloud quarterly: Azure's AI pop, AWS supply pinch, Google's execution — SiliconANGLE, 2025-08-09. https://siliconangle.com/2025/08/09/cloud-quarterly-azures-ai-pop-aws-supply-pinch-googles-execution/
- Google Elmina data centre is now live — SoyaCincau, 2026-11-04. https://soyacincau.com/2026/11/04/google-elmina-data-centre-live-puncak-alam-serendah-port-dickson/amp/
- Worldwide market share of leading cloud infrastructure service providers (Synergy Q1 2026) — Statista, 2026-05-01. https://www.statista.com/chart/18819/worldwide-market-share-of-leading-cloud-infrastructure-service-providers/
- Amazon reshuffles AWS leadership as veteran Dave Brown exits, Dave Treadwell takes over — Stocktwits, 2026-07-15. https://stocktwits.com/news-articles/markets/equity/amzn-stock-rallies-amazon-reshuffles-aws-leadership-as-veteran-dave-brown-exits-dave-treadwell-takes-over/cZZPQGsR7rW
- AWS and NVIDIA to deploy 2 million more GPUs in 2027-2028, bringing Vera CPUs and custom NVHBM to Trainium — StorageReview, 2026-08-27. https://www.storagereview.com/news/aws-and-nvidia-to-deploy-2-million-more-gpus-in-2027-2028-bringing-vera-cpus-and-custom-nvhbm-to-trainium
- Cloud Market Growth Rate Rises Again in Q3 — Synergy Research Group, 2025-10-31. https://www.srgresearch.com/articles/cloud-market-growth-rate-rises-again-in-q3-biggest-ever-sequential-increase
- Cloud Market Growth Rate Surges to Well Over 50% per Year; Q3 Revenues Reach $168 Billion — Synergy Research Group, 2026-10-29. https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion
- Q2 Cloud Market Passes $143 Billion — Synergy Research Group, 2026-07-30. https://www.srgresearch.com/articles/q2-cloud-market-passes-143-billion-highest-growth-rate-in-eight-years
- AWS re:Invent 2024: Innovating and Integrating to Meet AI's Moment ('tens of thousands' of Bedrock customers) — TBR, 2024-12. https://tbri.com/special-reports/aws-reinvent-2024-innovating-and-integrating-to-meet-ais-moment/
- AWS re:Invent 2026: Key announcements from Matt Garman's keynote — tbreak, 2026-12-01 (updated 2026-12-03). https://tbreak.com/aws-reinvent-2026-keynote-announcements-matt-garman/
- Tech Times - Amazon Unveils Trainium3SR — Tech Times, 2026-12-02. https://www.techtimes.com/articles/331998/20261202/amazon-unveils-trainium3sr-inference-chip-512-gb-sram-per-system-falls-short-ergo-model-weights.htm
- Google TPU Lease: Meta Nears Deal for 75% of Blackstone-Backed Crux AI Capacity — Tech Times (citing Bloomberg), 2026-12-03. https://www.techtimes.com/articles/332116/20261203/google-tpu-lease-meta-nears-deal-75-blackstone-backed-crux-ai-capacity-not-yet-online.htm
- Amazon previews 3 AI agents, including Kiro that can code on its own for days — TechCrunch, 2025-12-02. https://techcrunch.com/2025/12/02/amazon-previews-3-ai-agents-including-kiro-that-can-code-on-its-own-for-days/
- Amazon releases its first open-weight model, Ergo — TechCrunch, 2026-12-01. https://techcrunch.com/2026/12/01/amazon-releases-its-first-open-weight-model-ergo-to-protect-enterprise-exhaust/
- Amazon takes a step towards a zero-ETL future with two announcements at re:Invent — TechCrunch, 2022-11-29. https://techcrunch.com/2022/11/29/amazon-takes-a-step-towards-a-zero-etl-future-with-two-announcements-at-reinvent
- Amazon to invest additional $35B in India by 2030 — TechCrunch, 2025-12-10. https://techcrunch.com/2025/12/10/amazon-to-invest-additional-35b-in-india-by-2030-taking-total-planned-spending-to-75b
- AWS introduces new Trn1 chips to speed up training of machine learning models — TechCrunch, 2021-11-30. https://techcrunch.com/2021/11/30/aws-introduces-new-trn1-chips-to-speed-up-training-of-machine-learning-models/
- AWS is making Anthropic Claude available on-premises for the first time — TechCrunch, 2026-12-02. https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/
- AWS launches Trainium, its new custom ML training chip — TechCrunch, 2020-12-01. https://techcrunch.com/2020/12/01/aws-launches-trainium-its-new-custom-ml-training-chip
- AWS re:Invent was an all-in pitch for AI. Customers might not be ready — TechCrunch, 2025-12-05. https://techcrunch.com/2025/12/05/aws-reinvent-was-an-all-in-pitch-for-ai-customers-might-not-be-ready
- AWS Trainium2 chips for building LLMs are now generally available, with Trainium3 coming in late 2025 — TechCrunch, 2024-12-03. https://techcrunch.com/2024/12/03/aws-trainium2-chips-for-building-llms-are-now-generally-available-with-trainium3-coming-in-late-2025
- Google Cloud will shutter its IoT Core service next year — TechCrunch, 2022-08-17. https://techcrunch.com/2022/08/17/google-cloud-will-shutter-its-iot-core-service-next-year/
- Google completes $32B acquisition of Wiz — TechCrunch, 2026-03-11. https://techcrunch.com/2026/03/11/google-completes-32b-acquisition-of-wiz/
- Google goes all in on Gemini and launches $20 paid tier for Gemini Ultra — TechCrunch, 2024-02-08. https://techcrunch.com/2024/02/08/google-goes-all-in-on-gemini-and-launches-20-paid-tier-for-gemini-ultra/
- Google introduces GKE Enterprise — TechCrunch, 2023-08-29. https://techcrunch.com/2023/08/29/google-introduces-gke-enterprise-to-help-companies-manage-complex-kubernetes-environments/
- Google rolls out Project Mariner, its web-browsing AI agent — TechCrunch, 2025-05-20. https://techcrunch.com/2025/05/20/google-rolls-out-project-mariner-its-web-browsing-ai-agent/
- Google wants to sell those Project Astra AR glasses some day, but it won't be today — TechCrunch, 2024-12-12. https://techcrunch.com/2024/12/12/google-wants-to-sell-those-project-astra-ar-glasses-some-day-but-it-wont-be-today
- Google's AI coding agent Jules is now out of beta — TechCrunch, 2025-08-06. https://techcrunch.com/2025/08/06/googles-ai-coding-agent-jules-is-now-out-of-beta
- Google's best Gemini demo was faked — TechCrunch, 2023-12-07. https://techcrunch.com/2023/12/07/googles-best-gemini-demo-was-faked/
- Cloud Infrastructure Services Market, Q3 2026 Update — TechInsights, 2026-10-30. https://techinsights.com/blog/global-cloud-market-q3-2026-growth
- Global cloud wars see AWS increasingly under threat from Microsoft and Google — TechRadar, 2025. https://www.techradar.com/pro/global-cloud-wars-see-aws-increasingly-under-threat-from-microsoft-and-google
- AWS CodeCommit, Cloud9 closure communication critiqued — TechTarget, 2024-08. https://www.techtarget.com/searchsoftwarequality/news/366599773/AWS-CodeCommit-Cloud9-closure-communication-critiqued
- Google Cloud revenue doubles to $30.7bn, beating forecasts — The Next Web, 2026-10-29. https://thenextweb.com/news/google-cloud-revenue-doubles-q3-2026
- Amazon can't build AI capacity fast enough, throws another $200B at the problem — The Register, 2026-02-06. https://www.theregister.com/2026/02/06/amazon_earnings_q4_2025/
- Amazon is back in the LLM race with open-weights Ergo — The Register, 2026-12-02. https://www.theregister.com/ai-and-ml/2026/12/02/amazon-is-back-in-the-llm-race-with-open-weights-ergo/5313855
- Amazon wants you to forget it killed its last office suite so you'll try its new office suite — The Register, 2026-11-30. https://www.theregister.com/saas/2026/11/30/amazon-wants-you-to-forget-it-killed-its-last-office-suite-so-youll-try-its-new-office-suite/5313451
- AWS goes full speed ahead on the AI agent train (AgentCore preview) — The Register, 2025-07-17. https://www.theregister.com/2025/07/17/aws_agentcore_ai/
- AWS presents a new way to rein in rogue agents — The Register, 2026-12-01. https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531
- AWS pricing for Kiro dev tool dubbed 'a wallet-wrecking tragedy' — The Register, 2025-08-18. https://www.theregister.com/2025/08/18/aws_updated_kiro_pricing/
- AWS will let you run Claude on-prem so you don't have to trust Anthropic with your data — The Register, 2026-12-02. https://www.theregister.com/ai-and-ml/2026/12/02/aws-will-let-you-run-claude-on-prem-so-you-dont-have-to-trust-anthropic-with-your-data/5314063
- AWS's application graveyard (What's Next with AWS) — The Register, 2026-04-29. https://www.theregister.com/2026/04/29/aws_whats_next_application_graveyard_corey_quinn/
- Praise Amazon for raising this service from the dead — The Register, 2025-11-24. https://www.theregister.com/2025/11/24/praise_amazon_for_reviving_codecommit_corey_quinn/
- Update turns Google Gemini into a prude, breaking apps for trauma survivors — The Register, 2025-05-08. https://www.theregister.com/2025/05/08/google_gemini_update_prevents_disabling/
- AWS re:Invent 2026 Data & AI Keynote transcript — The Singju Post, 2026-12-02. https://singjupost.com/aws-reinvent-2026-data-ai-keynote-w-dr-swami-sivasubramanian-transcript/
- Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman — The Singju Post, 2026-12-01. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/
- Rosenblatt says Amazon re:Invent highlights cost advantage of AWS' owned compute — TipRanks, 2026-12-02. https://www.tipranks.com/news/the-fly/rosenblatt-says-amazon-reinvent-highlights-cost-advantage-of-aws-owned-compute-thefly-news
- Amazon invests $50 billion in OpenAI — Tom's Hardware, 2026-02. https://www.tomshardware.com/tech-industry/amazon-invests-50-billion-in-openai
- AWS Graviton4 CPU benchmarked against AMD and Intel processors — Tom's Hardware, 2024-07. https://www.tomshardware.com/pc-components/cpus/aws-graviton4-cpu-benchmarked-against-amd-and-intel-processors-faster-than-predecessors-and-more-cost-effective-than-incumbents
- Tom's Hardware - Google splits its TPU into two chips — Tom's Hardware, 2026-04-27. https://www.tomshardware.com/tech-industry/semiconductors/google-splits-its-tpu-into-two-chips-for-the-first-time-with-training-and-inference-variants
- Google Marks First 4-TPU Year with 8tx and 8i Max — TrendForce, 2026-11-10. https://www.trendforce.com/news/2026/11/10/news-google-marks-first-ever-4-tpu-year-with-8tx-and-8i-max-as-8i-max-doubles-hbm-bandwidth-to-tackle-memory-wall/
- Stack Overflow Survey: AWS Leads Cloud Usage, Azure and Google Nearly Tied — Virtualization Review, 2026-10-06. https://virtualizationreview.com/articles/2026/10/06/stack-overflow-survey-aws-leads-cloud-usage-azure-and-google-nearly-tied.aspx

### Developer community (29)

Hacker News, GitHub issues, developer forums, community blogs and builder posts.

- Stack Overflow 2026 survey: the AI coding agents devs use — Agentic Weekly, 2026-11-09. https://www.agenticweeklyhq.com/posts/stack-overflow-2026-survey-ai-coding-agents-what-developers-use
- AWS re:Invent 2026 Data & AI Keynote: what was announced — AWS Builder Center (community), 2026-12-03. https://builder.aws.com/content/3MxF6Q3oUMigIelb03zsXYkaIxB/aws-reinvent-2026-data-and-ai-keynote-what-was-announced
- Google Agentspace is generally available — Classmethod, 2025-08-04. https://dev.classmethod.jp/articles/google-agentspace-is-generally-available/
- Amazon Elastic Inference service has ended (archive research) — Classmethod DevelopersIO, 2024. https://dev.classmethod.jp/articles/amazon-elastic-inference-service-ended/
- AWS service end-of-life / new-customer closure summary announced 2025-10-07 — Classmethod DevelopersIO, 2025-10-07. https://dev.classmethod.jp/articles/aws-service-lifecycle-summary-20251007/
- Pre re:Invent 2026 roundup — Classmethod DevelopersIO, 2026-11. https://dev.classmethod.jp/en/articles/pre-invent-2026/
- AWS re:Invent 2026 Tech Innovations Keynote — Cloudelligent, 2026-12-05 (accessed). https://cloudelligent.com/blog/ai-agent-infrastructure-reinvent-2026-keynote
- What happened to A2A Protocol? — Credal, 2026-03-06. https://credal.ai/blog/what-happened-to-a2a-protocol
- AWS Neuron SDK issues — GitHub, 2026-12-05 (accessed). https://github.com/aws-neuron/aws-neuron-sdk/issues
- GitHub repository pages (star counts) — GitHub, 2026-12-05. https://github.com/
- kirodotdev/Kiro issues — GitHub, 2026-12-05 (accessed). https://github.com/kirodotdev/Kiro/issues?q=is%3Aissue%20sort%3Areactions-%2B1-desc
- vllm-project/tpu-inference — GitHub, 2026-12-05. https://github.com/vllm-project/tpu-inference
- Free tier for Gemini 2.5 Pro suddenly unavailable – is this permanent — Google AI Developers Forum, 2025-12-08. https://discuss.ai.google.dev/t/free-tier-for-gemini-2-5-pro-suddenly-unavailable-is-this-permanent/111336
- Urgent feedback… serious breach of developer trust and stability — Google AI Developers Forum, 2025. https://discuss.ai.google.dev/t/urgent-feedback-call-for-correction-a-serious-breach-of-developer-trust-and-stability-update-google-formally-responds-8-days-later/82399
- Google Vertex not suitable for small production workloads in practice? Error 429 — Google Developer forums, 2026-02-19. https://discuss.google.dev/t/google-vertex-not-suitable-for-small-production-workloads-in-practice-error-429-resources-exhausted/332643
- High 429 error rates with Gemini 2.0 Flash on Vertex AI — Google Developer forums, 2025-07-03. https://discuss.google.dev/t/high-429-error-rates-with-gemini-2-0-flash-on-vertex-ai/193339
- Amazon Ergo: A fast, cost-effective open-weights model (discussion thread) — Hacker News, 2026-12-01. https://news.ycombinator.com/item?id=50718402
- Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
- Hacker News front pages 2026-11-30 to 2026-12-04 — Hacker News, 2026-12-05. https://news.ycombinator.com/front?day=2026-12-01
- Amazon Bedrock Model Catalog 2026 (notes Nova 2 Pro preview-only) — hidekazu-konishi.com, 2026-12-05 (accessed). https://hidekazu-konishi.com/entry/amazon_bedrock_model_catalog_2026.html
- Government cloud provider counts (column) — issoh, 2026-12-05 (accessed). https://www.issoh.co.jp/md/column/16643
- AWS re:Invent 2026: Announcement Tracker and Day-by-Day Keynote Guide (jamesm.blog) — jamesm.blog, 2026-12-02. https://jamesm.blog/news/aws-reinvent-2026-announcements/
- KnowFlowHub: Google ships Gemini 4 Live and Live Translate — KnowFlowHub, 2026-12-04. https://www.knowflowhub.com/en/content/news/2026-12-04/gemini-4-live-2026-12-03
- re:Invent 2026 Developer Keynote Recap — manabi, 2026-12-01. https://www.getmanabi.ai/en/blog/reinvent-dev-keynote
- Google's Gemini API free tier fiasco (secondary; L) — Quasa, 2025-12. https://quasa.io/media/google-s-gemini-api-free-tier-fiasco-developers-hit-by-silent-rate-limit-purge
- Simon Willison's Weblog, December 2026 archive; Last Week in AWS blog index — Simon Willison, 2026-12-05 (accessed). https://simonwillison.net/2026/Dec/
- Jeff Barr statement on services closed to new customers (S3 Select, CloudSearch, Cloud9, SimpleDB, Forecast, Data Pipeline, CodeCommit) — Simon Willison's blog (quoting Jeff Barr), 2024-07-31. https://simonwillison.net/2024/Jul/31/jeff-barr/
- AI tooling for software engineers in 2026 — The Pragmatic Engineer, 2026. https://newsletter.pragmaticengineer.com/p/ai-tooling-2026
- Google TPU pricing vs Nvidia GPUs, and TPU 8tx and 8i Max — Vitna, 2026-11-22. https://vitna.ai/posts/google-tpu-pricing

### Other primary: governments, standards bodies and other vendors (11)

Government and regulator pages, standards bodies and vendors other than the five above.

- AI法 (Act on the Promotion of Research and Development and Utilization of AI-Related Technologies) — Cabinet Office Japan, 2026-12-05 (accessed). https://www8.cao.go.jp/cstp/ai/ai_act/ai_act.html
- Pricing — CoreWeave, 2026-12-05 (accessed). https://www.coreweave.com/pricing
- Government AI "GENAI" starts trial use of Domestic Foundation Models on a Domestic Cloud Platform — Digital Agency, 2026-07-10. https://www.digital.go.jp/en/news/7eef939d-1c58-4229-b210-7b5adc9af590
- KDDI news release (Gemini on Google Distributed Cloud trial) — KDDI, 2026. https://newsroom.kddi.com/english/news/detail/kddi_nr-1103_4634.html
- KDDI news release (Osaka Sakai data center) — KDDI, 2026-01. https://newsroom.kddi.com/english/news/detail/kddi_nr-916_4323.html
- Pricing — Lambda, 2026-12-05 (accessed). https://lambda.com/pricing
- A2A Protocol — Linux Foundation, 2026-12-05 (accessed). https://a2a-protocol.org/latest/
- A2A Protocol Surpasses 150 Organizations… — Linux Foundation, 2026-04-09. https://linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year
- MeitY data protection framework (returned 403) — MeitY, 2025-11-14. https://www.meity.gov.in/data-protection-framework
- Microsoft, NVIDIA and Anthropic announce strategic partnerships — Microsoft, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
- (title not recorded) — Sakana AI, (date not recorded). https://sakana.ai/google/

## 5. Stale and single-source material claims

### 5.1 Sources older than 18 months

- **Count.** 91 of the 729 sources are dated before 2025-06-05. 83 are cited in a deliverable; 8 appear only in research files. The 91st is the Bedrock SLA, added in the correction pass: its page is dated 2023-10-04, but it is the SLA in force, fetched on 2026-12-05.
- **Where they are cited** (one source can appear in several documents):
  - 04: 81.
  - 05: 4.
  - 13: 4.
  - 01, 03, 06, 08, 11, 12 and 14: 1 each.
- **By group:** AWS primary 41, analysts and press 30, Google primary 15, filings 2, developer community 2, independent benchmarks 1.
- **Why they are used.** Deliverable 04 audits promises from 2020 to 2026 by design. A promise's wording and date, and the launch that answered it, are historical facts, which the schema exempts from the staleness rule.
- **Where the risk is.** Staleness matters only when a *current* status or a current number rests on old material. Those cases are listed below.

| Material claim | Where used | Stale basis | Why still used | Residual risk |
|---|---|---|---|---|
| Current status of nine AWS ledger entries: PD-AWS-001 (Inferentia), -011 (Nova Premier), -014 (Nova context above 2M tokens), -025 (Model Distillation), -031 (Aurora Serverless v2), -035 (Aurora zero-ETL), -041 (EKS Auto Mode), -042 (Aurora DSQL) and -047 (QLDB) | 04, rows marked † | Launch, GA and closure notices from 2019 to May 2025 | The search quota ran out before targeted re-checks. Most are DELIVERED (H), and the services still appear in current AWS documentation | A later repositioning would be missed. PD-AWS-014 is UNVERIFIABLE (L) for this reason |
| Trainium2 launched in one Region, through Capacity Blocks only | 04, 05, 11 | AWS What's New and press release, 2024-12-03 [9] | Describes the launch state, which is historical | The current state comes from the 2026 Region table, which lists Trn2 in four APAC Regions; 04 now uses it (Q-03) |
| Bedrock's uptime SLA is 99.9% monthly, with credits of 10/25/100% | Conventions; 01, 03, 05, 06, 12, 13, 14 | SLA page dated 2023-10-04 [45] | It is the SLA in force, fetched live by the review | Low. A change would show a new page date |
| Trn2 offers 30–40% better price-performance than P5e and P5en | 04 (PD-AWS-004) | AWS-CLAIM, 2024-12-03 | It is the promise being audited | None; labeled AWS-CLAIM |
| Nova commitments dated at re:Invent 2024 (Premier, Sonic, any-to-any, context above 2M tokens) | 04 dated-commitment statistics | AWS press release and What's New posts, 2024-12-03 to 2025-04-30 | The promises are the historical record | Slip statistics depend on how a gated preview is counted (section 8.4) |
| Google's New Zealand Region has no confirmed opening | 13 §3.5 (ANZ) | Google New Zealand blog, 2022-08-09 | The only primary source for the plan. The absence of an opening is inferred from current Region lists | An opening announced only through local press would be missed |
| Workspace prices rose with Gemini bundled | 04, 05, 08 | 9to5Google and PCWorld, 2025-01-15 | A historical price event | None |
| Custom Model Import and Aurora DSQL GA dates | 13 §4.2 (APAC lag history) | AWS What's New, 2024-10-21 and 2025-05-27 | Historical launch dates used to measure APAC lag. Current Region status comes from current AWS documentation | Low |
| Inferentia2 and TPU v5e, v5p and v6e specifications | silicon-infra; 03 | Vendor documentation, not re-fetched | Specifications of shipped chips do not change | Low |

### 5.2 Material claims that rest on one source

| Claim | Used in | Single source | Label as used | Why still used |
|---|---|---|---|---|
| Ergo's median throughput on Bedrock was about 147 tokens/s at launch | Conventions; 01, 02, 03, 04, 05, 07, 13 | OpenRouter's provider page [10], as reported by a reseller's review [11] and Hacker News users [12] | INDEPENDENT, M | The only launch-week median. Artificial Analysis's 164 at launch and about 300 on 12-05 [13] is a second, different series. After the correction pass every document shows both series with dates (Q-05) |
| Ergo Turbo reaches about 2,200 tokens/s on Trainium3SR | Conventions; 02, 03, 04, 05, 07, 08, 11 | AWS | AWS-CLAIM | Limited preview with no independent measurement; always labeled as a claim |
| A Google Cloud AI budget alert fired about 10 hours late, before a $76K bill | 02, 03, 06, 09, 13 | One Hacker News thread [14] | OTHER-CLAIM for the user's report, unverified | Used as a trust signal, not a measurement. One label across documents after the correction pass (Q-09) |
| Google spend caps reached GA on 2026-10-30 | 03 (Commercial: Spend controls); 07 R-13 | Hacker News commenters [14] | OTHER-CLAIM; GA date unverified | No Google release note was found. The row is rated Insufficient evidence |
| Enterprise LLM API spend shares: Anthropic 55%, OpenAI 31%, Google 9% | Conventions; 01, 02, 03, 05, 06, 07, 08, 09, 11, 13 | Menlo Ventures survey [15], an Anthropic investor | INDEPENDENT, M | The only share-of-spend survey retrieved. The investor relationship and the fieldwork dates (8–26 September 2026, before any Gemini 4 release) are given each time |
| Trainium3 with vLLM beats GB300 on cost per token at TCO | Conventions; 01, 02, 03, 04, 05, 07, 08, 11, 12 | SemiAnalysis study [16], made with AWS engineering support | INDEPENDENT, M | No vendor-neutral benchmark exists. AWS has never submitted Trainium to MLPerf. Ironwood has an MLPerf Training v6.1 result, at about the same accelerator-hours as NVIDIA's GB300, and no inference result (corrected 2026-12-06) [47]. Both vendors took part in the SemiAnalysis studies of their chips |
| Google's Claude endpoint costs 1.17x (Opus 5.5) and 1.62x (Sonnet 5.5) Bedrock's per task at max effort, at equal list prices | 01, 03, 05, 06, 07, 09, 12 | Artificial Analysis provider comparison [17][18] | INDEPENDENT, M | Applied as a sensitivity in 12, not as the base case |
| Trainium3 was "rushed" to market | 04, 06 | Bloomberg headline and snippet [3] | INDEPENDENT | Article paywalled; context only |
| Startups found Trainium "less competitive" than GPUs; Cohere and Stability AI reported "extremely limited" access | 04, 05 | Business Insider's report of a leaked internal document, read in its Japanese edition [5] | INDEPENDENT | The only customer-experience evidence on Trainium |
| Nova Premier is among Nova models being wound down | 04 (PD-AWS-011) | One July 2026 report | INDEPENDENT, M | Not on AWS's lifecycle page; shown as unconfirmed |
| Bedrock has more than 300,000 customers | 01, 02, 04, 05, 07, 11 | A secondary recap of the CEO keynote | AWS-CLAIM | AWS publishes no definition of a customer; cited as a claim only |
| Kiro monthly users grew about 9x year over year | 02, 05, 07, 08, 12 | AWS | AWS-CLAIM | No absolute numbers; Kiro is absent from the 2026 developer surveys |
| Data-center build time fell from about 30 to 12 months; 750 MW a year reclaimed | 02 (INF-023) | Secondary keynote write-ups | AWS-CLAIM via secondary sources | Kept as Not verified |
| Strands improves token efficiency by 28% | 02 | iTWire | AWS-CLAIM via secondary source | Flagged; no primary source |
| Amazon's Q3 2026 earnings-call wording | 05, 07, 08, 09, 11, 13 | Machine-translated transcript [7] | FACT for the substance; wording approximate | No official transcript retrieved |

## 6. Assumptions register

### 6.1 How to read this section

- **What counts.** An assumption is any input the study set rather than observed. That includes the workbook's ESTIMATE and ASSUMPTION rows, structural choices in the cost models and the method rules that turn evidence into verdicts.
- **Count.** 169 assumptions:
  - 127 rows in the workbook (6.3);
  - 42 model and method assumptions stated in the deliverables (6.2), six of them added in the correction pass (M-37 to M-42).
- **The workbook** is `public/reinvent-2026/workload-cost-models.xlsx`.
  - Its Assumptions sheet has 159 inputs: 109 ESTIMATE, 18 ASSUMPTION, 21 INDEPENDENT, 9 FACT and 2 AWS-CLAIM.
  - The 32 evidence inputs (INDEPENDENT, FACT and AWS-CLAIM) are listed in 6.4 for completeness. They are not counted as assumptions.
  - The workbook was read for this appendix, not modified. Its counts are as first compiled. The correction pass added inputs, among them `W8_xshare` (the share of scanned bytes that leave AWS) and `AA_gcache` (Google's cache-hit share in the AA sensitivity); M-40 and M-42 cover them.
- **Deliverable 12's own list.** Its list of assumed prices and inputs (23 items as first compiled, 26 now) maps onto workbook rows, with these exceptions:
  - items 15 to 20 are model structure (6.2);
  - item 5, Gemini 3.8 Live at $0.84 per hour, is an Artificial Analysis measurement (6.4);
  - items 9, 10, 22 and 23 are prices not captured and not used. They appear as open questions in section 7;
  - items 24 to 26 were added in the correction pass: the AA provider gap (M-42), Japanese characters per token (I12) and an a3-megagpu-8g DWS Calendar price to re-capture (W7B).
- **Sensitivity.** "Conclusions sensitive to it" uses the sensitivity runs in deliverable 12 and the workbook's Summary sheet. **Swing** marks the inputs that can change a verdict.

### 6.2 Model and method assumptions outside the workbook rows

| ID | Assumption | Value and range | Basis | Conclusions sensitive to it | Source |
|---|---|---|---|---|---|
| M-01 | Same model, same success rate on both clouds | Equal by construction | No independent data on realized quality per cloud | Every same-model verdict: W1, W2, W5, the W6 US variant and W8. A measured difference would outweigh the platform lines | 12 Method |
| M-02 | List prices only; no credits, commitments or private pricing unless stated | n/a | Negotiated prices are not public | Every ratio in 12 and every price row in 03 and 06. For AWS-primary buyers Bedrock spend draws down signed commitments, so 12 quotes the AWS-only discount that erases each Google lead (M-41). [INPUT: distribution of negotiated discounts versus list]. [INPUT: whether Bedrock third-party model spend is commitment-eligible and discount-eligible in target accounts] | 12 Method; 03; 06 |
| M-03 | Excluded on both sides: app hosting, databases, CDN, logging, KMS, telephony and payment-provider fees | n/a | Mostly not captured. Comparable for a new estate, not for a first Google workload in an AWS-primary estate: the AWS side is sunk, the Google side needs a landing zone, identity federation, key management and log export. 12 shows that variant in W6 and W8 with [INPUT] cells | W4 and W5. AWS sells payments in W5, so the exclusion understates Google's integration work there. W6 and W8 for AWS-primary buyers | 12 Method and item 19 |
| M-04 | Default Regions are us-east-1, us-central1 or global unless residency applies; a month is 730 hours | n/a | Billing convention | Residency premiums (+10% for Claude on both clouds) enter only W6 | 12 Method |
| M-05 | The Bedrock Reserved unit is per 1K TPM-hour | The price list says "per 1M TPM-hour" | Read literally, Reserved would cost about a thousandth of on-demand, which is implausible (ESTIMATE, M) | "Bedrock Reserved is a capacity product, not a discount" (12 W1) | 12 item 15 |
| M-06 | Tokyo prices: US geo cache prices applied to Bedrock Opus 5.5 in Tokyo; AgentCore Runtime in Tokyo at the us-east-1 rate | n/a | Tokyo input and output prices match US geo exactly (ESTIMATE, H) | W6 Japan totals; small | 12 item 16 |
| M-07 | AWS egress between 10 and 150 TB priced at the first-tier rate | Upper bound | Tier breakpoints not captured | W8 option B: initial replication egress up to $16,000 | 12 item 17 |
| M-08 | AWS Interconnect multicloud and BigQuery cross-cloud query priced as an on-demand scan | n/a | Prices not captured | W8 option A (1.09x, only if no scanned data leaves AWS; see M-40) | 12 item 18 |
| M-09 | Claude Managed Agents on Bedrock costs nothing beyond tokens and resources | Preview only; GA price unknown | AWS What's New [2] (FACT) | W2 sensitivity: AWS's stack falls to about four services if used | 12 item 20 |
| M-10 | Different-model cases scale token cost by the ratio of Artificial Analysis cost per task and report a break-even success rate, rather than invent quality gaps | n/a | AA leaderboard [19] | W2 model choice: break-even merge rates of 57.2% (GPT-6.2 Astra), 55.8% (Sol) and 58.4% (Gemini 4 Neon) against Opus 5.5 at 60% | 12 W2 |
| M-11 | Time to production in weeks for an experienced team, excluding procurement and third-party-risk onboarding | Midpoints, for example W4 14 vs 20 and W8 8 vs 16 | ESTIMATE | Time-to-production rows in every workload. For an AWS-primary buyer the excluded onboarding falls on the Google side only | 12 |
| M-12 | Complexity counts use the stated rules for services, security boundaries, configuration steps and preview dependencies | AWS 43, 28, 87, 5; Google 46, 33, 96, 9 | ESTIMATE | Hypothesis E: neither cloud is materially more fragmented | 12; 05-E |
| M-13 | A slip of two weeks or less counts as on time | n/a | Allows for announcement-to-availability lag | On-time counts: AWS 4 of 9 dated commitments, Google 5 of 10 | 04 |
| M-14 | Timing words: "early" means by the end of Q1; "mid-year" by about June 30; "later this year" by December 31; "next year" by December 31 of the next year | n/a | Plain reading | TPU 8 (due by 2026-12-31); Bedrock Gateway cross-cloud (by 2027-12-31); AWS Context code repositories (by 2027-03-31) | 04 |
| M-15 | Months = days ÷ 30.44; a date given only as a month is placed on the 15th | n/a | Convention | All slip and lag figures, to about half a month | 04 |
| M-16 | Preview prices are not commitments | n/a | Preview terms change, as Kiro's did | Price-change verdicts | 04 |
| M-17 | Missing adoption data never counts as failure | n/a | Symmetry rule | Keeps DELIVERED-LIMITED-ADOPTION rare. 17 AWS features are recorded as "no public evidence found" | 04; Conventions |
| M-18 | Expected GA = preview date + the median preview-to-GA time | 4.5 months (n = 10). For Claude Managed Agents: re-check 2027-04-15; escalate if no GA by 2027-06-01 | ESTIMATE from the AWS ledger | Re-check calendar in 04 and the expiry dates in 07 | 04 |
| M-19 | A slip is measured to first availability, including a gated preview or public beta, when GA has not happened | n/a | Ledger practice, applied to both vendors | AWS median slip of 5.1 months. Measured to GA it would be 9.3 months (section 8.4) | 04; Conventions |
| M-20 | The two ledgers are compared although their samples are not matched | AWS 50 entries, Google 34, chosen differently | Research scope | Any cross-vendor reading of verdict shares | 04 §8 |
| M-21 | A representative agent task: 30 turns on Claude Sonnet 5.5; 20,000 input tokens per turn, 80% from cache; 1,000 output tokens per turn | About $0.70 per task; range $0.60–0.90 | Illustrative | The 85/5/10 split of agentic spend | 05-B |
| M-22 | Agent runtime per task: 1–2 vCPU active for 2–10 minutes, with 2–4 GB | $0.005–0.035 | Illustrative | The runtime layer's share, about 5% | 05-B |
| M-23 | Guardrails screen only new input and output, about 240,000 characters per task; data and tools cost $0.02–0.10 | About $0.04 for guardrails | List prices | Same; screening the full context every turn would cost about ten times more | 05-B |
| M-24 | Agentic spend splits about 85% tokens, 5% runtime and governance, 10% data, tools, storage and network | Derived from M-21 to M-23 | ESTIMATE | "AWS's simplification layers are a small share of spend"; the size of AWS's take in both outcomes | 05-A; 05-B |
| M-25 | Compute costs 25–45% of token revenue | One range in both outcomes. Central 35% in outcome (i), where the cloud keeps a resale margin; central 30% in outcome (ii), where the lab buys at wholesale | SemiAnalysis serving margins of 73.5% (Trainium3) and 53% (GB300), which imply 26–47% | AWS's take: about $50 per $100 in outcome (i) ($35–63) and about $20 in outcome (ii) ($13–33) | 05-B |
| M-26 | AWS revenue share on Claude sold through Bedrock | 0–20%, central 10% | A stated parameter, not a known term | Outcome (i) AWS take ($35–63) | 05-B; 11 |
| M-27 | AWS's share of the labs' compute | 40–60%, central 50% (HYPOTHESIS, L) | Anthropic also has multi-gigawatt TPU capacity from 2027 | Outcome (ii) AWS take ($13–33) | 05-B |
| M-28 | Moving tokens between clouds is cheap: 1M tokens is about 4 MB; internet egress is $0.09 per GB | About $0.0004 per 1M tokens | ESTIMATE, H for the order of magnitude | "Inference is physically separable from the data"; variant (iii), where Google takes about $88–93 of $100. It applies to model tokens, not warehouse scans (M-40) | 05-B |
| M-29 | Lab commitments in Amazon's backlog: $238B of $578B | About 41%, range 30–45%; straight-lined about $27.9B a year (M-39) | Sum of public commitments ($38B, $100B and more than $100B) | "The demand engine is two frontier labs" (11); the capacity and backlog rebuttals (07 R-03, R-16) | 11; 07 |
| M-30 | Bedrock contribution margin on Claude: fee F 30–45, revenue share r 0–20%, cost to serve C 15–25 per $100 | Cases: 17%, 52% and 73% | ESTIMATE, L | Bedrock's economics in 05 and 11 | 11 |
| M-31 | List price per peak FP8 petaflop-hour = list chip-hour price ÷ peak dense FP8 (Ironwood 4.614 PF, Trainium3 2.52 PF) | Reserved windows at parity: Trn3 Capacity Block $1.77 against Ironwood DWS Calendar $1.82 ($8.40 ÷ 4.614). Ironwood's 3-year $1.17 has no published AWS counterpart and needs continuous use | Peak, not delivered, performance (ESTIMATE, M) | 03 silicon pricing row; 06; 07 R-01; 08 BET-3; 12 W7A | 03; 06; 07; 08 |
| M-32 | English text averages 4 characters per token | 3 to 4.5 (workbook `G_cpt`) | Rule of thumb | Bedrock GuardrailChecks ($0.07 per 1K text units, about $0.28 per 1M tokens) costs about 2.8x Model Armor's $0.10; the older content-policy SKU is about 6x. In Japanese, where a token holds fewer characters, Bedrock's text-unit charge is an upper bound (I12) | 03; 12; 13 |
| M-33 | An agent gateway uses about 1 vCPU-hour per 15,000 calls | About $5.67 per 1M calls for Google's gateway | ESTIMATE | 03 agent-gateway price comparison against AgentCore's $5 per 1M | 03 |
| M-34 | Bedrock reaches the spend of every vendor whose frontier models it sells | About 86% of measured enterprise LLM API spend (Menlo, an Anthropic investor; fieldwork 8–26 September 2026, before Gemini 4) | ESTIMATE on a single survey | GAP-02 severity (High) | 06 |
| M-35 | Google's published Pro-class Gemini priority thresholds sit below Bedrock's Opus 5.5 default | Indicative 3x to 60x by spend tier (30M ÷ 10M to 500K tokens per minute) | ESTIMATE. The mechanisms differ: Bedrock publishes hard per-account defaults; Google publishes organization-level, burndown-adjusted priority thresholds on the global endpoint that are "not a hard cap". Different models | GAP-03 severity; 07 R-03; 08 candidate C7 | 06 |
| M-36 | Entry ticket for in-country Gemini in India: one Provisioned Throughput GSU at the 1-month, non-global rate | About $2,970 a month ($3.70 × 1.1 × 730 hours) | ESTIMATE | "A real barrier for mid-market BFSI" (13 India) | 13 |
| M-37 | TPU system sales in Google Cloud's Q3 2026 revenue | Ceiling of $4.2–5.9B (14–19% of revenue; 27–38% of the year-on-year increase) | Extends the pre-Q2 2026 trend from Q1 2026's $20.0B, linear (+$2.4B a quarter) or compounded (about 15% a quarter), and attributes the excess to TPU systems (ESTIMATE, L) | "Google is winning the compute contest" (01, 11); BET-3's revenue evidence | 11 |
| M-38 | Google Cloud backlog from lab and TPU hardware deals | Up to $307B, about 55% of $561B | Quarter-jump method: Q4 2025 +$85B (the Anthropic TPU deal) plus Q1 2026 +$222B ("incl. TPU hardware deals") (ESTIMATE, L, upper bound) | Anthropic as a shared concentration risk for both clouds (11) | 11 |
| M-39 | AWS lab commitments, straight-lined | About $27.9B a year, about 15% of AWS's $184B run-rate | $38B over 7 years, $100B over 8 and $100B over 10 (ESTIMATE, M) | "The demand engine is two frontier labs" (11) | 11 |
| M-40 | Share of scanned bytes that leave AWS in W8 option A | Base 1%, range 0–10%, at $0.05–0.09 per GB (AWS first-tier internet egress; upper bound) | Google's release notes say cross-cloud caching reduces egress and is disabled by default [46] (ASSUMPTION in the workbook) | W8 option A: 1.09x with no egress; 1.13x to 1.15x at 1%; 1.43x to 1.69x at 10%. BET-2's economics | 12 W8 and item 18 |
| M-41 | The AWS-only discount on cloud spend that erases a Google lead | Gap ÷ AWS cloud and AI cost (1 − 1/ratio on a cloud-only ratio): W1 28% (9% without batch), W2 0.6%, W4 2.7%, W5 44%, W6 Japan 66% at equal STP, W6 US 51% (4% without batch) | List prices on both sides; actual discounts not public (ESTIMATE) | Whether Google's cost leads survive commitment drawdown in AWS-primary accounts; 07 R-05 and R-09 | 12 summary |
| M-42 | Google's endpoint gets no cache hits on Claude | AWS's cost as a multiple of Google's: W1 1.11x, W2 0.24x, W5 1.40x. Google's cost as a multiple of AWS's: W8 1.60x | The upper bound if cache handling causes AA's measured gap (ESTIMATE) | Google's same-model cost edges in W1 and W5; W2 and W8 | 12 item 24 |

### 6.3 Workbook assumptions by workload

All 127 ESTIMATE and ASSUMPTION rows, in workbook order. The headline result for each workload is in its heading. Ranges are the workbook's Low and High columns; "None stated" means the workbook gives none.

**All workloads: 1 input (1 ESTIMATE, 0 ASSUMPTION).**

| Key | Assumption | Base | Range | Label | Basis | Conclusions sensitive to it |
|---|---|---|---|---|---|---|
| `G_cpt` | Characters per token (English text) | 4 chars | 3 to 4.5 | ESTIMATE | Rule of thumb; used only to convert tokens into Bedrock text units | Converts tokens to Bedrock Guardrails text units. More characters per token raises AWS safety cost in W1, W2, W5 and W6 |

**W1 AI-native startup inference (Google, AWS costs 1.39x): 14 inputs (14 ESTIMATE, 0 ASSUMPTION).**

| Key | Assumption | Base | Range | Label | Basis | Conclusions sensitive to it |
|---|---|---|---|---|---|---|
| `W1_mau` | Monthly active users | 400,000 users | 100,000 to 2,000,000 | ESTIMATE | Illustrative growth-stage consumer or prosumer AI app | Volume; scales both clouds. The 1.39x ratio barely moves |
| `W1_rpu` | Interactive requests per user per month | 60 requests | 20 to 150 | ESTIMATE | Illustrative | Volume; scales both clouds |
| `W1_haiku` | Share of interactive requests routed to Haiku 5.5 | 85% | 60% to 95% | ESTIMATE | Router sends simple turns to the small model; rest to Sonnet 5.5 | Model mix; same routing on both clouds |
| `W1_in` | Input tokens per interactive request | 4,000 tokens | 2,000 to 8,000 | ESTIMATE | System prompt + history + user turn | Token volume; equal list prices, so the ratio barely moves |
| `W1_out` | Output tokens per interactive request | 500 tokens | 200 to 1,000 | ESTIMATE | Illustrative | Token volume; equal list prices |
| `W1_hit` | Share of input tokens served from cache | 60% | 30% to 80% | ESTIMATE | Stable system prompt and tool schema | Cache share at list price. AA's measured provider premium (realized cache behavior) would cut W1 to 1.06x |
| `W1_wr` | Share of input tokens written to cache (5 min) | 10% | 5% to 20% | ESTIMATE | Illustrative | Cache writes; equal list prices |
| `W1_bjobs` | Offline (latency-tolerant) jobs per month on Sonnet 5.5 | 2,000,000 jobs | 0 to 5,000,000 | ESTIMATE | Enrichment, summaries, evals | **Swing.** Batch share decides W1: 1.10x with no offline jobs, 1.59x at 5M jobs |
| `W1_bin` | Input tokens per offline job | 6,000 tokens | 2,000 to 20,000 | ESTIMATE | Illustrative | Magnifies the Vertex batch discount; same direction as the job count |
| `W1_bout` | Output tokens per offline job | 800 tokens | 200 to 2,000 | ESTIMATE | Illustrative | Magnifies the Vertex batch discount |
| `W1_scr` | Tokens screened by the safety filter per interactive request | 1,000 tokens | 500 to 4,500 | ESTIMATE | User turn + response; cached system prompt not re-screened | Safety metering gap (Bedrock per text unit, Model Armor per token); higher values widen AWS's cost |
| `W1_kb` | Response payload per interactive request | 15 KB | 5 to 50 | ESTIMATE | Streamed text + metadata | Egress; minor |
| `W1_succ` | Success rate (answer accepted, or offline job completed) | 90% | 80% to 97% | ESTIMATE | Same models on both clouds, so identical by construction | Equal on both clouds; cancels in the ratio |
| `W1_util` | Average utilization of a Bedrock Reserved commitment | 70% | 40% to 95% | ESTIMATE | Steady consumer traffic with a daily cycle | Only the Bedrock Reserved check. At 70% use the 1-month and 3-month terms cost $4.29 and $3.86 per 1M input tokens against $3.00 on-demand, so Reserved is a capacity product, not a discount |

**W2 Autonomous coding agents (draw, 1.00x): 15 inputs (13 ESTIMATE, 2 ASSUMPTION).**

| Key | Assumption | Base | Range | Label | Basis | Conclusions sensitive to it |
|---|---|---|---|---|---|---|
| `W2_devs` | Developers using the background agent | 2,000 developers | 500 to 10,000 | ESTIMATE | Illustrative enterprise engineering org | Volume; scales both clouds |
| `W2_tpd` | Agent tasks per developer per month | 40 tasks | 10 to 100 | ESTIMATE | Two tasks per working day | Volume; scales both clouds |
| `W2_in` | Cumulative input tokens per task (all agent turns) | 2,000,000 tokens | 500,000 to 5,000,000 | ESTIMATE | Agent loops resend repository context every turn | Token volume; equal list prices, so the draw holds |
| `W2_out` | Output tokens per task | 40,000 tokens | 15,000 to 100,000 | ESTIMATE | Code, plans, tool calls | Token volume; equal list prices |
| `W2_hit` | Share of input tokens served from cache | 90% | 80% to 95% | ESTIMATE | Long stable prefix across turns | Cache share at list. At 80% the draw holds; AA's provider premium makes AWS 14% cheaper on cloud cost |
| `W2_wr` | Share of input tokens written to cache | 5% | 2% to 10% | ESTIMATE | Illustrative | Cache writes; equal list prices |
| `W2_wall` | Wall-clock minutes per task | 25 minutes | 10 to 60 | ESTIMATE | Anchored on AA time per task for Opus 5.5 Max (25.5 min) | Sandbox runtime; both bill active CPU, so small |
| `W2_vcpu` | Sandbox vCPUs | 2 vCPU | 1 to 8 | ESTIMATE | AgentCore default is 2 vCPU / 8 GB | Sandbox runtime; small |
| `W2_mem` | Sandbox memory | 4 GB | 2 to 16 | ESTIMATE | Illustrative | Sandbox runtime; small |
| `W2_act` | Share of wall time with active CPU (builds, tests) | 30% | 10% to 60% | ESTIMATE | Rest is waiting on the model (I/O wait not billed on either side) | Sandbox runtime; small |
| `W2_tools` | Gateway tool calls per task | 150 calls | 50 to 400 | ESTIMATE | Git, issue tracker, CI, search | Gateway charges; small |
| `W2_untr` | Untrusted tool-output tokens screened for prompt injection per task | 50,000 tokens | 10,000 to 200,000 | ESTIMATE | Web pages, issue text, dependency READMEs | Prompt-injection screening; small cloud gap |
| `W2_succ` | Merge rate for Claude Opus 5.5 (PR merged without rework) | 60% | 40% to 80% | ESTIMATE | No independent merge-rate data; identical on both clouds for the same model | **Swing** for model choice. Break-even merge rates: GPT-6.2 Astra 57.2%, Sol 55.8%, Gemini 4 Neon 58.4% vs Opus 5.5 at 60% |
| `W2_rev` | Developer review minutes per agent attempt | 15 minutes | 5 to 30 | ASSUMPTION | [INPUT: customer review-time telemetry] | Human review dominates cost per merged PR ($45 total vs about $3.5 cloud). Makes merge rate worth more than every platform line |
| `W2_rate` | Loaded developer cost per hour | $100 per hour | $60 per hour to $150 per hour | ASSUMPTION | [INPUT: customer loaded engineering cost] | Same as review time: sets the value of one merge-rate point |

**W3 Enterprise knowledge workers (AWS narrow, Google costs 1.31x; confidence L): 8 inputs (6 ESTIMATE, 2 ASSUMPTION).**

| Key | Assumption | Base | Range | Label | Basis | Conclusions sensitive to it |
|---|---|---|---|---|---|---|
| `W3_pro` | Users on the standard tier (Quick Professional / Gemini Enterprise Standard) | 16,000 users | None stated | ESTIMATE | Illustrative 20,000-employee firm on Microsoft 365 | Seat mix; moves both totals |
| `W3_ent` | Users on the upper tier (Quick Enterprise / Gemini Enterprise Plus) | 4,000 users | None stated | ESTIMATE | Power users and automation builders | Seat mix; moves both totals |
| `W3_ah_pro` | Agent-hours used per standard-tier user per month | 6 agent-hours | 2 to 15 | ESTIMATE | No usage telemetry published by either vendor | **Swing.** Break-even at 11.2 agent-hours per standard user; heavy use (15 and 40) flips W3 to Google, AWS 1.64x |
| `W3_ah_ent` | Agent-hours used per upper-tier user per month | 20 agent-hours | 10 to 40 | ESTIMATE | No usage telemetry published by either vendor | **Swing** with the standard-tier hours |
| `W3_plus` | Gemini Enterprise Plus seat price | $45 per user-month | $30 per user-month to $60 per user-month | ASSUMPTION | Only "Standard/Plus starting at $30" is verified (PR-G-060); Plus list price not captured | Unverified price. $30 gives AWS/Google 0.84x, $60 gives 0.70x; the narrow AWS verdict holds |
| `W3_gover` | Google usage charge beyond pooled seat credits ($10 Std / $15 Plus) | $0 per user-month | $0 per user-month to $15 per user-month | ASSUMPTION | Overage pricing not captured | Unverified. $15 overage widens AWS's lead to 0.53x |
| `W3_tasks` | AI-assisted tasks per user per month | 40 tasks | 10 to 100 | ESTIMATE | Illustrative | Normalizes cost per task; equal on both sides |
| `W3_acc` | Share of tasks whose output is accepted | 70% | 50% to 85% | ESTIMATE | No independent evidence of a difference; equal on both sides | Equal on both sides; cancels |

**W4 Contact center and voice (draw; confidence L): 13 inputs (9 ESTIMATE, 4 ASSUMPTION).**

| Key | Assumption | Base | Range | Label | Basis | Conclusions sensitive to it |
|---|---|---|---|---|---|---|
| `W4_calls` | Voice calls per month | 1,500,000 calls | None stated | ESTIMATE | Illustrative large consumer brand | Volume; scales both clouds |
| `W4_aimin` | AI-handled minutes per call | 6 minutes | 3 to 10 | ESTIMATE | Every call starts with the AI agent | Scales Connect per-minute cost and Gemini Live cost |
| `W4_cont` | Containment rate (resolved by AI, no human) | 45% | 30% to 60% | ESTIMATE | Equal on both sides in the base case | **Swing.** One point is worth about $199,000 a month, eight times the cloud gap; equal in the base case |
| `W4_hmin` | Human handle minutes per escalated call | 7 minutes | 4 to 12 | ESTIMATE | Illustrative | Human cost; magnifies the containment lever |
| `W4_hcost` | Loaded human agent cost per handled minute | $1 per min | $0.6 per min to $1.5 per min | ASSUMPTION | [INPUT: customer labor cost] | Human cost; magnifies the containment lever |
| `W4_chats` | Chat conversations per month | 3,000,000 chats | None stated | ESTIMATE | Illustrative | Volume; scales both clouds |
| `W4_msgs` | Messages per chat conversation | 12 messages | 6 to 20 | ESTIMATE | Both directions | Volume; drives the unverified Google per-message charge |
| `W4_chum` | Loaded human cost per escalated chat | $3 per chat | $1.5 per chat to $6 per chat | ASSUMPTION | [INPUT: customer labor cost] | Human cost; magnifies containment |
| `W4_cxmin` | Google CX platform charge per voice minute | $0.0275 per min | $0.015 per min to $0.04 per min | ASSUMPTION | Gemini Enterprise for CX / CES pricing not captured; midpoint of range | **Swing.** Unverified. The CX range moves Google platform cost from 0.62x to 1.33x of AWS |
| `W4_cxmsg` | Google CX platform charge per chat message | $0.006 per message | $0.002 per message to $0.01 per message | ASSUMPTION | Not captured; midpoint of range | **Swing** with the per-minute charge |
| `W4_cin` | Input tokens per AI chat message (Gemini 3.8 Flash) | 2,000 tokens | 1,000 to 4,000 | ESTIMATE | Illustrative | Gemini Flash chat tokens; small |
| `W4_cout` | Output tokens per AI chat message | 150 tokens | 80 to 300 | ESTIMATE | Illustrative | Gemini Flash chat tokens; small |
| `W4_fcr` | Contacts resolved (AI or human) on first contact | 85% | 70% to 95% | ESTIMATE | Equal on both sides | Equal on both sides; cancels |

**W5 Agentic commerce (Google, AWS costs 1.79x): 31 inputs (30 ESTIMATE, 1 ASSUMPTION).**

| Key | Assumption | Base | Range | Label | Basis | Conclusions sensitive to it |
|---|---|---|---|---|---|---|
| `W5_sess` | Shopping-assistant sessions per month | 5,000,000 sessions | None stated | ESTIMATE | Illustrative large retailer | Volume; scales both clouds |
| `W5_turns` | Turns per session | 8 turns | 4 to 15 | ESTIMATE | Illustrative | Volume; scales tokens, screening and runtime on both |
| `W5_haiku` | Share of turns on Haiku 5.5 (rest Sonnet 5.5) | 80% | 60% to 95% | ESTIMATE | Same routing on both clouds | Model mix; same routing on both clouds |
| `W5_in` | Input tokens per turn | 3,000 tokens | 1,500 to 6,000 | ESTIMATE | Illustrative | Token volume; equal list prices. AA's provider premium would cut W5 to 1.27x |
| `W5_out` | Output tokens per turn | 300 tokens | 150 to 600 | ESTIMATE | Illustrative | Token volume; equal list prices |
| `W5_hit` | Share of input tokens served from cache | 50% | 30% to 70% | ESTIMATE | Illustrative | Cache share at list price |
| `W5_wr` | Share of input tokens written to cache | 10% | 5% to 20% | ESTIMATE | Illustrative | Cache writes; equal list prices |
| `W5_rq` | Vector queries per turn | 2 queries | 1 to 4 | ESTIMATE | Catalog + policy retrieval | Vector queries; small |
| `W5_vec` | Vectors in the product index | 5,000,000 vectors | None stated | ESTIMATE | Illustrative catalog | Index size; S3 Vectors and Vector Search storage; small |
| `W5_dim` | Embedding dimensions | 1,024 dims | None stated | ESTIMATE | Illustrative | Index size; small |
| `W5_tier` | S3 Vectors blended tier factor applied to tier-1 query-processing price | 0.5 (factor) | 0.1 to 1 | ASSUMPTION | PR-1341 is tier 1 ($0.004/TB) and tiers down to $0.0004/TB; breakpoints not captured | S3 Vectors tier; at tier-1 the ratio is 1.83x instead of 1.79x |
| `W5_nodes` | Vector Search e2-standard-16 serving nodes (24x7) | 2 nodes | 1 to 4 | ESTIMATE | Sized for about 150 QPS peak with a replica | Google Vector Search serving cost; raises Google's side |
| `W5_rebuild` | Full index rebuilds per month (Vector Search) | 1 rebuilds | 1 to 4 | ESTIMATE | Illustrative | Google index rebuilds; small |
| `W5_tools` | Gateway tool calls per turn | 2 calls | 1 to 4 | ESTIMATE | Inventory, cart, order APIs | Gateway charges; small |
| `W5_smin` | Session wall-clock minutes | 10 minutes | 5 to 20 | ESTIMATE | Includes shopper think time | Drives AgentCore memory billed over wall time; part of the 1.79x |
| `W5_asec` | Active compute seconds per turn | 5 seconds | 2 to 10 | ESTIMATE | Illustrative | Active CPU; both bill active time |
| `W5_vcpu` | Runtime vCPUs per session | 1 vCPU | None stated | ESTIMATE | Illustrative | Runtime sizing; small |
| `W5_mem` | Runtime memory per session | 2 GB | None stated | ESTIMATE | Illustrative | Drives AgentCore memory billed over wall time |
| `W5_memwall` | AWS runtime memory billed over session wall time (1) or active time only (0) | 1 (switch) | 0 to 1 | ESTIMATE | Research states only "active CPU only" for AgentCore; memory treatment not stated (M) | **Swing.** Billing memory on active time only cuts W5 from 1.79x to 1.60x |
| `W5_musers` | Returning shoppers with long-term memory | 2,000,000 shoppers | 500,000 to 5,000,000 | ESTIMATE | Illustrative | AgentCore Memory lines; removing them gives 1.43x |
| `W5_mper` | Long-term memory records per shopper | 10 records | 3 to 30 | ESTIMATE | Preferences, sizes, addresses | AgentCore Memory lines |
| `W5_mret` | Memory records retrieved per session | 5 records | 2 to 10 | ESTIMATE | Illustrative | AgentCore Memory retrievals |
| `W5_mkb` | Size of a memory record | 1 KB | 0.5 to 4 | ESTIMATE | Illustrative | Memory record size; both sides |
| `W5_mwr` | Memory writes per session (Google Memory Bank) | 2 writes | 1 to 5 | ESTIMATE | Illustrative | Google Memory Bank writes; raises Google's side |
| `W5_stmkb` | Short-term memory event size per turn (AWS) | 2 KB | 1 to 5 | ESTIMATE | Illustrative | AgentCore short-term memory events |
| `W5_xin` | Memory-extraction input tokens per session (Google, Flash-Lite) | 3,000 tokens | 1,500 to 6,000 | ESTIMATE | Memory Bank bills model tokens separately | Google memory-extraction tokens; raises Google's side |
| `W5_xout` | Memory-extraction output tokens per session | 200 tokens | 100 to 500 | ESTIMATE | Illustrative | Google memory-extraction tokens |
| `W5_scr` | Tokens screened by safety filters per turn | 800 tokens | 400 to 1,500 | ESTIMATE | User input + response | Guardrail metering; screening user input only cuts W5 to 1.56x |
| `W5_uin` | User-input tokens per turn (input-only screening variant) | 500 tokens | 200 to 800 | ESTIMATE | Illustrative | Input-only screening variant (1.56x) |
| `W5_intent` | Share of sessions with purchase intent | 20% | 10% to 40% | ESTIMATE | Illustrative | Normalizes cost per order; equal |
| `W5_conv` | Conversion of purchase-intent sessions to orders | 20% | 10% to 35% | ESTIMATE | Same model on both sides, so equal | Equal on both sides; cancels |

**W6 Regulated enterprise, Japan base case (AWS on fit): 17 inputs (13 ESTIMATE, 4 ASSUMPTION).**

| Key | Assumption | Base | Range | Label | Basis | Conclusions sensitive to it |
|---|---|---|---|---|---|---|
| `W6_cases` | Cases per month (e.g., loan or claims files) | 400,000 cases | None stated | ESTIMATE | Illustrative Japanese financial institution | Volume; scales both clouds |
| `W6_in` | Input tokens per case (about 20 pages) | 40,000 tokens | 20,000 to 80,000 | ESTIMATE | About 2,000 tokens per page | Tokens. Prices Opus 5.5 on-demand (AWS) against Gemini 3.8 Flash Provisioned Throughput sized from the same volume (Google); moves both sides |
| `W6_out` | Output tokens per case | 3,000 tokens | 1,500 to 6,000 | ESTIMATE | Structured findings | Tokens; same as input |
| `W6_hit` | Share of input tokens served from cache | 25% | 10% to 40% | ESTIMATE | Shared instructions and policy text | Cache share; small |
| `W6_wr` | Share of input tokens written to cache | 5% | 2% to 10% | ESTIMATE | Illustrative | Cache writes; small |
| `W6_tools` | Policy-checked tool authorizations per case | 30 calls | 10 to 60 | ESTIMATE | Core-banking reads and writes | Policy-checked authorizations; small |
| `W6_scr` | Untrusted document tokens screened for prompt attack per case | 30,000 tokens | 10,000 to 80,000 | ESTIMATE | Uncached document content | Prompt-attack screening; widens AWS safety cost |
| `W6_wall` | Runtime wall-clock minutes per case | 6 minutes | 2 to 15 | ESTIMATE | Illustrative | Runtime; small |
| `W6_vcpu` | Runtime vCPUs | 1 vCPU | None stated | ESTIMATE | Illustrative | Runtime; small |
| `W6_mem` | Runtime memory | 2 GB | None stated | ESTIMATE | Illustrative | Runtime; small |
| `W6_act` | Share of wall time with active CPU | 20% | 10% to 50% | ESTIMATE | Illustrative | Runtime; small |
| `W6_stp` | Straight-through processing rate (no human rework) | 80% | 60% to 95% | ESTIMATE | Equal in the base case; see break-even for the model change in Japan | **Swing.** Google is cheaper only if Gemini 3.8 Flash's STP is within 0.96 points of Opus 5.5's |
| `W6_rew` | Human rework cost per non-STP case | $15 per case | $5 per case to $40 per case | ASSUMPTION | [INPUT: customer operations cost] | Rework cost; magnifies the STP lever |
| `W6_gtps` | Gemini 3.8 Flash throughput per GSU | 2,000 tokens/s | 1,000 to 4,000 | ASSUMPTION | Not captured for 3.8 Flash. FACT reference points: Gemini 4 Neon 345, Hydrogen 685 tokens/s per GSU | Unverified. At 1,000 tokens/s per GSU Google's total is $1,256,248, still below AWS |
| `W6_burn` | Output-token burndown multiplier for Provisioned Throughput | 6x | 4x to 9x | ASSUMPTION | Not captured for 3.8 Flash | Unverified; sizes Google's GSUs |
| `W6_peak` | Peak-to-average load factor (business-hours processing) | 2x | 1.5x to 3x | ESTIMATE | Illustrative | Sizes Google's GSUs for peak load; raises Google's side |
| `W6_szf` | Single Zone Provisioned Throughput price factor vs non-global GSU | 1x | 1x to 1.5x | ASSUMPTION | Single Zone PT price not captured | Unverified. At 1.5, Google's total is $1,242,883, still below AWS |

**W7 Training and fine-tuning (W7A draw, 0.97x; W7B AWS, Google costs 1.70x): 8 inputs (8 ESTIMATE, 0 ASSUMPTION).**

| Key | Assumption | Base | Range | Label | Basis | Conclusions sensitive to it |
|---|---|---|---|---|---|---|
| `W7_n` | Active parameters of the model being trained | 55,000,000,000 parameters | None stated | ESTIMATE | Illustrative mid-size MoE (active) or dense model | Scales FLOPs on both clouds; ratio unchanged |
| `W7_tok` | Training tokens (continued pre-training run) | 2,000,000,000,000 tokens | None stated | ESTIMATE | Illustrative | Scales FLOPs on both clouds; ratio unchanged |
| `W7_mfu` | Model FLOPs utilization, Trn3 and Ironwood (equal) | 35% | 25% to 45% | ESTIMATE | No independent like-for-like MFU for either chip; equal by construction | **Swing.** Break-even 34.1% for Trn3 against Ironwood at 35%; Trn3 needs 53.0% to match Ironwood's 3-year price |
| `W7_succ` | Probability the run completes and meets the eval target | 85% | 60% to 95% | ESTIMATE | Equal; no independent failure-rate data | Equal on both sides; cancels |
| `W7b_nodes` | Fine-tuning burst: 8x H100 nodes | 4 nodes | None stated | ESTIMATE | Illustrative | Volume; ratio unchanged at 1.70x |
| `W7b_hours` | Fine-tuning burst: hours per node per month | 72 hours | None stated | ESTIMATE | Illustrative | Volume; ratio unchanged |
| `W7b_jobs` | Fine-tuning jobs per month | 12 jobs | None stated | ESTIMATE | Illustrative | Normalizes cost per job |
| `W7b_succ` | Fine-tuning jobs that meet the eval target | 85% | 60% to 95% | ESTIMATE | Equal | Equal on both sides; cancels |

**W8 Data estate on AWS (AWS, Google costs 1.29x): 20 inputs (15 ESTIMATE, 5 ASSUMPTION).**

| Key | Assumption | Base | Range | Label | Basis | Conclusions sensitive to it |
|---|---|---|---|---|---|---|
| `W8_users` | Analysts and business users | 5,000 users | None stated | ESTIMATE | Illustrative | Volume; scales both clouds |
| `W8_qpu` | Questions per user per month | 120 questions | 40 to 300 | ESTIMATE | Illustrative | Volume; scales both clouds |
| `W8_in` | Input tokens per question (schema, semantic context, results) | 30,000 tokens | 10,000 to 60,000 | ESTIMATE | Illustrative | Tokens; AA's provider premium would widen W8 to 1.66x |
| `W8_out` | Output tokens per question | 2,000 tokens | 1,000 to 4,000 | ESTIMATE | SQL + narrative | Tokens; equal list prices |
| `W8_hit` | Share of input tokens served from cache | 50% | 30% to 70% | ESTIMATE | Schema and semantic layer cached | Cache share at list price |
| `W8_wr` | Share of input tokens written to cache | 5% | 2% to 10% | ESTIMATE | Illustrative | Cache writes; equal list prices |
| `W8_sql` | SQL queries per question | 3 queries | 1 to 6 | ESTIMATE | Illustrative | Query scans; equal prices on both sides |
| `W8_tb` | Data scanned per SQL query | 0.002 TB | 0.0005 to 0.02 | ESTIMATE | Partitioned tables | Query scans; equal prices |
| `W8_qprice` | Query engine price per TB scanned (Athena / BigQuery on-demand) | $6 per TB | $5 per TB to $7 per TB | ASSUMPTION | Neither price is in the research; set equal on both sides | Set equal on both sides; small |
| `W8_wall` | Runtime wall-clock minutes per question | 2 minutes | 1 to 5 | ESTIMATE | Illustrative | Runtime; small |
| `W8_vcpu` | Runtime vCPUs | 1 vCPU | None stated | ESTIMATE | Illustrative | Runtime; small |
| `W8_mem` | Runtime memory | 2 GB | None stated | ESTIMATE | Illustrative | Runtime; small |
| `W8_act` | Share of wall time with active CPU | 30% | 10% to 50% | ESTIMATE | Illustrative | Runtime; small |
| `W8_ws` | Working set replicated to BigQuery (Google option B) | 200 TB | 50 to 500 | ESTIMATE | About 10% of a 2 PB lake | **Swing** for option B: replica size drives storage and initial egress |
| `W8_chg` | Monthly incremental sync from AWS to Google | 20 TB | 5 to 50 | ESTIMATE | Illustrative | Monthly sync egress for option B |
| `W8_bqs` | BigQuery storage price per TB-month | $20 per TB-month | $10 per TB-month to $25 per TB-month | ASSUMPTION | Not in the research | Replica storage cost for option B |
| `W8_fte` | Engineering effort for replication and dual governance (option B) | 0.5 FTE | 0.25 to 1 | ASSUMPTION | Illustrative | Largest Google option B line; drives the 1.29x |
| `W8_fteA` | Engineering effort for cross-cloud query in place (option A) | 0.25 FTE | 0.1 to 0.5 | ASSUMPTION | Illustrative | Option A (query in place) narrows W8 to 1.09x |
| `W8_ftec` | Loaded cost per data-engineering FTE-month | $20,000 per FTE-month | $15,000 per FTE-month to $30,000 per FTE-month | ASSUMPTION | [INPUT: customer labor cost] | Scales both engineering-effort options |
| `W8_succ` | Share of answers accepted by the analyst | 75% | 60% to 90% | ESTIMATE | Same model on both sides, so equal | Equal on both sides; cancels |

### 6.4 Workbook evidence inputs (not assumptions)

These 32 inputs are observed or vendor-stated, not assumed. They are listed so the full Assumptions sheet is accounted for.

| Key | Input | Value | Label | Basis |
|---|---|---|---|---|
| `G_hours` | Hours per month | 730 hours | FACT | Billing convention: 365 x 24 / 12 |
| `G_tu` | Characters per Bedrock Guardrails text unit | 1,000 chars | FACT | PR-1253 conditions: 1 text unit = up to 1,000 characters |
| `G_gib` | GB per GiB | 1.0737 (ratio) | FACT | Definition (2^30 / 10^9) |
| `AAP_opus_b` | AA cost per task, Claude Opus 5.5 max, served by Amazon Bedrock | $10.04 per task | INDEPENDENT | AA provider comparison, 2026-12-05 (M); same list prices on all providers |
| `AAP_opus_g` | AA cost per task, Claude Opus 5.5 max, served by Google | $11.79 per task | INDEPENDENT | AA provider comparison; difference attributed mainly to cache treatment (M) |
| `AAP_son_b` | AA cost per task, Claude Sonnet 5.5 max, served by Amazon Bedrock | $8.91 per task | INDEPENDENT | AA provider comparison, 2026-12-05 (M) |
| `AAP_son_g` | AA cost per task, Claude Sonnet 5.5 max, served by Google | $14.47 per task | INDEPENDENT | AA provider comparison, 2026-12-05 (M) |
| `AA_opus_i` | AA Intelligence Index: Claude Opus 5.5 Max | 59 index | INDEPENDENT | Artificial Analysis leaderboard, 2026-12-05 |
| `AA_opus_c` | AA cost per task: Claude Opus 5.5 Max | $10.04 per task | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_opus_t` | AA time per task: Claude Opus 5.5 Max | 25.5 minutes | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_astra_i` | AA Intelligence Index: GPT-6.2 Astra | 62 index | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_astra_c` | AA cost per task: GPT-6.2 Astra | $4 per task | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_astra_t` | AA time per task: GPT-6.2 Astra | 18.5 minutes | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_sol_i` | AA Intelligence Index: GPT-6.2 Sol | 57 index | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_sol_c` | AA cost per task: GPT-6.2 Sol | $1.01 per task | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_sol_t` | AA time per task: GPT-6.2 Sol | 12.7 minutes | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_ergo_i` | AA Intelligence Index: Amazon Ergo | 38 index | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_ergo_c` | AA cost per task: Amazon Ergo | $1.67 per task | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_ergo_t` | AA time per task: Amazon Ergo | 7.8 minutes | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_neon_i` | AA Intelligence Index: Gemini 4 Neon Xhigh | 62 index | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_neon_c` | AA cost per task: Gemini 4 Neon Xhigh | $6.44 per task | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `AA_neon_t` | AA time per task: Gemini 4 Neon Xhigh | 27.5 minutes | INDEPENDENT | Artificial Analysis, 2026-12-05 |
| `FMR_ergo` | AWS internal FMR-Bench score: Ergo | 65.4 score | AWS-CLAIM | AWS launch material; not independently reproduced |
| `FMR_opus` | AWS internal FMR-Bench score: Claude Opus 5.5 | 85.3 score | AWS-CLAIM | AWS launch material; not independently reproduced |
| `W3_inc_pro` | Agent-hours included in Quick Professional | 8 agent-hours | FACT | PR-1368 conditions |
| `W3_inc_ent` | Agent-hours included in Quick Enterprise | 18 agent-hours | FACT | PR-1369 conditions |
| `W4_live` | Gemini 3.8 Live cost per hour of conversation | $0.84 per hour | INDEPENDENT | AA speech-to-speech benchmark cost, 2026-12-05 (M) |
| `W5_bpd` | Bytes per dimension (float32) | 4 bytes | FACT | float32 |
| `W7_mfu_t2` | Model FLOPs utilization, Trainium2 | 30.5% | INDEPENDENT | SemiAnalysis: Trn2 Qwen3-32B TorchTitan 30.5% compiled, 23.9% eager (M) |
| `W7_pf_t3` | Trainium3 peak dense FP8 per chip | 2.52 PFLOPS | FACT | AWS spec (silicon-infra) |
| `W7_pf_iw` | Ironwood (TPU7x) peak FP8 per chip | 4.614 PFLOPS | FACT | Google spec (silicon-infra) |
| `W7_pf_t2` | Trainium2 peak dense FP8 per chip | 1.3 PFLOPS | FACT | AWS spec: 20.8 PF per 16-chip instance |

## 7. Unresolved questions

### 7.1 How the list was built

- **Inputs.**
  - The 171 gaps recorded in the ten research JSON files.
  - The open-question sections of the deliverables: 02 Open questions; 04 §8; 06's thin-evidence list and its Insufficient-evidence rows; 13 §5.
  - Deliverable 05's "What would change the verdict" triggers.
  - Deliverable 08's `[INPUT]` items, invalidation tests and rejected-candidate triggers (§5).
  - Deliverable 07's "Proof required" `[INPUT]` items and its expiry and re-check table.
  - Deliverable 09's `[INPUT]` items, P0 baselines and leadership decisions D1 to D7.
  - Deliverable 01's `[INPUT]` item and its "What would change this assessment" list.
  - The prices deliverable 12 could not capture.
  - Deliverable 14's findings and its insufficient-evidence lists, added in the correction pass.
- **Method.**
  - Questions that ask the same thing were merged and grouped by theme.
  - Ten gaps only record the search-quota limit; they are covered in section 2.
  - Ten gaps were resolved during synthesis and two more in the correction pass (7.12).
- **Result.** 112 questions remain, nine of them added in the correction pass. 54 need Google-internal data, marked `[INPUT: …]`.
- **"Raised in" codes.**
  - Research briefs, with the gap's position in the brief's `gaps` list: IA (inventory-ai), II (inventory-infra), AS (aws-strategy), SI (silicon-infra), PR (pricing), GP (google-portfolio), LA (ledger-aws), LG (ledger-google), IN (independent), JP (japac).
  - Deliverables: 01 = executive readout; 02 OQ = Open questions item; 04 §8; 05-A to 05-H = hypothesis triggers; 06 TE = thin-evidence list; 06 IE = Insufficient-evidence rows; 07 R-n = rebuttal n; 07 RC = 07's re-check table; 08 BET-n; 09 P0-n, D-n and action IDs (PE, CM, GT, EC, EX); 12 A-n = item n in 12's list of assumed inputs; 13 OQ = §5 item; 14 plus a finding ID = deliverable 14's reviewer finding (CEO, AWSPE, CIO or INV).

### 7.2 AWS announcements and event coverage

| ID | Question | Why it matters | Evidence that would settle it | Raised in |
|---|---|---|---|---|
| A1 | What did the Technical Innovations keynote (12-03) and the Partner keynote (12-02) announce, and what did the What's New posts dated 12-03 contain? | The 135-announcement inventory is a floor. Trainium4 targets, build times and the carbon target rest on secondary summaries | Official keynote videos or transcripts; the What's New feed for 12-03 once indexed | IA 2, 3; II 7, 11, 15; 02 OQ11 |
| A2 | Were minor What's New items, Region announcements made only in local press, or in-window updates to Q Developer, Q Business, Nova Act, HealthScribe, Supply Chain or Amazon One missed? | Absence is recorded as "no public evidence found", not proof | A full pull of the What's New API and regional press for 11-16 to 12-05 | IA 1, 13, 14, 15; II 10 |
| A3 | What will Claude Managed Agents on Bedrock cost at GA, when will it reach GA, which 14 Regions host it (any in APAC), and will it match Anthropic's own platform, for example on built-in web search? | No charge in preview; $0.08 per session-hour on Anthropic's platform. In W2 it could cut AWS's stack to about four services | GA notice; Bedrock price list; Region table. [INPUT: technical and contractual status of Claude Managed Agents on Agent Platform; Managed Agents API GA date and price] | 02 OQ1; 04 §8; 06 IE; 12 A20; JP 12; 07 R-08, RC |
| A4 | Can Claude in AWS AI Factories be ordered today? At what price, lead time, minimum size and SLA, and in which countries? Is OpenAI on premises an offer or an intention? | Decides BET-4's window and the sovereign rows in 03 and 13 | A working What's New page or price sheet; a named production customer. [INPUT: Google Distributed Cloud AI pipeline and current lead times by country, JAPAC included] | IA 6, 7; II 13; 02 OQ2; 04 §8; 08 BET-4; 13 OQ11; 07 R-12, RC; 09 §7 |
| A5 | Which GPT-6 family models are GA on Bedrock and which are gated: Daybreak eligibility, and base GPT-6 Sol and Luna? When do OpenAI's stateful runtime and managed agents reach GA? What contract term lets OpenAI's proprietary models run on Bedrock, given Microsoft's API exclusivity? | Model breadth flips W1 and shapes W2. All deliverables now treat base Sol and Luna as probably GA (HYPOTHESIS, R-04) | Bedrock model-access pages per model; GA notices; filings | AS 2; 02 OQ3; 04 §8 |
| A6 | What are Bedrock Gateway's price, Regions and GA date? Does it support models on other clouds now or "next year"? Do smart-routing savings hold up independently? | A spend-control and routing layer that reaches into other clouds | Gateway documentation and price list; an independent test | IA 8; 02 OQ4; 04 §8; 07 R-07, RC |
| A7 | What are Greenlight's price, Regions and gating? How hard is rule authoring, and which policies can it actually prove? | Provable policy is part of AWS's agent-control bet (11) | Documentation, price list and hands-on reports | IA 9; 02 OQ5; 07 R-09, RC |
| A8 | When did DevOps Agent become Ops Agent, and what are Ops Agent's GA date and price? When did the frontier agents reach GA? Is the Kiro autonomous agent GA, renamed or folded into Kiro Crew? What are Kiro Crew's formal status and crew-level price? | Ledger entries PD-AWS-030 and the agent rows in 03 | AWS and Kiro documentation; price pages | IA 12, 20; LA 5; 02 OQ9, OQ10; 04 §8 |
| A9 | What are the prices and lifecycle commitments for Quick Docs, Sheets and Slides? Has Quick superseded Q Business and Q Developer? | W3 has confidence L. Quick reaching GA with seat wins inside Workspace accounts would invalidate BET-1 | Quick price page; lifecycle notices | IA 15; 02 OQ8; 08 BET-1; 07 R-11, RC |
| A10 | Is AWS Context GA or in preview for each connector, and when does it reach APAC Regions? | Sources disagree. It is AWS's free data-context layer and BET-2's main threat | AWS documentation and Region table | LA 15; 04 §8; 08 BET-2; 07 R-10, RC |
| A11 | Is budget-bounded buying by agents live in AWS Marketplace? | Agent mode, Data as a Service and Express Checkout are GA; budgets were not verified | The Marketplace blog body or documentation | IA 5; 02 conflicts table |
| A12 | Do "Security Threat Check" for Bedrock Guardrails and "Package Hound" exist? When did Strands Box ship, and does Strands improve token efficiency by 28%? What do CloudWatch Observations and the new Amazon Connect features include? | Items reported only by press or not fetched | Primary AWS pages | IA 10, 13, 19 |
| A13 | Is Nova being wound down? Will Nova 2 Pro and Nova 2 Omni reach GA or retire? Did any Nova model ship context above 2M tokens? | Tests the July 2026 wind-down report and decides PD-AWS-014 | Bedrock lifecycle page; Nova model cards; an AWS statement | IA 14; LA 3, 4; IN 4; 04 §8 |
| A14 | How does AWS define a Bedrock "customer", an "active" customer and AgentCore's "tens of thousands" of customers? | PD-AWS-021 and the second-half customer arithmetic in 04 | An earnings release or filing | IA 18; LA 12; 04 §8 |
| A15 | When did the AWS European Sovereign Cloud launch, and does it offer Bedrock and AI accelerators? | The launch date is inferred from a URL path | AWS European Sovereign Cloud documentation | II 12 |
| A16 | Is there a primary source for the "shuffle box" network, the faster data-center builds, 750 MW a year reclaimed and the 65% carbon-intensity target? What became of the AWS–Cerebras partnership? What are Nitro v7's specifications? | These claims are in 02 as Not verified | AWS primary posts; a Nitro v7 specification | II 6, 7, 8, 14 |

### 7.3 Models and benchmarks

| ID | Question | Why it matters | Evidence that would settle it | Raised in |
|---|---|---|---|---|
| B1 | What does Ergo's license text say about the revenue threshold for hosts? Will AWS lengthen the 45-day end-of-life notice? Will there be EU or APAC routes and a release cadence? Which knowledge cutoff is right, May or June 2026? | Ergo's fit for regulated and APAC buyers (13 §4.3) | Final license text; Bedrock and Hugging Face model cards | IA 16; 02 OQ6 |
| B2 | Do Ergo's independent results hold for 90 days? Throughput readings range from 35 to 300 tokens/s. No independent quality benchmark beyond runs AWS marks as independent, and no Turbo measurement, exist | The Ergo scrutiny row in 04; the Ergo figures in the conventions file | Artificial Analysis and OpenRouter time series to 2027-03-05; an independent Turbo test | IA 17; SI 4; IN 17; 02 OQ6; 04 §8; 01; 07 R-06, RC |
| B3 | Where do 2026 frontier models stand on SWE-bench Verified and Pro, GPQA, tau-bench and the LMArena Vision and WebDev boards? | Coding and agent quality claims rest on fewer boards than in 2025 | Current leaderboards | IN 2, 3; GP 3 |
| B4 | Which Gemini 4 launch details are right where DataCamp, the Q3 earnings call and the Vertex lifecycle table disagree? Is Gemini 4 Live GA or preview on the Gemini API and on Agent Platform? | Ledger accuracy; the real-time voice play (BET-5, now P1) needs Live on Agent Platform with GA terms by 2027-03-31 | Google primary pages; model cards [37] | LG 15; GP 12; 04 §8; 08 BET-5 |
| B5 | Does Artificial Analysis's measured Google-endpoint premium for Claude reflect production cache behavior? It is 1.17x for Opus 5.5 and 1.62x for Sonnet 5.5 at max effort, and higher for Opus at low effort | At AA's measured Opus ratio, AWS is 14% cheaper on W2 cloud cost. 12 models the upper bound, zero Google cache hits (M-42): Google's W1 and W5 edges narrow to 1.11x and 1.40x, W2 swings to AWS (0.24x) and AWS's W8 lead widens to 1.60x | A reproduction with Google's own harness on Opus and Sonnet at two effort levels (09 P0-4, within 30 days). [INPUT: Vertex Claude cache-hit telemetry from production accounts; root cause of the premium and a fix date] | 06 TE (GAP-07); 12 summary; 01; 07 R-02; 09 P0-4; 14 AWSPE-01, AWSPE-12 |
| B6 | Is Gemini cheaper per successful task than GPT-6.2 and Claude on enterprise agent workloads? | GAP-08 and hypotheses A and D rest on one index and one task mix | An independent cost-per-task study on enterprise agent workloads. [INPUT: third-party cost per resolved task for Gemini 3.8 Flash and Gemini 4 Hydrogen on an agentic coding benchmark, against Ergo] | 06 TE (GAP-08); 05-A; 05-D; 08 BET-6; 01; 07 R-06; 09 P0-6 |
| B7 | What merge rates and straight-through-processing rates do the candidate models reach on real customer work? | One point of merge rate or STP outweighs every platform line in W2 and W6 | Pilot measurements. [INPUT: merge-rate and STP results by model from Google-run pilots] | 12 W2, W6; 08 BET-2 |
| B8 | Which compliance attestations cover Gemini 4, Ergo and the new Claude versions, and since when? | Regulated buyers cannot use a model outside the attestation boundary | Attestation lists. [INPUT: Gemini 4 attestation list (FedRAMP, ISMAP, IRAP and others) and dates] | GP 9; 06 IE |
| B9 | What does Google pay to serve Gemini on its own silicon? | BET-6 prices on cost per successful task | [INPUT: serving cost per 1M tokens for Gemini 4 Hydrogen and Flash on Ironwood and on TPU 8i] | 08 BET-6 |
| B10 | How fast and how verbose are Gemini 4 models on the Artificial Analysis basis used for Ergo and Claude? How does Gemini 3.8 Flash score on W6's straight-through-processing task? | Ergo is judged on throughput and time per task; Gemini is not, on the same basis. Output tokens per task drive cost per task (BET-6) and W6's break-even | AA throughput and tokens-per-task series for Gemini 4 Carbon, Argon, Hydrogen and Neon and Gemini 3.8 Flash. [INPUT: Gemini 4 output tokens per task and served throughput on Agent Platform, by model and effort level] | 14 AWSPE-07; 12 W6 |

### 7.4 Silicon, capacity and infrastructure

| ID | Question | Why it matters | Evidence that would settle it | Raised in |
|---|---|---|---|---|
| C1 | Will TPU 8t and 8i reach preview or GA by 2026-12-31, as promised for "later this year"? | Decides PD-G-017, Google's silicon credibility and BET-3 | Cloud TPU release notes and price sheet [20][33]. [INPUT: TPU 8t and 8i private-preview status and GA date] | SI 3; LG 11; 02 OQ12; 04 §8; 06 IE; 08 BET-3; 01; 07 R-01, RC; 09 D3 |
| C2 | Can Trainium capacity actually be bought in APAC? The EC2 Region table lists Trn2 in Tokyo, Mumbai, Hyderabad and Melbourne, and a Capacity Block price is listed for Hyderabad; 03, 04, 06 and 13 now cite it (R-14). Where is Trainium3 offered? | Decides the APAC rationale in PD-AWS-004 and -005, and 13's silicon conclusions | A fresh EC2 Region table [22]; Capacity Block offerings by Region [23]; a Trn3 Region list | LA 7; JP 9; 04 §8; 01 |
| C3 | What are Trainium3SR's specifications, Regions and price? What are Trainium4's absolute specifications, is its "10x" per chip or per rack, when did it tape out, and how much capacity is open beyond the anchor labs? | AWS's silicon roadmap claims are relative multipliers only | AWS specification pages; independent teardown | II 2, 3; SI 4, 5; 02 OQ7 |
| C4 | Can anyone reproduce Trainium3's "more than 2x tokens per dollar" against GB300 without vendor support? Will Trainium appear in MLPerf, and Ironwood and TPU 8 in MLPerf Inference? | Every silicon cost comparison in 03, 05 and 08 rests on vendor-assisted work | An independent benchmark; MLPerf submissions. [INPUT: Ironwood cost per 1M tokens on GLM-5.3 at matched time to first token against Trainium3 and GB300, preferably measured by a third party] | II 4; SI 2, 11; 04 §8; 05-D; 06 IE; 08 BET-3; 07 R-01 |
| C5 | What model FLOPs utilization do Trainium3 and Ironwood reach on comparable runs? | W7A breaks even at 34.1% MFU for Trn3 against Ironwood at 35% | Independent like-for-like MFU. [INPUT: Ironwood MFU on comparable customer training runs] | 12 W7 |
| C6 | How is Anthropic's compute split across AWS, Google, Azure and its own sites? Did about 1 GW of Trainium go live by end-2026, and did Google deliver more than 1 GW of TPU in 2026? Where does Anthropic's incremental capacity go from 2027? | PD-G-019; hypothesis C; BET-3 invalidation test | Anthropic or Alphabet disclosures; Anthropic's first annual report | AS 3; II 9; LG 12; 04 §8; 05-C; 08 BET-3; 01 |
| C7 | How many gigawatts do AWS and Google have online and planned, and what capacity constraints did each describe in 2026? | Capacity, not chips, may bind both clouds | Earnings-call transcripts; filings | SI 8 |
| C8 | Is P6e-GB300 available on AWS? What do P7 instances cost on demand and under Savings Plans? What do A4X, A4X Max, A5X and TPU 8 cost? Is A5X GA and self-serve? | GPU and next-generation accelerator rows in 03 | Price lists; release notes. [INPUT: A5X reservation price, minimum term and lead time, and a date for a published price] | SI 6, 7; II 5; PR 10; GP 8; 02 OQ12; 07 R-04 |
| C9 | What hardware serves Claude on Bedrock, on Google and on Anthropic's own API? | Serving differences cannot be attributed to silicon without it | Vendor disclosures. [INPUT: share of Gemini and Claude traffic on Agent Platform served on TPUs, if Google chooses to disclose it] | SI 13; 07 R-02 |
| C10 | Are Pathways on Cloud, TorchTPU and TorchNeuron GA? | Developer accessibility in hypothesis D | Release notes | SI 15; LA 6 |
| C11 | Do Safe Superintelligence, Midjourney and Meta use TPUs, and on what terms? Will a second external TPU anchor sign by 2027-03-31? | BET-3's second-anchor test | Company or Alphabet disclosures | SI 10; LG 6; 08 BET-3 |
| C12 | On what hardware were Nova and Ergo trained, with how many chips and at what MFU? | Evidence for AWS's model-silicon co-design | A technical report | SI 9 |
| C13 | How often do Agent Platform customers hit 429 errors by tier, model and Region? How fast are quota increases granted? What are Claude-on-Vertex default quotas, and what quota is actually applied to a new account on each cloud? | GAP-03 rests on developer reports, not rates. The two clouds' quota mechanisms differ; the indicative gap is 3x to 60x by spend tier (M-35) | Published quota tables; a test of applied quotas on new accounts on both clouds. [INPUT: 429 rate by tier, model and Region; quota-increase turnaround; deals lost or delayed on capacity] | PR 14; 06 TE (GAP-03); 12 A23; 01; 07 R-03; 09 P0-1; 14 AWSPE-05, CIO-13 |
| C14 | Is Ironwood offered in APAC? How much in-country Gemini capacity exists in Tokyo, Osaka, Mumbai, Delhi, Sydney, Singapore and Seoul, and what would pay-as-you-go there cost? | 13's residency and capacity conclusions | TPU zone list. [INPUT: regional TPU and GPU capacity plan, 2027] | JP 9; 13 OQ2 |
| C15 | How will 2027 TPU and GPU capacity be split across Cloud quotas, in-country serving, model training and external TPU sales? How much Ironwood capacity is open to customers without anchor-lab commitments, and how much frontier capacity goes to free-tier traffic that never converts? | One pool feeds 09's P0-1, P0-3, P0-5 and P0-6, the Japan in-country action (P1), BET-3 (ranked 1) and BET-6 (ranked 3). Without explicit floors, the most recent large deal sets the split (08 §4) | A leadership allocation decision (09 D1, due 2026-12-19). [INPUT: allocation floors by claimant; Ironwood capacity without anchor-lab commitments by Region and quarter, with lead time; share of frontier capacity used by unconverted free-tier traffic] | 01; 07 R-01; 08 §4, BET-3; 09 D1, §5 |

### 7.5 Prices, quotas and commercial terms

| ID | Question | Why it matters | Evidence that would settle it | Raised in |
|---|---|---|---|---|
| D1 | What are Gemini Enterprise's list prices by edition (Business, Standard, Plus, Frontline) and its overage rules? What do Workspace with Gemini and Microsoft 365 Copilot seats cost? | W3 rests on an assumed $45 Plus seat ($30–60) and $0 overage | Google's price pages. [INPUT: Gemini Enterprise list prices and overage rules, confirmed by product management] | PR 2, 3, 17; GP 2; 02 OQ12; 12 A1, A2, A10; 07 R-11 |
| D2 | Is Gemini Enterprise for Customer Experience GA? What do it, Conversational Agents (Dialogflow CX), the CCAI Platform and Cloud speech services cost? | W4's verdict moves between 0.62x and 1.33x of AWS platform cost on this price | Price pages. [INPUT: GA status, pricing and reference customers for Gemini Enterprise for Customer Experience] | PR 4, 17; GP 6; 02 OQ12; 06 IE; 08 BET-5; 12 A3, A4; 09 GT-06 |
| D3 | What do Provisioned Throughput GSUs cost and deliver for Gemini 3.8 Flash, including the burndown rate and the Single Zone price? Is Provisioned Throughput offered for Claude 5.x on Agent Platform? What does Bedrock charge for Claude provisioned throughput? | W6 Japan rests on three unverified GSU inputs | Price pages. [INPUT: Agent Platform Provisioned Throughput coverage and price for Claude 5.x; availability and lead time for Gemini 4 and Claude 5.x by Region] | PR 6; JP 7; 06 IE; 12 A6, A7, A8, A9; 07 R-03, R-05; 09 CM-02 |
| D4 | Is the Bedrock Reserved unit per 1M or per 1K TPM-hour, and will Reserved cover Claude 5.x? Will Bedrock add a batch tier for Claude 5.5 models? | Decides whether Reserved is a discount or a capacity product. A Bedrock batch tier for Claude 5.5 would remove the batch advantage in 07 R-05, R-07, C-02 and C-04 | AWS pricing page or account-team confirmation | PR 15; 12 A15; 07 R-05, RC |
| D5 | Does AgentCore bill runtime memory over session wall time or only active time? | W5 moves from 1.79x to 1.60x | AWS pricing documentation or a metered test | 12 A14 |
| D6 | What are the S3 Vectors tier breakpoints, Athena and BigQuery scan prices, BigQuery storage, AWS Interconnect multicloud and BigQuery cross-cloud query prices, egress between 10 and 150 TB, and APAC egress? | W5 and W8 inputs; BET-2's economics | Price pages | PR 13; 12 A11, A12, A13, A17, A18; 08 BET-2 |
| D7 | What do Vertex AI Search, RAG Engine, BigQuery AI functions and vector search, AlloyDB AI and Aurora pgvector cost? What do model tuning, Knowledge Base reranking and the OpenSearch Serverless minimum cost? | Retrieval and tuning rows in 03 are not priced | Price pages | PR 5, 7, 8, 9 |
| D8 | What are Marketplace fees, EDP and PPA terms, Bedrock and SageMaker Savings Plans and flexible CUD rates? How far do negotiated prices sit below list? | Every price comparison is at list | Public terms. [INPUT: distribution of negotiated discounts on Gemini, Claude-on-Agent-Platform and TPU deals versus list]. [INPUT: Google Cloud Marketplace fees and commitment burn-down rules for AI agents; count of AI agent listings] | PR 11; 06 IE; 07 R-14 |
| D9 | What AI credits does AWS Activate give, and do credits on either cloud cover Claude? Which APAC startup cohorts run in 2026? | W1 and the startup segment; Google's up to $350,000 is known | AWS Activate terms. [INPUT: startup cohort retention onto paid Agent Platform usage] | PR 11; JP 14; 06 IE; 12 A22; 13 OQ10; 08 §5 |
| D10 | Will Gemini 4 get a latency SLO, and will either cloud commit to latency for current frontier models? | Google's latency objective covers only Gemini 2.5. Bedrock's uptime SLA (99.9%) is now known and is higher than Google's 99.5% for Gemini online inference [45] (7.12) | SLA pages. [INPUT: plan and date for a Gemini 4 latency SLA] | 06 IE; 12 A23; 09 P0-3; 14 AWSPE-14 |
| D11 | What free-tier limits apply to GitHub Copilot, Cursor, Jules, Antigravity and the Gemini CLI? | Developer acquisition comparisons | Product pages | PR 16 |
| D12 | What would telephony and payment-provider fees add to W4 and W5? | Both are excluded on both sides | Connect telephony rates; partner telephony and payment rates | PR 12; 12 A19 |
| D13 | Can JAPAC customers pay for AI services in JPY, INR, KRW, AUD or IDR on either cloud? | Procurement friction in 13 | Billing documentation | JP 13; 13 OQ9 |
| D14 | Is the Vertex Opus 5.5 global batch price of $2.50/$12.50 a page error? | Claude prices on Google's partner page carry confidence M | A corrected page [30] or a Google statement | GP 13; 03 conflicts |
| D15 | How much revenue is at risk from Gemini's price changes, in APAC and globally: the end of the Carbon and Argon launch promotion (11-30), the Flash list increase (01-01) and cache-write charges (01-12)? | Price predictability (GAP-04) gates every bet in 08 | [INPUT: Gemini consumption by model and segment before and after 2026-12-01, APAC included; the November 2026 baseline for 09 P0-2] | 13 OQ4; 08 BET-6; 01; 07 RC; 09 P0-2 |
| D16 | What 2027 Gemini price roadmap, including notice periods and the treatment of committed customers, can Google commit to publicly? | Four Gemini price changes in about eight weeks (failed-output billing, the end of a launch promotion, a Flash list increase and cache-write charges) make AI spend governance an unfavorable topic for Google (07 R-13). 09 P0-2 needs a published price-change policy, with the Flash level decided in D2 by 2026-12-28 | A published price-change and lifecycle policy. [INPUT: Gemini price roadmap for 2027 that Cloud pricing can commit to publicly] | 01; 07 R-13, RC; 09 P0-2, D2 |
| D17 | What commitment and drawdown terms apply on each cloud? Does Bedrock third-party model spend draw down AWS commitments and earn enterprise discounts? Do Google Cloud services bought through AWS Marketplace count toward AWS commitments? | Every ratio is list against list. A small AWS-only discount erases several Google leads (W2 0.6%, W4 2.7%; M-41). 09 D5 option A (Gemini through AWS Marketplace private offers) depends on Marketplace terms | Public EDP, PPA and Marketplace terms. [INPUT: whether Bedrock third-party model spend is commitment-eligible and discount-eligible in target accounts]. [INPUT: AWS Marketplace eligibility and drawdown terms for Google Cloud services]. [INPUT: Google Cloud commitment drawdown rules for Claude and partner models on Agent Platform] | 14 CIO-01, CIO-17, CEO-06; 12 summary; 09 D5 |
| D18 | How did demand respond when the Carbon and Argon launch promotion ended on 2026-11-30? | D2 sets the Flash price level by 2026-12-28 on December data. If volume and retention hold at list, the increases may partly ration scarce capacity | [INPUT: Carbon and Argon token volume and customer retention since 2026-12-01 compared with November] | 14 INV-07, CEO-08; 09 P0-2, D2 |
| D19 | What support terms, onboarding cost and time to approval does a first Google workload face in an AWS-primary regulated estate? | Weeks to production exclude procurement and third-party-risk onboarding (M-11). Support terms and quality were not researched on either cloud | Published support plans on both clouds. [INPUT: median weeks from first engagement to production approval in AWS-primary regulated accounts; landing-zone, identity-federation and log-export cost] | 14 CIO-05; 12 W6, W8; 06 IE |
| D20 | How many bytes does a BigQuery cross-cloud query move out of AWS, and is compute pushed down into AWS? | W8 option A is 1.09x only if no scanned data leaves AWS; 1.13x to 1.15x at 1% and 1.43x to 1.69x at 10% (M-40). AWS sets that egress price | A metered test with cross-cloud caching on and off [46]. [INPUT: bytes egressed per cross-cloud query, and whether compute is pushed down into AWS] | 14 CIO-02, CEO-05; 12 item 18; 08 BET-2 |

### 7.6 Financials and partner economics

| ID | Question | Why it matters | Evidence that would settle it | Raised in |
|---|---|---|---|---|
| E1 | What do Anthropic's filings say about cloud commitments, revenue through cloud partners, Amazon's and Google's stakes and supplier concentration? What will its first annual report show as revenue by channel? | Would settle much of hypothesis B and the Bedrock margin range. Amazon carries its stake at about $238.7B against $18B invested; Alphabet's stake is not in evidence | Anthropic S-1 tables; first 10-K | AS 1; 05-B; 11 |
| E2 | How much of Amazon's $578B backlog, and of Google's $561B, is lab commitments? How much of the Broadcom 3.5 GW accrues to Google Cloud? | 11 estimates about 41% for AWS (30–45%; M-29) and up to about 55% for Google (ESTIMATE, L; M-38). Anthropic is a shared concentration risk | Company disclosure. [INPUT: lab share of Google Cloud backlog, and the share of the Broadcom 3.5 GW that accrues to Google Cloud] | AS 4; 11; 14 INV-04, INV-05 |
| E3 | What revenue share and margin does AWS earn on Claude sold through Bedrock? | The Bedrock margin range is 17–73% | Anthropic's revenue by channel; AWS segment disclosure | 05-B; 11 |
| E4 | What was Amazon's actual FY2025 cash capex, and what was Google Cloud's actual Q1 2025 revenue? | Baselines in 11 and 04. Google Cloud's revenue and backlog from Q4 2025 to Q2 2026 were already in the research (7.12) | Filings and earnings releases | AS 5, 6; LG 19; 14 INV-18 |
| E5 | What is AWS's AI run-rate after Q2 2026, and will AWS disclose Bedrock or AgentCore revenue? | AWS gave no figure at re:Invent; hypothesis B triggers | Earnings releases [43] | Conventions; 05-B |
| E6 | What exactly was said on Amazon's Q3 2026 call, which products the Q1 2026 transcript names, and what the "SpaceX compute deal" reference on Alphabet's Q2 call means | Quotes come from a machine-translated or garbled transcript | Official transcripts | AS 12; LA 13; LG 20 |
| E7 | When did Wiz close, and what did Alphabet originally commit to? Were there AWS-specific layoffs or sales-compensation changes in 2026? What did the 2025 AWS reorganization change? | Hypothesis H needs organizational evidence | Primary releases; reporting | LG 5; GP 8; AS 10, 14; 05-H |
| E8 | How large is each bet in deliverable 08 today? | 08's prioritization has no internal sizing | [INPUT: revenue, growth and gross margin for Gemini Enterprise seats, Agent Platform tokens by model family, BigQuery cross-cloud usage, TPU system sales, Google Distributed Cloud AI and contact-center AI] | 08 §1 and BET-1 to BET-6 |
| E9 | What pricing latitude does Google have under its Anthropic distribution agreement? | Decides whether the Claude cost-per-task premium can be closed by price or only by cache handling (09 P0-4, D4) | [INPUT: pricing latitude under the Anthropic distribution agreement] | 07 R-05; 09 P0-4, D4 |
| E10 | How much of Google Cloud's revenue and growth comes from TPU system sales, and at what gross margin? | The compute-contest figures include them. The ceiling estimate is up to $4.2–5.9B of Q3 2026 revenue (14–19%; M-37). Hardware revenue is lumpy and is evidence of TPU demand, not of Agent Platform consumption | Segment disclosure. [INPUT: TPU system revenue and gross margin by quarter] | 14 INV-01, INV-03; 11; 01 |

### 7.7 Google portfolio status

| ID | Question | Why it matters | Evidence that would settle it | Raised in |
|---|---|---|---|---|
| F1 | At what stage is Google's Agent Identity API, and who uses it? | AWS's agent identity is in preview; Google's stage was not captured | Release notes. [INPUT: Agent Identity API launch stage and adoption] | GP 8; 02 OQ12; 06 IE; 07 R-09 |
| F2 | What is the status of Jules, Firebase Studio, Colab, the Gemini CLI repository and Project Mariner as a standalone product? | Coding and agent rows in 03 | Product pages; release notes | GP 5 |
| F3 | Are Spanner and Cloud SQL AI features, Looker and Data Studio, the Lightning Engine for Spark, Data Agent Kit, Managed Lustre at 10 TB/s and the Virgo network GA? When will BigQuery `AI.SEARCH` and `CREATE AI INDEX` leave preview? What does Knowledge Catalog cost, and which customers run BigQuery cross-cloud connections over Amazon S3 in production? | Data rows in 03; BET-2 fails if `AI.SEARCH` is still in preview on 2027-06-30 | Release notes. [INPUT: Knowledge Catalog pricing and measured accuracy lift on a public benchmark; citable production references for BigQuery cross-cloud connections over Amazon S3] | GP 7; 08 BET-2; 07 R-10 |
| F4 | Can customers buy Claude Opus and Sonnet 5.5 on Vertex with Singapore ML processing? Is Gemini Enterprise's Australian in-country option still offered? | Google's own pages conflict with Anthropic's documentation | Data-residency page [35]. [INPUT: product confirmation from Cloud AI product management and the Anthropic partnership team] | JP 10, 11; 13 OQ3; 09 PE-05 |
| F5 | When will Google's Malaysia and New Zealand Regions open? | ANZ and ASEAN residency (13) | Google Cloud Region list | JP 18 |
| F6 | What does Google offer for mainframe and legacy modernization, and with which partners? | AWS Transform has a mainframe agent in preview | [INPUT: Google's mainframe and legacy modernization offering and partners] | 06 IE |
| F7 | Historical details the ledger could not re-verify: the Google Domains sale, the Cloud IoT Core shutdown day, Duet AI's launch price, AlphaFold 3's code-release wording, Looker Modeler after preview, Dialogflow's version history, Code Assist productivity evidence, Project Astra's timing, ADK's GA date and the AP2 donation to FIDO | Confidence of individual Google ledger entries | Primary sources | LG 2, 3, 4, 7, 8, 9, 10, 13, 14; GP 8; 04 §8 |
| F8 | Does Agent Platform have a GA cross-model router, and what does it save on a public benchmark? | Without one, Google has no answer to Bedrock Gateway's claimed 40–50% routing savings (07 R-07) | Release notes; a public benchmark. [INPUT: Agent Platform routing capability, GA status and measured savings] | 07 R-07 |
| F9 | When will Agent Platform offer GA deterministic or verifiable policy enforcement? Which production customers of Agent Gateway with Model Armor can be cited? | Greenlight is AWS's provable-policy claim; Google has no formal-methods equivalent (07 R-09) | Release notes; citable references. [INPUT: roadmap date for GA deterministic policy enforcement; citable Agent Gateway and Model Armor production references] | 07 R-09 |
| F10 | Can Claude run on Google Distributed Cloud, and under what contract? | AWS has announced Claude on premises through AI Factories. If Google Distributed Cloud cannot offer it, BET-4 rests on Gemini alone | Product documentation. [INPUT: whether Claude can run on Google Distributed Cloud, and the contractual path] | 07 R-12 |

### 7.8 Adoption, customers, developers and analysts

| ID | Question | Why it matters | Evidence that would settle it | Raised in |
|---|---|---|---|---|
| G1 | Has any third party confirmed a customer outcome tied to a re:Invent 2026 launch? Can Google's named customers be independently verified? | No production claim in the study has third-party confirmation | Case studies with measured outcomes. [INPUT: referenceable Google production customers by industry, Region and workload] | IN 12; GP 11; 07 R-15 |
| G2 | Which platforms run production agents: AgentCore, Agent Platform, LangGraph, CrewAI or the OpenAI Agents SDK? | GAP-16 rests on download counts | An independent survey. [INPUT: ADK projects deployed to Agent Runtime] | IN 11; 06 TE (GAP-16) |
| G3 | How many people use Kiro, Antigravity and the Gemini CLI? What do the 2026 Stack Overflow and JetBrains surveys show beyond Claude Code and Copilot, and is Antigravity's 15% global or India-only? | GAP-11 rests on surveys, not active use | Survey tables. [INPUT: Antigravity weekly active developers, Gemini CLI active users and enterprise seat retention after the Code Assist sunset] | IN 5, 6, 7; 06 TE (GAP-11); 07 R-11; 08 §5 |
| G4 | How many paid Gemini Enterprise seats are there, at what realized price and consumption, and with what attach in AWS-primary accounts that run Workspace? Does Workspace pull through Agent Platform and BigQuery? Does AI attach stall after the price rises? | BET-1 and hypothesis G | [INPUT: paid Gemini Enterprise seats, realized price per seat, consumption per seat and attach rate in AWS-primary Workspace accounts] | GP 10; 05-G; 06 IE; 08 BET-1 |
| G5 | Where, why and to whom does Google lose AI deals against Bedrock, by segment and Region, APAC included? | No row in 03 or 06 can show where deals are actually lost | [INPUT: win/loss against Bedrock by reason code, segment and Region, H2 2026, including capacity, price, residency (Australia) and product churn or model retirement as reasons] | 06 IE; 08 BET-4; 13 OQ1; 01; 07 R-16, rebuttals not to use; 09 P0-1, §1 |
| G6 | How strong are Google's partner and marketplace channels: GSI capacity, certified practitioners, partner-sourced AI revenue, Marketplace AI transaction value and fees? | AWS claims 22 FDE partners and a $1B FDE investment | [INPUT: partner-program metrics, certified AI practitioners at top GSIs, partner-sourced AI revenue, and Marketplace AI and agent transaction value and fee terms]. [INPUT: time to production for partner-led agent deployments, with references] | GP 11; 06 IE; 07 R-14 |
| G7 | Where do Gartner and Forrester place Google and AWS in 2025–26, and what did analysts say about re:Invent 2026? | GAP-21 captures one side only | Analyst reports. [INPUT: Google's Gartner and Forrester placements, 2025–26] | IN 9; LG 18; AS 9; 06 TE (GAP-21) |
| G8 | What do the surveys the study could not retrieve show: Flexera 2026, the Morgan Stanley CIO survey, Battery Ventures, Retool, KPMG, McKinsey and a16z? What are OpenRouter's author-level token shares? | Enterprise demand evidence is thin outside Menlo | The surveys themselves | IN 10, 16 |
| G9 | What do Reddit developers and commentators such as Simon Willison, Latent Space and Stratechery say about re:Invent 2026? Has anyone compared it with Google Cloud Next '26 and Microsoft Ignite 2026? | Sentiment skews to Hacker News | Direct reading once search is available | IN 8, 13, 14; SI 12 |
| G10 | Is there independent evidence on Google Cloud's enterprise sales coverage, partner quality or account management? | GTM weaknesses in 04 are limited to capacity, developer experience and lifecycle | Independent customer surveys | LG 17; 05-H |
| G11 | Are EKS Auto Mode, Aurora DSQL, zero-ETL, Model Distillation, Custom Model Import and Marketplace agents widely used? | Recorded as "no public evidence found", not failure | AWS adoption disclosures | LA 17 |
| G12 | Which way are the path-dependency signals moving: lab-direct growth against Bedrock growth, Claude features appearing first on other clouds, AWS AI revenue concentrating in existing accounts, regulated buyers buying directly from labs? | Triggers that would change the verdicts on hypotheses A, B, C and F | Disclosures named in 05's triggers | 05-A, 05-B, 05-C, 05-F; 01 |
| G13 | What share of enterprise API spend does Gemini hold after Gemini 4's release? | Menlo's 9% predates Gemini 4: its fieldwork ran 8–26 September 2026. GAP-02 is High, not Critical | A post-launch survey; OpenRouter shares. [INPUT: Agent Platform Gemini 4 token and revenue share, December 2026 versus September 2026] | 14 INV-02; 06 TE (GAP-02) |

### 7.9 Reliability and operations

| ID | Question | Why it matters | Evidence that would settle it | Raised in |
|---|---|---|---|---|
| H1 | Are Google's spend caps GA, and how fast are caps and budget alerts enforced on both clouds? | A widely discussed report described an alert 10 hours late; the GA date rests on Hacker News commenters | An independent test of enforcement latency on both clouds. [INPUT: cap enforcement latency distribution and GA documentation] | 02 OQ12; 03 Spend controls; 06 IE; 07 R-13; 09 P0-2 |
| H2 | What monthly availability do Gemini and Claude endpoints on Agent Platform achieve, and AWS's equivalents? What incidents fell below the post-event-summary threshold in 2026? | Incident lists are not availability rates | Status histories. [INPUT: measured monthly availability of Gemini and Claude endpoints on Agent Platform] | AS 11; IN 15; 06 IE; 01 |

### 7.10 JAPAC

| ID | Question | Why it matters | Evidence that would settle it | Raised in |
|---|---|---|---|---|
| I1 | What are AWS's and Google's cloud market shares in Japan, India, Korea, Australia and Southeast Asia? | Only Japan Government Cloud counts are hard numbers | Synergy, IDC, Gartner or Canalys country data | JP 2; 13 OQ8 |
| I2 | Are AWS's APAC investment figures and Region launch dates as recorded? | Taken from earlier knowledge, not re-fetched | AWS press releases | JP 3, 4 |
| I3 | Do AWS and Google hold Korea's CSAP certification, and what came of the national foundation-model program? | Korean public sector | KISA and ministry pages | JP 5; 13 OQ6 |
| I4 | What is the DPDP Rules timeline in India? Which compute providers serve the IndiaAI Mission, and where do Sarvam and BharatGen run? | India residency and public-sector AI | MeitY and IndiaAI pages | JP 6 |
| I5 | What do Gemini and Claude cost in APAC Regions on each cloud? | Claude APAC prices are estimated from the +10% rule; Vertex APAC premiums are unknown | Rendered price pages | JP 7, 8 |
| I6 | Where are SEA-LION, Sahabat-AI, ILMU, Typhoon, TAIDE and FoxBrain hosted? Which telcos are aligned with which cloud beyond KDDI–Google and SK–AWS? | Local-model and telco routes to market (13 §4.5) | Company announcements | JP 15, 16 |
| I7 | What do Korea's AI Basic Act, Australia's automated-decision transparency rules, Singapore's agentic-AI framework, Indonesia's GR 71/2019, Vietnam's PDP Law and Taiwan's AI Basic Act require? | Regulatory fit by market | Primary legal texts | JP 17 |
| I8 | Is Bedrock offered in AWS's China Regions, and are OpenAI models on Bedrock offered to China-controlled entities? | GCR section of 13 | AWS China documentation [34] | 13 OQ7 |
| I9 | What should Google's Japan Government Cloud strategy be after SAKURA's certification and the Digital Agency's concentration concern? | AWS has 1,564 municipalities to Google's 8 | [INPUT: Japan public-sector pipeline and partner plan] | 13 OQ5; 08 BET-4 |
| I10 | How much in-Region Provisioned Throughput do APAC customers buy? | Single Zone Provisioned Throughput exists, but uptake is unknown | [INPUT: in-Region Provisioned Throughput uptake by APAC country] | 06 IE |
| I11 | How do FSA supervision, FISC security guidelines and ISMAP apply to frontier AI services on each cloud in Japan, and which services does each cloud's FISC-relevant documentation cover? | They govern Japanese financial institutions' cloud and AI use. This study did not research them. The Japan in-country action (P1) has a 30-day gate | FSA and FISC publications; each cloud's FISC compliance documentation; the ISMAP register. [INPUT: Japanese regulated deals where in-country frontier processing was a recorded blocker] | 14 CIO-09; 13 OQ12; 09 (Japan gate) |
| I12 | How many Japanese characters does a token hold for Claude, Gemini and Ergo, and how does that change each cloud's cost for Japanese text? | W6 Japan converts at the English rate of 4 characters per token (M-32), so Bedrock's text-unit charges are an upper bound | Tokenizer tests on a Japanese corpus. [INPUT: measured characters per token for Gemini models on customers' Japanese documents] | 14 AWSPE-18; 12 W6; 13 OQ13 |

### 7.11 Method

| ID | Question | Why it matters | Evidence that would settle it | Raised in |
|---|---|---|---|---|
| J1 | Would a matched sample change the ledger comparison? | The ledgers have 50 and 34 entries chosen differently | A matched re-sample of 2023–26 keynote promises from both vendors. [INPUT: whether Cloud AI competitive intelligence wants this done] | 04 §8 |
| J2 | Should slips be measured to GA or to first availability? | AWS's median slip is 5.1 months measured to first availability and 9.3 months measured to GA (section 8.4) | A decision by the study lead, applied to both ledgers | This appendix |
| J3 | Do official transcripts confirm the keynote and earnings-call figures taken from third-party transcripts? | Stage numbers carry confidence M | Official AWS and Amazon transcripts | IA 23; AS 12; LA 13 |
| J4 | Are the nine AWS ledger entries whose current status rests on stale sources still current? | Section 5.1 | Current AWS documentation and lifecycle pages | LA 1; 04 († rows) |

### 7.12 Research gaps resolved during synthesis and the correction pass

| Gap | Resolution | Where |
|---|---|---|
| GP 8: Ironwood GA date (2025-11-06 announcement vs 2026-03-31) | 2026-03-31, from Google's own Cloud TPU release notes [20]. The research called it an independent tracker's date | Conventions; 01, 02, 03, 04, 05, 09, 12, 13 |
| The pricing brief's $0.08 per session-hour Managed Agents charge on Bedrock | No charge on Bedrock in preview; $0.08 is Anthropic's own-platform price [1][2] | Conventions; 02, 03, 04, 05, 07, 11, 12, 13 |
| IA 22 and II 16: Google equivalents from pre-mid-2026 knowledge | Replaced with the Google portfolio brief's 12-05 statuses | 02, 03 |
| AS 8 and LA 10: no independent Ergo placement | Artificial Analysis index 38, rank 18 overall and second among open-weight models; OpenRouter throughput [10][13] | Independent brief; 02, 03 |
| GP 4: Artificial Analysis top-three values | Claude Fable 5.2 65, GPT-6.2 Astra 62, Gemini 4 Neon 62 [19] | Independent brief; Conventions |
| GP 3: LMArena returned 403 | Read through mirrors: Gemini 4 holds text ranks 1–3 | Independent brief; Conventions |
| IA 11: "Cost-Optimized Agents" | It is the AgentCore cost-visibility feature, not a separate product | 02 |
| IA 4: Werner Vogels keynote | There was none; nothing is missing | 02 |
| JP 9 (in part): Trainium in APAC | 03, 04, 06 and 13 now use the EC2 Region table, which lists Trn2 in four APAC Regions [22]. Whether capacity can be bought there stays open (C2) | 03, 04, 06, 13 |
| Gemini 2.5 retirement date (sources give 10-16 and 10-20) | Stated as October 2026 | 03 |
| 06 IE and 12 A23 (in part): the Bedrock SLA | 99.9% monthly regional uptime, credits of 10/25/100%; fetched by the review [45]. Google's Gemini online inference SLA is 99.5%, credits of 10/25/50% | Conventions; 01, 03, 05, 06, 12, 13, 14 (correction pass) |
| LG 19 (in part): Google Cloud revenue and backlog, Q4 2025 to Q2 2026 | Already in the Google ledger brief's quarterly table (ledger-google.md lines 145–147): revenue $17.66B, more than $20.0B and $24.8B; backlog $240B, $462B and $514B | 11 (correction pass) |

## 8. Conflicts found and how they were resolved

### 8.1 Conflicts resolved for the whole study

These were settled in the conventions file, so every document should use the same answer.

| ID | Conflict | Evidence on each side | Resolution | Applied in |
|---|---|---|---|---|
| R-01 | Price of Claude Managed Agents on Bedrock | The pricing brief recorded $0.08 per session-hour, billed by AWS. AWS's What's New post says there is no additional charge beyond Claude tokens and AWS resources [2]. Anthropic's pricing page applies $0.08 to its own platform and says its rates do not apply on Bedrock [1] | No charge on Bedrock during the preview. The pricing brief misread Anthropic's page. The GA price is unknown | 02, 03, 04, 05, 07, 11, 12, 13 |
| R-02 | Ironwood GA date | Google's 2025-11-06 post was headlined as GA but said "generally available in the coming weeks" [21]. The Cloud TPU release notes record TPU7x in preview on 2025-11-24 and GA on 2026-03-31 [20]. The Google portfolio brief called the second date an independent tracker's | 2026-03-31, from Google's release notes. Either date is well before re:Invent, so no position depends on it | 01, 02, 03, 04, 05, 09, 12, 13 |
| R-03 | Delivery-ledger totals | The research ledgers' totals against deliverable 04's six re-ratings (table below) | Use the re-rated totals: AWS 19 DELIVERED, 11 DEPRECATED-REPOSITIONED, 6 LIMITED-AVAILABILITY, 4 PARTIAL, 4 DELAYED, 3 UNVERIFIABLE, 2 DELIVERED-LIMITED-ADOPTION, 1 ASPIRATIONAL-NOT-COMMITMENT; Google 14 DELIVERED, 6 DEPRECATED-REPOSITIONED, 4 PARTIAL, 4 UNVERIFIABLE, 3 LIMITED-AVAILABILITY, 2 DELAYED, 1 DELIVERED-LIMITED-ADOPTION | Conventions; 03, 04, 05 |
| R-04 | OpenAI model status on Bedrock | The price list shows ungated prices for GPT-6 Sol and Luna. AWS's documentation history lists the Daybreak variants of Sol and Luna for eligible customers. The ledger shows GPT-6.2 Astra and Sol GA on 11-17 [24]. About Amazon describes the wider partnership [25] | GA for GPT-5.6, GPT-6 Astra, GPT-6.2 Astra and GPT-6.2 Sol. Daybreak (cyber) models gated. Base GPT-6 Sol and Luna probably GA (HYPOTHESIS) | 02, 03, 07, 12, 13 |
| R-05 | AWS AI revenue | Recaps implied a new figure | None at re:Invent. AWS's last figure is a run-rate above $25B, from Q2 2026 earnings (AWS-CLAIM) [44] | All |
| R-06 | Trainium2 availability | The research ledger rated it DELIVERED. It launched in one Region through Capacity Blocks [9] and was "largely sold out" in April 2026 (AWS-CLAIM) | LIMITED-AVAILABILITY, the same standard applied to Trainium3 | All. Deliverable 04's APAC wording now follows the Region table (Q-03) |

**The six ledger re-ratings behind R-03** (deliverable 04, section 2):

| Entry | Research verdict | Re-rated | Reason given |
|---|---|---|---|
| PD-AWS-004 Trainium2 | DELIVERED | LIMITED-AVAILABILITY | One Region and reservations only at GA; still sold out; same standard as Trainium3 |
| PD-AWS-020 Amazon Q in QuickSight | DEPRECATED-REPOSITIONED | DELIVERED | Live under the Quick brand with no forced migration. Google renames on the same facts are scored DELIVERED |
| PD-AWS-034 zero-ETL vision | PARTIAL | ASPIRATIONAL-NOT-COMMITMENT | An undated vision. The concrete commitment is scored separately as DELIVERED |
| PD-G-003 Gemini 2.0 Flash | DELAYED | DELIVERED | GA 5 days after the window, inside the 2-week tolerance applied to AWS |
| PD-G-014 Jules | DELIVERED | DELAYED | "Early 2025" met by a public beta 50 days after Q1. AWS's Nova Premier, 30 days late, is DELAYED |
| PD-G-031 Gemini 2.5 Flash | PARTIAL | DELIVERED | Shipped GA. Preview prices are not commitments, the standard applied to Kiro |

### 8.2 Conflicts resolved, or deliberately left open, inside individual deliverables

| ID | Conflict | Resolution | Where |
|---|---|---|---|
| R-07 | Status of AI Factories with Claude: one inventory had Announced (undated) after a 404; the other had GA from a What's New entry worded "now deliver", with no price, SLA or Region list [26] | Announced (undated), dated 12-02. No price, SLA, country list or production customer. A lead time of about 3–6 months is reported | 01, 02, 03, 07 |
| R-08 | OpenAI models in AI Factories: About Amazon says they can run on premises "for the first time"; iTWire calls it an intention [27] | Announced (undated), readiness N / N / N. Left open | 02, 03 |
| R-09 | AWS Marketplace for agents: one inventory could not verify it; the other found GA What's New posts dated 11-19 [39] | GA for agent mode, Data as a Service and Express Checkout. Budget-bounded buying not verified | 02, 07 |
| R-10 | IBM and AWS APAC Center of Excellence: GA in one brief, Announced (undated) in another [40] | Counted as launched; it is a five-year collaboration | 02 |
| R-11 | Gemini on Google Distributed Cloud: GA in the Google portfolio brief, Preview in JAPAC | Both hold. Air-gapped GDC with Gemini is GA; KDDI's Japan offering is in trial [41] | 01, 02, 07, 08, 13 |
| R-12 | Kiro Crew: listed as GA; AWS says "starting today" with no label [38] | Counted as GA and flagged | 02 |
| R-13 | Ergo throughput: about 147 tokens/s median on OpenRouter at launch, 188–209 three days later; 164 then 300 on Artificial Analysis; one Hacker News user saw 35; AWS claims more than 400 [10][12][13] | Treat as volatile and show every figure with its date and source | Conventions; 01, 02, 03, 04, 05, 07, 13 |
| R-14 | Trainium in APAC: the JAPAC brief found none; the EC2 Region table lists Trn2 in Tokyo, Mumbai, Hyderabad and Melbourne [22], and the Capacity Block price list names Hyderabad [23] | Cite the Region table for where Trn2 is listed and the ledger rating for whether capacity can be bought | 03, 04, 06, 13 |
| R-15 | Ergo's rank: 18th on the Artificial Analysis index against "second of 36 open-weight models" [13] | Both true for different populations; both shown with the population named | 03 |
| R-16 | List-price parity for Claude against Artificial Analysis's measured cost per task, which is higher on Google's endpoint [17][18] | List prices are the base case; the measured premium is a sensitivity | 01, 03, 06, 07, 09, 12 |
| R-17 | Claude Fable 5.2 fast mode: the pricing brief called it first-party only; Anthropic's announcement lists it for Google Cloud and not AWS [42] | Available on Google Cloud, not AWS (M). The pricing note referred to Anthropic's own price list | 03 |
| R-18 | Bedrock Reserved tier: the conventions say Bedrock "sells a Reserved tier"; the price list shows it covers Claude 4.5 and 4.6 and Haiku 4.5, not Claude 5.x, with a unit labeled "per 1M TPM-hour" [36] | Coverage narrowed to older models. Unit read as per 1K TPM-hour (ESTIMATE, M) | 03, 07, 12 |
| R-19 | TPU 8t and 8i: one brief marked them delayed; the Google ledger marked them unverifiable until the window closes [32][33] | "GA not verified; due by 2026-12-31" | 01, 03, 04, 06, 07, 08, 09 |
| R-20 | Gemini 2.5 retirement date: 10-16 in one source, 10-20 in another [31] | Stated as October 2026 | 03 |
| R-21 | Agent Platform's Claude Opus 5.5 global batch price of $2.50/$12.50 does not fit its other Claude prices [30] | Treated as a probable page error; not used | 03, 09 |
| R-22 | Bedrock Gateway support for models on other clouds: the What's New page against keynote recaps that say "next year" [28] | Left open; re-check 2027-04-15 | 04, 07 |
| R-23 | AWS Context: GA on AWS's What's New page [29] and About Amazon; preview in some recaps | Counted GA in 02 from the primary page; left open in 04 per connector | 02, 04, 07 |
| R-24 | Gemini 4 launch details: DataCamp says Argon came first, for trusted cyber defenders; the Q3 call says Carbon went to them first; the Vertex lifecycle table shows Argon GA [37] | The ledger relies on Google's own sources; left open | 04 |
| R-25 | Claude on Vertex in Singapore: Google's page marks ML processing in Singapore for Claude 5.x [35]; Anthropic's documentation lists only global and multi-region endpoints for Claude 4.5 and later | Left open; needs product confirmation | 13 OQ3 |
| R-26 | Nova Premier: a July 2026 report says it is being wound down; AWS's lifecycle page does not list it | Shown as unconfirmed; DELAYED verdict unaffected | 04 |

### 8.3 Inconsistencies found while compiling, and their resolution

These are quality problems found while compiling this appendix. Each one had a suggested fix for the drafting owner. The correction pass after the adversarial review resolved them; the Status column names the documents that carry each fix.

| ID | File and section | Problem | Suggested fix | Status |
|---|---|---|---|---|
| Q-01 | 02: "Conflicts between research files" table (Claude Managed Agents row); deep dive "2. Claude Managed Agents for Bedrock"; inventory row AI-014; Open questions item 1. 13: §2.1 AI-native startups | Both call the Bedrock price "unresolved" or "disputed" and read Anthropic's page as saying AWS bills $0.08. This contradicts R-01 and the quotation in 03, 04 and 05 | Adopt R-01 and cite both pages | Resolved in the correction pass (02, 13) |
| Q-02 | 02: deep dive "5. Trainium3 cost claim and Trainium4 roadmap" and inventory row INF-003. 13: §4.2 APAC availability lag history (Ironwood row) | Ironwood's GA date shown as "disputed (2025-11-06 or 2026-03-31)" | Use 2026-03-31, citing the Cloud TPU release notes (R-02) | Resolved in the correction pass (02, 13) |
| Q-03 | 04: §2 Re-ratings (PD-AWS-004); §3 Theme 1, row PD-AWS-004; §4 APAC lag table (Accelerators row); §7 Symmetric comparison (silicon access row); §8 open question on APAC Trainium | "No APAC found after 24.0 months" for Trn2. The EC2 Region table cited by 03, 06 and 13 lists Trn2 in four APAC Regions, and the price list names a Hyderabad Capacity Block | Keep LIMITED-AVAILABILITY on the sold-out grounds; correct the APAC wording and lag figure | Resolved in the correction pass (04) |
| Q-04 | 04: §1 Source limits (Ironwood GA date note) and §2 ("Conflict with the shared facts") | Notes say the conventions file calls 2026-03-31 an independent tracker's date and carries the research totals. The conventions file has since adopted both of 04's positions | Delete both notes | Resolved in the correction pass (04) |
| Q-05 | 04: §4 Claims arithmetic (Ergo throughput) and §5 scrutiny table (Ergo row). 13: §2.1 and §4.3. 01: "What AWS is promising that customers should scrutinize", Ergo bullet. Conventions: Ergo bullet | Only the OpenRouter figure (147, then 188–209) is given. Artificial Analysis's 164 at launch and 300 on 12-05, used in 02, 03, 05 and 07, is omitted, so 04's "37% of the claim" understates the latest reading. 01 cites the Artificial Analysis leaderboard (its source 6) for the 147 figure, which Artificial Analysis did not report | Show both series with dates, as 07 R-06 does (R-13) | Resolved in the correction pass (Conventions, 01, 04, 13) |
| Q-06 | 13: §1 (first list) and §2.1 | States as FACT, H that the re:Invent additions GPT-6 Sol and Luna are for eligible customers only. 02, 03, 07 and the conventions treat base Sol and Luna as probably GA (HYPOTHESIS); 12 treats GPT-6.2 Sol as GA | Align with R-04 and keep the HYPOTHESIS label until access pages are checked | Resolved in the correction pass (13) |
| Q-07 | 13: Sources, entry 106 | The AWS China page [34] is the only deliverable URL not found in any research file | Confirm it was fetched under the conventions' rule for checking a disputed fact, or replace it with a research source | Resolved in the correction pass (13). The page was re-fetched on 2026-12-05 and confirms its claims: Beijing is operated by Sinnet and Ningxia by NWCD, with separate AWS (China) accounts |
| Q-08 | 03: §3 Models, row "Latency to first answer token" | The row's AWS evidence is Ergo throughput in tokens per second, a different metric from time to first token | Rename the row or give time-to-first-token figures | Resolved in the correction pass (03): the row is now time to first answer token, with first-token figures |
| Q-09 | 02: deep dive "8. AI spend governance". 03: §4 Model platforms, Spend controls row. 07: R-13, Google's position. 09: P0-2. 13: §2.2 Digital natives | The same Hacker News report [14] is labeled OTHER-CLAIM, unverified in 02 and INDEPENDENT, M in 09 and 13. 03 and 07 date spend-caps GA to 2026-10-30 on the word of commenters in the same thread | Use one label (OTHER-CLAIM for the user's report) and mark the GA date as unverified | Resolved in the correction pass (02, 03, 07, 09, 13) |
| Q-10 | Sources lists of 02, 03, 04, 05, 06, 09, 11 and 12 | Metadata differs for the same URL. The ITPro live blog [8] is dated 12-02 in 02 and 11 and 12-01 in 04. Google's Ironwood post [21] carries one title in 02, 03, 05, 06 and 09 and another in 04 and 12. The AWS–OpenAI post [25], listed here earlier, was harmonized to "2026-12-01 (updated 2026-12-02)" in every deliverable while this appendix was compiled | Harmonize titles and dates; this register uses one version of each | Resolved in the correction pass for the entries named: the ITPro and Ironwood entries now match in every deliverable, and 02, 11 and 13 were harmonized to this register. Smaller title and date differences remain in other lists |
| Q-11 | 07: R-05, "What is true" | Menlo's enterprise spend shares are labeled OTHER-CLAIM. 01, 05, 08, 09 and 13 label the same survey INDEPENDENT, M | Use one label, with the investor disclosure the conventions require | Resolved in the correction pass (07) |
| Q-12 | 05: §B, the $100 model | Compute as a share of token revenue is 25–45% in Step 2, 30–45% as the infrastructure fee in outcome (i) and 25–40% in the outcome (ii) assumptions | Use one range, or explain why the fee and the lab's wholesale cost differ | Resolved in the correction pass (05): one range, 25–45%, with central cases of 35% and 30% |
| Q-13 | 12: Bottom line. 06: GAP-07. 01: "What AWS got right", Measured cost per task. 07: R-02, Google's position | "1.2x to 2.7x" mixes effort levels. The 1.2x is Opus 5.5 at max effort; the 2.7x is Opus 5.5 at low effort ($2.64 against $0.98), which 06 and 09 compare with providers "elsewhere" and 01, 07 and 12 attribute to Bedrock. The workbook uses max effort only (1.17x and 1.62x) | State the effort level and the comparator, as the table in 09 P0-4 does | Resolved in the correction pass (Conventions, 01, 06, 07, 12) |
| Q-14 | Research files: google-portfolio gap 8 | It calls 2026-03-31 an "independent tracker" date, though the date comes from Google's release notes | Note the correction in the research file, or rely on R-02 | Handled by relying on R-02. Research files are not edited after the fact |
| Q-15 | 01: "What would change this assessment", last line | Points to `14-adversarial-review.md` for the direct answers and the four-perspective review. That file did not exist on 2026-12-05 | Publish 14 with 01, or remove the pointer | Resolved in the correction pass (01, 14): deliverable 14 now exists |

### 8.4 A method caveat on slip statistics

- **The figure.** The conventions file and deliverables 03 and 05 cite a median AWS slip of 5.1 months across three late dated commitments: Nova Premier (1.0 month), Nova any-to-any (5.1 months) and Trn1 (9.3 months).
- **How it was measured.** The Nova any-to-any slip runs to a gated preview, not to GA. Measured to GA, that item is still open after more than 17 months, which would move the AWS median to 9.3 months.
- **The Google side.** Google's Jules slip of 1.6 months is also measured to a public beta, so the rule is applied to both vendors.
- **What to do.** The study lead should decide whether slips are measured to first availability or to GA (question J2) and apply the choice to both ledgers. Until then, quote the AWS figure as "5.1 months to first availability".

## Sources

1. Pricing — Claude API Docs — Anthropic, 2026-12-05 (accessed). https://platform.claude.com/docs/en/about-claude/pricing
2. Claude Managed Agents for Amazon Bedrock now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
3. Amazon Rushes Out Latest AI Chip to Take On Nvidia, Google (headline/snippet only; paywalled, not bypassed) — Bloomberg, 2025-12-02. https://www.bloomberg.com/news/articles/2025-12-02/amazon-rushes-latest-ai-chip-to-market-to-take-on-nvidia-google
4. Amazon shifts AI strategy with new open-weights Ergo model and faster Trainium3SR system (fetch blocked 403; search snippet only) — GeekWire, 2026-12-01. https://geekwire.com/2026/amazon-shifts-ai-strategy-with-new-open-weights-ergo-model-and-faster-trainium3sr-system
5. Startups find Amazon's AI chips 'less competitive' than Nvidia GPUs, internal document shows (Japanese edition of a Business Insider report) — Business Insider Japan, 2025-11-10. https://www.businessinsider.jp/article/startups-amazon-ai-chips-less-competitive-nvidia-gpus-trainium-aws-2025-11/
6. Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman & Sam Altman — The Singju Post, 2026-12-01. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/
7. Amazon Q3 Earnings Call Full Transcript (AI-assisted translation) — iTiger, 2026-10-29. https://www.itiger.com/news/1163291845
8. AWS re:Invent 2026: All the news, updates, and announcements (live blog) — ITPro, 2026-12-02. https://www.itpro.com/it-infrastructure/live/aws-re-invent-2026-all-the-news-updates-and-announcements-from-the-day-one-keynote
9. Amazon EC2 Trn2 instances are generally available — AWS What's New, 2024-12-03. https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-ec2-trn2-instances-available
10. Amazon Ergo 1.0 providers — OpenRouter, 2026-12-05 (accessed). https://openrouter.ai/amazon/ergo-1.0
11. Amazon Ergo 1.0 Review: Benchmarks, Pricing and Our Tests vs Claude Opus 5.5 — AI/ML API (reseller), 2026-12-01 (updated 2026-12-03). https://aimlapi.com/blog/amazon-ergo-review
12. Amazon Ergo: A fast, cost-effective open-weights model (discussion thread) — Hacker News, 2026-12-01. https://news.ycombinator.com/item?id=50718402
13. Amazon Ergo model page — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/amazon-ergo
14. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
15. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
16. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
17. Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
18. Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
19. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
20. Cloud TPU release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
21. Announcing Ironwood TPUs General Availability and new Axion VMs — Google Cloud blog, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
22. Amazon EC2 instance types by Region — AWS docs, 2026-12-05 (accessed). https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-regions.html
23. Amazon EC2 Capacity Blocks for ML pricing — AWS, 2026-12-05 (accessed). https://aws.amazon.com/ec2/capacityblocks/pricing/
24. OpenAI GPT-6.2 Astra and GPT-6.2 Sol are now generally available on Amazon Bedrock — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/openai-gpt-6-2-astra-sol-amazon-bedrock/
25. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
26. AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
27. AWS re:Invent 2026 day 3: Claude goes on-premises, Aurora learns to branch, and Swami Sivasubramanian says agents are built on data — iTWire, 2026-12-03. https://itwire.com/business-it-news/data/aws-re-invent-2026-day-3-claude-goes-on-premises-aurora-learns-to-branch-and-swami-sivasubramanian-says-agents-are-built-on-data
28. Amazon Bedrock Gateway and smart routing are now available in gated preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
29. AWS Context is now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/
30. Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
31. Model versions and lifecycle — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
32. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
33. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
34. Amazon Web Services in China — Amazon Web Services (China), 2026-12-05 (accessed). https://www.amazonaws.cn/en/about-aws/china/
35. Data residency — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
36. AWS Price List API, AmazonBedrockFoundationModels — AWS, 2026-12-05. https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/region_index.json
37. Gemini 4 Argon model card — Google DeepMind, 2026-10-13. https://deepmind.google/models/model-cards/gemini-4-argon/
38. Shared Kiro Crew: one AI agent workspace for your whole team — Kiro blog (AWS), 2026-11-30. https://kiro.dev/blog/crew-for-teams/
39. AWS Marketplace agent mode now helps you assess, buy, and deploy solutions — AWS What's New, 2026-11-19. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace/aws-marketplace-agent-mode-expansion
40. IBM and AWS Launch APAC Center of Excellence to Help Enterprises Scale AI and Modernize Core Systems — Amazon press release, 2026-12-03. https://press.aboutamazon.com/aws/2026/12/ibm-and-aws-launch-apac-center-of-excellence-to-help-enterprises-scale-ai-and-modernize-core-systems
41. KDDI news release (Gemini on Google Distributed Cloud trial) — KDDI, 2026. https://newsroom.kddi.com/english/news/detail/kddi_nr-1103_4634.html
42. Claude Fable 5.2 and Mythos 5.2 — Anthropic, 2026-11-09. https://www.anthropic.com/news/claude-fable-and-mythos-5-2
43. Amazon.com Announces Third Quarter Results — Amazon IR, 2026-10-29. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
44. Amazon (AMZN) Q2 2026 Earnings Call Transcript — The Motley Fool, 2026-07-30. https://www.fool.com/earnings/call-transcripts/2026/08/07/amazon-amzn-q2-2026-earnings-call-transcript/
45. Amazon Bedrock Service Level Agreement — AWS, 2023-10-04 (fetched 2026-12-05). https://aws.amazon.com/bedrock/sla/
46. BigQuery release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
47. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
