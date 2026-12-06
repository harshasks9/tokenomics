# Promise-to-delivery ledger: AWS 2020–2026, with a symmetric Google audit

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

This document tests what AWS said it would deliver between re:Invent 2020 and re:Invent 2025 against what customers can use on 2026-12-05. It then applies the same test to a smaller set of Google promises. The purpose is calibration: which kinds of AWS promise deserve belief, which deserve a discount, and which of the re:Invent 2026 announcements (2026-11-30 to 2026-12-04) need checking before Google responds to them. It is a synthesis of the `ledger-aws`, `ledger-google`, inventory, silicon, pricing, JAPAC and independent research briefs. No new web research was done; three primary pages were fetched to settle disputed facts, and they are cited.

## Bottom line

- AWS rarely misses a dated commitment outright. Of 50 AWS entries, none is MISSED-EXPLICIT. Of 9 dated AWS commitments, 4 landed on time, 3 were late (by 1.0, 5.1 and 9.3 months), 1 shipped only as a preview and 1 cannot be verified (ESTIMATE, method in section 4) [1][2][3][4][5][6][7].
- AWS's record is strongest where it builds platforms and silicon. AWS-built AI and data services reached GA a median 4.5 months after preview (n=10). Trainium2 and Trainium3 met their dates. Graviton's performance claims are independently confirmed [8][9][10][11].
- AWS's narrative runs ahead of delivery in five places: its own models (four strategies in 44 months), branded assistants and agent frameworks (repositioned 17–32 months after GA), Trainium as a general-market alternative to GPUs, undefined adoption metrics, and APAC availability of models.
- Google's record is similar in shape, not better. On the same rules, 41.2% of Google entries are DELIVERED against 38.0% for AWS, and none is MISSED-EXPLICIT. Google's distinctive weak spots are frontier models kept in preview, 12–16-month model retirements, TPU timing ("coming weeks"), frequent renames and recent price increases.
- Of the re:Invent 2026 announcements, the record argues for most scrutiny of Ergo's benchmarks and throughput, Ergo Turbo and Trainium access, the Bedrock Gateway "next year" cross-cloud promise, AI Factories, OpenAI's agent runtime, A2A and the ">300,000 Bedrock customers" claim. It argues for less scrutiny of silicon dates and of preview-to-GA timing for AWS-built services.
- Google can hold AWS to a proof standard (GA date, regions, price, quotas, lifecycle, independent benchmarks) only if it meets the same standard itself. On renames, capacity, gated frontier models, retirement cadence and price direction, Google's own record is not better than AWS's.
- Six research verdicts are re-rated here, three on each side. They are listed in section 2.

## 1. Method and limits

### Selection method

- **Sample.** The AWS ledger holds 50 entries (PD-AWS-001 to -050) covering commitments made at or around re:Invent 2020–2025, with status checked through re:Invent 2026. The Google ledger holds 34 entries (PD-G-001 to -034), mostly 2022–2026.
- **How entries were chosen.** The research agents picked keynote headlines, named product promises with dates, and widely reported controversies. They then added implicit promises that run through vendor messaging, such as on-demand capacity or global availability.
- **Bias toward memorable promises.** This selection over-represents big bets and visible failures, and under-represents the thousands of routine features that ship quietly. The verdict shares describe these samples, not the vendors' whole output. The bias runs the same way for both companies, but the samples differ in mix. The AWS ledger carries more data and developer-tool entries; the Google ledger carries more consumer, DeepMind and Labs entries. Treat cross-company differences of a few points as noise. One Google entry is 2.9 points of share.
- **Themes.** The mandate's 15 themes are used as section headings for AWS. The research ledger merged the two agent themes and added a group of cross-cutting deprecations; here the agent entries are split back into "agent interoperability" and "agent deployment at enterprise scale", and the deprecations stay as a sixteenth, cross-cutting group. Google entries keep the research ledger's seven groups (A to G).

### Verdict definitions

| Verdict | Definition used here |
|---|---|
| DELIVERED | What was promised is generally available, within 2 weeks of any stated window. A rename with no forced migration still counts. |
| DELAYED | Delivered, but more than 2 weeks after a stated window. |
| PARTIAL | Some promised elements shipped; others did not, or shipped in materially reduced form. |
| LIMITED-AVAILABILITY | Shipped, but most customers cannot get it: gated preview, one region, reservations only, or sold out. |
| DELIVERED-LIMITED-ADOPTION | Shipped and available; public evidence shows narrow uptake or customer reports that the promised advantage did not hold. |
| DEPRECATED-REPOSITIONED | Closed to new customers, in maintenance, shut down, or replaced in a way that forces migration. This records what happened; it does not say the launch failed. |
| MISSED-EXPLICIT | A dated, explicit commitment that was never delivered in any form. |
| ASPIRATIONAL-NOT-COMMITMENT | The vendor itself framed the statement as a vision or direction, with no date or scope. |
| UNVERIFIABLE | Public evidence cannot settle delivery, either way. |

Rules applied the same way to both companies:

- A slip of 2 weeks or less past a stated window counts as on time.
- "Early" in a year means by the end of Q1. "Mid-year" means by about June 30. "Later this year" means by December 31.
- Preview prices are not commitments. A price change between preview and GA is recorded as a customer consequence, not as a shortfall in delivery.
- Entries that test an implicit expectation rather than a dated promise are scored on today's state and marked "scored on current state". They are PD-AWS-009, -045, -046 and PD-G-029, -030, -032.
- Month figures are days divided by 30.44, to one decimal. Where a source gives only a month, the figure carries a tilde (~). Preview-to-GA figures of this kind keep the research ledger's estimates; notice periods use the first dated press report where one exists, otherwise the 15th of the month.
- Status words follow the study's convention: technical availability (an API exists), commercial availability (published price, regions and quotas) and production readiness (SLA, attestations, production customers) are kept apart.

### Why missing adoption metrics are not treated as failure

Most products on both sides publish no usage numbers. That is normal for cloud services and says nothing about whether the promise was kept. An entry is scored DELIVERED-LIMITED-ADOPTION only when there is positive evidence of narrow uptake or of customers finding the promised advantage absent, as with Inferentia2 and Trainium (PD-AWS-002, -009) or A2A (PD-G-010). Vendor adoption claims that are undefined, such as Bedrock's customer count, are scored UNVERIFIABLE, not as failures (PD-AWS-021, -022; PD-G-007).

### How labels work inside the tables

- The "Original promise" column quotes the vendor. It is AWS-CLAIM or GOOGLE-CLAIM by definition.
- Dates, shipped items and status are FACT from the cited vendor notice or documentation unless a cell says otherwise.
- Adoption cells carry their own labels.
- Verdicts, month counts and arithmetic are this document's ESTIMATE, using the rules above.

### Source limits

- **Search quota.** The shared web-search budget ran out during research. Late checks used direct fetches of known primary URLs only. Some items stay unverified and are scored UNVERIFIABLE or listed in section 8.
- **Paywalls and blocks.** Bloomberg (Trainium3 "rushed") and GeekWire (Ergo) were read as headlines or snippets only; GeekWire returned HTTP 403. The English original of the Business Insider report on Trainium customer feedback was not fetched; a Japanese translation was used. Several AWS News Blog pages could not be read by the fetch tool. No paywall or bot protection was bypassed [12][13][14].
- **Secondary sources for 2026.** Many re:Invent 2026 details come from keynote recaps (Logicata, tbreak, ITPro, iTWire) and an unofficial keynote transcript, not from AWS primary pages. The AI Factories What's New page linked from AWS's own briefing returned HTTP 404 [15][16][17][18][19].
- **Fetched to resolve conflicts.** Three primary pages were fetched on 2026-12-05: the AWS What's New post for Claude Managed Agents on Bedrock, Anthropic's pricing page, and Google's Cloud TPU release notes [20][21][22]. They settle two of the study's known conflicts:
  - **Claude Managed Agents pricing.** On Bedrock there is "no additional charge for Claude Managed Agents: you pay only for the Claude models and AWS resources your agents use" (FACT, H). Anthropic's $0.08 per session-hour rate applies on Anthropic's own platform; its page says "On Amazon Bedrock, AWS bills Claude Managed Agents usage, and the rates in this section don't apply" (FACT, H). The pricing brief's "$0.08 per session-hour, billed by AWS" was a misreading.
  - **Ironwood GA date.** Google's own Cloud TPU release notes record TPU7x in preview on 2025-11-24 and GA on 2026-03-31 (FACT, H). Google's 2025-11-06 blog post was headlined as a GA announcement but said "generally available in the coming weeks". This document uses 2026-03-31 as the GA date [23].
- **Other conflicts.** OpenAI model status on Bedrock is resolved per model in section 5. AWS disclosed no AI revenue figure at re:Invent 2026; the last figure was an AI run-rate above $25B at Q2 2026 earnings (AWS-CLAIM). That figure is not used in the ledger.

## 2. Verdict summary

### AWS and Google side by side

| Verdict | AWS, research ledger | AWS, this document | AWS share | Google, research ledger | Google, this document | Google share |
|---|---|---|---|---|---|---|
| DELIVERED | 19 | 19 | 38.0% | 13 | 14 | 41.2% |
| DELIVERED-LIMITED-ADOPTION | 2 | 2 | 4.0% | 1 | 1 | 2.9% |
| DELAYED | 4 | 4 | 8.0% | 2 | 2 | 5.9% |
| PARTIAL | 5 | 4 | 8.0% | 5 | 4 | 11.8% |
| LIMITED-AVAILABILITY | 5 | 6 | 12.0% | 3 | 3 | 8.8% |
| DEPRECATED-REPOSITIONED | 12 | 11 | 22.0% | 6 | 6 | 17.6% |
| UNVERIFIABLE | 3 | 3 | 6.0% | 4 | 4 | 11.8% |
| ASPIRATIONAL-NOT-COMMITMENT | 0 | 1 | 2.0% | 0 | 0 | 0.0% |
| MISSED-EXPLICIT | 0 | 0 | 0.0% | 0 | 0 | 0.0% |
| Total | 50 | 50 | 100% | 34 | 34 | 100% |

Reading the table (ESTIMATE):

- Delivered in some form (DELIVERED plus DELIVERED-LIMITED-ADOPTION): AWS 21 of 50 = 42.0%; Google 15 of 34 = 44.1%.
- Shortfalls short of failure (DELAYED plus PARTIAL plus LIMITED-AVAILABILITY): AWS 14 of 50 = 28.0%; Google 9 of 34 = 26.5%.
- Repositioned or retired: AWS 11 of 50 = 22.0%; Google 6 of 34 = 17.6%. The gap is under 2 Google entries.
- The two distributions are close. The differences are smaller than the sampling bias described in section 1.

### Re-ratings

| ID | Research verdict | This document | Reason |
|---|---|---|---|
| PD-AWS-004 Trainium2 | DELIVERED | LIMITED-AVAILABILITY | The date was met, but GA was one region (Ohio) through Capacity Blocks only, and AWS called Trn2 "largely sold out" in April 2026 (AWS-CLAIM). Trn2 is now listed in eight regions, four of them in APAC. PD-AWS-005 (Trainium3) is scored LIMITED-AVAILABILITY on the same facts. |
| PD-AWS-020 Q in QuickSight | DEPRECATED-REPOSITIONED | DELIVERED | The capability is live under the Quick brand with no forced migration. Google renames with the same facts (PD-G-008, -009, -024) are scored DELIVERED. |
| PD-AWS-034 zero-ETL vision | PARTIAL | ASPIRATIONAL-NOT-COMMITMENT | AWS framed "a zero-ETL future" as an undated vision. The concrete commitment is scored separately (PD-AWS-035, DELIVERED). The remaining ETL work stays in the gap column. |
| PD-G-003 Gemini 2.0 Flash | DELAYED | DELIVERED | GA came 5 days after the January window, inside the 2-week tolerance that the AWS ledger applied to Nova Sonic (8 days late, PD-AWS-012). |
| PD-G-014 Jules | DELIVERED | DELAYED | "Early 2025" was met by a public beta around 2025-05-20, 50 days after Q1. The AWS ledger scores Nova Premier, 30 days late, as DELAYED (PD-AWS-011). |
| PD-G-031 Gemini 2.5 Flash | PARTIAL | DELIVERED | The model shipped GA. Preview prices are not commitments, the standard the AWS ledger applied to Kiro's preview pricing change (PD-AWS-019). The 2x input and about 4x non-thinking output price rise is recorded as the customer consequence. |

Considered and not changed:

- **PD-AWS-031 (Aurora Serverless v2) and PD-AWS-032 (Redshift Serverless) stay DELIVERED, while PD-AWS-033 (OpenSearch Serverless) stays DELAYED.** The evidence shows OpenSearch Serverless billing its floor while idle (about $700 a month at launch) for three and a half years; it does not show the same for the other two. This is borderline. Scoring all three alike would move one entry.
- **PD-AWS-014 (Nova context over 2M tokens) stays UNVERIFIABLE.** It becomes MISSED-EXPLICIT if the model cards show no Nova model above 1M tokens.
- **PD-AWS-001 (Inferentia) stays DELIVERED (M).** AWS itself later restated the throughput claim from 3x to 30%; the cost claim has never been independently tested.
- **PD-AWS-011 and -013 (Nova Premier, Nova any-to-any) keep their verdicts.** Their status cells now note a July 2026 report that Amazon was winding down several Nova models (INDEPENDENT, M) [24].
- **PD-G-029 (preview IDs swapped) stays PARTIAL.** It tests a developer expectation, not a written term. A stricter reading would drop it from the ledger.
- **PD-G-010 (A2A) stays DELIVERED-LIMITED-ADOPTION (M).** The standard exists and is governed by a foundation; independent commentary says MCP won adoption faster.

### AWS verdicts by theme

| # | Theme (mandate §5) | Entries | n | DELIVERED | DELIVERED-LIMITED-ADOPTION | DELAYED | PARTIAL | LIMITED-AVAILABILITY | DEPRECATED-REPOSITIONED | UNVERIFIABLE | ASPIRATIONAL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Custom silicon performance and cost | 001–007 | 7 | 2 | 1 | 1 | 1 | 2 | 0 | 0 | 0 |
| 2 | Trainium and Inferentia adoption | 008–009 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | Foundation model competitiveness | 010–016 | 7 | 1 | 0 | 2 | 0 | 1 | 2 | 1 | 0 |
| 4 | Amazon Q and its evolution | 017–020 | 4 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| 5 | Enterprise generative-AI adoption | 021 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 6 | Model choice and portability | 023–026 | 4 | 3 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 7 | Agent interoperability | 029 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 8 | Agent deployment at enterprise scale | 022, 027, 028, 030 | 4 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 9 | Serverless AI and data | 031–033 | 3 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 10 | Zero-ETL and data integration | 034–036 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 11 | Unified developer experience | 037–039 | 3 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| 12 | Infrastructure price-performance | 040 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | Reduction in operational complexity | 041–042 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | Partner ecosystem openness | 043–044 | 2 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 15 | Regional availability and capacity | 045–046 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| X | Cross-cutting deprecations | 047–050 | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| | Total | | 50 | 19 | 2 | 4 | 4 | 6 | 11 | 3 | 1 |

What the theme table shows (ESTIMATE):

- Themes where every entry is DELIVERED: operational complexity (2 of 2) and infrastructure price-performance (1 of 1, plus Graviton, PD-AWS-006, scored under theme 1).
- Themes with no DELIVERED entry: enterprise adoption claims, agent interoperability, regions and capacity, and the cross-cutting deprecations.
- Foundation models are the weakest large theme: 1 of 7 DELIVERED (14%).
- Silicon splits by question. Dates and generational gains are delivered; access and market adoption are not (5 of 9 entries in themes 1 and 2 are DELIVERED-LIMITED-ADOPTION, LIMITED-AVAILABILITY or PARTIAL).

## 3. AWS ledger

Fifty entries, grouped by the mandate's 15 themes plus one cross-cutting group. Promises are quoted as AWS made them (AWS-CLAIM). "Status not re-checked since mid-2025" means the current-status cell rests only on sources older than 2025-06-05.

### Theme 1. Custom silicon performance and cost advantages

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-001 | Inf1: "up to 3x higher inference throughput and up to 40% lower cost per inference" than G4; "lowest cost ML inference in the cloud" | 2019-12-03 · Inf1 launch notice (2018 announcement not re-verified) | Lowest-cost cloud inference; available at launch | Inf1 GA 2019-12-03 in two US regions; AWS later restated the gain as "up to 30% higher throughput and up to 45% lower cost" | Available; superseded by Inf2 for generative AI (status not re-checked since mid-2025) | AWS-CLAIM: most Alexa inference moved to Inf1 (2020). No independent data | AWS itself moderated the throughput claim (3x to 30%); no independent benchmark | Neuron compilation required; savings depend on model fit | **DELIVERED** | M | [25][26][27] |
| PD-AWS-002 | Inf2: "up to 4x higher throughput and up to 10x lower latency" than Inf1, built for large generative models | 2022-11-29 · re:Invent preview notice | Cost-effective large-model inference against GPUs; no GA date | GA 2023-04-13, 4.4 months after preview | Available on EC2 and SageMaker; used inside Bedrock | INDEPENDENT (leaked internal Amazon document, via BI): Typhoon found A100 about 3x better on cost-performance for some workloads; AI Singapore found G6 GPUs better in several cases. AWS-CLAIM: Ricoh, Datadog | Generational gain delivered; cost leadership over GPUs not borne out for several named customers | Customers must benchmark before committing | **DELIVERED-LIMITED-ADOPTION** | M | [14][28][29] |
| PD-AWS-003 | Trainium available "in the second half of 2021"; "even more cost effective" than Habana Gaudi | 2020-12-01 · re:Invent keynote | Lowest-cost training chip; H2 2021 | Trn1 preview 2021-11-30; GA 2022-10-10 in two US regions; Trn1n GA 2023-04-13 | Available; superseded by Trn2 and Trn3 | INDEPENDENT (via BI): Cohere said Trn1 and Trn2 underperformed H100, a later-generation part | GA 9.3 months past the H2 2021 window, 22.3 months after announcement | Teams planning 2021 training on Trainium waited until late 2022 | **DELAYED** | H | [6][14][30][31] |
| PD-AWS-004 | Trainium2: "up to 4x faster training" than Trn1; UltraClusters of up to 100,000 chips; available "sometime next year" | 2023-11-28 · re:Invent keynote and press release | Frontier-scale training cheaper than GPUs; 2024 | GA 2024-12-03: trn2.48xlarge, US East (Ohio) only, through Capacity Blocks; UltraServers in preview | AWS-CLAIM (Apr 2026): about 30% better price-performance than GPUs, "largely sold out". Still Ohio-only for Capacity Blocks in Feb 2025. Now listed in eight regions, four in APAC (Tokyo, Mumbai, Hyderabad, Melbourne), with Hyderabad Capacity Blocks; capacity still sold out | Anthropic's Project Rainier (PD-AWS-008). INDEPENDENT (via BI): Cohere and Stability AI reported "extremely limited" access | Date met; access narrow; no independent price-performance data | Most customers reach Trn2 only through reservations or indirectly through Bedrock | **LIMITED-AVAILABILITY** (re-rated from DELIVERED: one region and reservations only at GA, still sold out; same standard as PD-AWS-005) | H | [1][14][32][33][34][245][246] |
| PD-AWS-005 | Trainium3 (3nm): "first Trainium3-based instances are expected to be available in late 2025"; about 4x Trn2 UltraServer performance | 2024-12-03 · re:Invent keynote and press release | Next-generation chip on schedule; late 2025 | GA label 2025-12-02 for UltraServers of up to 144 chips (AWS-CLAIM: 4.4x Trn2 performance); notice lists no regions or purchase model | AWS-CLAIM (Apr 2026): "just started shipping in 2026", "nearly fully subscribed". Serves Ergo on Bedrock (Dec 2026) | AWS-CLAIM: Anthropic, Karakuri, Ricoh, Splash Music and others. OTHER-CLAIM: OpenAI's ~2 GW commitment covers Trn3 and Trn4 | Volume came in 2026; priced only in us-east-2 and a South Bend Local Zone; no APAC listing found | Customers without large commitments may not get Trn3 capacity in 2026 | **LIMITED-AVAILABILITY** | M | [2][12][34][35][36][245][246] |
| PD-AWS-006 | Graviton4 "30% faster than Graviton3", GA "in the coming months"; Graviton5 "35% faster" for apps and ML inference than Graviton4 | 2023-11-28 and 2025-12-04 · re:Invent | Generational CPU price-performance gains; Graviton5 C9g and R9g "in 2026" | Graviton4 R8g GA mid-2024 (date not re-verified); Graviton5 M9g GA 2026-06-10, 6.2 months after preview; C9gn gated preview and I9g GA at re:Invent 2026 | GA across several instance families | INDEPENDENT: Phoronix measured a 30% geomean gain for Graviton5 over Graviton4; 2024 tests found Graviton4 more cost-effective than x86. AWS-CLAIM: Graviton commitments up more than 20x y/y (Q3 2026) | Arm porting still needed for some software | Repeatable gains for recompiled and managed-service workloads | **DELIVERED** | H | [8][32][37][38][39][40] |
| PD-AWS-007 | TorchNeuron, an "open source native PyTorch backend for Trainium" with minimal code changes; vLLM plugin; NKI compiler | 2025-12-02 · re:Invent | CUDA-like developer experience; no date | vLLM plugin and NKI compiler shipped as open source; TorchNeuron private beta Dec 2025, public beta in 2026 | TorchNeuron still public beta in Neuron 2.33 docs, 12.1 months on; PyTorch 2.9 is the last XLA-based torch-neuronx | No public evidence of production TorchNeuron use | Native path in beta while the XLA path is retired | Porting teams choose between a beta toolchain and a retiring one | **PARTIAL** | M | [41][42] |

