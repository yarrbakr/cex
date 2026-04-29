---
id: p05_cm_ep07_commit_persist
kind: course_module
pillar: P05
nucleus: n04
title: "Commit = Persist Knowledge"
version: 1.0.0
quality: null
tier: mechanic
language: en
module_number: 7
course: cexai_video_series
domain: git_intelligence
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text, code]
bloom_levels: [Apply, Analyze, Evaluate]
episode: 7
series: mechanic
concept: git_intelligence
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 3
instructor_led: false
prerequisites: [p05_cm_ep06_mechanic_cli_tools]
tldr: "git commit = persist. commit graph = knowledge graph. diff = learning trace. CEXAI turns daily git workflow into a measurable, appreciating intelligence asset."
learning_outcomes:
  - id: lo01
    verb: Apply
    bloom_level: Apply
    statement: "Apply git log and cex_compile.py to measure and persist typed knowledge artifacts from a single session."
  - id: lo02
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze the difference between ephemeral AI output and committed typed artifacts by comparing commit density against retrieval surface."
  - id: lo03
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate a CEXAI repo's investment value using the six-dimension framework against a zero-commit AI workflow."
assessment_items:
  - id: a01
    type: code_task
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Run `git log --oneline --since='7 days ago' | wc -l` then compile one artifact. Paste output. What do `[OK]` lines confirm?"
    rubric: "Full: git output + compile YAML with id/kind/pillar. Partial: one command. Zero: no execution."
  - id: a02
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "Retriever returns 3 results on 500-commit repo, 0 on 0-commit repo. Give two structural reasons why commit count determines retrieval surface."
    rubric: "Full: (1) frontmatter = indexed, (2) compile writes YAML retriever reads. Partial: one reason. Zero: no system reference."
  - id: a03
    type: evaluation_task
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "Score your repo (800 commits, quality 8.9) vs a Claude Projects workflow (0 commits) on all six valuation dimensions. One technical signal per dimension."
    rubric: "Full: all 6 with signals. Partial: 3-5. Zero: no dimension structure."
tags: [course_module, video, mechanic, git, intelligence, digital-asset, compile, persistence]
related:
  - "[[p05_cm_ep07_git_intelligence]]"
  - "[[p05_cm_ep08_mechanic_exchange]]"
  - "[[kc_intelligence_as_digital_asset]]"
  - "[[p01_kc_8f_pipeline]]"
  - "[[n00_course_module_manifest]]"
  - "[[p05_cm_ep06_mechanic_cli_tools]]"
---

## Overview

Ep07 Mechanic. Developer audience, git-daily. Bloom: Evaluate. No analogies,
full CLI-depth. Prereq: Ep06.

## [0:00-0:30] HOOK

[VISUAL: Terminal]

```bash
$ git log --oneline | wc -l
847
```

847 immutable knowledge writes with provenance. Your repo is your brain.

## [0:30-1:30] PROBLEM

Tab closed. Three decisions, two findings, one system prompt. Gone.

Failure modes: no index (no retrievable surface), no schema (untyped,
non-composable), no diff (cannot version thinking sessions).

```bash
$ python _tools/cex_retriever.py --query "competitor pricing"
0 results  # 0 commits = 0 indexed artifacts
```

## [1:30-3:00] CONCEPT -- Git Primitives as Persistence Operations

| Primitive | Operation | Persists |
|---|---|---|
| `git commit` | PERSIST | Typed artifact, frontmatter, date |
| `git branch` | EXPLORE | Experimental hypothesis |
| `git merge` | LEARN | Validated knowledge delta |
| `git log` | RECALL | Full session timeline |
| `git diff` | COMPARE | Learning trace between versions |
| `git tag` | RELEASE | Auditable knowledge snapshot |

F8 COLLABORATE calls `git commit` as its literal persistence instruction.
Why git: `blame` is immutable (Postgres overwrites). Branch = hypothesis
sandbox. Every clone = full backup.

## [3:00-5:00] DEMO -- Commit Graph as Knowledge Accumulation

**Part 1: Measure**

