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
tldr: "Ep 8 Mechanic: typed artifacts as tradeable npm-style packages. TF-IDF cross-repo search, wikilink graph traversal, and the fork-compose-license Exchange protocol."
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
    prompt: "A teammate exports a GPT conversation as plain text. You have a knowledge_card with quality 9.0, git history, and a schema. List three structural properties making your artifact tradeable but the plain text export non-tradeable."
  - id: a03
    type: multiple_choice
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "A healthcare vertical brain forks your repo and adds 40 FHIR guardrails. What is the network effect?"
    options: ["Your repo is overwritten", "Their quality gate degrades", "Both forks benefit: yours gains FHIR layer; theirs inherits your 8F pipeline and quality floor", "No effect -- forks are isolated"]
    correct: [2]
tags: [course_module, video, mechanic, exchange, marketplace, collective_cognition, typed_knowledge, tfidf, wikilink_graph, npm_analogy, cexai]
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

Ep 8, CEXAI Mechanic Series. Prereq: Ep 7. Target: developers ready to
understand the protocol that makes typed artifacts exchangeable across repos.
Exchange as working infrastructure: TF-IDF retrieval, wikilink graph
traversal, fork-compose-license primitives.

## [0:00-0:30] HOOK

[VISUAL: Terminal. Cursor blinking.]

```
$ python _tools/cex_retriever.py --query "pricing strategy" --top 5
Rank  Score  Kind            ID
1     0.87   knowledge_card  kc_saas_pricing_tiers
2     0.81   workflow        wf_pricing_negotiation
```

Five artifacts. Similarity scores. One from a repo you have never opened
-- a forked SaaS monetization brain. Quality 9.2. Your retriever just
searched across a knowledge marketplace.

## [0:30-1:30] PROBLEM -- Every Team Rebuilds From Zero

npm solved code reuse in 1995. PyPI solved Python in 2003. Hugging Face
partially solved models in 2018 -- without a type system.

A ChatGPT export is a tarball with no package.json. Nobody imports it without
reading every line. Nobody trusts it without re-validating every claim.

The type contract is the missing piece: kind + schema + quality_score +
lineage_record IS the package.json for knowledge. The Exchange is the registry.

## [1:30-3:00] CONCEPT -- Typed Artifacts as npm Packages

| npm Package | CEXAI Artifact |
|-------------|----------------|
| package.json (name, version, deps) | frontmatter (id, kind, pillar, version) |
| semver constraint | prerequisites list |
| npm audit score | quality_gate (0-10, 6 hard gates) |
| provenance | lineage_record + git history |
| `npm install` | `git pull` + `cex_doctor.py` |

Three Exchange primitives:

**Fork.** Clone the repo. Kind contracts and rubrics inherit. No integration
tax. cex_doctor surfaces schema conflicts as concrete errors.

**Compose.** Import another repo's artifacts as a context layer. F3 INJECT
pulls from local index AND from any mounted git remote. cex_index.py writes
cross-repo wikilink edges into SQLite.

**License.** SPDX identifier or dual model (MIT community + commercial
vertical). lineage_record tracks origin, version, derivatives. IP boundary
is a frontmatter field, not a handshake agreement.

## [3:00-5:00] DEMO -- Retriever + Index

[VISUAL: Terminal. Real output.]

**Build the index.**
```
$ python _tools/cex_retriever.py --build
[OK] Indexed 2847 artifacts in 4.2s. Vocabulary: 18,432 terms.
```
Walks all .md artifacts, strips stopwords (EN + PT), builds TF-IDF matrix.
Each artifact = a vector in 18k-dimensional space. F3 INJECT queries this.

**Query by concept.**
```
$ python _tools/cex_retriever.py --query "pricing" --top 5
```
Score = TF-IDF cosine similarity. Add `--kind knowledge_card` to narrow
to a specific artifact type.

