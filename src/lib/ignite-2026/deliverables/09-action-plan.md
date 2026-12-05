# 30/60/90-day action plan

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Bottom line

- **Eight P0s: seven actions and one decision.** Six actions are carried from the re:Invent plan with their priorities unchanged, and one is new. One leadership decision is new. Each meets the P0 test: business lost now, or a dated change that hits existing customers within the planning window.
  1. **re:Invent P0-1: capacity, quota and reliability terms.** This is still the gating P0. Foundry Models sold by Azure carry 99.9% availability and, from December 2026, a financially backed latency SLA whose per-model targets and GPT-6.2 coverage are not published (FACT, M). A Google latency commitment is added inside P0-1 as a P1 element (MS-PE-06).
  2. **re:Invent P0-2: price and lifecycle predictability.** It also becomes the base for contractual price protection against Microsoft's seat-plus-credits model (MS-CM-02, P1).
  3. **re:Invent P0-3: enterprise-ready frontier models.** Unchanged.
  4. **re:Invent P0-4: Claude cost per task, verify then fix.** Unchanged. The reproduction adds Foundry as a third channel.
  5. **re:Invent P0-5: TPU 8 GA or a public reset by 2026-12-31.** Unchanged. On MLPerf, Ironwood's training efficiency is on a par with NVIDIA's GB300 and ahead of Azure's GB200 fleet.
  6. **re:Invent P0-6: agentic and coding model quality.** Its primary targets are now commercial: Google's share of enterprise LLM API spend back above its 2025 level (21%) in the next Menlo cycle, Agent Platform revenue by model family reported monthly, and Pro-tier Gemini models GA on SLA terms within 30 days of launch. A Gemini model on AA's cost frontier is a secondary target.
  7. **MS-P0-1 (new): developer-tool continuity.**
     - By 2026-12-15, publish a continuity commitment for Antigravity for the longer of 36 months or the customer's current contract term plus 12 months, written into contracts.
     - By 2026-12-31, name the Antigravity entitlement that replaces Code Assist, and publish a parity statement against Code Assist Enterprise on data use, IP indemnity and private-repository customization.
     - Migrate every Code Assist entitlement holder before 2027-03-31. Any holder may extend to the end of its current contract term on request.
     - It qualifies on dated changes. Jules shuts down on 2026-12-31 and the Code Assist entitlement ends on 2027-03-31.
  8. **MS-D3 (new P0 decision): the scope of a single AI commitment, by 2027-01-04.** The AI Flex Plan commits AI budgets at each enterprise-agreement renewal (HYPOTHESIS, M), which is why `06` rates G-MS-01 Critical (provisional). *Trade-off:* lower price realization and less visibility of product-level losses. Its execution (MS-CM-01) stays P1, promoted to P0 if the 30-day review finds deals lost to enterprise-agreement bundling.
- **Microsoft 365 coexistence is P1, with a 30-day gate (MS-PE-01).** `06` rates the gap High, and Critical if the gate finds coexistence or labels as a blocker. It serves MS-BET-1, an option Microsoft can cap cheaply. Regulated buyers screen a missing control out at security review, before a deal record exists. So the gate counts opportunities lost, stalled, disqualified or not pursued, plus input from regulated design partners, and treats missing data as unknown, not as no loss.
- **The bets in `08-asymmetric-bets.md` start as P1.** Nothing scales until the P0s land. In rank order:
  1. TPU beyond Google Cloud (BET-3).
  2. Price-protected AI work, an extension of BET-1.
  3. Sovereign and air-gapped AI (BET-4).
  4. Intelligence without migration, data in BigQuery (BET-2).

  Gemini as the agent layer over Microsoft 365 estates (MS-BET-1) is a gated P1 option, not a ranked bet.
- **The dates in the next 30 days:**
  - **2026-12-15.** The re:Invent Argon rule (P0-2), and the Antigravity continuity commitment (MS-P0-1).
  - **2026-12-19.** Re:Invent D1, the 2027 capacity allocation. Microsoft adds two claimants: latency headroom and APAC serving.
  - **2026-12-28.** Re:Invent D2, the Flash price level.
  - **2026-12-31.** Several things fall due on this date:
    - TPU 8 GA or a public reset (re:Invent P0-5).
    - Jules shuts down.
    - The Antigravity entitlement and the parity statement must be published.
    - The promise to preserve MIP labels in migration falls due (MS-PE-03a: deliver it or reset it publicly).
    - Microsoft's $18 Copilot Business promotion ends.
  - **2027-01-01.** The Flash list price doubles unless D2 changes it.
  - **2027-01-04.** The MS-D3 decision, and the coexistence and single-commitment gates.

  Two later dates shape the plan: the CMA's final decision on 2027-02-13, read as context only, and the end of the Code Assist entitlement on 2027-03-31. Letting any date pass silently is itself a decision, and the worst option.
- **Ten concessions.**
  1. Head-on displacement of Microsoft 365 in E5 and E7 estates.
  2. Head-on displacement of E5 security bundles.
  3. A Dynamics or Power Platform equivalent.
  4. A Windows or endpoint play, including workforce identity and endpoint management.
  5. A Purview equivalent.
  6. Code hosting.
  7. Mainland China.
  8. OpenAI's models (re:Invent EX-08, unchanged).
  9. AMD GPU parity.
  10. Dollar-for-dollar investment pledges in JAPAC.
- **Ten things to stop.** The biggest are:
  - retiring developer products without a named successor and 6 months' notice;
  - bundle promises Google cannot keep;
  - undated announcements of Microsoft-estate features;
  - attack lines where Google's own record is weaker.
- **Five new leadership decisions (MS-D1 to MS-D5).** MS-D3 is a P0 decision; the others are P1.
  - MS-D1: whether Gemini goes inside Foundry and Microsoft 365 Copilot. It is already listed GA inside GitHub Copilot.
  - MS-D2: the posture toward Agent 365 and Entra.
  - MS-D3: the scope of a single AI commitment, by 2027-01-04.
  - MS-D4: contractual price protection with a flat seat.
  - MS-D5: Gemini in Workspace data regions.
  - Re:Invent D1, D2, D3, D4, D6 and D7 stand, with the Microsoft additions noted in section 6.
- **The largest risk is Microsoft's price and access response.** Microsoft can fold Copilot agents into a repriced E3 or E5, keep promotional prices, discount E7 at renewal, or price third-party access to Microsoft 365 context in Copilot Credits on the same terms for every assistant. Each would weaken MS-BET-1 and BET-1. Folding agents into the suite is Microsoft's usual way to monetize included AI: it raises Microsoft's revenue and gives up some add-on upside. Regulation raises the cost of restricting access, in the UK and EU only, not of pricing it uniformly (HYPOTHESIS, M). The shared capacity pool from the re:Invent plan remains the largest internal risk.

## How to read this plan

- **Dates.** Day 0 is 2026-12-05. Day 30 is 2027-01-04, day 60 is 2027-02-03 and day 90 is 2027-03-05.
- **IDs.**
  - **Shared with the re:Invent plan.** These actions keep their re:Invent IDs and are written "re:Invent P0-1", "re:Invent PE-07" and so on. Their full detail is in `src/lib/reinvent-2026/deliverables/09-action-plan.md`. Each priority here is the re:Invent priority unless this plan says it changed and why.
  - **New, Microsoft-specific actions.** MS-P0-n for P0s. MS-PE (product and engineering), MS-CM (commercial), MS-GT (go-to-market), MS-EC (ecosystem) and MS-EX (executive engagement) for actions. MS-D1 to MS-D5 for decisions.
  - **Other IDs.**
    - Gap IDs (G-MS-01 to G-MS-25) come from `06-gap-register.md`.
    - Bet IDs come from `08-asymmetric-bets.md`.
    - Customer moves (IG-CC-nn) come from `13-customer-consequences.md`.
    - Provisional fixes MS-1 to MS-6 come from `05-path-dependency.md`. Section 1 maps each one.
- **Owners and targets.**
  - Accountable owners are functions, never people.
  - Where a baseline or target needs Google-internal data, the plan writes `[INPUT: …]` and states the direction of change.
- **Who else benefits.** Each P0 names any gain to Microsoft, Anthropic or OpenAI. Several fixes in a Microsoft estate help Microsoft as well as Google.
- **Labels.**
  - (FACT), (MSFT-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE) and (HYPOTHESIS), with confidence H, M or L where it is not obvious.
  - GitHub, LinkedIn and Microsoft AI statements are Microsoft claims.
  - Menlo Ventures is an Anthropic investor, and its fieldwork predates every Gemini 4 release.
  - For Artificial Analysis (AA), rank order is H and exact values are M.

## 1. Principles

### Priority definitions

| Priority | Definition (mandate §11) | Test applied in this plan |
|---|---|---|
| P0 | Actively losing material business; immediate intervention | Public evidence shows business lost or at risk now. That means a management statement, a measured loss of share, a named competitive loss, or a dated change that hits existing customers within the planning window. Every P0 cites that evidence and has an accountable function, a measurable outcome and 30/60/90-day milestones |
| P1 | Significant competitive risk or revenue opportunity | A material risk or opportunity without evidence of loss now. Most Microsoft-specific fixes sit here, because the public evidence shows risk, not measured Google losses (`05`) |
| P2 | Longer-term structural investment | Payoff beyond 12 months, or the evidence base is thin |
| Deliberately concede | Not worth pursuing given the opportunity cost | The cost of competing exceeds the value, or the block is structural or contractual. Each concession names its opportunity cost, what Google does instead and what would reopen it |

### How the actions were ordered

1. **Carry the re:Invent P0s unchanged, and add only what the Microsoft evidence adds.** The two plans go to the same leadership. Where the Microsoft evidence changes a priority, the plan says so and why (table below).
2. **Dated changes first.** Some of Google's own dates cannot be recovered once they pass: the Jules shutdown and the MIP-label migration promise on 2026-12-31, Firebase Studio on 2027-03-22, and the Code Assist entitlement on 2027-03-31. Microsoft's dates shape timing: the end of the Copilot Business promotion on 2026-12-31. The CMA decision on 2027-02-13 is context, not a trigger.
3. **Coexist where Microsoft owns the estate, and compete on price where it does not.**
   - Accounts with a Microsoft enterprise agreement get the coexistence pilots (the MS-BET-1 option).
   - Firms of 300 users or fewer without one get the price-protection play (BET-1 extended). Larger firms get it only once Google publishes its enterprise prices and overage rates and ships spend caps.
   - No account runs both in the same cycle.
