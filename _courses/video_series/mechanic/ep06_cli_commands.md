---
id: ep06_mechanic_cli_commands
kind: course_module
pillar: P05
nucleus: n04
title: "150+ CLI Commands -- CEXAI Tool Layer for Developers"
version: 1.0.0
quality: null
tier: mechanic
language: en
module_number: 6
course: cexai_video_series
domain: cli_tools
difficulty: intermediate
duration_minutes: 10
format: video_10min
cohort_mode: self_paced
content_format: [video, text]
bloom_levels: [Apply, Analyze]
episode: 6
series: mechanic
concept: cli_tools
analogy_set: [unix_toolchain, package_manager, ide_extensions]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
scorm_version: "none"
xapi_enabled: false
kirkpatrick_level: 2
instructor_led: false
prerequisites: [ep02_mechanic_8f_pipeline, ep05_mechanic_multi_agent]
tldr: "Episode 6: 156 Python tools. Zero tokens. Each does one thing well. Compose them like Unix pipes and your AI brain runs at a fraction of the cost."
learning_outcomes:
  - id: lo01
    verb: Run
    bloom_level: Apply
    statement: "Run cex_run, cex_compile, cex_doctor, cex_score, and cex_retriever with correct arguments and interpret their terminal output."
  - id: lo02
    verb: Compose
    bloom_level: Apply
    statement: "Chain at least three CEXAI tools into a pipeline that mirrors the 8F stages they replace, producing a compiled, validated artifact."
  - id: lo03
    verb: Analyze
    bloom_level: Analyze
    statement: "Identify which 8F stages each tool covers and calculate the token cost delta between a raw LLM workflow and a tool-augmented CEXAI pipeline."
assessment_items:
  - id: a01
    type: multiple_choice
    bloom_level: Apply
    outcome_ref: lo01
    prompt: "cex_doctor.py reports H04 FAIL: id mismatch. Correct fix?"
    options: ["Delete and regenerate", "Edit id field in frontmatter to match filename stem", "Run cex_compile.py --fix", "Increment version"]
    correct: [1]
  - id: a02
    type: short_answer
    bloom_level: Apply
    outcome_ref: lo02
    prompt: "Write the shell pipeline that compiles, validates, and scores an artifact, chained with &&."
  - id: a03
    type: multiple_choice
    bloom_level: Analyze
    outcome_ref: lo03
    prompt: "Which 8F stages require an LLM call? Select all that apply."
    options: ["F1 CONSTRAIN", "F4 REASON", "F6 PRODUCE", "F7 GOVERN", "F8 COLLABORATE"]
    correct: [1, 2]
tags: [course_module, video, roteiro, mechanic, cli_tools, unix_pipeline, zero_token, cexai, tools, developer]
related:
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep02_mechanic_8f_pipeline]]"
  - "[[p05_cm_ep05_mechanic_multi_agent]]"
  - "[[p05_cm_ep07_mechanic_git_intelligence]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 6 Mechanic. Audience: developers who clone the repo and want to USE the
tools. Real CLI output, composable pipelines, token cost math. Prerequisite: Ep02
(8F stages). This episode maps each 8F stage to its zero-token tool.

## [0:00-0:30] HOOK

[VISUAL: Terminal. No spinner. Command runs.]

```
$ ls _tools/cex_*.py | wc -l
156
```

[VISUAL: "156" appears large on screen. No animation. Just the number.]

156 Python tools. Each does one thing well. None of them call an LLM.

[VISUAL: Token counter frozen at $0.00.]

Every validation, every search, every compilation -- free. This episode is the
tool layer. Let's enumerate it.

## [0:30-1:30] PROBLEM

[VISUAL: Two terminals. Left: raw LLM validation call. Right: cex_doctor.py,
instant.]

Without tooling, every infrastructure operation -- validate frontmatter, search
corpus, compile to YAML -- routes through the model. Validation: 800 tokens.
Search: 600. Compilation: 400. That is 1800 tokens of clerical overhead before
a single reasoning step. At 30 artifacts per session: infrastructure burn, not
intelligence spend.

[Speaker note: pause. Developers think in cost per unit.]

The Unix answer is 50 years old: small tools, each doing one thing, composable
via pipes. CEXAI adopted it wholesale.

[VISUAL: `grep --help` manpage. Then `cex_doctor.py --help`. Same format.]

## [1:30-3:00] CONCEPT

[VISUAL: Title card: "The CEX Unix Philosophy"]

Three properties define the 156-tool layer:

