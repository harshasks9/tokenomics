# Asymmetric bets: where Google can change the basis of competition

As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft

## Bottom line

- **The foundation move from the re:Invent study still comes first, with one change against Microsoft.** It is a Gemini lead on agentic work, available at scale on GA terms: re:Invent P0-6 (model quality), with P0-1 (capacity and quota) and P0-3 (enterprise-ready access). Against AWS the hole in the catalog was Gemini. Against Microsoft it is the same: Foundry and Copilot carry OpenAI's and Anthropic's models, and this study found no Gemini model in either. But Microsoft has a cost lever AWS lacks. GPT-6.2 Sol scores 57 on the Artificial Analysis (AA) index at $1.01 per task, and Agent Platform cannot carry it (INDEPENDENT, M). So against Microsoft the foundation move must win on cost per task as well as quality. *Trade-off:* the model compute competes with BET-3 and the quota fix for the same TPUs (re:Invent D1, D6).
- **Five bets pass the tests against Microsoft.** Four are re:Invent bets, kept under their IDs. One is new.
  1. **BET-3 (rank 1): TPU beyond Google Cloud.** The same bet, and its priority is unchanged. The Microsoft evidence strengthens it. Maia has no rentable SKU, and on the same MLPerf benchmark Ironwood used about 42% fewer accelerator-minutes than Azure's GB200 (ESTIMATE, L–M).
  2. **BET-1, extended (rank 2): price-transparent AI work.** The same bet, with a wider scope. Workspace with Gemini included is sold as the alternative to seat-plus-credits. It defends Workspace estates and wins small and mid-sized firms that hold no Microsoft enterprise agreement. In a Workspace estate, Microsoft costs 2.5x per accepted task (`12`, W3B).
  3. **MS-BET-1 (rank 3, new): Gemini as the agent layer over Microsoft 365 estates.** The play is to coexist with the suite, not to displace it. It is the one outcome in which Microsoft has no financial offset. Google would capture about $80 of each $100 of knowledge-work AI spend (ESTIMATE, L; 05-B variant iii). Its odds are low today. Google's Microsoft 365 data store went GA on 2026-11-19, there is no Outlook, Teams or Office add-in, and sensitivity labels are not honored yet.
  4. **BET-4 (rank 4): sovereign, air-gapped and in-country Gemini.** The same bet, and its priority is unchanged. Microsoft's slips widen Google's window. Copilot's in-country processing in Japan has moved to 2028, and no GPT-6.x model is processed in-country anywhere in APAC.
  5. **BET-2 (rank 5): intelligence without migration.** The same bet, and its priority is unchanged. Google wins where the data already sits in BigQuery: Microsoft costs 1.32x (W8A). Microsoft wins where it sits in Fabric: Google costs 1.30x (W8B).
- **How the re:Invent bets move.** Their relative order is unchanged.
  - **BET-6 (cost per successful task) is not selected against Microsoft.** GPT-6.2 Sol puts Microsoft ahead on that basis today. The Microsoft evidence lowers BET-6's defensibility in Microsoft accounts. Its re:Invent rank stays as it is, flagged for the first quarterly re-rank.
  - **Real-time voice (BET-5) stays a P1 play.**
  - **The re:Invent advice to treat the Microsoft 365 data store "as a bridge, not the main play" is narrowed, not reversed.** It still holds for BET-1. MS-BET-1 is a separate bet with its own fixes and kill criteria.
- **No bet scales until the fixes land.** Each bet has its own gates:
  - MS-BET-1 needs coexistence (G-MS-02), Entra-federated agent identity (G-MS-05) and Purview label handling (G-MS-09).
  - BET-1 needs price and lifecycle predictability (re:Invent P0-2) and a flat-seat commitment Google can keep.
  - BET-3 needs TPU 8 GA, or a public reset of the date, by 2026-12-31 (re:Invent P0-5).
  - Every bet draws on the capacity that re:Invent D1 allocates.
- **The largest tension is coexistence against switching.** MS-BET-1 helps customers stay on Microsoft 365. BET-1 asks some of them to leave it. The rule is to segment by estate and contract:
  - Firms with a Microsoft enterprise agreement: coexist.
  - Small and mid-sized firms on reseller or self-serve terms that face Copilot Credits: offer the flat-price switch.
  - Workspace estates: defend and expand.
- **Rejected or deferred:**
  - Displacing Microsoft 365 head-on in E5 and E7 estates.
  - Building equivalents of Dynamics, Power Platform or Purview.
  - A Windows or endpoint play.
  - Mainland China.
  - A cross-cloud agent control plane as a standalone bet. Agent 365 is GA and already discovers agents on Google Cloud, while Google's cross-cloud gateway is in Limited Preview.
  - Capturing the software lifecycle through Google's own coding stack. Coding becomes a P1 distribution play.
  - OpenAI's models: conceded, as in re:Invent.
- **No bet copies Microsoft.** This document does not recommend:
  - a suite bundle like E7;
  - a business-applications suite;
  - a credits meter for everyday AI;
  - a Purview equivalent;
  - matching Microsoft's investment pledges dollar for dollar.

## How to read this document

- **Definition.** An asymmetric bet is a move where Google's structural position lets it win at a cost Microsoft cannot match without reversing an earlier choice. Each candidate faces four tests.
  1. It uses a Google advantage that `05-path-dependency.md` rates at least Partly supported.
  2. Microsoft's best response would require reversing a path dependency. Candidates include:
     - its seat-plus-consumption funding engine, where each $1 per user-month across the commercial base is worth about $6B a year (ESTIMATE, 05);
     - Maia reserved for its own products;
     - model neutrality without a frontier model of its own;
     - its OpenAI financial position;
     - Entra as the control plane.
  3. A revenue mechanism exists.
  4. The Google capability has shipped (GA or a defined preview). It is not a roadmap item.
- **Inputs and IDs.**
  - Gap IDs (G-MS-01 to G-MS-25) come from `06-gap-register.md`.
  - Capability positions come from `03-capability-matrix.md`.
  - Hypothesis verdicts (A–H) come from `05-path-dependency.md`.
  - Workload results (W1–W8) and their swing assumptions come from `12-workload-architectures.md`.
  - Microsoft's ranked bets come from `11-msft-strategy.md`.
  - Customer moves (IG-CC-nn) come from `13-customer-consequences.md`.
  - Action IDs refer to `09-action-plan.md`: MS-P0-n and MS-PE, MS-CM, MS-GT, MS-EC and MS-EX for new actions.
  - Actions shared with the re:Invent plan keep their re:Invent IDs (P0-n, PE-nn, CM-nn, D-n).
  - Re:Invent bets keep their IDs (BET-n). New bets are MS-BET-n.
- **Two lines on every bet.**
  - "Who else benefits" names any gain to Microsoft, Anthropic or OpenAI.
  - "Expected value" is probability × [INPUT: revenue at maturity] × [INPUT: contribution margin].
  - Every revenue size is an input, so the ranking remains a judgment until those lines are filled.
- **Cost ratios.**
  - Workload ratios are list price against list price.
  - Where Google leads, the text gives the Microsoft-only discount on AI and cloud spend that would erase the lead.
  - Microsoft's AI Flex Plan puts Copilot Credits, Foundry, GitHub AI and Security Copilot under one commitment (MSFT-CLAIM) [5]. Its discount terms were not captured, so any Google list-price lead in a Microsoft-committed account is provisional.
  - Weeks to production exclude procurement and third-party-risk onboarding.
- **Labels.**
  - The labels are (FACT), (MSFT-CLAIM), (GOOGLE-CLAIM), (OTHER-CLAIM), (INDEPENDENT), (ESTIMATE, with method) and (HYPOTHESIS), with confidence H, M or L where it is not obvious.
  - GitHub, LinkedIn and Microsoft AI statements are Microsoft claims.
  - Menlo Ventures, cited for spend shares, is an Anthropic investor, and its fieldwork (8–26 September 2026) predates every Gemini 4 release.
  - For Artificial Analysis (AA), rank order is H and exact values are M.
  - Microsoft stopped disclosing Copilot seats, and Google's seat figures are equally opaque. Neither silence is read as failure.
- **No invented sizing.** No revenue figure here is a Google-internal number. Where sizing needs internal data, the text says `[INPUT: …]`. Public market figures are labelled.

## 1. Candidate evaluation

The table covers the eleven candidates in the mandate (C1–C11) and thirteen added from the evidence (A1–A13). A1 to A4 are the candidates the brief suggested.

