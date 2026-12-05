# Promise-to-delivery ledger: Microsoft 2020–2026, with a symmetric Google audit

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

This document tests what Microsoft said it would deliver between 2021 and Ignite 2025, plus a few 2026 restatements, against what customers can use on 2026-12-05. It then applies the same test to 23 Google promises on the themes where Google competes with Microsoft, and adds the 34 Google entries already scored in the re:Invent study. The purpose is calibration: which kinds of Microsoft promise deserve belief, which deserve a discount, and which Ignite 2026 announcements (2026-11-17 to 2026-11-20) need checking before Google responds to them. It is a synthesis of the `ledger-msft`, `ledger-google`, `inventory-ai`, `inventory-infra`, `silicon-infra`, `msft-strategy`, `pricing`, `japac`, `independent` and `google-portfolio` research briefs. No new web research was done and no page was fetched for this document.

## Bottom line

- Microsoft rarely misses a dated commitment outright. Of 47 Microsoft entries, one is MISSED-EXPLICIT: the CISPE settlement product. Of 15 dated Microsoft commitments, 7 landed on time, 2 were late (by 10.2 and 25.9 months), 1 was missed, 3 cannot be verified and 2 are still open (ESTIMATE, method in section 4).
- Microsoft's record is strongest on Azure platform services, Copilot SKUs and model access. Copilot reached GA on the day and at the price announced. Microsoft-built platform software went from preview to GA in a median 5.4 months (n=5). Cobalt 100 and Cobalt 200 met their stated years. Claude and OpenAI models arrived in Microsoft products as promised.
- Microsoft's narrative runs ahead of delivery in six places: Maia (Foundry and GitHub Copilot on Maia by end-2026 still open; efficiency claims vendor-only, no independent measurement), Windows AI (none of 3 entries DELIVERED), adoption metrics (five different Fortune 500 metrics; seat count withheld since October 2026), capacity (the catch-up date moved three times by about 6 months, then was dropped), regional and regulatory commitments (EU Data Boundary 25.9 months late, CISPE missed, Copilot in-country processing re-scoped), and claims for its own models (no Artificial Analysis index score for any MAI model; one provisional Arena WebDev placement, MAI-Code-2.1 at #13, above Gemini 4 Hydrogen).
- Google's record is similar in delivery share and different in shape. On the same rules 43.5% of the 23 new Google entries are DELIVERED (42.1% of all 57) against 40.4% for Microsoft, and none is MISSED-EXPLICIT. Google is late more often but by less (combined median 4.6 months; 2.8 on calendar dates alone, against Microsoft's 18.1). Its "soon" for Workspace and agent features has meant about a year. It retired or began retiring four developer products in 2026 and renames at about Microsoft's rate.
- Microsoft's ledger has more vendor-run claims as entries: 10 of 47 (21.3%) are UNVERIFIABLE, against 5 of 57 (8.8%) for Google. Google's comparable claims (serving cost, seat counts) sit outside its ledger, so the two rates are not directly comparable. Microsoft's unverifiable entries rest mostly on vendor-run benchmarks, self-reported security progress or undefined adoption metrics.
- Of the Ignite 2026 announcements, the record argues for most scrutiny of Maia serving Foundry and GitHub Copilot "by end of year", MAI Code 2's price-performance claims, Agent 365's shadow and MCP governance, agents in Windows 11, Copilot in-country processing, the absent capacity date and the "50M agents" and "80% of the Fortune 500 use Cowork" claims. It argues for less scrutiny of Copilot SKU dates, Azure preview-to-GA timing, Cobalt dates and same-day OpenAI model availability.
- Four Microsoft research verdicts are re-rated here; no Google verdict is. Microsoft DELIVERED rises from 17 to 19. The list is in section 2.
- Google can hold Microsoft to a proof standard only where Google meets it: on Maia's measurability (no independent result; the open promise is Foundry and GitHub Copilot on Maia by end-2026) and on Japan in-country processing for agents, yes; on renames, developer-tool continuity, "soon", adoption metrics and contractual latency terms, no.

## 1. Method and limits

### Selection method

- **Sample.** The Microsoft ledger holds 47 entries (PD-MSFT-001 to -047). They cover commitments made at Ignite, Build, earnings calls and major launches from 2021 to 2025, with a few 2026 restatements, all tested on 2026-12-05. The Google audit adds 23 entries (PD-GOOG-W-001 to -023, written W-001 to W-023 below) on Workspace AI, Assistant, enterprise agents, coding, Chrome and ChromeOS, sovereignty and competition offers. The re:Invent study's 34 Google entries (PD-G-001 to -034) are added to form a combined Google record of 57. Ignite 2026 announcements are not scored; they are not yet due and appear in section 5.
- **How entries were chosen.** The research agents picked keynote headlines, named product promises with dates, widely reported controversies and implicit expectations such as available capacity.
- **Bias toward memorable promises.** This over-represents big bets and visible failures and under-represents routine features that ship quietly. The shares describe these samples, not the vendors' whole output. The mixes differ:
  - The Microsoft brief targeted claims as well as products: silicon efficiency, model benchmarks, adoption, security, partner and regulatory commitments. That raises its UNVERIFIABLE count.
  - The Google brief targeted Workspace features with "soon" language, free developer offers and sovereignty. That raises its DELAYED and DEPRECATED-REPOSITIONED counts.
  - The Microsoft brief did not hunt for "soon" language as the Google brief did, and it did not audit Microsoft's Ignite 2025 "agentic OS" commitments for Windows as separate entries. Microsoft's record on short-horizon phrasing is therefore under-sampled.
  - One Microsoft entry is 2.1 points of share; one new Google entry is 4.3 points; one entry of the combined Google record is 1.8 points. Treat differences of a few points as noise.
- **Themes.** The mandate lists 18 themes. Themes with a single entry are merged with a neighbor, and the merges are stated in the theme headings: custom silicon performance and cost, Maia and Cobalt adoption and infrastructure price-performance form one group (price-performance has one entry, PD-MSFT-009); agent interoperability (one entry, -024) joins agent deployment at scale; serverless AI (one entry, -008), zero-ETL (one entry, -042) and reduction in operational complexity (no entry) form one group. That gives 13 theme groups plus one cross-cutting group for the retired Ignite 2021 platform bets. Google entries keep the research ledger's groups A to G.

### Verdict definitions

| Verdict | Definition used here |
|---|---|
| DELIVERED | What was promised is generally available, within 2 weeks of any stated window. A rename with no forced migration still counts. |
| DELAYED | Delivered, but more than 2 weeks after a stated window. |
| PARTIAL | Some promised elements shipped; others did not, or shipped in materially reduced form. |
| LIMITED-AVAILABILITY | Shipped, but most customers cannot get it: gated preview, internal use only, few regions, or capacity that cannot be obtained. |
| DELIVERED-LIMITED-ADOPTION | Shipped and available; public evidence shows narrow uptake. |
| DEPRECATED-REPOSITIONED | Closed to new customers, in maintenance, shut down, or replaced in a way that forces migration. This records what happened; it does not say the launch failed. |
| MISSED-EXPLICIT | A dated, explicit commitment that was never delivered in any form. |
| ASPIRATIONAL-NOT-COMMITMENT | The vendor framed the statement as a vision or direction, with no date or scope. |
| UNVERIFIABLE | Public evidence cannot settle delivery, either way. |

Rules applied the same way to both companies, carried over from the re:Invent ledger:

- A slip of 2 weeks or less past a stated window counts as on time.
- "Early" in a year means by the end of Q1. "Mid-year" means by about June 30. "Later this year" and "by end of year" mean by December 31.
- Preview prices are not commitments. A price change between preview and GA is a customer consequence, not a delivery shortfall.
- Entries that test an implicit expectation rather than a dated promise are scored on today's state and marked "scored on current state". Here that is PD-MSFT-006 (capacity).
- Month figures are days divided by 30.44, to one decimal. Where a source gives only a month, the 15th is used and the figure carries a tilde (~).
- Technical availability (an API exists), commercial availability (published price, regions, quotas) and production readiness (SLA, attestations, production customers) are kept apart. Frontier-program features count as private preview.
- Commitments by partners and leaked internal plans are not scored as the vendor's public promise. A partner's statement is labeled OTHER-CLAIM (W-017); a leaked roadmap goes in the gap column (PD-MSFT-002).

New rule in this document:

- **"Soon", "in the coming weeks" and "in the next few months" are read as within about 3 months.** The window ends three calendar months after the statement. The re:Invent ledger already treated "next few months" this way for AWS; this document extends it to "soon" and "coming weeks" for both companies. The rule does not change any research verdict: the research had already scored Google's "soon" items (W-001, W-008) as DELAYED and Microsoft's "coming weeks" item (PD-MSFT-010) on whether the rollout could be confirmed. It does make those items countable in the dated-commitment statistics in sections 4 and 6.

### Why missing adoption metrics are not treated as failure

Most products on both sides publish no usage numbers, which says nothing about whether a promise was kept. An entry is scored DELIVERED-LIMITED-ADOPTION only on positive evidence of narrow uptake: consumer Copilot's 1.1% share of AI-chatbot web traffic (PD-MSFT-021), Copilot+ PCs at 2.3% of Windows PCs shipped (PD-MSFT-031) and A2A on the Google side (PD-G-010). Vendor adoption claims that are undefined are scored UNVERIFIABLE.

Microsoft stopped disclosing Microsoft 365 Copilot paid seats in October 2026, after three quarters of disclosure. This document treats that as opacity, not failure: PD-MSFT-015 is UNVERIFIABLE, and the next disclosure is a scrutiny item in section 5. Google's seat figures are equally opaque. Its one defined anchor, 8M+ Gemini Enterprise paid seats sold to 2,800+ companies, dates from February 2026; later claims ("nearly 90% of the Fortune 100" use Gemini Enterprise) do not define use [1][2]. At the last paired date, Microsoft reported 15M paid Copilot seats (2026-01-28) and Google 8M+ paid Gemini Enterprise seats (2026-02-04). Both are vendor figures with different definitions, and Workspace's included Gemini is not counted [83][2].

### How labels work inside the tables

- The "Original promise" column quotes the vendor. It is MSFT-CLAIM or GOOGLE-CLAIM by definition. GitHub, LinkedIn and Microsoft AI statements are MSFT-CLAIM. Partner statements are OTHER-CLAIM and say so.
- Dates, shipped items and status are FACT from the cited vendor notice or documentation unless the cell says otherwise.
- Adoption cells carry their own labels.
- Verdicts, month counts and arithmetic are this document's ESTIMATE, using the rules above.

### Source limits

- **Search quota.** The shared web-search budget ran out during research. The Microsoft ledger used about 37 searches and 17 fetches; the Google ledger about 25 searches plus direct fetches, and a shared rate limit blocked blog.google late in the run. Items that could not be checked are scored UNVERIFIABLE or listed in section 8.
- **Paywalls and blocks.** Microsoft's September 2026 investor presentation returned HTTP 403. Gartner's Agent 365 First Take was read as an abstract only. Some secondary pages returned 403 and were read as search snippets. No paywall or bot protection was bypassed [3].
- **Promise-side URLs not re-fetched.** Several 2021–2024 Microsoft promise pages were cited from known publication paths without re-fetching: the 2021 EU Data Boundary blog (including its exact "end of 2022" wording), the Ignite March 2021 Book of News, the Cobalt 100 GA blog, the Copilot Pro and consumer-bundle blogs, the August 2022 licensing blog, the GPT-4o and GPT-5 Azure blogs, the Phi-4 blog and the 2021 Mesh feature. Entries that rest on them carry M confidence. The January 2025 capacity statement is a paraphrase; the transcript was not re-fetched [4][5][6].
- **Secondary sources for 2026.** Several Ignite 2026 details rest on recaps rather than Microsoft primary pages:
  - GPT-6.2 GA rests on the keynote, InfoQ and the Azure pricing page; no Microsoft blog was found [7][8].
  - "50M+ agents managed" rests on stage recaps [9].
  - Foundry Local on Azure Local and GitHub Enterprise Local GA rest on InfoQ citing an MVP newsletter; Microsoft Learn still labels GitHub Enterprise Local as preview [7][10].
  - On the Google side, the GA date for computer use in the Gemini API rests on secondary reports [11][12].
- **Conflicts carried, not resolved.** The Work IQ OpenAI and Anthropic plugins are GA per the Microsoft IQ blog and "coming soon" per the Book of News. Copilot Code GA is "planned for December" per the Book of News and "in the coming weeks" per the Copilot blog. Cobalt 200's year-end target is 23 regions per the Cobalt blog and 24 per the Book of News; this document uses 23 [13][14][15][16].

## 2. Verdict summary

### Microsoft and Google side by side

| Verdict | Microsoft, research | Microsoft, this document | Microsoft share | Google, 23 new entries | Google new share | Google, combined 57 | Google combined share |
|---|---|---|---|---|---|---|---|
| DELIVERED | 17 | 19 | 40.4% | 10 | 43.5% | 24 | 42.1% |
| DELIVERED-LIMITED-ADOPTION | 2 | 2 | 4.3% | 0 | 0.0% | 1 | 1.8% |
| DELAYED | 4 | 2 | 4.3% | 5 | 21.7% | 7 | 12.3% |
| PARTIAL | 7 | 5 | 10.6% | 3 | 13.0% | 7 | 12.3% |
| LIMITED-AVAILABILITY | 1 | 2 | 4.3% | 0 | 0.0% | 3 | 5.3% |
| DEPRECATED-REPOSITIONED | 5 | 5 | 10.6% | 4 | 17.4% | 10 | 17.5% |
| UNVERIFIABLE | 9 | 10 | 21.3% | 1 | 4.3% | 5 | 8.8% |
| ASPIRATIONAL-NOT-COMMITMENT | 1 | 1 | 2.1% | 0 | 0.0% | 0 | 0.0% |
| MISSED-EXPLICIT | 1 | 1 | 2.1% | 0 | 0.0% | 0 | 0.0% |
| Total | 47 | 47 | 100% | 23 | 100% | 57 | 100% |

The 23 new Google entries carry the research verdicts unchanged. The combined column adds the re:Invent ledger's 34 Google entries as re-rated there: DELIVERED 14, DELIVERED-LIMITED-ADOPTION 1, DELAYED 2, PARTIAL 4, LIMITED-AVAILABILITY 3, DEPRECATED-REPOSITIONED 6, UNVERIFIABLE 4. Shares are rounded, so columns can sum to 99.9% or 100.1%.

Reading the table (ESTIMATE):

- Delivered in some form (DELIVERED plus DELIVERED-LIMITED-ADOPTION): Microsoft 21 of 47 = 44.7%; Google new 10 of 23 = 43.5%; Google combined 25 of 57 = 43.9%. The three figures are within one entry of each other.
- Shortfalls short of failure (DELAYED plus PARTIAL plus LIMITED-AVAILABILITY): Microsoft 9 of 47 = 19.1%; Google new 8 of 23 = 34.8%; Google combined 17 of 57 = 29.8%.
- Repositioned or retired: Microsoft 5 of 47 = 10.6%; Google new 4 of 23 = 17.4%; Google combined 10 of 57 = 17.5%.
- Cannot be settled (UNVERIFIABLE plus ASPIRATIONAL): Microsoft 11 of 47 = 23.4%; Google combined 5 of 57 = 8.8%.
- Missed outright: Microsoft 1 of 47 = 2.1%; Google 0 of 57.
- The shape differs more than the level. Microsoft's distinctive share is in claims that cannot be checked; Google's is in delays and repositioning. Part of this is sampling (section 1), and part is how the two ledgers were built: Microsoft's vendor-run efficiency and adoption claims are ledger entries, while Google's comparable claims (serving cost, seat counts) sit outside its ledger. Read the difference as a pattern to test, not a ranking.

### Re-ratings

| ID | Research verdict | This document | Reason |
|---|---|---|---|
| PD-MSFT-002 Maia successor | DELAYED | DELIVERED | Microsoft's public Ignite 2023 statement gave no date for the second generation. The 2025 target was a reported internal roadmap (The Information), not a public commitment, and no Google entry is scored against leaked plans. Maia 200 launched 2026-01-26. The reported slip stays in the gap column (INDEPENDENT, M). |
| PD-MSFT-006 Capacity | DELAYED | LIMITED-AVAILABILITY (scored on current state) | DELAYED requires delivery, and supply has not caught up with demand. CFO guidance is a forecast, not a delivery date. The re:Invent ledger scored AWS and Google capacity the same way (PD-AWS-045, -046; PD-G-032). |
| PD-MSFT-010 MAI-1-preview | PARTIAL | UNVERIFIABLE | Microsoft promised a rollout "for certain text use cases within Copilot over the coming weeks", not a frontier rank. Whether and how widely it rolled out cannot be checked. The #13 LMArena debut goes in the gap column. |
| PD-MSFT-043 2022 licensing changes | PARTIAL | DELIVERED | The changes took effect on 2022-10-01 and excluded the largest rival hyperscalers, as announced. The CMA's finding of harm concerns the policy's effect, not its delivery, and stays in the customer-consequence column. |

Totals after re-rating, Microsoft (47): DELIVERED 19, UNVERIFIABLE 10, PARTIAL 5, DEPRECATED-REPOSITIONED 5, DELAYED 2, DELIVERED-LIMITED-ADOPTION 2, LIMITED-AVAILABILITY 2, ASPIRATIONAL-NOT-COMMITMENT 1, MISSED-EXPLICIT 1. Google, 23 new entries: unchanged at DELIVERED 10, DELAYED 5, DEPRECATED-REPOSITIONED 4, PARTIAL 3, UNVERIFIABLE 1. Google, combined 57: DELIVERED 24, DEPRECATED-REPOSITIONED 10, DELAYED 7, PARTIAL 7, UNVERIFIABLE 5, LIMITED-AVAILABILITY 3, DELIVERED-LIMITED-ADOPTION 1.

**Calibration.** The Microsoft research was slightly harsher than the Google research on two points: it scored a leaked internal roadmap as a public commitment (PD-MSFT-002) and a forecast as a late delivery (PD-MSFT-006). All four re-ratings correct Microsoft entries. Two raise the verdict (-002, -043) and two move it sideways to the category the same evidence supports (-006, -010). No Google verdict needed a change under the same rules.

Considered and not changed:

- **PD-MSFT-003 (Maia 200) stays LIMITED-AVAILABILITY.** Microsoft's January 2026 blog said Maia 200 would serve "multiple models including GPT-5.2" for Foundry and Microsoft 365 Copilot. In October 2026 Microsoft re-stated Foundry and GitHub Copilot on Maia as coming "by end of year", and that milestone is unconfirmed on 2026-12-05. No customer can select or rent Maia capacity (FACT, H). It differs from TPU 8 (PD-G-017, UNVERIFIABLE pending), because Maia 200 exists in production [17][18].
- **PD-MSFT-004 (Cobalt 100) stays DELIVERED.** The Ignite 2023 statement that the chips would "start to roll out early next year to Microsoft's datacenters" described internal rollout, the same wording scored UNVERIFIABLE for Maia 100. Customer VMs were not dated and reached GA in 2024. A strict reading that treats "early next year" as a customer date would make it DELAYED by 6.1 months (2024-03-31 to 2024-10-03, 186 days).
- **PD-MSFT-013 (Phi) stays DELIVERED.** The commitment tested is shipping open small models, which happened. Its benchmark claims are vendor-run, as for PD-MSFT-011. A reading that scores the claim rather than the release would make it UNVERIFIABLE.
- **PD-MSFT-023 (Agent Service) stays DELIVERED.** The v1 to v2 migration is recorded; no evidence was found that v1 was retired.
- **PD-MSFT-038 (Secure Future Initiative) stays PARTIAL.** UNVERIFIABLE was considered, because progress is self-reported. Microsoft's own July 2026 report puts 3 objectives at target state, 3 close and 12 at "significant progress", and incidents continued, which is positive evidence of partial delivery [19].
- **PD-MSFT-044 (CISPE) stays MISSED-EXPLICIT.** Reading the July 2025 substitute terms as a reduced delivery would make it PARTIAL and leave Microsoft with no misses. With one entry either way, no conclusion in this document changes.
- **PD-MSFT-020 (consumer bundle) and -040 (Copilot data protection) stay PARTIAL.** The ACCC case is unresolved; the data-protection issues were all fixed but recurred on new surfaces.
- **W-002 ("attend for me") stays UNVERIFIABLE.** It had no date, so it cannot be MISSED-EXPLICIT; the re:Invent ledger kept an undelivered, undated AWS claim (PD-AWS-014) UNVERIFIABLE on the same reasoning.
- **W-007 (Microsoft 365 connectors) stays DELIVERED.** Early access was live as stated and GA was undated, the standard applied to PD-MSFT-023. The year from "now" in early access to GA is recorded in the gap column and in the "soon" statistics.
- **W-018 (ChromeOS and Android) stays PARTIAL (L).** Googlebook shipped, so the entry is not UNVERIFIABLE like TPU 8; fleet unification is open until 2026-12-31.
- **W-003 and PD-G-006 overlap.** Both test the 2025-01-15 Workspace announcement: PD-G-006 on price, W-003 on the "no add-ons" claim. Both are counted, as each research ledger did.

### Microsoft verdicts by theme

