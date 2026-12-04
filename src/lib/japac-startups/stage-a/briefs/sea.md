# Southeast Asia — Stage A market brief (SG, ID, VN, PH, TH, MY)

As of 2026-12-04 · Independent analysis from public sources · Not Google data · Labels: FACT (sourced), ESTIMATE (derived), HYPOTHESIS (to test), ASSUMPTION (adjustable judgement), RECOMMENDATION; confidence H/M/L. **stale** = published before 2025-06-04. Evidence: analyst files sea-a (SG, ID, MY) and sea-b (VN, PH, TH) [1][2]. Southeast Asia (SEA) is six markets; data outside SG is **thin**, and any grouping is flagged. US$. JAPAC = Japan and Asia Pacific, Japan excluded. FY = fiscal year; "exit" = December run rate.

## Bottom line

- **Singapore is the SEA AI startup market; the other five are mainly demand and billing stories.** Singapore-based companies took ~90% of SEA startup funding in the first nine months of 2026 (9M-2026) [FACT·M] [3]. About 65% (50–80%) of SEA startup AI cloud spend bills to Singapore entities [ESTIMATE·L] [1].
- **China-founded companies booked in Singapore distort the headlines.** Removing Kling alone cuts SEA native-AI funding for January–July 2026 from $4.1B to ~$1.3B [FACT·M] [4]. The model keeps them out of Singapore: China-founded firms sit in the Greater China (GCR) "going global" layer, where Manus is a named account [FACT·H] [5].
- **Google's generative-AI footprint stops at Singapore.** Only Singapore serves Gemini in-region. Jakarta has only G4 graphics processors (GPUs), Bangkok serves no Gemini, and MY, VN and PH have no Google region. SEA has no public zone for TPUs, Google's AI chips [FACT·H] [6][7][8]. AWS has regions in four of the six countries [FACT·H] [9].
- **Sovereign AI is moving to NVIDIA and Alibaba.** AI Singapore's SEA-LION v5 flagship runs on Alibaba's Qwen; next-generation Sahabat-AI, ILMU and Viettel's models use NVIDIA [FACT·M] [10][11][12][13]. Where Gemini leads on SEA languages, its margin is under a point [FACT·H] [14].
- **Outside Singapore, startup-only pools are small.** Vietnamese AI startups spend ~$20–33M a year on cloud across all providers [ESTIMATE·L] [2]. Philippine voice-AI inference could reach $50–500M a year by FY2029 [ESTIMATE·L], but business process outsourcing (BPO) headquarters and US vendors would pay most of it [HYPOTHESIS·M] [2].
- **The model gives SEA $114M / $270M / $640M at FY2029 exit (conservative / base / aggressive), ~30% of the $910M JAPAC base** [ESTIMATE·L] [15]. A placeholder split of today's book drives 83–98% of each country's base figure [ESTIMATE·L]. [RECOMMENDATION] Replace the placeholder with actual figures first. Then run SEA as one pool booked through Singapore, with country tags and small pods.

## Market-by-market snapshot

| Country | AI funding signal | Funded AI startups, 24 months (seed/A/B/C+) | Willingness to pay vs US = 1 | Google infra in country | Biggest competitor signal | Data quality |
|---|---|---|---|---|---|---|
| SG | ~90% of SEA startup funding [FACT·M]; ex-megadeals ≈$0.2–1.15B a quarter [ESTIMATE·L] | ~135 (70/40/15/10) [ESTIMATE·L] | 0.9 (0.75–1.0) [ASSUMPTION·L] | A2/A3/A4 GPUs; in-region Gemini [FACT·H] | OpenAI, Anthropic, Mistral sell direct [FACT·M] | Medium; trackers differ 2–3× |
| ID | Native-AI $6M (Tracxn); ~$11M disclosed rounds 2025–26 [FACT·M] | ~12 (8/3/1/0) [ESTIMATE·L] | 0.22 (0.10–0.25) [ESTIMATE·M] | Jakarta; G4 only; no Gemini [FACT·H] | Indosat–NVIDIA sovereign cloud [FACT·M] | **Thin** |
| VN | $130M, 23 deals (2025) [FACT·H] | ~38 (30/7/1/0) [ESTIMATE·L] | 0.2 (0.1–0.4) [ESTIMATE·L] | None [FACT·H] | FPT, Viettel GPU clouds; AI Law [FACT·H] | **Thin**; annual only |
| PH | No AI series; all startups ~$120M (2025) [FACT·M] | ~12 (10/2/0/0) [ESTIMATE·L] | 0.15 (0.07–0.3) [ESTIMATE·L] | None [FACT·H] | OpenAI via Thinking Machines [FACT·H] | **Very thin** |
| TH | Amity $100M+ Series D [FACT·H]; no AI series | ~14 (10/3/0/1) [ESTIMATE·L] | 0.25 (0.1–0.4) [ESTIMATE·L] | Bangkok; no Gemini [FACT·M] | AWS region; ThaiLLM; GPU clouds [FACT·H] | **Thin** |
| MY | Native-AI $8M (Tracxn); respond.io $62.5M [FACT·M] | ~10 (6/3/1/0) [ESTIMATE·L] | 0.25 (0.15–0.35) [ASSUMPTION·L] | No region [FACT·H] | AWS, Azure regions; YTL on NVIDIA [FACT·M] | **Thin**; hardware-heavy |

Sources: [3][16][17][18][19][20][21][6][7][22][11][13][23][12]. Counts and willingness-to-pay (WTP) indices are analyst estimates [1][2]; VN, PH and TH WTP rest on SEA-wide data, so they are grouped.

## a. AI startup formation and funding

Trackers disagree by 2–3× [FACT·M] [4][24]. Tracxn counts SEA native-AI funding at $869M (2024), $2.0B (2025) and $4.1B (January–July 2026) [FACT·M] [4]. e-Conomy SEA 2026 says AI companies took 80% of private funding value in H1-2026 (first half), up from 30% in H2-2024 [FACT·M] [24].

