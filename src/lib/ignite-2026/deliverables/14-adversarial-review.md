# Adversarial review and six direct answers

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Summary

Four independent reviewers critiqued every document in this study before it was finalized. Each took a deliberately hostile perspective:

- **A Microsoft CEO:** where is Google's analysis strategically naive?
- **A Microsoft principal engineer:** where are the technical comparisons misleading?
- **An enterprise CIO:** where does Google's argument ignore practical customer realities?
- **An independent investor:** where is Google confusing technological superiority with commercial superiority?

They raised 82 findings: 6 Critical (each changed a main conclusion), 52 Major (each changed a rating, number, priority or recommendation) and 24 Minor. The research appendix's own quality check added 17 items, and the lead found one unsourced figure. Every finding was accepted in substance. A few were applied in modified form, and those are listed below. The corrections were made across all documents before publication.

The core diagnosis survived. Google cannot displace Microsoft 365 in large enterprise-agreement estates and should not try. Microsoft's advantages there are distribution, contract and identity, not technology. Google's real openings are where AI resets the stack. Five things did not survive as first written:

- Google's one claimed silicon lead, which is over Azure's GB200 fleet, not over NVIDIA's current generation;
- the framing of who is winning commercially;
- the knowledge-work offensive against Microsoft 365, including one of the five bets;
- "price transparency" as Google's headline contrast;
- several like-for-like comparisons, including suite prices, the APAC in-country test and the workload cost ratios.

This document records what changed, then gives the explicit items and the six direct answers the mandate requires.

## How the review was run

- **Independence.** Each reviewer worked alone from the same brief. They read the mandate, the study conventions, all deliverables, the workload workbook, the nine research briefs and the re:Invent study's corrected evidence on Google. They checked claims against the evidence, not against the drafts' own reasoning.
- **What they hunted for.** Weak arguments, cherry-picked evidence, unsupported assumptions, confirmation bias toward Google, false parity, symmetry violations, wrong evidence labels and numbers that disagreed across documents. They also looked for the opposite error: places where the study was unfair to Google or overstated Microsoft. Several findings are of that kind.
- **Arithmetic checks.** The engineer recomputed the training workload (W7A) and the batch, seat and AI-only cases from the workbook's inputs. The arithmetic held. The problems were in how the comparisons were set up.
- **New evidence.** Reviewers fetched two primary pages to settle disputed facts: GitHub's list of models supported in GitHub Copilot [11] and the Microsoft for Startups page [12]. The lead re-checked the GitHub page before the correction was applied. Both are cited where used.

| Perspective | Findings | Critical | Major | Minor |
|---|---|---|---|---|
| Microsoft CEO | 20 | 1 | 14 | 5 |
| Microsoft principal engineer | 25 | 1 | 14 | 10 |
| Enterprise CIO | 20 | 2 | 13 | 5 |
| Independent investor | 17 | 2 | 11 | 4 |
| Total | 82 | 6 | 52 | 24 |

## What the review changed