4. **Fix before bet.** A fix that gates several bets ranks above any single bet. The matrix in `08` section 4 shows that capacity (re:Invent P0-1) affects all four ranked bets, model quality (re:Invent P0-6) three, and price predictability (re:Invent P0-2) two. Each also affects the MS-BET-1 option.
5. **Do not copy Microsoft.** No action matches E7, Dynamics, Purview, Windows or the credits meter feature for feature.
6. **Name the beneficiary, and net it.** Honoring Purview labels and registering agents in Agent 365 strengthen Microsoft's control points. The plan says so wherever it applies, and section 7 releases coexistence spend in stages, each tied to pilot-to-paid conversion.
7. **Measure on public or verifiable evidence where possible.** Where internal data is needed, the plan asks for it.

### Relation to the re:Invent plan

| re:Invent ID | re:Invent priority | Priority here | What the Microsoft evidence adds | Change and reason |
|---|---|---|---|---|
| P0-1 (PE-01, EX-01) | P0 | P0 | Foundry Models sold by Azure: 99.9% availability and, from December, a latency SLA whose per-model targets and GPT-6.2 coverage are not published [50]; Google's 99.5% and a latency SLO for Gemini 2.5 only [51]. Neither has a verified latency term on its current flagship (FACT, M). Microsoft is also supply constrained [63] | None. A financially backed latency commitment is added as MS-PE-06 (P1) inside P0-1 |
| P0-2 (CM-01, EX-04) | P0 | P0 | Microsoft moved to seat plus metered credits [4][5]. GitHub's metered billing drew threatened exits from developers (INDEPENDENT, L) [47] | None. It becomes the base for MS-CM-02 (price protection, P1) and MS-P0-1 (developer tools) |
| P0-3 (PE-02) | P0 | P0 | Foundry sells Claude Fable 5.2, Opus 5.5 and GPT-6.2 [60]. Neon is gated [54] | None |
| P0-4 (PE-03) | P0 | P0 | AA measured Claude cost per task on Azure as well as Google [69][70] | None. Foundry is added as a third channel in the reproduction |
| P0-5 (EX-03, CM-05) | P0 | P0 | Maia has no rentable SKU [26]; Microsoft's answer is NVIDIA capacity. MLPerf v6.1 shows Ironwood on a par with NVIDIA's GB300 and ahead of Azure's GB200 [21][22] | None |
| P0-6 (EX-02) | P0 | P0 | GPT-6.2 Sol scores 57 at $1.01 per AA task [19]. Claude runs much of Copilot's frontier work [8]. Gemini 3 Pro led AA at its November 2025 launch, and Google's API spend share still fell from 21% to 9% [76] | Targets changed. The primary targets become commercial; a Gemini model on AA's cost frontier, measured against Sol, is secondary |
| CM-04 | P1 | P1 for edition list prices; its Code Assist half rises to P0 as MS-CM-03 | Displaced Code Assist users default to GitHub Copilot inside VS Code (G-MS-06) | Raised in part. Same dated-change test as P0-2 |
| PE-04 (Japan) | P1 with a 30-day gate | Unchanged | Copilot's in-country processing in Japan slipped to 2028 [33]. Demand from regulated Japanese buyers is unproven, and Japan's large integrators are in Microsoft's skilling program (`13`) | None. Microsoft's slip is an opportunity, not a Google loss. MS-PE-07 adds Gemini 4 in Gemini Enterprise's Japan location, and MS-EC-07 a Japanese integrator (both P1) |
| PE-05, PE-07, PE-09, CM-03, CM-06 | P1 | Unchanged | PE-07's cross-cloud gateway also answers Agent 365 (G-MS-08). CM-06 pricing decides W8B | None. MS-PE-04 extends PE-07 to Microsoft agents |
| GT-01, GT-03, GT-04, GT-05 | P1 | Unchanged | GT-03 gains a rule: no attacks where Google's record is weaker (`04`) | None |
| EC-01 (D4), EC-02, EC-03, EC-06 | P1 | Unchanged | Claude on Foundry excludes APAC, Korean Enterprise accounts and reseller subscriptions [35] | None. MS-EC-05 adds a Korea ask under EC-01 |
| D5, Gemini inside AWS estates | P1 | Not applicable | The Microsoft analog is MS-D1, Gemini inside Microsoft's surfaces | New decision |
| D7 (EX-06) | P1 | Unchanged | Google retired or is retiring four developer products in a year [46][64][65][67] | Extended to developer tools by MS-EX-01 (P0, inside MS-P0-1) |
| EX-08, concede OpenAI | Deliberately concede | Unchanged | Microsoft holds model rights to 2032 [53] | None |

### Where this plan differs from earlier priorities in this study

| Move | Earlier rating | This plan | Reason |
|---|---|---|---|
| MS-3, developer-tool continuity | P1 (`05`); "same priority as re:Invent P0-2" (`06`) | P0 (MS-P0-1), with a 30-day verification gate | Dated changes hit existing customers inside the window: Jules on 2026-12-31 and the Code Assist entitlement on 2027-03-31 [46][64]. That is the test re:Invent applied to P0-2. `05` rated P1 because it found no measured loss |
| MS-1, Microsoft 365 coexistence | P1 (`05`, `13` IG-CC-02); High gap, Critical if the gate finds a blocker (`06`) | P1 with a 30-day gate (MS-PE-01) | Coexistence stays P1 because the bet it serves, MS-BET-1, is an option Microsoft can cap cheaply. The gate counts opportunities disqualified at security review, not only recorded losses |
| MS-2, identity federation | P1 (`05`) | P1 (MS-PE-02) | Unchanged |
| MS-4, coding distribution | P1 (`05`) | P1, gated by re:Invent P0-6 (MS-EC-01) | Unchanged. The odds depend on Gemini's coding quality |
| MS-5, business-application partners | P2 (`05`); IG-CC-07 co-sell P1 (`13`) | Co-sell P1 (MS-EC-02); integrations P2 (MS-EC-03) | Co-selling uses existing products. Integrations are new engineering |
| MS-6, latency SLA | P1 (`05`) | P1, inside re:Invent P0-1 and P0-3 (MS-PE-06) | Unchanged. `06` says the Microsoft evidence does not change P0-1 or P0-3 |
| MIP-label preservation in migration | Not rated | P1 with a hard date (MS-PE-03a) | A Google promise falls due on 2026-12-31. Deliver it, or reset it publicly. It serves BET-1 |
| Purview label-aware retrieval over Microsoft 365 | Not rated | P1 (MS-PE-03b), [INPUT: committed date] | No public commitment exists. It gates MS-BET-1 in regulated estates |
| MS-D3, single AI commitment | P1 (MS-EX-04) | P0 decision by 2027-01-04 | G-MS-01 is Critical (provisional): the AI Flex Plan commits AI budgets at each enterprise-agreement renewal (HYPOTHESIS, M). Execution (MS-CM-01) stays P1, with the same gate rule as MS-PE-01 |
| IG-CC-10, Gemini 4 in Japan | P1 (`13`) | P1 (MS-PE-07) | Unchanged |
| IG-CC-16, Japanese integrator | P1 (`13`) | P1 (MS-EC-07) | Unchanged |
| IG-CC-12, IG-CC-14, IG-CC-15 | P2 (`13`) | P2 (MS-GT-04, MS-PE-10, MS-EC-06) | Unchanged |

## 2. Actions by category

Shared re:Invent actions are listed where the Microsoft evidence adds something. P0 rows are detailed in section 3.

### Product and engineering

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| re:Invent PE-01 | P0 (unchanged), inside re:Invent P0-1 | G-MS-12, G-MS-17 | All | As in re:Invent. The 99.9% availability target for committed customers now matches Foundry as well as Bedrock [50] | As in re:Invent | re:Invent EX-01 (D1) |
| re:Invent PE-02 | P0 (unchanged), inside re:Invent P0-3 | G-MS-13, G-MS-17 | MS-BET-1, BET-4, BET-2, voice play | As in re:Invent: Neon's ungating date, the latency SLO extended to Gemini 4, and Live on Agent Platform | As in re:Invent | re:Invent PE-01, D1 |
| re:Invent PE-03 | P0 (unchanged), inside re:Invent P0-4 | Claude cost per task | MS-BET-1, BET-2 | As in re:Invent, adding Foundry to the reproduction. AA measured Sonnet 5.5 Max at $8.91 per task on Azure and $14.47 on Google, with error rates of 6.2% and 1.3% (INDEPENDENT, M) [69][70]. Google's endpoint was the dearest on every AA setting, at Max and low effort; the cause is unexplained | Engineering time on a rival's model | — |
| MS-PE-01 | P1; P0 if the 2027-01-04 gate finds coexistence or labels as a blocker | G-MS-02 | MS-BET-1 option | Microsoft 365 coexistence (MS-1). An Outlook and Teams add-in for Gemini Enterprise. Actions, not only retrieval, in the most-used Microsoft 365 workloads. A dated release for the Gemini agent's Microsoft 365 surface [18]. Then work down the coexistence control checklist in `06` (G-MS-02) | Dependence on APIs and add-in policies Microsoft controls. It makes staying on Microsoft 365 easier, and it raises the value of E5, E7 and Agent 365 before it earns Google revenue, so fund it in stages (section 7) | MS-PE-02, MS-PE-03b |
| MS-PE-02 | P1 | G-MS-05, G-MS-08 | MS-BET-1, BET-2 | Identity federation for agents (MS-2). Google agents authenticate, are governed and are audited under Entra, building on Workforce Identity Federation (GA) [15]. They are registered in Agent 365 where customers require it | Concedes the identity system and the agent inventory of record to Microsoft in those accounts | MS-EX-03 (MS-D2) |
| MS-PE-03a | P1, dated: deliver or reset publicly by 2026-12-31 | G-MS-09 | BET-1 ext. | Ship preservation of MIP labels and encrypted email in migration into Workspace, which was promised "by end of year" [16]. Give the announced Chrome DLP MIP integration a date | A label-handling failure in a Google product would be costly | — |
| MS-PE-03b | P1, [INPUT: committed date] | G-MS-09 | MS-BET-1 option, BET-4 | Purview label-aware retrieval, encrypted-content handling and DLP enforcement when Gemini Enterprise reads content that stays in Microsoft 365. No public commitment exists today. It gates MS-BET-1 in regulated estates | Reinforces Purview as the policy source. A label-handling failure in a Google product would be costly | MS-PE-03a |
| MS-PE-04 | P1 | G-MS-08 | MS-BET-1, BET-2 | Extend re:Invent PE-07 (cross-cloud Agent Gateway to GA). Add discovery and policy for Copilot Studio, Foundry and Microsoft 365 agents. The gateway has been in Limited Preview since 2026-11-11 [39] | Duplicates a control plane that many customers already own | re:Invent PE-07 |
| MS-PE-05 | P0, inside MS-P0-1 | G-MS-07 | Coding play, BET-1 ext., MS-BET-1 | Assisted migration. Every Code Assist entitlement holder before 2027-03-31; Jules users before 2026-12-31, with export; Firebase Studio projects before 2027-03-22. Antigravity CLI parity for Gemini CLI users [46][64][65][67] | Support cost, and it slows further consolidation of the line | MS-EX-01 |
| MS-PE-06 | P1, inside re:Invent P0-1 and P0-3 | G-MS-17 | MS-BET-1, BET-4, BET-2, voice play | A financially backed latency commitment on current Gemini models for committed Provisioned Throughput customers, matching Microsoft's structure (MS-6) [50][51] | Direct financial exposure when capacity is short. The reserved headroom lowers utilization and competes with BET-3 | re:Invent PE-01, PE-02, D1 |
| MS-PE-07 | P1 | G-MS-19 | BET-4 | Gemini 4, with grounding, processed in Gemini Enterprise's Japan location (IG-CC-10). Today the Japan location is Flash-class and Gemini 4 routes to global [31] | Tokyo capacity leaves the global pool | re:Invent PE-04 gate; D1 |
| MS-PE-08 | P1 | G-MS-19, G-MS-20 | BET-4 | An APAC multi-region for Gemini 4 Hydrogen on pay-as-you-go, with a fixed, published membership (IG-CC-13). Microsoft "can add regions to either data zone without prior notice" [68] | A bloc is weaker than in-country processing, and it pools scarce APAC capacity | D1 |
| MS-PE-09 | P1 | G-MS-21 | BET-4, BET-1 ext. | Bring Gemini features into the Workspace Data Region Edition. Gemini is excluded today [36] | In-region serving cost, and slower feature rollout in the EU | MS-EX-06 (MS-D5) |
| MS-PE-10 | P2 | G-MS-20 | BET-4 | Workspace data regions in Japan, India and Australia, with Gemini included (IG-CC-14) | Cost for a suite with about 7–9% of Japanese groupware use (`13`) | MS-PE-09 |

