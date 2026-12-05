# ledger-google — Google's own promise-to-delivery record on Microsoft-facing themes

As of 2026-12-05. Independent analysis from public sources; no Google-internal data. This audit applies the same standard used for
Microsoft. Evidence labels: FACT / GOOGLE-CLAIM / OTHER-CLAIM / INDEPENDENT / ESTIMATE / HYPOTHESIS, with confidence H/M/L.
Where delivery could not be confirmed the verdict is UNVERIFIABLE, and missing adoption data is never read as failure.

**Scope.** This file adds 23 new entries (PD-GOOG-W-001 to -023) on the themes where Google competes with Microsoft: Workspace AI, Assistant→Gemini,
Agentspace→Gemini Enterprise, NotebookLM / Mariner follow-ons, coding, Chrome and ChromeOS, Workspace sovereignty, and Google Cloud's
competition and multicloud commitments. It complements the re:Invent study's Google ledger (`src/lib/reinvent-2026/research/ledger-google.md`,
PD-G-001 to -034) [79]. That ledger's entries are cited by id and not repeated:

| Already audited (re:Invent) | Topic | Verdict there |
|---|---|---|
| PD-G-001 | Bard renamed Gemini; Ultra 1.0 "early 2024" | DELIVERED |
| PD-G-005 / -006 | Duet AI ($30 add-on) → Gemini for Workspace → bundled into plans with price rises (Jan 2025) | DEPRECATED-REPOSITIONED / DELIVERED at higher price |
| PD-G-007 | Share of new Google code written by AI: >25% → 50% → 75% | UNVERIFIABLE |
| PD-G-008 | Agentspace → Gemini Enterprise; adoption claims | DELIVERED (rebranded in 10 months) |
| PD-G-010 | A2A: 50+ partners → Linux Foundation → 150+ orgs → Agentic AI Foundation; MCP won mindshare | DELIVERED-LIMITED-ADOPTION |
| PD-G-011 / -012 | Project Astra → Gemini Live; Astra glasses → audio-only eyewear | DELIVERED / PARTIAL |
| PD-G-013 | Project Mariner shut 2026-05-04 | DEPRECATED-REPOSITIONED |
| PD-G-014 | Jules GA 2025-08-06 | DELIVERED |

**Method and limits.** About 25 web searches plus direct fetches of Google blogs, Workspace Updates posts, release notes, help pages and
regulator pages. Late in the run a shared rate limit blocked fetches from blog.google and one secondary site. Items that rest on secondary
sources are marked M or L.

---

## Part 1 — Ledger (23 entries)

### A. Workspace AI: launch demos, pricing and agents

| ID | Promise (date) | What shipped / status (2026-12-05) | Verdict | Conf. |
|---|---|---|---|---|
| PD-GOOG-W-001 | Duet AI in Meet "will soon be able to capture notes, action items, and video snippets in real time" ("take notes for me"). Announced at the $30 Duet AI GA launch (2023-08-29) [9][10] | Announced as available 2024-08-27, about 12 months later, and at first only in the Gemini Enterprise and AI Meetings & Messaging add-ons [11]. Now in Gemini-included plans. Help Center lists four note-taking languages, and in-person meetings are still beta [12]. | DELAYED | M |
| PD-GOOG-W-002 | Duet AI in Meet "will be able to join the meeting on your behalf" ("attend for me") (2023-08-29) [9][10] | No launch, Labs release or withdrawal notice was found in searches of Workspace Updates, Meet Help or the press. It has been neither shipped nor withdrawn after 39 months [13]. | UNVERIFIABLE | M |
| PD-GOOG-W-003 | Gemini included "without the need to purchase any add-ons"; "removing the need to pay for an add-on to access our latest generative AI capabilities" (2025-01-15) [14] | Base Gemini features are included (see PD-G-006). Five months later, on 2025-06-26, Google launched **Google AI Ultra for Business**, a paid Workspace add-on with Veo 3, Flow, Deep Think, higher limits and Mariner, since renamed **AI Ultra Access** [15][16][17]. Workspace Studio launched on "promotional" usage limits [19]. Agents and enterprise search are sold separately as Gemini Enterprise seats ($21/$30) [80]. | PARTIAL | H |
| PD-GOOG-W-004 | Workspace Flows (Gemini automation and agents), alpha at Next '25 (2025-04-09) [20] | GA as **Google Workspace Studio** 2025-12-03, "an evolution of" Flows [18]. Scheduled Release end users from 2026-03-02; "launched to all" domains by 2026-03-19. Covers Business, Enterprise and Education editions, with connectors to Asana, Jira and Salesforce [19]. | DELIVERED | H |

### B. Assistant → Gemini migration