| ID | Candidate | Evidence for Google | Evidence against | Verdict |
|---|---|---|---|---|
| C1 | Own the intelligence layer rather than just infrastructure | If the customer relationship moves to labs or rival assistants, Microsoft's take of knowledge-work AI spend falls from about $81 to about $21 per $100 (ESTIMATE, L; 05-B). Microsoft is hedged against OpenAI winning and partly against Anthropic, not against Gemini (05) | Copilot already runs on OpenAI and Anthropic models. Claude Opus 5.5 ships in Word, Excel, PowerPoint and Cowork (FACT, H) [8][9]. Google's share of measured enterprise API spend fell from 21% to 9% (INDEPENDENT, M) [23] | Folded in. It is the objective behind the foundation move and MS-BET-1. On its own it is a slogan, not a bet |
| C2 | Vertically integrated model and silicon economics | In MLPerf Training v6.1, Ironwood used 8,192 chips for 1.70 minutes. Azure used 10,240 GB200 for 2.36 minutes. That is about 42% fewer accelerator-minutes, and about 3.8–3.9x cheaper at list (ESTIMATE, L–M) [24][25][26][27]. Maia has no rentable SKU or price (FACT, H) [29] | GPT-6.2 Sol scores 57 at $1.01 per AA task. Gemini 4 Hydrogen scores 54 at $3.16 (INDEPENDENT, M) [21]. Microsoft holds rights to OpenAI's models to 2032 and has paid no revenue share since April 2026 (FACT, H) [60]. Neon costs $6.44 per task, against $4.00 for GPT-6.2 Astra at the same score [21] | The silicon half is selected as BET-3. The cost-per-task half (re:Invent BET-6) is not selected against Microsoft |
| C3 | Agent execution and recurring consumption | Agent Runtime bills active time. W5 (agentic commerce) is a draw at 0.97x (ESTIMATE, M) (`12`) | Microsoft meters agents directly: Autopilot is 100 Copilot Credits ($1) per agent-month plus consumption (FACT, H) [4]. Foundry Agent Service carries a 99.9% SLA [57]. The runtime is a small share of an agentic bill (05) | Rejected as a standalone bet |
| C4 | Capture the software lifecycle through models and coding harnesses | Antigravity has 2.4M weekly active users (GOOGLE-CLAIM) [52]. GitHub Copilot's workplace share fell from 29% to 21% (INDEPENDENT, L) [51], and its usage-based billing drew threatened exits [54]. With Antigravity on API consumption and no Gemini Enterprise seat, Google is 6% cheaper on AI and cloud in W2 (`12`) | GitHub claims more than 225M developers, and VS Code is the default editor (MSFT-CLAIM) [49]. GitHub Copilot is used by 58.7% of AI-tool users (INDEPENDENT, M) [50]. Microsoft wins W2 on fit: 0.83x, 3 weeks to production against 8. Google retired or is retiring four developer products (G-MS-07) [53][74][75][78]. Gemini trails on agentic coding (G-MS-03) [22][77] | Rejected as a bet. It becomes a P1 distribution play (Gemini inside third-party coding tools, MS-EC-01), gated by re:Invent P0-6. Continuity is a P0 fix (MS-P0-1) |
| C5 | Turn knowledge workers into agent builders | Workspace includes Gemini (Starter $7, Standard $14, Plus $22) (FACT, H) [13]. In W3B, Microsoft costs 2.5x and takes 12 weeks against 1 (`12`). Gemini Enterprise had 8M+ paid seats (GOOGLE-CLAIM, 2026-02-04) [16]. Across all US businesses, Gemini is at 55% and Copilot at 45% (INDEPENDENT, M) [11] | Microsoft wins W3A (an E3 estate) on fit (`12`). At firms with 5,000+ staff, Copilot is approved or in use at 73% and Gemini at 47% (INDEPENDENT, M) [11]. E7 claims "millions of paid seats" (MSFT-CLAIM) [2] | Selected as BET-1, extended. In Microsoft 365 estates the same need is served by MS-BET-1 |
| C6 | Activate enterprise data without wholesale migration | With data in BigQuery (W8A), Microsoft costs 1.32x, and a 29% Microsoft-only discount would erase that. BigQuery cross-cloud connections to AWS, Azure and Salesforce have been GA since 2026-11-25 (FACT, H) [45] | With data in Fabric (W8B), Google costs 1.30x and takes 16 weeks against 8. Fabric offers zero-copy access to Salesforce data (FACT, M) [48]. Cross-cloud query pricing was not captured (`12`) | Selected as BET-2, unchanged |
| C7 | Acquire AI-native startups through VCs and developers | In W1A, with Claude batch, Microsoft costs 1.32x. This study found no Microsoft startup program (11). Google offers up to $350K in credits (`12`) | A 24% Microsoft-only discount erases W1A. On AA cost per task, Sol makes Microsoft cheaper in W1B (0.55x, L). If AA's unexplained provider gap for Sonnet held, W1A would flip to 0.87x (Insufficient evidence until reproduced) (`12`) | Rejected as a bet. It stays the re:Invent P1 program (GT-05), unchanged |
| C8 | Multimodal and real-time voice | In W4, Microsoft costs 2.63x on AI and cloud (L). Gemini 4 Live ranks #4 on AA's speech-to-speech index (INDEPENDENT, M) [67] | The total cost ratio is 1.03x. MAI Realtime 1 at its preview price also gives 1.03x. Pricing on CX Agent Studio reverses the result (0.26x). Contact Center Intelligence is GA and layers over Genesys [48]. Live is not on Agent Platform | It stays the P1 play (re:Invent BET-5), unchanged |
| C9 | Personal agents interacting with enterprise agents | Gemini in Chrome is GA for Workspace [19] | Consumer assets do not move Cloud AI deals today (05-G). Microsoft's consumer Copilot was not assessed | Deferred as a P2 option, unchanged |
| C10 | Outcome-based commercial models | Microsoft moved to seat plus metered credits [4][5]. A flat, published price is the clearer counter-position | A pricing model is easy to copy. Google added a paid add-on five months after promising "no add-ons" (ledger W-003) | Folded into BET-1 extended as a flat-seat commitment, and into the voice pilots (re:Invent CM-07) |
| C11 | Make Google the default inference platform inside competing estates | Microsoft built its Copilot router, Microsoft-Decision-1.1, on Google's open Gemma 4 26B A4B (FACT, H) [10]. Gemini Enterprise reads Microsoft 365 through its data store (GA 2026-11-19) [15] | Foundry carries both leading labs. The AI Flex Plan pulls committed money to Foundry (HYPOTHESIS, M). Gemini on Foundry would make it one model among many under Microsoft's governance | Combined into MS-BET-1 and BET-2. Gemini on Foundry, or inside Microsoft 365 Copilot, is rejected while Gemini differentiates (`09`, MS-D1) |
| A1 | Gemini as the intelligence layer inside Microsoft 365 estates | 05-B variant (iii): Google captures about $80 of $100, and Microsoft has no offset (ESTIMATE, L). About 94% of Microsoft 365 commercial seats had no paid Copilot in July (ESTIMATE, M: 30M+ paid seats, about 6% of the base) [12]. In firms of 1,000–4,999 staff, Gemini is at 74% and Copilot at 82% [11] | Google has no Outlook, Teams or Office add-in, and label preservation is promised but not shipped (G-MS-02, G-MS-09). Microsoft IQ has 350+ connectors (MSFT-CLAIM); Google advertises "over 100" (GOOGLE-CLAIM) [7][15]. Microsoft wins W3A on fit | Selected as MS-BET-1, ranked third |
| A2 | Workspace plus Gemini as the price-transparent alternative to seat-plus-credits | W3B: 2.5x. Microsoft would need a 60% discount to erase it. Usage billing is on by default for Copilot Business bought through resellers (13 §4.5) [4] | Microsoft can discount: Copilot Business is $18 on promotion to 2026-12-31 [3]. Google's own "no add-ons" claim held about five months (W-003). Workspace list prices rose 17–22% with the Gemini bundle (re:Invent) | Merged into BET-1, extended |
| A3 | The agent control plane across clouds | Agent Gateway, Registry and Observability have been GA since 2026-06-18 [46]. Wiz scans agents built with Copilot Studio, AgentCore and Agentforce [64] | Agent 365 has been GA since 2026-05-01 ($15, or inside E7) and discovers agents on AWS and Google Cloud (FACT, H) [2][6]. Microsoft claims "50M+ agents managed" (MSFT-CLAIM, M). Google's cross-cloud gateway has been in Limited Preview since 2026-11-11 [46]. Identity is Microsoft's control plane, and Google is structurally disadvantaged in workforce identity (03). Governance is about $6 of each $100 (05-B) | Rejected as a bet: a Microsoft GA product would face a Google preview. Interoperability becomes a fix (MS-PE-02, MS-PE-04) and an option inside BET-2 |
| A4 | Air-gapped and sovereign Gemini | Gemini on Google Distributed Cloud air-gapped has been GA since 2025-08-28, at IL6 (FACT, H) [35]. Copilot in-country processing in Japan has slipped to 2028 [38]. Claude on Foundry has no APAC deployment option [40] | Microsoft's APAC Data Zone offers GPT-6.2 on pay-as-you-go [41]. Foundry Local on Azure Local is GA [42]. Gemini 4 is processed only in the global, us and eu locations [37]. Gemini is excluded from the Workspace Data Region Edition [43] | Selected as BET-4, unchanged in priority |
| A5 | TPU beyond Google Cloud | TPU system sales were "a meaningful contributor" to Q3 Cloud growth (FACT, H) [30]. Maia 100 never became rentable, and Maia 300 is for Microsoft's own products (MSFT-CLAIM; INDEPENDENT, M) [28][29] | Microsoft has the larger demonstrated NVIDIA fleet (05). Neither company leads on obtainable capacity (re:Invent correction). Ironwood slices above 2,048 chips go through the account team (05) | Selected as BET-3, ranked first |
| A6 | Head-on displacement of Microsoft 365 in E5 and E7 estates | Gemini leads across all US businesses (55% against 45%) [11]. The November outage lasted about 24 hours (FACT, H) [59] | The suite base, the enterprise agreement and workforce identity are rated Structurally disadvantaged (03). In E5 accounts the marginal price of bundled capabilities is zero (G-MS-01). Copilot is at 73% in firms of 5,000+ staff [11] | Rejected. Deliberately conceded in `09` |
| A7 | A Dynamics or Power Platform equivalent | Salesforce and Google Cloud have unified infrastructure and agents [47] | Business applications are rated Structurally disadvantaged (03). Microsoft put Dynamics and Salesforce into Copilot (Salesforce in preview) [48] | Rejected. Partner instead (MS-EC-02, MS-EC-03) |
| A8 | A Windows or endpoint play | Gemini in Chrome is GA for Workspace, though blocked for customers with a HIPAA BAA [19] | The Windows endpoint, workforce identity and endpoint management are rated Structurally disadvantaged (03). Microsoft's Windows agents are due for re-check by 2027-03-31 (04) | Rejected. Chrome serves as the browser surface inside MS-BET-1 |
| A9 | Match E7 security bundling, or build a Purview equivalent | Wiz covers multicloud posture [64] | E5 includes Security Copilot and Sentinel features for eligible customers [69]. Estate-wide data governance is rated Structurally disadvantaged (03) | Rejected. Partner on label handling (MS-PE-03) |
| A10 | Mainland China | — | Google has no mainland region [65]. Azure runs there through 21Vianet [66]. Anthropic does not serve mainland China (13) | Rejected. Conceded |
| A11 | OpenAI's proprietary models on Agent Platform | OpenAI is the largest lab by measured enterprise usage (05) | Microsoft holds model rights to 2032. AWS distributes OpenAI Frontier [60] | Rejected. Conceded as in re:Invent (EX-08) |
| A12 | Gemini as a model inside GitHub Copilot and third-party coding tools | Google's best path to coding revenue may be model consumption inside other tools (HYPOTHESIS, M; G-MS-06) | Microsoft sets model terms in GitHub Copilot. Gemini's current availability there was not verified. The odds depend on Gemini's coding quality (G-MS-03) | A P1 play (MS-EC-01), gated by re:Invent P0-6 |
| A13 | Physical AI and robotics | — | No enterprise revenue pool is evidenced | Deferred as a P2 watch, unchanged |

## 2. Prioritization

### Scoring scales

| Criterion | H | M | L | Favorable end |
|---|---|---|---|---|
| Revenue potential | Addresses one of the largest AI spend pools in the evidence: knowledge-work seats, model APIs or compute | Sizable, but specific to a segment or region | Early or narrow | H |
| Defensibility | Microsoft would have to reverse a path dependency to match | Microsoft can match within 12–24 months at real cost, or by discounting | Microsoft can match within a quarter | H |
| Probability of success | Core product is GA and already selling | Product is GA, but key parts are in preview or unproven against Microsoft | Requires reversing Google's current direction, or unshipped products | H |
| Execution complexity | New capacity, hardware or model work | Product work on GA services, including work on a rival's APIs | Mostly packaging, pricing and go-to-market | L |
| Time to impact | Material within 12 months | 12–24 months | Beyond 24 months | H |

