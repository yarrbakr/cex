---
id: ep04_mechanic_typed_artifacts
kind: course_module
pillar: P05
nucleus: n04
tier: mechanic
language: en
title: "Typed Artifacts at Scale"
version: 1.0.0
quality: null
domain: kinds_taxonomy
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, code, text]
episode: 4
series: mechanic
concept: kinds
analogy_set: [type_system, schema_registry, protocol_buffers]
bloom_levels: [Apply, Analyze, Evaluate]
module_number: 4
course: cexai_video_series
kirkpatrick_level: 2
instructor_led: false
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
tldr: "301 kinds, each with a typed schema, a 12-ISO builder, and hygiene tooling. Shows developers how to read, trace, and enforce the kind system from the CLI."
prerequisites:
  - p05_cm_ep03_mechanic_pillar_domain_model
learning_outcomes:
  - id: lo01
    verb: Trace
    bloom_level: Apply
    statement: "Trace a kind from kinds_meta.json through builder ISOs to a produced artifact via CLI."
  - id: lo02
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze how agent + prompt_template + quality_gate compose into a governed pipeline."
  - id: lo03
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate a typed artifact by running cex_hygiene.py and interpreting CRUD rule violations."
assessment_items:
  - id: a01
    type: short_answer
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Run cex_taxonomy_scout.py --stats. State stable kind count and pillar with most kinds."
  - id: a02
    type: code_task
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "List agent-builder's 12 ISO files. State the 8F function each implements. List agent's depends_on from kinds_meta.json."
  - id: a03
    type: practical_exercise
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "Create a minimal .md with kind: agent missing a required field. Run cex_hygiene.py scan. Which CRUD rule fires? What must you fix?"
tags: [course_module, video, roteiro, mechanic, kinds, taxonomy, type_system, cexai, cli, builders]
related:
  - "[[ep04_driver_kinds]]"
  - "[[ep03_mechanic_pillar_domain_model]]"
  - "[[ep05_mechanic_multi_agent_sin_lenses]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
  - "[[bld_schema_course_module]]"
---

## Overview

Episode 4, Mechanic Series. Terminal open and repo cloned assumed. Driver tier used
car/bible/game analogies. This episode: type system, schema registry, protocol buffers.
Target: developer who wants type safety for AI output.

## [0:00-0:30] HOOK

[VISUAL: Terminal. No music.]

```
$ python _tools/cex_taxonomy_scout.py --stats
Kinds: 301  stable: 289  draft: 4  deprecated: 8
Core: 47  |  Builder ISOs per kind: 12  |  Total builder files: 3612
```

301 types. Every AI output has a schema. Not a convention -- a machine-readable,
version-controlled registry enforced at save time. Protocol buffers for AI knowledge.

## [0:30-1:30] PROBLEM

[VISUAL: Two columns: untyped vs typed.]

Untyped AI output is `Any` in TypeScript. No validation. No guaranteed shape.
No interoperability. Passes at write time. Breaks at read time.

Without a registry, teams invent field names independently: `created_at` vs `created`
vs `date_created`. Over 100 artifacts this is unsearchable noise. `kinds_meta.json`
prevents drift across 301 types.

[VISUAL: diff of two knowledge_card variants with divergent field names.]

## [1:30-3:00] CONCEPT

[VISUAL: Three-layer diagram: registry -> builder ISOs -> artifact file]

**Layer 1 -- Registry: `.cex/kinds_meta.json`**
Each entry: `boundary` (what it is NOT), `llm_function` (8F stage), `max_bytes`,
`depends_on` (dependency graph), `primary_8f`. Machine-readable contract, not docs.

**Layer 2 -- Builder ISOs: `archetypes/builders/{kind}-builder/`**
12 files, 1 per pillar: `bld_schema` (F1), `bld_model` (F2), `bld_knowledge` (F3),
`bld_output` (F6), `bld_eval` (F7), `bld_orchestration` (F8). Build instructions.

**Layer 3 -- The Artifact**
Produced `.md` + YAML frontmatter. Validated by cex_doctor.py, enforced by
cex_hygiene.py, indexed by cex_index.py. End-to-end contract.

## [3:00-5:00] DEMO