| ID | Promise (date) | What shipped / status | Verdict | Conf. |
|---|---|---|---|---|
| PD-GOOG-W-005 | "Later this year, the classic Google Assistant will no longer be accessible on most mobile devices" (2025-03-14) [1] | On 2025-12-19 Google adjusted its "end of 2025" plan and said the work would "continue into 2026" [2][3]. Removal began 2026-09-04 on phones, tablets, Wear OS, headphones and phone-projected Android Auto, with no switch back [4]. By 2026-09-28 Assistant was gone on every device 9to5Google checked in the US and Europe [5]. Cars with Google built-in keep Assistant. | DELAYED (~8 months) | H |
| PD-GOOG-W-006 | Home devices (speakers, displays, TVs) to get "a new experience powered by Gemini"; details "in the next few months" (2025-03-14) [1] | Gemini for Home has been in opt-in early access since 2025-10-28 [6]. It expanded to more countries in April 2026 [7]. The help page still says "Early access … is rolling out" to 20 countries, with six more due in December. Gemini Live on speakers requires Google Home Premium, and a home that switches cannot switch back [8]. Assistant has no retirement date on home devices or built-in cars. | PARTIAL | M |

### C. Enterprise agents, NotebookLM and computer use

| ID | Promise (date) | What shipped / status | Verdict | Conf. |
|---|---|---|---|---|
| PD-GOOG-W-007 | Agentspace: "pre-built connectors for … Confluence, Google Drive, Jira, Microsoft SharePoint, ServiceNow … your employees can now easily access and query" (early access, 2024-12-13) [21] | GA dates from the release notes [22]: SharePoint, Outlook and OneDrive 2025-12-12; chat with SharePoint files 2026-02-19; Teams federated data store 2026-07-28; Workflow Builder with Microsoft connectors 2026-09-03; Microsoft 365 data store 2026-11-19. Some Microsoft write actions are still preview. | DELIVERED (GA 12–23 months later) | M |
| PD-GOOG-W-008 | "Soon, employees will be able to use a low-code visual tool to build and tune their own expert agents" (2024-12-13) [21] | Agent Designer GA 2026-01-12, ~13 months later. Renamed Workflow Builder and GA 2026-09-03, with A2A/ADK import [22]. | DELAYED | M |
| PD-GOOG-W-009 | "You can sign up for the early access program for NotebookLM for enterprise today" (2024-12-13) [21] | Has VPC-SC and keeps data in the customer's project [23]. Usage audit logs GA Feb 2026. BSI C5 certified 2026-03-31. EU ML-processing commitment from 2026-06-03, excluding Discover Sources and Studio. New regions are allowlist-gated, and the Podcast API was deprecated. Renamed twice: Gemini Notebook Enterprise (2026-07-16), then **Gemini Notebook for business** (2026-11-12) [22]. | DELIVERED | M |
| PD-GOOG-W-010 | Mariner computer-use capabilities "coming to" the Gemini API and Vertex AI (I/O, 2025-05-20) [24] | Gemini 2.5 Computer Use preview (Oct 2025) [25][26]. Built-in tool in Gemini 3.5 Flash (Jun 2026) [27]. Secondary reports cite a Google release note making it GA in the Gemini API on 2026-10-30 [28][29]. The consumer product, Mariner, was shut (PD-G-013). | DELIVERED (~17 months) | M |
| PD-GOOG-W-011 | Gemini Enterprise (2025-10-09): Standard/Plus at $30, Business from $21 "in the coming weeks"; Standard/Plus to include Gemini Code Assist [30][80] | The Business edition is live: release notes reference it from 2025-12-29, and the editions page lists it [22][31]. From 2026-10-09, new Standard/Plus subscriptions no longer include Code Assist; Antigravity replaces it [32]. Now marketed as "Gemini for business". | DELIVERED | M |

### D. Coding (Google's answer to GitHub Copilot)

| ID | Promise (date) | What shipped / status | Verdict | Conf. |
|---|---|---|---|---|
| PD-GOOG-W-012 | Gemini Code Assist for individuals "now for free": "practically unlimited capacity with up to 180,000 code completions per month" (public preview, 2025-02-25) [33] | Announced 2026-05-19 [34]; from 2026-06-18 the IDE extensions "stopped serving requests" for free individuals and for AI Pro/Ultra users, and "Login with Google" no longer works [35][36]. Users were sent to Antigravity. Proxy: 5.83M VS Code installs [81]. | DEPRECATED-REPOSITIONED | H |
| PD-GOOG-W-013 | Gemini CLI, "fully open source (Apache 2.0)", with "the industry's largest allowance: 60 model requests per minute and 1,000 requests per day at no charge" (2025-06-25) [37] | The free tier ended 2026-06-18. Investment moved to Antigravity CLI ("a single product"), which lacks 1:1 feature parity at launch [34][38]. Gemini CLI still runs on paid API keys. Proxies: 109.6k GitHub stars, and 2.19M npm downloads in 30 days vs 71.0M for Claude Code [81]. | DEPRECATED-REPOSITIONED | H |
| PD-GOOG-W-014 | Gemini Code Assist Enterprise GA, $45 per user-month, with code customization on private repos; on-prem repos "early 2025" (Oct 2024) [39] | Code customization GA 2024-09-30; repo hosts later broadened [40][41]. Then the sunset: no new Standard/Enterprise purchases from **2026-10-09**. Auto-renewal ends 2027-01-31 (annual) or 2027-12-31 (monthly), and the Gemini Enterprise entitlement ends 2027-03-31. "Support will be limited to the Gemini 3.x model family only" [32]. | DEPRECATED-REPOSITIONED | H |

