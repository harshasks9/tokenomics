# Research appendix: sources, method, assumptions and unresolved questions

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

This appendix records how the Microsoft Ignite 2026 study was built and how far its evidence reaches. It covers the method, the coverage limits, every source, the assumptions behind the numbers, the questions still open and the conflicts found along the way. It is mostly compilation and quality control. It adds no new conclusions about Microsoft or Google.

**The evidence base in numbers.**

- **Research.** Ten research briefs produced 2,210 structured records and 133 recorded gaps, counted from the briefs' JSON files.
- **Sources.** 653 distinct URLs across the research files and the deliverables, after de-duplication. 504 of them are cited in at least one deliverable. 37 cited URLs come from the re:Invent study's files, the study's second evidence base for Google facts.
- **Citations.** 1,397 numbered source entries across twelve deliverables. Every in-text citation resolves, no list has numbering gaps, every entry has a URL and every entry is cited.
- **Assumptions.** 179 explicit assumptions: 127 in the workload cost workbook and 52 model and method assumptions stated in the deliverables.
- **Open questions.** 135 unresolved questions after de-duplication, 61 of which need Google-internal data.
- **Conflicts.** 38 evidence conflicts were found. 27 were resolved and 11 were deliberately left open with a re-check. A further 17 inconsistencies between files were found while compiling this appendix (section 8.3). They are open for the drafting owners.

**Scope of this compilation.** It reads the ten research briefs, the conventions file and deliverables 01 to 09 and 11 to 13 as they stood on 2026-12-05. Deliverables 01, 07, 08 and 09 appeared while this appendix was being compiled. Their sources are in the register, and their open questions and `[INPUT]` items are folded in. The adversarial review (deliverable 14) did not exist when this appendix was finished, so nothing here reflects it (section 1.7).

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
   - Drafting agents wrote deliverables 02 to 06 and 11 to 13 from the ten briefs. Deliverables 07, 08 and 09 build on those documents, and the executive readout (01) summarizes them.
   - They followed a shared conventions file. It fixes the figures every document uses, the label and status vocabularies, the renderer limits and the conflicts already resolved.
   - Drafting agents could not run new searches. They could fetch a known primary URL to settle a disputed fact, and had to cite it if they did. Every deliverable URL traces to a research file or to the re:Invent study's files (section 3).
3. **Adversarial review.** The mandate requires the analysis to be attacked from four seats before it is final (mandate §13). That review is deliverable 14 and is still to come (section 1.7).

**Google facts reused from the re:Invent study.** The re:Invent study verified Google's portfolio, prices, silicon, ledger, independent evidence and JAPAC position on the same day, 2026-12-05. The conventions file makes those files a second evidence base for Google and says to cite their underlying URLs, not the files. Each brief used them as follows.

| Brief | What it reused from the re:Invent study |
|---|---|
| google-portfolio | Written as a delta to the re:Invent Google inventory and ledger. Its R-entries (R1 to R18) list the reused sources |
| ledger-google | Extends the re:Invent Google ledger (34 entries) with 23 Microsoft-facing entries and cross-references 10 re:Invent entries; three numbered sources are internal file references to that study |
| pricing | Google model, agent-platform, Claude-on-Vertex and Code Assist prices, taken from the re:Invent price register and marked "via re:Invent register" |
| silicon-infra | Google TPU specifications, prices and zones; the one correction is that Ironwood did enter MLPerf Training v6.1 |
| independent | Developer surveys, VS Code and npm counts, survey shares and Google incident history |
| japac | Google facts and JAPAC regulation, marked as [sib] entries |
| inventory-ai | Google comparators for each Microsoft announcement, from the re:Invent google-portfolio files (G1 to G7) |
| inventory-infra | Google equivalents, from the re:Invent google-portfolio files or marked "not re-verified" |
| msft-strategy | Google Cloud and AWS comparators (financials and backlog) |
| ledger-msft | The verdict vocabulary and rules of the re:Invent Google ledger, and its patterns as a comparison |

Where the Ignite conventions correct the re:Invent study, the Ignite conventions win. The main case is MLPerf (R-07).

### 1.2 Evidence labels and confidence

Every material claim carries one label. Microsoft's and Google's statements about themselves are both claims, never facts.

| Label | Meaning | Typical sources |
|---|---|---|
| FACT | Verified from a primary source, or from two or more reliable independent sources | Documentation, price lists, filings, release notes, official announcements of things that exist |
| MSFT-CLAIM | Microsoft's own assertion, not independently verified. GitHub, LinkedIn and Microsoft AI statements count as Microsoft claims | Keynote performance, cost, adoption and customer-count claims |
| GOOGLE-CLAIM | Google's own assertion, not independently verified | The same, for Google |
| OTHER-CLAIM | Another vendor's, partner's or customer's unverified assertion | OpenAI, Anthropic, NVIDIA, customer press releases, single user reports |
| INDEPENDENT | A third-party observation | Benchmarks, analyst notes, journalism, surveys, developer feedback |
| ESTIMATE | Calculated by the study; the method is shown | Ratios, cost models, shares of disclosed figures |
| HYPOTHESIS | An inference not yet tested | Interpretations of strategy or intent |

**Confidence (H, M or L)** is the author's judgment of how likely a statement is to survive a check against a better source. In practice the deliverables used it this way:

- **H:** a primary source, or two reliable sources that agree.
- **M:** one reliable source, a primary source with a known gap, a secondary recap of a primary event, or a measurement that moves over time.
- **L:** secondary sources only, an inference, or sources that conflict.

**Staleness.** Sources dated before 2025-06-05, more than 18 months old, are flagged stale unless the point is historical. Section 5 lists where stale material still carries weight.

### 1.3 Status and novelty vocabulary

| Research schema | Deliverable wording | Meaning |
|---|---|---|
| GA | GA | Generally available to any customer |
| PUBLIC-PREVIEW | Public preview | Open preview, no sign-up gate |
| PRIVATE-PREVIEW | Private preview (also "Limited Preview" where the vendor uses that term) | Gated, waitlisted, allow-listed or limited to eligible customers |
| ANNOUNCED-DATED | Announced (dated) | Announced with a delivery date or quarter |
| ANNOUNCED-UNDATED | Announced (undated) | Announced with no delivery commitment |
| DEPRECATED | Deprecated | Retired, closed to new customers or replaced |
| UNKNOWN | Not verified | The research could not establish a status |
| NET-NEW | Net-new | A material capability the vendor did not offer before |
| INCREMENTAL | Incremental | An extension of an existing service |
| REBRAND-REPACKAGE | Rebrand/repackage | A renamed or bundled capability, or a restated commitment |

**Microsoft's Frontier program.** Frontier is Microsoft's early-access program for Copilot and agent features. The study treats a Frontier feature as Private preview unless Microsoft calls it GA. That rule placed Autopilot, Workspaces, Today, the IQ business plugins and Copilot Code (before its December GA) in Private preview. Where Microsoft called a Frontier feature GA but another Microsoft source disagreed, the study reports both (R-02, R-03).

Three further scales are used.

- **Ledger verdicts** (deliverable 04): DELIVERED, DELAYED, PARTIAL, LIMITED-AVAILABILITY, DELIVERED-LIMITED-ADOPTION, DEPRECATED-REPOSITIONED, MISSED-EXPLICIT, ASPIRATIONAL-NOT-COMMITMENT and UNVERIFIABLE.
- **Google position per capability** (deliverables 03 and 06): Structurally ahead; Ahead today, potentially temporary; At parity; Behind but recoverable; Materially behind; Structurally disadvantaged; Insufficient evidence.
- **Gap severity** (deliverable 06): Critical, High, Medium and Low.

### 1.4 Three kinds of availability

The study keeps three things apart.

- **Technical availability.** An API or product exists and a customer can use it.
- **Commercial availability.** A published price, regions and quotas. A price counts only if it appears on a price page, in a price-list API or in the announcement itself.
- **Production readiness.** An SLA, compliance attestations, documented limits and evidence of customers in production.

Deliverable 02 writes these as three codes per announcement:

