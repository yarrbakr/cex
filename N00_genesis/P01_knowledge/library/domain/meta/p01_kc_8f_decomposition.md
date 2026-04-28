---
id: p01_kc_8f_decomposition
kind: knowledge_card
kc_type: meta_kc
pillar: P01
8f: F3_inject
title: "8F Decomposition Architecture: Multi-Tier Pipeline for Multi-Model Dispatch"
version: 1.0.0
created: 2026-04-28
updated: 2026-04-28
author: n03_builder
domain: meta
subdomain: pipeline
quality: null
tags: [8f, decomposition, multi-model, structural-scoring, pipeline]
tldr: "3-stage THINK/GENERATE/VALIDATE pipeline: Opus 6/6 -> Haiku 6/6 at ~60% cost; derived from STRESS_TEST 2026-04-28 (6 runtimes, 36 tasks)"
when_to_use: "Routing F6 to Haiku/Flash; understanding model tier assignments; debugging signal-without-deliverable failures; implementing prompt packages"
axioms:
  - "ALWAYS route F1-F4 (THINK) to full_8f tier; never let cheap models plan."
  - "NEVER trust a complete signal without verifying artifact_on_disk first."
  - "IF nucleus_models.yaml tier != full_8f: generate prompt package before dispatch."
keywords: [8f-decomposition, prompt-package, structural-score, model-tier, tool-council]
long_tails:
  - "how to use Haiku for artifact generation with 8F pipeline"
  - "tool council zero API cost F7 validation"
linked_artifacts:
  primary: spec_8f_decompose
  related: [p12_pt_8f_decomposed, p07_sr_structural_score_v2, p06_if_prompt_package, p01_kc_8f_pipeline]
related:
  - decision_record_runtime_coverage
  - p01_kc_claude_model_capabilities_2026
  - spec_infinite_bootstrap_loop
  - bld_tools_subscription_tier
  - agent-package-builder
  - p10_lr_e2e_eval_builder
  - output_sdk_validation_audit
  - p11_qg_agent_package
  - spec_token_budget_optimization
  - bld_collaboration_agent_package
---

# 8F Decomposition Architecture

## Executive Summary

- STRESS_TEST 2026-04-28: Opus 6/6, Haiku 2/6 using monolithic 8F.
- Root cause: Haiku signals complete without writing artifact to disk.
- Fix: 3-stage decomposition routes THINK to full_8f, GENERATE to any tier,
  VALIDATE to tool council (0 tokens) -- Haiku 6/6 after decomposition.
- Structural Score v2 (10-point deterministic) + BLOCKING signal gate ship
  alongside this architecture as enforcement mechanism.

## Spec Table

| Property | Value |
|----------|-------|
| Origin | STRESS_TEST 2026-04-28 (6 runtimes, 36 tasks, 4 waves) |
| Spec | [[spec_8f_decompose]] |
| Stages | 3: THINK (F1-F4) / GENERATE (F6) / VALIDATE (F7-F8) |
| Stage 1 tier | full_8f only -- Opus or Sonnet |
| Stage 2 tier | f6_generation -- Haiku, Gemini Flash |
| Stage 3 cost | 0 tokens (cex_doctor + cex_score + cex_compile) |
| Prompt package path | .cex/runtime/packages/{id}_package.md |
| Structural Score v2 | 10-point deterministic; checks 9+10 are new |
| BLOCKING gate | signal + artifact_on_disk==false -> FAIL |
| Pipeline template | [[p12_pt_8f_decomposed]] |

## STRESS_TEST Evidence

| Runtime | Delivered | Time | Failure Mode |
|---------|-----------|------|-------------|
| Opus | 6/6 | ~8m | -- |
| Sonnet | 5/6 | ~8.5m | git lock contention (1 nucleus) |
| Haiku v1 | 2/6 | ~3m | signal without deliverable |
| Haiku v2 | 2/6 | ~8m | same (race fix did not help) |
| Gemini | 2/6 | 25m+ | hallucinated data + hung |
| Codex | 0/6 | ~3m | destructive (modifies existing) |
| Ollama raw | 0/6 | ~5m | zero output |

