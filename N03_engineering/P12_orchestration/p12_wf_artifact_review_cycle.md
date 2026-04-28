---
id: p12_wf_artifact_review_cycle
kind: workflow
8f: F8_collaborate
pillar: P12
nucleus: n03
version: "1.0.0"
created: "2026-04-28"
updated: "2026-04-28"
author: n03_engineering
title: "Workflow: Artifact Review Cycle"
steps_count: 8
execution: stateful_sequential
agent_groups: [n03_engineering, n05_operations]
timeout: 3600
retry_policy: per_step
depends_on: []
signals: [submitted, gate_pass, peer_assigned, peer_pass, approved, published, indexed, complete]
domain: artifact_review
subdomain: peer_review_cycle
quality: null
tags: [workflow, review_cycle, peer_review, state_machine, P12, N03, gating]
tldr: "8-step author -> automated_gate -> peer_reviewer -> publish review cycle with explicit state machine, role assignments, per-step timeouts, error paths, and bounded revision loop."
keywords: [artifact review cycle, peer review workflow, state machine, structural score gate, scoring rubric peer review, knowledge index update, review feedback loop]
density_score: null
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
# Workflow: Artifact Review Cycle
> Eight steps move an artifact from author commit to published index entry. The state machine is explicit: every state has at most one predecessor and lists every legal exit. The revision loop is bounded -- after two rejected rounds the artifact escalates out of the cycle, never silently re-loops.
## Roles
| Role | Who | Permissions |
|------|-----|-------------|
| author | nucleus that produced the artifact | write to source path, read all |
| automated_gate | tool council (no LLM) | run cex_doctor, cex_score, cex_compile; emit verdict |
| peer_reviewer | a different nucleus than the author (cross-nucleus) | read artifact, run scoring_rubric, emit signed verdict |
| system | runtime (signal_writer, indexer) | write signals, update knowledge_index |
The peer_reviewer must be a different nucleus from author. N07 selects the reviewer based on `target_kind` and historical reviewer load.
## State Machine
```text
[draft]
   |  author commits with [BUILD] prefix
   v
[submitted] ----timeout 5min--> [stuck_submitted] (oncall page)
   |  gate runs cex_doctor + cex_score
   |  pass (>= 8.0)        fail (< 8.0)
   |--> [gate_pass]       --> [auto_rejected] -- feedback --> back to [draft]
                              (max 2 rounds; on round 3 -> [escalated])
[gate_pass]
   |  N07 assigns peer_reviewer (cross-nucleus)
   v
[peer_assigned] ----timeout 24h--> [stuck_peer] (re-assign)
   |  peer runs scoring_rubric
   |  pass (>= 8.0)        fail (< 8.0)
   |--> [peer_pass]       --> [peer_rejected] -- feedback --> back to [draft]
                              (max 2 rounds; on round 3 -> [escalated])
[peer_pass]
   |  approve + compile + publish
   v
[approved] -> [published] -> [indexed] -> [complete]
                                              \--> signal "review_cycle_complete"
[escalated] -> human_review (out of automation; resumes by manual transition)
```
States `submitted`, `peer_assigned`, `published`, `indexed` emit signals. States `auto_rejected`, `peer_rejected`, `escalated` emit feedback artifacts to author.
## Steps
| # | Step | Trigger | Action | Output | Error Handling | Timeout |
|---|------|---------|--------|--------|----------------|---------|
| 1 | submit | author commit message starts with `[BUILD]` | runtime emits `submitted` signal | signal `.cex/runtime/signals/review_submit_{id}.json` | If commit prefix missing, no-op (not all commits enter review) | 60s |
| 2 | automated_gate | `submitted` signal | run `python _tools/cex_doctor.py {path}` and `python _tools/cex_score.py --structural {path}` | verdict `pass` or `fail` with details | Tool failure = `fail_soft`; retry once | 300s |
| 3 | auto_reject | gate verdict `fail` | write `feedback_auto_{id}.md` with score breakdown to author's nucleus inbox | feedback artifact + `auto_rejected` signal | round counter increments | 30s |
| 4 | peer_assign | gate verdict `pass` | N07 picks reviewer nucleus (different from author); writes handoff | handoff in `.cex/runtime/handoffs/peer_{id}.md` + `peer_assigned` signal | If no eligible reviewer, escalate immediately | 120s |
| 5 | peer_review | `peer_assigned` signal | reviewer loads `scoring_rubric` + runs evaluation; emits signed verdict (>= 8.0 = pass) | review report at `N0X/P11_feedback/review_{id}.md` + `peer_pass` or `peer_rejected` | Timeout 24h -> re-assign once | 24h |
| 6 | peer_reject | reviewer verdict `fail` | write `feedback_peer_{id}.md` with rubric breakdown to author | feedback artifact + `peer_rejected` signal | round counter increments | 30s |
| 7 | publish | reviewer verdict `pass` | run `python _tools/cex_compile.py {path}` and update artifact's quality field with peer score | compiled `.yaml` + frontmatter quality update + `approved` -> `published` | Compile failure -> `fail_hard`; halt | 120s |
| 8 | post_publish | `published` signal | run `python _tools/cex_index.py --update {path}` and emit final `complete` signal | index updated + `indexed` -> `complete` signal | Indexer failure non-fatal; emit warning, retry next nightly | 180s |
## Revision Loop Policy
- `round` counter starts at 1 on first `submitted`.
- Increment on every `auto_rejected` or `peer_rejected`.
- On `round == 3` immediately transition to `[escalated]`. No further automated rounds.
- Counter resets only when N07 explicitly issues a `reset_review_id` signal (manual override after escalation resolution).
## Tool Wiring
| Tool | Step | Purpose | Verified path |
|------|------|---------|---------------|
| `_tools/cex_doctor.py` | 2 | Health checks (frontmatter, density, wikilinks) | confirmed exists 2026-04-28 |
| `_tools/cex_score.py` | 2 | Structural score 0-10 | confirmed exists 2026-04-28 |
| `_tools/cex_compile.py` | 7 | `.md` -> `.yaml` compilation | confirmed exists 2026-04-28 |
| `_tools/cex_index.py` | 8 | Knowledge index update | confirmed exists 2026-04-28 |
| `_tools/signal_writer.py` | 1, 3, 4, 6, 8 | Emit signals | confirmed exists 2026-04-28 |
## Self-Validation
- Every state has at least one outbound transition. No orphan states.
- Every error path either retries (bounded) or escalates -- nothing silently loops.
- Roles are disjoint: peer_reviewer is required to be a different nucleus from author; N07 enforces.
- Round counter prevents infinite revision loops.
- Two states (`stuck_submitted`, `stuck_peer`) explicitly handle workflow inactivity instead of letting items stall silently.
## Anti-Patterns
| Anti-Pattern | Risk | Fix |
|--------------|------|-----|
| Self-review (author = peer_reviewer) | Score inflation | Hard rule: cross-nucleus enforced at peer_assign |
| Unbounded revision rounds | Forever-stuck artifacts | Round counter caps at 2; round 3 escalates |
| Skipping peer review when score >= 9.5 | Loses cross-nucleus calibration | Peer review mandatory; high score does NOT bypass |
| Updating quality before peer pass | Author can publish self-scored work | quality field updated only at Step 7 from peer score |
| Indexer failure halting publish | Single point of failure | Indexer failure is non-fatal; nightly retry |
## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_orchestration_default]] | upstream | 0.34 |
| [[bld_architecture_workflow]] | sibling | 0.30 |
| [[p01_kc_workflow]] | upstream | 0.28 |
| [[p12_wf_auto_ship]] | sibling | 0.27 |
| [[p11_qg_workflow]] | downstream | 0.27 |
| [[bld_collaboration_workflow]] | related | 0.27 |
| [[p11_fb_workflow_node]] | related | 0.26 |
| [[p11_fb_workflow]] | related | 0.26 |
| [[n00_workflow_manifest]] | upstream | 0.26 |
| [[p11_fb_visual_workflow]] | related | 0.25 |
