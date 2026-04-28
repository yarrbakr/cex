---
id: p07_bm_tool_runtime_compat
kind: benchmark
8f: F7_govern
pillar: P07
title: "Benchmark: _tools/ Runtime Compatibility Matrix"
version: "1.1.0"
created: "2026-04-28"
updated: "2026-04-28"
author: "n05_operations"
metric: "runtime_compatibility_pct"
unit: "pct"
direction: "higher_is_better"
baseline: 80.0
target: 100.0
iterations: 1
warmup: 0
percentiles: [50, 95, 99]
environment: "Win11 Pro 10.0.26200, Python 3.12, Git-Bash, claude-opus-4-7, cold-start"
domain: "tool_runtime_compatibility"
quality: null
tags: [benchmark, runtime, compatibility, tools, ci, P07]
tldr: "15 tools x 3 tests (import/help/dry-run) on Win11 Git-Bash. Real cold-start: import 15/15, help 14/15 (1 wrap_main bug), wrap_main 14/15, dry-run 5/15."
comparison_subjects: [tier_core, tier_builder, tier_specialized]
statistical_test: "pass_count + median wall_ms"
confidence_interval: 0.95
keywords: [tool runtime compatibility, compatibility matrix, wrap_main, ci gate, tools benchmark, P07]
density_score: 0.92
linked_artifacts:
  primary: "_tools/cex_compile.py"
  related:
    - "N05_operations/P07_evals/p07_bm_ops_pipeline.md"
    - ".claude/rules/ascii-code-rule.md"
related:
  - p07_bm_ops_pipeline
  - p07_se_ops_n05
  - p06_ar_infra_apis
  - bld_tools_benchmark
---

## Setup

Bash harness `/tmp/bench_runner.sh`. Cold-start (no warmup, single iteration). Each tool: (1) import via `importlib.util`, (2) `python tool.py --help` exit 0, (3) `--dry-run` else `--check` exit 0. Wall time via `time.time_ns()`. wrap_main grep-detected.

## Compatibility Matrix

| tool | import | help | help_ms | wrap_main | dry_run | size_kb |
|---|---|---|---|---|---|---|
| cex_compile | PASS | PASS | 1031 | YES | NO | 19 |
| cex_doctor | PASS | PASS | 616 | YES | YES | 24 |
| cex_8f_runner | PASS | PASS | 1219 | YES | NO | 82 |
| cex_evolve | PASS | PASS | 793 | YES | YES | 53 |
| cex_run | PASS | PASS | 894 | YES | NO | 24 |
| cex_retriever | PASS | PASS | 639 | YES | NO | 16 |
| cex_index | PASS | PASS | 653 | YES | NO | 11 |
| cex_score | PASS | PASS | 357 | YES | YES | 33 |
| cex_sanitize | PASS | PASS | 417 | YES | YES | 16 |
| cex_wikilink | PASS | PASS | 668 | YES | NO | 11 |
| cex_crew | PASS | PASS | 554 | NO | NO | 7 |
| cex_showoff | PASS | PASS | 673 | YES | YES | 14 |
| cex_benchmark_ollama | PASS | **FAIL** | 510 | YES | NO | 22 |
| cex_stats_inject | PASS | PASS | 349 | YES | NO | 17 |
| cex_hygiene | PASS | PASS | 519 | YES | NO | 43 |

Tiers: core=cex_compile..cex_run; builder=cex_retriever..cex_wikilink; specialized=cex_crew..cex_hygiene.

**Aggregate**: import 15/15 (100%), help 14/15 (93.3%), wrap_main 14/15 (93.3%), dry_run 5/15 (33.3%). Compatibility score = (15+14+14+5)/60 = **80.0%** (== baseline, < target 100%).

## Failure Analysis

| tool | test | error | root cause | gate | fix |
|---|---|---|---|---|---|
| cex_benchmark_ollama | --help | `TypeError: wrap_main() missing 1 required positional argument: 'argv'` | Line 624 calls `wrap_main(_main_wrapper)` -- helper requires (fn, argv). | QG-002 HARD | Pass `sys.argv[1:]` as second arg. |
| cex_crew | wrap_main detection | helper not used | Uses subcommand argparse directly. Functional but breaks ASCII rule QG-003 contract uniformity. | QG-003 SOFT | Wrap entry in `wrap_main(main, sys.argv[1:])`. |
| 10 tools | --dry-run / --check | non-zero exit | No flag implemented; argparse rejects. Not a defect, gap in tier-builder UX. | QG-004 ASPIRATIONAL | Add `--dry-run` returning planned actions without side effects. |

## Performance Ranking

p50=639 ms, p95=1219, range 349-1219. Fastest: cex_stats_inject (349). Slowest: cex_8f_runner (1219 -- yaml + 8f_motor + retriever transitive imports). Tier averages: core 911 ms, builder 547 ms, specialized 525 ms. ~300 ms baseline = Python cold-start.

## Runtime Requirements

| dep | required by | probed |
|---|---|---|
| python>=3.12 | all 15 | OK |
| pyyaml | cex_8f_runner, cex_evolve, cex_run | OK |
| git | cex_doctor, cex_evolve, cex_run, cex_showoff | OK |
| ollama:11434 | cex_8f_runner, cex_benchmark_ollama, cex_showoff, cex_hygiene | OK |
| node | cex_showoff (litellm/codex bridge) | OK |
| anthropic SDK | 8 of 15 | OK |

Stdlib-only (portable, 6/15): cex_retriever, cex_index, cex_score, cex_sanitize, cex_wikilink, cex_crew.

## CI Integration Script

```bash
#!/bin/bash
# tools_runtime_gate.sh -- pre-merge HARD gate (QG-001/QG-002)
set -u
TOOLS=(cex_compile cex_doctor cex_8f_runner cex_evolve cex_run \
       cex_retriever cex_index cex_score cex_sanitize cex_wikilink \
       cex_crew cex_showoff cex_benchmark_ollama cex_stats_inject cex_hygiene)
fail=0
for t in "${TOOLS[@]}"; do
  python -c "import importlib.util as u; s=u.spec_from_file_location('m','_tools/${t}.py'); m=u.module_from_spec(s); s.loader.exec_module(m)" 2>/dev/null \
    || { echo "FAIL import: $t"; fail=1; }
  python "_tools/${t}.py" --help >/dev/null 2>&1 \
    || { echo "FAIL help: $t"; fail=1; }
done
exit $fail
```

Exit 0 = all green. Exit 1 = block merge per ascii-code-rule.md QG-001/QG-002. Wire into `.github/workflows/ci.yml` pre-merge step or `_tools/cex_hooks.py pre-commit`.
