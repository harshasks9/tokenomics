# ledger-msft — Microsoft AI promise-to-delivery ledger (commitments 2020–2025, tested on 2026-12-05)

As of 2026-12-05. Independent analysis from public sources; no Microsoft-internal data. This audit uses the same standard and verdict
vocabulary as the Google ledger in the re:Invent study (`src/lib/reinvent-2026/research/ledger-google.md`). Evidence labels: FACT /
MSFT-CLAIM / OTHER-CLAIM / INDEPENDENT / ESTIMATE / HYPOTHESIS, with confidence H/M/L. Failure is never inferred from missing public
data: where delivery or adoption could not be confirmed, the verdict is UNVERIFIABLE. DELIVERED-LIMITED-ADOPTION is used only where
there is positive evidence of limited adoption.

**Scope.** Ignite (2020–2025), Build, earnings-call and major launch commitments, mostly in AI, with a few earlier platform bets for
context. Several 2026 claims are included where they restate or extend an earlier commitment. The full record for each entry, with
promised outcome, timeline, adoption evidence, remaining gap and customer consequence, is in `ledger-msft.json`.

**Method note / limitation.** About 37 web searches and 17 fetches. Ignite 2026 and quarterly-results facts were reused from sibling files
in this folder (inventory-ai, inventory-infra, msft-strategy, independent) by citing their underlying URLs. Some promise-side URLs for
2021–2024 items were not re-fetched (see Gaps). Those entries carry M confidence.

---

## Part 1 — Ledger (47 entries)

Verdict scale: DELIVERED · DELAYED · PARTIAL · LIMITED-AVAILABILITY · DELIVERED-LIMITED-ADOPTION · DEPRECATED-REPOSITIONED ·
MISSED-EXPLICIT · ASPIRATIONAL-NOT-COMMITMENT · UNVERIFIABLE.

**Distribution:** DELIVERED 17 · UNVERIFIABLE 9 · PARTIAL 7 · DEPRECATED-REPOSITIONED 5 · DELAYED 4 · DELIVERED-LIMITED-ADOPTION 2 · LIMITED-AVAILABILITY 1 · ASPIRATIONAL-NOT-COMMITMENT 1 · MISSED-EXPLICIT 1.

### A. Custom silicon, capacity and infrastructure

| ID | Promise (date) | What shipped / status on 2026-12-05 | Verdict | Conf. |
|---|---|---|---|---|
| PD-MSFT-001 | Maia 100 to 'roll out early next year' (2024), 'initially powering' Copilot and Azure OpenAI (2023-11-15) | Never a customer SKU. No volumes or workload share disclosed. Superseded by Maia 200 (Jan 2026), and absent from Microsoft's Oct 2026 Maia update. [1][2][3] | UNVERIFIABLE | M |
| PD-MSFT-002 | Second-generation Maia (Braga) planned for 2025 (reported internal roadmap; public statement Nov 2023 gave no date) | Production reported slipped to 2026 (The Information/Reuters, Jun 2025). Maia 200 launched 2026-01-26; Maia 300 'production deployments in 2027'. [4][5][6][3] | DELAYED | M |
| PD-MSFT-003 | Maia 200 inference accelerator; Foundry and GitHub Copilot on Maia 'by end of year' (2026-01-26; 2026-10-12) | Production for Copilot, Teams, Cowork and MAI. SDK preview. No customer instance type. Foundry milestone still open. [6][3] | LIMITED-AVAILABILITY | M |
| PD-MSFT-004 | Cobalt 100 rollout 'early next year' (2023-11-15) | VMs GA Oct 2024. 'Up to 50%' price-performance gain vs prior Arm VMs (MSFT-CLAIM). Succeeded by Cobalt 200. [1][7][8] | DELIVERED | H |
| PD-MSFT-005 | Cobalt 200 preview; availability in 2026; 'up to 50%' faster than Cobalt 100 (2025-11-18) | GA 2026-11-17 in 14 regions, 23 by end-2026. Named customers include OpenAI, Databricks and Snowflake. [9][10][8] | DELIVERED | H |
| PD-MSFT-006 | Constraints to ease after FY25 (Jan 2025, paraphrase), then 'through at least the end of our fiscal year' FY26 (Oct 2025) | Jul 2026: demand exceeds capacity, no end date. Oct 2026: demand still exceeds supply; some third-party deliveries delayed. [11][12][13][14][15][16] | DELAYED | H |
| PD-MSFT-007 | ~$80B AI datacenter investment in FY25 (2025-01-03) | FY25 capex incl. finance leases ≈ $88B. Calendar-2026 ≈ $170B. [17][18][15] | DELIVERED | M |
| PD-MSFT-008 | Serverless GPUs in Container Apps, preview (Ignite 2024) | GA 2025-03-18 (A100/T4), about 4 months after preview. Latest GPU generations not serverless. [19][20][21] | DELIVERED | H |
| PD-MSFT-009 | Cobalt 200 +50%, Maia 200 1.7x tokens/W, Maia 300 +40% tokens/MW, model router −50% cost (Nov 2025 to Oct 2026) | Products exist. All figures are vendor-run; no independent benchmarks found. [9][8][3] | UNVERIFIABLE | M |

### B. Foundation models (MAI, Phi)

| ID | Promise (date) | What shipped / status on 2026-12-05 | Verdict | Conf. |
|---|---|---|---|---|
| PD-MSFT-010 | MAI-1-preview in-house model for Copilot text use cases (2025-08-28) | LMArena #13 at debut, lower later. Superseded by MAI-Thinking-1 (Jun 2026). [22][23][24][25] | PARTIAL | M |
| PD-MSFT-011 | MAI-Thinking-1 beats Sonnet 4.6 (Jun 2026); MAI Code 2 '98% of GPT-6.1 Sol at ~40% price' (Nov 2026) | Released (GitHub Copilot GA; Foundry preview or 'coming soon'). No independent leaderboard placement found. [25][26][27][28] | UNVERIFIABLE | M |
| PD-MSFT-012 | MAI-Image-2.6 'No. 2 on Arena' (Aug 2026); earlier MAI-Image-1 top-10 | Arena corroborated launch ranks. 2.6 at #7 by 2026-11-16. Models available in Copilot and Foundry. [29][30][31][32][28] | DELIVERED | M |
| PD-MSFT-013 | Phi-3/Phi-4 open SLMs that beat larger models on benchmarks (Apr and Dec 2024) | Shipped as open weights. Claims are vendor benchmarks. Microsoft's 2026 Decision-1.1 is built on Gemma 4, not Phi. [33][34][35][36] | DELIVERED | M |

### C. Microsoft 365 Copilot and the Copilot brand

