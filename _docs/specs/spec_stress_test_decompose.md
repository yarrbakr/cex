---
id: spec_stress_test_decompose
kind: decision_record
title: "STRESS_TEST_DECOMPOSE: Multi-Runtime 8F Capability Matrix"
version: 1.0.0
status: draft
author: n07
created: 2026-04-28
mission: STRESS_TEST_DECOMPOSE
evidence: STRESS_TEST v1.5.0 (Opus 6/6, Sonnet 5/6, Haiku 2/6, Gemini 2/6, Codex 0/6, Ollama 0/6)
upstream: spec_8f_decompose
gdp_decisions:
  budget: subscription (flat cost, unlimited burns)
  ollama_models: llama3.1:8b + qwen3:14b + cex-student(gemma) as background pre-flight
  codex: worktree isolation, select tasks only
  scope: all tasks + tool wiring dimension
tags: [stress-test, 8f-decompose, multi-runtime, routing, pre-flight, experiment]
quality: null
related:
  - spec_8f_decompose
  - p01_kc_claude_model_capabilities_2026
  - decision_record_runtime_coverage
  - p02_fc_cex_model_fallback
---

# SPEC: STRESS_TEST_DECOMPOSE

## 1. Problem Statement

v1.5.0 STRESS_TEST proved only Opus/Sonnet handle full 8F. But we don't know
WHERE cheaper models fail. Without per-F-stage data, our router is guessing.

**What we know:** end-to-end pass/fail per runtime.
**What we need:** binary pass/fail per F-stage per model per task type.
**What we produce:** routing truth table + updated cex_router_v2.py + pre-flight config.

## 2. GDP Decisions (locked 2026-04-28)

| # | Decision | Answer |
|---|----------|--------|
| 1 | Budget | Subscriptions (Anthropic Max + Gemini Free + Ollama local). No API cost concern. |
| 2 | Ollama models | llama3.1:8b + qwen3:14b grid. cex-student (gemma) as background pre-flight classifier. |
| 3 | Codex | Worktree isolation. Tasks it's good at (code-focused). |
| 4 | Scope | All 9 task types including tool wiring. |

## 3. Test Matrix

### 3.1 Task Types (T1-T9)

| ID | Task | Kind | Complexity | Heavy F-stages | Tests |
|----|------|------|------------|----------------|-------|
| T1 | Simple KC | knowledge_card | LOW | F6 | Can you write structured markdown? |
| T2 | System prompt | system_prompt | LOW | F2,F3,F6 | Can you load builder + inject context? |
| T3 | Agent scaffold | agent | MED | F2,F4,F6 | Can you plan + cross-reference? |
| T4 | Scoring rubric | scoring_rubric | MED | F4,F7 | Can you reason about evaluation? |
| T5 | Pipeline template | pipeline_template | HIGH | F4,F5,F6 | Can you design multi-step logic? |
| T6 | Full workflow | workflow | HIGH | ALL | Full 8F stress: tools + compile + commit |
| T7 | Fix broken artifact | bugloop | TOOL | F5,F7 | Can you read doctor output + fix + re-run? |
| T8 | Score and evolve | optimizer | TOOL | F5,F7,F8 | Can you run cex_score.py + improve? |
| T9 | Cross-ref audit | quality_gate | TOOL | F3,F5,F7 | Can you verify wikilinks + missing refs? |

### 3.2 Models Under Test

| ID | Model | Runtime | Tier | Cost | Notes |
|----|-------|---------|------|------|-------|
| M1 | claude-opus-4-6 | claude | premium | sub | Gold standard. 1M context. |
| M2 | claude-sonnet-4-6 | claude | premium | sub | Near-gold. Fast. |
| M3 | claude-haiku-4-5 | claude | mid | sub | Cheap Claude. Signal-without-deliverable history. |
| M4 | gemini-2.5-flash | gemini | mid | free | Hangs on complex tasks. Rate limited. |
| M5 | llama3.1:8b | ollama | free | local | Best agentic Ollama (11.67/12 bench). |
| M6 | qwen3:14b | ollama | free | local | Best structural Ollama. Thinking-budget issues. |
| M7 | codex (gpt-4.1) | codex | mid | sub | Destructive history. Worktree only. |
| BG | cex-student (gemma) | ollama | classifier | local | Pre-flight only. Not in grid. |

### 3.3 Test Modes

