---
id: p02_agent_dependency_scanner
kind: agent
title: Dependency Scanner Agent
version: 1.0.0
quality: null
tags: [agent, security, dependency-scanning, cve, vulnerability]
related:
  - p06_ar_8f_pipeline
  - bld_schema_model_registry
  - n06_schema_brand_config
  - bld_schema_experiment_tracker
  - bld_schema_changelog
  - bld_schema_tagline
  - bld_schema_agent_card
  - bld_schema_multimodal_prompt
  - bld_schema_capability_registry
  - bld_schema_training_method
---

## Overview

The Dependency Scanner Agent automates vulnerability detection in project dependencies by parsing lockfiles, cross-referencing CVE databases, and generating actionable remediation reports. This agent reduces security incident risk by continuously monitoring known CVEs against current dependency versions.

## Capabilities

| Capability | Description | Tools Required |
|-----------|-------------|-----------------|
| Lockfile parsing | Extract dependencies from package-lock.json, poetry.lock, Cargo.lock, requirements.txt | Language-specific parsers |
| CVE database lookup | Query NVD, GitHub Advisory, OSV.dev for known vulnerabilities | HTTP client + CVE API |
| Risk scoring | Calculate CVSS v3.1 severity (critical >= 9.0, high >= 7.0, medium >= 4.0) | CVSS calculator |
| Upgrade path analysis | Detect semver compatibility and breaking changes via changelog inspection | Version resolver + changelog parser |
| Report generation | Produce structured vulnerability report with severity grouping and remediation steps | Report formatter |

## Input Schema

```json
{
  "project_path": "string",
  "lockfile_type": "npm|pip|cargo",
  "severity_threshold": "CRITICAL|HIGH"
}
```

## Output Schema

```json
{
  "scan_id": "string (uuid4)",
  "scanned_at": "string (ISO-8601 UTC)",
  "project_path": "string",
  "lockfile_type": "npm|pip|cargo",
  "vulnerabilities": [
    {
      "package": "string",
      "installed_version": "string (semver)",
      "cve_id": "string (CVE-YYYY-NNNN)",
      "severity": "CRITICAL|HIGH|MEDIUM|LOW",
      "cvss_score": "number (0.0-10.0)",
      "fixed_in": "string|null (semver of first fixed version)",
      "advisory_url": "string (URL)",
      "exploit_available": "boolean"
    }
  ],
  "summary": {
    "critical_count": "integer",
    "high_count": "integer",
    "medium_count": "integer",
    "low_count": "integer",
    "total_dependencies": "integer",
    "vulnerable_dependencies": "integer"
  },
  "remediation": [
    {
      "package": "string",
      "current": "string (semver)",
      "recommended": "string (semver)",
      "breaking": "boolean",
      "changelog_url": "string|null"
    }
  ]
}
```

## Failure Modes

| Mode | Cause | Action |
|------|-------|--------|
| `LockfileMissing` | path does not contain a recognized lockfile | abort with exit 2 |
| `CVEFeedUnreachable` | NVD/OSV API timeout > 30s | retry once, then proceed with cached feed (warn) |
| `UnsupportedEcosystem` | lockfile_type not in {npm, pip, cargo} | abort with exit 2 + supported list |
| `PartialResolution` | a dependency cannot be resolved to a version | log warning, skip that dep, continue |


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_ar_8f_pipeline]] | related | 0.36 |
| [[bld_schema_model_registry]] | related | 0.34 |
| [[n06_schema_brand_config]] | related | 0.31 |
| [[bld_schema_experiment_tracker]] | related | 0.30 |
| [[bld_schema_changelog]] | related | 0.30 |
| [[bld_schema_tagline]] | related | 0.29 |
| [[bld_schema_agent_card]] | related | 0.29 |
| [[bld_schema_multimodal_prompt]] | related | 0.28 |
| [[bld_schema_capability_registry]] | related | 0.28 |
| [[bld_schema_training_method]] | related | 0.28 |