| Singapore AI funding | With Kling, MiniMax, Manus | Without | Label |
|---|---|---|---|
| SEA native-AI, Jan–Jul 2026 | $4.1B | ~$1.3B (Kling removed) | FACT·M [4] |
| October 2026, SG | $3,660M | ~$703M (Kling removed); ~$180M (Kling and Manus removed) | FACT·M; ESTIMATE·L [25] |
| Per quarter: Q4-24–Q2-25 / H2-25 / H1-26 | — | ≈$0.5B (0.4–0.6) / $0.45B / $1.15B (0.9–1.3) | ESTIMATE·L [1] |
| Q3-2026 / Q4-2026 to date | ≥$2.8B / ≈$3.65B | not separable / ≈$0.2B (0.16–0.7) | ESTIMATE·L |

Method: tracker totals × Singapore share 0.85–0.92, spread evenly. Kling appears twice ($2.8B in July, $2.98B in October) [FACT·M] [4][25]; it may be one round [HYPOTHESIS·M].

Below the megadeals sits a thin base of $1–20M rounds (Agnes AI, Graas, Ailytics) [FACT·M] [26][27][25]. Early capital is scarce: SEA seed rounds raised $270M in 9M-2026 [FACT·M] [3], and one SEA fund reached a final close in H1-2026 ($8M), against 36 funds and $5B in 2022 [FACT·M] [28].

- **ID:** disclosed AI rounds total ~$11M: Elevarm and Ringkas (early 2025, **stale** items) and SPUN (2026) [FACT·M] [17]. Indonesian founders with Singapore holding companies count in Singapore [HYPOTHESIS·M] [1].
- **MY:** two of three 2026 AI rounds were chip companies (GreatAsic, nanoSkunkWorkX) [FACT·M] [21]; only ~20% of funded AI startups are AI-native [ESTIMATE·L] [1].
- **VN:** AI funding grew from $10M (2023) to $130M (2025) [FACT·H] [18], but wider digital funding fell to ~$0.1B in H1-2026 [FACT·M] [29].
- **PH:** Kickstart, telco Globe's venture arm, backs foreign rather than local AI firms [FACT·M] [30][31].
- **TH:** Amity's Series D (March 2026, led by Singapore's EDBI, extended by Krungsri Finnovate) is the only large documented round [FACT·H] [20][32].

## b. Top AI startups (leads)

**These names are leads to qualify, not facts about spend or vendors.** A model or cloud appears only where the research documents it. No startup in the six markets publicly documents production use of Gemini; programme membership is the closest evidence [FACT·M] [1][2]. Rows are [FACT·M] unless marked.

| Company | Country | Latest round | Scale signal | Documented model or cloud |
|---|---|---|---|---|
| Agnes AI | SG | $10M A, Feb-26 | ~$20M annual recurring revenue (ARR), company claim | Own Agnes-1.5 models [26] |
| Dyna.AI | SG | 8-figure A, Mar-26 | Bank customers | — [33] |
| Graas; Ailytics | SG | $17M B; $7.4M A | — | — [27][25] |
| Google for Startups (GfS) cohort, 19 SG names | SG | Seed–B | — | Google credits; production use unconfirmed [34] |
| Kata.ai | ID | >$20M total [FACT·L] | — | — [35] |
| Majoo, Dash Electric | ID | GfS cohort | — | Google credits; production use unconfirmed [34] |
| respond.io | MY | $62.5M B, Jun-26 | ARR >$10M likely [HYPOTHESIS·L] | — [21] |
| AI Hay | VN | $10M A, Jul-25 | 100M+ queries a month | Own engine; Amazon startup programme 2024, not confirmed as main cloud (**stale**) [36][37] |
| Drylab | VN founders; SG/US | $3M seed, Oct-26 | — | Can deploy on customer infrastructure [38] |
| Thinking Machines | PH | Temus strategic investment, Aug-26 | — | OpenAI Advanced Partner [FACT·H] [23][39] |
| Amity | TH | $100M+ D, 2026 | >$100M revenue, mostly Europe [FACT·H] | Own models; no cloud named [20] |
| Siam Digital Lending | TH | $7.8M A, Apr-26 | — | — [40] |
| Finnomena, Bitazza, Skooldio | TH | Scale-ups | — | Google PanyaThAI programme members; production use unconfirmed [FACT·H] [41] |

"—" = not documented. Not startups: VNG's Zalo AI built its own KiLM model, and VNG runs a GPU cloud in Bangkok (**stale**) [FACT·M] [42]; SCB 10X built Typhoon 2.1 on Google's Gemma 3 [FACT·M] [43]; Kasikornbank's KBTG is quoted as a Google Bangkok region customer [FACT·H] [41].

**China-founded, Singapore-headquartered — counted in GCR "going global" (CN-GG), not Singapore:**

| Company | Evidence |
|---|---|
| Manus | $125M run rate (Dec-25); Meta deal blocked by Chinese regulators (Apr-26); independent since Aug-26; $500M round reported Oct-26; relied on US models; cloud undocumented [FACT·M] [44][45][25] |
| Kling AI | $2.8B Series D (Tracxn); Singapore domicile unverified [FACT·M]; compute likely captive [HYPOTHESIS·L] [4] |
| MiniMax | $1.2B round (Tracxn); Singapore classification unverified [FACT·M] [4] |

## c. VC landscape

| Country | Venture capital (VC) firms with documented AI deals, last 12–24 months |
|---|---|
| SG-based | Vertex Ventures SEA & India, Openspace, Tin Men, LemmaTree, Lion X, Antler; new: Sitara, a $100M vertical-AI fund ($40M first close) [FACT·M] [21][27][25][33][46][28] |
| ID | East Ventures, Genesia, Intudo, Kadan, Flourish [FACT·M] [17] |
| MY | Camber Partners, Vertex, Tin Men, Gobi — mostly chip deals [FACT·M] [21] |
| VN | Do Ventures, Argor, Square Peg, AVV, Qualcomm, TVS; Vertex, Monk's Hill, Antler [FACT·M] [18][36][47][38][48] |
| PH | Kickstart, Temus [FACT·M] [30][39] |
| TH | EDBI, Krungsri Finnovate; Beacon VC (all three 2026 deals non-Thai) [FACT·M] [20][32][49] |

No in-scope VC shows a public tie to AWS, Azure, OpenAI, Anthropic or Google, though 17 could not be checked [FACT·M] [1]. Thai and Philippine corporate VCs back offshore firms more than local AI startups [HYPOTHESIS·M].

## d. Government and sovereign AI