### E. Chrome, ChromeOS and devices

| ID | Promise (date) | What shipped / status | Verdict | Conf. |
|---|---|---|---|---|
| PD-GOOG-W-015 | Gemini in Chrome for "Google Workspace business and education customers with enterprise-grade data protections". IT controls it through Chrome Enterprise Core policies (2025-09-19) [42] | Admin settings Sept 2025 [43]. Workspace rollout from 2025-10-03 on Mac and Windows [44]. Extended to "all Google Workspace plans" and ChromeOS from 2026-06-10, on by default unless disabled [45]. Needs both the Gemini app setting and Chrome's GeminiSettings policy [46]. Agentic auto-browse for managed users is not confirmed. | DELIVERED | M |
| PD-GOOG-W-018 | "We're going to be combining ChromeOS and Android into a single platform" (S. Samat, Jul 2025) [58]; on track for "later this year" (Mar 2026) | **Googlebook** announced 2026-05-12. It runs an Android-based desktop OS (formerly Aluminium OS) with Gemini "Magic Pointer", on Acer, ASUS, Dell, HP and Lenovo laptops from $899, shipping in the fall, with up to 10 years of updates [59][60][61]. ChromeOS continues on the installed base. Enterprise management of Googlebook was not verified. | PARTIAL | L |

### F. Workspace security and sovereignty

| ID | Promise (date) | What shipped / status | Verdict | Conf. |
|---|---|---|---|---|
| PD-GOOG-W-016 | Sovereign Controls for the EU: CSE extended to Gmail, Calendar and Meet "by the end of 2022"; in-region processing and new Access Controls "by the end of 2023" (2022-05-04) [47] | Gmail CSE beta Dec 2022, then GA Feb 2023; Calendar CSE GA 2023-02-14; mobile versions mid/late 2023 [48][49][50]. Assured Controls / Assured Controls Plus (processing region, support location, Access Management) GA 2024-07-08, ~6 months late [51]. Requires Enterprise Plus plus an add-on [52]. Gemini processing can be confined to the US or EU [53]. Meet CSE timing not re-verified. | DELAYED (modest) | M |
| PD-GOOG-W-017 | S3NS (Thales-controlled, running Google Cloud technology) expected SecNumCloud 3.2 "au troisième trimestre 2025" (OTHER-CLAIM, 2025-04-29) [54] | PREMI3NS qualified by ANSSI 2025-12-18 [55][56], ~3 months late. A second wave of services was expected in H1 2026 (not verified) [57]. Workspace is outside the offer. | DELAYED | M |

### G. Competition with Microsoft and multicloud commitments

| ID | Promise (date) | What shipped / status | Verdict | Conf. |
|---|---|---|---|---|
| PD-GOOG-W-019 | GSA OneGov: Gemini for Government at "$0.47 per agency", "valid through 2026", building on Workspace at a 71% discount for federal agencies (2025-08-21) [62][63] | The offers were published and sold through GSA schedules and resellers [64][65]. OpenAI and Anthropic ran comparable $1 OneGov deals. No agency adoption figures were found. | DELIVERED | M |
| PD-GOOG-W-020 | EU antitrust complaint on Microsoft licensing "to seek a resolution that will benefit everyone" (2024-09-25) [66] | **Withdrawn 2025-11-28** "in light of the recent announcement that the EC will assess problematic practices affecting the cloud sector under a separate process" [66][67][68]. The EC opened DMA cloud market investigations on 2025-11-18 [70]. On 2026-06-25 it gave a preliminary view that AWS and Azure should be designated gatekeepers. No final decision was found [71]. | DEPRECATED-REPOSITIONED | H |
| PD-GOOG-W-021 | Free network data transfer to "migrate their data out of Google Cloud", "all customers globally" (2024-01-11) [72] | Free-exit programme in place. The live post allows exit "on a service-by-service basis", wording that may postdate the original. Google itself says fees are not "the fundamental issue", licensing is [72][66]. | DELIVERED | M |
| PD-GOOG-W-022 | Data Transfer Essentials: "Although the Act allows cloud providers to pass through costs to customers, Data Transfer Essentials is available today at no cost" (EU/UK, 2025-09-10) [73] | Opt-in, zero-rated "in-parallel" multicloud traffic. It goes beyond the Data Act's at-cost minimum. Press reported that Microsoft moved to at-cost transfers and AWS to reduced rates on request [74][75]. | DELIVERED | H |
| PD-GOOG-W-023 | Workspace switching offers. May 2024, citing the US CSRB report: "special pricing for Workspace Enterprise Plus", reported as 18 months free on a 3-year contract, plus a free year for public bodies moving 500+ users [76][77]. October 2025: "Business Continuity" running Workspace "in parallel with Microsoft 365" and a "Work Transformation Set" [78] | The offers were made available. The 2025 offers have no published price. The migration claims cited are vendor-commissioned (OTHER-CLAIM) [78]. No switching numbers were disclosed. | DELIVERED | M |