### Commercial

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| re:Invent CM-01 | P0 (unchanged), inside re:Invent P0-2 | G-MS-14, G-MS-15 | BET-1 ext., MS-BET-1 | As in re:Invent. It is the base for MS-CM-02 | As in re:Invent | re:Invent D2 |
| re:Invent CM-03 | P1 (unchanged) | G-MS-20 | BET-4 | Publish price ranges, lead times and an SLA for Gemini on Google Distributed Cloud, GA air-gapped since 2025-08-28 [30] | Published prices anchor every sovereign negotiation | — |
| re:Invent CM-04 | P1 for edition list prices (unchanged) | G-MS-15 | BET-1 ext., MS-BET-1 | Publish list prices for every Gemini Enterprise edition, Gemini Enterprise Plus and Workspace Enterprise included, with overage rates. It is a precondition for MS-CM-02 above 300 users. The Code Assist half moves to MS-CM-03 at P0 | Less room for deal-by-deal discounting | re:Invent EX-06 |
| re:Invent CM-06 | P1 (unchanged) | Readiness | BET-2 | Publish cross-cloud query pricing, including for Azure estates. BigQuery cross-cloud connections have been GA since 2026-11-25 [38]. Querying in place narrows W8B from 1.30x to 1.15x at 1% egress (ESTIMATE, M; `12`) | Google pays a competitor's network charge to win consumption | re:Invent PE-07 |
| MS-CM-01 | P1; P0 if the 2027-01-04 review finds deals lost to enterprise-agreement bundling | G-MS-01 | MS-BET-1, BET-1 ext., BET-2 | Execute MS-D3: one Google commitment that funds Agent Platform, Gemini Enterprise, Workspace and Antigravity (IG-CC-01). It answers Microsoft's AI Flex Plan [4]. First establish [INPUT: which products draw down a Google Cloud commitment today]. The review treats missing deal data as unknown, not as no loss | Lower price realization. It can hide product-level losses | MS-EX-04 (MS-D3, P0) |
| MS-CM-02 | P1; a precondition for MS-GT-02 | G-MS-14 | BET-1 ext. | Contractual price protection with a flat seat. Everyday AI in Workspace and Gemini Enterprise seats carries no per-action meter for the full contract term, with a stated maximum increase at first renewal. Agents above the pooled seat credit bill at published rates, with caps the customer sets. Offer it above 300 users only after re:Invent CM-04 publishes enterprise prices and overage rates and spend caps are GA. Publish an AI entitlement statement for Workspace customers (IG-CC-04) and a comparison against seat-plus-credits (IG-CC-09). [INPUT: serving cost per Workspace user-month at the 90th usage percentile; Workspace finance] | A flat seat transfers usage risk to Google, which is itself raising model prices in 2027. It limits Google's ability to meter later. After W-003, the commitment must be one Google keeps | re:Invent CM-01, CM-04; MS-EX-05 (MS-D4) |
| MS-CM-03 | P0, inside MS-P0-1 | G-MS-07 | Coding play, BET-1 ext. | By 2026-12-31, name the Antigravity entitlement that replaces Code Assist in each Gemini Enterprise edition, with prices [45]. Offer migration credits to entitlement holders. This is re:Invent CM-04's Code Assist half, raised from P1 | Less room to repackage later; the credits cost revenue | MS-EX-01 |
| MS-CM-04 | P1 | G-MS-02, G-MS-04 | MS-BET-1 option | An offer for Microsoft 365 seats without a paid Copilot license, anchored on Gemini Enterprise Standard from $30 over the Microsoft 365 data store, with no Workspace requirement (IG-CC-03) [13][14]. Business ($21) applies only to firms of up to 300 seats, where Copilot Business also lists at $21. About 94% of seats had no paid Copilot license; most have Copilot Chat at no charge, so the pool is unsized. First targets: mid-size firms outside regulated industries | No price advantage over Copilot's $30 list in enterprise accounts; the case rests on fit and model choice. It may undercut the Workspace migration pitch | MS-PE-01, MS-PE-02, MS-PE-03b |
| MS-CM-05 | P1 | — | Foundation move | A grounding price test. Within 60 days, run a like-for-like test of grounding cost and answer quality per grounded task against Microsoft's Web IQ, then make a pricing decision. Web IQ lists from $1 per 1,000 calls against $14 per 1,000 grounded prompts for Google after 5,000 free; units differ (FACT, M) [7][62] | A possible price cut on a Google revenue line | — |

### Go-to-market

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| re:Invent GT-01 | P1 (unchanged) | G-MS-15 | BET-1 | Workspace-to-Gemini Enterprise agent-builder play, led by partners | Ties Cloud AI growth to Workspace renewals | re:Invent CM-04 |
| re:Invent GT-03 | P1 (unchanged) | G-MS-22 | All | Proof-standard selling. The Microsoft evidence adds a rule. Do not attack Microsoft where Google's own record is weaker: renames, developer-tool continuity, "soon", capacity, adoption metrics and latency terms (`04`) | Fewer competitive talking points | re:Invent PE-03, PE-11 |
| re:Invent GT-04 | P1 (unchanged) | G-MS-19, G-MS-20 | BET-4 | Sovereign play. In Japan, Google can offer in-country processing for productivity agents before Microsoft, on Flash-class models behind an allowlist (FACT, H) [31][33]. Whether regulated Japanese buyers require it is unproven [INPUT: deals in Japan where residency was recorded]. Treat the window as about one selling year once supplier review is counted (HYPOTHESIS, L–M). India and Australia are "in development" for end-2026 [34] | Long, lumpy cycles | re:Invent CM-03, EC-02; MS-PE-07, MS-EC-07 |
| MS-GT-01 | P1 | G-MS-02, G-MS-04 | MS-BET-1 option | "Agents over your Microsoft 365 estate." Pilots for the MS-BET-1 option, first in mid-size firms outside regulated industries, including firms of 1,000–4,999 staff, where Gemini is at 74% and Copilot at 82% [10]. Aim at seats without a paid Copilot license: about 94% of the commercial base in July (ESTIMATE, M) [11], but most have Copilot Chat at no charge and the pool is unsized. It is never framed as a suite migration. Choose design partners by day 30, and report [INPUT: pilot-to-paid conversion] for the promotion gate in `08` | Field effort on pilots that may not convert until the add-in ships | MS-CM-04; MS-PE-01, MS-PE-02, MS-PE-03b |
| MS-GT-02 | P1 | G-MS-14 | BET-1 ext. | A price-protection play at Microsoft 365 renewals, for firms of 300 users or fewer without an enterprise agreement; larger firms only after enterprise prices, overage rates and GA spend caps. It targets reseller-bought Copilot Business in particular, where usage billing is reportedly on by default (FACT, M; `13`). It uses the existing parallel-running offer [66]. Do not claim Google is more transparent on price until its enterprise prices are published | Smaller deals, and migration risk carried by Google and partners | MS-CM-02 (precondition); re:Invent CM-04 |
| MS-GT-03 | P1 | G-MS-04 | MS-BET-1, BET-1 ext. | Segment rule. Each account gets one play per cycle: coexistence (MS-GT-01) or switching (MS-GT-02). Choose by enterprise-agreement status and estate | Some switching opportunities wait a cycle | — |
| MS-GT-04 | P2 | G-MS-20 | BET-4 | The model layer of government AI platforms (IG-CC-12) | Long cycles against Microsoft's government incumbency | re:Invent GT-04 |

