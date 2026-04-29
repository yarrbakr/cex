---
id: workflow_mode_b_stress_gemini
kind: workflow
pillar: P12
version: 1.0.0
created: 2026-04-29
updated: 2026-04-29
author: gemini-builder
title: "Mode B Stress Test Gemini Cross-Runtime Workflow"
mission_name: mode-b-stress-gemini
goal: "Validate gemini-flash as F6 generation tier by executing Mode B pipeline for 5 artifact kinds and reporting structural_score per kind"
execution_mode: sequential
steps_count: 4
error_recovery: retry
max_retries: 2
timeout_ms: 600000
spawn_delay_ms: 5000
quality: null
tags:
  - stress_test
  - gemini
  - mode_b
  - workflow
  - P12
tldr: "4-step sequential workflow: Stage1 THINK (Sonnet writes 5 prompt_packages) -> Stage2 GENERATE (gemini-flash F6 for each) -> Stage3 VALIDATE (cex_doctor + cex_compile) -> Stage4 REPORT (consolidation table)."
density_score: 0.88
related:
  - p12_wf_8f_pipeline
  - p01_kc_workflow
  - workflow-builder
---

## Mission Overview
This workflow validates gemini-flash (f6_generation tier) as a drop-in F6 PRODUCE executor in the Mode B decomposed 8F pipeline. The mission produces 5 artifacts across different kinds, measures structural_score for each, and determines cross-runtime parity with Claude Sonnet as baseline. By isolating the generation step (F6) from the preceding orchestration (F1-F4) and subsequent validation (F7-F8), we verify the Gemini CLI's reliability in high-throughput autonomous environments.

## Steps

### Step 1: stage1_think
| Field | Value |
|-------|-------|
| id | stage1_think |
| agent | sonnet-orchestrator |
| action | Run F1-F4 for each of 5 kinds; write 5 prompt_packages to .cex/runtime/packages/ |
| input | 5 kind names: knowledge_card, agent, system_prompt, workflow, scoring_rubric |
| output | 5 files: pp_gemini_{kind}.md in .cex/runtime/packages/ |
| signal | stage1_think_complete |
| depends_on | [] |
| timeout_ms | 120000 |
| on_failure | abort |

### Step 2: stage2_generate
| Field | Value |
|-------|-------|
| id | stage2_generate |
| agent | gemini-flash-builder |
| action | For each prompt_package, invoke gemini CLI and save artifact to stress_toolchain/artifacts/ |
| input | 5 prompt_packages from .cex/runtime/packages/ |
| output | 5 files: gemini_{kind}_sample.md in .cex/experiments/stress_toolchain/artifacts/ |
| signal | stage2_generate_complete |
| depends_on | [stage1_think] |
| timeout_ms | 300000 |
| on_failure | retry |

### Step 3: stage3_validate
| Field | Value |
|-------|-------|
| id | stage3_validate |
| agent | cex-doctor-validator |
| action | Run cex_doctor.py + cex_compile.py on each generated artifact; record PASS/FAIL per kind |
| input | 5 generated artifacts from stress_toolchain/artifacts/ |
| output | Validation report: structural_score, doctor status, compile status per artifact |
| signal | stage3_validate_complete |
| depends_on | [stage2_generate] |
| timeout_ms | 120000 |
| on_failure | skip_failed |

### Step 4: stage4_report
| Field | Value |
|-------|-------|
| id | stage4_report |
| agent | n07-orchestrator |
| action | Consolidate results into summary table; compute overall pass rate; write to stress_results.tsv |
| input | Validation report from Stage 3 |
| output | Summary table: kind, runtime, bytes, doctor, compile, structural_score |
| signal | mode_b_gemini_complete |
| depends_on | [stage3_validate] |
| timeout_ms | 60000 |
| on_failure | abort |

## Wave Plan
| Wave | Steps | Parallelism |
|------|-------|-------------|
| wave_0 | stage1_think | sequential (1 step) |
| wave_1 | stage2_generate | sequential (1 step, depends on wave_0) |
| wave_2 | stage3_validate | sequential (1 step, depends on wave_1) |
| wave_3 | stage4_report | sequential (1 step, depends on wave_2) |

## Error Recovery Strategy
| Error Type | Recovery Action | Max Retries |
|------------|----------------|-------------|
| Gemini CLI timeout | retry with 60s backoff | 2 |
| Frontmatter parse failure | skip artifact, log error | 0 |
| Doctor FAIL | proceed to compile anyway, record FAIL | 0 |
| Compile error | record error in report, continue | 0 |
| Agent spawn failure | restart specific step in wave | 1 |

## Pass Criteria
| Metric | Target | Minimum |
|--------|--------|---------|
| Artifacts generated | 5/5 | 4/5 |
| Doctor PASS rate | >= 80% | >= 60% |
| Compile success rate | >= 80% | >= 60% |
| structural_score avg | >= 0.75 | >= 0.60 |
| Generation latency | < 30s/artifact | < 60s/artifact |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p12_wf_8f_pipeline]] | upstream | 0.55 |
| [[p01_kc_workflow]] | upstream | 0.45 |
| [[workflow-builder]] | upstream | 0.42 |
| [[p12_wf_stress_sample]] | sibling | 0.40 |
| [[n01_agent_gemini_flash]] | executor | 0.38 |
