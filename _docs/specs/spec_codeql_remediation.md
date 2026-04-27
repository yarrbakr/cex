---
id: spec_codeql_remediation
kind: constraint_spec
pillar: P11
title: "Spec — CodeQL First-Run Remediation (100 alerts)"
version: 1.0.0
created: 2026-04-27
updated: 2026-04-27
author: n07_orchestrator
domain: "security hygiene, OSS readiness, CodeQL triage"
quality_target: 9.0
status: SPEC
scope: ".github/workflows/ + _tools/*.py + cex_sdk/ + N06_commercial/P05_output/"
depends_on:
  - .github/workflows/ci.yml
  - .github/workflows/quality.yml
  - .github/workflows/eval_student.yml
  - .github/workflows/claude_learn.yml
tags:
  - spec
  - security
  - codeql
  - oss_readiness
  - workflow_hardening
  - false_positives
tldr: "First CodeQL scan flagged 100 alerts. Spec triages each: 12 are real fixes (workflow permissions + 1 critical untrusted checkout), 4 are technical audits (hashing/redos/xss/regex), 84 are likely false positives needing bulk dismissal with documented reasoning. Mission completes when CodeQL shows 0 critical/high alerts unhandled."
density_score: 0.95
---

# CodeQL First-Run Remediation

## Problem

First CodeQL run on the public repo flagged **100 alerts** across 27 files:
- **1 CRITICAL**: untrusted checkout in `claude_learn.yml`
- **84 HIGH**: mostly clear-text-logging false positives + a few real audits
- **11 MEDIUM**: missing workflow permissions
- **0 parse errors** (the prior 1503 parse warnings were eliminated by removing 5 corrupted test files)

Without remediation, the Security tab shows red badges, OSS contributors don't trust the project, and any rule requiring "Code scanning passes" blocks PR merges.

## Vision

```
Security tab state: BEFORE -> AFTER

  100 alerts open                  10 alerts open (deferred audits)
  - 1 critical                  -> 0 critical
  - 84 high                     -> 4 high (real, audited)
  - 11 medium                   -> 0 medium
  - 4 low                       -> 6 low (informational, kept open)

  CodeQL signal: noisy             CodeQL signal: actionable
```

## Decision Context

(No GDP manifest needed -- all triage decisions are technical, not subjective.)

Implicit decisions:
- **Real fixes ship as code**, not dismissals
- **False positives get bulk-dismissed** with reason "false-positive: tool operates ON secret kinds, does not handle real secrets"
- **Real audits keep the alert open** until fix is confirmed safe -- no rush-fix on uncertain code paths
- **Workflow permissions follow least-privilege**: each workflow declares minimum needed permissions

## Triage Map

### Tier 1 -- CRITICAL (1 alert, fix immediately)

| Alert # | Rule | File | Fix |
|---------|------|------|-----|
| #1 | `actions/untrusted-checkout/critical` | `.github/workflows/claude_learn.yml:30` | Switch from `actions/checkout` of PR head to `pull_request_target` event with explicit ref OR add author authorization gate before checkout |

### Tier 2 -- REAL FIX (11 alerts, mechanical edit)

| Rule | Count | Files | Fix |
|------|-------|-------|-----|
| `actions/missing-workflow-permissions` | 11 | `ci.yml`, `quality.yml`, `eval_student.yml` | Add top-level `permissions: contents: read` block + override per-job when write needed |

### Tier 3 -- TECHNICAL AUDIT (4 alerts, judgment required)

| Alert | Rule | File:Line | Verdict path |
|-------|------|-----------|--------------|
| Each | `py/weak-sensitive-data-hashing` (2) | `_tools/cex_memory_select.py`, `cex_sdk/config/feature_flag.py` | Verify MD5/SHA1 used for **non-security dedup/cache key**, not password hashing. If non-security: replace with `blake2b` or document as `# nosec` with reason. |
| Each | `py/bad-tag-filter` (2) | `_tools/cex_preflight_mcp.py`, `_tools/cex_web_fetch.py` | Replace regex-based HTML stripping with `BeautifulSoup` parser OR document inputs as trusted with `# nosec` |
| #1 | `py/redos` (1) | `_tools/cex_fix_boot_tui.py` | Audit regex pattern for catastrophic backtracking. Add timeout via `regex` library or simplify pattern. |
| #1 | `js/xss-through-dom` (1) | `N06_commercial/P05_output/crm_influencer_dashboard.html` | Replace `innerHTML` with `textContent` OR sanitize input via DOMPurify |