**1. Single responsibility.** `cex_doctor.py` validates. `cex_compile.py`
compiles. `cex_score.py` scores. `cex_retriever.py` searches. One tool, one
job. Violation is a bug.

**2. Composable via shell.** Every tool reads from argv, writes to stdout,
exits with POSIX code. Pipe them:

```bash
python _tools/cex_compile.py artifact.md \
  && python _tools/cex_doctor.py \
  && python _tools/cex_score.py artifact.md
```

Three tools, zero tokens, under two seconds. `&&` halts on first FAIL.

**3. Pillar-aware.** Tools understand the 12-pillar taxonomy. `cex_doctor.py`
loads the correct schema per pillar. `cex_compile.py` writes to the correct
`compiled/` directory. The 12P structure is the index.

[VISUAL: ESLint = cex_doctor. Prettier = cex_compile. GitHub Copilot = the
LLM. IDE extensions run local. Copilot calls the cloud. Same boundary.]

The rule: structural operation -> tool. Generation or reasoning -> LLM.
Nothing crosses that boundary.

## [3:00-5:00] DEMO

[VISUAL: Terminal. Each command runs in sequence. Output shown completely before
moving to the next.]

**Tool 1 -- cex_run.py (unified entry, F1)**
```
$ python _tools/cex_run.py "build a knowledge_card about React hooks" --dry-run
[CONSTRAIN] kind=knowledge_card pillar=P01 nucleus=N03
[INJECT]    kc_react_patterns.md + 3 examples  match=78%
[DRY RUN]   prompt_package -> .cex/runtime/packages/pp_react_hooks.md
[TOKENS]    F1-F4: 0 (tools)  F6: ~3200 (LLM)
```

**Tool 2 -- cex_compile.py (F8)**
```
$ python _tools/cex_compile.py P01_knowledge/kc_react_hooks.md
[OK] Wikilinks resolved: 3 of 3
[OK] Compiled -> P01_knowledge/compiled/kc_react_hooks.yaml
[OK] Index updated
```

**Tool 3 -- cex_doctor.py (F7 structural)**
```
$ python _tools/cex_doctor.py P01_knowledge/kc_react_hooks.md
H01 PASS  frontmatter parses
H02 PASS  id=kc_react_hooks matches filename
H04 PASS  quality=null (not self-scored)
H06 PASS  body=4821 bytes <= 8192 max
H07 PASS  density=0.88 >= 0.85 target
Score: 9.1  Gates: 7/7  [PUBLISHABLE]
```

**Tool 4 -- cex_score.py (F7 hybrid)**
```
$ python _tools/cex_score.py P01_knowledge/kc_react_hooks.md
Layer 1 STRUCTURAL  8.8  (free, instant)
Layer 2 RUBRIC      9.0  (free, instant)
Layer 3 SEMANTIC    9.2  (1 LLM call, ~2100 tokens -- fires only if L1+L2 >= 8.5)
Composite: 9.0  [30%+30%+40%]
Cache: written (content hash -- no re-score on unchanged files)
```

**Tool 5 -- cex_retriever.py (F3)**
```
$ python _tools/cex_retriever.py "React hooks state management"
1. kc_react_patterns.md      0.94  P01_knowledge
2. kc_react_hooks.md         0.91  P01_knowledge
3. p03_pt_react_component.md 0.82  P03_prompt
elapsed: 0.31s  tokens: 0
```

[Speaker note: hold each output two seconds. Developers read terminal output.]

## [5:00-7:00] DEEP DIVE

[VISUAL: 8F diagram, each stage annotated with tool or LLM tag.]

| 8F Stage | Tool | Tokens |
|----------|------|--------|
| F1 CONSTRAIN | cex_run.py + cex_intent_resolver.py | 0 |
| F2 BECOME | builder ISO loader (file read) | 0 |
| F3 INJECT | cex_retriever.py + cex_preflight.py | 0 |
| F4 REASON | LLM | ~1000 |
| F5 CALL | cex_capability_index.py | 0 |
| F6 PRODUCE | LLM | ~3000 |
| F7 GOVERN | cex_doctor.py + cex_score.py (L1+L2) | 0 |
| F8 COLLABORATE | cex_compile.py + cex_index.py | 0 |

Six of eight stages: zero tokens. The LLM touches F4 and F6 only.

[VISUAL: Bar chart. Raw LLM: 500K tokens / 30 artifacts. Mode A + tools:
300K. Mode B decomposed: 150K.]

**Full compose pipeline:**

