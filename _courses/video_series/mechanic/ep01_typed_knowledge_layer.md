---
id: ep01_mechanic_typed_knowledge_layer
kind: course_module
pillar: P05
nucleus: n04
title: "Typed Knowledge Layer -- What CEXAI Actually Does"
version: 1.0.0
quality: null
tier: mechanic
language: en
module_number: 1
course: cexai_video_series
domain: typed_knowledge_systems
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, code, text]
bloom_levels: [Apply, Analyze]
episode: 1
series: mechanic
concept: what_is_cexai
analogy_set: [factory, technical, system_architecture]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 2
instructor_led: false
prerequisites: []
tldr: "CEXAI introduces a typed knowledge layer above your LLM stack: 301 kinds, 12 pillars, 8-step pipeline. Ep01 shows the schema, the CLI entry point, and why untyped output is a system failure."
learning_outcomes:
  - id: lo01
    verb: Apply
    bloom_level: Apply
    statement: "Apply cex_run.py to produce a typed artifact from a natural-language intent string."
  - id: lo02
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze kinds_meta.json to identify how 301 artifact kinds map to 12 pillars and LLM function constraints."
  - id: lo03
    verb: Apply
    bloom_level: Apply
    statement: "Apply the typed-artifact pattern to classify an untyped AI output by kind, pillar, and max_bytes."
assessment_items:
  - id: a01
    type: code_challenge
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Run `python _tools/cex_run.py 'create a knowledge card about REST APIs' --dry-run`. What is the resolved kind, pillar, and builder?"
  - id: a02
    type: analysis
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "Find 3 kinds in kinds_meta.json with llm_function=GOVERN. What do their boundary fields share?"
  - id: a03
    type: classification
    bloom_level: Apply
    outcome_ref: lo03
    prompt: "An untyped ChatGPT output defines a software agent's capabilities. Which CEXAI kind, pillar, and naming pattern applies?"
tags: [course_module, video, mechanic, typed_knowledge, cexai, cli, kinds_meta, 8f]
related:
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep02_8f_protocol]]"
  - "[[p01_kc_cex_orchestration_architecture]]"
  - "[[n00_course_module_manifest]]"
  - "[[ep01_driver_what_is_cexai]]"
---

## Overview

Mechanic Ep01. Developer audience. Schema, CLI output, system reasoning.
Driver Ep01 = value prop. This episode = implementation: typed layer,
kinds_meta.json enforcement, cex_run.py 8-step chain.

## [0:00-0:30] HOOK

[VISUAL: Terminal. Dark background. Directory listing:]

```
$ ls outputs/
chatgpt_analysis_v3_FINAL.txt  claude_response_draft.md
gpt4_competitor_scan_maybe_useful.txt
```

[Speaker note: hold 3 seconds. Developers recognize this. It is their repo.]

That directory is the symptom: no types, no schema, no query surface. Blobs.
CEXAI inserts a typed knowledge layer between intent and file system.

## [0:30-1:30] PROBLEM

[VISUAL: LLM left, file system right, chaotic unlabeled arrow between.]

Three architectural failures of an untyped pipeline:

**Unqueryable.** No kind, no domain -- TF-IDF has zero structured dimensions.

**Uncomposable.** No schema means no pipeline can wire this output as input.

**Unversioned by intent.** Git tracks diffs. An agent definition becoming a
competitor analysis is invisible. Not a type violation -- just bytes changed.

[VISUAL: Unqueryable | Uncomposable | Unversioned-by-intent.]

This is a missing-layer problem. The layer is the typed knowledge layer.

## [1:30-3:00] CONCEPT

[VISUAL: Stack -- LLM base, Typed Knowledge Layer highlighted, app top.]

Every artifact has four mandatory coordinates enforced at write time:

```yaml
kind:    knowledge_card      # what it IS
pillar:  P01                 # which domain
id:      p01_kc_rag_patterns # unique address, pattern-checked
quality: null                # null until peer-reviewed -- never self-assigned
```

Not conventions. Compiler rejects wrong kind patterns. Pre-commit hook blocks
`quality != null` on new builds. Non-compliance = build failure.

[VISUAL: YAML frontmatter with kind, pillar, id, quality highlighted.]