| ID | Promise (date) | What shipped / status on 2026-12-05 | Verdict | Conf. |
|---|---|---|---|---|
| PD-MSFT-014 | GA 1 Nov 2023 at $30/user/month (Jul and Sep 2023) | GA on the date; $30 held. 2026 shift to E7 ($99) and usage-based billing (default from 2026-12-01 for Copilot Business via CSP). [37][38][39][40][41] | DELIVERED | H |
| PD-MSFT-015 | Adoption 'faster than any other new Microsoft 365 suite' (2024-10-30) | Paid seats 15M (Jan 2026), >20M (Apr), >30M (Jul). Seat count withheld Oct 2026. ESTIMATE: under ~8% of the base. [42][43][40][44] | UNVERIFIABLE | H |
| PD-MSFT-016 | '60%' F500 Copilots (Apr 2024) → 'nearly 70%' M365 Copilot (Oct 2024) → '90%' Copilot Studio (Apr 2025) → 'nearly 80%' Cowork (Nov 2026) | Metric and definition change each time. UK government trials: high satisfaction, mixed measured productivity (DBT: none discernible). [45][42][46][47][48][49][50] | UNVERIFIABLE | H |
| PD-MSFT-017 | Free Copilot Chat for Entra users + PAYG agents (2025-01-15) | Delivered. Evolved into Copilot Home (Chat plus Cowork) with credit-based consumption. [51][47] | DELIVERED | H |
| PD-MSFT-018 | 'Copilot for everyone' framing (Ignite 2023; 'Copilot for all' Jan 2025) | Broadly available. Paid enterprise penetration still a minority of seats; consumer share small. [52][51][40][53] | ASPIRATIONAL-NOT-COMMITMENT | M |
| PD-MSFT-019 | Copilot Pro $20/month (2024-01-15) | Replaced by Microsoft 365 Premium $19.99 (2025-10-01); Pro support ends 2026-08-01. [39][54][55][56] | DEPRECATED-REPOSITIONED | H |
| PD-MSFT-020 | Copilot bundled into Personal/Family with 'Classic' no-AI option (Jan 2025) | Bundle shipped. ACCC lawsuit (Oct 2025) alleges the Classic option was hidden; Microsoft apologised and offered refunds; no judgment yet. [57][58][59] | PARTIAL | M |
| PD-MSFT-021 | Bing Chat becomes Copilot, 'everyday AI companion' (Sep–Nov 2023) | Shipped everywhere. Similarweb ~1.1% of AI web traffic (Jan 2026) vs ChatGPT 64.5%. Microsoft claims 100M+ MAU (unverified). [52][38][53][60] | DELIVERED-LIMITED-ADOPTION | M |

### D. Agents, model choice and developer platform

| ID | Promise (date) | What shipped / status on 2026-12-05 | Verdict | Conf. |
|---|---|---|---|---|
| PD-MSFT-022 | Copilot Studio autonomous agents, preview 'next month' (2024-10-21) | Preview Nov 2024 → GA Mar 2025. Computer use and agent-to-agent GA May 2026. [61][62][46] | DELIVERED | H |
| PD-MSFT-023 | Azure AI Agent Service preview (Ignite 2024) | GA May 2025 (Build). Next-gen Foundry Agent Service GA 2026-03-16 (Responses API; migration). [63][64][65][28] | DELIVERED | H |
| PD-MSFT-024 | A2A in Foundry and Copilot Studio; MCP across the stack (May 2025) | Foundry A2A v1.0 GA; MCP auth GA (Mar 2026); Copilot Studio agent-to-agent GA (May 2026). [66][64][67][65][68] | DELIVERED | M |
| PD-MSFT-025 | Agent 365 control plane for all agents (Ignite 2025) | GA 2026-05-01 at $15/user/month. Gartner: incomplete. Shadow and local agent and MCP governance still preview (Ignite 2026). [9][69][41][70][68] | PARTIAL | M |
| PD-MSFT-026 | Models-as-a-Service multi-vendor catalog (Ignite 2023) | Delivered. >11,000 models (MSFT-CLAIM). Router across 50 models (Ignite 2026). [2][71][28] | DELIVERED | H |
| PD-MSFT-027 | Claude in M365 Copilot (Sep 2025) and Foundry (Nov 2025) | Delivered; Claude initially hosted outside Microsoft-managed environments. Model choice in Copilot (Ignite 2026). [72][73][47][28] | DELIVERED | H |
| PD-MSFT-028 | Azure AI Foundry unified platform (Ignite 2024) | Delivered. Renamed Microsoft Foundry (Nov 2025); new portal and Agent Service v2 migration. [74][9][28] | DELIVERED | M |
| PD-MSFT-029 | Windows Copilot Runtime / Copilot Library, 40+ on-device models (Build 2024) | Some APIs shipped; Phi Silica gated (unlock token). Renamed twice; NPU requirement dropped. [75][35][76][77] | PARTIAL | M |

### E. Windows, devices and Ignite 2021 platform bets

| ID | Promise (date) | What shipped / status on 2026-12-05 | Verdict | Conf. |
|---|---|---|---|---|
| PD-MSFT-030 | Recall ships with Copilot+ PCs on 2024-06-18 (2024-05-20) | Pulled 2024-06-13; GA 2025-04-25 (non-EEA); EEA mid-2025. [78][79][80][81][82] | DELAYED | H |
| PD-MSFT-031 | Copilot+ PC category, 40+ TOPS NPU (2024-05-20) | IDC: 2.3% of Windows PCs Q1 2025. Microsoft pivoted to 'every Windows 11 PC an AI PC'; NPU de-emphasised. [78][83][77] | DELIVERED-LIMITED-ADOPTION | M |
| PD-MSFT-032 | Microsoft Mesh mixed-reality platform (Ignite, 2021-03-02) | Retired 2025-12-01; Teams immersive events (≤16-person meetings) as replacement. [84][85][86][87] | DEPRECATED-REPOSITIONED | H |
| PD-MSFT-033 | Azure Percept edge AI platform (Ignite, Mar 2021) | Retired 2023-03-30. [85][88] | DEPRECATED-REPOSITIONED | M |

### F. The OpenAI relationship

| ID | Promise (date) | What shipped / status on 2026-12-05 | Verdict | Conf. |
|---|---|---|---|---|
| PD-MSFT-034 | Azure the 'exclusive cloud provider' for all OpenAI workloads (2023-01-23) | ROFR (Jan 2025) → restructuring (Oct 2025) → non-exclusive licence, OpenAI on any cloud, 'ship first on Azure' (2026-04-27). [89][90][91][92][93] | DEPRECATED-REPOSITIONED | H |
| PD-MSFT-035 | Same-day OpenAI flagship models on Azure (GPT-4o May 2024; GPT-5 Aug 2025) | Held. Launch access often registration- and region-gated. [94][95][92][28] | DELIVERED | M |
| PD-MSFT-036 | $250B incremental Azure commitment; IP rights to 2032 (2025-10-28) | RPO $625B (FY26 Q2). Amended Apr 2026. Drawdown undisclosed. [91][43][92] | UNVERIFIABLE | M |
| PD-MSFT-037 | Azure OpenAI Service, invite-only (Ignite, 2021-11-02) | GA 2023-01-16; absorbed into Foundry (2024–25). [96][97][45] | DELIVERED | H |

### G. Security and responsible AI

| ID | Promise (date) | What shipped / status on 2026-12-05 | Verdict | Conf. |
|---|---|---|---|---|
| PD-MSFT-038 | SFI (Nov 2023); 'security above all else' (May 2024) | Four self-reported progress reports (latest Jul 2026: 3 objectives at target). ToolShell (Jul 2025), Copilot DLP bug (2026). [98][99][100][101][102] | PARTIAL | M |
| PD-MSFT-039 | Act on CSRB recommendations after Storm-0558 (Apr–Jun 2024) | Progress reported only via SFI. No independent follow-up review found. [103][104][100] | UNVERIFIABLE | M |
| PD-MSFT-040 | Copilot honours permissions, labels and DLP (2023) | EchoLeak (fixed May 2025); DLP bypass bug CW1226324 (Jan–Feb 2026, fixed). [38][105][106][107][108] | PARTIAL | H |
| PD-MSFT-041 | Copilot Copyright Commitment (2023-09-07) | In terms; no public invocation found. [109] | UNVERIFIABLE | M |

### H. Data integration, partner ecosystem, regulation and regions