| Country | Programme | Model stack | Read for Google |
|---|---|---|---|
| SG | Budget 2026: national AI missions; AI tax deduction; +S$1B startup equity [FACT·H] [50] | **SEA-LION v5 flagship on Qwen 3.5 397B; only edge model on Gemma 4** (v4 was Gemma 3) [FACT·H] [10][51] | Partner channel weakening [HYPOTHESIS·M]; Anthropic signed a government AI-safety pact [FACT·M] [22] |
| ID | Indosat–NVIDIA "AI Grid" [FACT·M]; Danantara–Telkom–PLN AI data-centre hub agreement [FACT·M]; Sovereign AI Fund 2027–29 [FACT·L] [11][52][53] | **Next Sahabat-AI on NVIDIA Nemotron** [FACT·M] | Competitor for residency-bound work; hub and fund possible partners [HYPOTHESIS·M] |
| MY | YTL AI Cloud hosts ILMU, "100% data residency"; Johor 1,110 megawatts (MW) live, 0.7% vacancy [FACT·M] [12][54] | **ILMU built with NVIDIA** [FACT·M] | Competitor or co-sell partner [HYPOTHESIS·M] |
| VN | **AI Law (in force 1-Mar-26): "important" AI in essential sectors must run on national AI infrastructure** [FACT·H] [55] | Viettel fine-tunes NVIDIA Nemotron; G42–FPT consortium has up to $1B of consumption commitments [FACT·H] [13][56] | Headwind; partner via Viettel or FPT [HYPOTHESIS·M] |
| TH | **Data-centre wave:** THB 728B of 2025 applications; TikTok THB 842B (~$25B) approved May-26 [FACT·H] [57][58] | State ThaiLLM [FACT·H]; Typhoon on Gemma [FACT·M] [59][43] | Gemma is a live channel [HYPOTHESIS·M] |
| PH | AI roadmap (2024, **stale**); national AI compute centre from 2026 [FACT·M] [60][61] | None documented | Neutral [HYPOTHESIS·L] |

## e. Regulation and data residency

**Google's product footprint binds before the law does** [HYPOTHESIS·M]. Vertex AI serves Gemini and partner models in SEA only from Singapore [FACT·H] [7]. A buyer that must keep inference in ID, TH, MY or VN cannot use Gemini there; Gemma on local GPUs is Google's only option [HYPOTHESIS·M].

- **SG:** the Monetary Authority of Singapore (MAS) AI guidelines take effect in Oct-2027 and keep banks accountable for third-party AI [FACT·H] [62]. Startups selling to banks will need vendor assurance documents [HYPOTHESIS·M]. The agentic AI framework is guidance [FACT·H] [63].
- **ID:** Government Regulation (GR) 33/2026 implements the data protection law; cross-border rules await an authority not yet confirmed [FACT·M] [64]. GR 71/2019 makes public-scope systems localise data [ASSUMPTION·M]. Financial Services Authority (OJK) AI rules: **not researched**.
- **MY:** cross-border transfers now follow a risk-based test [FACT·M] [65]. The draft AI Governance Bill covers AI "regardless of where hosted" [FACT·M] [66]. Bank Negara Malaysia (BNM) rules: **not researched**.
- **VN:** the data protection law (Jan-2026) requires a filed cross-border impact assessment; fines reach 5% of revenue [FACT·H] [67]. High-risk AI providers need a local presence; finance, health and education have until Sep-2027 [FACT·H] [68].
- **TH:** Bank of Thailand (BoT) AI guidelines cover third-party AI [FACT·H] [69]. A draft AI Act is expected to pass within 6–24 months [FACT·M] [70].
- **PH:** no AI law; a House bill would create an AI Commission [FACT·H] [71].

## f. Competitive dynamics

- **Infrastructure:** AWS has three-zone regions in SG, ID, MY and TH [FACT·H] [9]. Microsoft opened ID and MY regions in May-2025 [FACT·H; sources **stale**] [72][73].
- **Model vendors sell direct:** OpenAI (since 2024), Anthropic (Oct-2026) and Mistral (Nov-2026) have Singapore offices [FACT·M] [22]. Thinking Machines sells OpenAI in PH, SG and TH [FACT·H] [23].
- **NVIDIA-backed GPU clouds** (Lintasarta, YTL, FPT, Viettel, VNG, True IDC, GSA) compete for startup spend [FACT·M] [13][57].
- **Language:** on AI Singapore's SEA-HELM leaderboard, Gemini leads Indonesian, Malay and Thai and ties Vietnamese; GPT-6 leads Tagalog. Open models trail by about 1.5–3 points [FACT·H] [14]. Price, residency and local ecosystems will decide [HYPOTHESIS·M].
- **Price:** consumer apps such as Dola, Kimi and Doubao price tokens 3–3.5× below model platforms [FACT·M] [74].
- **Default:** AWS is the startup default; Google wins on Gemini and credits [HYPOTHESIS·L]. No market-share data exists [FACT·M].

## g. Talent and developers

| Country | Signal | Label |
|---|---|---|
| SG | 70% of workers use generative AI; developer count not found | FACT·M [24] |
| ID | 6.34M GitHub developers, 7th worldwide | FACT·H [75] |
| VN | 530–600K software engineers; AI engineers earn ~1.5× peers | FACT·L; FACT·M [76][77] |
| PH | 1.68M contact-centre and back-office workers; daily AI use 14%, lowest in SEA | FACT·H [78][61] |
| TH | 110,000+ Google Cloud labs by Thai developers, >70% AI-focused | FACT·H [41] |
| MY | No count found | Gap |

## h. Cross-border and billing

- **~65% (50–80%) of SEA startup AI cloud spend bills to Singapore entities** [ESTIMATE·L] [1]. Method: Singapore has ~73% of SEA AI startups [FACT·L] [79][80] and 90–92% of funding value [FACT·M] [3][81]; weight to value, take 15–25 points off for local billing in ID, VN and TH, and exclude Kling and MiniMax.
- **ID:** 40–60% bills through Singapore holding companies [HYPOTHESIS·L]. **VN:** export startups such as Drylab operate from SG or the US [FACT·M] [38], so some spend bills offshore [HYPOTHESIS·M]. **TH:** Amity's R&D hub is in Singapore [FACT·H] [20], so some compute may bill there [HYPOTHESIS·L].
- **PH:** BPO voice AI bills to BPO headquarters and US clients [HYPOTHESIS·M]. Buyers are 65–70% North American; third parties deliver 75–80% of work [FACT·H] [78].
- [RECOMMENDATION] Tag each account with billing and primary-market country. Book one SEA target through Singapore. Share CN-GG credit with GCR. Credit PH voice AI to the BPO headquarters' team, with PH influence credit.

