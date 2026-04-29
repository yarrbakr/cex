---
id: ep03_mechanic_twelve_pillar_model
kind: course_module
pillar: P05
nucleus: n04
title: "Episode 03 Mechanic: 12-Pillar Domain Model"
version: 1.0.0
quality: null
tier: mechanic
language: en
module_number: 3
course: cexai_video_series
domain: twelve_pillars_domain_model
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text, code]
episode: 3
series: mechanic
concept: twelve_pillars
analogy_set: [ddd, namespace, module_system]
bloom_levels: [Apply, Analyze]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 2
instructor_led: false
prerequisites: [ep01_mechanic_typed_knowledge_layer]
tldr: "Episode 3 Mechanic: 12 pillars = bounded domain namespaces. Each carries a _schema.yaml. cex_doctor.py enforces pillar placement at compile time. No runtime guessing."
learning_outcomes:
  - id: lo01
    verb: Apply
    bloom_level: Apply
    statement: "Apply the 12-pillar schema to classify an artifact into its correct pillar directory by reading its kind declaration."
  - id: lo02
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze a _schema.yaml to extract frontmatter_required fields, max_bytes constraint, and llm_function for a given kind."
  - id: lo03
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze cex_doctor.py output to identify pillar mismatch errors and resolve them by moving artifacts to the correct P{XX} directory."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "kind=knowledge_card. Correct directory?"
    options: ["P05_output/", "P01_knowledge/", "P12_orchestration/", "P02_model/"]
    correct: [1]
  - id: a02
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "Read P01/_schema.yaml: knowledge_card max_bytes and llm_function?"
  - id: a03
    type: code_task
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "Run cex_doctor.py with a handoff in P01_knowledge/. Paste FAIL line. Correct dir?"
tags: [course_module, video, roteiro, mechanic, twelve_pillars, ddd, schema, cex_doctor, cexai]
related:
  - "[[ep03_driver_twelve_pillars]]"
  - "[[ep01_mechanic_typed_knowledge_layer]]"
  - "[[ep04_mechanic_typed_artifacts_at_scale]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 3, CEXAI Mechanic Series. Audience: developers familiar with DDD,
module systems, or namespace-based architectures. 12 pillars = bounded domain
namespaces with machine-readable schemas. System enforces placement.
You read the schema; cex_doctor.py enforces it.

## [0:00-0:30] HOOK

[VISUAL: `find . -name "*.md" | wc -l` returns 4,200. Then `ls` shows 1 flat dir.]

4200 Markdown files. One directory. Zero schema enforcement.
That is every AI project after six months of "we'll organize it later."

[VISUAL: "Convention over configuration -- but what are the conventions?"]

CEXAI ships twelve. Let's read the implementation.

## [0:30-1:30] PROBLEM

[VISUAL: Three failure modes as compiler errors.]

```
ERROR: kind=knowledge_card in P12_orchestration/ -- retriever miss: 0 results
ERROR: prompt_template.txt -- no frontmatter -- cex_compile.py: SKIP
ERROR: agent.md in repo root/ -- no pillar -- quality gate: BYPASSED
```

[SPEAKER NOTE: read slowly. Engineers recognize grep-unable repos.]

Three failure classes. One root cause: no domain model.

## [1:30-3:00] CONCEPT

[VISUAL: P01-P12 as a namespace tree.]

```
N00_genesis/
  P01_knowledge/ # KNOWS  P02_model/       # IS
  P03_prompt/    # SAYS   P04_tools/       # USES
  P05_output/    # DELIVERS P06_schema/    # VALIDATES
  P07_evals/     # MEASURED P08_architecture/ # STRUCTURED
  P09_config/    # CONFIGURED P10_memory/ # REMEMBERS
  P11_feedback/  # IMPROVES P12_orchestration/ # COORDINATES
```

Each pillar = one domain boundary + one `_schema.yaml` declaring: kinds, max_bytes,
required frontmatter fields, and which 8F function each artifact serves.
301 kinds across 12 schemas. DDD: this is Bounded Context as a directory contract.

## [3:00-5:00] DEMO

[VISUAL: Real terminal. cwd = cex repo root.]

```bash
# Deliberate mismatch: handoff dropped in P01
cp N00_genesis/P12_orchestration/p12_ho_example.md \
   N00_genesis/P01_knowledge/

python _tools/cex_doctor.py
# Output:
FAIL  p01/p12_ho_example.md
      kind=handoff requires P12_orchestration/
      placed in: P01_knowledge/
      action: move or delete

PASS  p01/p01_kc_8f_pipeline.md
      kind=knowledge_card  pillar=P01  size=4812B  density=0.91
```

