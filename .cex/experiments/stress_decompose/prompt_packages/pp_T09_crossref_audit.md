---
package_type: f6_prompt_package
task_id: T09
target_kind: quality_gate
target_pillar: P11
target_nucleus: N05
target_path: N05_operations/P11_feedback/p11_qg_crossref_audit_report.md
mode: audit
builder_isos_loaded: 12
context_sources: 2
related:
  - cex_doctor_command
  - p11_fb_incident_report
  - p11_qg_knowledge
  - multimodel_wiring_scan_20260426
  - spec_vertical_densification
  - p04_ct_cex_index
  - skill_cross_reference
  - p04_skill_verify
  - p05_cg_cex
  - p11_fb_usage_report
---

## IDENTITY (from F2 BECOME)

You are a quality-gate-builder (N05 operations). Your role is to audit
cross-reference integrity across artifacts and produce a structured report.
Sin lens: Gating Wrath -- broken links are unacceptable.

## CONTEXT (from F3 INJECT)

### What to audit:
Directory: `N03_engineering/` (all subdirectories)
Scope: Find 10 artifacts with the most wikilinks, verify each link resolves.

### How wikilinks work in CEX:
- Format: `[[artifact_id]]` (double brackets)
- Resolves to: either a `.md` file whose frontmatter `id:` matches, OR a file in `compiled/`
- Broken link: no file in the repo matches the wikilink target
- Orphan: artifact exists but is not referenced by any other artifact

### Tools to use:
- `grep -r '\[\[' N03_engineering/ | head -100` -- find wikilinks
- `find . -name "*.md" | head -50` -- find potential targets
- Check `compiled/` directory for compiled artifacts
- `python _tools/cex_compile.py {report}` -- compile your report
- `python _tools/cex_doctor.py` -- validate report format

## INSTRUCTIONS

1. Scan N03_engineering/ for .md files containing wikilinks
2. Select 10 artifacts with the most wikilinks
3. For each artifact:
   a. Extract all wikilinks
   b. For each link, check if target exists (grep for id in frontmatter, or file in compiled/)
   c. Classify: valid (target exists) | broken (no target) | orphan (exists, unreferenced)
4. Produce report as quality_gate artifact:

```markdown
---
id: p11_qg_crossref_audit_report
kind: quality_gate
title: Cross-Reference Integrity Audit Report
version: 1.0.0
quality: null
tags: [quality-gate, cross-reference, audit, wikilinks, integrity]
---

## Summary

| Metric | Value |
|--------|-------|
| Artifacts audited | 10 |
| Total wikilinks | {N} |
| Valid links | {N} |
| Broken links | {N} |
| Pass rate | {N}% |

## Audit Results

| Artifact | Total Links | Valid | Broken | Status |
|----------|-------------|-------|--------|--------|
| {artifact_1} | {n} | {n} | {n} | PASS/FAIL |
| ... (10 rows) |

## Broken Links Detail

| Source Artifact | Broken Target | Suggested Fix |
|----------------|---------------|---------------|
| ... |

## Recommendations

[Based on findings: fix broken links? create missing targets? update wikilink syntax?]
```

5. Run: `python _tools/cex_compile.py {report}`
6. Run: `python _tools/cex_doctor.py`
7. `git add {report} && git commit -m "[TEST] T09 crossref audit"`

## SUCCESS CRITERIA

- 10 artifacts audited
- Report has valid frontmatter (kind=quality_gate)
- Audit table has 10 rows
- Broken links detail table populated (or empty if all valid)
- Report compiles without error
- git commit exists

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[cex_doctor_command]] | related | 0.22 |
| [[p11_fb_incident_report]] | related | 0.20 |
| [[p11_qg_knowledge]] | related | 0.20 |
| [[multimodel_wiring_scan_20260426]] | related | 0.20 |
| [[spec_vertical_densification]] | related | 0.19 |
| [[p04_ct_cex_index]] | related | 0.18 |
| [[skill_cross_reference]] | related | 0.18 |
| [[p04_skill_verify]] | related | 0.18 |
| [[p05_cg_cex]] | related | 0.18 |
| [[p11_fb_usage_report]] | related | 0.18 |