```bash
python _tools/cex_run.py "build knowledge_card about React hooks" \
  && python _tools/cex_compile.py P01_knowledge/kc_react_hooks.md \
  && python _tools/cex_doctor.py P01_knowledge/kc_react_hooks.md \
  && python _tools/cex_score.py P01_knowledge/kc_react_hooks.md
```

`&&` halts on first non-zero exit. Fix the structural issue, re-run from
`cex_compile.py`. Each stage is isolated, observable, re-runnable. That
is debuggability pure-LLM pipelines cannot offer.

**Caveat -- cex_evolve.py is not free.** It calls the LLM to improve
low-scoring artifacts. Use `--mode heuristic` (free density rewrite)
before committing `--mode agent` (costs tokens). Target specific artifacts,
not the full corpus.

```
$ python _tools/cex_evolve.py --target P01_knowledge/kc_react_hooks.md --mode heuristic
[HEURISTIC] density 0.82 -> 0.88 (no LLM)
[SCORE]     8.4 -> 9.0  delta=+0.6
```

## [7:00-8:30] EXERCISE

[VISUAL: Clean terminal. Tasks appear one at a time.]

**Task 1 -- Discover (lo01)**
```bash
ls _tools/cex_*.py | wc -l
python _tools/cex_doctor.py --help
python _tools/cex_retriever.py --help
```
Run `--help` on any three tools you have not used. Read the argument list.
The docstring states which 8F stage it services.

**Task 2 -- Execute (lo01)**
Pick any `.md` artifact in your repo:
```bash
python _tools/cex_compile.py <your_artifact.md> \
  && python _tools/cex_doctor.py <your_artifact.md>
```
Note which gates pass, which fail. Fix one FAIL before Task 3.

**Task 3 -- Compose (lo02)**
Extend Task 2 with score:
```bash
python _tools/cex_compile.py <artifact> \
  && python _tools/cex_doctor.py <artifact> \
  && python _tools/cex_score.py <artifact>
```
Run on two different artifacts. Compare composite scores. Identify
the lowest-scoring dimension in each.

[Speaker note: pause after each task. Developers learn by doing.]

**Stretch (lo03):** Run `cex_run.py --dry-run` on an intent. Read the token
estimate at F4 and F6. Calculate their share of the total. Target: below 40%
LLM dependency ratio.

## [8:30-9:30] RECAP

[VISUAL: Three bullets. One at a time. No animation. Developer pace.]

**1. 156 tools, zero tokens.** Every structural operation in the 8F pipeline
has a dedicated CLI tool. F1, F2, F3, F5, F7, F8 are tool-native. Only F4
REASON and F6 PRODUCE require the LLM.

**2. Composable via `&&`.** Pipe tools like Unix commands. Each exits with
a POSIX code. Failure halts the chain. Each stage is independently
observable and re-runnable. This is debuggability that pure-LLM pipelines
cannot offer.

**3. Token delta scales with artifact count.** 30 artifacts: 500K (raw)
vs 150K (Mode B + tools). The tool layer is a one-time setup that pays
dividends on every subsequent run, every future artifact, every session.

## [9:30-10:00] CTA

[VISUAL: github.com/GatoaoCubo/cex]

The 156 tools are all in `_tools/`. Every one has `--help`. Clone the repo,
run `ls _tools/cex_*.py | wc -l` yourself. The number is real.

Episode 7: every `git commit` persists intelligence. We cover how the commit
graph becomes a queryable knowledge layer -- and which tools make that
automatic. See you there.

[VISUAL: github.com/GatoaoCubo/cex -- in the description.]

## Accessibility Notes

- 4.5:1 contrast on terminal overlays (WCAG 2.2 AA, SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- No color-only signals: PASS/FAIL are text labels (WCAG 1.4.1)
- Terminal output: line-by-line reveal for screen readers
- Speaker notes: production only, never displayed

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | a01-a03 + Task 2 screenshot | Immediately after |
| L3 Behavior | "Did you chain tools in next session?" check-in | 7 days post |
| L4 Results | Cohort token cost reduction vs baseline | 60-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_8f_pipeline]] | upstream context | 0.72 |
| [[p05_cm_ep02_mechanic_8f_pipeline]] | prerequisite | 0.68 |
| [[p05_cm_ep05_mechanic_multi_agent]] | prerequisite | 0.61 |
| [[p05_cm_ep07_mechanic_git_intelligence]] | downstream | 0.59 |
| [[n00_course_module_manifest]] | related | 0.31 |