Sizing needs internal data that this study does not have. [INPUT: current revenue, growth and gross margin for Workspace seats with Gemini, Gemini Enterprise seats inside Microsoft 365 accounts, Agent Platform tokens by model family, TPU system sales, Google Distributed Cloud AI, and BigQuery cross-cloud usage.]

The public reference points are:

- **Microsoft's Copilot seats.** Paid seats passed 30M in July 2026 (MSFT-CLAIM), about 6% of the commercial base (ESTIMATE, M) [12]. No figure was given in October [71].
- **The Microsoft 365 commercial base.** About 500M seats (ESTIMATE, 05). Each $1 per user-month across the base is worth about $6B a year to Microsoft (ESTIMATE: 500M × $1 × 12).
- **E7.** "Millions of paid E7 seats" (MSFT-CLAIM) [2].
- **Gemini Enterprise.** 8M+ paid seats at 2,800+ companies (GOOGLE-CLAIM, 2026-02-04) [16]. That is at most about $2.9B a year at the $30 list (ESTIMATE: 8M × $30 × 12).
- **TPU system sales.** Up to $4.2–5.9B of Q3 2026 revenue. This is a ceiling (ESTIMATE, L; method in re:Invent `03`).
- **Enterprise API spend share.** Google 9%, down from 21% (INDEPENDENT, M; fielded before any Gemini 4 release) [23].

### Summary scores

| Rank | Bet | Revenue potential | Defensibility | Probability of success | Execution complexity | Time to impact |
|---|---|---|---|---|---|---|
| 1 | BET-3 TPU beyond Google Cloud | H | H against Maia; M against Azure's NVIDIA fleet | H, gated by TPU 8 GA (re:Invent P0-5) and the D1 tranche | H | H |
| 2 | BET-1, extended: price-transparent AI work | M | M | H in Workspace estates; M for switching | L | H |
| 3 | MS-BET-1 Gemini as the agent layer over Microsoft 365 estates | H in potential; Insufficient evidence on capture | M | L | M | M |
| 4 | BET-4 Sovereign, air-gapped and in-country Gemini | M | L–M | H for air-gapped public sector; M for regulated buyers in APAC and the EU | M | H for air-gapped; M for in-country productivity AI |
| 5 | BET-2 Intelligence without migration | M | L–M | M where data is in BigQuery; L where it is in Fabric | M | M |
| P1 play | Coding distribution: Gemini inside third-party coding tools | M | L | L until re:Invent P0-6 lands | L | M |
| P1 play | BET-5 Real-time voice and multimodal agents | M | L | M | M | M |

### Rationale for each score

| Bet | Criterion | Score | Rationale |
|---|---|---|---|
| BET-3 | Revenue potential | H | The only FACT-grade revenue evidence among the bets: TPU system sales were a meaningful contributor to Q3 Cloud growth [30]. Against Microsoft, the contest is for lab and AI-native compute. Anthropic has committed $30B to Azure compute (FACT, H) [32], and also takes up to 1M TPUs [33]. The revenue is lumpy and concentrated in Anthropic [34] |
| BET-3 | Defensibility | H against Maia; M against Azure's NVIDIA fleet | Microsoft would have to reverse its choice to keep Maia for its own products. Maia 100 never became rentable, and Maia 300 is planned as "the primary inference system for Microsoft products" (MSFT-CLAIM) [28][29]. Against Azure's GPUs the lead is price-performance, not structure. In W7A, Microsoft costs 3.58x at 1-year terms and 2.06x with no efficiency credit. A 72% Microsoft-only discount erases it (ESTIMATE, L–M) (`12`). NVIDIA's next generation on Azure can narrow it |
| BET-3 | Probability | H | Already shipping to nearly 100 customers (GOOGLE-CLAIM; re:Invent). Gated by TPU 8 GA or a public reset by 2026-12-31 [31] and by the D1 tranche |
| BET-3 | Complexity | H | Supply chain, partner data centers and support, plus allocation against Cloud demand (G-MS-12) |
| BET-3 | Time to impact | H | Contributing now |
| BET-1 ext. | Revenue potential | M | The seat base in Workspace estates and in small and mid-sized firms is real but capped. Workspace Business plans stop at 300 users (`12`). The public anchor is 8M+ Gemini Enterprise seats [16]. [INPUT: Workspace seats with Gemini by segment; switching wins from Microsoft 365 by segment] |
| BET-1 ext. | Defensibility | M | To match Google's structure, Microsoft would have to fold AI into the base seat. That is the funding engine behind its first-ranked bet (11). At list, Copilot add-on revenue is up to about $10.8B a year (ESTIMATE, L, ceiling: 30M × $30 × 12). Microsoft can still discount: the $18 promotion shows it [3]. A 60% discount erases W3B |
| BET-1 ext. | Probability | H in Workspace estates; M for switching | W3B is H on prices. A switching firm pays migration costs. At the top of `12`'s range ($20 a user-month amortized), Workspace at $14 plus migration is about level with Microsoft's $35 (ESTIMATE, L; mirror of W3B, not modeled in `12`). Google's promise record is mixed (W-003) |
| BET-1 ext. | Complexity | L | Packaging, published commitments and a partner motion on GA products |
| BET-1 ext. | Time to impact | H | Renewals happen continuously; Copilot Business's $18 promotion ends 2026-12-31 [3] |
| MS-BET-1 | Revenue potential | H in potential; Insufficient evidence on capture | About 94% of Microsoft 365 commercial seats had no paid Copilot in July (ESTIMATE, M) [12]. In variant (iii), Google captures about $80 of each $100 (ESTIMATE, L; 05-B). No public data shows Gemini Enterprise seats inside Microsoft 365 accounts. [INPUT: Gemini Enterprise seats and consumption in accounts that run Microsoft 365] |
| MS-BET-1 | Defensibility | M | Microsoft earns nothing on Gemini spend. It holds no Google equity and receives no revenue share (05-B). It has three answers, and each has a cost. Bundling Copilot into E3 or E5 spends its funding engine. Restricting or metering third-party access to Microsoft 365 data would draw regulatory scrutiny while the CMA's final decision is due 2027-02-13 and the EU DMA process is open (HYPOTHESIS, M) [55][56]. Cutting Copilot's price lowers revenue per seat on 30M+ seats |
| MS-BET-1 | Probability | L | Google's full Microsoft 365 data store has been GA only since 2026-11-19. There is no Outlook, Teams or Office add-in, and label preservation is promised but not shipped (G-MS-02, G-MS-09) [15][18]. Microsoft wins W3A on fit and is at 73% in large firms [11]. W3A's E5-plus-Gemini case is 1.16x cheaper than E7, but 0.99x once the buyer also licenses Agent 365 (`12`) |
| MS-BET-1 | Complexity | M | Product work on Microsoft's APIs, add-in policies, Entra and Purview labels, which Microsoft controls |
| MS-BET-1 | Time to impact | M | Pilots within 90 days. Scale needs the coexistence fixes, so 12–24 months |
| BET-4 | Revenue potential | M | Regulated and public-sector pools are large but lumpy and slow to close. [INPUT: sovereign and in-country pipeline by country, separately for Google Distributed Cloud and Gemini Enterprise] |
| BET-4 | Defensibility | L–M | Microsoft holds rights to OpenAI's models to 2032 [60], so it has the rights it needs to put them on premises. The research found no on-premises frontier OpenAI model from Microsoft. Its lead time is the gap, which `03` puts at 6–12 months. In Japan, Copilot's in-country processing slipped to 2028 [38], which leaves a window of about 2 years for productivity AI (03) |
| BET-4 | Probability | H for air-gapped public sector; M for regulated buyers in APAC and the EU | Shipped since 2025-08-28 with IL6 accreditation [35]. In-country Gemini Enterprise in Japan, India and Singapore needs an allowlist and runs Flash-class models; Gemini 4 routes to global [36]. Gemini is excluded from the Workspace Data Region Edition [43] |
| BET-4 | Complexity | M | Hardware delivery, partner operations (KDDI) [44], in-country serving capacity and an on-premises model update cadence |
| BET-4 | Time to impact | H for air-gapped; M for in-country productivity AI | Air-gapped orders can land in 2027. In-country Gemini 4 depends on capacity (re:Invent D1) |
| BET-2 | Revenue potential | M | Data estates already in BigQuery, plus multicloud estates. [INPUT: share of target accounts with material data in BigQuery, Fabric, or both] |
| BET-2 | Defensibility | L–M | The two workloads mirror each other. Each vendor wins where the data already lives (W8A 1.32x for Google; W8B 1.30x for Microsoft). Microsoft answers from inside its own estate with OneLake and Fabric IQ [6] |
| BET-2 | Probability | M where data is in BigQuery; L where it is in Fabric | W8A is M confidence. With cross-cloud query in place, W8B narrows to 1.15x at 1% egress. Cross-cloud pricing was not captured (`12`) |
| BET-2 | Complexity | M | AI.SEARCH and the cross-cloud gateway need to reach GA, and cross-cloud pricing needs to be published (re:Invent PE-07, CM-06) |
| BET-2 | Time to impact | M | Pilots within 90 days; scale in 12–24 months |

**How the order was set.** The order is a judgment, not a sum of scores. Every revenue size is an [INPUT], so each bet carries an expected-value line to fill before the order is final.

- **The foundation move comes before the bets.** Against Microsoft it must win on cost per task as well as quality. Microsoft resells the top Claude and GPT models and owns Sol's cost position.
- **BET-3 leads, as in re:Invent.** It has the strongest revenue evidence, and Microsoft would have to reverse its "Maia for our own products" choice to answer it. Ironwood's measured efficiency against Azure's GB200 adds to the case. The bet is gated by TPU 8 GA (re:Invent P0-5).
- **BET-1 extended is second.** It has the highest probability among the knowledge-work bets. Microsoft can answer only by discounting or by spending its funding engine. Its revenue is capped by the seat base it addresses.
- **MS-BET-1 is third.** It has the largest prize and the lowest probability today. It cannot scale until coexistence, identity and label handling land. It is the first candidate for promotion at the 2027-03-31 re-rank, if those fixes ship and pilots convert.
- **BET-4 is fourth, as in re:Invent.** Microsoft's APAC slips widen the window. Microsoft holds the rights it needs to close the on-premises gap, so the lead is about delivery.
- **BET-2 is fifth, as in re:Invent.** It wins where the data already sits in BigQuery and loses where it sits in Fabric.
- **Three things were left out of the ranking.**
  - BET-6, because Sol leads on cost per task.
  - Coding distribution, a P1 play because Gemini trails on agentic coding.
  - Voice, a P1 play as in re:Invent.

## 3. The foundation move and the selected bets

Each bet section answers the questions in mandate §10, plus the two lines described in "How to read this document". Gap IDs are from `06-gap-register.md`; action IDs are from `09-action-plan.md`. The bets appear in rank order.

### The foundation move against Microsoft: Gemini that wins on quality and cost per task