| # | Theme (mandate §5) | Entries | n | DELIVERED | DELIVERED-LIMITED-ADOPTION | DELAYED | PARTIAL | LIMITED-AVAILABILITY | DEPRECATED-REPOSITIONED | UNVERIFIABLE | ASPIRATIONAL | MISSED |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Custom silicon performance and cost; Maia and Cobalt adoption; infrastructure price-performance | 001–005, 009 | 6 | 3 | 0 | 0 | 0 | 1 | 0 | 2 | 0 | 0 |
| 2 | Foundation-model competitiveness | 010–013 | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| 3 | Microsoft 365 Copilot, Copilot Studio and the Copilot brand | 014, 017–022 | 7 | 3 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| 4 | Copilot+ PCs, Recall and Windows AI | 029–031 | 3 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 5 | The OpenAI relationship | 034–037 | 4 | 2 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| 6 | Responsible AI and security | 038–041 | 4 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 |
| 7 | Enterprise generative-AI adoption | 015–016 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| 8 | Model choice and portability | 026–027 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | Agent interoperability and deployment at enterprise scale | 023–025 | 3 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 10 | Serverless AI; zero-ETL; operational complexity (no entry) | 008, 042 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | Unified developer experience | 028, 047 | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 12 | Partner ecosystem openness | 043–044 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 13 | Regional availability and capacity | 006, 007, 045, 046 | 4 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| X | Cross-cutting: retired Ignite 2021 platform bets | 032–033 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| | Total | | 47 | 19 | 2 | 2 | 5 | 2 | 5 | 10 | 1 | 1 |

What the theme table shows (ESTIMATE):

- Themes where every entry is DELIVERED: model choice (2 of 2) and serverless AI with zero-ETL (2 of 2). Agent platforms are close (2 of 3).
- Themes with no DELIVERED entry: Windows AI (0 of 3), responsible AI and security (0 of 4), enterprise adoption (0 of 2) and the retired 2021 bets.
- UNVERIFIABLE concentrates where Microsoft publishes claims but no third party measures them: 8 of the 10 sit in silicon (2), models (2), security (2) and adoption (2). The other two are the OpenAI $250B drawdown and the EU capacity pledge.
- Silicon splits by chip. Cobalt met its dates (PD-MSFT-004, -005). Maia has never been measured independently or rented by a customer (-001, -003, -009).


## 3. Microsoft ledger

Forty-seven entries in 13 theme groups plus one cross-cutting group. Promises are quoted as Microsoft made them (MSFT-CLAIM). Month figures follow the rules in section 1.

### Theme 1. Custom silicon performance and cost, Maia and Cobalt adoption, and infrastructure price-performance (merged: price-performance has one entry, PD-MSFT-009)

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-001 | Maia 100 chips to "start to roll out early next year to Microsoft's datacenters, initially powering" Copilot and Azure OpenAI | 2023-11-15 · Ignite 2023 chip feature | Internal serving from early 2024; no customer SKU promised | Never a customer SKU; no volumes or workload share disclosed | Superseded by Maia 200 (Jan 2026); absent from Microsoft's October 2026 Maia update | No public evidence found | Maia 100's share of serving cannot be checked | None direct; customer AI capacity stayed on NVIDIA and AMD GPUs | **UNVERIFIABLE** | M | [20][21][18] |
| PD-MSFT-002 | Second-generation Maia to follow (public statement gave no date) | 2023-11-15 · Ignite 2023 | Successor accelerator; a 2025 target appeared only in a reported internal roadmap | Maia 200 launched 2026-01-26; Maia 300 "production deployments in 2027" | Maia 200 in production for first-party services | MSFT-CLAIM: Maia 200 serves Copilot, Teams, Cowork and MAI models | INDEPENDENT (M): The Information and Reuters reported production slipped from 2025 to 2026 against the internal plan | Merchant GPUs carried customer capacity in the meantime (see PD-MSFT-006) | **DELIVERED** (re-rated from DELAYED: no public date was given; leaked internal plans are not scored as commitments) | M | [20][22][23][17][18] |
| PD-MSFT-003 | Maia 200, "the AI accelerator built for inference"; Foundry and GitHub Copilot on Maia "by end of year" | 2026-01-26 · Maia 200 blog; 2026-10-12 · Maia expansion blog | First-party serving, then Foundry and GitHub Copilot by 2026-12-31 | In production for Copilot, Teams, Cowork and MAI; SDK preview | No customer instance type or price; Foundry and GitHub milestone unconfirmed on 12-05 | No public evidence of external workloads; no Maia result in any MLPerf round | Customer-selectable Maia capacity; independent efficiency data | Indirect benefit only; unlike TPUs or Trainium, Maia cannot be rented | **LIMITED-AVAILABILITY** | M | [17][18][24] |
| PD-MSFT-004 | Cobalt 100 chips to "start to roll out early next year to Microsoft's datacenters" | 2023-11-15 · Ignite 2023 chip feature | Arm VMs on Microsoft silicon; customer VMs undated | VMs GA 2024-10-03, 10.6 months after announcement; "up to 50%" better price-performance than earlier Azure Arm VMs (MSFT-CLAIM) | GA; succeeded by Cobalt 200 | MSFT-CLAIM: Databricks, Snowflake; no customer or core counts | No independent price-performance benchmark collected | A credible Arm option, about three years after AWS Graviton | **DELIVERED** | H | [20][25][16] |
| PD-MSFT-005 | Cobalt 200 "up to 50%" faster than Cobalt 100; availability in 2026 | 2025-11-18 · Ignite 2025 | GA in 2026 | GA 2026-11-17 in 14 regions; 23 targeted by end-2026 | GA | MSFT-CLAIM: Amadeus, Databricks, InMobi, OpenAI, Snowflake, Xbox | 9 of 23 target regions pending at GA; no independent benchmark | On time, six weeks before the window closed; preview to GA 12.0 months | **DELIVERED** | H | [26][27][16] |
| PD-MSFT-009 | Cobalt 200 "up to 50%" faster; Maia 200 "up to 1.7x" tokens per watt; Maia 300 "40%" more tokens per megawatt; model router cost savings | 2025-11-18 to 2026-10-12 · Ignite 2025 and Maia blogs | Lower cost per unit of compute or per token; no date | Products exist | Claims stand as published | n/a | All figures vendor-run; no Maia MLPerf result; no independent Cobalt 200 benchmark found | Procurement cases built on these figures need customer-run benchmarks | **UNVERIFIABLE** | M | [26][16][18][17][24] |

### Theme 2. Foundation-model competitiveness

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-010 | MAI-1-preview to roll out "for certain text use cases within Copilot over the coming weeks" | 2025-08-28 · Microsoft AI blog | In-house text model in Copilot within about 3 months | Model released; trained on about 15,000 H100 GPUs (MSFT-CLAIM) | Superseded by MAI-Thinking-1 (June 2026) | No public evidence of Copilot traffic share | Rollout cannot be confirmed. INDEPENDENT: #13 on LMArena text at debut, lower later | Copilot and Foundry stayed dependent on OpenAI and Anthropic frontier models | **UNVERIFIABLE** (re-rated from PARTIAL: the promise was a Copilot rollout, not a frontier rank; the rank goes in the gap column) | M | [28][29][30][31] |
| PD-MSFT-011 | MAI-Thinking-1 beats Sonnet 4.6 (June 2026); MAI Code 2 delivers "98% of GPT-6.1 Sol" performance "at 40% of the price" (Nov 2026) | 2026-06-02 · Build; 2026-11-17 · Microsoft AI | Frontier-class first-party text and coding at lower cost; at announcement | MAI Code 2 GA in GitHub Copilot; Foundry "coming soon" | Available | MSFT-CLAIM: MAI Code Flash reached 3M GitHub Copilot users in a month | No MAI model has an Artificial Analysis score. INDEPENDENT (M): 3 of 4 MAI Code 2 benchmarks were internal; MAI-Code-2.1 #13 on Arena WebDev (provisional) | Claims against named rivals need customer evaluation | **UNVERIFIABLE** | M | [31][32][33][34][35][36] |
| PD-MSFT-012 | MAI-Image-1 in the top 10; MAI-Image-2.6 "No. 2 on Arena" | Oct 2025 and Aug 2026 · Microsoft AI | Competitive image and voice models in Copilot and Foundry; at launch | Arena corroborated the launch ranks | MAI-Image-2.6 #7 by 2026-11-16; MAI Image 2.7 released at Ignite | No public evidence found | Launch ranks decay within months, as for every vendor | A credible first-party image option | **DELIVERED** | M | [37][38][39][40][33] |
| PD-MSFT-013 | Phi-3 and Phi-4 small models that beat larger models on benchmarks | 2024-04-23 and 2024-12-12 · Microsoft blogs | Open, capable small models; at announcement | Open weights shipped | Available; no newer Phi generation found; Microsoft-Decision-1.1 (Nov 2026) is built on Google's Gemma 4 | Download totals not verified | Benchmarks vendor-run | Phi stays usable; its role as Microsoft's default small model looks weaker | **DELIVERED** | M | [41][42][43][44] |

### Theme 3. Microsoft 365 Copilot, Copilot Studio and the evolution of the Copilot brand

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-014 | Microsoft 365 Copilot GA on 2023-11-01 at $30 per user-month | 2023-07-18 and 2023-09-21 · Microsoft blogs | Dated GA at a stated price | GA on the date; $30 held | GA; E7 at $99 since 2026-05-01; usage-based billing reportedly on by default for Copilot Business through CSP from 2026-12-01 (FACT, M, reported) | See PD-MSFT-015 | None for the dated promise | Delivered on the day; total cost less predictable as meters spread | **DELIVERED** | H | [45][46][47][48][49] |
| PD-MSFT-017 | Free Microsoft 365 Copilot Chat for Entra users, plus pay-as-you-go agents ("Copilot for all") | 2025-01-15 · Microsoft blog | Secure chat for every commercial user; metered agents; at announcement | Delivered | Evolved into Copilot Home (Chat plus Cowork) metered in Copilot Credits | No public data separating Chat users from paid seats | None for the promise | Low-friction entry; metered agents add a variable cost line | **DELIVERED** | H | [50][15] |
| PD-MSFT-018 | "Copilot for everyone" (Ignite 2023); "Copilot for all" (Jan 2025) | 2023-11-15 · Ignite 2023 | Universal use; no date or measure | Broad availability | Paid enterprise seats a minority of the base; consumer share small | See PD-MSFT-015 and -021 | n/a: no measurable commitment | n/a | **ASPIRATIONAL-NOT-COMMITMENT** | M | [51][50] |
| PD-MSFT-019 | Copilot Pro at $20 a month | 2024-01-15 · Microsoft blog | Premium consumer tier; at announcement | Shipped | Replaced by Microsoft 365 Premium ($19.99) on 2025-10-01, 20.5 months after launch; Pro support ends 2026-08-01 | No public evidence found | n/a | Subscribers had to migrate, with 10.0 months between replacement and end of support | **DEPRECATED-REPOSITIONED** | H | [47][52][53][54] |
| PD-MSFT-020 | Copilot bundled into Microsoft 365 Personal and Family at a higher price, with a "Classic" plan without AI | 2025-01-16 · Microsoft 365 blog | AI bundle with a no-AI choice kept | Bundle and Classic plans shipped | ACCC lawsuit (2025-10-27) alleges the Classic option was hidden; Microsoft apologized and offered refunds; no judgment found | n/a | Litigation pending | AI-linked price rises drew regulator action over disclosure | **PARTIAL** | M | [55][56][57] |
| PD-MSFT-021 | Bing Chat becomes Copilot, "your everyday AI companion" | 2023-09-21 and 2023-11-15 · Microsoft blogs | Mass-market consumer assistant | Shipped across Windows, Edge, Bing and mobile | Available | INDEPENDENT: about 1.1% of AI-chatbot web traffic against 64.5% for ChatGPT (Similarweb, Jan 2026). MSFT-CLAIM: first-party Copilots above 100M, then 150M, monthly users (2025) | Distribution has not become measured web share; in-Windows use is poorly tracked | Less consumer feedback signal than leading rivals (HYPOTHESIS) | **DELIVERED-LIMITED-ADOPTION** | M | [46][51][58][59][60][61] |
| PD-MSFT-022 | Copilot Studio autonomous agents in preview "next month" | 2024-10-21 · Microsoft blog | Event-triggered agents; preview in November 2024 | Preview 2024-11-19; GA March 2025; computer use and agent-to-agent GA May 2026 | GA | MSFT-CLAIM: "230,000 organizations, including 90% of the Fortune 500" have used Copilot Studio (Apr 2025) | The ten Dynamics 365 agents announced with it were not individually verified | Preview to GA in about 3.8 months | **DELIVERED** | H | [62][63][64] |

### Theme 4. Copilot+ PCs, Recall and Windows AI

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-029 | Windows Copilot Runtime and Copilot Library with "40+" on-device models | 2024-05-21 · Windows developer blog | Broad on-device AI APIs; APIs "coming" through 2024 | Some APIs shipped; Phi Silica gated behind an unlock token | Renamed Windows AI Foundry (May 2025), then Microsoft Foundry on Windows (Nov 2025); NPU requirement dropped | INDEPENDENT: "few applications taking advantage of the NPU" (PCWorld, Jan 2026) | Flagship local-model API gated; scope narrower than the framing | ISVs tracked three names and gated APIs | **PARTIAL** | M | [65][43][66][67] |
| PD-MSFT-030 | Recall ships with Copilot+ PCs on 2024-06-18 | 2024-05-20 · Copilot+ PC launch | Dated launch | Pulled 2024-06-13; GA 2025-04-25 outside the EEA; EEA mid-2025 | GA | No public evidence of usage | None for availability; trust deficit remains | 10.2 months late (311 days); enterprises largely kept it off pending review (HYPOTHESIS) | **DELAYED** | H | [68][69][70][71][72] |
| PD-MSFT-031 | Copilot+ PCs, a new category with 40+ TOPS NPUs | 2024-05-20 · Copilot+ PC launch | Mainstream NPU-centric PCs from 2024-06-18 | Devices on sale from June 2024 | Available; Microsoft now positions every Windows 11 PC as an AI PC; NPU de-emphasized | INDEPENDENT: IDC, 2.3% of Windows PCs shipped in Q1 2025 | Few NPU-only experiences | Buyers of 40+ TOPS NPUs got few exclusive workloads | **DELIVERED-LIMITED-ADOPTION** | M | [68][73][67] |

### Theme 5. The OpenAI relationship: exclusivity, compute commitments and model access

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-034 | Azure as OpenAI's "exclusive cloud provider" | 2023-01-23 · Microsoft blog | Azure-only OpenAI compute and API distribution; multi-year | Right of first refusal (Jan 2025); restructuring (2025-10-28); non-exclusive license with OpenAI on any cloud (2026-04-27) | Exclusivity ended | n/a | n/a | OpenAI models are no longer an Azure-only differentiator | **DEPRECATED-REPOSITIONED** | H | [74][75][76][77][78] |
| PD-MSFT-035 | Same-day OpenAI flagship models on Azure | 2024-05-13 (GPT-4o) and 2025-08-07 (GPT-5) · Azure blogs | Day-one parity with OpenAI's API | Held through GPT-6.2, GA per the keynote and InfoQ | Delivered | n/a | Launch access often registration- or region-gated | Model parity; quota and regional parity lag | **DELIVERED** | M | [79][80][77][81][7] |
| PD-MSFT-036 | $250B incremental Azure commitment from OpenAI; Microsoft IP rights to 2032 | 2025-10-28 · Microsoft blog | Committed Azure consumption; multi-year | Contract signed; amended 2026-04-27 | Commercial RPO $625B at FY26 Q2, about 45% from OpenAI (FACT, H; Microsoft's disclosure, dated December 2025, not updated since) | n/a | Drawdown against the $250B not reported | A large share of Azure backlog depends on one customer (HYPOTHESIS) | **UNVERIFIABLE** | M | [76][82][77][83] |
| PD-MSFT-037 | Azure OpenAI Service, invitation-only | 2021-11-02 · Microsoft blog | Enterprise access to OpenAI models; no date | GA 2023-01-16, 14.5 months later | Folded into Foundry as "Azure OpenAI in Foundry Models" | MSFT-CLAIM: 65% of the Fortune 500 use it (FY24) | n/a | The founding Azure AI bet delivered; the brand dissolved into Foundry | **DELIVERED** | H | [84][85][86] |

### Theme 6. Responsible AI and security commitments

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-038 | Secure Future Initiative; "prioritizing security above all else" | 2023-11-02 and 2024-05-03 · Microsoft blogs | Measurable reduction in security failures; periodic reports | Four self-reported progress reports. July 2026: 3 objectives at target, 3 close, 12 at "significant progress" (MSFT-CLAIM) | Ongoing | n/a | No independent audit; incidents continued (SharePoint "ToolShell" Jul 2025; Copilot DLP bug 2026) | Customers keep compensating controls | **PARTIAL** | M | [87][88][19][89][90] |
| PD-MSFT-039 | Act on the Cyber Safety Review Board's Storm-0558 recommendations | 2024-06-13 · House testimony | Implementation plus a public plan with timelines | Progress reported only inside SFI reports | Ongoing | n/a | No independent follow-up review found | Regulated customers rely on Microsoft's own attestations | **UNVERIFIABLE** | M | [91][92][19] |
| PD-MSFT-040 | Copilot honors existing permissions, sensitivity labels and DLP | 2023-09-21 · Microsoft blog | No leakage beyond existing controls; at GA | Controls shipped | Three data-exfiltration chains since June 2025 (EchoLeak CVE-2025-32711; Reprompt, Jan 2026; SearchLeak CVE-2026-42824) and a DLP bug (CW1226324, Jan–Feb 2026); all fixed, none reported exploited | n/a | Prompt-injection and label-enforcement gaps recur on new surfaces | Customers need audit-log monitoring of Copilot access to labeled content | **PARTIAL** | H | [46][93][94][90][95][96][97] |
| PD-MSFT-041 | Copilot Copyright Commitment: Microsoft defends customers sued over Copilot output | 2023-09-07 · Microsoft blog | Indemnity; ongoing | In contract terms | In force | No public invocation found | Untested in public | Protection depends on using the required guardrails | **UNVERIFIABLE** | M | [98] |

### Theme 7. Enterprise generative-AI adoption

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-015 | Copilot adoption "faster than any other new Microsoft 365 suite" | 2024-10-30 · FY25 Q1 call | Rapid paid-seat growth; no measure | Paid seats disclosed: 15M (2026-01-28), above 20M (2026-04-29), above 30M (2026-07-29) | Seat count withheld on 2026-10-28; replaced by growth rates for daily users, large customers and credit consumers | ESTIMATE (M): 30M is about 6% of the commercial base, on Microsoft-reported framing that 15M was about 3% | "Fastest" cannot be tested; no comparable curves published | Buyers cannot benchmark peer penetration | **UNVERIFIABLE** | H | [99][82][100][101][102][36][49] |
| PD-MSFT-016 | Fortune 500: "60%" use Copilots (Apr 2024); "nearly 70%" use Microsoft 365 Copilot (Oct 2024); "90%" used Copilot Studio (Apr 2025); "over 90%" use Microsoft 365 Copilot (Oct 2025); "nearly 80%" use Cowork (Nov 2026) | 2024-04 to 2026-11-17 · earnings calls and blogs | Near-universal large-enterprise use; no measure | Product and metric change each time; "use" never defined | Claims continue | Breadth claims are MSFT-CLAIM. INDEPENDENT: UK DBT found no evidence that time savings improved productivity; DWP measured 19 minutes a day; Gartner (2025): 5% of organizations that finished pilots were moving to larger deployment | No seat depth per company | Logo penetration is not deployment depth or ROI | **UNVERIFIABLE** | H | [86][99][64][61][15][103][104][105][106] |

### Theme 8. Model choice and model portability

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-026 | Models-as-a-Service: a multi-vendor catalog without managing infrastructure | 2023-11-15 · Ignite 2023 | Model choice; no date | Delivered | Over 11,000 models (MSFT-CLAIM); router across about 50 models (Ignite 2026) | MSFT-CLAIM: Foundry above 120,000 customers (FY27 Q1) | Fine-tuning, regions and SLAs vary by model and provider | Choice is real; terms differ per model | **DELIVERED** | H | [21][107][81][36] |
| PD-MSFT-027 | Claude in Microsoft 365 Copilot and in Foundry | 2025-09-24 and 2025-11-18 · Microsoft blogs | Non-OpenAI frontier models in flagship products | Delivered; Claude in Word, Excel, PowerPoint, Chat, Cowork and Copilot Studio | Available; Claude initially hosted outside Microsoft-managed environments | No public usage split | Data-boundary terms differ for third-party-hosted models | Less single-model dependency; residency differs by model | **DELIVERED** | H | [108][109][15][81] |

### Theme 9. Agent interoperability and agent deployment at enterprise scale (merged: interoperability has one entry, PD-MSFT-024)

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-023 | Azure AI Agent Service in preview | 2024-11-19 · Ignite 2024 | Managed agent runtime; no date | GA 2025-05-19 (5.9 months); next-generation Foundry Agent Service GA 2026-03-16 on the Responses API | GA | No independent production counts | v1 to v2 migration work | Delivered, then re-platformed within a year | **DELIVERED** | H | [110][111][112][81] |
| PD-MSFT-024 | A2A in Foundry and Copilot Studio; MCP across the stack | 2025-05-07 · Microsoft blog | Open, interoperable agents; no date | Foundry A2A GA; MCP authorization GA (Mar 2026); Copilot Studio agent-to-agent GA (May 2026) | GA | No public evidence of production A2A traffic | MCP on Windows not verified | Microsoft adopted a Google-originated standard and reached GA within about 12 months | **DELIVERED** | M | [113][111][114][112][14] |
| PD-MSFT-025 | Agent 365, a control plane for all agents | 2025-11-18 · Ignite 2025 | Registry, access control and security for every agent; Frontier at announcement | GA 2026-05-01 at $15 per user-month, the date Microsoft set in March 2026 | Shadow, local-agent and MCP governance still preview at Ignite 2026 | MSFT-CLAIM: E7 "millions of paid seats"; "50M+ agents managed" (stage recap, M) | Cross-vendor and local governance not GA. INDEPENDENT: Gartner's First Take called it incomplete | Buyers pay per user before the full scope is GA | **PARTIAL** | M | [26][115][48][3][14] |

### Theme 10. Serverless AI and zero-ETL data integration (merged: one entry each; reduction in operational complexity has none)

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-008 | Serverless GPUs in Azure Container Apps, preview | 2024-11-19 · Ignite 2024 | Serverless GPU inference; no date | GA 2025-03-18 (A100, T4), 3.9 months after preview | GA | No public evidence found | Latest GPU generations not serverless; regional coverage varies | Fits small and medium inference; frontier serving needs dedicated capacity | **DELIVERED** | H | [116][117][118] |
| PD-MSFT-042 | Fabric GA and zero-ETL Mirroring | 2023-11-15 · Ignite 2023 | Zero-ETL analytics; no date for mirroring | Fabric GA 2023-11-15; Azure SQL mirroring GA 2024-11-19 (12.2 months); Snowflake GA Nov 2024; other sources later | GA | No independent data | GA dates for Cosmos DB, PostgreSQL and SQL Server mirroring not pinned down | About 12 months from announcement to first mirroring GA | **DELIVERED** | M | [119][21][120][121][122] |

### Theme 11. Unified developer experience

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-028 | Azure AI Foundry, one platform for AI apps and agents | 2024-11-19 · Ignite 2024 | Unified platform; no date | Delivered | Renamed Microsoft Foundry (2025-11-18); new portal; Agent Service v2 migration | No public evidence found | Classic and new portals and v1 and v2 APIs coexist; documentation spans three names | Consolidation delivered at the cost of renames and migrations | **DELIVERED** | M | [123][26][81] |
| PD-MSFT-047 | GitHub Copilot Workspace, a "Copilot-native developer environment" (technical preview) | 2024-04-29 · GitHub blog | Agentic end-to-end development; technical preview | Preview shipped | Sunset 2025-05-30, 13.0 months later; replaced by Copilot coding agent and Spaces | No public evidence found | n/a | Preview users lost their workspaces; successors work differently | **DEPRECATED-REPOSITIONED** | H | [124][125] |

### Theme 12. Partner ecosystem openness

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-043 | Licensing changes to make bringing workloads and licenses to partners' clouds "easier" | 2022-08-29 · Microsoft blog | More flexibility outside Azure; effective 2022-10-01 | Took effect 2022-10-01, excluding the largest rival hyperscalers, as announced | In force | n/a | The licensing differential against AWS and Google Cloud persists; CMA found harm (Jul 2025) and proposed SMS designation (Oct 2026) | Higher cost to run Microsoft software on AWS and Google Cloud; remedies pending | **DELIVERED** (re-rated from PARTIAL: delivered on the date and with the exclusions announced; the CMA finding concerns the policy's effect) | H | [126][127][128][129][130] |
| PD-MSFT-044 | CISPE settlement: an Azure Local-based product for European cloud hosters within nine months | 2024-07-10 · CISPE and press | Product by about 2025-04-10 | Deadline missed; the European Cloud Competition Observatory (ECCO) said Azure Local "will not deliver the full set of features"; substitute commercial terms in July 2025 | Not delivered as specified | No public evidence of take-up of the substitute terms | The promised feature set | EU hosters received a substitute offer, months late | **MISSED-EXPLICIT** | H | [131][132][133][134][135] |

