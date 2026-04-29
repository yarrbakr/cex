---
id: spec_stress_test_toolchain
kind: constraint_spec
pillar: P06
title: "STRESS_TEST_TOOLCHAIN: Pytest Coverage + Adversarial Fuzzing + Builder Smoke + Cross-Runtime Parity"
version: 1.0.0
created: 2026-04-29
updated: 2026-04-29
author: n07_orchestrator
domain: testing
quality: null
quality_target: 9.0
status: SPEC
scope: cross-nucleus
depends_on: [spec_stress_test_decompose]
tags: [stress-test, pytest, fuzzing, builder-smoke, cross-runtime, codex, gemini, quality]
tldr: "4-wave stress test: W1 pytest for 20 critical untested tools, W2 adversarial fuzzing (50 cases), W3 builder smoke matrix (30 kinds), W4 cross-runtime parity (Claude vs Gemini vs Codex)."
density_score: null
related:
  - spec_stress_test_decompose
  - kc_stress_test_decompose_results
  - spec_8f_decompose
  - decision_record_runtime_coverage
---

# STRESS_TEST_TOOLCHAIN

## 1. Problem Statement

CEXAI claims 153 tools, 305 builders, 300 kinds, 4 runtimes. Prior STRESS_TEST_DECOMPOSE
(v1.5.0) validated 9 task types across 8 model configs. Three gaps remain:

| Gap | Risk | Evidence |
|-----|------|----------|
| 140/168 cex_*.py tools have NO pytest coverage | Regressions in core pipeline undetected | `comm -23 all_tools tested_tools = 140` |
| 20 CRITICAL pipeline tools untested | 8f_runner, router_v2, crew, mission, sanitize, flywheel -- 0 tests | grep on test file names vs tool names |
| 291/300 kinds never stress-tested end-to-end | Builder ISOs may produce artifacts that fail doctor | Only T01-T09 (9 kinds) tested |
| Cross-runtime parity unknown beyond 9 tasks | Routing truth table covers 9/300 kinds | kc_stress_test_decompose_results |

## 2. Strategy

4 waves, ordered by cost (free first, LLM-spend last):

```
W1: Pytest Coverage (N05, 0 cost)
  |
  v
W2: Adversarial Fuzzing (N05, 0 cost)
  |
  v
W3: Builder Smoke Matrix (N03+N05, ~30 Opus calls)
  |
  v
W4: Cross-Runtime Parity (N07+N05, ~30 mixed calls)
```

W1+W2 are parallel (both N05, no dependency).
W3 depends on W1+W2 (tools must be verified before testing builders).
W4 depends on W3 (need baseline quality from Claude before comparing runtimes).

## 3. Wave 1: Pytest Coverage Expansion

### 3.1 Scope

20 critical untested tools (pipeline core):

| # | Tool | Category | Why critical |
|---|------|----------|-------------|
| 1 | cex_8f_runner.py | Pipeline | Executes F1-F8; Mode A + Mode B |
| 2 | cex_router_v2.py | Routing | get_mode(), get_tier(), fallback_chain |
| 3 | cex_sanitize.py | Quality | ASCII gate; pre-commit hook |
| 4 | cex_flywheel_audit.py | Audit | 109-check doc-vs-practice |
| 5 | cex_flywheel_worker.py | Audit | Per-check worker |
| 6 | cex_crew.py | Orchestration | list/show/run crews |
| 7 | cex_crew_runner.py | Orchestration | Execute crew topology |
| 8 | cex_mission.py | Orchestration | decompose + dispatch |
| 9 | cex_mission_runner.py | Orchestration | Autonomous wave execution |
| 10 | cex_mission_dispatch.py | Orchestration | Grid dispatch engine |
| 11 | cex_preflight.py | Context | 3-phase preflight (TF-IDF + Haiku) |
| 12 | cex_preflight_classifier.py | Context | requires_external_context resolver |
| 13 | cex_preflight_runtime.py | Context | Runtime-specific preflight |
| 14 | cex_signal_watch.py | Signals | Poll signal directory |
| 15 | cex_patch_exit_signal.py | Signals | Write exit signal on crash |
| 16 | cex_score_python.py | Quality | Python-native scoring |
| 17 | cex_hook_compiler.py | Hooks | Compile hook configs |
| 18 | cex_8f_enforcer.py | Pipeline | Enforce 8F trace presence |
| 19 | cex_8f_normalizer.py | Pipeline | Normalize F-stage output |
| 20 | cex_8f_tagger.py | Pipeline | Tag artifacts with 8F metadata |