### Tier 4 -- LIKELY FALSE POSITIVE (84 alerts, bulk dismiss)

| Rule | Count | Why FP |
|------|-------|--------|
| `py/clear-text-logging-sensitive-data` | 64 | Tools log artifact metadata (kind names like `secret_config`, `api_client`, fields like `api_key_pattern`). The variables CONTAIN names like `key`/`secret`/`token` but values are kind-registry entries, not credentials. |
| `py/incomplete-url-substring-sanitization` | 11 | URL allow-list checks via `in` operator on hostname against known-safe domains for harvester/notebooklm tools. CodeQL flags pattern; actual logic is sound. Audit each to confirm. |
| `py/clear-text-storage-sensitive-data` | 7 | Tools persist intent/run state to disk (`.cex/runtime/`). Variables named `*_data`, `*_intent`, `*_state` flagged because they are dicts that MAY contain secrets in user code, but for CEX system itself they don't. |
| `actions/missing-workflow-permissions` (claude_learn-related) | counted under Tier 2 above | -- |

## Artifacts

### Wave 1 -- Tier 1 + Tier 2 (Critical + Workflow permissions, 11 min)

| Action | Path | Notes |
|--------|------|-------|
| REWRITE | `.github/workflows/claude_learn.yml` | Fix untrusted checkout: gate by author authorization OR switch to `pull_request_target` with explicit safe ref. Specifically line 30 area. |
| APPEND | `.github/workflows/ci.yml` (top-level) | Add `permissions: { contents: read }` |
| OVERRIDE | `.github/workflows/ci.yml` (per-job) | Jobs that need write permissions explicitly request them |
| APPEND | `.github/workflows/quality.yml` | Same pattern |
| APPEND | `.github/workflows/eval_student.yml` | Same pattern |

### Wave 2 -- Tier 3 (Technical audits, 30 min)

| Action | Path | Decision pending |
|--------|------|------------------|
| AUDIT | `_tools/cex_memory_select.py` (MD5) | If non-security -> replace with `blake2b` or comment justify |
| AUDIT | `cex_sdk/config/feature_flag.py` (MD5) | Same path |
| AUDIT | `_tools/cex_preflight_mcp.py` (HTML strip) | Replace with `bleach` or `BeautifulSoup` if safer |
| AUDIT | `_tools/cex_web_fetch.py` (HTML strip) | Same |
| AUDIT | `_tools/cex_fix_boot_tui.py` (ReDoS) | Audit regex; add timeout if confirmed catastrophic |
| AUDIT | `N06_commercial/P05_output/crm_influencer_dashboard.html` (XSS) | Replace innerHTML or sanitize |

### Wave 3 -- Tier 4 (Bulk dismiss false positives, 20 min)

| Action | What |
|--------|------|
| AUDIT-SAMPLE | Pick 5 alerts from `py/clear-text-logging-sensitive-data` and verify each is genuinely FP |
| BULK-DISMISS | All 64 `py/clear-text-logging-sensitive-data` alerts via GitHub UI or `gh api` with reason "false-positive" + comment "tool operates on artifact metadata; variable names match kind registry, not actual credentials" |
| BULK-DISMISS | All 7 `py/clear-text-storage-sensitive-data` with reason "false-positive" |
| AUDIT | All 11 `py/incomplete-url-substring-sanitization` alerts -- audit each to confirm allow-list pattern is sound (these COULD be real) |

### Wave 4 -- Verification + Documentation

