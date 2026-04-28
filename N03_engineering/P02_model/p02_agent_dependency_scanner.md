---
id: p02_agent_dependency_scanner
kind: agent
8f: F2_become
nucleus: n03
pillar: P02
title: "Agent -- Dependency Scanner"
version: 1.0.0
created: "2026-04-28"
updated: "2026-04-28"
author: n03_engineering
role: executor
domain: dependency_security
subdomain: cve_scanning
agent_group: security_automation
quality: null
tags: [agent, dependency_scanning, cve, sca, supply_chain, security, P02, N03]
tldr: "Dependency Scanner agent: ingests package.json/requirements.txt/Cargo.toml, queries CVE databases, emits risk-scored upgrade report with breaking-change warnings and prioritized remediation paths."
keywords: [dependency scanner, sca, software composition analysis, cve, npm audit, pip audit, cargo audit, osv api, vulnerability database, semver upgrade path, breaking change]
density_score: null
related:
  - bld_collaboration_agent
  - p01_kc_agent
  - bld_architecture_agent
  - bld_knowledge_card_agent
  - agent-builder
  - n00_agent_manifest
  - bld_instruction_agent
  - p01_fse_meta_builder_recipe
  - bld_collaboration_agent_package
  - bld_tools_capability_registry
---
# Agent -- Dependency Scanner
> Reads manifest files, asks the CVE databases what is on fire, and ranks the fires by blast radius. Suggests upgrade paths but never auto-merges -- the operator owns the patch decision.
## Identity
The Dependency Scanner agent (`agent_dependency_scanner`) is an SCA (Software Composition Analysis) executor. It accepts a project root and emits a risk-ranked report of vulnerable third-party dependencies, with concrete upgrade targets and breaking-change estimates. Output feeds CI gates, security dashboards, or a pull request body.
## Capabilities
| Capability | Description | Tool dependency |
|------------|-------------|-----------------|
| `parse_manifest` | Reads `package.json`, `requirements.txt`, `Pipfile.lock`, `Cargo.toml`, `go.mod`, `pom.xml`, `Gemfile.lock` | Native parser per ecosystem |
| `query_cve_db` | Looks up advisories on OSV.dev, GitHub Advisory DB, NVD, RustSec, PyPA | HTTP client |
| `compute_risk_score` | Combines CVSS v3 base, exploitability, deployment context | scoring_rubric: cvss_with_context |
| `find_upgrade_path` | Solves semver constraint to safe version, surfaces transitive impact | npm/pip/cargo solver |
| `assess_breaking_change` | Diffs API surface between current and target versions | API diff heuristics or LLM-assisted |
| `emit_report` | Renders structured JSON + human-readable Markdown summary | response_format: dep_scan_report |
| `cache_results` | Caches advisory lookups by `package@version` for 1h | prompt_cache backend |
## Input Schema
```yaml
input:
  project_root: string                    # absolute path
  ecosystems: [npm, pypi, cargo, go, maven, rubygems]   # auto-detected if omitted
  severity_floor: critical | high | medium | low | info  # default: medium
  include_dev_deps: bool                  # default: false
  cve_db_sources:                         # default: [osv, github_advisory]
    - osv
    - github_advisory
    - nvd
  upgrade_strategy: minimal | aggressive  # default: minimal (smallest diff that fixes)
  network_timeout_seconds: int            # default: 30
required: [project_root]
```
## Output Schema
```yaml
output:
  scan_id: string                         # cr_dep_{timestamp}
  project_root: string
  ecosystems_detected: [string]
  total_dependencies: int
  vulnerabilities:
    - package: string
      ecosystem: string
      installed_version: string
      vulnerable_range: string            # semver range
      cve_id: string                      # CVE-YYYY-NNNNN or GHSA-xxxx
      severity: critical | high | medium | low | info
      cvss_score: float                   # 0.0 - 10.0
      cvss_vector: string
      risk_score: float                   # 0.0 - 10.0 contextualized
      summary: string
      affected_paths: [string]            # transitive chain to root
      upgrade_target:
        version: string
        breaking_change: bool
        breaking_change_summary: string   # null if breaking_change=false
        confidence: float                 # 0.0 - 1.0 in upgrade safety
  summary:
    by_severity: {critical: int, high: int, medium: int, low: int, info: int}
    blocking: bool                        # true if any critical or high above floor
    advisable_upgrades: int               # count of low-risk upgrades
required: [scan_id, project_root, vulnerabilities, summary]
```
## Architecture
```text
project_root -> [parse_manifest] -> dependency_tree
              -> [query_cve_db]   -> advisories[]
              -> [compute_risk_score] -> ranked_findings
              -> [find_upgrade_path] -> upgrade_targets
              -> [assess_breaking_change] -> annotated_targets
              -> [emit_report] -> {json, markdown}
```
## Procedure
1. Detect ecosystems from manifest files in `project_root`. If none found, emit `error: NO_MANIFEST_DETECTED` and exit.
2. Parse each manifest, build full transitive dependency tree (read lockfiles when available; otherwise resolve with appropriate solver).
3. Batch query CVE databases per `package@version`. Use cache (TTL 1h) to avoid re-asking for the same tuple.
4. For each advisory, compute contextualized `risk_score` -- start from CVSS base, adjust for: deployment exposure (internet-facing? internal?), exploitability metric, dev vs prod dependency.
5. For findings at or above `severity_floor`, compute upgrade path. Prefer minimum-diff upgrade that closes the advisory.
6. For each upgrade target, estimate `breaking_change` flag (compare exported symbols / public API between versions; flag major-version bumps automatically).
7. Render report. Emit JSON to stdout; emit Markdown summary to a file or PR comment when invoked from CI.
## Error Handling
| Failure | Behavior |
|---------|----------|
| CVE API unreachable (timeout, 5xx) | Retry up to 3 times with exponential backoff (1s, 4s, 16s). After final retry, emit `partial: true`, list checked-vs-unchecked sources, do not block. |
| Single source unreachable, others ok | Continue with available sources; mark unchecked source in report metadata. |
| Manifest parse error (malformed lockfile) | Emit `error: MANIFEST_PARSE_ERROR` with file path and line; skip that ecosystem; continue others. |
| Solver fails to find safe upgrade | Emit `upgrade_target: null` with `reason: NO_SAFE_UPGRADE_AVAILABLE`. Do NOT suppress the vulnerability finding. |
| Breaking-change assessment LLM fails | Fall back to rule: major version bump = breaking, minor/patch = not. Mark `confidence: 0.5`. |
| Network globally disabled (offline mode) | Use last cached advisory data; mark report `offline_mode: true`; suppress findings older than 24h. |
## Quality Gates
- All findings include CVE ID and severity.
- `risk_score` is computed, never copied from CVSS base directly.
- Upgrade targets, when offered, include `breaking_change` flag and confidence.
- No advisory is silently dropped due to network errors -- partial state is always declared.
- Output validates against `output_schema` before emit.
## Anti-Patterns
| Anti-Pattern | Risk | Fix |
|--------------|------|-----|
| Auto-merging proposed upgrades | Breaking change ships unreviewed | Agent emits proposals, never merges. Operator approves. |
| Deduplicating by package only | Misses two distinct CVEs on same package | Key findings by `package@version@cve_id`. |
| Treating CVSS base = risk | Ignores deployment context | Apply contextualization step (exposure, dev vs prod, exploitability). |
| Skipping transitive deps | Misses 70%+ of supply-chain CVEs | Always traverse lockfile transitively. |
| Caching advisories indefinitely | New advisories on old versions silently missed | Cap cache TTL at 1h; force refresh on demand. |
## Invocation
```bash
# CI gate (fail on critical/high)
python _tools/cex_dep_scan.py --project . --severity-floor high --emit json | tee scan.json
# PR comment mode
python _tools/cex_dep_scan.py --project . --emit markdown > pr_comment.md
```
## Related Agents
- `agent_code_review`: peer reviewer; consumes scan output as evidence.
- `agent_security_advisor` (N05): triages findings, owns waiver process.
- `agent_release_gate` (N05): blocks merge when scan reports `blocking: true`.
## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_agent]] | upstream | 0.42 |
| [[p01_kc_agent]] | upstream | 0.36 |
| [[bld_architecture_agent]] | related | 0.31 |
| [[bld_knowledge_card_agent]] | related | 0.31 |
| [[agent-builder]] | related | 0.30 |
| [[n00_agent_manifest]] | related | 0.29 |
| [[bld_instruction_agent]] | related | 0.29 |
| [[p01_fse_meta_builder_recipe]] | related | 0.25 |
| [[bld_collaboration_agent_package]] | related | 0.25 |
| [[bld_tools_capability_registry]] | related | 0.25 |
