---
id: p11_qg_performance
kind: quality_gate
8f: F7_govern
pillar: P11
title: "Gate: Performance Validation"
version: 1.0.0
created: 2026-04-07
updated: 2026-04-07
author: n05_operations
domain: performance-operations
quality: 8.9
tags: [quality_gate, performance, operations, N05, benchmark, latency]
tldr: "Performance validation gate covering API latency, database query time, memory utilization, startup time, and throughput benchmarks."
keywords: [performance validation, database query time, memory utilization, startup time, and throughput benchmarks, quality_gate, performance, operations, benchmark, latency]
density_score: 0.97
related:
  - p11_qg_railway_superintendent
  - p11_qg_artifact
  - p11_qg_security
  - p07_regcheck_latency_baseline
  - p02_agent_railway_superintendent
---

## Definition

| Property | Value |
|----------|-------|
| Metric | performance_validation_score |
| Threshold | 0.92 (was 0.88; DEEP_HYDRATION raised) |
| Operator | >= |
| Scope | All API endpoints, database queries, startup sequences, and resource-intensive operations |

## Hard Gates (DEEP_HYDRATION: PERF01 tightened, PERF08 added)

| gate_id | description | threshold | block | tightening_delta |
|---------|-------------|-----------|-------|------------------|
| PERF01 | API response latency p95 under threshold | < 350ms (was 500ms) | true | threshold tightened: 500ms -> 350ms |
| PERF02 | Database query execution time p95 | < 100ms | true | (unchanged) |
| PERF03 | Application startup time | < 30s | true | (unchanged) |
| PERF04 | Memory utilization under Railway plan limit | < 512MB | true | (unchanged) |
| PERF05 | No N+1 query patterns in ORM/database access | 0 violations | true | (unchanged) |
| PERF06 | Connection pool utilization under 80% at steady state | < 80% | true | (unchanged) |
| PERF07 | Health endpoint response time | < 50ms | true | (unchanged) |
| PERF08 | No latency regression vs baseline (was SP03 soft, now HARD) | delta_p95 < 10% vs baseline | true | NEW: WARN -> FAIL conversion |

## Soft Gates (SP03 promoted to HARD as PERF08)

| gate_id | description | max_penalty | weight |
|---------|-------------|-------------|--------|
| SP01 | API latency p99 under extended threshold | 0.10 | 0.30 |
| SP02 | Throughput handles expected concurrent users | 0.10 | 0.25 |
| SP04 | Resource cleanup (no memory leaks over 1h run) | 0.10 | 0.25 |
| SP05 | Cache hit ratio for repeated queries | 0.10 | 0.20 |

## Validation Criteria

- **PERF01**: Load test with `wrk` or `hey` — p95 latency under 500ms for top 10 endpoints
- **PERF02**: `EXPLAIN ANALYZE` on top 20 queries, all under 100ms
- **PERF03**: Measure from `uvicorn` start to `/health` returning 200
- **PERF04**: Railway metrics dashboard or `railway metrics` CLI shows < 512MB
- **PERF05**: Enable query logging, scan for repeated single-row fetches in request handlers
- **PERF06**: `asyncpg` pool stats: `pool.get_size()` / `pool.get_max_size()` < 0.80
- **PERF07**: `/health` endpoint responds in < 50ms (local) or < 200ms (Railway network)

## Benchmark Baselines

| Endpoint | p50 | p95 | p99 | Method |
|----------|-----|-----|-----|--------|
| /health | 5ms | 15ms | 50ms | GET |
| /api/v1/search | 100ms | 300ms | 500ms | POST |
| /api/v1/create | 50ms | 150ms | 300ms | POST |
| /pipeline/health | 10ms | 30ms | 100ms | GET |

## Scoring Formula (DEEP_HYDRATION: threshold raised 0.85 -> 0.90)

`performance_score = (SP01 * 0.30) + (SP02 * 0.25) + (SP04 * 0.25) + (SP05 * 0.20)`

Pass condition: all 8 hard gates PERF01-PERF08 PASS AND `performance_score >= 0.90` (was 0.85). ANY hard-gate FAIL forces total = 0.

## Regression Requirement (HARD; DEEP_HYDRATION tightened)

Every PUBLISH-tier deploy MUST have a baseline snapshot recorded within the last **3 days** (was 7 days). If baseline is older than 3 days at deploy time, gate FAILS regardless of absolute score (forces fresh baseline before promotion).

`baseline_age = (now - last_snapshot_timestamp).days`. FAIL if `baseline_age > 3`.

## Tightening Rationale (Gating Wrath enforcement)

| Tightening | Reason | Historical incident class |
|------------|--------|---------------------------|
| PERF01 threshold 500ms -> 350ms | Modern Railway p95 baseline measurements show 350ms is achievable; 500ms tolerated 43% headroom over actual production p95. | latency_creep -- January 2026 incident: 487ms p95 was within gate but degraded user experience; tighter threshold prevents drift. |
| PERF08 added (regression HARD) | Soft penalty 0.10 capped score loss at 2% even when baseline regression hit 25%; producers ignored the warning. | regression_drift -- 4 deploys in Q1 2026 shipped with 15-30% latency regression because soft gate did not block. |
| baseline_age 7d -> 3d | A 7-day-old baseline misses 1-2 deploys; regression detection fails because comparison uses stale data. | stale_baseline_blindness -- February 2026: baseline 9 days old, 3 deploys regressed silently before next snapshot. |
| Threshold 0.85 -> 0.90 | After PERF08 absorbed SP03 weight, remaining soft gates have higher signal density; 0.85 is now too lenient. | publish_floor_drift -- enforce 9.0 publish floor by raising perf gate threshold proportionally. |

## Bypass Policy

- **Allowed by**: N07 Orchestrator only (operator override).
- **Valid only for**: time-critical incident response or measurement infrastructure outage.
- **Required record**: bypass_reason, evidence of incident, blast radius, rollback path, timestamp, approver. Recorded to `.cex/runtime/audit/safety_events.jsonl`.
- **Auto-revocation**: bypass expires within 60 minutes regardless of incident state.
- **FAIL**: bypass without complete record OR after expiry -> deploy blocked + N07 escalation.

## Actions
| Score | Tier | Action | FAIL trigger |
|-------|------|--------|--------------|
| >= 9.5 | GOLDEN | Performance exemplar -- publish baselines | regression > 10% in next snapshot -> downgrade |
| >= 8.0 | PUBLISH | Ready for production | hard gate FAIL or baseline_age > 7d -> REJECT |
| >= 7.0 | REVIEW | Performance optimization required (NOT recommended) | 2 cycles without improvement -> REJECT |
| < 7.0  | REJECT | Performance rework required | block deploy until score >= 8.0 |

## Boundary

Quality barrier with numeric score. NOT a validator (P06, technical pass/fail) nor a scoring_rubric (P07, defines criteria).


## 8F Pipeline Function

Primary function: **GOVERN**

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_railway_superintendent]] | sibling | 0.34 |
| [[p11_qg_artifact]] | sibling | 0.30 |
| [[p11_qg_security]] | sibling | 0.28 |
| [[p07_regcheck_latency_baseline]] | upstream | 0.27 |
| [[p02_agent_railway_superintendent]] | upstream | 0.25 |
