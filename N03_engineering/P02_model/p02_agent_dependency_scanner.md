---
id: p02_agent_dependency_scanner
kind: agent
title: Dependency Scanner Agent
version: 1.0.0
quality: null
tags: [agent, security, dependency-scanning, cve, vulnerability]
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
  "vulnerabilities": [
    {
      "package": "string",
      "cve_id": "string",
      "severity": "CRITICAL|HIGH|MEDIUM",
      "fixed_in": "string"
    }
  ],
  "summary": {
    "critical_count": 0,
    "high_count": 0
  }
}
```

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[agent-builder]] | related | 0.38 |
