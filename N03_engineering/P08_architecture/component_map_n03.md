---
id: p08_cm_n03
kind: component_map
8f: F4_reason
pillar: P08
title: "Component Map -- N03 Engineering System"
version: 1.0.0
created: 2026-04-17
author: n03_engineering
domain: artifact-construction
quality: 9.1
tags: [component-map, N03, architecture, dependencies, 8F, builders, system]
tldr: "Dependency map of all N03 engineering system components: builders (259), SDK tools (78), quality infrastructure, schema layer, and runtime artifacts. Shows how components compose to produce the 8F pipeline execution."
keywords: [nucleus_def, agent_card, agent_package, bld_manifest, bld_instruction, bld_schema, bld_template, quality_gates]
density_score: 0.92
updated: "2026-04-17"
related:
  - bld_architecture_kind
  - p06_kind_cex_artifact_type
  - bld_instruction_kind
  - p01_faq_cex_common_questions
  - bld_output_template_builder
---

# Component Map: N03 Engineering System

## System Overview

N03's engineering system is a layered composition of builders, tools, schemas, and protocols.
This map shows dependencies, not just inventory. Understanding the dependency graph prevents
build failures from missing prerequisites and enables confident refactoring.

## Layer 0: Identity (Sin Lens Layer)

```
N03_engineering/P02_model/agent_engineering.md
  |-- nucleus_def_n03.md          (machine-readable identity)
  |-- agent_card_n03.md           (deployment card)
  `-- agent_package_n03.md        (packaged configuration)

N03_engineering/rules/n03-8f-enforcement.md
  |-- Enforces: 8F mandatory for all builds
  `-- Source: .claude/rules/8f-reasoning.md
```

## Layer 1: Schema Foundation (P06)

The schema layer is the CONTRACT layer. All other layers depend on it.

```
P06_schema/
  |-- input_schema_build_contract.md   <- BUILD ENTRY POINT CONTRACT
  |-- validation_schema_artifact.md    <- OUTPUT VALIDATION CONTRACT
  |-- type_def_cex_types.md            <- TYPE SYSTEM (Kind, Pillar, Nucleus, Quality...)
  |-- interface_builder_protocol.md    <- BUILDER BILATERAL CONTRACT
  |-- enum_def_build_actions.md        <- CONSTANTS (BUILD_ACTION, PILLAR, NUCLEUS...)
  `-- api_reference_8f_pipeline.md     <- F1-F8 CALLABLE INTERFACE

Dependencies: none (foundation layer)
Depended on by: ALL other layers
```

## Layer 2: Builder Runtime (archetypes/)

The builders are the execution engine. 301 builders, each with 12 ISOs mapped 1:1 to the 12 pillars (pillar identity IS ISO identity).

```
archetypes/builders/
  {kind}-builder/                       (301 directories)
    |-- bld_knowledge_{kind}.md         (P01 / F3 INJECT)     domain knowledge
    |-- bld_model_{kind}.md             (P02 / F2 BECOME)     builder identity
    |-- bld_prompt_{kind}.md            (P03 / F2 BECOME)     builder system prompt
    |-- bld_tools_{kind}.md             (P04 / F5 CALL)       tools + data sources
    |-- bld_output_{kind}.md            (P05 / F6 PRODUCE)    output template
    |-- bld_schema_{kind}.md            (P06 / F1 CONSTRAIN)  formal schema
    |-- bld_eval_{kind}.md              (P07 / F7 GOVERN)     examples + anti-examples
    |-- bld_architecture_{kind}.md      (P08 / F1 CONSTRAIN)  component map + boundaries
    |-- bld_config_{kind}.md            (P09 / F1 CONSTRAIN)  naming, paths, size limits
    |-- bld_memory_{kind}.md            (P10 / F3 INJECT)     learned patterns
    |-- bld_feedback_{kind}.md          (P11 / F7 GOVERN)     hard gates + scoring
    `-- bld_orchestration_{kind}.md     (P12 / F8 COLLABORATE) crew roles + handoff

Dependencies: P06 schema layer (contracts), N00_genesis (archetypes)
```

