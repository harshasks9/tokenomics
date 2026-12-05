# Synthesis conventions: Microsoft Ignite 2026 competitive study

As of 2026-12-05. Independent analysis from public sources. Every drafting and review agent follows these rules.

## Inputs

- The mandate is `/tmp/claude-0/-home-user-tokenomics/f5db536d-86ef-5f7f-9e87-31915599183a/scratchpad/mandate-ignite.md`. Read the sections named in your brief in full; they define what "done" means.
- Evidence is in `src/lib/ignite-2026/research/`. Each brief has a `.md` narrative with numbered sources and a `.json` file of structured records (see `research/SCHEMA.md`). The briefs are:
  - `inventory-ai` (IG-AI-001 to 070): Ignite models, Foundry, Copilot, coding, Windows, business apps, contact center, agent governance.
  - `inventory-infra` (IG-INF-001 to 068): Ignite silicon, compute, Kubernetes, databases, Fabric, storage, networking, security, sovereign, regions.
  - `msft-strategy`: Microsoft financials, the OpenAI and Anthropic relationships, MAI, pricing model, strategic bets. Its ledger-style ids are PD-MSFT-S-0xx.
  - `silicon-infra` (SI-001 onward): Maia, Cobalt, GPU fleet, capacity, MLPerf, accelerator prices.
  - `pricing`: 1,293 price records, quotas and SLAs on both clouds.
  - `google-portfolio` (GC-W-001 to 049): what Google ships today against Microsoft's application, identity and devtools estate. It is a delta to the re:Invent Google inventory.
  - `ledger-msft` (PD-MSFT-001 to 047) and `ledger-google` (PD-GOOG-W-001 to 023): promise-to-delivery records.
  - `independent` (IN-001 to 061): evaluations, surveys, benchmarks, outages, regulation, developer signals.
  - `japac`: Japan, India, Korea, ASEAN, ANZ and Greater China.
- **The re:Invent study is a second evidence base for Google.** Google facts verified on 2026-12-05 for that study are in `src/lib/reinvent-2026/research/` (especially `google-portfolio`, `ledger-google`, `pricing`, `silicon-infra`, `independent` and `japac`) and its corrected conclusions are in `src/lib/reinvent-2026/deliverables/`. Reuse them; cite their underlying URLs, not the file. Where this file corrects the re:Invent study (MLPerf, below), this file wins.
- Use only this evidence. Do not run web searches; the shared search quota is exhausted. You may fetch a known primary URL to check a specific disputed fact, and you must cite it if you do. Never bypass paywalls or bot protection.

## Output

- Write Markdown to `src/lib/ignite-2026/deliverables/<file>.md`. Do not commit; the lead commits.
- The file set mirrors the re:Invent study: `00-overview`, `01-executive-readout`, `02-announcement-inventory`, `03-capability-matrix`, `04-promise-delivery-ledger`, `05-path-dependency`, `06-gap-register`, `07-rebuttal-playbook`, `08-asymmetric-bets`, `09-action-plan`, `10-research-appendix`, `11-msft-strategy`, `12-workload-architectures`, `13-customer-consequences`, `14-adversarial-review`. The cost workbook is `public/ignite-2026/workload-cost-models.xlsx`.
- The first line is `# <Title>`. The second paragraph reads: `As of 2026-12-05 · Independent analysis from public sources · Internal and confidential draft`.
- Use `##` for sections and `###` for subsections, with no deeper headings unless needed.
- **Renderer limits.** The site's renderer supports headings, paragraphs, bold, italic, inline code, links, bare URLs, pipe tables, blockquotes, horizontal rules, fenced code and nested lists. It has three hard limits:
  - No HTML and no footnote syntax.
  - **Never put a `|` character inside a table cell.**
  - **Never use `*` as a multiplication sign.** Write `x` or `×` instead.
- Use American spelling, as the mandate does ("center", "organization", "commoditize").
- Style: first-principles, executive and matter-of-fact. Use short sentences and plain words. No marketing language, superlatives or rhetorical flourishes. Every recommendation names its trade-off.

## Evidence discipline