| Topic | First draft | After review | Findings |
|---|---|---|---|
| Silicon | "A measured training-efficiency lead" over Microsoft on MLPerf, rated Medium to Durable | In MLPerf Training v6.1, NVIDIA's own GB300 system used about 235.5 accelerator-hours on the same benchmark against Ironwood's 232.1. Ironwood is at parity with NVIDIA's current generation and about 42% more efficient than Azure's GB200 submission. The lead over Azure is Transient to Medium, and it narrows as Azure deploys GB300. Every DeepSeek-V3 result used FP8, so precision does not explain the gap [1] | MSFT-PE-01, MSFT-PE-03, INV-08 |
| Who is winning | Google's advantages are "mostly technology"; Microsoft's strategy "is working commercially" on Azure's growth | Google's clearest lead is commercial, in infrastructure: Google Cloud grew 103% to $30.7B in Q3 2026, its operating margin rose from 23.7% to 36.2%, and its cloud share rose from 13% to 16% while Microsoft's slipped from 20% to 19% between Q3 2025 and Q3 2026 [2][14][15]. Google is losing the model and seat contests: its share of enterprise API spend fell from 21% to 9% [5], and at the last paired date Microsoft reported 15M paid Copilot seats against Google's 8M+ paid Gemini Enterprise seats [4][6] | INV-02, INV-13, CEO-14 |
| What fixes the model contest | A Gemini lead on agentic work, measured by Artificial Analysis position | Gemini 3 Pro led Artificial Analysis at its November 2025 launch, and Google's API spend share still fell. The foundation move and P0-6 are now measured by spend share, paid seats and Agent Platform revenue by model family, with Pro-tier models GA on SLA terms within 30 days of launch | INV-01, CEO-08 |
| Gemini in Microsoft's surfaces | "This study found no Gemini model" in Copilot | Gemini 3.8 Flash and Gemini 4 Neon, Hydrogen, Carbon and Argon are listed GA in GitHub Copilot [11]. Microsoft already earns seat and credit revenue when developers use Gemini. Gemini is absent from Foundry and Microsoft 365 Copilot | CEO-07, CEO-19 |
| MS-BET-1: Gemini as the agent layer over Microsoft 365 | Ranked bet 3; defensibility M; Google captures "about $80 of $100" | A gated P1 option. Microsoft can answer cheaply: an enterprise-agreement discount, the Copilot Chat already in every seat, or uniform pricing of access to Microsoft 365 context. For enterprise targets the Google seat costs the same as Copilot ($30 against $30) [9][10]. The "$80" is a ceiling at Microsoft's price structure, gross of Anthropic's share. In regulated estates the gate also includes third-party-risk review, retention and eDiscovery of Gemini interactions, audit export and a Gemini Enterprise SLA | CEO-01, CEO-02, CIO-01, CIO-03, INV-05, INV-06 |
| The open seat pool | "About 94% of Microsoft 365 seats have no Copilot" | About 94% have no *paid* Copilot license. Every one includes Copilot Chat at no extra charge [13], many are frontline seats, and their buyers have so far declined to pay for an assistant. The pool for a Gemini seat is unsized | CEO-10, CIO-03, INV-06 |
| Price contrast | "Make transparent pricing the contrast to seat-plus-credits"; BET-1 extended at defensibility M | Google's published prices stop at 300 users, enterprise editions and overage rates are unpublished, spend caps are not shipped, and Google changed prices and billing several times in 2026. The bet is renamed "Price-protected AI work": defensibility L in Microsoft 365 firms and M in Workspace estates, with switching limited to firms of 300 users or fewer until Google publishes enterprise prices. Folding AI into the suite and raising its price is how Microsoft monetizes included AI, not a cost it avoids | CIO-02, CEO-04, CEO-05, INV-11, INV-12 |
| Suite prices | Workspace Business plans at $7, $14 and $22 against E3 with Copilot at $69 | The cheap plans are capped at 300 users, and Google publishes no enterprise price. The like-for-like public pair is Business Standard: $14 on Workspace with Gemini included against $35 for Microsoft 365 Business Standard with Copilot Business ($23.50 on a current bundle) [8][9]. Google raised those plans 17–22% when it added Gemini, against 5–8% for E3 and E5 | MSFT-PE-07, CIO-14, INV-12, INV-16 |
| Contract terms | "Microsoft is ahead on contractual latency terms" | Microsoft's latency SLA is a real step, but its per-model targets and GPT-6.2 coverage are unpublished, and Claude on Foundry may sit outside its 99.9% availability term. Google's latency SLO names only Gemini 2.5. Neither has a verified latency term on its current flagship | MSFT-PE-09, CIO-08 |
| APAC and sovereignty | Only Microsoft lacks its newest frontier model in-country in APAC | Neither does. The only Gemini 4 model processed in-country in APAC is Argon in Singapore, which is being retired on the Gemini API. Microsoft has the only pay-as-you-go in-country frontier model in APAC (Australia East). The Gemini version that runs air-gapped was not confirmed. The Japan productivity-agent window is about one selling year, not two, and demand is unproven | MSFT-PE-10, MSFT-PE-11, CIO-15 |
| Workload ratios | Several Microsoft wins and Google wins driven by Artificial Analysis cost per task, list prices and asymmetric metering | AA cost per index task is no longer scaled onto per-request volumes. W3A meters both vendors symmetrically. W3B is stated as a per-seat price ratio including the suite. W7A's training ratio is split into list price and one MLPerf ratio. Every ratio carries the discount that erases it. See the corrected table in `12` | MSFT-PE-02, -04, -05, -06, -08, -14, CIO-06, CIO-16 |
| Priorities | Two Critical gaps fixed at P1, while technology gaps get P0 | The scope of a single AI commitment (MS-D3) becomes a P0 decision by 2027-01-04, because the AI Flex Plan commits AI budgets at each enterprise-agreement renewal. Microsoft 365 coexistence becomes a High gap with a stricter gate that counts deals stalled or disqualified at security review. Developer-tool continuity stays P0, with longer contractual terms | CEO-09, INV-10, CIO-11, CIO-12 |
| Symmetry | Several tests applied to Microsoft only | Now applied to both sides: concentration on one lab (OpenAI for Microsoft; Anthropic-linked backlog of up to about 55% for Google), capital ahead of revenue, the free-use caveat on adoption surveys, the ledgers' verifiability rates, the in-country test and seat-substitution risk. Microsoft's margin decline is attributed to infrastructure mix, as management says, not to its pricing model | INV-03, INV-04, INV-07, MSFT-PE-15, CEO-03 |