---

## Part 2 — Verdicts and patterns

### Verdict distribution (23 new entries)

DELIVERED 10 · DELAYED 5 · DEPRECATED-REPOSITIONED 4 · PARTIAL 3 · UNVERIFIABLE 1 · MISSED-EXPLICIT 0 ·
LIMITED-AVAILABILITY 0 · DELIVERED-LIMITED-ADOPTION 0 · ASPIRATIONAL-NOT-COMMITMENT 0.

Confidence: H 8 · M 14 · L 1. Across the combined Google record on these themes (these 23 plus the 10 cross-referenced re:Invent entries),
no explicitly dated Google commitment was missed outright.

### Time from promise to delivery (ESTIMATE, from the entries above)

| Item | Stated timing | Delivered | Slip |
|---|---|---|---|
| Take notes for me (W-001) | "soon" (Aug 2023) | GA Aug 2024 | ~12 months |
| Agentspace no-code builder (W-008) | "soon" (Dec 2024) | GA Jan 2026 | ~13 months |
| Assistant off most phones (W-005) | "later this year" (2025) | from 2026-09-04 | ~8 months |
| CSE for Gmail/Calendar (W-016) | end-2022 | Feb 2023 | ~1.5 months |
| Workspace access/processing controls (W-016) | end-2023 | Jul 2024 | ~6 months |
| S3NS SecNumCloud (W-017) | Q3 2025 | Dec 2025 | ~3 months |
| SharePoint connector GA (W-007) | "now" (early access, Dec 2024) | Dec 2025 | ~12 months to GA |
| Gemini Business edition (W-011) | "coming weeks" (Oct 2025) | by late Dec 2025 | ≤ ~11 weeks |
| Workspace Flows → Studio GA (W-004) | none stated (alpha Apr 2025) | Dec 2025 / Mar 2026 | n/a |

When Google says "soon" about Workspace and agent features, the median wait here is about a year. Explicit calendar dates slip by 1.5–8 months.

### Where Google's narrative exceeded delivery

1. **Free and "largest allowance" developer offers did not last.** The free Code Assist tier (W-012) lasted ~16 months. The Gemini CLI free quota (W-013) lasted ~12 months. Code Assist Enterprise was stop-sold exactly two years after its GA, with models frozen at Gemini 3.x (W-014). Google's whole GitHub-Copilot competitor line was consolidated into Antigravity within 2026. Consumer users got about 30 days' notice. Seen with Pichai's own Q2 2026 remark that "coding and agentic coding" is where Google needs "to improve" (re:Invent ledger §2.6), this is the sharpest gap between Google's narrative and its delivery in this audit.
2. **Launch demos ran ahead of product in Workspace.** Duet AI's $30 launch showed "take notes for me" (one year late) and "attend for me", which still had no launch or withdrawal notice 39 months on (W-001, W-002). This is the Workspace version of the re:Invent finding on demos ahead of product (PD-G-002, PD-G-012).
3. **"No add-ons" lasted five months.** The January 2025 promise of the latest AI "without … any add-ons" was followed in June 2025 by AI Ultra for Business. Agents and enterprise search sit in separate Gemini Enterprise seats (W-003, W-011). Google's lower list price is real (see pricing.md), but the all-inclusive message is overstated.
4. **Assistant retirement deadlines slipped, and the home side is still unfinished.** The mobile switch came ~8 months late (W-005). Home devices are in opt-in early access 14 months after launch, and some capabilities are paywalled (W-006).
5. **Microsoft 365 interoperability was framed as present tense a year before GA** (W-007). Microsoft-estate customers could not run GA SharePoint or Outlook grounding in Google's agent product until December 2025, or Teams until July 2026.
6. **The licensing fight with Microsoft was handed to the regulator.** Google withdrew its own EU complaint (W-020). Any relief now depends on the EC's DMA process, which reached only a preliminary gatekeeper view in June 2026.
7. **Name churn continues.** Flows became Workspace Studio. Agent Designer became Workflow Builder. NotebookLM Enterprise became Gemini Notebook Enterprise, then Gemini Notebook for business. Google AI Ultra for Business became AI Ultra Access. Gemini Enterprise became "Gemini for business". Gemini CLI gave way to Antigravity CLI. That is six renames or replacements in 2025–2026 on these themes alone.

### Where Google delivered well