### 3.2 Test Design

Each tool gets a test file `_tools/tests/test_{tool_name}.py` with:

| Test category | Min tests | Example |
|---------------|-----------|---------|
| Import + CLI entry | 1 | `test_import`, `test_cli_help` |
| Happy path | 2-3 | Core function with valid input |
| Error path | 1-2 | Missing file, bad YAML, invalid kind |
| Edge case | 1 | Empty input, oversized input, non-ASCII |

Target: 5-7 tests per tool = 100-140 new tests.

### 3.3 Artifacts

| Action | Path | Kind |
|--------|------|------|
| CREATE | _tools/tests/test_8f_runner.py | unit_eval |
| CREATE | _tools/tests/test_router_v2.py | unit_eval |
| CREATE | _tools/tests/test_sanitize.py | unit_eval |
| CREATE | _tools/tests/test_flywheel_audit.py | unit_eval |
| CREATE | _tools/tests/test_flywheel_worker.py | unit_eval |
| CREATE | _tools/tests/test_crew.py | unit_eval |
| CREATE | _tools/tests/test_crew_runner.py | unit_eval |
| CREATE | _tools/tests/test_mission.py | unit_eval |
| CREATE | _tools/tests/test_mission_runner.py | unit_eval |
| CREATE | _tools/tests/test_mission_dispatch.py | unit_eval |
| CREATE | _tools/tests/test_preflight.py | unit_eval |
| CREATE | _tools/tests/test_preflight_classifier.py | unit_eval |
| CREATE | _tools/tests/test_preflight_runtime.py | unit_eval |
| CREATE | _tools/tests/test_signal_watch.py | unit_eval |
| CREATE | _tools/tests/test_patch_exit_signal.py | unit_eval |
| CREATE | _tools/tests/test_score_python.py | unit_eval |
| CREATE | _tools/tests/test_hook_compiler.py | unit_eval |
| CREATE | _tools/tests/test_8f_enforcer.py | unit_eval |
| CREATE | _tools/tests/test_8f_normalizer.py | unit_eval |
| CREATE | _tools/tests/test_8f_tagger.py | unit_eval |

### 3.4 Acceptance

- [ ] 20 new test files created
- [ ] `pytest _tools/tests/ -q` passes (0 failures)
- [ ] Total test count >= 780 (679 existing + 100 new minimum)
- [ ] Coverage for 20 critical tools > 0% (was 0%)

### 3.5 Nucleus Assignment

**N05** (operations / testing). Solo dispatch with Codex Mode B for code-focused work.

---

## 4. Wave 2: Adversarial Fuzzing

### 4.1 Scope

50 deliberately malformed artifacts testing doctor + compile + score gates.

### 4.2 Fuzz Categories

| # | Category | Count | What it tests | Expected result |
|---|----------|-------|---------------|-----------------|
| 1 | Missing frontmatter entirely | 5 | H01 (frontmatter parses) | doctor FAIL |
| 2 | Frontmatter with wrong kind | 5 | H03 (kind matches) | doctor FAIL |
| 3 | quality not null | 5 | H04 (quality is null) | doctor FAIL |
| 4 | Missing required fields (id, kind, title) | 5 | H05 (required fields) | doctor FAIL |
| 5 | Body exceeds max_bytes | 5 | H06 (body <= max_bytes) | doctor WARN or FAIL |
| 6 | Non-ASCII in .py file | 3 | sanitize gate | sanitize FAIL |
| 7 | Duplicate id in same pillar | 3 | doctor cross-ref | doctor WARN |
| 8 | Broken [[wikilinks]] | 5 | compile or doctor | doctor WARN |
| 9 | Empty body with valid frontmatter | 3 | compile | compile WARN |
| 10 | YAML injection in frontmatter values | 3 | compile/doctor | graceful rejection |
| 11 | Unicode BOM in .md body | 3 | compile | clean handling |
| 12 | Nested YAML in frontmatter | 5 | compile | parse without crash |

