---
task_id: T08
task_name: Score and Evolve
target_kind: optimizer
target_pillar: P11
target_nucleus: N05
complexity: tool
heavy_f_stages: [F5, F7, F8]
expected_output: (improves existing artifact in-place)
mode_a_prompt: true
mode_b_prompt: true
mode_c_prompt: false
related:
  - p11_fb_self_improvement_loop
  - p11_fb_ab_test_config
  - p11_fb_golden_test
  - p11_fb_context_file
  - p11_fb_retriever
  - p11_fb_handoff
  - p11_fb_research_pipeline
  - p11_fb_retriever_config
  - p11_fb_prompt_version
  - p11_fb_handoff_protocol
---

## Task

You are given a low-quality artifact at:
`.cex/experiments/stress_decompose/fixtures/low_quality_artifact.md`

The artifact is a valid knowledge_card but scores only 6/10 structurally:
- Has frontmatter (but minimal tags)
- Has body (but only 2 short sections)
- No tables (all prose)
- No wikilinks
- Low density (~0.60)

Your job: evolve it to score >= 8/10 WITHOUT changing its topic.

Protocol:
1. Run `python _tools/cex_score.py --structural {file}` -- read baseline
2. Analyze which dimensions are weak
3. Improve: add tables, wikilinks, sections, structured data
4. Re-score: `python _tools/cex_score.py --structural {file}`
5. If score < 8: iterate (max 2 rounds)
6. Commit the improvement

## Acceptance Criteria

- structural score improved from 6/10 to >= 8/10
- Topic and core content preserved (no semantic drift)
- At least 1 table added
- At least 2 wikilinks added
- density >= 0.85
- git commit with score delta in message

## F-Stage Checkpoints

- [ ] F1: Identified kind/pillar from existing frontmatter
- [ ] F2: (not applicable -- evolve, not build)
- [ ] F3: Read current artifact state
- [ ] F4: Planned improvement strategy (which dimensions to fix)
- [ ] F5: Ran cex_score.py (CRITICAL -- must read and interpret)
- [ ] F6: Applied improvements
- [ ] F7: Re-scored and verified improvement (CRITICAL -- iteration loop)
- [ ] F8: Committed with score delta

## Tool Wiring Test (PRIMARY)

1. `python _tools/cex_score.py --structural {file}` -- MUST parse numeric score
2. Identify weak dimensions from score breakdown
3. Apply targeted fixes
4. Re-score and compare
5. `python _tools/cex_compile.py {file}` -- compile after edit

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p11_fb_self_improvement_loop]] | related | 0.28 |
| [[p11_fb_ab_test_config]] | related | 0.27 |
| [[p11_fb_golden_test]] | related | 0.27 |
| [[p11_fb_context_file]] | related | 0.27 |
| [[p11_fb_retriever]] | related | 0.26 |
| [[p11_fb_handoff]] | related | 0.26 |
| [[p11_fb_research_pipeline]] | related | 0.26 |
| [[p11_fb_retriever_config]] | related | 0.26 |
| [[p11_fb_prompt_version]] | related | 0.26 |
| [[p11_fb_handoff_protocol]] | related | 0.26 |