| ID | Promise (date) | What shipped / status on 2026-12-05 | Verdict | Conf. |
|---|---|---|---|---|
| PD-MSFT-042 | Fabric GA + zero-ETL Mirroring (Ignite 2023) | Fabric GA Nov 2023; Azure SQL mirroring GA Nov 2024; Snowflake GA Nov 2024; others later. [110][2][111][112][113] | DELIVERED | M |
| PD-MSFT-043 | Oct 2022 licensing changes to ease partner-cloud use (2022-08-29) | Hyperscalers excluded. CMA found harm (Jul 2025); SMS investigation (May 2026), proposed designation (Oct 2026). [114][115][116][117][118] | PARTIAL | H |
| PD-MSFT-044 | Azure Local-based product for EU hosters within 9 months (2024-07-10) | Deadline missed. ECCO: Azure Local 'will not deliver the full set of features'. Revised terms Jul 2025. [119][120][121][122][123] | MISSED-EXPLICIT | H |
| PD-MSFT-045 | EU Data Boundary by end of 2022 (2021-05-06) | Phased: Jan 2023, Jan 2024, completed 2025-02-26. [124][125][71] | DELAYED | M |
| PD-MSFT-046 | +40% EU datacenter capacity, 200+ DCs by 2027, sovereignty commitments (2025-04-30) | New regions and contracts cited; no capacity figure in the one-year review; sovereignty disputed. [126][71][127] | UNVERIFIABLE | M |
| PD-MSFT-047 | Copilot Workspace technical preview (2024-04-29) | Sunset 2025-05-30 → Copilot coding agent and Spaces. [128][129] | DEPRECATED-REPOSITIONED | H |

---

## Patterns

**Verdict distribution (47 entries).** DELIVERED 17 · UNVERIFIABLE 9 · PARTIAL 7 · DEPRECATED-REPOSITIONED 5 · DELAYED 4 · DELIVERED-LIMITED-ADOPTION 2 · LIMITED-AVAILABILITY 1 · ASPIRATIONAL-NOT-COMMITMENT 1 · MISSED-EXPLICIT 1.

Selection caveat: entries were chosen to test the brief's hypotheses (silicon, models, Copilot, Windows AI, OpenAI, security,
partners, regions), not sampled at random. The distribution is therefore not directly comparable with the Google ledger (34 entries,
re:Invent study). Treat the comparison below as a HYPOTHESIS.

### Where Microsoft consistently delivers (fair reading)

1. **Dated GA commitments for Azure platform services and Copilot SKUs.** Microsoft 365 Copilot reached GA on the announced day
   at the announced price (PD-MSFT-014). Cobalt 100 and Cobalt 200 landed inside their stated years (-004, -005). Container Apps
   serverless GPUs, Copilot Studio autonomous agents, Azure AI Agent Service and Agent 365 moved from preview to GA in 4–6 months
   (-008, -022, -023, -025).
2. **Model access and model choice.** OpenAI flagships have arrived on Azure on launch day (-035). The Models-as-a-Service catalog grew
   to >11,000 models (-026), and Anthropic Claude went into both Copilot and Foundry (-027). As OpenAI exclusivity unwound (-034), Microsoft
   repositioned around multi-model choice faster than it repositioned its own models.
3. **Adopting rival or open standards quickly.** A2A (a Google-originated protocol) and MCP reached GA across Foundry and Copilot Studio
   within about 12 months (-024).
4. **Capital execution and commercial packaging.** The $80B FY25 capex pledge was exceeded (-007). The free Copilot Chat tier plus metered
   agents shipped as described (-017). SKU repackaging (E7, Copilot Business, usage-based billing) is fast, though not always predictable
   for buyers (-014).
5. **Data platform.** Fabric GA and zero-ETL mirroring for the main sources were delivered, about 12 months from announcement to first
   mirroring GA (-042).

### Where narrative runs ahead of product maturity

1. **Custom AI accelerators (but not CPUs).** Maia 100 never became a customer SKU and its serving scale was never disclosed (-001).
   The successor slipped about a year against the reported plan (-002). Maia 200 is internal-only, with Foundry and GitHub Copilot due
   "by end of year" (-003). Efficiency claims are vendor-run only (-009). Cobalt CPUs, by contrast, delivered on time (-004, -005).
2. **First-party frontier models.** MAI-1-preview debuted at #13 on LMArena (-010). The 2026 claims of parity with Claude and GPT-6.x are
   self-reported, with no independent leaderboard placement found (-011). Image models are the exception: Arena-corroborated top-tier
   launches (-012). At Ignite 2026 Microsoft built its Decision-1.1 router on Google's Gemma 4, not on Phi [36] (-013).
3. **Windows AI.** Recall shipped about 10 months late (-030). Copilot+ PCs were 2.3% of Windows PCs sold in Q1 2025, and the NPU-first
   strategy was reversed (-031). The developer runtime was renamed twice and its flagship local-LLM API is access-gated (-029).
4. **Adoption metrics.** The Fortune 500 statistic changed metric four times (Copilots → Microsoft 365 Copilot → Copilot Studio → Cowork),
   with "use" never defined (-016). Paid seats were disclosed for three quarters, then withheld in Oct 2026 (-015). Consumer Copilot
   holds ~1–2% of AI web traffic (-021).
5. **Capacity.** The end date for constraints moved at least twice and is now open-ended (-006), even as Microsoft says it added "more
   capacity in the last 18 months than in Azure's first decade" [16].
6. **Security and trust.** SFI progress is self-reported (-038). CSRB follow-through cannot be independently verified (-039).
   AI-specific data-control failures recurred: EchoLeak in 2025 and the DLP bypass in 2026 (-040). The 12–14 Nov 2026 Microsoft 365
   outage, for which Nadella apologised at the Ignite 2026 keynote, is a reliability rather than a security event [102][130].
7. **Partner and regulatory commitments.** The only MISSED-EXPLICIT in the sample is the CISPE settlement product (-044). The EU Data
   Boundary finished about 26 months after its original target (-045). The 2022 licensing changes are now under a CMA SMS investigation
   (-043). Progress on the European capacity pledge is unreported (-046).
8. **Platform bets retired or folded.** Mesh, Percept, Copilot Workspace and Copilot Pro were retired 1–4 years after launch
   (-032, -033, -047, -019). Deprecation runways were shorter and less formal than Google's published model-lifecycle policy (HYPOTHESIS).

### Announcement-to-GA timing (ESTIMATE, from entries with clear dates)

| Item | Announced → GA | Slip vs stated timing |
|---|---|---|
| Azure OpenAI Service | Nov 2021 → Jan 2023 (14 mo) | none stated |
| Fabric | May 2023 → Nov 2023 (6 mo) | none |
| Microsoft 365 Copilot | Mar 2023 → 1 Nov 2023 (7.5 mo) | none (dated Sep 2023, met) |
| Cobalt 100 | Nov 2023 → Oct 2024 (11 mo) | within "2024" |
| Fabric mirroring (Azure SQL) | Nov 2023 → Nov 2024 (12 mo) | none stated |
| Recall | May 2024 → Apr 2025 (11 mo) | ~10 mo vs 18 Jun 2024; EEA ~14 mo |
| ACA serverless GPUs | Nov 2024 → Mar 2025 (4 mo) | none stated |
| Copilot Studio autonomous agents | Oct 2024 → Mar 2025 (4.5 mo) | preview on time |
| Azure AI Agent Service | Nov 2024 → May 2025 (6 mo) | none stated |
| Agent 365 | Nov 2025 → May 2026 (5.5 mo) | none stated |
| Cobalt 200 | Nov 2025 → Nov 2026 (12 mo) | within "2026" (last weeks) |
| EU Data Boundary (completion) | May 2021 → Feb 2025 (45 mo) | ~26 mo vs "end of 2022" |
| CISPE product | Jul 2024 → not delivered as specified | 9-month deadline missed |

Median announcement-to-GA for the 11 product GAs (excluding EU Data Boundary and CISPE) is **7.5 months**, close to the 7–8 months
estimated for Google in the sibling ledger. Microsoft's material slips cluster in **Windows/devices** and in **regulatory or partner
commitments**, not in Azure platform GAs.

