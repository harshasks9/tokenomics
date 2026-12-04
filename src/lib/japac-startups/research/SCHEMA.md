# Research output schema (Stage A)

Each research agent writes two files in this folder:

1. `<id>.md` — the narrative brief, with inline citations [n] and a numbered source list (URL + publication date).
2. `<id>.json` — structured data for the model:

```json
{
  "agent": "<id>", "as_of": "2026-12-04",
  "facts": [{"id": "IN-001", "region": "IN", "topic": "funding|regulation|gov-program|competition|talent|cross-border|google-position|language|pricing|legal|program|other",
             "claim": "...", "value": null, "unit": null, "label": "FACT|ESTIMATE|HYPOTHESIS|ASSUMPTION",
             "confidence": "high|medium|low", "source_title": "...", "publisher": "...", "url": "...", "pub_date": "YYYY-MM-DD",
             "stale": false, "note": ""}],
  "startups": [{"name": "...", "country_ops": "IN", "founder_origin": "IN", "legal_hq": "US-DE|IN|SG|...", "billing_entity_hint": "...",
                "founded": 2023, "stage": "pre-seed|seed|A|B|C|D+|public|acquired", "total_funding_usd_m": null,
                "last_round": {"date": "YYYY-MM", "stage": "...", "amount_usd_m": null, "lead_investors": []},
                "category": "coding-agent|voice-ai|video-image-gen|agent-platform|enterprise-ai-isv|consumer-chat-companion|vertical-health|vertical-legal|vertical-fintech|vertical-other|model-builder|ai-infra-tooling|ai-chips-hardware|other",
                "ai_native": true, "arr_usd_m": {"value": null, "date": null, "label": "FACT|ESTIMATE", "source": null},
                "users": {"value": null, "unit": "MAU|DAU|customers", "date": null, "source": null},
                "models_documented": [{"model": "...", "evidence_url": "...", "date": "..."}],
                "cloud_documented": [{"cloud": "...", "evidence_url": "...", "date": "..."}],
                "inference_intensity": "high|medium|low", "notes": "", "sources": []}],
  "vcs": [{"name": "...", "type": "global|regional|local|cvc|gov-fof|accelerator|pre-seed-platform", "hq": "...", "regions": [],
           "stage_focus": "...", "ai_portfolio": [], "ai_deals_12m": {"value": null, "label": "FACT|ESTIMATE", "source": null},
           "platform_team": null, "cloud_ties": [{"provider": "...", "evidence_url": "...", "date": "..."}], "notes": "", "sources": []}],
  "model_inputs": [{"param": "...", "region": "IN", "value": null, "low": null, "high": null, "unit": "...",
                    "label": "FACT|ESTIMATE|ASSUMPTION", "confidence": "high|medium|low", "method": "...", "sources": []}],
  "gaps": ["..."]
}
```

Region codes: IN, KR, SG, ID, VN, PH, TH, MY, AU, NZ, HK, TW, CN-GG (China-founded, going global), GLOBAL.
