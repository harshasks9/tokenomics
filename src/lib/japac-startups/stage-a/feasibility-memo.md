# Stage A gate: can the JAPAC AI startup book reach $2B?

**Google Cloud AI · JAPAC (ex-Japan) startup AI consumption · 4 Dec 2026 · Internal and confidential**
This is independent analysis from public sources. Google-internal figures are [INPUT] placeholders. The model is `public/japac-startups/japac-startup-ai-model.xlsx`; it matches its engine, `model.py`, to the cent.

## The answer

[ESTIMATE·L] **Not by exit FY2029 on the current definition.**
- **Base case:** $1.03B exit run rate. That is 73% CAGR; reaching 10x in three years needs 115%.
- **Range:** $0.36B to $3.6B.
- **$2B by FY2029** needs the five biggest drivers all at their aggressive values at once.
- **Credible horizon for $2B:** FY2030–31 [HYPOTHESIS·L, extrapolated beyond the modelled window].

For context, Google Cloud grew 103% YoY in Q3 2026 [FACT·H].

US$M, counted by billing-account country. The $200M baseline is the exit FY2026 run rate (RR).

| Scenario | RR FY27 | RR FY28 | **RR FY29** | Recognised FY29 | CAGR | FY29 without GCR | FY29 if graduates leave |
|---|---|---|---|---|---|---|---|
| Conservative | 241 | 293 | **362** | 326 | 22% | 330 | 229 |
| Base | 331 | 572 | **1,029** | 778 | 73% | 937 | 825 |
| Aggressive | 532 | 1,410 | **3,648** | 2,355 | 163% | 3,327 | 3,441 |

## Definition

The book has four components:
- (a) Gemini.
- (b) Partner models in Model Garden.
- (c) TPU and GPU accelerators.
- (d) AI-attributable infrastructure.

Credits, commits, Workspace and Gemini Enterprise seats are excluded.

Base FY29 by component: (a) $378M, (b) $139M, (c) $312M, (d) $201M. Blended gross margin is about 47% [ASSUMPTION·L].

## Why the base case falls short

1. **Existing accounts carry the book.** They produce $709M of $1,029M. Their usage growth alone swings FY29 by −$241M to +$401M. No new-customer lever moves FY29 by more than $183M.
2. **The pool is small.** About 1,475 AI startups were funded at seed–Series A, and about 385 at Series B or later, over 24 months. Four markets (IN, KR, SG, AU) hold 82% of the book. The other five SEA markets have about 85 such startups and $82M of book between them.
3. **The biggest region-founded spenders bill in the US.**
   - Examples: Emergent (on Claude), Genspark, HeyGen, Plaud, Twelve Labs (AWS-preferred).
   - Winning every named lead would add at most $130M on a billing basis, or $315M on a founder basis.
4. **Graduation leaks.** If companies leave the book once they pass about $100M in revenue, FY29 falls by $204M.
5. **GCR is small and legally gated.** It adds about $90M, or about $60M with every constraint applied.
   - No Claude for Hong Kong customers or PRC-controlled companies.
   - Large accelerator deals with PRC or Hong Kong-headquartered firms need a licence from the US Bureau of Industry and Security (BIS) [FACT·H].

## What must be true for $2B by FY29

All together:
- Existing-account usage grows 80% a year, with churn of 5% or less.
- Startup formation runs at the top of its range.
- Emerging-startup win rate and wallet share reach their aggressive values.
- Scaleup win rate reaches 30%.

Plus three product conditions the model assumes:
- **Gemini 4 is processed in-country in India, Korea and Australia.** Today only Flash is [FACT·H].
- **Accelerator capacity is in region:** about 10k accelerator equivalents in base and 24k in aggressive. Ironwood TPUs are listed in no in-scope region [FACT·M].
- **There is a credit answer for partner models.** Google's credits exclude Claude; AWS's credits cover it [FACT·H].

## Tiers and concentration (base, FY29)

- **Required tiers:** about 10 customers at $10M+, about 180 at $1–10M, and about 720 at $0.1–1M.
- **The $10M+ tier is the binding constraint.** Public evidence shows only 4–6 JAPAC-billed startups that could spend at that level today: Wrtn, Manus, Heidi, Amity, Sarvam (subsidised) and Invideo.
- **Concentration:** The top 10 accounts would hold 29% of the book. This depends on [INPUT].

## Attribution

Counted by founder origin instead, base FY29 would be $1.13B and aggressive $4.48B. On that basis, 9–19% of the book is billed outside JAPAC.

[RECOMMENDATION]
- Count each dollar once, in the region where the billing account sits.
- Report founder-origin and engineering-location dollars as a separate influence line.
- Share credit only by written agreement.
- Keep global entrants out of this book.

## Decisions needed at this gate

1. **Target date.** Confirm it.
2. **Attribution rule behind the $200M.** Confirm it.
3. **Graduates.** Do they stay in the book?
4. **Target.** Plan to the aggressive case, or re-base to about $1B at FY29 and $2B by FY30–31?
5. **[INPUT]s.** Supply them, starting with net revenue retention by region and component. That drives about two-thirds of the answer.