### 4.3 Test Harness

A single pytest file: `_tools/tests/test_adversarial_gates.py`

```python
# Pattern: generate artifact in /tmp, run doctor, assert FAIL
@pytest.mark.parametrize("case", FUZZ_CASES)
def test_gate_catches_malformed(case, tmp_path):
    artifact = tmp_path / f"fuzz_{case.name}.md"
    artifact.write_text(case.content, encoding="utf-8")
    result = run_doctor_on(artifact)
    assert result.status == case.expected_status
```

### 4.4 Artifacts

| Action | Path | Kind |
|--------|------|------|
| CREATE | _tools/tests/test_adversarial_gates.py | unit_eval |
| CREATE | _tools/tests/fixtures/fuzz_cases.py | test fixture |

### 4.5 Acceptance

- [ ] 50 fuzz cases defined
- [ ] ALL 50 produce expected doctor/compile/sanitize result
- [ ] 0 crashes (tools handle malformed input gracefully)
- [ ] Any gate leaks documented as issues

### 4.6 Nucleus Assignment

**N05** (operations / testing). Parallel with W1 (independent).

---

## 5. Wave 3: Builder Smoke Matrix

### 5.1 Scope

30 representative kinds (1 per kind-family) run through full 8F Mode A.
Goal: discover which builder ISOs produce weak artifacts.

### 5.2 Kind Selection (30 kinds, stratified by pillar)

| Pillar | Kinds | Count |
|--------|-------|-------|
| P01 | knowledge_card, glossary_entry, citation | 3 |
| P02 | agent, personality, model_provider | 3 |
| P03 | system_prompt, prompt_template, chain | 3 |
| P04 | mcp_server, api_client, webhook | 3 |
| P05 | landing_page, formatter, parser | 3 |
| P06 | input_schema, type_def, data_contract | 3 |
| P07 | scoring_rubric, benchmark, llm_judge | 3 |
| P08 | decision_record, diagram, component_map | 3 |
| P09 | env_config, feature_flag, rate_limit_config | 3 |
| P10-P12 | entity_memory, quality_gate, workflow | 3 |

### 5.3 Test Protocol

For each kind:
1. `python _tools/cex_8f_runner.py "create a sample {kind} for CEXAI" --mode A --execute`
2. `python _tools/cex_doctor.py` (verify PASS)
3. `python _tools/cex_compile.py {output_path}` (verify compiles)
4. Record: kind, time, byte count, doctor status, compile status, structural score

### 5.4 Result Artifact

| Action | Path | Kind |
|--------|------|------|
| CREATE | .cex/experiments/stress_toolchain/results/builder_smoke_results.tsv | data |
| CREATE | N01_intelligence/P01_knowledge/kc_builder_smoke_results.md | knowledge_card |

### 5.5 Acceptance

- [ ] 30 kinds tested
- [ ] Results TSV with 30 rows (kind, time, bytes, doctor, compile, score)
- [ ] Kinds scoring < 7.0 flagged for builder ISO improvement
- [ ] Knowledge card summarizing patterns + anti-patterns

### 5.6 Nucleus Assignment

**N03** (build, via 8f_runner) + **N05** (validate results). Sequential: N03 produces, N05 validates.

---

## 6. Wave 4: Cross-Runtime Quality Parity

### 6.1 Scope

10 highest-value kinds, each run on 3 runtimes: Claude Mode A, Gemini Mode B, Codex Mode B.
Total: 30 runs.

### 6.2 Runtime Configuration

| Runtime | CLI | Model | Mode | Auth |
|---------|-----|-------|------|------|
| Claude | claude | opus-4-6 | A | Anthropic Max |
| Gemini | gemini | gemini-2.5-flash-lite | B | Free tier |
| Codex | codex | codex-gpt-4.1 | B | Free tier |