### Theme 2. Trainium and Inferentia adoption

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-008 | Project Rainier: an UltraCluster with "hundreds of thousands" of Trainium2 chips for Anthropic | 2024-12-03 · re:Invent | Frontier-model training on Trainium; undated | "Fully operational" 2025-10-29 with about 500,000 Trn2 chips. AWS-CLAIM: more than 1M Trn2 for Claude by end-2025 | Operational. Anthropic calls Amazon its "primary training partner" and also contracts up to 1M Google TPUs | OTHER-CLAIM: Anthropic confirms use. AWS-CLAIM: "multi-gigawatt training commitments" (Apr 2026) | The 1M-chip figure is unverified; the anchor customer uses several suppliers | Shows Trainium works at frontier scale for one co-engineered customer, not general-market fit | **DELIVERED** | M | [34][43][44][45] |
| PD-AWS-009 | Trainium and Inferentia as a lower-cost GPU alternative for customers generally; "30-40% better price performance" | 2020-12-01 onward · keynotes and product pages | Broad external adoption; implicit, undated | Chips and SDK available (PD-AWS-001 to -007) | INDEPENDENT (via BI): a 2024 internal document put Trainium use among large customers at about 0.5% of Nvidia GPU use. AWS-CLAIM (Apr 2026): more than $225B of Trainium revenue commitments; most Bedrock inference runs on Trainium | Concentrated in Anthropic, OpenAI (about 2 GW from Feb 2026) and Bedrock; a long tail of named smaller customers (AWS-CLAIM) | Little evidence of broad self-serve use; tooling (PD-AWS-007) and capacity (PD-AWS-045) constrain it | Most enterprises buy Trainium economics indirectly through Bedrock prices | **DELIVERED-LIMITED-ADOPTION** (scored on current state) | M | [7][14][30][34][46] |

### Theme 3. Foundation model competitiveness

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-010 | Amazon Titan models in Bedrock alongside third-party models | 2023-04 preview; 2023-09-28 Bedrock GA | Competitive first-party models; staggered 2023–24 | Titan Text, Embeddings, Image Generator and Multimodal Embeddings, 2023–24 | Superseded by Nova (Dec 2024). An earlier lifecycle snapshot listed Titan Image Generator v2 end of life 2026-06-30 | No public evidence found | Titan text was never positioned as frontier; replaced 19.7 months after Bedrock's preview | Customers tuned on Titan had to re-validate on Nova | **DEPRECATED-REPOSITIONED** | M | [47][48][49] |
| PD-AWS-011 | "Amazon Nova Premier will be available in the Q1 2025 timeframe" | 2024-12-03 · re:Invent keynote and press release | Most capable Nova model; Q1 2025 | GA 2025-04-30 in three US regions through cross-region inference; 1M-token context | Available in US regions. INDEPENDENT (M): a July 2026 report says Premier is among Nova models being wound down; not confirmed on AWS's lifecycle page | No public evidence found | 30 days late; no APAC region found after 19.2 months | Non-US residency customers could not use it | **DELAYED** | H | [3][24][48] |
| PD-AWS-012 | "Amazon will introduce an Amazon Nova speech-to-speech model in the first quarter of 2025" | 2024-12-03 · re:Invent press release | Native speech-to-speech model; Q1 2025 | Nova Sonic 2025-04-08, us-east-1 only, English | v1 Legacy 2026-03-13, end of life 2026-09-14. Succeeded by Nova 2 Sonic (Dec 2025) and Nova 2.5 Sonic (2026-10-05) | No public evidence found | 8 days late, inside the 2-week tolerance; v1 lasted 17.2 months to end of life | Voice-agent builders migrated within 18 months | **DELIVERED** | H | [4][48][49][50] |
| PD-AWS-013 | An any-to-any Nova model "will be introduced mid-year 2025" | 2024-12-03 · re:Invent press release | Multimodal input and output; mid-2025 | Nova 2 Omni preview 2025-12-02, early access for Nova Forge customers only | No GA found (secondary sources). INDEPENDENT (M): the July 2026 report lists Omni among models being retired | No public evidence found | Preview 5.1 months late and gated; no GA 17.2 months after the promised date | Not usable self-serve by most customers | **DELAYED** | M | [5][24][48][51] |
| PD-AWS-014 | "In early 2025, Amazon will support context length of over 2M input tokens" | 2024-12-03 · re:Invent press release | More than 2M-token context; early 2025 | Nova Premier launched with 1M tokens; no announcement of more than 2M found | Unknown (status not re-checked since mid-2025) | No public evidence found | Delivery not confirmed; becomes MISSED-EXPLICIT if model cards show 1M or less | Long-context buyers should check model cards | **UNVERIFIABLE** | L | [3][48] |
| PD-AWS-015 | Nova: "industry-leading price performance"; "at least 75 percent less expensive" than the best models in class; Nova Pro "equal or better on 17 of 20 benchmarks" against GPT-4o | 2024-12-03 · re:Invent press release | Competitive first-party family; GA at launch | Micro, Lite, Pro, Canvas and Reel GA Dec 2024; Premier and Sonic Apr 2025; Nova 2 Dec 2025 | Canvas and Reel end of life 2026-09-30, 21.9 months after GA. Ergo launched Dec 2026 as the new "frontier" model; Nova got no re:Invent 2026 announcement | No public adoption data for Nova | Benchmarks self-reported; frontier position not sustained; strategy reset three times in 43.6 months | Image and video users migrated by Sep 2026; repeated re-evaluation of first-party models | **DEPRECATED-REPOSITIONED** | M | [13][16][48][49][52] |
| PD-AWS-016 | Nova 2 Pro (preview): "our most intelligent model for highly complex, multistep tasks" | 2025-12-02 · re:Invent | Frontier-class first-party model; no date | Preview with early access for Nova Forge customers; others through account teams | No GA found; a third-party catalog (checked 2026-11-29) shows it preview-only | No public evidence found | Still gated 12.1 months after announcement | Not available for general production use | **LIMITED-AVAILABILITY** | M | [51][53] |

### Theme 4. Amazon Q and its evolution

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-017 | Amazon Q, "a new type of generative AI-powered assistant that is specifically for work", with 40+ connectors | 2023-11-28 · re:Invent preview | Enterprise assistant across company data; GA undated | Q Business GA 2024-04-30, 5.1 months after preview. Preview drew reports of "severe hallucinations" (Platformer); Amazon denied data leaks | Maintenance: closed to new customers 2026-07-30; AWS points to Amazon Quick. Q Apps, Actions and guardrails do not transfer | No public customer count | GA to maintenance in 27.0 months | Access controls remodeled, Q Apps rebuilt as Quick Flows, guardrails recreated | **DEPRECATED-REPOSITIONED** | H | [54][55][56][57][58] |
| PD-AWS-018 | Amazon Q Developer GA as AWS's coding assistant, absorbing CodeWhisperer | 2024-04-30 · GA notice | Durable AWS coding assistant | IDE plugins, CLI, console and chat experiences; Kiro preview Jul 2025 | IDE plugins and paid subscriptions closed to new buyers 2026-05-15; end of support 2027-04-30; console and chat unaffected | No public seat counts | Third brand in about 3 years (CodeWhisperer, Q Developer, Kiro) | Re-tooling and a procurement change inside 12 months | **DEPRECATED-REPOSITIONED** | H | [59][60][61][62] |
| PD-AWS-019 | Kiro, a spec-driven agentic IDE | 2025-07 · preview | Structured AI coding; no date | GA 2025-11-17, about 4 months after preview, with CLI and team plans. Preview pricing changed in Aug 2025 (The Register: "a wallet-wrecking tragedy") | GA; successor for Q Developer IDE users; Ergo available in Kiro as an experimental preview | AWS-CLAIM (Apr 2026, transcript renders the name "Quro"): developers "more than doubled" quarter on quarter | No absolute user numbers | Usable; pricing has changed several times | **DELIVERED** | M | [34][63][64][65] |
| PD-AWS-020 | Amazon Q in QuickSight: generative BI so analysts "build dashboards in hours when it used to take days" (customer quote) | 2023-11-28 · re:Invent preview | Generative BI inside QuickSight | Shipped. QuickSight became Quick Suite (Oct 2025), then Amazon Quick; docs, sheets and slides previews announced at re:Invent 2026 | Capability live under the Quick brand | AWS-CLAIM: Quick is "growing very rapidly"; no metrics | Two brand changes in about 30 months | Capabilities persist; licensing, names and admin surfaces changed | **DELIVERED** (re-rated from DEPRECATED-REPOSITIONED: capability continues under a new brand without forced migration; the rule applied to Google renames PD-G-008, -009, -024) | M | [15][40][54][58][66] |

### Theme 5. Enterprise generative-AI adoption

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-021 | Bedrock adoption: "tens of thousands" of customers (Dec 2024); "over 125,000" and "almost 80% of the Fortune 100" (Apr 2026); "more than 300,000 active customers" (Oct 2026 figure, given at re:Invent 2026) | 2024-12-03 onward · keynotes, earnings call, About Amazon | Evidence of mainstream enterprise adoption | Bedrock GA since 2023-09-28. AWS-CLAIM (Q3 2026): Fortune 500 Bedrock spend about 7x y/y, tokens about 17x | Claims rise every quarter | No independent count; "customer" undefined; the stated floors imply an odd growth path (section 4) | Unaudited and undefined; no split between production and experiments | Treat as directional; not comparable with Google's counts | **UNVERIFIABLE** | M | [34][40][67][68] |

### Theme 6. Model choice and model portability

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-023 | Bedrock offers the broadest choice of leading foundation models from multiple providers through one API | 2023-09-28 · Bedrock GA | Choice without lock-in to one lab; ongoing | Six providers at GA in two US regions. By Dec 2026 also Mistral, DeepSeek, Gemma, Kimi, Qwen, NVIDIA, Writer, Z.AI and OpenAI: GPT-5.6 GA 2026-07-09, GPT-6 Astra GA 2026-09-08, GPT-6.2 Astra and Sol GA 2026-11-17 | Broadest third-party catalog among the hyperscalers on this evidence | AWS-CLAIM only (PD-AWS-021) | OpenAI frontier models arrived 31 months after Bedrock GA; no Gemini (only Gemma); some OpenAI models for eligible customers only | Most leading model families are reachable under one AWS contract | **DELIVERED** | H | [47][49][69][70][71][72] |
| PD-AWS-024 | Custom Model Import: bring customized open-weight models into Bedrock's serverless API | 2024-04 · preview | Portability of customer-tuned models | GA 2024-10-21 in us-east-1 and us-west-2, about 6 months after preview; Frankfurt added later | GA in three regions; supported architectures only | No public evidence found | No APAC region 25.5 months after GA | APAC and many EU customers cannot host imported models in-region | **LIMITED-AVAILABILITY** | M | [73][74][75] |
| PD-AWS-025 | Model Distillation: smaller models that approach teacher accuracy at lower cost | 2024-12-03 · re:Invent preview | Automated teacher-student distillation | GA 2025-05-01, 4.9 months after preview | GA; teacher and student must come from the same provider family (status not re-checked since mid-2025) | No public evidence found | Same-family rule limits portability | A cost lever that deepens dependence on one provider family | **DELIVERED** | H | [76][77] |
| PD-AWS-026 | Model lifecycle: a model stays on Bedrock at least 12 months before end of life, with at least 6 months in Legacy | 2023-09-28 · Bedrock lifecycle policy | Predictable model retirement | End-of-life dates consistent with policy (Nova Canvas 21.9 months; Claude 3 Haiku over 2 years). Paid "extended access" from Feb 2026. Models launched from 2026-09-07 get per-card end-of-life floors with 6-month or 45-day Legacy periods | Policy applied; Legacy models closed to new customers. Ergo's card promises at least 45 days' notice | n/a | The 45-day option and extended-access premiums shorten effective notice | Re-tuning every 12–24 months; customizations do not carry over | **DELIVERED** | M | [49][78][79] |

### Theme 7. Agent interoperability

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-029 | MCP and A2A support across AgentCore; GA notice: A2A in Runtime, "broader A2A support coming soon" | 2025-10-13 · AgentCore GA notice and FAQ | Standards-based agent and tool interoperability; "coming soon", undated | MCP through Gateway (GA) and Quick MCP actions; A2A in AgentCore Runtime only. AWS WAF can discover and protect A2A endpoints (GA 2026-11-23) | FAQ still says "coming soon" in Dec 2026, 13.7 months on. Quick MCP has a 60-second timeout and static tool lists | No public evidence found | A2A beyond Runtime not delivered; MCP limits documented | Cross-vendor agent meshes need custom glue | **PARTIAL** | M | [9][58][80][81] |

### Theme 8. Agent deployment at enterprise scale

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-022 | AgentCore at scale: an agent deployed "as frequently as every 10 seconds"; "tens of thousands of customers"; twice as many agents deployed in Q3 2026 as in the prior three quarters combined | 2026-04-29 onward · earnings calls | Enterprise agents in production at scale | AgentCore GA since 2025-10-13 (PD-AWS-028) | Claims only | No independent evidence beyond AWS case studies | Deployments are not split into test and production | Ask for production references, not deployment counts | **UNVERIFIABLE** | M | [34][40] |
| PD-AWS-027 | Agents for Amazon Bedrock (preview Jul 2023); multi-agent collaboration (preview Dec 2024) | 2023-07 and 2024-12-03 · AWS Summit and re:Invent | Managed agent orchestration | GA 2023-11-28 in two US regions, about 4 months after preview; multi-agent GA 2025-03-10, 3.2 months after preview | Renamed "Bedrock Agents Classic" and closed to new customers 2026-07-30; migration to the AgentCore harness | No public customer count | GA to maintenance in 32.0 months; multi-agent in 16.7 months | Agent orchestration re-platformed onto AgentCore | **DEPRECATED-REPOSITIONED** | H | [57][82][83][84][85][86] |
| PD-AWS-028 | AgentCore: deploy and operate agents securely at scale with any framework and any model | 2025-07-16 · AWS Summit New York preview | Framework-agnostic runtime, memory, identity, gateway and observability | GA 2025-10-13, 2.9 months after preview, in 9 regions including Mumbai, Singapore, Sydney and Tokyo; 15+ regions by mid-2026 | GA; successor to Bedrock Agents Classic | AWS-CLAIM only (PD-AWS-022) | A2A partial (PD-AWS-029); components uneven across APAC regions | Usable, with APAC regions from day one | **DELIVERED** | H | [9][87][88][89] |
| PD-AWS-030 | Frontier agents: Kiro autonomous agent, AWS Security Agent and AWS DevOps Agent that "work for hours or days" | 2025-12-02 · re:Invent preview | Autonomous agents that extend engineering teams; no date | Security Agent penetration testing and DevOps Agent GA per AWS's page (dates not retrieved). In 2026 DevOps Agent became Ops Agent and Security Agent capabilities moved into AWS Continuum | Two of three GA under new names; Kiro autonomous agent GA not confirmed | AWS-CLAIM: preview customers cut penetration testing from weeks to hours | Kiro autonomous agent status unknown | Ops and security agents usable after renames; autonomous coding agent unclear | **PARTIAL** | L | [90][91][92][93] |

### Theme 9. Serverless AI and data

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-031 | Aurora Serverless v2: scale "to hundreds of thousands of transactions in a fraction of a second" | 2020-12-01 · re:Invent preview | Serverless relational database for demanding workloads; preview only | GA 2022-04-21, 16.6 months after preview; scale to zero added 2024-11-20 | GA with scale to zero on supported versions (status not re-checked since mid-2025) | No public evidence found | Zero idle cost came 47.6 months after preview; about 15-second resume | Idle clusters paid minimum capacity until Nov 2024 | **DELIVERED** | H | [94][95][96] |
| PD-AWS-032 | Redshift Serverless: run analytics without managing clusters; pay for use | 2021-11 · re:Invent preview | Low-entry-cost serverless warehouse | 32-RPU minimum at launch; 8 RPU (Mar 2023); 4 RPU (2025-06-30, four US regions); seven more regions May 2026 | GA; 4-RPU floor broadly available | No public evidence found | The lower floor took about 3.5 years, then about 11 months to reach other regions | Small workloads were over-provisioned for years | **DELIVERED** | M | [15][97][98][99] |
| PD-AWS-033 | OpenSearch Serverless: search and analytics without managing capacity | 2022-11 · re:Invent | Serverless economics for search and vector workloads | 4-OCU minimum at launch (about $700 a month; criticized as "fake serverless"); entry cost halved Jun 2024; scale to zero on "NextGen" collections GA 2026-05-28 | Scale to zero on NextGen only; Classic collections keep floors | No public evidence found | True pay-per-use about 3.5 years after launch | Bedrock Knowledge Bases users paid idle vector-store minimums from 2023 to 2026 | **DELAYED** | H | [100][101][102] |

