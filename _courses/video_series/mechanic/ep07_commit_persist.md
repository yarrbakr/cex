---
id: p05_cm_ep07_commit_persist
kind: course_module
pillar: P05
nucleus: n04
title: "Commit = Persist Knowledge -- Git as the Intelligence Persistence Layer"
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
analogy_set: [version_control_as_memory, commit_graph, diff_as_learning]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 3
instructor_led: false
prerequisites: [p05_cm_ep06_mechanic_cli_tools]
tldr: "Every git commit is a typed knowledge write. The commit graph is the knowledge graph. Diff is learning. This episode shows developers how CEXAI turns daily git workflow into an appreciating intelligence asset."
learning_outcomes:
  - id: lo01
    verb: Apply
    bloom_level: Apply
    statement: "Apply `git log --oneline --since` and `cex_compile.py` to measure and persist typed knowledge artifacts from a single session."
  - id: lo02
    verb: Analyze
    bloom_level: Analyze
    statement: "Analyze the structural difference between ephemeral AI output and committed typed artifacts by comparing commit density against retrieval surface via `cex_retriever.py`."
  - id: lo03
    verb: Evaluate
    bloom_level: Evaluate
    statement: "Evaluate a CEXAI repository's investment value using the six-dimension valuation framework and contrast it against a zero-commit AI workflow."
assessment_items:
  - id: a01
    type: code_task
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "Run `git log --oneline --since='7 days ago' | wc -l` then `python _tools/cex_compile.py` on one artifact. Paste the compile output. What do the `[OK]` lines confirm about persistence?"
    rubric: "Full: real git output + compile YAML with id/kind/pillar. Partial: one command only. Zero: describes without running."
  - id: a02
    type: short_answer
    bloom_level: Analyze
    outcome_ref: lo02
    prompt: "`cex_retriever.py --query 'competitor pricing'` returns 3 results on a 500-commit repo and 0 on a 0-commit repo. Give two structural reasons why commit count determines retrieval surface, referencing the compile pipeline."
    rubric: "Full: cites (1) frontmatter makes artifacts indexable, (2) compile writes YAML the retriever reads. Partial: one reason. Zero: no system reference."
  - id: a03
    type: evaluation_task
    bloom_level: Evaluate
    outcome_ref: lo03
    prompt: "Your repo has 800 commits, mean quality 8.9, 2.1 avg wikilinks. A competitor uses Claude Projects with 0 commits. Score both on all six valuation dimensions. Provide one technical evidence point per dimension."
    rubric: "Full: all 6 dimensions with technical signals. Partial: 3-5 dimensions. Zero: no dimension structure."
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

Episode 7, Mechanic Series. Target: developer using git daily. Bloom ceiling:
Evaluate. Driver divergence: no analogies, full CLI-depth implementation.
Prerequisite: Ep06 (CLI Tools).

## [0:00-0:30] HOOK

[VISUAL: Terminal, black.]

```
$ git log --oneline | wc -l
847
```

Every line: a typed knowledge write. Your repo is your brain. 847 commits =
847 immutable knowledge writes with provenance.

## [0:30-1:30] PROBLEM

Tab closed. Three decisions, two research findings, one system prompt.
Gone -- in a log file on Anthropic's servers you cannot query.

Three failure modes: **No index** (chat has no retrievable surface),
**no schema** (untyped output cannot be composed), **no diff** (you cannot
`git diff` between thinking sessions).

```bash
$ python _tools/cex_retriever.py --query "competitor pricing"
0 results  # 0 commits indexed
```

## [1:30-3:00] CONCEPT -- Git Primitives as Persistence Operations

| Git primitive | CEXAI operation | What survives |
|---|---|---|
| `git commit` | PERSIST -- typed artifact written | Frontmatter + body, date-stamped |
| `git branch` | EXPLORE -- hypothesis isolated | Experimental knowledge |
| `git merge` | LEARN -- validated hypothesis integrated | Knowledge delta absorbed |
| `git log` | RECALL -- full timeline | Every session with context |
| `git diff` | COMPARE -- version delta | Learning trace |
| `git tag` | RELEASE -- snapshot frozen | Auditable baseline |

F8 COLLABORATE calls `git commit` as its literal persistence instruction.

**Why git over a database:** (1) Immutable audit trail -- `git blame` answers
who changed what, when. Postgres row updates overwrite. (2) Branch-as-
hypothesis -- explore then `merge` only when validated. (3) Distributed
integrity -- every clone is a full backup.

## [3:00-5:00] DEMO -- Commit Graph as Knowledge Accumulation

**Part 1: Measure the knowledge base**

```bash
$ git log --oneline --since="1 week ago" | wc -l
23
$ git log --oneline --since="1 week ago"
a3f91c2 kc_competitor_pricing: SaaS Q2, 4 sources, density 0.91
b82e001 workflow: sales_outreach_v3 -- objection-handling added
c14d7f8 decision_record: postgres_vs_mongodb rationale locked v2.1
```

23 writes in 7 days. Every one retrievable, diffable, `blame`-able.

**Part 2: Compile = index the write**

