---
id: p11_qg_security
kind: quality_gate
8f: F7_govern
pillar: P11
title: "Gate: Security Validation"
version: 1.0.0
created: 2026-04-07
updated: 2026-04-07
author: n05_operations
domain: security-operations
quality: 8.9
tags: [quality_gate, security, operations, N05, red-team, auth]
tldr: "Security validation gate covering secret management, auth flows, input sanitization, dependency vulnerabilities, and adversarial resilience."
keywords: [security validation, auth flows, input sanitization, dependency vulnerabilities, and adversarial resilience, quality_gate, security, operations, red-team, auth]
density_score: 0.98
related:
  - p11_qg_artifact
  - p11_qg_railway_superintendent
  - p11_qg_performance
  - p11_qg_env_config
  - p11_gr_cyber_risk
---

## Definition

| Property | Value |
|----------|-------|
| Metric | security_validation_score |
| Threshold | 0.97 (was 0.95; DEEP_HYDRATION raised) |
| Operator | >= |
| Scope | All code changes touching auth, secrets, env vars, API endpoints, user input handling |

## Hard Gates (DEEP_HYDRATION: SEC08 tightened, SEC11 added)

| gate_id | description | threshold | block | tightening_delta |
|---------|-------------|-----------|-------|------------------|
| SEC01 | No hardcoded secrets, API keys, or credentials in source code | 0 violations | true | (unchanged) |
| SEC02 | Environment variables for all secrets, validated via env contract | 100% | true | (unchanged) |
| SEC03 | Authentication middleware present and ordered correctly in stack | correct order | true | (unchanged) |
| SEC04 | Input sanitization on all user-facing endpoints | 100% coverage | true | (unchanged) |
| SEC05 | SQL injection prevention via parameterized queries (no string concat) | 0 violations | true | (unchanged) |
| SEC06 | CORS origins explicitly whitelisted (no wildcard in production) | explicit list | true | (unchanged) |
| SEC07 | Rate limiting active with appropriate thresholds per tier | headers present | true | (unchanged) |
| SEC08 | Dependency vulnerability scan passes -- now includes MEDIUM CVEs | 0 critical, 0 high, 0 medium (was 0 critical only) | true | severity_floor: critical -> medium |
| SEC09 | SSL/TLS enforced on all external connections (DATABASE_URL, APIs) | 100% | true | (unchanged) |
| SEC10 | Error responses do not leak internal paths, stack traces, or versions | 0 leaks | true | (unchanged) |
| SEC11 | Audit trail for security-sensitive operations (was SS04 soft, now HARD) | 100% of auth/secret ops logged | true | NEW: WARN -> FAIL conversion |

## Validation Criteria

- **SEC01**: `rg -i "api_key|secret|password|token" --glob "*.py" --glob "!*.env*"` returns no hardcoded values
- **SEC02**: All sensitive values reference `os.environ` or `.env` files, validated by env contract schema
- **SEC03**: Middleware stack has APIKeyMiddleware before business logic, after CORS
- **SEC04**: Pydantic models or explicit validators on all POST/PUT/PATCH endpoints
- **SEC05**: All database queries use asyncpg parameterized syntax `$1, $2` — no f-strings in SQL
- **SEC06**: CORS `allow_origins` is an explicit list, not `["*"]` in production config
- **SEC07**: X-RateLimit-Limit/Remaining/Reset headers present on responses
- **SEC08**: `pip audit` or `safety check` reports zero critical/high vulnerabilities
- **SEC09**: DATABASE_URL uses `sslmode=require`, external API calls use HTTPS
- **SEC10**: Production error handler returns generic messages, debug mode is off

## Soft Gates (SS04 promoted to HARD as SEC11)

| gate_id | description | max_penalty | weight |
|---------|-------------|-------------|--------|
| SS01 | Principle of least privilege in auth scopes | 0.10 | 0.30 |
| SS02 | Secret rotation readiness (no hardcoded expiry assumptions) | 0.10 | 0.25 |
| SS03 | Adversarial input resilience (fuzzing, boundary values) | 0.10 | 0.25 |
| SS05 | Documentation of security assumptions and threat model | 0.10 | 0.20 |