### Theme 13. Regional availability and capacity

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-006 | Capacity constraints to ease by the end of FY25 (Jan 2025, paraphrase); "through the first half of our fiscal year" (Jul 2025); "through at least the end of our fiscal year" (Oct 2025); "at least through 2026" (Apr 2026) | 2025-01-29 to 2026-04-29 · earnings calls | Supply meets demand by a stated date (implicit expectation of obtainable capacity) | Capex rose; capacity added | No end date since July 2026; "Customer demand continues to exceed available supply" (Oct 2026); some third-party capacity deliveries delayed | Demand side: Azure growth +43% (FY26 Q4) and +48% (FY27 Q1) (FACT) | No dated resolution; the horizon moved three times by about 6 months, then was dropped | Quota and region limits on GPU and frontier-model capacity persist | **LIMITED-AVAILABILITY** (re-rated from DELAYED: nothing has been delivered late; scored on current state, as for AWS and Google capacity) | H | [4][60][61][100][101][136][36] |
| PD-MSFT-007 | About $80B on AI-enabled datacenters in FY25 | 2025-01-03 · Microsoft blog | Spend in FY25 | FY25 capex including finance leases about $88B | Calendar-2026 guide about $170B | n/a | None for the stated promise | Spending delivered; capacity still short (PD-MSFT-006) | **DELIVERED** | M | [137][138][36] |
| PD-MSFT-045 | EU Data Boundary: store and process EU customer data in the EU by the end of 2022 | 2021-05-06 · Microsoft EU policy blog | Complete EU residency for core cloud services by 2022-12-31 | Phases in January 2023 and January 2024; completed 2025-02-26 | Complete | n/a | Does not resolve extraterritorial legal access | Full boundary 25.9 months late (788 days) | **DELAYED** | M | [5][139][107] |
| PD-MSFT-046 | 40% more European datacenter capacity, more than 200 datacenters by 2027, and European digital commitments | 2025-04-30 · Microsoft blog | More EU capacity and sovereignty assurances; 2025–2027 | New regions and contracts cited | No capacity figure in the one-year review (2026-04-29) | No public evidence found | Capacity progress unreported; sovereignty definition contested | EU buyers cannot verify progress | **UNVERIFIABLE** | M | [140][107][141] |

### Cross-cutting: retired Ignite 2021 platform bets

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-MSFT-032 | Microsoft Mesh, a mixed-reality collaboration platform | 2021-03-02 · Ignite 2021 | Cross-device platform; no date | App and toolkit shipped | Retired 2025-12-01, 57.0 months after announcement; replaced by Teams immersive events | No public evidence found | Platform ambition abandoned | Custom environments and Unity toolkit work stranded | **DEPRECATED-REPOSITIONED** | H | [142][6][143][144] |
| PD-MSFT-033 | Azure Percept edge AI platform | Mar 2021 · Ignite 2021 | Edge AI hardware and software; no date | Developer kit shipped | Retired 2023-03-30, about 24.5 months after announcement | No public evidence found | n/a | Hardware buyers lost updates | **DEPRECATED-REPOSITIONED** | M | [6][145] |


## 4. Patterns in Microsoft execution

All figures in this section are ESTIMATES computed from the dated entries above (days divided by 30.44). Samples are small, so medians matter more than means.

### Where Microsoft consistently delivers

The 19 DELIVERED entries cluster in five areas: Azure platform, agent and data services (8: PD-MSFT-008, -022, -023, -024, -026, -027, -028, -042), silicon dates and capital spending (4: -002, -004, -005, -007), Copilot SKUs and packaging (2: -014, -017), OpenAI model access (2: -035, -037), its own image and small models (2: -012, -013) and partner licensing as announced (1: -043). 8 + 4 + 2 + 2 + 2 + 1 = 19.

1. **Dated Copilot and Azure commitments.** Of 10 dated commitments that can be resolved, 7 landed on time: Copilot GA at $30 on 2023-11-01, the 2022 licensing changes, Copilot Studio's preview "next month", the FY25 capex pledge, Copilot+ PCs from June 2024, Cobalt 200 in 2026 and Agent 365 GA on 2026-05-01 (PD-MSFT-014, -043, -022, -007, -031, -005, -025) [45][126][62][137][68][16][48].
2. **Preview to GA for Microsoft-built platform software.** Five AI, agent and data services went from preview to GA in a median 5.4 months, none slower than about 6 (table below). That is close to AWS's 4.5 months in the re:Invent study.
3. **Model access and choice.** OpenAI flagships arrived on launch day (PD-MSFT-035). Claude went into both Copilot and Foundry (-027). The catalog holds over 11,000 models (-026, MSFT-CLAIM). As OpenAI exclusivity unwound (-034), Microsoft repositioned around choice faster than it repositioned its own models [77][108][109][81].
4. **Adopting rival standards.** A2A, which Google originated, and MCP reached GA across Foundry and Copilot Studio within about 12 months (PD-MSFT-024) [113][112].
5. **Arm CPUs.** Cobalt 100 and Cobalt 200 reached GA inside the years Microsoft named, 10.6 and 12.0 months after announcement (PD-MSFT-004, -005) [25][16].

### Where Microsoft's narrative runs ahead of delivery

1. **Maia.** Microsoft presents Maia as an internal system, so "not rentable" is not a missed promise. The open promise is Foundry and GitHub Copilot on Maia by end-2026, unconfirmed on 12-05 (PD-MSFT-003). Efficiency claims are vendor-only (-009): no Maia chip has a result in any MLPerf round, while Google's Ironwood has an MLPerf Training v6.1 result (results published 2026-11-16) but no Inference result (FACT, H). Maia 200 is real and in production for Microsoft's own services [17][18][24].
2. **Windows AI.** None of 3 entries is DELIVERED. Recall shipped 10.2 months late (PD-MSFT-030), Copilot+ PCs were 2.3% of Windows PCs shipped in Q1 2025 (-031) and the developer runtime was renamed twice, with its flagship local-model API gated (-029). At Ignite 2026, agents in Windows 11 were still largely preview [70][73][66][146].
3. **Adoption metrics.** Both adoption entries are UNVERIFIABLE (PD-MSFT-015, -016). The Fortune 500 metric has been five different measures, and the paid-seat count was withheld after three quarters (table below).
4. **Capacity.** The date for supply to catch up with demand moved three times by about 6 months each and has not been restated since July 2026 (PD-MSFT-006; table below).
5. **Regional, partner and regulatory commitments.** The only MISSED-EXPLICIT entry is the CISPE product (PD-MSFT-044). The EU Data Boundary finished 25.9 months late (-045). Progress on the 2025 European capacity pledge is unreported (-046). Outside the scored sample, the November 2025 promise of in-country Copilot processing in 15 countries was re-scoped within 4.9 months (2025-11-04 to 2026-04-03, 150 days): Japan moved from end-2025 to 2028, and 8 countries were dropped (section 5) [133][139][147].
6. **Claims for its own models.** MAI-1-preview's Copilot rollout cannot be confirmed (PD-MSFT-010). The 2026 text and coding claims have one provisional independent placement, MAI-Code-2.1 at #13 on Arena WebDev, above Gemini 4 Hydrogen, and no MAI or Phi model has an Artificial Analysis score (-011) [35]. The exceptions are image models, whose launch ranks Arena corroborated (-012) [30][34][38].
7. **Security self-reporting.** No security entry is DELIVERED. SFI progress is self-reported (PD-MSFT-038); CSRB follow-through has no independent review (-039); Copilot data-control failures recurred on new surfaces, though all were fixed (-040). The 12–13 November 2026 Microsoft 365 outage (about 24 hours) and the internal "Code Red" that followed are a reliability event outside the ledger [19][148][149].
8. **Platform bets retired.** Mesh, Percept, Copilot Workspace and Copilot Pro were retired or replaced 13.0 to 57.0 months after launch (PD-MSFT-032, -033, -047, -019; table below).

### Slip and announcement-to-GA statistics

**Microsoft product GAs, announcement to GA (n=11)**

| Item | Announced | GA | Months | Ledger ID |
|---|---|---|---|---|
| Container Apps serverless GPUs | 2024-11-19 | 2025-03-18 | 3.9 | PD-MSFT-008 |
| Copilot Studio autonomous agents | 2024-10-21 | Mar 2025 | ~4.8 | PD-MSFT-022 |
| Agent 365 | 2025-11-18 | 2026-05-01 | 5.4 | PD-MSFT-025 |
| Azure AI Agent Service | 2024-11-19 | 2025-05-19 | 5.9 | PD-MSFT-023 |
| Microsoft Fabric | May 2023 | 2023-11-15 | ~6.0 | PD-MSFT-042 |
| Microsoft 365 Copilot | Mar 2023 | 2023-11-01 | ~7.5 | PD-MSFT-014 |
| Cobalt 100 VMs | 2023-11-15 | 2024-10-03 | 10.6 | PD-MSFT-004 |
| Recall | 2024-05-20 | 2025-04-25 | 11.2 | PD-MSFT-030 |
| Cobalt 200 VMs | 2025-11-18 | 2026-11-17 | 12.0 | PD-MSFT-005 |
| Fabric mirroring (Azure SQL) | 2023-11-15 | 2024-11-19 | 12.2 | PD-MSFT-042 |
| Azure OpenAI Service | 2021-11-02 | 2023-01-16 | 14.5 | PD-MSFT-037 |

Day counts: 119, 145, 164, 181, 184, 323, 340, 364, 370 and 440, each divided by 30.44; Fabric uses the 15th of its announcement month. Microsoft 365 Copilot was announced in March 2023 with no day recorded; it takes the research ledger's 7.5 months (counting from 15 March gives 7.6, which changes no conclusion). Sorted months: 3.9, 4.8, 5.4, 5.9, 6.0, 7.5, 10.6, 11.2, 12.0, 12.2, 14.5. Median is the sixth value, 7.5 months, the figure used across this study. Mean is 94.0 ÷ 11 = 8.5 months [116][117][62][63][48][110][111][119][45][25][70][16][121][84][85].

The five Microsoft 365, Windows and agent features in this table (Copilot Studio agents 4.8, Agent 365 5.4, Agent Service 5.9, Microsoft 365 Copilot 7.5, Recall 11.2) have a median of 5.9 months. Google's comparable "soon" and undated Workspace and agent features took a median 12.0 months (section 6). The Google items were partly chosen for their "soon" language, so this comparison overstates the gap by an unknown amount.

**Microsoft-built platform software, preview to GA (n=5)**

| Service | Preview | GA | Months | Ledger ID |
|---|---|---|---|---|
| Copilot Studio autonomous agents | 2024-11-19 | Mar 2025 | ~3.8 | PD-MSFT-022 |
| Container Apps serverless GPUs | 2024-11-19 | 2025-03-18 | 3.9 | PD-MSFT-008 |
| Agent 365 (Frontier) | 2025-11-18 | 2026-05-01 | 5.4 | PD-MSFT-025 |
| Azure AI Agent Service | 2024-11-19 | 2025-05-19 | 5.9 | PD-MSFT-023 |
| Microsoft Fabric | May 2023 | 2023-11-15 | ~6.0 | PD-MSFT-042 |

Median 5.4 months. Mean (3.8 + 3.9 + 5.4 + 5.9 + 6.0) ÷ 5 = 25.0 ÷ 5 = 5.0 months. Range about 3.8 to 6.0. For comparison: AWS-built services 4.5 months (n=10) and Google's own software 7.6 months (n=5, mixed starting points), both from the re:Invent study. The sample counts only previews that reached GA, so it cannot show how many never did.

**Microsoft dated commitments (n=15)**

| Commitment | Stated window | Delivered | Lateness | Ledger ID |
|---|---|---|---|---|
| Microsoft 365 Copilot GA at $30 | 2023-11-01 | GA 2023-11-01 | on time | PD-MSFT-014 |
| Licensing changes | effective 2022-10-01 | as announced | on time | PD-MSFT-043 |
| Copilot+ PCs | from 2024-06-18 | on sale June 2024 | on time | PD-MSFT-031 |
| Copilot Studio agents, preview | "next month" (Nov 2024) | preview 2024-11-19 | on time | PD-MSFT-022 |
| About $80B AI datacenter capex | FY25 (to 2025-06-30) | about $88B | on time | PD-MSFT-007 |
| Agent 365 GA | 2026-05-01 | GA 2026-05-01 | on time | PD-MSFT-025 |
| Cobalt 200 | 2026 | GA 2026-11-17 | on time | PD-MSFT-005 |
| Recall with Copilot+ PCs | 2024-06-18 | GA 2025-04-25 | 10.2 months (311 days) | PD-MSFT-030 |
| EU Data Boundary | end of 2022 | completed 2025-02-26 | 25.9 months (788 days) | PD-MSFT-045 |
| CISPE product for EU hosters | nine months, about 2025-04-10 | not delivered; substitute terms July 2025 | missed | PD-MSFT-044 |
| Maia 100 rollout to Microsoft datacenters | early 2024 | not disclosed | unverifiable | PD-MSFT-001 |
| Cobalt 100 rollout to Microsoft datacenters | early 2024 | customer VMs GA 2024-10-03; internal date not disclosed | unverifiable | PD-MSFT-004 |
| MAI-1-preview in Copilot | "coming weeks" from 2025-08-28 | not disclosed | unverifiable | PD-MSFT-010 |
| Foundry and GitHub Copilot on Maia 200 | by 2026-12-31 | unconfirmed | pending | PD-MSFT-003 |
| 40% more European capacity | by 2027 | not reported | pending | PD-MSFT-046 |

On time: 7 of 15 (46.7%), or 7 of the 10 that can be resolved (70.0%). Late: 2, by 10.2 and 25.9 months; median (311 + 788) ÷ 2 = 549.5 days ÷ 30.44 = 18.1 months. Missed: 1. Unverifiable: 3. Pending: 2. Under the strict reading of Cobalt 100 described in section 2, it would be late by 6.1 months, making on time 7 of 11 resolved (63.6%) and the late median 10.2 months.

### Capacity-statement history

| Date | Statement (Microsoft CFO unless noted) | Implied horizon | Label | Src |
|---|---|---|---|---|
| 2025-01-29 | Constrained through the end of FY25 (paraphrase; transcript not re-fetched) | 2025-06-30 | FACT, M | [4] |
| 2025-07-30 | "remain capacity constrained through the first half of our fiscal year" | 2025-12-31 | FACT, H | [60] |
| 2025-10-29 | "capacity constrained through at least the end of our fiscal year" | 2026-06-30 | FACT, H | [61] |
| 2026-01-28 | "demand continues to exceed our supply" | not restated | FACT, H | [83] |
| 2026-04-29 | "remain constrained at least through 2026" | 2026-12-31 | FACT, H | [100] |
| 2026-07-29 | "Customer demand continues to exceed available capacity" | none | FACT, H | [101][136] |
| 2026-10-28 | "Customer demand continues to exceed available supply"; "some third-party capacity deliveries… were delayed" | none | FACT, H | [36] |
| 2026-11-17 | Ignite: "more capacity in the last 18 months than in Azure's first decade", no figure given | none | MSFT-CLAIM | [150] |

Arithmetic (ESTIMATE, H for the dates): the horizon moved from 2025-06-30 to 2025-12-31 (184 days, 6.0 months), to 2026-06-30 (181 days, 5.9 months) and to 2026-12-31 (184 days, 6.0 months). In total it moved 549 days, 18.0 months, in three steps, then stopped being given. Six consecutive earnings calls from July 2025 to October 2026 described demand above supply, as did the January 2025 call. Over the same period the calendar-2026 capex guide fell from about $190B (April) to about $175B (July, after a lease reclassification) to about $170B (October, citing delayed third-party deliveries): (190 − 170) ÷ 190 = 10.5% lower, part of it definitional [100][101][36].

### Renames record

About 19 AI-related renames in the 36 months from November 2023 to November 2026, per the research ledger's count (ESTIMATE, M): 19 ÷ 36 = 0.53 a month, about one every 1.9 months. The four the mandate asks about:

| Date | Old name to new name | What changed for customers | Src |
|---|---|---|---|
| 2023-11-15 | Bing Chat and Bing Chat Enterprise to Copilot and Copilot with commercial data protection | Brand only, then folded into Microsoft 365 Copilot Chat (2025-01-15) | [51][50] |
| 2024-11-19, then 2025-11-18 | Azure AI Studio to Azure AI Foundry, then Microsoft Foundry; Azure OpenAI to "Azure OpenAI in Foundry Models" | Three names in three years; each rename came with a new portal or an Agent Service migration | [110][26][81] |
| 2025-10-01 | Copilot Pro to Microsoft 365 Premium | Forced migration; Pro support ended 2026-08-01 | [52][54] |
| 2026-10-28 | GitHub Copilot SDK to Microsoft Copilot SDK; 2.0 GA at Ignite | Brand and scope; no retirement found | [151][152] |