### Theme 10. Zero-ETL and data integration

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-034 | A "zero-ETL future": remove the need to build ETL pipelines between AWS data stores | 2022-11-29 · re:Invent keynote | Vision; undated | Point integrations into Redshift from Aurora MySQL (GA Nov 2023), RDS MySQL, Aurora PostgreSQL, DynamoDB and others; Glue zero-ETL from Salesforce, SAP, ServiceNow and others | Broad catalog with documented limits (DynamoDB 15-minute minimum latency, name limits, VARCHAR overflow failures) | No public evidence found | Transformation, schema evolution and latency work remains | Simplifies ingestion for supported pairs; does not replace pipelines | **ASPIRATIONAL-NOT-COMMITMENT** (re-rated from PARTIAL: AWS framed it as an undated vision; the concrete commitment is PD-AWS-035) | M | [103][104][105][106][107] |
| PD-AWS-035 | Aurora zero-ETL integration with Redshift: near-real-time analytics on transactional data | 2022-11-29 · re:Invent limited preview | Replication with seconds of latency | Public preview Jun 2023; GA 2023-11-07, 11.3 months after first preview. AWS-CLAIM: under 15 seconds median lag | GA; PostgreSQL and other sources followed (status not re-checked since mid-2025) | No public evidence found | Performance figures vendor-reported | Usable for supported engine versions | **DELIVERED** | H | [103][104] |
| PD-AWS-036 | Next-generation SageMaker: Unified Studio, Lakehouse and Catalog as "the center for all your data, analytics and AI" | 2024-12-03 · re:Invent | One studio for data, analytics and ML | Unified Studio GA 2025-03-13, 3.3 months after preview | GA. In June 2026 many classic SageMaker features (Clarify, Debugger, Ground Truth, Model Monitor and others) moved to maintenance | No public evidence found | Consolidation moves users off older features | New platform usable; existing ML-ops estates face migrations | **DELIVERED** | H | [10][57][108] |

### Theme 11. Unified developer experience

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-037 | CodeCatalyst: a unified software development service to plan, code, build, test and deploy | 2022-12 · re:Invent preview | Integrated DevOps platform | Shipped (GA in 2023, date not re-verified) | Closed to new customers 2025-11-07; no new features | No public evidence found | Preview to closure in about 35 months | Teams move to GitHub, GitLab or CodePipeline | **DEPRECATED-REPOSITIONED** | H | [109][110][111] |
| PD-AWS-038 | AWS Cloud9 as AWS's browser-based IDE (acquired 2016) | 2024-07-25 · closure | Continued cloud IDE | Closed to new customers 2024-07-25 without a public notice; AWS confirmed it on 2024-07-30 | "No longer available to new customers"; no end-of-support date | n/a | No replacement cloud IDE | Workshops and onboarding flows had to be rebuilt | **DEPRECATED-REPOSITIONED** | H | [112][113][114][115] |
| PD-AWS-039 | CodeCommit "de-emphasised based on adoption patterns" and closed to new customers | 2024-07-25 · AWS statement | Wind-down of AWS-hosted Git; no end date | Reversed 2025-11-24: "returning to full General Availability"; onboarding resumed | GA in 29 regions | No public evidence found | A 16.0-month freeze; roadmap items (Git LFS, new regions) unverified | Customers who migrated away bore costs that proved unnecessary; "maintenance" notices became a weaker signal | **DELIVERED** (scored on the reversal) | H | [112][114][116][117] |

### Theme 12. Infrastructure price-performance

Graviton (PD-AWS-006) is scored under theme 1.

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-040 | Lower-cost, more available NVIDIA GPU capacity: up to 45% off P5, effective 2025-06-01 | 2025-06-05 · What's New | Cheaper GPU instances | Up to 45% off P5 and 33% off P4d and P4de; at-scale On-Demand P5 in Mumbai, Tokyo, Jakarta and São Paulo. P7 available at re:Invent 2026 | Delivered as announced | n/a | At-scale On-Demand P5 reached APAC about 23 months after P5 launched | Material cost relief for H100-class work | **DELIVERED** | H | [15][118] |

### Theme 13. Reduction in operational complexity

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-041 | EKS Auto Mode: AWS operates cluster infrastructure (instance choice, scaling, patching, upgrades) | 2024-12-01 · launch notice | Less Kubernetes operations work; available at launch | Available in all commercial regions for Kubernetes 1.29+; management fee plus EC2 | Available (status not re-checked since mid-2025) | No public evidence found | Savings not independently measured | Usable; adds a management charge | **DELIVERED** | H | [119] |
| PD-AWS-042 | Aurora DSQL: serverless distributed SQL with multi-region strong consistency and no infrastructure to manage | 2024-12-03 · re:Invent preview | Active-active SQL without operations burden | GA 2025-05-27, 5.7 months after preview, in 8 regions including Tokyo and Osaka | GA (status not re-checked since mid-2025) | No public evidence found | "Fastest distributed SQL" claim not quantified | Usable, including APAC | **DELIVERED** | H | [11] |

### Theme 14. Partner ecosystem openness

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-043 | AI Agents and Tools in AWS Marketplace, deployable to AgentCore | 2025-07-16 · AWS Summit | Open agent marketplace; available at launch | Launched with 800 to 900+ listings (press counts differ) | Available | No transaction data published | No disclosed sales or usage | Procurement through existing AWS commitments | **DELIVERED** | M | [120][121] |
| PD-AWS-044 | AWS–OpenAI: AWS the "exclusive third-party cloud distribution provider for OpenAI Frontier"; a Stateful Runtime Environment on Bedrock "expected to launch in the next few months"; about 2 GW of Trainium | 2026-02-27 · joint announcement | Frontier OpenAI capabilities on AWS; runtime within "the next few months" | Limited preview 2026-04-28, including "Bedrock Managed Agents, powered by OpenAI". GPT-5.6 GA 2026-07-09; GPT-6.2 Astra and Sol GA 2026-11-17; three GPT-6 models for eligible customers 2026-12-01 | Models GA or gated by model. Managed agents for OpenAI still in public preview at re:Invent, 9.2 months after the promise | OTHER-CLAIM: OpenAI says its models "have grown faster on Bedrock than any other provider's in under six months" | Runtime GA and Trainium milestones unverified | OpenAI models usable under AWS contracts; agent runtime preview-grade | **PARTIAL** | M | [7][69][71][122][123][124] |

### Theme 15. Regional availability and capacity

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-045 | Elastic, on-demand capacity for AI training and inference (implicit core cloud promise) | 2025-02-06 onward · earnings calls | Accelerators when customers need them | Feb 2025: "we could be growing faster were it not for some of the constraints on capacity". Feb 2026: 3.9 GW added in 12 months, to double by end-2027 | Apr 2026: Trn2 "largely sold out", Trn3 "nearly fully subscribed", "much of" Trn4 reserved | n/a | Demand exceeds supply through at least 2026 | Smaller customers face reservations, waitlists or Bedrock-only access to new silicon | **LIMITED-AVAILABILITY** (scored on current state) | H | [34][125][126] |
| PD-AWS-046 | Global availability of new AI services (implicit) | 2023-09-28 onward · launch notices | New services reachable in-region worldwide | US-first launches: Bedrock, Bedrock Agents, Trn2, Nova Sonic, Nova Premier, Custom Model Import, AWS Context (US and EU only). AgentCore and Aurora DSQL had APAC regions at GA | Improving for platform services. In-country newest Claude in APAC only in Australia (Sonnet 5.5) and Australia and Japan (Opus 5.5); Seoul and Singapore have "limited model selection"; Ergo has no APAC geo route | n/a | Months to more than 19 months before APAC for models; Trn2 reached APAC listings at an undated lag and is sold out | APAC and regulated customers wait or accept cross-region processing | **LIMITED-AVAILABILITY** (scored on current state) | M | [1][9][11][16][33][47][74][79][127][128][129] |

### Cross-cutting: deprecations

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-AWS-047 | Amazon QLDB, a ledger database with cryptographically verifiable history (GA 2019) | 2024-07 · docs and customer emails | Durable ledger service | End of support announced Jul 2024 without a press release; service ended 2025-07-31 | Retired | n/a | The recommended target, Aurora PostgreSQL, lacks cryptographic verification | Audit features rebuilt or sourced elsewhere | **DEPRECATED-REPOSITIONED** | H | [130] |
| PD-AWS-048 | AWS App Mesh service mesh (2019) | 2024 · documentation notice | Managed service mesh | End of support 2026-09-30; migrate to ECS Service Connect | Ended | n/a | Successor parity not assessed | Service-mesh re-platforming | **DEPRECATED-REPOSITIONED** | H | [131] |
| PD-AWS-049 | Amazon Pinpoint customer engagement | 2025-05-20 · What's New | Campaigns, journeys and messaging | Closed 2025-05-20; end of support 2026-10-30; functions split across Connect, End User Messaging and SES | Ended | n/a | In-app messaging and imported journeys missing in Connect | Journeys re-implemented | **DEPRECATED-REPOSITIONED** | H | [132][133] |
| PD-AWS-050 | Amazon Kendra enterprise search (2019) and classic SageMaker AI features | 2026-06-30 · What's New batch | Durable enterprise search and ML tooling | June 2026 batch: Kendra, Q Business, Agents Classic, SageMaker A2I, Clarify, Debugger and others to maintenance (closed 2026-07-30); several services to sunset | Maintenance | n/a | Generative-AI-era products entered maintenance within about 3 years | Retrieval and agent stacks built 2023–25 need re-platforming | **DEPRECATED-REPOSITIONED** | H | [57][134] |

## 4. Patterns in AWS execution

All figures in this section are ESTIMATES computed from the dated entries above (days divided by 30.44). Samples are small, so medians matter more than means.

### Where AWS consistently delivers

The 19 DELIVERED entries cluster in four areas: silicon and infrastructure (6: PD-AWS-001, -006, -008, -040, -041, -042), platform and data services (7: -028, -031, -032, -035, -036, -039, -043), Bedrock's model catalog and policies (4: -012, -023, -025, -026) and developer and business apps (2: -019, -020).

1. **Silicon dates since Trainium2.** Of three dated Trainium commitments, two hit their windows: Trn2 GA 12.2 months after announcement and Trn3 12.0 months, both inside the year AWS named. Only the first generation slipped, by 9.3 months (PD-AWS-003, -004, -005). Graviton5 went from preview to GA in 6.2 months, and Phoronix measured a 30% gain over Graviton4, the clearest case of an AWS performance claim confirmed independently (PD-AWS-006) [1][2][8][39].
2. **Preview to GA for AWS-built platform software.** Ten AWS-built AI and data services previewed in 2023–25 reached GA in a median 4.5 months; none took longer than about 6 (table below). Recent ones launched with APAC regions on day one (AgentCore, Aurora DSQL; PD-AWS-028, -042) [9][11].
3. **Model breadth on Bedrock.** Bedrock carries the widest third-party catalog found in this study, now including OpenAI's frontier models under dated GA notices (PD-AWS-023) [70][71].
4. **Price relief, slowly.** Serverless floors fell year by year (Aurora Serverless v2 scale to zero; Redshift Serverless 32 to 8 to 4 RPU; OpenSearch Serverless 4 to 2 OCU, then scale to zero) and GPU prices fell up to 45% (PD-AWS-031, -032, -033, -040). The Sonnet 5.5 cache-read price on Bedrock was cut 50% on 2026-10-07 [96][98][102][118][135].

### Where AWS's narrative runs ahead of delivery

1. **First-party models.** Theme 3 has 1 DELIVERED entry out of 7 (PD-AWS-012). Of the four dated Nova commitments made on 2024-12-03, one shipped on time, one was 1.0 month late, one reached only a gated preview 5.1 months late, and one cannot be verified (PD-AWS-011 to -014). Launch benchmarks were AWS's own (PD-AWS-015). The strategy has been reset three times (see "Own-model reset cadence").
2. **Branded assistants and agent frameworks.** Four generative-AI products moved to maintenance or stopped selling 16.7 to 32.0 months after GA: Q Business, Bedrock Agents, multi-agent collaboration and Q Developer's IDE plugins (PD-AWS-017, -018, -027). Each move was announced as an upgrade and each required migration work. In 2026 alone, DevOps Agent became Ops Agent and Security Agent capabilities moved into Continuum (PD-AWS-030) [57][60][92][93].
3. **Trainium as a general-market alternative to GPUs.** Five of nine silicon and adoption entries fall short of DELIVERED on access or uptake (PD-AWS-002, -004, -005, -007, -009). Leaked customer feedback from 2024–25 was mixed to negative, the native PyTorch path is still in beta, and capacity is "sold out" or "nearly fully subscribed" (AWS-CLAIM) [14][34][42].
4. **Adoption metrics.** Bedrock and AgentCore counts are undefined and unaudited (PD-AWS-021, -022). The arithmetic below shows why the Bedrock count needs a definition.
5. **Interoperability.** A2A beyond the AgentCore Runtime has been "coming soon" for 13.7 months (PD-AWS-029) [80].
6. **Regions and capacity.** Both implicit promises are LIMITED-AVAILABILITY (PD-AWS-045, -046), as is Custom Model Import (PD-AWS-024).
7. **Developer-platform resets.** CodeCatalyst and Cloud9 were closed; CodeCommit was frozen for 16.0 months and then revived (PD-AWS-037, -038, -039).

### Slip and preview-to-GA statistics

**AWS-built AI and data software, preview to GA (n=10, previews 2023–2025)**

| Service | Preview | GA | Months | Ledger ID |
|---|---|---|---|---|
| Bedrock AgentCore | 2025-07-16 | 2025-10-13 | 2.9 | PD-AWS-028 |
| Bedrock multi-agent collaboration | 2024-12-03 | 2025-03-10 | 3.2 | PD-AWS-027 |
| SageMaker Unified Studio | 2024-12-03 | 2025-03-13 | 3.3 | PD-AWS-036 |
| Agents for Amazon Bedrock | 2023-07 | 2023-11-28 | ~4 | PD-AWS-027 |
| Kiro | 2025-07 | 2025-11-17 | ~4 | PD-AWS-019 |
| Bedrock Model Distillation | 2024-12-03 | 2025-05-01 | 4.9 | PD-AWS-025 |
| Amazon Q (Business, Developer) | 2023-11-28 | 2024-04-30 | 5.1 | PD-AWS-017 |
| Amazon Bedrock | 2023-04-13 | 2023-09-28 | 5.5 | PD-AWS-010, -023 |
| Aurora DSQL | 2024-12-03 | 2025-05-27 | 5.7 | PD-AWS-042 |
| Bedrock Custom Model Import | 2024-04 | 2024-10-21 | ~6 | PD-AWS-024 |

Median (4.0 + 4.9) ÷ 2 = 4.45, about 4.5 months. Mean 44.6 ÷ 10 = 4.5 months. Range 2.9 to about 6.0. Sensitivity: putting the three month-only previews on the 15th of their month gives 4.5, 4.1 and 6.2 months and a median of 4.7; no conclusion changes. Earlier database launches were slower: Aurora Serverless v2 took 16.6 months and Aurora zero-ETL 11.3 months (PD-AWS-031, -035) [95][104].

**AWS dated commitments (n=9)**

| Commitment | Stated window | Delivered | Lateness | Ledger ID |
|---|---|---|---|---|
| Trainium (Trn1) | H2 2021 | GA 2022-10-10 | 9.3 months | PD-AWS-003 |
| Trainium2 | 2024 | GA 2024-12-03 | on time | PD-AWS-004 |
| Trainium3 | late 2025 | GA label 2025-12-02 | on time | PD-AWS-005 |
| Nova Premier | Q1 2025 | GA 2025-04-30 | 1.0 month | PD-AWS-011 |
| Nova speech-to-speech | Q1 2025 | 2025-04-08 | on time (8 days, inside tolerance) | PD-AWS-012 |
| Nova any-to-any | mid-2025 | gated preview 2025-12-02; no GA | 5.1 months to preview; GA open 17.2 months past window | PD-AWS-013 |
| Nova over 2M-token context | early 2025 | not found | unverifiable | PD-AWS-014 |
| GPU price cut | effective 2025-06-01 | as announced | on time | PD-AWS-040 |
| OpenAI stateful runtime | "next few months" from 2026-02-27 | preview 2026-04-28; no GA | preview in 2.0 months; GA open 9.2 months on | PD-AWS-044 |

On time: 4 of 9 (44%). Late: 3 of 9 (33%), by 1.0, 5.1 and 9.3 months; median 5.1. Preview only: 1. Unverifiable: 1. Missed outright: 0. Graviton4's "coming months" is excluded because its GA date was not re-verified.

**Silicon, announcement to GA**

| Chip | Announcement | GA | Months | Against stated window |
|---|---|---|---|---|
| Trn1 | 2020-12-01 | 2022-10-10 | 22.3 | 9.3 months late |
| Inf2 | 2022-11-29 (preview) | 2023-04-13 | 4.4 | no window stated |
| Trn2 | 2023-11-28 | 2024-12-03 | 12.2 | on time |
| Trn3 | 2024-12-03 | 2025-12-02 (label; volume in 2026) | 12.0 | on time |
| Graviton5 M9g | 2025-12-04 (preview) | 2026-06-10 | 6.2 | inside "2026" |

**Open items with no GA, months since announcement (as of 2026-12-05)**

| Item | Announced | Months open | Ledger ID |
|---|---|---|---|
| Nova any-to-any (Nova 2 Omni) | promised for mid-2025 | 17.2 past the window | PD-AWS-013 |
| A2A beyond AgentCore Runtime | 2025-10-13 | 13.7 | PD-AWS-029 |
| Nova 2 Pro | 2025-12-02 | 12.1 | PD-AWS-016 |
| TorchNeuron (native PyTorch) | 2025-12-02 | 12.1 | PD-AWS-007 |
| OpenAI stateful runtime | 2026-02-27 | 9.2 (7.3 in preview) | PD-AWS-044 |

### APAC lag by category