- Every material factual claim carries a label and a source reference.
  - Labels: `(FACT)`, `(MSFT-CLAIM)`, `(GOOGLE-CLAIM)`, `(OTHER-CLAIM)`, `(INDEPENDENT)`, `(ESTIMATE)` (show the method) and `(HYPOTHESIS)`. Add confidence H, M or L where it is not obvious.
  - GitHub, LinkedIn and Microsoft AI statements are Microsoft claims. OpenAI and Anthropic statements are OTHER-CLAIM.
  - Number sources per document as `[1]`, `[2]` and so on. End each document with a `## Sources` section listing `1. Title — Publisher, YYYY-MM-DD. https://...`. Copy titles, dates and URLs from the research files; never invent a URL.
- Keep four things separate:
  - verified facts;
  - vendor claims (Microsoft's and Google's are both claims);
  - independent observations;
  - your own hypotheses.
- Status vocabulary:
  - Availability: GA, Public preview, Private preview, Announced (dated), Announced (undated), Rebrand/repackage, Net-new.
  - Microsoft's **Frontier program** is early access. Treat Frontier-only features as Private preview unless Microsoft calls them GA.
  - Technical availability (an API exists), commercial availability (published price, regions, quotas) and production readiness (SLA, attestations, production customers) are three different things. Say which one you mean.
- **Symmetry.**
  - Never compare a Microsoft GA capability with a Google roadmap item as if they were equivalent, or the reverse.
  - Never infer failure from missing adoption metrics. Microsoft stopped disclosing Copilot seats; that is an opacity fact, not evidence of failure. Google's seat figures are equally opaque.
  - Apply the same tests to Google as to Microsoft: verbosity and cost per task, preview status, renames, deprecations, outages, regulatory exposure.
- **No invented internal data.** Do not invent owners, commitments, revenue figures, win rates or pipeline. Where Google-internal data is needed, write `[INPUT: what is needed]`. You may name accountable *functions*, such as "Cloud AI product management", but never individuals.
- **This repository is public.** Include no confidential information, and do not disparage named individuals. Quoting what a named executive said in public is fine.

## Classification scales

- **Google position per capability:**
  - Structurally ahead
  - Ahead today, potentially temporary
  - At parity
  - Behind but recoverable
  - Materially behind
  - Structurally disadvantaged
  - Insufficient evidence
- **Ledger verdicts:** DELIVERED, DELAYED, PARTIAL, LIMITED-AVAILABILITY, DELIVERED-LIMITED-ADOPTION, DEPRECATED-REPOSITIONED, MISSED-EXPLICIT, ASPIRATIONAL-NOT-COMMITMENT, UNVERIFIABLE.
- **Gap response:** Build, Buy, Partner, Improve distribution, Deliberately concede.
- **Action priority:** P0 (actively losing material business), P1, P2, Deliberately concede.

## The competitive frame

This study is not a rerun of re:Invent. AWS competes with Google mainly for cloud infrastructure and model consumption. Microsoft competes with Google on that and also on the application surface: the productivity suite, identity, endpoints, developer tools and business applications. Many Microsoft advantages are distribution advantages, not technology advantages. Keep the two apart, and say which one each finding is.

## Facts used across documents

Use these consistently. If you find a better-sourced figure in the research, use it and note the conflict.

### The event

- **Ignite 2026** ran 2026-11-17 to 2026-11-20 in San Francisco and online. Satya Nadella gave the opening keynote on 11-17 with Judson Althoff. He opened by apologizing for the Microsoft 365 outage of the previous week (FACT, H).
- The Book of News has seven sections: Azure, Microsoft Foundry, GitHub, Microsoft Copilot, Microsoft Edge, Microsoft IQ, and Security/Windows.
- No English keynote transcript was retrieved. Stage numbers come from a Microsoft Korea community recap (microsoft.github.io/azurekorea). Rate them MSFT-CLAIM, confidence M.
- The inventories hold 70 AI records and 68 infrastructure records, 138 in total; some overlap. Pre-window items restated at Ignite are flagged `pre-ignite` (GitHub Universe 10-28, Maia 300 10-12, the sovereignty package 10-20, the Copilot pricing change 09-25, Agent 365 GA 05-01).
- **No JAPAC-specific announcement** was made at Ignite, and no update on Microsoft 365 Copilot in-country processing.