- **What it is.** The re:Invent foundation move, unchanged in priority: re:Invent P0-6 (model quality), with P0-1 (capacity and quota) and P0-3 (enterprise-ready access).
- **Why Microsoft cannot answer it through distribution.**
  - Microsoft's catalog holds both leading labs, but this study found no Gemini model in Foundry or Copilot.
  - Microsoft's own MAI models have no AA index score (11).
  - If Gemini led on agentic work and cost per task, Microsoft's only answers would be MAI or a request to license Gemini (HYPOTHESIS, M).
  - Microsoft already builds on Google's open weights: Decision-1.1 is Gemma 4 26B A4B (FACT, H) [10].
- **What is different from re:Invent.**
  - Against AWS, the gap was quality.
  - Against Microsoft it is quality and cost. Foundry sells Claude Fable 5.2, Claude Opus 5.5 and GPT-6.2 [68]. Fable scores 65 on the AA index; Gemini 4 Neon and GPT-6.2 Astra score 62. Neon costs $6.44 per task against Astra's $4.00, and Sol scores 57 at $1.01 (INDEPENDENT; H for rank, M for values) [21]. Sol has the same per-token list price as Claude Sonnet 5.5 on Foundry [72].
  - Neon is gated to "verified enterprise customers in select regions" [61]. Re:Invent P0-3 ungates it.
  - On the Arena Agent Index, Neon scores 1313.3 against Fable's 1435.3 [22].
  - The gap is not universal: Neon is #1 on AA's Finance and Legal indices (06).
  - G-MS-16 (cost per task against GPT-6.2 Astra) joins G-MS-03 under re:Invent P0-6.
- **Who else benefits.** Anthropic, while Claude remains the interim answer in Gemini Enterprise and Antigravity. Microsoft gains nothing while Gemini stays out of Foundry and Copilot.
- **Trade-off.** Training and serving compute competes with BET-3 and the quota fix for the same TPUs (re:Invent D1, D6). Keeping Gemini out of Microsoft's surfaces gives up token revenue inside Microsoft estates (`09`, MS-D1).

### BET-3 (rank 1). TPU beyond Google Cloud

**The bet.** This is re:Invent BET-3, unchanged. Sell TPU systems and capacity in customers' and partners' data centers, and to labs and AI-native firms. Against Microsoft, the contest is for the compute that labs and large AI builders would otherwise buy as NVIDIA capacity on Azure.

- **Why now.**
  - MLPerf Training v6.1 produced the first head-to-head result between the two companies' current fleets. Ironwood used 8,192 chips for 1.70 minutes, and Azure used 10,240 GB200 for 2.36 minutes. That is about 42% fewer accelerator-minutes, and about 3.8–3.9x cheaper at list (ESTIMATE, L–M) [24][25][26][27]. Neither company has an MLPerf Inference result for these chips, and Maia has no MLPerf result in any round.
  - Microsoft has restated Maia as an internal system. Maia 300 deploys from 2027 at "multi-gigawatt" scale for Microsoft's own products (MSFT-CLAIM) [28].
  - Microsoft is supply constrained and cut its calendar-2026 capex guide twice (13; [71]). Google is too [30].
  - TPU 8t and 8i were promised "later this year". The date falls due 2026-12-31 [31].
- **Why Google.**
  - Google is the only one of the two that rents its own accelerator: TPU is rated Structurally ahead on the rentable accelerator, the scale-up domain and frontier training on its own silicon (03).
  - Its scale-up domain is a 9,216-chip Ironwood pod (re:Invent).
- **Why Microsoft would find it hard to replicate.**
  - Microsoft would have to sell Maia outside its own products. Maia 100 never became a rentable SKU, and the next generation slipped at least six months (INDEPENDENT, M; 11).
  - Microsoft's customer compute strategy is a fungible NVIDIA fleet (Microsoft bet 6 in `11`). A rentable Maia would compete with its own GPU rental and with its NVIDIA partnership.
  - Azure can answer with NVIDIA price cuts or the next NVIDIA generation. That narrows the price-performance gap without reversing anything, which is why defensibility against Azure's fleet is M.
- **Structural advantage exploited.** 05-D (Partly supported): Google's training efficiency and silicon price are demonstrated, though cost per task is not. The DeepMind, TPU and Gemini loop is durable for training.
- **Capability to fix first.**
  - re:Invent P0-5: TPU 8 GA or a public reset by 2026-12-31.
  - re:Invent D1: the multi-year tranche for anchor-lab and external TPU capacity.
  - G-MS-12, capacity: Ironwood slices above 2,048 chips go through the account team (05). The re:Invent correction stands: Google has no demonstrated lead on capacity customers can obtain.
  - Porting cost from CUDA is the swing assumption in W7A (`12`).
- **How it monetizes.**
  - TPU system sales.
  - Capacity rental.
  - Anchor-lab contracts.
  - [INPUT: TPU system revenue and gross margin by quarter, and the share from customers who also buy Azure compute.]
- **What would invalidate the thesis.**
  - TPU 8 is neither GA nor reset by 2026-12-31.
  - Microsoft offers Maia as a rentable SKU or on Foundry. The ledger re-check date is 2027-01-15 (04).
  - An independent MLPerf result on Azure's next NVIDIA systems erases Ironwood's per-dollar lead, read at the next MLPerf Training round in 2027.
  - Anthropic shifts incremental capacity to Azure beyond its $30B commitment [32], or slows the Broadcom ramp [34], by 2027-06-30.
- **What Google should stop doing to fund it.**
  - Undated hardware announcements: TPU 8tx and 8i Max (re:Invent).
  - Unconverted free-tier frontier capacity (re:Invent).
- **Who else benefits.**
  - Anthropic, as the largest TPU customer [33].
  - Microsoft, indirectly. Claude powers much of Copilot's frontier work, and Microsoft has not disclosed where Claude for Copilot is served (05). TPU capacity sold to Anthropic may lower the cost of the models inside Microsoft 365 Copilot.
- **Expected value.** Probability H × [INPUT: TPU system and capacity revenue at maturity] × [INPUT: contribution margin].
- **Key trade-off and risk.**
  - *Trade-off:* every TPU sold outside competes with Cloud customers, Gemini and the latency terms in `09` (MS-PE-06) for scarce capacity.
  - *Risk:* concentration in one lab that is also Microsoft's and AWS's tenant.
- **Relation to the re:Invent bets.** Same bet. Its priority is unchanged (rank 1), and the Microsoft evidence strengthens it. No new action is needed beyond re:Invent P0-5, D1 and EC-06.

### BET-1, extended (rank 2). Price-transparent AI work: Workspace with Gemini included, against seat-plus-credits

**The bet.** This is re:Invent BET-1 with a wider scope. In Workspace estates, keep knowledge workers building and running agents in Gemini Enterprise, as before. Add one thing. In small and mid-sized firms that hold no Microsoft enterprise agreement, sell AI work at a flat, published seat price, with everyday AI included and agents priced on published, capped consumption. The aim is to move the basis of comparison from "which assistant" to "what will this cost me next year".

- **Why now.**
  - Microsoft has moved to seat plus metered consumption [4][5]:
    - Copilot Credits cost $0.01 each.
    - Autopilot is 100 credits per agent-month plus consumption.
    - The AI Flex Plan spans Copilot, Foundry, GitHub AI and Security Copilot.
    - Usage billing is on by default for Copilot Business bought through resellers (FACT, H; 13 §4.5).
  - E3 rose to $39 and E5 to $60 on 2026-07-01 [1].
  - Copilot Business costs $21, and its $18 promotion ends 2026-12-31 [3].
  - GitHub's move to usage-based billing drew threatened exits (INDEPENDENT, M) [54]. That is evidence that metered AI pricing provokes buyers.
- **Why Google.**
  - Workspace includes Gemini: Starter $7, Standard $14, Plus $22 (FACT, H) [13].
  - Gemini Enterprise Business costs $21, Standard and Plus start at $30, and a pay-as-you-go edition has been GA since 2026-08-01 [14].
  - In W3B, Microsoft costs 2.5x per accepted task, and its route takes 12 weeks against Google's 1 (ESTIMATE; H on prices) (`12`).
  - Across all US businesses, Gemini is at 55% and Copilot at 45% (INDEPENDENT, M) [11].
  - Google already runs a "Business Continuity" offer that runs Workspace in parallel with Microsoft 365 (ledger W-023) [76].
- **Why Microsoft would find it hard to replicate.**
  - Seat-plus-consumption is Microsoft's first-ranked bet (11). It works for now: 05-A rates "the move to seats plus consumption works" Supported (M).
  - Folding AI into the base seat at Google's price level would spend the engine that funds Microsoft's AI build-out. At list, Copilot add-on revenue is up to about $10.8B a year (ESTIMATE, L, ceiling).
  - Microsoft can still match price by discount. A 60% discount erases W3B, and the $18 promotion shows it is willing. Defensibility is therefore M, not H.
- **Structural advantage exploited.**
  - 05-E (Partly supported): Microsoft's complexity is commercial, not technical.
  - 05-G (Partly supported for Google through Workspace): Workspace is a seat surface where agents reach users without a separate purchase.
- **Capability to fix first.**
  - G-MS-14, price predictability: re:Invent P0-2, and the dated changes in it (the Argon route on 2026-12-15, the Flash list price doubling on 2027-01-01, cache writes billed from 2027-01-12) [70].
  - G-MS-15, churn: re:Invent D7, the naming freeze. NotebookLM Enterprise was renamed twice in 2026.
  - The W-003 credibility gap. "No add-ons" lasted about five months. Any flat-seat promise must be one Google can keep (`09`, MS-CM-02).
  - G-MS-21: Gemini excluded from the Workspace Data Region Edition [43], which limits EU buyers.
  - re:Invent P0-6, for agent quality.
- **How it monetizes.**
  - Workspace seats with Gemini included.
  - Gemini Enterprise seats for agent builders.
  - Consumption above the pooled seat credit.
  - Agent Platform and BigQuery pull-through.
  - [INPUT: Workspace net seat adds by segment, switching wins from Microsoft 365, and realized price per seat.]
- **What would invalidate the thesis.**
  - On the 2027-01-01 price list, Microsoft keeps Copilot Business at $18 or below indefinitely, or folds it into Business Standard or Premium at no extra charge.
  - Microsoft drops credits for everyday Copilot use by 2027-06-30.
  - Workspace AI attach or net seat adds stay flat for two consecutive quarters through Q3 2027 [INPUT].
  - Google adds a meter to everyday AI in Workspace. That would invalidate the bet by Google's own hand.
- **What Google should stop doing to fund it.**
  - Stop making "no add-ons" style claims it cannot keep.
  - Stop launch promotions that end in a step-up (re:Invent).
  - Stop leading with suite migration in accounts standardized on Microsoft 365 under an enterprise agreement (13). Redeploy that field effort to small and mid-sized renewals and to MS-BET-1.