## i. Google's current position

| Country | Infrastructure | Programmes and anchors |
|---|---|---|
| SG | A2/A3/A4 GPUs; in-region Gemini [FACT·H] [6] | GfS Accelerator SEA 2026: 25 startups, up to $350K credits; 19 of 24 named are SG [FACT·H] [34] |
| ID | Jakarta, G4 only [FACT·H] | 2 cohort places; Google AI Plus at Rp75,000 [FACT·H] [34][82] |
| MY | None; region announced 2024 (**stale**) [FACT·H] [83] | 0 cohort places [FACT·H] [34] |
| VN | None [FACT·H] | 2 cohort places; highest SEA share of study-related Gemini prompts (17%) [FACT·H] [34][74] |
| PH | None [FACT·H] | 0 places; support-related Gemini prompts ~3× SEA average [FACT·H] [61] |
| TH | Bangkok since Jan-2026; no Gemini [FACT·M] [41][7] | 0 places; 15 PanyaThAI members; KBTG [FACT·H]; Typhoon on Gemma [FACT·M] [34][41][43] |

## SEA questions

Questions from sea-a and sea-b; overlaps merged. Singapore's billing share (sea-a Q1) is answered in section h.

**Does Indonesia justify dedicated coverage? (sea-a Q2)** Talent is deep (6.34M developers), and Indonesia was the first SEA market for ChatGPT Go and Google AI Plus [FACT·M] [75][84]. But local AI startup formation is thin: $6M of native-AI funding and 2 of 24 accelerator places [FACT·M] [16][34]. [RECOMMENDATION] No VC-led startup team; instead, a small pod for digital natives, self-serve developer sign-up with rupiah payment, telco and sovereign partners, and shadow credit for Indonesian founders billed in Singapore.

**Malaysia's data-centre buildout (sea-a Q3).** Johor has 1,110 MW live at 0.7% vacancy, versus 4.9% in Singapore [FACT·M] [54], but Google has no Malaysian region [FACT·H] [6]. [RECOMMENDATION] Bring the announced region live with GPUs and in-country Gemini, then offer it to Singapore-billed startups and co-sell through YTL. Malaysian startup spend stays small [ESTIMATE·L] [1].

**What replaces thin VC money? (sea-a Q4, sea-b Q4)** Government-backed accelerators, high-volume investors such as Antler, corporate model labs (SCB 10X, KBTG, FPT, Indosat) and developer programmes; Thailand's 110,000+ labs are the strongest signal [FACT·M] [85][46][59][41]. [RECOMMENDATION] Run labs, then credits, then a partner-led software vendor pipeline; widen accelerator intake beyond Singapore.

**Startup or digital native? (sea-a Q5)** [ASSUMPTION·M] A strategic account is listed, majority-owned by a listed or strategic group, has revenue or ARR ≥US$100M, or was valued ≥US$1.5B and founded before 2020. Grab, Sea, GoTo, VNG, Manus and Amity cross the line [ASSUMPTION·M] [1][2][5].

**Willingness to pay (sea-a Q6, sea-b Q5).** Indonesia's Rp75,000 (~$4.50) tier is ~0.22× the US Plus price [FACT·H] [84]. Only 1–2% of people in SEA pay for generative AI, against 3% of US households [FACT·H] [74]. Application programming interface (API) prices are global, so low WTP shows up as volume, not price [ASSUMPTION·M].

**Language (sea-a Q7, sea-b Q6).** Where Gemini leads, the margin is under a point, about the size of the confidence intervals; the cheap Flash-Lite tier scores 73–79.5 [FACT·H] [14]. Quality helps win trials but will not lock in buyers [HYPOTHESIS·M].

**Vietnam coverage (sea-b Q1).** 65% of workers use generative AI, 80% of it in Vietnamese [FACT·H] [29]. But $130M raised × 15–25% on infrastructure gives startup spend of only ~$20–33M a year [ESTIMATE·L] [18]. [RECOMMENDATION] Partly justified: cover digital natives, export startups and partners (FPT, Viettel) as one pool, not with a stand-alone startup team.

**Philippine BPO and voice AI (sea-b Q2).** 1.68M staff [FACT·H] × 50% voice × 60,000 minutes × 10–25% AI-handled × $0.01–0.04 a minute ≈ $50–500M a year by FY2029 [ESTIMATE·L; multipliers ASSUMPTION·L] [78]. The research found no funded local voice-AI startup [FACT·M] [2]. [RECOMMENDATION] Sell through BPO majors' global accounts.

**Thailand's data-centre buildout (sea-b Q3).** Digital investment applications reached THB 1.1T in H1-2026 [FACT·H] [86]. In-country bank inference under BoT rules is blocked while Bangkok serves no Gemini [FACT·M] [7]. [RECOMMENDATION] Ask product for Bangkok Gemini serving; meanwhile build on Gemma models (Typhoon) and Amity, before local GPU clouds lock in startups [HYPOTHESIS·M].

## What the model assumes for SEA

Base value; conservative–aggressive range in brackets where different [5].

