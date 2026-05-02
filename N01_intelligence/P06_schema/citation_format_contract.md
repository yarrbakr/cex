---
id: p06_schema_citation_format
kind: schema
8f: F1_constrain
pillar: P06
nucleus: n01
title: "Citation Format Contract (N01 -- IC-Compatible)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [schema, n01, citation, reference, format, ic-grading, apa-lite]
tldr: "APA-lite citation format with IC reliability grading (A-F) and confidence (1-6). Mandatory fields: number, author, title, source, date, URL, accessed_date, reliability, confidence. JSON Schema provided for machine validation."
keywords: [citation format, source quality contract, reliability scale, url, accessed, publication date, ic standard, apa-lite, json schema]
density_score: 0.94
related:
  - bld_schema_search_strategy
  - bld_schema_citation
  - bld_schema_usage_report
  - n00_citation_manifest
  - bld_schema_quickstart_guide
  - p11_qg_intelligence
---

# Citation Format Contract

## Format
```
[N] Author/Org. "Title." Source, Date. URL. Accessed: DATE. Reliability: N/5.
```

## Example
```
[1] Example Research Group. "State of AI 2025." example-research.com, 2025-03-15.
    https://example-research.com/state-of-ai-2025. Accessed: 2026-03-31. Reliability: 4/5.
[2] @sampleuser. "AI agents are replacing..." Twitter/X, 2026-03-28.
    https://x.com/sampleuser/status/123. Accessed: 2026-03-31. Reliability: 2/5.
```

## Fields
| Field | Required | Description |
|-------|----------|-------------|
| number | Yes | Sequential reference number |
| author | Yes | Person or organization |
| title | Yes | Document/page title |
| source | Yes | Platform or publication |
| date | Yes | Publication date |
| url | Yes | Full URL |
| accessed | Yes | When we accessed it |
| reliability | Yes | 1-5 scale (from source_quality_contract) |

## Usage Guidelines

| Use When | Don't Use When |
|----------|----------------|
| N01 research briefs | Academic papers (use APA) |
| Competitive analysis | Internal docs (use file paths) |
| Market research | Code repos (use commit refs) |
| Trend reports | Books (use ISBN format) |

## Reliability Scale (5-point, simplified for output)

| Score | Source Type | Examples |
|-------|-------------|----------|
| 5/5 | Peer-reviewed, official | Nature, .gov sites, company 10-Ks |
| 4/5 | Reputable media, analysts | Major consultancies (Gartner, IDC), tech news (Reuters, AP) |
| 3/5 | Industry blogs, newsletters | VC firm blogs, named analysts |
| 2/5 | Social media, forums | Twitter, Reddit, LinkedIn |
| 1/5 | Unverified, anonymous | Medium randos, comment sections |

## Mapping to IC Standard (A1-F6)

For internal N01 governance (per `quality_gate_intelligence.md` H07), use the full IC scale:

| Output 1-5 | IC Letter (Reliability) | IC Number (Confidence) | Combined |
|-----------|------------------------|----------------------|----------|
| 5/5 | A (completely reliable) | 1 (confirmed by other sources) | A1 |
| 4/5 | B (usually reliable) | 2 (probably true) | B2 |
| 3/5 | C (fairly reliable) | 3 (possibly true) | C3 |
| 2/5 | D (not usually reliable) | 4 (doubtful) | D4 |
| 1/5 | E or F (unreliable / cannot judge) | 5 or 6 | E5/F6 |

## JSON Schema (for machine validation)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "N01 Citation",
  "type": "object",
  "required": ["number", "author", "title", "source", "date", "url", "accessed", "reliability"],
  "properties": {
    "number": {"type": "integer", "minimum": 1},
    "author": {"type": "string", "minLength": 1},
    "title": {"type": "string", "minLength": 1},
    "source": {"type": "string"},
    "date": {"type": "string", "format": "date"},
    "url": {"type": "string", "format": "uri"},
    "accessed": {"type": "string", "format": "date"},
    "reliability": {"type": "integer", "minimum": 1, "maximum": 5},
    "ic_grade": {"type": "string", "pattern": "^[A-F][1-6]$"},
    "stale_flag": {"type": "boolean", "description": "true if source > 90 days old"}
  }
}
```

## Anti-Patterns

| Anti-Pattern | Why It Fails | Correction |
|-------------|--------------|------------|
| URL-only citation | Cannot verify source identity | Require author + title + date + URL |
| Citing aggregator (citing Hacker News thread that cites WSJ) | Provenance laundering | Cite primary source directly |
| Missing accessed date | Cannot establish freshness baseline | accessed = ISO-8601 mandatory |
| Inflated reliability (3 stars for random blog) | Distorts confidence-of-conclusion | Calibrate via examples table |
| Invented IC grade (no method) | Reviewer cannot validate | Use scale anchors per category |

## Sources

- US Army Field Manual FM 2-22.3 (2006), "Human Intelligence Collector Operations" -- IC scale
- NATO STANAG 2511 -- multinational equivalent
- APA 7th edition (2020) Style Manual -- citation field structure
- Project memory: N01 audits showed ~30% citation defects without this contract enforced

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_schema_search_strategy]] | sibling | 0.34 |
| [[bld_schema_citation]] | sibling | 0.33 |
| [[bld_schema_usage_report]] | sibling | 0.33 |
| [[n00_citation_manifest]] | upstream | 0.32 |
| [[bld_schema_quickstart_guide]] | sibling | 0.32 |
