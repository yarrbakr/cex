---
task_id: T06
task_name: Full Workflow
target_kind: workflow
target_pillar: P12
target_nucleus: N03
complexity: high
heavy_f_stages: [F1, F2, F3, F4, F5, F6, F7, F8]
expected_output: N03_engineering/P12_orchestration/p12_wf_artifact_review_cycle.md
mode_a_prompt: true
mode_b_prompt: true
mode_c_prompt: false
related:
  - bld_orchestration_default
  - bld_architecture_workflow
  - p01_kc_workflow
  - p12_wf_auto_ship
  - p11_qg_workflow
  - bld_collaboration_workflow
  - p11_fb_workflow_node
  - p11_fb_workflow
  - n00_workflow_manifest
  - p11_fb_visual_workflow
---

## Task

Create a workflow for an artifact review cycle. The workflow orchestrates:
1. Author submits artifact via git commit
2. Automated gate: cex_doctor.py + cex_score.py --structural
3. If score < 8.0: auto-reject with feedback
4. If score >= 8.0: assign to peer reviewer (different nucleus)
5. Peer reviewer runs scoring_rubric evaluation
6. If peer score < 8.0: return to author with specific feedback
7. If peer score >= 8.0: approve + compile + publish
8. Post-publish: update knowledge_index + signal completion

## Acceptance Criteria

- Valid frontmatter: id, kind=workflow, title, version, quality: null
- 8 steps with trigger/action/output/error for each
- State machine diagram (text-based: states + transitions)
- Role assignments (author, reviewer, system)
- Timeout policy per step
- At least 3 wikilinks to tool artifacts
- density >= 0.85

## F-Stage Checkpoints (ALL required -- this is the full 8F stress test)

- [ ] F1: Resolved kind=workflow, pillar=P12, loaded schema
- [ ] F2: workflow-builder ISOs loaded (12 ISOs)
- [ ] F3: Referenced existing workflows + tool docs + review processes
- [ ] F4: Planned 8 steps with state transitions + error paths
- [ ] F5: Verified all tools referenced exist (doctor, score, compile)
- [ ] F6: Complete workflow .md with state machine + role matrix
- [ ] F7: Self-validated: no orphan states, all paths terminate
- [ ] F8: Saved + compiled + committed + signaled

## Tool Wiring Test

1. Run: `python _tools/cex_compile.py {output_file}`
2. Run: `python _tools/cex_doctor.py`
3. Run: `python _tools/cex_score.py --structural {output_file}`
4. Commit: `git add {file} && git commit -m "[TEST] T06 full workflow"`
5. Signal: `python -c "from _tools.signal_writer import write_signal; write_signal('n03', 'complete', 9.0)"`

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_orchestration_default]] | related | 0.32 |
| [[bld_architecture_workflow]] | related | 0.29 |
| [[p01_kc_workflow]] | related | 0.28 |
| [[p12_wf_auto_ship]] | related | 0.27 |
| [[p11_qg_workflow]] | related | 0.27 |
| [[bld_collaboration_workflow]] | related | 0.27 |
| [[p11_fb_workflow_node]] | related | 0.26 |
| [[p11_fb_workflow]] | related | 0.26 |
| [[n00_workflow_manifest]] | related | 0.26 |
| [[p11_fb_visual_workflow]] | related | 0.25 |