| Action | Path | Notes |
|--------|------|-------|
| WAIT | -- | Push triggers CodeQL re-run (~3-5 min) |
| VERIFY | github.com/GatoaoCubo/cex/security/code-scanning | Confirm critical=0, high<=4, medium=0 |
| CREATE | `.github/SECURITY_TRIAGE.md` | Document the FP rationale for future CodeQL re-runs (so dismissed alerts don't re-open) |
| UPDATE | `SECURITY.md` | Add "Recent CodeQL audit" section linking to triage doc |

## Done When

- [ ] Tier 1: `actions/untrusted-checkout/critical` fixed (#1 closed)
- [ ] Tier 2: All 11 `actions/missing-workflow-permissions` resolved (workflows declare permissions)
- [ ] Tier 3a: 2 MD5 sites audited; replaced or `# nosec` documented
- [ ] Tier 3b: 2 HTML tag filter sites audited; replaced or `# nosec` documented
- [ ] Tier 3c: 1 ReDoS site audited; regex hardened or simplified
- [ ] Tier 3d: 1 XSS-through-DOM site audited; sanitized or removed unsafe pattern
- [ ] Tier 4a: 5 sample audits of clear-text-logging confirm FP
- [ ] Tier 4b: 64 clear-text-logging + 7 clear-text-storage dismissed via API with documented reason
- [ ] Tier 4c: 11 URL sanitization audited (each: real or FP)
- [ ] `.github/SECURITY_TRIAGE.md` created with full reasoning
- [ ] `SECURITY.md` updated with reference
- [ ] CodeQL post-fix run shows: 0 critical, <=4 high (audited residual), 0 medium
- [ ] Branch ruleset can safely require "CodeQL" as status check without false-blocking PRs
- [ ] Both remotes pushed

## Acceptance Tests

```bash
# 1. Workflow permissions present
for wf in .github/workflows/*.yml; do
  if ! grep -q "^permissions:" "$wf" && [ "$wf" != ".github/workflows/dependabot.yml" ]; then
    echo "FAIL: $wf missing permissions block"
  fi
done

# 2. Untrusted checkout fixed
grep -n "actions/checkout" .github/workflows/claude_learn.yml
# Expected: either uses pull_request_target with safe ref OR has explicit author check before checkout

# 3. Python syntax clean (residual check)
for f in $(git ls-files '*.py'); do python -m py_compile "$f" || echo "FAIL: $f"; done
# Expected: no FAIL output

# 4. CodeQL post-run state
gh api repos/GatoaoCubo/cex/code-scanning/alerts --jq '. | length'
# Expected: <= 10 (audited residual)

gh api repos/GatoaoCubo/cex/code-scanning/alerts --jq 'map(select(.state == "open")) | group_by(.rule.security_severity_level) | map({sev: .[0].rule.security_severity_level, count: length})'
# Expected: critical=0, high<=4, medium=0
```

## Risks (mitigated)

| # | Risk | Mitigation |
|---|------|-----------|
| 1 | Bulk dismissal hides a real bug | Audit 5 samples per rule before dismissing the rest |
| 2 | Workflow permissions change breaks CI | Test in branch first, OR start permissive (`contents: write`) and tighten progressively |
| 3 | `pull_request_target` introduces a different security risk | Only use with EXPLICIT pinned ref; never check out arbitrary PR head |
| 4 | URL sanitization "audit" misses a real injection | Use a separate Wave (3) for those 11; if uncertain, fix as if real |
| 5 | MD5 turns out to be in security-critical path | Run grep for `password|credential|auth_token` near MD5 sites first |
| 6 | XSS in CRM dashboard already in prod use | If it ships, replace immediately; if internal, can defer with `# nosec` and roadmap entry |

## Out of Scope

- **Adding new tests** to cover the audited paths (separate spec)
- **Bumping CodeQL severity threshold** to `Critical` only (we want `Errors` so high-sev keeps gating)
- **Custom CodeQL queries** for CEX-specific patterns (e.g., a rule that recognizes the `kind=secret_config` legitimate pattern) -- could be a follow-up enhancement

## Effort

- Wave 1 (Critical + workflow perms): **15 min** mechanical
- Wave 2 (4 technical audits): **30 min**
- Wave 3 (bulk dismiss + URL audits): **20 min**
- Wave 4 (verification + docs): **15 min**
- **Total: ~80 min** sequential. Could shorten by parallelizing audits.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[SECURITY]] | sibling | 0.95 |
| [[ci]] | upstream | 0.85 |
| [[quality]] | upstream | 0.85 |
| [[eval_student]] | upstream | 0.85 |
| [[claude_learn]] | upstream | 0.95 |
| [[RISK_CATALOG]] | sibling | 0.70 |