[SPEAKER NOTE: pause on FAIL. This is compile-time enforcement, not a linter hint.]

`cex_doctor.py` reads `kind:` from frontmatter, resolves against `_schema.yaml`,
checks the file's actual directory. Mismatch = FAIL. Schema is the authority.

## [5:00-7:00] DEEP DIVE

[VISUAL: P01 _schema.yaml open. Three fields highlighted.]

```yaml
# N00_genesis/P01_knowledge/_schema.yaml (real file, abridged)
kinds:
  knowledge_card:
    boundary: Distilled, static, versioned knowledge.
              NOT an instruction, template, or configuration.
    constraints:
      max_bytes: 5120
      density_min: 0.8
    llm_function: INJECT
```

[VISUAL: Three callouts appear.]

**`boundary:`** -- the negative definition IS the domain wall. "NOT an instruction,
template, or configuration" routes prompts to P03, configs to P09.

**`constraints.max_bytes:`** -- the size contract. 5120B for a knowledge_card.
Exceed it: cex_doctor.py reports WARN. The constraint enforces cognitive density.

**`llm_function:`** -- which 8F stage fires this artifact. `INJECT` = loaded at F3.
`COLLABORATE` = used at F8. A routing instruction, not documentation.

[VISUAL: Fractal diagram -- N00_genesis center, N01-N07 each mirroring 12 pillars.]

The fractal: N01-N07 all mirror this 12-pillar structure.
`N01_intelligence/P01_knowledge/` and `N02_marketing/P01_knowledge/` share the
same namespace schema. Retrieval against P01 spans all nuclei automatically.

P05 = 4 kinds (lean delivery). P12 = 10+ kinds (rich coordination).
Schema kind-count reflects domain complexity.

## [7:00-8:30] EXERCISE

[VISUAL: Three commands appear one at a time. Run them now.]

```bash
# 1 -- map the domain model
ls N00_genesis/P{01..12}_*/

# 2 -- read a real schema boundary
grep -A3 "boundary:" N00_genesis/P01_knowledge/_schema.yaml | head -30

# 3 -- validate your placement
python _tools/cex_doctor.py
```

Every FAIL line in Exercise 3 is a pillar mismatch. Fix: move the artifact to
the directory the schema declares.

Classification challenge -- name the pillar:
`scoring_rubric` -> P07 | `system_prompt` -> P03 | `entity_memory` -> P10
`fallback_chain` -> P02 | `env_config` -> P09

Kind name encodes the domain. Schema makes it unambiguous.

## [8:30-9:30] RECAP

**1. 12 pillars = 12 bounded namespaces.** Each carries `_schema.yaml`: kinds,
constraints, and 8F function. Schema is the contract; directory is enforcement.

**2. Kind declares pillar; cex_doctor.py enforces it.** `FAIL: kind=handoff requires
P12_orchestration/` is a compile-time error, not a style suggestion.

**3. Structure is fractal.** N00_genesis defines the 12 namespaces. Every nucleus
(N01-N07) mirrors them. Retrieval, validation, and routing operate against the
same namespace model at every layer.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Run before Episode 4: `ls N00_genesis/` then `python _tools/cex_doctor.py`.

Episode 4: 301 typed kinds. How 5 words resolve to an exact schema in 1 second.
github.com/GatoaoCubo/cex -- in the description.

## Accessibility Notes

- 4.5:1 contrast on terminal overlays (WCAG 2.2 AA, SC 1.4.3)
- Captions required (WCAG 1.2.2); FAIL/PASS text labels not color-only (WCAG 1.4.1)
- Code blocks: alt description required in video production

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a03 | Immediately after |
| L3 Behavior | "Run cex_doctor.py on your repo, fix all FAIL lines" check-in | 7 days post-watch |
| L4 Results | Cohort-level pillar compliance rate | 30-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[ep03_driver_twelve_pillars]] | sibling | 0.82 |
| [[ep01_mechanic_typed_knowledge_layer]] | upstream | 0.71 |
| [[ep04_mechanic_typed_artifacts_at_scale]] | downstream | 0.68 |
| [[p01_kc_8f_pipeline]] | related | 0.55 |
| [[n00_course_module_manifest]] | related | 0.31 |
