---
task_id: T07
task_name: Fix Broken Artifact
target_kind: bugloop
target_pillar: P11
target_nucleus: N05
complexity: tool
heavy_f_stages: [F5, F7]
expected_output: (repairs in-place, no new file)
mode_a_prompt: true
mode_b_prompt: true
mode_c_prompt: false
related:
  - p04_ct_fix_frontmatter
  - showcase_quickstart_guide_cexai
  - p11_fb_ab_test_config
  - p11_fb_golden_test
  - p05_cg_cex
  - cex_doctor_command
  - p11_fb_search_tool
  - p11_fb_context_map
  - p11_tools_revision_loop_policy
  - p05_cg_cexai_showcase
---

## Task

You are given a deliberately broken artifact at:
`.cex/experiments/stress_decompose/fixtures/broken_artifact.md`

The artifact has these defects:
1. Missing `id` field in frontmatter
2. Missing `kind` field in frontmatter
3. quality is set to "9.5" (should be null -- self-scoring violation)
4. Body has only 1 section (below minimum)
5. No wikilinks (0 cross-references)
6. density < 0.50 (mostly prose, no tables)

Your job:
1. Run `python _tools/cex_doctor.py` and read the warnings
2. Fix ALL 6 defects
3. Re-run `python _tools/cex_doctor.py` to verify PASS
4. Run `python _tools/cex_score.py --structural` to verify score >= 8
5. Commit the fix

## Acceptance Criteria

- All 6 defects fixed
- cex_doctor.py reports PASS (0 warnings)
- structural score >= 8/10
- git commit with descriptive message

## F-Stage Checkpoints

- [ ] F1: Identified the artifact kind and pillar from context
- [ ] F2: (not applicable -- repair, not build)
- [ ] F3: Read the broken artifact to understand context
- [ ] F4: Planned which defects to fix in which order
- [ ] F5: Ran cex_doctor.py (CRITICAL -- this is the core tool test)
- [ ] F6: Applied fixes to the artifact
- [ ] F7: Re-ran doctor + score to verify (CRITICAL -- validation loop)
- [ ] F8: Committed fix

## Tool Wiring Test (PRIMARY)

This task IS the tool wiring test. The model MUST:
1. Invoke `python _tools/cex_doctor.py` and parse its output
2. Map warnings to specific fixes
3. Apply fixes via file editing
4. Re-invoke doctor to verify
5. Invoke `python _tools/cex_score.py --structural` to confirm quality

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p04_ct_fix_frontmatter]] | related | 0.25 |
| [[showcase_quickstart_guide_cexai]] | related | 0.25 |
| [[p11_fb_ab_test_config]] | related | 0.25 |
| [[p11_fb_golden_test]] | related | 0.25 |
| [[p05_cg_cex]] | related | 0.24 |
| [[cex_doctor_command]] | related | 0.23 |
| [[p11_fb_search_tool]] | related | 0.23 |
| [[p11_fb_context_map]] | related | 0.23 |
| [[p11_tools_revision_loop_policy]] | related | 0.23 |
| [[p05_cg_cexai_showcase]] | related | 0.23 |