### Ecosystem

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| re:Invent EC-01 | P1 (unchanged) | Claude channels | BET-4, MS-BET-1 | Anthropic asks, as in re:Invent | Grows a rival model's share | re:Invent EX-05 (D4) |
| re:Invent EC-02, EC-03, EC-06 | P1 (unchanged) | G-MS-20, G-MS-04 | BET-4, BET-1, BET-3 | KDDI to GA [37]; GSI Client Zero programs, for example Tech Mahindra [56]; a second TPU anchor | As in re:Invent | As in re:Invent |
| MS-EC-01 | P1, gated by re:Invent P0-6 | G-MS-06 | Coding play | Gemini 3.8 Flash and Gemini 4 Neon, Hydrogen, Carbon and Argon are already listed GA in GitHub Copilot (FACT, H for the listing; plans not verified) [75]. Make Gemini a first-class, competitively priced model there and in Cursor and JetBrains. Integrate Antigravity deeply with GitHub (MS-4). First establish [INPUT: Gemini's terms, token share and revenue inside GitHub Copilot] | Model revenue earned inside a competitor's product at lower margin. Microsoft can change the terms | MS-EX-02 (MS-D1); re:Invent P0-6 |
| MS-EC-02 | P1 | G-MS-18 | MS-BET-1, BET-2, voice play | Co-sell with Salesforce and with contact-center vendors (IG-CC-07) [40] | Partner margin. Salesforce also works with Microsoft [41] | — |
| MS-EC-03 | P2 | G-MS-18 | MS-BET-1 | Agent integrations with SAP, ServiceNow and Workday (MS-5) | Engineering on partners' roadmaps | MS-EC-02 |
| MS-EC-04 | P1 | G-MS-01, G-MS-04 | MS-BET-1 option | A Microsoft-estate practice with systems integrators that already sell into Microsoft accounts. They deploy Gemini Enterprise over Microsoft 365 internally first, then resell it. This extends re:Invent EC-03. These integrators are a possible channel (HYPOTHESIS, L): the largest also resell Copilot, and the research has no data on Microsoft's partner incentives. First establish [INPUT: partner margin on Gemini Enterprise against Copilot in the same accounts] | Partner margin and channel conflict; these partners also sell Copilot | MS-CM-04 |
| MS-EC-05 | P1 | G-MS-19 | BET-4 | Claude on Agent Platform for the Korean enterprise accounts and reseller-bought customers that Claude on Foundry excludes (IG-CC-11) [35]. First confirm [INPUT: Agent Platform terms for Korean enterprise accounts] | Grows a rival model's share | re:Invent EC-01, D4 |
| MS-EC-06 | P2 | G-MS-20 | BET-4, BET-1 ext. | A reseller channel for small and mid-sized buyers in JAPAC (IG-CC-15) | Reseller margin and less direct control | MS-CM-02 |
| MS-EC-07 | P1 | G-MS-19 | BET-4, MS-BET-1 option | Name at least one Japanese systems integrator to deliver and support Gemini Enterprise over Microsoft 365 in Japanese (IG-CC-16). [INPUT: Japanese integrator pipeline and terms] | Partner margin. The integrator stays in Microsoft's skilling program and keeps selling Copilot | MS-PE-07 |

### Executive engagement

| ID | Priority | Gaps | Bets | Action | Trade-off | Depends on |
|---|---|---|---|---|---|---|
| re:Invent EX-01 to EX-04 | P0 (unchanged) | G-MS-12, G-MS-03, G-MS-14 | All | D1 by 2026-12-19, D6 by day 30, D3 by 2026-12-31, D2 by 2026-12-28. The Microsoft additions are in section 6 | As in re:Invent | — |
| re:Invent EX-05, EX-06 | P1 (unchanged) | Claude channels, G-MS-15 | All | D4 (Anthropic posture) and D7 (long-term-support line and naming freeze) | As in re:Invent | — |
| MS-EX-01 | P0, inside MS-P0-1 | G-MS-07 | Coding play | Approve the Antigravity continuity commitment before 2026-12-15: product and contract stability for the longer of 36 months or the customer's current contract term plus 12 months, written into contracts; no renames; CLI included. It extends re:Invent D7 to developer tools | Longer support cost, and less freedom to consolidate or restructure the line | — |
| MS-EX-02 | P1 | G-MS-03, G-MS-06 | MS-BET-1, coding play | Decide MS-D1: whether Gemini goes inside Foundry and Microsoft 365 Copilot | See MS-D1 | re:Invent P0-6 |
| MS-EX-03 | P1 | G-MS-05, G-MS-08 | MS-BET-1, BET-2 | Decide MS-D2: the posture toward Agent 365 and Entra | See MS-D2 | — |
| MS-EX-04 | P0 | G-MS-01 | MS-BET-1, BET-1 ext., BET-2 | Decide MS-D3, the scope of a single AI commitment, by 2027-01-04 | See MS-D3 | — |
| MS-EX-05 | P1 | G-MS-14 | BET-1 ext. | Decide MS-D4: contractual price protection with a flat seat | See MS-D4 | re:Invent EX-04 |
| MS-EX-06 | P1 | G-MS-21 | BET-4 | Decide MS-D5: Gemini in Workspace data regions | See MS-D5 | — |
| MS-EX-07 | Deliberately concede | G-MS-01, G-MS-04, G-MS-05, G-MS-09, G-MS-18 | — | Approve the concessions in section 4 | See section 4 | — |
| MS-EX-08 | P1 | G-MS-02 | MS-BET-1 | Read the CMA's final decision (2027-02-13) into MS-BET-1 as context only [48]. The EU DMA case concerns Azure as a cloud gatekeeper, not Microsoft 365 [49]. Engage through the normal regulatory process where third-party access to the Microsoft 365 estate is at issue. No bet or kill criterion rests on a regulatory outcome | Draws attention to Alphabet's own regulatory exposure in search and ad tech | — |

## 3. P0 detail

### Sequence across the P0s

| Window | Dates | Milestones |
|---|---|---|
| Days 0–10 | To 2026-12-15 | Re:Invent P0-2: Argon auto-route opt-in or deferred, and the no-silent-substitution rule published. MS-P0-1: Antigravity continuity commitment approved and published |
| Days 11–30 | To 2027-01-04 | Re:Invent D1 (2026-12-19), D2 (2026-12-28) and D3 (2026-12-31). MS-P0-1: Jules users exported or migrated, and the Antigravity entitlement named with prices and the parity statement published by 2026-12-31. MS-PE-03a (P1, dated): MIP-label preservation in migration shipped or publicly reset by 2026-12-31. MS-D3 decided by 2027-01-04. MS-PE-01 and MS-CM-01 gates read by 2027-01-04. Re:Invent P0-4 reproduction run on Foundry as well. Baselines for every P0 metric, including P0-6's commercial targets |
| Days 31–60 | To 2027-02-03 | Re:Invent P0-1: published limits and the 429 and availability SLO. Re:Invent P0-3: Neon ungating date and the latency SLO extended to Gemini 4. MS-P0-1: assisted migration, or extension to the end of the contract term, offered to every Code Assist entitlement holder. MS-D3: the single commitment in contracts for renewals in the quarter. MS-PE-06: latency commitment terms drafted |
| Days 61–90 | To 2027-03-05 | Re:Invent P0-3: Live GA on Agent Platform. MS-P0-1: migration share read, and a plan for the rest before 2027-03-31. The CMA decision (2027-02-13) is read into MS-BET-1 as context. Re:Invent P0-6: Agent Platform revenue by model family reported monthly, and the next Gemini update measured against Sol and Astra |

### MS-P0-1. Developer-tool continuity (new)

**Actions:** MS-PE-05, MS-CM-03 and MS-EX-01. **Gaps:** G-MS-07, with G-MS-06 and G-MS-15. **Bets gated:** the coding play. It also supports Gemini Enterprise renewals in BET-1 extended and the MS-BET-1 option, because the Code Assist entitlement sits inside those editions.

**Why P0 (dated changes hit existing customers inside the window).**
- **Google's dated retirements.**
  - Jules has been read-only since mid-November, and its shutdown is reported for 2026-12-31 (FACT, M) [64]. That is 26 days away.
  - Gemini Code Assist stopped selling on 2026-10-09, and its Gemini Enterprise entitlement ends on 2027-03-31 (FACT, H) [46].
  - Firebase Studio shuts on 2027-03-22 (FACT, M) [65].
  - The Gemini CLI is being sunset in favor of the Antigravity CLI (FACT, H) [67].
- **Where displaced developers land.** The default alternative sits inside Microsoft's editor and code host.
  - GitHub Copilot has 75M VS Code installs [71] and is used by 58.7% of AI-tool users (INDEPENDENT, M) [43].
  - Gemini Code Assist reached 5.8M VS Code installs before it was retired from sale (FACT, M; `06`). Installs are not customers. [INPUT: Code Assist entitlement holders and paid accounts on 2026-10-09]
  - Gemini 4 models are also GA inside GitHub Copilot [75], and Claude Code and Cursor are the larger independent destinations.
- **The window cuts both ways.**
  - GitHub moved to usage-based AI credits on 2026-06-01 [72], and developers threatened to leave (INDEPENDENT, L) [47].
  - GitHub Copilot's workplace share fell from 29% to 21% (INDEPENDENT, L) [44].
  - Antigravity has 2.4M weekly active users (GOOGLE-CLAIM) and has been GA in Gemini Enterprise since 2026-10-20 [45][14].
- **Why this is P0 and not P1.**
  - `06` says this "extends re:Invent P0-2 to developer tools at the same priority". Re:Invent P0-2 qualified on the dated-change test, and this meets the same test.
  - `05` suggested P1 (MS-3) because it found no measured loss.
  - The Microsoft evidence also raises the Code Assist half of re:Invent CM-04 from P1 to P0, because it shows where displaced users go.
  - A 30-day verification gate protects against over-rating.

**The actions.**
1. By 2026-12-15, publish an Antigravity continuity commitment covering the IDE, the CLI and the Gemini Enterprise entitlement:
   - product and contract stability for the longer of 36 months or the customer's current contract term plus 12 months, written into contracts;
   - no renames;
   - at least 6 months' notice of any retirement in the developer line, with a named successor.
2. By 2026-12-31, name the Antigravity entitlement that replaces Code Assist in each Gemini Enterprise edition, with published prices (MS-CM-03).
3. By 2026-12-31, publish a parity statement for Antigravity against Code Assist Enterprise on data use, IP indemnity and private-repository customization.
4. Offer assisted migration with credits to every Code Assist entitlement holder before 2027-03-31. Any holder may instead extend the Code Assist entitlement to the end of its current contract term on request. Give Jules users export and migration before 2026-12-31, and migrate Firebase Studio projects before 2027-03-22.
5. Make no further retirements in the developer line without a named successor and 6 months' notice.

**Accountable function.** Developer products (Antigravity) product management, with Gemini Enterprise product management for the editions and Cloud AI pricing for the entitlement price. Leadership approves the commitment (MS-EX-01).

**Measurable outcomes.**

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Continuity commitment | A published commitment covering product, name, contract and notice for Antigravity and its CLI | None | Published by 2026-12-15 |
| Named replacement entitlement | Each Gemini Enterprise edition that included Code Assist names its Antigravity entitlement and price | Not named; the Code Assist entitlement ends 2027-03-31 [46] | Named for every edition by 2026-12-31 |
| Parity statement | Antigravity against Code Assist Enterprise on data use, IP indemnity and private-repository customization | None | Published by 2026-12-31 |
| Migration share | Share of accounts that held the Code Assist entitlement on 2026-10-09 and are now active on Antigravity or hold an Antigravity entitlement | [INPUT: baseline at day 30] | Rising every 30 days. [INPUT: target share] by 2027-03-31 |
| Lost accounts | Share of those accounts with no Antigravity or Code Assist usage 30 days after their entitlement ends, with the reason recorded where known | [INPUT: baseline] | Below baseline. Each lost account is coded by destination tool where the customer says |
| Notice for developer-product retirements | Minimum notice before a developer product stops working | [INPUT: notice given for Jules, Code Assist and Firebase Studio] | At least 6 months for every retirement announced after 2026-12-15 |
| Antigravity weekly active users | Weekly active users by segment, reported monthly | 2.4M (GOOGLE-CLAIM, July 2026) [45]; [INPUT: current, by segment] | At or above baseline through the migration |

**Milestones.**

| Day | Date | Milestone |
|---|---|---|
| 10 | 2026-12-15 | Continuity commitment approved and published |
| 26 | 2026-12-31 | Jules users exported or migrated. The Antigravity entitlement named, with prices, for every Gemini Enterprise edition. The parity statement published |
| 30 | 2027-01-04 | Baselines for every metric. Verification gate read: the size of the Code Assist entitlement base and its migration status [INPUT] |
| 60 | 2027-02-03 | Assisted migration and credits, or extension to the end of the contract term, offered to 100% of entitlement holders. First read of migration share and lost accounts |
| 90 | 2027-03-05 | Migration share read. A named plan for every unmigrated account before 2027-03-31. Firebase Studio migrations scheduled before 2027-03-22 |

**Trade-off.** Longer support cost and less freedom to consolidate. The commitment limits Google's freedom to restructure the developer line again, and contract-term extensions keep Code Assist alive for some customers. Migration credits cost revenue. `05` notes that a lifecycle commitment slows future consolidation.

**Who else benefits.** Anthropic, because Antigravity's paid plans include Claude [45]. Microsoft benefits if migration fails, and also if Antigravity's GitHub integration (MS-4) makes GitHub more central.

**Leading indicators.**
- Migration support cases and their time to resolution.
- Antigravity seat activations in Gemini Enterprise accounts.
- GSI migration bookings.
- GitHub Copilot named as the destination in lost-account reasons.
- Public developer commentary on Google's developer-tool continuity.

**Kill or adjust criteria.**
- The commitment itself has no kill criterion. Notice and continuity hold whatever the migration numbers show.
- If the day-30 gate shows the entitlement base is immaterial or already migrated [INPUT], downgrade the migration program to P1 and keep the commitment.
- Any Code Assist entitlement holder may extend to the end of its current contract term on request, whatever the migration share. *Trade-off:* that keeps a retired product alive and contradicts the stop list for a defined period.

### Carried re:Invent P0s: what the Microsoft evidence adds

Each block below keeps the re:Invent priority, accountable function, metrics, milestones and kill criteria. It lists only the Microsoft additions. The full blocks are in re:Invent `09` section 3.

**re:Invent P0-1. Capacity, quota and reliability terms (the gating P0).**
- **Accountable function:** unchanged. Cloud AI infrastructure capacity planning, with Agent Platform product management. Leadership sets D1.
- **Microsoft evidence.**
  - Foundry Models sold by Azure and Agent Service offer 99.9% availability, with credits of 10% below 99.9% and 25% below 99%. Claude, billed through Azure Marketplace, may sit outside that term.
  - From December 2026, Foundry adds a financially backed latency SLA for Provisioned Managed and Priority Processing deployments. It pays a 10% credit; the per-model targets and GPT-6.2 coverage are not published (FACT, M) [50].
  - Google offers 99.5%, and its latency SLO names only Gemini 2.5 models (FACT, H) [51]. Neither vendor has a verified latency term on its current flagship (FACT, M).
  - Microsoft is also supply constrained (MSFT-CLAIM) [63], as is Google (GOOGLE-CLAIM) [27].
  - Microsoft's 24-hour Microsoft 365 outage shows that contract terms are not delivered reliability (FACT, H) [52].
- **Added action:** MS-PE-06 (P1).
- **Added metric:** latency commitment coverage.
  - Definition: the share of committed Provisioned Throughput customers on current Gemini models covered by a financially backed latency commitment.
  - Baseline: none; the SLO names only Gemini 2.5 [51].
  - Target: terms drafted by day 60 and published by day 90, in contracts from 2027 Q2, sized to [INPUT: headroom capacity planning can back].
- **Added milestones.**
  - Day 30: latency headroom entered as a claimant in D1.
  - Day 60: latency SLO extended to Gemini 4 (re:Invent P0-3), and commitment terms drafted.
  - Day 90: terms published for committed customers.
- **Added trade-off:** reserved headroom lowers utilization, and credits create direct financial exposure when capacity is short.
- **Added leading indicator:** RFPs and vendor-risk reviews that score contractual latency [INPUT].
- **Kill or adjust:** re:Invent criteria apply. If capacity cannot back a financially backed commitment, publish the SLO without credits and say so.

**re:Invent P0-2. Price and lifecycle predictability policy.**
- **Accountable function:** unchanged. Cloud AI pricing, with Cloud billing product management and Google DeepMind release management.
- **Microsoft evidence.**
  - Microsoft has moved to seat plus metered credits [4][5].
  - GitHub's usage-based billing drew threatened exits from developers (INDEPENDENT, L) [47]. Whether enterprise buyers react the same way is not evidenced.
  - Predictability is an advantage over Microsoft only if Google handles its own dated changes [62]:
    - the Argon route on 2026-12-15;
    - the Flash list price doubling on 2027-01-01;
    - cache writes billed from 2027-01-12;
    - failed-output billing since 2026-11-13.
  - A user reported a budget alert about 10 hours late on a $76K bill (OTHER-CLAIM; single report) [74].
- **Added actions:** MS-CM-02 (flat seat, P1) builds on the policy. MS-P0-1 applies the same notice rule to developer tools.
- **Added metric:** Workspace and Gemini Enterprise price or entitlement changes announced with less than 6 months' notice.
  - Baseline: [INPUT].
  - Target: zero after the policy date.
- **Added milestones.**
  - Day 30: MS-CM-02 terms drafted on the same policy, ready for renewals after the Copilot Business promotion ends on 2026-12-31.
  - Day 60: MS-CM-02 published, if MS-D4 approves.
  - Day 90: first read of renewals in firms of 300 users or fewer.
- **Added trade-off:** a seat commitment also limits metering later.
- **Added leading indicator:** Copilot Credits or usage billing named in Google's competitive deal notes [INPUT].
- **Kill or adjust:** unchanged.

**re:Invent P0-3. Enterprise-ready frontier models.**
- **Accountable function:** unchanged. Agent Platform product management, with Google DeepMind release management.
- **Microsoft evidence.**
  - Foundry sells Claude Fable 5.2, Opus 5.5 and GPT-6.2 (GA per keynote and InfoQ) [60].
  - Neon is gated to "verified enterprise customers in select regions" [54].
  - Gemini 4 Live is not on Agent Platform, and W4's Google advantage depends on it (`12`).
- **Added metric:** Gemini 4 availability in Gemini Enterprise locations outside global, us and eu [31][32].
  - Baseline: none.
  - Target: Japan (MS-PE-07), sized to [INPUT: capacity].
- **Added milestones:** none beyond re:Invent. MS-PE-07 follows the re:Invent PE-04 gate.
- **Added trade-off:** none.
- **Added leading indicator:** Foundry wins citing GPT-6.2 or Claude Fable availability [INPUT].
- **Kill or adjust:** unchanged.

**re:Invent P0-4. Claude cost per task on Agent Platform: verify and fix.**
- **Accountable function:** unchanged. Agent Platform partner-model product management, with Cloud AI pricing.
- **Microsoft evidence.**
  - AA measured Sonnet 5.5 Max at $8.91 per task on Azure and $14.47 on Google, but Azure's error rate was 6.2% against Google's 1.3%.
  - Opus 5.5 Max was $11.43 against $11.79 (INDEPENDENT, M) [69][70].
  - Google's endpoint was the dearest on every AA setting, at Max and low effort. Sonnet at low effort cost $1.03 a task on Google against $0.48 on Azure, and $14.66 against $9.50 per successful task.
  - List and cache prices are identical on both platforms (`12`), so the cause is unexplained. It is Insufficient evidence until reproduced.
- **Added metric:** Claude cost per task by channel.
  - Definition: the same harness and two effort levels on Agent Platform, Foundry and Anthropic's API.
  - Baseline: the AA figures above.
  - Target: reproduced or refuted by day 30.
- **Added milestone.** Day 30: three-channel reproduction published internally.
- **Added trade-off:** none beyond re:Invent. Engineering time on a rival's model, and a fix benefits Anthropic.
- **Added leading indicator:** none.
- **Kill or adjust:** unchanged. If the gap does not reproduce, close the item.

**re:Invent P0-5. TPU 8 GA or a public reset by 2026-12-31.**
- **Accountable function:** unchanged. Cloud TPU product management, with Cloud AI infrastructure capacity planning. Leadership decides D3.
- **Microsoft evidence.**
  - Maia has no rentable SKU or price [26]. Maia 300 is for Microsoft's own products (MSFT-CLAIM) [25]. Microsoft's answer to TPU sales is NVIDIA capacity, not Maia.
  - In MLPerf Training v6.1, Ironwood's largest submission used about 42% fewer accelerator-minutes than Azure's GB200 (FACT, H for times; ESTIMATE, M for ratio) and about the same as NVIDIA's GB300 (235.5 accelerator-hours against Ironwood's 232.1) [21][22]. Ironwood is about 2x cheaper at list before any efficiency credit, and up to 3.8–3.9x if the MLPerf ratio carries over (ESTIMATE, L) [23][24]. Azure already deploys GB300 at volume, so the lead over Azure is Transient to Medium.
  - TPU 8t and 8i were promised "GA later this year" [28].
  - Neither company has an Inference result for these chips.