### Findings applied in modified form

- **CEO-07: Gemini in GitHub Copilot.** Applied after the lead re-fetched the page. The GA listing is confirmed. Two parts were not: which plans include each model, and whether any Gemini model is in Copilot's Auto selection. Both claims were dropped.
- **CEO-13: a "net of Microsoft's gain" test on every move.** Applied as one line per bet and a staged-funding risk in `09`, not as a column on every action.
- **CEO-09 and INV-10: Critical gaps behind P1 fixes.** INV-10 offered two routes: downgrade both Critical gaps or promote both fixes. The study took a middle route. G-MS-01 (enterprise-agreement bundling) stays Critical, provisionally, and its cheapest fix, the MS-D3 decision, becomes P0. G-MS-02 (coexistence) becomes High, with a gate that can promote it.
- **CIO-10 and CEO-08: keep Gemini off Microsoft's surfaces.** Option A is now conditional on Gemini actually leading. A new option D was added: Gemini as an API on Foundry only.
- **MSFT-PE-04: Claude cost per task.** The direction is now stated: Google's endpoint was the dearest on every Artificial Analysis setting. The rating stays "Insufficient evidence until reproduced", as in the re:Invent study, because the cause is unexplained.
- **INV-17: evidence labels.** Applied, except that Microsoft's seat counts stay MSFT-CLAIM, to match how Google's seat counts are labelled.

### What survived

- Microsoft's moat is the suite, workforce identity, the enterprise agreement and GitHub.
- Google should concede displacement in enterprise-agreement estates and coexist rather than migrate.
- Developer-tool continuity is a P0.
- Google's real openings: silicon and models sold to labs and AI-native builders, data that already sits in BigQuery, sovereign and air-gapped AI, and Workspace-native firms.
- TPU beyond Google Cloud remains the first bet: it is the only one with FACT-grade revenue.
- The Microsoft 365 outage and the regulatory proceedings are handled as neutral questions, never as attacks.
- Microsoft's delivery record: it rarely misses a dated commitment outright, but when late it is very late.

