# AUNZ: AI startup ecosystem, Stage A research brief

**As of:** 2026-12-04 · **Regions:** Australia (AU), New Zealand (NZ) · **Agent:** `aunz`

**Labels:** **F** = FACT (sourced), **E** = ESTIMATE (method shown), **H** = HYPOTHESIS, **A** = ASSUMPTION. Confidence is H, M or L.

**FX assumptions (A):** AUD/USD 0.64 for 2025, 0.67 for H1-2026, 0.70 for Q3-2026. The Q3 rate is implied by Firmus's US$2B round being reported as A$2.85B [6]. NZD/USD 0.58.

**Data caveats.**
- NZ data is thin. NZGCP's dataset leaves out rounds led by offshore investors [8], so it understates AI funding to NZ founders.
- The Australian government websites (industry.gov.au, tga.gov.au, legislation.gov.au) timed out from the research sandbox. Regulatory items marked **A** below are prior knowledge that I could not re-verify.

---

## Headline numbers

| Metric | AU | NZ | Label/conf. |
|---|---|---|---|
| Total VC, CY2025 | A$5.1B, 390 deals (−17% deals YoY) [2]; revised A$5.4B in the report [1] | NZ$754M, 166 deals [7] | F/H |
| Capital to startups with "AI in stack", 2025 | A$3.1B, 214 deals (61% of capital) [1] | 7 AI deals, 9% of H2-25 funding [7] | F/H |
| Capital to the "AI" sector label only (proxy for AI-native core) | A$1.0B, 6.4% of deals (≈25), dominated by Firmus [1] | n/a | F/H |
| AI share of deals, Q2-2026 | ~2/3 of deals, ~75% of capital; 81% of seed rounds [5] | n/a | F/M |
| Q3-2026 | A$4.2B, 78 venture deals; Firmus took 69% [6] | n/a | F/M |
| AI funding Q1–Q3 2026, ex-Firmus | ≈US$1.5B | n/a | E/L |

---

## a. AI startup formation and funding

### Australia

**F/H.** 2025 was the third-largest year on record: A$5.1B across 390 announced deals. Capital rose 24% while the deal count fell 17% [2]. The top 20 deals took 58% of capital [2].

**F/H.** Companies with AI in their stack took A$3.1B across 214 deals. By layer [1]:

| Layer | Capital | Deals |
|---|---|---|
| Application | A$1.9B | 198 |
| Infrastructure (mostly Firmus) | A$871M | 6 |
| Model | A$210M | 4 |
| Orchestration | A$37M | 3 |
| Data | A$8M | 3 |

**F/H.** AI deals priced at a premium at every stage [1]:

| Stage | AI-in-stack median | All-deals median |
|---|---|---|
| Pre-seed | A$1.6M | A$1.0M |
| Seed | A$2.5M | A$2.5M |
| Series A | A$15M | A$11M |
| Series B+ | A$36M | A$30M |

By Q2-2026, all-deal medians had risen to A$1.3M (pre-seed), A$4.0M (seed), A$18.6M (Series A) and A$41M (Series B+), all record highs [5].

**F/M.** Formation is fast but early-stage capital is thin.
- Q2-2026 saw only 31 rounds under A$5M, the lowest since data began in 2020. Total venture rounds were 64, also a record low [5].
- In Q3-2026 the median company was 1.2 years old at pre-seed and 9.1 years old at Series B [6].

**Quarterly series.** E rows use the method in the JSON, and AI shares are applied to the quarter totals.

| Quarter | Total (A$) | Venture deals | AI share (reported) | AI capital, US$M (E) | AI capital ex-Firmus, US$M (E) | AI deals (E) |
|---|---|---|---|---|---|---|
| Q4-24 | null | null | null | null | null | null |
| Q1-25 | 0.99B [3] | 100 [3] | 62% of deals [3] | ~390 | ~390 | 62 |
| Q2-25 | ~1.06B (derived from Q2-26 being +60% YoY [5]) | null | null | ~410 | ~410 | ~50 |
| Q3-25 | 1.0B [4] | 85, plus 31 accelerator rounds [4] | null | ~455 | ~240 | ~51 |
| Q4-25 | ~2.3B (annual figure minus Q1–Q3) | null | null | ~745 | ~425 | ~51 |
| Q1-26 | ~1.8B (H1 ≈ 3.5B [5]) | ~81 (Q2 was −21% QoQ [5]) | 64% of capital and deals [5] | ~770 | ~770 | ~52 |
| Q2-26 | 1.7B [5] | 64 [5] | ~75% of capital, ~67% of deals [5] | ~855 | ~370 | ~43 |
| Q3-26 | 4.2B [6] | 78, plus 14 accelerator rounds [6] | null (Firmus 69%) | ~2,370 | ~370 | ~50 |