- **Added metric:** none.
- **Added milestones:** none. Re:Invent PE-11 (P1) covers the inference result.
- **Added trade-off:** none.
- **Added leading indicator:** lab and AI-native compute deals in which Azure is the named alternative [INPUT].
- **Kill or adjust:** unchanged.

**re:Invent P0-6. Agentic and coding model quality and efficiency, measured commercially.**
- **Accountable function:** unchanged. Google DeepMind model development, with Cloud AI product management. Leadership decides D6.
- **Microsoft evidence.**
  - Claude runs much of Copilot's frontier work [8].
  - Foundry sells Fable (AA 65) and Astra (62). Neon scores 62 at $6.44 per task, against Astra's $4.00.
  - GPT-6.2 Sol scores 57 at $1.01, against Hydrogen's 54 at $3.16 (INDEPENDENT, M) [19].
  - On the Arena Agent Index, Neon scores 1313.3 against Fable's 1435.3 [20].
  - Microsoft's MAI models have no AA score.
  - A benchmark lead is not the commercial fix. Gemini 3 Pro led AA at its November 2025 launch, and Google's share of enterprise LLM API spend still fell from 21% to 9% (INDEPENDENT, M) [76]. A model lead wins API and AI-native buyers, not Microsoft 365 accounts (HYPOTHESIS, M).