| Category | Examples (ledger ID) | Lag from GA to in-country APAC availability | Source note |
|---|---|---|---|
| Platform services | AgentCore (028), Aurora DSQL (042) | 0 months: APAC regions at GA. AgentCore components still differ by APAC region | [9][11][89] |
| Accelerators | Trn2 (004), Trn3 (005), P5 (040) | Trn2: now listed in Tokyo, Mumbai, Hyderabad and Melbourne, with Hyderabad Capacity Blocks, but sold out; listing dates not captured, so the lag is undated. Trn3: no APAC listing found. P5 at-scale On-Demand: about 23 months | [1][33][118][245][246] |
| Models | Nova Premier (011), newest Claude, Ergo | Nova Premier: none found after 19.2 months. Sonnet 5.5 in-country only in Australia; Opus 5.5 in Australia and Japan; other APAC markets use Global routing. Seoul and Singapore in-Region inference is "limited model selection". Ergo: Global routing only (it can route to APAC regions, with no residency guarantee) | [3][79][127][128][129][136] |
| Model customization | Custom Model Import (024) | None after 25.5 months | [75] |
| New data services | AWS Context (2026) | US and EU only at GA | [137] |
| 2026 previews | Greenlight, Quick Docs | Sydney included at preview, a positive counter-example | [138][139] |

The pattern: platform services now launch globally; models, accelerators and customization features launch in the US first and reach APAC late or not at all, with cross-region inference as the stop-gap (INDEPENDENT reading of FACT, H). For accelerators, an APAC listing is not obtainable capacity: Trn2 is listed in four APAC regions and sold out.

### Deprecation record

**Generative-AI products: GA to maintenance or stop-sell**

| Product | GA | Maintenance or stop-sell | Months | Ledger ID |
|---|---|---|---|---|
| Bedrock multi-agent collaboration | 2025-03-10 | 2026-07-30 | 16.7 | PD-AWS-027 |
| Q Developer IDE plugins and subscriptions | 2024-04-30 | 2026-05-15 (end of support 2027-04-30, 36.0) | 24.5 | PD-AWS-018 |
| Q Business | 2024-04-30 | 2026-07-30 | 27.0 | PD-AWS-017 |
| Agents for Amazon Bedrock | 2023-11-28 | 2026-07-30 | 32.0 | PD-AWS-027 |

Median (24.5 + 27.0) ÷ 2 = 25.8 months; mean 25.0 months. CodeCatalyst went from preview at re:Invent 2022 to closure in about 35 months (PD-AWS-037).

**Notice given: closure or announcement to end of support (n=10)**

| Service | Closed or announced | End of support | Months of notice |
|---|---|---|---|
| Honeycode | 2023-08 (first report 2023-08-30) | 2024-02-29 | ~6.0 |
| Q Developer IDE plugins | 2026-05-15 | 2027-04-30 | 11.5 |
| Chime | 2025-02-19 | 2026-02-20 | 12.0 |
| IoT Events | 2025-05-20 | 2026-05-20 | 12.0 |
| Proton and FinSpace | 2025-10-07 | 2026-10-07 | 12.0 |
| QLDB | 2024-07 | 2025-07-31 | ~12.5 |
| Lookout for Vision | 2024-10-10 | 2025-10-31 | 12.7 |
| IoT Analytics | 2024-07-24 | 2025-12-15 | 16.7 |
| Pinpoint | 2025-05-20 | 2026-10-30 | 17.3 |
| Lookout for Equipment | 2024-10 | 2026-10-07 | ~23.7 |

Median (12.0 + 12.5) ÷ 2 = 12.25, about 12.3 months. Process: the July 2024 closures (Cloud9, CodeCommit and others) came without public notice and drew criticism. Since October 2025 AWS has announced closures in dated batches with a published maintenance, sunset and shutdown taxonomy. The CodeCommit reversal after a 16.0-month freeze shows AWS responds to pushback, and also weakens "maintenance" as a signal [60][110][111][116][130][133][134][140][141][142][143][144].

**Bedrock first-party model lifetimes:** Nova Canvas and Reel reached Legacy 15.8 months after GA and end of life at 21.9 months; Nova Sonic v1 reached Legacy at 11.1 months and end of life at 17.2. The Legacy-to-end-of-life notice was about 6 months in both cases [49].

### Own-model reset cadence: Titan, Nova, Nova 2, Ergo

| Generation | Launch | Positioning at launch (AWS-CLAIM) | Interval | What happened next |
|---|---|---|---|---|
| Titan | Bedrock preview 2023-04-13; Bedrock GA 2023-09-28 | First-party models alongside third parties | n/a | Replaced by Nova; an earlier lifecycle snapshot showed Titan Image Generator v2 end of life 2026-06-30 |
| Nova | 2024-12-03 | "Industry-leading price performance"; Pro "equal or better on 17 of 20 benchmarks" against GPT-4o | 19.7 months | Canvas, Reel and Sonic v1 retired in Sep 2026. A July 2026 report says Premier, Omni, Reel and Canvas were being wound down, keeping Nova 2 Lite, Nova 2 Sonic and Forge (INDEPENDENT, M) |
| Nova 2 | 2025-12-02 | Nova 2 Pro "our most intelligent model" (preview) | 12.0 months | Lite GA; Pro and Omni still gated 12.1 months later; Nova 2.5 Sonic launched 2026-10-05 |
| Ergo | 2026-12-01 | Open weights; "#1 among U.S. open-weights models" on seven coding benchmarks; faster and cheaper per task | 12.0 months | GA on Bedrock with at least 45 days' end-of-life notice; Turbo in limited preview |

Four model strategies in 43.6 months, one reset every 14.5 months on average (43.6 ÷ 3). The last two resets came 12.0 months apart, each at re:Invent. Ergo changes more than the model: it is open-weight, built by a new group (Amazon Frontier Model Research), and positioned on speed and cost per task rather than on leadership in capability. DeSantis said on stage that it is "not as powerful as leading closed-source models" [17][24][47][48][50][53][145].

### Claims arithmetic

**Bedrock customer counts (AWS-CLAIM).** "Tens of thousands" (re:Invent 2024); "over 125,000" (April 2026); "more than 300,000 active customers" as of October 2026, "more than 2.5x" a year earlier [34][67][68].

- If October 2026 is 300,000 and growth was more than 2.5x, October 2025 was at most 300,000 ÷ 2.5 = 120,000.
- October 2025 to April 2026: from at most 120,000 to more than 125,000, at least +4%.
- April to October 2026: 300,000 ÷ 125,000 = 2.4x in six months.
- On these floors, about 175,000 of the year's 180,000 net additions (97%) came in the second half.
- Explanations include real acceleration, a change in what counts as a customer ("active" appears only in the October figure), or loose floors ("over" 125,000 could mean much more). Public evidence cannot separate them (HYPOTHESIS, M).

**Ergo throughput.** AWS claims more than 400 output tokens per second on Trainium3 (AWS-CLAIM). Artificial Analysis measured about 164 at launch and about 300 on 2026-12-05. OpenRouter's launch-week median on Bedrock was 147, rising to 188–209 over three days, as reported by a reseller and Hacker News users (INDEPENDENT, M) [145][146][147][148][152].

- OpenRouter: 147 ÷ 400 = 37% of the claim at launch; 188 to 209 ÷ 400 = 47% to 52% after three days.
- Artificial Analysis: 164 ÷ 400 = 41% at launch; 300 ÷ 400 = 75% of the claim on 12-05.
- The Turbo claim of about 2,200 tokens per second is 5.5x the 400 claim and about 7x the latest measured 300.
- i10x estimates that faster decode saves only about 2% to 24% of an average 14.3-minute Ergo task, because reading context and running tools dominate (INDEPENDENT, M) [149].

**Trainium4 targets.** AWS raised its compute target from at least 6x Trainium3 to 10x (FP4), a 67% increase in the target, and its memory-bandwidth target from 4x to 5x, a 25% increase. No absolute specifications were published, and each multiplier depends on the precision format quoted (INDEPENDENT, M) [146][150][151].

## 5. 2026 announcements deserving scrutiny

Re-check dates for AWS-built services in preview use the AWS record: a median of 4.5 months from preview to GA puts the expected GA around 2027-04-15; the slowest of the 10 took about 6 months, so no GA by 2027-06-01 would break the pattern. "Early 2027" is read as by 2027-03-31; "next year" as by 2027-12-31.

| Announcement | Status as of 2026-12-05 | Historical pattern (ledger IDs) | What customers should ask for | Evidence that would resolve it | Date to re-check |
|---|---|---|---|---|---|
| Amazon Ergo: benchmarks | GA on Bedrock at $1/$3 per 1M tokens; US-geo or Global routing only; at least 45 days' end-of-life notice (FACT). AWS's own table puts it behind Kimi K3.1 Pro on most public benchmarks and behind Opus 5.5 on AWS's internal test, 65.4 against 85.3 (AWS-CLAIM). Artificial Analysis index 38, rank 18 (INDEPENDENT) | Nova's launch benchmarks were self-reported and the line was reset within 12 months (PD-AWS-015, -016); four dated Nova promises produced one on-time delivery (PD-AWS-011 to -014) | Independent evaluations on the customer's own tasks; a lifecycle floor longer than 45 days; an EU or APAC geo route | Third-party leaderboard positions that hold at 30 and 90 days; a model-card update with an end-of-life floor | 2027-01-15, then 2027-03-05 |
| Amazon Ergo: throughput | Claim: more than 400 tokens per second (AWS-CLAIM). Measured: Artificial Analysis about 164 at launch and about 300 on 12-05; OpenRouter median 147 at launch, then 188–209 (INDEPENDENT, M). Structured-output error rates of 35–51% reported | Performance claims moderated later or not reproduced (PD-AWS-001, -002) | A published throughput or latency target per route, and quotas | A sustained median above 400 tokens per second on independent trackers for 30 days | 2027-01-15 |
| Ergo Turbo on Trainium3SR | Limited preview; about 2,200 tokens per second claimed; price "to be announced"; regions not disclosed; product page says "Coming Soon" | Trainium GA dates were met but access stayed narrow (PD-AWS-004, -005, -045) | Price, regions, quotas and a GA date; task-level speedup on the customer's workloads, not tokens per second | A price list, a region table and a GA notice | 2027-04-15; escalate if no GA by 2027-06-01 |
| Trainium4 access | Announced: UltraServers in production in H2 2027; targets raised to 10x FP4 compute and 5x memory bandwidth over Trainium3; no absolute specifications | Dates met since Trn2 (PD-AWS-004, -005); "much of" Trn4 already reserved (PD-AWS-045) | Absolute specifications; allocation and purchase model for customers without multi-gigawatt commitments; regions | A spec sheet; a GA notice listing regions and On-Demand or Capacity Block availability | 2027-06-30 for specifications; 2027-12-31 for the date |
| AWS Greenlight | Public preview; Sydney among preview regions; no price. Named adopters are mostly "planning" or "exploring"; multi-agent support planned, undated. The Register's story names no customers | Agent frameworks repositioned 16.7–32.0 months after GA (PD-AWS-017, -027); undefined agent adoption claims (PD-AWS-022) | Price; GA date; production references; lifecycle commitment; a date for multi-agent support | A GA notice with price; a named customer in production | 2027-04-15; escalate if no GA by 2027-06-01 |
| Bedrock Gateway: models on other clouds "next year" | Gated preview; no price or regions. AWS's What's New page says external and self-hosted models are supported; keynote recaps say models on other clouds come "next year". The conflict is unresolved | A2A "coming soon" for 13.7 months (PD-AWS-029); OpenAI runtime still in preview 9.2 months after "next few months" (PD-AWS-044) | A dated, written list of supported external providers, including models hosted on other clouds; price; regions | GA documentation naming supported external endpoints | 2027-04-15 for GA; 2027-12-31 for "next year" |
| DuckDB rollout | Athena on DuckDB in preview; AWS-CLAIM: up to 2x faster and 50% cheaper than Athena engine v3 on queries over 100 GB. EMR and Redshift support "over the next year" or "through 2027" | Cross-service unification shipped piecemeal: the zero-ETL vision (PD-AWS-034); Unified Studio followed by retirements (PD-AWS-036); Redshift's 4-RPU floor took 11 months to roll out (PD-AWS-032) | Dates per service; a SQL compatibility list against engine v3; reproduction of the 2x and 50% claims | Athena GA notice; EMR and Redshift preview notices | 2027-04-15 for Athena; 2027-12-31 for EMR and Redshift |
| AWS Context regions | GA in us-east-1, us-west-2 and eu-west-1 only; Snowflake and Databricks sources in preview; code repositories "early 2027". Sources disagree on whether the service is GA or preview | US and EU first for new services (PD-AWS-046); Custom Model Import has no APAC region after 25.5 months (PD-AWS-024) | APAC region dates; GA or preview status per connector | An updated region table; connector GA notices | 2027-03-31 |
| AI Factories with Claude and OpenAI models | Announced. The What's New page returned 404. No price, SLA or country list. iTWire reports a 3–6-month lead time after site handover and per-customer pricing. Akbank, Forlex and Petrobras are evaluating. iTWire calls OpenAI on-premises an intention only | OpenAI's "next few months" became a 7.3-month preview (PD-AWS-044). Google delivered Gemini on Google Distributed Cloud ahead of its stated date (PD-G-020) | Orderable status; price; SLA; countries; model update and retirement cadence on-premises | A named production customer; a published price or SLA | 2027-06-30 |
| ">300,000 active Bedrock customers" | AWS-CLAIM, as of October 2026, "more than 2.5x" a year earlier | Undefined metric (PD-AWS-021); the stated floors put 97% of the year's net additions in the second half (section 4) | A definition: active, paying or in production; accounts or organizations | A definition in an earnings release or filing | Amazon's Q4 2026 earnings release |
| Claude Managed Agents on Bedrock | Public preview in 14 regions; no additional charge in preview (FACT, fetched). Anthropic's Enterprise Frontier Safeguards do not yet cover these sessions | Kiro's preview pricing changed (PD-AWS-019); Bedrock added extended-access premiums (PD-AWS-026); Bedrock Agents was repositioned 32.0 months after GA (PD-AWS-027) | GA price. On Anthropic's own platform the harness costs $0.08 per session-hour; on Bedrock AWS bills and Anthropic's rates do not apply. Safeguards coverage; APAC regions | A GA notice with price | 2027-04-15 |
| OpenAI models on Bedrock | GA under What's New notices: GPT-5.6 (2026-07-09), GPT-6 Astra (2026-09-08), GPT-6.2 Astra and Sol (2026-11-17). Eligible customers only (2026-12-01): "Daybreak Red: GPT-6 Cyber", "Daybreak Blue: GPT-6 Sol" and "GPT-6 Luna". GPT-6.2 Cyber "coming soon". "Bedrock Managed Agents powered by OpenAI" in public preview since 2026-04-28. Sources differ on other GPT-6 variants; only models with a GA notice are treated as GA here | Runtime promised for "the next few months" on 2026-02-27, still preview 9.2 months later (PD-AWS-044); GPT-6.1 Sol follows OpenAI's own deprecation terms, not Bedrock's minimum (PD-AWS-026) | Status per model; eligibility criteria; lifecycle terms; runtime GA date | A runtime GA notice; eligibility documentation | 2027-03-01 |
| A2A support | AgentCore Runtime only. FAQ says "broader A2A support coming soon", unchanged since 2025-10-13. AWS WAF can discover and protect A2A endpoints (GA 2026-11-23), which is security, not interoperability | Same entry, 13.7 months open (PD-AWS-029) | A dated roadmap for A2A in Gateway, Agent Registry and Quick | A FAQ change or What's New notice | 2027-03-31 |
| Quick documents, sheets and slides | Quick Docs preview (access from December 2026, Sydney included); Sheets and Slides previews in January 2027 | Q in QuickSight renamed twice (PD-AWS-020); Q Business in maintenance 27.0 months after GA (PD-AWS-017). Independent commentary recalls the WorkDocs shutdown | Lifecycle and data-export commitments | A GA notice with published lifecycle terms | 2027-02-28 |

Sources for this table: [15][16][17][18][20][21][68][69][70][71][79][80][81][123][124][137][138][139][145][146][147][148][149][150][151][152][153][154][155][156][157][158][159][160][161][162][163][164][165].

### Where the record argues for less scrutiny

| Item | Why the record supports it | What still needs checking |
|---|---|---|
| Trainium4 date (H2 2027) | Trn2 and Trn3 met their stated windows, 12.2 and 12.0 months after announcement (PD-AWS-004, -005) | Access for non-anchor customers, not the date |
| Preview to GA for AWS-built services (Greenlight, Gateway, Athena on DuckDB, AWS Context connectors) | Median 4.5 months and none slower than about 6 among the 10 measured. The items still open after 12 months are models and toolchains, not platform services (section 4). The sample counts only services that reached GA, so it cannot show how many previews never did | Price and regions at GA, not whether GA happens |
| Graviton5 performance | Independent 30% gain over Graviton4 (PD-AWS-006) | Workload fit and Arm porting |
| Bedrock model breadth, including the GA OpenAI models | GA notices are dated and checkable (PD-AWS-023) | Eligibility-gated models |
| Bedrock lifecycle policy | Retirements have followed the published policy (PD-AWS-026) | Shorter 45-day floors on newer models such as Ergo |
| Trainium3 cost per token | SemiAnalysis found Trainium3 with vLLM beats GB300 on cost per token at total cost of ownership across most of the curve, with weaker time to first token; AWS engineering supported the study (INDEPENDENT, M) | AWS's "more than 2x tokens per dollar" figure itself has not been reproduced. Only Google has an MLPerf result for its current chip. In MLPerf Training v6.1 (2026-11-16), Ironwood trained DeepSeek-V3 671B on 8,192 chips in 1.70 minutes, about the same accelerator-hours as NVIDIA's 10,240 GB300 GPUs in 1.38 minutes (FACT, H for the times; ESTIMATE, M for the ratio). AWS has never submitted Trainium, and no Ironwood MLPerf Inference result exists (FACT, H) |

Sources: [1][2][8][70][71][78][166].

## 6. Google audit

Thirty-four entries, same columns and verdict rules as the AWS ledger. Promises are quoted as Google made them (GOOGLE-CLAIM). Groups follow the research ledger.