1. **Commercial and competition commitments that take effect on announcement.** Free exit (W-021), zero-cost EU/UK multicloud transfer beyond the Data Act minimum (W-022), OneGov pricing (W-019) and the switching promotions (W-023) all existed as described. The limitation is evidence: no uptake figures are published, so their competitive effect is UNVERIFIABLE.
2. **Security and sovereignty.** Every item on the 2022 Sovereign Controls list shipped, with slips of 1.5–6 months (W-016). The S3NS qualification arrived about a quarter late (W-017). Gemini-in-Workspace processing can be confined to the US or EU. The catch is price: these controls require Enterprise Plus plus an add-on.
3. **Enterprise packaging, eventually.** Workspace Studio (W-004), Gemini in Chrome for business on all plans including ChromeOS (W-015), Gemini Enterprise editions including the $21 Business tier (W-011), Microsoft 365 connectors (W-007), and computer use reaching GA (W-010). Most "coming" items in this sample arrived. They took months longer than the framing suggested and often under a new name.

### Comparison with the cloud-AI patterns in the re:Invent ledger (HYPOTHESIS, M)

| Dimension | re:Invent ledger (cloud AI, PD-G-001..034) | This ledger (Microsoft-facing themes) |
|---|---|---|
| DELIVERED share | 13/34 (38%) | 10/23 (43%) |
| DEPRECATED-REPOSITIONED share | 6/34 (18%) | 4/23 (17%) |
| MISSED-EXPLICIT | 0 | 0 |
| Typical slip on dated items | weeks to ~5 months (Ironwood the outlier) | 1.5–8 months; "soon" ≈ 12 months |
| Main delivery gap | Capacity (429s, "compute constrained") and preview-only frontier models | Time to GA for productivity and agent features, and how long offers last (free tiers, bundles) |
| Retirement pattern | Platform services (IoT Core, PaLM, GKE multicloud), Mariner | A whole seat-based product line (Code Assist) and free developer tiers within 12–24 months |
| Brand churn | Bard, Duet, Agentspace, Vertex → Agent Platform, Anthos → GKE | Flows, Agent Designer, NotebookLM Enterprise (×2), AI Ultra for Business, Gemini CLI |
| Demos ahead of product | Gemini 1.0 video, Astra glasses | Duet AI "attend for me" / "take notes for me" |

Read across both ledgers, the profile is consistent. Google rarely misses a dated commitment outright. It does use undated language ("soon", "now" in early access, "coming to")
that runs 12 months or more ahead of GA. It renames frequently. In 2026 it retired products and free tiers aimed at Microsoft and GitHub faster than enterprise
buying cycles. The difference is where the risk lands. In cloud AI it lands on capacity and model lifecycle. On the Microsoft-facing themes it lands
on product continuity for seat-based tools and on what is included in a bundle.

**Implication for the Ignite comparison (HYPOTHESIS, M).** Google's structural price advantage in Workspace (Gemini included, lower list prices; pricing.md)
holds up in the evidence. Its coding and "free tier" promises should be discounted when set against GitHub Copilot's continuity. Its sovereignty
and switching commitments are delivered but are gated to top-tier SKUs or the EU/UK, and their uptake is undisclosed.

---

## Gaps

See `ledger-google.json` → `gaps`. Main gaps:
- The "attend for me" status (no notice either way).
- The Computer Use GA date, which rests on secondary sources (fetch rate-limited).
- Prices for AI Ultra Access and the 2025 switching offers.
- The Meet CSE GA date.
- The S3NS second wave.
- Googlebook enterprise management.
- Android Enterprise AI commitments (not researched within budget).
- Adoption counts for every commercial offer.
- The final EC DMA designation decision.

---

## Sources

