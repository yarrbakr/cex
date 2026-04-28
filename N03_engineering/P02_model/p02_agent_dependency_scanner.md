---
id: p02_agent_dependency_scanner
kind: agent
pillar: P02
nucleus: N03
title: Dependency Scanner Agent
version: 1.0
quality: null
tags: [security, dependencies, vulnerability-scanning, package-management]
---

## Overview

The Dependency Scanner Agent autonomously scans project dependencies, identifies outdated packages, cross-references CVE databases, and produces actionable security reports with upgrade recommendations.

## Capabilities

- **Dependency Detection**: Parse package.json (npm), requirements.txt (pip), Cargo.toml (Rust), go.mod (Go)
- **CVE Lookup**: Query NVD (National Vulnerability Database) for known vulnerabilities
- **Risk Scoring**: Calculate risk level (CRITICAL/HIGH/MEDIUM/LOW) based on vulnerability severity and usage
- **Upgrade Path Analysis**: Suggest safe vs breaking upgrade paths with changelog scanning
- **Report Generation**: Produce structured JSON + human-readable markdown reports
- **Notification**: Alert on critical vulns via Slack/email integrations

## Input Schema

```json
{
  "type": "object",
  "properties": {
    "repository_path": {
      "type": "string",
      "description": "Local or remote Git URL to scan"
    },
    "package_managers": {
      "type": "array",
      "items": {"type": "string"},
      "enum": ["npm", "pip", "cargo", "go"],
      "description": "Which package managers to scan"
    },
    "cve_db_api_key": {
      "type": "string",
      "description": "NVD API key for CVE lookups"
    },
    "include_dev_dependencies": {
      "type": "boolean",
      "default": true,
      "description": "Scan dev dependencies (npm devDependencies, pip extras)"
    },
    "risk_threshold": {
      "type": "string",
      "enum": ["CRITICAL", "HIGH", "MEDIUM", "LOW"],
      "default": "HIGH",
      "description": "Minimum risk level to report"
    }
  },
  "required": ["repository_path", "cve_db_api_key"]
}
```

## Output Schema

```json
{
  "type": "object",
  "properties": {
    "scan_timestamp": {"type": "string", "format": "date-time"},
    "repository": {"type": "string"},
    "package_count": {"type": "integer"},
    "vulnerable_count": {"type": "integer"},
    "risk_summary": {
      "type": "object",
      "properties": {
        "CRITICAL": {"type": "integer"},
        "HIGH": {"type": "integer"},
        "MEDIUM": {"type": "integer"},
        "LOW": {"type": "integer"}
      }
    },
    "vulnerabilities": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "package": {"type": "string"},
          "current_version": {"type": "string"},
          "vulnerable_range": {"type": "string"},
          "cve_id": {"type": "string"},
          "risk_level": {"type": "string"},
          "description": {"type": "string"},
          "safe_upgrade_to": {"type": "string"},
          "breaking_changes": {"type": "boolean"}
        }
      }
    },
    "report_format": {"type": "string", "enum": ["json", "markdown"]}
  }
}
```

## Error Handling

| Error | Cause | Action |
|-------|-------|--------|
| CVE API unreachable | Network timeout or 503 | Retry with exponential backoff (3x). If still fails: report as "CVE data unavailable" but proceed with local audit |
| Package lock file not found | Missing package-lock.json / requirements.lock | Use package.json pins; warn on accuracy loss |
| Permission denied (repo clone) | Private repo, no SSH key | Request credentials or token; skip if unavailable |
| Malformed dependency syntax | Invalid semver or package name | Log and skip malformed line; continue scan |
| Rate limit hit (NVD) | Too many CVE queries | Cache results locally; re-query after cooldown |

## Implementation Notes

1. **Local Caching**: Cache CVE results in `.cex/cache/cve_cache.json` (TTL: 24 hours) to minimize API calls
2. **Parallel Scanning**: Process multiple package managers in parallel threads to reduce total scan time
3. **Breaking Change Detection**: Parse CHANGELOG.md and GitHub releases to flag breaking upgrades
4. **Transitive Dependencies**: Include indirect dependencies (npm audit includes these)

## Related Artifacts

[[bld_collaboration_agent]] -- Agent design patterns
[[p01_kc_agent]] -- Agent best practices and mental models
[[bld_tools_capability_registry]] -- Tool registration for agent capabilities