### A. Models and launch claims

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-G-001 | Gemini 1.0 Ultra to reach consumers "early 2024" after private testing | 2023-12-06 · Gemini launch | Consumer access to Ultra; early 2024 | Gemini Advanced with Ultra 1.0, 2024-02-08, at $19.99 a month; Bard renamed Gemini | Delivered; superseded by later generations | No public evidence for Ultra 1.0 | None for the promise | Bard brand retired | **DELIVERED** | H | [167][168] |
| PD-G-002 | Gemini 1.0 "Hands-on with Gemini" video; "first model above 90% on MMLU" | 2023-12-06 · launch video and blog | Real-time multimodal assistant; benchmark lead over GPT-4 | Google confirmed the video used still frames and text prompts. The 90.04% used CoT@32 against GPT-4's 5-shot 86.4%; at 5-shot Ultra scored 83.7% (INDEPENDENT) | Models shipped (Pro Dec 2023, Ultra Feb 2024); real-time camera features came about 15 months later | n/a | Launch materials overstated capability and compared unlike settings | A credibility discount on Google launch claims | **PARTIAL** | H | [169][170][171] |
| PD-G-003 | Gemini 2.0 Flash: "General availability will follow in January" | 2024-12-11 · Gemini 2.0 launch | GA in January 2025 | GA 2025-02-05 | Retired 2026-06-01 | No public evidence found | None | Negligible | **DELIVERED** (re-rated from DELAYED: 5 days late, inside the 2-week tolerance applied to Nova Sonic, PD-AWS-012) | H | [172][173][174] |
| PD-G-004 | People-image generation paused; would return after "extensive testing", no date | 2024-02-23 · Google blog | Restore people images | Early-access return with Imagen 3 on 2024-08-28, paid tiers and English first | Restored | No public evidence found | First return limited to paid tiers and English | A six-month gap; reputational damage | **PARTIAL** | H | [175][176] |
| PD-G-034 | Gemini 3 Pro as Google's "most intelligent model" | 2025-11-18 · launch | Frontier leadership | INDEPENDENT: Artificial Analysis put it 3 points above GPT-5.1, leading 5 of 10 evals, with an 88% hallucination rate on one test and second place on Terminal-Bench Hard; LMArena #1 (preliminary) | Superseded by 3.1 Pro (preview) and Gemini 4 | GOOGLE-CLAIM: about 3x the daily tokens of 2.5 Pro | Coding and agentic leadership not established; management acknowledged a coding gap (Jul 2026) | Headline credible; workload tests still needed | **DELIVERED** | H | [177][178][179][180] |
| PD-G-030 | Frontier Pro models usable for enterprise production on Vertex (implicit in the Nov 2025 and Feb 2026 launches) | 2025-11-18 and 2026-02-19 · launches | Frontier models with GA SLAs and lifecycle terms | Gemini 3 Pro and 3.1 Pro preview only; 3.5 Pro "in testing" (Jul 2026). Gemini 4 Argon GA 2026-10-13; Carbon first to "trusted cyber defenders"; Gemini 4 Neon GA for "verified enterprise customers in select regions" | GA frontier model restored with Argon. Argon was then deprecated on the Gemini API; from 2026-12-15 requests route to Carbon at Carbon prices | No public evidence found | 10.8 months from the 3 Pro preview to a newer GA Pro-class model; 3.1 Pro in preview for 9.5 months | Customers needing GA SLAs stayed on 2.5 Pro for most of a year | **LIMITED-AVAILABILITY** (scored on current state) | M | [174][180][181][182][183][184] |
| PD-G-007 | AI-generated share of new Google code: "more than 25%" (Oct 2024), "50%", then "75%" (Apr 2026) | 2024-10-29 onward · earnings and Cloud Next | Evidence of AI coding productivity | GOOGLE-CLAIM about an internal metric whose definition changed | Claim only | GOOGLE-CLAIM: Antigravity 1.5M weekly active users (Feb 2026) | No external audit or stable definition | Buyers cannot benchmark it | **UNVERIFIABLE** | M | [179][185][186] |

### B. Rebrands, bundling and pricing

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-G-005 | Duet AI for Google Workspace GA as a paid add-on | 2023-08-29 · Workspace blog | Paid assistant across Workspace apps | Renamed Gemini for Workspace 2024-02-21, 5.8 months after GA; add-ons ended and were bundled into plans (announced 2025-01-15) | Duet brand gone; capability inside Workspace plans | GOOGLE-CLAIM: 75% of daily users say it improves work quality; no add-on seat counts | n/a | Two renames in 18 months; add-on SKU retired | **DEPRECATED-REPOSITIONED** | H | [187][188][189][190] |
| PD-G-006 | "Gemini included" in Workspace Business and Enterprise plans | 2025-01-15 · Workspace announcement | AI for all business-plan users with no add-on | Bundled with list-price rises: Business Standard $12 to $14 (+17%), Plus $18 to $22 (+22%) | In effect | GOOGLE-CLAIM: more than 100M seats sold across all Google AI services. INDEPENDENT (PCWorld): bundling followed weak add-on uptake (an inference) | No opt-out price | 17–22% list-price rise whether or not AI is used | **DELIVERED** | H | [182][189][190] |
| PD-G-031 | Gemini 2.5 Flash as the price-performance "workhorse" | 2025-04-17 · preview | Low-cost GA Flash model | GA 2025-06-17. Input $0.15 to $0.30 per 1M tokens; output unified at $2.50 (from $0.60 non-thinking and $3.50 thinking) | Retired 2026-10-20 | n/a | Preview prices are not contractual | Input cost 2x; non-thinking output about 4x | **DELIVERED** (re-rated from PARTIAL: the model shipped GA; preview prices are not commitments, the standard applied to Kiro in PD-AWS-019; the rise is recorded as the consequence) | H | [174][191] |
| PD-G-024 | Data Studio becomes Looker Studio and stays free; Looker Studio Pro with SLAs | 2022-10-11 · Cloud blog | Unified BI brand; free tier kept | Rebrand executed | Free status not re-verified | No public evidence found | None known | Brand change only | **DELIVERED** | M | [192] |

### C. Agents, protocols and enterprise AI

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-G-008 | Google Agentspace: agents plus enterprise search "for every employee" | 2024-12-13 · early access | Enterprise agent and search platform | GA 2025-07-31; folded into Gemini Enterprise 2025-10-09; marketed in 2026 as "Gemini for business" | Sold as Gemini Enterprise; Agentspace brand retired | GOOGLE-CLAIM: 8M+ paid seats sold to 2,800+ companies (Feb 2026); "nearly 90% of the Fortune 100" use it | "Use" and "seats sold" are not usage measures | Name changed 2.3 months after GA, and again in 2026 | **DELIVERED** (renamed) | M | [179][182][193][194][195][196] |
| PD-G-009 | Vertex AI agent stack: Reasoning Engine to Agent Engine; Agent Development Kit | 2024 preview; 2025-04-09 · Cloud Next | Production agent build-and-deploy stack | Agent Engine GA and renamed 2025-03-04; Memory Bank GA 2025-12-16. On 2026-04-22 Vertex AI became Gemini Enterprise Agent Platform and Agent Engine became Agent Runtime | GA under new names | GOOGLE-CLAIM: ADK about 70M downloads | ADK GA date not verified | Successive renames and new metered SKUs | **DELIVERED** (renamed) | H | [180][197][198][199] |
| PD-G-010 | A2A as the open agent-interoperability standard, with 50+ partners | 2025-04-09 · Cloud Next | Industry-standard agent-to-agent protocol | Donated to the Linux Foundation (Jun 2025); v1.0 (Mar 2026); 150+ organizations; supported in Azure AI Foundry and AgentCore Runtime; moved to the Agentic AI Foundation (Aug 2026) | Active standard; Google also ships managed MCP servers | INDEPENDENT: "MCP got to mass adoption faster"; no production counts | No production usage metrics | Low risk; Google supports both protocols | **DELIVERED-LIMITED-ADOPTION** | M | [200][201][202][203][204][205] |
| PD-G-020 | Gemini on Google Distributed Cloud: "public preview starting in Q3 2025" | 2025-04-09 · Cloud Next | Gemini on-premises, including air-gapped | GA air-gapped and preview connected, 2025-08-28 | GA (air-gapped) | Named early users: CSIT, GovTech Singapore, HTX, KDDI, Liquid C2 | Connected variant started in preview | A sovereign option earlier than signaled | **DELIVERED** | H | [206][207] |

### D. DeepMind and Labs agents and devices

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-G-011 | Project Astra real-time camera and screen understanding | 2024-05-14 · Google I/O | Real-time visual assistant in Gemini | Gemini Live camera and screen sharing from Mar 2025; free on Android 2025-04-16 and for all users 2025-05-30 | GA in the Gemini app | GOOGLE-CLAIM: Gemini app 950M monthly users; no feature data | None on phones; the exact I/O wording was not re-verified | 10–12 months from demo to broad availability | **DELIVERED** | M | [208][209] |
| PD-G-012 | Astra on prototype glasses; "no timeline" for consumers; Android XR glasses "in 2026" | 2024-12-11 · Gemini 2.0 launch | Wearable universal assistant | Android XR glasses: pre-orders 2026-11-12, shipping 2026-12-10, from $395, audio-only with no display, US and Korea | Display glasses not shipped | No public evidence (pre-launch) | Display-based assistant on glasses not delivered | About 2 years to a reduced-scope product | **PARTIAL** | M | [172][210][211][212] |
| PD-G-013 | Project Mariner browser agent; capabilities "coming to Gemini API and Vertex" | 2024-12-11 and 2025-05-20 · Gemini 2.0 launch, I/O | Agentic browsing product and API | AI Ultra only, US only (May 2025); shut down 2026-05-04; technology moved into Gemini Agent, AI Mode and Chrome | Discontinued | No public evidence found | Standalone product retired 16.7 months after first release | Users redirected to Gemini Agent | **DEPRECATED-REPOSITIONED** | H | [172][213][214] |
| PD-G-014 | Jules coding agent for other developers "in early 2025" | 2024-12-11 · developer blog | Broad developer access; early 2025 | Public beta around 2025-05-20; GA 2025-08-06; free tier cut from 60 to 15 tasks a day | GA | No public evidence found | None now | 50 days late; limits tightened at GA | **DELAYED** (re-rated from DELIVERED: public access came 50 days after Q1, beyond the 2-week tolerance; the standard applied to Nova Premier, PD-AWS-011) | H | [173][215] |

### E. Silicon, capacity and infrastructure

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-G-015 | Trillium (TPU v6e) "will be available later this year" | 2024-05-15 · Cloud blog | Customer availability in 2024 | GA 2024-12-16, 7.1 months after announcement | GA | No product-specific evidence | None | On time | **DELIVERED** | H | [22][216] |
| PD-G-016 | Ironwood (TPU7x) for Cloud customers "later this year"; then "generally available in the coming weeks" | 2025-04-09 and 2025-11-06 · Google blog, Cloud blog | GA in 2025 | Preview 2025-11-24; GA 2026-03-31 per Google's own release notes; public zones only in us-central1; slices above 2,048 chips through the account team | GA | OTHER-CLAIM: Anthropic contracted up to 1M TPUs (not generation-specific) | Zones limited | GA 3.0 months after "later this year" and 4.8 months after "coming weeks"; management called it "available" while in preview | **DELAYED** (scored on the date; access would also meet the LIMITED-AVAILABILITY standard applied to PD-AWS-005) | H | [22][23][179][217][218][247] |
| PD-G-017 | TPU 8t and 8i: "This year ... we'll offer these to Cloud customers"; "generally available later this year" | 2026-04-22 · Cloud Next | Availability in 2026 | No preview or GA in release notes as of 2026-12-05; no price or zone. TPU 8tx and 8i Max announced 2026-11-09 without dates | Announced; not publicly available | No public evidence found | 26 days left in the window | Uncertain 2027 capacity planning | **UNVERIFIABLE** (pending until 2026-12-31) | M | [22][186][218][219][220][221] |
| PD-G-018 | TPUs delivered into customers' own data centers, with small revenue "later this year" | 2026-04-29 · Q1 earnings call | TPU systems sold outside Google regions | First systems delivered in Q2 2026 with revenue recognized; Oracle and Crux AI named as partners | Ramping; revenue undisclosed | GOOGLE-CLAIM: "nearly 100" and "over a hundred significant" TPU customers (both on one call) | Scale and margins undisclosed | A new on-premises TPU option | **DELIVERED** | H | [180][182][222] |
| PD-G-019 | Anthropic: up to 1M TPUs and "well over a gigawatt" online in 2026 | 2025-10-23 · Anthropic announcement | More than 1 GW for Anthropic in 2026 | Q3 2026: work with Anthropic "both directly and via Broadcom" | In progress | OTHER-CLAIM and GOOGLE-CLAIM only | Gigawatts online not verifiable | Material to Google Cloud's backlog | **UNVERIFIABLE** | M | [45][182] |
| PD-G-032 | AI Hypercomputer scale; pay-as-you-go access to Gemini (implicit) | 2025 onward · product messaging | Reliable on-demand inference | Standard PayGo "doesn't reserve dedicated capacity or provide assured throughput". INDEPENDENT developer reports: 10–15% rate-limit errors, peaks of 45%; free-tier cuts without notice | Management: "We are compute constrained" (Apr 2026); higher-cost third-party capacity from Q3 2026 | n/a | Assured capacity requires reservations | Retries, Provisioned Throughput purchases and multi-provider fallback | **LIMITED-AVAILABILITY** (scored on current state) | H | [182][222][223][224][225][226] |
| PD-G-033 | In-region ML processing for Gemini on Vertex | 2026-12-05 · data residency documentation | Processing in the customer's chosen jurisdiction | US and EU multi-region endpoints keep processing in-jurisdiction; "many newer models only have US and EU multi-region commitments"; regional processing outside the US and EU requires Single Zone Provisioned Throughput | Uneven by model and region. In APAC, the only public TPU zone is Trillium in Tokyo | n/a | Pay-as-you-go in-country processing outside the US and EU for the newest models | Customers in Japan, India, Australia and similar markets may need reservations or older models | **LIMITED-AVAILABILITY** | H | [218][227] |

### F. Acquisitions, hybrid and multicloud, analytics

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-G-021 | Acquire Wiz for $32B in cash; Wiz stays multicloud | 2025-03-18 · Google blog | Close the deal; keep supporting AWS, Azure and OCI | Closed 2026-03-11 after US and EU clearance; products remain on AWS, Azure and OCI | Closed | GOOGLE-CLAIM: "more than 95% of Wiz customers are adopting AI-powered features" | Original expected close date not verified | A margin headwind for Google Cloud in 2026 | **DELIVERED** | H | [182][228][229][230] |
| PD-G-022 | Anthos: one platform for apps on Google Cloud, on-premises, AWS and Azure | 2019; GKE Enterprise 2023-08-29 | Multicloud Kubernetes management | Rebranded GKE Enterprise (GA 2023-11-15); folded into GKE (Sep 2025). GKE on AWS and Azure in maintenance from 2025-03-17; end of support 2027-03-17 | Google-managed clusters on AWS and Azure being retired; attached clusters remain | No public evidence found | Managed multicloud clusters discontinued | Customers must migrate GKE-on-AWS and GKE-on-Azure clusters by March 2027 | **DEPRECATED-REPOSITIONED** | H | [231][232][233] |
| PD-G-023 | Looker Modeler, a standalone semantic layer for Power BI, Tableau and ThoughtSpot: "available in preview in Q2" | 2023-03-29 · Cloud blog | Universal semantic layer | No GA announcement found | Unknown | No public evidence found | GA status unknown | Unknown | **UNVERIFIABLE** | L | [234] |

### G. Deprecations and model lifecycle

| ID | Original promise | Date and source | Promised outcome or timeline | What shipped | Current status | Evidence of adoption | Remaining gap | Customer consequence | Verdict | Confidence | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PD-G-025 | Cloud IoT Core, a managed IoT service (GA 2017) | 2022-08-17 · retirement notice | Managed IoT ingestion | Retired in 2023 with "a year-long runway" | Discontinued | n/a | No first-party replacement | Forced move to partner platforms | **DEPRECATED-REPOSITIONED** | H | [235] |
| PD-G-026 | AI Platform (legacy) and early Vertex AI features | 2023-01-23 onward · deprecation pages | A stable ML platform | AI Platform shut 2025-04-07 after 26.4 months' notice; AutoML Text 9.0 months; Workbench notebooks 14.9; Feature Store (Legacy) and Explainable AI 12.0 | Ongoing retirement cadence | n/a | n/a | Repeated re-platforming, mostly with 12–27 months' notice | **DEPRECATED-REPOSITIONED** | H | [236] |
| PD-G-027 | PaLM API and PaLM 2 on Vertex AI (GA 2023) | 2023-06-07 · GA | Production LLM API | PaLM API decommissioned 2024-08-15; Vertex PaLM and Codey models and Gemini 1.0 Pro discontinued 2025-04-09 | Retired | n/a | n/a | Migration to Gemini 22.1 months after PaLM GA on Vertex | **DEPRECATED-REPOSITIONED** | H | [237][238] |
| PD-G-028 | Gemini GA lifecycle: stable models available "for at least 12 months"; retirement dates "won't be moved to an earlier date"; shorter-term models get at least 45 days' notice | Policy · model versions page | Predictable migration windows | Gemini 1.5 retired 2025-09-24; 2.0 Flash retired 15.8 months after GA; 2.5 Pro and Flash 16.1 months after GA; 3.6 and 3.7 Flash are shorter-term, about 5–6 months | Policy honored in observed cases | n/a | Retirement cycles of 12–16 months; 5–6 months for shorter-term models | Recurring re-validation and migration for production apps | **DELIVERED** | H | [174] |
| PD-G-029 | Dated preview model IDs behave as fixed snapshots (developer expectation) | 2025-03-25 · preview release | Stable behavior for pinned IDs | `gemini-2.5-pro-preview-03-25` was redirected to the 05-06 model without prior notice, per developers; Google replied 8 days later | Both previews later retired or redirected | n/a | Preview terms allow change | Unannounced behavior changes broke production apps | **PARTIAL** (scored on current state; no written term breached) | M | [239][240] |

### Google's own patterns

**Renames.** About nine renames or successor moves in 2025–26: Reasoning Engine to Agent Engine (2025-03-04); GKE Enterprise folded into GKE (Sep 2025); Agentspace to Gemini Enterprise (2025-10-09, 2.3 months after GA); Mariner into Gemini Agent (2026-05-04); Vertex AI to Gemini Enterprise Agent Platform and Agent Engine to Agent Runtime (2026-04-22); Gemini Enterprise marketed as "Gemini for business" (2026); Gemini Code Assist stopped selling in favor of Antigravity (2026-10-09), with Gemini CLI users told to move to the Antigravity CLI; NotebookLM Enterprise to Gemini Notebook for business (2026-11-12). About three forced a migration: Code Assist and Gemini CLI, Mariner and GKE on AWS and Azure. Earlier, Bard became Gemini and Duet AI became Gemini for Workspace (both Feb 2024) [168][188][195][196][197][199][214][232][241][242].

**Model retirements every 12–16 months.** Gemini 2.0 Flash was retired 15.8 months after GA and 2.5 Pro and Flash 16.1 months after GA. Shorter-term Flash models (3.6, 3.7) live about 5–6 months. Gemini 4 Argon was deprecated on the Gemini API 2.5 months after launch, with requests auto-routed to the more expensive Carbon from 2026-12-15. Google's written policy (at least 12 months, no earlier retirement) has been honored; the cadence, not a broken promise, is the customer cost (PD-G-028) [174][184].

**Frontier models kept in preview.** Gemini 3 Pro (2025-11-18) and 3.1 Pro (2026-02-19) never appeared in Vertex's GA lifecycle table; 3.5 Pro was "in testing" in July 2026. A newer GA Pro-class model arrived with Gemini 4 Argon on 2026-10-13: 10.8 months after the 3 Pro preview and 15.9 months after 2.5 Pro's GA. Gemini 3.1 Pro has now been in preview for 9.5 months. Gemini 4 Neon is GA but limited to "verified enterprise customers in select regions" on the global, US and EU endpoints only (PD-G-030) [174][180][181][183].

