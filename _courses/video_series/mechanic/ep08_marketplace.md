---
id: ep08_mechanic_marketplace
kind: course_module
pillar: P05
nucleus: n04
title: "Marketplace for Typed Artifacts -- The Exchange Protocol"
version: 1.0.0
quality: null
tier: mechanic
language: en
module_number: 8
course: cexai_video_series
domain: exchange_marketplace
difficulty: intermediate
duration_minutes: 10
format: video_10min
episode: 8
series: mechanic
concept: exchange
analogy_set: [npm_for_knowledge, api_marketplace, package_registry]
bloom_levels: [Apply, Analyze, Evaluate]
cohort_mode: self_paced
content_format: [video, text, code]
kirkpatrick_level: 2
scorm_version: "none"
xapi_enabled: false
wcag_level: AA
instructor_led: false
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
prerequisites: [ep07_mechanic_commit_knowledge]
tldr: "Ep 8 Mechanic: typed artifacts as npm-style packages. TF-IDF retrieval + wikilink graph + fork-compose-license Exchange protocol."
learning_outcomes:
  - id: lo01
    verb: Apply
    bloom_level: Apply
    statement: "Apply cex_retriever.py to query a cross-repo artifact index and interpret TF-IDF similarity scores for knowledge injection."
  - id: lo02
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze how the CEXAI type contract (kind + schema + quality_score + lineage) enables artifact tradeability versus untyped AI output."
  - id: lo03
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate the collective cognition network effect: how artifact N raises the quality floor for artifact N+1 across forked repositories."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "cex_retriever.py returns a similarity score of 0.87 for a pricing knowledge_card. What does 0.87 represent?"
    options: ["Quality gate score 8.7", "87% TF-IDF cosine similarity", "87 incoming wikilinks", "Created 87 days ago"]
    correct: [1]
  - id: a02
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "GPT export = plain text. Your knowledge_card = quality 9.0, schema, git history. Name three structural properties that make yours tradeable and the export non-tradeable."
  - id: a03
    type: multiple_choice
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "A healthcare vertical brain forks your repo and adds 40 FHIR guardrails. What is the network effect?"
    options: ["Your repo is overwritten", "Their quality gate degrades", "Both forks benefit: yours gains FHIR layer; theirs inherits your 8F pipeline and quality floor", "No effect -- forks are isolated"]
    correct: [2]
tags: [course_module, video, mechanic, exchange, marketplace, tfidf, wikilink_graph, npm_analogy, cexai]
related:
  - "[[kc_collective_cognition_exchange]]"
  - "[[ep08_driver_exchange]]"
  - "[[p11_cm_exchange_marketplace]]"
  - "[[p01_kc_cex_as_digital_asset]]"
  - "[[ep07_mechanic_commit_knowledge]]"
  - "[[ep09_mechanic_multi_runtime]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Ep 8, CEXAI Mechanic Series. Prereq: Ep 7. Exchange as working infrastructure:
TF-IDF retrieval, wikilink graph traversal, fork-compose-license primitives.

## [0:00-0:30] HOOK

[VISUAL: Terminal.]

```
$ python _tools/cex_retriever.py --query "pricing strategy" --top 5
1  0.87  knowledge_card  kc_saas_pricing_tiers
2  0.81  workflow        wf_pricing_negotiation
```

One result is from a repo you have never opened -- a forked SaaS brain,
quality 9.2. Cross-repo knowledge search. That is the Exchange.

## [0:30-1:30] PROBLEM -- Every Team Rebuilds From Zero

npm solved code reuse in 1995. Hugging Face partially solved models in 2018
-- but without a type system. A ChatGPT export is a tarball with no
package.json. Nobody imports it without reading every line.

The type contract is the missing piece: kind + schema + quality_score +
lineage_record IS the package.json for knowledge.

## [1:30-3:00] CONCEPT -- Typed Artifacts as npm Packages

| npm | CEXAI Artifact |
|-----|----------------|
| package.json | frontmatter (id, kind, pillar, version) |
| semver | prerequisites list |
| npm audit | quality_gate (0-10, 6 hard gates) |
| provenance | lineage_record + git history |
| `npm install` | `git pull` + `cex_doctor.py` |

Three Exchange primitives:

