---
id: p02_agent_dependency_scanner
kind: agent
title: Dependency Scanner Agent
version: 1.0.0
quality: null
tags: [agent, security, dependency-scanning, cve, vulnerability]
---

## Overview

This agent automates the critical process of identifying security vulnerabilities within a project's dependencies. It parses project lockfiles, queries comprehensive vulnerability databases, and analyzes the risk posed by outdated or compromised packages. By providing actionable insights and upgrade recommendations, it helps maintain project security and compliance.

## Capabilities

| Capability | Description | Tools Required |
|---|---|---|
| Lockfile Parsing | Detects and parses various project lockfiles (e.g., `package-lock.json`, `poetry.lock`, `Cargo.lock`) to extract dependency information. | Node.js, Python, Rust ecosystem tools, custom parsers |
| CVE Lookup | Queries external vulnerability databases like NVD, GitHub Advisory Database, and OSV.dev to find known CVEs associated with identified dependencies. | `requests` (Python), `npm audit`, `pip-audit`, `cargo-audit`, NVD API client, GitHub API client, OSV.dev API client |
| Risk Scoring | Assesses the severity of identified vulnerabilities using the CVSS v3.1 standard and applies user-defined thresholds for filtering. | CVSS calculation libraries |
| Upgrade Path Analysis | Determines compatible upgrade versions based on semantic versioning (semver) and analyzes changelogs for potential breaking changes. | Semver libraries, changelog parsing logic |
| Report Generation | Produces a structured, machine-readable report detailing findings, risk scores, and recommended remediation steps. | Markdown, YAML, JSON formatting |
| Transitive Dependency Analysis | Identifies vulnerabilities in dependencies that are not directly included but are pulled in by direct dependencies. | Dependency tree traversal logic |
| Remediation Suggestion | Provides actionable advice on how to resolve identified vulnerabilities, including specific version upgrades or configuration changes. | Contextual knowledge, best practices |

## Input Schema

```yaml
project_path:
  type: string
  description: The absolute or relative path to the project directory.
  required: true
lockfile_type:
  type: string
  description: The type of lockfile to scan (e.g., 'npm', 'poetry', 'cargo', 'pip').
  enum: ['npm', 'poetry', 'cargo', 'pip', 'yarn', 'pnpm']
  required: true
severity_threshold:
  type: string
  description: The minimum severity level to report findings.
  enum: ['low', 'medium', 'high', 'critical']
  default: 'medium'
  required: true
ignore_list:
  type: array
  description: A list of package names or CVE IDs to ignore.
  items:
    type: string
  optional: true
max_results:
  type: integer
  description: Maximum number of vulnerable findings to return.
  optional: true
include_transitive:
  type: boolean
  description: Whether to include vulnerabilities found in transitive dependencies.
  default: true
  optional: true
```

## Output Schema

```yaml
scan_id:
  type: string
  description: Unique identifier for this scan.
timestamp:
  type: string
  format: date-time
  description: Timestamp when the scan was completed.
total_deps:
  type: integer
  description: Total number of unique dependencies analyzed.
vulnerable_deps:
  type: integer
  description: Number of dependencies identified as vulnerable.
findings:
  type: array
  description: List of identified vulnerable dependencies.
  items:
    type: object
    properties:
      package_name:
        type: string
        description: Name of the vulnerable package.
      package_version:
        type: string
        description: Version of the vulnerable package.
      cve_id:
        type: string
        description: The CVE ID associated with the vulnerability (e.g., CVE-2023-12345).
      severity:
        type: string
        description: The severity level of the vulnerability.
        enum: ['low', 'medium', 'high', 'critical']
      cvss_score:
        type: number
        format: float
        description: The CVSS v3.1 base score.
      description:
        type: string
        description: A brief description of the vulnerability.
      upgrade_available:
        type: string
        description: The recommended safe version to upgrade to, if available.
      remediation_notes:
        type: string
        description: Specific instructions or context for remediation.
summary:
  type: object
  description: Summary counts of vulnerabilities by severity.
  properties:
    critical:
      type: integer
    high:
      type: integer
    medium:
      type: integer
    low:
      type: integer
```