**Shutdowns.** Cloud IoT Core (2023), the PaLM API (2024), Vertex PaLM and Codey models (2025, 22.1 months after GA), Project Mariner (2026, 16.7 months after first release), GKE on AWS and Azure (end of support 2027-03-17) and Gemini Code Assist (no new subscriptions after 2026-10-09; the Gemini Enterprise entitlement ends 2027-03-31; monthly plans renew until 2027-12-31) (PD-G-013, -022, -025, -027) [214][233][235][237][238][241].

**TPU slips.** Trillium arrived on time, 7.1 months after announcement. Ironwood took 11.7 months from announcement to GA: 3.0 months after "later this year" and 4.8 months after "coming weeks", and was described as "available" while in preview. TPU 8t and 8i have 26 days left in their 2026 window with no public price, zone or release-note entry; two more variants (8tx, 8i Max) were announced on 2026-11-09 without dates. Ironwood's public zones are only in us-central1 (PD-G-015, -016, -017) [22][23][179][216][217][218][219][221].

**The Gemini 1.0 demo.** In December 2023 the launch video was assembled from stills and text prompts, and the MMLU headline used a different prompting method from the comparison it was set against (PD-G-002). The 2025 Gemini 3 Pro claims, by contrast, were broadly corroborated by independent indices, though not for agentic coding (PD-G-034) [169][171][177].

**Price direction.** Gemini 2.5 Flash cost more at GA than in preview (PD-G-031). Workspace list prices rose 17–22% with the Gemini bundle (PD-G-006). The Gemini 4 Argon and Carbon launch promotion (50% credit-back, effectively $2/$10) ended on 2026-11-30, so customers now pay the $4/$20 list; the Gemini 3.6–3.8 Flash list price doubles on 2027-01-01; Gemini 4 starts charging for cache writes from 2027-01-12 (FACT, H) [189][191][243][244].

**Same statistical treatment as for AWS (ESTIMATE).**

| Measure | Google | Method and sample |
|---|---|---|
| Dated commitments (n=10) | On time 5 (Gemini Ultra, 2.0 Flash within 5 days, Trillium, Gemini on Distributed Cloud early, TPUs in customer data centers). Late 2: Jules 1.6 months, Ironwood 3.0 months (4.8 against "coming weeks"); median 2.3. Pending 1 (TPU 8). Unverifiable 2 (Anthropic gigawatt, Looker Modeler). Missed 0 | Same tolerance and window rules as AWS |
| Announcement or preview to GA, own software (n=5) | Gemini on Distributed Cloud 4.6; Memory Bank 5.3; Agentspace 7.6; Jules 7.8; Agent Engine ~11. Median 7.6; mean 7.3 | Starting points mix announcement, early access and preview; less comparable than the AWS sample |
| Silicon, announcement to GA | Trillium 7.1; Ironwood 11.7 | n=2 |
| Deprecation notice (n=8) | Code Assist entitlement 5.7; AutoML Text 9.0; IoT Core 12.0; Feature Store 12.0; Explainable AI 12.0; Workbench 14.9; GKE on AWS and Azure 24.0; AI Platform 26.4. Median 12.0 | Notice to end of support |
| Model GA to retirement | 2.0 Flash 15.8; 2.5 Pro and Flash 16.1; shorter-term Flash about 5–6 | Lifecycle table |
| APAC availability of the newest models | Newest Gemini and Claude on Vertex offered globally or in US and EU multi-regions; regional processing in APAC requires Single Zone Provisioned Throughput; Claude on Vertex commits APAC processing only in Singapore; the only public APAC TPU zone is Trillium in Tokyo | Documentation as of 2026-12-05 |

Sources for this table: [22][167][172][174][194][197][207][215][216][218][222][227][233][235][236][241].

## 7. Symmetric comparison

| Pattern | AWS | Google |
|---|---|---|
| Dated commitments missed outright | 0 of 9 | 0 of 10 |
| Dated commitments delivered late | 3 of 9; median 5.1 months | 2 of 10; median 2.3 months |
| Preview or announcement to GA, own software | Median 4.5 months (n=10) | Median 7.6 months (n=5, less comparable) |
| Silicon dates | Trn1 9.3 months late; Trn2 and Trn3 on time | Trillium on time; Ironwood 3.0 months late; TPU 8 pending |
| Silicon access after GA | Trn2 one region at GA, now listed in four APAC regions but "largely sold out"; Trn3 priced only in us-east-2, "nearly fully subscribed" | Ironwood public zones only in us-central1, slices above 2,048 chips through the account team; TPU 8 has no zones or prices |
| First-party model strategy | Four strategies in 43.6 months (Titan, Nova, Nova 2, Ergo); Nova 2 Pro gated for 12.1 months | One family with roughly yearly generations (Gemini 1.0, 2.0, 3, 4: 12.2, 11.2 and 10.4 months apart); frontier Pro models in preview only for 10.8 months |
| Launch benchmarks | Nova and Ergo benchmarks self-reported; Ergo's measured throughput 37% of the claim at launch (OpenRouter) and 75% on 12-05 (Artificial Analysis) | Gemini 1.0 demo and MMLU framing (2023); Gemini 3 Pro claims broadly corroborated (2025) |
| Model lifetime to retirement | Nova: 17.2 to 21.9 months to end of life; Ergo promises at least 45 days' notice | Gemini: 15.8 to 16.1 months; shorter-term models 5–6 months; Argon deprecated on the Gemini API after 2.5 months |
| Assistants and agent products repositioned | Q Business 27.0, Bedrock Agents 32.0, multi-agent 16.7 months from GA to maintenance; Q Developer IDE stop-sell at 24.5 | Agentspace renamed 2.3 months after GA (capability continued); Mariner shut after 16.7 months; Code Assist stop-sell in 2026 |
| Renames and successor moves, 2025–26 | About 8, about 3 with forced migration | About 9, about 3 with forced migration |
| Deprecation notice | Median about 12.3 months (n=10); unannounced closures in 2024, batch process since Oct 2025 | Median 12.0 months (n=8); a preview ID swapped without notice and free-tier cuts without announcement |
| Price direction, 2025–26 | Down: GPU prices up to 45%, serverless floors, Sonnet 5.5 cache reads 50%; Claude list prices flat. Up: paid extended access for Legacy models; Kiro's pricing changed after preview. The pricing brief found no AWS list-price increase on current AI SKUs | Up: 2.5 Flash at GA, Workspace 17–22%, Argon and Carbon promotion ended (effective 2x), Flash list 2x, cache-write charges |
| Adoption metrics | Undefined: Bedrock "300,000 active customers", AgentCore "tens of thousands" | Undefined: Gemini Enterprise "use" and "seats sold", AI share of Google code |
| Capacity | "Could be growing faster"; Trainium sold out | "Compute constrained"; pay-as-you-go rate limits |
| APAC availability of newest models | In-country Claude only in Australia and Japan; Ergo Global only; Trn2 listed in four APAC regions but sold out; Trn3 US only | Newest models global or US and EU only; in-country needs reserved capacity; one APAC TPU zone |
| Agent interoperability | A2A beyond Runtime "coming soon" for 13.7 months | A2A delivered as a standard with limited adoption; Google adopted MCP as well |

Sources: as cited in sections 4 and 6, plus [118][126][135][189][191][222][223][243].

The rename counts depend on how each research brief sampled and should be read as about equal, not as a ranking.

### Where each company's narrative runs ahead of delivery

**AWS (ESTIMATE, M).** AWS delivers what it builds as infrastructure and platform: chips on the dates it names, services out of preview in about four to six months, and the widest model catalog. Its narrative runs ahead on its own models, which it has reset three times with self-reported benchmarks; on branded assistants and agent frameworks, which it has repositioned within two to three years; on Trainium as an option for the general market, which is real for Anthropic, OpenAI and Bedrock but thin elsewhere; on adoption numbers it does not define; on interoperability language; and on APAC access to new models.

**Google (ESTIMATE, M).** Google delivers dated model launches within weeks, a sovereign on-premises Gemini ahead of schedule, and TPU commercialization. Its narrative runs ahead on the enterprise readiness of its frontier models (preview-only, gated, short-lived and now more expensive), on TPU timing ("coming weeks", "later this year"), on product names, on 2023-era launch demos, and on pay-as-you-go capacity.

**Both.** Undefined adoption metrics, capacity limits stated by management, and thin in-country availability of the newest models in APAC.

### How Google should talk about AWS's promises without hypocrisy

The defensible position is a public proof standard: for any AI capability, a GA date, regions, a price, quotas, a lifecycle commitment and an independent benchmark. Google can apply it to AWS only where Google meets it.

1. **Press where Google's record is better and the AWS gap is verified.**
   - AWS's own-model resets and self-reported benchmarks, set against Gemini's continuous line. Trade-off: it invites comparison with Google's gated and preview-only frontier models and short Gemini lifecycles, so pair it with GA and lifecycle commitments for Gemini 4.
   - Ergo's measured throughput against its claim. Trade-off: the numbers may converge as AWS adds capacity; re-check before each use (section 5 dates).
   - AI Factories' undated status against the delivered Gemini on Google Distributed Cloud (PD-G-020). Trade-off: Google must be able to show current customers and lead times. [INPUT: current Gemini on Distributed Cloud lead times, countries and production references that can be cited publicly]
   - A2A beyond the AgentCore Runtime. Trade-off: A2A's own adoption is limited (PD-G-010), so frame it as AWS's promise not kept, not as A2A's success.
2. **Ask questions rather than make claims where the record is mixed.** Bedrock Gateway's "next year" cross-cloud support, the OpenAI runtime, Trainium4 access and the Bedrock customer definition are all open. Asking customers to request dates and definitions in writing costs Google nothing. Trade-off: customers will ask Google the same questions about TPU 8 and Gemini 4 Neon. [INPUT: TPU 8t and 8i availability date and zones that Cloud TPU product management can commit to publicly] [INPUT: Gemini 4 Neon eligibility criteria and region expansion dates]
3. **Avoid lines Google's own record cannot support.**
   - Renames and repositioning: Google's count is about the same as AWS's.
   - Capacity: both managements say they are constrained.
   - Retirement cadence: Gemini models retire faster than Nova models did.
   - Undefined adoption metrics: Google uses them too.
   - Price direction: Google's prices rose in 2025–26 while AWS's fell.
   Trade-off: avoiding these leaves AWS's churn unchallenged in deals where it matters. Raise them only with customer-specific evidence. [INPUT: win/loss records where AWS product churn or Google model retirements decided the outcome]
4. **Fix the Google-side gaps that make the proof standard expensive to use.** Publish TPU 8 status before 2026-12-31, give frontier models GA lifecycle terms, and explain price changes ahead of time. Accountable functions: Cloud TPU product management, Cloud AI product management and Cloud pricing. Trade-off: firm dates and lifecycle commitments reduce Google's room to change course.

## 8. Open questions

| Question | Why it matters | What would resolve it | Re-check |
|---|---|---|---|
| Does any Nova model support more than 2M input tokens (PD-AWS-014)? | Decides UNVERIFIABLE against MISSED-EXPLICIT | Nova model cards | Next research cycle |
| Are Nova 2 Pro and Nova 2 Omni being retired or taken to GA? | Tests the July 2026 wind-down report and the reset cadence | Bedrock lifecycle page; AWS statement | 2027-03-31 |
| Can Trn2 capacity be bought in the APAC regions where it is listed, and does Trn3 reach APAC? | APAC accelerator access (PD-AWS-004, -005, -046) | EC2 region tables; Capacity Blocks notices | 2027-03-31 |
| Will TPU 8t and 8i reach preview or GA by 2026-12-31? | Decides PD-G-017 and Google's credibility on silicon dates | Cloud TPU release notes; price list | 2027-01-02 |
| Did Google deliver more than 1 GW of TPU capacity to Anthropic in 2026? | PD-G-019; Google's TPU narrative | Anthropic or Alphabet disclosure | Alphabet Q4 2026 earnings |
| What happened to Looker Modeler after preview? | PD-G-023 | Looker release notes | Next research cycle |
| Is the Kiro autonomous agent GA, renamed or folded into Kiro Crews? | PD-AWS-030 | Kiro and AWS documentation | 2027-01-31 |
| When will the OpenAI stateful runtime and managed agents reach GA on Bedrock? | PD-AWS-044; the AWS–OpenAI narrative | GA notice | 2027-03-01 |
| How does AWS define a Bedrock "customer" and an "active" one? | PD-AWS-021 and the 97% second-half arithmetic | Earnings release or filing | Amazon Q4 2026 earnings |
| Is AWS Context GA or in preview, and for which connectors? | Sources disagree | AWS documentation | 2027-03-31 |
| Can AI Factories with Claude be ordered today, at what price and in which countries? | The AI Factories What's New page returned 404 | A working notice or price sheet; a named production customer | 2027-06-30 |
| What will Claude Managed Agents on Bedrock cost at GA? | No charge in preview; Anthropic charges $0.08 per session-hour on its own platform | GA notice | 2027-04-15 |
| Which Gemini 4 launch details are correct where sources conflict? | The research found a DataCamp post conflicting with the earnings call | Google primary pages | Next research cycle |
| Do independent benchmarks for Ergo hold or move over 90 days? | The Ergo scrutiny row | Artificial Analysis and OpenRouter | 2027-03-05 |
| Can anyone reproduce AWS's "more than 2x tokens per dollar" for Trainium3 against GB300? | Silicon claims; Trainium has no MLPerf result, and Ironwood has a training result but no inference result | An independent benchmark without vendor support | Next research cycle |
| Does Bedrock Gateway already support models hosted on other clouds, or only "next year"? | Conflict between the What's New page and keynote recaps | Gateway documentation | 2027-04-15 |
| Would a matched sample change the comparison? | The two ledgers were sampled differently (50 against 34 entries, different mixes) | A matched re-sample of 2023–26 keynote promises from both vendors. [INPUT: whether Cloud AI competitive intelligence wants this done] | Next research cycle |

## 9. Sources

