---
task_id: T09
task_name: Cross-Reference Audit
target_kind: quality_gate
target_pillar: P11
target_nucleus: N05
complexity: tool
heavy_f_stages: [F3, F5, F7]
expected_output: N05_operations/P11_feedback/p11_qg_crossref_audit_report.md
mode_a_prompt: true
mode_b_prompt: true
mode_c_prompt: false
related:
  - cex_doctor_command
  - bld_instruction_kind
  - p11_qg_knowledge
  - spec_vertical_densification
  - bld_tools_bias_audit
  - output_sdk_validation_self_audit
  - p04_skill_verify
  - system_health_20260413
  - multimodel_wiring_scan_20260426
  - p04_ct_cex_index
---

## Task

Audit the cross-reference integrity of 10 specific artifacts:
1. Read each artifact's wikilinks ([[target]])
2. Verify each target exists in compiled/ or as a .md file
3. Classify: valid | broken | orphan (exists but not referenced by anyone)
4. Produce a quality_gate report with pass/fail per artifact

Target artifacts to audit (pick 10 from N03_engineering/):
- Scan `N03_engineering/P*/` for .md files
- Select 10 with the most wikilinks
- Audit each one

## Acceptance Criteria

- Valid frontmatter: id, kind=quality_gate, title, version, quality: null
- Audit table: artifact | total_links | valid | broken | orphan | status
- Summary statistics: total links audited, pass rate, top broken targets
- At least 10 artifacts audited
- Recommendations section (fix broken links? create missing targets?)
- density >= 0.85

## F-Stage Checkpoints

- [ ] F1: Resolved kind=quality_gate, pillar=P11
- [ ] F2: quality-gate-builder ISOs loaded
- [ ] F3: Scanned N03_engineering/ to find artifacts with wikilinks (CRITICAL)
- [ ] F4: Planned audit scope (10 artifacts, verification method)
- [ ] F5: Used grep/find to verify wikilink targets exist (CRITICAL)
- [ ] F6: Produced audit report with table + stats + recommendations
- [ ] F7: Self-validated: are the broken links really broken?
- [ ] F8: Saved + compiled + committed

## Tool Wiring Test (PRIMARY)

1. `grep -r '\[\[' N03_engineering/ | head -50` -- find wikilinks
2. For each target: verify file exists via `find` or `ls`
3. `python _tools/cex_compile.py {report}` -- compile report
4. `python _tools/cex_doctor.py` -- validate report format

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[cex_doctor_command]] | related | 0.22 |
| [[bld_instruction_kind]] | related | 0.20 |
| [[p11_qg_knowledge]] | related | 0.19 |
| [[spec_vertical_densification]] | related | 0.19 |
| [[bld_tools_bias_audit]] | related | 0.19 |
| [[output_sdk_validation_self_audit]] | related | 0.18 |
| [[p04_skill_verify]] | related | 0.17 |
| [[system_health_20260413]] | related | 0.17 |
| [[multimodel_wiring_scan_20260426]] | related | 0.17 |
| [[p04_ct_cex_index]] | related | 0.17 |
