---
id: p07_regression_check_operations
kind: regression_check
8f: F7_govern
pillar: P07
title: Operations Regression Check Suite
version: 1.0.0
created: 2026-04-07
updated: 2026-04-07
author: n05_operations
domain: regression-detection
quality: 9.0
tags: [regression_check, operations, N05, baseline, quality, delta]
tldr: "Regression check suite comparing current state against golden baselines across performance, quality scores, artifact counts, and test results."
keywords: [operations regression check suite, quality scores, artifact counts, and test results, regression_check, operations, baseline, quality, delta, ## baseline management

### recording baselines]
density_score: 0.96
related:
  - p07_regression_check
  - p07_regcheck_latency_baseline
  - bld_examples_regression_check
  - regression-check-builder
  - bld_knowledge_card_regression_check
  - bld_collaboration_regression_check
  - p08_adr_002_testing_strategy
  - p01_kc_regression_check
  - p07_bm_builder_nucleus
  - p02_agent_test_ops
---

# Operations Regression Check Suite

## Overview

This regression check compares the current state of CEX operations against
established baselines. Regressions in performance, quality, artifact counts,
test results, or build health trigger investigation and potential deploy blocks.

## Regression Dimensions

### 1. Performance Regression

| metric | baseline_method | threshold | severity |
|--------|----------------|-----------|----------|
| API p95 latency | Previous benchmark run | > 10% increase | warning |
| API p95 latency | Previous benchmark run | > 25% increase | blocking |
| Startup time | Previous deploy | > 20% increase | warning |
| Memory utilization | Previous 24h average | > 30% increase | warning |
| DB query p95 | Previous benchmark | > 15% increase | warning |

### 2. Quality Score Regression

| metric | baseline_method | threshold | severity |
|--------|----------------|-----------|----------|
| Average artifact quality | Previous quality snapshot | > 0.5 decrease | blocking |
| Minimum artifact quality | Previous quality snapshot | < 7.0 | blocking |
| Builder health pass rate | Previous doctor run | Any decrease | warning |
| Flywheel audit score | Previous audit | > 5% decrease | warning |

### 3. Artifact Count Regression

| metric | baseline_method | threshold | severity |
|--------|----------------|-----------|----------|
| Total source artifacts | Previous count | Any decrease | warning |
| Compiled artifacts | Previous count | Uncompiled source exists | warning |
| Missing frontmatter | Previous scan | Any increase | blocking |
| Invalid YAML | Previous scan | Any increase | blocking |

### 4. Test Result Regression

| metric | baseline_method | threshold | severity |
|--------|----------------|-----------|----------|
| System test pass rate | Previous run (54 tests) | Any decrease | blocking |
| E2E test pass rate | Previous run | Any decrease | blocking |
| Doctor validation | Previous run (301 builders) | Any decrease | warning |

## Execution

```bash
# Run full regression check
python _tools/cex_quality_monitor.py --snapshot  # capture current state
python _tools/cex_quality_monitor.py --compare   # compare against baseline

# Performance regression
python _tools/cex_system_test.py --compare-baseline

# Artifact regression
python _tools/cex_doctor.py | grep -c "PASS"     # compare count vs baseline
python _tools/cex_compile.py --all --dry-run      # check compilation health
```

## Baseline Management

### Recording Baselines

```bash
# After a verified-good state:
python _tools/cex_quality_monitor.py --snapshot --tag baseline_$(date +%Y%m%d)
```

### Baseline Storage

| field | value |
|-------|-------|
| location | `.cex/runtime/baselines/` |
| format | YAML snapshot |
| naming | `baseline_{YYYYMMDD}_{dimension}.yaml` |
| retention | Last 10 baselines per dimension |

## Regression Report Format

```markdown
## Regression Report: {date}

### Status: {CLEAN | WARNING | BLOCKED}

| Dimension | Baseline | Current | Delta | Severity |
|-----------|----------|---------|-------|----------|

### Regressions Found
- {description with evidence}

### Actions Required
- {remediation steps}
```

## Integration with Deploy Pipeline

1. Regression check runs BEFORE deploy pre-flight (HARD: deploy blocked if check did not run in last 4 hours).
2. `blocking` severity regressions prevent `railway up` (NO bypass without user signature).
3. `warning` severity regressions are logged AND counted; 3 warnings in single check = auto-escalate to blocking.
4. Regression check results are appended to deploy evidence at `.cex/runtime/audit/deploy_*.jsonl`. FAIL = audit entry missing.

## Anti-Sycophancy (Quality Score Regression)

If quality regression check reports `Average artifact quality > 0.5 increase` from previous baseline, treat as suspicious. Trigger F7c COUNCIL with N=2 cross-provider judges to validate the increase. Reasoning: large quality jumps without artifact churn typically indicate a self-scoring sycophancy bug (e.g., model rating its own work generously). Block baseline rotation if `divergence_score > 0.3`.

## FAIL Conditions (per regression dimension)

| Dimension | FAIL trigger | Action |
|-----------|--------------|--------|
| Performance | p95 latency > baseline + 25% | block deploy; escalate to N05 perf review |
| Quality | mean quality drop > 0.5 OR min < 7.0 | block deploy; queue cex_evolve.py |
| Artifact count | source files decreased OR uncompiled exists | block deploy; force compile sweep |
| Test pass rate | any test newly failing | block deploy; auto-bisect to find offending commit |
| Doctor health | any new FAIL | block deploy; auto-fix or escalate |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p07_regression_check]] | sibling | 0.39 |
| [[p07_regcheck_latency_baseline]] | sibling | 0.33 |
| [[bld_examples_regression_check]] | related | 0.33 |
| [[regression-check-builder]] | related | 0.32 |
| [[bld_knowledge_card_regression_check]] | upstream | 0.30 |
| [[bld_collaboration_regression_check]] | downstream | 0.29 |
| [[p08_adr_002_testing_strategy]] | downstream | 0.28 |
| [[p01_kc_regression_check]] | related | 0.27 |
| [[p07_bm_builder_nucleus]] | related | 0.25 |
| [[p02_agent_test_ops]] | upstream | 0.25 |
