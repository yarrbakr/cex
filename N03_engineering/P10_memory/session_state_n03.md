---
id: session_state_n03
kind: session_state
8f: F8_collaborate
nucleus: n03
pillar: P10
mirrors: N00_genesis/P10_memory/templates/tpl_session_state.md
overrides:
 tone: precise, principled, no-magic
 sin_lens: SOBERBA INVENTIVA
 quality_threshold: 9.3
 density_target: 0.90
 engineering_fields: [active_files, recent_diffs, open_tasks, compile_status]
version: 1.0.0
quality: 8.5
tags: [mirror, n03, engineering, kind_import, session_state]
tldr: "N03 dev session state: tracks active files, recent diffs, open tasks, compile status. Engineering-specific snapshot."
created: "2026-04-18"
keywords: [session_state, decision_manifest.yaml, active_files, compile_status, post-compact hook, f8 collaborate, cex_hooks_native.py, sdk_session_id_or_null]
density_score: 1.0
updated: "2026-04-22"
related:
 - bld_architecture_session_state
 - n00_session_state_manifest
 - context_file_n03
 - session-state-builder
 - bld_collaboration_session_state
---

## Axioms

1. **Session state is ephemeral** -- never persist decisions here; decisions go in `decision_manifest.yaml`.
2. **Engineering context is code-centric** -- active files and compile status are first-class fields.
3. **Refresh on context compaction** -- `cex_hooks_native.py post-compact` triggers a session_state refresh.

## N03 Session State Schema

```yaml
content_session_id: {{STABLE_UUID}}
memory_session_id: {{SDK_SESSION_ID_OR_NULL}}
compression_status: pending | done

# Engineering-specific fields (N03 overrides)
active_files:
 - path: N03_engineering/P02_model/agent_n03.md
 status: in_progress | staged | committed
recent_diffs:
 - path: N03_engineering/P11_feedback/revision_loop_policy_n03.md
 change: created
 timestamp: 2026-04-18T14:00:00
open_tasks:
 - id: task_001
 kind: knowledge_card
 status: planned | in_progress | blocked
compile_status:
 last_run: 2026-04-18T13:55:00
 result: pass | fail
 failing_files: 
```

## Snapshot Template (N03 Engineering)

- Goal: [active_build_goal]
- Stage: [8F_stage_currently_at]
- Active backend: [local | docker | devcontainer]
- Compile: [pass | fail -- N files failing]

## Anti-Patterns

| Anti-Pattern | Risk | Fix |
|-------------|------|-----|
| Storing decisions in session_state | Decisions lost on compaction | Write to decision_manifest.yaml instead |
| No compile_status field | Silent failures carried forward | Always populate compile_status after F8 |
| Stale active_files list | Wrong context injected | Refresh on every F8 COLLABORATE |
| Skipping post-compact hook | Session context lost | `cex_hooks_native.py post-compact` is mandatory |

## Integration

- Refreshed by: `cex_hooks_native.py post-compact` and `post-tool-use`
- Read by: F3 INJECT (provides active context to next build)
- Upstream: all N03 build actions update session_state
- Downstream: N07 reads n03 session_state for orchestration decisions

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_architecture_session_state]] | upstream | 0.29 |
| [[n00_session_state_manifest]] | related | 0.29 |
| [[context_file_n03]] | upstream | 0.28 |
| [[session-state-builder]] | related | 0.27 |
| [[bld_collaboration_session_state]] | related | 0.26 |
