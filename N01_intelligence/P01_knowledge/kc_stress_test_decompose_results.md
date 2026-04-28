---
id: kc_stress_test_decompose_results
kind: knowledge_card
pillar: P01
title: "STRESS_TEST_DECOMPOSE: Multi-Runtime 8F Capability Matrix"
version: "1.0.0"
created: "2026-04-28"
updated: "2026-04-28"
author: "knowledge-card-builder"
domain: multi-runtime AI evaluation
quality: null
tags: [stress-test, 8f-decompose, routing, benchmark, multi-runtime, capability-matrix]
tldr: "Opus+Sonnet: 10/10 all 9 tasks Mode A. Haiku: 9/10 all 9 tasks Mode A (old 2/6 was handoff format bug). Ollama Mode B: 7/10 at 574s/task. Gemini free tier: unusable (25min hang). Handoff format is the critical variable."
when_to_use: "Selecting LLM tier and mode for a CEX task; routing decisions in nucleus_models.yaml; validating 8F pipeline coverage per model"
keywords: [8f pipeline model, stress test decompose, haiku mode A, ollama mode B, routing truth table]
long_tails:
  - "which Claude model handles full 8F autonomously"
  - "ollama llama3 8b stress test results cex pipeline"
  - "haiku broken handoff format fix"
axioms:
  - "ALWAYS use Mode A for Claude models -- decomposition adds zero lift and extra complexity"
  - "NEVER use Gemini free tier for CEX grid tasks -- hangs 25min+, no workaround"
  - "IF task is T01-T04 AND runtime is Ollama THEN use Mode B with canonical handoff format"
  - "ALWAYS include 'task: dispatch' + '# Task for N0X' anchors in any handoff -- fixes Haiku pass rate from 2/9 to 9/9"
linked_artifacts:
  primary: spec_stress_test_decompose
  related: [spec_8f_decompose, p02_fc_cex_model_fallback, decision_record_runtime_coverage, p01_kc_claude_model_capabilities_2026]
density_score: 0.91
data_source: "stress_results.tsv + session_20260428_v1_5 MEMORY"
related:
  - p02_fc_cex_model_fallback
  - claude_vs_free_decision_matrix
  - decision_record_runtime_coverage
  - p01_kc_claude_model_capabilities_2026
  - kc_ollama_deployment_guide
  - spec_infinite_bootstrap_loop
  - p01_kc_spawn_config
  - token_efficiency_gap_map
  - p02_fb_model_cascade
  - p02_mc_claude_opus_4
---

# STRESS_TEST_DECOMPOSE: Multi-Runtime 8F Capability Matrix

## Executive Summary

9 task types (T01-T09) x 4 models x 3 modes tested. Opus and Sonnet achieve 10/10 on all 9 tasks in Mode A (full autonomy). Haiku achieves 9/10 on all 9 tasks in Mode A -- prior 2/6 failure was a handoff format bug, not model incapability. Ollama (llama3.1:8b) requires Mode B (decomposed prompt packages) to reach 7/10 and runs at 574s/task on CPU-only hardware. The critical finding: **handoff format determines pass rate more than model capability**.

## Spec Table

| Dimension | Value |
|-----------|-------|
| Experiment | STRESS_TEST_DECOMPOSE (8F Decompose Mission) |
| Task types | 9 (T01-T09: KC, system prompt, agent, rubric, pipeline, workflow, fix, score-evolve, audit) |
| Modes tested | A=full autonomy, B=decomposed prompt packages, C=minimal direct generation |
| Models tested | Opus, Sonnet, Haiku (Claude), llama3.1:8b (Ollama), Gemini (skipped) |
| F-stage count | 8 (F1 CONSTRAIN through F8 COLLABORATE) |
| Pass threshold | 7/10 publish, 8/10 pool, 9.5/10 golden |
| Ollama speed | 3.2 tok/s = ~574s/task (CPU-only; GPU SM_120 unsupported) |

## Patterns (What Works)