- **Who else benefits.** Anthropic, because Claude is selectable in Gemini Enterprise [15]. Microsoft gains nothing.
- **Expected value.** Probability H in Workspace estates and M for switching × [INPUT: seat and consumption revenue at maturity] × [INPUT: contribution margin].
- **Key trade-off and risk.**
  - *Trade-off:* a flat-seat commitment limits Google's ability to meter agent work later, and lowers revenue per heavy user.
  - *Risk:* Workspace list prices already rose 17–22% with the Gemini bundle (re:Invent), which spent part of the price headroom. Switching wins only where migration cost is below about $20 a user-month amortized (ESTIMATE, L).
- **Relation to the re:Invent bets.** The same bet, with a wider scope. Re:Invent scoped BET-1 to existing Workspace estates and called Microsoft 365 estates "a different contest". The extension enters only Microsoft 365 firms without an enterprise agreement, on price. Priority unchanged (rank 2).

### MS-BET-1 (rank 3, new). Gemini as the agent layer over Microsoft 365 estates

**The bet.** In organizations that keep Microsoft 365 for mail, documents and meetings, make Gemini Enterprise the place where employees search, chat and run agents over that estate and over company data elsewhere. The play is coexistence. Google does not ask the customer to leave the suite. The first targets are:

- seats without a paid Copilot license;
- firms of 1,000–4,999 staff;
- E3 and E5 holders that have not bought E7.

The contest moves from "which suite" to "which intelligence works over the suite".

- **Why now.**
  - Google's full Microsoft 365 data store went GA on 2026-11-19 (FACT, H) [15]. It covers SharePoint, OneDrive, Outlook, Teams and Entra groups, and builds on the SharePoint, Outlook and OneDrive connectors GA since 2025-12-12.
  - Workforce Identity Federation with Entra ID is GA [17].
  - About 94% of commercial seats had no paid Copilot in July (ESTIMATE, M) [12].
  - E7 at $99 is a $39 step above E5 at $60 [1][2].
  - In W3A, E7 plus credits costs 1.16x as much as E5 plus Gemini Enterprise. The ratio falls to 0.99x if the Google buyer also licenses Agent 365 to govern the agents (ESTIMATE, L) (`12`).
  - Regulators are looking at Microsoft's business-software ecosystem. The CMA's final decision is due 2027-02-13 [55], and an EU DMA preliminary finding of 2026-06-25 says Azure should be designated [56]. Restricting a rival assistant's access is costlier for Microsoft now (HYPOTHESIS, M).
- **Why Google.**
  - Google is the only vendor that has a frontier model, an agent platform and a cloud, and takes no share of Microsoft's suite revenue.
  - Claude has been selectable in Gemini Enterprise since 2026-10-15, so model choice is close to Copilot's [15].
  - Gemini Enterprise has 8M+ paid seats (GOOGLE-CLAIM) [16].
  - In firms of 1,000–4,999 staff, Gemini is at 74% and Copilot at 82% (INDEPENDENT, M) [11].
  - Gemini in Chrome is GA for Workspace [19]. Chrome on Microsoft endpoints is a delivery surface that does not depend on Office add-in policy (HYPOTHESIS, M). It is blocked for customers with a HIPAA BAA.
  - Microsoft itself builds on Google models: Decision-1.1 is Gemma 4 [10].
  - Systems integrators already deploy Gemini Enterprise at scale. Tech Mahindra is expanding its partnership to scale agentic AI with Google Cloud (GOOGLE-CLAIM) [63]. Partners that already sell into Microsoft accounts are the natural channel (MS-EC-04).
- **Why Microsoft would find it hard to replicate, or to stop.**
  - Microsoft is hedged against OpenAI winning and partly against Anthropic, not against Gemini.
    - Each $32 of OpenAI spend returns about $8.50 to Microsoft.
    - Each $28 of Anthropic spend returns about $1.50.
    - Each $20 of Gemini spend returns nothing (ESTIMATE, L; 05-B).
  - Microsoft's answers each cost it something:
    - Folding Copilot into E3 or E5 spends its funding engine.
    - Metering or restricting Graph and Work IQ for third parties draws regulatory scrutiny.
    - Matching $21 across the enterprise lowers revenue per seat.
  - Microsoft can instead ask to put Gemini inside Copilot. That would turn Google into a component of Microsoft's assistant. `09` (MS-D1) recommends declining while Gemini differentiates.
- **Structural advantage exploited.**
  - 05-B (Partly supported for both outcomes): variant (iii) is the one outcome with no Microsoft offset.
  - 05-C (Supported, M): multi-model is an advantage for multi-lab buyers, and Gemini Enterprise offers Gemini and Claude.
  - 05-G (Partly supported for Google through Chrome): the browser on Microsoft's own endpoints.
  - The bet cuts against 05-A (Partly supported): the application surface decides large-enterprise work. That is why it targets seats without Copilot, not Copilot users.
- **Capability to fix first.**
  - G-MS-02, coexistence: an Outlook and Teams add-in, actions beyond retrieval, and a dated release for the Gemini agent's Microsoft 365 surface [20] (MS-PE-01).
  - G-MS-05, identity: Google agents federated to Entra and registered in Agent 365 where customers require it (MS-PE-02).
  - G-MS-09, compliance: MIP-label preservation, promised "by end of year", and label-aware retrieval (MS-PE-03).
  - G-MS-08, governance: cross-cloud Agent Gateway to GA, with discovery of Microsoft agents (MS-PE-04).
  - G-MS-01, procurement: one Google commitment across products (MS-CM-01).
  - G-MS-17, contract terms. Foundry offers 99.9% availability and, from December 2026, a financially backed latency SLA [57]. Google's Gemini Online Inference SLA is 99.5%, and its latency SLO names only Gemini 2.5 models [58]. Answers: re:Invent P0-1 and P0-3, plus MS-PE-06.
  - G-MS-03, quality: re:Invent P0-6.
- **How it monetizes.**
  - Gemini Enterprise seats over Microsoft 365 data: Business $21, or Standard from $30 (MS-CM-04, IG-CC-03).
  - Agent consumption on Agent Platform.
  - BigQuery for agents that join Microsoft 365 content with company data.
  - [INPUT: Gemini Enterprise seats, consumption per seat and retention in accounts that run Microsoft 365; usage of the Microsoft 365 data store since GA.]
- **What would invalidate the thesis.**
  - Microsoft restricts or meters third-party AI access to Microsoft 365 content through Graph or Work IQ, read through 2027-06-30.
  - The CMA's final decision on 2027-02-13 imposes no conduct requirement on access [55].
  - Microsoft includes Copilot agents in E3 or E5 at no extra charge. Watch the FY27 Q2 call in January 2027 and the July 2027 price list.
  - Microsoft reports paid Copilot seats at more than double July 2026's 30M by mid-2027 (MSFT-CLAIM). That would shrink the pool of seats without Copilot.
  - The Outlook and Teams add-in and label preservation are not shipped by 2027-06-30.
  - Gemini Enterprise seats in Microsoft 365 accounts are flat for two quarters through Q3 2027 [INPUT].
- **What Google should stop doing to fund it.**
  - Stop pitching suite migration in Microsoft 365 accounts under an enterprise agreement, as above.
  - Stop undated "soon" claims for Microsoft-estate features:
    - Office file editing in Gmail "will allow";
    - the Chrome DLP MIP integration, announced without a stage;
    - the Gemini agent's Microsoft 365 surface.
  - Stop counting Android, YouTube or Search as enterprise AI channels (05-G).
- **Who else benefits.**
  - Microsoft keeps its suite seats and Entra. It earns $0–15 per $100 through governance, if Gemini agents are registered in Agent 365, and through context, if Google calls Work IQ (05-B).
  - Anthropic, where buyers pick Claude inside Gemini Enterprise.
- **Expected value.** Probability L × [INPUT: seat and consumption revenue at maturity in Microsoft 365 accounts] × [INPUT: contribution margin].
- **Key trade-off and risk.**
  - *Trade-off:* engineering effort goes into a rival's estate. Microsoft 365 becomes more entrenched as the system of record. Google depends on APIs and add-in policies that Microsoft controls, and the bet undercuts the Workspace migration pitch.
  - *Risk:* Microsoft wins on fit in W3A. If buyers want help inside Word, Excel and Outlook rather than agents over the estate, this bet stays at pilot scale.
- **Relation to the re:Invent bets.** A new bet. Re:Invent's risk table advised using the Microsoft 365 data store "as a bridge, not the main play" for BET-1. That still holds for BET-1. The Microsoft evidence (05-B variant iii, the GA data store and the mid-size adoption figures) supports a separate, bounded bet, with its own fixes and kill criteria. It does not reorder the re:Invent bets.

### BET-4 (rank 4). Sovereign, air-gapped and in-country Gemini

**The bet.** This is re:Invent BET-4 with two additions. Sell frontier Gemini where data and models must stay in a country or off the network: Google Distributed Cloud air-gapped, partner sovereign clouds, and in-country processing. Against Microsoft, add in-country productivity AI in APAC, where Copilot's processing has slipped, and Gemini in the Workspace Data Region Edition for the EU.

- **Why now.**
  - Copilot's in-country processing [38][39]:
    - Japan: slipped from end-2025 to 2028.
    - India and Australia: "in development" for end-2026.
    - Malaysia: dropped.
  - No GPT-6.x model is processed in-country anywhere in APAC (FACT, H) [41]. Azure OpenAI deploys in only five of Microsoft's 16 APAC regions [41].
  - Claude on Foundry has no APAC deployment option. It runs Global and in the US Data Zone only, and excludes Korean Enterprise accounts and reseller subscriptions (FACT, H) [40].
  - Microsoft's sovereignty package of 2026-10-20 [42][6]:
    - Foundry Local on Azure Local is GA.
    - The Sovereign Control Panel is in preview, for the EU only.
- **Why Google.**
  - Gemini on Google Distributed Cloud air-gapped has been GA since 2025-08-28, accredited at IL6. GovTech Singapore, HTX and CSIT are named early users (FACT, H) [35].
  - Gemini Enterprise is processed in-country in Japan, India and Singapore. It is GA with an allowlist, on Flash-class models (FACT, H) [36].
  - KDDI is trialing Gemini on Google Distributed Cloud in Japan [44].
- **Why Microsoft would find it hard to replicate.**
  - Microsoft's on-premises offer runs local models. The research found no on-premises frontier OpenAI model from Microsoft (13).
  - Microsoft has the rights to deploy OpenAI's models [60]. What it lacks is delivery, a gap `03` puts at 6–12 months.
  - For in-country productivity AI in Japan, the gap is about 2 years on current dates (03).
  - Microsoft "can add regions to either data zone without prior notice" (FACT, H) [79]. A buyer that needs fixed membership cannot rely on a data zone.