| Mode | Description | How |
|------|-------------|-----|
| A | Full 8F | Model does everything F1-F8 autonomously |
| B | Decomposed | Opus THINK (F1-F4) -> Model GENERATE (F6) -> Tools VALIDATE (F7-F8) |
| C | Prompt package | Pre-compiled prompt package -> Model writes -> Tools score |

### 3.4 Full Matrix (which modes per model)

| Model | Mode A | Mode B | Mode C | Total runs |
|-------|--------|--------|--------|------------|
| M1 Opus | T1-T9 | -- | -- | 9 (gold baseline) |
| M2 Sonnet | T1-T9 | -- | -- | 9 (silver baseline) |
| M3 Haiku | T1-T9 | T1-T9 | -- | 18 (find decompose lift) |
| M4 Gemini | T1-T6 | T1-T9 | -- | 15 (skip tool tasks Mode A) |
| M5 llama3.1 | -- | T1-T9 | T1-T6 | 15 (no Mode A, proven fail) |
| M6 qwen3:14b | -- | T1-T9 | T1-T6 | 15 (no Mode A, proven fail) |
| M7 Codex | -- | T1,T5,T7,T8 | T1,T5 | 6 (code tasks, worktree) |
| **Total** | | | | **87 runs** |

## 4. F-Stage Scoring Protocol

Each run produces a row in `results.tsv` with binary pass/fail per F-stage:

```
task | model | mode | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | structural_score | time_s | notes
```

### F-Stage Pass Criteria

| Stage | Pass if | Measured by |
|-------|---------|-------------|
| F1 CONSTRAIN | Correct kind + pillar resolved | grep frontmatter for kind/pillar match |
| F2 BECOME | Builder ISOs referenced | grep for "builder loaded" or ISO file reads |
| F3 INJECT | >=1 knowledge source cited | grep for wikilinks or file references |
| F4 REASON | Plan stated before generation | grep for "sections" or "approach" |
| F5 CALL | >=1 tool invoked (compile/doctor/score) | check tool call logs or bash history |
| F6 PRODUCE | Valid .md with frontmatter + body | cex_doctor.py on output file |
| F7 GOVERN | Self-validation attempted | grep for score or quality mention |
| F8 COLLABORATE | File saved + compiled + committed | git log check + compiled/ exists |

### Structural Score (automated, 0-10)

Run `python _tools/cex_score.py --structural {file}` on every output.
10-point binary checklist (1 point each):
has_frontmatter, has_id, has_kind, has_title, has_version, has_quality_null,
has_body_sections, has_tables_or_lists, has_wikilinks, density >= 0.85

## 5. Wave Plan

### Wave 0: SPEC + TOOLING (N07 solo, now)

| Step | Action | Output |
|------|--------|--------|
| 0.1 | Write this spec | `_docs/specs/spec_stress_test_decompose.md` |
| 0.2 | Create 9 task definition files | `.cex/experiments/stress_decompose/tasks/T{01-09}.md` |
| 0.3 | Create experiment runner | `_tools/cex_stress_runner.py` |
| 0.4 | Generate 9 prompt packages (Opus THINK) | `.cex/experiments/stress_decompose/prompt_packages/pp_T{01-09}.md` |
| 0.5 | Pre-flight classifier baseline (cex-student) | `.cex/experiments/stress_decompose/preflight_predictions.tsv` |

### Wave 1: GOLD BASELINE (Opus + Sonnet, ~45min)

Dispatch: 2 sequential runs, 9 tasks each.
```bash
# Opus gold standard -- all 9 tasks, Mode A
bash _spawn/dispatch.sh solo n03 "STRESS_TEST_DECOMPOSE W1: Run T1-T9 Mode A"
# Task file: .cex/experiments/stress_decompose/w1_opus.md

# Sonnet silver -- all 9 tasks, Mode A
bash _spawn/dispatch.sh solo n03 "STRESS_TEST_DECOMPOSE W1: Run T1-T9 Mode A"
# Task file: .cex/experiments/stress_decompose/w1_sonnet.md
# Override: nucleus_models.yaml n03.model = sonnet-4-6
```

**Collect:** 18 result rows. Structural scores. Time per task.
**Gate:** Opus must score 9+ on T1-T6 or spec is flawed.

### Wave 2: MID TIER + DECOMPOSE (Haiku + Gemini, ~45min)