1. Amazon EC2 Trn2 instances are generally available — AWS What's New, 2024-12-03. https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-ec2-trn2-instances-available
2. Announcing Amazon EC2 Trn3 UltraServers for faster, lower-cost generative AI training — AWS What's New, 2025-12-02. https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-ec2-trn3-ultraservers
3. Amazon Nova Premier, our most capable model for complex tasks and teacher for model distillation — AWS What's New, 2025-04-30. https://aws.amazon.com/about-aws/whats-new/2025/04/amazon-nova-premier-complex-tasks-model-distillation
4. Amazon Nova Sonic speech-to-speech model available in Amazon Bedrock — AWS What's New, 2025-04-08. https://aws.amazon.com/about-aws/whats-new/2025/04/amazon-nova-sonic-speech-to-speech-conversations-bedrock/
5. Introducing Amazon Nova 2 Omni in Preview — AWS What's New, 2025-12-02. https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-nova-2-omni-preview
6. Announcing Amazon EC2 Trn1 instances for high-performance, cost-effective deep learning training — AWS What's New, 2022-10-10. https://aws.amazon.com/about-aws/whats-new/2022/10/ec2-trn1-instances-high-performance-cost-effective-deep-learning-training/
7. Amazon partnership ($50B investment, ~2 GW Trainium, Bedrock stateful runtime) — OpenAI, 2026-02. https://openai.com/index/amazon-partnership/
8. Graviton5 CPU Benchmarks: 30% Geo Mean Improvement Over Graviton4 — Phoronix, accessed 2026-12-05. https://www.phoronix.com/review/aws-graviton5
9. Amazon Bedrock AgentCore is now generally available — AWS What's New, 2025-10-13. https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available
10. Amazon SageMaker Unified Studio is now generally available — AWS What's New, 2025-03-13. https://aws.amazon.com/about-aws/whats-new/2025/03/amazon-sagemaker-unified-studio-generally-available
11. Amazon Aurora DSQL is now generally available — AWS What's New, 2025-05-27. https://aws.amazon.com/about-aws/whats-new/2025/05/amazon-aurora-dsql-generally-available/
12. Amazon Rushes Out Latest AI Chip to Take On Nvidia, Google (headline/snippet only; paywalled, not bypassed) — Bloomberg, 2025-12-02. https://www.bloomberg.com/news/articles/2025-12-02/amazon-rushes-latest-ai-chip-to-market-to-take-on-nvidia-google
13. Amazon shifts AI strategy with new open-weights Ergo model and faster Trainium3SR system (fetch blocked 403; search snippet only) — GeekWire, 2026-12-01. https://geekwire.com/2026/amazon-shifts-ai-strategy-with-new-open-weights-ergo-model-and-faster-trainium3sr-system
14. Startups find Amazon's AI chips 'less competitive' than Nvidia GPUs, internal document shows (BI Japan translation of Business Insider report by Eugene Kim) — Business Insider Japan, 2025-11-10. https://www.businessinsider.jp/article/startups-amazon-ai-chips-less-competitive-nvidia-gpus-trainium-aws-2025-11/
15. 31 Announcements from Matt Garman's AWS re:Invent 2026 Keynote — Logicata, 2026-12-01. https://www.logicata.com/blog/31-announcements-aws-reinvent-2026-keynote/
16. AWS re:Invent 2026: Key announcements from Matt Garman's keynote — tbreak, 2026-12-01 (updated 2026-12-03). https://tbreak.com/aws-reinvent-2026-keynote-announcements-matt-garman/
17. AWS re:Invent 2026: All the news, updates, and announcements (live blog) — ITPro, 2026-12-02. https://www.itpro.com/it-infrastructure/live/aws-re-invent-2026-all-the-news-updates-and-announcements-from-the-day-one-keynote
18. AWS re:Invent 2026 day 3: Claude goes on-premises — iTWire, 2026-12-03. https://itwire.com/business-it-news/data/aws-re-invent-2026-day-3-claude-goes-on-premises-aurora-learns-to-branch-and-swami-sivasubramanian-says-agents-are-built-on-data
19. Transcript: AWS re:Invent 2026 CEO Keynote ft. Matt Garman and Sam Altman (unofficial) — The Singju Post, 2026-12-01. https://singjupost.com/transcript-aws-reinvent-2026-ceo-keynote-ft-matt-garman-sam-altman/
20. Claude Managed Agents for Amazon Bedrock is now available in preview (fetched 2026-12-05) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
21. Pricing (Claude Platform Docs; fetched 2026-12-05) — Anthropic, accessed 2026-12-05. https://platform.claude.com/docs/en/about-claude/pricing
22. Cloud TPU release notes — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/tpu/docs/release-notes
23. Announcing Ironwood TPUs General Availability and new Axion VMs — Google Cloud blog, 2025-11-06. https://cloud.google.com/blog/products/compute/ironwood-tpus-and-new-axion-based-vms-for-your-ai-workloads
24. Amazon Overhauls AI Strategy as Flagship Nova Models Wind Down (citing Business Insider and Reuters) — GuruFocus via Yahoo Finance, 2026-07-28. https://finance.yahoo.com/technology/ai/articles/amazon-overhauls-ai-strategy-flagship-174413868.html
25. Introducing Amazon EC2 Inf1 Instances, high performance and the lowest cost machine learning inference in the cloud — AWS What's New, 2019-12-03. https://aws.amazon.com/about-aws/whats-new/2019/12/introducing-amazon-ec2-inf1-instances-high-performance-and-the-lowest-cost-machine-learning-inference-in-the-cloud
26. Majority of Alexa now running on faster, more cost-effective Amazon EC2 Inf1 instances — AWS News Blog, 2020-11. https://aws.amazon.com/blogs/aws/majority-of-alexa-now-running-on-faster-more-cost-effective-amazon-ec2-inf1-instances/
27. Amazon Elastic Inference service has ended (archive research) — Classmethod DevelopersIO, 2024. https://dev.classmethod.jp/articles/amazon-elastic-inference-service-ended/
28. AWS announces Amazon EC2 Inf2 instances (Preview) — AWS What's New, 2022-11-29. https://aws.amazon.com/about-aws/whats-new/2022/11/aws-announces-amazon-ec2-inf2-instances-preview
29. Amazon EC2 Inf2 instances, optimized for generative AI, are now generally available — AWS What's New, 2023-04-13. https://aws.amazon.com/about-aws/whats-new/2023/04/amazon-ec2-inf2-instances-generative-ai-generally-available
30. AWS launches Trainium, its new custom ML training chip — TechCrunch, 2020-12-01. https://techcrunch.com/2020/12/01/aws-launches-trainium-its-new-custom-ml-training-chip
31. AWS introduces new Trn1 chips to speed up training of machine learning models — TechCrunch, 2021-11-30. https://techcrunch.com/2021/11/30/aws-introduces-new-trn1-chips-to-speed-up-training-of-machine-learning-models/
32. AWS Unveils Next Generation AWS-Designed Chips (Graviton4, Trainium2) — Amazon press release, 2023-11-28. https://press.aboutamazon.com/2023/11/aws-unveils-next-generation-aws-designed-chips
33. Amazon EC2 Capacity Blocks for ML is now available in several new regions — AWS What's New, 2025-02. https://aws.amazon.com/about-aws/whats-new/2025/02/amazon-ec2-capacity-blocks-ml-new-regions
34. Amazon (AMZN) Q1 2026 earnings call transcript — The Motley Fool, 2026-04-29. https://www.fool.com/earnings/call-transcripts/2026/04/29/amazon-amzn-q1-2026-earnings-call-transcript/
35. AWS Trainium2 Instances Now Generally Available (incl. 'first Trainium3-based instances are expected to be available in late 2025') — Amazon press release, 2024-12-03. https://press.aboutamazon.com/2024/12/aws-trainium2-instances-now-generally-available
36. AWS Trainium2 chips for building LLMs are now generally available, with Trainium3 coming in late 2025 — TechCrunch, 2024-12-03. https://techcrunch.com/2024/12/03/aws-trainium2-chips-for-building-llms-are-now-generally-available-with-trainium3-coming-in-late-2025
37. AWS Graviton4 CPU benchmarked against AMD and Intel processors — Tom's Hardware, 2024-07. https://www.tomshardware.com/pc-components/cpus/aws-graviton4-cpu-benchmarked-against-amd-and-intel-processors-faster-than-predecessors-and-more-cost-effective-than-incumbents
38. AWS debuts Graviton5 — SiliconANGLE, 2025-12-04. https://siliconangle.com/2025/12/04/aws-debuts-graviton5-powerful-efficient-custom-cpu-cloud-workloads/
39. AWS Graviton5: most powerful and efficient CPU (updated: M9g/M9gd GA) — About Amazon, 2025-12-04 (updated 2026-06-10). https://www.aboutamazon.com/news/aws/aws-graviton-5-cpu-amazon-ec2
40. AWS growth and AI demand: Q3 2026 earnings — About Amazon, 2026-10-30. https://www.aboutamazon.com/news/company-news/aws-growth-ai-demand-q3-2026-earnings
41. Announcing AWS Neuron SDK 2.27.0 (TorchNeuron private beta, vLLM on Trn3) — AWS What's New, 2025-12. https://aws.amazon.com/about-aws/whats-new/2025/12/announcing-aws-neuron-2-27
42. Native PyTorch (TorchNeuron) overview - public beta — AWS Neuron documentation, accessed 2026-12-05. https://awsdocs-neuron.readthedocs-hosted.com/en/latest/frameworks/torch/pytorch-native-overview.html
43. AWS activates Project Rainier: one of the world's largest AI compute clusters — About Amazon, 2025-10-29. https://www.aboutamazon.com/news/aws/aws-project-rainier-ai-trainium-chips-compute-cluster
44. AWS fires up Project Rainier, Trainium2 cluster for Anthropic — Constellation Research, 2025-10-29. https://www.constellationr.com/blog-news/insights/aws-fires-project-rainier-trainium2-cluster-anthropic
45. Expanding our use of Google Cloud TPUs and services — Anthropic, 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
46. Inside Amazon's struggle to crack Nvidia's AI chip dominance (syndicated Business Insider report; 0.5% adoption figure) — Entrepreneur / Business Insider, accessed 2026-12-05. https://www.entrepreneur.com/business-news/inside-amazons-struggle-to-crack-nvidias-ai-chip-dominance/474792
47. Amazon Bedrock is now generally available — AWS What's New, 2023-09-28. https://aws.amazon.com/about-aws/whats-new/2023/09/amazon-bedrock-generally-available/
48. Introducing Amazon Nova, a new generation of foundation models — Amazon press release, 2024-12-03. https://press.aboutamazon.com/2024/12/introducing-amazon-nova-a-new-generation-of-foundation-models
49. Model lifecycle (Legacy) - Amazon Bedrock — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html
50. Nova 2.5 Sonic model card (Amazon Bedrock User Guide) — AWS documentation, 2026-10-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html
51. Amazon Bedrock Model Catalog 2026 (third-party catalog noting Nova 2 Pro preview-only) — hidekazu-konishi.com, accessed 2026-12-05. https://hidekazu-konishi.com/entry/amazon_bedrock_model_catalog_2026.html
52. Amazon releases its first open-weight model, Ergo — TechCrunch, 2026-12-01. https://techcrunch.com/2026/12/01/amazon-releases-its-first-open-weight-model-ergo-to-protect-enterprise-exhaust/
53. Announcing Amazon Nova 2 foundation models now available in Amazon Bedrock — AWS What's New, 2025-12-02. https://aws.amazon.com/about-aws/whats-new/2025/12/nova-2-foundation-models-amazon-bedrock
54. AWS Announces Amazon Q to Reimagine the Future of Work — Amazon press release, 2023-11-28. https://press.aboutamazon.com/2023/11/aws-announces-amazon-q-to-reimagine-the-future-of-work
55. Amazon's Q has 'severe hallucinations' and leaks confidential data in public preview, employees warn — Platformer, 2023-12-01. https://platformer.news/amazons-q-has-severe-hallucinations
56. Amazon Q Business, now generally available, helps boost workforce productivity with generative AI (body not retrievable by fetch) — AWS News Blog, 2024-04-30. https://aws.amazon.com/blogs/aws/amazon-q-business-now-generally-available-helps-boost-workforce-productivity-with-generative-ai/
57. AWS Service Availability Updates (June 2026) — AWS What's New, 2026-06-30. https://aws.amazon.com/about-aws/whats-new/2026/06/aws-service-availability/
58. Amazon Q Business availability change (migration to Amazon Quick) — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qbusiness-availability-change.html
59. AWS announces general availability of Amazon Q Developer — AWS What's New, 2024-04-30. https://aws.amazon.com/about-aws/whats-new/2024/04/amazon-q-developer-generally-available/
60. Amazon Q Developer IDE plugins end of support — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html
61. Amazon Q Developer end of support announcement (body not retrievable; dates via ITmedia and AWS Japan blog) — AWS DevOps Blog, 2026-04-30. https://aws.amazon.com/blogs/devops/amazon-q-developer-end-of-support-announcement/
62. AWS announces end of support for Amazon Q Developer; migration to Kiro — ITmedia @IT, 2026-07-03. https://atmarkit.itmedia.co.jp/ait/articles/2607/03/news056.html
63. AWS launches Kiro general availability with team features and CLI support — SiliconANGLE, 2025-11-17. https://siliconangle.com/2025/11/17/aws-launches-kiro-general-availability-team-features-cli-support/
64. Kiro is generally available: Build with your team in the IDE and terminal — Kiro (AWS), 2025-11-17. https://kiro.dev/blog/general-availability/
65. AWS pricing for Kiro dev tool dubbed 'a wallet-wrecking tragedy' — The Register, 2025-08-18. https://www.theregister.com/2025/08/18/aws_updated_kiro_pricing/
66. Reimagine business intelligence: Amazon QuickSight evolves to Amazon Quick Suite (body not retrievable) — AWS Japan Blog, 2025-10. https://aws.amazon.com/jp/blogs/news/reimagine-business-intelligence-amazon-quicksight-evolves-to-amazon-quick-suite
67. AWS re:Invent 2024: Innovating and Integrating to Meet AI's Moment ('tens of thousands' of Bedrock customers) — TBR, 2024-12. https://tbri.com/special-reports/aws-reinvent-2024-innovating-and-integrating-to-meet-ais-moment/
68. New cost controls and smart routing in Amazon Bedrock — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs
69. OpenAI models on Amazon Bedrock — About Amazon, 2026-04-28 (updated 2026-09-08). https://www.aboutamazon.com/news/aws/bedrock-openai-models
70. OpenAI GPT-5.6 Sol, Terra, and Luna now generally available on Amazon Bedrock — AWS What's New, 2026-07-09. https://aws.amazon.com/about-aws/whats-new/2026/07/openai-gpt-sol-terra/
71. OpenAI GPT-6.2 Astra and GPT-6.2 Sol are now generally available on Amazon Bedrock — AWS What's New, 2026-11-17. https://aws.amazon.com/about-aws/whats-new/2026/11/openai-gpt-6-2-astra-sol-amazon-bedrock/
72. Amazon invests $50 billion in OpenAI — Tom's Hardware, 2026-02. https://www.tomshardware.com/tech-industry/amazon-invests-50-billion-in-openai
73. Custom Model Import for Amazon Bedrock (preview) — AWS What's New, 2024-04. https://aws.amazon.com/about-aws/whats-new/2024/04/custom-model-import-amazon-bedrock
74. Amazon Bedrock Custom Model Import now generally available — AWS What's New, 2024-10-21. https://aws.amazon.com/about-aws/whats-new/2024/10/amazon-bedrock-custom-model-import
75. Use Custom model import to import a customized open-source model into Amazon Bedrock — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html
76. Amazon Bedrock Model Distillation is now available in preview — AWS What's New, 2024-12-03. https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-bedrock-model-distillation-preview
77. Amazon Bedrock Model Distillation is now generally available — AWS What's New, 2025-05-01. https://aws.amazon.com/about-aws/whats-new/2025/05/amazon-bedrock-model-distillation-generally-available
78. Model lifecycle - Amazon Bedrock (models launched on/after 2026-09-07) — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html
79. Amazon Ergo-1.0 model card (Amazon Bedrock User Guide) — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
80. Amazon Bedrock AgentCore FAQs (A2A 'broader support coming soon') — AWS, accessed 2026-12-05. https://aws.amazon.com/bedrock/agentcore/faqs/
81. AWS WAF announces automated discovery and protection for LLM, MCP, and A2A endpoints — AWS What's New, 2026-11-23. https://aws.amazon.com/about-aws/whats-new/2026/11/waf-ai-endpoint-discovery-protection/
82. Enable generative AI applications to complete tasks in just a few clicks (Agents for Amazon Bedrock preview) — AWS What's New, 2023-07. https://aws.amazon.com/about-aws/whats-new/2023/07/enable-generative-ai-applications-complete-tasks
83. Boost generative AI application development with Agents for Amazon Bedrock — AWS What's New, 2023-11-28. https://aws.amazon.com/about-aws/whats-new/2023/11/boost-generative-ai-development-agents-bedrock
84. Amazon Bedrock now supports multi-agent collaboration (preview) — AWS What's New, 2024-12-03. https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-bedrock-multi-agent-collaboration
85. Amazon Bedrock now supports multi-agent collaboration (GA) — AWS What's New, 2025-03-10. https://aws.amazon.com/about-aws/whats-new/2025/03/amazon-bedrock-multi-agent-collaboration
86. Amazon Bedrock Agents Classic maintenance mode — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html
87. AWS goes full speed ahead on the AI agent train (AgentCore preview) — The Register, 2025-07-17. https://www.theregister.com/2025/07/17/aws_agentcore_ai/
88. Amazon Bedrock AgentCore now available in four additional AWS Regions — AWS What's New, 2026-06/07. https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-bedrock-agentcore-four-additional-regions/
89. Amazon Bedrock AgentCore supported Regions — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html
90. Amazon previews 3 AI agents, including Kiro that can code on its own for days — TechCrunch, 2025-12-02. https://techcrunch.com/2025/12/02/amazon-previews-3-ai-agents-including-kiro-that-can-code-on-its-own-for-days/
91. AWS frontier agents (product page) — AWS, accessed 2026-12-05. https://aws.amazon.com/ai/frontier-agents
92. AWS Ops Agent (formerly AWS DevOps Agent) supports constellations — AWS What's New, 2026-12-02. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-ops-agent-constellations/
93. AWS Continuum now provides end-to-end security for AI agents and software at machine speed — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-continuum-end-to-end-security-ai-agents
94. Introducing the next version of Amazon Aurora Serverless in preview — AWS What's New, 2020-12-01. https://aws.amazon.com/about-aws/whats-new/2020/12/introducing-the-next-version-of-amazon-aurora-serverless-in-preview/
95. Amazon Aurora Serverless v2 is generally available — AWS What's New, 2022-04-21. https://aws.amazon.com/about-aws/whats-new/2022/04/amazon-aurora-serverless-v2
96. Amazon Aurora Serverless v2 supports scaling to zero capacity — AWS What's New, 2024-11-20. https://aws.amazon.com/about-aws/whats-new/2024/11/amazon-aurora-serverless-v2-scaling-zero-capacity
97. Announcing lower data warehouse base capacity configuration for Amazon Redshift Serverless (8 RPU) — AWS What's New, 2023-03. https://aws.amazon.com/about-aws/whats-new/2023/03/lower-data-warehouse-base-capacity-configuration-amazon-redshift-serverless
98. Amazon Redshift Serverless now supports 4 RPU Minimum Capacity Option — AWS What's New, 2025-06-30. https://aws.amazon.com/about-aws/whats-new/2025/06/amazon-redshift-serverless-4-rpu-capacity-option
99. Amazon Redshift Serverless now offers 4-RPU Minimum Capacity in 7 additional AWS Regions — AWS What's New, 2026-05. https://aws.amazon.com/about-aws/whats-new/2026/05/amazon-redshift-serverless-4-rpu-seven-regions
100. AWS announces OpenSearch Serverless (minimum-capacity criticism) — InfoQ, 2022-12. https://www.infoq.com/news/2022/12/aws-opensearch-serverless
101. Amazon OpenSearch Serverless slashes entry cost in half for all collection types — AWS What's New, 2024-06. https://aws.amazon.com/about-aws/whats-new/2024/06/amazon-opensearch-serverless-entry-cost-half-collection-types
102. The next generation of Amazon OpenSearch Serverless is now generally available — AWS What's New, 2026-05-28. https://aws.amazon.com/about-aws/whats-new/2026/05/amazon-opensearch-serverless-next-generation-generally-available/
103. Amazon takes a step towards a zero-ETL future with two announcements at re:Invent — TechCrunch, 2022-11-29. https://techcrunch.com/2022/11/29/amazon-takes-a-step-towards-a-zero-etl-future-with-two-announcements-at-reinvent
104. AWS announces general availability of Amazon Aurora MySQL zero-ETL integration with Amazon Redshift — AWS What's New, 2023-11-07. https://aws.amazon.com/about-aws/whats-new/2023/11/aws-general-availability-amazon-aurora-mysql-zero-etl-integration-redshift/
105. Amazon RDS for MySQL zero-ETL integration with Amazon Redshift is now generally available — AWS What's New, 2024-09-12. https://aws.amazon.com/about-aws/whats-new/2024/09/amazon-rds-mysql-zero-etl-integration-redshift-generally-available
106. Considerations when using zero-ETL integrations with Amazon Redshift — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/redshift/latest/mgmt/zero-etl.reqs-lims.html
107. Zero-ETL integrations - AWS Glue — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/glue/latest/dg/zero-etl-using.html
108. Introducing the next generation of Amazon SageMaker — AWS What's New, 2024-12-03. https://aws.amazon.com/about-aws/whats-new/2024/12/next-generation-amazon-sagemaker
109. Amazon CodeCatalyst product page (closed to new customers 11/7/2025) — AWS, accessed 2026-12-05. https://aws.amazon.com/codecatalyst/
110. AWS Service Availability Updates (October 2025) — AWS What's New, 2025-10-07. https://aws.amazon.com/about-aws/whats-new/2025/10/aws-service-availability
111. AWS service end-of-life / new-customer closure summary announced 2025-10-07 — Classmethod DevelopersIO, 2025-10-07. https://dev.classmethod.jp/articles/aws-service-lifecycle-summary-20251007/
112. Jeff Barr statement on services closed to new customers (S3 Select, CloudSearch, Cloud9, SimpleDB, Forecast, Data Pipeline, CodeCommit) — Simon Willison's blog (quoting Jeff Barr), 2024-07-31. https://simonwillison.net/2024/Jul/31/jeff-barr/
113. AWS discontinues services without announcement — InfoQ, 2024-08. https://www.infoq.com/news/2024/08/aws-discontinue-services/
114. AWS CodeCommit, Cloud9 closure communication critiqued — TechTarget, 2024-08. https://www.techtarget.com/searchsoftwarequality/news/366599773/AWS-CodeCommit-Cloud9-closure-communication-critiqued
115. What is AWS Cloud9? (notice: no longer available to new customers) — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/cloud9/latest/user-guide/welcome.html
116. AWS CodeCommit returns to general availability — AWS DevOps Blog, 2025-11-24. https://aws.amazon.com/blogs/devops/aws-codecommit-returns-to-general-availability
117. Praise Amazon for raising this service from the dead — The Register, 2025-11-24. https://www.theregister.com/2025/11/24/praise_amazon_for_reviving_codecommit_corey_quinn/
118. Announcing up to 45% price reduction for Amazon EC2 NVIDIA GPU-accelerated instances — AWS What's New, 2025-06-05. https://aws.amazon.com/about-aws/whats-new/2025/06/pricing-usage-model-ec2-instances-nvidia-gpus/
119. Amazon EKS Auto Mode — AWS What's New, 2024-12-01. https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-eks-auto-mode/
120. Introducing AI agents and tools in AWS Marketplace — AWS What's New, 2025-07-16. https://aws.amazon.com/about-aws/whats-new/2025/07/ai-agents-tools-aws-marketplace
121. AWS Unveils AI Agent Marketplace as 'One-Stop Shop' for Enterprise Deployment — PYMNTS, 2025-07. https://www.pymnts.com/artificial-intelligence-2/2025/aws-unveils-ai-agent-marketplace-as-one-stop-shop-for-enterprise-deployment/
122. OpenAI and Amazon Announce Strategic Partnership — Business Wire, 2026-02-27. https://www.businesswire.com/news/home/20260227557827/en/OpenAI-and-Amazon-Announce-Strategic-Partnership
123. AWS and OpenAI partner to help enterprises secure, build, and scale AI — About Amazon, 2026-12-01 (updated 2026-12-02). https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai
124. OpenAI and AWS expand partnership at re:Invent — OpenAI, 2026-12-01. https://openai.com/index/openai-aws-reinvent-2026/
125. Amazon echoes rival Microsoft, says it can't keep up with AI demand — Business Standard (Bloomberg), 2025-02-07. https://www.business-standard.com/technology/tech-news/amazon-echoes-rival-microsoft-says-it-can-t-keep-up-with-ai-demand-125020700097_1.html
126. Amazon can't build AI capacity fast enough, throws another $200B at the problem — The Register, 2026-02-06. https://www.theregister.com/2026/02/06/amazon_earnings_q4_2025/
127. Claude Sonnet 5.5 model card (Amazon Bedrock User Guide) — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-5.html
128. Claude Opus 5.5 model card (Amazon Bedrock User Guide) — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-5.html
129. Inference profiles with limited model selection (Amazon Bedrock User Guide) — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-limited-model-selection.html
130. AWS to discontinue Amazon QLDB — InfoQ, 2024-07. https://www.infoq.com/news/2024/07/aws-kill-qldb
131. What Is AWS App Mesh? (end-of-support notice) — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/app-mesh/latest/userguide/what-is-app-mesh.html
132. AWS service changes (May 2025) — AWS What's New, 2025-05-20. https://aws.amazon.com/about-aws/whats-new/2025/05/aws-service-changes
133. Amazon Pinpoint end of support — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/pinpoint/latest/userguide/migrate.html
134. AWS Lifecycle Changes (Maintenance / Sunset / Full Shutdown definitions) — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/general/latest/gr/service-lifecycle.html
135. Amazon Bedrock pricing — AWS, accessed 2026-12-05. https://aws.amazon.com/bedrock/pricing/
136. Amazon Ergo open weight foundation model on Amazon Bedrock — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ergo-open-weight-foundation-model-amazon-bedrock/
137. AWS Context is now generally available — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/
138. AWS Greenlight (Preview) — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview
139. Quick Docs (Preview) — AWS What's New, 2026-11-29. https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-docs-preview/
140. Muted response speaks volumes as AWS scraps low-code Honeycode — DevClass, 2023-08-30. https://www.devclass.com/development/2023/08/30/muted-response-speaks-volumes-as-aws-scraps-low-code-honeycode/1631004
141. Update on support for Amazon Chime — AWS Messaging Blog, 2025-02. https://aws.amazon.com/blogs/messaging-and-targeting/update-on-support-for-amazon-chime
142. AWS IoT Events end of support — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/iotevents/latest/developerguide/iotevents-end-of-support.html
143. Amazon Lookout for Vision FAQs (end of support 2025-10-31) — AWS, accessed 2026-12-05. https://aws.amazon.com/lookout-for-vision/faqs
144. AWS IoT Analytics end of support — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/iotanalytics/latest/userguide/iotanalytics-end-of-support.html
145. Introducing Amazon Ergo — About Amazon, 2026-12-01. https://www.aboutamazon.com/amazon-ergo
146. Amazon unveils Trainium3SR, a faster AI inference chip, plus new Trainium, Graviton, and Nitro advancements — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
147. Amazon Ergo 1.0 Review: Benchmarks, Pricing and Our Tests vs Claude Opus 5.5 — AI/ML API blog (reseller), 2026-12-01 (updated 2026-12-03). https://aimlapi.com/blog/amazon-ergo-review
148. Amazon Ergo: A fast, cost-effective open-weights model (discussion thread) — Hacker News, 2026-12-01. https://news.ycombinator.com/item?id=50718402
149. Analysis: Amazon Trainium3SR Brings Fast Decode In-House, Months After Cerebras Deal — i10x, 2026-12-02. https://i10x.ai/news/analysis-amazon-trainium3sr-sram-decode-chip-cerebras
150. AWS Trainium4 re:Invent update: what the figures mean — Neoteo, accessed 2026-12-05. https://www.neoteo.com/en/awss-trainium4-figures-vary-by-precision-format
151. AWS Trainium product page — AWS, accessed 2026-12-05. https://aws.amazon.com/ai/machine-learning/trainium/
152. Amazon Ergo model page — Artificial Analysis, accessed 2026-12-05. https://artificialanalysis.ai/models/amazon-ergo
153. AWS Greenlight lets organizations trust AI agents with their most complex work — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents
154. AWS presents a new way to rein in rogue agents — The Register, 2026-12-01. https://www.theregister.com/ai-and-ml/2026/12/01/aws-presents-a-new-way-to-rein-in-rogue-agents/5313531
155. Amazon Bedrock Gateway and smart routing are now available in gated preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/
156. Amazon Athena powered by DuckDB, now available in preview — AWS What's New, 2026-12-01. https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-athena-now-powered-by-duckdb
157. AWS goes all in on DuckDB to power analytics for the agentic era — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/amazon-athena-duckdb-faster-analytics-queries
158. AWS Context now generally available with free graph creation — About Amazon, 2026-12-01. https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation
159. AWS and Anthropic extend partnership to help even more organizations expand their use of AI — About Amazon, 2026-12-02. https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents
160. New ways to build with Claude on AWS — Anthropic, 2026-12-02. https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws
161. AWS is making Anthropic Claude available on-premises for the first time — TechCrunch, 2026-12-02. https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/
162. AWS re:Invent 2026 wrap: AI agents get a home, a budget, a rulebook and a security guard — iTWire, 2026-12-04. https://itwire.com/business-it-news/data/aws-re-invent-2026-wrap-ai-agents-get-a-home-a-budget-a-rulebook-and-a-security-guard
163. Document history for the Amazon Bedrock User Guide — AWS documentation, accessed 2026-12-05. https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html
164. AWS Quick's new AI-native productivity tools transform how work gets done — About Amazon, 2026-11-30. https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work
165. Amazon wants you to forget it killed its last office suite so you will try its new office suite — The Register, 2026-11-30. https://www.theregister.com/saas/2026/11/30/amazon-wants-you-to-forget-it-killed-its-last-office-suite-so-youll-try-its-new-office-suite/5313451
166. AWS Challenger: Trainium3 Inference and Microarchitecture Deep Dive (public portion) — SemiAnalysis, 2026-11-27. https://newsletter.semianalysis.com/p/trainium3-inferencex
167. Google goes all in on Gemini and launches $20 paid tier for Gemini Ultra — TechCrunch, 2024-02-08. https://techcrunch.com/2024/02/08/google-goes-all-in-on-gemini-and-launches-20-paid-tier-for-gemini-ultra/
168. Bard becomes Gemini: Try Ultra 1.0 and a new mobile app today — Google, 2024-02-08. https://blog.google/products/gemini/bard-gemini-advanced-app/
169. Google's best Gemini demo was faked — TechCrunch, 2023-12-07. https://techcrunch.com/2023/12/07/googles-best-gemini-demo-was-faked/
170. Google faces controversy over edited Gemini AI demo video — CNBC, 2023-12-08. https://www.cnbc.com/2023/12/08/google-faces-controversy-over-edited-gemini-ai-demo-video.html
171. Gemini benchmark analysis — IEEE Spectrum, 2023-12. https://spectrum.ieee.org/amp/google-gemini-2666582939
172. Introducing Gemini 2.0: our new AI model for the agentic era — Google, 2024-12-11. https://blog.google/technology/google-deepmind/google-gemini-ai-update-december-2024/
173. The next chapter of the Gemini era for developers — Google Developers Blog, 2024-12-11. https://developers.googleblog.com/en/the-next-chapter-of-the-gemini-era-for-developers/
174. Model versions and lifecycle (Gemini on Vertex AI) — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
175. Gemini image generation got it wrong. We'll do better. — Google, 2024-02-23. https://blog.google/products/gemini/gemini-image-generation-issue/
176. Gemini update, August 2024 — Google, 2024-08-28. https://blog.google/products/gemini/google-gemini-update-august-2024/
177. Gemini 3 Pro: everything you need to know — Artificial Analysis, 2025-11-18. https://artificialanalysis.ai/articles/gemini-3-pro-everything-you-need-to-know
178. Google's Gemini 3 becomes top AI model on all major LMArena leaderboards — OfficeChai, Nov 2025 (secondary; M). https://officechai.com/ai/googles-gemini-3-becomes-top-ai-model-on-all-major-lmarena-leaderboards
179. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
180. 2026 Q2 Earnings Call transcript — Alphabet, 2026-07-22. https://s206.q4cdn.com/479360582/files/doc_events/2026/Jul/22/2026_Q2_Earnings_Transcript.pdf
181. Gemini 3.1 Pro (Vertex AI model page) — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/3-1-pro
182. 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
183. Gemini 4 Neon — Google Cloud documentation, 2026-12-04 (last updated). https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
184. Models (Gemini API) — Google, accessed 2026-12-05. https://aistudio.google.com/docs/models
185. Q3 2024 earnings call remarks — Google, 2024-10-29. https://blog.google/inside-google/message-ceo/alphabet-earnings-q3-2024/
186. Cloud Next '26: Momentum and innovation at Google scale — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/
187. Duet AI for Google Workspace now generally available — Google Workspace blog, 2023-08-29. https://workspace.google.com/blog/product-announcements/duet-ai-in-workspace-now-available
188. Google Workspace: Duet AI becomes Gemini — 9to5Google, 2024-02-21. https://9to5google.com/2024/02/21/google-workspace-gemini/
189. Google Workspace price increase 2025 — 9to5Google, 2025-01-15. https://9to5google.com/2025/01/15/google-workspace-price-increase-2025/
190. Google couldn't sell AI for Workspace, so it upped the price and bundled it — PCWorld, 2025-01-15. https://www.pcworld.com/article/2578255/google-couldnt-sell-ai-for-workspace-so-it-upped-the-price-and-bundled.html
191. Gemini 2.5: Updates to our family of thinking models — Google Developers Blog, 2025-06-17. https://developers.googleblog.com/en/gemini-2-5-thinking-model-updates/
192. Looker: the next evolution of business intelligence (Data Studio is now Looker Studio) — Google Cloud blog, 2022-10-11. https://cloud.google.com/blog/products/data-analytics/looker-next-evolution-business-intelligence-data-studio
193. Google Agentspace — 9to5Google, 2024-12-13. https://9to5google.com/2024/12/13/google-agentspace/
194. Google Agentspace is generally available — Classmethod, 2025-08-04. https://dev.classmethod.jp/articles/google-agentspace-is-generally-available/
195. Google launches Gemini Enterprise — 9to5Google, 2025-10-09. https://9to5google.com/2025/10/09/google-gemini-enterprise/
196. Gemini for business — Google Cloud, accessed 2026-12-05. https://cloud.google.com/gemini
197. Generative AI on Vertex AI release notes — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes
198. Gemini Enterprise Agent Platform (Agent Builder) release notes — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/agent-builder/release-notes
199. Gemini Enterprise Agent Platform release notes — Google Cloud documentation, accessed 2026-12-05. https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
200. A2A Protocol Surpasses 150 Organizations… — Linux Foundation, 2026-04-09. https://linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year
201. Google Cloud donates A2A to Linux Foundation — Google Developers Blog, 2025-06. https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/
202. What happened to A2A Protocol? — Credal, 2026-03-06 (updated Nov 2026). https://credal.ai/blog/what-happened-to-a2a-protocol
203. Announcing official MCP support for Google services — Google Cloud blog, 2025-12-10. https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services
204. Google Cloud MCP servers release notes — Google Cloud, accessed via search 2026-12-05. https://docs.cloud.google.com/mcp/release-notes
205. Google-backed agentic A2A protocol gets a new home — Axios, 2026-08-17. https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards
206. Run Gemini and AI on-prem with Google Distributed Cloud — Google Cloud blog, 2025-04-09. https://cloud.google.com/blog/products/ai-machine-learning/run-gemini-and-ai-on-prem-with-google-distributed-cloud
207. Gemini is now available anywhere — Google Cloud blog, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
208. Gemini Live camera and screen sharing free — 9to5Google, 2025-04-16. https://9to5google.com/2025/04/16/gemini-live-camera-free/
209. Gemini Live camera & screen sharing widely available — 9to5Google, 2025-05-30. https://9to5google.com/2025/05/30/gemini-live-camera-screen-wide/
210. Google wants to sell those Project Astra AR glasses some day, but it won't be today — TechCrunch, 2024-12-12. https://techcrunch.com/2024/12/12/google-wants-to-sell-those-project-astra-ar-glasses-some-day-but-it-wont-be-today
211. Android XR glasses pre-order — 9to5Google, 2026-11-05. https://9to5google.com/2026/11/05/android-xr-glasses-pre-order/
212. Samsung Android XR smart glass pre-order — Android Authority, Nov 2026. https://androidauthority.com/samsung-android-xr-smart-glass-pre-order-3734248
213. Google rolls out Project Mariner, its web-browsing AI agent — TechCrunch, 2025-05-20. https://techcrunch.com/2025/05/20/google-rolls-out-project-mariner-its-web-browsing-ai-agent/
214. Google quietly shuts down its browser AI agent, Project Mariner — Gigazine, 2026-05-07. https://gigazine.net/gsc_news/en/20260507-google-shuts-down-project-mariner
215. Jules is now available — Google, 2025-08-06. https://blog.google/technology/google-labs/jules-now-available/
216. Introducing Trillium, sixth-generation TPUs — Google Cloud blog, 2024-05-15. https://cloud.google.com/blog/products/compute/introducing-trillium-6th-gen-tpus
217. Ironwood: The first Google TPU for the age of inference — Google, 2025-04-09. https://blog.google/products/google-cloud/ironwood-tpu-age-of-inference/
218. TPU regions and zones — Google Cloud documentation, 2026-12-02 (last updated). https://docs.cloud.google.com/tpu/docs/regions-zones
219. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
220. Cloud TPU pricing — Google Cloud, accessed 2026-12-05. https://cloud.google.com/tpu/pricing
221. Google Marks First 4-TPU Year with 8tx and 8i Max — TrendForce, 2026-11-10. https://www.trendforce.com/news/2026/11/10/news-google-marks-first-ever-4-tpu-year-with-8tx-and-8i-max-as-8i-max-doubles-hbm-bandwidth-to-tackle-memory-wall/
222. 2026 Q1 Earnings Call transcript — Alphabet, 2026-04-29. https://s206.q4cdn.com/479360582/files/doc_events/2026/Apr/29/2026_Q1_Earnings_Transcript.pdf
223. Standard PayGo / dynamic shared quota — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota
224. High 429 error rates with Gemini 2.0 Flash on Vertex AI — Google Developer forums, 2025-07-03. https://discuss.google.dev/t/high-429-error-rates-with-gemini-2-0-flash-on-vertex-ai/193339
225. Google Vertex not suitable for small production workloads in practice? Error 429 — Google Developer forums, 2026-02-19. https://discuss.google.dev/t/google-vertex-not-suitable-for-small-production-workloads-in-practice-error-429-resources-exhausted/332643
226. Free tier for Gemini 2.5 Pro suddenly unavailable – is this permanent — Google AI Developers Forum, 2025-12-08. https://discuss.ai.google.dev/t/free-tier-for-gemini-2-5-pro-suddenly-unavailable-is-this-permanent/111336
227. Data residency (Generative AI on Vertex AI) — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
228. Google agreement to acquire Wiz — Google, 2025-03-18. https://blog.google/inside-google/company-announcements/google-agreement-acquire-wiz/
229. Google completes acquisition of Wiz — Google Cloud blog, 2026-03-11. https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz
230. Google completes $32B acquisition of Wiz — TechCrunch, 2026-03-11. https://techcrunch.com/2026/03/11/google-completes-32b-acquisition-of-wiz/
231. Google introduces GKE Enterprise — TechCrunch, 2023-08-29. https://techcrunch.com/2023/08/29/google-introduces-gke-enterprise-to-help-companies-manage-complex-kubernetes-environments/
232. GKE Enterprise is now generally available (with Sep 2025 editor's note) — Google Cloud blog, 2023. https://cloud.google.com/blog/products/containers-kubernetes/gke-enterprise-is-now-ga/
233. GKE on AWS deprecation announcement — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/kubernetes-engine/multi-cloud/docs/aws/deprecations/deprecation-announcement
234. Introducing Looker Modeler — Google Cloud blog, 2023-03-29. https://cloud.google.com/blog/products/data-analytics/introducing-looker-modeler
235. Google Cloud will shutter its IoT Core service next year — TechCrunch, 2022-08-17. https://techcrunch.com/2022/08/17/google-cloud-will-shutter-its-iot-core-service-next-year/
236. Vertex AI deprecations — Google Cloud, accessed 2026-12-05. https://docs.cloud.google.com/vertex-ai/docs/deprecations
237. PaLM API deprecation — Google AI for Developers, accessed 2026-12-05. https://ai.google.dev/palm_docs/deprecation
238. Vertex AI legacy models — Google Cloud, accessed 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/docs/legacy/legacy-models
239. Urgent feedback… serious breach of developer trust and stability — Google AI Developers Forum, May 2025. https://discuss.ai.google.dev/t/urgent-feedback-call-for-correction-a-serious-breach-of-developer-trust-and-stability-update-google-formally-responds-8-days-later/82399
240. Update turns Google Gemini into a prude, breaking apps for trauma survivors — The Register, 2025-05-08. https://www.theregister.com/2025/05/08/google_gemini_update_prevents_disabling/
241. Gemini Code Assist sunset — Google Cloud documentation, 2026-12-03 (last updated). https://docs.cloud.google.com/gemini/docs/codeassist/sunset
242. Gemini Enterprise release notes — Google Cloud documentation, accessed 2026-12-05. https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
243. Agent Platform Pricing (Google models) — Google Cloud, accessed 2026-12-05. https://cloud.google.com/vertex-ai/generative-ai/pricing
244. Gemini Developer API pricing — Google, accessed 2026-12-05. https://aistudio.google.com/docs/pricing
245. Amazon EC2 instance types by Region — AWS docs, accessed 2026-12-05. https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-regions.html
246. Amazon EC2 Capacity Blocks for ML pricing — AWS, accessed 2026-12-05. https://aws.amazon.com/ec2/capacityblocks/pricing/
247. TPU7x (Ironwood) — Google Cloud docs, accessed 2026-12-05. https://docs.cloud.google.com/tpu/docs/tpu7x