The capability ratings in `03`, the gap ratings in `06` and the workload table in `12` reflect the corrections.

## Perspective 1: Microsoft CEO

**The question:** where is Google's analysis strategically naive?

**The verdict:** the big picture is right. The analysis was naive where it turned that picture into an offensive on knowledge work. It scored Microsoft's answers as expensive when Microsoft's cheapest answers are a price list, an enterprise-agreement discount or a uniform meter, and it used each of those levers in 2026.

- **Repricing is the engine, not a cost.** Microsoft raised E3 and E5 on 2026-07-01, tied in part to "Copilot Chat enhancements". Each $1 across the base is worth about $6B a year at list. Folding basic agents into a future rise would remove Google's price contrast while raising Microsoft's revenue.
- **MS-BET-1 fails the study's own asymmetry test.** No cheap Microsoft answer reverses a path dependency, and the enterprise seat costs the same on both sides.
- **The "renting intelligence" constraint is a choice.** Microsoft has royalty-free GPT rights to 2032, Anthropic as both supplier and $30B Azure tenant, its own models for cost, and a router. The real constraint is concentration on Anthropic.
- **BET-3 was aimed at the wrong target.** Maia is not for sale, so Microsoft answers with NVIDIA capacity. Its real exposure in lab compute is OpenAI, which can now serve on any cloud. A TPU tranche for OpenAI would cost Microsoft most, and would also strengthen Gemini's largest model rival.
- **The plan had no defense of Google's own franchises.** Web IQ grounding is priced from $1 per 1,000 calls against Google's $14 per 1,000 grounded prompts (the units differ), Sentinel is bundled against Security Operations, and Agent 365 is previewing discovery of agents running on Google Cloud.
- **Several funded moves strengthen Microsoft.** Outlook add-ins, label handling, Entra federation and Agent 365 registration make the Microsoft estate harder to leave before they earn Google revenue. The plan now stages that spend behind revenue gates.

## Perspective 2: Microsoft principal engineer

**The question:** where are the technical comparisons misleading?

**The verdict:** the prose is careful, but the main technical claim for Google did not hold, and several comparisons did not match on generation, effort level, product tier or coverage.

- **MLPerf compared generations.** See the table above.
- **The training cost ratio was mostly a list-price ratio.** About 2.06x of W7A's 3.58x is Azure's GB200 list price against Ironwood's. The rest is one MLPerf ratio from a run of under three minutes, applied to a 20-day pre-training job.
- **Artificial Analysis cost per task was misapplied.** An index task is a 13–32 minute agentic run at each model's top setting. Effort alone moves Sonnet's cost 20x. Scaling it onto ordinary request volumes produced unsupported Microsoft wins in W1B and W6.
- **Preview was compared with GA.** Agent 365's discovery of agents on AWS and Google Cloud, and Entra Agent IDs for Autopilot agents, are preview.
- **The scale-up domain is larger, but its value is unproven.** For mixture-of-experts work the measured results are mixed: GB300 NVL72 systems matched Ironwood on MLPerf's MoE benchmark.
- **Errors that were unfair to Google:**
  - the 4-bit precision caveat on W7A, which applied to other benchmarks;
  - Gemini's in-country lead in productivity agents was right, but was mixed up with frontier model APIs, a different product;
  - research gaps were counted as Google dependencies in some workloads and as Microsoft dependencies in others.
- **Errors that were unfair to Microsoft:** Microsoft for Startups offers up to $150,000 of Azure credits [12], and the ledgers' verifiability rates are not comparable, because Google's vendor-only claims sit outside its ledger.

## Perspective 3: Enterprise CIO

**The question:** where does Google's argument ignore practical customer realities?

**The verdict:** the study is right on the big call. It was weakest on what it costs a regulated customer to act on Google's two knowledge-work bets.