- **Changed targets.**
  - Primary, commercial: Google's share of enterprise LLM API spend back above its 2025 level (21%) in the next Menlo cycle; Agent Platform revenue by model family, reported monthly [INPUT: baseline]; and Pro-tier Gemini models GA on SLA terms within 30 days of launch.
  - Secondary: a Gemini model on AA's cost frontier, measured against GPT-6.2 Sol and Astra at a matched index score. Baseline: the figures above.
- **Added milestones.** Day 30: commercial baselines set. Day 90: the next Gemini update is measured against Sol and Astra as well as Claude.
- **Added trade-off:** commercial targets depend on capacity and pricing as well as models, so P0-6 shares its outcome with P0-1 and P0-3.
- **Added leading indicator:** Foundry deals that cite Sol's cost [INPUT].
- **Kill or adjust:** unchanged.

### Microsoft 365 coexistence: P1, with a 30-day gate (MS-PE-01)

- **Why it is not P0.**
  - The bet it serves, MS-BET-1, is a gated option that Microsoft can cap cheaply (`08`). Coexistence spend also raises the value of E5, E7 and Agent 365 before it earns Google revenue.
  - `06` rates the gap High, and Critical if the gate finds coexistence or labels as a blocker. That is a severity rating, not evidence of a loss.
  - Copilot is approved or in use at 73% of US firms with 5,000+ staff, against 47% for Gemini (INDEPENDENT, M) [10]. The survey shows adoption, not lost Google deals.
- **The gap is real.**
  - Google's full Microsoft 365 data store went GA on 2026-11-19 [14].
  - No Outlook, Teams or Office add-in was found.
  - The Gemini agent's Microsoft 365 surface has no dated release [18].
  - MIP-label preservation in migration is promised, not shipped [16]. No public commitment exists for label-aware retrieval when Gemini Enterprise reads Microsoft 365 content (MS-PE-03b).
  - Microsoft IQ claims 350+ connectors (MSFT-CLAIM); Gemini Enterprise advertises "over 100" (GOOGLE-CLAIM) [7][14].
  - For regulated buyers, `06` lists eleven controls in its coexistence checklist, from retention and eDiscovery to a third-party-risk review.
- **The gate.** By 2027-01-04, review [INPUT: Gemini Enterprise opportunities in Microsoft 365 estates lost, stalled, disqualified at security or architecture review, or not pursued since 2026-07-01, with reason codes], plus structured input from at least [INPUT: number] regulated design-partner customers. Promote to P0 if either shows coexistence or labels as a blocker. Treat missing data as unknown, not as no loss.
- **The same rule for MS-CM-01.** Promote MS-CM-01 to P0 if the same review finds deals lost to enterprise-agreement bundling.
- **If promoted.**
  - Day 60: an Outlook and Teams add-in in preview with design partners.
  - Day 90: a GA date published, and a committed date for MS-PE-03b.
  - Measure pilot-to-paid conversion in MS-GT-01 accounts over the following two quarters. That is the MS-BET-1 promotion gate in `08`.
- **Trade-off.** Dependence on Microsoft's APIs and add-in policies. It makes staying on Microsoft 365 easier, which cuts against Workspace switching.
- **Who else benefits.** Microsoft keeps the suite and Entra. It also earns Agent 365 revenue where customers register Google agents. In the first 12 months Microsoft's gain is likely larger than Google's (HYPOTHESIS, M), so fund the work in stages (section 7).

## 4. Deliberately concede

| Concession | Gap | Why concede | Opportunity cost of not conceding | What Google does instead | What would reopen it |
|---|---|---|---|---|---|
| Head-on displacement of Microsoft 365 in E5 and E7 estates, including productivity seats in Nikkei 225 accounts that run Microsoft 365 | G-MS-01, G-MS-04 | The suite base, the enterprise agreement and workforce identity are rated Structurally disadvantaged (`03`). In E5 accounts, bundled capabilities cost nothing at the margin. Copilot is at 73% in firms of 5,000+ staff [10]. E7 claims "millions of paid seats" (MSFT-CLAIM) [2]. Microsoft wins W3A on fit (`12`) | Field and partner effort on suite migrations with low odds. A hostile pitch also undermines the coexistence play (MS-BET-1), which needs Microsoft's APIs and the customer's Microsoft team | Coexist: MS-GT-01 and the seats-without-Copilot offer (MS-CM-04). Leave switching to firms of 300 users or fewer without an enterprise agreement (MS-GT-02) | A formal suite RFP at enterprise-agreement renewal. Microsoft restricting third-party access, which would make switching the only route |
| Head-on displacement of E5 security bundles (Sentinel features and Security Copilot) | G-MS-01 | E5 includes Security Copilot and, for eligible customers, Sentinel features (FACT, H) [61][6] | Security-operations sales effort against a bundled marginal price of zero | Wiz for multicloud posture [57]. Google Security Operations where no E5 is held | Microsoft unbundles security from E5, or prices it separately at renewal |
| A Dynamics or Power Platform equivalent | G-MS-18 | Business applications are rated Structurally disadvantaged (`03`). Microsoft put Dynamics, and Salesforce in preview, into Copilot [41] | Years of build with no installed base, while partners already hold the systems of record | Co-sell with Salesforce and contact-center vendors (MS-EC-02) [40]. Agent integrations with SAP, ServiceNow and Workday (MS-EC-03). Workflow Builder for workflows that employees build | A major business-applications partner moves to Microsoft-exclusive terms |
| A Windows or endpoint play, including workforce identity and endpoint management | G-MS-05 | The Windows endpoint, workforce identity and endpoint management are rated Structurally disadvantaged (`03`). Entra is Microsoft's control plane | An operating-system and identity build. It would also conflict with the Entra federation that MS-BET-1 needs | Federate to Entra (MS-PE-02). Gemini in Chrome is GA for Google Workspace plans [17]; whether it is available to Gemini Enterprise users without Workspace accounts was not verified [INPUT]. Chrome on managed Windows is governed by the customer's Intune and Edge policies, and it is blocked for HIPAA BAA customers. Use Chrome as a surface for MS-BET-1 only once that entitlement is confirmed | Microsoft's Windows agent features slip past their 2027-03-31 re-check (`04`) and Chrome becomes the de facto agent surface [INPUT: Chrome Enterprise agent usage] |
| A Purview equivalent | G-MS-09 | Estate-wide data governance is rated Structurally disadvantaged (`03`). Customers use Purview as their policy source | A governance product that customers would not adopt over their existing one | Preserve MIP labels in migration (MS-PE-03a) and honor Purview labels when reading Microsoft 365 (MS-PE-03b) | A segment that demonstrably rejects Purview as its policy source |
| Code hosting (a GitHub alternative) | G-MS-06 | GitHub claims more than 225M developers (MSFT-CLAIM) [42]. VS Code is the default editor | Platform build in a market where Google's coding product line is mid-consolidation (`03`) | Gemini inside third-party coding tools (MS-EC-01) and Antigravity's GitHub integration | — |
| Mainland China | — | Google has no mainland region [58]. Azure runs there as a separate instance operated by 21Vianet [59]. Anthropic does not serve mainland China (`13`). The business is exposed to export-control and political action (HYPOTHESIS, M) | Legal, political and capital cost with no route to Gemini or Claude in-country | Serve outbound Chinese firms in their target markets with infrastructure and open-weight model prices (`13`, P2), subject to policy and reputational review | A change in Google's policy |
| OpenAI's proprietary models | G-MS-11 | Contractual. Microsoft holds model rights to 2032, and AWS distributes OpenAI Frontier [53]. Re:Invent EX-08, unchanged | Executive time with no path to a deal | Compete with Gemini plus Claude. Govern multi-model traffic through the cross-cloud gateway (re:Invent PE-07) | A change in OpenAI's distribution terms |
| AMD GPU parity | G-MS-25 | Low severity in `06`. Demand evidence is thin | Capital in a second GPU line while capacity is short | TPU and NVIDIA | Named customer demand for AMD on Google Cloud [INPUT] |
| Dollar-for-dollar investment pledges in JAPAC | G-MS-20 | Microsoft's headline JAPAC pledges total about US$56B against Google's US$34B (ESTIMATE, M; `13`). A pledge is not capacity | Headline spending that does not change in-region AI serving | Put announcements where Google has a region but serves no AI in-region, each paired with a dated in-region Gemini commitment (`13`) | Governments make headline pledges a procurement criterion |

## 5. Stop doing

| Stop | Evidence | What it frees | Trade-off |
|---|---|---|---|
| Retiring developer products without a named successor and 6 months' notice | Code Assist stopped selling on 2026-10-09 and its entitlement ends 2027-03-31. The Gemini CLI is being sunset. Jules shuts down 2026-12-31 (M). Firebase Studio shuts 2027-03-22 [46][64][65][67] | Developer trust, and the sales time spent explaining migrations (MS-P0-1) | Slower consolidation of the line |
| Top-level renames (re:Invent stop, unchanged) | Agentspace became Gemini Enterprise and is now marketed as "Gemini for business". NotebookLM Enterprise was renamed twice in 2026 [14]. Microsoft renames products too (`05`), so naming stability is a parity requirement, not an edge | Re-certification cost for customers and partners | Less room to reposition |
| Bundle promises Google cannot keep, and claims of price transparency | Workspace's "no add-ons" claim held about five months before a paid add-on launched (ledger W-003). Workspace list prices rose 17–22% with the Gemini bundle (re:Invent). Enterprise edition prices and overage rates are not published | Credibility for contractual price protection (MS-CM-02) | Fewer headline claims |
| Undated or "will allow" announcements for Microsoft-estate features | Office file editing in Gmail was announced as "will allow". The Chrome DLP MIP integration was announced without a stage. The Gemini agent's Microsoft 365 surface has no date. MIP-label preservation was promised "by end of year" [16][18] | Credibility in Microsoft-estate deals, where buyers compare against GA Microsoft features | Less demand captured before launch |
| Attack lines where Google's own record is weaker | `04` advises against attacking Microsoft on renames, developer-tool continuity, "soon", capacity, adoption metrics or latency terms. Of Google's 23 new ledger entries, 10 are DELIVERED, 5 DELAYED and 4 DEPRECATED-REPOSITIONED. Of Microsoft's 47, 19 are DELIVERED, 2 DELAYED and 5 DEPRECATED-REPOSITIONED (`04`) | Sales credibility, and no invitation to reciprocal attacks | Fewer competitive talking points |
| Using the November outage as an attack | The Microsoft 365 outage lasted about 24 hours [52]. Microsoft declared a "Code Red" [73]. No Google incident of that length in 2025–26 was found (`12`), but that is absence of evidence, not proof | Avoids a claim that reverses at Google's next incident | Gives up a vivid argument. Use it only as a resilience-design point |
| Leading with suite migration in Microsoft 365 accounts under an enterprise agreement during its term | Copilot is at 73% in firms of 5,000+ staff [10]. A suite migration takes about 12 weeks (`12`). `13` recommends the same | Field effort for MS-GT-01 and MS-GT-02 | Fewer Workspace switches in large accounts |
| Removing models from in-country locations without a successor in the same location | Gemini 2.5 Pro was removed from Gemini Enterprise in Japan on 2026-10-20 (`13`) | Regulated buyers' trust (BET-4) | Serving cost for older models |
| Counting Android, YouTube or Search as enterprise AI channels (re:Invent stop, narrowed) | Not supported by `05`, hypothesis G. This narrows the re:Invent stop, which included Chrome, because Chrome is the only Google surface on Windows desktops (05-G). Chrome counts only once the Gemini Enterprise entitlement is confirmed | Planning effort for partner-led deployments | — |
| The other re:Invent stops, unchanged | Launch promotions that end in a step-up; parallel short-lived model versions; billing failed outputs; indefinite frontier previews; undated hardware announcements (re:Invent `09` §5) [62] | As in re:Invent | As in re:Invent |

