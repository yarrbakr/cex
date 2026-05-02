---
id: tpl_prompt_package
kind: prompt_package
pillar: P03
title: "Template: Prompt Package for Mode B Decomposition"
version: 1.0.0
author: n07
created: 2026-04-28
updated: 2026-04-28
quality: null
tags: [template, prompt_package, mode_b, decomposition, f6]
tldr: "Canonical template for pre-compiled F1-F4 context packages consumed by cheap models in Mode B"
related:
  - spec_8f_merge_production
  - p12_pt_8f_decomposed
  - p06_if_prompt_package
---

# Prompt Package Template

## Purpose

A prompt_package is the **Stage 1 output** of Mode B (decomposed 8F). Opus/Sonnet
runs F1-F4 and writes this file. A cheap model (Gemini, GPT, Ollama) then reads
it and executes F6 PRODUCE only. Tools handle F7-F8 (validate + commit + signal).

## Frontmatter (required fields)

```yaml
---
package_type: f6_prompt_package
task_id: {{TASK_ID}}
target_kind: {{KIND}}
target_pillar: {{PILLAR}}
target_nucleus: {{NUCLEUS}}
target_path: {{OUTPUT_PATH}}
builder_isos_loaded: {{COUNT}}
context_sources: {{COUNT}}
density_target: 0.85
max_bytes: {{MAX_BYTES}}
stage: 1                                      # always 1 for prompt_package output
stage_2_model_hint: claude-haiku-4-5-20251001 # cheap-model preference for Stage 2 (cex_decompose.py reads tiers.decompose.stage_2)
mode: B                                       # decomposed pipeline (Mode B)
related:
  - {{RELATED_1}}
  - {{RELATED_2}}
---
```

> **stage_2_model_hint** is consumed by `_tools/cex_decompose.py` and acts as
> a soft preference. The actual Stage 2 model is resolved with this precedence:
> CLI flag (`--stage-2-model`) > env var (`CEX_DECOMPOSE_STAGE2_MODEL`) > YAML
> tier (`tiers.decompose.stage_2`) > this hint > sensible default.

## Body Sections (in order)

### 1. IDENTITY (from F2 BECOME)

Builder identity, sin lens, and contract. The cheap model adopts this persona.

```markdown
## IDENTITY (from F2 BECOME)

You are a {{kind}}-builder. Your role is to produce a structured {{kind}}
artifact that {{PURPOSE}}.
Sin lens: {{SIN}} -- {{TAGLINE}}.

Builder contract: frontmatter with id/kind/title/version/quality:null/tags,
body with >= {{MIN_SECTIONS}} sections, at least {{MIN_TABLES}} table,
at least {{MIN_WIKILINKS}} wikilinks, density >= {{DENSITY}}.
```

### 2. CONTEXT (from F3 INJECT)

Domain knowledge, related artifacts, and any external context gathered by N07
preflight. This section replaces the cheap model's need for MCP or retrieval.

```markdown
## CONTEXT (from F3 INJECT)

### Domain knowledge:
- {{FACT_1}}
- {{FACT_2}}

### Related artifacts in this codebase:
- [[{{ARTIFACT_1}}]] -- {{DESCRIPTION}}
- [[{{ARTIFACT_2}}]] -- {{DESCRIPTION}}
```

### 3. PLAN (from F4 REASON)

Opus's reasoning about structure, approach, and density target.

```markdown
## PLAN (from F4 REASON)

Sections: [{{SECTION_LIST}}]
Approach: {{template|hybrid|fresh}}
Density target: {{DENSITY}}
Estimated output: ~{{BYTES}} bytes, {{N}} sections
```

### 4. TEMPLATE (generate this artifact)

The actual markdown template the cheap model must fill. Includes frontmatter
skeleton and section headers. The model generates content between headers.

```markdown
## TEMPLATE (generate this artifact)

\`\`\`markdown
---
id: {{ID}}
kind: {{KIND}}
pillar: {{PILLAR}}
title: "{{TITLE}}"
version: 1.0.0
quality: null
tags: [{{TAGS}}]
---

# {{TITLE}}

## Section 1
{{CONTENT}}

## Section 2
{{CONTENT}}

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[{{REF}}]] | related | {{SCORE}} |
\`\`\`
```

## Quality Contract

The cheap model MUST:
1. Fill ALL `{{PLACEHOLDER}}` values with real content
2. Keep `quality: null` (never self-score)
3. Meet density target (>= 0.85)
4. Stay under max_bytes cap
5. Include at least 1 table and 2 wikilinks
6. Follow the section structure from PLAN

## Pipeline Flow

```
Stage 1 (Opus): F1 -> F2 -> F3 -> F4 -> write prompt_package to .cex/runtime/packages/
Stage 2 (cheap): read prompt_package -> F6 PRODUCE -> write artifact
Stage 3 (tools): F7 GOVERN (structural_score) -> F8 COLLABORATE (compile + commit + signal)
```

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[spec_8f_merge_production]] | upstream | 0.90 |
| [[p12_pt_8f_decomposed]] | related | 0.85 |
| [[p06_if_prompt_package]] | related | 0.80 |
| [[p07_sr_structural_score_v2]] | related | 0.70 |