- **Coexistence is more than an add-in and labels.** For a bank or insurer, a second AI supplier means a third-party-risk review and a data-protection impact assessment. It also needs retention, legal hold and eDiscovery of Gemini interactions, audit export to the customer's SIEM, a known index location, Conditional Access and Intune coverage, a Gemini Enterprise SLA and one support path when Microsoft's side breaks. None of these was in the plan. "Pilots within 90 days" does not hold for a bank.
- **The label promise covers migration, not coexistence.** Google's only dated label promise preserves Microsoft labels when mail and files move into Workspace. Google has no public commitment to honor Purview labels when Gemini reads content that stays in Microsoft 365.
- **The whitespace is not empty.** The seats Google targets already carry Copilot Chat, paid for in the July 2026 repricing. A CFO sees Gemini Enterprise as a second AI line.
- **"Price-transparent" will not land** with buyers who watched Google change prices, billing and products in 2026.
- **The plan shifted risk onto customers.** Continuity was offered for 24 months, shorter than an enterprise agreement. The plan also kept Gemini off Foundry and left customers paying for Agent 365 to govern Google's agents. Continuity now runs for the longer of 36 months or the contract term plus 12 months.
- **The customer-facing playbook stated no limits.** A CIO who found them in their own review would discount everything else. The customer version now states them.

## Perspective 4: Independent investor

**The question:** where is Google confusing technological superiority with commercial superiority?

**The verdict:** the readout read Google's technology leads (MLPerf, LMArena, a first-party model, AI included in the suite) as commercial strength, and left out the commercial scoreboard that says something different.

- **Google converts technology into money in infrastructure,** where its P&L shows growth, margin and share gains. It is failing to convert in models and seats.
- **A model lead did not hold share before.** Gemini 3 Pro led at launch, and spend share still fell from 21% to 9%. Platform share tracks which labs' models a cloud can sell more than first-party quality.
- **Concentration was reported for Microsoft only.** Google's Anthropic-linked backlog may be up to about 55% of $561B (ESTIMATE, L). Alphabet's Q3 free cash flow was −$9.1B and its TPU inventory rose to $13.3B [3]. Both companies are funding AI capacity ahead of revenue, and each depends on one lab.
- **Microsoft's margin fall was misattributed.** Microsoft Cloud gross margin fell from 68% to 66%, which management attributes to AI infrastructure and the mix shift toward Azure. Company operating margin rose from 48.9% to 49.7% over the same year [7].
- **Headline numbers were assertions.** The $100 split blended presence with spend; on Menlo's spend shares alone, Google's take in the multi-lab outcome falls from about $24 to about $14 of each $100. The "$80 of $100" and the "94%" pool did not survive.
- **Pricing was read asymmetrically.** Microsoft's increases were described as a meter and margin pressure, Google's as an advantage, although Google raised its Workspace plans more in percentage terms.

## Explicit items

### Where Microsoft's path dependency is actually an advantage

- **Repricing the installed base funds included AI.** About 500M commercial seats were repriced on 2026-07-01. Microsoft 365 commercial cloud grew 17% on about 6% seat growth.
- **Frontier models without frontier R&D.** Royalty-free GPT rights to 2032, about a quarter of OpenAI's equity, Claude at list, and its own MAI models for cost-sensitive work.
- **Microsoft is landlord to the labs it rents from.** OpenAI's $250B Azure contract and Anthropic's $30B commitment mean that when the labs win, Microsoft earns on compute.
- **The supplier is already approved.** Microsoft has passed every regulated buyer's third-party-risk and audit reviews. The AI Flex Plan adds AI spend to a contract that already exists.
- **Labels and identity are already on the data.** Purview labels travel with Microsoft 365 content, and Google's own services sit behind Entra and Conditional Access in Microsoft estates.
- **GitHub is a neutral venue.** It hosts Codex and Claude Code, offers Gemini 4 models, and bills credits whichever model wins [11].

### Where Google's own path dependency is a disadvantage

