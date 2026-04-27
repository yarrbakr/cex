---
name: convention-over-configuration hierarchy
description: New canonical technical term replacing "fractal" for the CEX isomorphic nucleus structure (decided 2026-04-17)
type: project
related:
  - nucleus-def-builder
  - p08_pat_nucleus_instantiation
  - spec_vertical_densification
  - n07_memory_terminology
  - p03_fse_schema_design
---

The user adopted "convention-over-configuration hierarchy" as the canonical technical
seed term for what was previously called "fractal" in CEX documentation.

**Why:** "fractal" is a mathematical term. CoC hierarchy is the precise SW architecture term
(Rails pattern + homogeneous structure at every scale).

**How to apply:**
- In new artifacts: use "convention-over-configuration hierarchy" or "CoC hierarchy"
- In README/CLAUDE.md: replace "fractal" metaphors with CoC hierarchy where used as a technical concept
- Internal mission names (FRACTAL_FILL) stay as-is (they're code, not vocabulary)
- spec_metaphor_dictionary.md should be updated: fractal -> CoC hierarchy

**Mapping:**
- fractal pattern = Convention over Configuration (CoC)
- fractal structure = Isomorphic hierarchy
- FRACTAL_FILL = archetype hydration (template instantiation at scale)
- N00 as "mold" = Archetype (already correct in CEX)


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[nucleus-def-builder]] | related | 0.22 |
| [[p08_pat_nucleus_instantiation]] | related | 0.21 |
| [[spec_vertical_densification]] | related | 0.18 |
| [[n07_memory_terminology]] | related | 0.18 |
| [[p03_fse_schema_design]] | related | 0.17 |