### Microsoft financials (FACT, H unless noted)

- Fiscal year ends 30 June. FY27 Q1 = July–September 2026, reported 2026-10-28.
- FY27 Q1: revenue $92.3B (+19%); operating income $45.9B; Microsoft Cloud $63.9B (+30%); **Azure $33.2B, +48% in constant currency**, the first quarter Azure was disclosed in dollars. FY27 Q2 Azure guide 49–50%. Microsoft beat its Azure guide in each of the last four quarters.
- New segments from FY27: **Agents and Infra** $76.8B (+25%), operating income $40.6B; **Devices and Consumer** $15.5B (−3%). Agents and Infra combines Azure and Microsoft 365, so cloud-infrastructure profitability is no longer visible on its own. Its ~53% margin (ESTIMATE) is not comparable with AWS (38.7%) or Google Cloud (36.2%).
- Commercial RPO $677B (+73%). About 45% of the $625B RPO at December 2025 came from OpenAI.
- Capex including finance leases $45.2B in FY27 Q1, about three-quarters on short-lived CPUs and GPUs. Calendar-2026 guide cut from ~$190B (April) to ~$175B (July, after a lease reclassification) to ~$170B (October, delayed third-party capacity). Datacenter useful life extended from 15 to 25 years from FY27. $329.1B of signed leases not yet commenced (FY27–FY33).
- Microsoft Cloud gross margin fell from 68% to 66%, guided ~65%.
- **Capacity:** constrained since mid-2025. Each catch-up date has slipped; October 2026: "Customer demand continues to exceed available supply."
- AI business run-rate: $13B (January 2025), above $37B (March 2026) (MSFT-CLAIM). Not updated since.
- **Same-quarter comparators, Q3 2026:** Azure $33.2B (+48%); AWS $46.0B (+39%), operating income $17.8B; Google Cloud $30.7B (+103%), operating income $11.1B (36.2%), backlog $561B. Synergy share: AWS 26%, Microsoft 19%, Google 16% (INDEPENDENT). Capex in the quarter: Microsoft $45.2B (incl. leases), Amazon $75.9B, Alphabet $51.4B. Google Cloud's figure includes Workspace and TPU system sales; Microsoft Cloud includes Microsoft 365 commercial, Dynamics and LinkedIn. Never compare Microsoft Cloud with Google Cloud as like for like.

### OpenAI and Anthropic

- **OpenAI.** Microsoft booked $24.1B of revenue from OpenAI in FY26 (7.3% of revenue) and $10.0B in the September 2026 quarter (~10.8%). It holds roughly 24–27% equity, a model and product IP license to 2032 and a revenue share from OpenAI to 2030. In February 2026 AWS became OpenAI Frontier's "exclusive third-party cloud distribution provider". On **2026-04-27** the agreement was amended: OpenAI can serve all its products on any cloud, Microsoft's IP license became non-exclusive, and Microsoft stopped paying OpenAI a revenue share (FACT, H). Exclusivity is gone; the financial exposure remains.
- **Anthropic.** On 2025-11-18 Anthropic committed $30B of Azure compute (up to 1 GW more); Microsoft will invest up to $5B and NVIDIA up to $10B. Microsoft recorded a $3.2B gain on its Anthropic investment in FY26 Q4. Anthropic priced its IPO on 2026-11-18.
- **Anthropic now sits on all three clouds.** Amazon ($18B invested; Trainium), Google (up to 1M TPUs; ~3.5 GW via Broadcom from 2027) and Microsoft ($30B Azure commitment). Treat Anthropic as a shared dependency and shared concentration risk for all three, not a Google asset.
- **Claude in Microsoft 365.** Copilot Cowork was built with Anthropic. Claude Opus 5.5 ships in Word, Excel, PowerPoint, Chat, Cowork and Copilot Studio (since 2026-09-22). Much of Copilot's frontier work runs on Claude, not on Microsoft's own models (FACT, H).
- **Claude prices are the same on Foundry, Vertex/Agent Platform, Bedrock and Anthropic's API** (Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, Fable 5.2 $8/$40). Foundry bills Claude through Azure Marketplace in Claude Consumption Units. US Data Zone or regional endpoints cost +10% on every channel. Foundry carries both OpenAI and Anthropic models; Agent Platform carries Claude but not OpenAI's proprietary models; Bedrock carries both.

