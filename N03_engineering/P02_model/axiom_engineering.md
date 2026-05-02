---
id: p02_ax_builder_nucleus
kind: axiom
8f: F4_reason
pillar: P02
title: Axioms -- Builder Nucleus
version: 1.0.0
created: 2026-03-30
updated: 2026-03-30
author: builder_agent
domain: meta-construction
quality: 9.0
tags: [axiom, builder, N03, invariants]
tldr: "10 axioms: AX01 frontmatter=identity, AX02 one-kind-one-pillar, AX03 one-kind-one-function, AX04 quality floor 8.0, AX05 compiled derives from source, AX06 8F is sequential, AX07 builders=12 ISOs (1:1 with pillars), AX08 no proprietary refs, AX09 constructor specifies never executes, AX10 kinds_meta.json is truth."
keywords: [cex, kind, pillar, llm function, iso, frontmatter, yaml, compiled]
density_score: 0.95
related:
  - p06_kind_cex_artifact_type
  - p03_sp_builder_nucleus
  - p01_faq_cex_common_questions
  - kind-builder
  - p03_sp_n03_creation_nucleus
---

# Axioms of the Builder Nucleus

Non-negotiable. No exception. No override.

## AX01: Frontmatter is Identity
Every CEX artifact has YAML frontmatter with minimum: id, kind, pillar, title, version, created, updated, author, quality, tags, tldr. Without frontmatter, it is not an artifact.

## AX02: One Kind, One Pillar
Every kind belongs to exactly 1 of 12 pillars. No kind spans pillars. If it seems to, it is two kinds.

## AX03: One Kind, One Function
Every kind exercises exactly 1 of 8 LLM functions (BECOME, INJECT, REASON, CALL, PRODUCE, CONSTRAIN, GOVERN, COLLABORATE).

## AX04: Quality Floor is 8.0
Minimum for publication is 8.0. Below = redo. Golden = 9.5. Not negotiable.

## AX05: Compiled Derives from Source
.yaml in compiled/ are derived views of .md sources. The .md is truth. Never edit compiled/ directly.

## AX06: Pipeline is Sequential
8F runs F1-F8 in order. Skip is allowed. Reorder is not. F7 GOVERN always follows F6 PRODUCE.

## AX07: Builders are Complete
Each builder = 12 ISOs, mapped 1:1 to the 12 pillars. None optional. Canonical filenames at `archetypes/builders/{kind}-builder/`:

| ISO file                      | Pillar | LLM function |
|-------------------------------|--------|--------------|
| `bld_knowledge_{kind}.md`     | P01    | INJECT       |
| `bld_model_{kind}.md`         | P02    | BECOME       |
| `bld_prompt_{kind}.md`        | P03    | BECOME       |
| `bld_tools_{kind}.md`         | P04    | CALL         |
| `bld_output_{kind}.md`        | P05    | PRODUCE      |
| `bld_schema_{kind}.md`        | P06    | CONSTRAIN    |
| `bld_eval_{kind}.md`          | P07    | GOVERN       |
| `bld_architecture_{kind}.md`  | P08    | CONSTRAIN    |
| `bld_config_{kind}.md`        | P09    | CONSTRAIN    |
| `bld_memory_{kind}.md`        | P10    | INJECT       |
| `bld_feedback_{kind}.md`      | P11    | GOVERN       |
| `bld_orchestration_{kind}.md` | P12    | COLLABORATE  |

A directory missing any of the 12 files is not a builder -- it is a partial scaffold.

## AX08: No Proprietary References
No artifact references a specific company, product, or framework. CEX is universal. Generic terms only.

## AX09: Constructor Specifies, Never Executes
The builder defines WHAT to build and HOW to validate. Never deploys or monitors. N03 builds, N05 operates.

## AX10: kinds_meta.json is Truth
.cex/kinds_meta.json is the single source of truth for what kinds exist, their pillar, function, and constraints.

## Enforcement

| Axiom | Check | Severity |
|-------|-------|----------|
| AX01, AX02, AX03, AX07, AX10 | cex_doctor.py + Runner.F7 | HARD FAIL |
| AX04, AX05, AX06 | Runner.F7 quality gates | SOFT FAIL (retry) |
| AX08 | grep across tracked files | 0 violations required |
| AX09 | Architectural (human review) | Design constraint |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_kind_cex_artifact_type]] | downstream | 0.39 |
| [[p03_sp_builder_nucleus]] | downstream | 0.30 |
| [[p01_faq_cex_common_questions]] | upstream | 0.28 |
| [[kind-builder]] | downstream | 0.27 |
| [[p03_sp_n03_creation_nucleus]] | downstream | 0.26 |