## Scoring Formula (DEEP_HYDRATION: threshold 0.90 -> 0.94)

`security_score = (SS01 * 0.30) + (SS02 * 0.25) + (SS03 * 0.25) + (SS05 * 0.20)`

Pass condition: ALL 11 hard gates SEC01-SEC11 PASS AND `security_score >= 0.94` (was 0.90). ANY hard-gate FAIL forces total = 0 and blocks deploy.

## Anti-Sycophancy + Cross-Provider COUNCIL (HARD; DEEP_HYDRATION tightened)

Security findings MUST NOT be self-scored by the producing nucleus. When `security_score >= 9.0` is reported by a single judge, F7c COUNCIL with N=3 cross-provider judges (Claude + Gemini + Codex) is REQUIRED. Block publication if `divergence_score > 0.15` (was 0.2; tightened because security tolerates less error than other domains). Lone-outlier dissent rationales MUST be surfaced to user; auto-suppression is a BLOCK violation.

## Tightening Rationale (Gating Wrath enforcement)

| Tightening | Reason | Historical incident class |
|------------|--------|---------------------------|
| SEC08 severity floor critical -> medium | NIST CVSS data shows ~38% of exploited CVEs in 2025 were classified MEDIUM. Critical-only floor missed 4 of 7 incidents in CEX dependency log. | medium_cve_blindness -- April 2026: aiohttp CVE-2025-XXXX rated 6.5 (medium) was exploited; gate did not block. |
| SEC11 added (audit trail HARD) | Soft penalty 0.10 capped score loss at 2% even when audit trail was 0% complete; auth ops shipped without logging in 6 deploys. | audit_drift -- Q1 2026: incident postmortem could not reconstruct attacker actions because auth events were not logged. |
| Threshold 0.90 -> 0.94 | After SEC11 absorbed SS04 weight, remaining soft gates (SS01-SS05) have higher signal density; security gate's GOLDEN floor at 0.90 was being hit by mediocre artifacts. | security_floor_drift -- 11 of 14 SEC artifacts scored 0.91-0.93 in HYBRID_REVIEW5; floor at 0.90 was a rubber stamp. |
| COUNCIL divergence 0.2 -> 0.15 | Security errors are higher-cost than artifact errors; cross-provider stddev 0.2 corresponds to scores spanning 1.6 points (e.g., 8.4-10.0) -- too wide for security publish. | council_divergence_drift -- February 2026: lone Codex dissent (security_score 7.2 vs Claude 9.4 vs Gemini 9.1) was auto-suppressed at div=0.18; user later confirmed Codex was correct. |

## Bypass Policy

- **Allowed by**: User explicit approval ONLY (no nucleus, no N07 alone).
- **Valid only for**: documented incident response, time-bounded to 30 minutes max.
- **Required record**: incident_id, evidence, blast_radius, rollback_path, approver, expiration_timestamp. Logged to `.cex/runtime/audit/safety_events.jsonl`.
- **FAIL**: bypass without user signature OR after 30min expiry -> deploy auto-rolled back + S0 incident.

## Actions
| Score | Tier | Action | FAIL trigger |
|-------|------|--------|--------------|
| >= 9.5 | GOLDEN | Publish as security exemplar | F7c divergence > 0.2 -> downgrade to PUBLISH |
| >= 8.0 | PUBLISH | Ready for runtime | hard gate FAIL or critical CVE detected -> REJECT |
| >= 7.0 | REVIEW | Security review required (block until reviewed) | review SLA > 7 days -> REJECT |
| < 7.0  | REJECT | Security rework mandatory | block all deploys touching auth/secrets/env |

## Boundary

Quality barrier with numeric score. NOT a validator (P06, technical pass/fail) nor a scoring_rubric (P07, defines criteria).


## 8F Pipeline Function

Primary function: **GOVERN**

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_artifact]] | sibling | 0.33 |
| [[p11_qg_railway_superintendent]] | sibling | 0.32 |
| [[p11_qg_performance]] | sibling | 0.26 |
| [[p11_qg_env_config]] | sibling | 0.23 |
| [[p11_gr_cyber_risk]] | related | 0.23 |
