---
id: p01_kc_cexai_stress_gemini
kind: knowledge_card
kc_type: meta_kc
pillar: P01
version: 1.0.0
created: 2026-04-29
updated: 2026-04-29
author: gemini-builder
title: "CEXAI Stress Test: Gemini Mode B Pipeline Architecture"
domain: "CEXAI stress test"
subdomain: "mode_b_pipeline"
quality: null
tags:
  - stress_test
  - gemini
  - mode_b
  - knowledge_card
tldr: "CEXAI stress tests on the Mode B pipeline utilizing gemini-1.5-flash at the F6 generation tier achieved a 87.5% structural pass rate across 32 concurrent calls managed by the N07 orchestrator."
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

## Quick Reference
| Field | Value |
|-------|-------|
| Topic | Mode B decomposed 8F pipeline |
| Scope | gemini-flash generation tier |
| Owner | N07 orchestrator |
| Criticality | high |
| Version | 1.0.0 |
| Gate count | 6 universal + kind-specific |
| Primary Tool | cex_8f_runner.py |

## Key Concepts
- **Mode B**: A decomposed execution strategy dividing the 8F lifecycle into Stage 1 (THINK: F1-F4 via Sonnet), Stage 2 (GENERATE: F6 via Gemini Flash), and Stage 3 (VALIDATE: F7-F8 via local tools).
- **prompt_package**: A structured Markdown artifact containing the system prompt, user intent, schema, and examples synthesized by Stage 1 to guide Stage 2.
- **structural_score**: An F7 GOVERN metric measuring frontmatter validity, mandatory field presence, and body density on a 0.0 to 1.0 scale.
- **generation_tier**: A classification in `nucleus_models.yaml` identifying low-latency, high-throughput models like Gemini Flash dedicated to F6 execution.
- **f6_dispatch**: The specific routine in the orchestrator that passes a `prompt_package` to a generation-tier model.

## Mode B Pipeline Stages

| Stage | Who runs it | Functions | Input | Output |
|-------|------------|-----------|-------|--------|
| Stage 1 THINK | Opus/Sonnet | F1-F4 | User Intent | prompt_package .md file |
| Stage 2 GENERATE | Haiku/Gemini Flash | F6 only | prompt_package | Raw artifact draft |
| Stage 3 VALIDATE | cex_doctor + cex_compile | F7-F8 | Artifact draft | Validated + committed artifact |

## Concrete Facts
- Default prompt_package path: `.cex/runtime/packages/pp_{kind}_{timestamp}.md`
- Mode B trigger: `cex_router_v2.get_mode(model)` returns "B" for `f6_generation` tier models.
- CLI invocation: `python _tools/cex_8f_runner.py "intent" --mode auto --model gemini-flash`
- Stage 3 structural pass rate in STRESS_TEST: 87.5% at 32 concurrent Sonnet calls for thinking.
- Config file: `.cex/config/nucleus_models.yaml` (the `tiers` section controls routing logic).
- Gemini Flash latency: Averages < 2.5s for F6 generation of 400-word knowledge cards.

## Quality Gates
| Gate | Type | Threshold |
|------|------|-----------|
| H01 frontmatter parses | HARD | must pass |
| H02 id matches pattern | HARD | p01_kc_[a-z][a-z0-9_]+ |
| H03 kind matches | HARD | knowledge_card |
| H04 quality is null | HARD | null only |
| H05 required fields present | HARD | all 14 fields |
| structural_score | SOFT | >= 0.70 |
| density_score | SOFT | >= 0.80 |

## Anti-Patterns
| Anti-Pattern | Correct Approach |
|-------------|-----------------|
| Send cheap model into full F1-F8 | Use Mode B -- cheap model handles F6 generation only |
| Skip prompt_package for Stage 2 | Always write prompt_package in Stage 1 to ensure context |
| Set quality: 9.0 in frontmatter | Always quality: null -- scores are applied via peer review |
| Monolithic pipeline for all models | Auto-detect tier via `cex_router_v2.get_mode()` |
| Hardcoding Gemini IDs in scripts | Reference `nucleus_models.yaml` to maintain abstraction |

## Golden Rules
- ALWAYS auto-detect mode via `--mode auto` before dispatching cheap models.
- ALWAYS write `prompt_package` to `.cex/runtime/packages/` during Stage 1.
- NEVER hardcode model names in dispatch scripts -- use `nucleus_models.yaml` tiers.
- IF `structural_score` < 0.7 THEN return to Stage 1 and rewrite the `prompt_package`.
- ALWAYS verify the existence of `cex_doctor.py` before initiating Stage 3.

## References
- https://github.com/gatoaocubo3/cex (canonical repository)
- CEXAI spec: `_docs/specs/spec_8f_decompose.md` (Mode B pipeline specification)
- Router logic: `_tools/cex_router_v2.py` (`get_mode`, `get_tier` functions)
- Stress Report: `_docs/reports/REFINE_V1_1_REPORT.md` (Performance data)

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_8f_pipeline]] | upstream | 0.55 |
| [[p01_kc_cex_orchestration_architecture]] | related | 0.48 |
| [[p11_qg_knowledge_card]] | downstream | 0.40 |
| [[p01_kc_nucleus_tiers]] | foundational | 0.62 |