- **Structural advantage exploited.**
  - Control of Google's own model weights.
  - 05-D (Partly supported): the integrated model and silicon loop.
  - Air-gapped frontier AI is rated Ahead today, potentially temporary (03).
- **Capability to fix first.**
  - G-MS-19: Gemini 4 Neon, Hydrogen and Carbon are processed only in the global, us and eu locations [37]. Answers: Gemini 4 in Gemini Enterprise's Japan location (MS-PE-07, IG-CC-10) and an APAC multi-region with fixed membership (MS-PE-08, IG-CC-13).
  - G-MS-21: Gemini excluded from the Workspace Data Region Edition [43] (MS-PE-09). Workspace data regions are US and EU only [73].
  - G-MS-15, lifecycle: Gemini 2.5 Pro was removed from Gemini Enterprise in Japan on 2026-10-20 (13). Google's policy keeps GA models available for at least 12 months [62], but regulated buyers revalidate at every forced migration. Answer: re:Invent D7.
  - re:Invent CM-03 (published prices for Google Distributed Cloud), EC-02 (KDDI to GA) and PE-04 (Japan, P1 with a gate).
- **How it monetizes.**
  - Google Distributed Cloud hardware and software.
  - In-country Gemini Enterprise seats.
  - Provisioned Throughput for in-country processing.
  - [INPUT: sovereign and in-country pipeline by country and product.]
- **What would invalidate the thesis.**
  - Copilot local inferencing reaches GA in Australia and India in December 2026 (roadmap item RM571886) [39]. That would narrow the window to Japan.
  - Microsoft names a price and a customer for an on-premises GPT-6.x deployment by 2027-06-30.
  - Gemini 4 is not processed in Gemini Enterprise's Japan location by 2027-03-31 [INPUT: capacity].
  - [INPUT: regulated deals lost on residency or lifecycle] show no residency-driven wins over four quarters.
- **What Google should stop doing to fund it.**
  - Stop removing models from in-country locations without a successor in the same location.
  - Stop matching Microsoft's headline investment pledges dollar for dollar (13 §4.4). Put announcements where Google has a region but serves no AI in-region, each with a dated in-region Gemini commitment.
- **Who else benefits.** Anthropic, if the in-country answer is Claude on Agent Platform. Microsoft gains nothing.
- **Expected value.** Probability H for air-gapped public sector, M for regulated buyers in APAC and the EU × [INPUT: sovereign revenue at maturity] × [INPUT: contribution margin].
- **Key trade-off and risk.**
  - *Trade-off:* in-country capacity leaves the global pool and lowers utilization (re:Invent D1). Every dated residency commitment becomes a ledger item.
  - *Risk:* Microsoft's government incumbency, as with Australia's whole-of-government agreement, is a durable distribution advantage (13).
- **Relation to the re:Invent bets.** Same bet. Its priority is unchanged (rank 4), and the Microsoft evidence strengthens it. The Microsoft evidence adds in-country productivity AI (MS-PE-07) and EU suite residency (MS-PE-09). It does not promote re:Invent PE-04 to P0: Microsoft's slips are an opportunity for Google, not evidence of a Google loss.

### BET-2 (rank 5). Intelligence without migration

**The bet.** This is re:Invent BET-2. Activate enterprise data where it sits, with BigQuery cross-cloud, Agent Platform and agents that run under the customer's existing identity and audit. Against Microsoft, the bet has two halves:

- hold and expand the estates where data already sits in BigQuery;
- contest multicloud estates by querying in place rather than replicating.

It does not chase estates that are already in Fabric.

- **Why now.**
  - BigQuery cross-cloud connections to AWS, Azure and Salesforce have been GA since 2026-11-25 (FACT, H) [45].
  - Microsoft announced OneLake and HorizonDB updates and Fabric IQ at Ignite [6][7].
  - Microsoft's Purview-to-OneLake transition in data governance is a migration moment for its own customers (HYPOTHESIS, M; 06).
- **Why Google.**
  - W8A: with data in BigQuery, Microsoft costs 1.32x per accepted answer and takes 16 weeks against Google's 8. A 29% Microsoft-only discount would erase the lead (ESTIMATE, M) (`12`).
  - AI inside the warehouse is rated Ahead today, potentially temporary (03).
  - Salesforce and Google Cloud have unified infrastructure and agents [47].
- **Why Microsoft would find it hard to replicate.**
  - Federating into a rival's warehouse is commercially awkward for a vendor whose data play is sold as Fabric capacity (HYPOTHESIS, M).
  - The defense is weak in the other direction. In W8B, Google costs 1.30x and takes 16 weeks against 8. Querying in place narrows that to 1.15x at 1% egress (`12`).
- **Structural advantage exploited.** 05-E (Partly supported): Google's integration advantage at the data layer. W8A and W8B mirror each other exactly, so fragmentation tracks who owns the estate (`12`).
- **Capability to fix first.**
  - re:Invent PE-07: AI.SEARCH, and Agent Gateway for EKS and AKS, to GA.
  - re:Invent CM-06: published cross-cloud pricing. BigQuery cross-cloud connection pricing on an Azure estate was not captured (`12`).
  - G-MS-08: agent governance that interoperates with Agent 365 (MS-PE-02, MS-PE-04).
  - G-MS-17: availability and latency terms.
- **How it monetizes.**
  - BigQuery query and storage.
  - Agent Platform runtime and model consumption.
  - Gemini Enterprise seats for agents published from BigQuery.
  - [INPUT: BigQuery cross-cloud usage; agent consumption on BigQuery-resident data.]
- **What would invalidate the thesis.**
  - Fabric capacity sized at F64 or below carries the agent load. That makes W8A a near draw (1.03x).
  - Microsoft prices Fabric to undercut BigQuery by 29% or more in BigQuery-resident accounts.
  - Cross-cloud pilots measure egress well above 1% of scanned bytes, read by 2027-06-30.
- **What Google should stop doing to fund it.** Feature work on overlapping retrieval products, with BigQuery named the default agent data path (re:Invent stop list, with its migration conditions).
- **Who else benefits.**
  - Microsoft, where data stays on Azure and Google pays its egress.
  - Anthropic, where the agents run Claude (W8 uses Claude).
- **Expected value.** Probability M where data is in BigQuery and L where it is in Fabric × [INPUT: query and agent revenue at maturity] × [INPUT: contribution margin].
- **Key trade-off and risk.**
  - *Trade-off:* storage revenue stays with the host cloud, and cross-cloud governance legitimizes running agents on Azure.
  - *Risk:* AA's unexplained provider gap for Claude Sonnet, if reproduced, would make W8A 0.96x (`12`). That is Insufficient evidence until reproduced (re:Invent P0-4).
- **Relation to the re:Invent bets.** Same bet. Its priority is unchanged (rank 5). The Microsoft evidence neither raises nor lowers it. The cross-cloud agent control plane (candidate A3) is an option inside this bet, not a bet of its own.

### P1 plays and the bet not selected against Microsoft

- **Coding distribution (P1 play; MS-EC-01; G-MS-06).**
  - Make Gemini a first-class, competitively priced model inside third-party coding tools: GitHub Copilot and VS Code where Microsoft allows it, plus Cursor and JetBrains. Give Antigravity deep GitHub integration.
  - Why it is not a bet:
    - Google concedes code hosting.
    - Microsoft sets model terms in GitHub Copilot.
    - Gemini trails on agentic coding (G-MS-03).
    - Microsoft wins W2 on fit: 3 weeks to production against 8 (`12`).
  - What favors Google: GitHub Copilot's workplace share is falling, and metered billing drew threatened exits [51][54]. With Antigravity on API consumption and no seat, Google is 6% cheaper on AI and cloud in W2 (`12`).
  - Promote it if Gemini leads the Arena Agent Index or AA's coding index for two consecutive quarters.
  - It depends on MS-P0-1 (developer-tool continuity). Google retired or is retiring four developer products in one year [53][74][75][78], and that must be repaired first.
  - *Trade-off:* model revenue earned inside a competitor's product, at lower margin, and more value accrues to GitHub.
- **Real-time voice (re:Invent BET-5, P1 play, unchanged).**
  - In W4, Microsoft costs 2.63x on AI and cloud, but only 1.03x in total. Contact Center Intelligence is GA over Genesys [48]. MAI Realtime 1 is in private preview at $0.01 a minute (MSFT-CLAIM) (`12`).
  - The re:Invent promotion and kill criteria stand: Live GA on Agent Platform by 2027-03-31.
- **BET-6, cost per successful task: not selected against Microsoft.**
  - Microsoft holds royalty-free rights to OpenAI's models to 2032 [60]. GPT-6.2 Sol scores 57 at $1.01 per AA task, against 54 at $3.16 for Hydrogen (INDEPENDENT, M) [21].
  - Scaled by AA cost per task, Microsoft becomes cheaper in W1B (0.55x) and W6 (0.17x on AI and cloud). Confidence is L, because AA tasks are not these workloads (`12`).
  - The Microsoft evidence lowers BET-6's defensibility in Microsoft accounts from M to L. Its probability was already L.
  - This document does not change BET-6's re:Invent rank. It flags BET-6 for the first quarterly re-rank (2027-03-31).

## 4. Sequencing and dependencies

### Which bets depend on which gap fixes

"Prerequisite" means the bet cannot scale until the fix lands. "Accelerant" means the fix improves the bet's odds or economics. "Conflict" means the fix and the bet compete for the same resource. Columns are in rank order, followed by the two P1 plays.