## 6. Decisions required from leadership

### MS-D1. Gemini inside Microsoft's surfaces

Microsoft's catalog carries OpenAI's and Anthropic's models. Gemini is absent from Foundry and Microsoft 365 Copilot. It is already listed GA inside GitHub Copilot: Gemini 3.8 Flash and Gemini 4 Neon, Hydrogen, Carbon and Argon (FACT, H for the listing; plans not verified) [75]. So offering Gemini in GitHub Copilot is the status quo. [INPUT: Gemini's terms, token share and revenue inside GitHub Copilot]. Decision-1.1, Copilot's router, is built on Google's open Gemma 4 (FACT, H) [9]. That shows Microsoft uses open weights, Google's included, without payment; it earns Google no revenue. If Gemini ran inside Microsoft 365 Copilot, Microsoft would hold the customer, the governance and the commitment. That is outcome (ii) in `05`-B rather than variant (iii).

| Option | Effect | Trade-off |
|---|---|---|
| A. Conditional (recommended). Keep Gemini off Foundry and out of Microsoft 365 Copilot only while Gemini leads Claude Fable and GPT-6.2 on an independent agentic index or on cost per task. Keep Gemini in GitHub Copilot and other third-party coding tools. Prepare option B terms now, for use if the 2027-03-31 re-rank shows no Gemini lead | Protects the MS-BET-1 option while Gemini differentiates. Earns coding consumption where Google concedes the code host | Gemini leads on neither today, so withholding costs Google token revenue and costs Microsoft nothing. Customers standardized on Azure must onboard Google as a new supplier to evaluate Gemini, while Claude and GPT arrive under their existing Azure contract. `05` calls that friction the largest barrier for a second vendor, and it falls on the customer |
| B. Supply Gemini wherever Microsoft will carry it | Widest reach and the most token revenue | Gemini becomes one model among many under Microsoft's governance, drawn down from the AI Flex Plan [4]. It undoes the MS-BET-1 option |
| C. Gemini in no Microsoft surface | The clearest Gemini-first position | Gives up coding distribution, where Google owns no host (G-MS-06), and reverses the status quo in GitHub Copilot |
| D. Gemini as an API on Foundry only, excluded from Microsoft 365 Copilot. Review on 2027-03-31 | Removes the new-supplier friction for Azure-standardized customers, and keeps Microsoft 365 Copilot free of Gemini | Microsoft holds the commitment and the governance for that usage |

### MS-D2. Posture toward Agent 365 and Entra

| Option | Effect | Trade-off |
|---|---|---|
| A. Interoperate (recommended). Federate agent identity to Entra, register Google agents in Agent 365 where customers require it, and take Google's cross-cloud gateway to GA for Google-built and multicloud agents | Google agents pass security review in Microsoft estates. Google's own plane covers what Agent 365 does not | Agent 365 becomes the inventory of record in Microsoft estates, and Microsoft earns governance revenue ($15 a user-month, or inside E7) [2]. Customers pay that cost to govern Google agents; consider a Gemini Enterprise credit for it [INPUT: commercial approval] |
| B. Compete as the estate-wide control plane | One Google plane across clouds | It would set Google's Limited Preview against Microsoft's GA product [39][2]. Workforce identity is Structurally disadvantaged for Google (`03`) |
| C. Ignore Agent 365 | No dependence on Microsoft | Google agents stall in security review, and MS-BET-1 stalls with them |

### MS-D3. Scope of a single AI commitment (P0 decision by 2027-01-04)

Microsoft's AI Flex Plan lets one monetary commitment fund Copilot Credits, Foundry, GitHub AI and Security Copilot (FACT, H) [4]. Its discount terms were not captured. It commits AI budgets at each enterprise-agreement renewal (HYPOTHESIS, M), which is why `06` rates G-MS-01 Critical (provisional) and this decision is P0. Whether one Google commitment can fund Workspace, Gemini Enterprise and Agent Platform together was not verified (`06`).

| Option | Effect | Trade-off |
|---|---|---|
| A. One commitment across Agent Platform, Gemini Enterprise, Workspace and Antigravity, with product-level reporting (recommended) | Answers the AI Flex Plan in procurement at each renewal | Lower price realization and less visibility of product-level losses. Revenue-recognition complexity [INPUT] |
| B. Agent Platform and Gemini Enterprise only | Simpler to run | Workspace stays separate, which is a weaker answer to E5 and E7 procurement |
| C. Status quo | No change to price realization | Google competes against committed Microsoft money in every account |

### MS-D4. Contractual price protection with a flat seat

| Option | Effect | Trade-off |
|---|---|---|
| A. Write it into contracts (recommended). Workspace already includes Gemini from $7 a user-month [12]. Everyday AI is included in Workspace and Gemini Enterprise seats with no per-action meter for the full contract term, with a stated maximum increase at first renewal. Agents above the pooled credit bill at published rates with customer-set caps. Offer it to firms of 300 users or fewer first, and above that only once enterprise prices, overage rates and GA spend caps are published. Commit only to what Google is sure it can keep | Turns W3B's per-seat price gap ($35 against $14, 2.5x at list) into a contractual counter-position to seat-plus-credits. Erasing it takes 60% off Microsoft's suite plus AI, or 100% of the AI seat (`12`). Once the Google customer adds Gemini Enterprise Business for agents, the two cost the same | A flat seat transfers usage risk to Google, which is itself raising model prices in 2027 [INPUT: serving cost per Workspace user-month at the 90th usage percentile]. It limits metering later. A breach would repeat W-003 |
| B. Match Microsoft's credits model | Revenue from heavy use | Gives up the counter-position and copies Microsoft |
| C. Say nothing | Keeps options open | Buyers assume Google will meter as Microsoft does, and the price lead goes unmarketed |

### MS-D5. Gemini in Workspace data regions

Workspace processing can be locked to the US or EU, but Gemini features are excluded from the Data Region Edition [36]. Microsoft's EU Data Boundary covers Microsoft 365 Copilot (`03`).

| Option | Effect | Trade-off |
|---|---|---|
| A. Bring Gemini into the Data Region Edition by a dated milestone; add APAC data regions later as P2 (recommended) | Regulated EU buyers can compare like with like | In-region serving capacity, and slower feature rollout in the EU |
| B. EU only | Covers the largest regulated suite market | US public-sector buyers on the US data region stay excluded |
| C. Status quo | No new serving cost | Regulated EU buyers compare Gemini outside the boundary with Copilot inside it, and choose Copilot |

### re:Invent decisions: what the Microsoft evidence adds

| Decision | Recommendation in re:Invent | What the Microsoft evidence adds | Change |
|---|---|---|---|
| D1. 2027 capacity allocation (by 2026-12-19) | C. Rank by margin, fix the anchor tranche, floor the rest | Two claimants: latency headroom (MS-PE-06) and in-country Gemini 4 in APAC (MS-PE-07, MS-PE-08). Ironwood's MLPerf parity with GB300 and lead over Azure's GB200 support the BET-3 tranche [21][22]. A tranche for OpenAI is the BET-3 outcome that would cost Microsoft most, and it would strengthen Gemini's largest model rival | None |
| D2. Flash price level (by 2026-12-28) | B. Decide on December data | The flat-seat counter-position (MS-D4) depends on Google not repeating step-ups. JAPAC exposure is highest where list price matters (`13`) | None |
| D3. TPU 8 GA or reset (by 2026-12-31) | A, or B if A lacks usable capacity | Maia has no rentable SKU [26]. Microsoft's answer is NVIDIA capacity, including GB300 at volume, so the price-performance lead depends on TPU 8 | None |
| D4. Anthropic posture | A. Deepen, bounded by P0-4 and P0-6 | Anthropic has committed $30B to Azure compute [29], and Claude runs much of Copilot's frontier work [8]. Claude on Foundry excludes APAC, Korean Enterprise accounts and reseller subscriptions [35], which gives Google a narrow lead on Claude in APAC (MS-EC-05) | None |
| D6. Model compute (by day 30) | A. Ring-fenced compute | Measure against P0-6's commercial targets first, then Sol's cost per task and Claude's quality [19] | None |
| D7. Long-term-support line and naming freeze | A. Adopt both | Google's policy keeps GA models for at least 12 months [55]. Extend the line and the freeze to developer tools (MS-EX-01, inside MS-P0-1) | Extended in scope |

## 7. Risks to the plan