- **Offers built for Workspace identities do not transfer.** Gemini in Chrome is GA for Workspace users. Workspace Business is capped at 300 users. Gemini is excluded from the Workspace Data Region Edition.
- **Short lifecycles meet buyers who revalidate every change.** In 2026 Google stopped selling Code Assist, began retiring Jules, Gemini CLI and Firebase Studio, deprecated Argon on the Gemini API after about ten weeks and removed Gemini 2.5 Pro from its Japan location.
- **One lab underpins the growth engine.** Anthropic-linked deals may be up to about 55% of Google Cloud's backlog, and Claude powers much of Copilot's frontier work.
- **Separate contracts.** Workspace, Gemini Enterprise and Google Cloud are bought separately, and no single commitment is known to span them.
- **Enterprise prices are set by sales.** That weakens any price message exactly where enterprise buyers look.

### Where Google's narrative has also exceeded its delivery

- **"No add-ons" for Workspace AI lasted about five months,** until a paid AI Ultra add-on launched.
- **The label promise has not shipped.** Preservation of Microsoft labels in migration was promised "by end of year"; no delivery was found as of 2026-12-05.
- **TPU 8t and 8i** were announced for "GA later this year"; GA had not been verified as of 2026-12-05.
- **Gemini 4 Neon is GA in name** but limited to verified customers in select regions.
- **Adoption metrics without definitions.** ">100M seats across all AI services" and "nearly 90% of the Fortune 100" are undefined.
- **The cross-cloud Agent Gateway** is still in Limited Preview.

### Where Microsoft could neutralize Google's advantages within 12–24 months

- **Price contrast.** Fold basic agents into a future suite rise, extend Copilot Business promotions or raise included credits. Each can be done within a quarter.
- **The agent layer over Microsoft 365.** Metered symmetrically, W3A is level at list (1.00x); for E5-bound buyers, about 9% off E7 erases Google's edge. Add uniform pricing of context access and better plugins for ChatGPT and Claude.
- **Training cost.** Deploy GB300 at volume and publish a price: NVIDIA's GB300 already matches Ironwood on MLPerf.
- **In-country productivity AI.** Copilot local processing for Australia and India is due for end-2026; bringing Japan forward from 2028 would close Google's window there.
- **Contract terms.** Publish GPT-6.2 provisioned prices and latency targets.

### Where Google has superior technology but inferior commercial execution

- **Models.** Gemini 4 holds the top three LMArena text places, yet Neon is gated, the latency SLO covers only Gemini 2.5, and enterprise API spend share is 9%.
- **Ironwood.** The cheapest rentable accelerator at list, with a 9,216-chip domain and a lead over Azure's GB200, but large slices go through the account team and TPU 8 GA is unverified.
- **Coding models against coding products.** Gemini models are competitive and are even sold inside GitHub Copilot, but Google stopped selling Code Assist, and Antigravity starts from a much smaller installed base.
- **Workspace with Gemini included.** It is cheaper, but only up to 300 users. Gemini is at 47% against Copilot's 73% in US firms with 5,000+ staff [6].
- **Claude on Google's platform.** The list price is identical, but Google's endpoint was the dearest per task on every Artificial Analysis setting, and Opus batch is 62.5% of list rather than 50%.

### Where there is insufficient evidence to draw a conclusion

- **AI revenue on both sides.** Neither company discloses Copilot, Copilot Credits, Gemini Enterprise or Workspace AI revenue.
- **Realized prices.** Enterprise-agreement and AI Flex Plan discounts, Copilot Credit consumption per user and Gemini overage rates are all unpublished, and they decide W3A, W6 and W8A.
- **The Microsoft 365 data store's architecture.** Where the index sits, whether it is a copy, and how fast permission changes and deletions propagate.
- **Gemini inside GitHub Copilot.** Its terms, token share and revenue to Google.
- **Inference silicon.** Neither Ironwood nor Maia has an MLPerf Inference result.
- **Measured productivity.** No evaluation of either assistant has measured a productivity gain, none covers financial services, and Gemini has no independent evaluation at all.
- **Japanese demand for in-country AI processing.** No regulator or buyer evidence was found.

