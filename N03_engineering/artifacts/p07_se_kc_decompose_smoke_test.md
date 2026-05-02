---  
id: p07_se_kc_decompose_smoke_test  
kind: smoke_eval  
pillar: P07  
title: "KC Decompose Smoke Test 2026-05-03"  
version: "1.0.0"  
created: "2026-05-03"  
updated: "2026-05-03"  
author: "smoke-eval-builder"  
scope: "kc_decompose"  
critical_path:  
  - "validate_decomposition_runs"  
  - "check_json_validity"  
  - "confirm_no_errors"  
timeout: 30  
assertions:  
  - check: "validate_decomposition_runs"  
    expected: "process_starts_successfully"  
    timeout_ms: 1000  
  - check: "check_json_validity"  
    expected: "valid_json_structure"  
    timeout_ms: 1500  
  - check: "confirm_no_errors"  
    expected: "zero_critical_errors"  
    timeout_ms: 500  
fast_fail: true  
prerequisites:  
  - "kc_decompose_artifact_available"  
  - "target_environment_staging"  
environment: "staging"  
health_check: "api/health/n03_engineering"  
frequency: "daily"  
alerting: "engineering_team@domain.com"  
domain: "n03_engineering"  
quality: null  
tags: [smoke-eval, kc_decompose, n03_engineering]  
tldr: "Verify KC decomposition runs, validates JSON, and has no errors"  
density_score: 0.90  
---  
## Critical Path  
1. validate_decomposition_runs  
2. check_json_validity  
3. confirm_no_errors  
## Assertions  
- validate_decomposition_runs: process_starts_successfully (1000ms)  
- check_json_validity: valid_json_structure (1500ms)  
- confirm_no_errors: zero_critical_errors (500ms)  
## Prerequisites  
- kc_decompose_artifact_available  
- target_environment_staging  
## On Failure  
Alert engineering_team@domain.com and halt pipeline