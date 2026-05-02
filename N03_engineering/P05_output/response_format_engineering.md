---
id: p05_rf_builder_artifact
kind: response_format
8f: F6_produce
pillar: P05
title: Response Format -- CEX Artifact
version: 2.0.0
created: 2026-03-30
updated: 2026-03-30
author: builder_agent
domain: meta-construction
quality: 9.1
tags: [response-format, builder, N03]
tldr: "Artifact output spec: YAML frontmatter (11 required fields: id/kind/pillar/title/version/created/updated/author/quality/tags/tldr) + structured markdown body per builder output_template ISO. Density >= 0.80. Size <= max_bytes. {{open_variables}} for consumer-filled values."
keywords: [yaml frontmatter, markdown body, structured markdown, semver, iso date, machine-parseable, heading hierarchy, table_parse, code block syntax]
density_score: 0.88
related:
  - p11_qg_response_format
  - p06_vs_artifact_output
  - bld_collaboration_response_format
  - p11_fb_response_format
  - tpl_response_format
---

# Response Format: CEX Artifact

## Structure

Every artifact follows:
1. YAML frontmatter between --- delimiters
2. Structured markdown body per builder output template

## Required Frontmatter Fields

| Field | Rule |
|-------|------|
| id | lowercase, underscored, pillar-prefixed |
| kind | must match kinds_meta.json entry |
| pillar | P01-P12 |
| title | descriptive, human-readable |
| version | semver (major.minor.patch) |
| created | ISO date |
| updated | ISO date |
| author | agent name or human |
| quality | float 0-10 or null |
| tags | lowercase list, max 10 |
| tldr | one sentence, max 120 chars |

## Body Rules

- Sections from bld_output_template for the kind
- Tables for structured data
- Lists for enumerable items
- No filler, no placeholder text
- Density >= 0.80
- Size <= max_bytes from kinds_meta.json
- Use {{open_variables}} for consumer-filled values

## Naming

File: {pillar_lower}_{kind}_{topic}.md
Compiled: {kind}_{topic}.yaml


## Response Format Constraints

Engineering outputs follow strict formatting rules to enable automated parsing:

- **Frontmatter mandatory**: every output starts with YAML frontmatter block
- **Machine-parseable sections**: key data in tables or YAML blocks, not prose
- **Deterministic structure**: heading hierarchy matches template exactly
- **Size bounds**: outputs stay within 1KB-50KB range; outliers trigger review

### Format Validation Pipeline

```yaml
# Post-generation validation
validation:
  frontmatter_check: strict
  heading_hierarchy: ordered
  table_parse: all_valid
  code_block_syntax: highlighted
  max_size_kb: 50
  min_size_kb: 1
```

| Format Element | Requirement | Failure Action |
|---------------|------------|----------------|
| YAML frontmatter | Valid YAML, required fields present | Block publication |
| Markdown headings | H2 > H3 ordering, no skips | Auto-fix if possible |
| Tables | Parseable, aligned pipes | Warn and flag |
| Code blocks | Language tag present | Auto-detect language |

## Worked Example

### Minimal valid CEX artifact (knowledge_card kind)

```markdown
---
id: p01_kc_example_topic
kind: knowledge_card
pillar: P01
title: "Knowledge Card -- Example Topic"
version: 1.0.0
created: "2026-05-02"
updated: "2026-05-02"
author: n04_knowledge
quality: null
tags: [knowledge_card, example, p01]
tldr: "One-sentence summary, max 120 chars."
---

# Knowledge Card: Example Topic

## Definition

Tables for structured data:

| Term | Meaning |
|------|---------|
| X    | Y       |

## When to Use

- Use case 1
- Use case 2

## Related Artifacts
| Artifact | Relationship | Score |
|----------|--------------|-------|
| [[other_artifact]] | upstream | 0.40 |
```

This artifact:
- Has 11 frontmatter fields (all required present)
- File path realizes `{pillar_lower}_{kind}_{topic}.md` => `p01_kc_example_topic.md`
- Body has ordered H2 sections, no H1->H3 skip
- Both tables have aligned pipes and a header separator row
- Density estimate: ~0.88 (sparse prose; mostly tables)

## Edge Cases

| Edge case | Behavior |
|-----------|----------|
| Frontmatter has duplicate `quality:` key | YAML parser raises; H01 fails; build is rejected (this WAS observed in the wild on `value_object_quality_score.md` before Role 1 fix) |
| `tldr` is 121 characters | H05 (tldr length cap) fails; auto-fix attempts to shorten; if can't, retry with feedback |
| Body has H1 (top-level title) but pillar template expects H2 only | Auto-fix demotes H1 to H2; downstream toc-builder is unaffected |
| Code block missing language tag (` ``` ` instead of ` ```python `) | Auto-detect runs; if 80% confident, fixes; else flag and pass-through |
| Artifact size = 51 KB (just over max) | Reject -- not a soft warn; oversized artifacts pollute search & retrieval |
| `quality: 9.5` set by the producing nucleus (self-scoring) | Policy violation (raci-matrix N03 NEVER scores its own); peer nucleus must overwrite via `cex_score.py --apply` |
| `{{open_variable}}` placeholder shipped to consumer | Allowed and expected -- consumer's runtime substitutes; F7 does NOT treat as missing data |

## Invariants

1. **Frontmatter is mandatory** -- AX01: an artifact without valid frontmatter is not an artifact.
2. **`quality` is `null` or float in [0.0, 10.0]** -- never a string, never out of range, never set by the producer.
3. **Filename matches `{pillar_lower}_{kind_abbrev}_{topic}.md`** -- enforced by H02 (id matches naming pattern from `_schema.yaml`).
4. **Density >= 0.80 (default) or >= 0.85 (strict)** -- prose without information is rejected.
5. **Tables MUST have a header separator row** -- markdown specifies it; parsers depend on it.
6. **Code blocks MUST tag their language** -- enables syntax highlighting and `cex_doctor.py --code-check`.
7. **Size MUST be in [1KB, 50KB]** -- under = stub; over = pollution.

This response_format pairs with the strictness contracts in
`N03_engineering/P06_schema/strictness_contract_summary.md` -- frontmatter
fields are the on-disk projection of the value-object `Frontmatter`, and
the `quality: null` rule is enforced by the `Artifact` aggregate root's
Invariant 1.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_qg_response_format]] | downstream | 0.28 |
| [[p06_vs_artifact_output]] | downstream | 0.27 |
| [[bld_collaboration_response_format]] | related | 0.26 |
| [[p11_fb_response_format]] | downstream | 0.26 |
| [[tpl_response_format]] | sibling | 0.25 |