Dealroom puts AI at about $3.4B for Q1–Q3 2026 (H, M), which is below my ~US$4.0B including Firmus [43]. Treat the Q3-26 figure as low confidence.

**Top AI rounds in the window (F):**
- **Firmus** (GPU neocloud): A$330M in Sep-25, A$500M in Nov-25 [2]; A$725M in Q2-26 [5]; US$2B in Aug-26, backed by Nvidia and Blackstone [6]. Firmus then pulled its ASX listing [6].
- **Heidi:** US$100M Series C equity plus US$240M from General Catalyst's Customer Value Fund, Sep-26, at a US$900M (A$1.26B) valuation [9]. This followed an A$98M Series B led by Point72 in Oct-25 [1].
- **Harrison.ai:** US$112M Series C, Feb-25 [11].
- **Lorikeet:** US$35M Series A led by QED, Aug-25 [12].
- **Relevance AI:** US$24M Series B led by Bessemer, May-25 [13].
- **Sphere:** US$21M Series A led by a16z, 2025 [1].

**AI-native vs AI-enabled (E/L).** Of AI-in-stack deals, about 35% are AI-native (range 12–55%).
- The lower bound is the 25 deals tagged with the "AI" sector label, out of 214 AI-in-stack deals [1].
- The upper bound reflects that 81% of 2026 seed rounds cite AI [5], while later-stage AI-tagged deals are mostly pivots by older companies. The report notes that many pre-2022 companies now "integrate AI" [1].

### New Zealand

- **F/H.** 2025 investment was NZ$754M across 166 deals: capital +61%, deals +14%. 47 new companies were funded. A single NZ$170M round distorted H1 [7][8].
  - **H.** That round is probably Halter.
- **F/M.** 7 AI-related deals made up 9% of H2-2025 funding [7]. No quarterly AI split exists.
- The NZ-founded AI companies with the most capital raise offshore and so fall outside NZGCP's count. Ivo is the clearest case: an A$82M Series B led by Blackbird in Jan-26, after its founders moved to San Francisco [36].

---

## b. Top AI startups

Only documented model and cloud choices are shown. "Flip" means a US legal HQ or a US-based team. The JSON has full fields.

| Startup | Ctry | Category | Latest round | ARR / users | Legal HQ / flip | Documented model / cloud |
|---|---|---|---|---|---|---|
| Heidi | AU | vertical-health (scribe/agents) | US$100M C + US$240M CVF, Sep-26 [9] | ~US$50M ARR, Mar-26 (Sacra, E/L) [10] | AU; US expansion (Beth Israel Lahey) [9] | none found |
| Harrison.ai | AU | vertical-health (radiology VLM) | US$112M C, Feb-25 [11] | null | AU; Boston office [11] | own model, Harrison.rad.1 [11] |
| Lorikeet | AU | agent-platform (CX) | US$35M A, Aug-25 [12] | Airwallex, Linktree, Eucalyptus as customers [12] | AU | none (team uses Claude Code internally; weak signal) |
| Relevance AI | AU→US | agent-platform | US$24M B, May-25 [13] | null | SF + Sydney [13] | none found |
| Leonardo.Ai (Canva) | AU | video-image-gen | acquired by Canva in 2024 | 29M registered users [14] | AU | **Google Cloud** inference clusters, Vertex AI, Gemini on Vertex [14] |
| Firmus | AU | AI infra (neocloud) | US$2B, Aug-26 [6] | null | AU | Nvidia GPUs; a competitor, not a customer |
| Maincode | AU | model-builder (Matilda) | founder-funded; A$30M facility [18] | null | AU | own AMD MI355 GPUs, no hyperscaler [17][18] |
| Sovereign Australia AI | AU | model-builder | null | null | AU | 256 B200 GPUs via Sharon AI at NEXTDC [19] |
| Sphere | AU | vertical-fintech (tax) | US$21M A, a16z [1] | null | likely US (H) | none found |
| Andromeda Robotics | AU | other (embodied AI) | A$23M, Q3-25 [4] | null | AU | none found |
| Optain | AU | vertical-health | A$26M, Q3-25 [4] | null | AU | none found |
| Hullbot | AU | other (robotics) | A$16M A, 2025 [1] | null | AU | none found |
| Blunge, Eyes of AI, Mentana, Merchmix, Unseen, Tiliter, Terria, Bower | AU/NZ | seed–A | 2026 Google accelerator cohort [30] | null | AU/NZ | Google accelerator ties; GCP use not documented |
| Ivo | NZ→US | vertical-legal | A$82M B led by Blackbird, Jan-26 [36] | ARR +500% YoY; customers include Uber, Shopify, Canva [36] | US (SF) | none found |
| Halter | NZ | vertical-other (agtech AI) | Series E at US$2B reported Mar-26 (unverified; L) | null | NZ | none found |
| Soul Machines | NZ | consumer/agents | **receivership, 5 Feb 2026**, owes ~NZ$19.5M [35] | n/a | NZ | n/a |
| Ideally | NZ | enterprise-ai-isv | $13.4M A, Apr-26 [37] | null | NZ | none found |
| Sterling | NZ | vertical-fintech | NZ$3.8M led by Blackbird, Aug-26 [38] | null | NZ | none found |

