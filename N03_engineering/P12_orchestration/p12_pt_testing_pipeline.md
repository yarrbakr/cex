---
id: p12_pt_testing_pipeline
kind: pipeline_template
title: Testing Pipeline Template
version: 1.0.0
quality: null
tags: [pipeline, testing, ci-cd]
related:
  - bld_sp_quality_gate_software_project
  - p01_kc_github_actions
  - pipeline_template_n05
  - p10_lr_e2e_eval_builder
  - p03_brand_config_extractor
  - self_audit_n05_operations_20260416
  - p03_brand_book_generator
  - bld_sp_manifest_software_project
  - bld_sp_instruction_software_project
  - p12_wf_spec_to_code
---

## Overview

Sequential CI/CD pipeline. Each stage has an explicit timeout, a pass/fail
contract, and a single failure mode. Stages run in dependency order; a Block
failure short-circuits the rest of the pipeline; a Warn failure logs and continues.

## Stage Contracts

| # | Stage        | Timeout | Tool          | Pass condition                | On fail |
|---|--------------|---------|---------------|-------------------------------|---------|
| 1 | Lint         | 5 min   | ruff + mypy   | exit 0                        | Block   |
| 2 | Unit tests   | 15 min  | pytest --cov  | exit 0 AND line coverage >= 80% | Block |
| 3 | Integration  | 20 min  | pytest tests/integration | exit 0              | Warn    |
| 4 | Security     | 10 min  | bandit + pip-audit | 0 CRITICAL findings      | Block   |
| 5 | Build        | 10 min  | docker buildx | image built + tagged          | Block   |
| 6 | Deploy       | 5 min   | kubectl apply | deployment ready              | Warn    |
| 7 | Smoke        | 5 min   | curl /health  | HTTP 200                      | Warn    |

## Workflow

```yaml
pipeline:
  on: [push, pull_request]
  stages:
    - id: lint
      run: ruff check . && mypy .
      timeout: 5m
      on_fail: block
    - id: unit
      run: pytest --cov --cov-fail-under=80
      timeout: 15m
      on_fail: block
      depends_on: [lint]
    - id: integration
      run: pytest tests/integration
      timeout: 20m
      on_fail: warn
      depends_on: [unit]
    - id: security
      run: bandit -r src/ && pip-audit
      timeout: 10m
      on_fail: block
      depends_on: [unit]
    - id: build
      run: docker buildx build -t app:${{ commit_sha }} .
      timeout: 10m
      on_fail: block
      depends_on: [unit, security]
    - id: deploy
      run: kubectl apply -f k8s/staging.yaml
      timeout: 5m
      on_fail: warn
      depends_on: [build]
    - id: smoke
      run: curl --fail https://staging.example/health
      timeout: 5m
      on_fail: warn
      depends_on: [deploy]
```

## Anti-Patterns

- Tests inside the build stage (build must be deterministic; tests are non-determinism)
- Deploy without depends_on: build (race condition: deploys an old image)
- Coverage threshold below 80% (CEX quality floor; below this fails Inventive Pride lens)


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_sp_quality_gate_software_project]] | related | 0.25 |
| [[p01_kc_github_actions]] | related | 0.23 |
| [[pipeline_template_n05]] | sibling | 0.23 |
| [[p10_lr_e2e_eval_builder]] | related | 0.22 |
| [[p03_brand_config_extractor]] | related | 0.21 |
| [[self_audit_n05_operations_20260416]] | related | 0.20 |
| [[p03_brand_book_generator]] | related | 0.19 |
| [[bld_sp_manifest_software_project]] | related | 0.19 |
| [[bld_sp_instruction_software_project]] | related | 0.19 |
| [[p12_wf_spec_to_code]] | related | 0.19 |