| Gap fix | Action and priority in `09` | BET-3 (1) | BET-1 ext. (2) | MS-BET-1 (3) | BET-4 (4) | BET-2 (5) | Coding play (P1) | Voice play (P1) |
|---|---|---|---|---|---|---|---|---|
| G-MS-03, G-MS-16 Agentic and coding quality; cost per task | re:Invent P0-6 (EX-02), unchanged | — | Accelerant | Prerequisite for Gemini-first economics; Claude is the interim | Accelerant | Accelerant | Prerequisite | — |
| G-MS-12 Capacity, quota and reliability | re:Invent P0-1 (PE-01, EX-01, D1), unchanged | Conflict, settled by the D1 tranche | Accelerant | Accelerant | Accelerant | Prerequisite | Accelerant | Prerequisite |
| G-MS-14 Price predictability | re:Invent P0-2 (CM-01), unchanged; MS-CM-02 (P1) | — | Prerequisite | Prerequisite | — | Accelerant | Accelerant | Accelerant |
| G-MS-15 Model and product churn | re:Invent D7, PE-09 (P1), unchanged | — | Prerequisite | Accelerant | Prerequisite | Accelerant | Accelerant | — |
| G-MS-07 Developer-tool continuity | MS-P0-1 (P0, new) | — | Accelerant | Accelerant | — | — | Prerequisite | — |
| G-MS-13 Frontier models gated | re:Invent P0-3 (PE-02), unchanged | — | Accelerant | Accelerant | Accelerant | Accelerant | Accelerant | Prerequisite |
| G-MS-17 Availability and latency terms | re:Invent P0-1 and P0-3; MS-PE-06 (P1) | Conflict for reserved capacity | — | Accelerant | Accelerant | Accelerant | — | Accelerant |
| TPU 8 GA on the promised date | re:Invent P0-5 (EX-03), unchanged | Prerequisite | — | — | — | — | — | — |
| G-MS-02 Microsoft 365 coexistence | MS-PE-01 (P1, 30-day gate) | — | — | Prerequisite | — | — | — | — |
| G-MS-05 Identity federation for agents | MS-PE-02 (P1) | — | — | Prerequisite | — | Accelerant | — | — |
| G-MS-09 Purview and MIP label handling | MS-PE-03 (P1, dated) | — | Accelerant (migration) | Prerequisite | Accelerant | — | — | — |
| G-MS-08 Estate-wide agent governance | re:Invent PE-07; MS-PE-04 (P1) | — | — | Accelerant | — | Prerequisite | — | — |
| G-MS-01 Enterprise-agreement bundling | MS-CM-01 (P1) | — | Accelerant | Accelerant | — | Accelerant | — | — |
| G-MS-06 Coding distribution | MS-EC-01 (P1) | — | — | — | — | — | Prerequisite | — |
| G-MS-19, G-MS-20 APAC newest-model processing and regions | re:Invent PE-04 (P1, gated), PE-05; MS-PE-07, MS-PE-08 (P1) | Conflict for capacity | — | — | Prerequisite | — | — | — |
| G-MS-21 EU sovereignty for suite AI | MS-PE-09 (P1) | — | Accelerant | — | Prerequisite for EU suite buyers | — | — | — |
| G-MS-18 Business applications | MS-EC-02 (P1), MS-EC-03 (P2) | — | — | Accelerant | — | Accelerant | — | Accelerant |
| Claude cost per task by channel | re:Invent P0-4 (PE-03), unchanged | — | — | Accelerant | — | Accelerant | — | — |
| Readiness: cross-cloud pricing and AI.SEARCH GA | re:Invent CM-06, PE-07 (P1) | — | — | — | — | Prerequisite | — | — |

### Critical path

```
Decision or fix (action)                              Unlocks
re:Invent D1 tranche and floors (by 12-19) ---------> BET-3 capacity, quota headroom, latency terms, APAC serving
re:Invent P0-5 TPU 8 GA or reset (by 12-31) --------> BET-3
MS-P0-1 continuity commitment (12-15), entitlement --> coding play; Gemini Enterprise renewals (BET-1, MS-BET-1)
MS-PE-03 MIP labels, delivered or reset (by 12-31) --> MS-BET-1, Workspace migrations (BET-1)
re:Invent P0-2 and MS-CM-02 flat-seat commitment ---> BET-1 extended
MS-PE-01, MS-PE-02 coexistence and identity --------> MS-BET-1 pilots
re:Invent P0-6 quality and cost per task -----------> foundation move, MS-BET-1 economics, coding play
MS-PE-07, MS-PE-08 APAC processing -----------------> BET-4 in Japan and APAC
re:Invent PE-07, CM-06 cross-cloud readiness -------> BET-2 at scale
```

### Sequence

| Window | Fixes | Bets |
|---|---|---|
| Now to 2027-01-04 (30 days) | Re:Invent dates: the Argon rule (2026-12-15), D1 (2026-12-19), D2 (2026-12-28), TPU 8 GA or reset (2026-12-31). The Antigravity continuity commitment (2026-12-15) and the named Code Assist replacement entitlement (MS-P0-1). MIP-label preservation delivered or publicly reset by 2026-12-31 (MS-PE-03). The 30-day gate for Microsoft 365 coexistence (MS-PE-01). Baselines for every P0 metric | BET-3 works inside the D1 tranche. BET-1 extended publishes its flat-seat terms ahead of the end of the $18 Copilot Business promotion (MS-CM-02). MS-BET-1 design partners are selected. No bet scales yet |
| 2027-01-05 to 2027-03-05 (days 31–90) | Outlook and Teams add-in in preview (MS-PE-01). Entra-federated agent identity and Agent 365 registration (MS-PE-02). Code Assist holders migrated before 2027-03-31. Latency SLO extended to Gemini 4 (re:Invent P0-3) | BET-3 sells TPU 8 capacity, or works to the reset date. BET-1 extended runs in small and mid-sized renewals (MS-GT-02). MS-BET-1 pilots in seats without Copilot (MS-GT-01). BET-4 Japan offer (MS-PE-07). BET-2 pilots that measure cross-cloud transfer |
| 2027 Q2–Q3 | Add-in GA. Cross-cloud Agent Gateway GA. Gemini in the Workspace Data Region Edition. The CMA final decision (2027-02-13) is read into MS-BET-1 | MS-BET-1 scales if pilots convert. It is reviewed for promotion at the 2027-03-31 re-rank. BET-4 APAC multi-region |
| 2027 H2 onward | TPU 8 at scale. Gemini quality and cost-per-task gains appear on independent indices | Re-test the coding play and BET-6 against their triggers |

### Conflicts between bets

- **MS-BET-1 against BET-1 extended.** One helps customers stay on Microsoft 365, and the other asks some to leave. Segment by contract:
  - Microsoft 365 with an enterprise agreement: coexist (MS-BET-1).
  - Small and mid-sized firms on reseller or self-serve terms that face Copilot Credits: offer the switch (BET-1 extended).
  - Workspace estates: defend.
  - The field must not run both plays in one account in the same cycle.
- **BET-3 against latency terms and APAC serving.** All need 2027 capacity: external TPUs, the reserved headroom behind a latency commitment (MS-PE-06), and in-country Gemini 4 (MS-PE-07, MS-PE-08). Re:Invent D1 sets the tranche and the floors.
- **MS-BET-1 and the coding play against Gemini's own share.** Claude is selectable in Gemini Enterprise and Antigravity. That keeps workloads on Google but dilutes the Gemini-first economics, and it benefits Anthropic.
- **MS-BET-1 against Workspace revenue.** Each coexistence feature lowers the cost of staying on Microsoft 365. Track Workspace switching wins in the same accounts [INPUT].

## 5. Bets considered and rejected

| Candidate | Why rejected or deferred | What Google does instead | What would reopen it |
|---|---|---|---|
| A6 Head-on displacement of Microsoft 365 in E5 and E7 estates | The suite base, the enterprise agreement and workforce identity are Structurally disadvantaged (03). In E5 accounts the bundled capabilities cost nothing at the margin (G-MS-01). Copilot is at 73% in firms of 5,000+ staff [11]. A suite migration takes about 12 weeks in `12`'s mirror case | MS-BET-1 coexistence, and the seats-without-Copilot offer (MS-CM-04) | A formal suite RFP at renewal. CMA remedies that change licensing terms. Microsoft restricting third-party access, which would make switching the only route |
| A7 A Dynamics or Power Platform equivalent | Business applications are Structurally disadvantaged (03). Microsoft put Dynamics and Salesforce into Copilot [48] | Co-sell with Salesforce and contact-center vendors (MS-EC-02). Agent integrations with SAP, ServiceNow and Workday (MS-EC-03, P2) | A major business-applications partner moves to Microsoft-exclusive terms |
| A8 A Windows or endpoint play | The Windows endpoint, workforce identity and endpoint management are Structurally disadvantaged (03) | Chrome as the browser surface on Microsoft endpoints, inside MS-BET-1. Federation to Entra (MS-PE-02) | Microsoft's Windows agent features slip past their 2027-03-31 re-check and Chrome becomes the de facto agent surface [INPUT: Chrome Enterprise agent usage] |
| A9 Matching E7 security bundling, or a Purview equivalent | Microsoft bundles Security Copilot and SIEM features into E5 [69]. A Purview equivalent would duplicate a system many customers already run as their policy source | Honor Purview and MIP labels end to end (MS-PE-03). Wiz for multicloud posture [64] | A segment that demonstrably rejects Purview as its policy source |
| A3 Cross-cloud agent control plane as a bet | Agent 365 is GA and already discovers agents on Google Cloud [2][6]. Google's cross-cloud gateway is in Limited Preview [46]. Governance is about $6 of each $100 (05-B) | Interoperate: register Google agents in Agent 365 where customers require it, and take the cross-cloud gateway to GA (MS-PE-02, MS-PE-04) | Cross-cloud Agent Gateway reaches GA and governs Microsoft agents in production at named customers |
| C4 The software lifecycle through Google's own coding stack | Microsoft owns the code host and default editor. Gemini trails on agentic coding. W2 favors Microsoft on fit | The P1 coding play (MS-EC-01) and continuity (MS-P0-1) | Gemini leads independent agent or coding indices for two quarters |
| C2 (cost half) BET-6 against Microsoft | GPT-6.2 Sol leads on AA cost per task [21] | The foundation move measures cost per task against Sol (re:Invent P0-6) | A Gemini model reaches AA's cost frontier |
| C3 Agent execution as a revenue bet | Microsoft meters agents directly. The runtime is a small share of the bill | Agent Runtime quotas (re:Invent PE-06) | Runtime and harness share of agentic spend rises materially |
| C7 Startup acquisition | Transient segment. A 24% Microsoft-only discount erases W1A | The re:Invent P1 program (GT-05) | The P0 quota and price fixes land, and cohort retention rises [INPUT] |
| C9 Personal agents | Early market. Consumer assets do not move Cloud AI deals (05-G) | P2 option, unchanged | Measurable agent-commerce volume |
| A10 Mainland China | Google has no mainland region [65]. Azure operates through 21Vianet [66] | Serve outbound Chinese firms in their target markets (13, P2), subject to policy review | A change in Google's policy |
| A11 OpenAI's proprietary models | Contractual: Microsoft holds model rights to 2032 [60] | Concede, as in re:Invent (EX-08) | A change in OpenAI's distribution terms |
| A13 Physical AI | No enterprise revenue pool evidenced | P2 watch | Named enterprise robotics deployments on Gemini |

**What this document deliberately does not recommend.** It does not recommend copying Microsoft's launches. That rules out:

- a suite bundle that matches E7, or security bundling into the productivity suite;
- a business-applications suite;
- a credits meter for everyday AI;
- a Purview-style estate-wide governance product;
- a Windows-style endpoint agent;
- dollar-for-dollar investment pledges.

It also does not recommend putting Gemini on Foundry or inside Microsoft 365 Copilot while Gemini differentiates (`09`, MS-D1).

Where a gap must close for deals to proceed, such as label handling (G-MS-09) or identity federation (G-MS-05), it is treated as a fix in `09`, not as a bet.

## Sources