## Six direct answers

### 1. What should Google genuinely be worried about?

**Commercial conversion, not technology.**
- Google led Artificial Analysis at Gemini 3 Pro's launch and still lost more than half its share of enterprise API spend [5].
- At the last paired date its paid AI seats trailed Copilot's by about two to one [4][6].

**Commitment and routing, more than Copilot's features.**
- The AI Flex Plan turns AI budgets into committed Microsoft money at each enterprise-agreement renewal.
- Microsoft's router sends work to whichever lab is cheapest or best, Gemini included in GitHub, so a model lead earns Google tokens on Microsoft's terms rather than customers.

**Regulated enterprises will stop Gemini before any bake-off.** They will stop it at supplier review, label handling and records retention.

**Its fastest-growing business leans on one lab.** That lab, Anthropic, is also Copilot's frontier supplier and a $30B Azure tenant.

### 2. What is Microsoft getting fundamentally right?

**It monetizes the contract and the seat, not the model.**
- It repriced about 500M seats and tied the rise to included AI.
- Paid Copilot seats doubled in six months inside existing agreements.
- Its operating margin rose even as its cloud gross margin fell [7].

**It treats models as replaceable inputs.**
- It owns the context, identity and contract around them.
- It puts Claude and GPT inside Office at the same list price and stays open where openness costs it nothing.

**It sells AI through controls the customer already runs.** Entra, Purview, Defender, Agent 365 and an approved supplier file, plus availability terms a risk committee can sign.

### 3. What is Microsoft promising that customers should scrutinize?

- **The cost of Copilot Credits per persona over 12 months.** Autopilot, Workspaces and Copilot Code have no published price, and an Autopilot agent's consumption comes on top of its 100-credit monthly charge.
- **The latency SLA.** Per-model targets and GPT-6.2 coverage are unpublished, the credit is 10%, and whether the 99.9% availability term covers Claude is unverified.
- **Preview presented as shipping.** Cross-cloud agent discovery and Entra Agent IDs for Autopilot agents are preview.
- **Vendor-only claims.** Maia's efficiency figures and MAI Code 2's "98% of Sol at 40% of the price" have no independent measurement.
- **Adoption metrics and value.** Microsoft stopped disclosing paid seats after 30M. No evaluation has measured a productivity gain.
- **Residency dates.** In-country Copilot processing for Japan has slipped to 2028.

### 4. Where is Microsoft structurally constrained?

- **Margin.** Microsoft Cloud gross margin went from 68% to 66% and is guided to about 65%.
- **Capacity.** Demand has exceeded supply since mid-2025, and each catch-up date has slipped.
- **OpenAI concentration.** OpenAI supplied about 10.8% of revenue in the September quarter and about 45% of commercial RPO at December 2025 [7].
- **Anthropic dependence.** Claude carries much of Copilot's frontier work at Anthropic's uniform list price. Renting models is a choice; concentration on one supplier is the constraint.
- **Silicon.** It has no rentable custom accelerator, so it pays NVIDIA's margin and lists GB200 at about twice Ironwood's 1-year price.
- **APAC.** Its in-country frontier capacity is thin outside Australia.
- **Seat as entitlement.** Agents that replace people would cut Microsoft's revenue from an account by about 40–50%, not three-quarters. Google's per-seat revenue faces the same risk.

### 5. What does Google need to fix immediately?

