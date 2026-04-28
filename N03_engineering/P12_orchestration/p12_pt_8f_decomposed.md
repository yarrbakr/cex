---
id: p12_pt_8f_decomposed
kind: pipeline_template
pillar: P12
title: "Pipeline: 8F Decomposed (Multi-Tier)"
scenario: infra
stages:
  - role: analyst
    model_tier: high
    optional: false
  - role: coder
    model_tier: low
    optional: false
  - role: reviewer
    model_tier: medium
    optional: false
  - role: tester
    model_tier: low
    optional: false
revision_loop:
  max_iterations: 2
  escalation_target: n07
quality_gates:
  mandatory: [reviewer, tester]
  priority_order: [quality, implementation, tests]
version: 1.0.0
quality: null
tags: [pipeline, 8f-decomposition, multi-tier, infra, scenario_indexed]
tldr: "3-stage 8F decomposition: THINK (F1-F4, Opus/Sonnet) -> GENERATE (F6, any model) -> VALIDATE (F7-F8, tool council). Enables cheap models for artifact production."
related:
  - spec_8f_decompose
  - p06_if_prompt_package
  - p08_dg_8f_decomposed
  - p07_sr_structural_score_v2
  - 8f-reasoning
---

## Scenario

Use this pipeline when the executing model is NOT a full_8f tier model (Opus/Sonnet).
The decomposed path routes thinking to a capable model, generation to a cheap model,
and validation to the tool council (zero LLM cost). The monolithic path (full_8f tier
runs F1-F8 end-to-end) remains the default for Opus/Sonnet and is unaffected.

Routing rule: if `nucleus_models.yaml` tier == full_8f, run monolithic. Otherwise decompose.

## Stage Sequence

| Order | Role | Stage | Tier | Optional | Gate |
|-------|------|-------|------|----------|------|
| 1 | analyst | THINK (F1-F4) | high | No | prompt package valid per [[p06_if_prompt_package]] |
| 2 | coder | GENERATE (F6) | low | No | artifact exists on disk |
| 3 | reviewer | VALIDATE (F7) | medium | No | structural_score >= 7/10 via tool council |
| 4 | tester | VALIDATE (F8) | low | No | git commit + signal complete |

Stage 1 (analyst): full_8f tier only (Opus/Sonnet). Resolves kind, loads 12 ISOs, assembles context, writes prompt package to `.cex/runtime/packages/{target_id}_package.md`.
Stage 2 (coder): any tier (Haiku/Flash preferred). Reads package, fills template, writes artifact.
Stage 3 (reviewer): tool council -- cex_doctor.py + cex_score.py --structural-only + cex_compile.py.
Stage 4 (tester): if all pass, git commit + signal. If fail, route to Stage 2 with feedback.

## Revision Loop

Max iterations: 2. Triggered on reviewer or tester gate fail. Escalates to n07 after 2 retries.

Feedback: failing checks from cex_doctor + cex_score appended as `## FEEDBACK` to the prompt package. Stage 2 corrects against specific failures only.

Error handling:
- Stage 1 fail: ABORT -- ambiguous task, escalate to GDP via n07.
- Stage 2 fail after 2 retries: escalate to full_8f tier.
- Stage 3 fail: return specific failing checks to Stage 2.

## Quality Gates

Mandatory: reviewer + tester. Priority: quality > implementation > tests.

Structural Score v2 (10-point deterministic, zero LLM cost):

| # | Check | Tool | Fail Action |
|---|-------|------|-------------|
| 1-6 | frontmatter_valid, density_above_085, wikilinks_resolve, compile_clean, ascii_clean, size_under_cap | cex_doctor.py + cex_compile.py + cex_sanitize.py | return to Stage 2 |
| 7-8 | has_related, has_tags | cex_score.py L1 | return to Stage 2 |
| 9 | artifact_on_disk | path check | BLOCKING -- escalate to n07 |
| 10 | structural_score >= 7 | computed | return to Stage 2 |

## Instantiation

```python
from cex_sdk.pipeline import Pipeline
pl = Pipeline.from_template('p12_pt_8f_decomposed.yaml')
result = pl.run(
    task='produce kind=knowledge_card, pillar=P01, target=kc_react_patterns',
    routing_tier='f6_generation'
)
```

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_8f_decompose]] | upstream | 0.95 |
| [[p06_if_prompt_package]] | upstream | 0.90 |
| [[p08_dg_8f_decomposed]] | sibling | 0.75 |
| [[p07_sr_structural_score_v2]] | downstream | 0.65 |
| [[8f-reasoning]] | upstream | 0.60 |
| [[pipeline_template_n03]] | sibling | 0.40 |
| [[n07-orchestrator]] | related | 0.35 |