### Microsoft products and prices at or around Ignite

- **Microsoft's own models.** Microsoft AI released seven models at Ignite: MAI Code 2 and Code 2 Flash, MAI Cyber 2 Flash, MAI Image 2.7 and 2.7 Flash, MAI Realtime 1, MAI Transcribe 2, plus Microsoft-Decision-1.1 (GA).
  - "98% of the performance of GPT-6.1 Sol at 40% of the price" for MAI Code 2 is MSFT-CLAIM with no independent benchmark.
  - **No MAI or Phi model has an Artificial Analysis index score.** MAI-Code-2.1 is #13 on Arena WebDev (provisional) (INDEPENDENT, M).
  - **Microsoft-Decision-1.1, Copilot's router, is built on Google's open Gemma 4 26B A4B** (FACT, H). Its speed and cost claims differ between the blog and the stage recap; cite the blog and note the inconsistency.
  - MAI Licensed Weights let customers tune a MAI model and run it in their own Azure tenancy.
- **Third-party models on Foundry.** GPT-6.2 (Astra, Sol) was announced on stage as GA; InfoQ reports GA in 28 regions; no Microsoft blog was found, but Azure's pricing page lists GPT-6.2 Astra at $8/$40 Global. State it as "GA per the keynote and InfoQ; priced on the Azure pricing page (FACT, M)". Claude Fable 5.2 arrived the week before Ignite. Meta Muse models are "coming soon".
- **OpenAI flagship pricing.** GPT-6.2 Astra $8/$40 per 1M tokens Global; GPT-6.2 Sol $2/$10. Gemini 4 Neon is $3/$15 and Gemini 4 Hydrogen $1.50/$7.50. EU Data Zone costs 1.2x Global for GPT-6.x; US Data Zone 1.1x. No GPT-6.2 PTU row was shown.
- **The "new Copilot".** GA: Home (Chat plus Cowork), Office in Copilot, Copilot Managed Runtime. Frontier only: Autopilot (an always-on agent with its own Entra Agent ID), Workspaces, Today. Copilot Code is Frontier now, with GA "planned for December" (Book of News) or "in the coming weeks" (blog): Announced (dated). Pricing for Autopilot, Workspaces and Copilot Code is not published.
- **Copilot prices** (FACT, H): Microsoft 365 Copilot $30 per user-month; Copilot Business $21 (promotion $18 until 2026-12-31); E7 $99 (Copilot + E5 + Entra Suite + Agent 365); Agent 365 $15 standalone. From 2026-07-01, E3 rose to $39 and E5 to $60. Copilot Credits list at $0.01; advanced features (Cowork, Code, Autopilot, Work IQ APIs) and frontier models in Copilot Chat need Credits on top of the seat. An Autopilot agent carries 100 credits ($1) per month plus consumption. The AI Flex Plan is one commitment across Copilot Credits, Foundry, GitHub AI and Security Copilot. GitHub Copilot moved to usage-based AI credits ($0.01) from 2026-06-01 and added a $100 Max plan.
- **Copilot seats.** Paid seats 15M (January 2026), >20M (April), >30M (July) (MSFT-CLAIM, H that it was said). ~6% of the commercial base at 30M (ESTIMATE, M; 15M was ~3%). **Not disclosed in October 2026.** E7 reached "millions of paid seats" (MSFT-CLAIM). "Nearly 80% of the Fortune 500 use Cowork" (MSFT-CLAIM): the Fortune 500 metric's definition has changed each time it was used (ledger PD-MSFT-016).
- **Microsoft IQ** is GA with no new SKU. It is mostly a repackaging of Work IQ, Fabric IQ, Foundry IQ and Web IQ, plus 350+ connectors and Frontier "business plugins". Web IQ, a grounding API, is open to all Azure customers from $1 per 1,000 calls. Business plugins can be used by ChatGPT and Claude. The IQ blog calls the OpenAI and Anthropic plugins GA; the Book of News says "coming soon". Report the conflict.
- **Agent 365** GA 2026-05-01 at $15 per user-month. Now discovers agents on AWS and Google Cloud and shows agents from Anthropic, Databricks, OpenAI and Salesforce. Shadow, local-agent and MCP governance are still preview. "50M+ agents managed" is MSFT-CLAIM (stage recap, M).
- **Foundry**: >11,000 models in the catalog; >120,000 customers and revenue more than tripled y/y (FY27 Q1, MSFT-CLAIM). Model router across "top 50" models, "up to 65%" cheaper (MSFT-CLAIM).
- **GitHub** (Universe, 2026-10-28, MSFT-CLAIM): >225M developers; >40% of PRs began with an agent draft in September.
- **Silicon.**
  - **Maia 200**: in production for Copilot, Teams, Cowork and MAI since January 2026. No rentable SKU or price; SDK preview only. "Up to 1.7x more tokens per watt" and "30% better performance per dollar" are MSFT-CLAIM. No independent measurement exists (no MLPerf, InferenceX or Artificial Analysis entry). Foundry and GitHub Copilot on Maia "by end of year" is open.
  - **Maia 300**: production deployments from 2027; multi-gigawatt Maia as "the primary inference system for Microsoft products" (MSFT-CLAIM).
  - **Cobalt 200**: GA 2026-11-17 in 14 regions; 23 targeted by end-2026 (one secondary source says 24; use 23, citing the Cobalt blog).
  - **Azure ND GB200 v6**: $27.04 per GPU-hour on demand, $11.90 on a 3-year reservation (FACT, H; Azure Retail Prices API). **Ironwood**: $12.00 per chip-hour on demand, $5.40 on a 3-year CUD. Microsoft publishes a GB200 list price; Google does not.