Counting each name change in 2025–26 alone gives about 16 in 24 months, 0.67 a month: Copilot with data protection to Microsoft 365 Copilot Chat; Microsoft 365 app to Microsoft 365 Copilot app, then to Microsoft Copilot app (August 2026); Windows Copilot Runtime to Windows AI Foundry, then Microsoft Foundry on Windows; Azure AI Agent Service to Foundry Agent Service; Copilot Workspace to Copilot coding agent; Copilot Pro to Microsoft 365 Premium; Azure AI Foundry to Microsoft Foundry; Azure OpenAI to Azure OpenAI in Foundry Models; Azure AI Services to Foundry Tools (L); Mesh to Teams immersive events; GitHub Copilot SDK to Microsoft Copilot SDK; and at Ignite 2026, Copilot Notebooks to Workspaces, managed fine-tuning to Managed Training, and Project Perception to Microsoft Perception. Three of the 16 forced a migration: Copilot Workspace, Copilot Pro and Mesh [50][153][66][111][125][52][26][143][151][14].

What it implies: most renames carried no loss of capability, but each costs documentation, training, procurement and policy work, and the Foundry and Windows renames coincided with API or platform migrations. A new name at Ignite 2026 should be treated as a rebrand unless a new API, SKU, region or documented capability exists (HYPOTHESIS, M). Google's rate is about the same (section 6).

### Shifting adoption metrics

| Date | Metric | Value | What changed | Label | Src |
|---|---|---|---|---|---|
| 2024-04 | Fortune 500 using "Copilots" | 60% | Product family, undefined use | MSFT-CLAIM | [86] |
| 2024-10-30 | Fortune 500 using Microsoft 365 Copilot | "nearly 70%" | Narrowed to one product | MSFT-CLAIM | [99] |
| 2025-04-30 | Fortune 500 that used Copilot Studio | 90% | Different product; "have used" | MSFT-CLAIM | [64] |
| 2025-10-29 | Fortune 500 that "use" Microsoft 365 Copilot | over 90% | Back to Microsoft 365 Copilot | MSFT-CLAIM | [61] |
| 2026-11-17 | Fortune 500 that use Cowork | "nearly 80%" | A feature inside Copilot | MSFT-CLAIM | [15] |
| 2026-01-28 to 2026-07-29 | Microsoft 365 Copilot paid seats | 15M, above 20M, above 30M | Defined and disclosed for three quarters | MSFT-CLAIM (H that it was said) | [83][100][101] |
| 2026-10-28 | Seats replaced by growth rates | daily users up about 50% q/q and over 5x y/y; customers with over 50,000 seats up over 8x y/y; usage-based billing customers up 75% q/q | Seat count withheld | MSFT-CLAIM | [36][49] |
| 2026-07 to 2026-11-17 | Agents | about 40M registered, then above 50M, then "50M+ managed" | Registered became managed | MSFT-CLAIM | [101][36][9] |
| 2025-07-30 to 2025-10-29 | First-party Copilot monthly users | above 100M, then above 150M | Consumer and commercial combined | MSFT-CLAIM | [60][61] |
| 2025-07 to 2026-07 | GitHub Copilot users | 20M, 26M, then 50M; 4.7M paid (Jan 2026) | Users and paid subscribers mixed | MSFT-CLAIM | [60][61][83][101] |

Arithmetic (ESTIMATE):

- Seats grew (20 − 15) ÷ 15 = 33% from January to April 2026 and (30 − 20) ÷ 20 = 50% from April to July. The disclosure stopped after the fastest quarter, so the withholding is not evidence of a slowdown; it is opacity.
- Penetration: 15M was described as about 3% of commercial seats, implying a base of about 15 ÷ 0.03 = 500M; 30 ÷ 500 = 6% (M). The research ledger's alternative base of 400M+ gives 30 ÷ 400 = 7.5% (L) [102].
- Agents: (50 − 40) ÷ 40 = 25% growth in one quarter, with no definition of an agent.
- "Nearly 80%" of the Fortune 500 is about 400 companies using Cowork, with no seat count per company.
- Consumer: above 150M monthly users of first-party Copilots (MSFT-CLAIM) sits beside about 1.1% of AI-chatbot web traffic (INDEPENDENT). Both can be true, because Windows and Office surfaces are not web traffic, but neither measures engagement depth [58].

### Own-model cadence: Phi, MAI-1-preview, MAI-Thinking-1 and the seven Ignite 2026 models

| Date | Release | What was claimed | Independent check | Src |
|---|---|---|---|---|
| 2024-04-23 | Phi-3 | Small models beating larger ones on benchmarks | Not collected | [41] |
| 2024-12-12 | Phi-4 | Complex reasoning in a small model | Not collected; no later Phi generation found | [42] |
| 2025-08-28 | MAI-1-preview and MAI-Voice-1 | In-house text model for Copilot; about 15,000 H100 GPUs | LMArena #13 at debut | [28][29] |
| Oct 2025 | MAI-Image-1 | Top-10 image model | Arena corroborated | [39] |
| 2025-11-06 | MAI Superintelligence team formed | "Humanist superintelligence" goal | n/a | [154] |
| 2026-04-02 | Three foundational models, including MAI-Transcribe-1 | Competitive speech and image models | Not collected | [40] |
| 2026-06-02 | Seven models: MAI Thinking 1, Code 1 Flash, Image 2.5 and 2.5 Flash, Transcribe 1.5, Voice 2 and Voice 2 Flash | MAI-Thinking-1 beats Sonnet 4.6 | No independent placement found | [31][32] |
| Aug 2026 | MAI-Image-2.6 | "No. 2 on Arena" | Corroborated at launch; #7 by 2026-11-16 | [37][38] |
| FY27 Q1 | MAI-Base-2 pre-training complete, on 16,000 GB200 GPUs | "4 to 12 times greater training compute efficiency" | None | [36] |
| 2026-11-17 | Seven models: MAI Code 2 and Code 2 Flash, Cyber 2 Flash, Image 2.7 and 2.7 Flash, Realtime 1, Transcribe 2; plus Microsoft-Decision-1.1 GA, built on Gemma 4 26B A4B | MAI Code 2 at "98% of GPT-6.1 Sol" for "40% of the price" | 3 of 4 benchmarks internal; MAI-Code-2.1 #13 on Arena WebDev (provisional) | [33][44][34][35] |