301 kinds x 12 pillars. Each kind: `max_bytes`, `llm_function`, `naming`, `boundary`.

[Speaker note: boundary prevents semantic drift. 7 parallel LLM agents inventing
synonyms is a type error -- boundary makes it a compile error instead.]

## [3:00-5:00] DEMO

[VISUAL: Terminal.]

```bash
$ python _tools/cex_run.py "explain CEXAI" --dry-run
[cex_run]       Intent: "explain CEXAI"
[cex_query]     Builder: knowledge-card-builder (score 0.84)
[cex_8f_motor]  Kind: knowledge_card | Pillar: P01 | Max: 4096B | fn: PRODUCE
[cex_crew_runner] Prompt: 2,341 tokens
[DRY-RUN]       Output: P01_knowledge/library/kc_explain_cexai.md
[DRY-RUN]       Post: validate -> compile -> memory_update -> score
```

[VISUAL: cex_query -> cex_8f_motor -> cex_crew_runner -> LLM -> cex_hooks -> cex_compile -> score.]

8 tools. Kind resolved, prompt composed from 12 spec files -- 2-word intent in.
Remove --dry-run: artifact lands compiled, committed, scored. Typed from write.

## [5:00-7:00] DEEP DIVE

[VISUAL: kinds_meta.json open. Camera on first entry.]

The type registry is `.cex/kinds_meta.json`. Abbreviated entry:

```json
"knowledge_card": {
  "pillar": "P01", "llm_function": "PRODUCE",
  "max_bytes": 4096, "naming": "p01_kc_{{name}}.md",
  "boundary": "Factual reference. NOT prompt_template nor context_doc."
}
```

`llm_function`: BECOME=F2, PRODUCE=F6, GOVERN=F7, COLLABORATE=F8. GOVERN kinds
block production on failure -- pipeline enforcement, not convention.

[VISUAL: 12-pillar grid -- P01 Knowledge through P12 Orchestration.]

12 pillars. 301 kinds. One pillar per artifact. Finite. Enforced.

## [7:00-8:30] EXERCISE

[VISUAL: Split terminal -- file tree left, command prompt right.]

```bash
git clone https://github.com/GatoaoCubo/cex.git && cd cex
# Count the registry
python -c "import json; print(len(json.load(open('.cex/kinds_meta.json'))))"
# Dry-run entry point
python _tools/cex_run.py "create a knowledge card about REST API design" --dry-run
# Inspect a live artifact
head -20 N00_genesis/P01_knowledge/kc_8f_pipeline.md
```

[Speaker note: --dry-run is non-destructive. If kind resolution surprises you,
read the boundary field -- system definition vs your expectation is a taxonomy gap.]

Expected output: 301. Dry-run shows resolved kind, builder, path. Live artifact
has `kind`, `pillar`, `id`, `quality: null` -- four type coordinates, all enforced.

## [8:30-9:30] RECAP

[VISUAL: Three bullets, white on black.]

**1.** No kind = no query, no composition, no validation. CEXAI inserts the typed layer.

**2.** 301 kinds x 12 pillars x 8 LLM functions. boundary + max_bytes + naming +
production step per kind. kinds_meta.json is the registry.

**3.** cex_run.py: discover -> plan -> compose -> call -> validate -> compile ->
memory -> score. One intent. Typed artifact. Zero manual steps.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

MIT. Link in description.

Episode 2: 8F protocol live build -- F1 resolves type, F6 produces, F7 rejects,
pipeline retries. All 8 functions in 10 minutes.

github.com/GatoaoCubo/cex -- description. See you in Episode 2.

## Accessibility Notes

- 4.5:1 contrast on terminal overlays (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only syntax signals in code overlays
- Speaker notes: production-only

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|---|---|---|
| L1 | In-player survey: "Did CLI demo match your model?" | End |
| L2 | Assessment items a01-a03 | Immediately after |
| L3 | "Did you clone and run cex_run.py?" | 7 days |
| L4 | Typed artifact count per developer | 30-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[p01_kc_8f_pipeline]] | downstream | 0.62 |
| [[p05_cm_ep02_8f_protocol]] | downstream | 0.58 |
| [[p01_kc_cex_orchestration_architecture]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
| [[ep01_driver_what_is_cexai]] | sibling | 0.85 |