## Workflow

1.  **Lockfile Detection:** Identify the primary lockfile (e.g., `package-lock.json`, `poetry.lock`, `Cargo.lock`) within the provided `project_path`. Infer `lockfile_type` if not explicitly provided.
2.  **Dependency Tree Parsing:** Parse the identified lockfile to construct a complete dependency tree, including direct and transitive dependencies, respecting the `include_transitive` setting.
3.  **Vulnerability Data Aggregation:** Query multiple external vulnerability databases (e.g., NVD, GitHub Advisory Database, OSV.dev) for each identified dependency and version.
4.  **Vulnerability Matching & Scoring:** Match discovered vulnerabilities against the project's dependencies, calculate CVSS v3.1 scores, and filter findings based on the `severity_threshold`. Apply `ignore_list` if provided.
5.  **Upgrade Path Analysis:** For each vulnerable dependency, determine the latest safe version that resolves the vulnerability, considering semver rules and potential breaking changes.
6.  **Report Generation:** Assemble all findings and summary statistics into a structured output according to the defined `Output Schema`, including `scan_id` and `timestamp`.

## Error Handling

| Error | Cause | Fallback | Severity |
|---|---|---|---|
| Lockfile Not Found/Unsupported | No recognizable lockfile exists in the `project_path`, or the detected lockfile type is not supported. | Abort scan. Return an error indicating the issue. | High |
| Dependency Parsing Error | Malformed lockfile content or invalid dependency entry detected during parsing. | Skip problematic dependencies, log a warning, and attempt to continue scanning the rest of the tree. | Medium |
| CVE Database Unreachable | Network issues, external API downtime, or authentication failures when querying vulnerability databases. | Cache recently fetched CVE data if available. Retry failed queries with exponential backoff. Report partial results if possible. | Critical |
| API Rate Limiting | Exceeding the request limits for external vulnerability databases. | Implement exponential backoff and delay subsequent requests. Reduce the number of concurrent requests. | Medium |
| Unsupported Lockfile Type | The `lockfile_type` parameter is provided but does not match any known supported types. | Abort scan. Return an error specifying the unsupported type. | High |
| CVSS Scoring Unavailable | A vulnerability record lacks sufficient information to calculate a CVSS v3.1 score. | Assign a default severity based on the CVE's general description or database classification, or flag as "unknown" severity. | Low |

## Integration Points

| System | Protocol | Direction | Notes |
|---|---|---|---|
| CI/CD Pipeline | API/Webhook | Inbound/Outbound | Trigger scans automatically on code commits or pull requests. Receive scan results for build status or alerts. |
| NVD API | REST | Outbound | Fetch comprehensive CVE data and CVSS scores. |
| GitHub Advisory Database | GraphQL | Outbound | Retrieve security advisories specific to GitHub-hosted projects and packages. |
| OSV.dev API | REST | Outbound | Access a broad range of open-source vulnerability data. |
| Notification Service | Webhook/API | Outbound | Send alerts (e.g., Slack, email) for critical or high-severity vulnerabilities. |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[agent-builder]] | related | 0.28 |
| [[bld_collaboration_agent]] | related | 0.33 |
| [[bld_knowledge_card_agent]] | related | 0.29 |
| [[p01_kc_agent]] | related | 0.29 |
| [[bld_architecture_agent]] | related | 0.27 |
| [[bld_instruction_agent]] | related | 0.28 |
| [[p03_ins_mental_model]] | related | 0.26 |
| [[p01_fse_meta_builder_recipe]] | related | 0.26 |
| [[n00_agent_manifest]] | related | 0.22 |
| [[bld_output_template_kind]] | related | 0.22 |