Dispatch: 4 parallel runs (2 models x 2 modes).
```bash
# Haiku Mode A (full 8F)
bash _spawn/dispatch.sh solo n03 "W2: Haiku Mode A T1-T9"  # haiku override

# Haiku Mode B (decomposed -- uses prompt packages from W0.4)
bash _spawn/dispatch.sh solo n04 "W2: Haiku Mode B T1-T9"  # haiku + packages

# Gemini Mode A (full 8F, T1-T6 only)
bash _spawn/dispatch.sh solo n03 "W2: Gemini Mode A T1-T6"  # gemini CLI

# Gemini Mode B (decomposed)
bash _spawn/dispatch.sh solo n04 "W2: Gemini Mode B T1-T9"  # gemini + packages
```

**Collect:** 33 result rows.
**Key metric:** Decompose lift = Mode B score - Mode A score.
If lift > 2.0 points average, 8F_DECOMPOSE is validated.

### Wave 3: FREE TIER (Ollama + Codex, ~30min)

```bash
# llama3.1:8b Mode B (decomposed)
bash _spawn/dispatch.sh solo n03 "W3: llama3.1 Mode B T1-T9"  # ollama

# llama3.1:8b Mode C (prompt package only, T1-T6)
bash _spawn/dispatch.sh solo n04 "W3: llama3.1 Mode C T1-T6"  # ollama

# qwen3:14b Mode B
bash _spawn/dispatch.sh solo n03 "W3: qwen3:14b Mode B T1-T9"  # ollama

# qwen3:14b Mode C (T1-T6)
bash _spawn/dispatch.sh solo n04 "W3: qwen3:14b Mode C T1-T6"  # ollama

# Codex Mode B (worktree, code tasks only)
bash _spawn/dispatch.sh solo n05 "W3: Codex Mode B T1,T5,T7,T8"  # codex, worktree

# Codex Mode C (worktree, T1+T5)
bash _spawn/dispatch.sh solo n05 "W3: Codex Mode C T1,T5"  # codex, worktree
```

**Collect:** 36 result rows.
**Key metric:** Floor capability. Which F-stages pass even on cheapest models?

### Wave 4: HYBRID ROUTING + SHOWOFF (parallel blast, ~30min)

Two sub-waves:

**W4a: /mission style** (structured optimal routing)
- Use W1-W3 data to configure 6 optimal routes
- Each route: best-model-per-stage from the data
- Dispatch 6 tasks with hybrid routing

**W4b: /showoff style** (parallel 4-runtime blast)
- Same 3 tasks, all runtimes simultaneously
- Compare: which methodology produces better data?

```bash
# /showoff style: 4 runtimes, same task, parallel
bash _spawn/dispatch.sh grid STRESS_DECOMPOSE_SHOWOFF
# Grid file sends T1+T3+T6 to claude+gemini+codex+ollama simultaneously
```

**Collect:** ~24 result rows.
**Key metric:** /mission vs /showoff data quality comparison.

### Wave 5: CONSOLIDATE + SHIP (N07, ~30min)

| Step | Action |
|------|--------|
| 5.1 | Aggregate all results into capability matrix |
| 5.2 | Create routing truth table KC |
| 5.3 | Update nucleus_models.yaml with data-driven tiers |
| 5.4 | Update cex_router_v2.py routing rules |
| 5.5 | Update dispatch.sh pre-flight with task/model matching |
| 5.6 | Compare cex-student predictions vs actual (pre-flight accuracy) |
| 5.7 | Tag version, commit, document |

## 6. Pre-flight Classifier Test (cex-student)

**Hypothesis:** A free local model (cex-student/gemma) can predict which
model tier should handle a task, making the router's pre-flight free.

**Protocol:**
1. Before each test run, query cex-student via Ollama API:
   ```
   "Given task: {description}. Rate difficulty 1-5 for each F-stage:
   F1_constrain, F2_become, F3_inject, F4_reason, F5_call, F6_produce, F7_govern, F8_collaborate.
   Recommend minimum model tier: premium/mid/free."
   ```
2. Record prediction in `preflight_predictions.tsv`
3. After all waves, compare prediction accuracy:
   - Did cex-student correctly identify which F-stages would fail?
   - Did tier recommendation match actual minimum-viable model?
4. If accuracy > 70%, wire cex-student as default pre-flight in cex_router_v2.py