| Risk | Signal to watch | Mitigation |
|---|---|---|
| Microsoft folds Copilot agents into a repriced E3 or E5, or keeps Copilot Business at the promotional price. This raises Microsoft's revenue; it is not a cost Microsoft avoids | The 2027-01-01 price list, the FY27 Q2 call in January 2027, and the July 2027 price list [3][1] | MS-CM-02. Compete on agents that span estates and data (BET-2), not on the in-app assistant |
| Microsoft prices third-party access to Microsoft 365 context in Copilot Credits on the same terms for every assistant | Work IQ and Graph pricing for third parties, read through 2027-06-30. Work IQ API calls already consume Copilot Credits | MS-BET-1's kill criteria. Regulation does not deter uniform pricing |
| Microsoft restricts third-party access to Microsoft 365 content | Graph consent, throttling or add-in policy changes | MS-BET-1's kill criteria. The switching path for firms of 300 users or fewer (MS-GT-02). MS-EX-08. Restriction would draw scrutiny in the UK and EU, but not for US or Japanese tenants |
| Regulatory outcomes are weaker than assumed | The CMA final decision (2027-02-13) [48] | Never build a bet or a kill criterion on a regulatory outcome. The CMA case is UK-only, and the EU DMA case concerns Azure, not Microsoft 365 [49]. Treat remedies as upside |
| Commitment discounts erase list-price leads | The Microsoft-only discounts that erase Google's leads are small in several workloads: W6 2%, W1A 24%, W8A 29%. W3A needs none at base, and about 9% off E7 in the E5-bound case (`12`) | MS-D3 and MS-CM-01. [INPUT: commitment and discount terms in target accounts] |
| Coexistence spend raises the value of E5, E7 and Agent 365 before it earns Google revenue | Agent 365 attach and E7 upgrades in MS-GT-01 accounts [INPUT]; pilot-to-paid conversion | Fund MS-PE-01 to MS-PE-03b in stages. Release each stage after label preservation only when the previous stage converts pilots to paid seats at [INPUT: threshold] |
| Microsoft attacks Google revenue lines: Web IQ grounding (units differ) and Sentinel bundling against Security Operations | Grounding API revenue, and Security Operations wins in E5 accounts [INPUT] | MS-CM-05 |
| Agent 365 governing agents on Google Cloud (discovery in preview) makes Microsoft the inventory of record | Agent 365 discovery reaching GA; Google agents registered in Agent 365 [INPUT] | MS-PE-04 |
| MAI reaches the frontier, or Sol widens the cost gap | An AA score for any MAI model; new OpenAI models on Foundry | Re:Invent P0-6, with commercial targets first and Sol as the cost benchmark |
| Anthropic as a shared concentration | Anthropic shifts incremental capacity to Azure; Claude stays Copilot's main frontier model | Re:Invent D4. Keep the Gemini path funded (P0-6) |
| Capacity contention, now with latency headroom and APAC serving | One P0 misses a day-60 milestone on capacity | Re:Invent D1, reviewed every 30 days |
| Coexistence entrenches Microsoft 365 and cannibalizes Workspace | Workspace switching wins fall in accounts running MS-GT-01 [INPUT] | The segment rule (MS-GT-03). One play per account per cycle |
| Developer migration fails | Code Assist holders not migrated by 2027-03-31; GitHub Copilot named in lost-account reasons | The MS-P0-1 contract-term extension and adjust criteria |
| New dated commitments become ledger items | Every date in this plan | Publish only dates that capacity and engineering can back. Reset publicly rather than slip silently |
| Microsoft's reliability recovers | No repeat outage after the "Code Red" [73] | Do not rely on the outage argument (stop list) |
| Evidence quality | Morning Consult is one survey, and both vendors' presence figures likely include free use. Menlo is an Anthropic investor, fielded before Gemini 4. AA is a single source for provider gaps. Copilot and Google seat counts are both opaque. The workload ratios compare list prices | A 30-day verification gate on each P0. Replace public baselines with internal telemetry, and downgrade any P0 that internal data do not confirm |

## Sources

1. Packaging and pricing updates for Microsoft 365 commercial suites — Microsoft, 2026-02-16. https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates
2. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026-05-01. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
3. Microsoft 365 Copilot pricing — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
4. Microsoft Copilot Credits Guide, December 2026 — Microsoft, 2026-12-01. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
5. Evolution of the Copilot pricing model — Microsoft Tech Community, 2026-09-25. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416
6. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
7. Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent
8. More Models, One Copilot — Microsoft Copilot Blog, 2026-09-22. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/more-models-one-copilot/4559035
9. Microsoft-Decision-1.1 is now generally available for fast, low-cost decision making — Microsoft, 2026-11-17. https://commandline.microsoft.com/microsoft-decision-model-ga/
10. The State of Enterprise AI: Budgets Are Growing and Platform Lineups Remain in Flux — Morning Consult, 2026-08-03. https://morningconsult.com/articles/state-of-enterprise-ai
11. Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
12. AI features and pricing updates for Google Workspace Business editions — Google, 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
13. Gemini Enterprise editions — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/enterprise/docs/editions
14. Gemini Enterprise release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
15. Configure Workforce Identity Federation with Microsoft Entra ID — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id
16. Experience easier migration and collaboration between Google Workspace and Microsoft 365 — Google Workspace, 2026-10. https://workspace.google.com/blog/product-announcements/experience-easier-migration-and-collaboration-between-google-workspace-and-microsoft-365
17. Use Gemini in Chrome, your AI browsing assistant — Google Workspace Updates, 2025-10-03. https://workspaceupdates.googleblog.com/2025/10/use-gemini-in-chrome-ai-browsing-assistant.html
18. Welcome to Gemini at Work 2026: Introducing the Gemini agent — Google Cloud, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
19. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
20. LMArena Agent Index — BenchLeader, 2026-12-05 (accessed). https://www.benchleader.com/benchmarks/lmarena_agent_index
21. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
22. MLPerf Training v6.1 results for Ironwood — Google, 2026-11-16. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus/
23. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
24. Azure Retail Prices API — Microsoft, 2026-12-05 (accessed). https://prices.azure.com/api/retail/prices
25. Microsoft to expand Azure Maia system to multi-gigawatt deployments — Microsoft, 2026-10-12. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
26. Maia 200: The AI accelerator built for inference — Microsoft, 2026-01-26. https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/
27. 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
28. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
29. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Microsoft, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
30. Gemini is now available anywhere — Google Cloud, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
31. Gemini Enterprise locations — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/locations
32. Data residency (generative AI) — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
33. Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot — Microsoft 365 Blog, 2025-11-04 (updated 2026-04-03). https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
34. RM571886 – Microsoft Copilot (Microsoft 365): Local inferencing — Microsoft 365 Roadmap mirror, 2026-09-23. https://mc.merill.net/message/RM571886
35. Compare hosting options for Claude models in Microsoft Foundry — Microsoft Learn, 2026-11-24. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison
36. 10 more announcements for Workspace at Next 2026 — Google Workspace, 2026-04-22. https://workspace.google.com/blog/product-announcements/10-more-announcements-workspace-at-next-2026
37. KDDI news release (Gemini on Google Distributed Cloud trial) — KDDI, 2026-12-05 (accessed). https://newsroom.kddi.com/english/news/detail/kddi_nr-1103_4634.html
38. BigQuery release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
39. Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
40. Salesforce and Google Cloud unify infrastructure and agents — Salesforce, 2026-09-15. https://www.salesforce.com/ca/news/stories/salesforce-google-cloud-unify-infrastructure-and-agents/
41. Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too — CX Today, 2026-11-18. https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce
42. GitHub launches Copilot Fusion as agents start 40% of pull requests — The Next Web, 2026-10-28. https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents
43. Stack Overflow Developer Survey 2026, Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
44. JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
45. Google Antigravity — Pricing — Google, 2026-12-05 (accessed). https://antigravity.google/pricing
46. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
47. GitHub Copilot users threaten exit as metered billing kicks in — The Register, 2026-06-02. https://www.theregister.com/ai-and-ml/2026/06/02/github-copilot-users-threaten-exit-as-metered-billing-kicks-in/5249826
48. Microsoft's business software ecosystem (case page) — UK Competition and Markets Authority, 2026-12-02. https://www.gov.uk/cma-cases/microsofts-business-software-ecosystem
49. Commission launches market investigations on cloud computing services under the Digital Markets Act — European Commission, 2025-11-18. https://digital-markets-act.ec.europa.eu/commission-launches-market-investigations-cloud-computing-services-under-digital-markets-act-2025-11-18_en
50. Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx
51. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
52. Microsoft 365 outage: Company exec lifts lid on the 'cascading failure' that caused lengthy disruption — ITPro, 2026-11-16. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption
53. The next phase of the Microsoft-OpenAI partnership — Microsoft, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
54. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
55. Model versions and lifecycle — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
56. Tech Mahindra and Google Cloud Expand Strategic Partnership to Scale Agentic AI Across Global Enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
57. Next '26: Redefining security for the AI era with Google Cloud and Wiz — Google Cloud, 2026-04-22. https://cloud.google.com/blog/products/identity-security/next26-redefining-security-for-the-ai-era-with-google-cloud-and-wiz
58. Google Cloud locations — Google Cloud, 2026-03-27. https://cloud.google.com/about/locations
59. Service availability and roadmaps for Azure in China — Microsoft Learn, 2026-11-04. https://learn.microsoft.com/en-us/azure/reliability/sovereign-cloud-china
60. What's new in Microsoft Foundry, Ignite 2026 — Microsoft, 2026-11-24. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
61. Security for the agentic era, powered by Microsoft Perception — Microsoft Security Blog, 2026-11-17. https://microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception
62. Agent Platform pricing (Gemini models) — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
63. FY27 Q1 earnings conference call — Microsoft Investor Relations, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
64. Google kills off Jules, its AI coding agent — TechRadar, 2026-11-02. https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to
65. Firebase Studio sunset and project migration — Firebase docs, 2026-12-05 (accessed). https://firebase.google.com/docs/studio/migrating-project
66. Break free from Microsoft 365's lock-in, vulnerabilities, and outages with Google Workspace and partners — Google Workspace blog, 2025-10-16. https://workspace.google.com/blog/product-announcements/m365-alternative-business-continuity?hl=en
67. An important update: transitioning Gemini CLI to Antigravity CLI — Google Developers Blog, 2026-05-19. https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
68. Understanding deployment types in Microsoft Foundry Models — Microsoft Learn, 2026-08-12. https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/deployment-types
69. Provider page: Microsoft Azure — Artificial Analysis, 2026-11-26. https://artificialanalysis.ai/providers/azure
70. Provider page: Google — Artificial Analysis, 2026-11-26. https://artificialanalysis.ai/providers/google
71. GitHub Copilot — Visual Studio Marketplace, 2026-12-05 (accessed). https://marketplace.visualstudio.com/items?itemName=GitHub.copilot
72. Usage-based billing for organizations and enterprises — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises
73. Microsoft declares 'Code Red' after historic outage, internal memos show (Reuters) — BNN Bloomberg, 2026-11-24. https://www.bnnbloomberg.ca/business/company-news/2026/11/24/microsoft-declares-code-red-after-historic-outage-internal-memos-show-reuters-exclusive/
74. Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill) — Hacker News, 2026-12-04. https://news.ycombinator.com/item?id=50760520
75. Supported AI models in GitHub Copilot — GitHub Docs, 2026-12-05 (accessed). https://docs.github.com/en/copilot/reference/ai-models/supported-models
76. 2026: The State of Enterprise AI — Menlo Ventures, 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