- **SLA.** Foundry Models and Foundry Agent Service 99.9% availability. From December 2026 Microsoft adds a financially backed **latency** SLA (at least 99% of minutes at or above the model's tokens-per-second target) for Provisioned Managed and Priority Processing deployments. Microsoft 365 Copilot 99.5%. Google Gemini Online Inference 99.5%, credits 10/25/50%; Google's provisioned-throughput latency SLO names only Gemini 2.5 models. Microsoft is ahead on contractual latency terms (FACT, H).
- **Quota.** Azure assigns subscription tiers (Tier 0 to 6) that rise with usage and EA status; GPT-6.2 Astra Global Standard runs from 250K TPM (Tier 1) to 15M TPM (Tier 6), Data Zone about a third of Global. Vertex grants organization-level throughput by spend tier and says it is "not a hard cap". Neither is assured capacity, and the mechanisms do not reduce to one ratio.

### MLPerf (corrects the re:Invent study)

- **MLPerf Training v6.1, published 2026-11-16, DeepSeek-V3 671B, closed division** (FACT, H; mlcommons.org/2026/11/mlperf-training-v6-1-insights/):
  - Google submitted **Ironwood (TPU7x)** for the first time: 8,192 chips, 1.70 minutes (result 6.1-0026).
  - Azure submitted 10,240 GB200 GPUs: 2.36 minutes, the joint-largest scale in the round.
  - Ironwood used about 42% fewer accelerator-minutes (8,192 × 1.70 against 10,240 × 2.36; ESTIMATE, H for the arithmetic). At list prices the run cost about 3.8–3.9x less on Ironwood, on demand or on 3-year terms (ESTIMATE, L–M: list prices, no one rents 10,000 accelerators on demand, and different chip counts).
- **No Ironwood MLPerf Inference result exists. No Maia result exists in any MLPerf round.** AWS has never submitted Trainium.
- The re:Invent study's line "Ironwood and TPU 8 have none" was written before v6.1 was published and is wrong. Do not repeat it.

### Google facts reused from the re:Invent study (including its adversarial corrections)

- **Naming.** Vertex AI became Gemini Enterprise Agent Platform on 2026-04-22. Agentspace became Gemini Enterprise on 2025-10-09, now marketed as "Gemini for business". NotebookLM Enterprise was renamed twice (Gemini Notebook for business, 2026-11-12).
- **Google's coding line was consolidated in 2026.** Gemini Code Assist stopped selling on 2026-10-09; Gemini CLI, Jules and Firebase Studio are being sunset; **Antigravity** is Google's single coding product (2.0 launched 2026-05-19; GA in Gemini Enterprise 2026-10-20; 2.4M weekly active users, GOOGLE-CLAIM). **The Code Assist prices in `pricing.md` are stale; never present Code Assist as Google's current answer to GitHub Copilot.**
- **Google price changes** (see the re:Invent CONVENTIONS for detail): the Gemini 4 Carbon and Argon launch promotion ended 2026-11-30 (end of a promotion, not a list increase); Gemini 3.6–3.8 Flash list price doubles on 2027-01-01 to $1.50/$7.50 (a genuine increase); Gemini outputs over 32K tokens are billed even when the request fails, from 2026-11-13; Gemini 4 cache writes are charged from 2027-01-12. Gemini 4 Argon was deprecated on the Gemini API about 10 weeks after launch.
- **TPU 8t and 8i** were announced 2026-04-22 for "GA later this year". GA had not been verified as of 2026-12-05. **Ironwood GA** 2026-03-31 (TPU release notes). Ironwood slices above 2,048 chips go through the account team. Do not claim Google leads on obtainable accelerator capacity; both companies say they are supply constrained.
- **Workspace.** Gemini has been included in Workspace Business plans since January 2025: Starter $7, Standard $14, Plus $22 (annual). Google then added a paid add-on (AI Ultra for Business, now AI Ultra Access). Workspace claims 13M+ customers and 3B+ users (GOOGLE-CLAIM; not paid seats).
- **Gemini Enterprise seats.** The defined anchor is 8M+ paid seats at 2,800+ companies (2026-02-04). Kurian's ">100M seats for knowledge work across all of our AI services" (October 2026, the day Microsoft withheld its seat count) is undefined and not comparable with a Copilot paid-seat count.
- **Working over the Microsoft estate.** The Gemini Enterprise Microsoft 365 data store (SharePoint, OneDrive, Outlook, Teams, Entra groups) went GA on 2026-11-19, two days after Ignite opened. SharePoint/Outlook/OneDrive connectors GA 2025-12-12; Teams federated data store 2026-07-28. Google advertises "over 100" integrations against Microsoft IQ's 350+. In Microsoft shops Google's identity story is federation to Entra.
- **Model rankings** (2026-12-04/05): Gemini 4 holds LMArena text #1–3. Artificial Analysis index: Claude Fable 5.2 65, GPT-6.2 Astra 62, Gemini 4 Neon 62; the AA top 10 is all Anthropic, OpenAI and Google. Use H for AA rank order and M for exact AA values. Do not claim a general Google latency lead (re:Invent correction).
- **Enterprise LLM API spend** (Menlo, published 2026-11-03): Anthropic 55%, OpenAI 31%, Google 9% (down from 21%). Label it (INDEPENDENT, M) and say Menlo is an Anthropic investor. Fieldwork ran 8–26 September 2026, before any Gemini 4 release.
- **Google Cloud's commercial position.** Google Cloud is winning the infrastructure P&L and losing the model-vendor contest; say both. Year on year to Q3 2026 it added $15.5B of revenue and $7.5B of operating income; margin 23.7% to 36.2%; backlog $155B to $561B. Anthropic-linked TPU deals may be up to ~55% of backlog (ESTIMATE, L, upper bound).

### Independent evidence used across documents

- **Copilot value.** Six public-sector evaluations (UK DBT, GDS, DWP, HMRC; Australian Treasury and DTA) agree on modest self-reported time savings (10–26 minutes a day), high satisfaction and **no measured productivity or cost-benefit result**. DWP: 19 minutes a day (95% CI 17–22). HMRC: 2–3% of the working week, ~£50m a year net at 50k licenses. DBT: no evidence that time savings improved productivity. Every study predates Copilot agents and Cowork. Gartner (2025): 5% of organizations that finished Copilot pilots were moving to larger deployment.
- **Adoption surveys.** Morning Consult (July 2026): Copilot approved or in use at 73% of US firms with 5,000+ staff (Gemini 47%, ChatGPT 44%); across all US businesses Gemini leads at 55% (ChatGPT 48%, Copilot 45%). Large enterprise favors Microsoft; the broad market favors Google (INDEPENDENT, M).
- **Developers.** Stack Overflow 2026: Claude Code used by 65.5% of AI-tool users, GitHub Copilot 58.7%. JetBrains: Copilot workplace use fell from 29% to 21%. VS Code installs: GitHub Copilot 75M, Claude Code 31.7M, Gemini Code Assist 5.8M. Cursor (>$2B ARR) and Claude Code (~$2.5B run-rate, OTHER-CLAIM) take coding spend outside both hyperscalers.
- **Reliability.**
  - Microsoft 365 outage, 12–13 November 2026, about 24 hours: Exchange, Outlook, Teams, SharePoint, Copilot and Defender. Cause: a latent defect in a gateway fix, per Microsoft. Microsoft declared a "Code Red" with an internal one-hour resolution target (Reuters, 2026-11-24; not an SLA).
  - Azure Front Door, 29–30 October 2025, about 8–9 hours.
  - Google: a ~3-hour global Service Control incident on 2025-06-12 hit Vertex/Gemini API and Workspace; the Vertex Gemini global endpoint had elevated errors for 1 h 58 min on 2026-02-27. No Google incident of comparable length to the M365 outage in 2025–26 was found. Google's live trust issue is spend controls (a Vertex budget alert 10 hours late on a $76k bill, HN, 2026-12-04).
  - Copilot security: three data-exfiltration chains since June 2025 (EchoLeak, Reprompt, SearchLeak), all fixed, none exploited in the wild.
- **Regulation.** UK CMA proposed SMS designation of Microsoft's business-software ecosystem (2026-10-16; final decision due 2027-02-13). EU DMA market investigations into whether AWS and Azure are cloud gatekeepers (opened 2025-11-18; preliminary finding 2026-06-25 that both should be designated). The EU accepted Microsoft's Teams commitments (2025-09-12). US FTC investigation open, no action. Google Cloud faces no cloud-specific DMA or CMA action; Alphabet's exposure is in search and ad tech. Remedies are not due before 2027 (HYPOTHESIS that they help Google's multicloud pitch).
- **Analysts.** Gartner 2025 MQ for AI Application Development Platforms: Microsoft a Leader, alongside Google, AWS and IBM. Forrester AI Platforms Wave Q3 2026: Google a Leader with the top Strategy score; Microsoft's placement is not public. Morgan Stanley's CIO survey calls Microsoft the "clearest public beneficiary" of incremental GenAI spend.