- **Technical:** Y (any customer, now), P (public preview), G (gated, including Frontier), N (not usable yet) or ? (not verified).
- **Commercial:** Y (price and regions published), P (partial) or N (neither).
- **Production:** S (an established service's SLA and attestations apply), V (production use claimed but not confirmed), N (no evidence) or – (not applicable).

The rule matters most where a status rests on secondary sources. Foundry Local and GitHub Enterprise Local are counted GA in 02 with a technical code of "?", because Microsoft Learn still says preview (R-19). GPT-6.2 is GA on secondary evidence but commercially available, because the Azure pricing page lists it (R-01). Customer production status is as Microsoft states it; no Ignite customer outcome has third-party confirmation (research gap IA 10).

### 1.5 Symmetry rules

- A Microsoft GA capability is never compared with a Google roadmap item as if the two were equivalent. Status is shown on both sides of every comparison.
- Missing adoption data never counts as failure, for either company. It is recorded as "no public evidence found". Microsoft's decision to stop disclosing Copilot seats is treated as opacity, not failure.
- Google is held to the same tests as Microsoft. The ledger audits Google's promises by the same verdict rules, the same 2-week tolerance and the same reading of timing words. Deliverable 05 applies the path-dependency lens to Google as well.
- Leaked internal plans are not scored as public promises for either company (PD-MSFT-002 re-rating).
- Vendor documentation is FACT for a status or a list price, for both vendors. Vendor performance and adoption numbers are claims, for both vendors.

### 1.6 Public sources only

- The study uses public sources only. It contains no Google-internal or Microsoft-internal data.
- Where a conclusion needs Google-internal data, the text says `[INPUT: …]` and names the data. Accountable parties are named as functions, never as individuals.
- Paywalls and bot protection were never bypassed. Where a page was blocked, the study used the headline, an abstract, an official summary or another source, and says so (section 2.2).
- The repository is public, so the documents contain no confidential information.

### 1.7 Adversarial review

- **Status.** Not yet run. The mandate requires four reviewers, each working alone: the Microsoft CEO, a Microsoft principal engineer, an enterprise CIO and an independent investor (mandate §13). Their findings and the corrections that follow will be deliverable 14.
- **What this appendix hands to it.** Section 7 lists the open questions. Section 8.3 lists 17 inconsistencies between files, each with a file, a section and a suggested fix. They should join the review's queue. The executive readout (01) already points readers to deliverable 14 (Q-17).
- **Reviews already inside the deliverables.** Deliverable 04 re-rated four Microsoft ledger entries under rules applied to both vendors (R-14). Deliverable 03 settled 15 evidence conflicts. Deliverable 02 settled 19 conflicts between research files.
- **Limit.** A review from the same evidence base tests reasoning, symmetry and labels, not coverage.

## 2. Coverage and limits

### 2.1 The shared search quota

All ten briefs shared one web-search quota. It constrained every brief, and several record running short of it.

- Recorded search use: the Microsoft ledger about 37 searches and 17 fetches; the independent brief about 38 searches; the JAPAC brief about 30; the Google ledger about 25 searches before a shared rate limit blocked blog.google late in the run.
- After the quota ran out, agents could only fetch URLs they already knew: official blogs, the Book of News, price pages and APIs, documentation, release notes and links from known pages. Most evidence gathered late in each brief came from these direct fetches.
- The effects are uneven.
  - Official Microsoft and Google pages are well covered, because their URLs are predictable.
  - Open-ended discovery suffered most: news, forums, analyst commentary, regional announcements and minor product updates.
  - The absence of an item therefore means "no public evidence found", not proof that it does not exist.
- The drafting agents ran no searches at all (section 1.1).

### 2.2 Sources blocked, paywalled or truncated

None of these was bypassed.

| Source | What happened | What the study used instead | Effect |
|---|---|---|---|
| Gartner, 2026 Microsoft 365 Copilot survey and "Assessing Impact and Value in 2026" | HTTP 403 and paywalled | The 2025 survey, quoted through press; Gartner's Agent 365 First Take as an abstract only [29] | No current Gartner adoption figure. The 2026 Magic Quadrant placements are not public |
| Reuters, "Code Red" report | Paywalled original | The BNN Bloomberg syndication of the same Reuters story [22][23] | The one-hour internal target is cited as INDEPENDENT; the memos themselves were not seen |
| Bloomberg originals: neocloud pullback (2026-11-05), Cursor revenue, Microsoft–OpenAI custom chips | Paywalled | Headlines and summaries (AI News Weekly, MLQ.ai) and other outlets | Neocloud contract changes and chip-IP use stay at M or L |
| Microsoft Fabric hero blog for Ignite (community.fabric.microsoft.com) | HTTP 403 | Book of News, an Azure blog and the James Serra roundup [7] | No updated Fabric customer count |
| SecurityWeek and Petri | HTTP 403 | The Microsoft Perception launch post | Perception pricing and its relation to Security Copilot units not established |
| HPCwire | HTTP 403 | NVIDIA's blog | Vera Rubin on Azure has no SKU, region or price in the record |
| Redmond Magazine | HTTP 403 | Secondary reports | Capacity and capex wording from secondary sources in the infrastructure brief |
| Windows Report (Claude Mythos 5.2 in Foundry) | HTTP 403 | Search snippet | Mythos gating in Foundry not confirmed |
| MSDynamicsWorld | HTTP 403 | CX Today and the Copilot blog | No Copilot Studio or Power Platform Ignite items captured |
| Microsoft FY27 "Segments and Investor Metrics" deck (8-K, 2026-09-02) | HTTP 403 | Secondary commentary | Recast Azure and Microsoft 365 segment figures at L |
| Microsoft FY27 Q1 10-Q | Not opened | Consistent press reports of the filing | $10.0B of OpenAI revenue and the $7.2B receivable at M |
| Directions on Microsoft, Stratechery, The Information, The Ken | Paywalled or not accessed | One Directions comment on E7, quoted by UC Today | Expert commercial analysis thin |
| Reddit (r/sysadmin, r/microsoft365) | Blocked to automated fetch | Hacker News | Community sentiment skews to developers |
| blog.google | Shared rate limit late in the Google ledger run | Secondary reports | Computer Use GA date (2026-10-30) rests on secondary sources |
| Workspace Enterprise, Gemini Enterprise and Cosmos DB price pages | Rendered client-side or contact-sales | Localized pages via search excerpts; embedded price data where present | Workspace Enterprise and Gemini Enterprise Plus prices missing; Gemini Enterprise Standard is "starting at" $30 |
| CX Agent Studio pricing page | JavaScript-rendered | Search excerpt | $0.45 per session is an ASSUMPTION in 12 |
| GitHub Universe 2026 post on github.blog | Not fetched | The Next Web and Unite.AI | Universe items rest on secondary coverage |

### 2.3 Secondary recaps and transcripts

Some primary material was only available second-hand.

- **No English keynote transcript or video.**
  - Stage numbers come from a Microsoft Korea community recap on microsoft.github.io [1]. They carry MSFT-CLAIM at confidence M. They include 500+ datacenters, 80 regions, 1.6M security customers, "50M+ agents" in Agent 365, Maia 300 at "40% more compute per power" and HorizonDB "8x faster".
  - The recap places the event at "Chase Field", which is wrong. Its other details are used with care.
- **GPT-6.2 on Foundry.** Its GA rests on the keynote (through the recap) and on InfoQ, which reports GA in 28 regions [2]. No Microsoft blog, region list or provisioned-throughput row was found. The Azure pricing page lists GPT-6.2 Astra and Sol, so commercial availability is a FACT [3]. The status is written "GA per the keynote and InfoQ; priced on the Azure pricing page" (FACT, M).
- **Earnings calls.**
  - Microsoft's call transcripts on microsoft.com/investor were read through an extraction tool. Figures carry H; exact wording is a short excerpt at M to H.
  - The infrastructure brief did not fetch the FY27 Q1 transcript and used secondary reports for capacity wording.
  - The January 2025 capacity statement is a paraphrase; that transcript was not re-fetched.
  - Alphabet's Q3 2026 transcript was parsed locally from its PDF. It contained no Workspace seat or customer figure.
- **Statuses from recaps.** Contact Center Intelligence rests on CX Today alone [18]. Foundry Local and GitHub Enterprise Local GA rest on InfoQ citing an MVP newsletter, while Microsoft Learn still says preview for GitHub Enterprise Local [8].
- **Azure Updates.** Several infrastructure items come from an Azure Updates and Message Center mirror (mc.merill.net). It reproduces Microsoft's own notices and is classed as Microsoft primary.

### 2.4 Event coverage

| Session or source | Date | Captured | Gap |
|---|---|---|---|
| Opening keynote (Satya Nadella, with Judson Althoff) | 11-17 | Microsoft Korea community recap [1]; press; the Book of News [4] | No English transcript or video. Stage numbers at M. Nadella's apology for the 12–13 November outage is FACT, H |
| Book of News and product blogs | 11-17 onward | Book of News; Copilot, Foundry, Microsoft IQ, security, Cobalt and database blogs [4][5][6] | The Book of News has no networking, storage or sovereign sections. Those items were assembled from blogs, Azure Updates and roundups |
| Infrastructure keynotes | In window | No standalone content retrieved | Infrastructure items come from the Book of News and blogs |
| Contact-center and partner announcements | 11-18 onward | CX Today [18] | No Microsoft primary post. Avaya, Cisco and Five9 signings are secondary |
| GitHub Universe (before the window) | 10-28 | The Next Web and Unite.AI | The github.blog post was not fetched |
| Microsoft FY27 Q1 earnings call | 10-29 | Transcript through an extraction tool; UC Today and other press [24] | Segment deck 403; 10-Q not opened |

### 2.5 What this means for each deliverable

| Deliverable | Main exposure to these limits | Effect on confidence |
|---|---|---|
| 01 Executive readout | Inherits every limit below. Cites 36 sources, all from the register | As strong as the weakest deliverable behind each sentence. Its claims trace to 02 to 13 |
| 02 Announcement inventory | Stage numbers from a community recap. GPT-6.2 GA, Contact Center Intelligence and Foundry Local GA rest on secondary sources. Copilot Studio, Power Platform and several infrastructure areas not captured. Price pages not checked for HorizonDB and Blob Turbo | The inventory count is a floor. GA statuses taken from the Book of News are H. Stage numbers are M. Statuses resting on recaps are M or L |
| 03 Capability matrix | List prices only. One harness for Artificial Analysis's per-provider measurements. Google seat prices partly missing. 27 of 95 rows rated Insufficient evidence | Position ratings are M on average. Commercial rows are L where prices are missing |
| 04 Promise-to-delivery ledger | Built on historical sources by design (77 of the 88 cited stale sources). 2021–2024 promise URLs not re-fetched. Samples of 47 and 23 entries chosen differently | Verdicts are H where well documented and L for UNVERIFIABLE entries. Cross-vendor comparisons are M |
| 05 Path dependency | No revenue by channel. Adoption and spend rest on single surveys. The $100 model's inputs are hypotheses | Verdicts are M. The outcome (i) and (ii) economics are L |
| 06 Gap register | List prices only; no Google win/loss data. Nine of 25 gaps rest on thin evidence by 06's own list | Severities are M. Gaps on the thin-evidence list are L |
| 07 Rebuttal playbook | Built on 02 to 06 and 11 to 13. 49 distinct `[INPUT]` proof items. Several rebuttals expire on dated re-checks | Use only rebuttals whose proof exists. Each re-check date is a hard expiry |
| 08 Asymmetric bets | Built on 03, 05, 06 and 12. Sizing rests on 20 distinct `[INPUT]` items. Its references to 09's action IDs all resolve | Prioritization is M at best. Sizing waits on `[INPUT]` items |
| 09 Action plan | Built on 03 to 08, 12 and 13 and on the re:Invent plan. Baselines and targets wait on `[INPUT]` items. It names the evidence-quality risk itself: one survey, an investor-fielded survey, one benchmark harness and list prices | Each P0 carries a 30-day verification gate. Treat targets as provisional until internal data replace public baselines |
| 11 Microsoft strategy | Segment deck 403. 10-Q read through press. Transcripts through an extraction tool. Four estimates (A to D) built on assumptions | M overall. OpenAI's share of RPO and the credits scenarios are L |
| 12 Workload architectures | 127 workbook assumptions. Google's voice price is an AA measurement. CX Agent Studio from a search excerpt. Foundry hosted-agent metering and memory unpriced. AA's provider gap unexplained | W1A, W3B and W7B are H on prices. W1B and W4 are L. Volumes are illustrative |
| 13 Customers and JAPAC | No country market-share data. Local prices missing. APAC Data Zone launch date unknown. 11 cited sources are stale | M overall. Country rows are L where marked |

## 3. Research inventory

Record counts and gap counts are computed from each brief's JSON file. Distinct URLs are counted across the brief's narrative and JSON after normalizing URLs (scheme, `www.`, trailing slash and fragment removed). Numbered sources are the entries in the narrative's source list.

| Brief | Scope | Records in JSON | Distinct URLs | Numbered sources | Gaps | Main limitations |
|---|---|---|---|---|---|---|
| inventory-ai | Ignite models, Foundry, Copilot, coding, Windows, business apps, contact center, agent governance | 70 announcements, 34 facts, 10 prices (114) | 46 | 37 (one number reserved), plus G1 to G7 for Google comparators | 15 | No English transcript; GPT-6.2 without a Microsoft post; Windows Report and MSDynamicsWorld 403; Universe post not fetched; Contact Center Intelligence from CX Today only |
| inventory-infra | Silicon, compute, Kubernetes, databases, Fabric, storage, networking, security, sovereign, regions | 68 announcements, 36 facts (104) | 56 | 56 | 20 | Book of News lacks networking, storage and sovereign sections; Fabric hero blog, HPCwire, SecurityWeek, Petri and Redmond Magazine 403; price pages for HorizonDB and Blob Turbo not checked |
| msft-strategy | Financials, OpenAI and Anthropic relationships, MAI, pricing model, strategic bets | 119 facts, 15 prices, 14 ledger-style entries (148) | 68 | 54 (one number reserved) | 10 | Segment deck 403; 10-Q not opened; transcripts through an extraction tool; revenue-share cap from an unnamed source |
| silicon-infra | Maia, Cobalt, GPU fleet, capacity, MLPerf, accelerator prices | 11 capabilities, 3 ledger entries, 49 prices, 38 facts (101) | 72 | 53 (three numbers reserved) | 14 | No independent Maia measurement; Bloomberg neocloud article paywalled; Google's Ironwood blog read through a summary; no Azure rows for GPT-6.x on Artificial Analysis |
| pricing | Prices, quotas and SLAs on both clouds | 1,293 prices, 49 quotas, 19 facts (1,361) | 32 | 32 | 11 | Azure prices read from embedded page data and the Retail Prices API; Workspace Enterprise, Gemini Enterprise Plus and GSU prices not captured; no GPT-6.2 provisioned-throughput row |
| google-portfolio | What Google ships against Microsoft's application, identity and developer estate; a delta to the re:Invent inventory | 49 capabilities, 27 facts (76) | 63 | 38, plus R1 to R18 for re:Invent reuse (R15 and R17 unused) | 13 | Gemini agent stage not found; Workspace pages rendered client-side; Microsoft 365 migration GA from a search excerpt |
| ledger-msft | Microsoft promise-to-delivery, 2021–2026 | 47 ledger entries, 10 facts (57) | 130 | 130 | 12 | About 37 searches and 17 fetches; 2021–2024 promise URLs not re-fetched; January 2025 capacity statement paraphrased |
| ledger-google | Google promise-to-delivery on Microsoft-facing themes | 23 ledger entries, 10 cross-references, 6 facts (39) | 78 | 81 (three are internal file references) | 10 | Rate limit on blog.google; Computer Use GA date secondary; AI Ultra Access prices not published |
| independent | Evaluations, surveys, benchmarks, outages, regulation, developer signals | 61 facts | 93 | 79 | 15 | Gartner 403; Reddit blocked; Directions, Stratechery, The Information and The Ken unavailable; no independent MAI benchmark; about 38 searches |
| japac | Japan, India, Korea, ASEAN, ANZ and Greater China | 6 announcements, 18 capabilities, 8 ledger entries, 32 prices, 64 facts, 13 market summaries, 8 response hypotheses (149) | 79 | 48, plus [sib] entries for re:Invent reuse | 13 | About 30 searches; several items from search snippets; no country share data; APAC Data Zone launch date not found |
| **Total** | | **2,210 records** | **616 distinct across briefs** | **608, plus 46 lettered or bulleted entries** | **133** | |

**Citation integrity.** The twelve deliverables hold 1,397 numbered source entries: 01 36, 02 113, 03 162, 04 267, 05 147, 06 96, 07 112, 08 79, 09 74, 11 108, 12 62 and 13 141. A script checked every list. Every in-text citation resolves to a listed source, no list has numbering gaps or duplicate numbers, every entry has a URL, no list repeats a URL and every listed source is cited in the text.

**URL trace.** Every URL in the deliverables traces to a research file, except 37 that trace to the re:Invent study's research or deliverables, as the conventions allow. No deliverable URL is of unknown origin. No drafting agent added a URL from a new fetch.

## 4. Consolidated source register

**Method.**

- Every URL in the ten research narratives, the ten JSON files and the twelve deliverables was extracted and normalized. Normalizing lowercases the URL, drops the scheme, `www.` and any fragment, and trims trailing punctuation and slashes. Language parameters (`?hl=`) were dropped, and every query to the Azure Retail Prices API was folded into the API's base URL.
- Duplicates were merged. Titles, publishers and dates come from the deliverables' source lists first (the most common version where they differ), then the JSON records, then the research narratives. About 60 entries with garbled or missing fields were corrected by hand from the research text.
- "(title not recorded)" or "(date not recorded)" means no file recorded that field. No title or date was invented. "(accessed)" means the page was undated and the date is the retrieval date.
- Parentheses inside two URLs are written as `%28` and `%29` so the links render.
- Groups are by publisher type. Microsoft primary includes GitHub, Microsoft AI, the Azure Updates and Message Center mirror, Microsoft community pages and Microsoft's preliminary outage report as hosted by Next INpact; no LinkedIn URL appears in the files. Microsoft's and Alphabet's investor pages, filings and call transcripts sit under filings, not under the vendors. Vendor-hosted reprints of analyst reports stay with the vendor.

| Group | Distinct URLs | Cited in a deliverable | What it covers |
|---|---|---|---|
| Microsoft primary | 180 | 152 | Microsoft, GitHub and Microsoft AI pages: the Book of News, blogs, Learn, price pages, the Retail Prices API, the Azure Updates and Message Center mirror, community recaps and Microsoft's outage report |
| Google primary | 137 | 113 | Google Cloud, Workspace, Google DeepMind and blog.google pages: blogs, documentation, release notes and price pages |
| Other primary: AI labs, NVIDIA, partners and industry bodies | 25 | 18 | OpenAI, Anthropic, NVIDIA, AWS, Salesforce, KDDI, NTT DATA, S3NS, CISPE, the Linux Foundation and others, on their own pages |
| SEC and financial filings | 38 | 22 | SEC filings, investor pages, earnings releases and call transcripts |
| Government evaluations and regulators | 22 | 20 | GOV.UK, the Australian Treasury and DTA, the ACCC, the European Commission and JAPAC government pages |
| Independent benchmarks, surveys and usage data | 26 | 18 | MLCommons, Artificial Analysis, Arena, InferenceX, Stack Overflow, the VS Code Marketplace, npm and StatCounter |
| Analysts and press | 206 | 152 | News, trade press, analyst firms, survey firms, investors' reports and newsletters |
| Developer community and reference | 19 | 9 | Hacker News, developer forums and blogs, independent tests and Wikipedia |
| **Total** | **653** | **504** | |

20 URLs have no recorded title and 9 have no recorded date. 113 are undated pages dated by retrieval, mostly documentation and price lists. 149 URLs appear only in research files and are not cited in any deliverable. The list is long by design.

### Microsoft primary (180)

- Microsoft Azure delivers the first large scale cluster with NVIDIA GB300 NVL72 for OpenAI workloads — Azure Blog, 2025-10-09. https://azure.microsoft.com/en-us/blog/microsoft-azure-delivers-the-first-large-scale-cluster-with-nvidia-gb300-nvl72-for-openai-workloads/
- Microsoft's commitment to supporting cloud infrastructure demand in Asia — Azure Blog, 2025-05. https://azure.microsoft.com/en-us/blog/microsofts-commitment-to-supporting-cloud-infrastructure-demand-in-asia/
- Microsoft's commitment to supporting cloud infrastructure demand in the United States — Azure Blog, 2026. https://azure.microsoft.com/en-us/blog/microsofts-commitment-to-supporting-cloud-infrastructure-demand-in-the-united-states/
- Microsoft's strategic AI datacenter planning enables seamless, large-scale NVIDIA Rubin deployments (Azure Blog) — Azure Blog, 2026-01. https://azure.microsoft.com/en-us/blog/microsofts-strategic-ai-datacenter-planning-enables-seamless-large-scale-nvidia-rubin-deployments/
- Visit Azure and AMD at Microsoft Ignite and SC26 — Azure Infrastructure Blog, 2026-11 (day not recorded). https://techcommunity.microsoft.com/blog/azureinfrastructureblog/visit-azure-and-amd-at-microsoft-ignite-and-sc26/4570345
- AZ579031, Public Preview: Azure Blob Storage turbo tier — Azure Updates (mirror), 2026-11-17. https://mc.merill.net/message/AZ579031
- AZ580055, Generally Available: Microsoft Agent 365 integration with Azure API Management and Azure AI Gateway — Azure Updates (mirror), 2026-11-17. https://mc.merill.net/message/AZ580055
- AZ580080, Generally Available: Azure AI Gateway — Azure Updates (mirror), 2026-11-17. https://mc.merill.net/message/AZ580080
- GitHub Copilot plans — GitHub, 2026-12-05. https://github.com/features/copilot/plans
- GitHub Copilot Workspace: welcome to the Copilot-native developer environment — GitHub, 2024-04-29. https://github.blog/news-insights/product-news/github-copilot-workspace/
- Octoverse: A new developer joins GitHub every second — GitHub Blog, 2025-10-28. https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/
- Project HydraFusion: Frontier quality via multi-model orchestration — GitHub Blog, 2026-09-04. https://github.blog/2026/09/04/project-hydrafusion-frontier-quality-via-multi-model-orchestration/
- GitHub Copilot SDK is becoming Microsoft Copilot SDK — GitHub Changelog, 2026-10-28. https://github.blog/changelog/2026-10-28-github-copilot-sdk-is-becoming-microsoft-copilot-sdk
- Usage-based billing for organizations and enterprises — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises
- Copilot Workspace project page (GitHub Next): technical preview sunset 2025-05-30 — GitHub Next, 2026-12-05 (accessed). https://githubnext.com/projects/copilot-workspace
- Announcing Microsoft Copilot, your everyday AI companion — Microsoft, 2023-09-21. https://blogs.microsoft.com/blog/2023/09/21/announcing-microsoft-copilot-your-everyday-ai-companion/
- Announcing Microsoft Secure Future Initiative to advance security engineering — Microsoft, 2023-11-02. https://blogs.microsoft.com/on-the-issues/2023/11/02/secure-future-initiative-sfi-cybersecurity-cyberattacks/
- Answering Europe's call: storing and processing EU data in the EU — Microsoft, 2021-05-06. https://blogs.microsoft.com/eupolicy/2021/05/06/eu-data-boundary/
- Azure AI Search pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/search/
- Azure Cosmos DB pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/cosmos-db/
- Azure OpenAI Service pricing — Microsoft, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
- Azure Retail Prices API — Microsoft, 2026-12-05 (accessed). https://prices.azure.com/api/retail/prices
- Bringing the full power of Copilot to more people and businesses — Microsoft, 2024-01-15. https://blogs.microsoft.com/blog/2024/01/15/bringing-the-full-power-of-copilot-to-more-people-and-businesses/
- Building a hill-climbing machine: launching seven new MAI models — Microsoft, 2026-06-02. https://news.microsoft.com/source/asia/features/building-a-hillclimbing-machine-launching-seven-new-mai-models/
- Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work — Microsoft, 2026-11-17. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
- Copilot for all: Introducing Microsoft 365 Copilot Chat — Microsoft, 2025-01-15. https://blogs.microsoft.com/blog/2025/01/15/copilot-for-all-introducing-microsoft-365-copilot-chat/
- Copilot is now included in Microsoft 365 Personal and Family — Microsoft, 2025-01-16. https://www.microsoft.com/en-us/microsoft-365/blog/2025/01/16/copilot-is-now-included-in-microsoft-365-personal-and-family/
- Disrupting active exploitation of on-premises SharePoint vulnerabilities — Microsoft, 2025-07-22. https://www.microsoft.com/en-us/security/blog/2025/07/22/disrupting-active-exploitation-of-on-premises-sharepoint-vulnerabilities/
- Empowering multi-agent apps with the open Agent2Agent (A2A) protocol — Microsoft, 2025-05-07. https://www.microsoft.com/en-us/microsoft-cloud/blog/2025/05/07/empowering-multi-agent-apps-with-the-open-agent2agent-a2a-protocol/
- Foundry Agent Service pricing — Microsoft, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/
- Foundry Models pricing: Microsoft models — Microsoft, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/microsoft/
- From Wisconsin to Atlanta: Microsoft connects datacenters to build its first AI superfactory — Microsoft, 2025-11-12. https://news.microsoft.com/source/features/ai/from-wisconsin-to-atlanta-microsoft-connects-datacenters-to-build-its-first-ai-superfactory/
- Furthering our AI ambitions: announcing Bing Chat Enterprise and Microsoft 365 Copilot pricing — Microsoft, 2023-07-18. https://blogs.microsoft.com/blog/2023/07/18/furthering-our-ai-ambitions-announcing-bing-chat-enterprise-and-microsoft-365-copilot-pricing/
- Introducing Copilot+ PCs — Microsoft, 2024-05-20. https://blogs.microsoft.com/blog/2024/05/20/introducing-copilot-pcs/
- Looking back on FY24: from Copilots empowering human achievement to leading AI Transformation — Microsoft, 2024-07-29. https://blogs.microsoft.com/blog/2024/07/29/looking-back-on-fy24-from-copilots-empowering-human-achievement-to-leading-ai-transformation/
- Maia 200: The AI accelerator built for inference — Microsoft, 2026-01-26. https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/
- Meet Microsoft 365 Premium: your AI and productivity powerhouse — Microsoft, 2025-10-01. https://www.microsoft.com/en-us/microsoft-365/blog/2025/10/01/meet-microsoft-365-premium-your-ai-and-productivity-powerhouse/
- Microsoft 365 additional services plans and pricing (Japan) — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/ja-jp/microsoft-365/business/additional-services-plans-and-pricing
- Microsoft 365 Copilot pricing — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
- Microsoft 365 Enterprise plans and pricing — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-plans-and-pricing
- Microsoft and OpenAI extend partnership — Microsoft, 2023-01-23. https://blogs.microsoft.com/blog/2023/01/23/microsoftandopenaiextendpartnership/
- Microsoft announces new Azure OpenAI Service — Microsoft, 2021-11-02. https://blogs.microsoft.com/ai/new-azure-openai-service/
- Microsoft announces new Copilot Copyright Commitment for customers — Microsoft, 2023-09-07. https://blogs.microsoft.com/on-the-issues/2023/09/07/copilot-copyright-commitment-ai-legal-concerns/
- Microsoft announces new European digital commitments — Microsoft, 2025-04-30. https://blogs.microsoft.com/on-the-issues/2025/04/30/european-digital-commitments/
- Microsoft Build 2025 Book of News — Microsoft, 2025-05-19. https://news.microsoft.com/build-2025-book-of-news/
- Microsoft completes landmark EU Data Boundary, offering enhanced data residency and transparency — Microsoft, 2025-02-26. https://blogs.microsoft.com/on-the-issues/2025/02/26/microsoft-completes-landmark-eu-data-boundary/
- Microsoft Copilot Credits Guide, December 2026 — Microsoft, 2026-12-01. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
- Microsoft Copilot pricing: enterprise — Microsoft, 2026-12-05. https://www.microsoft.com/en-us/copilot/pricing/enterprise
- Microsoft Copilot Studio pricing — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/copilot/pricing/copilot-studio
- Microsoft empowers more than 330,000 Volkswagen Group employees with Copilot — Microsoft, 2026-10-21. https://news.microsoft.com/source/2026/10/21/microsoft-empowers-more-than-330000-volkswagen-group-employees-with-copilot/
- Microsoft expands Azure AI and HPC infrastructure with AMD — Microsoft, 2026-07-20. https://blogs.microsoft.com/blog/2026/07/20/microsoft-expands-azure-ai-and-hpc-infrastructure-with-amd/
- Microsoft Fabric pricing — Microsoft, 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/
- Microsoft Foundry model catalog, gpt-6.2-sol — Microsoft, 2026-12-05 (accessed). https://ai.azure.com/catalog/models/gpt-6.2-sol
- Microsoft Ignite 2023 Book of News — Microsoft, 2023-11-15. https://news.microsoft.com/ignite-2023-book-of-news/
- Microsoft Ignite 2023: AI transformation and the technology driving change — Microsoft, 2023-11-15. https://blogs.microsoft.com/blog/2023/11/15/microsoft-ignite-2023-ai-transformation-and-the-technology-driving-change/
- Microsoft Ignite 2024 Book of News — Microsoft, 2024-11-19. https://news.microsoft.com/ignite-2024-book-of-news/
- Microsoft Ignite 2025 Book of News — Microsoft, 2025-11-18. https://news.microsoft.com/ignite-2025-book-of-news/
- Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
- Microsoft Ignite March 2021 Book of News — Microsoft, 2021-03-02. https://news.microsoft.com/ignite-march-2021-book-of-news/
- Microsoft Mesh: a new mixed-reality platform — Microsoft, 2021-03-02. https://news.microsoft.com/source/features/innovation/microsoft-mesh/
- Microsoft's work to strengthen cybersecurity protection — Microsoft, 2024-06-13. https://blogs.microsoft.com/on-the-issues/2024/06/13/microsofts-work-to-strengthen-cybersecurity-protection/
- Microsoft-Decision-1.1 is now generally available for fast, low-cost decision making — Microsoft, 2026-11-17. https://commandline.microsoft.com/microsoft-decision-model-ga/
- New autonomous agents scale your team like never before — Microsoft, 2024-10-21. https://blogs.microsoft.com/blog/2024/10/21/new-autonomous-agents-scale-your-team-like-never-before/
- New licensing benefits make bringing workloads and licenses to partners' clouds easier — Microsoft, 2022-08-29. https://blogs.microsoft.com/blog/2022/08/29/new-licensing-benefits-make-bringing-workloads-and-licenses-to-partners-clouds-easier/
- One year on: Progress on our European digital commitments — Microsoft, 2026-04-29. https://blogs.microsoft.com/on-the-issues/2026/04/29/one-year-on-progress-on-our-european-digital-commitments/
- Packaging and pricing updates for Microsoft 365 commercial suites — Microsoft, 2026-02-16. https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates
- Packaging and Pricing Updates for Microsoft 365 Commercial Suites: Public FAQs — Microsoft, 2026-03-24. https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates-faq
- Prepare your data for AI innovation with Microsoft Fabric, now generally available — Microsoft, 2023-11-15. https://www.microsoft.com/en-us/microsoft-fabric/blog/2023/11/15/prepare-your-data-for-ai-innovation-with-microsoft-fabric-now-generally-available/
- Prioritizing security above all else — Microsoft, 2024-05-03. https://blogs.microsoft.com/blog/2024/05/03/prioritizing-security-above-all-else/
- Security Copilot inclusion in Microsoft 365 E5 — Microsoft, 2026-12-05 (accessed). https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion
- Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA%28WW%29%28English%29%28December_2026%29%28CR%29.docx
- The golden opportunity for American AI — Microsoft, 2025-01-03. https://blogs.microsoft.com/on-the-issues/2025/01/03/the-golden-opportunity-for-american-ai/
- The next chapter of the Microsoft–OpenAI partnership — Microsoft, 2025-10-28. https://blogs.microsoft.com/blog/2025/10/28/the-next-chapter-of-the-microsoft-openai-partnership/
- Tiny but mighty: The Phi-3 small language models with big potential — Microsoft, 2024-04-23. https://news.microsoft.com/source/features/ai/the-phi-3-small-language-models-with-big-potential/
- What's new in Copilot Studio: March 2025 — Microsoft, 2025-03. https://www.microsoft.com/en-us/microsoft-copilot/blog/copilot-studio/whats-new-in-copilot-studio-march-2025/
- With a systems approach to chips, Microsoft aims to tailor everything 'from silicon to service' to meet AI demand — Microsoft, 2023-11-15. https://news.microsoft.com/source/features/ai/in-house-chips-silicon-to-service-to-meet-ai-demand/
- Microsoft 365 preliminary post-incident report (PDF, hosted by Next INpact) — Microsoft (PIR, hosted by Next INpact), 2026-11. https://next.ink/wp-content/uploads/2026/11/PostIncidentReport.pdf
- Expanding model choice in Microsoft 365 Copilot — Microsoft 365 Blog, 2025-09-24. https://www.microsoft.com/en-us/microsoft-365/blog/2025/09/24/expanding-model-choice-in-microsoft-365-copilot/
- Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot — Microsoft 365 Blog, 2025-11-04 (updated 2026-04-03). https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
- MC1478465 – Security Copilot is now included as part of your Microsoft 365 E5/E7 plan — Microsoft 365 Message Center mirror, 2026. https://mc.merill.net/message/MC1478465
- RM571886 – Microsoft Copilot (Microsoft 365): Local inferencing — Microsoft 365 Roadmap mirror, 2026-09-23. https://mc.merill.net/message/RM571886
- Building a hillclimbing machine: launching seven new MAI models — Microsoft AI, 2026-06-02. https://microsoft.ai/news/building-a-hillclimbing-machine-launching-seven-new-mai-models/
- Frontier Pre-training at Microsoft AI — Microsoft AI, 2026-10-15. https://microsoft.ai/news/frontier-pre-training-at-microsoft-ai/
- MAI-Image-2.6 launches at No. 2 on Arena ahead of Google, Meta and xAI — Microsoft AI, 2026-08. https://microsoft.ai/news/mai-image-2-6-launches-at-no-2-on-arena-ahead-of-google-meta-and-xai
- Seven new world-class models at scalable price-performance — Microsoft AI, 2026-11-17. https://microsoft.ai/news/microsoft-ignite-2026/
- Two new in-house models: MAI-Voice-1 and MAI-1-preview — Microsoft AI, 2025-08-28. https://microsoft.ai/news/two-new-in-house-models/
- Microsoft announces A$5 billion investment in computing capacity and capability — Microsoft Australia, 2023-10-24. https://news.microsoft.com/en-au/features/microsoft-announces-a5-billion-investment-in-computing-capacity-and-capability-to-help-australia-seize-the-ai-era/
- Copilot Studio pricing — Microsoft Azure, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/copilot-studio/
- Linux Virtual Machines pricing — Microsoft Azure, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/virtual-machines/linux/
- Azure Cobalt 100-based virtual machines are now generally available — Microsoft Azure Blog, 2024-10-03. https://azure.microsoft.com/en-us/blog/azure-cobalt-100-based-virtual-machines-are-now-generally-available/
- Azure Cobalt 200 VMs now available: proven on real workloads and built for the agentic era — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/
- Enterprise AI transformation relies on the end-to-end platform Azure was built for — Microsoft Azure blog, 2026-09-03. https://azure.microsoft.com/en-us/blog/enterprise-ai-transformation-relies-on-the-end-to-end-platform-azure-was-built-for-this-moment/
- General availability of Azure OpenAI Service expands access to large, advanced AI models with added enterprise benefits — Microsoft Azure Blog, 2023-01-16. https://azure.microsoft.com/en-us/blog/general-availability-of-azure-openai-service-expands-access-to-large-advanced-ai-models-with-added-enterprise-benefits/
- GPT-5 in Azure AI Foundry: the future of AI apps and agents starts here — Microsoft Azure Blog, 2025-08-07. https://azure.microsoft.com/en-us/blog/gpt-5-in-azure-ai-foundry-the-future-of-ai-apps-and-agents-starts-here/
- Introducing Azure Catalyst agentic modernization and new AI infrastructure innovations — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-azure-catalyst-agentic-modernization-and-new-ai-infrastructure-innovations/
- Introducing GPT-4o: OpenAI's new flagship multimodal model now in preview on Azure — Microsoft Azure Blog, 2024-05-13. https://azure.microsoft.com/en-us/blog/introducing-gpt-4o-openais-new-flagship-multimodal-model-now-in-preview-on-azure/
- Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent
- Microsoft Ignite 2026: What's new in Azure, the platform purpose-built for AI — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/
- Microsoft named a Leader in Gartner Magic Quadrant for AI Application Development Platforms — Microsoft Azure blog, 2025-11. https://azure.microsoft.com/en-us/blog/microsoft-named-a-leader-in-gartner-magic-quadrant-for-ai-application-development-platforms/
- The next wave of Azure innovation: Azure AI Foundry, intelligent data, and more — Microsoft Azure Blog, 2024-11-19. https://azure.microsoft.com/en-us/blog/the-next-wave-of-azure-innovation-azure-ai-foundry-intelligent-data-and-more/
- Ignite 2026 keynote recap (Korean) — Microsoft Azure Korea community blog, 2026-11-18. https://microsoft.github.io/azurekorea/ignite-2026-keynote-recap/
- Lessons from the 9 October and 29 October Azure Front Door incidents — Microsoft Azure Networking Blog, 2025-12-19. https://techcommunity.microsoft.com/blog/azurenetworkingblog/-/4479416
- Anthropic joins the multi-model lineup in Microsoft Copilot Studio — Microsoft Copilot Blog, 2025-09-24. https://www.microsoft.com/en-us/copilot/blog/copilot-studio/anthropic-joins-the-multi-model-lineup-in-microsoft-copilot-studio/
- More Models, One Copilot — Microsoft Copilot Blog, 2026-09-22. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/more-models-one-copilot/4559035
- Powering Frontier Transformation with Copilot and agents — Microsoft Copilot Blog, 2026-03-09. https://www.microsoft.com/en-us/copilot/blog/2026/03/09/powering-frontier-transformation-with-copilot-and-agents/
- Foundry Agent Service is generally available — Microsoft DevBlogs, 2026-03-16. https://devblogs.microsoft.com/foundry/foundry-agent-service-ga/
- Microsoft Foundry dev blog, November 2026 archive — Microsoft DevBlogs, 2026-12-05 (accessed). https://devblogs.microsoft.com/foundry/2026/11/
- Public preview: Mirroring Azure Cosmos DB in Microsoft Fabric — Microsoft DevBlogs, 2024-03-26. https://devblogs.microsoft.com/cosmosdb/public-preview-mirroring-azure-cosmos-db-in-microsoft-fabric/
- What's new in Microsoft Foundry at Ignite 2026 — Microsoft DevBlogs, 2026-11-24. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
- Announcing Mirroring Azure SQL Database in Fabric now generally available — Microsoft Fabric Blog, 2024-11-19. https://blog.fabric.microsoft.com/en-us/blog/announcing-mirroring-azure-sql-database-in-fabric-now-generally-available-ga
- Mirroring SQL Server, Postgres DB, Cosmos DB and updates to Snowflake mirroring now GA — Microsoft Fabric Blog, 2026-12-05 (accessed). https://blog.fabric.microsoft.com/en/blog/mirroring-sql-server-postgres-db-cosmos-db-and-updates-to-snowflake-mirroring-now-ga
- Foundry model catalog: Claude Fable 5.2 — Microsoft Foundry, 2026-12-05 (accessed). https://ai.azure.com/catalog/models/claude-fable-5-2
- Now in Foundry: NVIDIA Nemotron 3 Super, IBM Granite 4.0 and Sarvam-105B — Microsoft Foundry Blog, 2026-03-30. https://techcommunity.microsoft.com/t5/microsoft-foundry-blog/now-in-foundry-nvidia-nemotron-3-super-120b-a12b-ibm-granite-4-0/ba-p/4506917
- Ignite 2026 Book of News guide — Microsoft Korea, 2026-11-17. https://microsoft.github.io/mwkorea/ignite/ignite2026-book-of-news/
- Azure OpenAI in Foundry Models quotas and limits — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits
- Billing rates and management, Microsoft Copilot Studio — Microsoft Learn, 2026-12-05. https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management
- Compare hosting options for Claude models in Microsoft Foundry — Microsoft Learn, 2026-11-24. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison
- Copilot blueprint overview — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/compliance/anz/blueprint-copilot-overview
- Foundry Models sold by Azure — Microsoft Learn, 2026-11-24. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure
- Get started with Phi Silica in the Windows App SDK — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/en-us/windows/ai/apis/phi-silica
- GitHub Enterprise Local overview — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/azure/azure-sovereign-clouds/private/github-local/github-local-overview
- List of Azure Regions — Microsoft Learn, 2026-11-22. https://learn.microsoft.com/en-us/azure/reliability/regions-list
- Region availability for Foundry Models sold by Azure — Microsoft Learn, 2026-10-19. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability
- Retirement of Azure Percept DK and Azure Percept Audio — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/en-us/azure/azure-percept/retirement-of-azure-percept-dk-updates
- Service availability and roadmaps for Azure in China — Microsoft Learn, 2026-11-04. https://learn.microsoft.com/en-us/azure/reliability/sovereign-cloud-china
- Understanding deployment types in Microsoft Foundry Models — Microsoft Learn, 2026-08-12. https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/deployment-types
- Using serverless GPUs in Azure Container Apps — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/en-us/azure/container-apps/gpu-serverless-overview
- Windows AI comparison: naming history — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/windows/ai/windows-ai-comparison
- Copilot Credits licensing guidance — Microsoft Licensing, 2026-12-05 (accessed). https://www.microsoft.com/licensing/guidance/Copilot-Credits
- Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative — Microsoft Security Blog, 2026-07-10. https://microsoft.com/en-us/security/blog/2026/07/10/securing-our-future-july-2026-progress-report-on-microsofts-secure-future-initiative
- Security for the agentic era, powered by Microsoft Perception — Microsoft Security Blog, 2026-11-17. https://microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception
- What's new in Microsoft Security: July 2026 — Microsoft Security Blog, 2026-07-30. https://www.microsoft.com/en-us/security/blog/?p=148838
- GovTech's LaunchPad ignites AI innovation across Singapore's Public Sector — Microsoft Singapore, 2026-12-05 (accessed; undated). https://news.microsoft.com/en-sg/?p=33179
- Microfluidics: liquid cooling inside AI chips — Microsoft Source, 2025-09-23. https://news.microsoft.com/source/features/innovation/microfluidics-liquid-cooling-ai-chips/
- Microsoft Ignite 2026: Empowering human ambition, intelligence and trust — Microsoft Source, 2026-11-17. https://news.microsoft.com/source/2026/11/17/microsoft-ignite-2026-empowering-human-ambition-intelligence-and-trust/
- AI ambition into action: Microsoft establishes India South Central region as a strategic hub for Asia and Global South — Microsoft Source Asia, 2026-09-21. https://news.microsoft.com/source/asia/2026/09/21/ai-ambition-into-action-microsoft-brings-ai-ready-capabilities-across-its-india-cloud-infrastructure-establishes-india-south-central-region-as-a-strategic-hub-for-asia-and-global-south/
- Cognizant, Infosys, TCS and Wipro emerge as Frontier Firms with Microsoft — Microsoft Source Asia, 2025-12-11. https://news.microsoft.com/source/asia/2025/12/11/cognizant-infosys-tcs-and-wipro-emerge-as-frontier-firms-with-microsoft-deploying-copilot-and-agentic-ai-across-the-enterprise/
- Enabling the next phase of digital government in Australia — Microsoft Source Asia, 2026-02-26. https://news.microsoft.com/source/asia/2026/02/26/enabling-the-next-phase-of-digital-government-in-australia/
- From AI experiments to Frontier Success: Microsoft Brings Agentic AI to Hong Kong Organizations — Microsoft Source Asia, 2026-04-22. https://news.microsoft.com/source/asia/2026/04/22/from-ai-experiments-to-frontier-success-microsoft-brings-agentic-ai-to-hong-kong-organizations/
- Infosys, TCS and Wipro scale Microsoft 365 Copilot to over 300,000 employees — Microsoft Source Asia, 2026-06-03. https://news.microsoft.com/source/asia/2026/06/03/infosys-tcs-and-wipro-scale-microsoft-365-copilot-to-over-300000-employees
- KT Corporation and Microsoft take 'giant step' to accelerate AI innovation in Korea — Microsoft Source Asia, 2024-09-28. https://news.microsoft.com/source/asia/2024/09/28/kt-corporation-and-microsoft-take-giant-step-to-accelerate-ai-innovation-in-korea-2/
- Microsoft and Australian Government deepen collaboration to strengthen nation's digital and economic resilience — Microsoft Source Asia, 2026-06-09. https://news.microsoft.com/source/asia/2026/06/09/microsoft-au-government-resiliency-mou/
- Microsoft announces $5.5 billion spend and new Microsoft Elevate programs to power Singapore's AI future — Microsoft Source Asia, 2026-04-01. https://news.microsoft.com/source/asia/2026/04/01/microsoft-announces-5-5-billion-spend-and-new-microsoft-elevate-programs-to-support-every-tertiary-student-educator-and-nonprofit-to-power-singapores-ai-future/
- Microsoft announces landmark strategic commitment to accelerate Thailand's AI-powered growth — Microsoft Source Asia, 2025-11-18. https://news.microsoft.com/source/asia/2025/11/18/microsoft-announces-landmark-strategic-commitment-to-accelerate-thailands-ai-powered-growth-and-inclusive-innovation/
- Microsoft deepens commitment to Australia with A$25 billion investment in AI infrastructure, security, and skills — Microsoft Source Asia, 2026-04-23. https://news.microsoft.com/source/asia/2026/04/23/investing-in-australias-ai-future/
- Microsoft deepens its commitment to Japan with $10 billion investment in AI infrastructure, cybersecurity, and workforce — Microsoft Source Asia, 2026-04-03. https://news.microsoft.com/source/asia/2026/04/03/microsoft-deepens-its-commitment-to-japan-with-10-billion-investment-in-ai-infrastructure-cybersecurity-workforce/
- Microsoft Deepens Thailand Partnership with more than US$1 billion Investment — Microsoft Source Asia, 2026-03-31. https://news.microsoft.com/source/asia/2026/03/31/microsoft-deepens-thailand-partnership-with-more-than-us1-billion-investment-spanning-technology-trust-and-talent/
- Microsoft expands AI infrastructure and cloud services in Indonesia — Microsoft Source Asia, 2025-11-25. https://news.microsoft.com/source/asia/2025/11/25/microsoft-expands-ai-infrastructure-and-cloud-services-in-indonesia-empowering-more-organizations-to-innovate-locally/
- Microsoft invests US$17.5 billion in India to drive AI diffusion at population scale — Microsoft Source Asia, 2025-12-09. https://news.microsoft.com/source/asia/2025/12/09/microsoft-invests-us17-5-billion-in-india-to-drive-ai-diffusion-at-population-scale/
- Microsoft opens its first cloud region in Indonesia — Microsoft Source Asia, 2025-05-27. https://news.microsoft.com/source/asia/2025/05/27/microsoft-opens-indonesia-central/?lang=id
- Now Available: 2026 Independent IRAP Assessments of Microsoft's Azure, Dynamics365 and Microsoft 365 — Microsoft Source Asia, 2026-03-26. https://news.microsoft.com/source/asia/2026/03/26/irap-au-2026/
- 마이크로소프트, 대한민국을 '글로벌 AI 허브'로 (AI Tour Seoul) — Microsoft Source Asia, 2026-03-26. https://news.microsoft.com/source/asia/2026/03/26/%EB%A7%88%EC%9D%B4%ED%81%AC%EB%A1%9C%EC%86%8C%ED%94%84%ED%8A%B8-%EB%8C%80%ED%95%9C%EB%AF%BC%EA%B5%AD%EC%9D%84-%EA%B8%80%EB%A1%9C%EB%B2%8C-ai-%ED%97%88%EB%B8%8C/?lang=ko
- Microsoft announces that Saudi Arabia East datacenter region will be available in November 2026 — Microsoft Source EMEA, 2026-08-31. https://news.microsoft.com/source/emea/2026/08/microsoft-announces-saudi-arabia-east-datacenter-region-will-be-available-in-november-2026/
- About Microsoft Copilot Pro — Microsoft Support, 2026-12-05 (accessed). https://support.microsoft.com/ja-JP/Microsoft-365-Copilot/about-microsoft-copilot-pro
- The Microsoft 365 app transition to the Microsoft Copilot app — Microsoft Support, 2026-12-05 (accessed; search snippet). https://support.microsoft.com/office/22eac811-08d6-4df3-92dd-77f193e354a5
- A2A endpoints and A2A tool in Microsoft Foundry agents — Microsoft Tech Community, 2026. https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/a2a-endpoints-and-a2a-tool-in-microsoft-foundry-agents/4557115
- Agent 365 will be generally available on May 1, 2026 — Microsoft Tech Community, 2026-03. https://techcommunity.microsoft.com/discussions/agent-365-discussions/agent-365-will-be-generally-available-on-may-1-2026/4500380
- Announcing Cobalt 200: Azure's next cloud-native CPU — Microsoft Tech Community, 2025-11-18. https://techcommunity.microsoft.com/blog/azureinfrastructureblog/-/4469807
- Announcing GA for Azure Container Apps serverless GPUs — Microsoft Tech Community, 2025-03-18. https://techcommunity.microsoft.com/blog/appsonazureblog/announcing-ga-for-azure-container-apps-serverless-gpus/4394302
- Azure Container Apps serverless GPUs public preview — Microsoft Tech Community, 2024-11-19. https://techcommunity.microsoft.com/blog/appsonazureblog/-/4288571
- Evolution of the Copilot pricing model — Microsoft Tech Community, 2026-09-25. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416
- From Silicon to Systems: Bending the Cost and Complexity Curves of AI — Microsoft Tech Community, 2026-08-12. https://techcommunity.microsoft.com/blog/azureinfrastructureblog/from-silicon-to-systems-bending-the-cost-and-complexity-curves-of-ai/4545207
- Ignite 2026: The next era of AI starts with the infrastructure beneath it (A. Kishan) — Microsoft Tech Community, 2026-11-20. https://techcommunity.microsoft.com/blog/AzureCompute/ignite-2026-the-next-era-of-enterprise-ai-starts-with-the-infrastructure-beneath/4574943
- Introducing Phi-4: Microsoft's newest small language model specializing in complex reasoning — Microsoft Tech Community, 2024-12-12. https://techcommunity.microsoft.com/blog/aiplatformblog/introducing-phi-4-microsoft%E2%80%99s-newest-small-language-model-specializing-in-comple/4357090
- Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026-05-01. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
- What's new in databases at Microsoft Ignite 2026: AI-ready data for apps and agents — Microsoft Tech Community, 2026-11-17. https://techcommunity.microsoft.com/blog/azuresqlblog/whats-new-in-databases-at-microsoft-ignite-2026-ai-ready-data-for-apps-and-agent/4570764
- Unlock a new era of innovation with Windows Copilot Runtime and Copilot+ PCs — Microsoft Windows Blogs, 2024-05-21. https://blogs.windows.com/windowsdeveloper/2024/05/21/unlock-a-new-era-of-innovation-with-windows-copilot-runtime-and-copilot-pcs/
- Update on the Recall preview feature for Copilot+ PCs — Microsoft Windows Blogs, 2024-06-07. https://blogs.windows.com/windowsexperience/2024/06/07/update-on-the-recall-preview-feature-for-copilot-pcs/
- Advancing digital sovereignty with greater control and choice — Official Microsoft Blog, 2026-10-20. https://blogs.microsoft.com/blog/2026/10/20/advancing-digital-sovereignty-with-greater-control-and-choice/
- Announcing Copilot leadership update — Official Microsoft Blog, 2026-03-17. https://blogs.microsoft.com/blog/2026/03/17/announcing-copilot-leadership-update/
- Infinite scale: The architecture behind the Azure AI superfactory — Official Microsoft Blog, 2025-11-12. https://blogs.microsoft.com/blog/2025/11/12/infinite-scale-the-architecture-behind-the-azure-ai-superfactory/
- Inside the world's most powerful AI datacenter — Official Microsoft Blog, 2025-09-18. https://blogs.microsoft.com/blog/2025/09/18/inside-the-worlds-most-powerful-ai-datacenter/
- Microsoft to expand Azure Maia system to multi-gigawatt deployments — Official Microsoft Blog, 2026-10-12. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
- Microsoft, NVIDIA and Anthropic announce strategic partnerships — Official Microsoft Blog, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
- Mustafa Suleyman, DeepMind and Inflection co-founder, joins Microsoft to lead Copilot — Official Microsoft Blog, 2024-03-19. https://blogs.microsoft.com/blog/2024/03/19/mustafa-suleyman-deepmind-and-inflection-co-founder-joins-microsoft-to-lead-copilot/
- The next phase of the Microsoft-OpenAI partnership — Official Microsoft Blog, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
- (title not recorded) — Windows Blog Japan, 2025-12-05. https://blogs.windows.com/japan/2025/12/05/advancing-microsoft-365-new-capabilities-and-pricing-update/
- Claude Fable 5.2 in Copilot Cowork and Copilot Studio — Windows Blog Japan, 2026-11 (day not recorded). https://blogs.windows.com/japan/?p=47783
- Introducing Microsoft 365 Copilot Business — Windows Blog Japan, 2025-12-11. https://blogs.windows.com/japan/2025/12/11/introducing-microsoft-365-copilot-business-empowering-small-and-medium-businesse/
- Microsoft Ignite 2026: Building Windows for the next era of work — Windows Experience Blog, 2026-11-17. https://blogs.windows.com/windowsexperience/2026/11/17/microsoft-ignite-2026-building-windows-for-the-next-era-of-work/

### Google primary (137)

- Gemini in Chrome — Chrome Enterprise and Education Help, 2026-12-05 (accessed). https://support.google.com/chrome/a/answer/16291696
- Firebase Studio sunset and project migration — Firebase docs, 2026-12-05 (accessed). https://firebase.google.com/docs/studio/migrating-project
- AI features and pricing updates for Google Workspace Business editions — Google, 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
- Available regions for Gemini API and Google AI Studio — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/available-regions
- Cloud Next '26: Momentum and innovation at Google scale — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/
- Everything new in our Google AI subscriptions, fresh from I/O 2026 — Google, 2026-12-05 (accessed). https://blog.google/products-and-platforms/products/google-one/google-ai-subscriptions
- Gemini CLI: your open-source AI agent — Google, 2025-06-25. https://blog.google/technology/developers/introducing-gemini-cli-open-source-ai-agent/
- Gemini Developer API pricing — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/pricing
- Get coding help from Gemini Code Assist — now for free — Google, 2025-02-25. https://blog.google/technology/developers/gemini-code-assist-free/
- Google Antigravity — Pricing — Google, 2026-12-05 (accessed). https://antigravity.google/pricing
- Google Australia blog (A$1B Digital Future Initiative) — Google, 2026-12-05 (accessed). https://blog.google/intl/en-au/
- Introducing computer use in Gemini 3.5 Flash — Google, 2026-06 (search result). https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-computer-use-gemini-3.5-flash/
- Introducing Googlebook, designed for Gemini Intelligence — Google, 2026-05-12 (search result). https://blog.google/products-and-platforms/platforms/android/meet-googlebook/
- Introducing the Gemini 2.5 Computer Use model — Google, 2025-10 (not re-fetched; rate-limited). https://blog.google/technology/google-deepmind/gemini-computer-use-model/
- Ironwood: The first Google TPU for the age of inference — Google, 2025-04-09. https://blog.google/products/google-cloud/ironwood-tpu-age-of-inference/
- Jules is now available — Google, 2025-08-06. https://blog.google/technology/google-labs/jules-now-available/
- MLPerf Training v6.1 results for Ironwood — Google, 2026-11-16. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus/
- Models (Gemini API) — Google, 2026-12-05 (accessed). https://aistudio.google.com/docs/models
- Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
- The Assistant experience on mobile is upgrading to Gemini — Google, 2025-03-14. https://blog.google/products/gemini/google-assistant-gemini-mobile/
- Google Workspace vs Microsoft 365 AI report (Jan 2026) — Google / Hypothesis Group, 2026-01. https://services.google.com/fh/files/misc/gws_v_m365_ai_report_jan2026.pdf
- gemini-2.5-computer-use-preview-10-2025 — Google AI for Developers, 2026-12-05 (accessed). https://ai.google.dev/gemini-api/docs/models/gemini-2.5-computer-use-preview-10-2025
- 2025 Gartner Magic Quadrant for AI Application Development Platforms — Google Cloud, 2025-11. https://cloud.google.com/resources/content/2025-gartner-mq-cc-ai-application-development-platforms
- Accelerator-optimized pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/compute/pricing/accelerator-optimized
- Agent Platform pricing: Gemini models — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/pricing
- Agent quotas — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas
- AI Applications (Agent Search) pricing — Google Cloud, 2026-12-05. https://cloud.google.com/generative-ai-app-builder/pricing
- AlloyDB for PostgreSQL release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/alloydb/docs/release-notes
- Announcing Ironwood TPUs General Availability and new Axion VMs for your AI workloads — Google Cloud, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
- Announcing official MCP support for Google services — Google Cloud, 2025-12-10. https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services
- BigQuery pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/bigquery/pricing
- BigQuery release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/bigquery/docs/release-notes
- Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
- Code customization overview — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/docs/codeassist/code-customization-overview
- Configure Workforce Identity Federation with Microsoft Entra ID — Google Cloud, 2026-12-05. https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id
- Conversational Analytics API release notes — Google Cloud, 2026-12-05 (accessed; search excerpt). https://docs.cloud.google.com/gemini/data-agents/conversational-analytics-api/release-notes
- CX Agent Studio pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/gemini-enterprise-for-customer-experience/cx-agent-studio/pricing
- Gemini 3.1 Pro (Vertex AI model page) — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/3-1-pro
- Gemini Code Assist release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/docs/codeassist/release-notes
- Gemini Enterprise — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/gemini-enterprise
- Gemini Enterprise Agent Platform pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing
- Gemini Enterprise release notes — Google Cloud, 2026-12-05. https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
- Gemini Enterprise release notes (RSS feed) — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/feeds/gemini-enterprise-release-notes.xml
- Gemini for business — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/gemini
- Gemini for Google Cloud pricing (Gemini Code Assist), via re:Invent register — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/gemini/pricing
- Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
- Generative AI locations — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations
- Generative AI on Agent Platform quotas and system limits, via re:Invent register — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/docs/quotas
- Google Cloud Dedicated (product page; search excerpt) — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/products/dedicated
- Google Cloud locations — Google Cloud, 2026-03-27. https://cloud.google.com/about/locations
- Google Cloud named a leader in The Forrester Wave: AI Platforms, Q3 2026 — Google Cloud, 2026-08. https://cloud.google.com/resources/content/forrester-wave-aiplatforms-2026
- Google Cloud Service Health incident ow5i3PPK96RduMcb1SsW — Google Cloud, 2025-06-12. https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
- Google Cloud Service Health summary — Google Cloud, 2026-12-05 (accessed). https://status.cloud.google.com/summary
- Google Distributed Cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/distributed-cloud
- Google for Startups Cloud Program — AI — Google Cloud, 2026-12-05. https://cloud.google.com/startup/ai
- Looker Conversational Analytics now GA — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/blog/products/business-intelligence/looker-conversational-analytics-now-ga
- MCP release notes — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/mcp/release-notes
- Model Armor — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/security/products/model-armor
- Model versions and lifecycle (Gemini on Vertex AI) — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
- New ways to navigate the AI era with Google's enterprise platforms and devices — Google Cloud, 2026-04-22. https://cloud.google.com/blog/products/chrome-enterprise/new-ways-to-navigate-the-ai-era-with-googles-enterprise-platforms-and-devices
- Partner models pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/model-garden/partner-models/pricing
- Run a calculation on a Cloud TPU VM using PyTorch (TorchTPU / PyTorch-XLA deprecation) — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/run-calculation-pytorch
- Security Command Center pricing, including Model Armor — Google Cloud, 2026-12-05. https://cloud.google.com/security-command-center/pricing
- Sovereign cloud — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/sovereign-cloud
- Standard PayGo — Google Cloud, 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota
- Standard PayGo / dynamic shared quota — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota
- T-Systems Sovereign Cloud — Google Cloud, 2026-12-05 (accessed; search excerpt). https://cloud.google.com/t-systems-sovereign-cloud
- TPU regions and zones — Google Cloud, 2026-12-05 (accessed). https://docs.cloud.google.com/compute/docs/regions-zones/tpu-regions-zones
- TPU7x (Ironwood) — Google Cloud, 2026-12-05. https://docs.cloud.google.com/tpu/docs/tpu7x
- VPC network pricing — Google Cloud, 2026-12-05. https://cloud.google.com/vpc/network-pricing
- Welcome to Gemini at Work 2026: Introducing the Gemini agent — Google Cloud, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
- What is NotebookLM Enterprise? — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/agentspace/notebooklm-enterprise/docs/overview
- Federating Google Cloud with Microsoft Entra ID — Google Cloud Architecture Center, 2026-12-05 (accessed). https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory
- Cloud switching just got easier: Removing data transfer fees when moving off Google Cloud — Google Cloud blog, 2024-01-11. https://cloud.google.com/blog/products/networking/eliminating-data-transfer-fees-when-migrating-off-google-cloud
- Gemini Enterprise for the agentic task force (Google Cloud blog, M. Gholami) — Google Cloud blog, 2026-04-22. https://cloud.google.com/blog/products/ai-machine-learning/whats-new-in-gemini-enterprise
- Gemini is now available anywhere — Google Cloud Blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
- Google Cloud files complaint with European Commission regarding Microsoft's anti-competitive licensing practices (editor's note 2025-11-28) — Google Cloud blog, 2024-09-25. https://cloud.google.com/blog/topics/inside-google-cloud/filing-eu-complaint-against-microsoft-licensing
- Google completes acquisition of Wiz — Google Cloud Blog, 2026-03-11. https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz
- Introducing Gemini Code Assist Enterprise — Google Cloud blog, 2024-10 (search snippet). https://cloud.google.com/blog/products/application-development/introducing-gemini-code-assist-enterprise
- Introducing Gemini for Government — Google Cloud blog, 2025-08-21. https://cloud.google.com/blog/topics/public-sector/introducing-gemini-for-government-supporting-the-us-governments-transformation-with-ai/
- Introducing Google Agentspace — Google Cloud blog, 2024-12-13. https://cloud.google.com/blog/products/ai-machine-learning/bringing-ai-agents-to-enterprises-with-google-agentspace
- Introducing Trillium, sixth-generation TPUs — Google Cloud blog, 2024-05-15. https://cloud.google.com/blog/products/compute/introducing-trillium-6th-gen-tpus
- New for the UK and EU: No-cost, multicloud Data Transfer Essentials — Google Cloud blog, 2025-09-10. https://cloud.google.com/blog/products/networking/new-for-the-uk-and-eu-no-cost-multicloud-data-transfer-essentials
- Next '26 day 1 recap (SecOps agents) — Google Cloud Blog, 2026-04-22. https://cloud.google.com/blog/topics/google-cloud-next/next26-day-1-recap
- Next '26: Redefining security for the AI era with Google Cloud and Wiz — Google Cloud Blog, 2026-04-22. https://cloud.google.com/blog/products/identity-security/next26-redefining-security-for-the-ai-era-with-google-cloud-and-wiz
- Supercharging Employee Productivity with AI, Securely, with Gemini in Chrome Enterprise — Google Cloud blog, 2025-09-19. https://cloud.google.com/blog/products/chrome-enterprise/supercharging-employee-productivity-with-ai-securely-with-gemini-in-chrome-enterprise
- The global harms of restrictive cloud licensing, one year later (Google Cloud) — Google Cloud blog, 2025-09. https://cloud.google.com/blog/topics/inside-google-cloud/global-harms-restrictive-cloud-licensing-one-year-later
- Google is a leader in The Forrester Wave: Public Cloud Platforms, Q3 2026 — Google Cloud blog / Microsoft Azure blog, 2026-09. https://cloud.google.com/blog/products/compute/forrester-wave-public-cloud-platforms-q3-2026-report
- Cloud TPU release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
- Data residency (generative AI) — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
- Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
- Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
- Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
- Gemini Enterprise editions — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/enterprise/docs/editions
- Gemini Enterprise locations — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/locations
- Google models (Agent Platform) — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models
- GPU machine types — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/compute/docs/gpus
- GPU regions and zones — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones
- Standard PayGo — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo
- TPU regions and zones — Google Cloud docs, 2026-12-02. https://docs.cloud.google.com/tpu/docs/regions-zones
- Google Announces Digital Infrastructure Expansion with US$15 Billion Malaysia Investment — Google Cloud Press Corner, 2026-11-04. https://www.googlecloudpresscorner.com/2026-11-04-Google-Announces-Digital-Infrastructure-Expansion-Local-Jobs-Water-Replenishment-and-Clean-Energy-Initiatives-with-US-15-Billion-Malaysia-Investment
- Google Cloud Launches New Cloud Region in Thailand — Google Cloud Press Corner, 2026-01-21. https://www.googlecloudpresscorner.com/2026-01-21-Google-Cloud-Launches-New-Cloud-Region-in-Thailand,-Bolstering-its-Commitment-to-Advancing-the-Countrys-AI-Driven-Digital-Economy
- Tech Mahindra and Google Cloud Expand Strategic Partnership to Scale Agentic AI Across Global Enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
- Gemini 4 Argon model card — Google DeepMind, 2026-10-13. https://deepmind.google/models/model-cards/gemini-4-argon/
- SEA-LION v4 (Gemmaverse) — Google DeepMind, 2026-12-05 (accessed). https://deepmind.google/models/gemma/gemmaverse/sea-lion-v4/
- An important update: transitioning Gemini CLI to Antigravity CLI — Google Developers Blog, 2026-05-19. https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
- Gemini Code Assist consumer accounts (deprecation) — Google for Developers, 2026-12-05 (accessed). https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals
- Here's an update on our work to upgrade mobile Assistant devices to Gemini — Google Gemini Help community, 2025-12. https://support.google.com/gemini/thread/396052272/here%E2%80%99s-an-update-on-our-work-to-upgrade-mobile-assistant-devices-to-gemini
- Learn about Gemini for Home voice assistant — Google Home Help, 2026-12-05 (accessed). https://support.google.com/googlehome/answer/16618650
- Take notes for me in Google Meet — Google Meet Help, 2026-12-05 (accessed). https://support.google.com/meet/answer/14754931
- Bringing our first cloud region to Aotearoa New Zealand — Google NZ blog, 2022-08-09. https://blog.google/intl/en-nz/company-news/2022_08_bringing-our-first-cloud-region-to-nz/
- 10 more announcements for Workspace at Next 2026 — Google Workspace, 2026-04-22. https://workspace.google.com/blog/product-announcements/10-more-announcements-workspace-at-next-2026
- Digital data sovereignty and how it works — Google Workspace, 2026-12-05 (accessed). https://workspace.google.com/security/digital-sovereignty/
- Experience easier migration and collaboration between Google Workspace and Microsoft 365 — Google Workspace, 2026-10. https://workspace.google.com/blog/product-announcements/experience-easier-migration-and-collaboration-between-google-workspace-and-microsoft-365
- Generative AI security, compliance and privacy — Google Workspace, 2026-12-05 (accessed; via search). https://workspace.google.com/security/ai-privacy/
- Workspace Studio — Google Workspace, 2026-12-05 (accessed; search excerpt). https://workspace.google.com/studio/
- AI Ultra Access — Google Workspace Admin Help, 2026-12-05 (accessed). https://knowledge.workspace.google.com/admin/gemini/ai-ultra-access
- Announcing Sovereign Controls for Google Workspace — Google Workspace blog, 2022-05-04. https://workspace.google.com/blog/product-announcements/announcing-sovereign-controls-for-google-workspace
- Announcing the general availability of Google Workspace's Assured Controls — Google Workspace blog, 2024-07-08. https://workspace.google.com/blog/identity-and-security/general-availability-google-workspace-assured-controls-future-digital-sovereignty
- Break free from Microsoft 365's lock-in, vulnerabilities, and outages with Google Workspace and partners — Google Workspace blog, 2025-10-16. https://workspace.google.com/blog/product-announcements/m365-alternative-business-continuity
- Duet AI for Google Workspace now generally available — Google Workspace blog, 2023-08-29. https://workspace.google.com/blog/product-announcements/duet-ai-in-workspace-now-available
- Google Workspace enables the future of AI-powered work for every business — Google Workspace blog, 2025-01-15. https://workspace.google.com/blog/product-announcements/empowering-businesses-with-AI
- Introducing Google Workspace Studio: agents for everyday work — Google Workspace blog, 2025-12-03. https://workspace.google.com/blog/product-announcements/introducing-google-workspace-studio-agents-for-everyday-work
- Introducing Workspace Intelligence — Google Workspace Blog, 2026-04-22. https://workspace.google.com/blog/product-announcements/introducing-workspace-intelligence
- 'Take notes for me' in Google Meet is now available — Google Workspace Updates, 2024-08-27. https://workspaceupdates.googleblog.com/2024/08/take-notes-for-me-google-meet-gemini.html
- Client-side encryption for Gmail available in beta — Google Workspace Updates, 2022-12. https://workspaceupdates.googleblog.com/2022/12/client-side-encryption-for-gmail-beta.html
- Client-side encryption for Google Calendar is now generally available — Google Workspace Updates, 2023-02-14. https://workspaceupdates.googleblog.com/2023/02/client-side-encryption-google-calendar.html
- Data import for Microsoft OneDrive advanced mode (Workspace Updates) — Google Workspace Updates, 2026-08-25. https://workspaceupdates.googleblog.com/2026/08/introducing-data-import-for-microsoft-OneDrive-An-easier-faster-and-higher-fidelity-migration-to-Google-Workspace.html
- Expanded availability: Gemini in Chrome — Google Workspace Updates, 2026-06-16. https://workspaceupdates.googleblog.com/2026/06/expanded-availability-gemini-in-chrome.html
- Gemini in Google Chrome admin settings available — Google Workspace Updates, 2025-09. https://workspaceupdates.googleblog.com/2025/09/gemini-in-google-chrome-admin-settings-available.html
- Google AI Ultra for Business — Google Workspace Updates, 2025-06-26. https://workspaceupdates.googleblog.com/2025/06/google-ai-ultra-for-business.html
- Google Workspace Updates blog (weekly recap of 2026-12-04) — Google Workspace Updates, 2026-12-05 (accessed). https://workspaceupdates.googleblog.com/
- Introducing data import (Workspace Updates) — Google Workspace Updates, 2026-04. https://workspaceupdates.googleblog.com/2026/04/introducing-data-import-easier-faster-and-higher-fidelity-migration-to-Google-Workspace-at-no-additional-tool-cost.html
- Seamlessly import your team and data from Microsoft during setup (Workspace Updates) — Google Workspace Updates, 2026-09. https://workspaceupdates.googleblog.com/2026/09/seamlessly-import-your-team-and-data-from-Microsoft-to-Google-Workspace-during-setup.html
- Set client-side encryption as the default mode… — Google Workspace Updates, 2023-12. https://workspaceupdates.googleblog.com/2023/12/turn-client-side-encryption-on-by-default.html
- Use Gemini in Chrome, an AI browsing assistant — Google Workspace Updates, 2025-10-03. https://workspaceupdates.googleblog.com/2025/10/use-gemini-in-chrome-ai-browsing-assistant.html
- Workspace Studio — Google Workspace Updates, 2025-12. https://workspaceupdates.googleblog.com/2025/12/workspace-studio.html

