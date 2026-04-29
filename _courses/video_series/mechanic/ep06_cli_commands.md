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
bloom_levels: [Apply, Analyze]
episode: 6
series: mechanic
concept: cli_tools
analogy_set: [unix_toolchain, package_manager, ide_extensions]
created: "2026-04-29"
updated: "2026-04-29"
author: course-module-builder
wcag_level: AA
kirkpatrick_level: 2
prerequisites: [ep02_mechanic_8f_pipeline, ep05_mechanic_multi_agent]
tldr: "156 Python tools. Zero tokens. Each does one thing well. Compose them like Unix pipes -- F4 and F6 are the only LLM stages."
learning_outcomes:
  - {id: lo01, verb: Run, bloom_level: Apply, statement: "Invoke cex_compile, cex_doctor, cex_score, cex_retriever and interpret output."}
  - {id: lo02, verb: Compose, bloom_level: Apply, statement: "Chain 3+ tools into compile->validate->score via &&."}
  - {id: lo03, verb: Analyze, bloom_level: Analyze, statement: "Map each tool to its 8F stage and calculate token cost delta vs raw LLM."}
assessment_items:
  - {id: a01, type: mc, bloom_level: Apply, outcome_ref: lo01, prompt: "cex_doctor.py: H04 FAIL id mismatch. Fix?", options: ["Delete+regenerate","Edit id in frontmatter","cex_compile --fix","Bump version"], correct: [1]}
  - {id: a02, type: short_answer, bloom_level: Apply, outcome_ref: lo02, prompt: "Write the && pipeline: compile -> doctor -> score."}
  - {id: a03, type: mc, bloom_level: Analyze, outcome_ref: lo03, prompt: "Which 8F stages require LLM? Select all.", options: ["F1","F4","F6","F7","F8"], correct: [1,2]}
tags: [course_module, video, roteiro, mechanic, cli_tools, unix_pipeline, zero_token, cexai, developer]
related:
  - "[[p01_kc_8f_pipeline]]"
  - "[[p05_cm_ep02_mechanic_8f_pipeline]]"
  - "[[p05_cm_ep07_mechanic_git_intelligence]]"
  - "[[n00_course_module_manifest]]"
---

## Overview

Episode 6 Mechanic. Developers who clone and want to USE the tools: real CLI
output, composable pipelines, token cost math. Maps each 8F stage to its
zero-token tool. Only F4 and F6 touch the LLM.

## [0:00-0:30] HOOK

[VISUAL: Terminal. No spinner.]

```
$ ls _tools/cex_*.py | wc -l
156
```

156 Python tools. Each does one thing well. None calls an LLM.

[VISUAL: Token counter frozen at $0.00.]

Every validation, every search, every compilation -- free.

## [0:30-1:30] PROBLEM

[VISUAL: Left: raw LLM validation call. Right: cex_doctor.py, instant.]

Without tooling every infrastructure operation routes through the model.
Validation: 800 tokens. Search: 600. Compilation: 400. That is 1800 tokens of
clerical overhead per artifact. At 30 artifacts: infrastructure burn, not
intelligence spend.

[Speaker note: pause. Developers think in cost per unit.]

The Unix answer: small tools, each doing one thing, piped together.

## [1:30-3:00] CONCEPT

Three properties define the 156-tool layer:

**1. Single responsibility.** `cex_doctor.py` validates. `cex_compile.py`
compiles. `cex_score.py` scores. `cex_retriever.py` searches. One tool, one job.

**2. Composable via shell.** Every tool reads argv, writes stdout, exits POSIX.
`&&` halts on first non-zero exit. Three tools chained: zero tokens, two seconds.

**3. Pillar-aware.** `cex_doctor.py` loads the schema for the artifact's pillar.
`cex_compile.py` writes to `compiled/` under the correct pillar directory.

[VISUAL: ESLint=cex_doctor. Prettier=cex_compile. Copilot=LLM. Same boundary.]

Rule: structural -> tool. Reasoning or generation -> LLM.

## [3:00-5:00] DEMO

[VISUAL: Terminal. Full output shown before advancing. Hold two seconds each.]

**cex_compile.py -- F8**
```
$ python _tools/cex_compile.py P01_knowledge/kc_react_hooks.md
[OK] Wikilinks resolved: 3/3
[OK] Compiled -> compiled/kc_react_hooks.yaml
[OK] Index updated
```

**cex_doctor.py -- F7 structural gate**
```
$ python _tools/cex_doctor.py P01_knowledge/kc_react_hooks.md
H01 PASS  frontmatter parses
H02 PASS  id matches filename
H04 PASS  quality=null
H06 PASS  body=4821 <= 8192 bytes
H07 PASS  density=0.88 >= 0.85
Score: 9.1  Gates: 7/7  [PUBLISHABLE]
```

Any FAIL blocks publication before the LLM reruns.

