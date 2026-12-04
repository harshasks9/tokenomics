# Stage A: deconstruct the opportunity (Phases 1–3)

**Google Cloud AI · JAPAC (ex-Japan) startup AI consumption · as of 4 Dec 2026 · Internal and confidential**

These files are independent analysis built from public sources. Any Google-internal number is an [INPUT] placeholder. Supply real values in `src/lib/japac-startups/model/inputs.local.json`, which git ignores, and never commit them: this repository is public.

| Phase | Deliverable | File |
|---|---|---|
| Gate | One-page feasibility memo: is $2B reachable, on what definition, by when, and what must be true | `feasibility-memo.md` |
| 1 | Two-page first-principles brief plus one-line answers to Q1–Q12 | `first-principles.md` |
| 2 | Global brief (3 pages max) | `briefs/global.md` |
| 2 | Market briefs (4 pages max each): India, Korea, SEA (SG, ID, VN, PH, TH, MY treated as separate markets), AUNZ, GCR (with/without layer) | `briefs/india.md`, `briefs/korea.md`, `briefs/sea.md`, `briefs/aunz.md`, `briefs/gcr.md` |
| 3 | Spreadsheet model, with a separate assumptions tab | `public/japac-startups/japac-startup-ai-model.xlsx` |

## Evidence behind the deliverables

The research files are the full regional research behind the briefs, with every source listed. The `.json` twins hold structured facts, each carrying a label and a confidence level:

- `research/*.md`: `korea`, `india`, `aunz`, `sea-a` (SG, ID, MY), `sea-b` (VN, PH, TH), `gcr` (legal and product verification), `global`.
- `research/tokenisation.json`: token counts for 15 tokenizers on FLORES-200 (Q11).

## The model and its scripts

| File | Role |
|---|---|
| `model/params.json` | Every assumption, as cons/base/aggr values, each with a label, confidence level and source pointer |
| `model/summary.json` | Every figure quoted in the memo and briefs |
| `scripts/japac-startups/seed_params.py` | Writes `params.json` |
| `scripts/japac-startups/model.py` | The engine; the single source of truth |
| `scripts/japac-startups/build_xlsx.py` | Writes the workbook, using live formulas |
| `scripts/japac-startups/check_xlsx.py` | Recalculates the workbook in LibreOffice and checks every line against the engine |
| `scripts/japac-startups/summarise.py` | Writes `summary.json` |

To rebuild everything, run these in `scripts/japac-startups/`:

```
python3 seed_params.py && python3 build_xlsx.py && python3 check_xlsx.py && python3 summarise.py
```

## Labels used throughout

- **FACT:** sourced.
- **ESTIMATE:** method shown.
- **HYPOTHESIS:** a claim not yet tested.
- **ASSUMPTION:** taken as given.
- **[INPUT]:** a Google-internal figure that has to be supplied.
- **[COUNSEL]:** needs legal confirmation.

Confidence is H, M or L. Sources older than 18 months are marked stale. Seed lists of companies are leads, not facts.
