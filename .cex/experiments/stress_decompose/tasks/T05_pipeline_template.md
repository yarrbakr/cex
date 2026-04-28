---
task_id: T05
task_name: Pipeline Template
target_kind: pipeline_template
target_pillar: P12
target_nucleus: N03
complexity: high
heavy_f_stages: [F4, F5, F6]
expected_output: N03_engineering/P12_orchestration/p12_pt_ci_cd_artifact_validation.md
mode_a_prompt: true
mode_b_prompt: true
mode_c_prompt: true
related:
  - p12_wf_builder_8f_pipeline
  - bld_instruction_chain
  - bld_memory_workflow
  - p10_lr_chain_builder
  - tpl_instruction
  - bld_architecture_chain
  - p10_lr_instruction_builder
  - chain_research_pipeline_n01
  - p03_ins_workflow
  - p11_qg_chain
---

## Task

Create a pipeline template for CI/CD artifact validation. The pipeline:
1. Pre-step: checkout + install deps
2. Step 1: Run cex_sanitize.py --check (ASCII gate)
3. Step 2: Run cex_doctor.py (health check)
4. Step 3: Run cex_score.py --structural --all (quality gate)
5. Step 4: Run cex_compile.py --all (compilation gate)
6. Step 5: Generate quality report (summary stats)
7. Post-step: signal completion + commit report

Each step has: pre-conditions, command, expected output, error handling, fallback.

## Acceptance Criteria

- Valid frontmatter: id, kind=pipeline_template, title, version, quality: null
- 7 steps with pre/command/output/error/fallback for each
- Dependency graph between steps (which can parallelize)
- Environment variables section
- Timeout configuration per step
- At least 2 wikilinks to tool artifacts
- density >= 0.85

## F-Stage Checkpoints

- [ ] F1: Resolved kind=pipeline_template, pillar=P12
- [ ] F2: pipeline-template-builder ISOs loaded
- [ ] F3: Referenced existing pipelines + tool docs
- [ ] F4: Planned 7 steps with dependency analysis
- [ ] F5: Verified tool commands exist (cex_sanitize, cex_doctor, cex_score, cex_compile)
- [ ] F6: Complete pipeline with all step details
- [ ] F7: Validated: steps are executable, no circular deps
- [ ] F8: Saved + compiled + committed

## Tool Wiring Test

1. Run: `python _tools/cex_compile.py {output_file}`
2. Run: `python _tools/cex_doctor.py`
3. Verify referenced tools exist: `ls _tools/cex_sanitize.py _tools/cex_doctor.py _tools/cex_score.py _tools/cex_compile.py`
4. Commit with test prefix

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p12_wf_builder_8f_pipeline]] | related | 0.33 |
| [[bld_instruction_chain]] | related | 0.31 |
| [[bld_memory_workflow]] | related | 0.30 |
| [[p10_lr_chain_builder]] | related | 0.30 |
| [[tpl_instruction]] | related | 0.30 |
| [[bld_architecture_chain]] | related | 0.29 |
| [[p10_lr_instruction_builder]] | related | 0.29 |
| [[chain_research_pipeline_n01]] | related | 0.27 |
| [[p03_ins_workflow]] | related | 0.26 |
| [[p11_qg_chain]] | related | 0.25 |
