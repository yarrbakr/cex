---
id: p07_sr_code_quality
kind: scoring_rubric
title: Code Quality Scoring Rubric
version: 1.0.0
quality: null
tags: [scoring, code-review, quality-gate]
---

## Overview

Evaluates code across correctness (30%), maintainability (25%), security (15%), performance (20%), and test coverage (10%).

## Dimensions

| Dimension | Weight | 9-10 | 7-8 | 5-6 | 3-4 | 0-2 |
|-----------|--------|------|------|------|------|------|
| Correctness | 30% | Flawless | Minor gaps | Notable gaps | Significant errors | Broken |
| Maintainability | 25% | Self-documenting | Good structure | Readable | Difficult | Unreadable |
| Security | 15% | No vulns | Minor hardening | Questionable patterns | Exploitable | Critical vuln |
| Performance | 20% | Optimal | Good | Acceptable | Inefficient | Slow |
| Test Coverage | 10% | >90% | >80% | >70% | >50% | <50% |

## Gate

- **Pass**: score >= 8.0
- **Conditional**: 7.0-7.9
- **Fail**: < 7.0

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[quality-gate-builder]] | related | 0.40 |