**Fork:** clone, inherit contracts + rubrics, zero integration tax.
**Compose:** F3 INJECT pulls artifacts from local AND remote git.
**License:** SPDX or dual model. lineage_record = IP boundary in frontmatter.

## [3:00-5:00] DEMO -- Retriever + Index

[VISUAL: Terminal. Real output.]

**Build the index.**
```
$ python _tools/cex_retriever.py --build
[OK] Indexed 2847 artifacts. Vocabulary: 18,432 terms.
```
Walks all .md artifacts, strips stopwords, builds TF-IDF matrix.
Each artifact = a vector. F3 INJECT queries this at build time.

**Query.**
```
$ python _tools/cex_retriever.py --query "pricing" --top 5
```
Score = TF-IDF cosine similarity. `--kind knowledge_card` narrows by type.

**Map the graph.**
```
$ python _tools/cex_index.py --stats
[OK] Artifacts: 2847  Edges: 9,341  Orphans: 23
```
Every [[wikilink]] = directed edge in SQLite. Orphans = no incoming refs
= outside the collective loop. Wire them or retire them.

## [5:00-7:00] DEEP DIVE -- Collective Cognition Network Effect

[VISUAL: Compound growth graph. X: corpus size. Y: retrieval precision.]

F3 INJECT mechanism: `cex_retriever.py --query "{task}" --top 10` loads
top-10 into context before F6 PRODUCE. New artifact gets compiled, indexed,
feeds artifact N+2. Every commit raises the retrieval floor.

**Exchange extends this inter-repo.** Fork a vertical brain: inherit its
index. Your first build starts from BOTH corpora combined. Not from zero.

**vs Hugging Face.** Model cards = markdown, no enforced schemas.
CEXAI 301-kind taxonomy + cex_doctor = 10-40x retrieval precision.

**Risk: semantic drift.** F2b SPEAK loads vocab KC before F3 INJECT.
Term conflicts across forks surface as cex_doctor errors, not silent overrides.

## [7:00-8:30] EXERCISE -- Search, Map, Ship

Stop the video.

`python _tools/cex_retriever.py --query "YOUR_DOMAIN" --top 5`
-- Any results from upstream builds you did not write? Collective cognition
is already active in your repo. Note those artifacts.

`python _tools/cex_index.py --stats`
-- Orphan count > 10%? Wire those with [[wikilinks]], re-run.

Find one artifact: kind declared, quality >= 8.0, >= 3 commits, >= 2
incoming wikilinks. Exchange-ready. That is the `npm publish` moment.

## [8:30-9:30] RECAP

**1.** kind + schema + quality_score + lineage = package.json for knowledge.
git pull + cex_doctor = npm install. Type contract = zero integration tax.

**2.** cex_retriever.py feeds F3 INJECT. Larger corpus = higher precision.
Every commit raises the floor for every connected repo. This compounds.

**3.** Fork a vertical brain: inherit index + rubrics + vocab KC. First build
starts from their floor. Exchange = git fork + type enforcement.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Map your graph. Ship your first Exchange-ready artifact. Ep 9: same typed
brain, any runtime -- Claude, Gemini, Ollama. nucleus_models.yaml is the
config. See you then.

## Accessibility Notes

- 4.5:1 contrast (WCAG 2.2 AA). Captions required (WCAG 1.2.2).
- No color-only signals (WCAG 1.4.1). Terminal blocks have prose equivalents.
- Speaker notes: production-only.

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 | 3-question in-player survey | End of video |
| L2 | Assessment items a01-a03 | Immediately after |
| L3 | "Did you run cex_retriever.py?" check-in | 14 days |
| L4 | Cohort Exchange activity: forks + orphan reduction | 90 days |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[kc_collective_cognition_exchange]] | upstream | 0.72 |
| [[ep08_driver_exchange]] | sibling_driver | 0.65 |
| [[p11_cm_exchange_marketplace]] | upstream | 0.58 |
| [[p01_kc_cex_as_digital_asset]] | related | 0.50 |
| [[ep07_mechanic_commit_knowledge]] | prerequisite | 0.48 |
| [[ep09_mechanic_multi_runtime]] | downstream | 0.45 |
| [[n00_course_module_manifest]] | related | 0.31 |