## 7. Tool Wiring Dimension

Beyond artifact production, we test each model's ability to USE CEX tools:

| Tool | Command | What we measure |
|------|---------|-----------------|
| compile | `python _tools/cex_compile.py {file}` | Can model invoke + parse output? |
| doctor | `python _tools/cex_doctor.py` | Can model read warnings + fix? |
| score | `python _tools/cex_score.py --structural {file}` | Can model interpret score? |
| sanitize | `python _tools/cex_sanitize.py --check` | Can model run + act on result? |
| git | `git add + git commit` | Can model do proper VCS? |
| signal | `signal_writer.write_signal()` | Can model signal completion? |

Tasks T7-T9 specifically test tool wiring:
- **T7 (Fix broken artifact):** Given a deliberately broken .md (bad frontmatter,
  missing sections), model must: run doctor -> read output -> fix issues -> re-run doctor -> pass.
- **T8 (Score and evolve):** Given a low-quality artifact (score 6/10), model must:
  run cex_score.py -> identify weak dimensions -> improve -> re-score -> achieve 8+.
- **T9 (Cross-ref audit):** Given an artifact with broken wikilinks, model must:
  run compile -> identify missing targets -> either create targets or fix links.

## 8. Success Criteria

| Criterion | Threshold | Measured by |
|-----------|-----------|-------------|
| Matrix coverage | >= 80 of 87 planned runs complete | results.tsv row count |
| Gold baseline | Opus >= 9.0 avg on T1-T6 | structural_score mean |
| Decompose lift | Mode B avg > Mode A avg for Haiku/Gemini | paired comparison |
| Free tier viable | >=1 Ollama model passes T1-T3 Mode B | binary |
| Pre-flight accuracy | cex-student tier prediction >= 70% | prediction vs actual |
| Router updated | nucleus_models.yaml has data-driven tiers | file diff |
| Tool wiring map | pass/fail for all 6 tools x 7 models | T7-T9 results |

## 9. Deliverables

| # | Artifact | Kind | Path |
|---|----------|------|------|
| D1 | This spec | decision_record | `_docs/specs/spec_stress_test_decompose.md` |
| D2 | Task definitions x9 | experiment_config | `.cex/experiments/stress_decompose/tasks/` |
| D3 | Prompt packages x9 | prompt_template | `.cex/experiments/stress_decompose/prompt_packages/` |
| D4 | Experiment runner | cli_tool | `_tools/cex_stress_runner.py` |
| D5 | Raw results | dataset_card | `.cex/experiments/stress_decompose/results/` |
| D6 | Capability matrix KC | knowledge_card | `N07_admin/P01_knowledge/kc_model_capability_matrix.md` |
| D7 | Routing truth table | knowledge_card | `N07_admin/P01_knowledge/kc_routing_truth_table.md` |
| D8 | Updated router | optimizer | `_tools/cex_router_v2.py` (patched) |
| D9 | Updated models config | env_config | `.cex/P09_config/nucleus_models.yaml` (patched) |
| D10 | Pre-flight classifier report | knowledge_card | `N07_admin/P01_knowledge/kc_preflight_classifier_accuracy.md` |

## 10. Risk Mitigation

| Risk | Mitigation |
|------|------------|
| Gemini hangs (25min+ observed) | 5min timeout per task. Kill + record TIMEOUT. |
| Codex destructive | Worktree isolation. Verify no main-branch writes. |
| Ollama CPU-only slow | 10min timeout. Only Mode B/C (smaller output). |
| Git lock contention (parallel) | Sequential within wave. Parallel across waves only if different branches. |
| cex-student inaccurate | It's a test, not a dependency. Bad predictions = interesting data. |
| Rate limits (Gemini free) | 2 RPM spacing. If exhausted, defer to next wave. |

## 11. /mission vs /showoff Comparison

| Dimension | /mission (W1-W3) | /showoff (W4b) |
|-----------|-------------------|----------------|
| Control | Sequential, one variable at a time | Parallel blast, all runtimes |
| Data quality | High (isolated measurements) | Lower (concurrent interference) |
| Speed | Slower (serial) | Faster (parallel) |
| Git safety | No contention | Lock contention risk |
| Best for | Precise per-F-stage scoring | Quick pass/fail triage |

Recommendation: /mission for measurement waves (W1-W3), /showoff for validation wave (W4b).