### Other primary: AI labs, NVIDIA, partners and industry bodies (25)

- AWS and Anthropic extend partnership (Claude on-premises via AI Factories, Managed Agents) — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
- AWS and OpenAI announce multi-year strategic partnership ($38B) — About Amazon, 2025-11-03. https://www.aboutamazon.com/news/aws/aws-open-ai-workloads-compute-infrastructure
- Anthropic prices initial public offering — Anthropic, 2026-11-18. https://www.anthropic.com/news/anthropic-prices-initial-public-offering
- Claude Fable 5.2 and Mythos 5.2 — Anthropic, 2026-11-09. https://www.anthropic.com/news/claude-fable-and-mythos-5-2
- Expanding our use of Google Cloud TPUs and services — Anthropic, 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
- Pricing — Claude API Docs — Anthropic, 2026-12-05 (accessed). https://platform.claude.com/docs/en/about-claude/pricing
- Supported countries and regions — Anthropic, 2026-12-05 (accessed). https://www.anthropic.com/supported-countries
- AWS Price List API, AmazonBedrockFoundationModels, via re:Invent register — AWS, 2026-12-05 (accessed). https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonBedrockFoundationModels/current/region_index.json
- S3NS Announces SecNumCloud Qualification for PREMI3NS its Trusted Cloud Offering — Business Wire (S3NS), 2025-12-18. https://www.businesswire.com/news/home/20251218817208/en/S3NS-Announces-SecNumCloud-Qualification-for-PREMI3NS-its-Trusted-Cloud-Offering
- Gemini for Government through GSA OneGov — Carahsoft, 2026-12-05 (accessed). https://www.carahsoft.com/google/gemini-gsa-onegov
- CISPE and Microsoft agree settlement in fair software licensing case — CISPE, 2024-07-10. https://cispe.cloud/cispe-and-microsoft-agree-settlement-in-fair-software-licensing-case/
- Microsoft Azure OpenAI service page (CityU HK) — City University of Hong Kong, 2026-06. https://www.cityu.edu.hk/its/services-facilities/list-of-services-facilities/m/microsoft-azure-openai
- KDDI news release (Gemini on Google Distributed Cloud trial) — KDDI, 2026-12-05 (accessed). https://newsroom.kddi.com/english/news/detail/kddi_nr-1103_4634.html
- KDDI news release (Osaka Sakai data center) — KDDI, 2026-01. https://newsroom.kddi.com/english/news/detail/kddi_nr-916_4323.html
- A2A Protocol Surpasses 150 Organizations, Lands in Major Cloud Platforms and Sees Enterprise Production Use in First Year — Linux Foundation, 2026-04-09. https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year
- Linux Foundation announces the formation of the Agentic AI Foundation (not re-fetched) — Linux Foundation, 2025-12-09. https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation
- NTT tsuzumi on Microsoft Azure from 2024-11-20 (NTT DATA) — NTT DATA, 2024-11-20. https://www.nttdata.com/global/ja/news/topics/2024/112000
- tsuzumi 2 now available on Microsoft Azure (Japanese) — NTT DATA, 2026-05-20. https://www.nttdata.com/global/ja/news/topics/2026/052001
- Google Cloud and NVIDIA Announce General Availability of NVIDIA Vera Rubin Infrastructure — NVIDIA, 2026-10-21. https://blogs.nvidia.com/blog/google-cloud-vera-rubin-infrastructure/
- Azure and MLPerf v6.1, Vera Rubin on Azure — NVIDIA Blog, 2026-11-19. https://blogs.nvidia.com/?p=100047
- OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
- The next chapter of the Microsoft–OpenAI partnership (OpenAI version) — OpenAI, 2025-10-28. https://openai.com/index/next-chapter-of-microsoft-openai-partnership/
- Salesforce and Google Cloud unify infrastructure and agents — Salesforce, 2026-09-15. https://www.salesforce.com/ca/news/stories/salesforce-google-cloud-unify-infrastructure-and-agents/
- Salesforce and Google Cloud launch new integrations (Salesforce press release; search excerpt) — Salesforce press release, 2026-04-22. https://www.salesforce.com/in/news/press-releases/2026/04/22/salesforce-google-cloud-launch-new-integrations-deep-context/
- S3NS announces SecNumCloud qualification for PREMI3NS — Thales, 2025-12-18. https://www.thalesgroup.com/en/news-centre/press-releases/s3ns-announces-secnumcloud-qualification-premi3ns-its-trusted-cloud

### SEC and financial filings (38)

- Amazon Q1 2026 earnings report — About Amazon, 2026-04-30. https://www.aboutamazon.com/md/news/company-news/amazon-earnings-q1-2026-report
- Amazon Q4 2025 earnings report — About Amazon, 2026-02-05. https://aboutamazon.com/news/company-news/amazon-earnings-q4-2025-report
- 2026 Q1 Earnings Call transcript — Alphabet, 2026-04-29. https://s206.q4cdn.com/479360582/files/doc_events/2026/Apr/29/2026_Q1_Earnings_Transcript.pdf
- 2026 Q2 Earnings Call transcript — Alphabet, 2026-07-22. https://s206.q4cdn.com/479360582/files/doc_events/2026/Jul/22/2026_Q2_Earnings_Transcript.pdf
- 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
- Amazon.com Announces Second Quarter Results — Amazon Investor Relations, 2026-07-30. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Second-Quarter-Results/
- Amazon.com Announces Third Quarter Results — Amazon IR, 2026-10-29. https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/
- Microsoft (MSFT) Q1 2026 earnings call transcript — AOL (Motley Fool transcript), 2025-10-29. https://www.aol.com/finance/microsoft-msft-q1-2026-earnings-224602431.html
- Q2 2026 earnings call: Remarks from our CEO — Google, 2026-07-22. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
- Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
- Q3 earnings call: Remarks from our CEO — Google blog, 2025-10-29. https://blog.google/inside-google/message-ceo/alphabet-earnings-q3-2025/
- Microsoft FY25 Q1 earnings call — Microsoft, 2024-10-30. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q1
- Microsoft FY25 Q2 earnings call — Microsoft, 2025-01-29. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q2
- Microsoft FY25 Q2 earnings call transcript — Microsoft, 2025-01-29. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/TranscriptFY25Q2
- Microsoft FY25 Q3 earnings call — Microsoft, 2025-04-30. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q3
- Microsoft FY25 Q4 press release and webcast — Microsoft, 2025-07-30. https://www.microsoft.com/en-us/investor/earnings/fy-2025-q4/press-release-webcast
- Microsoft FY26 Q2 press release and webcast — Microsoft, 2026-01-28. https://www.microsoft.com/en-us/investor/earnings/fy-2026-q2/press-release-webcast
- Microsoft FY26 Q4 earnings call transcript — Microsoft, 2026-07. https://microsoft.com/en-us/investor/earnings/FY-2026-Q4/Document/DownloadDocument/33/TranscriptFY26Q4.docx
- FY26 Q2 earnings conference call — Microsoft Investor Relations, 2026-01-28. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2
- FY26 Q4 earnings conference call — Microsoft Investor Relations, 2026-07-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4
- FY27 Q1 earnings press release — Microsoft Investor Relations, 2026-10-28. https://www.microsoft.com/en-us/investor/earnings/FY-2027-Q1/press-release-webcast
- FY27 Segments and Investor Metrics deck (HTTP 403; not read) — Microsoft Investor Relations, 2026-09-02. https://microsoft.gcs-web.com/static-files/6f77f14c-9bdd-49c1-bfa3-1dbe8d872424
- Microsoft 2026 Annual Report — Microsoft Investor Relations, 2026-10. https://www.microsoft.com/investor/reports/ar26/index.html
- Microsoft FY25 Q4 earnings conference call — Microsoft Investor Relations, 2025-07-30. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q4
- Microsoft FY26 Q1 earnings conference call — Microsoft Investor Relations, 2025-10-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q1
- Microsoft FY26 Q3 press release — Microsoft Investor Relations, 2026-04-29. https://www.microsoft.com/en-us/investor/earnings/fy-2026-q3/press-release-webcast
- Microsoft FY27 Q1 earnings conference call — Microsoft Investor Relations, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
- Microsoft FY26 Q1 press release — Microsoft IR, 2025-10-29. https://www.microsoft.com/en-us/investor/earnings/fy-2026-q1/press-release-webcast
- Microsoft FY26 Q3 earnings conference call — Microsoft IR, 2026-04-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3
- Microsoft FY26 Q4 press release — Microsoft IR, 2026-07-29. https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast
- Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
- Alphabet Form 8-K Exhibit 99.1, Q1 2026 results — SEC EDGAR, 2026-04. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000043/googexhibit991q12026.htm
- Alphabet Form 8-K Exhibit 99.1, Q2 2026 results — SEC EDGAR, 2026-07. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000066/googexhibit991q22026.htm
- Amazon Form 10-Q for the quarter ended 2026-09-30 — SEC EDGAR, 2026-10-30. https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm
- Broadcom Form 8-K — SEC EDGAR, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
- Microsoft Form 8-K (Item 8.01, segment recast) — SEC EDGAR, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0000789019/000119312526436149/msft-20261028.htm
- Alphabet (GOOGL) Q2 2025 earnings call transcript — The Motley Fool, 2025-07-23. https://www.fool.com/earnings/call-transcripts/2025/07/23/alphabet-googl-q2-2025-earnings-call-transcript/
- Alphabet Q3 2026 earnings call transcript (Motley Fool) — The Motley Fool, 2026-10-29. https://www.fool.com/earnings/call-transcripts/2026/10/29/alphabet-googl-q3-2026-earnings-call-transcript/

### Government evaluations and regulators (22)

- Microsoft in court for allegedly misleading millions of Australians over Microsoft 365 subscriptions — ACCC, 2025-10-27. https://www.accc.gov.au/media-release/microsoft-in-court-for-allegedly-misleading-millions-of-australians-over-microsoft-365-subscriptions
- Whole of government AI plan released — Australian Minister for Finance, 2025-11-12. https://ministers.finance.gov.au/financeminister/media-release/2025/11/12/whole-government-ai-plan-released
- Evaluation of a trial of generative AI (Copilot) in The Treasury — Australian Treasury, 2025-02-11. https://evaluation.treasury.gov.au/publications/evaluation-generative-artificial-intelligence
- AI法 (Act on the Promotion of Research and Development and Utilization of AI-Related Technologies) — Cabinet Office Japan, 2026-12-05 (accessed). https://www8.cao.go.jp/cstp/ai/ai_act/ai_act.html
- GovAI Chat alpha trial now open — Department of Finance (Australia), 2026 (alpha opened April 2026). https://www.finance.gov.au/about-us/news/2026/govai-chat-alpha-trial-now-open-sign-now
- Government AI "GENAI" starts trial use of Domestic Foundation Models on a Domestic Cloud Platform — Digital Agency, 2026-07-10. https://www.digital.go.jp/en/news/7eef939d-1c58-4229-b210-7b5adc9af590
- Evaluation of the whole-of-government trial of Microsoft 365 Copilot — Digital Transformation Agency, 2024-10-23. https://www.digital.gov.au/initiatives/copilot-trial
- Commission launches market investigations on cloud computing services under the Digital Markets Act — European Commission, 2025-11-18. https://digital-markets-act.ec.europa.eu/commission-launches-market-investigations-cloud-computing-services-under-digital-markets-act-2025-11-18_en
- press release IP/26/1444 (preliminary view on AWS and Azure) — European Commission, 2026-06-25. https://europa.eu/newsroom/ecpc-failover/pdf/ip-26-1444_en.pdf
- An evaluation of DWP's Microsoft 365 Copilot trial — GOV.UK, 2026-01. https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial
- Cloud services market investigation — GOV.UK, 2026-12-05 (accessed). https://www.gov.uk/cma-cases/cloud-services-market-investigation
- CMA announces package of actions on business software and cloud services — GOV.UK, 2026. https://www.gov.uk/government/news/cma-announces-package-of-actions-on-business-software-and-cloud-services
- CMA launches strategic market status investigation into Microsoft's business software ecosystem — GOV.UK, 2026-05-14. https://www.gov.uk/government/news/cma-launches-strategic-market-status-investigation-into-microsofts-business-software-ecosystem
- Microsoft 365 Copilot Experiment: Cross-Government Findings Report — GOV.UK, 2025-06-02. https://www.gov.uk/government/publications/microsoft-365-copilot-experiment-cross-government-findings-report
- GovTech IE 2026 AI Presentation — GovTech Singapore, 2026-12-05 (accessed). https://isomer-user-content.by.gov.sg/85/b5112a0f-b943-426b-a35a-e877d414349d/GovTech%20IE%202026_AI%20Presentation%20%28Chang%20Sau%20Sheong%29.pdf
- Evaluating the impact of Microsoft Copilot in HMRC (Phase 3) — HM Revenue and Customs, 2026-07-09. https://www.gov.uk/government/publications/evaluation-report-phase-3-trial-of-microsoft-copilot/evaluating-the-impact-of-microsoft-copilot-in-hmrc
- GSA, Google announce Gemini OneGov agreement — U.S. GSA, 2025-08-21. https://www.gsa.gov/about-us/newsroom/news-releases/gsa-google-announce-gemini-onegov-agreement-08212025
- Microsoft's business software ecosystem (case page) — UK Competition and Markets Authority, 2026-12-02. https://www.gov.uk/cma-cases/microsofts-business-software-ecosystem
- Microsoft 365 Copilot pilot: DBT evaluation report — UK Department for Business and Trade, 2025-09. https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report
- Microsoft 365 Copilot pilot: DBT evaluation report (PDF) — UK Department for Business and Trade, 2025-09. https://assets.publishing.service.gov.uk/media/68adbe409e1cebdd2c96a19d/dbt-microsoft-365-copilot-evaluation.pdf
- An evaluation of DWP's Microsoft 365 Copilot trial — UK Department for Work and Pensions, 2026-01-29. https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial/an-evaluation-of-dwps-microsoft-365-copilot-trial
- Cyber Safety Review Board releases report on Microsoft Online Exchange incident from Summer 2023 — US DHS, 2024-04-02. https://www.dhs.gov/news/2024/04/02/cyber-safety-review-board-releases-report-microsoft-online-exchange-incident-summer

### Independent benchmarks, surveys and usage data (26)

- MAI-1-preview — AI Wiki, 2026-12-05 (accessed). https://aiwiki.ai/wiki/mai_1_preview/raw
- Arena text-to-image leaderboard: mai-image-1 model page — Arena (LMArena), 2026-12-05 (accessed). https://arena.ai/leaderboard/image/text-to-image/models/mai-image-1-if7e
- Arena text-to-image leaderboard: mai-image-2.6 model page — Arena (LMArena), 2026-12-05 (accessed; ranking update 2026-11-16). https://arena.ai/leaderboard/image/text-to-image/models/mai-image-2.6-nchk
- API providers leaderboard — Artificial Analysis, 2026-12-05. https://artificialanalysis.ai/leaderboards/providers
- Claude Opus 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-opus-5-5/providers
- Claude Sonnet 5.5 providers — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/models/claude-sonnet-5-5/providers
- LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
- Provider page: Google — Artificial Analysis, 2026-11-26. https://artificialanalysis.ai/providers/google
- Provider page: Microsoft Azure — Artificial Analysis, 2026-11-26. https://artificialanalysis.ai/providers/azure
- Speech to Speech leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/speech-to-speech
- LMArena Agent Index — BenchLeader, 2026-12-05 (accessed). https://www.benchleader.com/benchmarks/lmarena_agent_index
- BenchLM - MAI Code 2 / MAI Code 2 Flash — BenchLM, 2026-11-17. https://benchlm.ai/models/mai-code-2
- Global Chromebook shipments decreased in Q2 2026 (citing Omdia) — Databoks, 2026. https://databoks.katadata.co.id/en/technology-telecommunications/statistics/6a7bc2bb77723/global-chromebook-shipments-decreased-in-q2-2026-lenovo-maintains-lead
- GPT-6.2 Astra on Azure OpenAI (LLM Reference aggregator) — LLM Reference, 2026-12-05 (accessed). https://www.llmreference.com/model/gpt-6.2-astra/azure-openai
- MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
- MLPerf Inference v6.1 results repository, Azure systems — MLCommons (GitHub), 2026-12-05 (accessed). https://github.com/mlcommons/inference_results_v6.1/tree/main/closed/Azure/systems
- MLPerf Inference v6.1 results repository, Google systems — MLCommons (GitHub), 2026-12-05 (accessed). https://github.com/mlcommons/inference_results_v6.1/tree/main/closed/Google/systems
- MLPerf Training v6.1 results repository, Azure systems — MLCommons (GitHub), 2026-12-05 (accessed). https://github.com/mlcommons/training_results_v6.1/tree/main/Azure/systems
- MLPerf Training v6.1 results repository, Google systems — MLCommons (GitHub), 2026-12-05 (accessed). https://github.com/mlcommons/training_results_v6.1/tree/main/Google/systems
- npm downloads API, @github/copilot (as collected in the re:Invent study) — npm, 2026-12-05 (accessed). https://api.npmjs.org/downloads/point/last-month/@github/copilot
- LMArena text results — Pydantic AI Model Registry, 2026-12-04. https://pydantic.dev/models/benchmarks/lmarena/
- InferenceX — SemiAnalysis, 2026-12-05 (accessed). https://inferencex.semianalysis.com/
- Stack Overflow Developer Survey 2026, Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
- Desktop Operating System Market Share Worldwide — StatCounter, 2026-12-05 (accessed). https://gs.statcounter.com/os-market-share/desktop/worldwide
- LMArena text leaderboard update: MAI-1-preview debuts at #13 — Texxr (LMArena post), 2025-08-28. https://texxr.com/handle/lmarena_ai
- GitHub Copilot — Visual Studio Marketplace, 2026-12-05 (accessed). https://marketplace.visualstudio.com/items?itemName=GitHub.copilot

### Analysts and press (206)

