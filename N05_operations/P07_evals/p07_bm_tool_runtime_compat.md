---
id: p07_bm_tool_runtime_compat
kind: benchmark
8f: F7_govern
pillar: P07
title: "Benchmark: _tools/ Runtime Compatibility Matrix"
version: "1.0.0"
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
environment: "Windows 11 Pro 10.0.26200, Python 3.12, Git-Bash, claude-opus-4-7"
domain: "tool_runtime_compatibility"
quality: null
tags: [benchmark, runtime, compatibility, tools, ci, P07]
tldr: "15 representative tools tested for import/help/dry-run. 15/15 import_ok, 14/15 help_ok (1 wrap_main bug), 14/15 wrap_main, 7/15 dry-run."
comparison_subjects: [tier_core, tier_builder, tier_specialized]
statistical_test: "pass_count + median latency"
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

## Overview

Tests `_tools/` commands across runtimes: (a) import, (b) `--help` exit 0, (c) dry-run support. Real run on Win11 + Git-Bash.

## Compatibility Matrix

| tool | import | help | help_ms | wrap_main | dry_run | size_kb |
|---|---|---|---|---|---|---|
| cex_compile | PASS | PASS | 182 | YES | NO | 20 |
| cex_doctor | PASS | PASS | 147 | YES | NO | 28 |
| cex_8f_runner | PASS | PASS | 408 | YES | YES | 84 |
| cex_evolve | PASS | PASS | 147 | YES | NO | 56 |
| cex_run | PASS | PASS | 283 | YES | YES | 28 |
| cex_retriever | PASS | PASS | 125 | YES | NO | 20 |
| cex_index | PASS | PASS | 134 | YES | NO | 12 |
| cex_score | PASS | PASS | 112 | YES | YES | 36 |
| cex_sanitize | PASS | PASS | 107 | YES | YES | 20 |
| cex_wikilink | PASS | PASS | 142 | YES | YES | 12 |
| cex_crew | PASS | PASS | 227 | NO | NO | 8 |
| cex_showoff | PASS | PASS | 156 | YES | YES | 16 |
| cex_benchmark_ollama | PASS | **FAIL** | 188 | YES | NO | 24 |
| cex_stats_inject | PASS | PASS | 155 | YES | YES | 20 |
| cex_hygiene | PASS | PASS | 175 | YES | NO | 44 |

**Aggregate**: import 15/15 (100%), help 14/15 (93.3%), wrap_main 14/15 (93.3%), dry_run 7/15 (46.7%).

## Failure Analysis

| tool | test | error | root cause |
|---|---|---|---|
| cex_benchmark_ollama | --help | `TypeError: wrap_main() missing 1 required positional argument: 'argv'` | Calls `wrap_main(_main_wrapper)` instead of `wrap_main(_main_wrapper, sys.argv[1:])`. HARD gate violation (QG-002). Fix: pass argv. |
| cex_crew | wrap_main | `wrap_main` not used | Subcommand-style argparse instead. Functional but inconsistent with the other 14. SOFT gate (QG-003). |

## Performance Ranking

Median 155 ms, p95 408 ms, range 107-408. Fastest: cex_sanitize (107). Slowest: cex_8f_runner (408 - yaml + cex_8f_motor imports).

## Runtime Requirements

| dep | required by | install |
|---|---|---|
| python 3.12+ | all 15 | system |
| pyyaml | cex_8f_runner, cex_evolve, cex_run | `pip install pyyaml` |
| git | cex_doctor, cex_evolve, cex_showoff | system |
| ollama | cex_benchmark_ollama, cex_showoff | `ollama serve` |
| node | cex_showoff (litellm/codex) | system |

Probe: git OK, ollama OK, node OK on test host.

## CI Integration Script

```bash
#!/bin/bash
# tools_runtime_gate.sh - pre-merge HARD gate (QG-001/QG-002)
set -e
TOOLS=(cex_compile cex_doctor cex_8f_runner cex_evolve cex_run \
       cex_retriever cex_index cex_score cex_sanitize cex_wikilink \
       cex_crew cex_showoff cex_benchmark_ollama cex_stats_inject cex_hygiene)
fail=0
for t in "${TOOLS[@]}"; do
  python -c "import importlib; importlib.import_module('${t}')" 2>/dev/null \
    || { echo "FAIL import: $t"; fail=1; }
  python "_tools/${t}.py" --help >/dev/null 2>&1 \
    || { echo "FAIL help: $t"; fail=1; }
done
exit $fail
```

Exit 0 = all green. Exit 1 = block merge per ascii-code-rule.md QG-001.