1. Packaging and pricing updates for Microsoft 365 commercial suites — Microsoft, 2026-02-16. https://www.microsoft.com/en-us/licensing/news/2026-M365-Packaging-Pricing-Updates
2. Microsoft 365 E7 and Agent 365 are now generally available — Microsoft Tech Community, 2026-05-01. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
3. Microsoft 365 Copilot pricing — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/en-us/microsoft-365-copilot/pricing
4. Microsoft Copilot Credits Guide, December 2026 — Microsoft, 2026-12-01. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
5. Evolution of the Copilot pricing model — Microsoft Tech Community, 2026-09-25. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/evolution-of-the-copilot-pricing-model/4559416
6. Microsoft Ignite 2026 Book of News — Microsoft, 2026-11-17. https://news.microsoft.com/events/ignite/2026/book-of-news/
7. Introducing the new Microsoft IQ: Putting your organization's intelligence to work in every agent — Microsoft Azure Blog, 2026-11-17. https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent
8. Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work — Microsoft, 2026-11-17. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
9. More Models, One Copilot — Microsoft Copilot Blog, 2026-09-22. https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/more-models-one-copilot/4559035
10. Microsoft-Decision-1.1 is now generally available for fast, low-cost decision making — Microsoft, 2026-11-17. https://commandline.microsoft.com/microsoft-decision-model-ga/
11. The State of Enterprise AI: Budgets Are Growing and Platform Lineups Remain in Flux — Morning Consult, 2026-08-03. https://morningconsult.com/articles/state-of-enterprise-ai
12. Microsoft Q1: Copilot usage jumps, seat count goes missing — UC Today, 2026-10-29. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing
13. AI features and pricing updates for Google Workspace Business editions — Google, 2026-12-03. https://knowledge.workspace.google.com/admin/billing/ai-features-and-pricing-updates-for-google-workspace-business-editions
14. Gemini Enterprise editions — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/enterprise/docs/editions
15. Gemini Enterprise release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
16. Q4 earnings call: Remarks from our CEO — Google, 2026-02-04. https://blog.google/inside-google/message-ceo/alphabet-earnings-q4-2025/
17. Configure Workforce Identity Federation with Microsoft Entra ID — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id
18. Experience easier migration and collaboration between Google Workspace and Microsoft 365 — Google Workspace, 2026-10. https://workspace.google.com/blog/product-announcements/experience-easier-migration-and-collaboration-between-google-workspace-and-microsoft-365
19. Use Gemini in Chrome, your AI browsing assistant — Google Workspace Updates, 2025-10-03. https://workspaceupdates.googleblog.com/2025/10/use-gemini-in-chrome-ai-browsing-assistant.html
20. Welcome to Gemini at Work 2026: Introducing the Gemini agent — Google Cloud, 2026-10-08. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
21. LLM Leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/leaderboards/models
22. LMArena Agent Index — BenchLeader, 2026-12-05 (accessed). https://www.benchleader.com/benchmarks/lmarena_agent_index
23. 2026: The State of Enterprise AI — Menlo Ventures, 2026-11-03. https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
24. MLPerf Training v6.1: Bigger Clusters, Broader Hardware — MLCommons, 2026-11-17. https://mlcommons.org/2026/11/mlperf-training-v6-1-insights/
25. MLPerf Training v6.1 results for Ironwood — Google, 2026-11-16. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus/
26. Cloud TPU pricing — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/tpu/pricing
27. Azure Retail Prices API — Microsoft, 2026-12-05 (accessed). https://prices.azure.com/api/retail/prices
28. Microsoft to expand Azure Maia system to multi-gigawatt deployments — Microsoft, 2026-10-12. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/
29. Maia 200: The AI accelerator built for inference — Microsoft, 2026-01-26. https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/
30. 2026 Q3 Earnings Call transcript — Alphabet, 2026-10-28. https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf
31. Our eighth generation TPUs: two chips for the agentic era — Google, 2026-04-22. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
32. Microsoft, NVIDIA and Anthropic announce strategic partnerships — Microsoft, 2025-11-18. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/
33. Expanding our use of Google Cloud TPUs and services — Anthropic, 2025-10-23. https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services
34. Broadcom Form 8-K — SEC EDGAR, 2026-04-06. https://www.sec.gov/Archives/edgar/data/1730168/000119312526144028/d87999d8k.htm
35. Gemini is now available anywhere — Google Cloud, 2025-08-28. https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere
36. Gemini Enterprise locations — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini/enterprise/docs/locations
37. Data residency (generative AI) — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency
38. Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot — Microsoft 365 Blog, 2025-11-04 (updated 2026-04-03). https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
39. RM571886 – Microsoft Copilot (Microsoft 365): Local inferencing — Microsoft 365 Roadmap mirror, 2026-09-23. https://mc.merill.net/message/RM571886
40. Compare hosting options for Claude models in Microsoft Foundry — Microsoft Learn, 2026-11-24. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison
41. Region availability for Foundry Models sold by Azure — Microsoft Learn, 2026-10-19. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability
42. Advancing digital sovereignty with greater control and choice — Microsoft, 2026-10-20. https://blogs.microsoft.com/blog/2026/10/20/advancing-digital-sovereignty-with-greater-control-and-choice/
43. 10 more announcements for Workspace at Next 2026 — Google Workspace, 2026-04-22. https://workspace.google.com/blog/product-announcements/10-more-announcements-workspace-at-next-2026
44. KDDI news release (Gemini on Google Distributed Cloud trial) — KDDI, 2026-12-05 (accessed). https://newsroom.kddi.com/english/news/detail/kddi_nr-1103_4634.html
45. BigQuery release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/bigquery/docs/release-notes
46. Gemini Enterprise Agent Platform release notes — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
47. Salesforce and Google Cloud unify infrastructure and agents — Salesforce, 2026-09-15. https://www.salesforce.com/ca/news/stories/salesforce-google-cloud-unify-infrastructure-and-agents/
48. Microsoft Ignite 2026: Dynamics Moves Into Copilot, Salesforce Too — CX Today, 2026-11-18. https://cxtoday.com/microsoft-ignite-2026-day-1-cci-copilotforce
49. GitHub launches Copilot Fusion as agents start 40% of pull requests — The Next Web, 2026-10-28. https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents
50. Stack Overflow Developer Survey 2026, Technology — Stack Overflow, 2026-10-06. https://survey.stackoverflow.co/2026/technology
51. JetBrains Developer Ecosystem 2026 coding-agent adoption — Gigazine, 2026-08-24. https://gigazine.net/gsc_news/en/20260824-ai-coding-agent-adoption-trends/
52. Google Antigravity — Pricing — Google, 2026-12-05 (accessed). https://antigravity.google/pricing
53. Gemini Code Assist sunset — Google Cloud docs, 2026-12-03. https://docs.cloud.google.com/gemini/docs/codeassist/sunset
54. GitHub Copilot users threaten exit as metered billing kicks in — The Register, 2026-06-02. https://www.theregister.com/ai-and-ml/2026/06/02/github-copilot-users-threaten-exit-as-metered-billing-kicks-in/5249826
55. Microsoft's business software ecosystem (case page) — UK Competition and Markets Authority, 2026-12-02. https://www.gov.uk/cma-cases/microsofts-business-software-ecosystem
56. Commission launches market investigations on cloud computing services under the Digital Markets Act — European Commission, 2025-11-18. https://digital-markets-act.ec.europa.eu/commission-launches-market-investigations-cloud-computing-services-under-digital-markets-act-2025-11-18_en
57. Service Level Agreements for Microsoft Online Services (December 2026) — Microsoft, 2026-12-05 (accessed). https://www.microsoft.com/licensing/docs/documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(December_2026)(CR).docx
58. Gemini Online Inference API on Gemini Enterprise Agent Platform SLA — Google Cloud, 2026-06-30. https://cloud.google.com/vertex-ai/generative-ai/sla
59. Microsoft 365 outage: Company exec lifts lid on the 'cascading failure' that caused lengthy disruption — ITPro, 2026-11-16. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption
60. The next phase of the Microsoft-OpenAI partnership — Microsoft, 2026-04-27. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
61. Gemini 4 Neon — Google Cloud docs, 2026-12-04. https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon
62. Model versions and lifecycle — Google Cloud docs, 2026-12-05 (accessed). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions
63. Tech Mahindra and Google Cloud Expand Strategic Partnership to Scale Agentic AI Across Global Enterprises — Google Cloud Press Corner, 2026-12-03. https://www.googlecloudpresscorner.com/2026-12-03-Tech-Mahindra-and-Google-Cloud-Expand-Strategic-Partnership-to-Scale-Agentic-AI-Across-Global-Enterprises
64. Next '26: Redefining security for the AI era with Google Cloud and Wiz — Google Cloud, 2026-04-22. https://cloud.google.com/blog/products/identity-security/next26-redefining-security-for-the-ai-era-with-google-cloud-and-wiz
65. Google Cloud locations — Google Cloud, 2026-03-27. https://cloud.google.com/about/locations
66. Service availability and roadmaps for Azure in China — Microsoft Learn, 2026-11-04. https://learn.microsoft.com/en-us/azure/reliability/sovereign-cloud-china
67. Speech to Speech leaderboard — Artificial Analysis, 2026-12-05 (accessed). https://artificialanalysis.ai/speech-to-speech
68. What's new in Microsoft Foundry, Ignite 2026 — Microsoft, 2026-11-24. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
69. Security for the agentic era, powered by Microsoft Perception — Microsoft Security Blog, 2026-11-17. https://microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception
70. Agent Platform pricing (Gemini models) — Google Cloud, 2026-12-05 (accessed). https://cloud.google.com/vertex-ai/generative-ai/pricing
71. FY27 Q1 earnings conference call — Microsoft Investor Relations, 2026-10-28. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1
72. Azure OpenAI Service pricing — Microsoft, 2026-12-05 (accessed). https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
73. Introducing Workspace Intelligence — Google Workspace blog, 2026-04-22. https://workspace.google.com/blog/product-announcements/introducing-workspace-intelligence
74. Google kills off Jules, its AI coding agent — TechRadar, 2026-11-02. https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to
75. Firebase Studio sunset and project migration — Firebase docs, 2026-12-05 (accessed). https://firebase.google.com/docs/studio/migrating-project
76. Break free from Microsoft 365's lock-in, vulnerabilities, and outages with Google Workspace and partners — Google Workspace blog, 2025-10-16. https://workspace.google.com/blog/product-announcements/m365-alternative-business-continuity?hl=en
77. 2026 Q2 Earnings Call transcript — Alphabet, 2026-07-22. https://s206.q4cdn.com/479360582/files/doc_events/2026/Jul/22/2026_Q2_Earnings_Transcript.pdf
78. An important update: transitioning Gemini CLI to Antigravity CLI — Google Developers Blog, 2026-05-19. https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
79. Understanding deployment types in Microsoft Foundry Models — Microsoft Learn, 2026-08-12. https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/deployment-types