**Leads I could not verify** (no funding or cloud evidence found; left null in the JSON): Annalise.ai, Marqo, Dovetail, Archistar, Laava, Rowan, Dragonfly, Hyperion, Aider, Tracksuit, Lightforge.

**H: leads that look out of scope.**
- Cogniac is US-based.
- Mantel Group is an IT consultancy and a possible partner channel, not a startup.
- Spriggy (kids' fintech) and Crimson (edtech) are not AI-native.

---

## c. VC landscape

| VC | Facts | AI deals (recent) | Cloud / lab ties |
|---|---|---|---|
| Blackbird | A$1.05B Fund 6 closed Aug-26, a record. Now "more cautious around AI" applications and favours infrastructure and deep tech; first Fund 6 cheque was US$200M into Baseten. ~25% of the portfolio is US-HQ [39] | Heidi Series C (lead) [9], Ivo Series B (lead) [36], Sterling NZ (lead) [38], Lorikeet [12] | **OpenAI** startup program partner [20] |
| Square Peg | Raised >A$1B across Fund 6 and Opportunities Fund 3, Oct-26 [40] | Thinking Machines Lab [40], Lorikeet [12] | **OpenAI** program partner [20] |
| AirTree | Fund size unverified (A$650–700M per conflicting reports); publishes a Delaware flip guide [41] | Lorikeet [12] | **OpenAI** program partner [20] |
| Folklore | Co-publishes the funding report [1] | Hullbot, Sphere [1] | none found |
| Skip Capital, Tidal, Unlock, Galileo, OIF | Quoted on vertical AI and AI infrastructure in [1] | null | none found |
| Icehouse Ventures, GD1 (NZ) | Co-investors in Ivo [36] | Ivo | none found |
| Foreign leads | Point72 (Heidi B) [1], General Catalyst (Heidi) [9], QED (Lorikeet) [12], Bessemer (Relevance) [13], a16z (Sphere) [1], Nvidia and Blackstone (Firmus) [6] | | Nvidia's tie to Firmus |

**Not verified:** Main Sequence, Rampersand, OneVentures, Brandon Capital, Giant Leap, Startmate, Antler, Investible, Movac, Punakaiki, Even, the NRF and NZGCP Elevate. Their fields are null in the JSON.

**H (M).** OpenAI has secured the most valuable VC channel: a startup program run with the three largest AU VCs, offering up to US$15K in API credits [20]. I found no comparable Google–VC program.

---

## d. Government and sovereign AI

| Item | Facts | For Google |
|---|---|---|
| AU National AI Plan (Dec 2025) | No standalone AI Act. Proposed mandatory guardrails dropped in favour of existing law. ~A$29.9M for an AI Safety Institute starting 2026. GovAI platform for the public service. Data-centre principles and a focus on "sovereign compute". No text-and-data-mining copyright exception [31] | **Tailwind** (adoption, light regulation); **partner channel** (GovAI, data-centre principles) |
| OpenAI for Australia (4 Dec 2025) | MoU with NEXTDC for the S7 Eastern Creek campus: ~550MW, first phase H2-2027, ~A$7B. Startup program with Blackbird, Square Peg and AirTree. Skills training for 1.2M people with CBA, Coles and Wesfarmers [20][21] | **Competitor** (sovereign-compute narrative, VC channel) |
| Anthropic Sydney office | Announced 10 Mar 2026; ANZ general manager named 27 Apr 2026; assessing local compute through partners to serve data-residency demand [23][24] | **Competitor and partner** (Claude on Vertex) |
| Sovereign model builders | Maincode (Matilda, own AMD GPUs) [17][18]; Sovereign Australia AI (B200 GPUs at NEXTDC) [19] | **Competitor** for the sovereign narrative |
| NZ AI Strategy (8 Jul 2025) | "Light-touch, principles-based"; focuses on adoption, not development [34] | **Tailwind** |

---

## e. Regulation and data sovereignty

| Rule | Status | Startup implication | Label |
|---|---|---|---|
| Privacy Act tranche 1 (2024 amendments) | Passed Dec-2024. Transparency duties for automated decision-making start around Dec-2026 | AI products that decide about individuals must disclose this | A/M (not re-verified) |
| Privacy Act tranche 2 | Exposure draft 31 Aug 2026; submissions closed 18 Sep 2026. Single "fair and reasonable" test. Small-business exemption (<A$3M) apparently kept. Not yet introduced [33] | Raises the compliance bar for training on and using personal data | F/M |
| My Health Records Act s77 | MHR data must be held and processed in Australia | Health AI startups that touch MHR need in-country processing | A/M |
| IRAP / Hosting Certification Framework | Government workloads need IRAP-assessed and HCF-certified hosting | Government-facing startups favour AWS and Azure, which have long IRAP histories | A/L |
| APRA CPS 230 (from 1 Jul 2025) / CPS 234 | Operational-resilience and third-party-risk rules for regulated entities | Fintech AI vendors to banks need material-service-provider due diligence | A/M |
| TGA AI medical devices | Software-as-medical-device rules apply; the 2025 AI review outcome was not verified | Diagnostic AI (Harrison, Optain) is regulated; scribes like Heidi are probably outside it unless they diagnose | H/L |
| Mandatory AI guardrails | **Dropped** in the Dec-2025 plan [31] | Lower regulatory friction | F/H |
| NZ Privacy Act 2020, Algorithm Charter | Principles-based; the Charter applies to government agencies | Low friction | A/M |

**F/H: where models actually process data** [26][27][28]. This is the most decision-relevant regulatory fact.

- On **Vertex AI**, only three models carry an in-region ML-processing commitment in `australia-southeast1`: Gemini 3.5 Flash, Gemini 2.5 Flash (128k) and text-embedding-004.
  - The newest models do not: the Gemini 4 family (Neon, Hydrogen, Carbon, Argon), Gemini 3.8 Flash and Gemini 2.5 Pro.
  - Gemini 4 Argon *does* have this commitment in the UK and Singapore.
  - **Claude on Vertex has no Australian processing option.** In APAC its only processing locations are Singapore and Taiwan [26].
- **Amazon Bedrock** runs Australia-only cross-region inference between Sydney and Melbourne. It covers Claude Opus 4.6, Sonnet 4.6, Sonnet 4.5 and Haiku 4.5, and Auckland is a source region [27][28].
- Gemini Enterprise does list an Australian in-country multi-region [26].

---

## f. Local competitive dynamics

**AWS** (F/H)
- Committed A$20B for 2025–2029 in Sydney and Melbourne. One report says this includes about A$13.2B committed earlier [22].
- Has a live Auckland region [28] and in-country Claude in Australia [27].

**Microsoft** (A/stale): A$5B for nine data centres, announced in 2023.

**Google**
- Sydney and Melbourne regions.
- An NZ region was announced in Aug-2022 [29]. I found no evidence it has launched (gap).
- Wins with Leonardo.Ai [14] and Canva's use of Veo 3 [15], plus Canva's integration into the Gemini app [16].

**OpenAI:** NEXTDC S7 campus and the VC startup program [20][21].

**Anthropic:** Sydney office [23].

**Neoclouds**
- Firmus: US$2B round with Nvidia [6].
- NEXTDC and Sharon AI [19].
- Maincode [18].
- CDC and Macquarie were not verified.

**Who is winning startups (H/M):**
1. **AWS is the default.** It has the largest local footprint, Activate credits, and the only in-country Claude, which matters because many agent startups build on Claude.
2. **OpenAI wins on mindshare and the VC channel.**
3. **Google wins media and creative workloads** (Leonardo, Canva) and cost-sensitive Flash workloads.
4. **Neoclouds win on sovereign GPU capacity.**

---

## g. Talent and developer ecosystem

- **F/L.** One investor says applied AI talent in Australia costs 50–70% of US rates and stays longer [1].
- **F/M.** Founders are starting younger (1.2 years old at pre-seed) [6]. Investors say AI "lowered the bar to start a business" [1].
- **F/H.** OpenAI plans to train 1.2M workers [20]. Anthropic is hiring a local team [23].
- **H.** Canva and Atlassian alumni form the core pool of AI founders.
- **Gap:** no counts of AI engineers or developers were found.

---

## h. Cross-border

**F**
- Blackbird says about 25% of its portfolio is US-headquartered [39].
- 66% of 2025 deals had at least one international investor, up from 57% in 2024 [1][2]. Founders' top reason for going offshore is "size of investment possible" [1].
- One law firm says about a quarter of its clients took US funding, some of whom re-domiciled [42] (L).
- A flip costs about US$30K and takes 4–6 weeks. The Australian company usually keeps the IP and licenses it to the US parent [41] (stale).

**E/L.** About 30% (range 20–40%) of the top AU/NZ AI startups have a US legal HQ. Method: Blackbird's 25% portfolio share, plus my list (Relevance, Ivo and probably Sphere US-based, out of about 15 scaled names).

**H/M: where they bill.** Flipped companies usually sign cloud contracts through the US parent, so the spend lands in North American billing while engineering stays in Sydney, Melbourne or Auckland. Google's attribution rules (billing country vs. founder origin) could move the AUNZ base materially. Google's internal billing data is needed to confirm this.

---

## i. Google's current position

- **Regions:** Sydney and Melbourne. NZ was announced in 2022, launch unconfirmed [29].
- **Gemini residency:** in-country processing for Flash-tier models only; the frontier tier is not covered (see e) [26].
- **Accelerator:** the 2026 ANZ AI cohort has 14 startups, runs 10 weeks equity-free for Seed–Series A, and sits under the Digital Future Initiative [30].
- **Named customers:**
  - Leonardo.Ai: inference clusters, Vertex AI, and Gemini for prompt expansion [14].
  - Canva: Veo 3 in the product, reportedly via Vertex [15]; Canva design inside Gemini [16].
- **No public, named Gemini, Vertex or TPU customer** was found among Heidi, Harrison, Lorikeet or Relevance.

---

## AUNZ questions

### 1. Fewer startups, higher spend per startup, many US flips

**Fewer (F/H).**
- AU had 390 deals in 2025 (−17%) and record-low quarterly counts in 2026: 64 venture rounds and 31 rounds under A$5M in Q2-26 [2][5].
- Only about 214 AI-in-stack deals and about 25 "AI" sector-label deals took place in 2025 [1].
- NZ had 166 deals and 47 new companies in 2025, including only 7 AI deals in H2 [7][8].

**Higher spend per startup (F/M).**
- AI medians run 20–36% above all-deal medians at Series A and B+ [1].
- 2026 medians are at records [5], and capital is concentrated: the top 10 deals took 93% in Q3-26 [6].
- Heidi (~US$50M ARR, E) is a high-inference clinical workload that runs on every consult [9][10].

**US flips (E/L):** about 30% of top AI startups (see h).

### 2. Vertical strengths and sovereignty

- **Health is the deepest vertical** (Heidi, Harrison, Optain, Eyes of AI). Biotech/Medtech led 2025 deal count [1].
- Other verticals:
  - Design and media: Canva and Leonardo.
  - Customer-experience agents: Lorikeet and Relevance.
  - Legal: Ivo (NZ→US); legaltech funding rose in 2025 [1].
  - Developer tools are small: A$71M in 2025 [1].
- **Sovereignty:** health (My Health Records, state health data rules) and government (IRAP/HCF) need in-country processing. Today that favours Bedrock for Claude and limits Google to Flash-tier Gemini [26][27].

### 3. Boundary with strategic coverage (A, proposal)

**Proposed rule:** a company moves to strategic/enterprise coverage when **any** of these holds:
- revenue/ARR ≥ US$100M;
- annual cloud spend ≥ US$5M across all providers;
- it is publicly listed;
- its HQ is outside AU/NZ (route it to that region's coverage).

| Coverage | Companies |
|---|---|
| **Above the threshold** | Canva (with Leonardo), Atlassian, Xero, SafetyCulture, Employment Hero, Culture Amp, Linktree, Rokt, Immutable (status to verify) |
| **Route to SG** | Airwallex, described as Singapore-based [44] |
| **Borderline: keep in startup coverage with a spend trigger** | Heidi (inference-heavy; could pass US$5M of cloud spend first), Harrison.ai, Halter, Ivo (route to North America if it bills in the US) |
| **Exclude as competitor or partner, not customer** | Firmus |

### 4. Willingness to pay vs the US

**E/L.** Index ≈ 0.7 (range 0.55–0.85).
- AU round sizes are smaller: a Series A of A$15–18.6M is about US$10–13M [1][5].
- Labour costs 50–70% of US rates [1].
- But AU and NZ AI leaders sell into the US and Europe in USD (Heidi in DACH and the US; Ivo's Fortune 500 customers) [9][36]. Their spend per inference is therefore close to US levels once they scale.
- Early-stage spending is credit-driven (OpenAI offers US$15K [20]).

### 5. Google's real differentiation and weakness with AU/NZ founders

**Strengths (F/H)**
- **Media models:** Veo and Gemini already run in AU's top consumer AI stack (Leonardo, Canva) [14][15].
- **Flash-tier in-country processing** [26].
- **TPU and inference-cluster economics** for image and video generation [14].
- **The accelerator program** [30].

**Weaknesses (F/H unless noted)**
- **(i) Residency gap for frontier models.** Gemini 4 models have no ML-processing commitment in Australia, and Claude on Vertex has no Australian region at all. Meanwhile Bedrock offers in-country Claude in Sydney and Melbourne with Auckland as a source region [26][27][28]. This matters because health and government are AU's strongest AI verticals.
- **(ii) The VC channel belongs to OpenAI** (Blackbird, Square Peg, AirTree) [20].
- **(iii) No confirmed NZ region,** while AWS's Auckland region is live [28][29].
- **(iv) H: perceived default.** AWS and Bedrock are the incumbent choice of AU engineering teams, and Google is seen as a model vendor more than a startup cloud.

**H: implication.** Google's fastest wins are likely:
1. ship frontier Gemini, and Claude on Vertex, with AU in-region processing;
2. a VC-partnered credits program;
3. TPU inference offers for media and health-scribe workloads.

---

## Gaps

- **AU Q4-2024 quarterly figures, and the AI capital share for Q2-25, Q3-25, Q4-25 and Q3-26:** not retrieved.
- **NZ AI capital by quarter:** not retrieved. NZGCP also excludes offshore-led rounds.
- **Model and cloud choices for Heidi, Harrison, Lorikeet and Relevance:** none are public.
- **Unverified leads:** Halter's 2026 round; status and funding for Tracksuit, Aider, Marqo, Dovetail, Annalise.ai and Archistar.
- **Google NZ region:** launch status unconfirmed.
- **Regulation:** TGA's AI review outcome, HCF status by provider, and the start date of the tranche-1 automated-decision rules (gov.au unreachable from the sandbox).
- **No source** on seed-to-Series-A failure rates or on billing location after a flip.

---

## Sources

1. Cut Through Venture & Folklore Ventures, *State of Australian Startup Funding 2025* (PDF), https://2025.australianstartupfunding.com/ (published ~2026-02-03)
2. Startup Daily, "AI hides a drop in startup investments in 2025…", https://www.startupdaily.net/topic/venture-capital/ai-hides-a-drop-in-startup-investments-in-2025-as-funding-rose-to-5-1-billion/ (2026-02-03)
3. Capital Brief, "Q1 funding rebounds as AI leads…", https://www.capitalbrief.com/briefing/q1-funding-rebounds-as-ai-leads-and-sovereign-risk-weighs-on-investors-minds-03a37365-bdf7-4f19-98c2-357e0bfc8454/ (2025-04-15, stale)
4. Forbes Australia, "Australian start-up funding rebounds to over $1 billion across Q3", https://www.forbes.com.au/news/investing/australian-start-up-funding-rebounds-to-over-1-billion-across-q3/ (2025-10-15)
5. Forbes Australia, "AI made founding a startup easier than ever – but VC data shows funding is getting harder", https://www.forbes.com.au/news/entrepreneurs/ai-made-founding-a-startup-easier-than-ever-but-vc-data-shows-funding-is-getting-harder/ (2026-07-23)
6. Forbes Australia, "Firmus absorbed 70% Australian startup funding before attempted IPO", https://www.forbes.com.au/news/entrepreneurs/firmus-absorbed-70-startup-funding-before-ipo/ (2026-10-12)
7. B2B News NZ, on the NZGCP/AANZ Young Company Finance Autumn 2026 report, https://b2bnews.co.nz/?p=73884 (2026-04-29)
8. University of Auckland, "Start-ups need more support", https://www.auckland.ac.nz/en/news/2026/05/26/start-ups-need-more-support.html (2026-05-26)
9. HLTH, "Heidi raises $340M…", https://hlth.com/insights/news/heidi-raises-340m-to-expand-clinical-ai-into-supervised-agentic-workflows (2026-09-23)
10. Sacra, Heidi Health profile (ARR estimate as of Mar-2026), https://sacra.com/c/heidi-health/ (accessed 2026-12-04; publication date not shown)
11. TechCrunch, "Harrison.ai scores $112M Series C", https://techcrunch.com/2025/02/11/australian-healthtech-startup-harrison-ai-scores-112m-series-c (2025-02-11, stale)
12. PR Newswire, "Lorikeet raises US$35M Series A", https://www.prnewswire.com/apac/news-releases/lorikeet-raises-35-million-usd-series-a-to-deliver-ai-powered-universal-customer-concierges-able-to-solve-real-challenges-not-just-chatbots-302522834.html (2025-08-06)
13. TechCrunch, "Relevance AI raises $24M Series B", https://techcrunch.com/2025/05/06/relevance-ai-raises-24m-series-b-to-help-anyone-build-teams-of-ai-agents/ (2025-05-06, stale)
14. Google Cloud Press Corner, "Leonardo.AI Selects Google Cloud…", https://www.googlecloudpresscorner.com/2025-01-13-Leonardo-AI-Selects-Google-Cloud-to-Scale-AI-Image-Generation-Amid-Booming-User-Growth (2025-01-13, stale)
15. Tom's Guide, "Google's Veo 3 video model is now live in Canva", https://www.tomsguide.com/ai/googles-veo-3-video-model-is-now-live-in-canva-heres-how-to-try-it (2025; exact date not verified)
16. Fast Company, "Canva Gemini integration", https://www.fastcompany.com/91545081/canva-gemini-integration (2026; exact date not verified, page returned 403)
17. ACS Information Age, "Maincode debuts Matilda AI after ditching 'sovereign' label", https://ia.acs.org.au/article/2025/maincode-debuts-matilda-ai-after-ditching--sovereign--label.html (2025)
18. iTWire, "Maincode announces $30 million investment… powered by AMD", https://itwire.com/business-it-news/data/maincode-announces-$30-million-investment-to-build-australia's-most-advanced-ai-factory,-powered-by-amd.html (2025; exact date not verified)
19. Business News Australia, "Sovereign Australia AI… secures $10m copyright fund", https://www.businessnewsaustralia.com/articles/sovereign-australia-ai-copyright-fund-to-train-models.html (2025–26; date not verified)
20. OpenAI, "OpenAI for Australia", https://openai.com/global-affairs/openai-for-australia/ (2025-12-04)
21. iTnews, "NEXTDC to build AI campus and GPU supercluster in Sydney", https://www.itnews.com.au/news/nextdc-to-build-ai-campus-and-gpu-supercluster-in-sydney-622380 (2025-12-08)
22. iTnews, "AWS to expand data centres in Sydney and Melbourne", https://www.itnews.com.au/news/aws-to-expand-data-centres-in-sydney-and-melbourne-617878 (2025-06-16)
23. Anthropic, "Sydney: our fourth office in Asia-Pacific", https://www.anthropic.com/news/sydney-fourth-office-asia-pacific (2026-03-10)
24. Anthropic, "Theo Hourmouzis, General Manager ANZ", https://www.anthropic.com/news/theo-hourmouzis-general-manager-australia-new-zealand (2026-04-27)
25. Claude, "Regional compliance", https://claude.com/regional-compliance (accessed 2026-12-04; undated)
26. Google Cloud docs, Vertex AI data residency (ML-processing tables), https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency (last updated 2026-12-04); and Gemini Enterprise locations, https://docs.cloud.google.com/gemini/enterprise/docs/locations (accessed 2026-12-04)
27. AWS ML Blog, "Amazon Bedrock cross-Region inference for Claude Sonnet 4.5 and Haiku 4.5 in Japan and Australia", https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-cross-region-inference-for-claude-sonnet-4-5-and-haiku-4-5-in-japan-and-australia (~2025-10-31)
28. AWS ML Blog, "Run generative AI inference with Amazon Bedrock in Asia Pacific (New Zealand)", https://aws.amazon.com/blogs/machine-learning/run-generative-ai-inference-with-amazon-bedrock-in-asia-pacific-new-zealand/ (2026; date not verified)
29. Google Cloud Press Corner, "Google Cloud Announces First Cloud Region in New Zealand", https://www.googlecloudpresscorner.com/2022-08-09-Google-Cloud-Announces-First-Cloud-Region-in-New-Zealand (2022-08-09, stale)
30. Google Australia blog, "Google for Startups Accelerator: our 2026 Australia & New Zealand AI cohort", https://blog.google/intl/en-au/company-news/google-for-startups-accelerator-introducing-our-2026-australia-new-zealand-ai-cohort/ (2026-08-31)
31. MinterEllison, "Australia introduces a National AI Plan: four things leaders need to know", https://www.minterellison.com/insights/2025/12/australia-introduces-a-national-ai-plan-four-things-leaders-need-to-know (2025-12-03)
32. University of Sydney, "Australia's National AI Plan released: experts respond", https://www.sydney.edu.au/news-opinion/news/2025/12/02/australias-national-ai-plan-released-experts-respond.html (2025-12-02)
33. HSF Kramer, "The draft tranche 2 Privacy Act reforms", https://www.hsfkramer.com/en_US/insights/2026-09/the-draft-tranche-2-privacy-act-reforms-whats-there-whats-new-and-whats-missing (2026-09)
34. RNZ, "Government unveils its first-ever national AI strategy", https://www.rnz.co.nz/news/top/566320/government-unveils-its-first-ever-national-artificial-intelligence-strategy (2025-07-08)
35. NBR, "Soul Machines owes $19.5m in receivership", https://www.nbr.co.nz/tech/soul-machines-owes-19-5m-in-receivership (2026-02; receivers appointed 2026-02-05 per CB Insights)
36. Forbes Australia, "AI contract review firm Ivo raises $82m Series B", https://www.forbes.com.au/news/entrepreneurs/ai-contract-review-firm-ivo-raises-82m-series-b/ (2026-01-21)
37. AdNews, "Ideally raises $13.4 million", https://www.adnews.com.au/news/ideally-raises-13-4-million (2026-04)
38. Crowdfund Insider, "NZ AI startup Sterling raises NZ$3.8m in Blackbird-led round", https://www.crowdfundinsider.com/2026/08/297583-new-zealand-ai-startup-sterling-raises-nz3-8m-in-blackbird-led-round/ (2026-08)
39. Dealroom, "Blackbird closes record $1.05B sixth fund, grows cautious on AI", https://dealroom.co/news/145227-blackbird-closes-record-1-05b-sixth-fund-grows-cautious-on-ai/ (2026-08-16)
40. Forbes Australia, "Square Peg raises over $1 billion for new funds amid AI bonanza", https://www.forbes.com.au/news/investing/square-peg-raises-over-1-billion-for-new-funds-amid-ai-bonanza/ (2026-10-08)
41. AirTree, "Aussie startups: the Delaware flip-up", https://airtree.vc/open-source-vc/aussie-startups-delaware-flip-up (last reviewed 2024-05-20, stale)
42. Startup Daily, comment from a Viridian Lawyers partner on US funding and re-domiciling, https://www.startupdaily.net/?p=140711 (date not verified; from search snippet only)
43. Dealroom, Australia deep-dive, https://dealroom.co/deep-dives/australia/ (~2026-10; from search snippet only)
44. Business News Australia, "Singapore-based Airwallex props up Australian startup data in Q2 as deal count falls…", https://www.businessnewsaustralia.com/articles/airwallex-props-up-australian-startup-data-in-q2-as-deal-count-falls.html (date not verified; page is bot-protected, headline only)
