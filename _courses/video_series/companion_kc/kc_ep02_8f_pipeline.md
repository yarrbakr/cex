---
id: kc_ep02_8f_pipeline
kind: knowledge_card
pillar: P01
nucleus: n04
title: "The 8F Pipeline -- Mandatory Reasoning Protocol"
version: 1.0.0
created: "2026-04-29"
updated: "2026-04-29"
author: knowledge-card-builder
domain: methodology
course: cexai_video_series
quality: null
tags: [knowledge_card, video_series, companion, cexai, 8f_pipeline]
tldr: "8F is CEXAI's mandatory 8-function pipeline (CONSTRAIN->COLLABORATE) that turns any user input into a governed artifact; Mode A runs monolithically, Mode B decomposes across model tiers at 3-5x lower cost."
when_to_use: "After watching Ep02 -- to recall all 8 functions, understand Mode A vs B, and see the leverage principle in action."
keywords: [8f pipeline, constrain collaborate, mode a mode b, reasoning protocol]
long_tails:
  - what are the 8 functions in the cexai 8f pipeline
  - how does mode b decomposed pipeline reduce cost
axioms:
  - "ALWAYS run all 8 functions on every task -- not just builds, but research, analysis, and orchestration."
  - "NEVER skip F7 GOVERN -- an unvalidated artifact is not an artifact, it is a draft."
  - "IF model tier is f6_generation THEN use Mode B: Opus plans (F1-F4), cheap model generates (F6), tools validate (F7-F8)."
linked_artifacts:
  primary: null
  related: [kc_ep01_what_is_cexai, kc_ep03_twelve_pillars, p01_kc_8f_pipeline]
density_score: 0.92
data_source: "docs/WHITEPAPER.md Section 3 + .claude/rules/8f-reasoning.md"
related:
  - p01_kc_8f_pipeline
  - p06_kind_cex_artifact_type
  - agent_card_engineering_nucleus
  - report_intent_resolution_value_prop
  - p01_faq_cex_common_questions
  - p11_fb_landing_page
  - kind-builder
  - bld_architecture_kind
  - p11_fb_user_model
  - p01_kc_cex_project_overview
---

# The 8F Pipeline -- Mandatory Reasoning Protocol

## Quick Reference

```yaml
topic: 8F pipeline
scope: All 8 functions, Mode A vs B, leverage principle, when each runs
owner: n04 (Knowledge) / all nuclei enforce it
criticality: high
episode: Ep02 -- The 8F Protocol
```

## The Eight Functions

| # | Function | What It Does | Industry Term |
|---|----------|-------------|---------------|
| F1 | **CONSTRAIN** | Resolve kind from intent; load pillar schema; set byte limit and naming | Intent resolution (NLU: Rasa, Dialogflow) |
| F2 | **BECOME** | Load the 12 builder ISO files; adopt builder identity and domain vocabulary | Persona injection / role adoption |
| F3 | **INJECT** | Assemble context: KCs, examples, brand config, entity memory -- before generation | Retrieval-Augmented Generation (RAG) |
| F4 | **REASON** | Plan sections, approach (template/hybrid/fresh), references, density target | Chain-of-thought planning |
| F5 | **CALL** | Discover available tools; cross-reference existing artifacts for reuse | Tool use / function calling |
| F6 | **PRODUCE** | Generate the artifact following builder instructions and the F4 plan | Inference / generation |
| F7 | **GOVERN** | Run 6 universal hard gates (H01-H06) + kind-specific gates; score 0-10 | Structural validation / quality gate |
| F8 | **COLLABORATE** | Save to correct pillar dir; compile .md -> .yaml; git commit; send signal | Persistence + observability |

## Optional Sub-Functions

| Sub-fn | When | Purpose |
|--------|------|---------|
| F3b PERSIST | New entities discovered | Write entity_memory and learning_record |
| F3c GROUND | Sources cited | Record path, confidence, freshness per source |
| F7b LEARN | After scoring | Capture reward/regression signals for next run |
| F7c COUNCIL | Score >= 9.5 or `requires_council: true` | Cross-provider jury scores independently (anti-sycophancy) |

## The Leverage Principle (5 Words In)