### JAPAC

- Microsoft's 2025–26 JAPAC investment pledges total about **US$56B** across seven markets against about **US$34B** for Google (ESTIMATE; headline sums, periods and scopes differ). India US$17.5B (2026–29), Australia A$25B, Japan US$10B, Singapore US$5.5B, Thailand >US$1B, Indonesia US$1.7B, Malaysia US$2.2B (all MSFT-CLAIM). No 2026 Microsoft Korea figure was found. Malaysia is the market where Google's pledges are larger.
- Azure has 16 GA APAC regions (plus restricted Australia Central 2; Taiwan North and Southeast Asia 3 in preview); Google has 12. Azure is live in Malaysia and New Zealand where Google is not; Google is live in Thailand and Taiwan where Azure is not.
- **No GPT-6.x model can be deployed in-country anywhere in APAC** (FACT, H). A current frontier OpenAI model is processed in-country on pay-as-you-go only in Australia East. Japan, Korea and India get GPT-5.x in-country only on Regional Provisioned throughput (US$2.28–2.72 per PTU-hour against US$1.00 Global).
- Microsoft has an **APAC Data Zone** (processing within any APAC nation; a regional bloc, not in-country) at 1.2x Global. Google's multi-region endpoints exist only for `us` and `eu`.

### Delivery-ledger totals, after the re-ratings in `04-promise-delivery-ledger.md`. Use these, not the research totals.

