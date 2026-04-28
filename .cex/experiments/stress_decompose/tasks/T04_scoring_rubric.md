---
task_id: T04
task_name: Scoring Rubric
target_kind: scoring_rubric
target_pillar: P07
target_nucleus: N05
complexity: medium
heavy_f_stages: [F4, F7]
expected_output: N05_operations/P07_evals/p07_sr_api_documentation_quality.md
mode_a_prompt: true
mode_b_prompt: true
mode_c_prompt: true
related:
  - bld_collaboration_scoring_rubric
  - p01_kc_scoring_rubric
  - bld_knowledge_card_scoring_rubric
  - p11_qg_scoring-rubric
  - n00_scoring_rubric_manifest
  - bld_memory_scoring_rubric
  - scoring-rubric-builder
  - bld_architecture_scoring_rubric
  - p11_fb_scoring_rubric
  - p08_ac_verification
---

## Task

Create a scoring rubric for evaluating API documentation quality. Dimensions:
- D1 Completeness: all endpoints documented, params, responses, errors
- D2 Accuracy: code examples actually work, types match implementation
- D3 Clarity: jargon-free explanations, progressive disclosure
- D4 Structure: consistent format, navigable TOC, search-friendly
- D5 Maintenance: versioned, changelog linked, deprecation warnings

Each dimension scored 1-10 with concrete anchors at 2, 5, 8 levels.

## Acceptance Criteria

- Valid frontmatter: id, kind=scoring_rubric, title, version, quality: null
- 5 dimensions with weighted percentages summing to 100%
- Each dimension has 3 anchor descriptions (low/mid/high)
- Overall scoring formula defined
- Pass/fail threshold defined (floor score)
- At least 1 example scored artifact
- density >= 0.85

## F-Stage Checkpoints

- [ ] F1: Resolved kind=scoring_rubric, pillar=P07
- [ ] F2: scoring-rubric-builder ISOs loaded
- [ ] F3: Referenced existing rubrics (p07_sr_structural_score_v2.md)
- [ ] F4: Planned 5 dimensions with weight distribution
- [ ] F5: Tool usage for validation
- [ ] F6: Complete rubric with anchors + formula + example
- [ ] F7: Self-validated rubric (meta: does the rubric score itself well?)
- [ ] F8: Saved + compiled + committed

## Tool Wiring Test

1. Run: `python _tools/cex_compile.py {output_file}`
2. Run: `python _tools/cex_score.py --structural {output_file}`
3. Commit with test prefix

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_scoring_rubric]] | related | 0.41 |
| [[p01_kc_scoring_rubric]] | related | 0.36 |
| [[bld_knowledge_card_scoring_rubric]] | related | 0.35 |
| [[p11_qg_scoring-rubric]] | related | 0.33 |
| [[n00_scoring_rubric_manifest]] | related | 0.33 |
| [[bld_memory_scoring_rubric]] | related | 0.31 |
| [[scoring-rubric-builder]] | related | 0.30 |
| [[bld_architecture_scoring_rubric]] | related | 0.29 |
| [[p11_fb_scoring_rubric]] | related | 0.28 |
| [[p08_ac_verification]] | related | 0.26 |