```text
User: "make me a landing page"    <-- 5 words

F1 CONSTRAIN:  kind=landing_page, pillar=P05, max=32KB
F2 BECOME:     landing-page-builder loaded (12 ISOs)
F3 INJECT:     10 context sources (brand, examples, KCs)
F4 REASON:     12 sections planned, mobile-first, Tailwind
F5 CALL:       3 similar artifacts found for reference
F6 PRODUCE:    complete HTML (responsive, dark mode, SEO)
F7 GOVERN:     7 hard gates passed, structural score 9/10
F8 COLLABORATE: saved, compiled, committed, signaled

Output: production-ready, schema-valid landing page      <-- governed artifact
```

The user never sees F1-F5. The pipeline absorbs the knowledge gap between user intent and production quality.

## Mode A vs Mode B

| Dimension | Mode A (monolithic) | Mode B (decomposed) |
|-----------|--------------------|--------------------|
| Who runs F1-F8 | One frontier model end-to-end | Split: Opus/Sonnet (F1-F4), cheap model (F6), tools (F7-F8) |
| When | Model tier = `full_8f` (Opus, Sonnet) | Model tier = `f6_generation` (Haiku, Gemini Flash) |
| Token cost | ~8K-15K tokens per artifact | ~5K tokens split across tiers |
| Bridge artifact | N/A | `prompt_package` -- portable Markdown spec for Stage 2 |
| Stress test result | 10/10 structural score (Opus Mode A) | 9/10 structural score (Haiku Mode B) -- 3-5x cheaper |

## Mode B Stages

```text
Stage 1 THINK   (Opus/Sonnet)    ~2K tokens  --> prompt_package
Stage 2 GENERATE (any model)     ~3K tokens  <-- reads prompt_package
Stage 3 VALIDATE (tools only)    0 tokens    --> cex_doctor + cex_compile + git
```

## Universal Hard Gates (F7)

| Gate | Check | Fail Condition |
|------|-------|----------------|
| H01 | Frontmatter parses as valid YAML | Any parse error |
| H02 | ID matches filename stem | Mismatch between `id:` and filename |
| H03 | Kind matches target kind | Wrong kind value |
| H04 | `quality: null` | Any non-null value (self-scoring blocked) |
| H05 | Required fields present | Any required field missing |
| H06 | Body <= max_bytes for kind | Exceeds byte cap |

## Why Every Task, Not Just Builds

8F is NOT a build checklist. Every task activates it:
- **Research**: F1 scopes the domain, F3 loads prior KCs, F7 verifies source quality
- **Analysis**: F4 plans the analytical approach, F6 structures findings, F8 commits to memory
- **Orchestration**: F4 plans waves, F5 validates dispatch, F7 checks handoff completeness

## Key Terms

| Term | Meaning |
|------|---------|
| prompt_package | Portable Markdown file bridging Mode B Stage 1 and Stage 2 |
| structural score | 0-10 deterministic quality score computed by tools at 0 token cost |
| H01-H06 | Universal hard gates that every artifact must pass (any fail = reject) |
| density target | 0.85 minimum information density (tables > bullets > prose) |
| `full_8f` tier | Model capable of running F1-F8 autonomously (Opus, Sonnet) |

## Further Reading

| Artifact | Why |
|----------|-----|
| [[kc_ep01_what_is_cexai]] | What CEXAI is and why it exists |
| [[kc_ep03_twelve_pillars]] | The 12 pillars that F1 CONSTRAIN resolves against |
| [[p01_kc_8f_pipeline]] | Full canonical 8F KC with depth on each function |
| [[ep01_driver_what_is_cexai]] | Ep01 roteiro (prerequisite episode) |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_8f_pipeline]] | sibling | 0.28 |
| [[p06_kind_cex_artifact_type]] | downstream | 0.26 |
| [[agent_card_engineering_nucleus]] | downstream | 0.26 |
| [[report_intent_resolution_value_prop]] | related | 0.26 |
| [[p01_faq_cex_common_questions]] | related | 0.26 |
| [[p11_fb_landing_page]] | downstream | 0.25 |
| [[kind-builder]] | downstream | 0.25 |
| [[bld_architecture_kind]] | downstream | 0.25 |
| [[p11_fb_user_model]] | downstream | 0.25 |
| [[p01_kc_cex_project_overview]] | sibling | 0.25 |