```bash
$ python _tools/cex_compile.py N01_intelligence/P01_knowledge/kc_competitor_pricing.md
[OK] Frontmatter parsed: id=kc_competitor_pricing kind=knowledge_card pillar=P01
[OK] Schema validated: density=0.91 quality=null
[OK] Compiled -> .cex/compiled/kc_competitor_pricing.yaml
[OK] Index entry written: 3 wikilinks registered
```

`git commit` without compile = save. With compile = persistence operation.
Retriever reads only compiled YAML -- uncompiled commits are invisible.

**Part 3: Retrieval proves the graph**

```bash
$ python _tools/cex_retriever.py --query "competitor pricing" --top 3
[1] kc_competitor_pricing.md  similarity=0.94
[2] kc_saas_market_q2.md      similarity=0.89
[3] decision_record_stack.md  similarity=0.81
```

Every commit is a graph edge. Zero commits = zero edges = O(0) retrieval.

## [5:00-7:00] DEEP DIVE -- Six-Dimension Valuation Framework

From `kc_intelligence_as_digital_asset` -- the six signals that make a
CEXAI repo measurable (like EBITDA makes companies comparable):

| Dimension | Signal | CLI |
|---|---|---|
| Volume | Artifact count by pillar | `cex_index.py --stats` |
| Quality | Mean score, % above 9.0 | `cex_doctor.py` |
| Domain coverage | Distinct P01 KC domains | `cex_retriever.py --domains` |
| Cross-ref density | Avg wikilinks per artifact | `cex_index.py --density` |
| Operational maturity | Live crews, workflows | `cex_doctor.py --ops` |
| Governance depth | Audit logs, lineage, RBAC | lineage_record count |

800 commits, 2,000 artifacts at 9.1 quality, 3.4 wikilinks: six measurable
numbers. Claude Projects with 0 commits: every dimension is zero.

**M&A implication developers miss:** `git clone` is the transfer operation.
The acquirer inherits typed decision logic. A ChatGPT-Teams competitor
delivers nothing -- AI competence resets at seat reassignment. Zero asset.

**Depreciation immunity:** (1) Model upgrades: `system_prompt` injects into
Claude 4.7 unchanged -- contract is frontmatter, not model. (2) Provider
switch: `nucleus_models.yaml` change, no rewrite. (3) Team turnover: Slack
tribal knowledge becomes `decision_record` with `git blame` provenance.

## [7:00-8:30] EXERCISE -- Run the Six-Dimension Audit

```bash
# 1. Count your knowledge writes this week
git log --oneline --since="7 days ago" | wc -l

# 2. Measure retrieval surface
python _tools/cex_retriever.py --query "your main domain" --top 5

# 3. Check your six-dimension state
python _tools/cex_doctor.py
```

Three questions after running:
- How many typed writes this week?
- How many commits produced zero retrieval hits? (compile deficit)
- Which of the six dimensions is your lowest score?

The gap between `git log | wc -l` and retriever hits = your compile deficit.
Recoverable: `python _tools/cex_compile.py --all`.

## [8:30-9:30] RECAP

**1. Commit = Persist:** `git commit` is the write operation for typed knowledge.
Without `cex_compile.py` you are saving, not persisting. F8 runs both.

**2. Commit graph = knowledge graph:** Every compiled commit registers wikilinks
in the index. Query depth is a function of commit volume. 0 commits = O(0).

**3. Diff = learning trace:** `git diff` between artifact versions IS the
learning record. No other AI persistence layer provides version-delta insight.

## [9:30-10:00] CTA

```bash
git log --oneline --since="7 days ago" | wc -l
python _tools/cex_doctor.py
```

Run these now. If doctor returns any dimension at zero: that is your first task.

Episode 8: the X in CEXAI -- Exchange. Multiple developers committing to a
shared typed repo. Valuation math shifts from linear to exponential.

Star the repo. MIT, free. github.com/GatoaoCubo/cex

## Accessibility Notes

- WCAG 2.2 AA: 4.5:1 contrast; captions required (1.2.2); no color-only signals
- CLI output annotations use `[OK]`/`[FAIL]`/`[WARN]` (not emoji or color)
- Terminal font minimum 18px; speaker notes are production-only

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|---|---|---|
| L1 Reaction | 3-question in-player survey (clarity, CLI reproducibility, pacing) | End of video |
| L2 Learning | Assessment items a01-a03 | Immediately after |
| L3 Behavior | Check-in: paste exercise output (3 commands) | 7 days post-watch |
| L4 Results | Commit density delta + doctor score delta (before vs 30 days after) | 30-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[p05_cm_ep07_git_intelligence]] | sibling (driver version) | 0.92 |
| [[kc_intelligence_as_digital_asset]] | upstream (investment thesis) | 0.88 |
| [[p05_cm_ep08_mechanic_exchange]] | downstream (next episode) | 0.72 |
| [[p05_cm_ep06_mechanic_cli_tools]] | upstream (prerequisite) | 0.68 |
| [[p01_kc_8f_pipeline]] | related | 0.44 |
| [[n00_course_module_manifest]] | related | 0.31 |
