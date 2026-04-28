---
id: p12_pt_testing_pipeline
kind: pipeline_template
title: Testing Pipeline Template
version: 1.0.0
quality: null
tags: [pipeline, testing, ci-cd]
---

## Overview

Standard CI/CD pipeline: lint -> unit tests -> integration tests -> security -> build -> deploy.

## Stages

| Stage | Timeout | Failure |
|-------|---------|---------|
| Lint | 5min | Block |
| Unit tests | 15min | Block if <80% coverage |
| Integration | 20min | Warn |
| Security | 10min | Block if CRITICAL |
| Build | 10min | Block |
| Deploy | 5min | Warn |

## Workflow

1. Run linters (ruff, mypy)
2. Run unit tests (pytest)
3. Check coverage gate (>80%)
4. Run integration tests
5. Security scan (bandit)
6. Build artifact (docker)
7. Deploy to staging
8. Smoke tests

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[pipeline-template-builder]] | related | 0.40 |