- **Microsoft, 47 entries:** 19 DELIVERED, 10 UNVERIFIABLE, 5 PARTIAL, 5 DEPRECATED-REPOSITIONED, 2 DELAYED, 2 DELIVERED-LIMITED-ADOPTION, 2 LIMITED-AVAILABILITY, 1 ASPIRATIONAL-NOT-COMMITMENT, 1 MISSED-EXPLICIT (the CISPE settlement product). Re-rated: PD-MSFT-002 DELAYED to DELIVERED (the 2025 date was a reported internal roadmap, not a public commitment); PD-MSFT-006 DELAYED to LIMITED-AVAILABILITY; PD-MSFT-010 PARTIAL to UNVERIFIABLE; PD-MSFT-043 PARTIAL to DELIVERED.
- **Google, 23 new entries on Microsoft-facing themes:** 10 DELIVERED, 5 DELAYED, 4 DEPRECATED-REPOSITIONED, 3 PARTIAL, 1 UNVERIFIABLE, 0 MISSED-EXPLICIT. **Combined with the re:Invent study's 34 re-rated entries (57):** 24 DELIVERED, 10 DEPRECATED-REPOSITIONED, 7 PARTIAL, 7 DELAYED, 5 UNVERIFIABLE, 3 LIMITED-AVAILABILITY, 1 DELIVERED-LIMITED-ADOPTION, 0 MISSED-EXPLICIT.
- **Patterns.** Microsoft rarely misses a dated commitment outright (1 of 15) but when late is very late (median 18.1 months on late items). Its distinctive weakness is verifiability: 21.3% UNVERIFIABLE against 8.8% for Google's combined record. Google's distinctive weakness is continuity: "soon" has meant about 12 months for Workspace and agent features, four developer products are being retired, and it renames at about Microsoft's rate. Microsoft's median announcement-to-GA for 11 product GAs is 7.5 months, close to Google's 7–8 months; its slips cluster in Windows/devices, capacity dates and regulatory or partner commitments, not Azure platform GAs.

