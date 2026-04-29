---
id: p12_pt_bug_fix_known
kind: pipeline_template
pillar: P12
title: "Bug Fix Known Pipeline Template"
version: "1.0.0"
quality: null
tags:
  - pipeline_template
  - orchestration
  - bug_fix_known
  - cexai
  - stress_test
tldr: "Declarative multi-agent pipeline for known-bug remediation in the CEXAI stress test domain."
density_score: 0.87
domain: "CEXAI stress test"
---

# Pipeline Template: `bug_fix_known`

This `pipeline_template` defines a compact, scenario-indexed remediation flow for a known defect where reproduction is already available and root-cause search space is bounded. It aligns with [[bld_schema_pipeline_template]], [[bld_knowledge_card_pipeline_template]], and the governance expectations in [[p11_qg_pipeline_template]].

## Stages

| Order | Role | Model Tier | Optional | Purpose |
|------:|------|------------|----------|---------|
| 1 | finder | medium | false | Confirm the reported defect, isolate affected files, and collect reproduction evidence. |
| 2 | debugger | medium | false | Validate known failure mechanics and narrow the exact correction point. |
| 3 | fixer | high | false | Implement the minimal safe change that resolves the defect without widening scope. |
| 4 | reviewer | low | false | Inspect for regressions, style drift, and contract violations. |
| 5 | tester | medium | false | Execute targeted verification and confirm the fix closes the reported path. |

```yaml
stages:
  - role: finder
    model_tier: medium
    optional: false
  - role: debugger
    model_tier: medium
    optional: false
  - role: fixer
    model_tier: high
    optional: false
  - role: reviewer
    model_tier: low
    optional: false
  - role: tester
    model_tier: medium
    optional: false
```

## Quality Gates

The gate model is strict because `bug_fix_known` should optimize for containment, not exploration. Reviewer and tester are mandatory under the canonical `pipeline_template` contract.

```yaml
quality_gates:
  mandatory:
    - reviewer
    - tester
  hard:
    - fix matches reported defect scope
    - no unrelated refactor in same patch
    - reproduction path passes after fix
    - affected tests pass
  soft:
    - patch remains minimal and readable
    - commit narrative is easy to audit
```

## Revision Loop

The retry loop is intentionally shallow. Known bugs should converge quickly; repeated failure escalates back to the coordinating nucleus.

```yaml
revision_loop:
  max_iterations: 3
  escalation_target: nucleus
  trigger_conditions:
    - reviewer rejects patch
    - tester reproduces unresolved failure
    - regression appears in affected area
```

## Related Artifacts

Use [[pipeline-template-builder]] for builder identity, [[bld_instruction_pipeline_template]] for generation constraints, and [[n00_pipeline_template_manifest]] for catalog alignment.

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[pipeline-template-builder]] | builder | 0.53 |
| [[bld_schema_pipeline_template]] | schema | 0.52 |
| [[bld_knowledge_card_pipeline_template]] | sequence source | 0.34 |
| [[p11_qg_pipeline_template]] | governance | 0.49 |