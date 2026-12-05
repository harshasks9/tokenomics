# Research output schema — Microsoft Ignite 2026 competitive study

As of 2026-12-05. Independent analysis from public sources. No Google-internal or Microsoft-internal data.

Each research agent writes two files in this folder:

1. `<id>.md` — a tight, factual narrative with inline citations `[n]` and a numbered source list
   (title, publisher, URL, publication date or "accessed 2026-12-05").
2. `<id>.json` — structured records. Use only the record types relevant to your brief; omit the rest.

## Evidence labels (every claim carries one, plus a confidence level H / M / L)

| Label | Meaning |
|---|---|
| FACT | Verified from a primary source (Microsoft/Google docs, pricing page, filing, official announcement of something that exists) or from two or more reliable independent sources |
| MSFT-CLAIM | Microsoft's own assertion (including OpenAI statements made jointly with Microsoft) that is not independently verified (performance, cost, adoption, customer counts) |
| GOOGLE-CLAIM | Google's own assertion that is not independently verified |
| OTHER-CLAIM | Another vendor's or partner's unverified assertion (OpenAI, Anthropic, NVIDIA, a customer press release) |
| INDEPENDENT | Third-party observation: benchmark, analyst note, journalist reporting, developer feedback |
| ESTIMATE | Calculated by the agent; the method must be shown |
| HYPOTHESIS | An inference not yet tested |

Sources older than 18 months (before 2025-06-05) are marked `stale: true` unless the point is historical.

## Availability status (announcements and capabilities)

`GA` · `PUBLIC-PREVIEW` · `PRIVATE-PREVIEW` (gated / waitlist / select customers) · `ANNOUNCED-DATED`
(announced with a delivery date or quarter) · `ANNOUNCED-UNDATED` · `DEPRECATED` · `UNKNOWN`

Novelty: `NET-NEW` (material new capability) · `INCREMENTAL` (extension of an existing service) ·
`REBRAND-REPACKAGE` (renamed or bundled existing capability)

Record technical availability (API exists), commercial availability (pricing published, SLA, regions, quotas)
and production readiness (SLA, compliance attestations, documented limits, customer production evidence) separately.

## JSON record types

```json
{
  "agent": "<id>", "as_of": "2026-12-05",

  "announcements": [{
    "id": "IG-AI-001", "date": "YYYY-MM-DD", "title": "...", "service": "...",
    "area": "models|foundry|agents|copilot-m365|copilot-studio|coding-github|windows-devices|knowledge-work|contact-center|dynamics-business-apps|ml-platform|data-fabric|database|storage|compute|silicon|networking|security-identity|observability|devtools|marketplace|partners|sovereign|physical-ai|regions|other",
    "where": "keynote-nadella|keynote-other-exec|book-of-news|azure-updates|m365-roadmap|blog|press-release|session|docs|pre-ignite",
    "status": "GA|PUBLIC-PREVIEW|PRIVATE-PREVIEW|ANNOUNCED-DATED|ANNOUNCED-UNDATED|UNKNOWN",
    "delivery_commitment": "e.g. 'GA in 2027' or null",
    "novelty": "NET-NEW|INCREMENTAL|REBRAND-REPACKAGE",
    "regions": "...", "pricing": "... or 'not published'",
    "msft_claims": ["... (MSFT-CLAIM)"], "independent_evidence": ["..."],
    "customers_named": [{"name": "...", "stage": "production|pilot|announced|unclear", "evidence": "..."}],
    "google_equivalent": {"name": "...", "status": "GA|PREVIEW|NONE|UNKNOWN", "note": "..."},
    "materiality": "high|medium|low", "why_it_matters": "...",
    "sources": [{"title": "...", "url": "...", "date": "YYYY-MM-DD"}]
  }],

  "capabilities": [{
    "id": "GC-001", "company": "Google|Microsoft",
    "layer": "silicon|infrastructure|models|model-platform|agents|data|enterprise-ai|coding|security|commercial|ecosystem|delivery",
    "capability": "...", "product": "...", "status": "GA|PUBLIC-PREVIEW|PRIVATE-PREVIEW|ANNOUNCED-DATED|ANNOUNCED-UNDATED|DEPRECATED",
    "since": "YYYY-MM-DD", "regions": "...", "pricing": "...", "limits": "...",
    "evidence": "...", "label": "FACT|GOOGLE-CLAIM|MSFT-CLAIM|INDEPENDENT", "confidence": "H|M|L",
    "sources": [{"title": "...", "url": "...", "date": "..."}]
  }],

  "ledger": [{
    "id": "PD-MSFT-001", "company": "Microsoft|Google", "theme": "...",
    "promise": "...", "promise_date": "YYYY-MM-DD", "promise_source": {"title": "...", "url": "...", "date": "..."},
    "promised_outcome": "...", "timeline": "... or 'none stated'",
    "what_shipped": "...", "current_status": "...", "adoption_evidence": "... or 'no public evidence found'",
    "remaining_gap": "...", "customer_consequence": "...",
    "verdict": "DELIVERED|DELAYED|PARTIAL|LIMITED-AVAILABILITY|DELIVERED-LIMITED-ADOPTION|DEPRECATED-REPOSITIONED|MISSED-EXPLICIT|ASPIRATIONAL-NOT-COMMITMENT|UNVERIFIABLE",
    "confidence": "H|M|L", "sources": [{"title": "...", "url": "...", "date": "..."}]
  }],

  "prices": [{
    "id": "PR-001", "provider": "Microsoft|Google|OpenAI|Anthropic|other", "service": "...", "sku": "...",
    "unit": "per 1M input tokens|per hour|per GB-month|per user-month|...", "price_usd": 0.0,
    "tier": "on-demand|batch|cached-input|provisioned|commit-1y|commit-3y|spot|free-tier|list-seat",
    "region": "eastus|eastus2|us-central1|global|...", "conditions": "...",
    "checked": "2026-12-05", "url": "...", "label": "FACT", "confidence": "H|M|L"
  }],

  "quotas": [{"provider": "...", "service": "...", "limit": "...", "value": "...", "region": "...", "adjustable": true, "url": "...", "checked": "2026-12-05"}],

  "facts": [{
    "id": "F-001", "topic": "...", "claim": "...", "value": null, "unit": null,
    "label": "FACT|MSFT-CLAIM|GOOGLE-CLAIM|OTHER-CLAIM|INDEPENDENT|ESTIMATE|HYPOTHESIS",
    "confidence": "H|M|L", "source_title": "...", "publisher": "...", "url": "...", "pub_date": "YYYY-MM-DD",
    "stale": false, "note": ""
  }],

  "gaps": ["What could not be verified, and why"]
}
```

## Ignite-specific notes

- Seat prices (Microsoft 365 Copilot, Copilot Studio, GitHub Copilot, Google Workspace, Gemini Enterprise) use `unit: "per user-month"` and `tier: "list-seat"`; record the commitment term (annual or monthly) in `conditions`.
- Consumption prices for agents (Copilot Credits, agent-hours, messages) are recorded with their exact unit as published.
- Where Microsoft's evidence comes from an earnings call or 10-Q/10-K, cite the filing or the transcript and the fiscal quarter (Microsoft's fiscal year ends 30 June).
- The re:Invent study's research in `src/lib/reinvent-2026/research/` already holds verified Google facts dated 2026-12-05 (`google-portfolio`, `ledger-google`, `pricing`, `independent`, `japac`). Reuse them by citing their underlying URLs; do not re-research what they already settle.