- Microsoft Ignite 2026: What Copilot Credits, Autopilot and Agent 365 Mean for Licensing Costs — 2-data, 2026-11 (partner commentary). https://2-data.com/knowledge-hub/microsoft-ignite-2026-what-copilot-credits-autopilot-and-agent-365-mean-for-licensing-costs/
- (title not recorded) — 24/7 Wall St., 2026-10-29. https://247wallst.com/investing/2026/10/29/openai-now-makes-up-11-of-microsofts-revenue/
- Azure grew 48% in fiscal Q1 2027 as capex doubled to $39 billion (24/7 Wall St.) — 24/7 Wall St., 2026-10-29. https://247wallst.com/cards/microsoft-q1-2027-earnings-msft-01m6223bcjxyqzvby9cw8yzzqb
- Gemini CLI and Code Assist shutting down (consumer) — 9to5Google, 2026-06-17. https://9to5google.com/2026/06/17/gemini-cli-code-assist-shutting-down/
- Gemini for Home voice assistant preview — 9to5Google, 2025-10-28. https://9to5google.com/2025/10/28/gemini-for-home-voice-assistant-preview/
- Gemini fully replaces Google Assistant on Android — 9to5Google, 2026-09-28. https://9to5google.com/2026/09/28/google-assistant-gemini-android/
- Google AI Ultra for Business — 9to5Google, 2025-06-26. https://9to5google.com/2025/06/26/google-ai-ultra-business/
- Google Assistant going away in 2026 — 9to5Google, 2025-12-19. https://9to5google.com/2025/12/19/google-assistant-gemini-2026/
- Google Assistant going away on mobile September 4, 2026 — 9to5Google, 2026-08-04. https://9to5google.com/2026-08-04/google-assistant-september-2026-shutdown/
- Google Home expands Gemini access globally — 9to5Google, 2026-04-08. https://9to5google.com/2026/04/08/google-home-expands-gemini-access-globally-as-the-assistant-replacement-improves
- Google launches Gemini Enterprise — 9to5Google, 2025-10-09. https://9to5google.com/2025/10/09/google-gemini-enterprise/
- Google Workspace price increase 2025 — 9to5Google, 2025-01-15. https://9to5google.com/2025/01/15/google-workspace-price-increase-2025/
- Google Workspace Studio — 9to5Google, 2025-12-03. https://9to5google.com/2025/12/03/google-workspace-studio/
- Stack Overflow 2026 survey: the AI coding agents devs use — Agentic Weekly, 2026-11-09. https://www.agenticweeklyhq.com/posts/stack-overflow-2026-survey-ai-coding-agents-what-developers-use
- Microsoft pulls back from neocloud bets with Nscale, Nebius and IREN (summarizing Bloomberg) — AI News Weekly, 2026-11-05. https://aiweekly.co/alerts/microsoft-pulls-back-from-neocloud-bets-with-nscale-nebius-iren
- MAI-Transcribe-2 in Dragon Copilot — AIBase, 2026-11 (day not recorded). https://www.aibase.com/news/32373
- Microsoft's MAI-Code-2.1 hits Arena's top 13 at 5% of Claude's price — AlphaSignal, 2026-11-25. https://alphasignal.ai/news/microsoft-s-mai-code-2-1-hits-arena-s-top-13-at-5-of-claude-s-price
- Google Googlebook laptops: launch, features, models, price, availability — Android Authority, 2026. https://www.androidauthority.com/google-googlebook-laptops-launch-features-models-price-availability-3713215/
- Microsoft Maia 200 mass production at Ignite 2026 (French) — Ayi NEDJIMI Consultants, 2026-11 (day not recorded). https://ayinedjimi-consultants.fr/news/microsoft-maia-200-mass-production-ignite-2026
- This Analyst Has Finally Had Enough of AI CapEx at Microsoft — Barchart, 2026-12-05. https://www.barchart.com/story/news/113979/this-analyst-has-finally-had-enough-of-ai-capex-at-microsoft-should-you-be-done-with-msft-stock-too
- Microsoft says bug causes Copilot to summarize confidential emails — BleepingComputer, 2026-02. https://www.bleepingcomputer.com/news/microsoft/microsoft-says-bug-causes-copilot-to-summarize-confidential-emails/
- Microsoft says months-old bug caused global Microsoft 365 outage — BleepingComputer, 2026-11. https://bleepingcomputer.com/news/microsoft/microsoft-says-months-old-bug-caused-global-microsoft-365-outage
- (title not recorded) — Bloomberg, 2025-03-26. https://www.bloomberg.com/news/articles/2025-03-26/microsoft-abandons-more-data-center-projects-td-cowen-says
- AI Coding Startup Cursor Hits $2 Billion Annual Sales Rate — Bloomberg, 2026-03-02. https://www.bloomberg.com/news/articles/2026-03-02/cursor-recurring-revenue-doubles-in-three-months-to-2-billion
- ChatGPT Wows Office Workers. That's a Problem for Microsoft — Bloomberg, 2025-06-24. https://www.bloomberg.com/news/articles/2025-06-24/chatgpt-vs-copilot-inside-the-openai-and-microsoft-rivalry
- Google Invests in Sakana AI to Boost Gemini's Presence in Japan — Bloomberg, 2026-01-23. https://www.bloomberg.com/news/articles/2026-01-23/google-invests-in-sakana-ai-to-boost-gemini-s-presence-in-japan
- Microsoft Bets $33 Billion on Neoclouds like Nebius to Ease AI Crunch — Bloomberg, 2025-10-02. https://www.bloomberg.com/news/articles/2025-10-02/microsoft-neocloud-deals-a-strategy-for-ai-supply-crunch
- Microsoft to Use OpenAI's Custom Chip Work to Help In-House Effort — Bloomberg, 2025-11-12. https://www.bloomberg.com/news/articles/2025-11-12/microsoft-to-use-openai-s-custom-chip-work-to-help-in-house-effort
- Microsoft Neocloud Deals Cross $60 Billion (Bloomberg Law) — Bloomberg / Bloomberg Law, 2025-11. https://news.bloomberglaw.com/artificial-intelligence/microsoft-neocloud-deals-cross-60-billion-in-ai-spending-frenzy
- FTC Ratchets Up Microsoft Probe, Queries Rivals on Cloud, AI — Bloomberg Law, 2026-12-05 (published February 2026). https://news.bloomberglaw.com/antitrust/ftc-ratchets-up-microsoft-probe-queries-rivals-on-cloud-ai
- (title not recorded) — Boan News, 2025-11. https://m.boannews.com/html/detail.html?idx=140299
- Groupware share and market size — BOXIL Magazine, 2025. https://boxil.jp/mag/a7630/
- GitHub projects India to have over 57.5 million developers by 2030 — Business Standard, 2025-10-28. https://www.business-standard.com/industry/news/github-india-57-million-developers-2030-ai-growth-125102801381_1.html
- Google to open Gemini to all users in Hong Kong — Caixin Global, 2026-03-17. https://www.caixinglobal.com/2026-03-17/google-to-open-gemini-to-all-users-in-hong-kong-102423987.html
- Google slams Microsoft cybersecurity, offers Workspace deal — CIO Dive, 2024-05-20. https://www.ciodive.com/news/google-slams-microsoft-cybersecurity-enterprise-software-cloud/716649/
- Microsoft adds higher-priced Office tier with Copilot as it tries to juice sales with AI — CNBC, 2026-03-09. https://www.cnbc.com/2026/03/09/microsoft-office-365-e7-copilot-ai.html
- OpenAI shakes up partnership with Microsoft, capping revenue share payments — CNBC, 2026-04-27. https://www.cnbc.com/2026/04/27/openai-microsoft-partnership-revenue-cap.html
- Microsoft retires Mesh app, launches immersive spaces for Teams — Computerworld, 2025-12. https://www.computerworld.com/article/4100319/microsoft-retires-mesh-app-launches-immersive-spaces-for-teams.html
- Microsoft struggles to get M365 services back online after widespread outage — Computerworld, 2026-11-13. https://www.computerworld.com/?p=4248253
- AWS and Azure edge closer to EU 'gatekeeper' status — Computing, 2026-06. https://www.computing.co.uk/news/2026/legislation-regulation/aws-azure-edge-closer-gatekeeper-status
- At Ignite 2026, Microsoft makes case to be your work operating system, intelligence layer — Constellation Research, 2026-11-17. https://www.constellationr.com/insights/news/ignite-2026-microsoft-makes-case-be-your-work-operating-system-intelligence-layer
- Google Workspace's generative AI overhaul: Is 'Attend for me' the killer app? — Constellation Research, 2023-08 (search snippet). https://www.constellationr.com/insights/news/google-workspaces-generative-ai-overhaul-attend-me-killer-app
- OpenAI–AMD, CoreWeave, Oracle, NVIDIA deals — Construction Dive, 2025-10. https://www.constructiondive.com/news/openai-amd-gpu-infrastructure-partnership-coreweave-oracle-nvidia/802390/
- What happened to A2A Protocol? — Credal, (date not recorded). https://credal.ai/blog/what-happened-to-a2a-protocol
- Microsoft Q1 earnings: Nadella touts AI consumption — CRN Asia, 2026-10-29. https://www.crnasia.com/news-network/2026/microsoft-q1-earnings-ceo-nadella-touts-ai-consumption-usage-based-billing-growth
- Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too — CX Today, 2026-11-18. https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce
- 'CoSnitch' Attack Tricked Copilot into Mapping Out Architecture — Dark Reading, 2026-08. https://darkreading.com/vulnerabilities-threats/cosnitch-attack-copilot-mapping-out-architecture
- Google Pitches Workspace as Microsoft Email Alternative, Citing CSRB Report — Dark Reading, 2024-05. https://darkreading.com/application-security/google-pitches-workspace-as-more-secure-option-to-microsoft-email-citing-csrb-report
- Researchers detail zero-click Copilot exploit 'EchoLeak' — Dark Reading, 2025-06-11. https://www.darkreading.com/application-security/researchers-detail-zero-click-copilot-exploit-echoleak
- Gemini API computer use generally available — Data Studios, 2026-11 (secondary, L–M). https://www.datastudios.org/post/gemini-api-computer-use-generally-available-interactions-generatecontent
- (title not recorded) — DatacenterDynamics, (date not recorded). https://www.datacenterdynamics.com/en/news/microsoft-to-get-100000-nvidia-gb300s-under-nebius-deal-has-signed-more-than-33bn-in-capacity-agreements-with-neoclouds/
- Microsoft delays production of Maia AI chip to 2026 – report — DatacenterDynamics, 2025-06-27. https://www.datacenterdynamics.com/en/news/microsoft-delays-production-of-maia-100-ai-chip-to-2026-report/
- Microsoft trained MAI-1 on 15,000 Nvidia H100 GPUs (Dataconomy) — Dataconomy (citing Microsoft AI), 2025-08-29. https://dataconomy.com/2025/08/29/microsoft-trained-mai-1-on-15000-nvidia-h100-gpus/
- (title not recorded) — Daum (News1), 2026-05-11. https://v.daum.net/v/20260511184501169
- At Build 2026, Mustafa Suleyman finally revealed Microsoft's AI moves — Digit, 2026-06. https://www.digit.in/features/general/at-build-2026-mustafa-suleyman-finally-revealed-microsofts-ai-moves.html
- Microsoft expects capacity constraints, capex acceleration to continue — Directions on Microsoft, 2026-07-30. https://www.directionsonmicrosoft.com/microsoft-expect-capacity-constraints-capex-acceleration-to-continue/
- (title not recorded) — DoNews, 2026-11. https://www.donews.com/news/detail/1/6774116.html
- Satya Nadella — How Microsoft is preparing for AGI — Dwarkesh Podcast, 2025-11-12. https://www.dwarkesh.com/p/satya-nadella-2
- Microsoft's Copilot+ AI PC plan fizzled, but it still served a purpose — Engadget, 2025-12-05. https://www.engadget.com/computing/laptops/microsofts-copilot-ai-pc-plan-fizzled-but-it-still-served-a-purpose-130000239.html
- Melius Downgrades Microsoft (MSFT) to Hold, Flags AI Capex and Cash Flow Risks — Finviz, 2026-02-09. https://finviz.com/news/305283/melius-downgrades-microsoft-msft-to-hold-flags-ai-capex-and-cash-flow-risks
- Google introduces Gemini agent as a universal AI agent for enterprise work (FoneArena) — FoneArena, 2026-10-08. https://www.fonearena.com/blog/494521/google-gemini-universal-ai-agent-enterprise-work.html
- Microsoft Ignite 2026 — A Promise To Do Better — Forrester, 2026-11-24. https://www.forrester.com/blogs/microsoft-ignite-2026-a-promise-to-do-better/
- The Forrester Wave: AI Platforms, Q3 2026 Is Live: Prepare To Recalibrate — Forrester, 2026-08-10. https://www.forrester.com/blogs/the-forrester-wave-ai-platforms-q3-2026-is-live-prepare-to-recalibrate/
- (title not recorded) — Fortune, 2025-01-30. https://fortune.com/2025/01/30/microsofts-ai-business-has-topped-an-annual-revenue-run-rate-of-13-billion/
- Microsoft debuts Copilot Cowork built with Anthropic's help and E7 software suite — Fortune, 2026-03-09. https://fortune.com/2026/03/09/microsoft-copilot-cowork-ai-agents-anthropic-e7-m365-saas/
- Microsoft cancels leases for AI data centers, analyst says (Fortune) — Fortune / MLQ.ai, 2025-02-24. https://fortune.com/2025/02/24/microsoft-cancels-leases-for-ai-data-centers-analyst-says/
- Gemini Computer Use Reaches GA 388 Days After First Preview — FourWeekMBA, 2026 (secondary, L–M). https://fourweekmba.com/ai-gemini-computer-use-reaches-ga-388-days-after-first-preview/
- Microsoft Q1 FY 2027: Copilot Consumption Expands the AI Business (Futurum) — Futurum, 2026-10-29. https://futurumgroup.com/insights/microsoft-q1-fy-2027-copilot-consumption-expands-the-ai-business/
- S3NS & Sovereignty (Futurum; search excerpt) — Futurum Group, 2026. https://futurumgroup.com/insights/s3ns-sovereignty-can-thales-google-venture-make-ai-sovereignty-work-at-scale/
- S3NS & Sovereignty: Can Thales-Google Venture Make AI Sovereignty Work at Scale? — Futurum Group, 2025-12 (search snippet). https://futurumgroup.com/?p=87308
- Gartner First Take on Microsoft Agent 365 (abstract) — Gartner, 2026-03 (day not recorded). https://www.gartner.com/en/documents/7567237
- Copilot without M365 and more news you didn't hear (but maybe should have) at Microsoft Ignite — GeekWire, 2026-11 (day not recorded). https://geekwire.com/2026/copilot-without-m365-and-more-news-you-didnt-hear-but-maybe-should-have-at-microsoft-ignite
- Microsoft's new Copilot Cowork integrates Anthropic's Claude in rollout of new E7 licensing tier — GeekWire, 2026-03. https://www.geekwire.com/2026/microsofts-new-copilot-cowork-integrates-anthropics-claude-in-rollout-of-new-e7-licensing-tier/
- Google quietly shuts down its browser AI agent, Project Mariner — Gigazine, 2026-05-07. https://gigazine.net/gsc_news/en/20260507-google-shuts-down-project-mariner
- JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
- Microsoft Azure: AI accelerator Maia 200 aims to surpass Google TPU v7 (heise/c't) — heise online / c't, 2026-01-26. https://heise.de/-11152641
- Microsoft sets new timeline for Sentinel transition to Defender portal — Help Net Security, 2026-01-30. https://www.helpnetsecurity.com/2026/01/30/microsoft-transitioning-sentinel-to-defender-timeline/
- KT, MS 협업으로 국내 특화 '시큐어 퍼블릭 클라우드' 출시 — Herald Corp, 2025-11-11. https://www.heraldk.com/article/2025111116092840322
- Microfluidics offers 3x better cooling than cold plates, Microsoft says (HTTP 403; not read) — HPCwire, 2025-09-25. https://www.hpcwire.com/2025/09/25/microfluidics-offers-3x-better-cooling-than-cold-plates-microsoft-says/
- Microsoft announces Thai datacenter region — Hürriyet Daily News, 2024-05. https://www.hurriyetdailynews.com/microsoft-announces-thai-datacenter-region-ai-training-193006
- Gemini benchmark analysis — IEEE Spectrum, 2023-12. https://spectrum.ieee.org/amp/google-gemini-2666582939
- さくらのクラウド ガバメントクラウド正式採択 — Impress Internet Watch, 2026-03. https://internet.watch.impress.co.jp/docs/news/2097089.html
- Azure AI Gateway GA — InfoQ, 2026-11 (day not recorded). https://infoq.com/news/2026/11/azure-ai-gateway-ga/
- Azure Front Door control plane failure — InfoQ, 2025-11-05. https://www.infoq.com/news/2025/11/azure-afd-control-plane-failure
- Recap of Microsoft Ignite 2026: Copilot as the Work OS and Agent Governance — InfoQ, 2026-11-26. https://infoq.com/news/2026/11/microsoft-ignite-2026-recap
- Microsoft's Copilot push irks customers, stirs FTC — InfoWorld, 2026. https://www.infoworld.com/article/4136202/microsofts-copilot-push-irks-customers-stirs-ftc.html
- Morgan Stanley's Q2 CIO survey shows these names are winning the race — Investing.com, 2026-07-16. https://www.investing.com/news/stock-market-news/morgan-stanleys-q2-cio-survey-shows-these-names-are-winning-the-race-4795684
- Government cloud provider counts (column) — issoh, 2026-12-05 (accessed). https://www.issoh.co.jp/md/column/16643
- Azure AI Gateway: differences from API Management, pricing (Japanese) — issoh.co.jp, 2026-11 (day not recorded). https://www.issoh.co.jp/tech/details/20004/
- Commentary on FY27 Azure definition — iTiger, 2026-09. https://www.itiger.com/news/1165030464
- Japan Government Cloud provider counts — ITmedia, 2026-06-17. https://www.itmedia.co.jp/business/articles/2606/17/news021.html
- Microsoft 365 outage: Company exec lifts lid on the 'cascading failure' that caused lengthy disruption — ITPro, 2026-11-16. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption
- Microsoft pats itself on the back over European commitments — ITPro, 2026-04. https://www.itpro.com/software/microsoft/microsoft-pats-itself-on-the-back-over-european-commitments
- Microsoft builds Maia 300 for inference (Jon Peddie Research) — Jon Peddie Research, 2026-10. https://www.jonpeddie.com/news/microsoft-builds-maia-300-for-inference/
- Google ships Gemini 4 Live and Live Translate — KnowFlowHub, 2026-12-04. https://www.knowflowhub.com/en/content/news/2026-12-04/gemini-4-live-2026-12-03
- Google Cloud reports MLPerf v6.1 training results for Ironwood TPUs and Grace Blackwell GPUs — LavX News, 2026-11. https://news.lavx.hu/article/google-cloud-reports-mlperf-v6-1-training-results-for-ironwood-tpus-and-grace-blackwell-gpus
- (title not recorded) — Le Monde Informatique, 2026-10-19. https://www.lemondeinformatique.fr/donnees-ia/2026-10-19-microsoft-muscle-ses-modeles-ia-avec-mai-base-2
- S3NS : dernière ligne droite avant la qualification SecNumCloud — Le Monde Informatique, 2025-04-30. https://www.lemondeinformatique.fr/actualites/lire-s3ns-derniere-ligne-droite-avant-la-qualification-secnumcloud-96744.html
- NVIDIA and Microsoft Expand Azure Vera Rubin and Foundry Offerings — Let's Data Science, 2026-11-19. https://letsdatascience.com/news/nvidia-and-microsoft-expand-azure-vera-rubin-and-foundry-off-8f6764af
- 'Reprompt' attack lets attackers steal data from Microsoft Copilot — Malwarebytes, 2026-01-15. https://www.malwarebytes.com/blog/news/2026/01/reprompt-attack-lets-attackers-steal-data-from-microsoft-copilot
- (title not recorded) — MediaPost, 2026-10. https://www.mediapost.com/publications/article/419080/microsoft-generated-10b-in-revenue-from-openai.html
- 2026: The State of Enterprise AI — Menlo Ventures, 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
- Microsoft is renting less AI capacity, and the neoclouds that built on its contracts are exposed — MLQ.ai, 2026-11-07. https://mlq.ai/news/microsoft-is-renting-less-ai-capacity-and-the-neoclouds-that-built-on-its-contracts-are-exposed/
- The State of Enterprise AI: Budgets Are Growing and Platform Lineups Remain in Flux — Morning Consult, 2026-08-03. https://morningconsult.com/articles/state-of-enterprise-ai
- Microsoft pulled back: buying opportunity or warning? — Motley Fool, 2026-04-08. https://www.fool.com/investing/2026/04/08/microsoft-pulled-back-buying-opportunity-or-warnin
- 국가 AI컴퓨팅센터 민간참여자로 '삼성SDS 컨소시엄' 확정 — MTN, 2026-05-11. https://news.mtn.co.kr/news-detail/2026051116505976891
- Microsoft reports Azure capacity delays as demand outpaces supply — Neoteo, 2026-10-29. https://www.neoteo.com/en/microsoft-reports-azure-capacity-delays-as-demand-outpaces-supply
- GSA, Google reach agreement on Gemini availability and pricing — Nextgov, 2025-08. https://www.nextgov.com/acquisition/2025/08/gsa-google-reach-agreement-gemini-availability-and-pricing/407586/
- Copilot+ laptops arrived in force at CES 2026 just as Windows left NPUs behind — PCWorld, 2026-01-15. https://www.pcworld.com/article/3028591/copilot-laptops-arrived-in-force-at-ces-2026-just-as-windows-left-npus-behind.html
- Microsoft adds Microsoft 365 Premium, cuts Copilot Pro — PCWorld, 2025-10-01. https://www.pcworld.com/article/2925962/microsoft-adds-microsoft-365-premium-cuts-copilot-pro.html
- Microsoft is force-installing M365 Copilot again after a brief pause — PCWorld, 2026. https://pcworld.com/article/3160796/microsoft-is-force-installing-m365-copilot-again-after-a-brief-pause.html
- Microsoft cancels Claude Code licences after engineers use it too much — People Matters, 2026-12-05. https://www.peoplematters.in/news/ai-and-emerging-tech/microsoft-cancels-claude-code-licences-after-engineers-use-it-too-much-49918
- Google is shutting down its AI coding tool (ProPakistani; search excerpt) — ProPakistani, 2026-11-02. https://propakistani.pk/2026/11/02/google-is-shutting-down-its-ai-coding-tool/
- Google Withdraws EU Antitrust Complaint Targeting Microsoft's Cloud Business — PYMNTS (citing WSJ), 2025-11-28. https://www.pymnts.com/antitrust/2025/google-withdraws-european-union-antitrust-complaint-targeting-microsoft-cloud-business/
- Microsoft Ignite 2026: Nadella makes the case (RCPmag) — RCPmag, 2026-11-17. https://rcpmag.com/articles/2026/11/17/microsoft-ignite-2026-nadella-makes-the-case.aspx
- Microsoft adds Anthropic Claude Fable 5 — Redmondmag, 2026-06. https://redmondmag.com/blogs/redmond-dispatch/2026/06/microsoft-adds-anthropic-claude-fable-5.aspx
- Microsoft revenue jumps as Azure and AI demand fuel growth (Redmondmag) — Redmondmag, 2026-10-30. https://redmondmag.com/articles/2026/10/30/microsoft-revenue-jumps-as-azure-and-ai-demand--fuel-growth.aspx
- Microsoft declares "Code Red" after historic outage, internal memos show — Reuters, 2026-11-24. https://www.reuters.com/business/microsoft-declares-code-red-after-historic-outage-internal-memos-show-2026-11-24/
- Microsoft declares 'Code Red' after historic outage, internal memos show — Reuters via BNN Bloomberg, 2026-11-24. https://www.bnnbloomberg.ca/business/company-news/2026/11/24/microsoft-declares-code-red-after-historic-outage-internal-memos-show-reuters-exclusive/
- Nadella once again makes the case for Copilot as the OS for work — Reworked, 2026-11-20. https://www.reworked.co/digital-workplace/microsoft-ignite-nadella-once-again-makes-the-case-for-copilot-as-the-os-for-work/
- EchoLeak AI attack enabled theft of sensitive data via Microsoft 365 Copilot — SecurityWeek, 2025-06-11. https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/
- ToolShell attacks hit 400+ SharePoint servers, US government victims named — SecurityWeek, 2025-07-24. https://www.securityweek.com/toolshell-attacks-hit-400-sharepoint-servers-us-government-victims-named/
- Google CEO says 75% of company's new code is AI-generated — Semafor, 2026-04-24. https://www.semafor.com/article/04/24/2026/google-ceo-says-75-of-companys-new-code-is-ai-generated
- The Iron(wood) Throne: Google's TPU Stakes Its Claim on Inference — SemiAnalysis, 2026-11-05. https://newsletter.semianalysis.com/p/tpu-strikes-the-king
- M365 E7 is here! — SHI, 2026 (day not recorded). https://blog.shi.com/business-of-it/software-licensing/m365-e7/
- Amazon to invest $35B in India by 2030 (mentions Google's $15B India AI hub) — SiliconANGLE, 2025-12-10. https://siliconangle.com/2025/12/10/amazon-invest-35b-india-2030-focus-ai-logistics/
- Google drops EU antitrust complaint against Microsoft amid cloud probe — SiliconANGLE, 2025-11-28. https://siliconangle.com/2025/11/28/google-drops-eu-antitrust-complaint-microsoft-amid-cloud-probe/
- Microsoft offers overseas transfers to China-based cloud and AI staff amid geopolitical tensions — SiliconANGLE, 2024-05-16. https://siliconangle.com/2024/05/16/microsoft-offers-overseas-transfers-china-based-cloud-ai-staff-amid-geopolitical-tensions/
- CMA consults on designating Microsoft with SMS under DMCC Act — Society for Computers and Law, 2026-10-28. https://www.scl.org/cma-consults-on-designating-microsoft-with-sms-under-dmcc-act/
- Microsoft maintains AI services in Hong Kong, as OpenAI curbs API access from China — South China Morning Post, 2024-07. https://www.scmp.com/tech/big-tech/article/3268233/microsoft-maintains-ai-services-hong-kong-openai-curbs-api-access-china
- Google Elmina data centre is now live — SoyaCincau, 2026-11-04. https://soyacincau.com/2026/11/04/google-elmina-data-centre-live-puncak-alam-serendah-port-dickson/amp/
- Cloud Market Growth Rate Surges to Well Over 50% per Year; Q3 Revenues Reach $168 Billion — Synergy Research Group, 2026-10-29. https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion
- Microsoft brings Recall feature to Europe — TechCentral.ie, 2025-07-30. https://www.techcentral.ie/microsoft-brings-recall-feature-to-europe/
- Cursor has reportedly surpassed $2B in annualized revenue — TechCrunch, 2026-03-02. https://techcrunch.com/2026/03/02/cursor-has-reportedly-surpassed-2b-in-annualized-revenue
- Google launches Antigravity 2.0 with an updated desktop app and CLI tool — TechCrunch, 2026-05-19. https://techcrunch.com/2026/05/19/google-launches-antigravity-2-0-with-an-updated-desktop-app-and-cli-tool/
- Google ramps up its AI-in-the-workplace ambitions with Gemini Enterprise — TechCrunch, 2025-10-09. https://techcrunch.com/2025/10/09/google-ramps-up-its-ai-in-the-workplace-ambitions-with-gemini-enterprise
- Google rolls out Project Mariner, its web-browsing AI agent — TechCrunch, 2025-05-20. https://techcrunch.com/2025/05/20/google-rolls-out-project-mariner-its-web-browsing-ai-agent/
- Google's best Gemini demo was faked — TechCrunch, 2023-12-07. https://techcrunch.com/2023/12/07/googles-best-gemini-demo-was-faked/
- Google's Duet AI becomes a meeting assistant, doc summarizer and chat companion — TechCrunch, 2023-08-29. https://techcrunch.com/2023/08/29/googles-duet-ai-becomes-a-meeting-assistant-doc-summarizer-and-chat-companion
- Google, Microsoft say Chinese hackers are exploiting SharePoint zero-day — TechCrunch, 2025-07-22. https://techcrunch.com/2025/07/22/google-microsoft-say-chinese-hackers-are-exploiting-sharepoint-zero-day
- Indian AI lab Sarvam's new models are a major bet on the viability of open-source AI — TechCrunch, 2026-02-18. https://techcrunch.com/2026/02/18/indian-ai-lab-sarvams-new-models-are-a-major-bet-on-the-viability-of-open-source-ai/
- Microsoft is no longer OpenAI's exclusive cloud provider — TechCrunch, 2025-01-21. https://techcrunch.com/2025/01/21/microsoft-is-no-longer-openais-exclusive-cloud-provider
- Microsoft settles with European cloud trade body over antitrust complaints — TechCrunch, 2024-07-10. https://techcrunch.com/2024/07/10/microsoft-settles-with-european-cloud-trade-body-over-antitrust-complaints
- Microsoft slips unscathed through EU competition probe after promising to unbundle Teams — TechCrunch, 2025-09-12. https://techcrunch.com/2025/09/12/microsoft-slips-unscathed-through-eu-competition-probe-after-promising-to-unbundle-teams
- Microsoft takes on AI rivals with three new foundational models — TechCrunch, 2026-04-02. https://techcrunch.com/2026/04/02/microsoft-takes-on-ai-rivals-with-three-new-foundational-models/
- Microsoft's plan to fix its chip problem is partly to let OpenAI do the heavy lifting — TechCrunch, 2025-11-13. https://techcrunch.com/2025/11/13/microsofts-plan-to-fix-its-chip-problem-is-partly-to-let-openai-do-the-heavy-lifting
- New in-house chips round out Microsoft's portfolio (TechCrunch) — TechCrunch, 2024-11-19. https://techcrunch.com/2024/11/19/new-in-house-chips-round-out-microsofts-portfolio
- Gartner: Microsoft Copilot hype offset by ROI and readiness realities — Techpartner.news, 2025-06-26. https://www.techpartner.news/news/gartner-microsoft-copilot-hype-offset-by-roi-and-readiness%20realities-618118
- ChatGPT reigns sovereign in the AI chatbot market share as Microsoft Copilot catches up on Perplexity — TechRadar, 2026. https://www.techradar.com/pro/chatgpt-reigns-sovereign-in-the-ai-chatbot-market-share-as-microsoft-copilot-catches-up-on-perplexity
- Google kills off Jules, its AI coding agent — TechRadar, 2026-11-02. https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to
- Google Cloud Launches Free Multicloud Transfers Amid EU Data Act — TechRepublic, 2025-09. https://www.techrepublic.com/article/news-google-cloud-free-multicloud-transfers-eu-data-act/
- (title not recorded) — The Decoder, 2025-06. https://the-decoder.com/microsofts-ai-chip-braga-is-delayed-gap-to-nvidia-is-growing/
- GitHub launches Copilot Fusion as agents start 40% of pull requests — The Next Web, 2026-10-28. https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents
- Microsoft 365 Copilot SearchLeak: one-click data exfiltration — The Next Web, 2026-06-15. https://thenextweb.com/news/microsoft-365-copilot-searchleak-one-click-data-exfiltration
- Microsoft made $10bn from OpenAI last quarter, 11% of its revenue — The Next Web, 2026-10-29. https://thenextweb.com/news/microsoft-openai-revenue-10bn-quarter
- AI tooling for software engineers in 2026 — The Pragmatic Engineer, 2026-02. https://newsletter.pragmaticengineer.com/p/ai-tooling-2026
- After Copilot trial, government staff rated Microsoft's AI less useful than expected — The Register, 2025-02-12. https://www.theregister.com/2025/02/12/australian_treasury_copilot_pilot_assessment
- Big clouds scramble as EU Data Act brings new data transfer rules — The Register, 2025-09-10. https://www.theregister.com/2025/09/10/big_clouds_scramble_over_eu/
- Bye-bye Gemini CLI: Google nudges devs toward Antigravity — The Register, 2026-05-20. https://www.theregister.com/ai-ml/2026/05/20/bye-bye-gemini-cli-google-nudges-devs-toward-antigravity/5243605
- Copilot spills the beans, summarizing emails it's not supposed to read — The Register, 2026-02-18. https://www.theregister.com/2026/02/18/microsoft_copilot_data_loss_prevention/
- EU cloud gang wins Microsoft concessions, but fair software licensing group brands them 'stalling tactic' — The Register, 2025-07-18. https://www.theregister.com/2025/07/18/cispe_microsoft_concessions/
- GitHub Copilot users threaten exit as metered billing kicks in — The Register, 2026-06-02. https://www.theregister.com/ai-and-ml/2026/06/02/github-copilot-users-threaten-exit-as-metered-billing-kicks-in/5249826
- Maia 300 analysis — The Register, 2026-10-13. https://www.theregister.com/a/5302802
- Microsoft 365 pauses Copilot creep after admins cry foul — The Register, 2026-03-18. https://www.theregister.com/2026/03/18/automatic_deployment_copilot/
- Microsoft adds export option to Windows Recall in Europe — The Register, 2025-06-16. https://www.theregister.com/2025/06/16/microsoft_snapshot_export_recall/
- Microsoft and OpenAI's open relationship is now official — The Register, 2026-04-27. https://www.theregister.com/2026/04/27/microsofts_and_openai_change_relationship/
- Microsoft apologizes for not explaining cheaper no-AI M365 plans — The Register, 2025-11-06. https://www.theregister.com/2025/11/06/microsoft_copilot_m365_apology/
- Microsoft asks some China staff to relocate — The Register, 2024-05-17. https://www.theregister.com/2024/05/17/microsoft_china_staff_relocate/
- Microsoft blames monster email outage on software defect introduced in July fix — The Register, 2026-11-16. https://www.theregister.com/saas/2026/11/16/microsoft-blames-monster-email-outage-on-software-defect-introduced-in-july-fix/5310026
- Microsoft blows deadline for special Azure for EU hosters — The Register, 2025-05-16. https://www.theregister.com/2025/05/16/cispe_and_microsoft_abandon_dreams/
- Microsoft mops up Mesh after another metaverse misfire — The Register, 2025-12-02. https://www.theregister.com/2025/12/02/microsoft_mesh_axed/
- Microsoft offers EU cloud providers fresh commercial terms, staves off risk of litigation — The Register, 2025-07-11. https://www.theregister.com/2025/07/11/microsoft_offers_eu_cloud_providers/
- Microsoft outage gives customers a crash course in dependence on Redmond — The Register, 2026-11-13. https://www.theregister.com/saas/2026/11/13/microsoft-outage-gives-customers-a-crash-course-in-dependence-on-redmond/5309805
- Satya sorry for SaaS-y snafu, look over there, more AI — The Register, 2026-11-17. https://www.theregister.com/ai-and-ml/2026/11/17/satya-sorry-for-saas-y-snafu-look-over-there,more-ai/5310594
- UK government trial of M365 Copilot finds no clear productivity boost — The Register, 2025-09-04. https://www.theregister.com/2025/09/04/m365_copilot_uk_government
- What will UK government workers do with an extra 26 minutes a day? — The Register, 2025-06-03. https://www.theregister.com/2025/06/03/uk_government_study_ai_time_savings
- Microsoft investors sweat cloud giant's OpenAI exposure — The Register (Tobias Mann), 2026-01-29. https://www.theregister.com/2026/01/29/microsoft_earnings_q2_2026/
- Google ditches EU antitrust complaint about Microsoft cloud amid EU probe — The Star (Reuters), 2025-11-28. https://www.thestar.com.my/tech/tech-news/2025/11/28/google-ditches-eu-antitrust-complaint-about-microsoft-cloud-amid-eu-probe
- Microsoft's next-gen AI chip production delayed to 2026, The Information reports — The Star (Reuters), 2025-06-27. https://www.thestar.com.my/tech/tech-news/2025/06/27/microsoft039s-next-gen-ai-chip-production-delayed-to-2026-the-information-reports
- Microsoft AI announces humanist superintelligence team — The Verge, 2025-11-06. https://www.theverge.com/news/815619/microsoft-ai-humanist-superintelligence
- Microsoft in-house AI models launch (MAI-Voice-1, MAI-1-preview) — The Verge, 2025-08-28. https://www.theverge.com/news/767809/microsoft-in-house-ai-models-launch-openai
- Google killed the Chromebook; its replacement turns your cursor into an AI agent — TheNextWeb, 2026-05. https://thenextweb.com/news/google-killed-the-chromebook-its-replacement-turns-your-cursor-into-an-ai-agent
- Google-backed agentic A2A protocol gets a new home (Axios; search excerpt) — third party, 2026-08-17. https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards
- Microsoft Azure Front Door outage analysis, October 29, 2025 — ThousandEyes, 2025-10. https://www.thousandeyes.com/blog/microsoft-azure-front-door-outage-analysis-october-29-2025
- Ignite 2026: Agents Are Still Coming to Windows 11 — Thurrott, 2026-11-17. https://www.thurrott.com/?p=343991
- Ignite 2026: Microsoft Copilot SDK 2.0 is Now Available — Thurrott.com, 2026-11-17. https://www.thurrott.com/dev/344006/ignite-2026-microsoft-copilot-sdk-2-0-is-now-available
- Android head says 'we're going to be combining ChromeOS and Android into a single platform' — Tom's Guide, 2025-07. https://www.tomsguide.com/computing/chromebooks/googles-combining-chrome-os-and-android-and-its-the-smartest-move-its-made-in-years
- (title not recorded) — Tom's Hardware, 2026-06. https://www.tomshardware.com/tech-industry/artificial-intelligence/github-copilot-customers-suffer-from-sticker-shock-as-microsoft-switches-to-usage-based-pricing-customers-report-up-to-100-fold-price-hikes
- Microsoft Azure China offers Chinese businesses a loophole to OpenAI's departure — Tom's Hardware, 2024. https://www.tomshardware.com/tech-industry/artificial-intelligence/microsoft-azure-china-offers-chinese-businesses-a-loophole-to-openais-departure
- Microsoft's own AI chip delayed six months in major setback — Tom's Hardware, 2025-06-27. https://www.tomshardware.com/tech-industry/semiconductors/microsofts-own-ai-chip-delayed-six-months-in-major-setback-in-house-chip-now-reportedly-expected-in-2026-but-wont-hold-a-candle-to-nvidia-blackwell
- OpenAI has committed to spending $1.15 trillion on hardware and cloud infrastructure 2025–2035 — Tomasz Tunguz, 2026-12-05 (published 2025; estimate). https://tomtunguz.com/openai-hardware-spending-2025-2035/
- Google Marks First 4-TPU Year with 8tx and 8i Max — TrendForce, 2026-11-10. https://www.trendforce.com/news/2026/11/10/news-google-marks-first-ever-4-tpu-year-with-8tx-and-8i-max-as-8i-max-doubles-hbm-bandwidth-to-tackle-memory-wall/
- Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
- GitHub makes Copilot Fusion generally available at Universe 2026 — Unite.AI, 2026-10 (day not recorded). https://www.unite.ai/github-makes-copilot-fusion-generally-available-at-universe-2026/
- Microsoft brings fourth India cloud region online in Hyderabad (Unite.AI) — Unite.AI, 2026-08. https://www.unite.ai/microsoft-brings-fourth-india-cloud-region-online-in-hyderabad/
- Copilot billing shock hits developers — Visual Studio Magazine, 2026-06-04. https://visualstudiomagazine.com/articles/2026/06/04/copilot-billing-shock-hits-developers.aspx
- Microsoft again named a Leader in AI application development platforms research — Visual Studio Magazine, 2025-12-18. https://visualstudiomagazine.com/articles/2025/12/18/microsoft-again-named-a-leader-in-ai-application-development-platforms-research.aspx
- Microsoft brings GitHub Copilot, Foundry and databases into Sovereign Private Cloud — Visual Studio Magazine, 2026-10-28. https://visualstudiomagazine.com/articles/2026/10/28/microsoft-brings-github-copilot-foundry-and-databases-into-sovereign-private-cloud.aspx
- Microsoft Fairwater AI datacenter goes live early, powered by NVIDIA Blackwell GPUs — Wccftech, 2026-04. https://wccftech.com/microsoft-fairwater-ai-datacenter-live-early-100s-1000s-of-nvidia-blackwell-gpus/
- Microsoft's in-house AI chip delayed — Wccftech, 2025-07. https://wccftech.com/microsofts-in-house-ai-chip-delayed-as-firm-worried-about-losing-to-nvidia-in-competitiveness/
- グループウェア、「Microsoftシリーズ」「サイボウズOffice」「Google Workspace」がシェア上位に【PIGNUS調べ】 — Web担当者Forum, 2024-07-15. https://webtan.impress.co.jp/n/2024/07/15/47329
- (title not recorded) — Windows Central, (date not recorded). https://www.windowscentral.com/artificial-intelligence/microsoft-copilot/microsoft-begins-unified-copilot-app-rollout-reveals-major-plan-to-merge-copilot-and-microsoft-365-copilot-across-all-platforms-along-with-updated-branding
- Microsoft 365 is paywalling most of Copilot in Office apps — Windows Central, 2026-12-05. https://www.windowscentral.com/microsoft/microsoft-office/microsoft-365-is-paywalling-most-of-copilot-in-office-apps-whats-changing
- Windows Recall general availability — Windows Central, 2025-04-25. https://www.windowscentral.com/software-apps/windows-11/windows-recall-general-availability-2025-copilot
- Is Microsoft losing the AI race? Copilot web is still stuck at 1% market share — Windows Latest, 2026-01-09. https://www.windowslatest.com/2026/01/09/is-microsoft-losing-the-ai-race-copilot-web-is-still-stuck-at-1-market-share-we-dont-know-how-popular-it-is-on-windows-11
- Anthropic's Claude Fable 5.2 and Mythos 5.2 AI Models Are Now Available in Microsoft Foundry — Windows Report, 2026-11 (day not recorded). https://windowsreport.com/?p=1515323

### Developer community and reference (19)

- AKS Newsletter, October 2026 — AKS Newsletter, 2026-10 (day not recorded). https://buttondown.com/aksnewsletter/archive/aks-newsletter-october-2026/
- Hacker News search API (stories after 2026-11-10 with more than 60 points) — Algolia (Hacker News), 2026-12-05 (accessed). https://hn.algolia.com/api/v1/search
- MAI Code 2 is 96% of Opus 5.5, but 5% is a promo price — Botmonster, 2026-11-30. https://botmonster.com/ai/mai-code-2-is-96-of-opus-5-5-but-5-is-a-promo-price/
- Community index of Ignite 2026 items — GitHub (community repository), 2026-12-05 (accessed). https://github.com/matthansen0/matts-ignite-2026-list
- Google Vertex not suitable for small production workloads in practice: error 429 resources exhausted — Google Developer forums, 2026. https://discuss.google.dev/t/google-vertex-not-suitable-for-small-production-workloads-in-practice-error-429-resources-exhausted/332643
- (title not recorded) — Hacker News, (date not recorded). https://news.ycombinator.com/item?id=50471731
- (title not recorded) — Hacker News, (date not recorded). https://news.ycombinator.com/item?id=50509411
- (title not recorded) — Hacker News, (date not recorded). https://news.ycombinator.com/item?id=50547980
- (title not recorded) — Hacker News, (date not recorded). https://news.ycombinator.com/item?id=50558533
- (title not recorded) — Hacker News, 2026-11-23. https://news.ycombinator.com/item?id=50620349
- (title not recorded) — Hacker News, (date not recorded). https://news.ycombinator.com/item?id=50631157
- Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
- MAI Code 2 and Code 2 Flash (discussion) — Hacker News, 2026-11-17. https://news.ycombinator.com/item?id=50535885
- Seven new models at scalable price-performance (discussion) — Hacker News, 2026-11-18. https://news.ycombinator.com/item?id=50548021
- Microsoft Ignite Announcements Nov 2026 — SQLServerCentral, 2026-12-01. https://www.sqlservercentral.com/?p=5107146
- (title not recorded) (not read) — TechStackups, (date not recorded). https://techstackups.com/articles/google-workspace-ai-agents-mcp/
- Microsoft is OpenAI's China reseller (citing Bloomberg) — Verse Studio, 2026-06-21. https://buttondown.com/versestudio/archive/microsoft-is-openai-s-china-reseller/
- Microsoft AI — Wikipedia, 2026-12-05 (accessed). https://en.wikipedia.org/wiki/Microsoft_AI
- Azure Blob Storage Turbo preview adds SSD performance for AI and analytics — WindowsForum, 2026-11 (day not recorded). https://windowsforum.com/news/azure-blob-storage-turbo-preview-adds-ssd-performance-for-ai-and-analytics.452895/

## 5. Stale or single-source material claims

### 5.1 Stale sources

A source is stale when it is dated before 2025-06-05, unless the point it supports is historical. 99 URLs in the register are stale by date. 88 of them are cited in a deliverable: 77 in 04, 11 in 13, 2 each in 05 and 11, and 1 each in 02, 07 and 12. Deliverables 03, 06, 08 and 09 cite none. By group, the 88 are 45 Microsoft primary, 18 press, 17 Google primary, 4 government, 3 filings and 1 other vendor.

**Historical by design.** 74 of 04's stale sources are cited by 04 alone: 4 from 2021, 3 from 2022, 17 from 2023, 31 from 2024 and 19 from 2025. They are the promise side of the delivery ledger. Each records what a company said and when, which is exactly what the ledger audits. The delivery side of each entry uses sources from 2026. Some promise URLs from 2021–2024 come from known publication paths and were not re-fetched (research gap LM 1). The capacity statement from the January 2025 earnings call is a paraphrase (LM 2).

The table lists the stale sources that carry current or material weight, and why each was still used.

| Source | Cited in | What it supports | Why it was still used |
|---|---|---|---|
| Evaluation of a trial of generative AI (Copilot) in The Treasury — Australian Treasury, 2025-02-11 | 05, 12, 13 | Break-even at 13 minutes saved a week; one of four public evaluations on the value side of W3 | Only four public evaluations of Microsoft 365 Copilot exist, and no newer one was found. 12 states that all four predate agents (M-07) |
| Evaluation of the whole-of-government trial of Microsoft 365 Copilot — Digital Transformation Agency, 2024-10-23 | 13 | Australian public-sector experience with Copilot | The only whole-of-government trial in JAPAC. It is used as a baseline, not as current adoption |
| Microsoft 365 Copilot Experiment: Cross-Government Findings Report — GOV.UK, 2025-06-02 | 02, 04 | UK government time savings | Three days past the cutoff. It is paired with the newer DWP and HMRC evaluations |
| Google Workspace enables the future of AI-powered work for every business — Google Workspace blog, 2025-01-15 | 04, 05, 07, 11 | Gemini bundled into Workspace, with the price rise | A historical price event. The current prices come from 2026 price pages |
| PIGNUS groupware survey — Web担当者Forum, 2024-07-15 | 13 | Microsoft first and Workspace third in Japanese groupware; about 7–9% for Workspace | Paired with the BOXIL survey of 2025-06. No newer Japanese share data was found (JP 2). Not flagged as stale in 13 (Q-16) |
| Microsoft Azure China offers Chinese businesses a loophole to OpenAI's departure — Tom's Hardware, 2024 | 13 | Azure OpenAI through 21Vianet | Microsoft Learn has no model list for 21Vianet regions (JP 6). The point is open (question I-11) |
| Microsoft maintains AI services in Hong Kong, as OpenAI curbs API access from China — South China Morning Post, 2024-07 | 13 | Azure OpenAI for Hong Kong customers | No newer source found. Current-state use without a stale flag (Q-16) |
| Microsoft asks some China staff to relocate — The Register, 2024-05-17 | 13 | Microsoft's China staffing | Context only. Later changes were not verified (JP 6) |
| Microsoft announces Thai datacenter region — Hürriyet Daily News, 2024-05 | 13 | The date Microsoft first promised a Thai region | Historical: the promise date |
| KT Corporation and Microsoft take 'giant step' to accelerate AI innovation in Korea — Microsoft Source Asia, 2024-09-28 | 13 | KT's alignment with Microsoft (MSFT-CLAIM) | The terms of the partnership come from the announcement. A newer source is cited beside it |
| Bringing our first cloud region to Aotearoa New Zealand — Google NZ blog, 2022-08-09 | 13 | Auckland announced in 2022 with no date | Historical. That the region is still not live is inferred from Google's region list |
| Microsoft opens its first cloud region in Indonesia — Microsoft Source Asia, 2025-05-27; Microsoft's commitment to supporting cloud infrastructure demand in Asia — Azure Blog, 2025-05 | 13 | Indonesia region launch; Asian infrastructure pledges | Days before the cutoff. A launch is a historical fact |
| Microsoft blows deadline for special Azure for EU hosters — The Register, 2025-05-16 | 04, 11 | A missed Microsoft commitment to European cloud providers | Historical. The ledger keeps CISPE as MISSED-EXPLICIT (R-38) |

### 5.2 Single-source material claims

These claims carry weight in a conclusion but rest on one source, or on one chain of sources. Each is labeled at M or L where it is used.

| Claim | Where it carries weight | Source situation | Why it was still used |
|---|---|---|---|
| GPT-6.2 is GA on Foundry in 28 regions | 02 to 04, 06 to 09, 12, 13 | The keynote, through a community recap [1], and InfoQ [2]. No Microsoft post or region list. The Azure pricing page lists the model [3] | The price page proves commercial availability. GA is written "per the keynote and InfoQ" (FACT, M) (R-01) |
| Contact Center Intelligence and the day-2 partner signings | 02, 03, 06 to 08, 11 to 13 | CX Today alone [18] | The only report. Excluded from the W4 cost model (M-11) |
| A revenue-share cap of 20% in the amended Microsoft–OpenAI agreement | 05, 11 | One unnamed source reported by CNBC [15] | 05 uses a range of 10–20% to allow for the cap (M-35). No conclusion rests on the exact percentage |
| Copilot used in 73% of firms with 5,000 or more staff; single-platform shares | 02, 03, 05 to 09, 11, 13 | One survey: Morning Consult [20] | No second survey with primary-platform data by company size (05-G). 09 asks for a 30-day check against internal data |
| Enterprise model-spend shares, including the 86% and 64% of spend each company can reach | 03, 05 to 08, 13 | Menlo Ventures [19], an Anthropic investor, fielded before Gemini 4 | Stated with its conflict of interest |
| Claude Sonnet 5.5 costs more per task on Google than on Azure | 03, 05, 09, 11, 12 | Artificial Analysis provider pages [25][26], one harness | The only like-for-like measurement. Used as a sensitivity only, never in a base case (M-16) |
| MAI Code 2 at about 10% of Opus 5.5 per task at list; pass rate 8 of 20 | 02 to 05, 07, 11 to 13 | One developer's replay test (Botmonster) [16] and a provisional Arena result (AlphaSignal) [17] | No independent benchmark exists (IN 9). Labeled INDEPENDENT, M |
| Microsoft declared a "Code Red" after the November outage | 02 to 05, 07, 09, 12, 13 | One Reuters report [22], read through BNN Bloomberg's syndication [23] | Reported by a reliable outlet; the memos were not seen. INDEPENDENT, M |
| Microsoft is renting less neocloud capacity | 03, 05, 07, 11 | One Bloomberg article of 2026-11-05, read through summaries (SI 8) | Used at M or L, beside Microsoft's own capacity statements |
| A Google budget alert fired 10 hours late on a $76K bill | 03, 05 to 07, 09, 13 | One Hacker News post [21] | A single user report. The labels differ between files (Q-04) |
| Gemini 3.8 Live at about $0.84 a conversation hour | 03, 06, 08, 12 | Artificial Analysis's speech-to-speech page [27] | No list price per hour exists. The workbook range is $0.50 to $1.70 (doc 12 item 10) |
| CX Agent Studio at $0.45 a session | 12 | A search excerpt of a page rendered in JavaScript | Used as an ASSUMPTION, L. It is the packaged-route sensitivity, not the base case |
| Copilot Business moves to usage billing by default through CSP, with a 4,000-credit cap | 04, 05, 11, 13 | The research did not tie it to a licensing page. 05 and 11 cite the Copilot Credits Guide for the row that contains it; 13 cites UC Today [24] | 02 leaves it out (02 OQ 3). The others use it at M or as "reported" (Q-06) |
| Computer Use in the Gemini API became GA on 2026-10-30 | 02 to 04 | Secondary reports; blog.google was rate-limited | Kept with an open re-check (04 §8 14) |
| Jules shuts down on 2026-12-31 | 03 to 09, 13 | Reports differ: 2026 or 2027 (GP 8) | Used at M with the earlier date, which is the cautious reading for Google |
| Cursor's revenue above $2B | 02, 03, 05 to 09, 11, 13 | One report. A later figure of more than $4B was not read in a primary source (IN 14) | The lower, better-sourced figure was used |
| Microsoft's efficiency figures for Maia | 02 to 05, 07, 08, 11 | Microsoft only. Maia has never appeared in MLPerf or on InferenceX (SI 1) | Labeled MSFT-CLAIM. No conclusion treats Maia as proven |

## 6. Assumptions register

### 6.1 How assumptions were counted

The study has 179 explicit assumptions.

- **Workbook assumptions: 127.** The workbook `public/ignite-2026/workload-cost-models.xlsx` has 156 inputs on its Assumptions sheet. 101 are labeled ESTIMATE and 26 ASSUMPTION. They are listed by workload in section 6.3. The other 29 inputs are evidence, not assumptions: 10 FACT, 18 INDEPENDENT and 1 MSFT-CLAIM. They are listed in section 6.4 because the ratios depend on them too. The workbook was read and not changed.
- **Model and method assumptions: 52.** These are stated in the deliverables' text: doc 12's method and its list of prices that had to be assumed, the ledger's scoring rules in 04, the $100 model in 05, the estimates in 11, and the figures in 02, 03, 06 and 13 that rest on a choice. They are listed in section 6.2.

**What "sensitive" means.** "Conclusions sensitive to it" names the deliverable conclusions that change when the assumption moves across its range. The figures come from the sensitivity tables in 12, which state ratios as Microsoft cost divided by Google cost. A ratio above 1.00x means Microsoft costs more. **Swing** marks an assumption whose tested range moves a workload to parity or past it, or changes the cheaper side. "Not tested in 12" means the workbook has the input but 12 reports no sensitivity for it. Such an input changes the size of a bill. Where it is priced the same on both sides, it moves the ratio little.

### 6.2 Model and method assumptions

| ID | Assumption | Value and range | Basis | Conclusions sensitive to it |
|---|---|---|---|---|
| M-01 | Success rates are equal on both sides when the same model runs on both | W1 90%, W2 merge 60%, W3 acceptance 70%, W4 containment 45%, W6 straight-through 85%, W7 85%, W8 acceptance 75%; ranges in the workbook | No public like-for-like success data. Different-model cases scale by AA cost per task instead (doc 12 item 30) | Every per-success ratio in 12. **Swing** for W4 and W6 totals: Google's W4 lead equals 1.9 points of containment, and its W6 lead equals 0.009 points of straight-through processing |
| M-02 | List prices only. No credits, commitments or private pricing unless stated | Discount column: the Microsoft-only discount on AI and cloud spend that erases Google's total lead | Realized prices are not public | Every ratio in 12; the commercial rows in 03; price gaps in 06. Small discounts erase Google's lead in W6 (2%), W3A (14%), W1A (24%) and W8A (29%) |
| M-03 | Hosting, logging, KMS, telephony, CCaaS seats and payment-provider fees are excluded on both sides | Excluded | Same cost on either cloud for these workloads | Absolute bills in 12. Ratios would move toward 1.00x if they were included |
| M-04 | Regions are eastus2, us-central1 or global endpoints unless residency applies. A month is 730 hours | Fixed | The convention of both price pages | W6 uses EU prices; W7A in europe-west2 gives 3.56x against 3.58x |
| M-05 | Suite licenses count where they are a prerequisite | Microsoft 365 E3 on both sides in W3A; GitHub Enterprise Cloud on both sides in W2 | 12 method | W3A: 1.17x on AI only, 1.07x including E3. W2: none |
| M-06 | Different-model cases scale cost by Artificial Analysis cost per index task and report a break-even success rate | AA figures as of 2026-11-26 | 12 method; no invented quality gaps | W1B (0.55x on AA scaling), W2 break-even merge rates, W6 (0.17x on AA Sol). **Swing** |
| M-07 | W3's value side is judged against four public-sector evaluations of Copilot | DWP 19 minutes a day; HMRC 2–3% of the week; Australian Treasury break-even at 13 minutes a week; DBT no measured productivity gain | The only public evaluations. All predate agents and Cowork | W3A break-even of 8.1 and 6.9 minutes a week at $60 an hour; 05-H |
| M-08 | Complexity is counted as services, security boundaries, configuration steps and preview dependencies | Totals: Microsoft 44, 33, 107, 7; Google 47, 39, 113, 6 | 12 method (ESTIMATE) | The fragmentation verdicts in 12 and 05-F |
| M-09 | Time to production is in weeks for an experienced team and excludes procurement | Weeks per workload as in 12 | ESTIMATE | W3B (12 weeks against 1), W8B (8 against 16). For a Microsoft-primary buyer, onboarding falls on Google only |
| M-10 | The discount column is the gap divided by Microsoft's AI and cloud cost | Equals 1 − 1/ratio when non-cloud costs match | 12 method | How every "Google lead" in 07 and 09 is read |
| M-11 | Contact Center Intelligence is excluded from W4 | Excluded | Single secondary source; no price (doc 12 item 13) | W4 Microsoft cost is a floor |
| M-12 | Foundry hosted agents bill on active time, not wall time | Active seconds per turn, as in the workbook | Metering not documented (doc 12 item 14) | **Swing.** W5 moves from 0.97x to 2.24x if billing is on wall time |
| M-13 | Claude in an EU Data Zone on Foundry costs 1.1x the global price | Sensitivity only | Not captured (doc 12 item 21) | **Swing.** W6 moves from 1.02x to 0.94x |
| M-14 | Batch discounts are not captured unless a list price exists | Anthropic Batch outside Azure; Hydrogen batch not captured | doc 12 item 26 | **Swing.** W1A 1.00x with Anthropic Batch; W1B 1.75x with Hydrogen batch |
| M-15 | Microsoft startup credits are not captured | Google's $350,000 over 24 months is netted only as a sensitivity | No Microsoft credit amount was researched (doc 12 item 28) | W1A 1.72x with Google credits; overstates Google's lead if Microsoft credits apply |
| M-16 | Artificial Analysis's per-provider cost gap is a sensitivity only | Sonnet 5.5: $14.47 on Google against $8.91 on Azure; Opus 5.5: $11.79 against $11.43 | One harness, unexplained (doc 12 item 29) | **Swing.** W1A 0.87x, W2 0.81x on AI and cloud, W5 0.69x, W8A 0.96x, W8B 0.60x |
| M-17 | Gemini Enterprise Standard costs $30 a user-month | "Starting at" price | Localized page through search (doc 12 item 8, FACT, M) | W3A ratio and 03's commercial rows |
| M-18 | A two-week tolerance before a delivery counts as late | 14 days | 04 method, both companies | Ledger verdicts for DELIVERED against DELAYED |
| M-19 | Timing words are read the same way for both companies | "Early" in a year means by the end of Q1; "mid-year" by about June 30; "later this year" and "by end of year" by December 31 | 04 method | Every DELAYED and MISSED-EXPLICIT verdict in 04 |
| M-20 | "Soon" and "in the coming weeks" mean about 3 months | 3 months | 04 method | Work IQ plugins (re-check 2027-02-17); Copilot Code |
| M-21 | Months are days divided by 30.44. A month-only date is placed on the 15th and carries a tilde | Fixed | 04 method | Slip statistics: median 7.6 months for Microsoft |
| M-22 | Preview prices are not commitments | Not scored | 04 method | Ledger verdicts on price changes |
| M-23 | Implicit expectations are scored on current state | Current state as of 2026-12-05 | 04 method | Entries without a promise date |
| M-24 | Leaked or partner-reported plans are not scored as promises | Not scored | Symmetry rule | Re-rating of PD-MSFT-002 to DELIVERED (R-14) |
| M-25 | Missing adoption data never counts as failure | "No public evidence found" | Symmetry rule | DELIVERED-LIMITED-ADOPTION is used only with positive evidence |
| M-26 | A Frontier feature counts as Private preview unless Microsoft calls it GA | PRIVATE-PREVIEW | CONVENTIONS | Autopilot, Workspaces, Today, IQ plugins; 03 positions on agent rows |
| M-27 | The two ledgers are compared although their samples were drawn differently | 47 Microsoft entries; 23 new and 57 combined Google entries | Separate briefs (04 §8 18) | Cross-company comparisons in 04 are M |
| M-28 | Expected GA follows public preview by about 5.4 months | 5.4 months: the median for Microsoft-built platform software (n=5) | 04 pattern | Re-check dates for Foundry Local and GitHub Enterprise Local (2027-04-30) |
| M-29 | A 1,000-person E5 enterprise that has adopted agents spends about $76,000 a month with Microsoft at list | Seats $30,000; governance $9,000; credits about $26,000; Foundry about $11,000. Normalized to $100: seats $40, credits $34, Foundry $14, governance $12 | 05's $100 model (ESTIMATE; numbers L) | 05-B outcome economics |
| M-30 | Foundry agent tokens cost about $0.25 a task | $0.25; nearer $0.70 for a task dominated by Claude Sonnet | 05 model (HYPOTHESIS, L) | 05-B Foundry line |
| M-31 | Model tokens are 15–30% of seat revenue, 40–60% of credit revenue and about 85% of Foundry agent spend | Central 22.5% and 50% | 05 model (HYPOTHESIS, L) | Who captures the $100: Microsoft $71–89, labs $10–22 (05-B) |
| M-32 | Claude carries 30–50% of the frontier tokens in Microsoft's products | Central 40% | 05 model (HYPOTHESIS, L); Microsoft does not disclose the split | 05-B lab capture; 05-C dependency |
| M-33 | Neoclouds supply 10–20% of Microsoft's AI compute | Central 15% | 05 model (HYPOTHESIS, L), against disclosed commitments of up to about $70.9B | 05-B "others" capture |
| M-34 | A lab selling directly spends 25–45% of its revenue on compute | 25–45% | The re:Invent model (HYPOTHESIS, M) | 05-B outcome (ii) |
| M-35 | OpenAI pays Microsoft a revenue share of 10–20% through 2030 | 10–20% | Reported as 20% with an undisclosed cap [15] | 05-C; 11 |
| M-36 | Azure carries 25–40% of OpenAI's compute and 10–20% of Anthropic's | Ranges as stated | 05 model (HYPOTHESIS, L) | 05-B compute capture; 05-C |
| M-37 | In outcome (ii), the $80 of assistant and API spend splits 40% OpenAI, 35% Anthropic and 25% Google | 40/35/25 | A blend of Morning Consult usage and Menlo spend shares (HYPOTHESIS, L) | 05-B outcome (ii) |
| M-38 | An Autopilot agent replaces a seat's revenue at $89–98 of consumption a month | About 8,900–9,800 credits per agent-month | List prices (FACT, H); a two-hour stage build used about 10,000 credits | 05-B seat-erosion arithmetic |
| M-39 | OpenAI is about 40% of Microsoft's commercial RPO | 37–43%, assuming $30–60B at June 2025 | 11 Estimate A | 11 concentration risk |
| M-40 | Microsoft's paid Copilot seats are about 6% of a base of about 500M | About 6%; $6–10B | 11 Estimate B (ESTIMATE, M) | 05-A, 06, 07, 08, 13 seat share (Q-05) |
| M-41 | Copilot Credits revenue at $1, $7.92 and $45.10 per user-month | Three scenarios | 11 Estimate C | 05-B; 11 |
| M-42 | $1 a user-month of credits is about $6B a year | Linear | 11 Estimate D | 11 |
| M-43 | Accelerators are compared by price per peak FP8 petaflop-hour | List prices | 03 method | 03 silicon rows |
| M-44 | Microsoft can reach about 86% of measured enterprise API spend, Google 64% | Anthropic 55% plus OpenAI 31% on Foundry | Menlo's spend shares [19] | 03 model-distribution verdict |
| M-45 | Microsoft made about 19 AI-related renames in the 36 months to November 2026 | About one every two months | The ledger's count (ESTIMATE, M) | 02, 05-F; 09 stop list on renames |
| M-46 | Web IQ's lowest tier costs about one-fourteenth of Grounding with Google Search | $1 against $14 per 1,000 calls | List prices; tier and quality not matched (ESTIMATE, M) | 02 grounding row; 07 |
| M-47 | One intensive keynote session used about $50 of credits an hour | About $100 over two hours | One stage demonstration (ESTIMATE, L) | 02 on Copilot consumption |
| M-48 | MLPerf Training v6.1: Ironwood used 42% fewer accelerator-hours than Azure's GB200 on DeepSeek-V3; 3.8–3.9x cheaper at list | Ratio 0.576; break-even 2.06 | MLPerf results [9][10] and list prices (doc 12 item 25) | **Swing** for W7A: 3.58x falls to 2.06x without the efficiency credit; 03 and 06 silicon rows |
| M-49 | Japan's minimum provisioned commitment is about $17,600 a month; India's about $2,970 | 50 PTU × $352 | 13 from list prices | 13 JAPAC price rows |
| M-50 | ¥150 to the US dollar | Fixed | 13 convention | All JPY conversions in 13 |
| M-51 | Microsoft's JAPAC pledges total about $56B against Google's $34B | Sums of announcements | 13 (ESTIMATE, M) | 09 concession on pledges |
| M-52 | Prices are fixed as of 2026-12-05. Scheduled changes enter only as sensitivities | Hydrogen cache writes from 2027-01-12; MAI Code 2 promotion to 2027-05-17; Copilot Business promotion | Study date | W1B 1.27x with cache writes; W3B 2.29x at the promotion; W2 with MAI at list |

### 6.3 Workbook assumptions by workload

Each row gives the workbook key, the assumption, the base value with its low and high, the label, the workbook's basis and the conclusions sensitive to it. Values are as the workbook holds them. "(none recorded)" means the workbook gives no basis: the input is a scenario setting chosen by the study, such as a volume or a token count.

**All workloads** (8 assumptions)

| Key | Assumption | Value (low to high) | Label | Basis in the workbook | Conclusions sensitive to it |
|---|---|---|---|---|---|
| `G_weeks` | Weeks in a month | 4.33 weeks (fixed) | ESTIMATE | 52 / 12 | Converts weekly to monthly figures in W2 and W3. Fixed arithmetic |
| `G_safety_ms` | Azure AI Content Safety or Prompt Shields screening, per 1M tokens | $0.10 per 1M tokens ($0 to $0.40) | ASSUMPTION | Not captured in the research. Set equal to Google Model Armor (RI-PR-1475) so an unverified price creates no gap | Set equal to Google Model Armor, so it creates no gap. A higher Azure price would raise Microsoft's cost in W1, W2 and W5. Not tested in 12 (D8) |
| `G_dev_rate` | Developer loaded cost | $100 per hour ($60 to $150) | ASSUMPTION | [INPUT: customer loaded cost] | W2 total only: review time costs about $2.0M a month at base. Moves the W2 total (0.98x) toward the AI-only ratio (0.83x) as it falls |
| `G_agent_min` | Contact-center or claims-handler loaded cost | $1 per minute ($0.60 to $1.50) | ASSUMPTION | [INPUT: customer labor cost] | W4 total only: human handling costs about $10.7M a month at base. One point of containment is worth about $195k a month |
| `G_chat_esc` | Human cost of an escalated chat | $3 per chat ($1.50 to $6) | ASSUMPTION | [INPUT: customer labor cost] | W4 total only, with G_agent_min |
| `G_rework` | Rework cost of a case that fails straight-through processing | $15 per case ($5 to $40) | ASSUMPTION | [INPUT: customer process cost] | W6 total only. One point of straight-through processing is worth about $45k a month |
| `G_kw_rate` | Knowledge-worker loaded cost | $60 per hour ($40 to $100) | ASSUMPTION | [INPUT: customer loaded cost] | W3A value side: at $60 an hour Microsoft breaks even at 8.1 minutes saved a week and Google at 6.9 |
| `G_de_fte` | Data-engineering cost | $20,000 per FTE-month ($15,000 to $30,000) | ASSUMPTION | [INPUT: customer loaded cost] | W8A and W8B: replication effort at 1.0 FTE gives W8A 1.52x |

**W1 AI-native startup** (12 assumptions)

| Key | Assumption | Value (low to high) | Label | Basis in the workbook | Conclusions sensitive to it |
|---|---|---|---|---|---|
| `W1_mau` | Monthly active users | 400,000 users (100,000 to 2,000,000) | ESTIMATE | Series A to B consumer AI app | Interactive traffic is priced the same on both sides in W1A, so more of it moves W1A toward 1.00x. Not tested in 12 separately |
| `W1_req` | Interactive requests per user a month | 60 requests (20 to 150) | ESTIMATE | (none recorded) | As W1_mau |
| `W1_haiku` | Share of requests routed to the small model | 85% (70% to 95%) | ESTIMATE | Router policy | The mix between small and mid-tier models. W1B swings on whether Sol's AA cost carries over (0.55x on AA scaling). Not tested in 12 separately |
| `W1_in` | Input tokens per request | 4,000 tokens (2,000 to 8,000) | ESTIMATE | (none recorded) | As W1_mau |
| `W1_cr` | Cache-read share of input | 60% (40% to 80%) | ESTIMATE | (none recorded) | Not tested in 12. Cache-read prices differ by model, so it moves W1B more than W1A |
| `W1_cw` | Cache-write share of input (5-minute or 30-minute write) | 10% (5% to 15%) | ESTIMATE | (none recorded) | W1B: Gemini 4 cache writes billed from 2027-01-12 give 1.27x |
| `W1_out` | Output tokens per request | 500 tokens (300 to 1,000) | ESTIMATE | (none recorded) | As W1_mau |
| `W1_jobs` | Offline, latency-tolerant jobs a month | 2,000,000 jobs (0 to 5,000,000) | ESTIMATE | (none recorded) | **Swing.** W1A is 1.00x with no offline jobs and 1.54x at 5M. Batch share is 12's key swing for W1A |
| `W1_jin` | Input tokens per offline job | 6,000 tokens (3,000 to 12,000) | ESTIMATE | (none recorded) | With W1_jobs. Not tested in 12 separately |
| `W1_jout` | Output tokens per offline job | 800 tokens (400 to 1,600) | ESTIMATE | (none recorded) | With W1_jobs. Not tested in 12 separately |
| `W1_screen` | Tokens screened for safety per request | 1,000 tokens (500 to 4,000) | ESTIMATE | (none recorded) | Not tested in 12. Priced equal on both sides (G_safety_ms) |
| `W1_succ` | Success rate (answer accepted without regeneration, or job completed) | 90% (80% to 95%) | ESTIMATE | Same on both clouds in W1A (same models). Held equal in W1B; no independent task-level gap | Held equal on both sides (M-01), so it does not move the ratio |

**W2 Coding agents** (17 assumptions)

| Key | Assumption | Value (low to high) | Label | Basis in the workbook | Conclusions sensitive to it |
|---|---|---|---|---|---|
| `W2_devs` | Developers | 2,000 developers (500 to 10,000) | ESTIMATE | GitHub-centric engineering organization | Not tested in 12. Scales cost on both sides; the ratio per merged pull request is unchanged |
| `W2_tasks` | Background agent tasks per developer a month | 40 tasks (10 to 100) | ESTIMATE | (none recorded) | Not tested in 12. More tasks draw down the pooled seat credits faster |
| `W2_in` | Cumulative input tokens per task | 2,000,000 tokens (1,000,000 to 4,000,000) | ESTIMATE | (none recorded) | Not tested in 12. Token cost per task, with W2_credit_factor |
| `W2_cr` | Cache-read share of input | 90% (80% to 95%) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W2_cw` | Cache-write share of input | 5% (3% to 10%) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W2_out` | Output tokens per task | 40,000 tokens (20,000 to 80,000) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W2_wall` | Wall time per task | 25 minutes (10 to 45) | ESTIMATE | AA time per task for Opus 5.5 Max is 25.5 minutes | Runner minutes on the Microsoft side. Runners at $0 give 0.77x on AI and cloud |
| `W2_vcpu` | Sandbox vCPU | 2 vCPU (2 to 4) | ESTIMATE | (none recorded) | Not tested in 12. Sandbox compute on the Google side |
| `W2_mem` | Sandbox memory | 4 GiB (4 to 8) | ESTIMATE | (none recorded) | Not tested in 12. Sandbox compute on the Google side |
| `W2_active` | Active CPU share of wall time | 30% (20% to 60%) | ESTIMATE | (none recorded) | Not tested in 12. Google's runtime bills active time only |
| `W2_tools` | Tool calls per task | 150 calls (50 to 300) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W2_untrusted` | Untrusted tokens screened for prompt injection per task | 50,000 tokens (20,000 to 100,000) | ESTIMATE | (none recorded) | Not tested in 12. Priced equal on both sides |
| `W2_review` | Developer review time per attempt | 15 minutes (5 to 30) | ESTIMATE | [INPUT: review-time telemetry] | W2 total: review at 5 minutes gives 0.95x. Human review costs about $2.0M a month at base |
| `W2_merge` | Merge rate (pull request merged without rework) | 60% (40% to 80%) | ESTIMATE | Same model on both sides; no independent merge-rate data | Held equal on both sides (M-01). Break-even merge rates against Opus 5.5: Fable 67.3%; Astra, Sol and MAI Code 2 57.7%; Neon 58.4% |
| `W2_credit_factor` | GitHub AI-credit charge for Claude Opus 5.5 tokens, as a multiple of API list | 1x (0.9x to 1.3x) | ASSUMPTION | GitHub prices credits per model by tokens (FACT); per-model rates not captured | **Swing.** At 1.3x of API list, W2 reaches 1.01x on AI and cloud. 12's key swing for W2 |
| `W2_ghec` | GitHub Enterprise Cloud seat (repositories; same on both sides) | $21 per user-month ($21 to $25) | ASSUMPTION | Not re-verified in the research (gap). Required for Copilot Enterprise | Same on both sides; no effect on the ratio |
| `W2_actions` | Agent sandbox runner minutes (GitHub Actions) | $0.008 per minute ($0 to $0.016) | ASSUMPTION | Not captured. Low end covers the case where runner time is included | Runners at $0 give 0.77x on AI and cloud |

**W3 Knowledge workers** (8 assumptions)

| Key | Assumption | Value (low to high) | Label | Basis in the workbook | Conclusions sensitive to it |
|---|---|---|---|---|---|
| `W3_users` | Employees on Microsoft 365 E3 and Entra | 20,000 users (5,000 to 100,000) | ESTIMATE | (none recorded) | Not tested in 12. Scales cost on both sides; the per-user ratio is unchanged |
| `W3_tasks` | AI-assisted tasks per user a month | 40 tasks (20 to 80) | ESTIMATE | (none recorded) | W3A value side only |
| `W3_accept` | Share of AI-assisted tasks whose output is accepted | 70% (50% to 85%) | ESTIMATE | Held equal; no comparative evidence | W3A value side only |
| `W3_ms_credits` | Copilot Credits per user a month (Cowork, Code, frontier models) | $5 per user-month ($0 to $20) | ASSUMPTION | Metered at $0.01 per credit (FACT); no usage telemetry published | **Swing.** W3A is 1.00x with no metered use and 1.11x when heavy ($20 against $15). 12's key swing for W3A |
| `W3_g_overage` | Gemini Enterprise usage beyond the pooled seat credit | $0 per user-month ($0 to $15) | ASSUMPTION | Pooled $10 (Standard) credit covers first-party models; rates beyond it not captured | W3A heavy case: $15 of overage against $20 of credits gives 1.11x |
| `W3_days_week` | Working days a week | 5 days (fixed) | ESTIMATE | (none recorded) | W3A value side only |
| `W3_week_hours` | Working week | 37.5 hours (35 to 40) | ESTIMATE | (none recorded) | W3A value side only (HMRC conversion) |
| `W3B_migr` | Suite migration cost, amortized | $0 per user-month ($0 to $20) | ASSUMPTION | [INPUT: migration quote]. Base excludes it | W3B: $20 a user-month amortized gives 3.93x |

**W4 Contact center** (18 assumptions)

| Key | Assumption | Value (low to high) | Label | Basis in the workbook | Conclusions sensitive to it |
|---|---|---|---|---|---|
| `W4_calls` | Voice calls a month | 1,500,000 calls (500,000 to 5,000,000) | ESTIMATE | (none recorded) | Not tested in 12. Voice volume weights the Live price (W4_gem_live_hr) |
| `W4_ai_min` | AI-handled minutes per call | 6 minutes (3 to 10) | ESTIMATE | (none recorded) | Not tested in 12. As W4_calls |
| `W4_chats` | Chats a month | 3,000,000 chats (1,000,000 to 10,000,000) | ESTIMATE | (none recorded) | Not tested in 12. Chat volume weights token prices |
| `W4_msgs` | Messages per chat | 12 messages (6 to 20) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W4_contain` | Containment (resolved without a human) | 45% (30% to 60%) | ESTIMATE | Held equal; no independent containment data | **Swing** for the W4 total (1.03x): Google's lead equals 1.9 points of containment. Held equal on both sides (M-01) |
| `W4_hum_min` | Human minutes per escalated call | 7 minutes (4 to 10) | ESTIMATE | (none recorded) | W4 total only, with G_agent_min |
| `W4_fcr` | First-contact resolution | 85% (75% to 92%) | ESTIMATE | Held equal | Not tested in 12. Held equal on both sides |
| `W4_chat_in` | Input tokens per chat message | 2,500 tokens (1,500 to 5,000) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W4_chat_cr` | Cache-read share of chat input | 60% (40% to 80%) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W4_chat_cw` | Cache-write share of chat input | 5% (2% to 10%) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W4_chat_out` | Output tokens per chat message | 150 tokens (80 to 300) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W4_voice_vcpu` | Agent runtime vCPU per live voice session | 0.25 vCPU (0.1 to 0.5) | ESTIMATE | (none recorded) | Not tested in 12. Runtime for live voice sessions |
| `W4_voice_mem` | Agent runtime memory per live voice session | 0.5 GiB (0.25 to 1) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W4_chat_active` | Active runtime seconds per chat message (1 vCPU, 2 GiB) | 4 seconds (2 to 8) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W4_gem_live_hr` | Gemini 3.8 Live cost per conversation hour | $0.84 per hour ($0.50 to $1.70) | ASSUMPTION | AA-measured on its benchmark (re:Invent study), not a list price; context is re-billed each turn | W4 on AI: $1.70 an hour gives 1.67x and $0.50 gives 3.39x (base 2.63x) |
| `W4_cx_session` | CX Agent Studio price per chat or voice session | $0.45 per session ($0.40 to $0.50) | ASSUMPTION | Search excerpt of a JS-rendered Google page (M); GA scope unconfirmed | **Swing.** Google's packaged route, CX Agent Studio at $0.45 a session, gives 0.26x |
| `W4_cx_overage` | CX Agent Studio voice overage after the included minutes | $0.0025 per second (fixed) | ASSUMPTION | Same excerpt (M) | Part of the CX Agent Studio case (0.26x) |
| `W4_cx_incl` | CX Agent Studio voice minutes included per session | 5 minutes (fixed) | ASSUMPTION | Same excerpt (M) | Part of the CX Agent Studio case (0.26x) |

**W5 Agentic commerce** (25 assumptions)

| Key | Assumption | Value (low to high) | Label | Basis in the workbook | Conclusions sensitive to it |
|---|---|---|---|---|---|
| `W5_sessions` | Shopping-assistant sessions a month | 5,000,000 sessions (1,000,000 to 20,000,000) | ESTIMATE | (none recorded) | Not tested in 12. Scales cost on both sides; the ratio per order is unchanged |
| `W5_turns` | Turns per session | 8 turns (4 to 15) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W5_haiku` | Share of turns on Claude Haiku 5.5 (rest on Sonnet 5.5) | 80% (60% to 90%) | ESTIMATE | (none recorded) | Not tested in 12. The model mix is the same on both sides |
| `W5_in` | Input tokens per turn | 3,000 tokens (2,000 to 6,000) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W5_cr` | Cache-read share of input | 50% (30% to 70%) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W5_cw` | Cache-write share of input | 10% (5% to 15%) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W5_out` | Output tokens per turn | 300 tokens (150 to 600) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W5_tools` | Tool calls per turn | 2 calls (1 to 4) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W5_active` | Active runtime seconds per turn (1 vCPU, 2 GiB) | 5 seconds (2 to 10) | ESTIMATE | (none recorded) | Active runtime. If Foundry bills session wall time instead, W5 moves from 0.97x to 2.24x (M-12) |
| `W5_session_min` | Session wall time | 10 minutes (5 to 20) | ESTIMATE | (none recorded) | **Swing.** Wall time drives Foundry's cost if hosted agents bill on wall time: 2.24x (M-12). 12's key swing for W5 |
| `W5_shoppers` | Returning shoppers with long-term memory | 2,000,000 shoppers (500,000 to 5,000,000) | ESTIMATE | (none recorded) | Not tested in 12. Memory store size |
| `W5_records` | Memory records per shopper | 10 records (5 to 30) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W5_rec_kb` | Size per memory record | 2 KB (1 to 4) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W5_reads` | Memory reads a month | 25,000,000 reads (10,000,000 to 80,000,000) | ESTIMATE | (none recorded) | Not tested in 12. Memory reads, priced as Cosmos DB on Microsoft's side |
| `W5_writes` | Memory writes a month | 10,000,000 writes (5,000,000 to 40,000,000) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W5_ex_in` | Memory-extraction input tokens per session | 2,000 tokens (1,000 to 4,000) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W5_ex_out` | Memory-extraction output tokens per session | 200 tokens (100 to 400) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W5_screen` | Tokens screened for safety per turn | 800 tokens (400 to 2,000) | ESTIMATE | (none recorded) | Not tested in 12. Priced equal on both sides |
| `W5_vec_gb` | Vector index size (5M items x 1,024 dimensions x 4 bytes) | 20.5 GB (fixed) | ESTIMATE | (none recorded) | Not tested in 12. Derived from catalog size |
| `W5_search_su` | Azure AI Search S1 scale units (partitions x replicas) | 3 units (2 to 6) | ASSUMPTION | QPS per replica not captured; 3 units for about 30 QPS average and 90 peak | Six S1 units give 0.98x (base 0.97x) |
| `W5_vs_nodes` | Vector Search e2-standard-16 serving nodes | 2 nodes (2 to 4) | ASSUMPTION | Same basis as re:Invent W5 | Not tested in 12. Google's vector serving cost |
| `W5_cosmos_ru` | Cosmos DB autoscale RU/s billed (memory store) | 2,000 RU/s (1,000 to 6,000) | ASSUMPTION | Foundry agent memory is unpriced (gap); a self-built store on Cosmos DB is modeled | Not tested in 12. Foundry memory priced as Cosmos DB (doc 12 item 15) |
| `W5_aigw` | Azure AI Gateway price per 1M calls | $0 per 1M calls ($0 to $5.67) | ASSUMPTION | GA and free until 2027-01-01; later price not captured. High end = Google Agent Gateway rate | Azure AI Gateway after its free period gives 0.98x |
| `W5_intent` | Sessions with purchase intent | 20% (10% to 30%) | ESTIMATE | (none recorded) | Sets orders per session. Equal on both sides; no effect on the ratio |
| `W5_conv` | Conversion of purchase-intent sessions | 20% (10% to 30%) | ESTIMATE | Held equal; same models | As W5_intent |

**W6 Regulated enterprise (EU)** (15 assumptions)

| Key | Assumption | Value (low to high) | Label | Basis in the workbook | Conclusions sensitive to it |
|---|---|---|---|---|---|
| `W6_cases` | Claims cases a month | 300,000 cases (100,000 to 1,000,000) | ESTIMATE | (none recorded) | Not tested in 12. Scales cost on both sides |
| `W6_calls` | Model calls per case | 3 calls (2 to 6) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W6_in` | Input tokens per case | 24,000 tokens (12,000 to 60,000) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W6_cr` | Cache-read share of input | 40% (20% to 60%) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W6_cw` | Cache-write share of input | 5% (2% to 10%) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W6_out` | Output tokens per case | 2,500 tokens (1,000 to 5,000) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W6_active` | Active runtime seconds per case (1 vCPU, 2 GiB) | 30 seconds (10 to 90) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W6_queries` | Policy-document retrieval queries per case | 4 queries (2 to 8) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W6_tools` | Tool calls per case | 4 calls (2 to 8) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W6_review` | Human review per case | 4 minutes (2 to 8) | ESTIMATE | Same on both sides | W6 total: human review costs about $1.875M a month at base, which keeps the total near 1.00x |
| `W6_stp` | Straight-through processing (closed without rework) | 85% (70% to 95%) | ESTIMATE | Held equal; different models, no comparative evidence | **Swing** for the W6 total: Google's lead equals 0.009 points of straight-through processing. Held equal on both sides (M-01) |
| `W6_eu_ms` | Foundry Agent Service EU price factor vs eastus2 | 1.1x (1x to 1.2x) | ASSUMPTION | PR-1166 conditions: up to 1.2x in other regions | EU factors at 1.2 on both sides give 1.02x. Claude in an EU Data Zone at 1.1x gives 0.94x (M-13) |
| `W6_eu_g` | Agent Runtime EU price factor vs us-central1 | 1x (1x to 1.2x) | ASSUMPTION | EU Agent Runtime price not captured | EU factors at 1.2 on both sides give 1.02x |
| `W6_search_su` | Azure AI Search S1 scale units (two replicas for the read SLA) | 2 units (2 to 4) | ESTIMATE | (none recorded) | Not tested in 12. Two replicas for the read SLA |
| `W6_handlers` | Claims handlers using the agent (Agent 365 option) | 1,000 users (500 to 3,000) | ESTIMATE | (none recorded) | Licensing Agent 365 for each handler gives 1.73x |

**W7 Training and fine-tuning** (7 assumptions)

| Key | Assumption | Value (low to high) | Label | Basis in the workbook | Conclusions sensitive to it |
|---|---|---|---|---|---|
| `W7_gb200_hours` | Run size in Azure GB200 GPU-hours | 2,000,000 GPU-hours (500,000 to 8,000,000) | ESTIMATE | About 4,096 GB200 for 20 days | Not tested in 12. Scales cost on both sides |
| `W7_ml_iw` | MLPerf Training v6.1 DeepSeek-V3: Ironwood accelerator-hours (8,192 x 1.70 min) | 232.1 accelerator-hours (fixed) | ESTIMATE | Result 6.1-0026 (FACT); hours computed (ESTIMATE, L-M) | **Swing.** With W7_ml_gb, sets the MLPerf efficiency ratio of 0.576. Without that credit W7A falls from 3.58x to 2.06x (M-48) |
| `W7_ml_gb` | MLPerf Training v6.1 DeepSeek-V3: Azure GB200 accelerator-hours (10,240 x 2.36 min) | 402.8 accelerator-hours (fixed) | ESTIMATE | Azure 10,240-GB200 result (FACT); hours computed (ESTIMATE, L-M) | As W7_ml_iw |
| `W7_run_succ` | Share of runs that complete and meet the eval target | 85% (70% to 95%) | ESTIMATE | Held equal | Held equal on both sides (M-01) |
| `W7B_node_hours` | Fine-tuning node-hours a month (8-GPU nodes) | 288 node-hours (96 to 960) | ESTIMATE | 12 jobs on four nodes, 72 hours in all | Not tested in 12. Scales cost on both sides. W7B swings on commitment term instead: 0.80x at 1 year, 1.13x at 3 years |
| `W7B_jobs` | Fine-tuning jobs a month | 12 jobs (4 to 40) | ESTIMATE | (none recorded) | Sets jobs per month. Equal on both sides |
| `W7B_succ` | Share of jobs meeting their target | 85% (70% to 95%) | ESTIMATE | Held equal | Held equal on both sides (M-01) |

**W8 Data estate** (17 assumptions)

| Key | Assumption | Value (low to high) | Label | Basis in the workbook | Conclusions sensitive to it |
|---|---|---|---|---|---|
| `W8_analysts` | Analysts and business users | 5,000 users (1,000 to 20,000) | ESTIMATE | (none recorded) | Not tested in 12. Scales cost on both sides |
| `W8_q` | Questions per user a month | 120 questions (40 to 300) | ESTIMATE | (none recorded) | Not tested in 12. Scales cost on both sides |
| `W8_in` | Input tokens per question | 30,000 tokens (15,000 to 60,000) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W8_cr` | Cache-read share of input | 50% (30% to 70%) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W8_cw` | Cache-write share of input | 5% (2% to 10%) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W8_out` | Output tokens per question | 2,000 tokens (1,000 to 4,000) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W8_sql` | SQL queries per question | 3 queries (1 to 6) | ESTIMATE | (none recorded) | Not tested in 12. Query compute is priced equal on both sides |
| `W8_scan_gb` | GB scanned per query | 2 GB (0.5 to 10) | ESTIMATE | (none recorded) | Not tested in 12. As W8_sql |
| `W8_scan_price` | Query compute per TiB scanned, set equal on both sides | $6.25 per TiB ($3 to $9) | ASSUMPTION | BigQuery on-demand list (PR-1267). Fabric capacity has no per-TiB equivalent; equal by assumption | Set equal on both sides. Microsoft query compute on a reserved F64 gives W8A 1.03x and W8B 0.54x |
| `W8_active` | Active runtime seconds per question (1 vCPU, 2 GiB) | 20 seconds (10 to 60) | ESTIMATE | (none recorded) | Not tested in 12 |
| `W8_accept` | Share of answers the analyst accepts | 75% (60% to 90%) | ESTIMATE | Same model on both sides | Held equal on both sides (M-01) |
| `W8_ws_tb` | Working set replicated to the other cloud | 200 TB (50 to 500) | ESTIMATE | (none recorded) | Not tested in 12. Replica storage in the replication option |
| `W8_sync_tb` | Monthly sync volume | 20 TB (5 to 50) | ESTIMATE | (none recorded) | Not tested in 12. Replication egress |
| `W8_fte` | Replication pipeline and dual governance | 0.5 FTE (0.25 to 1) | ESTIMATE | (none recorded) | **Swing** for W8A: at 1.0 FTE it gives 1.52x. 12's key swing for W8A |
| `W8_fte_a` | Query-in-place option: engineering effort | 0.25 FTE (0.1 to 0.5) | ESTIMATE | (none recorded) | **Swing** for W8B: Google's query-in-place option at 0.25 FTE gives 0.87x (Google 1.15x) |
| `W8_az_egress` | Azure internet egress | $0.08 per GB ($0.05 to $0.12) | ASSUMPTION | Not captured in the research | W8B option A, with W8_egress_share |
| `W8_egress_share` | Share of scanned bytes leaving the source cloud in the query-in-place option | 1% (0% to 10%) | ASSUMPTION | Depends on push-down and caching [INPUT] | W8B option A: 1% gives 0.87x and 10% gives 0.61x |

### 6.4 Evidence inputs in the workbook

These 29 inputs are not assumptions. They are listed because the ratios in 12 depend on them.

| Key | Input | Value | Label | Basis in the workbook | Conclusions that depend on it |
|---|---|---|---|---|---|
| `G_hours` | Hours in a month | 730 hours (fixed) | FACT | Convention used by Azure and Google price pages | All workloads |
| `G_nonglobal` | Google non-global (regional or multi-region) endpoint uplift | 1.1x (fixed) | FACT | Conditions on RI-PR-1171 and RI-PR-1177: non-global +10% | Google regional prices in W6 and wherever residency applies |
| `G_aa_opus` | AA cost per index task: Claude Opus 5.5 Max (index 59) | $10.04 per task (fixed) | INDEPENDENT | artificialanalysis.ai/leaderboards/models, 2026-12-05 | Different-model scaling (M-06) |
| `G_aa_sonnet` | AA cost per index task: Claude Sonnet 5.5 Max (index 55) | $10.02 per task (fixed) | INDEPENDENT | Same | Different-model scaling (M-06). W1B and W6 scale against it |
| `G_aa_fable` | AA cost per index task: Claude Fable 5.2 Max (index 65) | $26.54 per task (fixed) | INDEPENDENT | Same | W2 break-even merge rates |
| `G_aa_astra` | AA cost per index task: GPT-6.2 Astra Max (index 62) | $4 per task (fixed) | INDEPENDENT | Same | W2 break-even merge rates |
| `G_aa_sol` | AA cost per index task: GPT-6.2 Sol Max (index 57) | $1.01 per task (fixed) | INDEPENDENT | Same | W1B 0.55x and W6 0.17x when scaled by AA cost per task |
| `G_aa_neon` | AA cost per index task: Gemini 4 Neon Xhigh (index 62) | $6.44 per task (fixed) | INDEPENDENT | Same | W2 break-even merge rates |
| `G_aa_hydrogen` | AA cost per index task: Gemini 4 Hydrogen Xhigh (index 54) | $3.16 per task (fixed) | INDEPENDENT | Same | W1B 0.55x when scaled by AA cost per task |
| `G_aa_opus_az` | AA provider page: Opus 5.5 Max on Azure | $11.43 per task (fixed) | INDEPENDENT | artificialanalysis.ai/providers/azure, updated about 2026-11-26 (M) | W2 0.81x on AI and cloud (M-16) |
| `G_aa_opus_g` | AA provider page: Opus 5.5 Max on Google | $11.79 per task (fixed) | INDEPENDENT | artificialanalysis.ai/providers/google, updated about 2026-11-26 (M) | W2 0.81x on AI and cloud (M-16) |
| `G_aa_sonnet_az` | AA provider page: Sonnet 5.5 Max on Azure (6.2% error rate) | $8.91 per task (fixed) | INDEPENDENT | Same (M) | **Swing.** W1A 0.87x, W5 0.69x, W8A 0.96x, W8B 0.60x (M-16) |
| `G_aa_sonnet_g` | AA provider page: Sonnet 5.5 Max on Google (1.3% error rate) | $14.47 per task (fixed) | INDEPENDENT | Same (M) | **Swing.** As G_aa_sonnet_az |
| `W1_anth_batch` | Anthropic 1P Batch API price as a share of on-demand | 50% (fixed) | FACT | PR-1093 conditions: Sonnet 5.5 batch $1/$5 vs $2/$10. Billed by Anthropic, outside Azure | W1A 1.00x when Microsoft uses Anthropic's own Batch API |
| `W1_hyd_cw_now` | Gemini 4 Hydrogen cache-write price before 2027-01-12 | $0 per 1M tokens (fixed) | FACT | RI-PR-1177 conditions: cache writes billed from 2027-01-12 | W1B base |
| `W1_hyd_cw_2027` | Gemini 4 Hydrogen cache-write price from 2027-01-12 | $1.875 per 1M tokens (fixed) | FACT | RI-PR-1177 conditions | W1B 1.27x from 2027-01-12 |
| `W1_g_credits` | Google for Startups AI credits, spread over 24 months | $350,000 over 2 years ($0 to $350,000) | FACT | Up to $350,000 over two years (cloud.google.com/startup/ai). Microsoft startup credits not captured | W1A 1.72x when netted |
| `W2_ent_credits` | AI credits included per Copilot Enterprise seat, pooled | 3,900 credits (fixed) | FACT | PR-1238 conditions | W2 base; Copilot Business instead gives 0.83x on AI and cloud |
| `W2_biz_credits` | AI credits included per Copilot Business seat, pooled | 1,900 credits (fixed) | FACT | PR-1237 conditions | As W2_ent_credits |
| `W2_mai_factor` | MAI Code 2 cost per task as a share of Opus 5.5 at list | 10% (5% to 10%) | INDEPENDENT | Botmonster audit (M): ~10% at list; 5% only with the launch promotion to 2027-05-17 | W2 MAI scaling: a 36.9% break-even merge rate and $72.33 per merged pull request |
| `W2_mai_pass` | MAI Code 2 replay-test pass rate (8 of 20) | 40% (fixed) | INDEPENDENT | One developer's replay test (L) | As W2_mai_factor |
| `W2_opus_pass` | Opus 5.5 replay-test pass rate (13 of 20) | 65% (fixed) | INDEPENDENT | Same test (L) | As W2_mai_factor |
| `W3_dwp_min_day` | DWP: time saved per user a day | 19 minutes (17 to 22) | INDEPENDENT | DWP evaluation (pre-agent Copilot) | W3A value side (M-07) |
| `W3_hmrc_low` | HMRC: share of the working week saved, low | 2% (fixed) | INDEPENDENT | HMRC Phase 3 evaluation (pre-agent) | W3A value side (M-07) |
| `W3_hmrc_high` | HMRC: share of the working week saved, high | 3% (fixed) | INDEPENDENT | Same | W3A value side (M-07) |
| `W3_treasury_be` | Australian Treasury break-even time saving | 13 minutes per week (fixed) | INDEPENDENT | Treasury evaluation, its own cost basis | W3A value side (M-07) |
| `W3B_users` | Employees on Google Workspace Business Standard | 300 users (50 to 300) | FACT | Business plans are capped at 300 users (PR-1251 conditions). Enterprise plan prices are not published | W3B scope; Workspace Business editions cap at 300 users |
| `W4_mai_rt` | MAI Realtime 1 price | $0.01 per audio minute ($0.01 to $0.03) | MSFT-CLAIM | 'From $0.01 per audio minute'; private preview; not on the Azure price list | **Swing.** W4 on AI falls from 2.63x to 1.03x with MAI Realtime 1 at its preview price |
| `W7_gpu_per_vm` | GB200 per ND128isr GB200 v6 VM | 4 GPUs (fixed) | FACT | SI-030 conditions | W7 VM-hour conversion |

## 7. Unresolved questions

### 7.1 How the list was built

- **Inputs.**
  - The 133 gaps recorded in the ten research JSON files.
  - The open questions in 02 (21), 04 §8 (18) and 13 §5 (16).
  - The "what would change the verdict" tests in 05.
  - The thin-evidence list in 06.
  - Every distinct `[INPUT: …]` item in 01, 03, 05 to 09, 11 and 12.
- **De-duplication.** Items that ask the same thing were merged. The "Raised in" column keeps every origin.
- **Origin codes.**
  - Research gaps are written as the brief's prefix and number: IA (inventory-ai), II (inventory-infra), MS (msft-strategy), SI (silicon-infra), PR (pricing), GP (google-portfolio), LM (ledger-msft), LG (ledger-google), IN (independent) and JP (japac).
  - Deliverable items are written as the file and its own reference: "02 OQ 3" is 02's open question 3, "04 §8 14" is 04's section 8 item 14, "12 item 14" is the fourteenth price or input that 12 had to assume, "09 MS-CM-01" is an action in 09, and "07 [INPUT]" is an `[INPUT]` item in 07.
- **Gaps that only record a limit.** These are not questions. They are covered in section 2: the search quota (LM 12, IN 15, JP 1) and blocked sources.
- **Resolved gaps.** Gaps already settled elsewhere in the study are listed in section 7.12.
- **Google-internal data.** Where a question needs it, the "What would settle it" column says `[INPUT: …]` and names the data and the accountable function.

**Count.** 135 questions in ten themes. 61 need Google-internal data. The rest can be settled from public sources as they appear, often on a dated re-check.

### 7.2 Microsoft announcements and event coverage

| ID | Question | Why it matters | What would settle it | Raised in |
|---|---|---|---|---|
| A1 | Is GPT-6.2 GA on Foundry, in which regions, and with provisioned throughput? | Its GA rests on the keynote and InfoQ. 02, 03, 06, 07 and 12 use it as a live product | A Microsoft model page, the Learn region table or a provisioned-throughput row. Re-check 2027-01-15 | IA 1, PR 11, 04 §8 8, R-01 |
| A2 | Are the Work IQ plugins for OpenAI and Anthropic assistants GA, and when do the IQ business plugins leave Frontier? | Rival assistants reaching Microsoft 365 context is central to 05 outcome (ii) and to MS-BET-1 | A GA note in the Book of News, Learn or Message Center. Re-check 2027-02-17 | IA 13, 02 OQ 4, 04 §8 9, R-02 |
| A3 | Does Copilot Code reach GA in December, and at what price? | Sets the date for 02's status and 04's ledger verdict | The Copilot blog or Learn. Re-check 2027-01-15 for GA and 2027-04-30 for price | IA 13, 02 OQ 1, 04 §8 13, R-03 |
| A4 | What do Autopilot, Workspaces, Today, Programmed Training, Managed Compute GPUs, Foundry IQ Serverless and Windows 365 for Agents cost? | The economics of Microsoft's agent model (05-B) and the credit scenarios in 11 depend on these prices | An update to the Copilot Credits Guide, the Microsoft 365 Copilot price page or the Azure price pages | IA 8, 02 OQ 1 |
| A5 | What is Contact Center Intelligence: status, price and CCaaS partners beyond Genesys? | One secondary source. W4 excludes it | A Microsoft primary post and price page | IA 15, 02 OQ 5, 12 item 13 |
| A6 | Are Foundry Local and GitHub Enterprise Local GA? | 03 rates sovereign coding as Insufficient evidence because of this | A Microsoft GA post or a Learn page without "preview". Re-check 2027-01-15, then 2027-04-30 | II 20, 02 OQ 6, 04 §8 10, R-19 |
| A7 | What did Copilot Studio, Power Platform and GitHub Universe announce? | The inventory is a floor where these were not captured | The Copilot Studio blog, the Power Platform blog and the github.blog Universe post | IA 6, IA 12 |
| A8 | What is the current status of Researcher, Analyst, Agent Mode in Office apps, Office Agent and Copilot Notebooks? | They may have been folded into Cowork or Workspaces, which changes the inventory and 03 | Learn pages or the Microsoft 365 roadmap | IA 5 |
| A9 | What is the status of Microsoft Agent Framework, the successor to Semantic Kernel and AutoGen? | Agent-development tooling is a 03 row | Learn or GitHub release notes | IA 4 |
| A10 | How did Microsoft's Ignite 2025 "agentic OS" commitments for Windows fare: MCP on Windows, agent connectors, agent workspace, Recall and Copilot Mode in Edge? | Not audited as separate ledger entries. 09 names a slip as the trigger for Chrome as the agent surface | Windows release notes and the Windows blog. Re-check 2027-03-31 | IA 11, LM 11, 04 §8 16 |
| A11 | What did Microsoft announce in networking, storage, AI Search, Container Apps serverless GPUs, Azure Databricks and SQL Server? | The infrastructure inventory has gaps where the Book of News had no section | Azure Updates and service blogs for the event window | II 2, II 9, II 10, II 11 |
| A12 | When will Vera Rubin NVL72 and ND MI455X v7 be available on Azure, in which regions and at what price? | 03 and 06 compare accelerator availability. No SKU, region or price exists for either | The Azure VM documentation and the Retail Prices API | II 4, II 5, SI 4 |
| A13 | What does Microsoft Perception cost, and how does it relate to Security Copilot units in E5 and E7? | Security bundling is a 09 concession and a 06 gap | The Perception product and price pages | II 7 |
| A14 | What did Fabric announce, how many Fabric customers are there, and when did mirroring of Cosmos DB, PostgreSQL and SQL Server reach GA? | W8 and the data-estate rows in 03 rest on Fabric's scale | The Fabric blog and Learn release notes | II 8, LM 10 |
| A15 | Did Saudi Arabia East go live in November 2026? | A dated region commitment in the ledger | The Azure region list. Re-check 2027-01-15 | II 14, 04 §8 15 |
| A16 | Does Microsoft 365 Copilot local inferencing reach GA in Australia, India, the UAE, the UK and the US by the end of 2026? | Residency is a deal factor in JAPAC (13) and a ledger item (04) | Roadmap item RM571886 and the Microsoft 365 roadmap. Re-check 2027-01-15 | II 15, JP 5, 04 §8 7, 13 OQ 3 |
| A17 | When do the Copilot and Teams integrations with Salesforce reach GA, and what happened to the ten Dynamics 365 autonomous agents and to Dynamics and Dragon Copilot prices? | Business applications are a 09 concession; the integrations decide how much of that estate Copilot reaches | Microsoft and Salesforce GA notes; Dynamics release plans and price pages | 02 OQ 13, LM 7, PR 8, R-11, R-21 |
| A18 | Which SKU and price apply to Copilot bought without Microsoft 365? | Sets the price of Copilot for Workspace customers in W3B | The Microsoft 365 Copilot price page | 02 OQ 15 |
| A19 | Which other models came to Foundry in the Ignite window, and is Claude Mythos 5.2 gated there? | The model-breadth row in 03 | The Foundry model catalog and Anthropic's announcement | IA 2, IA 3, MS 10 |
| A20 | Are HorizonDB customer-managed keys GA, and what do HorizonDB, Fabric HorizonDB and Blob Turbo cost? | The database rows in 03 and the data-estate options in W8. Cobalt 200's price is already in the silicon brief (Q-08) | The HorizonDB documentation and the Azure price pages | II 18, II 20, 02 OQ 14, R-06 |

### 7.3 Models and benchmarks

| ID | Question | Why it matters | What would settle it | Raised in |
|---|---|---|---|---|
| B1 | How do MAI Code 2, MAI Image 2.7, MAI Cyber 2 Flash, MAI-Thinking-1, Copilot Fusion and Phi score on independent benchmarks? | 05-C turns on whether an MAI model reaches the frontier. 01 lists it as an assessment-changing event | An Artificial Analysis, SWE-bench, Terminal-Bench or tau-bench result | IA 14, IN 9, LM 4, 02 OQ 10, 05-C |
| B2 | What will MAI Code 2 cost after its promotion ends on 2027-05-17, and does its price-performance hold at list? | Microsoft's "5%" claim rests on the promotion (R-16) | The GitHub price page after 2027-05-17, and 90 days of independent results. Re-check 2027-05-18 and 2027-08-15 | 02 OQ 10, 04 §8 17, 12 item 5 |
| B3 | Does Copilot Fusion route between Gemini models? | Bears on MS-D1, Gemini inside Microsoft's surfaces | Microsoft's Fusion documentation | 02 OQ 11, 09 MS-D1 |
| B4 | Why does Artificial Analysis measure Claude Sonnet 5.5 as costing more per task on Google than on Azure? | It moves five workloads in 12 and supports a Microsoft rebuttal | A second harness, or Google's own measurement. [INPUT: Agent Platform Claude cost per task on production traffic; Cloud AI product management] | IN 10, SI 11, 12 item 29, 07 [INPUT], 12 [INPUT] |
| B5 | What does Gemini cost per task against GPT-6.2 Sol on customer-representative work? | Sol's $1.01 per task on Artificial Analysis gives W6 0.17x. 09 makes Sol the cost benchmark | [INPUT: Gemini cost per task against Sol on customer tasks; Gemini model product management] | 07 [INPUT], 09 risks, 12 W6 |
| B6 | How many tokens does Gemini 4 Hydrogen use per task on customer traffic? | W1B and W6 assume equal tokens per request | [INPUT: Hydrogen tokens per task on customer traffic; Cloud AI product management] | 12 [INPUT] |
| B7 | When will Gemini's agentic and coding scores reach a stated target? | 01 and 06 name the agentic gap as the main model gap | [INPUT: date and target for Gemini agentic and coding scores; Google DeepMind with Cloud AI product management] | 07 [INPUT], 01 |
| B8 | Which features does Web IQ's $1 tier include, how does its quality compare with Grounding with Google Search, and how should Google respond on price? | Web IQ lists at about one-fourteenth of Google's price (M-46) | A tier-matched quality test. [INPUT: response on grounding price and units if Web IQ gains share; Cloud AI pricing] | 02 OQ 12, 07 [INPUT] |
| B9 | How fast and cheap is Microsoft-Decision-1.1 when measured? | Blog and stage multiples disagree (R-12) | An independent measurement of the router | IA 13 |
| B10 | What will MAI Realtime 1 cost at GA? | At its preview price it brings W4 from 2.63x to 1.03x on AI | The Azure price page at GA | 12 item 12 |
| B11 | How accurately does Gemini Enterprise retrieve Microsoft 365 content compared with Copilot? | The coexistence bet (MS-BET-1) depends on it | [INPUT: retrieval accuracy on Microsoft 365 content against Copilot on the same test set; Gemini Enterprise product management] | 07 [INPUT] |

### 7.4 Silicon, capacity and infrastructure

| ID | Question | Why it matters | What would settle it | Raised in |
|---|---|---|---|---|
| C1 | Does Maia 200 serve Foundry and GitHub Copilot by 2026-12-31, and can a customer select it? | A dated ledger promise (PD-MSFT-003) and the base of Microsoft's silicon claims | A Microsoft statement or a selectable SKU. Re-check 2027-01-15 | II 6, SI 3, LM 3, 02 OQ 7, 04 §8 1 |
| C2 | How does Maia perform when measured independently, and is there a rentable SKU? | All Maia efficiency figures are Microsoft claims. 01 and 05-D name an independent result as decisive | Maia in MLPerf or on InferenceX; a Maia SKU in the Retail Prices API; an analyst TCO study | SI 1, SI 2, SI 12, 05-D |
| C3 | Does Cobalt 200 reach 23 regions, and on what dates? | A dated promise in 04 | The Azure region and VM pages. Re-check 2027-01-15 | II 20, 04 §8 2, R-05 |
| C4 | How large are the Fairwater sites (GPUs, megawatts, go-live dates), and how widely are microfluidic cooling and Azure Boost deployed? | Capacity claims in 11 and 05 rest on undisclosed figures | Microsoft disclosures or filings | II 3, SI 5, SI 13 |
| C5 | How many GB300 systems has Microsoft deployed, and what do GB300, Vera Rubin and MI355X instances cost? | 03 compares accelerator prices only where list prices exist | The Retail Prices API and Microsoft disclosures | SI 4 |
| C6 | What are Microsoft's neocloud contracts worth, and how far have they been cut? | Neocloud share is a 05 input (M-33). The Bloomberg report was read through summaries | Neocloud filings read in EDGAR; Microsoft's 10-Q | SI 7, SI 8, MS 7 |
| C7 | Does Maia 300 use OpenAI or Broadcom chip IP? | Microsoft holds hardware-IP rights from OpenAI | A Microsoft or OpenAI statement | SI 6 |
| C8 | What are Azure's MLPerf Inference v6.1 values, and will Ironwood submit an Inference result? | Ironwood has a Training result but no Inference result | The MLCommons results tables. [INPUT: Ironwood MLPerf Inference submission plan; Cloud TPU product management] | SI 9, 07 [INPUT] |
| C9 | What does a successful task cost on each company's own silicon, and what is Gemini's training efficiency? | The study compares silicon by list price and MLPerf only | An independent cost-per-task study of one model on TPU and GPU with hardware disclosed | SI 10, SI 14, 05-D |
| C10 | Do TPU 8t and 8i reach GA with prices and zones by 2026-12-31, or does Google reset the date in public? | A Google ledger promise (PD-G-017) and a re:Invent P0 | The Cloud TPU release notes. Re-check 2027-01-02. [INPUT: TPU 8t and 8i GA date, zones and prices that can be stated publicly; Cloud TPU product management] | 02 OQ 20, 04 §8 3, 06 [INPUT], 07 [INPUT] |
| C11 | How much Ironwood and Gemini 4 serving capacity can Google offer customers: above 2,048 chips, without anchor-lab commitments, in Tokyo and Singapore, and as latency headroom? | W7A depends on obtainable capacity. BET-3, MS-PE-06 and the APAC actions depend on it. JP 10 found no capacity data for either company | [INPUT: Ironwood and Gemini 4 capacity by region and quarter, with lead times and headroom; Cloud TPU capacity planning] | JP 10, 07 [INPUT], 08 [INPUT], 09 [INPUT], 13 OQ 12 |
| C12 | What does Google's GB200 instance cost at list? | 06 gap G-MS-23; W7 compares Ironwood with Azure's GB200 only | [INPUT: a published GB200 list price; Compute pricing] | 07 [INPUT] |

### 7.5 Prices, quotas and commercial terms

| ID | Question | Why it matters | What would settle it | Raised in |
|---|---|---|---|---|
| D1 | What are the AI Flex Plan's discount tiers, minimum, term and drawdown rules? Do Azure consumption commitments count, and do third-party models draw down? | One commitment across Copilot, Foundry, GitHub and Security Copilot is Microsoft's procurement edge (09 MS-D3) | The Copilot Credits Guide or licensing terms. [INPUT: AI Flex Plan and enterprise-agreement discount terms in target accounts; Google Cloud sales finance] | 02 OQ 2, 07 [INPUT] |
| D2 | Has usage-based billing become the default for Copilot Business through CSP, with a 4,000-credit cap? | 04, 05, 11 and 13 use it; 02 excludes it for lack of a licensing page (Q-06) | The December Copilot Credits Guide, Partner Center announcements or the CSP licensing guide | 02 OQ 3 |
| D3 | What does Azure AI Gateway cost after 2027-01-01, and do the 10,000 free requests apply per gateway or per subscription? | W5 assumes $0 in the base case | The Azure API Management price page after 2027-01-01 | II 18, 02 OQ 8, 12 item 18, R-22 |
| D4 | Which models does Microsoft's new latency SLA cover, and what is each model's tokens-per-second target? | Contractual latency terms are a 06 gap and a 09 P0 | The product documentation the SLA references | PR 4, 02 OQ 9, 04 §8 11 |
| D5 | What service limits apply to Microsoft 365 Copilot users? | Usage caps change the value of the seat in W3 | Learn service-description pages | PR 3 |
| D6 | How do Foundry hosted agents meter, and what do agent memory, evaluations and the Agent 365 control plane cost? | **Swing** for W5 (2.24x on wall time) | Learn metering documentation; meter readings. [INPUT: Foundry hosted-agent meter readings for an idle-heavy session; Cloud AI competitive engineering] | PR 1, 12 items 14 and 15, 12 [INPUT] |
| D7 | How does Cosmos DB bill standard and serverless capacity, and is vector search billed separately? | W5 prices agent memory as Cosmos DB | The Cosmos DB price page | PR 2, 12 item 15 |
| D8 | What do Azure AI Content Safety and Prompt Shields cost? | Set equal to Model Armor in 12 so it creates no gap | The Azure price page | 12 item 1 |
| D9 | What does GitHub charge in AI credits for Claude Opus tokens, and what do GitHub Enterprise Cloud seats and runner minutes cost? | **Swing** for W2: 1.3x of API list gives parity | GitHub's billing documentation and price pages | PR 9, 12 items 2 to 4 |
| D10 | What do provisioned throughput units and Gemini GSUs deliver per unit, and is there a PTU row for GPT-6.2? | No PTU-against-GSU cost comparison is possible from list prices | The Azure PTU table; Vertex AI provisioned-throughput prices | PR 10, PR 11 |
| D11 | What are the list prices for Workspace Enterprise, Gemini Enterprise Plus and Frontline, Gemini Enterprise pay-as-you-go, AI Ultra Access, and Jules and Antigravity enterprise plans? | Google's own price gaps weaken 03's commercial rows and 07's price rebuttals | [INPUT: all Gemini Enterprise and Antigravity list prices on one public page; Gemini Enterprise pricing] | PR 5, PR 6, GP 4, LG 3, 06 [INPUT], 07 [INPUT] |
| D12 | What do Gemini overages cost, and what does a typical user of each persona spend? | W3 assumes $0 in the base case and $15 when heavy | [INPUT: overage prices and typical overage per persona; Workspace and Gemini Enterprise pricing] | 12 item 7, 07 [INPUT] |
| D13 | How much do customers spend on Copilot Credits beyond the seat? | **Swing** for W3A: no metered use gives 1.00x. It also sets 11's credit scenarios | Microsoft disclosure of credit revenue. [INPUT: evidence from accounts shared with Microsoft; Google Cloud sales] | 12 item 6, 13 OQ 6, 05-B, 11 Estimate C |
| D14 | What prices and discounts are actually realized in deals between the two companies? | Every ratio in 12 uses list prices. Small discounts erase Google's lead in W6, W3A, W1A and W8A | [INPUT: realized prices per seat and per token, and Microsoft's offered discounts, in competitive deals; Google Cloud sales finance] | 03 [INPUT], 06 [INPUT], 09 risks, 12 [INPUT] |
| D15 | Which Google products can a Google Cloud commitment fund today, and can one commitment span Workspace, Gemini Enterprise, Agent Platform and Antigravity? | Google's answer to the AI Flex Plan (09 MS-CM-01 and MS-D3) | [INPUT: which products draw down a Google Cloud commitment today, and the terms for a single AI commitment; Google Cloud commercial] | 02 OQ 21, 05 [INPUT], 06 [INPUT], 07 [INPUT], 09 MS-CM-01, 13 OQ 13 |
| D16 | Over what term could Google commit to no per-action meter on everyday AI in Workspace and Gemini Enterprise seats, and what is Google's 2027 price roadmap? | The flat-seat counter-position (09 MS-CM-02, MS-D4) turns W3B's 2.5x into a public offer | [INPUT: term of a flat-seat commitment and a published 2027 price roadmap; Workspace pricing with Cloud AI pricing] | 09 MS-CM-02, 07 [INPUT] |
| D17 | What does CX Agent Studio cost by tier, when is it GA, and what containment do named customers achieve? | **Swing** for W4: the packaged route gives 0.26x | The CX Agent Studio price page and release notes. [INPUT: containment rates at named customers; Customer Engagement Suite product management] | GP 10, 12 item 11, 02 OQ 19, 07 [INPUT] |
| D18 | When does Gemini 4 Live reach GA on Agent Platform, and what does Live cost per conversation hour? | The W4 ratio swings from 1.67x to 3.39x across the Live price range | A Live price page. [INPUT: Live list-price cost per conversation hour on customer call recordings, and the Agent Platform GA date; Cloud AI product management] | 12 item 10, 06 [INPUT], 12 [INPUT], R-23 |
| D19 | What does BigQuery charge to query OneLake and ADLS data in place, and how much is pushed down? | **Swing** for W8B (Google at 1.15x with 1% egress) | [INPUT: BigQuery cross-cloud pricing and push-down rates on an Azure estate; BigQuery pricing] | 12 items 22 to 24, 07 [INPUT], 12 [INPUT] |
| D20 | What does a suite migration from Microsoft 365 to Workspace cost? | W3B rises to 3.93x at $20 a user-month | [INPUT: a migration quote; Workspace professional services] | 12 item 9, 12 [INPUT] |
| D21 | What credits do Microsoft and Google offer startups, and how do credits show up in competitive deals? | W1A is 1.72x with Google's credits netted and Microsoft's not captured | Microsoft for Startups terms. [INPUT: startup win and loss data against Azure, and whether Azure credits appear in deals; Google for Startups] | 12 item 28, 11 [INPUT] |
| D22 | What do enterprises pay for Microsoft 365 Copilot in yen, rupees, won and Australian dollars, and are there regional discounts? | 13 compares JAPAC prices in US dollars only | Local price pages or partner price lists | JP 7, 13 OQ 15 |
| D23 | What EU price factors apply to Foundry Agent Service, Agent Runtime and Claude in an EU Data Zone? | **Swing** for W6: Claude in an EU Data Zone at 1.1x gives 0.94x | The Foundry and Agent Runtime EU price rows | 12 items 19 to 21 |
| D24 | Do the amended Microsoft–OpenAI terms leave any commercial route for OpenAI models on Google Cloud? | 09 concedes OpenAI's proprietary models and 03 rates the row Structurally disadvantaged (R-10) | A change in OpenAI's distribution terms. [INPUT: a legal reading of whether any route exists; Cloud legal with Cloud AI partnerships] | 06 [INPUT], R-10 |

### 7.6 Financials

| ID | Question | Why it matters | What would settle it | Raised in |
|---|---|---|---|---|
| E1 | How many paid Microsoft 365 Copilot seats and GitHub Copilot users are there, and will Microsoft restore a seat figure? | Seat share (M-40) supports conclusions in 05, 06, 07, 08 and 13 | The FY27 Q2 earnings call, expected late January 2027 | IA 7, 04 §8 5, 05-A, 05-G |
| E2 | What do "use" and "agents" mean in the companies' adoption claims (80% of the Fortune 500 for Cowork; nearly 90% of the Fortune 100 for Gemini Enterprise; 50M agents)? | Undefined metrics cannot be compared | Definitions from either company | 04 §8 6 |
| E3 | How did Microsoft's FY27 segment changes recast Azure and Microsoft 365? | Growth comparisons in 11 rely on secondary commentary | The "Segments and Investor Metrics" deck | MS 1 |
| E4 | Do the 10-Q figures match press reports: $10.0B of OpenAI revenue and a $7.2B receivable? | 11's OpenAI exposure | The FY27 Q1 10-Q in EDGAR | MS 2 |
| E5 | How many points of Azure growth come from AI? | Not disclosed for six quarters | Microsoft disclosure | MS 3 |
| E6 | What share of Microsoft's commercial backlog is OpenAI? | 11 Estimate A puts it near 40% | Microsoft disclosure | MS 4, 11 Estimate A |
| E7 | What is the cap on OpenAI's revenue share to Microsoft? | 05 uses 10–20% (M-35) | Disclosure by either party | MS 5 |
| E8 | What is Microsoft's funded stake in Anthropic, and at what carrying value? | Only a $3.2B gain is known | Microsoft filings | MS 6 |
| E9 | How large is GitHub Copilot's revenue, and is Cursor above $4B ARR? | Coding-market share in 05 and 06 | Microsoft disclosure; a primary Cursor source | IN 14 |
| E10 | What do Google's internal baselines show for the bets: Workspace seats with Gemini, Gemini Enterprise seats in Microsoft 365 accounts, Agent Platform tokens by model family and TPU system sales? | 08 sizes every bet against these | [INPUT: current revenue, growth and gross margin for each line, and revenue at maturity; Google Cloud finance] | 08 [INPUT] |
| E11 | What share of Google Cloud's backlog and TPU revenue comes from anchor AI labs, and from customers who also buy Azure compute? | Concentration risk mirrors Microsoft's OpenAI exposure | [INPUT: share of backlog tied to anchor labs, and TPU revenue by quarter; Google Cloud finance] | 07 [INPUT], 08 [INPUT] |

### 7.7 Google portfolio

| ID | Question | Why it matters | What would settle it | Raised in |
|---|---|---|---|---|
| F1 | What is the Gemini agent's stage, editions, price and date, and has its Microsoft 365 surface shipped? | It is Announced (undated) on public evidence | Release notes. [INPUT: Gemini agent GA date, editions and price; product management] | GP 1, 02 OQ 16, 06 [INPUT] |
| F2 | Will Google ship an Outlook add-in, an Office add-in or a Teams app for Gemini Enterprise? | In-app presence decides coexistence deals (MS-BET-1, 09 MS-PE-01) | [INPUT: dated roadmap for Outlook and Teams add-ins; Gemini Enterprise product management] | GP 2, 07 [INPUT] |
| F3 | When will Gemini Enterprise and Chrome DLP honor Purview and MIP labels, and does Microsoft 365 migration preserve labels and encrypted mail? | Purview is the policy source in Microsoft estates (09 MS-PE-03) | Release notes. [INPUT: ship dates for MIP integration in Chrome DLP and label honoring in the Microsoft 365 data store; Gemini Enterprise product management] | GP 6, 06 [INPUT], 07 [INPUT] |
| F4 | Which Workspace AI features are GA: AI Inbox, AI Overviews in Gmail, the Next '26 Docs and Sheets features, Slides generation and Workspace Intelligence? | 03's suite rows | Workspace Updates and release notes | GP 3 |
| F5 | When will the cross-cloud Agent Gateway govern agents on AKS and EKS, at what price, and does it interoperate with Agent 365 and Entra Agent ID? | 09 MS-D2 recommends interoperating | [INPUT: GA date, price, tested interoperability and preview demand; Agent Platform product management] | 02 OQ 17, 06 [INPUT], 07 [INPUT] |
| F6 | What is Agent Identity's stage, scope and roadmap? | Agent identity is a recorded deal blocker question (G12) | [INPUT: Agent Identity stage, scope and roadmap; Cloud IAM product management] | 07 [INPUT] |
| F7 | Will Google offer a financially backed latency SLA for Gemini 4, a 99.9% availability SLA for committed capacity, and published SLAs for Workspace and Gemini Enterprise? | Microsoft now has a latency SLA (D4). The Google SLO covers Gemini 2.5 only (R-15) | [INPUT: latency and availability terms, and whether custom terms are offered today; Cloud AI product management with Cloud legal] | PR 7, 02 OQ 18, 04 §8 11, 06 [INPUT], 07 [INPUT], 09 [INPUT] |
| F8 | Why is Gemini 4 Neon gated, and when will it be GA without gating? | Neon is Google's top model on Artificial Analysis among the compared set | [INPUT: the reason for gating and the date for ungated GA with regions; Cloud AI product management] | 06 [INPUT], 07 [INPUT] |
| F9 | How is the Code Assist migration to Antigravity going, and will Google commit to Antigravity's continuity? | MS-P0-1 in 09; developer trust after four retirements | [INPUT: Code Assist entitlement holders on 2026-10-09, migration and loss baselines, Antigravity seats, weekly users by segment, merge rates, and a 24-month continuity commitment; Antigravity product management] | 01 [INPUT], 06 [INPUT], 07 [INPUT], 09 MS-P0-1 |
| F10 | When do the Gemini CLI and Jules shut down, what happens to Colab, Android Studio and the GitHub code-review app, and how much notice did customers get? | The ledger's developer-tool verdicts and 09's stop list | Google's sunset pages. [INPUT: notice given for Jules, Code Assist and Firebase Studio, and customers affected by each Gemini retirement; developer products] | GP 8, 06 [INPUT], 09 [INPUT], R-32 |
| F11 | Are Gemini models available inside GitHub Copilot and other coding tools, on what terms, and how many tokens flow through them? | 09 MS-D1 recommends supplying coding tools | [INPUT: Gemini's status, terms and token volume in third-party coding tools; Cloud AI partnerships] | 06 [INPUT], 07 [INPUT], 09 [INPUT] |
| F12 | What is the status of the Security Operations agents, Security Command Center agent discovery, Sensitive Data Protection and Mandiant, and how do the agents perform? | Security is a 09 concession, but agent results set the counter | [INPUT: GA status, adoption and incident-replay results of the agents; Google Security Operations product management] | GP 7, 06 [INPUT], 07 [INPUT] |
| F13 | What is the status of Spanner AI features and the BigQuery Data Science Agent, and how does AlloyDB compare with HorizonDB? | The data-estate rows in 03 and W8 | Release notes. [INPUT: AlloyDB against HorizonDB at matched cost on a published workload; Cloud databases product management] | GP 9, 07 [INPUT] |
| F14 | What is the GA status, price and reference base of Gemini Enterprise for Customer Experience? | The CX rows in 03 and W4 | [INPUT: GA status, pricing and reference customers; Customer Engagement Suite product management] | 06 [INPUT] |
| F15 | What is the state of Chrome Enterprise, ChromeOS and Googlebook: browser share, fleet management, end-of-life plans, Android Enterprise AI and agent usage in Chrome? | 09 uses Chrome as the agent surface on Windows endpoints | Public share data and release notes. [INPUT: Chrome Enterprise agent usage; Chrome Enterprise product management] | GP 11, LG 6, LG 7, 04 §8 4, 08 [INPUT], 09 [INPUT] |
| F16 | Will Google date SAP, Workday and ServiceNow agent integrations, and can Gemini Enterprise reach Dynamics and Microsoft's business plugins? | Business applications are a 09 concession; integrations are the substitute | [INPUT: dated integrations and access terms; Google Cloud partner engineering and Gemini Enterprise partnerships] | 07 [INPUT], 06 [INPUT] |
| F17 | What happened to Google's unclosed ledger items: "attend for me", Meet client-side encryption GA, Computer Use GA in the Gemini API, and Gemini Enterprise Business GA? | UNVERIFIABLE entries in 04 | Primary Google pages | LG 1, LG 2, LG 4, LG 10, 04 §8 12, 04 §8 14 |
| F18 | Does Gemini Enterprise process data in Australia? | An earlier locations page listed Australia; the current one does not (R-31) | Google's locations page or product confirmation | 03 conflict 13 |

### 7.8 Adoption, analysts and customers

| ID | Question | Why it matters | What would settle it | Raised in |
|---|---|---|---|---|
| G1 | What do Gartner's 2026 Copilot survey and its "Assessing Impact and Value in 2026" note say? | No current Gartner adoption figure is in the study | Licensed access to the reports | IN 1 |
| G2 | Where do Microsoft and Google sit in the 2026 Gartner and Forrester reports on AI platforms, conversational AI, data science, analytics and SIEM? | Analyst positions are a procurement input | Published placements or vendor reprints. [INPUT: Google's placements in the 2026 agent-platform reports; analyst relations] | IN 2, IN 3, IN 4, 06 [INPUT] |
| G3 | What do the UBS, Jefferies and Morgan Stanley CIO surveys show? | A second survey would test Morning Consult | Public summaries | IN 5 |
| G4 | What do the Microsoft-commissioned Forrester TEI and GigaOm studies claim? | They are MSFT-CLAIM by construction but shape buyer views | The studies themselves | IN 6 |
| G5 | What do IT administrators say on Reddit and similar forums? | Community evidence skews to developers | Manual review of the forums | IN 7 |
| G6 | What do Directions on Microsoft, Stratechery, The Information and The Ken say about Ignite? | Expert commercial analysis is thin | Licensed access | IN 8 |
| G7 | Has any named enterprise canceled Microsoft 365 Copilot in 2026? | Preference evidence is anecdotal | Press reports or customer statements | IN 13 |
| G8 | Are Microsoft's named customers (Chevron, BlackRock, Unilever, AT&T, Lilly and others) in production as stated? | Customer claims are MSFT-CLAIM | Customer statements or independent reporting | IA 10 |
| G9 | How many paid Workspace seats are there, and how many users use Gemini in Workspace, Workspace Studio, Gemini in Chrome and Gemini for Government? | Google has no public adoption figure either (01) | Alphabet disclosure. [INPUT: Workspace net seat adds and seats with Gemini by segment, and switching wins from Microsoft 365; Workspace finance] | GP 5, GP 13, LG 8, 08 [INPUT] |
| G10 | How many Gemini Enterprise seats are paid, at what realized price, with what weekly use and retention, and how many sit in Microsoft 365 tenants at firms of 5,000 or more staff? | 05-A, 06 and the coexistence bet depend on it | [INPUT: paid seats, realized price, weekly active users as a share of seats, retention, and use of the Microsoft 365 data store; Gemini Enterprise product management] | 05 [INPUT], 06 [INPUT], 07 [INPUT], 08 [INPUT] |
| G11 | How does Google win and lose against Microsoft, by reason, segment, region, license tier and JAPAC market? | Every prioritization in 06 and 09 assumes a loss pattern the public record cannot show | [INPUT: win and loss records naming Microsoft, by reason code, segment, region, country and E5 or E7 tier, including losses to Copilot in Microsoft 365 estates since 2026-07-01; Google Cloud competitive intelligence] | 01 [INPUT], 05 [INPUT], 06 [INPUT], 07 [INPUT], 09 [INPUT], 11 [INPUT], 13 OQ 1 |
| G12 | How often are Entra, Intune, Purview, agent identity or Agent 365 recorded blockers, and how many Google customers use Entra as their identity provider? | MS-D2 and MS-BET-1 assume interoperability matters | [INPUT: deals with these recorded blockers, Entra's share as identity provider, and Google agents in production beside Agent 365; Google Cloud competitive intelligence] | 06 [INPUT] |
| G13 | Will an independent evaluation of Gemini in Workspace match the DWP and HMRC studies, and how many tasks per user-week are accepted? | The value side of W3 has evidence for Copilot only | [INPUT: an independent evaluation and accepted tasks per user-week by edition and size; Workspace marketing with an independent evaluator] | 07 [INPUT] |
| G14 | How strong is Google's partner channel against Microsoft's CSP and GSI partners, and how is AI selling paid? | 05-H on sales motion | [INPUT: certified practitioners at top GSIs, partner-sourced revenue, and partner win and loss data; partner organization] | 05-H, 06 [INPUT], 11 [INPUT] |
| G15 | How many Gemini API developers become Google Cloud billing accounts? | The startup and developer funnel in 06 | [INPUT: conversion rate; developer relations with Cloud finance] | 06 [INPUT] |
| G16 | How well does Google's field cover Microsoft 365 E5 accounts, and how many target accounts hold material data in BigQuery, Fabric or both? | 05 recommends coverage only where it exists; 08 sizes the data bets on it | [INPUT: field and partner coverage of E5 accounts and the share of target accounts by data estate; sales operations] | 05 [INPUT], 08 [INPUT] |
| G17 | Would Workspace switching wins fall in accounts that run the coexistence play? | A 09 risk: coexistence may entrench Microsoft 365 | [INPUT: Workspace switching wins in accounts running MS-GT-01; Workspace sales] | 09 [INPUT] |

### 7.9 Reliability, security and regulation

| ID | Question | Why it matters | What would settle it | Raised in |
|---|---|---|---|---|
| H1 | What does Microsoft's final post-incident review say about the November outage, and how do Foundry and Workspace outages compare? | Duration estimates range from 12 to 36 hours. 09 advises against using the outage as an attack | The final review; systematic status-history checks for Azure OpenAI, Foundry and Workspace | II 17, IN 12, R-35 |
| H2 | How far has Microsoft's Secure Future Initiative progressed, and has anyone assessed it independently? | Security posture is a 03 and 06 row | A November SFI report; an independent audit; the CSRB's status | II 12, LM 6, IN 11 |
| H3 | How do the ACCC case against Microsoft, the CMA strategic-market-status decision and the DMA designation conclude? | 01 and 09 treat remedies as upside only | The decisions. The CMA decision is due 2027-02-13 | LM 5, LG 9, 09 risks |
| H4 | What AI does Microsoft offer in Azure Government and the classified clouds, and what is the state of Google's sovereign offers: S3NS, Google Cloud Dedicated Germany, T-Systems tiers and Google Distributed Cloud air-gapped? | Sovereign buyers compare like with like | Public announcements. [INPUT: GDC air-gapped price, lead time and SLA, EU sovereign-partner coverage, and sovereign pipeline by country and product; sovereign cloud go-to-market] | II 13, GP 12, LG 5, 07 [INPUT], 08 [INPUT] |
| H5 | When will Gemini features be included in Workspace's Data Region Edition, and what has their exclusion cost? | Regulated EU buyers compare Gemini outside the boundary with Copilot inside it (09 MS-D5) | [INPUT: a date for Gemini in the Data Region Edition and EU tenders lost or not bid because of the exclusion; Workspace product management] | 06 [INPUT], 07 [INPUT], 09 MS-D5 |

### 7.10 JAPAC

| ID | Question | Why it matters | What would settle it | Raised in |
|---|---|---|---|---|
| I1 | What are Azure's and Google Cloud's shares by JAPAC country, and how does Microsoft sell there through EAs and CSP? | 13 has no country share data | Market data. [INPUT: reseller coverage by country; partner organization] | JP 2, 13 OQ 4 |
| I2 | Where has residency or model lifecycle decided a regulated deal in Japan, Australia or India? | 13's residency argument and 08's sovereign bet | [INPUT: regulated deals where residency or lifecycle was recorded, in-region provisioned-throughput uptake, and losses to Azure on APAC-bloc processing, by country; Google Cloud competitive intelligence] | 13 OQ 2, 06 [INPUT], 08 [INPUT] |
| I3 | When did Foundry's APAC Data Zone launch, and which countries are in it? Was the Taiwan region first announced in 2020? | Sets the comparison for Gemini in-country processing | Learn documentation and Microsoft's original announcement | JP 12, 13 OQ 9 |
| I4 | How has APAC Gemini consumption changed since the December price changes? | 13 links JAPAC exposure to list price | [INPUT: APAC Gemini consumption by model and segment before and after 2026-12-01; Cloud AI finance] | 13 OQ 5 |
| I5 | Can Korean enterprise accounts and customers billed in Hong Kong use Claude on Vertex and Agent Platform? | Claude on Foundry excludes them, which gives Google a narrow lead (09 MS-EC-05) | [INPUT: Vertex and Agent Platform Claude terms for Korean enterprise accounts and Hong Kong billing; Cloud legal with product management] | 13 OQ 7, 09 MS-EC-05 |
| I6 | Which Azure OpenAI models does 21Vianet offer, does Microsoft 365 Copilot run there, and did Microsoft's China staffing change? | 13's Greater China section rests on 2024 sources (section 5.1) | Learn documentation for 21Vianet; Microsoft statements | JP 6, 13 OQ 8 |
| I7 | Who supplies the models for Australia's GovAI Chat, and what did Singapore decide on Copilot licenses for the public service? | The APAC public-sector rows in 03 and 13 | Government procurement notices. [INPUT: APAC public-sector pipeline and losses to Microsoft by country; public sector sales] | JP 3, 13 OQ 10, 06 [INPUT] |
| I8 | What is the CSAP status of Azure, KT's Secure Public Cloud and Google in Korea, and does Microsoft have a role in the IndiaAI Mission? | Public-sector eligibility in two growth markets | Government registries and announcements | JP 4, 13 OQ 11 |
| I9 | When will Gemini 4 run in-country in Japan, India and Australia? | 09 MS-PE-07 and MS-PE-08 | [INPUT: in-country processing plan; Cloud AI product management] | 07 [INPUT], 09 [INPUT] |
| I10 | How many JAPAC developers use Antigravity and GitHub, by country? | Developer reach in 13 | Octoverse country tables. [INPUT: Antigravity weekly active users by country; Antigravity product management] | JP 8, 13 OQ 14 |
| I11 | Which local models (Sarashina, PLaMo, EXAONE, HyperCLOVA X, Krutrim, SEA-LION) are in Foundry or Model Garden? | Local-model breadth in 13 | The two catalogs | JP 9 |
| I12 | How do customers in Vietnam and the Philippines buy cloud and AI, and did either company announce anything for JAPAC at Ignite? | Coverage gaps in 13 | Market research; Microsoft's regional news pages | JP 11, JP 13, 13 OQ 16 |

### 7.11 Method

| ID | Question | Why it matters | What would settle it | Raised in |
|---|---|---|---|---|
| J1 | Would a matched re-sample of the two ledgers, with one brief for both companies, change 04's conclusions? | The samples were drawn differently (M-27) | A re-run with a shared brief. [INPUT: whether Cloud AI competitive intelligence wants this done] | 04 §8 18 |
| J2 | Do the 2021–2024 promise sources, the 2023 leadership quotes and Microsoft's consumer Copilot claims read as the ledger quotes them? | They were not re-fetched within the search quota | A re-fetch of each URL | LM 1, LM 8, MS 8 |
| J3 | How large is Microsoft 365's commercial paid-seat base? | The seat-share estimate (M-40) uses about 400M to 500M | Microsoft disclosure | LM 9 |
| J4 | Does a second survey with primary-platform data by company size confirm Morning Consult? | Several conclusions rest on one survey (section 5.2) | A second survey; Google's own telemetry, as 09's verification gates require | 05-G, 09 risks |
| J5 | Are the 17 inconsistencies in section 8.3 fixed before the adversarial review? | The review should test arguments, not typos | Edits by each deliverable's drafting owner | Section 8.3 |

### 7.12 Gaps resolved elsewhere in the study

| Gap | Resolution |
|---|---|
| II 19: Google equivalents taken from the re:Invent study, not re-verified | The google-portfolio brief re-checked the Google statuses used against Microsoft |
| MS 9: Copilot Cowork GA in May or June 2026 | Resolved as mid-2026 (R-04) |
| SI 9, in part: no Ironwood benchmark | Ironwood entered MLPerf Training v6.1 (R-07). No Inference result remains open (C8) |
| IA 13 and II 20, in part: status conflicts | Settled in CONVENTIONS and in 02 (section 8.1). HorizonDB keys and Foundry Local remain open (A20, A6) |
| II 16: earnings transcript not fetched | The strategy brief read the FY27 Q1 transcript through an extraction tool |
| PR 7, in part: no Google SLA captured | The re:Invent Gemini uptime SLA and latency SLO were used (R-15). Workspace SLAs remain open (F7) |
| IN 14, in part: Cursor revenue | The better-sourced figure above $2B was used. The $4B figure remains open (E9) |
| GP 8, in part: Jules shutdown date | 2026-12-31 used at M (R-32) |

## 8. Conflicts and their resolution

### 8.1 Evidence conflicts

The study logged 38 conflicts between sources or between files.

- **R-01 to R-16** are study-wide. CONVENTIONS or more than one deliverable settled them.
- **R-17 to R-38** were settled inside one deliverable.

"Open" means the study chose a wording or a reading and set a re-check, because the evidence to settle the conflict does not exist yet. Each open conflict has a matching question in section 7.

| ID | Topic | What the sources said | Resolution | Status | Where settled |
|---|---|---|---|---|---|
| R-01 | GPT-6.2 status and price | AI inventory: no Microsoft blog and no Azure price; an aggregator gave $2 / $10 for Astra (L). Pricing brief: Astra $8 / $40 and Sol $2 / $10 on the Azure pricing page | "GA per the keynote and InfoQ; priced on the Azure pricing page" (FACT, M) [1][2][3]. The aggregator figure matches Sol's price and is not used | Resolved | CONVENTIONS, 02 |
| R-02 | Work IQ plugins for OpenAI and Anthropic assistants | Microsoft IQ blog: GA [5]. Book of News: "coming soon" [4] | "GA claimed, unconfirmed" | Open: re-check 2027-02-17 (A2) | CONVENTIONS, 02, 04 |
| R-03 | Copilot Code timing | Book of News: GA "planned for December". Copilot blog: "in the coming weeks". AI inventory: Private preview through Frontier | Announced (dated), December 2026 | Open: re-check 2027-01-15 (A3) | CONVENTIONS, 02 |
| R-04 | Copilot Cowork GA date | Secondary sources: May against 16 June 2026 | "GA by mid-2026" | Resolved | CONVENTIONS |
| R-05 | Cobalt 200 regions | Cobalt launch blog: 23 by end-2026 [6]. Book of News: 24 [4] | 14 at GA and 23 targeted, citing the Cobalt blog. CONVENTIONS calls the 24 "one secondary source", although the Book of News is Microsoft's own (Q-09) | Open: re-check 2027-01-15 (C3) | CONVENTIONS, 02, 04 |
| R-06 | HorizonDB customer-managed keys | Book of News: GA [4]. James Serra's roundup: still preview [7] | "Conflicting reports" | Open (A20) | CONVENTIONS, 02 |
| R-07 | MLPerf | The re:Invent study said Ironwood had no MLPerf result. MLPerf Training v6.1 includes Ironwood: 8,192 chips in 1.70 minutes against Azure's 10,240 GB200 in 2.36 minutes on DeepSeek-V3 [9][10] | The Ignite conventions correct the re:Invent study. Use v6.1 and state that Ironwood has no Inference result and Maia no result in any round. The re:Invent line "Ironwood and TPU 8 have none" must not be repeated | Resolved | CONVENTIONS, 03 conflict 2 |
| R-08 | Ironwood GA date | Google's blog of 2025-11-06 announced GA "in the coming weeks". The Cloud TPU release notes show GA on 2026-03-31 [11] | 2026-03-31. No position depends on it | Resolved | CONVENTIONS, 02, 03 conflict 1 |
| R-09 | Gemini Code Assist and stale prices | The pricing brief carries Code Assist prices. Code Assist stopped selling on 2026-10-09 and its entitlement ends 2027-03-31 [12] | Antigravity is the comparator. The Code Assist prices are stale and are never presented as Google's current answer to GitHub Copilot | Resolved | CONVENTIONS |
| R-10 | OpenAI exclusivity and AWS's distribution rights | The re:Invent matrix said Azure kept API exclusivity. The amendment of 2026-04-27 ended it [13]. Since February 2026 AWS has been OpenAI Frontier's "exclusive third-party cloud distribution provider" [14] | Google's lack of OpenAI models now reflects AWS's exclusive distribution rights and the absence of any Google arrangement, not Azure exclusivity. The 03 row stays Structurally disadvantaged on current terms | Resolved; route question open (D24) | CONVENTIONS, 03 conflict 4 |
| R-11 | Salesforce in Copilot ("Copilotforce") | AI inventory: Public preview, with the zero-copy part GA. Infrastructure inventory: GA | Split. Salesforce in Copilot is a preview and Sales Cloud in Teams a pilot; the Data 360 zero-copy query is GA. Never call the partnership GA | Resolved | CONVENTIONS, 02 |
| R-12 | Microsoft-Decision-1.1 speed and cost | Blog: "50x faster and 79x cheaper than GPT-6.1 Sol". Stage recap: "10x faster and 200x cheaper than large LLMs" | Cite the blog as MSFT-CLAIM. Neither figure sets a position | Resolved | 02, 03 conflict 10 |
| R-13 | Copilot seat share | No disclosure since Microsoft's "about 3% at 15M" framing | About 6% at 30M, ESTIMATE. The confidence differs in 02 (Q-05) | Resolved | CONVENTIONS, 11 |
| R-14 | Microsoft ledger totals | The research ledger and 04 disagree on four verdicts | 04 re-rated four entries under rules applied to both companies (section 8.2). CONVENTIONS says to use the re-rated totals. 03 and 05 still use the research totals (Q-01, Q-02) | Resolved | 04, CONVENTIONS |
| R-15 | Google's inference SLA | The Ignite pricing brief captured no Gemini SLA. The re:Invent study captured the Gemini online inference SLA (99.5%, credits of 10%, 25% and 50%) and a latency SLO for Gemini 2.5 only [30] | Use the re:Invent source | Resolved | 02, 03 conflict 3 |
| R-16 | MAI Code 2 price | Microsoft: "96% of Opus 5.5 at 5% of the price" and 40% of GPT-6.1 Sol's price. Independent audit: the 5% uses a 50% promotion that ends 2027-05-17; at list it is about 10% of Opus per task and about 81% of Sol's price [16][17] | Show both. Judgments use the list-price comparison. Microsoft's price claims set no position | Resolved | 02, 03 conflict 9, 12 |
| R-17 | MAI Transcribe 2 price | AI inventory: about $0.10 per audio hour, introductory (secondary, L). Pricing brief: $0.54 on the Azure Retail Prices API | $0.54 (FACT, M). The $0.10 figure is unconfirmed | Resolved | 02 |
| R-18 | Azure Managed Redis 8 | Book of News: preview. Databases blog: "now available" | Public preview | Resolved | 02 |
| R-19 | Foundry Local and GitHub Enterprise Local | InfoQ, citing an MVP newsletter: GA. Microsoft Learn: preview for GitHub Enterprise Local [8] | 02 counts them GA with technical readiness "?". 03 reports a conflict and rates sovereign coding Insufficient evidence. 04 sets re-checks | Open: re-check 2027-01-15 and 2027-04-30 (A6) | 02, 03 conflict 8, 04 |
| R-20 | SAP ECC discovery | Book of News: rolling out. CX Today: private preview [18] | The record counts as GA on the Salesforce migration path; the SAP part is flagged | Resolved | 02 |
| R-21 | Number of Dynamics skills in Copilot | CX Today: 57 or more [18]. Copilot blog: 100 or more | Both MSFT-CLAIM. Not used in any judgment | Resolved | 02 |
| R-22 | Azure AI Gateway free tier | Microsoft pages disagree on whether 10,000 free requests apply per gateway or per subscription. One secondary source gives $500 per gateway-month | Free until 2027-01-01 (FACT). Paid terms unconfirmed (L) | Open (D3) | 02 |
| R-23 | Gemini 4 Live | AI inventory: preview on the Gemini API. The re:Invent Google portfolio: launched on 12-02 or 12-03 on the Gemini API; not on Agent Platform | Launched on the Gemini API; absent from Agent Platform | Open (D18) | 02 |
| R-24 | A5X (Vera Rubin) on Google Cloud | Infrastructure inventory: "GA planned November". The re:Invent Google portfolio: Private preview since 10-21, by reservation | Private preview, by reservation | Resolved | 02 |
| R-25 | Microsoft's AI revenue run-rate | Strategy brief: above $37B in March 2026; no figure in the July or October calls | No Ignite figure. The March figure is cited as MSFT-CLAIM | Resolved | 02 |
| R-26 | Carbon and Argon prices | A re:Invent brief: prices "doubled" on 12-01. Conventions: the launch promotion ended on 2026-11-30 | The end of a promotion, not a list-price increase | Resolved | 03 conflict 5 |
| R-27 | Cross-cloud Agent Gateway stage | One brief: private preview. Agent Platform release notes: Limited Preview from 2026-11-11 | Limited Preview, which maps to PRIVATE-PREVIEW. 02 and 12 still say "Private preview" (Q-07) | Resolved | 03 conflict 6 |
| R-28 | Gemini Enterprise Business seat cap | Sources give 1–300 and 1–500 seats | Not used to set any position (M). The workbook uses 300 users in W3B | Resolved | 03 conflict 7 |
| R-29 | Workspace data regions and Gemini | Workspace processing can be locked to the US or EU, but Gemini features are excluded from the Data Region Edition | The EU suite row is scoped by SKU and rated Behind but recoverable | Resolved; date open (H5) | 03 conflict 11 |
| R-30 | Japan's public sector | The re:Invent study rated it a Google gap against AWS. Against Microsoft, Japan's Government Cloud shows Google with 8 municipalities and Azure with 0 | The re:Invent gap does not carry over. The APAC public-sector row rests on Australia and the suite base | Resolved | 03 conflict 12 |
| R-31 | Gemini Enterprise processing in Australia | An earlier version of Google's locations page listed Australia; the current page does not | Treated as conflicting (M). Japan, India and Singapore are confirmed | Open (F18) | 03 conflict 13 |
| R-32 | Jules shutdown date | Secondary reports: 2026-12-31. TechRadar: a 2027 date, probably an error | 2026-12-31 (M) | Resolved | 03 conflict 14 |
| R-33 | Purview | Purview's data-governance products retire on 2027-11-12 in favor of OneLake catalog governance, while most Ignite Purview items are dated January 2027 | Rated on what is GA today. Its churn is a migration moment, not a Google advantage | Resolved | 03 conflict 15 |
| R-34 | Cursor's revenue | Above $2B ARR in a read source; above $4B (June 2026) in an unread one | Use above $2B | Open (E9) | CONVENTIONS |
| R-35 | Length of the November Microsoft 365 outage | Press estimates of 12 to 36 hours; the final post-incident review was not retrieved | About 24 hours | Open (H1) | CONVENTIONS |
| R-36 | Computer Use GA in the Gemini API | 2026-10-30 in secondary reports; Google's own pages could not be fetched | Kept with a re-check | Open (F17) | 04 |
| R-37 | Cobalt 100 delivery | "Start to roll out early next year to Microsoft's datacenters" can be read as internal rollout or as a customer date | DELIVERED, reading it as internal rollout, as the same wording was read for Maia 100. A strict reading makes it DELAYED by 6.1 months and Microsoft's on-time rate 7 of 11 (63.6%) | Resolved | 04 |
| R-38 | CISPE settlement product | The July 2025 substitute terms could be read as a reduced delivery (PARTIAL) | Stays MISSED-EXPLICIT. No conclusion changes with one entry either way | Resolved | 04 |

### 8.2 Ledger re-ratings

The Microsoft research ledger scored 47 entries. Deliverable 04 re-rated four of them, applying the rules it applies to Google. All four corrections favor accuracy over severity, and no Google verdict needed a change under the same rules.

| Entry | Research verdict | Verdict in 04 | Reason |
|---|---|---|---|
| PD-MSFT-002, Maia successor | DELAYED | DELIVERED | The 2025 target was a reported internal roadmap, not a public commitment. No Google entry is scored against leaked plans. Maia 200 launched 2026-01-26. The reported slip stays in the gap column |
| PD-MSFT-006, capacity | DELAYED | LIMITED-AVAILABILITY | DELAYED requires delivery, and supply has not caught up with demand. CFO guidance is a forecast, not a delivery date. The re:Invent ledger scored AWS and Google capacity the same way |
| PD-MSFT-010, MAI-1-preview | PARTIAL | UNVERIFIABLE | Microsoft promised a rollout "for certain text use cases within Copilot over the coming weeks", not a frontier rank. The rollout cannot be checked |
| PD-MSFT-043, 2022 licensing changes | PARTIAL | DELIVERED | The changes took effect on 2022-10-01 as announced. The CMA's finding of harm concerns the effect, not the delivery |

**Totals after re-rating, Microsoft (47):** DELIVERED 19, UNVERIFIABLE 10, PARTIAL 5, DEPRECATED-REPOSITIONED 5, DELAYED 2, DELIVERED-LIMITED-ADOPTION 2, LIMITED-AVAILABILITY 2, ASPIRATIONAL-NOT-COMMITMENT 1, MISSED-EXPLICIT 1. The research totals were DELIVERED 17, UNVERIFIABLE 9, PARTIAL 7, DEPRECATED-REPOSITIONED 5, DELAYED 4, DELIVERED-LIMITED-ADOPTION 2, LIMITED-AVAILABILITY 1, ASPIRATIONAL-NOT-COMMITMENT 1, MISSED-EXPLICIT 1.

**Google** is unchanged: 23 new entries (DELIVERED 10, DELAYED 5, DEPRECATED-REPOSITIONED 4, PARTIAL 3, UNVERIFIABLE 1), and 57 combined with the re:Invent ledger.

**Considered and not changed.** PD-MSFT-003 (Maia 200) stays LIMITED-AVAILABILITY. PD-MSFT-004 (Cobalt 100) stays DELIVERED (R-37). PD-MSFT-044 (CISPE) stays MISSED-EXPLICIT (R-38).

**Median announcement to GA.** 04 recomputed Microsoft's median for 11 product GAs from exact days as 7.6 months. The research ledger's 7.5 came from rounded months. Several files still say 7.5 (Q-03).

### 8.3 Inconsistencies found while compiling this appendix

These were found by reading the deliverables against each other, CONVENTIONS and the research. None changes a conclusion. Each should be fixed by the deliverable's drafting owner before the adversarial review (J5).

| ID | File and section | Problem | Suggested fix |
|---|---|---|---|
| Q-01 | 03, §12 Delivery, row "Promise-to-delivery record" | Uses the research totals (17 DELIVERED, 9 UNVERIFIABLE, 7 PARTIAL, 4 DELAYED, 1 LIMITED-AVAILABILITY). CONVENTIONS says to use the re-rated totals | Use 19, 10, 5, 5, 2, 2, 2, 1, 1 as in section 8.2 |
| Q-02 | 05, §H "Public evidence", row "Delivery record" | Gives 17 DELIVERED and 4 DELAYED, the research totals | Use 19 DELIVERED and 2 DELAYED |
| Q-03 | CONVENTIONS ("Patterns"); 03 (row on GA against preview, and §12); 05 §H; 07 (introduction to "Expiry and re-check dates", and "Rebuttals Google should not use") | Microsoft's median announcement-to-GA is given as 7.5 months. 04 computes 7.6 from exact days and explains the difference | Use 7.6 months, starting with CONVENTIONS |
| Q-04 | 13, §1 | Labels the Hacker News report of a late Google budget alert [21] INDEPENDENT, M. 03 and 06 label it OTHER-CLAIM | OTHER-CLAIM: it is one customer's unverified report |
| Q-05 | 02, "Notable absences", paid-seat row | Labels the ~6% seat share ESTIMATE, L. CONVENTIONS, 03, 06, 07, 08, 11 and 13 use ESTIMATE, M | Use ESTIMATE, M, or explain the lower confidence |
| Q-06 | 04, PD-MSFT-014 row; 05 (pricing-model row and §H); 11 (pricing model); 13 §1 | State that usage billing is on by default for Copilot Business through CSP from 2026-12-01, most with a 4,000-credit cap. 02 leaves the claim out because the research did not tie it to a licensing page (02 OQ 3). The support differs: 05 and 11 cite the December Copilot Credits Guide and the Book of News for the whole row; 13 cites UC Today [24] and says "reportedly"; 04 cites older Microsoft blogs, the E7 GA post and UC Today | Check the Copilot Credits Guide. If it states the default, cite it in every file and close 02 OQ 3. If not, write "reported" everywhere, as 13 does |
| Q-07 | 02 (deep dive 3 on Agent 365, and the inventory row "Agent governance and identity"); 12 (W6 reference architectures) | Call the cross-cloud Agent Gateway "Private preview". 03, 05, 06, 08 and 13 say "Limited Preview since 2026-11-11" | Use "Limited Preview (gated) since 2026-11-11" everywhere |
| Q-08 | 02, inventory row INF-001, and 02 OQ 14 | Say the Cobalt 200 price pages were not checked and ask its cost. The silicon brief records D4ps_v7 at $0.196 an hour (FACT, H), and 03 and 11 use it | Cite the price and close that part of 02 OQ 14 |
| Q-09 | CONVENTIONS, Cobalt 200 bullet | Says "one secondary source says 24" regions. The research, 02 and 04 attribute 24 to the Book of News [4], a Microsoft primary source | Say "the Book of News says 24; use 23, citing the Cobalt blog" |
| Q-10 | 02, "Conflicts between research files" table; "Notable absences", row on the Secure Future Initiative and Azure Government | Seven conflict rows have no citation: Copilot Code timing, Managed Redis 8, Salesforce, SAP ECC, Dynamics skills, A5X and the Ironwood GA date. The absences row has "–" as its source | Add the sources behind each side, as R-03, R-08, R-11, R-18, R-20, R-21 and R-24 describe. Mark the absences row as a research gap (II 12, II 13) |
| Q-11 | 12, "Prices and inputs that had to be assumed" | The heading says every item is ASSUMPTION or ESTIMATE, but item 5 is INDEPENDENT, item 8 FACT, M and item 12 MSFT-CLAIM. Item 11 (CX Agent Studio) is labeled L while the workbook basis says M. Item 10 (Gemini Live) is an Artificial Analysis measurement [27] while the workbook labels it ASSUMPTION | Reword the heading as "prices and inputs not taken from a list price", and align the labels with the workbook |
| Q-12 | Source lists in 02, 04, 05, 07, 11 | The same source carries different publication dates. Engadget's Copilot+ article [28] is 2025-12-05 in 04 #73 but 2026-12-05 in 05 #108, whose title also drops the "+". The Korean keynote recap [1] is 2026-11-18 in 02 #3, 04 #9 and 13 #3 but 2026-12-05 in 05 #36 and 11 #1, which also titles it differently. Gartner's Agent 365 First Take [29] is 2026-03 in 02 #43 and 04 #3 but 2026-12-05 in 07 #27 and 11 #83. Constellation Research is 2026-11-17 in 02 #40 but 2026-12-05 in 11 #29. The Azure databases blog is 2026-11-17 in 02 and 03 but 2026-12-05 in 05 #90 and 11 #78 | Use the publication date in every list. The register in section 4 uses it |
| Q-13 | Source lists in 02, 04, 07, 12, 13 | A retrieval date is written as a publication date. The Microsoft 365 packaging page is 2026-02-16 elsewhere but 2026-12-05 in 12 #11 and 13 #13. The Vertex AI SLA [30] is 2026-06-30 elsewhere but 2026-12-05 in 12 #43. The Neon model page is 2026-12-04 elsewhere but 2026-12-05 in 12 #56. The Code Assist sunset page [12] is 2026-12-03 elsewhere, 2026-12-05 in 02 #72 and undated in 04 #197. The DBT evaluation is 2025-09 elsewhere and 2025-09-01 in 07 #10 | Give the page's own date, or write "(accessed)" after the retrieval date |
| Q-14 | 02 and 13 source lists | Cite the Reuters original of the "Code Red" report [22], which is paywalled and was not read. 03, 04, 05, 07, 09 and 12 cite BNN Bloomberg's syndication [23], which was read | Cite the syndication, as the research did |
| Q-15 | CONVENTIONS (MLPerf); 03 conflict 2; 12 #30 | Date MLPerf Training v6.1 2026-11-16. The other ten source lists date the MLCommons article 2026-11-17 [9]. Google's results post is dated 2026-11-16 [10] | Follow 04 #24: "2026-11-17 (results published 2026-11-16)" |
| Q-16 | 13, §3.1 and IG-CC-14 (Japanese groupware share), and the Hong Kong and 21Vianet rows | No deliverable flags stale sources in its text, as CONVENTIONS requires. Most stale citations are historical (section 5.1), but these are current-state claims resting on 2024 sources | Add "(stale)" or the source year in the text, or find a newer source |
| Q-17 | 01, "What would change this assessment" | Points readers to `14-adversarial-review.md`, which did not exist when this appendix was compiled | Hold the pointer until deliverable 14 exists |

**Checked and resolved.** 08 refers to actions and decisions in 09 (MS-D1, MS-CM-02, MS-PE-06 and others). Every one exists in 09 as committed. Every deliverable's own citations are intact (section 3).

## Sources

1. Ignite 2026 keynote recap (Korean) — Microsoft Azure Korea community blog, 2026-11-18. https://microsoft.github.io/azurekorea/ignite-2026-keynote-recap/
2. Recap of Microsoft Ignite 2026: Copilot as the Work OS and Agent Governance — InfoQ, 2026-11-26. https://infoq.com/news/2026/11/microsoft-ignite-2026-recap
3. Azure OpenAI Service pricing — Microsoft, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
4. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
5. Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent
6. Azure Cobalt 200 VMs now available: proven on real workloads and built for the agentic era — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/
7. Microsoft Ignite Announcements Nov 2026 — SQLServerCentral, 2026-12-01. https://www.sqlservercentral.com/?p=5107146
8. GitHub Enterprise Local overview — Microsoft Learn, 2026-12-05 (accessed). https://learn.microsoft.com/azure/azure-sovereign-clouds/private/github-local/github-local-overview
9. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
10. MLPerf Training v6.1 results for Ironwood — Google, 2026-11-16. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus/
11. Cloud TPU release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/tpu/docs/release-notes
12. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
13. The next phase of the Microsoft-OpenAI partnership — Official Microsoft Blog, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
14. OpenAI and Amazon partnership — OpenAI, 2026-02-27. https://openai.com/index/amazon-partnership/
15. OpenAI shakes up partnership with Microsoft, capping revenue share payments — CNBC, 2026-04-27. https://www.cnbc.com/2026/04/27/openai-microsoft-partnership-revenue-cap.html
16. MAI Code 2 is 96% of Opus 5.5, but 5% is a promo price — Botmonster, 2026-11-30. https://botmonster.com/ai/mai-code-2-is-96-of-opus-5-5-but-5-is-a-promo-price/
17. Microsoft's MAI-Code-2.1 hits Arena's top 13 at 5% of Claude's price — AlphaSignal, 2026-11-25. https://alphasignal.ai/news/microsoft-s-mai-code-2-1-hits-arena-s-top-13-at-5-of-claude-s-price
18. Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too — CX Today, 2026-11-18. https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce
19. 2026: The State of Enterprise AI — Menlo Ventures, 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
20. The State of Enterprise AI: Budgets Are Growing and Platform Lineups Remain in Flux — Morning Consult, 2026-08-03. https://morningconsult.com/articles/state-of-enterprise-ai
21. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
22. Microsoft declares "Code Red" after historic outage, internal memos show — Reuters, 2026-11-24. https://www.reuters.com/business/microsoft-declares-code-red-after-historic-outage-internal-memos-show-2026-11-24/
23. Microsoft declares 'Code Red' after historic outage, internal memos show — Reuters via BNN Bloomberg, 2026-11-24. https://www.bnnbloomberg.ca/business/company-news/2026/11/24/microsoft-declares-code-red-after-historic-outage-internal-memos-show-reuters-exclusive/
24. Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
25. Provider page: Microsoft Azure — Artificial Analysis, 2026-11-26. https://artificialanalysis.ai/providers/azure
26. Provider page: Google — Artificial Analysis, 2026-11-26. https://artificialanalysis.ai/providers/google
27. Speech to Speech leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/speech-to-speech
28. Microsoft's Copilot+ AI PC plan fizzled, but it still served a purpose — Engadget, 2025-12-05. https://www.engadget.com/computing/laptops/microsofts-copilot-ai-pc-plan-fizzled-but-it-still-served-a-purpose-130000239.html
29. Gartner First Take on Microsoft Agent 365 (abstract) — Gartner, 2026-03. https://www.gartner.com/en/documents/7567237
30. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