```bash
$ git log --oneline --since="1 week ago" | wc -l && git log --oneline --since="1 week ago"
23
a3f91c2 kc_competitor_pricing: SaaS Q2, 4 sources, density 0.91
b82e001 workflow: sales_outreach_v3 -- objection-handling added
c14d7f8 decision_record: postgres_vs_mongodb rationale locked
```

23 typed writes. Every one retrievable, diffable, `blame`-able.

**Part 2: Compile = index**

```bash
$ python _tools/cex_compile.py N01_intelligence/P01_knowledge/kc_competitor_pricing.md
[OK] Frontmatter parsed: kind=knowledge_card pillar=P01
[OK] Schema validated: density=0.91
[OK] Compiled -> .cex/compiled/kc_competitor_pricing.yaml
[OK] Index entry written: 3 wikilinks registered
```

Commit without compile = save. With compile = persistence. Retriever reads
compiled YAML only -- uncompiled commits are invisible.

**Part 3: Retrieval proves the graph**

```bash
$ python _tools/cex_retriever.py --query "competitor pricing" --top 3
[1] kc_competitor_pricing.md  0.94
[2] kc_saas_market_q2.md      0.89
[3] decision_record_stack.md  0.81
```

Every compiled commit = graph edge. Zero commits = O(0) retrieval.

## [5:00-7:00] DEEP DIVE -- Six-Dimension Valuation

From `kc_intelligence_as_digital_asset` -- six signals, like EBITDA:

| Dimension | CLI |
|---|---|
| Volume -- artifact count by pillar | `cex_index.py --stats` |
| Quality -- mean score, % above 9.0 | `cex_doctor.py` |
| Domain coverage -- distinct P01 KC domains | `cex_retriever.py --domains` |
| Cross-ref density -- avg wikilinks | `cex_index.py --density` |
| Operational maturity -- live crews | `cex_doctor.py --ops` |
| Governance -- audit logs, lineage, RBAC | lineage_record count |

800 commits, 9.1 quality, 3.4 wikilinks: six measurable numbers.
Claude Projects with 0 commits: every dimension zero.

**M&A:** `git clone` transfers the asset. ChatGPT-Teams: zero transfer,
competence resets at seat reassignment.

**Immunity:** frontmatter = contract (not model version). Provider: one YAML
change. Turnover: `decision_record` with `git blame` provenance.

## [7:00-8:30] EXERCISE -- Six-Dimension Audit

```bash
git log --oneline --since="7 days ago" | wc -l
python _tools/cex_retriever.py --query "your domain" --top 5
python _tools/cex_doctor.py
```

How many writes this week? How many produced zero hits (compile deficit)?
Which dimension is lowest? Deficit: `python _tools/cex_compile.py --all`.

## [8:30-9:30] RECAP

**1. Commit = Persist:** Without `cex_compile.py` you save, not persist. F8 runs both.

**2. Commit graph = knowledge graph:** Compiled commits index wikilinks.
Query depth = function of commit volume. 0 commits = O(0) retrieval.

**3. Diff = learning trace:** `git diff` between versions IS the learning
record. No other AI persistence layer provides version-delta insight.

## [9:30-10:00] CTA

```bash
git log --oneline --since="7 days ago" | wc -l && python _tools/cex_doctor.py
```

Any dimension at zero: that is your first task.

Ep08: the X -- Exchange. Shared typed repo, multiple committers. Valuation
shifts from linear to exponential. MIT, free. github.com/GatoaoCubo/cex

## Accessibility Notes

WCAG 2.2 AA: 4.5:1 contrast, captions required (1.2.2), no color-only signals.
CLI annotations use `[OK]`/`[FAIL]`/`[WARN]`. Terminal font minimum 18px.

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|---|---|---|
| L1 | 3-question in-player survey | End of video |
| L2 | Assessment items a01-a03 | Immediately after |
| L3 | Paste exercise output (3 commands) | 7 days post-watch |
| L4 | Commit density + doctor score delta | 30-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[p05_cm_ep07_git_intelligence]] | sibling driver | 0.92 |
| [[kc_intelligence_as_digital_asset]] | upstream | 0.88 |
| [[p05_cm_ep08_mechanic_exchange]] | downstream | 0.72 |
| [[p05_cm_ep06_mechanic_cli_tools]] | upstream prereq | 0.68 |
| [[p01_kc_8f_pipeline]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