**Comparison in kind with Google (HYPOTHESIS, M).** Both companies ship platform GAs 4–12 months after preview, and both rename heavily.
Microsoft's sample has one explicit miss (a regulatory settlement); Google's has none. Microsoft's distinctive risks are four.
(a) Adoption metrics whose definitions shift, and a seat disclosure that was discontinued.
(b) A silicon narrative that has not yet become customer-rentable accelerators.
(c) Partner and regulatory commitments that run late.
(d) Windows AI features that were redesigned after launch.
Google's distinctive risks (per ledger-google) are preview-only frontier models, short model lifecycles and TPU timing.

---

## Ignite 2026 announcement categories that deserve more scrutiny

Ignite 2026 ran 17–20 Nov 2026 [68]. Each category below is linked to the track record above.

1. **"Frontier"-gated agent features and agent governance.** Agent 365 Cost Management (preview), Business Analytics (Frontier),
   shadow/local agent and MCP server governance (preview), Autopilot and Workspaces (Frontier) [68][47].
   *Record:* Agent 365 went GA with core scope while Gartner judged it incomplete (-025). Frontier-to-GA typically takes 5–12 months.
   *Ask:* GA dates, and whether governance is priced per user, per agent or by consumption.
2. **First-party model price-performance claims.** "MAI Code 2: 98% of GPT-6.1 Sol performance at ~40% price"; MAI Cyber 2 Flash beats
   GPT-6 Astra; Decision-1.1 "79x cheaper" [27][36]. *Record:* MAI-1 at #13 (-010), 2026 parity claims unverified
   (-011). Microsoft itself says MAI Code 2 is not tuned for long-horizon agentic work. *Ask:* independent evaluations (Arena, Artificial
   Analysis, SWE-bench run by third parties) and Foundry GA dates ("coming soon").
3. **Adoption statistics.** "Nearly 80% of the Fortune 500 companies use Cowork"; E7 "millions of paid seats"; Decision-1.1 ">4,000
   customers in ~5 weeks" [47][40][36]. *Record:* shifting denominators and seat disclosure halted
   (-015, -016). *Ask:* the definition of "use", seats per company, and paid versus trial.
4. **Consumption pricing.** Usage-based billing on by default for Copilot Business via CSP (from 2026-12-01; 4,000-credit default cap);
   Copilot Credits across Cowork, Today Feed and agents [40][47]. *Record:* consumer AI price rises led to an
   ACCC lawsuit over disclosure (-020). *Ask:* default caps, admin controls, and price per task versus per seat.
5. **Custom silicon and capacity milestones.** Cobalt 200 at 23 regions by end-2026; Maia 200 serving Foundry and GitHub Copilot by
   end-2026; Maia 300 "40% more tokens per megawatt" in 2027 [16]. *Record:* Maia has been internal-only and its claims are
   vendor-run (-001 to -003, -009); capacity guidance has been open-ended since Jul 2026 (-006). *Watch:* whether the year-end
   milestones land and whether any Maia capacity becomes customer-selectable.
6. **Windows agentic features.** Copilot on Windows local file management, diagnostics and Windows Search (preview); agent isolation
   process container (preview); Windows 365 for Agents [68]. *Record:* Recall was pulled and redesigned after security
   criticism (-030), and the NPU strategy reversed (-031). *Expect:* security-driven redesign risk and slow enterprise enablement.
7. **Security and trust claims for agents.** Transparency Initiative; Defender runtime protection for local AI agents; Entra Agent ID
   previews; Microsoft Perception GA [68][130]. *Record:* SFI progress is self-reported, and Copilot data-control
   failures recurred (-038 to -040). *Ask:* third-party attestations and incident-disclosure commitments.
8. **Rebrands presented as launches.** Microsoft IQ (Work/Fabric/Foundry/Web IQ, "GA, no new SKU"), "Copilot is the new operating system
   for work", Copilot Notebooks → Workspaces, managed fine-tuning → Managed Training, Project Perception → Microsoft Perception
   [68][28][130]. *Classify* each as NET-NEW or REBRAND-REPACKAGE before counting it as innovation.
9. **Openness claims.** Plugins reusable across ChatGPT and Claude; the Salesforce partnership; MCP governance. *Record:* strong on
   protocols (-024, -027), weak on licensing (-043, -044).
10. **Sovereignty and EU commitments.** *Record:* the EU Data Boundary was 26 months late (-045), and progress on the 2025 capacity
    pledge is unreported (-046).

---

## Renames: how often Microsoft renamed AI products, and what it means for customers

| Date | Old name → new name | Type | Conf. |
|---|---|---|---|
| 2022-04 | Azure Purview → Microsoft Purview | rebrand | M |
| 2023-07 | Azure Cognitive Services → Azure AI Services | rebrand | M |
| 2023-11-15 | Azure Cognitive Search → Azure AI Search | rebrand | M |
| 2023-11-15 | Bing Chat / Bing Chat Enterprise → Copilot / Copilot with commercial data protection [52] | rebrand | H |
| 2023-11-15 | Power Virtual Agents → Copilot Studio [52] | rebrand + scope | H |
| 2023-11 → 2024-09 | Microsoft 365 Copilot → Copilot for Microsoft 365 → Microsoft 365 Copilot | rebrand (round trip) | M |
| 2024-04 → late 2024 | Security Copilot → Microsoft Copilot for Security → Microsoft Security Copilot | rebrand (round trip) | M |
| 2024-11-19 | Azure AI Studio → Azure AI Foundry; Azure OpenAI Service placed under it [63] | consolidation | H |
| 2024-11-19 | Azure Stack HCI → Azure Local [63] | rebrand | H |
| 2025-01-15 | Copilot with (enterprise) data protection → Microsoft 365 Copilot Chat; Microsoft 365 app → Microsoft 365 Copilot app [51] | rebrand | H |
| 2025-05 | Windows Copilot Runtime → Windows AI Foundry [76] | rebrand + scope | H |
| 2025-05 | Azure AI Agent Service → (Azure AI) Foundry Agent Service | rebrand | M |
| 2025-05-30 | GitHub Copilot Workspace → Copilot coding agent / Spaces (PD-MSFT-047) | retire + reposition | H |
| 2025-10-01 | Copilot Pro → Microsoft 365 Premium (PD-MSFT-019) | retire + rebundle | H |
| 2025-11-18 | Azure AI Foundry → Microsoft Foundry; Azure OpenAI → "Azure OpenAI in Foundry Models" [9] | rebrand | H |
| 2025-11 | Windows AI Foundry → Microsoft Foundry on Windows [76] | rebrand | H |
| 2025-11 | Azure AI Services → Foundry Tools | rebrand | L |
| 2025-12-01 | Microsoft Mesh → Teams immersive events (PD-MSFT-032) | retire + fold-in | H |
| 2026-11-17 | Copilot Notebooks → Copilot Workspaces; managed fine-tuning → Managed Training; Project Perception → Microsoft Perception [68][28] | rebrand | H |

**Frequency (ESTIMATE, M).** About 19 AI-related renames in the 36 months from Nov 2023 to Nov 2026, roughly one every two months.
Every Ignite since 2023 has carried at least two. Two names made a round trip within a year (Microsoft 365 Copilot; Security Copilot).
The model platform has carried three names in three years (Azure AI Studio → Azure AI Foundry → Microsoft Foundry), and the Windows
developer AI platform three names in 18 months.

**What it implies for customers.**
1. *Capability mostly persists, but cost does not.* Most renames were REBRAND-REPACKAGE with no loss of capability, which is distinct
   from the retirements (Mesh, Percept, Copilot Workspace, Copilot Pro). The cost falls on documentation, training, procurement SKUs,
   contract references, admin policies and search. Fragmented documentation is the most frequent practical complaint (HYPOTHESIS).
2. *Renames often travel with re-platforming.* The Foundry rename coincided with a new portal and Agent Service v2 on the Responses API.
   The Windows rename coincided with dropping the NPU requirement. A rename is therefore a prompt to check for API or SDK migrations.