| Parameter | SG | ID | VN | PH | TH | MY | Label |
|---|---|---|---|---|---|---|---|
| Share of today's $200M book (%) | 22 | 4 | 2 | 1 | 2 | 2 | Placeholder for internal input [ASSUMPTION·L] |
| Price level vs US | 0.9 (0.75–1.0) | 0.25 (0.2–0.35) | 0.25 (0.2–0.35) | 0.15 (0.1–0.25) | 0.25 (0.15–0.4) | 0.3 (0.2–0.4) | ESTIMATE·L (ID ·M); SG, MY ASSUMPTION·L |
| Seed–A funded, 24 months | 110 (85–140) | 11 (5–21) | 37 (30–44) | 12 (7–17) | 13 (8–18) | 9 (4–17) | ESTIMATE·L |
| New seed–A a year | 55 (42–70) | 6 (3–10) | 19 (15–24) | 6 (3.5–8.5) | 6.5 (4–9) | 4.5 (2–8) | ESTIMATE·L |
| Series B–D funded, 24 months | 25 (16–37) | 1 (0.5–3) | 1 (0.5–3) | 0.5 (0–1) | 1 (1–2) | 1 (1–3) | ESTIMATE·L |
| New Series B–D a year | 12 (8–18) | 0.5 (0.25–1.5) | 0.5 (0.3–1.5) | 0.25 (0–0.5) | 0.5 (0.3–1) | 0.5 (0.5–1.5) | ESTIMATE·L |
| Formation growth, %/yr | 5 | 5 | 20 (10–30) | 5 | 5 | 5 | ASSUMPTION·L; VN ESTIMATE·L |
| Eligible share of demand | 1.0 | 0.95 | 0.85 | 1.0 | 0.9 | 1.0 | ASSUMPTION·L–M; VN, TH ESTIMATE·L |
| Win-rate modifier | 1.0 | 0.9 | 0.7 | 0.9 | 1.0 | 0.8 | ESTIMATE·L |
| Coverage modifier | 1.0 | 0.7 | 0.5 | 0.5 | 0.7 | 0.6 | ASSUMPTION·L |
| Local-language traffic share | 0.15 | 0.5 | 0.8 | 0.21 | 0.78 | 0.3 | VN, PH, TH FACT·H; rest ASSUMPTION·L |
| Tokens vs English | 1.15 | 1.15 | 1.37 | 1.83 | 1.61 | 1.22 | FACT·M; SG blend ESTIMATE·M |
| Billed outside JAPAC (%) | 20 | 10 | 15 | 20 | 5 | 10 | ASSUMPTION·L |
| …engineering in country (%) | 50 | 80 | 90 | 80 | 80 | 70 | ASSUMPTION·L |
| Named accounts, FY2029 base ($M) | Agnes 1.25; Dyna.AI 0.31 | Kata.ai 0.25 | AI Hay 0.40 | — | Amity 1.31 | respond.io 0.60 | ESTIMATE·L |

GCR-only parameters are zero for all six [ASSUMPTION·H].

**Model result:** run rate, US$M, billing-country attribution; the last column is the FY2029 change under founder-origin attribution [ESTIMATE·L] [15].

| Country | Exit FY2026 (placeholder) | FY2029 cons | FY2029 base | FY2029 aggr | Founder-origin delta (cons / base / aggr) |
|---|---|---|---|---|---|
| SG | 44 | 76.5 | 187.8 | 476.1 | +0.2 / +4.6 / +41.1 |
| ID | 8 | 13.5 | 29.0 | 54.7 | 0 / 0 / +0.5 |
| VN | 4 | 6.8 | 15.1 | 30.8 | 0 / 0 / +0.7 |
| PH | 2 | 3.4 | 7.2 | 13.7 | 0 / 0 / +0.4 |
| TH | 4 | 7.1 | 16.0 | 33.9 | 0 / 0 / +0.3 |
| MY | 4 | 6.8 | 15.1 | 30.4 | 0 / 0 / +0.4 |
| **SEA-6** | **66** | **114.0** | **270.1** | **639.7** | **+0.2 / +4.7 / +43.3** |

What drives it [ESTIMATE·L; cohort re-run of the model] [87]: in the base case, growth of the existing book supplies ~83% of Singapore's FY2029 figure and 89–98% of each other country's; new customers and displacement add ~$32M in Singapore and under $2M elsewhere. New-customer pools count only the share billed in JAPAC; the rest shows up only under founder-origin attribution. Only Singapore has enough funded startups at a high enough price level for new logos to matter: its scaleups reach ~$122M in the aggressive case. Founder-origin attribution adds ~$5M in the base case and ~$43M in the aggressive case, almost all in Singapore; China-founded Singapore companies stay in CN-GG under both rules.

## Thin data and gaps

- **Thin outside Singapore** [FACT·M]: no country has quarterly AI funding; only Vietnam has an annual series.
- **Conflicting figures** [FACT·M]: sea-a reads e-Conomy's H1-2026 number as 80% of $3.2B; sea-b reads $3.2B as AI funding itself [24][74]. Tracxn puts native-AI funding (period unclear) at $19M for Vietnam, against Do Ventures' $130M for 2025, and $6M for Indonesia, below ~$11M of disclosed rounds [16][18][17]. TNGlobal reports October 2026 as both $3.68B and $656.5M [25][88].
- **Method gaps** [ESTIMATE·L]: Vietnam's counts are top-down, Indonesia's and Malaysia's bottom-up, which may inflate Vietnam relative to Indonesia. Model price levels for ID, VN and MY sit above research central values; ID's aggressive 0.35 is outside the research range (0.10–0.25).
- **No customer evidence** [FACT·M]: no startup documents its production cloud; ARR is public only for Manus, Agnes AI and Amity.
- **Not researched:** OJK and BNM AI rules; Vietnam's Decree 53; Microsoft Thailand; SG and MY developer counts; Kling's domicile; MiniMax's classification; respond.io's HQ. The accelerator page shows 24 of 25 names, and the country tallies sum to 23 [FACT·M] [34].
- **Placeholder baseline** [ASSUMPTION·L]: the FY2026 split is not Google data but drives most of the result.

## Sources