1. Google (B. Marquardt), "The Assistant experience on mobile is upgrading to Gemini", 2025-03-14 — https://blog.google/products/gemini/google-assistant-gemini-mobile/
2. 9to5Google, "Google Assistant going away in 2026", 2025-12-19 — https://9to5google.com/2025/12/19/google-assistant-gemini-2026/
3. Google Gemini Help community, "Here's an update on our work to upgrade mobile Assistant devices to Gemini", 2025-12 — https://support.google.com/gemini/thread/396052272/here%E2%80%99s-an-update-on-our-work-to-upgrade-mobile-assistant-devices-to-gemini
4. 9to5Google, "Google Assistant going away on mobile September 4, 2026", 2026-08-04 — https://9to5google.com/2026-08-04/google-assistant-september-2026-shutdown/
5. 9to5Google, "Gemini fully replaces Google Assistant on Android", 2026-09-28 — https://9to5google.com/2026/09/28/google-assistant-gemini-android/
6. 9to5Google, "Gemini for Home voice assistant preview", 2025-10-28 — https://9to5google.com/2025/10/28/gemini-for-home-voice-assistant-preview/
7. 9to5Google, "Google Home expands Gemini access globally", 2026-04-08 — https://9to5google.com/2026/04/08/google-home-expands-gemini-access-globally-as-the-assistant-replacement-improves
8. Google Home Help, "Learn about Gemini for Home voice assistant", accessed 2026-12-05 — https://support.google.com/googlehome/answer/16618650?hl=en
9. Google Workspace blog, "Duet AI for Google Workspace now generally available", 2023-08-29 — https://workspace.google.com/blog/product-announcements/duet-ai-in-workspace-now-available
10. TechCrunch, "Google's Duet AI becomes a meeting assistant, doc summarizer and chat companion", 2023-08-29 — https://techcrunch.com/2023/08/29/googles-duet-ai-becomes-a-meeting-assistant-doc-summarizer-and-chat-companion
11. Google Workspace Updates, "'Take notes for me' in Google Meet is now available", 2024-08-27 — https://workspaceupdates.googleblog.com/2024/08/take-notes-for-me-google-meet-gemini.html
12. Google Meet Help, "Take notes for me in Google Meet", accessed 2026-12-05 — https://support.google.com/meet/answer/14754931?hl=en
13. Constellation Research, "Google Workspace's generative AI overhaul: Is 'Attend for me' the killer app?", 2023-08 (search snippet) — https://www.constellationr.com/insights/news/google-workspaces-generative-ai-overhaul-attend-me-killer-app
14. Google Workspace blog (J. Dischler), "Google Workspace enables the future of AI-powered work for every business", 2025-01-15 — https://workspace.google.com/blog/product-announcements/empowering-businesses-with-AI
15. Google Workspace Updates, "Google AI Ultra for Business", 2025-06-26 — https://workspaceupdates.googleblog.com/2025/06/google-ai-ultra-for-business.html
16. 9to5Google, "Google AI Ultra for Business", 2025-06-26 — https://9to5google.com/2025/06/26/google-ai-ultra-business/
17. Google Workspace Admin Help, "AI Ultra Access", accessed 2026-12-05 — https://knowledge.workspace.google.com/admin/gemini/ai-ultra-access
18. Google Workspace blog, "Introducing Google Workspace Studio: agents for everyday work", 2025-12-03 — https://workspace.google.com/blog/product-announcements/introducing-google-workspace-studio-agents-for-everyday-work
19. Google Workspace Updates, "Workspace Studio" (updated 2026-03-19), 2025-12-03 — https://workspaceupdates.googleblog.com/2025/12/workspace-studio.html
20. 9to5Google, "Google Workspace Studio", 2025-12-03 — https://9to5google.com/2025/12/03/google-workspace-studio/
21. Google Cloud blog (S. Tiwary), "Introducing Google Agentspace", 2024-12-13 — https://cloud.google.com/blog/products/ai-machine-learning/bringing-ai-agents-to-enterprises-with-google-agentspace
22. Google Cloud, "Gemini Enterprise release notes", accessed 2026-12-05 — https://docs.cloud.google.com/gemini/enterprise/docs/release-notes
23. Google Cloud, "What is NotebookLM Enterprise?", accessed 2026-12-05 — https://cloud.google.com/agentspace/notebooklm-enterprise/docs/overview
24. TechCrunch, "Google rolls out Project Mariner, its web-browsing AI agent", 2025-05-20 — https://techcrunch.com/2025/05/20/google-rolls-out-project-mariner-its-web-browsing-ai-agent/
25. Google, "Introducing the Gemini 2.5 Computer Use model", 2025-10 (not re-fetched; rate-limited) — https://blog.google/technology/google-deepmind/gemini-computer-use-model/
26. Google AI for Developers, "gemini-2.5-computer-use-preview-10-2025", accessed 2026-12-05 — https://ai.google.dev/gemini-api/docs/models/gemini-2.5-computer-use-preview-10-2025
27. Google, "Introducing computer use in Gemini 3.5 Flash", 2026-06 (search result) — https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-computer-use-gemini-3.5-flash/
28. FourWeekMBA, "Gemini Computer Use Reaches GA 388 Days After First Preview", 2026 (secondary, L–M) — https://fourweekmba.com/ai-gemini-computer-use-reaches-ga-388-days-after-first-preview/
29. Data Studios, "Gemini API computer use generally available", 2026-11 (secondary, L–M) — https://www.datastudios.org/post/gemini-api-computer-use-generally-available-interactions-generatecontent
30. 9to5Google, "Google launches Gemini Enterprise", 2025-10-09 — https://9to5google.com/2025/10/09/google-gemini-enterprise/
31. Google Cloud, "Compare Gemini Enterprise editions", accessed 2026-12-05 — https://docs.cloud.google.com/gemini/enterprise/docs/editions?hl=en
32. Google Cloud, "Gemini Code Assist sunset", accessed 2026-12-05 — https://docs.cloud.google.com/gemini/docs/codeassist/sunset
33. Google, "Get coding help from Gemini Code Assist — now for free", 2025-02-25 — https://blog.google/technology/developers/gemini-code-assist-free/
34. Google Developers Blog (D. Lyalin, T. Mullen), "An important update: Transitioning Gemini CLI to Antigravity CLI", 2026-05-19 — https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
35. Google for Developers, "Gemini Code Assist consumer accounts" (deprecation), accessed 2026-12-05 — https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals?hl=en
36. 9to5Google, "Gemini CLI and Code Assist shutting down" (consumer), 2026-06-17 — https://9to5google.com/2026/06/17/gemini-cli-code-assist-shutting-down/
37. Google, "Gemini CLI: your open-source AI agent", 2025-06-25 — https://blog.google/technology/developers/introducing-gemini-cli-open-source-ai-agent/
38. The Register, "Bye-bye Gemini CLI: Google nudges devs toward Antigravity", 2026-05-20 — https://www.theregister.com/ai-ml/2026/05/20/bye-bye-gemini-cli-google-nudges-devs-toward-antigravity/5243605
39. Google Cloud blog, "Introducing Gemini Code Assist Enterprise", 2024-10 (search snippet) — https://cloud.google.com/blog/products/application-development/introducing-gemini-code-assist-enterprise
40. Google Cloud, "Gemini Code Assist release notes", accessed 2026-12-05 — https://docs.cloud.google.com/gemini/docs/codeassist/release-notes
41. Google Cloud, "Code customization overview", accessed 2026-12-05 — https://docs.cloud.google.com/gemini/docs/codeassist/code-customization-overview
42. Google Cloud blog (M. Berschadski, L. Crowley), "Supercharging Employee Productivity with AI, Securely, with Gemini in Chrome Enterprise", 2025-09-19 — https://cloud.google.com/blog/products/chrome-enterprise/supercharging-employee-productivity-with-ai-securely-with-gemini-in-chrome-enterprise
43. Google Workspace Updates, "Gemini in Google Chrome admin settings available", 2025-09 — https://workspaceupdates.googleblog.com/2025/09/gemini-in-google-chrome-admin-settings-available.html
44. Google Workspace Updates, "Use Gemini in Chrome, an AI browsing assistant", 2025-10-03 — https://workspaceupdates.googleblog.com/2025/10/use-gemini-in-chrome-ai-browsing-assistant.html
45. Google Workspace Updates, "Expanded availability: Gemini in Chrome", 2026-06-16 — https://workspaceupdates.googleblog.com/2026/06/expanded-availability-gemini-in-chrome.html
46. Chrome Enterprise and Education Help, "Gemini in Chrome", accessed 2026-12-05 — https://support.google.com/chrome/a/answer/16291696
47. Google Workspace blog, "Announcing Sovereign Controls for Google Workspace", 2022-05-04 — https://workspace.google.com/blog/product-announcements/announcing-sovereign-controls-for-google-workspace
48. Google Workspace Updates, "Client-side encryption for Gmail available in beta", 2022-12 — https://workspaceupdates.googleblog.com/2022/12/client-side-encryption-for-gmail-beta.html
49. Google Workspace Updates, "Client-side encryption for Google Calendar is now generally available", 2023-02-14 — https://workspaceupdates.googleblog.com/2023/02/client-side-encryption-google-calendar.html
50. Google Workspace Updates, "Set client-side encryption as the default mode…", 2023-12 — https://workspaceupdates.googleblog.com/2023/12/turn-client-side-encryption-on-by-default.html
51. Google Workspace blog, "Announcing the general availability of Google Workspace's Assured Controls", 2024-07-08 — https://workspace.google.com/blog/identity-and-security/general-availability-google-workspace-assured-controls-future-digital-sovereignty
52. Google Workspace, "Digital data sovereignty and how it works", accessed 2026-12-05 — https://workspace.google.com/security/digital-sovereignty/
53. Google Workspace, "Generative AI security, compliance and privacy", accessed 2026-12-05 (via search) — https://workspace.google.com/security/ai-privacy/
54. Le Monde Informatique, "S3NS : dernière ligne droite avant la qualification SecNumCloud", 2025-04-30 — https://www.lemondeinformatique.fr/actualites/lire-s3ns-derniere-ligne-droite-avant-la-qualification-secnumcloud-96744.html
55. Business Wire (S3NS), "S3NS Announces SecNumCloud Qualification for PREMI3NS its Trusted Cloud Offering", 2025-12-18 — https://www.businesswire.com/news/home/20251218817208/en/S3NS-Announces-SecNumCloud-Qualification-for-PREMI3NS-its-Trusted-Cloud-Offering
56. Thales, "S3NS announces SecNumCloud qualification for PREMI3NS", 2025-12-18 — https://www.thalesgroup.com/en/news-centre/press-releases/s3ns-announces-secnumcloud-qualification-premi3ns-its-trusted-cloud
57. Futurum Group, "S3NS & Sovereignty: Can Thales-Google Venture Make AI Sovereignty Work at Scale?", 2025-12 (search snippet) — https://futurumgroup.com/?p=87308
58. Tom's Guide, "Android head says 'we're going to be combining ChromeOS and Android into a single platform'", 2025-07 — https://www.tomsguide.com/computing/chromebooks/googles-combining-chrome-os-and-android-and-its-the-smartest-move-its-made-in-years
59. Google, "Introducing Googlebook, designed for Gemini Intelligence", 2026-05-12 (search result) — https://blog.google/products-and-platforms/platforms/android/meet-googlebook/
60. Android Authority, "Google Googlebook laptops: launch, features, models, price, availability", 2026 — https://www.androidauthority.com/google-googlebook-laptops-launch-features-models-price-availability-3713215/
61. TheNextWeb, "Google killed the Chromebook; its replacement turns your cursor into an AI agent", 2026-05 — https://thenextweb.com/news/google-killed-the-chromebook-its-replacement-turns-your-cursor-into-an-ai-agent
62. U.S. GSA, "GSA, Google announce Gemini OneGov agreement", 2025-08-21 — https://www.gsa.gov/about-us/newsroom/news-releases/gsa-google-announce-gemini-onegov-agreement-08212025
63. Google Cloud blog, "Introducing Gemini for Government", 2025-08-21 — https://cloud.google.com/blog/topics/public-sector/introducing-gemini-for-government-supporting-the-us-governments-transformation-with-ai/
64. Nextgov, "GSA, Google reach agreement on Gemini availability and pricing", 2025-08 — https://www.nextgov.com/acquisition/2025/08/gsa-google-reach-agreement-gemini-availability-and-pricing/407586/
65. Carahsoft, "Gemini for Government through GSA OneGov", accessed 2026-12-05 — https://www.carahsoft.com/google/gemini-gsa-onegov
66. Google Cloud blog (A. Zavery, T. Brady), "Google Cloud files complaint with European Commission regarding Microsoft's anti-competitive licensing practices" (editor's note 2025-11-28), 2024-09-25 — https://cloud.google.com/blog/topics/inside-google-cloud/filing-eu-complaint-against-microsoft-licensing
67. PYMNTS (citing WSJ), "Google Withdraws EU Antitrust Complaint Targeting Microsoft's Cloud Business", 2025-11-28 — https://www.pymnts.com/antitrust/2025/google-withdraws-european-union-antitrust-complaint-targeting-microsoft-cloud-business/
68. The Star (Reuters), "Google ditches EU antitrust complaint about Microsoft cloud amid EU probe", 2025-11-28 — https://www.thestar.com.my/tech/tech-news/2025/11/28/google-ditches-eu-antitrust-complaint-about-microsoft-cloud-amid-eu-probe
69. Google Cloud blog, "The global harms of restrictive cloud licensing, one year later", 2025 — https://cloud.google.com/blog/topics/inside-google-cloud/global-harms-restrictive-cloud-licensing-one-year-later
70. European Commission, "Commission launches market investigations on cloud computing services under the Digital Markets Act", 2025-11-18 — https://digital-markets-act.ec.europa.eu/commission-launches-market-investigations-cloud-computing-services-under-digital-markets-act-2025-11-18_en
71. European Commission, press release IP/26/1444 (preliminary view on AWS and Azure), 2026-06-25 — https://europa.eu/newsroom/ecpc-failover/pdf/ip-26-1444_en.pdf
72. Google Cloud blog (A. Zavery), "Cloud switching just got easier: Removing data transfer fees when moving off Google Cloud", 2024-01-11 — https://cloud.google.com/blog/products/networking/eliminating-data-transfer-fees-when-migrating-off-google-cloud
73. Google Cloud blog (J. Manfra), "New for the UK and EU: No-cost, multicloud Data Transfer Essentials", 2025-09-10 — https://cloud.google.com/blog/products/networking/new-for-the-uk-and-eu-no-cost-multicloud-data-transfer-essentials
74. The Register, "Big clouds scramble as EU Data Act brings new data transfer rules", 2025-09-10 — https://www.theregister.com/2025/09/10/big_clouds_scramble_over_eu/
75. TechRepublic, "Google Cloud Launches Free Multicloud Transfers Amid EU Data Act", 2025-09 — https://www.techrepublic.com/article/news-google-cloud-free-multicloud-transfers-eu-data-act/
76. CIO Dive, "Google slams Microsoft cybersecurity, offers Workspace deal", 2024-05-20 — https://www.ciodive.com/news/google-slams-microsoft-cybersecurity-enterprise-software-cloud/716649/
77. Dark Reading, "Google Pitches Workspace as Microsoft Email Alternative, Citing CSRB Report", 2024-05 — https://darkreading.com/application-security/google-pitches-workspace-as-more-secure-option-to-microsoft-email-citing-csrb-report
78. Google Workspace blog (C. Wallin, G. Chilakapati), "Break free from Microsoft 365's lock-in, vulnerabilities, and outages with Google Workspace and partners", 2025-10-16 — https://workspace.google.com/blog/product-announcements/m365-alternative-business-continuity?hl=en
79. re:Invent 2026 study, `src/lib/reinvent-2026/research/ledger-google.md` / `.json` (PD-G-001..034), as of 2026-12-05 (internal; underlying URLs cited there)
80. Ignite 2026 study, `src/lib/ignite-2026/research/pricing.md` (Workspace and Gemini Enterprise seat prices), as of 2026-12-05 (internal)
81. re:Invent 2026 study, `src/lib/reinvent-2026/research/independent.md` §2.2 (GitHub stars, npm downloads, VS Code installs, accessed 2026-12-05) (internal)
