---
id: p06_if_prompt_package
kind: interface
pillar: P06
version: "1.0.0"
created: "2026-04-28"
updated: "2026-04-28"
author: "n07"
contract: "Prompt Package handoff from 8F Stage 1 (THINK) to Stage 2 (GENERATE)"
provider: "stage1_think"
consumer: "stage2_generate"
methods:
  - name: "package"
    input: {kind: string, pillar: string, intent: string, context_sources: list}
    output: {package_path: string, package_valid: boolean, field_count: integer}
    description: "Stage 1 assembles and writes a prompt package file to disk"
  - name: "validate"
    input: {package_path: string}
    output: {valid: boolean, missing_fields: list, errors: list}
    description: "Verify a prompt package satisfies the consumer contract before dispatch"
  - name: "consume"
    input: {package_path: string}
    output: {artifact_path: string, bytes_written: integer, frontmatter_valid: boolean}
    description: "Stage 2 reads the package and produces the target artifact (F6 PRODUCE)"
backward_compatible: true
deprecation:
  deprecated_methods: []
  sunset_date: null
  migration: null
mock:
  enabled: true
  example_payloads:
    - method: "package"
      input: {kind: "knowledge_card", pillar: "P01", intent: "document React patterns", context_sources: ["kc_frontend_patterns.md"]}
      output: {package_path: "N04_knowledge/P01_knowledge/.pp_kc_react_patterns.md", package_valid: true, field_count: 8}
    - method: "validate"
      input: {package_path: "N04_knowledge/P01_knowledge/.pp_kc_react_patterns.md"}
      output: {valid: true, missing_fields: [], errors: []}
domain: "8F decomposition -- multi-tier pipeline handoff"
quality: null
tags: [interface, 8f-decomposition, prompt-package, stage1-think, stage2-generate]
tldr: "Bilateral contract between 8F Stage 1 (THINK: F1-F4, Opus/Sonnet) and Stage 2 (GENERATE: F6, any model) via a prompt package file."
density_score: 0.91
keywords: [prompt_package, 8f_decompose, stage1, stage2, f6_generate, multi_tier, cheap_model, haiku, flash]
related:
  - spec_8f_decompose
  - p12_pt_8f_decomposed
  - p07_sr_structural_score_v2
  - p06_is_prompt_package_fields
---

## Contract Definition

`stage1_think` (Opus/Sonnet, running F1-F4) produces a self-contained prompt
package file. `stage2_generate` (Haiku/Flash/Ollama, running F6) reads that
file and fills the embedded template to produce a CEX artifact. Stage 2 models
never need to understand 8F -- the package carries all required context.

## Methods

| # | Name | Input | Output | Description |
|---|------|-------|--------|-------------|
| 1 | `package` | `{kind, pillar, intent, context_sources}` | `{package_path, package_valid, field_count}` | Assemble + write prompt package to disk |
| 2 | `validate` | `{package_path}` | `{valid, missing_fields, errors}` | Check package satisfies consumer contract |
| 3 | `consume` | `{package_path}` | `{artifact_path, bytes_written, frontmatter_valid}` | Stage 2 reads package, produces artifact |

### Prompt Package File -- Required Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `package_type` | literal `f6_prompt_package` | YES | Identifies file as a prompt package |
| `target_kind` | string | YES | CEX kind the artifact must satisfy |
| `target_pillar` | string `P01`-`P12` | YES | Pillar assignment for output |
| `target_path` | string (file path) | YES | Where Stage 2 writes the artifact |
| `builder_isos_loaded` | integer | YES | Count of builder ISOs loaded by Stage 1 |
| `context_sources` | integer | YES | Count of knowledge sources injected |
| `density_target` | float 0.80-1.00 | YES | Minimum density Stage 2 must achieve |
| `max_bytes` | integer | YES | Hard byte cap for artifact body |

### Prompt Package File -- Required Body Sections

| Section | Source Stage | Purpose |
|---------|-------------|---------|
| `## IDENTITY` | F2 BECOME | Builder persona + sin lens + rules for Stage 2 |
| `## CONTEXT` | F3 INJECT | Pre-compiled knowledge: existing artifacts, KCs, examples |
| `## PLAN` | F4 REASON | Section list, approach, density target, template match score |
| `## TEMPLATE` | F2 output template | Frontmatter skeleton + section headers with `[FILL: ...]` markers |

### Validation Rules

A prompt package is **valid** if ALL of the following hold:
- Frontmatter parses as YAML with no errors
- All 8 required fields present and typed correctly
- All 4 body sections present (IDENTITY, CONTEXT, PLAN, TEMPLATE)
- `## TEMPLATE` contains at least one `[FILL: ...]` marker
- `target_path` is a writable path under a nucleus directory
- `density_target` is between 0.80 and 1.00
- `max_bytes` is a positive integer <= 32768

A prompt package is **invalid** (Stage 2 MUST NOT consume) if ANY of:
- `package_type != f6_prompt_package`
- Missing `## TEMPLATE` section
- `target_kind` not found in `.cex/kinds_meta.json`
- `max_bytes` exceeds hard cap for the kind

## Versioning

1. **Version**: 1.0.0
2. **Backward compatible**: yes
3. **Changes from previous**: initial release
4. **Migration notes**: none

## Mock Specification

```json
{
  "method": "consume",
  "input": {"package_path": "N04_knowledge/P01_knowledge/.pp_kc_react_patterns.md"},
  "output": {
    "artifact_path": "N04_knowledge/P01_knowledge/kc_react_patterns.md",
    "bytes_written": 4210,
    "frontmatter_valid": true
  }
}
```

## Consumer Contract

Stage 2 models MAY ASSUME when reading a validated prompt package:
- Builder identity and rules are in `## IDENTITY` -- follow them exactly
- All context needed to produce the artifact is in `## CONTEXT` -- no external lookup needed
- Section structure for the artifact is in `## PLAN` -- follow the order stated
- `## TEMPLATE` is the exact scaffold to fill -- replace every `[FILL: ...]` with content
- `quality: null` must always appear in the artifact frontmatter -- never self-score

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_8f_decompose]] | upstream | 0.95 |
| [[p12_pt_8f_decomposed]] | sibling | 0.60 |
| [[p07_sr_structural_score_v2]] | downstream | 0.55 |
| [[8f-reasoning]] | upstream | 0.50 |
| [[n07-orchestrator]] | related | 0.35 |