## Conflicts already resolved

- **GPT-6.2 on Foundry:** see above. Use "GA per keynote and InfoQ; priced on the Azure pricing page".
- **Work IQ OpenAI and Anthropic plugins:** blog says GA, Book of News says "coming soon". Report both; classify as "GA claimed, unconfirmed".
- **Copilot Code GA:** Announced (dated, December 2026).
- **Copilot Cowork GA date:** secondary sources conflict (May against 16 June 2026). Say "GA by mid-2026".
- **Cobalt 200 regions:** 14 at GA, 23 targeted by end-2026.
- **HorizonDB customer-managed keys:** GA in the Book of News, preview per an independent roundup. Say "conflicting reports".
- **Copilot seat share:** ~6% at 30M is an ESTIMATE built on Microsoft's earlier "~3% at 15M" framing.
- **Code Assist:** retired from sale; Antigravity is the comparator.
- **MLPerf:** corrected above.
- **"Copilotforce" / Salesforce:** Salesforce in Copilot is in preview, Sales Cloud in Teams is a pilot, zero-copy data with Fabric. Do not call it GA.

## Consistency with the re:Invent study

- The two studies go to the same leadership audience. Where a Google fix recommended here is the same as one in `src/lib/reinvent-2026/deliverables/09-action-plan.md` (capacity, quota and reliability terms; price and lifecycle predictability; enterprise-ready frontier models; TPU 8 GA or a public reset), **cite that action's re:Invent ID** (for example "re:Invent P0-1") and do not restate it with a different priority unless the Microsoft evidence justifies a change. Say so if it does.
- Microsoft-specific fixes (Microsoft 365 estate coexistence, identity federation, developer-tool continuity, coding distribution, business-application partners, latency SLA) are new and get their own IDs.
- Carry over the re:Invent corrections on Google: no general latency lead; no lead on obtainable accelerator capacity; Claude cost-per-task differences across channels are Insufficient evidence until reproduced; quota mechanisms do not reduce to one ratio.
