---
id: p06_schema_research_brief
kind: schema
8f: F1_constrain
pillar: P06
nucleus: n01
title: "Research Brief Contract (Input Schema for N01 Dispatch)"
version: 2.0.0
created: 2026-03-31
updated: 2026-05-02
author: n01_intelligence
domain: research-intelligence
quality: null
tags: [schema, n01, research, brief, input-contract, validation]
tldr: "Input contract for N01 research requests: question, scope, depth level (L1/L2/L3), source preferences (with IC grade floor), deadline, budget, and brand context. JSON Schema provided for machine validation."
keywords: [nucleus, research brief, structured intelligence, competitive grid, output format, depth, constraints, sources_preferred, sources_excluded, budget, ic grade]
density_score: 0.94
related:
  - p10_out_research_brief
  - p12_wf_intelligence
  - p03_sp_intelligence_nucleus
  - bld_schema_discovery_questions
  - p06_schema_competitive_analysis
  - p06_schema_research_depth
  - p06_schema_source_quality
---

# Research Brief Contract

## Required Fields

| Field | Type | Description |
|-------|------|-------------|
| question | string | The research question (1-3 sentences) |
| depth | enum: L1\|L2\|L3 | L1=scan (5min), L2=analysis (15min), L3=deep-dive (30min+) |
| output_format | enum | Which output template to use |

## Optional Fields

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| scope | string | null | Geographic, temporal, or domain constraints |
| competitors | list[string] | [] | Specific competitors to include |
| sources_preferred | list[string] | [] | Preferred source types: web, academic, industry, govt |
| sources_excluded | list[string] | [] | Sources to avoid |
| deadline | datetime | null | When results needed |
| brand_context | boolean | true | Inject brand_config.yaml context |
| language | enum | pt-BR | Output language |
| max_sources | int | 20 | Cap on sources to analyze |

## Usage Guidelines

**Use this contract when:**
- Dispatching research to N01 nucleus
- Need structured intelligence output
- Research has multiple constraints/preferences
- Want consistent research deliverables

**Don't use when:**
- Quick factual lookup (use direct query)
- Research is exploratory without clear question
- Output format is flexible/undefined

**Anti-patterns:**
- Vague questions ("research AI trends")
- Contradictory constraints (L1 depth + 50 sources)
- Missing output_format specification

## Optional Fields (Extended)

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| min_ic_grade | enum: A\|B\|C\|D | C | Minimum IC reliability grade for accepted sources |
| budget_tokens | int | 50000 (L1) / 200000 (L2) / 1000000 (L3) | Hard token cap |
| budget_usd | float | 0.50 (L1) / 5.00 (L2) / 50.00 (L3) | Hard cost cap |
| triangulation_min | int | 2 (L2) / 3 (L3) | Min sources per major claim |
| counter_evidence | bool | true | Require explicit counter-evidence search |

## JSON Schema (machine validation)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "N01 Research Brief",
  "type": "object",
  "required": ["question", "depth", "output_format"],
  "properties": {
    "question": {"type": "string", "minLength": 10, "maxLength": 500},
    "depth": {"enum": ["L1", "L2", "L3"]},
    "output_format": {"type": "string"},
    "scope": {"type": ["string", "null"]},
    "competitors": {"type": "array", "items": {"type": "string"}},
    "sources_preferred": {"type": "array", "items": {"enum": ["web", "academic", "industry", "government", "primary"]}},
    "sources_excluded": {"type": "array"},
    "deadline": {"type": ["string", "null"], "format": "date-time"},
    "brand_context": {"type": "boolean", "default": true},
    "language": {"enum": ["en", "pt-BR", "es", "fr", "de"]},
    "max_sources": {"type": "integer", "minimum": 3, "maximum": 100},
    "min_ic_grade": {"enum": ["A", "B", "C", "D"], "default": "C"},
    "budget_tokens": {"type": "integer", "minimum": 1000},
    "budget_usd": {"type": "number", "minimum": 0},
    "triangulation_min": {"type": "integer", "minimum": 1, "maximum": 10},
    "counter_evidence": {"type": "boolean", "default": true}
  }
}
```

## Example (Minimal)

```yaml
question: "Who are the top 5 competitors in AI agent frameworks for SMBs in Brazil?"
depth: L2
output_format: output_competitive_grid
competitors: [CrewAI, LangChain, AutoGen, SemanticKernel, LlamaIndex]
scope: "Brazil, 2024-2026"
language: en
```

## Example (Full)

```yaml
question: "Compare LangChain vs CrewAI vs CEX on MCP support, multi-runtime, quality gates"
depth: L3
output_format: output_competitive_grid
competitors: [LangChain, CrewAI, CEX]
scope: "Global, Q1-Q2 2026"
sources_preferred: [primary, industry, academic]
sources_excluded: [vendor-marketing-only-pages]
deadline: "2026-05-15T23:59:59Z"
brand_context: true
language: en
max_sources: 30
min_ic_grade: B
budget_tokens: 750000
budget_usd: 25.00
triangulation_min: 3
counter_evidence: true
```

## Validation Checklist (used by N01 at intake)

- [ ] question is specific (not "research X market" without scope)
- [ ] depth selected (L1/L2/L3) matches scope complexity
- [ ] output_format references existing P05 template
- [ ] sources_preferred is non-empty for L2+ briefs
- [ ] budget_tokens consistent with depth tier
- [ ] deadline allows adequate research time per depth tier
- [ ] brand_context true unless explicitly justified false

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p10_out_research_brief]] | downstream | 0.32 |
| [[p12_wf_intelligence]] | downstream | 0.26 |
| [[p03_sp_intelligence_nucleus]] | upstream | 0.24 |
| [[bld_schema_discovery_questions]] | sibling | 0.23 |
| [[p06_schema_competitive_analysis]] | sibling | 0.23 |
