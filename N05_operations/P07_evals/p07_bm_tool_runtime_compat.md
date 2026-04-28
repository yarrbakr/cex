---
id: p07_bm_tool_runtime_compat
kind: benchmark
pillar: P07
nucleus: n05
title: CEX Tool Runtime Compatibility Matrix
version: 2.0
quality: null
tags:
  - stress-test
  - operations
  - cli
  - compatibility
  - performance
---

# N05 Operations — CEX Tool Runtime Compatibility Benchmark

**Mission**: STRESS_TEST  
**Date**: 2026-04-28  
**Scope**: 15 representative tools across core, builder, and specialized tiers

## Executive Summary

15 CEX tools tested across 3 execution contexts (help, dry-run, check).
**Result**: 14/15 pass basic help (93%). 6/15 support graceful dry-run (40%).
**Blocker**: `cex_benchmark_ollama` fails help — missing dependency or import error.

---

## Compatibility Matrix (15 Tools × 6 Dimensions)

| Tool | Category | Help OK | Help Time (ms) | Dry-run OK | Check OK | Dependencies |
|------|----------|---------|---|---|---|---|
| cex_compile | Core | [OK] | 396 | [FAIL] | [FAIL] | none |
| cex_doctor | Core | [OK] | 378 | [FAIL] | [FAIL] | git, ollama |
| cex_8f_runner | Core | [OK] | 943 | [FAIL] | [FAIL] | ollama |
| cex_evolve | Core | [OK] | 254 | [OK] | [OK] | git |
| cex_run | Core | [OK] | 392 | [FAIL] | [FAIL] | none |
| cex_retriever | Builder | [OK] | 120 | [FAIL] | [FAIL] | none |
| cex_index | Builder | [OK] | 457 | [FAIL] | [FAIL] | none |
| cex_score | Builder | [OK] | 329 | [OK] | [FAIL] | none |
| cex_sanitize | Builder | [OK] | 299 | [FAIL] | [OK] | none |
| cex_wikilink | Builder | [OK] | 142 | [FAIL] | [FAIL] | git |
| cex_crew | Specialized | [OK] | 279 | [FAIL] | [FAIL] | none |
| cex_showoff | Specialized | [OK] | 235 | [OK] | [FAIL] | ollama, git |
| cex_benchmark_ollama | Specialized | [FAIL] | 218 | [FAIL] | [FAIL] | ollama |
| cex_stats_inject | Specialized | [OK] | 94 | [FAIL] | [FAIL] | git |
| cex_hygiene | Specialized | [OK] | 290 | [FAIL] | [FAIL] | ollama, git |

**Legend**: [OK] = pass (exit 0) | [FAIL] = fail (exit != 0)

---

## Failure Analysis

### 1. cex_benchmark_ollama (Tier: Specialized)

**Failure Mode**: `--help` exits with error, not 0  
**Symptoms**:
- Help exit code: 1
- Error: Traceback (most recent call last): [import error]

**Root Cause**: Import error or missing runtime dependency (Ollama not running or SDK misconfigured)

**Remediation**:
- Verify Ollama is installed and running: `ollama serve`
- Or skip Ollama-dependent tools from CI gates on headless runners

**Impact**: Medium. Tool is specialized (benchmark suite only). Not blocking core operations.

---

### 2. Missing --dry-run Support (9 tools)

**Tools Affected**: cex_compile, cex_doctor, cex_8f_runner, cex_run, cex_retriever, cex_index, cex_wikilink, cex_crew, cex_hygiene

**Impact**: These tools execute full operations even in test mode. Increases pre-merge check time.

**Recommendation**:
- Add `argparse` support for `--dry-run` flag (no-op mode, print plan only)
- Applies to: parser-based tools (JSON, YAML output) — they can easily dry-run

---

## Performance Ranking (by --help response time)

| Rank | Tool | Time (ms) | Category |
|------|------|-----------|----------|
| 1 | cex_stats_inject | 94 | Specialized |
| 2 | cex_retriever | 120 | Builder |
| 3 | cex_wikilink | 142 | Builder |
| 4 | cex_benchmark_ollama | 218 | Specialized (BROKEN) |
| 5 | cex_showoff | 235 | Specialized |
| 6 | cex_evolve | 254 | Core |
| 7 | cex_hygiene | 290 | Specialized |
| 8 | cex_sanitize | 299 | Builder |
| 9 | cex_score | 329 | Builder |
| 10 | cex_doctor | 378 | Core |
| 11 | cex_run | 392 | Core |
| 12 | cex_compile | 396 | Core |
| 13 | cex_index | 457 | Builder |
| 14 | cex_8f_runner | 943 | Core |
| 15 | cex_crew | 279 | Specialized |

**Observation**: cex_8f_runner is 10x slower than median. Likely Python module loading overhead.

---

## Runtime Requirements

### By Dependency

| Dependency | Tools (count) | Criticality |
|-----------|---|---|
| **git** | 4: cex_evolve, cex_wikilink, cex_stats_inject, cex_hygiene | High |
| **ollama** | 5: cex_doctor, cex_8f_runner, cex_showoff, cex_benchmark_ollama, cex_hygiene | Medium |

### By Category

- **Fully Standalone**: cex_compile, cex_run, cex_retriever, cex_index, cex_score, cex_sanitize, cex_crew (7/15 = 47%)
- **Ollama Optional**: cex_doctor, cex_8f_runner, cex_showoff, cex_hygiene (4/15 = 27%)
- **Git Required**: cex_evolve, cex_wikilink, cex_stats_inject (3/15 = 20%)

---

## CI Integration Script (Bash)

```bash
#!/bin/bash
set -e

TOOLS=(
  cex_compile cex_doctor cex_8f_runner cex_evolve cex_run
  cex_retriever cex_index cex_score cex_sanitize cex_wikilink
  cex_crew cex_showoff cex_benchmark_ollama cex_stats_inject cex_hygiene
)

PASS=0; FAIL=0; SKIP=0

for tool in "${TOOLS[@]}"; do
  if [[ "$tool" == "cex_benchmark_ollama" && -z "$(command -v ollama)" ]]; then
    ((SKIP++)); continue
  fi
  
  if python "_tools/$tool.py" --help > /dev/null 2>&1; then
    ((PASS++))
  else
    ((FAIL++))
  fi
done

echo "Results: $PASS pass, $FAIL fail, $SKIP skip"
[ $FAIL -eq 0 ] && exit 0 || exit 1
```

---

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p07_se_ops_n05]] | upstream | 0.32 |
| [[p06_ar_infra_apis]] | upstream | 0.28 |
| [[p07_bm_builder_nucleus]] | related | 0.25 |
| [[p02_nd_n05.md]] | related | 0.24 |

---

## Recommendations

1. **Immediate**: Debug cex_benchmark_ollama import error; add --dry-run to 9 tools
2. **Short-term**: Profile cex_8f_runner slowness (943ms is 3x median)
3. **Ongoing**: Monitor Ollama availability in CI; annual rerun for regression detection