1. Stage A research file sea-a (Singapore, Indonesia, Malaysia): sea-a.md and sea-a.json. This analysis. src/lib/japac-startups/research/sea-a.md. 2026-12-04
2. Stage A research file sea-b (Vietnam, Philippines, Thailand): sea-b.md and sea-b.json. This analysis. src/lib/japac-startups/research/sea-b.md. 2026-12-04
3. EP-205: Southeast Asia's tech funding (Tracxn 9M-2026 data). Hyphen Partners. https://hyphenpartners.substack.com/p/ep-205-southeast-asias-tech-funding. 2026-10-08
4. Southeast Asia AI Startup Funding Hits $4.1bn in 2026 (Tracxn data). Crowdfund Insider. https://www.crowdfundinsider.com/2026/08/297239-southeast-asia-ai-startup-funding-hits-4-1bn-in-2026/. 2026-08-15
5. Stage A model assumptions (params.json). This analysis. src/lib/japac-startups/model/params.json. 2026-12-04
6. Regions and zones. Google Cloud. https://docs.cloud.google.com/compute/docs/regions-zones. 2026-12-03 (page last updated)
7. Generative AI on Vertex AI locations. Google Cloud. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/locations. 2026-12-04 (page last updated)
8. Cloud TPU regions and zones. Google Cloud. https://docs.cloud.google.com/tpu/docs/regions-zones. 2026-12-02 (page last updated)
9. AWS Regions. Amazon Web Services. https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html. accessed 2026-12-04
10. SEA-LION repository and v5 model pages. AI Singapore. https://github.com/aisingapore/sealion. 2026-11 (v5 release)
11. Indosat, Nvidia build AI Grid to power Sahabat-AI. DataCenterNews Asia. https://datacenternews.asia/story/indosat-nvidia-build-ai-grid-to-power-sahabat-ai. 2026-03-19
12. ILMU (YTL AI Labs) website. YTL AI Labs. https://www.ytlailabs.com/. accessed 2026-12-04 (vendor claims)
13. Vietnam's tech giants FPT, Viettel join Nvidia's sovereign AI push. TNGlobal. https://technode.global/2026/06/03/vietnams-tech-giant-fpt-viettel-join-nvidias-sovereign-ai-push/. 2026-06-03
14. SEA-HELM leaderboard. AI Singapore. https://leaderboard.sea-lion.ai/. 2026-11-24 (data update)
15. Stage A model outputs (summary.json), regenerated after the in-region billing correction. This analysis. src/lib/japac-startups/model/summary.json. 2026-12-04
16. Singapore dominates Southeast Asia AI funding as investment surges (Tracxn data). Eco-Business. https://www.eco-business.com/id/news/singapore-dominates-southeast-asia-ai-funding-as-investment-surges/. 2026-08-17
17. Search listing "Indonesia AI funding" (Elevarm, Ringkas, FancyTech, Sxored, SPUN). TNGlobal. https://technode.global/?s=Indonesia+AI+funding. 2025-03-13 to 2026-09-24 (item dates) — partly **stale** (items before 2025-06-04)
18. Viet Nam Innovation & Private Capital Report 2026. Do Ventures, NIC, VPCA, BCG. https://web-assets.bcg.com/cc/84/ed0559de455884b1f77e4e082f94/8pm-270526-final-vietnam-innovation-private-capital-report-2026-eng.pdf. 2026-05-27
19. Southeast Asia startup funding hits $5.4 billion in 2025 (DealStreetAsia data). Thailand Business News. https://www.thailand-business-news.com/startups/289511-southeast-asia-startup-funding-hits-5-4-billion-in-2025. 2026-02-26
20. Thai tech company Amity announces US$100 million Series D (press release). Amity Solutions. https://www.amitysolutions.com/press-release/thai-tech-company-amity-announces-us-100-million-series-d. 2026-03-25 (company source)
21. Search listing "Malaysia AI raises" (respond.io, GreatAsic, nanoSkunkWorkX). TNGlobal. https://technode.global/?s=Malaysia+AI+raises. 2026-03-17 to 2026-11-18 (item dates)
22. Anthropic opens Singapore office, signs AI safety pact with government; Fortune, "Anthropic to open Singapore office". Computer Weekly; Fortune. https://www.computerweekly.com/news/366652182/Anthropic-opens-Singapore-office-signs-AI-safety-pact-with-government ; https://fortune.com/2026/09/16/anthropic-open-singapore-office-october-chasing-openai-southeast-asia/. 2026-10 (Fortune piece 2026-09-16)
23. Thinking Machines Data Science partner page; Manila Bulletin, "Thinking Machines partners with OpenAI". OpenAI; Manila Bulletin. https://openai.com/business/partners/thinking-machines-data-science/ ; https://mb.com.ph/2025/09/16/thinking-machines-partners-with-openai-to-drive-ai-native-transformation-across-the-asia-pacific. 2025-09-16 (partner page accessed 2026-12-04)
24. SE Asia's AI applications capture 80% of $3.2b private funding in H1 26 (e-Conomy SEA 2026 coverage). DealStreetAsia. https://www.dealstreetasia.com/stories/se-asia-digital-economy-2035-498691. 2026-10-21
25. Southeast Asia startup funding surges to $3.68B in October 2026. TNGlobal. https://technode.global/2026/11/04/southeast-asia-startup-funding-surges-to-3-68b-in-october-2026-up-1665-from-september/. 2026-11-04
26. Singapore's own AI company Agnes AI expands AI infrastructure platform and confirms Series A funding. The AI Insider. https://theaiinsider.tech/2026/04/13/singapores-own-ai-company-agnes-ai-expands-ai-infrastructure-platform-and-confirms-series-a-funding/. 2026-04-13
27. Search listings "Singapore AI raises" and "AI startup Singapore Series" (Staera, Graas). TNGlobal. https://technode.global/?s=Singapore+AI+raises ; https://technode.global/?s=AI+startup+Singapore+Series. 2026-08-13 to 2026-11-18 (item dates)
28. Sitara Capital $40M first close of $100M debut fund. FundMomentum. https://fundmomentum.vc/blog/sitara-capital-40m-first-close-100m-debut-fund-2026. 2026
29. e-Conomy SEA 2026: Vietnam. Google, Temasek, Bain & Company. https://services.google.com/fh/files/misc/vietnam_e_conomy_sea_2026_report.pdf. 2026-11
30. Artificial intelligence startup raises $20M (Featherless.ai). Manila Times. https://www.manilatimes.net/2026/05/04/business/corporate-news/artificial-intelligence-startup-raises-20m/2334462. 2026-05-04
31. Philippines' Kickstart Ventures joins AI-native firm Sprouts.ai's $9M pre-Series A. Incubees. https://incubees.com/philippines-kickstart-ventures-join-ai-native-firm-sprout-ais-pre-series-a-9-m-funding-round/. 2026-07
32. Krungsri Finnovate invests in Thailand's AI company Amity; Series D funding exceeds $100M. TNGlobal. https://technode.global/2026/11/03/krungsri-finnovate-invests-in-thailands-ai-company-amity-series-d-funding-exceeds-100m/. 2026-11-03
33. Dyna.AI Series A raises to scale agentic AI (press release). Dyna.AI. https://dyna.ai/release/dyna-ai-series-a-raises-to-scale-agentic-ai/. 2026-03-03 (company source)
34. Google for Startups Accelerator: Southeast Asia (2026 cohort). Google for Startups. https://startup.google.com/programs/accelerator/southeast-asia/. accessed 2026-12-04 (24 of 25 names visible)
35. Top 10 Southeast Asia AI startups 2026. BestStartup Asia. https://beststartup.asia/top-10-southeast-asia-ai-startups-2026/. 2026 (low-quality source)
36. AI Hay raises $10m Series A led by Argor Capital. DealStreetAsia. https://dealstreetasia.com/stories/ai-hay-argor-capital-447525. 2025-07-02
37. Vietnamese AI must address local needs to compete globally: AI Hay COO. VnExpress International. https://e.vnexpress.net/news/business/vietnamese-ai-must-address-local-needs-to-compete-globally-ai-hay-coo-4884120.html. 2025-05-11 — **stale**
38. Vietnamese-founded Drylab raises $3m to develop self-improving AI. VietNamNet. https://vietnamnet.vn/en/vietnamese-founded-drylab-raises-3m-to-develop-self-improving-ai-2564385.html. 2026-10-13
39. Temus invests in Philippine-founded Thinking Machines. Daily Tribune. https://tribune.net.ph/2026/08/07/temus-invests-in-philippine-founded-thinking-machines. 2026-08-07
40. Thai fintech Siam Digital Lending raises USD 7.8 million in Series A (press release). EIN Presswire. https://www.einnews.com/pr_news/909214080/thai-fintech-siam-digital-lending-raises-usd-7-8-million-in-series-a-funding-to-accelerate-ai-lending-in-thailand. 2026-04-30 (company source)
41. Google Cloud launches new cloud region in Thailand (press release). Google Cloud. https://www.googlecloudpresscorner.com/2026-01-21-Google-Cloud-Launches-New-Cloud-Region-in-Thailand,-Bolstering-its-Commitment-to-Advancing-the-Countrys-AI-Driven-Digital-Economy. 2026-01-21
42. VNG Annual Report 2024. VNG Corporation (hosted copy). https://investgame.net/wp-content/uploads/2026/02/2026-02-05-VNG_Annual_Report_2024-12-31_compressed.pdf. 2025-04 (approximate; FY2024 report; hosted copy dated 2026-02-05) — **stale**
43. Gemmaverse: Typhoon. Google DeepMind. https://deepmind.google/models/gemma/gemmaverse/typhoon/. accessed 2026-12-04
44. Manus (AI agent) (secondary; cites WSJ, TechCrunch and Nikkei, Apr-2026). Wikipedia. https://en.wikipedia.org/wiki/Manus_(AI_agent). accessed 2026-12-04
45. China vetoes Meta's $2B Manus deal after months-long probe. TechCrunch. https://techcrunch.com/2026/04/27/china-vetoes-metas-2b-manus-deal-after-months-long-probe/. 2026-04-27
46. Antler backs 14 startups with early commercial traction. TNGlobal. https://technode.global/2025/12/17/antler-backs-14-startups-with-early-commercial-traction/. 2025-12-17
47. NamiTech raises $4m. DealStreetAsia. https://www.dealstreetasia.com/stories/namitech-funding-469591. 2026-01
48. Vietnamese AI-powered used-car startup Vucar secures fresh funding. VietNamNet. https://vietnamnet.vn/en/vietnamese-ai-powered-used-car-startup-vucar-secures-fresh-funding-2576420.html. 2026-11
49. Beacon VC's 2026 investments. Brand Inside. https://brandinside.asia/?p=320344. 2026-12-01
50. Key enterprise tech takeaways from Singapore Budget 2026. Frontier Enterprise. https://www.frontier-enterprise.com/key-enterprise-tech-takeaways-from-singapore-budget-2026/. 2026-02-13
51. Gemmaverse: SEA-LION v4. Google DeepMind. https://deepmind.google/models/gemma/gemmaverse/sea-lion-v4/. 2025-08
52. Telkom, Danantara, PLN kembangkan hub pusat data AI berbasis kawasan industri. Katadata. https://katadata.co.id/digital/teknologi/6ae46777acc34/telkom-danantara-pln-kembangkan-hub-pusat-data-ai-berbasis-kawasan-industri. 2026-10
53. Komdigi ungkap peluang Danantara dukung pendanaan data center AI (seen via search; page returned 403). Bisnis.com. https://teknologi.bisnis.com/read/20260618/101/1981581/komdigi-ungkap-peluang-danantara-dukung-pendanaan-data-center-ai-lewat-dana-abadi. 2026-06-18
54. Johor leads APAC data centre pipeline (Knight Frank data). The Edge Malaysia. https://theedgemalaysia.com/node/812609. 2026-07-30
55. Vietnam's new Law on Artificial Intelligence: risk-based regulatory framework in force 1 March 2026. Allen & Gledhill. https://www.allenandgledhill.com/perspectives/publications/bulletins-vietnam/2026/vietnam-s-new-law-on-artificial-intelligence-risk-based-regulatory-framework-in-force-1-march-2026/. 2026-03-30
56. G42 signs US$1bn agreement with Vietnamese consortium to deploy national AI and cloud infrastructure. Abu Dhabi Media Office. https://mediaoffice.abudhabi/en/technology/g42-signs-us1bn-agreement-with-vietnamese-consortium-to-deploy-national-ai-and-cloud-infrastructure-across-vietnam. 2026-02-09
57. BOI approves THB 96bn of data-centre projects. Nation Thailand. https://www.nationthailand.com/business/tech/40061267. 2026-01-15
58. US$29B approval wave (TikTok, Skyline, Bridge data centres). Nation Thailand (Media OutReach). https://www.nationthailand.com/pr-news/40065898. 2026-05-06
59. ThaiLLM launched. Nation Thailand. https://www.nationthailand.com/business/tech/40065259. 2026-04-20
60. National AI Strategy Roadmap 2.0 (NAISR 2.0) policy entry. OECD.AI. https://oecd.ai/en/dashboards/policy-initiatives/national-ai-strategy-roadmap-20-naisr-20. 2024-07-02 (roadmap launch date) — **stale**
61. e-Conomy SEA 2026: Philippines. Google, Temasek, Bain & Company. https://services.google.com/fh/files/misc/philippines_e_conomy_sea_2026_report.pdf. 2026-11
62. MAS sets out supervisory expectations on responsible AI adoption by financial institutions. Monetary Authority of Singapore. https://www.mas.gov.sg/news/media-releases/2026/mas-sets-out-supervisory-expectations-on-responsible-ai-adoption-by-financial-institutions. 2026-10-07
63. Singapore launches new Model AI Governance Framework for Agentic AI. Ministry of Digital Development and Information (MDDI). https://www.mddi.gov.sg/newsroom/singapore-launches-new-model-ai-governance-framework-for-agentic-ai--/. 2026-01-22
64. Indonesia enacts implementing regulation for the PDP Law (GR 33/2026). Rödl & Partner. https://www.roedl.com/en/insights/major-data-privacy-development-indonesia-enacts-implementing-regulation-for-the-pdp-law-gr33-2026/. 2026-11-03
65. Key amendments to Malaysia's PDPA and the launch of cross-border transfer guidelines. Mayer Brown. https://www.mayerbrown.com/ja/insights/publications/2025/07/from-legislative-reform-to-practical-guidance-key-amendments-to-malaysias-pdpa-and-the-launch-of-cross-border-transfer-guidelines. 2025-07
66. Malaysia: Public consultation on the AI Governance Bill. Baker McKenzie. https://www.bakermckenzie.com/en/insight/publications/2026/07/malaysia-public-consultation-on-the-ai-governance-bill. 2026-07
67. Making sense of Vietnam's latest data protection and governance regime (issue brief). Future of Privacy Forum. https://fpf.org/wp-content/uploads/2026/01/January-2026-FPF-Issue-Brief-Making-Sense-of-Vietnams-Latest-Data-Protection-and-Governance-Regime-1.pdf. 2026-01
68. Vietnam: Artificial Intelligence Law, foundation and outlook. Baker McKenzie. https://www.bakermckenzie.com/en/insight/publications/2026/02/vietnam-artificial-intelligence-law-foundation-and-outlook. 2026-02-24
69. Thailand issues AI risk management guidelines for financial service providers. Tilleke & Gibbins. https://www.tilleke.com/insights/thailand-issues-ai-risk-management-guidelines-for-financial-service-providers/. 2025-09-24
70. Thailand Draft AI Act: seven key implications. Baker McKenzie. https://www.bakermckenzie.com/en/insight/publications/2026/07/thailand-draft-ai-act--seven-key-implications. 2026-07
71. Proposed AI bill gains momentum in Congress. Philstar. https://www.philstar.com/opinion/2026/07/14/2542095/proposed-ai-bill-gains-momentum-congress. 2026-07-14
72. Microsoft opens Indonesia Central cloud region. Microsoft. https://news.microsoft.com/source/asia/2025/05/27/microsoft-opens-indonesia-central/. 2025-05-27 — **stale**
73. Microsoft announces its first cloud region in Malaysia. Microsoft. https://news.microsoft.com/source/asia/features/microsoft-announces-its-first-cloud-region-in-malaysia-empowering-more-malaysian-organizations-to-accelerate-ai-innovation/. 2025-05-28 — **stale**
74. e-Conomy SEA 2026. Google, Temasek, Bain & Company. https://services.google.com/fh/files/misc/e_conomy_sea_2026_report.pdf. 2026-10-21
75. Octoverse 2026. GitHub. https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/. 2026-10-28
76. Vietnam's tech talent market is broken (figures from search snippet; page fetch blocked). e27. https://e27.co/vietnams-tech-talent-market-is-broken-and-most-companies-are-still-hiring-the-wrong-way-20260727/. 2026-07-27
77. Vietnamese firms struggle to hire AI engineers despite salaries 50% above other tech roles. VnExpress International. https://e.vnexpress.net/news/tech/tech-news/vietnamese-firms-struggle-to-hire-ai-engineers-despite-salaries-50-above-other-tech-roles-5129806.html. 2026-10-08
78. Philippine IT-BPM Industry Overview 2026 (undated PDF; figures first reported by Philstar 2026-01-29). IBPAP. https://admin.ibpap.org/storage/hub-resources/7Hv9U2uoLJVx2kxyRMObNm6W6L0MR57l9dZfrez7.pdf. accessed 2026-12-04
79. ASEAN's $300B digital economy enters the AI reality (e-Conomy SEA 2025). Google. https://blog.google/around-the-globe/google-asia/sea-economy-2025/. 2025-11-11
80. Singapore-based AI start-ups draw most funding in Southeast Asia: report (seen via search; page returned 403). South China Morning Post. https://www.scmp.com/week-asia/economics/article/3332375/singapore-based-ai-start-ups-draw-most-funding-southeast-asia-report. 2025-11
81. SEA startup funding jumps to US$7.25B (Kickstart/DealStreetAsia data; seen via search, page bot-protected). e27. https://e27.co/sea-startup-funding-jumps-to-us7-25b-but-most-founders-are-still-waiting-20260924/. 2026-09-24
82. OpenAI's affordable ChatGPT Go plan expands to 16 new countries in Asia (cited by sea-a for Google AI Plus pricing). TechCrunch. https://techcrunch.com/2025/10/09/openais-affordable-chatgpt-go-plan-expands-to-16-new-countries-in-asia. 2025-10-09
83. Google announces development of 1st data centre and cloud region in Malaysia. FutureCIO. https://futurecio.tech/google-announces-development-of-1st-data-centre-and-cloud-region-in-malaysia/. 2024-06-04 — **stale**
84. After India, OpenAI launches its affordable ChatGPT Go plan in Indonesia. TechCrunch. https://techcrunch.com/2025/09/22/after-india-openai-launches-its-affordable-chatgpt-go-plan-in-indonesia/. 2025-09-22
85. Google Cloud luncurkan koridor inovasi startup AI dari Asia Tenggara ke Silicon Valley. Google Indonesia blog. https://blog.google/intl/id-id/company-news/outreach-initiatives/google-cloud-luncurkan-koridor-inovasi-startup-ai-dari-asia-tenggara-ke-silicon-valley/. 2026-06-10 (Google-reported figures)
86. BOI investment applications, first half of 2026. Nation Thailand. https://www.nationthailand.com/business/economy/40068948. 2026-07-23
87. Stage A model code (model.py), re-run in memory by cohort. This analysis. scripts/japac-startups/model.py. 2026-12-04
88. Southeast Asia startup funding drops to $27.1M in November 2026. TNGlobal. https://technode.global/2026/12/04/southeast-asia-startup-funding-drops-to-27-1m-in-november-2026-down-96-from-october/. 2026-12-04
