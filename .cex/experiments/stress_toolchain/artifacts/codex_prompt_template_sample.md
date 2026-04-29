---
id: p03_pt_artifact_quality_analysis
kind: prompt_template
pillar: P03
title: "Artifact Quality Analysis Prompt Template"
version: "1.0.0"
variables:
  - name: artifact_path
    type: string
    required: true
    default: null
    description: "Repository-relative or absolute path to the artifact under review."
  - name: quality_threshold
    type: integer
    required: true
    default: 8
    description: "Minimum acceptable quality score or pass threshold for the analysis."
  - name: output_format
    type: string
    required: false
    default: "table"
    description: "Preferred response layout for the findings, such as table, bullets, or json."
variable_syntax: mustache
composable: false
domain: "CEXAI stress test"
quality: null
tags:
  - prompt_template
  - artifact_analysis
  - quality_review
  - cexai
tldr: "Reusable Mustache prompt for analyzing a CEX artifact against explicit quality expectations and returning structured findings."
density_score: 0.88
---

## Purpose

This template is a reusable mold for artifact-quality review in the CEXAI stress-test context. It standardizes how an evaluator inspects one target artifact, applies a declared quality threshold, and returns findings in a caller-selected format while preserving compatibility with [[p03_ins_prompt_template]] and [[schema_prompt_template_builder]].

## Variables Table

| name | type | required | default | description |
|---|---|---:|---|---|
| artifact_path | string | yes | null | Repository-relative or absolute path to the artifact under review. |
| quality_threshold | integer | yes | 8 | Minimum acceptable quality score or pass threshold for the analysis. |
| output_format | string | no | table | Preferred response layout for the findings, such as table, bullets, or json. |

## Template Body

```text
Analyze the artifact at {{artifact_path}} as a CEX artifact-quality reviewer.

Your job:
1. Read the artifact carefully.
2. Evaluate structure, completeness, variable hygiene, and instruction fidelity.
3. Judge whether the artifact meets or exceeds the threshold {{quality_threshold}}.
4. Return the review in {{output_format}} format.

Required review criteria:
- Confirm the artifact's purpose is clear and internally consistent.
- Flag missing required fields, invalid structure, undeclared assumptions, or weak reuse design.
- Distinguish hard failures from softer improvement suggestions.
- If the artifact is a template, verify variables are declared, meaningful, and actually used.
- Keep the review concrete and reference the artifact path exactly as {{artifact_path}}.
- End with a final verdict: PASS if the artifact meets {{quality_threshold}} or FAIL if it does not.

Output contract:
- Include: criterion, status, evidence, and recommendation.
- Include a final summary with threshold {{quality_threshold}} and selected format {{output_format}}.
- Do not rewrite the full artifact unless explicitly required.
```

## Quality Gates

| gate | status | notes |
|---|---|---|
| H01 | PASS | Frontmatter is valid YAML with all required top-level fields present. |
| H02 | PASS | `id` matches `^p03_pt_[a-z][a-z0-9_]+$`. |
| H03 | PASS | `variable_syntax` is `mustache` and the template uses `{{artifact_path}}`, `{{quality_threshold}}`, and `{{output_format}}`. |
| H04 | PASS | All declared variables appear in both the Variables Table and the Template Body. |
| H05 | PASS | `quality` is explicitly set to `null`. |
| H06 | PASS | Body includes all required sections and stays within the stated packaging constraints. |

## Examples

Filled variables:

```yaml
artifact_path: ".cex/experiments/stress_toolchain/artifacts/codex_prompt_template_sample.md"
quality_threshold: 8
output_format: "table"
```

Rendered output:

```text
Analyze the artifact at .cex/experiments/stress_toolchain/artifacts/codex_prompt_template_sample.md as a CEX artifact-quality reviewer.

Your job:
1. Read the artifact carefully.
2. Evaluate structure, completeness, variable hygiene, and instruction fidelity.
3. Judge whether the artifact meets or exceeds the threshold 8.
4. Return the review in table format.

Required review criteria:
- Confirm the artifact's purpose is clear and internally consistent.
- Flag missing required fields, invalid structure, undeclared assumptions, or weak reuse design.
- Distinguish hard failures from softer improvement suggestions.
- If the artifact is a template, verify variables are declared, meaningful, and actually used.
- Keep the review concrete and reference the artifact path exactly as .cex/experiments/stress_toolchain/artifacts/codex_prompt_template_sample.md.
- End with a final verdict: PASS if the artifact meets 8 or FAIL if it does not.

Output contract:
- Include: criterion, status, evidence, and recommendation.
- Include a final summary with threshold 8 and selected format table.
- Do not rewrite the full artifact unless explicitly required.
```

Reference alignment: [[prompt-template-builder]] and [[bld_knowledge_card_prompt_template]].