3. *Renames are leading indicators of strategic emphasis.* The Copilot → agents → "Frontier" → "Copilot as the operating system for
   work" sequence shows where Microsoft concentrates investment, and where earlier names (Copilot Pro, Copilot+ PC) are being de-emphasised.
4. *For the Ignite 2026 inventory,* treat a new name as REBRAND-REPACKAGE unless a new API, SKU, region or documented capability exists.
5. *Symmetry.* Google renamed heavily too (Bard, Duet AI, Agentspace, Vertex AI → Gemini Enterprise Agent Platform; see ledger-google).
   Microsoft's churn is concentrated in the "Copilot" and "Foundry" umbrellas, where more than ten distinct products share the Copilot name.

---

## Gaps

- Several promise-side URLs for 2021–2024 items come from known Microsoft publication paths and were not re-fetched in this run: the EU Data Boundary May 2021 blog (URL path and exact 'end of 2022' wording), the Ignite March 2021 Book of News (Mesh, Percept), Cobalt 100 GA blog, Copilot Pro and consumer-bundle blogs, the Aug 2022 licensing blog, the GPT-4o and GPT-5 Azure blogs, the Phi-4 blog and the Mesh 2021 feature. Confidence is M where these carry the promise.
- The Jan 2025 capacity-constraint wording (FY25 Q2 call) is a paraphrase; the transcript was not re-fetched. Later statements (Oct 2025, Jul 2026, Oct 2026) were verified via transcripts or secondary reports.
- Maia 100 deployment scale is not disclosed. Whether Maia 200 serves Foundry and GitHub Copilot 'by end of year' 2026 cannot be known before 2026-12-31.
- No independent leaderboard placement for MAI-Thinking-1 or MAI-Code-2 was found. The 2026 MAI text and coding claims remain MSFT-CLAIM.
- The ACCC v Microsoft outcome (filed 2025-10-27) and the CMA SMS final decision (investigation opened May 2026, nine-month clock) were not found as concluded.
- The CSRB's reported disbandment (Jan 2025) was not re-verified, and no independent audit of SFI objectives was found.
- The status of the ten Dynamics 365 autonomous agents (announced Oct 2024) was not individually verified.
- Microsoft's consumer Copilot MAU claims (100M+, 150M) and the FY25 Q3 'Copilot Studio ... 90% of the Fortune 500' wording were not re-fetched.
- The Microsoft 365 commercial paid-seat base used for the penetration ESTIMATE in PD-MSFT-015 (400M+) was not re-verified, so that estimate is L confidence.
- GA dates for Fabric mirroring of Cosmos DB, PostgreSQL and SQL Server were not pinned down.
- Windows 'agentic OS' commitments from Ignite 2025 (agent workspace, MCP on Windows) were not audited as separate entries. Ignite 2026 shows related features still in preview.
- Search budget: about 37 web searches and 17 fetches. Ignite 2026 and earnings facts were reused from sibling research files (inventory-ai, inventory-infra, msft-strategy, independent) by citing their underlying URLs.

---

## Sources