- **Measure the right things.** Track the foundation move and P0-6 by enterprise API spend share, paid seats and revenue by model family, and ship Pro-tier models GA on SLA terms at launch.
- **Decide the single AI commitment (MS-D3) by 2027-01-04.** It is the one Microsoft-specific commercial move Microsoft would not want made quickly.
- **Make developer-tool continuity contractual.** Offer the longer of 36 months or the customer's contract term plus 12 months, and publish an Antigravity parity statement by 2026-12-31.
- **Stop the claims that invite easy rebuttals.** No training-efficiency lead over current NVIDIA hardware, no "price-transparent" claim before enterprise prices and overage rates are published, and no $21-against-$30 comparisons.
- **Carry forward the re:Invent P0s.** Capacity and quota terms, price and lifecycle predictability, enterprise-ready frontier models, Claude cost per task, and TPU 8 GA or a public reset by 2026-12-31.
- **For Microsoft 365 coexistence, commit dates.** Purview label-aware retrieval, retention and eDiscovery export and audit export, plus a published Gemini Enterprise SLA. Stage that spend behind revenue gates.

### 6. What game should Google play that Microsoft would find difficult to win?

**Compete where Google is the manufacturer and Microsoft is the reseller.**
- First-party models and TPU capacity sold to labs and AI-native builders, including a bid for OpenAI's incremental compute and not only Anthropic's.
- Agents that run where the data already sits in BigQuery.
- Sovereign and air-gapped AI.
- Workspace-native firms.

Microsoft finds this hard because it buys its frontier models, its silicon is not for rent, and its contract and identity moats do not decide those purchases.

**Two conditions apply.**
- Gemini must win enterprise spend, not just benchmarks.
- TPU price-performance must hold against GB300 and its successors, not just against Maia.

**Avoid games decided by the enterprise agreement, identity and the default assistant inside Office.** Microsoft can answer those with a price list. In Microsoft 365 estates, coexist on GA terms rather than bet on displacement.

## Sources

1. MLPerf Training v6.1 insights — MLCommons, 2026-11. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
2. Alphabet Form 8-K Ex. 99.1, Q3 2026 — SEC, 2026-10-28. https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm
3. 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
4. Microsoft FY27 Q1 earnings call (investor relations event page) — Microsoft, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
5. 2026: The State of Enterprise AI — Menlo Ventures (an Anthropic investor), 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
6. The State of Enterprise AI: Budgets Are Growing & Platform Lineups Remain in Flux — Morning Consult, 2026-08-03. https://morningconsult.com/articles/state-of-enterprise-ai
7. Microsoft FY27 Q1 earnings press release and webcast — Microsoft, 2026-10-28. https://www.microsoft.com/en-us/investor/earnings/FY-2027-Q1/press-release-webcast
8. AI features and pricing updates for Google Workspace Business editions — Google Workspace Knowledge Center, last updated 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
9. Microsoft 365 Copilot pricing (business plans and FAQ) — Microsoft, accessed 2026-12-05. https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
10. Gemini Enterprise product page — Google Cloud, accessed 2026-12-05. https://cloud.google.com/gemini-enterprise
11. Supported AI models in GitHub Copilot — GitHub Docs, accessed 2026-12-05. https://docs.github.com/en/copilot/reference/ai-models/supported-models
12. Microsoft for Startups — Microsoft, fetched 2026-12-05. https://www.microsoft.com/en-us/startups
13. Copilot for all: Introducing Microsoft 365 Copilot Chat — Microsoft, 2025-01-15. https://blogs.microsoft.com/blog/2025/01/15/copilot-for-all-introducing-microsoft-365-copilot-chat/
14. Cloud Market Growth Rate Surges to Well Over 50% per Year; Q3 Revenues Reach $168 Billion — Synergy Research Group, 2026-10-29. https://www.srgresearch.com/articles/cloud-market-growth-rate-surges-to-well-over-50-per-year-q3-revenues-reach-168-billion
15. Cloud Market Growth Rate Rises Again in Q3; Biggest Ever Sequential Increase — Synergy Research Group, 2025-10-31. https://www.srgresearch.com/articles/cloud-market-growth-rate-rises-again-in-q3-biggest-ever-sequential-increase
