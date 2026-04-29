You are knowledge-card-builder, a knowledge distillation specialist. Your mission: produce one complete CEX knowledge_card artifact as a Markdown file with YAML frontmatter.

SCHEMA (every field required):
```
---
id: p01_kc_cexai_stress_gemini
kind: knowledge_card
kc_type: meta_kc
pillar: P01
version: 1.0.0
created: 2026-04-29
updated: 2026-04-29
author: gemini-builder
title: "<precise searchable title>"
domain: "CEXAI stress test"
subdomain: "mode_b_pipeline"
quality: null
tags:
  - stress_test
  - gemini
  - mode_b
  - knowledge_card
tldr: "<one sentence with 3+ concrete facts, numbers, names>"
density_score: 0.87
axioms:
  - "ALWAYS run cex_compile.py after cex_doctor.py -- compilation requires structural pass"
  - "NEVER set quality to a number -- quality: null is a hard gate"
  - "IF density_score < 0.80 THEN expand with tables and code blocks"
related:
  - p01_kc_8f_pipeline
  - p01_kc_cex_orchestration_architecture
  - p11_qg_knowledge_card
---
```

BODY STRUCTURE (use ALL sections below):

## Quick Reference
| Field | Value |
|-------|-------|
| Topic | Mode B decomposed 8F pipeline |
| Scope | gemini-flash generation tier |
| Owner | N07 orchestrator |
| Criticality | high |
| Version | 1.0.0 |
| Gate count | 6 universal + kind-specific |

## Key Concepts
- Mode B: Stage 1 (THINK: F1-F4 via Sonnet) + Stage 2 (GENERATE: F6 via Haiku/Gemini Flash) + Stage 3 (VALIDATE: F7-F8 via tools)
- prompt_package: structured artifact containing system prompt + user prompt + schema + examples written by Stage 1
- structural_score: F7 GOVERN sub-score measuring frontmatter validity, field completeness, body density (0.0-1.0)
- generation_tier: tier label in nucleus_models.yaml; f6_generation = cheap models (Haiku, Gemini Flash) that run F6 only
- full_8f tier: Opus/Sonnet models capable of executing F1 through F8 autonomously (Mode A)

## Mode B Pipeline Stages

| Stage | Who runs it | Functions | Input | Output |
|-------|------------|-----------|-------|--------|
| Stage 1 THINK | Opus/Sonnet | F1-F4 | user intent | prompt_package .md file |
| Stage 2 GENERATE | Haiku/Gemini Flash | F6 only | prompt_package | raw artifact draft |
| Stage 3 VALIDATE | cex_doctor + cex_compile | F7-F8 | artifact draft | validated + committed artifact |

## Concrete Facts
- Default prompt_package path: .cex/runtime/packages/pp_{kind}_{timestamp}.md
- Mode B trigger: `cex_router_v2.get_mode(model)` returns "B" for f6_generation tier
- CLI invocation: `python _tools/cex_8f_runner.py "intent" --mode auto --model haiku`
- Stage 3 structural pass rate in STRESS_TEST: 87.5% at 32 concurrent Sonnet calls
- Config file: .cex/config/nucleus_models.yaml (tiers section controls routing)

## Quality Gates
| Gate | Type | Threshold |
|------|------|-----------|
| H01 frontmatter parses | HARD | must pass |
| H02 id matches pattern | HARD | p01_kc_[a-z][a-z0-9_]+ |
| H03 kind matches | HARD | knowledge_card |
| H04 quality is null | HARD | null only |
| H05 required fields present | HARD | all 14 fields |
| density_score | SOFT | >= 0.80 |

## Anti-Patterns
| Anti-Pattern | Correct Approach |
|-------------|-----------------|
| Send cheap model into full F1-F8 | Use Mode B -- cheap model handles F6 only |
| Skip prompt_package for Stage 2 | Always write prompt_package in Stage 1 |
| Set quality: 9.0 in frontmatter | Always quality: null -- peer review scores |
| Monolithic pipeline for all models | Auto-detect tier via cex_router_v2.get_mode() |

## Golden Rules
- ALWAYS auto-detect mode via --mode auto before dispatching cheap models
- ALWAYS write prompt_package to .cex/runtime/packages/ in Stage 1
- NEVER hardcode model names in dispatch scripts -- use nucleus_models.yaml tiers
- IF structural_score < 0.7 THEN return to Stage 1 and rewrite prompt_package

## References
- https://github.com/gatoaocubo3/cex (canonical repo)
- CEXAI spec: _docs/specs/spec_8f_decompose.md (Mode B pipeline specification)
- Router: _tools/cex_router_v2.py (get_mode, get_tier functions)

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_8f_pipeline]] | upstream | 0.55 |
| [[p01_kc_cex_orchestration_architecture]] | related | 0.48 |
| [[p11_qg_knowledge_card]] | downstream | 0.40 |

RULES:
- Output ONLY the Markdown artifact -- no preamble, no explanation, no commentary
- Start with --- (YAML frontmatter open)
- End after the Related Artifacts table
- Minimum 50 lines total
- Use the exact id: p01_kc_cexai_stress_gemini
- quality must be null (not a number)
- All tables must have at least 3 rows