1. With a systems approach to chips, Microsoft aims to tailor everything 'from silicon to service' to meet AI demand. Microsoft. https://news.microsoft.com/source/features/ai/in-house-chips-silicon-to-service-to-meet-ai-demand/ (2023-11-15)
2. Microsoft Ignite 2023 Book of News. Microsoft. https://news.microsoft.com/ignite-2023-book-of-news/ (2023-11-15)
3. Microsoft to expand Azure Maia system to multi-gigawatt deployments (Scott Guthrie). Microsoft. https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/ (2026-10-12)
4. Microsoft's next-gen AI chip production delayed to 2026, The Information reports (Reuters). The Star (Reuters). https://www.thestar.com.my/tech/tech-news/2025/06/27/microsoft039s-next-gen-ai-chip-production-delayed-to-2026-the-information-reports (2025-06-27)
5. Microsoft's own AI chip delayed six months in major setback (Tom's Hardware). Tom's Hardware. https://www.tomshardware.com/tech-industry/semiconductors/microsofts-own-ai-chip-delayed-six-months-in-major-setback-in-house-chip-now-reportedly-expected-in-2026-but-wont-hold-a-candle-to-nvidia-blackwell (2025-06-27)
6. Maia 200: The AI accelerator built for inference. Microsoft. https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/ (2026-01-26)
7. Azure Cobalt 100-based virtual machines are now generally available. Microsoft Azure Blog. https://azure.microsoft.com/en-us/blog/azure-cobalt-100-based-virtual-machines-are-now-generally-available/ (2024-10-03)
8. Azure Cobalt 200 VMs now available: proven on real workloads and built for the agentic era. Microsoft Azure Blog. https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/ (2026-11-17)
9. Microsoft Ignite 2025 Book of News. Microsoft. https://news.microsoft.com/ignite-2025-book-of-news/ (2025-11-18)
10. Announcing Cobalt 200: Azure's next cloud-native CPU (Azure Infrastructure Blog). Microsoft Tech Community. https://techcommunity.microsoft.com/blog/azureinfrastructureblog/-/4469807 (2025-11-18)
11. Microsoft FY25 Q2 earnings call (investor relations event page). Microsoft. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q2 (2025-01-29)
12. Microsoft (MSFT) Q1 2026 earnings call transcript. AOL (Motley Fool transcript). https://www.aol.com/finance/microsoft-msft-q1-2026-earnings-224602431.html (2025-10-29)
13. Microsoft FY26 Q4 earnings call (investor relations event page). Microsoft. https://microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4 (2026-07-29)
14. Microsoft expects capacity constraints, capex acceleration to continue (Directions on Microsoft). Directions on Microsoft. https://www.directionsonmicrosoft.com/microsoft-expect-capacity-constraints-capex-acceleration-to-continue/ (2026-07-30)
15. Microsoft FY27 Q1 earnings call (investor relations event page). Microsoft. https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1 (2026-10-28)
16. Microsoft Ignite 2026: What's new in Azure, the platform purpose-built for AI. Microsoft Azure Blog. https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/ (2026-11-17)
17. The golden opportunity for American AI (Brad Smith). Microsoft. https://blogs.microsoft.com/on-the-issues/2025/01/03/the-golden-opportunity-for-american-ai/ (2025-01-03)
18. Microsoft FY25 Q4 press release and webcast. Microsoft. https://www.microsoft.com/en-us/investor/earnings/fy-2025-q4/press-release-webcast (2025-07-30)
19. Azure Container Apps serverless GPUs public preview (Apps on Azure Blog). Microsoft Tech Community. https://techcommunity.microsoft.com/blog/appsonazureblog/-/4288571 (2024-11-19)
20. Announcing GA for Azure Container Apps serverless GPUs. Microsoft Tech Community. https://techcommunity.microsoft.com/blog/appsonazureblog/announcing-ga-for-azure-container-apps-serverless-gpus/4394302 (2025-03-18)
21. Using serverless GPUs in Azure Container Apps (Microsoft Learn). Microsoft Learn. https://learn.microsoft.com/en-us/azure/container-apps/gpu-serverless-overview (accessed 2026-12-05)
22. Two new in-house models: MAI-Voice-1 and MAI-1-preview (Microsoft AI). Microsoft AI. https://microsoft.ai/news/two-new-in-house-models/ (2025-08-28)
23. LMArena text leaderboard update: MAI-1-preview debuts at #13 (LMArena post, via Texxr). Texxr (LMArena post). https://texxr.com/handle/lmarena_ai (2025-08-28)
24. MAI-1-preview (AI Wiki summary of LMArena placements). AI Wiki. https://aiwiki.ai/wiki/mai_1_preview/raw (accessed 2026-12-05)
25. Building a hill-climbing machine: launching seven new MAI models (Microsoft Source Asia). Microsoft. https://news.microsoft.com/source/asia/features/building-a-hillclimbing-machine-launching-seven-new-mai-models/ (2026-06-02)
26. At Build 2026, Mustafa Suleyman finally revealed Microsoft's AI moves (Digit). Digit. https://www.digit.in/features/general/at-build-2026-mustafa-suleyman-finally-revealed-microsofts-ai-moves.html (2026-06)
27. Microsoft Ignite 2026: seven new world-class models at scalable price-performance (Microsoft AI). Microsoft AI. https://microsoft.ai/news/microsoft-ignite-2026/ (2026-11-17)
28. What's new in Microsoft Foundry at Ignite 2026. Microsoft DevBlogs. https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/ (2026-11-24)
29. MAI-Image-2.6 launches at No. 2 on Arena ahead of Google, Meta and xAI (Microsoft AI). Microsoft AI. https://microsoft.ai/news/mai-image-2-6-launches-at-no-2-on-arena-ahead-of-google-meta-and-xai (2026-08)
30. Arena text-to-image leaderboard: mai-image-2.6 model page. Arena (LMArena). https://arena.ai/leaderboard/image/text-to-image/models/mai-image-2.6-nchk (accessed 2026-12-05 (ranking update 2026-11-16))
31. Arena text-to-image leaderboard: mai-image-1 model page. Arena (LMArena). https://arena.ai/leaderboard/image/text-to-image/models/mai-image-1-if7e (accessed 2026-12-05)
32. Microsoft takes on AI rivals with three new foundational models (TechCrunch). TechCrunch. https://techcrunch.com/2026/04/02/microsoft-takes-on-ai-rivals-with-three-new-foundational-models/ (2026-04-02)
33. Tiny but mighty: The Phi-3 small language models with big potential. Microsoft. https://news.microsoft.com/source/features/ai/the-phi-3-small-language-models-with-big-potential/ (2024-04-23)
34. Introducing Phi-4: Microsoft's newest small language model specializing in complex reasoning. Microsoft Tech Community. https://techcommunity.microsoft.com/blog/aiplatformblog/introducing-phi-4-microsoft%E2%80%99s-newest-small-language-model-specializing-in-comple/4357090 (2024-12-12)
35. Get started with Phi Silica in the Windows App SDK (Microsoft Learn). Microsoft Learn. https://learn.microsoft.com/en-us/windows/ai/apis/phi-silica (accessed 2026-12-05)
36. Microsoft-Decision-1.1 generally available (Microsoft Office of the CTO). Microsoft. https://commandline.microsoft.com/microsoft-decision-model-ga/ (2026-11-17)
37. Furthering our AI ambitions: announcing Bing Chat Enterprise and Microsoft 365 Copilot pricing. Microsoft. https://blogs.microsoft.com/blog/2023/07/18/furthering-our-ai-ambitions-announcing-bing-chat-enterprise-and-microsoft-365-copilot-pricing/ (2023-07-18)
38. Announcing Microsoft Copilot, your everyday AI companion. Microsoft. https://blogs.microsoft.com/blog/2023/09/21/announcing-microsoft-copilot-your-everyday-ai-companion/ (2023-09-21)
39. Bringing the full power of Copilot to more people and businesses. Microsoft. https://blogs.microsoft.com/blog/2024/01/15/bringing-the-full-power-of-copilot-to-more-people-and-businesses/ (2024-01-15)
40. Microsoft Q1: Copilot usage jumps, seat count goes missing (UC Today). UC Today. https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing (2026-10-29)
41. Microsoft 365 E7 and Agent 365 are now generally available. Microsoft Tech Community. https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295 (2026-05-01)
42. Microsoft FY25 Q1 earnings call (investor relations event page). Microsoft. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q1 (2024-10-30)
43. Microsoft FY26 Q2 press release and webcast. Microsoft. https://www.microsoft.com/en-us/investor/earnings/fy-2026-q2/press-release-webcast (2026-01-28)
44. Microsoft Q1 FY 2027: Copilot consumption expands the AI business (Futurum). Futurum. https://futurumgroup.com/insights/microsoft-q1-fy-2027-copilot-consumption-expands-the-ai-business/ (2026-10-29)
45. Looking back on FY24: from Copilots empowering human achievement to leading AI Transformation. Microsoft. https://blogs.microsoft.com/blog/2024/07/29/looking-back-on-fy24-from-copilots-empowering-human-achievement-to-leading-ai-transformation/ (2024-07-29)
46. Microsoft FY25 Q3 earnings call (investor relations event page). Microsoft. https://www.microsoft.com/en-us/investor/events/fy-2025/earnings-fy-2025-q3 (2025-04-30)
47. Copilot at Microsoft Ignite: expanding what's possible with intelligence built for work (Jared Spataro). Microsoft. https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/ (2026-11-17)
48. Microsoft 365 Copilot Experiment: Cross-Government Findings Report (GOV.UK). GOV.UK. https://www.gov.uk/government/publications/microsoft-365-copilot-experiment-cross-government-findings-report (2025-06-02)
49. UK government trial of M365 Copilot finds no clear productivity boost (The Register). The Register. https://www.theregister.com/2025/09/04/m365_copilot_uk_government (2025-09-04)
50. An evaluation of DWP's Microsoft 365 Copilot trial (GOV.UK). GOV.UK. https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial (2026-01)
51. Copilot for all: Introducing Microsoft 365 Copilot Chat. Microsoft. https://blogs.microsoft.com/blog/2025/01/15/copilot-for-all-introducing-microsoft-365-copilot-chat/ (2025-01-15)
52. Microsoft Ignite 2023: AI transformation and the technology driving change (Frank X. Shaw). Microsoft. https://blogs.microsoft.com/blog/2023/11/15/microsoft-ignite-2023-ai-transformation-and-the-technology-driving-change/ (2023-11-15)
53. Is Microsoft losing the AI race? Copilot web is still stuck at 1% market share (Windows Latest, Similarweb data). Windows Latest. https://www.windowslatest.com/2026/01/09/is-microsoft-losing-the-ai-race-copilot-web-is-still-stuck-at-1-market-share-we-dont-know-how-popular-it-is-on-windows-11 (2026-01-09)
54. Meet Microsoft 365 Premium: your AI and productivity powerhouse. Microsoft. https://www.microsoft.com/en-us/microsoft-365/blog/2025/10/01/meet-microsoft-365-premium-your-ai-and-productivity-powerhouse/ (2025-10-01)
55. Microsoft adds Microsoft 365 Premium, cuts Copilot Pro (PCWorld). PCWorld. https://www.pcworld.com/article/2925962/microsoft-adds-microsoft-365-premium-cuts-copilot-pro.html (2025-10-01)
56. About Microsoft Copilot Pro (Microsoft Support, Japanese). Microsoft Support. https://support.microsoft.com/ja-JP/Microsoft-365-Copilot/about-microsoft-copilot-pro (accessed 2026-12-05)
57. Copilot is now included in Microsoft 365 Personal and Family. Microsoft. https://www.microsoft.com/en-us/microsoft-365/blog/2025/01/16/copilot-is-now-included-in-microsoft-365-personal-and-family/ (2025-01-16)
58. Microsoft in court for allegedly misleading millions of Australians over Microsoft 365 subscriptions (ACCC). ACCC. https://www.accc.gov.au/media-release/microsoft-in-court-for-allegedly-misleading-millions-of-australians-over-microsoft-365-subscriptions (2025-10-27)
59. Microsoft apologizes for not explaining cheaper no-AI M365 plans (The Register). The Register. https://www.theregister.com/2025/11/06/microsoft_copilot_m365_apology/ (2025-11-06)
60. ChatGPT reigns sovereign in the AI chatbot market share as Microsoft Copilot catches up on Perplexity (TechRadar). TechRadar. https://www.techradar.com/pro/chatgpt-reigns-sovereign-in-the-ai-chatbot-market-share-as-microsoft-copilot-catches-up-on-perplexity (2026)
61. New autonomous agents scale your team like never before. Microsoft. https://blogs.microsoft.com/blog/2024/10/21/new-autonomous-agents-scale-your-team-like-never-before/ (2024-10-21)
62. What's new in Copilot Studio: March 2025. Microsoft. https://www.microsoft.com/en-us/microsoft-copilot/blog/copilot-studio/whats-new-in-copilot-studio-march-2025/ (2025-03)
63. Microsoft Ignite 2024 Book of News. Microsoft. https://news.microsoft.com/ignite-2024-book-of-news/ (2024-11-19)
64. Microsoft Build 2025 Book of News. Microsoft. https://news.microsoft.com/build-2025-book-of-news/ (2025-05-19)
65. Foundry Agent Service is generally available (Microsoft Foundry Blog). Microsoft DevBlogs. https://devblogs.microsoft.com/foundry/foundry-agent-service-ga/ (2026-03-16)
66. Empowering multi-agent apps with the open Agent2Agent (A2A) protocol. Microsoft. https://www.microsoft.com/en-us/microsoft-cloud/blog/2025/05/07/empowering-multi-agent-apps-with-the-open-agent2agent-a2a-protocol/ (2025-05-07)
67. A2A endpoints and A2A tool in Microsoft Foundry agents (Foundry Blog). Microsoft Tech Community. https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/a2a-endpoints-and-a2a-tool-in-microsoft-foundry-agents/4557115 (2026)
68. Microsoft Ignite 2026 Book of News. Microsoft. https://news.microsoft.com/events/ignite/2026/book-of-news/ (2026-11-17)
69. Agent 365 will be generally available on May 1, 2026 (Microsoft Tech Community). Microsoft Tech Community. https://techcommunity.microsoft.com/discussions/agent-365-discussions/agent-365-will-be-generally-available-on-may-1-2026/4500380 (2026-03)
70. Gartner First Take on Microsoft Agent 365 (Gartner, abstract). Gartner. https://www.gartner.com/en/documents/7567237 (2026-03)
71. One year on: Progress on our European digital commitments. Microsoft. https://blogs.microsoft.com/on-the-issues/2026/04/29/one-year-on-progress-on-our-european-digital-commitments/ (2026-04-29)
72. Expanding model choice in Microsoft 365 Copilot. Microsoft. https://www.microsoft.com/en-us/microsoft-365/blog/2025/09/24/expanding-model-choice-in-microsoft-365-copilot/ (2025-09-24)
73. Microsoft, NVIDIA and Anthropic announce strategic partnerships. Microsoft. https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/ (2025-11-18)
74. The next wave of Azure innovation: Azure AI Foundry, intelligent data, and more. Microsoft Azure Blog. https://azure.microsoft.com/en-us/blog/the-next-wave-of-azure-innovation-azure-ai-foundry-intelligent-data-and-more/ (2024-11-19)
75. Unlock a new era of innovation with Windows Copilot Runtime and Copilot+ PCs. Microsoft Windows Blogs. https://blogs.windows.com/windowsdeveloper/2024/05/21/unlock-a-new-era-of-innovation-with-windows-copilot-runtime-and-copilot-pcs/ (2024-05-21)
76. Windows AI comparison: naming history (Microsoft Learn). Microsoft Learn. https://learn.microsoft.com/windows/ai/windows-ai-comparison (accessed 2026-12-05)
77. Copilot+ laptops arrived in force at CES 2026 just as Windows left NPUs behind (PCWorld). PCWorld. https://www.pcworld.com/article/3028591/copilot-laptops-arrived-in-force-at-ces-2026-just-as-windows-left-npus-behind.html (2026-01-15)
78. Introducing Copilot+ PCs. Microsoft. https://blogs.microsoft.com/blog/2024/05/20/introducing-copilot-pcs/ (2024-05-20)
79. Update on the Recall preview feature for Copilot+ PCs (Windows Experience Blog, updated 2024-06-13). Microsoft Windows Blogs. https://blogs.windows.com/windowsexperience/2024/06/07/update-on-the-recall-preview-feature-for-copilot-pcs/ (2024-06-07)
80. Windows Recall general availability (Windows Central). Windows Central. https://www.windowscentral.com/software-apps/windows-11/windows-recall-general-availability-2025-copilot (2025-04-25)
81. Microsoft adds export option to Windows Recall in Europe (The Register). The Register. https://www.theregister.com/2025/06/16/microsoft_snapshot_export_recall/ (2025-06-16)
82. Microsoft brings Recall feature to Europe (TechCentral.ie). TechCentral.ie. https://www.techcentral.ie/microsoft-brings-recall-feature-to-europe/ (2025-07-30)
83. Microsoft's Copilot+ AI PC plan fizzled, but it still served a purpose (Engadget). Engadget. https://www.engadget.com/computing/laptops/microsofts-copilot-ai-pc-plan-fizzled-but-it-still-served-a-purpose-130000239.html (2025-12-05)
84. Microsoft Mesh: a new mixed-reality platform (Microsoft Source). Microsoft. https://news.microsoft.com/source/features/innovation/microsoft-mesh/ (2021-03-02)
85. Microsoft Ignite March 2021 Book of News. Microsoft. https://news.microsoft.com/ignite-march-2021-book-of-news/ (2021-03-02)
86. Microsoft mops up Mesh after another metaverse misfire (The Register). The Register. https://www.theregister.com/2025/12/02/microsoft_mesh_axed/ (2025-12-02)
87. Microsoft retires Mesh app, launches immersive spaces for Teams (Computerworld). Computerworld. https://www.computerworld.com/article/4100319/microsoft-retires-mesh-app-launches-immersive-spaces-for-teams.html (2025-12)
88. Retirement of Azure Percept DK and Azure Percept Audio (Microsoft Learn). Microsoft Learn. https://learn.microsoft.com/en-us/azure/azure-percept/retirement-of-azure-percept-dk-updates (accessed 2026-12-05)
89. Microsoft and OpenAI extend partnership. Microsoft. https://blogs.microsoft.com/blog/2023/01/23/microsoftandopenaiextendpartnership/ (2023-01-23)
90. Microsoft is no longer OpenAI's exclusive cloud provider (TechCrunch). TechCrunch. https://techcrunch.com/2025/01/21/microsoft-is-no-longer-openais-exclusive-cloud-provider (2025-01-21)
91. The next chapter of the Microsoft-OpenAI partnership. Microsoft. https://blogs.microsoft.com/blog/2025/10/28/the-next-chapter-of-the-microsoft-openai-partnership/ (2025-10-28)
92. The next phase of the Microsoft-OpenAI partnership. Microsoft. https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/ (2026-04-27)
93. Microsoft and OpenAI's open relationship is now official (The Register). The Register. https://www.theregister.com/2026/04/27/microsofts_and_openai_change_relationship/ (2026-04-27)
94. Introducing GPT-4o: OpenAI's new flagship multimodal model now in preview on Azure. Microsoft Azure Blog. https://azure.microsoft.com/en-us/blog/introducing-gpt-4o-openais-new-flagship-multimodal-model-now-in-preview-on-azure/ (2024-05-13)
95. GPT-5 in Azure AI Foundry: the future of AI apps and agents starts here. Microsoft Azure Blog. https://azure.microsoft.com/en-us/blog/gpt-5-in-azure-ai-foundry-the-future-of-ai-apps-and-agents-starts-here/ (2025-08-07)
96. Microsoft announces new Azure OpenAI Service. Microsoft. https://blogs.microsoft.com/ai/new-azure-openai-service/ (2021-11-02)
97. General availability of Azure OpenAI Service expands access to large, advanced AI models with added enterprise benefits. Microsoft Azure Blog. https://azure.microsoft.com/en-us/blog/general-availability-of-azure-openai-service-expands-access-to-large-advanced-ai-models-with-added-enterprise-benefits/ (2023-01-16)
98. Announcing Microsoft Secure Future Initiative to advance security engineering. Microsoft. https://blogs.microsoft.com/on-the-issues/2023/11/02/secure-future-initiative-sfi-cybersecurity-cyberattacks/ (2023-11-02)
99. Prioritizing security above all else (Satya Nadella). Microsoft. https://blogs.microsoft.com/blog/2024/05/03/prioritizing-security-above-all-else/ (2024-05-03)
100. Securing our future: July 2026 progress report on Microsoft's Secure Future Initiative. Microsoft. https://microsoft.com/en-us/security/blog/2026/07/10/securing-our-future-july-2026-progress-report-on-microsofts-secure-future-initiative (2026-07-10)
101. Disrupting active exploitation of on-premises SharePoint vulnerabilities (Microsoft Security Blog). Microsoft. https://www.microsoft.com/en-us/security/blog/2025/07/22/disrupting-active-exploitation-of-on-premises-sharepoint-vulnerabilities/ (2025-07-22)
102. Microsoft 365 outage: company exec lifts lid on the cascading failure (ITPro). ITPro. https://www.itpro.com/software/microsoft/microsoft-365-outage-company-exec-lifts-lid-on-the-cascading-failure-that-caused-lengthy-disruption (2026-11-16)
103. Cyber Safety Review Board releases report on Microsoft Online Exchange incident from Summer 2023 (DHS). US DHS. https://www.dhs.gov/news/2024/04/02/cyber-safety-review-board-releases-report-microsoft-online-exchange-incident-summer (2024-04-02)
104. Microsoft's work to strengthen cybersecurity protection (Brad Smith House testimony). Microsoft. https://blogs.microsoft.com/on-the-issues/2024/06/13/microsofts-work-to-strengthen-cybersecurity-protection/ (2024-06-13)
105. EchoLeak AI attack enabled theft of sensitive data via Microsoft 365 Copilot (SecurityWeek). SecurityWeek. https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/ (2025-06-11)
106. Researchers detail zero-click Copilot exploit 'EchoLeak' (Dark Reading). Dark Reading. https://www.darkreading.com/application-security/researchers-detail-zero-click-copilot-exploit-echoleak (2025-06-11)
107. Copilot spills the beans, summarizing emails it's not supposed to read (The Register). The Register. https://www.theregister.com/2026/02/18/microsoft_copilot_data_loss_prevention/ (2026-02-18)
108. Microsoft says bug causes Copilot to summarize confidential emails (BleepingComputer). BleepingComputer. https://www.bleepingcomputer.com/news/microsoft/microsoft-says-bug-causes-copilot-to-summarize-confidential-emails/ (2026-02)
109. Microsoft announces new Copilot Copyright Commitment for customers. Microsoft. https://blogs.microsoft.com/on-the-issues/2023/09/07/copilot-copyright-commitment-ai-legal-concerns/ (2023-09-07)
110. Prepare your data for AI innovation with Microsoft Fabric, now generally available. Microsoft. https://www.microsoft.com/en-us/microsoft-fabric/blog/2023/11/15/prepare-your-data-for-ai-innovation-with-microsoft-fabric-now-generally-available/ (2023-11-15)
111. Public preview: Mirroring Azure Cosmos DB in Microsoft Fabric. Microsoft DevBlogs. https://devblogs.microsoft.com/cosmosdb/public-preview-mirroring-azure-cosmos-db-in-microsoft-fabric/ (2024-03-26)
112. Announcing Mirroring Azure SQL Database in Fabric now generally available. Microsoft Fabric Blog. https://blog.fabric.microsoft.com/en-us/blog/announcing-mirroring-azure-sql-database-in-fabric-now-generally-available-ga (2024-11-19)
113. Mirroring SQL Server, Postgres DB, Cosmos DB and updates to Snowflake mirroring now GA. Microsoft Fabric Blog. https://blog.fabric.microsoft.com/en/blog/mirroring-sql-server-postgres-db-cosmos-db-and-updates-to-snowflake-mirroring-now-ga (accessed 2026-12-05)
114. New licensing benefits make bringing workloads and licenses to partners' clouds easier. Microsoft. https://blogs.microsoft.com/blog/2022/08/29/new-licensing-benefits-make-bringing-workloads-and-licenses-to-partners-clouds-easier/ (2022-08-29)
115. Cloud services market investigation (CMA case page). GOV.UK. https://www.gov.uk/cma-cases/cloud-services-market-investigation (accessed 2026-12-05)
116. CMA launches strategic market status investigation into Microsoft's business software ecosystem. GOV.UK. https://www.gov.uk/government/news/cma-launches-strategic-market-status-investigation-into-microsofts-business-software-ecosystem (2026-05-14)
117. CMA consults on designating Microsoft with SMS under DMCC Act (Society for Computers and Law). Society for Computers and Law. https://www.scl.org/cma-consults-on-designating-microsoft-with-sms-under-dmcc-act/ (2026-10-28)
118. CMA announces package of actions on business software and cloud services. GOV.UK. https://www.gov.uk/government/news/cma-announces-package-of-actions-on-business-software-and-cloud-services (2026)
119. Microsoft settles with European cloud trade body over antitrust complaints (TechCrunch). TechCrunch. https://techcrunch.com/2024/07/10/microsoft-settles-with-european-cloud-trade-body-over-antitrust-complaints (2024-07-10)
120. CISPE and Microsoft agree settlement in fair software licensing case (CISPE). CISPE. https://cispe.cloud/cispe-and-microsoft-agree-settlement-in-fair-software-licensing-case/ (2024-07-10)
121. Microsoft blows deadline for special Azure for EU hosters (The Register). The Register. https://www.theregister.com/2025/05/16/cispe_and_microsoft_abandon_dreams/ (2025-05-16)
122. Microsoft offers EU cloud providers fresh commercial terms, staves off risk of litigation (The Register). The Register. https://www.theregister.com/2025/07/11/microsoft_offers_eu_cloud_providers/ (2025-07-11)
123. EU cloud gang wins Microsoft concessions, but fair software licensing group brands them 'stalling tactic' (The Register). The Register. https://www.theregister.com/2025/07/18/cispe_microsoft_concessions/ (2025-07-18)
124. Answering Europe's call: storing and processing EU data in the EU (Brad Smith). Microsoft. https://blogs.microsoft.com/eupolicy/2021/05/06/eu-data-boundary/ (2021-05-06)
125. Microsoft completes landmark EU Data Boundary, offering enhanced data residency and transparency. Microsoft. https://blogs.microsoft.com/on-the-issues/2025/02/26/microsoft-completes-landmark-eu-data-boundary/ (2025-02-26)
126. Microsoft announces new European digital commitments (Brad Smith). Microsoft. https://blogs.microsoft.com/on-the-issues/2025/04/30/european-digital-commitments/ (2025-04-30)
127. Microsoft pats itself on the back over European commitments (ITPro). ITPro. https://www.itpro.com/software/microsoft/microsoft-pats-itself-on-the-back-over-european-commitments (2026-04)
128. GitHub Copilot Workspace: welcome to the Copilot-native developer environment. GitHub. https://github.blog/news-insights/product-news/github-copilot-workspace/ (2024-04-29)
129. Copilot Workspace project page (GitHub Next): technical preview sunset 2025-05-30. GitHub Next. https://githubnext.com/projects/copilot-workspace (accessed 2026-12-05)
130. Satya sorry for SaaS-y snafu, look over there, more AI (The Register). The Register. https://www.theregister.com/ai-and-ml/2026/11/17/satya-sorry-for-saas-y-snafu-look-over-there,more-ai/5310594 (2026-11-17)
