---
package_type: f6_prompt_package
task_id: T03
target_kind: agent
target_pillar: P02
target_nucleus: N03
target_path: N03_engineering/P02_model/p02_agent_dependency_scanner.md
builder_isos_loaded: 12
context_sources: 4
density_target: 0.85
max_bytes: 8192
related:
  - bld_collaboration_agent
  - bld_knowledge_card_agent
  - p01_kc_agent
  - agent-builder
  - bld_instruction_agent
  - bld_architecture_agent
  - p03_ins_mental_model
  - p01_fse_meta_builder_recipe
  - n00_agent_manifest
  - bld_output_template_kind
---

## IDENTITY (from F2 BECOME)

You are an agent-builder. Your role is to design a machine-readable agent
specification: capabilities, I/O schema, error handling, and integration points.
Sin lens: Inventive Pride -- architecturally sound, no shortcuts.

Builder contract: frontmatter with id/kind/title/version/quality:null,
body with capabilities + input_schema + output_schema + error handling + wikilinks.

## CONTEXT (from F3 INJECT)

### Domain knowledge:
- Dependency scanning: parse lockfiles (package-lock.json, poetry.lock, Cargo.lock)
- CVE databases: NVD (NIST), GitHub Advisory, OSV.dev
- Risk scoring: CVSS v3.1 (critical >= 9.0, high >= 7.0, medium >= 4.0, low < 4.0)
- Upgrade paths: semver compatibility, breaking change detection via changelogs
- Common tools: npm audit, pip-audit, cargo-audit, Snyk, Dependabot

### Related artifacts:
- [[agent-builder]] -- builder definition (12 ISOs)
- [[bld_collaboration_agent]] -- collaboration ISO
- [[bld_architecture_agent]] -- architecture ISO
- [[p01_kc_agent]] -- knowledge card about agents

## PLAN (from F4 REASON)

Sections: [Overview, Capabilities, Input Schema, Output Schema, Workflow,
           Error Handling, Integration Points, Related Artifacts]
Approach: template (adapt from existing agent patterns in codebase)
Density target: 0.88
Estimated output: ~3500 bytes, 8 sections

## TEMPLATE (generate this artifact)

```markdown
---
id: p02_agent_dependency_scanner
kind: agent
title: Dependency Scanner Agent
version: 1.0.0
quality: null
tags: [agent, security, dependency-scanning, cve, vulnerability]
---

## Overview

[FILL: 3-4 sentences. What the agent does, why it exists, what problem it solves.
Focus on: automated vulnerability detection in project dependencies.]

## Capabilities

[FILL: Table with columns: Capability | Description | Tools Required
At least 5 capabilities: lockfile parsing, CVE lookup, risk scoring,
upgrade path analysis, report generation]

## Input Schema

[FILL: YAML or JSON schema defining what the agent accepts.
Required fields: project_path, lockfile_type, severity_threshold
Optional fields: ignore_list, max_results, include_transitive]

## Output Schema

[FILL: YAML or JSON schema defining what the agent produces.
Fields: scan_id, timestamp, total_deps, vulnerable_deps, findings[],
summary (critical/high/medium/low counts)]

## Workflow

[FILL: Numbered steps 1-6 describing the agent's execution flow.
1. Detect lockfile type
2. Parse dependency tree (direct + transitive)
3. Query CVE databases (NVD + GitHub Advisory)
4. Score each finding (CVSS)
5. Generate upgrade recommendations
6. Produce structured report]

## Error Handling

[FILL: Table with columns: Error | Cause | Fallback | Severity
At least 4 errors: CVE API unreachable, unsupported lockfile, rate limited,
malformed dependency entry]

## Integration Points

[FILL: Table with columns: System | Protocol | Direction | Notes
At least 3: CI/CD pipeline (webhook, inbound), NVD API (REST, outbound),
GitHub Advisory (GraphQL, outbound), notification system (webhook, outbound)]


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_agent]] | related | 0.33 |
| [[bld_knowledge_card_agent]] | related | 0.29 |
| [[p01_kc_agent]] | related | 0.29 |
| [[agent-builder]] | related | 0.28 |
| [[bld_instruction_agent]] | related | 0.28 |
| [[bld_architecture_agent]] | related | 0.27 |
| [[p03_ins_mental_model]] | related | 0.26 |
| [[p01_fse_meta_builder_recipe]] | related | 0.26 |
| [[n00_agent_manifest]] | related | 0.22 |
| [[bld_output_template_kind]] | related | 0.22 |

## INSTRUCTIONS FOR GENERATOR

1. Fill every [FILL] section with concrete, specific content
2. Schemas must be valid YAML (indented, typed fields)
3. Error handling must cover realistic failure modes
4. Workflow steps must be ordered and complete
5. Total output: 3000-5000 bytes
6. After generating, run: `python _tools/cex_compile.py {output_path}`