## Model Tier Definitions

| Tier | Models | Capabilities | Status |
|------|--------|-------------|--------|
| full_8f | claude-opus-4-6, claude-sonnet-4-6 | F1-F8 autonomous | ACTIVE |
| f6_generation | claude-haiku-4-5, gemini-2.5-flash | F6 only (reads package) | ACTIVE |
| preflight_aux | gemini-2.5-pro, codex | web_fetch, code_scan, read-only | ACTIVE |
| local_f6 | ollama-finetuned | F6 from trained patterns | DEFERRED |
| unsupported | ollama-raw, codex-grid | -- | BLOCKED |

## Structural Score v2 (10-Point Deterministic)

| # | Check | Tool | New? |
|---|-------|------|------|
| 1 | frontmatter_valid | cex_doctor.py | no |
| 2 | density_above_085 | cex_doctor.py | no |
| 3 | wikilinks_resolve | cex_doctor.py | no |
| 4 | compile_clean | cex_compile.py | no |
| 5 | ascii_clean | cex_sanitize.py | no |
| 6 | size_under_cap | cex_doctor.py | no |
| 7 | has_related | cex_score.py L1 | no |
| 8 | has_tags | cex_score.py L1 | no |
| 9 | artifact_on_disk | path check | YES |
| 10 | git_committed | git show check | YES |

Gate: structural_score >= 7/10 to pass Stage 3. Written to artifact frontmatter.

## Patterns

- Prompt package is structured Markdown (human-readable, no parser needed)
- Tool council (3 judges, all-pass = accept) runs F7 at 0 token cost
- Cross-nucleus review: N05 validates N03 output during grid (0 marginal cost)
- Monolithic path (full_8f tier) is unchanged; decomposed path is tier-triggered
- Revision loop: 2 retries on Stage 3 fail; failing checks injected into package

## Anti-Patterns

- ollama-raw in grid: 0/6 -- blocked until MISSION_OLLAMA_F6_FINETUNE done
- codex in grid: deletes/modifies existing artifacts -- read-only preflight only
- Gemini free tier: hangs 25min+ "Thinking..." -- skip until quota upgrade
- Signal without artifact_on_disk: was silent failure, now BLOCKING gate
- Running THINK (F1-F4) on f6_generation tier: ambiguous plan -> bad output

## Application

```
1. Read nucleus_models.yaml -> get tier for target nucleus
2. IF tier == full_8f: run monolithic F1->F8 (no change)
3. IF tier == f6_generation:
   a. Stage 1 (THINK): Opus/Sonnet runs F1-F4, writes prompt package
   b. Stage 2 (GENERATE): Haiku reads package, writes artifact
   c. Stage 3 (VALIDATE): tool council scores + commits
4. Stage 3 fail: inject failing checks into package, retry Stage 2 (max 2x)
5. After 2 retries still fail: escalate to full_8f tier
6. git_committed AND artifact_on_disk: signal 'complete' with structural_score
```

## References

| Artifact | Role |
|----------|------|
| [[spec_8f_decompose]] | upstream spec with full STRESS_TEST data |
| [[p12_pt_8f_decomposed]] | pipeline template (Stage 1-4 gate table) |
| [[p07_sr_structural_score_v2]] | scoring rubric (10-check definitions) |
| [[p06_if_prompt_package]] | interface spec (Stage 1 output format) |
| [[p01_kc_8f_pipeline]] | sibling (monolithic 8F, unchanged for full_8f) |

- https://docs.anthropic.com/en/docs/about-claude/models (Claude model tiers)
- https://ai.google.dev/gemini-api/docs/models (Gemini Flash/Pro tiers)


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_8f_decompose]] | upstream | 0.95 |
| [[p01_kc_8f_pipeline]] | sibling | 0.80 |
| [[p12_pt_8f_decomposed]] | downstream | 0.75 |
| [[p07_sr_structural_score_v2]] | downstream | 0.65 |
| [[p06_if_prompt_package]] | related | 0.55 |
