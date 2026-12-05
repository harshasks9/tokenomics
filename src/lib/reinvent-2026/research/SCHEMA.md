# Research output schema — AWS re:Invent 2026 competitive study

As of 2026-12-05. Independent analysis from public sources. No Google-internal or AWS-internal data.

Each research agent writes two files in this folder:

1. `<id>.md` — a tight, factual narrative with inline citations `[n]` and a numbered source list
   (title, publisher, URL, publication date or "accessed 2026-12-05").
2. `<id>.json` — structured records. Use only the record types relevant to your brief; omit the rest.

## Evidence labels (every claim carries one, plus a confidence level H / M / L)

| Label | Meaning |
|---|---|
| FACT | Verified from a primary source (AWS/Google docs, pricing page, filing, official announcement of something that exists) or from two or more reliable independent sources |
| AWS-CLAIM | AWS's own assertion that is not independently verified (performance, cost, adoption, customer counts) |
| GOOGLE-CLAIM | Google's own assertion that is not independently verified |
| OTHER-CLAIM | Another vendor's or partner's unverified assertion (Anthropic, NVIDIA, a customer press release) |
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
    "id": "RI-AI-001", "date": "YYYY-MM-DD", "title": "...", "service": "...",
    "area": "models|bedrock|agents|coding|knowledge-work|contact-center|ml-platform|data-analytics|database|storage|compute|silicon|networking|security|observability|devtools|enterprise-apps|marketplace|partners|sovereign|physical-ai|regions|other",
    "where": "keynote-garman|keynote-sivasubramanian|keynote-vogels|keynote-desantis|keynote-partner|whats-new|blog|press-release|session|pre-invent",
    "status": "GA|PUBLIC-PREVIEW|PRIVATE-PREVIEW|ANNOUNCED-DATED|ANNOUNCED-UNDATED|UNKNOWN",
    "delivery_commitment": "e.g. 'GA in 2027' or null",
    "novelty": "NET-NEW|INCREMENTAL|REBRAND-REPACKAGE",
    "regions": "...", "pricing": "... or 'not published'",
    "aws_claims": ["... (AWS-CLAIM)"], "independent_evidence": ["..."],
    "customers_named": [{"name": "...", "stage": "production|pilot|announced|unclear", "evidence": "..."}],
    "google_equivalent": {"name": "...", "status": "GA|PREVIEW|NONE|UNKNOWN", "note": "..."},
    "materiality": "high|medium|low", "why_it_matters": "...",
    "sources": [{"title": "...", "url": "...", "date": "YYYY-MM-DD"}]
  }],

  "capabilities": [{
    "id": "GC-001", "company": "Google|AWS",
    "layer": "silicon|infrastructure|models|model-platform|agents|data|enterprise-ai|coding|security|commercial|ecosystem|delivery",
    "capability": "...", "product": "...", "status": "GA|PUBLIC-PREVIEW|PRIVATE-PREVIEW|ANNOUNCED-DATED|ANNOUNCED-UNDATED|DEPRECATED",
    "since": "YYYY-MM-DD", "regions": "...", "pricing": "...", "limits": "...",
    "evidence": "...", "label": "FACT|GOOGLE-CLAIM|AWS-CLAIM|INDEPENDENT", "confidence": "H|M|L",
    "sources": [{"title": "...", "url": "...", "date": "..."}]
  }],

  "ledger": [{
    "id": "PD-AWS-001", "company": "AWS|Google", "theme": "...",
    "promise": "...", "promise_date": "YYYY-MM-DD", "promise_source": {"title": "...", "url": "...", "date": "..."},
    "promised_outcome": "...", "timeline": "... or 'none stated'",
    "what_shipped": "...", "current_status": "...", "adoption_evidence": "... or 'no public evidence found'",
    "remaining_gap": "...", "customer_consequence": "...",
    "verdict": "DELIVERED|DELAYED|PARTIAL|LIMITED-AVAILABILITY|DELIVERED-LIMITED-ADOPTION|DEPRECATED-REPOSITIONED|MISSED-EXPLICIT|ASPIRATIONAL-NOT-COMMITMENT|UNVERIFIABLE",
    "confidence": "H|M|L", "sources": [{"title": "...", "url": "...", "date": "..."}]
  }],

  "prices": [{
    "id": "PR-001", "provider": "AWS|Google|Anthropic|other", "service": "...", "sku": "...",
    "unit": "per 1M input tokens|per hour|per GB-month|per user-month|...", "price_usd": 0.0,
    "tier": "on-demand|batch|cached-input|provisioned|commit-1y|commit-3y|spot|free-tier|list-seat",
    "region": "us-east-1|us-central1|global|...", "conditions": "...",
    "checked": "2026-12-05", "url": "...", "label": "FACT", "confidence": "H|M|L"
  }],

  "quotas": [{"provider": "...", "service": "...", "limit": "...", "value": "...", "region": "...", "adjustable": true, "url": "...", "checked": "2026-12-05"}],

  "facts": [{
    "id": "F-001", "topic": "...", "claim": "...", "value": null, "unit": null,
    "label": "FACT|AWS-CLAIM|GOOGLE-CLAIM|OTHER-CLAIM|INDEPENDENT|ESTIMATE|HYPOTHESIS",
    "confidence": "H|M|L", "source_title": "...", "publisher": "...", "url": "...", "pub_date": "YYYY-MM-DD",
    "stale": false, "note": ""
  }],

  "gaps": ["What could not be verified, and why"]
}
```