[VISUAL: Split terminal -- taxonomy_scout left, hygiene right]

**Demo 1:** `python _tools/cex_taxonomy_scout.py --stats`
Kind counts by pillar, core/non-core split, stable/draft/deprecated status.
Health dashboard for the registry. Run weekly.

**Demo 2:** `python _tools/cex_hygiene.py scan`
Enforces 8 CRUD rules: no orphan compiled artifacts, no stale temp files, no
out-of-scope artifacts in wrong pillar directories, no dispatch leftovers.
An artifact in the wrong pillar directory breaks the retrieval index.

**Demo 3:** `ls archetypes/builders/agent-builder/`
12 ISO files. Open `bld_schema_agent.md` (field contract).
Open `bld_eval_agent.md` (quality gates H01-HN). Build spec, not a wiki page.

## [5:00-7:00] DEEP DIVE

[VISUAL: Dependency graph: three kinds with arrows]

Kinds compose. Three kinds, one governed pipeline:

```
knowledge_card --> system_prompt --> quality_gate
P01/F3_inject    P03/F2_become    P11/F7_govern
```

`knowledge_card` feeds context at F3 INJECT. `system_prompt` references it -- the
`depends_on` field in kinds_meta.json declares this. `quality_gate` defines hard gates
(block malformed output) + soft gates (score). Any tool reading kinds_meta.json
traverses the graph without opening artifact files.

```python
import json
kinds = json.load(open(".cex/kinds_meta.json"))
print(kinds["agent"]["depends_on"])
# -> ['system_prompt', 'boot_config', 'agent_card']
```
Add a kind to the registry -- every downstream tool sees it immediately.

## [7:00-8:30] EXERCISE

[VISUAL: Terminal. Three tasks.]

Pick any kind: `knowledge_card`, `prompt_template`, or `quality_gate`.

**T1 -- Registry:** Open `.cex/kinds_meta.json`, find your chosen kind.
Note: `depends_on`, `max_bytes`, `llm_function`, `boundary`.

**T2 -- Builder ISOs:** `ls archetypes/builders/knowledge-card-builder/`
Open `bld_schema_knowledge_card.md` (required fields).
Open `bld_eval_knowledge_card.md` (HARD gates H01-HN).

**T3 -- Hygiene:** Place draft in canonical pillar dir (`N04_knowledge/P01_knowledge/`).
Run `cex_hygiene.py scan`. Outside canonical path = invisible to the index.

**Outcome:** State required fields, max size, pillar, 3 HARD gates from memory.
If not -- re-read bld_schema and bld_eval for your chosen kind.

## [8:30-9:30] RECAP

[VISUAL: Three bullets.]

**1. Registry = contract.** `.cex/kinds_meta.json` -- 301 entries, `boundary` +
`depends_on` + `max_bytes` + `llm_function` + `primary_8f`. Every tool reads it.

**2. 12 ISOs = build spec.** `archetypes/builders/{kind}-builder/` -- 12 files,
12 pillars, F1-F8. Schema at F1. Identity at F2. Quality gates at F7.

**3. Kinds compose via `depends_on`.** Typed edges in a traversable graph.
Declared in the registry. Enforced by hygiene tooling. No middle ground.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Clone. Run `cex_taxonomy_scout.py --stats`. Pick one kind you are building.
Read its 12 ISOs. You now have a typed build specification.

Ep 5: 7 nuclei, sin lenses, dispatch, crew composition.
github.com/GatoaoCubo/cex -- in the description.

## Accessibility Notes

- 4.5:1 contrast on terminal overlays (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals (WCAG 1.4.1)

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|---|---|---|
| L1 | 3-question in-player survey | End of video |
| L2 | Assessment items a01-a03 | Immediately after |
| L3 | "Traced a kind end-to-end in own repo?" check-in | 14 days |
| L4 | Cohort hygiene clean-rate (cex_hygiene.py) | 90-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[ep04_driver_kinds]] | sibling_driver | 0.88 |
| [[ep03_mechanic_pillar_domain_model]] | upstream | 0.72 |
| [[ep05_mechanic_multi_agent_sin_lenses]] | downstream | 0.68 |
| [[p01_kc_8f_pipeline]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
| [[bld_schema_course_module]] | upstream | 0.29 |