**Map the wikilink graph.**
```
$ python _tools/cex_index.py --stats
[OK] Artifacts: 2847  Edges: 9,341  Orphans: 23
```
Every [[wikilink]] = directed edge in SQLite. Orphans have no incoming refs.
Orphans do not participate in collective cognition. Wire them or retire them.

[Speaker note: run live. Output is the demo.]

## [5:00-7:00] DEEP DIVE -- Collective Cognition Network Effect

[VISUAL: Compound growth graph. X: artifacts in corpus. Y: retrieval precision.]

The mechanism at code level:
```
F3 INJECT:
  cex_retriever.py --query "{task}" --top 10
  -> top-10 loaded into context window
  -> F6 PRODUCE generates with full prior knowledge
  -> new artifact compiled -> indexed -> feeds N+2
```

Every commit raises the retrieval floor for every future build. A 3000-artifact
corpus gives F3 10x more candidates than a 300-artifact corpus. F6 output
quality correlates with retrieval depth. This compounds.

**Exchange extends this inter-repo.** Fork a vertical brain: inherit its
retriever index. Your first build has your corpus PLUS their N artifacts.
You do not start from zero -- you start from the combined knowledge floor.

**vs Hugging Face.** Model cards are markdown templates, not enforced schemas.
CEXAI adds: 301-kind taxonomy + cex_doctor enforcement. Retrieval precision
increases 10-40x when every artifact has a machine-readable type contract.

**Risk: semantic drift in composed brains.** F2b SPEAK loads the domain
vocabulary KC before F3 INJECT. If fork A uses "compliance_framework" and
fork B uses "regulatory_template", cex_doctor surfaces the conflict as a
concrete error -- not a silent semantic override.

## [7:00-8:30] EXERCISE -- Search, Map, Ship

Stop the video. Two commands and one decision.

**1. Search your domain.**
```
python _tools/cex_retriever.py --query "YOUR_DOMAIN" --top 5
```
Which artifacts surface? Any from upstream builds you did not write?
Those are collective cognition already working in your repo.

**2. Map your graph.**
```
python _tools/cex_index.py --stats
```
Check orphan count. If > 10% of total artifacts, you have knowledge assets
outside the collective loop. Add [[wikilinks]] in related artifacts, re-run.

**3. Find your Exchange-ready artifact.** An artifact with: kind declared,
quality >= 8.0, git history >= 3 commits, >= 2 incoming wikilinks. That
artifact is Exchange-ready now. Fork it, compose it, license it.
That is the `npm publish` moment for knowledge.

## [8:30-9:30] RECAP

**1. Typed artifacts = importable packages.** kind + schema + quality_score +
lineage IS package.json for knowledge. git pull + cex_doctor.py IS npm install.
The type contract makes foreign artifacts machine-readable on first contact.

**2. TF-IDF retrieval is the discovery layer.** cex_retriever.py feeds F3 INJECT.
Larger corpus = higher precision = better F6 output. Every commit you push
raises the floor for every connected repo. This compounds with every fork.

**3. Collective cognition scales through forks.** Inherit retriever index,
scoring rubrics, vocabulary KC. Your first build starts from their floor, not
zero. Exchange = git fork with type-system enforcement. Zero integration tax.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

Run the three exercises. Map your graph. Find your orphans. Ship your first
Exchange-ready artifact. Ep 9: same typed brain, any runtime. Claude,
Gemini, Ollama, zero lock-in. nucleus_models.yaml is the config. See you then.

## Accessibility Notes

- 4.5:1 contrast (WCAG 2.2 AA, SC 1.4.3). Captions required (WCAG 1.2.2).
- No color-only signals -- scores as numbers (WCAG 1.4.1).
- Terminal blocks have equivalent prose in body copy.
- Speaker notes: production-only, excluded from published transcript.

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | Assessment items a01-a03 | Immediately after |
| L3 Behavior | "Did you run cex_retriever.py?" check-in | 14 days |
| L4 Results | Cohort Exchange activity: forks + orphan reduction | 90-day close |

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