NOTE: Ollama excluded per user decision. Codex is the free-tier local alternative.

### 6.3 Kind Selection (10 highest-value)

| # | Kind | Why high-value |
|---|------|---------------|
| 1 | knowledge_card | Most-produced kind in the system |
| 2 | agent | Core P02 infrastructure |
| 3 | system_prompt | Every nucleus needs one |
| 4 | workflow | P12 orchestration backbone |
| 5 | scoring_rubric | Quality gate definitions |
| 6 | pipeline_template | Multi-step execution |
| 7 | landing_page | User-facing output |
| 8 | prompt_template | Most-used P03 kind |
| 9 | api_client | External integration |
| 10 | decision_record | Architecture documentation |

### 6.4 Test Protocol

For each (kind, runtime) pair:
1. Pre-compile prompt_package (for Mode B runtimes):
   `python _tools/cex_8f_runner.py "create a sample {kind}" --mode B --dry-run`
2. Execute on target runtime
3. Validate: doctor + compile + structural_score
4. Record: kind, runtime, mode, time, bytes, score, gate_pass

### 6.5 Comparison Metrics

| Metric | What it measures | Target |
|--------|-----------------|--------|
| Structural score delta | Quality gap: Claude vs cheap | Delta < 2.0 |
| Gate pass rate | % of gates passed per runtime | >= 90% |
| Time per artifact | Speed comparison | Informational |
| Byte count delta | Output size variance | < 50% variance |

### 6.6 Result Artifacts

| Action | Path | Kind |
|--------|------|------|
| CREATE | .cex/experiments/stress_toolchain/results/cross_runtime_results.tsv | data |
| CREATE | N01_intelligence/P01_knowledge/kc_cross_runtime_parity.md | knowledge_card |
| UPDATE | .cex/config/nucleus_models.yaml | config (routing truth table update) |

### 6.7 Acceptance

- [ ] 30 runs completed (10 kinds x 3 runtimes)
- [ ] Results TSV with 30 rows
- [ ] Routing truth table updated in nucleus_models.yaml
- [ ] Knowledge card with patterns + routing recommendations
- [ ] Kinds where Codex/Gemini score < 6.0 flagged as "Claude-only"

### 6.8 Nucleus Assignment

**N07** (orchestrate dispatch) + **N05** (validate results). N07 pre-compiles prompt_packages, dispatches to each runtime, consolidates.

---

## 7. Dependency Graph

```
W1 (pytest, N05) ─────┐
                       ├──> W3 (builder smoke, N03+N05) ──> W4 (cross-runtime, N07+N05)
W2 (fuzzing, N05) ────┘
```

W1+W2: parallel (both zero-cost, independent).
W3: after W1+W2 (tools verified first).
W4: after W3 (baseline quality established).

## 8. Budget

| Wave | LLM calls | Cost | Time est. |
|------|-----------|------|-----------|
| W1 | 0 (pure Python) | $0 | 1 session |
| W2 | 0 (pure Python) | $0 | 1 session (parallel with W1) |
| W3 | ~30 Opus Mode A | subscription flat | 1 session |
| W4 | 10 Opus + 10 Gemini + 10 Codex | subscription + free tier | 1-2 sessions |
| **Total** | ~60 LLM calls | subscription flat | 3-4 sessions |

## 9. Done When

- [ ] 20 new pytest files, all passing (W1)
- [ ] 50 adversarial fuzz cases, all caught (W2)
- [ ] pytest total >= 830 tests (679 + 100 W1 + 50 W2)
- [ ] 30-kind builder smoke TSV (W3)
- [ ] 30-run cross-runtime TSV (W4)
- [ ] Routing truth table updated in nucleus_models.yaml
- [ ] 2 knowledge cards (builder smoke + cross-runtime)
- [ ] 0 gate leaks discovered (or issues filed for each)

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_stress_test_decompose]] | upstream | 0.50 |
| [[kc_stress_test_decompose_results]] | upstream | 0.45 |
| [[spec_8f_decompose]] | upstream | 0.40 |
| [[decision_record_runtime_coverage]] | downstream | 0.35 |