**cex_score.py -- F7 hybrid**
```
$ python _tools/cex_score.py P01_knowledge/kc_react_hooks.md
L1 STRUCTURAL  8.8  (free)
L2 RUBRIC      9.0  (free)
L3 SEMANTIC    9.2  (LLM, ~2100 tokens -- only if L1+L2 >= 8.5)
Composite: 9.0  [30%+30%+40%]  cache: written
```

Layers 1 and 2 are free. Layer 3 fires only when the artifact earns it.

**cex_retriever.py -- F3**
```
$ python _tools/cex_retriever.py "React hooks state management"
1. kc_react_patterns.md      0.94  P01_knowledge
2. kc_react_hooks.md         0.91  P01_knowledge
3. p03_pt_react_component.md 0.82  P03_prompt
elapsed: 0.31s  tokens: 0
```

TF-IDF across the full corpus. Sub-second. Zero tokens.

## [5:00-7:00] DEEP DIVE

| 8F Stage | Tool | Tokens |
|----------|------|--------|
| F1 CONSTRAIN | cex_run.py + cex_intent_resolver.py | 0 |
| F2 BECOME | builder ISO loader (file read) | 0 |
| F3 INJECT | cex_retriever.py + cex_preflight.py | 0 |
| F4 REASON | LLM | ~1000 |
| F5 CALL | cex_capability_index.py | 0 |
| F6 PRODUCE | LLM | ~3000 |
| F7 GOVERN | cex_doctor.py + cex_score.py L1+L2 | 0 |
| F8 COLLABORATE | cex_compile.py + cex_index.py | 0 |

Six of eight stages: zero tokens. LLM touches only F4 and F6.

[VISUAL: Bar chart. Raw: 500K tokens / 30 artifacts. Mode A+tools: 300K.
Mode B decomposed: 150K.]

**Full compose pipeline:**
```bash
python _tools/cex_compile.py kc_react_hooks.md \
  && python _tools/cex_doctor.py kc_react_hooks.md \
  && python _tools/cex_score.py kc_react_hooks.md
```

Each stage isolated and re-runnable independently. That debuggability is what
pure-LLM pipelines cannot offer.

**cex_evolve.py caveat:** calls the LLM. Use `--mode heuristic` (free) before
`--mode agent` (costs tokens). Target specific files, not the full corpus.

## [7:00-8:30] EXERCISE

**Task 1:** `ls _tools/cex_*.py | wc -l` then `--help` on three unfamiliar
tools. The docstring states which 8F stage each services.

**Task 2:** Pick any `.md` artifact:
```bash
python _tools/cex_compile.py <artifact> && python _tools/cex_doctor.py <artifact>
```
Note which gates pass, which fail. Fix one FAIL before Task 3.

**Task 3:** Extend with score:
```bash
python _tools/cex_compile.py <a> && python _tools/cex_doctor.py <a> \
  && python _tools/cex_score.py <a>
```
Run on two artifacts. Compare composite scores.

**Stretch (lo03):** `cex_run.py --dry-run`. Calculate F4+F6 token share.
Target: below 40% LLM dependency ratio.

## [8:30-9:30] RECAP

**1.** 156 tools, zero tokens. F1 F2 F3 F5 F7 F8 tool-native. Only F4 and F6
require the LLM.

**2.** Composable via `&&`. POSIX exit codes. Failure halts the chain. Every
stage independently re-runnable.

**3.** Token delta scales with artifact count. 500K raw vs 150K Mode B.
The tool layer pays dividends on every subsequent run.

## [9:30-10:00] CTA

All 156 tools in `_tools/`. Every one has `--help`. Clone, run
`ls _tools/cex_*.py | wc -l`. The number is real.

Episode 7: every `git commit` persists intelligence. See you there.

[VISUAL: github.com/GatoaoCubo/cex]

## Accessibility

- 4.5:1 contrast on terminal overlays (WCAG 2.2 AA SC 1.4.3)
- Closed captions required (WCAG 1.2.2)
- PASS/FAIL as text labels, not color-only (WCAG 1.4.1)
- Terminal output: line-by-line reveal for screen readers

## Evaluation (Kirkpatrick)

| Level | Method | Timing |
|-------|--------|--------|
| L1 Reaction | 3-question in-player survey | End of video |
| L2 Learning | a01-a03 + Task 2 screenshot | Immediately after |
| L3 Behavior | "Did you chain tools?" check-in | 7 days post |
| L4 Results | Cohort token cost vs baseline | 60-day close |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_8f_pipeline]] | upstream context | 0.72 |
| [[p05_cm_ep02_mechanic_8f_pipeline]] | prerequisite | 0.68 |
| [[p05_cm_ep07_mechanic_git_intelligence]] | downstream | 0.59 |
| [[n00_course_module_manifest]] | related | 0.31 |