## Layer 3: SDK Motor (cex_sdk/)

Python tools that execute the pipeline and manage artifacts.

```
cex_sdk/
  |-- cex_8f_motor.py          (intent -> kind -> plan; 1385L)
  |-- cex_8f_runner.py         (full 8F execution; F1->F8)
  |-- cex_compile.py           (.md -> .yaml; post-F8)
  |-- cex_doctor.py            (artifact health scan)
  |-- cex_retriever.py         (TF-IDF similarity; F3 INJECT)
  |-- cex_score.py             (5D scoring; F7 GOVERN)
  |-- cex_hooks.py             (pre-commit validation)
  |-- signal_writer.py         (F8 signal write)
  |-- cex_sanitize.py          (ASCII compliance)
  `-- cex_query.py             (TF-IDF builder discovery)

Dependencies: P06 type_def, enum_def; .cex/kinds_meta.json
```

## Layer 4: Quality Infrastructure (P07 + P11)

```
P07_evals/
  |-- scoring_rubric_n03.md    (5D scoring model)
  |-- llm_judge_n03.md         (L3 semantic evaluation)
  |-- regression_check_n03.md  (drift detection)
  `-- golden_test_n03.md       (expected output tests)

P11_feedback/
  |-- quality_gate_n03.md      (H01-H07 hard gates + 12LP)
  |-- bugloop_n03.md           (autonomous error correction)
  `-- self_improvement_loop_n03.md  (quality flywheel)

Dependencies: P06 validation_schema; cex_sdk motor+score
Depended on by: every F7 GOVERN call
```

## Layer 5: Knowledge Base (P01)

```
P01_knowledge/
  |-- kc_8f_pipeline_implementation.md  (8F implementation details)
  |-- kc_construction_laws.md           (build quality laws)
  |-- kc_cex_tooling_master.md          (tool reference)
  |-- kc_engineering_vocabulary.md      (controlled vocabulary KC)
  `-- [+ 10 more KCs]

N00_genesis/P01_knowledge/library/kind/
  |-- kc_{kind}.md  (424 kind KCs; loaded at F3 INJECT)

Dependencies: none (base layer)
Depended on by: F3 INJECT in every 8F run
```

## Dependency Flow (Build Request -> Artifact)

```
User/N07 intent
    |
    v
cex_8f_motor.py (intent -> kind + plan)
    |
    v [F1 CONSTRAIN]
.cex/kinds_meta.json + P06 type_def + P06 enum_def
    |
    v [F2 BECOME]
archetypes/builders/{kind}-builder/ (12 ISOs, 1:1 with pillars)
    |
    v [F3 INJECT]
P01_knowledge/kc_{kind}.md + examples + brand_config
    |
    v [F6 PRODUCE]
draft artifact (frontmatter + body)
    |
    v [F7 GOVERN]
P11_feedback/quality_gate_n03.md -> P07_evals/scoring_rubric_n03.md
    |
    v [F8 COLLABORATE]
N03_engineering/P{xx}/{kind}_{name}.md (saved artifact)
    |
    cex_compile.py -> compiled/.yaml
    signal_writer.py -> .cex/runtime/signals/
    git commit
```

## Component Count Summary

| Layer | Component Type | Count |
|-------|---------------|-------|
| L0 | Identity artifacts | 3 |
| L1 | Schema contracts | 6+ |
| L2 | Builder ISOs (12 per builder, 1:1 with pillars) | 301 builders x 12 = 3,612 |
| L3 | SDK Python tools | 78 |
| L4 | Quality infrastructure artifacts | 7 |
| L5 | Knowledge cards | 424+ |
| Runtime | Handoffs, signals, PIDs | variable |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_architecture_kind]] | related | 0.37 |
| [[p06_kind_cex_artifact_type]] | upstream | 0.36 |
| [[bld_instruction_kind]] | upstream | 0.29 |
| [[p01_faq_cex_common_questions]] | upstream | 0.28 |
| [[bld_output_template_builder]] | upstream | 0.28 |