Arithmetic: six MAI release waves from 2025-08-28 to 2026-11-17, 446 days or 14.7 months, an average gap of 14.7 ÷ 5 = 2.9 months between waves; three of them (June, August, November 2026) fell in 168 days, 5.5 months. No MAI or Phi model has an Artificial Analysis index score. The cadence is fast, and the role is specific: MAI models fill cost-sensitive slots (MAI Code Flash reached 3M GitHub Copilot users in a month; MAI Cyber runs over 40% of scans in Microsoft's MDASH code scanner, MSFT-CLAIM), while much of Copilot's frontier work runs on OpenAI and Anthropic models. Unlike AWS, which the re:Invent study found had reset its own-model strategy three times, Microsoft has kept one line but has not shown it at the frontier on any independent index [36][15].

### Deprecation record

| Product | Launched or announced | Retired or replaced | Months | Notice | Ledger ID |
|---|---|---|---|---|---|
| Azure Percept | Mar 2021 | 2023-03-30 | ~24.5 | not captured | PD-MSFT-033 |
| GitHub Copilot Workspace (technical preview) | 2024-04-29 | 2025-05-30 | 13.0 | not captured | PD-MSFT-047 |
| Copilot Pro | 2024-01-15 | replaced 2025-10-01; support ended 2026-08-01 | 20.5 to replacement | 10.0 months from replacement to end of support | PD-MSFT-019 |
| Microsoft Mesh | 2021-03-02 | 2025-12-01 | 57.0 | not captured | PD-MSFT-032 |

Arithmetic: Percept 745 days from the 15th of March 2021; Copilot Workspace 396 days; Copilot Pro 625 days, then 304 days to end of support; Mesh 1,735 days. Median of the four lifetimes (20.5 + 24.5) ÷ 2 = 22.5 months. Microsoft also retires and re-platforms inside live products (Agent Service v1 to v2; Azure AI Studio to Foundry) without ending them, which the renames table captures [145][125][52][54][143][112].

### Claims arithmetic

- **MAI Code 2.** Microsoft says it matches "96% of Opus 5.5 at 5%" of the price and "98% of GPT-6.1 Sol at 40%". Botmonster (INDEPENDENT, M) found the 5% figure uses a 50% launch promotion that ends 2027-05-17; at list price the cost is about 5% ÷ 0.5 = 10% of Opus per task. Against GPT-6.1 Sol it measured about 81% of the cost per task at list price, not 40%, and SWE Atlas scores of 43.1% against 57.5%. Microsoft itself says MAI Code 2 is "not tuned for long-horizon agentic work" [33][34].
- **Copilot Credits.** Credits list at $0.01. A two-hour keynote build used about 10,000 credits: 10,000 × $0.01 = $100. An Autopilot agent carries 100 credits ($1) a month plus consumption. Final pricing and packaging for Autopilot is "to be confirmed" [155][9][15].
- **Capex.** Calendar-2026 capex to date is $31.9B + $41.0B + $45.2B = $118.1B; against a guide of about $170B, that leaves about $52B for October to December, consistent with Microsoft's "over $50 billion" [36].
- **Maia.** "Up to 1.7x more tokens per watt" (Maia 200) and "40% more tokens per megawatt" (Maia 300) have no published baseline that a third party has reproduced. The Maia 300 baseline is unnamed [17][156].


## 5. 2026 announcements deserving greater scrutiny

Re-check dates use Microsoft's own record. Microsoft-built platform software went from preview to GA in a median 5.4 months, the slowest in about 6.0. From 2026-11-17 that puts an expected GA around 2027-04-30 (164 days later); no GA by 2027-06-01 would break the pattern. "Coming soon" and "in the coming weeks" are read as by 2027-02-17 under this document's 3-month rule. "December" and "by end of year" include the 2-week tolerance and are re-checked on 2027-01-15. The FY27 Q2 earnings call is expected in late January 2027; its date is to be confirmed.

| Announcement | Status as of 2026-12-05 | Historical pattern (ledger IDs) | What customers should ask for | Evidence that would resolve it | Date to re-check |
|---|---|---|---|---|---|
| MAI Code 2 price-performance claims | GA in GitHub Copilot; Foundry "coming soon". Claims (MSFT-CLAIM): "98% of GPT-6.1 Sol" performance "at 40% of the price"; "96% of Opus 5.5 at 5%"; "not tuned for long-horizon agentic work". INDEPENDENT (M): 3 of 4 benchmarks ran on internal MSBench; the 5% uses a 50% promotion ending 2027-05-17, about 10% of Opus per task at list; about 81% of GPT-6.1 Sol's cost per task at list; SWE Atlas 43.1% against 57.5%. MAI-Code-2.1 #13 on Arena WebDev, above Gemini 4 Hydrogen (provisional) | Own text and coding claims never independently placed (PD-MSFT-010, -011); image ranks corroborated (-012); efficiency claims vendor-run (-009) | Cost per completed task at list price on the customer's own repositories; the post-promotion price in writing; Foundry GA date and regions | Third-party leaderboard positions that hold at 30 and 90 days; an Artificial Analysis score; a Foundry GA notice | 2027-02-17 for Foundry; 2027-05-18 for list price |
| Foundry and GitHub Copilot on Maia "by end of year" | Unconfirmed. A French consultancy reports a possible slip to 2027 (L). No customer SKU or price; no Maia result in any MLPerf round | Maia 100 scale never disclosed (PD-MSFT-001); successor about a year behind a reported internal plan (-002); Maia 200 internal-only (-003); efficiency claims vendor-run (-009) | Which Foundry models and GitHub Copilot features run on Maia; whether customers can choose it and at what price per token | A Microsoft notice naming Foundry models served on Maia; a selectable SKU; an MLPerf Inference result | 2027-01-15 |
| Maia 300 in 2027 | "Production deployments" from 2027; multi-gigawatt Maia as "the primary inference system for Microsoft products" (MSFT-CLAIM); "40% more tokens per megawatt" against an unnamed baseline | As above. Cobalt dates were met (PD-MSFT-004, -005), so the date is less in doubt than access and claims | The baseline behind the 40%; whether any capacity will be customer-rentable; regions | A specification sheet with a named baseline; a customer SKU; an MLPerf result | 2027-06-30 for specifications; 2027-12-31 for production |
| Copilot Code GA in December | Frontier now on Windows, web, iOS and Android; GA "planned for December" (Book of News) or "in the coming weeks" (Copilot blog): Announced (dated) | Dated Copilot commitments met (PD-MSFT-014, -022, -025). The record argues for low scrutiny of the date itself | Price in Copilot Credits; data handling in the local Windows sandbox; admin controls | A GA notice with a price | 2027-01-15 |
| Autopilot, Workspaces and Copilot Code pricing | Autopilot: Frontier; metered in Copilot Credits; 100 credits ($1) per agent a month plus consumption; "final pricing and packaging" to be confirmed. Workspaces and Copilot Code: no price. A two-hour keynote build used about 10,000 credits, about $100 | AI-linked consumer price rise drew an ACCC case over disclosure (PD-MSFT-020); Copilot Pro replaced within 21 months (-019); usage-based billing reportedly on by default for Copilot Business through CSP from 2026-12-01 (-014; FACT, M, reported) | Price per task as well as per seat; default credit caps; admin spend controls; a price hold through first renewal | Published prices; Credits guide entries per feature | 2027-04-30; escalate if no price by 2027-06-01 |
| Work IQ OpenAI and Anthropic plugins | GA claimed, unconfirmed: the Microsoft IQ blog says GA; the Book of News says "coming soon". The related IQ business plugins, usable by ChatGPT and Claude, are Frontier (private preview) | Protocol and model-choice commitments delivered (PD-MSFT-024, -026, -027) | Status in writing; what Copilot context flows to OpenAI or Anthropic, under which terms and residency | A message-center or Learn GA entry | 2027-02-17 |
| Agent 365 shadow, local and MCP governance | Preview. Plugin and skill governance GA; the action center enters private preview in December 2026; Entra Agent ID for discovered local agents in preview | Agent 365 went GA with core scope while Gartner called it incomplete (PD-MSFT-025); platform previews reach GA in about 4–6 months (-008, -022, -023) | GA dates per governance feature; per-user, per-agent or consumption pricing; coverage of agents on AWS and Google Cloud | GA notices and price entries | 2027-04-30; escalate if no GA by 2027-06-01 |
| Agents in Windows 11 | Execution containers GA since October; process containers in preview; Windows 365 for Agents Foundry preview "early 2027"; Copilot harness preview in December; Copilot local context and actions "coming soon". INDEPENDENT: Thurrott expects seamless agent integration "late 2027 at the earliest" | Recall shipped 10.2 months late (PD-MSFT-030); NPU-first strategy reversed (-031); developer runtime renamed twice and gated (-029); Ignite 2025 Windows agent commitments not audited | Dated GA per feature; security review results; default state on managed devices; admin controls | GA notices and enterprise policy documentation | 2027-03-31, then 2027-12-31 |
| Cobalt 200 reaching 23 regions | GA in 14 regions on 2026-11-17; 23 targeted by end-2026 (the Book of News says 24) | Cobalt dates met (PD-MSFT-004, -005); 9 of 23 target regions open at GA | Region list with dates; quotas per region | A region table listing 23 regions | 2027-01-15 |
| GPT-6.2 GA | GA per the keynote and InfoQ (Global Standard in 28 regions); priced on the Azure pricing page (FACT, M): Astra $8/$40 and Sol $2/$10 per 1M tokens, Global. No Microsoft blog found, and Microsoft's own Foundry roundup does not list it. No GPT-6.x model can be deployed in-country anywhere in APAC; on the same test, no Gemini 4 model other than Argon in Singapore is processed in-country in APAC either | Same-day OpenAI models delivered, with launch access often gated (PD-MSFT-035) | Lifecycle terms; region and Data Zone list; quota tier; in-country options | A Microsoft lifecycle or availability page listing GPT-6.2 as GA | 2027-01-15 |
| "50M agents" | MSFT-CLAIM on stage (recap, M). Earnings calls: about 40M registered (July 2026), above 50M (October 2026) | Agent and adoption counts undefined (PD-MSFT-015, -016) | Definition: registered, active or in production; share created automatically | A definition in an earnings release or filing | FY27 Q2 earnings call |
| "Nearly 80% of the Fortune 500 use Cowork" | MSFT-CLAIM | The fifth different Fortune 500 metric since April 2024 (PD-MSFT-016) | Definition of "use"; seats per company; paid or trial | A definition or a seat count | FY27 Q2 earnings call |
| The next Copilot seat disclosure | Not disclosed on 2026-10-28; replaced by growth rates. Treated as opacity, not failure | Seats disclosed for three quarters, then withheld after a 50% quarter (PD-MSFT-015) | Peer penetration figures under NDA; seats by industry | A paid-seat figure, or Copilot or E7 revenue | FY27 Q2 earnings call |
| Microsoft 365 Copilot in-country processing | Promised 2025-11-04 for 15 countries, four by end-2025. Re-scoped 2026-04-03 to "local data inferencing": Australia, India, UAE, UK and US by end-2026; Canada 2027; Japan 2028; 8 countries dropped, including Malaysia (5 + 1 + 1 + 8 = 15). Roadmap item RM571886 showed Australia and India "in development" for December 2026 (updated 2026-09-23). No update at Ignite. Outside the 47-entry scored sample. Gemini Enterprise offers in-country processing in Japan, India and Singapore (GA with allowlist, Flash-class models); Australia is not on Google's current page | EU Data Boundary 25.9 months late (PD-MSFT-045); European capacity pledge unreported (-046); this promise re-scoped in 4.9 months, with Japan moved two to three years | Dated, per-country contractual commitments; which Copilot features and models are covered; Japan before 2028 | Message-center GA entries per country | 2027-01-15 for the five; 2027-12-31 for Canada |
| Sovereign Private Cloud, Foundry Local and GitHub Enterprise Local | Foundry Local on Azure Local was announced on 2026-10-20 for GA "at Ignite"; GA is reported only by InfoQ, citing an MVP newsletter. GitHub Enterprise Local is claimed GA, but Microsoft Learn still said preview on 12-05. Sovereign Control Panel in public preview; Microsoft 365 Local in preview for approved customers; Data Guardian rolling out, undated | CISPE product missed (PD-MSFT-044); EU Data Boundary late (-045) | GA notices; prices; disconnected update cadence for models and security patches; support terms | Learn pages showing GA; price lists | 2027-01-15 |
| Capacity catch-up date | None given since July 2026. Ignite: "more capacity in the last 18 months than in Azure's first decade" (MSFT-CLAIM, no figure). Some third-party deliveries delayed (October) | Horizon moved three times by about 6 months, then dropped (PD-MSFT-006) | Quota and provisioned-throughput commitments per region in writing; time to quota approval | A dated CFO statement that supply meets demand; quota approvals | FY27 Q2 earnings call |
| New latency SLA | From December 2026: at least 99% of minutes at or above the per-model tokens-per-second target for Provisioned Managed and Priority Processing deployments, with a 10% credit; 99.9% availability SLA for Foundry Models sold by Azure (FACT, H). Per-model targets and GPT-6.2 coverage not published; Claude on Foundry, billed through Azure Marketplace, may sit outside the availability term. Google's provisioned-throughput latency SLO names only Gemini 2.5 models | Dated, priced commitments delivered (PD-MSFT-014); the Copyright Commitment is untested in public (-041). The record argues for checking the terms, not the existence | Per-model targets; exclusions; coverage of Global and Data Zone deployments, GPT-6.2 and Claude | A published table of per-model targets | 2027-01-15 |

Sources for this table: [33][34][35][18][157][24][156][14][15][7][155][9][158][159][13][3][146][160][16][8][161][81][36][101][49][147][162][163][164][165][10][150][166].

### Where the record argues for less scrutiny

| Item | Why the record supports it | What still needs checking |
|---|---|---|
| Copilot SKU dates and list prices (Copilot Code GA, E7, Copilot Business) | GA on the stated day at the stated price (PD-MSFT-014); Agent 365 GA on its stated date (-025); Copilot Studio preview "next month" (-022) | Credits consumed on top of the seat; default billing settings |
| Preview to GA for Azure and Foundry services | Median 5.4 months, none slower than about 6 among the five measured (PD-MSFT-008, -022, -023, -025, -042) | Regions and quotas at GA, not whether GA happens; the sample counts only previews that reached GA |
| Cobalt roadmap dates | Cobalt 100 and 200 within their stated years (PD-MSFT-004, -005) | Regions (row above) and independent benchmarks |
| Same-day OpenAI models | Held from GPT-4o to GPT-6.2 (PD-MSFT-035) | Lifecycle terms, quotas and in-country availability |
| Third-party models in Foundry and Copilot (Claude Fable 5.2; Meta Muse "coming soon") | Claude in Copilot and Foundry delivered (PD-MSFT-027); catalog breadth (-026) | Data-boundary terms for models hosted outside Microsoft |
| Agent protocols (A2A, MCP) | GA within about 12 months (PD-MSFT-024) | Governance scope, which is still preview (-025) |
| Fabric and data integration | Fabric GA and mirroring delivered (PD-MSFT-042) | Per-connector GA dates |

Sources: [45][48][62][116][117][110][111][25][16][79][80][108][109][81][113][119][121].


## 6. Google audit

Twenty-three new entries, with the same columns and verdict rules as the Microsoft ledger. Promises are quoted as Google made them (GOOGLE-CLAIM), except W-017, which is a partner's statement (OTHER-CLAIM). Groups follow the research ledger. The re:Invent study's 34 Google entries are not repeated; their verdicts are counted in section 2, and their patterns are summarized at the end of this section with their underlying sources.

### A. Workspace AI: launch demos, pricing and agents

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W-001 | Duet AI in Meet "will soon be able to capture notes, action items, and video snippets in real time" | 2023-08-29 · Duet AI GA blog | "Soon": about 3 months under this document's rule | "Take notes for me" available 2024-08-27, 12.0 months later, at first only in two add-ons | In Gemini-included plans; four note-taking languages; in-person meetings in beta | No public evidence found | Language coverage; in-person meetings | Buyers at $30 waited a year for a flagship launch feature | **DELAYED** | M | [167][168][169][170] |
| W-002 | Duet AI in Meet "will be able to join the meeting on your behalf" ("attend for me") | 2023-08-29 · Duet AI GA blog | No date | No launch, Labs release or withdrawal notice found | Neither shipped nor withdrawn after 39.2 months | No public evidence found | The headline capability | A 2023 differentiator against Microsoft 365 Copilot cannot be planned for | **UNVERIFIABLE** | M | [167][168][171] |
| W-003 | Gemini included "without the need to purchase any add-ons" | 2025-01-15 · Workspace blog | Latest generative AI in base plans; new customers from 2025-01-16, existing from 2025-03-17 or 2025-07-07 | Base Gemini features included, with list-price rises | Google AI Ultra for Business, a paid add-on, launched 2025-06-26 (now AI Ultra Access); agents and enterprise search sold as Gemini Enterprise seats ($21 and $30) | No add-on seat counts | "No add-ons" held about five months for frontier features | A base-plus-premium structure again, though Google's base includes more in-app AI than Microsoft's | **PARTIAL** | H | [172][173][174][175][176][177] |
| W-004 | Workspace Flows, agents and automation in alpha | 2025-04-09 · Cloud Next '25 | No date at alpha | GA as Google Workspace Studio 2025-12-03 (7.8 months); launched to all domains by 2026-03-19 (11.3 months) | GA in Business, Enterprise and Education editions | No public evidence found | Usage limits deferred; overlaps with Workflow Builder in Gemini Enterprise | Two Google no-code agent builders to choose between | **DELIVERED** | H | [178][179][180] |

### B. Assistant to Gemini migration

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W-005 | "Later this year, the classic Google Assistant will no longer be accessible on most mobile devices" | 2025-03-14 · Google blog | By 2025-12-31 | Plan moved into 2026 on 2025-12-19; removal began 2026-09-04; gone on every device 9to5Google checked by 2026-09-28 | Complete on phones; cars with Google built-in keep Assistant | No migration count published | In-car Assistant has no end date | 8.1 months late (247 days); the switch is one-way | **DELAYED** | H | [181][182][183][184][185] |
| W-006 | Home devices to get "a new experience powered by Gemini", with details "in the next few months" | 2025-03-14 · Google blog | No delivery date | Gemini for Home opt-in early access since 2025-10-28; more countries in April 2026 | Still early access in 20 countries, six more due in December; Gemini Live on speakers needs Google Home Premium; no switch back | No opt-in counts | GA and an Assistant end date for home devices, TV and cars | Two assistant stacks; some capabilities now paid | **PARTIAL** | M | [181][186][187][188] |

### C. Enterprise agents, NotebookLM and computer use

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W-007 | Agentspace "pre-built connectors for … Microsoft SharePoint … your employees can now easily access and query" | 2024-12-13 · Google Cloud blog | Early access; no GA date | GA: SharePoint, Outlook and OneDrive 2025-12-12 (12.0 months); Teams 2026-07-28 (19.4); Microsoft 365 data store 2026-11-19 (23.2) | GA; some Microsoft write actions in preview | GOOGLE-CLAIM: nearly 90% of the Fortune 100 use Gemini Enterprise (undefined) | Present-tense framing ran a year ahead of GA | Microsoft 365 shops could run GA grounding on SharePoint from December 2025 and Teams from July 2026 | **DELIVERED** | M | [189][190][2] |
| W-008 | "Soon, employees will be able to use a low-code visual tool to build and tune their own expert agents" | 2024-12-13 · Google Cloud blog | "Soon": about 3 months | Agent Designer GA 2026-01-12 (13.0 months); renamed Workflow Builder, GA 2026-09-03 | GA | No agent counts | None functionally | Buyers comparing with Copilot Studio waited until 2026 for a GA Google builder | **DELAYED** | M | [189][190] |
| W-009 | "You can sign up for the early access program for NotebookLM for enterprise today" | 2024-12-13 · Google Cloud blog | Early access; no GA date | VPC-SC and customer-project data; audit logs GA Feb 2026; BSI C5 2026-03-31; EU ML-processing commitment from 2026-06-03 | Available; renamed Gemini Notebook Enterprise (2026-07-16), then Gemini Notebook for business (2026-11-12) | No public evidence found | EU commitment excludes some features; new regions allowlisted; Podcast API deprecated | Two renames in 3.9 months plus an API deprecation | **DELIVERED** | M | [189][190][191] |
| W-010 | Project Mariner's computer-use capabilities "coming to" the Gemini API and Vertex AI | 2025-05-20 · Google I/O | No date | Preview Oct 2025; built into Gemini 3.5 Flash (June 2026); GA in the Gemini API on 2026-10-30 per secondary reports (17.3 months) | GA (secondary, M); the consumer Mariner product shut 2026-05-04 | No public evidence found | GA date rests on secondary sources | Enterprises had preview-only terms for about a year | **DELIVERED** | M | [192][193][194][195][11][12] |
| W-011 | Gemini Enterprise: Standard and Plus at $30, Business from $21 "in the coming weeks"; Standard and Plus to include Gemini Code Assist | 2025-10-09 · launch | Business edition within about 3 months | Business edition referenced in release notes from 2025-12-29 (81 days) | Live; marketed as "Gemini for business"; Code Assist dropped from new subscriptions from 2026-10-09 | GOOGLE-CLAIM: 8M+ paid seats sold to 2,800+ companies (2026-02-04) | Bundle contents changed within a year | List-price parity with Microsoft 365 Copilot; buyers who valued Code Assist must move to Antigravity | **DELIVERED** | M | [176][190][196][197][1] |

### D. Coding: Google's answer to GitHub Copilot

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W-012 | Gemini Code Assist for individuals "now for free", with "up to 180,000 code completions per month" | 2025-02-25 · Google blog | Free tier; no end date | Free tier shipped | IDE extensions stopped serving free and AI Pro or Ultra users on 2026-06-18, 15.7 months later, after 30 days' notice; users sent to Antigravity | No active-user figures published | The free allowance no longer exists | Individual developers had 30 days to change tools | **DEPRECATED-REPOSITIONED** | H | [198][199][200][201] |
| W-013 | Gemini CLI, "fully open source (Apache 2.0)", with "the industry's largest allowance: 60 model requests per minute and 1,000 requests per day at no charge" | 2025-06-25 · Google blog | Free allowance; no end date | Shipped | Free tier ended 2026-06-18 (11.8 months); investment moved to Antigravity CLI without one-to-one feature parity; Gemini CLI still runs on paid keys | No active-user figures published | Free allowance withdrawn | CI and developer scripts built on the free tier must move to paid keys or a new tool | **DEPRECATED-REPOSITIONED** | H | [202][199][203] |
| W-014 | Gemini Code Assist Enterprise GA at $45 per user-month, with code customization on private repositories; on-premises repositories "early 2025" | Oct 2024 · Google Cloud blog | GA at announcement; more repository hosts in early 2025 | Code customization GA; repository hosts later broadened (date not verified) | No new sales from 2026-10-09, about 23.8 months after GA; Gemini Enterprise entitlement ends 2027-03-31 (5.7 months' notice); renewals end 2027-01-31 (annual) or 2027-12-31 (monthly); support limited to Gemini 3.x models | No active-user figures published. Google's CEO said coding is an area where Google needs "to improve" (Q2 2026) | Whether code-customization indexes carry over to Antigravity is not documented | Enterprise buyers face a forced migration within 2–3 years of purchase | **DEPRECATED-REPOSITIONED** | H | [204][205][206][197][207] |

### E. Chrome, ChromeOS and devices

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W-015 | Gemini in Chrome for "Google Workspace business and education customers with enterprise-grade data protections" | 2025-09-19 · Google Cloud blog | Managed availability; no date | Admin settings Sep 2025; Workspace rollout from 2025-10-03; all Workspace plans and ChromeOS from 2026-06-10, on by default unless disabled | GA | No public evidence found | Agentic browsing for managed users not confirmed | Admins must govern a default-on browser AI | **DELIVERED** | M | [208][209][210][211][212] |
| W-018 | "We're going to be combining ChromeOS and Android into a single platform"; on track for "later this year" (March 2026) | Jul 2025 · interview; Mar 2026 | A single platform in 2026 | Googlebook announced 2026-05-12: an Android-based desktop OS on partner laptops from $899, shipping in the fall, with up to 10 years of updates | Shipping; ChromeOS continues on the installed base | No public evidence found | Fleet unification and Googlebook enterprise management not confirmed | ChromeOS fleets face a transition whose migration path is undocumented | **PARTIAL** | L | [213][214][215][216] |

### F. Workspace security and sovereignty

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W-016 | Sovereign Controls: client-side encryption for Gmail, Calendar and Meet "by the end of 2022"; in-region processing and new access controls "by the end of 2023" | 2022-05-04 · Workspace blog | Two dated windows | Gmail CSE beta Dec 2022, GA Feb 2023; Calendar CSE GA 2023-02-14 (1.5 months late); Assured Controls and Assured Controls Plus GA 2024-07-08 (6.2 months late) | GA; Gemini processing can be confined to the US or EU | GOOGLE-CLAIM: named customers; no counts | Meet CSE timing not re-verified; needs Enterprise Plus plus an add-on | Sovereignty features cost top-tier licenses plus an add-on | **DELAYED** | M | [217][218][219][220][221][222][223] |
| W-017 | S3NS, Thales-controlled and running Google Cloud technology, expected SecNumCloud 3.2 qualification in Q3 2025 (OTHER-CLAIM) | 2025-04-29 · partner statement reported by Le Monde Informatique | By 2025-09-30 | PREMI3NS qualified by ANSSI on 2025-12-18, 2.6 months late (79 days) | Qualified for an initial service set | No customer counts | Second service wave (H1 2026) not verified; Workspace outside the offer | French regulated buyers could contract on it from late 2025 | **DELAYED** | M | [224][225][226][227] |

### G. Competition with Microsoft and multicloud commitments

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W-019 | GSA OneGov: Gemini for Government at "$0.47 per agency" through 2026; Workspace at 71% off for federal agencies | 2025-08-21 · GSA and Google | Offers available on announcement | Published and sold through GSA schedules and resellers | Available through 2026 | No agency counts found | Post-promotion price undisclosed | Low-cost pilots; budget exposure when the promotion ends | **DELIVERED** | M | [228][229][230][231] |
| W-020 | EU antitrust complaint on Microsoft licensing "to seek a resolution that will benefit everyone" | 2024-09-25 · Google Cloud blog | A resolution; no date | Withdrawn 2025-11-28 after the EC opened DMA cloud investigations on 2025-11-18 | EC preliminary view (2026-06-25) that AWS and Azure should be designated gatekeepers; no final decision found | n/a | No remedy from Google's own complaint | Licensing relief depends on the EC process | **DEPRECATED-REPOSITIONED** | H | [232][233][234][235][236] |
| W-021 | Free network data transfer to "migrate their data out of Google Cloud" for "all customers globally" | 2024-01-11 · Google Cloud blog | Effective on announcement | Free-exit program in place | Available; the live post allows exit "on a service-by-service basis", wording that may postdate the original | No public evidence found | Covers exit, not ongoing multicloud egress | Lower switching cost out of Google Cloud | **DELIVERED** | M | [237][232] |
| W-022 | Data Transfer Essentials "available today at no cost", although the EU Data Act allows providers to pass through costs | 2025-09-10 · Google Cloud blog | EU and UK, on announcement | Opt-in, zero-rated traffic between parallel multicloud workloads | Available in the EU and UK | No public evidence found | Not offered elsewhere; qualifying traffic must be identified and configured | EU and UK multicloud designs avoid egress charges on qualifying traffic | **DELIVERED** | H | [238][239][240] |
| W-023 | Workspace switching offers: "special pricing for Workspace Enterprise Plus" (2024, citing the CSRB report); "Business Continuity" running Workspace "in parallel with Microsoft 365" (2025) | 2024-05-20 and 2025-10-16 · Google blogs | Offers available; "for a limited time" (2024) | Offers made available | Available; 2025 offers have no published price | No switching numbers; migration claims are vendor-commissioned (OTHER-CLAIM) | Prices and uptake undisclosed | Large discounts for three-year commitments; parallel running concedes that full migration is the barrier | **DELIVERED** | M | [241][242][243] |

### Google's own patterns

**"Soon" has meant about a year for Workspace and agent features.**

| Item | First mention | Timing word | GA | Months to GA | Lateness against 3 months | Ledger ID |
|---|---|---|---|---|---|---|
| Workspace Flows to Workspace Studio | 2025-04-09 (alpha) | none | 2025-12-03; all domains 2026-03-19 | 7.8 (11.3 to all domains) | n/a | W-004 |
| Take notes for me | 2023-08-29 | "soon" | 2024-08-27 | 12.0 | 8.9 | W-001 |
| SharePoint connector GA | 2024-12-13 | "now" (early access) | 2025-12-12 | 12.0 (Teams 19.4; Microsoft 365 data store 23.2) | n/a | W-007 |
| No-code agent builder | 2024-12-13 | "soon" | 2026-01-12 | 13.0 | 10.0 | W-008 |
| Computer use in the Gemini API | 2025-05-20 | "coming to" | 2026-10-30 (secondary) | 17.3 (preview to GA 12.7) | n/a | W-010 |

Day counts: 238, 364, 364, 395 and 528. Median 12.0 months; mean (7.8 + 12.0 + 12.0 + 13.0 + 17.3) ÷ 5 = 62.1 ÷ 5 = 12.4 months. Against the 3-month reading, the two items that said "soon" were 8.9 months (272 days after 2023-11-29) and 10.0 months (305 days after 2025-03-13) late. The commercial "coming weeks" promise for the Business edition was kept in 81 days (W-011), so the pattern is in features, not packaging [169][179][180][189][190][11].

**Renames.** Agentspace reached GA on 2025-07-31, was renamed Gemini Enterprise 70 days later (2025-10-09, 2.3 months) and is now marketed as "Gemini for business". NotebookLM Enterprise became Gemini Notebook Enterprise on 2026-07-16 and Gemini Notebook for business on 2026-11-12, two renames 119 days (3.9 months) apart. Counting each name change across both Google research samples, 2025–26 holds about 14: Reasoning Engine to Agent Engine; GKE Enterprise folded into GKE; Agentspace to Gemini Enterprise; Workspace Flows to Workspace Studio; Agent Designer to Workflow Builder; Vertex AI to Gemini Enterprise Agent Platform; Agent Engine to Agent Runtime; Mariner into Gemini Agent; Gemini CLI to Antigravity CLI; NotebookLM Enterprise to Gemini Notebook Enterprise, then to Gemini Notebook for business; Gemini Enterprise to "Gemini for business"; Gemini Code Assist to Antigravity; AI Ultra for Business to AI Ultra Access. That is 14 ÷ 24 = 0.58 a month, against Microsoft's 0.67. About three forced a migration: Code Assist, Gemini CLI's free tier and Mariner. The counts depend on how each brief sampled and should be read as about equal [176][244][190][179][199][197][175][245].

**The 2026 coding consolidation.** Google retired or began retiring four developer products in one year:

| Product | GA or launch | Retirement step | Months from GA or launch | Notice | Src |
|---|---|---|---|---|---|
| Gemini Code Assist free tier | 2025-02-25 | stopped serving 2026-06-18 | 15.7 | 30 days | [198][200] |
| Gemini CLI free tier | 2025-06-25 | ended 2026-06-18 | 11.8 | announced 2026-05-19 | [202][199] |
| Gemini Code Assist Standard and Enterprise | Oct 2024 | no new sales from 2026-10-09; entitlement ends 2027-03-31 | ~23.8 to stop-sell | 5.7 months to entitlement end | [204][197] |
| Jules | GA 2025-08-06 | wind-down announced 2026-10-29; sessions ended mid-November; shutdown reported for 2026-12-31 (M) | 14.8 to announcement | about 2 months | [246][247] |
| Firebase Studio | not captured | new workspaces disabled 2026-06-22; shutdown 2027-03-22 (M) | n/a | about 9 months | [248] |

Antigravity is now Google's single coding product: 2.0 launched 2026-05-19 and went GA in Gemini Enterprise on 2026-10-20, with 2.4M weekly active users (GOOGLE-CLAIM, July 2026). Microsoft's comparable record is one retired technical preview (Copilot Workspace, 13.0 months) and a rename of the Copilot SDK; GitHub Copilot has run continuously since 2021. Retiring four developer products in a year is the sharpest gap between Google's narrative and its delivery in this audit (HYPOTHESIS, M, that it raises switching-risk objections in coding deals) [249][190][207][124][151].

**The Assistant retirement slip.** Google said in March 2025 that classic Assistant would leave most phones "later this year". Removal began on 2026-09-04, 8.1 months late (W-005). Home devices have been in opt-in early access for 13.2 months (403 days since 2025-10-28), 20.7 months after the March 2025 announcement, and some capabilities now need a paid subscription (W-006) [181][184][186][188].

**The "attend for me" demo.** Duet AI's $30 launch in August 2023 showed Meet "join the meeting on your behalf". There is no launch, Labs release or withdrawal notice 39.2 months later (1,194 days). It is scored UNVERIFIABLE because it had no date, not because it is believed delivered. It repeats the pattern of the Gemini 1.0 launch video (December 2023), which Google confirmed was assembled from still frames and text prompts (PD-G-002) [167][171][250][251].

**From the re:Invent ledger.**

- **Model retirements.** Gemini 2.0 Flash retired 15.8 months after GA; 2.5 Pro and Flash 16.1 months after GA; shorter-term Flash models live about 5–6 months. Gemini 4 Argon was deprecated on the Gemini API 2.5 months after launch, with requests routed to the more expensive Carbon from 2026-12-15. Google's written lifecycle policy (at least 12 months for stable models) has been honored; the cadence is the customer cost (PD-G-028) [252][253].
- **Frontier models in preview.** Gemini 3 Pro and 3.1 Pro never reached GA on Vertex. A newer GA Pro-class model arrived with Gemini 4 Argon, 10.8 months after the 3 Pro preview. Gemini 4 Neon is GA only for "verified enterprise customers in select regions" (PD-G-030) [252][254][255].
- **TPU timing.** Trillium arrived on time. Ironwood reached GA on 2026-03-31, 3.0 months after "later this year" and 4.8 months after "generally available in the coming weeks" (PD-G-016). TPU 8t and 8i were promised for "GA later this year" on 2026-04-22 and have no release-note entry, price or zone with 26 days left (PD-G-017). Ironwood did submit to MLPerf Training v6.1 (results published 2026-11-16), at parity with NVIDIA's GB300 submission and ahead of Azure's GB200; the re:Invent study's statement that it had no MLPerf result predates that round and is superseded [256][257][258][259][260][24].
- **Capacity and price direction.** Alphabet's management said "we are compute constrained" (April 2026), and pay-as-you-go Gemini carries no assured throughput (PD-G-032). Workspace list prices rose 17–22% with the Gemini bundle; the Gemini 4 Argon and Carbon launch promotion ended on 2026-11-30; the Gemini 3.6–3.8 Flash list price doubles on 2027-01-01 [261][262][177][263][264].

**Same statistical treatment as for Microsoft (ESTIMATE).**

| Measure | Google | Method and sample |
|---|---|---|
| Dated commitments, 23 new entries (n=12) | On time 4: W-011 (81 days), W-019, W-021, W-022. Late 6: 1.5 (W-016 CSE), 2.6 (W-017), 6.2 (W-016 controls), 8.1 (W-005), 8.9 (W-001), 10.0 (W-008); median (6.2 + 8.1) ÷ 2 = 7.2 (190 and 247 days). Unverifiable 1: W-014 on-premises repositories "early 2025". Pending 1: W-018 to 2026-12-31. Missed 0 | Same tolerance and window rules as Microsoft, including the 3-month reading of "soon" and "coming weeks". W-016 contributes two dated elements |
| Dated commitments, combined with the re:Invent ledger (n=22) | On time 9. Late 8: 1.5, 1.6 (Jules), 2.6, 3.0 (Ironwood), 6.2, 8.1, 8.9, 10.0; median (3.0 + 6.2) ÷ 2 = 4.6. Unverifiable 3. Pending 2 (W-018, TPU 8). Missed 0. On time 9 of 17 resolved (52.9%) | re:Invent: on time 5, late 2, unverifiable 2, pending 1 (n=10) |
| Calendar-dated only, combined (n=20) | Late 6: 1.5, 1.6, 2.6, 3.0, 6.2, 8.1; median (2.6 + 3.0) ÷ 2 = 2.8 | Excludes the two "soon" items, for comparison with the re:Invent method |
| "Soon" and undated Workspace and agent features, first mention to GA (n=5) | Median 12.0; mean 12.4 | Table above |
| Own software, announcement or preview to GA (re:Invent, n=5) | Median 7.6; mean 7.3 | Starting points mix announcement, early access and preview |
| Renames and successor moves, 2025–26 | About 14; about 3 forced a migration | Both research samples combined |
| Developer offers, launch or GA to retirement step | Free Code Assist 15.7; Gemini CLI free tier 11.8; Jules 14.8; Code Assist Enterprise ~23.8. Median (14.8 + 15.7) ÷ 2 = 15.3 | Notice: 30 days for the free tier, 5.7 months for the Enterprise entitlement |
| Model GA to retirement | 15.8 to 16.1; shorter-term models about 5–6 | Lifecycle table |
| Silicon, announcement to GA | Trillium 7.1, on time; Ironwood 11.7, 3.0 late; TPU 8 pending | n=2 resolved |

Sources for this table: [184][169][190][197][198][199][202][218][219][221][225][246][256][252][258][259].


## 7. Symmetric comparison

The table applies one standard to both companies. Microsoft figures come from section 4; Google figures from section 6 and the re:Invent ledger. Samples differ in mix (section 1), so read differences of a few points as noise (ESTIMATE throughout unless labeled).

| Pattern | Microsoft | Google | Reading |
|---|---|---|---|
| Delivery share | DELIVERED 19 of 47 = 40.4% | 10 of 23 = 43.5%; 24 of 57 = 42.1% combined | About equal |
| Dated commitments missed outright | 1 of 15 (CISPE product, PD-MSFT-044) | 0 of 22 | Both rarely miss outright |
| Dated commitments late | 2 of 15; median 18.1 months | 8 of 22; median 4.6 months; 2.8 on calendar dates alone | Google is late more often; Microsoft by more |
| On time, of resolved dated commitments | 7 of 10 = 70.0% (63.6% on the strict Cobalt 100 reading) | 9 of 17 = 52.9% | Microsoft ahead, on small samples |
| "Soon" and similar language | Not sampled: "next month" kept (PD-MSFT-022); "coming weeks" unverifiable (-010) | Workspace and agent features: median 12.0 months to GA (n=5); the commercial "coming weeks" was kept in 81 days (W-011) | Google's "soon" is weak for features; Microsoft's is untested here |
| Announcement or preview to GA, own software | Product GAs: median 7.5 months (n=11). Platform software preview to GA: 5.4 (n=5). Microsoft 365, Windows and agent subset: 5.9 | Own software: median 7.6 (n=5, mixed starting points). Workspace and agent features: 12.0 | Equal overall; Microsoft faster on productivity and agent features |
| Silicon dates | Cobalt 100 and 200 met their years; Maia 100 rollout unverifiable; Maia 200 on Foundry due 2026-12-31 | Trillium on time; Ironwood 3.0 months late; TPU 8t and 8i due 2026-12-31 | Both have a dated chip promise open this month |
| Silicon access and measurement | Maia: no public price; no MLPerf result in any round (FACT, H) | Ironwood: $12.00 per chip-hour on demand; MLPerf Training v6.1 result (published 2026-11-16), no MLPerf Inference result; public zones only in us-central1; slices above 2,048 chips through the account team (FACT, H) | Google leads on measurability and rentability, not on obtainable capacity. Microsoft never offered Maia for rent, so this is a difference in offer, not a missed promise |
| First-party models | MAI: no Artificial Analysis index score; one provisional Arena WebDev placement (MAI-Code-2.1 #13, above Gemini 4 Hydrogen); image models corroborated; MAI Code 2 price claim uses a promotion | Gemini 3 Pro and 3.1 Pro never GA on Vertex; Gemini 4 Neon gated; Argon deprecated on the Gemini API after 2.5 months | Different weaknesses: Microsoft's claims, Google's availability and lifecycle |
| Launch demos | Recall pulled before launch, shipped 10.2 months late (PD-MSFT-030) | Gemini 1.0 video assembled from still frames (PD-G-002); "attend for me" undelivered after 39.2 months (W-002) | Both have demos that ran ahead of products |
| Renames, 2025–26 | About 16 (0.67 a month); 3 forced a migration | About 14 (0.58 a month); about 3 forced a migration | About equal |
| Retirements | Four bets retired 2023–25, median lifetime 22.5 months; one developer technical preview retired (13.0 months) | Four developer products retired or retiring in 2026 (Code Assist, Gemini CLI, Jules, Firebase Studio); median 15.3 months from launch or GA to the retirement step across four measured offers; notice 30 days to 5.7 months | Google's developer-tool continuity is the weaker record |
| Adoption metrics | Five Fortune 500 metrics; seat count withheld since October 2026; 15M paid seats at the last paired date (2026-01-28) | "Nearly 90% of the Fortune 100 use" (undefined); latest seat figure found: 8M+ paid seats (2026-02-04) | Neither publishes a stable, defined series. At the paired date Microsoft reported about twice Google's paid seats, on different definitions; Workspace's included Gemini is not counted |
| Verifiability | UNVERIFIABLE 10 of 47 = 21.3% | 5 of 57 = 8.8% | Not directly comparable: Microsoft's vendor-run efficiency and adoption claims are ledger entries, while Google's comparable claims (serving cost, seat counts) sit outside its ledger |
| Capacity | Horizon moved three times by about 6 months, then dropped | "Compute constrained" (April 2026); pay-as-you-go Gemini has no assured throughput; no date given | No Google lead on obtainable capacity |
| Regional and regulatory | EU Data Boundary 25.9 months late; CISPE missed; Copilot in-country re-scoped, Japan to 2028 | Sovereign Controls 1.5 and 6.2 months late; S3NS 2.6 months late (partner); Gemini Enterprise in-country in Japan, India and Singapore (GA with allowlist); newest Vertex models in-region outside the US and EU need Single Zone Provisioned Throughput (PD-G-033) | Google is ahead on Japan in-country for agents, on Flash-class models; both are late on sovereignty |
| Bundles and offers | Copilot Pro replaced by Microsoft 365 Premium; credit-based pricing from September 2026 | "No add-ons" lasted about five months for frontier features; Code Assist dropped from Gemini Enterprise; Workspace list prices up 17–22% | Both reshape bundles within a year |
| Security self-reporting | No security entry DELIVERED; SFI progress self-reported | Not audited in this sample | No comparison possible |
| Contractual latency terms | From December 2026: tokens-per-second SLA with a 10% credit for Provisioned Managed and Priority Processing; per-model targets and GPT-6.2 coverage not published | Provisioned-throughput latency SLO names only Gemini 2.5 models | Microsoft ahead on provisioned deployments; neither has a verified latency term on its current flagship |

Sources for this table: [17][24][265][266][259][30][34][254][255][253][70][250][251][171][36][2][1][261][262][139][147][163][221][227][52][158][175][197][177][166].

### Where each company's narrative runs ahead of delivery

**Microsoft** delivers what it sells through existing contracts: Azure platform services, Copilot SKUs at announced dates and prices, Cobalt, and access to OpenAI and Anthropic models. Its narrative runs ahead in six places: Maia's open serving date and unmeasured efficiency, Windows AI, adoption metrics, capacity dates, regional and regulatory commitments, and claims for its own models. In this sample one in five of its entries cannot be settled from public evidence, partly because its vendor-run claims were entered in the ledger while Google's were not.

**Google** delivers dated commercial terms and infrastructure GA that it has priced. Its narrative runs ahead on "soon" for Workspace and agent features, on the continuity of developer tools and offers, on renames, on frontier models held in preview, on TPU timing, on model lifecycles and on price direction. Its distinctive weakness is continuity. A customer who adopted a free or paid Google coding tool in 2025 has been asked to move in 2026.

**The plain conclusion.** Neither company has a general credibility advantage. Both rarely miss a dated commitment outright. Microsoft is late less often but by much more when it is late (median 18.1 months against 4.6). Google renames at about the same rate and retires faster. Google has specific, defensible advantages: Ironwood has an MLPerf training result and a public price while Maia has neither (Microsoft never offered Maia for rent), and Gemini Enterprise offers in-country processing in Japan now, on Flash-class models, while Microsoft has moved Japan to 2028. Google has specific disadvantages: developer-tool continuity, Workspace "soon", frontier model GA and contractual latency terms (HYPOTHESIS, M, that these hold beyond the sampled entries).

### How Google should talk about Microsoft's promises without hypocrisy

1. **Use one proof standard and state it.** Ask customers to request a dated, GA, priced, region-listed commitment in writing for any Ignite 2026 item they plan around. This is the test this ledger applies to both companies. Trade-off: customers will apply it to TPU 8, Gemini 4 Neon, computer use and Antigravity.
2. **Press on Maia's measurability.** Maia has no independent measurement; Ironwood has an MLPerf Training result and a public price. Do not call Maia's lack of a rentable SKU a broken promise: Microsoft never offered one, and the open promise is Foundry and GitHub Copilot on Maia by end-2026. Ask whether "Maia serving Foundry by end of year" has a customer-selectable SKU or only Microsoft-chosen routing. Trade-off: Ironwood has no MLPerf Inference result, its public zones are only in us-central1, and TPU 8 is open in the same month. This line holds only if Google meets re:Invent action P0-5 (TPU 8 GA or a public reset by 2026-12-31). Accountable function: Cloud TPU product management. [INPUT: Ironwood zone expansion dates and TPU 8t and 8i status that can be stated publicly]
3. **Press on Japan in-country processing.** Microsoft moved Japan from end-2025 to 2028 within 4.9 months of the promise. Gemini Enterprise offers Japan, India and Singapore now. Trade-off: Google's offer needs an allowlist, runs Flash-class models, and does not list Australia; the newest Vertex models need Single Zone Provisioned Throughput for in-region processing outside the US and EU (PD-G-033). Demand for in-country processing is unproven, and Japan's large integrators are in Microsoft's skilling program, so the selling window is about one year once supplier review is counted (HYPOTHESIS, L–M). Related to re:Invent action P0-1. Accountable functions: Gemini Enterprise product management and Cloud AI product management. [INPUT: allowlist approval lead time and capacity in Japan, India and Singapore]
4. **Frame seat opacity as questions, not failure.** Missing metrics are not evidence of weak adoption. Ask Microsoft's customers what "use" and "agents" mean in the 80% and 50M figures. Trade-off: Google's "nearly 90% of the Fortune 100 use" is equally undefined, and the question will come back. [INPUT: a defined Gemini Enterprise paid-seat or active-user figure Google is prepared to publish]
5. **Ask, do not assert, on mixed items.** MAI Code 2 at list price, Copilot Code GA, Work IQ plugins, Windows agents and the GPT-6.2 lifecycle are open, not failed. Trade-off: customers will ask Google the same about Antigravity continuity and Gemini 4 Neon eligibility. [INPUT: an Antigravity continuity commitment developer products can make] [INPUT: Gemini 4 Neon eligibility criteria and region expansion dates]
6. **Do not use these as attack lines:** renames, developer-tool continuity, "soon", capacity, adoption metrics, bundle changes and latency terms. Google's record is equal or weaker on each. Trade-off: some of these resonate with buyers, and leaving them unused gives up easy talking points. [INPUT: win/loss records showing which Microsoft objections actually move deals]
7. **Fix Google's own gaps before pressing Microsoft on theirs.**
   - P0-5: TPU 8 GA or a public reset by 2026-12-31 (Cloud TPU product management).
   - P0-2: price and lifecycle predictability, including longer model lifetimes and notice before promotions end (Cloud pricing and Cloud AI product management).
   - P0-3: enterprise-ready frontier models, including extending the provisioned-throughput latency SLO from Gemini 2.5 to Gemini 4 (Cloud AI product management).
   - P0-1: capacity, quota and reliability terms (Cloud AI product management and Cloud capacity planning).
   - New: an Antigravity continuity commitment with a minimum notice period and a documented path for Code Assist code-customization indexes (developer products).
   - New: "soon" discipline. Name a quarter or say nothing in Workspace and agent launches (Workspace product management).
   - Trade-off: each commitment reduces Google's freedom to change products and puts Google's next year into the same kind of ledger.

## 8. Open questions

1. Does Maia 200 serve Foundry and GitHub Copilot customers by 2026-12-31, and can a customer select it? Re-check 2027-01-15 (PD-MSFT-003).
2. Does Cobalt 200 reach the 23 regions stated at Ignite, and on what dates? Re-check 2027-01-15.
3. Do TPU 8t and 8i reach GA with prices and zones by 2026-12-31, or does Google reset the date in public? Re-check 2027-01-02 (PD-G-017; re:Invent action P0-5).
4. Does Googlebook come with a documented migration path and enterprise management for ChromeOS fleets? Re-check 2027-01-02 (W-018).
5. Does Microsoft restore a paid-seat figure at the FY27 Q2 earnings call (expected late January 2027; date to be confirmed)?
6. What do "use" (80% of the Fortune 500 for Cowork; nearly 90% of the Fortune 100 for Gemini Enterprise) and "agents" (50M) mean, and will either company define them?
7. Do the five remaining Copilot in-country countries (Australia, India, UAE, UK and US) reach GA by end-2026? Re-check 2027-01-15.
8. What are GPT-6.2's lifecycle terms and in-country options in APAC? Re-check 2027-01-15.
9. Do Work IQ plugins reach GA within the 3-month reading of "coming soon"? Re-check 2027-02-17.
10. When do Foundry Local and GitHub Enterprise Local for Sovereign Private Cloud reach GA? Re-check 2027-01-15, then 2027-04-30 under the 5.4-month preview-to-GA pattern.
11. What are the per-model tokens-per-second targets in Microsoft's new latency SLA, and does Google extend its latency SLO beyond Gemini 2.5? Re-check 2027-01-15.
12. Will Google ship or withdraw "attend for me" (W-002)? No re-check date can be set; the claim was never dated.
13. Does Copilot Code reach GA in December as announced, and at what price? Re-check 2027-01-15 for GA and 2027-04-30 for pricing.
14. Can Google's computer-use GA in the Gemini API (2026-10-30) be confirmed from a primary source (W-010)?
15. Did Saudi Arabia East go live in November 2026 as stated? Its status was not captured [267]. Re-check 2027-01-15.
16. How did Microsoft's Ignite 2025 "agentic OS" commitments for Windows fare? They were not audited as separate entries here. Re-check agents in Windows 11 on 2027-03-31.
17. Does MAI Code 2's price-performance hold at list price after the promotion ends on 2027-05-17? Re-check 2027-05-18 for the list price and 2027-08-15 for 90 days of independent results.
18. Would a matched re-sample, with the same brief for both companies, change the conclusions in section 7? [INPUT: whether Cloud AI competitive intelligence wants this done]

## 9. Sources

1. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
2. 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
3. Gartner First Take on Microsoft Agent 365 — Gartner, 2026-03. https://www.gartner.com/en/documents/7567237
4. Microsoft FY25 Q2 earnings call — Microsoft, 2025-01-29. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q2
5. Answering Europe's call: storing and processing EU data in the EU — Microsoft, 2021-05-06. https://blogs.microsoft.com/eupolicy/2021/05/06/eu-data-boundary/
6. Microsoft Ignite March 2021 Book of News — Microsoft, 2021-03-02. https://news.microsoft.com/ignite-march-2021-book-of-news/
7. Recap of Microsoft Ignite 2026: Copilot as the Work OS and Agent Governance — InfoQ, 2026-11-26. https://infoq.com/news/2026/11/microsoft-ignite-2026-recap
8. Azure OpenAI Service pricing — Microsoft, accessed 2026-12-05. https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
9. Ignite 2026 keynote recap (Korean) — Microsoft Azure Korea community blog, 2026-11-18. https://microsoft.github.io/azurekorea/ignite-2026-keynote-recap/
10. GitHub Enterprise Local overview — Microsoft Learn, accessed 2026-12-05. https://learn.microsoft.com/azure/azure-sovereign-clouds/private/github-local/github-local-overview
11. Gemini Computer Use Reaches GA 388 Days After First Preview — FourWeekMBA, 2026 (secondary, L–M). https://fourweekmba.com/ai-gemini-computer-use-reaches-ga-388-days-after-first-preview/
12. Gemini API computer use generally available — Data Studios, 2026-11 (secondary, L–M). https://www.datastudios.org/post/gemini-api-computer-use-generally-available-interactions-generatecontent
13. Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent
14. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
15. Copilot at Microsoft Ignite: expanding what's possible with intelligence built for work — Microsoft, 2026-11-17. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
16. Azure Cobalt 200 VMs now available: proven on real workloads and built for the agentic era — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/
17. Maia 200: The AI accelerator built for inference — Microsoft, 2026-01-26. https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/
18. Microsoft to expand Azure Maia system to multi-gigawatt deployments — Microsoft, 2026-10-12. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
19. Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative — Microsoft, 2026-07-10. https://microsoft.com/en-us/security/blog/2026/07/10/securing-our-future-july-2026-progress-report-on-microsofts-secure-future-initiative
20. With a systems approach to chips, Microsoft aims to tailor everything 'from silicon to service' to meet AI demand — Microsoft, 2023-11-15. https://news.microsoft.com/source/features/ai/in-house-chips-silicon-to-service-to-meet-ai-demand/
21. Microsoft Ignite 2023 Book of News — Microsoft, 2023-11-15. https://news.microsoft.com/ignite-2023-book-of-news/
22. Microsoft's next-gen AI chip production delayed to 2026, The Information reports — The Star (Reuters), 2025-06-27. https://www.thestar.com.my/tech/tech-news/2025/06/27/microsoft039s-next-gen-ai-chip-production-delayed-to-2026-the-information-reports
23. Microsoft's own AI chip delayed six months in major setback — Tom's Hardware, 2025-06-27. https://www.tomshardware.com/tech-industry/semiconductors/microsofts-own-ai-chip-delayed-six-months-in-major-setback-in-house-chip-now-reportedly-expected-in-2026-but-wont-hold-a-candle-to-nvidia-blackwell
24. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17 (results published 2026-11-16). https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
25. Azure Cobalt 100-based virtual machines are now generally available — Microsoft Azure Blog, 2024-10-03. https://azure.microsoft.com/en-us/blog/azure-cobalt-100-based-virtual-machines-are-now-generally-available/
26. Microsoft Ignite 2025 Book of News — Microsoft, 2025-11-18. https://news.microsoft.com/ignite-2025-book-of-news/
27. Announcing Cobalt 200: Azure's next cloud-native CPU — Microsoft Tech Community, 2025-11-18. https://techcommunity.microsoft.com/blog/azureinfrastructureblog/-/4469807
28. Two new in-house models: MAI-Voice-1 and MAI-1-preview — Microsoft AI, 2025-08-28. https://microsoft.ai/news/two-new-in-house-models/
29. LMArena text leaderboard update: MAI-1-preview debuts at #13 — Texxr (LMArena post), 2025-08-28. https://texxr.com/handle/lmarena_ai
30. MAI-1-preview — AI Wiki, accessed 2026-12-05. https://aiwiki.ai/wiki/mai_1_preview/raw
31. Building a hill-climbing machine: launching seven new MAI models — Microsoft, 2026-06-02. https://news.microsoft.com/source/asia/features/building-a-hillclimbing-machine-launching-seven-new-mai-models/
32. At Build 2026, Mustafa Suleyman finally revealed Microsoft's AI moves — Digit, 2026-06. https://www.digit.in/features/general/at-build-2026-mustafa-suleyman-finally-revealed-microsofts-ai-moves.html
33. Microsoft Ignite 2026: seven new world-class models at scalable price-performance — Microsoft AI, 2026-11-17. https://microsoft.ai/news/microsoft-ignite-2026/
34. MAI Code 2 is 96% of Opus 5.5, but 5% is a promo price — Botmonster, 2026-11-30. https://botmonster.com/ai/mai-code-2-is-96-of-opus-5-5-but-5-is-a-promo-price/
35. Microsoft's MAI-Code-2.1 hits Arena's top 13 at 5% of Claude's price — AlphaSignal, 2026-11-25. https://alphasignal.ai/news/microsoft-s-mai-code-2-1-hits-arena-s-top-13-at-5-of-claude-s-price
36. Microsoft FY27 Q1 earnings call — Microsoft, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
37. MAI-Image-2.6 launches at No. 2 on Arena ahead of Google, Meta and xAI — Microsoft AI, 2026-08. https://microsoft.ai/news/mai-image-2-6-launches-at-no-2-on-arena-ahead-of-google-meta-and-xai
38. Arena text-to-image leaderboard: mai-image-2.6 model page — Arena (LMArena), accessed 2026-12-05 (ranking update 2026-11-16). https://arena.ai/leaderboard/image/text-to-image/models/mai-image-2.6-nchk
39. Arena text-to-image leaderboard: mai-image-1 model page — Arena (LMArena), accessed 2026-12-05. https://arena.ai/leaderboard/image/text-to-image/models/mai-image-1-if7e
40. Microsoft takes on AI rivals with three new foundational models — TechCrunch, 2026-04-02. https://techcrunch.com/2026/04/02/microsoft-takes-on-ai-rivals-with-three-new-foundational-models/
41. Tiny but mighty: The Phi-3 small language models with big potential — Microsoft, 2024-04-23. https://news.microsoft.com/source/features/ai/the-phi-3-small-language-models-with-big-potential/
42. Introducing Phi-4: Microsoft's newest small language model specializing in complex reasoning — Microsoft Tech Community, 2024-12-12. https://techcommunity.microsoft.com/blog/aiplatformblog/introducing-phi-4-microsoft%E2%80%99s-newest-small-language-model-specializing-in-comple/4357090
43. Get started with Phi Silica in the Windows App SDK — Microsoft Learn, accessed 2026-12-05. https://learn.microsoft.com/en-us/windows/ai/apis/phi-silica
44. Microsoft-Decision-1.1 generally available — Microsoft, 2026-11-17. https://commandline.microsoft.com/microsoft-decision-model-ga/
45. Furthering our AI ambitions: announcing Bing Chat Enterprise and Microsoft 365 Copilot pricing — Microsoft, 2023-07-18. https://blogs.microsoft.com/blog/2023/07/18/furthering-our-ai-ambitions-announcing-bing-chat-enterprise-and-microsoft-365-copilot-pricing/
46. Announcing Microsoft Copilot, your everyday AI companion — Microsoft, 2023-09-21. https://blogs.microsoft.com/blog/2023/09/21/announcing-microsoft-copilot-your-everyday-ai-companion/
47. Bringing the full power of Copilot to more people and businesses — Microsoft, 2024-01-15. https://blogs.microsoft.com/blog/2024/01/15/bringing-the-full-power-of-copilot-to-more-people-and-businesses/
48. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026-05-01. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
49. Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
50. Copilot for all: Introducing Microsoft 365 Copilot Chat — Microsoft, 2025-01-15. https://blogs.microsoft.com/blog/2025/01/15/copilot-for-all-introducing-microsoft-365-copilot-chat/
51. Microsoft Ignite 2023: AI transformation and the technology driving change — Microsoft, 2023-11-15. https://blogs.microsoft.com/blog/2023/11/15/microsoft-ignite-2023-ai-transformation-and-the-technology-driving-change/
52. Meet Microsoft 365 Premium: your AI and productivity powerhouse — Microsoft, 2025-10-01. https://www.microsoft.com/en-us/microsoft-365/blog/2025/10/01/meet-microsoft-365-premium-your-ai-and-productivity-powerhouse/
53. Microsoft adds Microsoft 365 Premium, cuts Copilot Pro — PCWorld, 2025-10-01. https://www.pcworld.com/article/2925962/microsoft-adds-microsoft-365-premium-cuts-copilot-pro.html
54. About Microsoft Copilot Pro — Microsoft Support, accessed 2026-12-05. https://support.microsoft.com/ja-JP/Microsoft-365-Copilot/about-microsoft-copilot-pro
55. Copilot is now included in Microsoft 365 Personal and Family — Microsoft, 2025-01-16. https://www.microsoft.com/en-us/microsoft-365/blog/2025/01/16/copilot-is-now-included-in-microsoft-365-personal-and-family/
56. Microsoft in court for allegedly misleading millions of Australians over Microsoft 365 subscriptions — ACCC, 2025-10-27. https://www.accc.gov.au/media-release/microsoft-in-court-for-allegedly-misleading-millions-of-australians-over-microsoft-365-subscriptions
57. Microsoft apologizes for not explaining cheaper no-AI M365 plans — The Register, 2025-11-06. https://www.theregister.com/2025/11/06/microsoft_copilot_m365_apology/
58. Is Microsoft losing the AI race? Copilot web is still stuck at 1% market share — Windows Latest, 2026-01-09. https://www.windowslatest.com/2026/01/09/is-microsoft-losing-the-ai-race-copilot-web-is-still-stuck-at-1-market-share-we-dont-know-how-popular-it-is-on-windows-11
59. ChatGPT reigns sovereign in the AI chatbot market share as Microsoft Copilot catches up on Perplexity — TechRadar, 2026. https://www.techradar.com/pro/chatgpt-reigns-sovereign-in-the-ai-chatbot-market-share-as-microsoft-copilot-catches-up-on-perplexity
60. Microsoft FY25 Q4 earnings conference call — Microsoft Investor Relations, 2025-07-30. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q4
61. Microsoft FY26 Q1 earnings conference call — Microsoft Investor Relations, 2025-10-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q1
62. New autonomous agents scale your team like never before — Microsoft, 2024-10-21. https://blogs.microsoft.com/blog/2024/10/21/new-autonomous-agents-scale-your-team-like-never-before/
63. What's new in Copilot Studio: March 2025 — Microsoft, 2025-03. https://www.microsoft.com/en-us/microsoft-copilot/blog/copilot-studio/whats-new-in-copilot-studio-march-2025/
64. Microsoft FY25 Q3 earnings call — Microsoft, 2025-04-30. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q3
65. Unlock a new era of innovation with Windows Copilot Runtime and Copilot+ PCs — Microsoft Windows Blogs, 2024-05-21. https://blogs.windows.com/windowsdeveloper/2024/05/21/unlock-a-new-era-of-innovation-with-windows-copilot-runtime-and-copilot-pcs/
66. Windows AI comparison: naming history — Microsoft Learn, accessed 2026-12-05. https://learn.microsoft.com/windows/ai/windows-ai-comparison
67. Copilot+ laptops arrived in force at CES 2026 just as Windows left NPUs behind — PCWorld, 2026-01-15. https://www.pcworld.com/article/3028591/copilot-laptops-arrived-in-force-at-ces-2026-just-as-windows-left-npus-behind.html
68. Introducing Copilot+ PCs — Microsoft, 2024-05-20. https://blogs.microsoft.com/blog/2024/05/20/introducing-copilot-pcs/
69. Update on the Recall preview feature for Copilot+ PCs — Microsoft Windows Blogs, 2024-06-07. https://blogs.windows.com/windowsexperience/2024/06/07/update-on-the-recall-preview-feature-for-copilot-pcs/
70. Windows Recall general availability — Windows Central, 2025-04-25. https://www.windowscentral.com/software-apps/windows-11/windows-recall-general-availability-2025-copilot
71. Microsoft adds export option to Windows Recall in Europe — The Register, 2025-06-16. https://www.theregister.com/2025/06/16/microsoft_snapshot_export_recall/
72. Microsoft brings Recall feature to Europe — TechCentral.ie, 2025-07-30. https://www.techcentral.ie/microsoft-brings-recall-feature-to-europe/
73. Microsoft's Copilot+ AI PC plan fizzled, but it still served a purpose — Engadget, 2025-12-05. https://www.engadget.com/computing/laptops/microsofts-copilot-ai-pc-plan-fizzled-but-it-still-served-a-purpose-130000239.html
74. Microsoft and OpenAI extend partnership — Microsoft, 2023-01-23. https://blogs.microsoft.com/blog/2023/01/23/microsoftandopenaiextendpartnership/
75. Microsoft is no longer OpenAI's exclusive cloud provider — TechCrunch, 2025-01-21. https://techcrunch.com/2025/01/21/microsoft-is-no-longer-openais-exclusive-cloud-provider
76. The next chapter of the Microsoft-OpenAI partnership — Microsoft, 2025-10-28. https://blogs.microsoft.com/blog/2025/10/28/the-next-chapter-of-the-microsoft-openai-partnership/
77. The next phase of the Microsoft-OpenAI partnership — Microsoft, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
78. Microsoft and OpenAI's open relationship is now official — The Register, 2026-04-27. https://www.theregister.com/2026/04/27/microsofts_and_openai_change_relationship/
79. Introducing GPT-4o: OpenAI's new flagship multimodal model now in preview on Azure — Microsoft Azure Blog, 2024-05-13. https://azure.microsoft.com/en-us/blog/introducing-gpt-4o-openais-new-flagship-multimodal-model-now-in-preview-on-azure/
80. GPT-5 in Azure AI Foundry: the future of AI apps and agents starts here — Microsoft Azure Blog, 2025-08-07. https://azure.microsoft.com/en-us/blog/gpt-5-in-azure-ai-foundry-the-future-of-ai-apps-and-agents-starts-here/
81. What's new in Microsoft Foundry at Ignite 2026 — Microsoft DevBlogs, 2026-11-24. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
82. Microsoft FY26 Q2 press release and webcast — Microsoft, 2026-01-28. https://www.microsoft.com/en-us/investor/earnings/fy-2026-q2/press-release-webcast
83. Microsoft FY26 Q2 earnings conference call — Microsoft Investor Relations, 2026-01-28. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2
84. Microsoft announces new Azure OpenAI Service — Microsoft, 2021-11-02. https://blogs.microsoft.com/ai/new-azure-openai-service/
85. General availability of Azure OpenAI Service expands access to large, advanced AI models with added enterprise benefits — Microsoft Azure Blog, 2023-01-16. https://azure.microsoft.com/en-us/blog/general-availability-of-azure-openai-service-expands-access-to-large-advanced-ai-models-with-added-enterprise-benefits/
86. Looking back on FY24: from Copilots empowering human achievement to leading AI Transformation — Microsoft, 2024-07-29. https://blogs.microsoft.com/blog/2024/07/29/looking-back-on-fy24-from-copilots-empowering-human-achievement-to-leading-ai-transformation/
87. Announcing Microsoft Secure Future Initiative to advance security engineering — Microsoft, 2023-11-02. https://blogs.microsoft.com/on-the-issues/2023/11/02/secure-future-initiative-sfi-cybersecurity-cyberattacks/
88. Prioritizing security above all else — Microsoft, 2024-05-03. https://blogs.microsoft.com/blog/2024/05/03/prioritizing-security-above-all-else/
89. Disrupting active exploitation of on-premises SharePoint vulnerabilities — Microsoft, 2025-07-22. https://www.microsoft.com/en-us/security/blog/2025/07/22/disrupting-active-exploitation-of-on-premises-sharepoint-vulnerabilities/
90. Copilot spills the beans, summarizing emails it's not supposed to read — The Register, 2026-02-18. https://www.theregister.com/2026/02/18/microsoft_copilot_data_loss_prevention/
91. Cyber Safety Review Board releases report on Microsoft Online Exchange incident from Summer 2023 — US DHS, 2024-04-02. https://www.dhs.gov/news/2024/04/02/cyber-safety-review-board-releases-report-microsoft-online-exchange-incident-summer
92. Microsoft's work to strengthen cybersecurity protection — Microsoft, 2024-06-13. https://blogs.microsoft.com/on-the-issues/2024/06/13/microsofts-work-to-strengthen-cybersecurity-protection/
93. EchoLeak AI attack enabled theft of sensitive data via Microsoft 365 Copilot — SecurityWeek, 2025-06-11. https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/
94. Researchers detail zero-click Copilot exploit 'EchoLeak' — Dark Reading, 2025-06-11. https://www.darkreading.com/application-security/researchers-detail-zero-click-copilot-exploit-echoleak
95. Microsoft says bug causes Copilot to summarize confidential emails — BleepingComputer, 2026-02. https://www.bleepingcomputer.com/news/microsoft/microsoft-says-bug-causes-copilot-to-summarize-confidential-emails/
96. 'Reprompt' attack lets attackers steal data from Microsoft Copilot — Malwarebytes, 2026-01-15. https://www.malwarebytes.com/blog/news/2026/01/reprompt-attack-lets-attackers-steal-data-from-microsoft-copilot
97. Microsoft 365 Copilot SearchLeak: one-click data exfiltration — The Next Web, 2026-06-15. https://thenextweb.com/news/microsoft-365-copilot-searchleak-one-click-data-exfiltration
98. Microsoft announces new Copilot Copyright Commitment for customers — Microsoft, 2023-09-07. https://blogs.microsoft.com/on-the-issues/2023/09/07/copilot-copyright-commitment-ai-legal-concerns/
99. Microsoft FY25 Q1 earnings call — Microsoft, 2024-10-30. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q1
100. Microsoft FY26 Q3 earnings conference call — Microsoft Investor Relations, 2026-04-29. https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3
101. Microsoft FY26 Q4 earnings call — Microsoft, 2026-07-29. https://microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4
102. Microsoft adds higher-priced Office tier with Copilot as it tries to juice sales with AI — CNBC, 2026-03-09. https://www.cnbc.com/2026/03/09/microsoft-office-365-e7-copilot-ai.html
103. Microsoft 365 Copilot Experiment: Cross-Government Findings Report — GOV.UK, 2025-06-02. https://www.gov.uk/government/publications/microsoft-365-copilot-experiment-cross-government-findings-report
104. Microsoft 365 Copilot pilot: DBT evaluation report — GOV.UK, 2025-09. https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report
105. An evaluation of DWP's Microsoft 365 Copilot trial — GOV.UK, 2026-01. https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial
106. Gartner: Microsoft Copilot hype offset by ROI and readiness realities — Techpartner.news, 2025-06-26. https://www.techpartner.news/news/gartner-microsoft-copilot-hype-offset-by-roi-and-readiness%20realities-618118
107. One year on: Progress on our European digital commitments — Microsoft, 2026-04-29. https://blogs.microsoft.com/on-the-issues/2026/04/29/one-year-on-progress-on-our-european-digital-commitments/
108. Expanding model choice in Microsoft 365 Copilot — Microsoft, 2025-09-24. https://www.microsoft.com/en-us/microsoft-365/blog/2025/09/24/expanding-model-choice-in-microsoft-365-copilot/
109. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Microsoft, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
110. Microsoft Ignite 2024 Book of News — Microsoft, 2024-11-19. https://news.microsoft.com/ignite-2024-book-of-news/
111. Microsoft Build 2025 Book of News — Microsoft, 2025-05-19. https://news.microsoft.com/build-2025-book-of-news/
112. Foundry Agent Service is generally available — Microsoft DevBlogs, 2026-03-16. https://devblogs.microsoft.com/foundry/foundry-agent-service-ga/
113. Empowering multi-agent apps with the open Agent2Agent (A2A) protocol — Microsoft, 2025-05-07. https://www.microsoft.com/en-us/microsoft-cloud/blog/2025/05/07/empowering-multi-agent-apps-with-the-open-agent2agent-a2a-protocol/
114. A2A endpoints and A2A tool in Microsoft Foundry agents — Microsoft Tech Community, 2026. https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/a2a-endpoints-and-a2a-tool-in-microsoft-foundry-agents/4557115
115. Agent 365 will be generally available on May 1, 2026 — Microsoft Tech Community, 2026-03. https://techcommunity.microsoft.com/discussions/agent-365-discussions/agent-365-will-be-generally-available-on-may-1-2026/4500380
116. Azure Container Apps serverless GPUs public preview — Microsoft Tech Community, 2024-11-19. https://techcommunity.microsoft.com/blog/appsonazureblog/-/4288571
117. Announcing GA for Azure Container Apps serverless GPUs — Microsoft Tech Community, 2025-03-18. https://techcommunity.microsoft.com/blog/appsonazureblog/announcing-ga-for-azure-container-apps-serverless-gpus/4394302
118. Using serverless GPUs in Azure Container Apps — Microsoft Learn, accessed 2026-12-05. https://learn.microsoft.com/en-us/azure/container-apps/gpu-serverless-overview
119. Prepare your data for AI innovation with Microsoft Fabric, now generally available — Microsoft, 2023-11-15. https://www.microsoft.com/en-us/microsoft-fabric/blog/2023/11/15/prepare-your-data-for-ai-innovation-with-microsoft-fabric-now-generally-available/
120. Public preview: Mirroring Azure Cosmos DB in Microsoft Fabric — Microsoft DevBlogs, 2024-03-26. https://devblogs.microsoft.com/cosmosdb/public-preview-mirroring-azure-cosmos-db-in-microsoft-fabric/
121. Announcing Mirroring Azure SQL Database in Fabric now generally available — Microsoft Fabric Blog, 2024-11-19. https://blog.fabric.microsoft.com/en-us/blog/announcing-mirroring-azure-sql-database-in-fabric-now-generally-available-ga
122. Mirroring SQL Server, Postgres DB, Cosmos DB and updates to Snowflake mirroring now GA — Microsoft Fabric Blog, accessed 2026-12-05. https://blog.fabric.microsoft.com/en/blog/mirroring-sql-server-postgres-db-cosmos-db-and-updates-to-snowflake-mirroring-now-ga
123. The next wave of Azure innovation: Azure AI Foundry, intelligent data, and more — Microsoft Azure Blog, 2024-11-19. https://azure.microsoft.com/en-us/blog/the-next-wave-of-azure-innovation-azure-ai-foundry-intelligent-data-and-more/
124. GitHub Copilot Workspace: welcome to the Copilot-native developer environment — GitHub, 2024-04-29. https://github.blog/news-insights/product-news/github-copilot-workspace/
125. Copilot Workspace project page (GitHub Next): technical preview sunset 2025-05-30 — GitHub Next, accessed 2026-12-05. https://githubnext.com/projects/copilot-workspace
126. New licensing benefits make bringing workloads and licenses to partners' clouds easier — Microsoft, 2022-08-29. https://blogs.microsoft.com/blog/2022/08/29/new-licensing-benefits-make-bringing-workloads-and-licenses-to-partners-clouds-easier/
127. Cloud services market investigation — GOV.UK, accessed 2026-12-05. https://www.gov.uk/cma-cases/cloud-services-market-investigation
128. CMA launches strategic market status investigation into Microsoft's business software ecosystem — GOV.UK, 2026-05-14. https://www.gov.uk/government/news/cma-launches-strategic-market-status-investigation-into-microsofts-business-software-ecosystem
129. CMA consults on designating Microsoft with SMS under DMCC Act — Society for Computers and Law, 2026-10-28. https://www.scl.org/cma-consults-on-designating-microsoft-with-sms-under-dmcc-act/
130. CMA announces package of actions on business software and cloud services — GOV.UK, 2026. https://www.gov.uk/government/news/cma-announces-package-of-actions-on-business-software-and-cloud-services
131. Microsoft settles with European cloud trade body over antitrust complaints — TechCrunch, 2024-07-10. https://techcrunch.com/2024/07/10/microsoft-settles-with-european-cloud-trade-body-over-antitrust-complaints
132. CISPE and Microsoft agree settlement in fair software licensing case — CISPE, 2024-07-10. https://cispe.cloud/cispe-and-microsoft-agree-settlement-in-fair-software-licensing-case/
133. Microsoft blows deadline for special Azure for EU hosters — The Register, 2025-05-16. https://www.theregister.com/2025/05/16/cispe_and_microsoft_abandon_dreams/
134. Microsoft offers EU cloud providers fresh commercial terms, staves off risk of litigation — The Register, 2025-07-11. https://www.theregister.com/2025/07/11/microsoft_offers_eu_cloud_providers/
135. EU cloud gang wins Microsoft concessions, but fair software licensing group brands them 'stalling tactic' — The Register, 2025-07-18. https://www.theregister.com/2025/07/18/cispe_microsoft_concessions/
136. Microsoft expects capacity constraints, capex acceleration to continue — Directions on Microsoft, 2026-07-30. https://www.directionsonmicrosoft.com/microsoft-expect-capacity-constraints-capex-acceleration-to-continue/
137. The golden opportunity for American AI — Microsoft, 2025-01-03. https://blogs.microsoft.com/on-the-issues/2025/01/03/the-golden-opportunity-for-american-ai/
138. Microsoft FY25 Q4 press release and webcast — Microsoft, 2025-07-30. https://www.microsoft.com/en-us/investor/earnings/fy-2025-q4/press-release-webcast
139. Microsoft completes landmark EU Data Boundary, offering enhanced data residency and transparency — Microsoft, 2025-02-26. https://blogs.microsoft.com/on-the-issues/2025/02/26/microsoft-completes-landmark-eu-data-boundary/
140. Microsoft announces new European digital commitments — Microsoft, 2025-04-30. https://blogs.microsoft.com/on-the-issues/2025/04/30/european-digital-commitments/
141. Microsoft pats itself on the back over European commitments — ITPro, 2026-04. https://www.itpro.com/software/microsoft/microsoft-pats-itself-on-the-back-over-european-commitments
142. Microsoft Mesh: a new mixed-reality platform — Microsoft, 2021-03-02. https://news.microsoft.com/source/features/innovation/microsoft-mesh/
143. Microsoft mops up Mesh after another metaverse misfire — The Register, 2025-12-02. https://www.theregister.com/2025/12/02/microsoft_mesh_axed/
144. Microsoft retires Mesh app, launches immersive spaces for Teams — Computerworld, 2025-12. https://www.computerworld.com/article/4100319/microsoft-retires-mesh-app-launches-immersive-spaces-for-teams.html
145. Retirement of Azure Percept DK and Azure Percept Audio — Microsoft Learn, accessed 2026-12-05. https://learn.microsoft.com/en-us/azure/azure-percept/retirement-of-azure-percept-dk-updates
146. Microsoft Ignite 2026: Building Windows for the next era of work — Windows Experience Blog, 2026-11-17. https://blogs.windows.com/windowsexperience/2026/11/17/microsoft-ignite-2026-building-windows-for-the-next-era-of-work/
147. Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot (editor's note 2026-04-03) — Microsoft 365 Blog, 2025-11-04. https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
148. Microsoft 365 outage: company exec lifts lid on the cascading failure — ITPro, 2026-11-16. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption
149. Microsoft declares 'Code Red' after historic outage, internal memos show — Reuters via BNN Bloomberg, 2026-11-24. https://www.bnnbloomberg.ca/business/company-news/2026/11/24/microsoft-declares-code-red-after-historic-outage-internal-memos-show-reuters-exclusive/
150. Microsoft Ignite 2026: What's new in Azure, the platform purpose-built for AI — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/
151. GitHub Copilot SDK is becoming Microsoft Copilot SDK — GitHub changelog, 2026-10-28 (search snippet). https://github.blog/changelog/2026-10-28-github-copilot-sdk-is-becoming-microsoft-copilot-sdk
152. Ignite 2026: Microsoft Copilot SDK 2.0 is Now Available — Thurrott.com, 2026-11-17 (search snippet). https://www.thurrott.com/dev/344006/ignite-2026-microsoft-copilot-sdk-2-0-is-now-available
153. The Microsoft 365 app transition to the Microsoft Copilot app — Microsoft Support, accessed 2026-12-05 (search snippet). https://support.microsoft.com/office/22eac811-08d6-4df3-92dd-77f193e354a5
154. Microsoft AI announces humanist superintelligence team — The Verge, 2025-11-06. https://www.theverge.com/news/815619/microsoft-ai-humanist-superintelligence
155. Copilot Credits guidance — Microsoft Licensing, accessed 2026-12-05 (search snippet). https://www.microsoft.com/licensing/guidance/Copilot-Credits
156. Microsoft plans multi-gigawatt rollout of next-gen Azure Maia AI accelerator racks — The Register, 2026-10-13. https://www.theregister.com/a/5302802
157. Microsoft Maia 200 mass production at Ignite 2026 (French) — Ayi NEDJIMI Consultants, 2026-11 (low confidence). https://ayinedjimi-consultants.fr/news/microsoft-maia-200-mass-production-ignite-2026
158. Evolution of the Copilot pricing model — Microsoft Tech Community, 2026-09-25. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416
159. Microsoft Ignite 2026: What Copilot Credits, Autopilot and Agent 365 Mean for Licensing Costs — 2-data, 2026-11 (partner commentary). https://2-data.com/knowledge-hub/microsoft-ignite-2026-what-copilot-credits-autopilot-and-agent-365-mean-for-licensing-costs/
160. Ignite 2026: Agents Are Still Coming to Windows 11 — Thurrott.com, 2026-11-17. https://www.thurrott.com/?p=343991
161. gpt-6.2-sol — Microsoft Foundry model catalog, accessed 2026-12-05 (search snippet). https://ai.azure.com/catalog/models/gpt-6.2-sol
162. RM571886 – Microsoft Copilot (Microsoft 365): Local inferencing (Microsoft 365 Roadmap mirror) — mc.merill.net, 2026-09-23. https://mc.merill.net/message/RM571886
163. Gemini Enterprise locations — Google Cloud documentation, accessed 2026-12-05. https://docs.cloud.google.com/gemini/enterprise/docs/locations
164. Advancing digital sovereignty with greater control and choice — Official Microsoft Blog, 2026-10-20. https://blogs.microsoft.com/blog/2026/10/20/advancing-digital-sovereignty-with-greater-control-and-choice/
165. Microsoft brings GitHub Copilot, Foundry and databases into Sovereign Private Cloud — Visual Studio Magazine, 2026-10-28. https://visualstudiomagazine.com/articles/2026/10/28/microsoft-brings-github-copilot-foundry-and-databases-into-sovereign-private-cloud.aspx
166. Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, accessed 2026-12-05. https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx
167. Duet AI for Google Workspace now generally available — Google Workspace blog, 2023-08-29. https://workspace.google.com/blog/product-announcements/duet-ai-in-workspace-now-available
168. Google's Duet AI becomes a meeting assistant, doc summarizer and chat companion — TechCrunch, 2023-08-29. https://techcrunch.com/2023/08/29/googles-duet-ai-becomes-a-meeting-assistant-doc-summarizer-and-chat-companion
169. 'Take notes for me' in Google Meet is now available — Google Workspace Updates, 2024-08-27. https://workspaceupdates.googleblog.com/2024/08/take-notes-for-me-google-meet-gemini.html
170. Take notes for me in Google Meet — Google Meet Help, accessed 2026-12-05. https://support.google.com/meet/answer/14754931?hl=en
171. Google Workspace's generative AI overhaul: Is 'Attend for me' the killer app? — Constellation Research, 2023-08 (search snippet). https://www.constellationr.com/insights/news/google-workspaces-generative-ai-overhaul-attend-me-killer-app
172. Google Workspace enables the future of AI-powered work for every business — Google Workspace blog, 2025-01-15. https://workspace.google.com/blog/product-announcements/empowering-businesses-with-AI
173. Google AI Ultra for Business — Google Workspace Updates, 2025-06-26. https://workspaceupdates.googleblog.com/2025/06/google-ai-ultra-for-business.html
174. Google AI Ultra for Business — 9to5Google, 2025-06-26. https://9to5google.com/2025/06/26/google-ai-ultra-business/
175. AI Ultra Access — Google Workspace Admin Help, accessed 2026-12-05. https://knowledge.workspace.google.com/admin/gemini/ai-ultra-access
176. Google launches Gemini Enterprise — 9to5Google, 2025-10-09. https://9to5google.com/2025/10/09/google-gemini-enterprise/
177. Google Workspace price increase 2025 — 9to5Google, 2025-01-15. https://9to5google.com/2025/01/15/google-workspace-price-increase-2025/
178. Google Workspace Studio — 9to5Google, 2025-12-03. https://9to5google.com/2025/12/03/google-workspace-studio/
179. Introducing Google Workspace Studio: agents for everyday work — Google Workspace blog, 2025-12-03. https://workspace.google.com/blog/product-announcements/introducing-google-workspace-studio-agents-for-everyday-work
180. Workspace Studio (updated 2026-03-19) — Google Workspace Updates, 2025-12-03. https://workspaceupdates.googleblog.com/2025/12/workspace-studio.html
181. The Assistant experience on mobile is upgrading to Gemini — Google, 2025-03-14. https://blog.google/products/gemini/google-assistant-gemini-mobile/
182. Google Assistant going away in 2026 — 9to5Google, 2025-12-19. https://9to5google.com/2025/12/19/google-assistant-gemini-2026/
183. Here's an update on our work to upgrade mobile Assistant devices to Gemini — Google Gemini Help community, 2025-12. https://support.google.com/gemini/thread/396052272/here%E2%80%99s-an-update-on-our-work-to-upgrade-mobile-assistant-devices-to-gemini
184. Google Assistant going away on mobile September 4, 2026 — 9to5Google, 2026-08-04. https://9to5google.com/2026-08-04/google-assistant-september-2026-shutdown/
185. Gemini fully replaces Google Assistant on Android — 9to5Google, 2026-09-28. https://9to5google.com/2026/09/28/google-assistant-gemini-android/
186. Gemini for Home voice assistant preview — 9to5Google, 2025-10-28. https://9to5google.com/2025/10/28/gemini-for-home-voice-assistant-preview/
187. Google Home expands Gemini access globally — 9to5Google, 2026-04-08. https://9to5google.com/2026/04/08/google-home-expands-gemini-access-globally-as-the-assistant-replacement-improves
188. Learn about Gemini for Home voice assistant — Google Home Help, accessed 2026-12-05. https://support.google.com/googlehome/answer/16618650?hl=en
189. Introducing Google Agentspace — Google Cloud blog, 2024-12-13. https://cloud.google.com/blog/products/ai-machine-learning/bringing-ai-agents-to-enterprises-with-google-agentspace
190. Gemini Enterprise release notes — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
191. What is NotebookLM Enterprise? — Google Cloud, accessed 2026-12-05. https://cloud.google.com/agentspace/notebooklm-enterprise/docs/overview
192. Google rolls out Project Mariner, its web-browsing AI agent — TechCrunch, 2025-05-20. https://techcrunch.com/2025/05/20/google-rolls-out-project-mariner-its-web-browsing-ai-agent/
193. Introducing the Gemini 2.5 Computer Use model — Google, 2025-10 (not re-fetched; rate-limited). https://blog.google/technology/google-deepmind/gemini-computer-use-model/
194. gemini-2.5-computer-use-preview-10-2025 — Google AI for Developers, accessed 2026-12-05. https://ai.google.dev/gemini-api/docs/models/gemini-2.5-computer-use-preview-10-2025
195. Introducing computer use in Gemini 3.5 Flash — Google, 2026-06 (search result). https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-computer-use-gemini-3.5-flash/
196. Compare Gemini Enterprise editions — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/gemini/enterprise/docs/editions?hl=en
197. Gemini Code Assist sunset — Google Cloud, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
198. Get coding help from Gemini Code Assist — now for free — Google, 2025-02-25. https://blog.google/technology/developers/gemini-code-assist-free/
199. An important update: Transitioning Gemini CLI to Antigravity CLI — Google Developers Blog, 2026-05-19. https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
200. Gemini Code Assist consumer accounts (deprecation) — Google for Developers, accessed 2026-12-05. https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals?hl=en
201. Gemini CLI and Code Assist shutting down (consumer) — 9to5Google, 2026-06-17. https://9to5google.com/2026/06/17/gemini-cli-code-assist-shutting-down/
202. Gemini CLI: your open-source AI agent — Google, 2025-06-25. https://blog.google/technology/developers/introducing-gemini-cli-open-source-ai-agent/
203. Bye-bye Gemini CLI: Google nudges devs toward Antigravity — The Register, 2026-05-20. https://www.theregister.com/ai-ml/2026/05/20/bye-bye-gemini-cli-google-nudges-devs-toward-antigravity/5243605
204. Introducing Gemini Code Assist Enterprise — Google Cloud blog, 2024-10 (search snippet). https://cloud.google.com/blog/products/application-development/introducing-gemini-code-assist-enterprise
205. Gemini Code Assist release notes — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/gemini/docs/codeassist/release-notes
206. Code customization overview — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/gemini/docs/codeassist/code-customization-overview
207. Q2 2026 earnings call: Remarks from our CEO — Google, 2026-07-22. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
208. Supercharging Employee Productivity with AI, Securely, with Gemini in Chrome Enterprise — Google Cloud blog, 2025-09-19. https://cloud.google.com/blog/products/chrome-enterprise/supercharging-employee-productivity-with-ai-securely-with-gemini-in-chrome-enterprise
209. Gemini in Google Chrome admin settings available — Google Workspace Updates, 2025-09. https://workspaceupdates.googleblog.com/2025/09/gemini-in-google-chrome-admin-settings-available.html
210. Use Gemini in Chrome, an AI browsing assistant — Google Workspace Updates, 2025-10-03. https://workspaceupdates.googleblog.com/2025/10/use-gemini-in-chrome-ai-browsing-assistant.html
211. Expanded availability: Gemini in Chrome — Google Workspace Updates, 2026-06-16. https://workspaceupdates.googleblog.com/2026/06/expanded-availability-gemini-in-chrome.html
212. Gemini in Chrome — Chrome Enterprise and Education Help, accessed 2026-12-05. https://support.google.com/chrome/a/answer/16291696
213. Android head says 'we're going to be combining ChromeOS and Android into a single platform' — Tom's Guide, 2025-07. https://www.tomsguide.com/computing/chromebooks/googles-combining-chrome-os-and-android-and-its-the-smartest-move-its-made-in-years
214. Introducing Googlebook, designed for Gemini Intelligence — Google, 2026-05-12 (search result). https://blog.google/products-and-platforms/platforms/android/meet-googlebook/
215. Google Googlebook laptops: launch, features, models, price, availability — Android Authority, 2026. https://www.androidauthority.com/google-googlebook-laptops-launch-features-models-price-availability-3713215/
216. Google killed the Chromebook; its replacement turns your cursor into an AI agent — TheNextWeb, 2026-05. https://thenextweb.com/news/google-killed-the-chromebook-its-replacement-turns-your-cursor-into-an-ai-agent
217. Announcing Sovereign Controls for Google Workspace — Google Workspace blog, 2022-05-04. https://workspace.google.com/blog/product-announcements/announcing-sovereign-controls-for-google-workspace
218. Client-side encryption for Gmail available in beta — Google Workspace Updates, 2022-12. https://workspaceupdates.googleblog.com/2022/12/client-side-encryption-for-gmail-beta.html
219. Client-side encryption for Google Calendar is now generally available — Google Workspace Updates, 2023-02-14. https://workspaceupdates.googleblog.com/2023/02/client-side-encryption-google-calendar.html
220. Set client-side encryption as the default mode… — Google Workspace Updates, 2023-12. https://workspaceupdates.googleblog.com/2023/12/turn-client-side-encryption-on-by-default.html
221. Announcing the general availability of Google Workspace's Assured Controls — Google Workspace blog, 2024-07-08. https://workspace.google.com/blog/identity-and-security/general-availability-google-workspace-assured-controls-future-digital-sovereignty
222. Digital data sovereignty and how it works — Google Workspace, accessed 2026-12-05. https://workspace.google.com/security/digital-sovereignty/
223. Generative AI security, compliance and privacy — Google Workspace, accessed 2026-12-05 (via search). https://workspace.google.com/security/ai-privacy/
224. S3NS : dernière ligne droite avant la qualification SecNumCloud — Le Monde Informatique, 2025-04-30. https://www.lemondeinformatique.fr/actualites/lire-s3ns-derniere-ligne-droite-avant-la-qualification-secnumcloud-96744.html
225. S3NS Announces SecNumCloud Qualification for PREMI3NS its Trusted Cloud Offering — Business Wire (S3NS), 2025-12-18. https://www.businesswire.com/news/home/20251218817208/en/S3NS-Announces-SecNumCloud-Qualification-for-PREMI3NS-its-Trusted-Cloud-Offering
226. S3NS announces SecNumCloud qualification for PREMI3NS — Thales, 2025-12-18. https://www.thalesgroup.com/en/news-centre/press-releases/s3ns-announces-secnumcloud-qualification-premi3ns-its-trusted-cloud
227. S3NS & Sovereignty: Can Thales-Google Venture Make AI Sovereignty Work at Scale? — Futurum Group, 2025-12 (search snippet). https://futurumgroup.com/?p=87308
228. GSA, Google announce Gemini OneGov agreement — U.S. GSA, 2025-08-21. https://www.gsa.gov/about-us/newsroom/news-releases/gsa-google-announce-gemini-onegov-agreement-08212025
229. Introducing Gemini for Government — Google Cloud blog, 2025-08-21. https://cloud.google.com/blog/topics/public-sector/introducing-gemini-for-government-supporting-the-us-governments-transformation-with-ai/
230. GSA, Google reach agreement on Gemini availability and pricing — Nextgov, 2025-08. https://www.nextgov.com/acquisition/2025/08/gsa-google-reach-agreement-gemini-availability-and-pricing/407586/
231. Gemini for Government through GSA OneGov — Carahsoft, accessed 2026-12-05. https://www.carahsoft.com/google/gemini-gsa-onegov
232. Google Cloud files complaint with European Commission regarding Microsoft's anti-competitive licensing practices (editor's note 2025-11-28) — Google Cloud blog, 2024-09-25. https://cloud.google.com/blog/topics/inside-google-cloud/filing-eu-complaint-against-microsoft-licensing
233. Google Withdraws EU Antitrust Complaint Targeting Microsoft's Cloud Business — PYMNTS (citing WSJ), 2025-11-28. https://www.pymnts.com/antitrust/2025/google-withdraws-european-union-antitrust-complaint-targeting-microsoft-cloud-business/
234. Google ditches EU antitrust complaint about Microsoft cloud amid EU probe — The Star (Reuters), 2025-11-28. https://www.thestar.com.my/tech/tech-news/2025/11/28/google-ditches-eu-antitrust-complaint-about-microsoft-cloud-amid-eu-probe
235. Commission launches market investigations on cloud computing services under the Digital Markets Act — European Commission, 2025-11-18. https://digital-markets-act.ec.europa.eu/commission-launches-market-investigations-cloud-computing-services-under-digital-markets-act-2025-11-18_en
236. press release IP/26/1444 (preliminary view on AWS and Azure) — European Commission, 2026-06-25. https://europa.eu/newsroom/ecpc-failover/pdf/ip-26-1444_en.pdf
237. Cloud switching just got easier: Removing data transfer fees when moving off Google Cloud — Google Cloud blog, 2024-01-11. https://cloud.google.com/blog/products/networking/eliminating-data-transfer-fees-when-migrating-off-google-cloud
238. New for the UK and EU: No-cost, multicloud Data Transfer Essentials — Google Cloud blog, 2025-09-10. https://cloud.google.com/blog/products/networking/new-for-the-uk-and-eu-no-cost-multicloud-data-transfer-essentials
239. Big clouds scramble as EU Data Act brings new data transfer rules — The Register, 2025-09-10. https://www.theregister.com/2025/09/10/big_clouds_scramble_over_eu/
240. Google Cloud Launches Free Multicloud Transfers Amid EU Data Act — TechRepublic, 2025-09. https://www.techrepublic.com/article/news-google-cloud-free-multicloud-transfers-eu-data-act/
241. Google slams Microsoft cybersecurity, offers Workspace deal — CIO Dive, 2024-05-20. https://www.ciodive.com/news/google-slams-microsoft-cybersecurity-enterprise-software-cloud/716649/
242. Google Pitches Workspace as Microsoft Email Alternative, Citing CSRB Report — Dark Reading, 2024-05. https://darkreading.com/application-security/google-pitches-workspace-as-more-secure-option-to-microsoft-email-citing-csrb-report
243. Break free from Microsoft 365's lock-in, vulnerabilities, and outages with Google Workspace and partners — Google Workspace blog, 2025-10-16. https://workspace.google.com/blog/product-announcements/m365-alternative-business-continuity?hl=en
244. Gemini for business — Google Cloud, accessed 2026-12-05. https://cloud.google.com/gemini
245. Google quietly shuts down its browser AI agent, Project Mariner — Gigazine, 2026-05-07. https://gigazine.net/gsc_news/en/20260507-google-shuts-down-project-mariner
246. Jules is now available — Google, 2025-08-06. https://blog.google/technology/google-labs/jules-now-available/
247. Google kills off Jules, its AI coding agent… — TechRadar, 2026-11-02. https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to
248. Firebase Studio sunset and project migration — Firebase docs, accessed 2026-12-05 (search excerpt). https://firebase.google.com/docs/studio/migrating-project
249. Google launches Antigravity 2.0 with an updated desktop app and CLI tool — TechCrunch, 2026-05-19 (search result). https://techcrunch.com/2026/05/19/google-launches-antigravity-2-0-with-an-updated-desktop-app-and-cli-tool/
250. Google's best Gemini demo was faked — TechCrunch, 2023-12-07. https://techcrunch.com/2023/12/07/googles-best-gemini-demo-was-faked/
251. Gemini benchmark analysis — IEEE Spectrum, 2023-12. https://spectrum.ieee.org/amp/google-gemini-2666582939
252. Model versions and lifecycle (Gemini on Vertex AI) — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
253. Models (Gemini API) — Google, accessed 2026-12-05. https://aistudio.google.com/docs/models
254. Gemini 3.1 Pro (Vertex AI model page) — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/3-1-pro
255. Gemini 4 Neon — Google Cloud documentation, 2026-12-04 (last updated). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
256. Cloud TPU release notes — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/tpu/docs/release-notes
257. Announcing Ironwood TPUs General Availability and new Axion VMs — Google Cloud blog, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
258. Introducing Trillium, sixth-generation TPUs — Google Cloud blog, 2024-05-15. https://cloud.google.com/blog/products/compute/introducing-trillium-6th-gen-tpus
259. Ironwood: The first Google TPU for the age of inference — Google, 2025-04-09. https://blog.google/products/google-cloud/ironwood-tpu-age-of-inference/
260. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
261. 2026 Q1 Earnings Call transcript — Alphabet, 2026-04-29. https://s206.q4cdn.com/479360582/files/doc_events/2026/Apr/29/2026_Q1_Earnings_Transcript.pdf
262. Standard PayGo / dynamic shared quota — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota
263. Agent Platform Pricing (Google models) — Google Cloud, accessed 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/pricing
264. Gemini Developer API pricing — Google, accessed 2026-12-05. https://aistudio.google.com/docs/pricing
265. Cloud TPU pricing — Google Cloud, accessed 2026-12-05. https://cloud.google.com/tpu/pricing
266. TPU regions and zones — Google Cloud documentation, 2026-12-02 (last updated). https://docs.cloud.google.com/tpu/docs/regions-zones
267. Microsoft announces that Saudi Arabia East datacenter region will be available in November 2026 — Microsoft Source EMEA, 2026-08-31. https://news.microsoft.com/source/emea/2026/08/microsoft-announces-saudi-arabia-east-datacenter-region-will-be-available-in-november-2026/
