---  
id: p07_se_kc_decompose_smoke_test  
kind: smoke_eval  
pillar: P07  
title: "KC Decompose Smoke Test"  
version: "1.0.0"  
created: "2026-05-03"  
updated: "2026-05-03"  
author: "smoke-eval-creator"  
scope: "kc_decompose"  
critical_path:  
  - "decompose_stage_1"  
  - "decompose_stage_2"  
timeout: "300s"  
assertions:  
  - "stage_1_complete"  
  - "stage_2_complete"  
fast_fail: true  
prerequisites:  
  - "decompose_pipeline_active"  
  - "input_data_valid"  
environment: "prod"  
health_check: "decompose_health_check"  
frequency: "daily"  
alerting: "critical"  
domain: "kc_decompose"  
quality: null  
tags:  
  - "smoke"  
  - "decompose"  
  - "kc"  
tldr: "Verify decompose stages complete within timeout"  
density_score: 0.85  
---  
## Critical Path  
- decompose_stage_1  
- decompose_stage_2  

## Assertions  
- stage_1_complete  
- stage_2_complete  

## Prerequisites  
- decompose_pipeline_active  
- input_data_valid  

## Environment  
prod  

## Health Check  
decompose_health_check  

## Frequency  
daily  

## Alerting  
critical