| Model | Mode | Tasks | Avg Score | F-stages | Speed |
|-------|------|-------|-----------|----------|-------|
| Opus | A | 9/9 | 10.0 | 100% (72/72) | fast |
| Sonnet | A | 9/9 | 10.0 | 100% (72/72) | fast |
| Haiku | A | 9/9 | 9.0 | 96% (69/72) | fast |
| Haiku | B | 9/9 | 9.0 | 100% (72/72) | fast |
| Ollama | B | 1/9 | 7.0 | 100% (8/8) | 574s |
| Ollama | C | 1/6 | 6.0 | 50% (4/8) | 557s |

- **Haiku production-viable**: 9/10 across ALL task types in Mode A; ~10x cheaper than Opus
- **Decompose lifts Ollama**: Mode B adds ~1 point over Mode C for simple tasks
- **Canonical handoff format**: `task: dispatch` + `# Task for N0X` anchors fixed Haiku 2/9 -> 9/9
- **F2 skip on repair tasks**: T07/T08/T09 show F2=0 (no builder ISO needed) -- correct, not a bug

## Anti-Patterns (What Fails)

| Failure | Root Cause | Impact |
|---------|-----------|--------|
| Haiku old 2/6 result | Non-standard handoff format, not model limit | False routing to higher tier |
| Gemini free tier | 25min+ hang on "Thinking..." in solo + grid | Total unusability |
| Ollama Mode A | Model cannot orchestrate full 8F without structure | Score below threshold |
| Ollama CPU speed | SM_120 not supported in Ollama; no GPU offload | 10min/task, impractical for grid |
| Ollama T05+ | Complex/workflow tasks fail even Mode B | Needs cloud model |

## Application -- Routing Truth Table

| Task Type | Opus | Sonnet | Haiku | Ollama (B) | Ollama (C) |
|-----------|------|--------|-------|------------|------------|
| T01 Simple KC | 10 | 10 | 9 | 7 | 6 |
| T02 System prompt | 10 | 10 | 9 | pending | pending |
| T03 Agent scaffold | 10 | 10 | 9 | pending | pending |
| T04 Scoring rubric | 10 | 10 | 9 | pending | pending |
| T05 Pipeline template | 10 | 10 | 9 | pending | N/A |
| T06 Full workflow | 10 | 10 | 9 | pending | N/A |
| T07 Fix broken | 10 | 10 | 9 | pending | N/A |
| T08 Score evolve | 10 | 10 | 9 | pending | N/A |
| T09 Cross-ref audit | 10 | 10 | 9 | pending | N/A |

**Routing decision matrix:**
- Cost-first: use Haiku for all tasks (9/10, ~10x cheaper than Opus)
- Quality-first: Opus or Sonnet (10/10, identical results)
- Free tier: Ollama Mode B for T01-T04 only; skip T05+
- Gemini: skip free tier entirely; re-evaluate on paid tier

## References

- [[spec_stress_test_decompose]] -- experiment spec + methodology
- [[spec_8f_decompose]] -- 8F decomposition pipeline design
- [[p02_fc_cex_model_fallback]] -- fallback chain config
- [[decision_record_runtime_coverage]] -- routing architecture ADR
- [[p01_kc_claude_model_capabilities_2026]] -- model capability reference
- Source: stress_results.tsv (`.cex/experiments/`)
- Related benchmark: [[kc_benchmark_tool_vs_llm]]
- https://docs.anthropic.com/en/docs/about-claude/models/overview


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p02_fc_cex_model_fallback]] | downstream | 0.36 |
| [[claude_vs_free_decision_matrix]] | downstream | 0.33 |
| [[decision_record_runtime_coverage]] | downstream | 0.30 |
| [[p01_kc_claude_model_capabilities_2026]] | sibling | 0.28 |
| [[kc_ollama_deployment_guide]] | sibling | 0.28 |
| [[spec_infinite_bootstrap_loop]] | related | 0.27 |
| [[p01_kc_spawn_config]] | sibling | 0.26 |
| [[token_efficiency_gap_map]] | sibling | 0.26 |
| [[p02_fb_model_cascade]] | downstream | 0.25 |
| [[p02_mc_claude_opus_4]] | downstream | 0.24 |
