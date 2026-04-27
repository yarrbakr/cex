---
id: kc_sandbox_config
kind: knowledge_card
8f: F3_inject
title: Sandbox Configuration
version: 1.0.0
quality: 8.6
pillar: P01
tldr: "Isolated code execution environment config with resource limits, security restrictions, and audit logging"
when_to_use: "When setting up a sandboxed runtime for secure, resource-bounded code execution and testing"
keywords: [runtime, sandboxed, networking, allowed_modules, safe_mode, audit_log, log_level, output_format]
density_score: 1.0
related:
  - sandbox-config-builder
  - kc_playground_config
  - playground-config-builder
  - bld_collaboration_sandbox_config
  - code-executor-builder
---

# Sandbox Configuration

Configures isolated code execution environments for secure testing. Key parameters:

## Environment Isolation
- `runtime`: Specify execution environment (e.g., `python3`, `node`)
- `sandboxed`: Boolean to enable/disable isolation
- `networking`: Control network access (none/readonly/readwrite)

## Resource Limits
- `cpu`: CPU allocation percentage (0-100)
- `memory`: Memory limit in MB
- `timeout`: Maximum execution time in seconds

## Security Settings
- `allowed_modules`: Whitelist of permitted modules/packages
- `safe_mode`: Enable strict security restrictions
- `audit_log`: Enable execution activity logging

## Logging
- `log_level`: Set logging verbosity (debug/info/warning/error)
- `output_format`: Specify output format (text/json)
- `max_log_size`: Maximum log file size in MB

Configuration ensures safe execution while maintaining performance and security boundaries.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[sandbox-config-builder]] | downstream | 0.36 |
| [[kc_playground_config]] | sibling | 0.32 |
| [[playground-config-builder]] | downstream | 0.28 |
| [[bld_collaboration_sandbox_config]] | downstream | 0.27 |
| [[code-executor-builder]] | downstream | 0.27 |
