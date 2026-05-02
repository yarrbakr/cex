---
id: skills_catalog
kind: api_reference
pillar: P04
nucleus: N03
title: "CEXAI Skills + Commands Catalog"
quality: null
density_score: null
created: "2026-05-02"
sin_lens: inventive_pride
mission: MISSION_GAPFILL_R5_R10
related:
  - skill_catalog_cex
  - p01_kc_agentskills_spec
  - n00_skill_manifest
  - spec_multi_runtime_features
  - kc_cex_distribution_model
---

# CEXAI Skills + Commands

> Skills auto-fire when their description matches the task. Slash commands
> are user-invocable. Both compose with the 8F pipeline. Skills mirror to
> `.cex/skills/` so Codex / Gemini / Ollama load them too. Every row below
> cites a real file — if a path 404s, the row is wrong, not the file.

## Slash commands (user-invocable)

23 commands. Source path = `.claude/commands/<name>.md`. Trigger: type `/<name>`.

| Name | What it does (one line) | Source | When to use |
|---|---|---|---|
| `/batch` | Run many tasks in parallel worktrees | `batch.md` | N independent intents to parallelize |
| `/build` | Build one artifact via 8F pipeline | `build.md` | Single-kind, single-artifact request |
| `/cex-doctor` | Repo health check (fast / full / audit) | `cex-doctor.md` | Diagnose drift, broken wires, dead artifacts |
| `/consolidate` | Post-dispatch: detect -> verify -> stop -> commit | `consolidate.md` | Wave or grid completed |
| `/crew` | Manage multi-role crews (list / show / run) | `crew.md` | Deliverable needs N roles with handoffs |
| `/dispatch` | Send one task to one nucleus | `dispatch.md` | Surgical single-nucleus work |
| `/evolve` | Auto-improve artifacts (agent / auto / heuristic) | `evolve.md` | Score < 9.0, want autonomous improvement |
| `/grid` | Execute a spec — dispatch nuclei autonomously | `grid.md` | Spec ready, parallel build |
| `/grid-test` | Run same mission across N runtimes sequentially | `grid-test.md` | Multi-runtime parity test |
| `/guide` | Co-pilot mode — ask user before building | `guide.md` | Subjective decisions needed |
| `/init` | First-run brand bootstrap (~2 min) | `init.md` | Fresh clone, no `brand_config.yaml` |
| `/loop` | Run a prompt on a recurring interval | `loop.md` | Polling, status checks, recurring task |
| `/mentor` | Didactic engine — teach 8F + 12P + kinds | `mentor.md` | Onboarding, conceptual Q, media |
| `/mission` | Full lifecycle: plan + guide + spec + grid + consolidate | `mission.md` | Multi-artifact end-to-end run |
| `/monitor` | Non-blocking dispatch monitoring | `monitor.md` | N07 keeps working while nuclei run |
| `/plan` | Decompose goal -> tasks, nuclei, dependencies | `plan.md` | Start of a non-trivial mission |
| `/podcast` | Voice-narrated episodes + Obsidian sync | `podcast.md` | Generate / play didactic audio |
| `/schedule` | Cron-scheduled remote agents | `schedule.md` | Recurring or deferred autonomous task |
| `/showoff` | 4-runtime grid validation in 5 waves | `showoff.md` | Demonstrate cross-runtime parity |
| `/simplify` | Review + fix changed code for reuse / quality | `simplify.md` | Post-edit cleanup |
| `/spec` | Detailed spec from plan + decisions | `spec.md` | After /plan + /guide, before /grid |
| `/status` | Full CEXAI system status | `status.md` | Quick health snapshot |
| `/validate` | Validate artifacts (single file or all) | `validate.md` | Pre-commit / post-build quality check |

## Skills (auto-fire on description match)

23 skills. Source path = `.claude/skills/<name>.md`. Auto-fires when a
phrase or event matches the skill's `description:` frontmatter. Skills
sharing a command name (`monitor`, `podcast`, `simplify`) are also
user-invocable as `/<name>`.

| Name | What it does (one line) | Source | When it fires |
|---|---|---|---|
| `auto_accept_handoff` | Mark handoffs auto-accept so nuclei use recommended defaults | `auto_accept_handoff.md` | Overnight / grid runs, no user present |
| `bootstrap_on_first_run` | Run `cex_bootstrap` if `brand_config.yaml` is missing | `bootstrap_on_first_run.md` | Fresh clone, no brand identity |
| `btw` | Capture mid-flow facts into memory / KC | `btw.md` | "/btw", "btw …", "remember this" |
| `commit` | Stage + conventional commit grouped by nucleus | `commit.md` | "commit", "/commit", "save to git" |
| `compress_on_huge_context` | Compress assembled context via `cex_compress` | `compress_on_huge_context.md` | Prompt > ~20K tokens |
| `consolidate_on_grid_complete` | Stop processes + apply scores after wave signals | `consolidate_on_grid_complete.md` | All wave nuclei signaled complete |
| `council_on_high_score` | Multi-provider council on suspiciously high score | `council_on_high_score.md` | Within-model F7 >= 9.5 (sycophancy guard) |
| `crew_on_multi_role` | Route to a composable crew instead of solo | `crew_on_multi_role.md` | "team", "crew", "multiple agents" |
| `cross_wave_cleanup` | Kill wrapper PID trees + orphans between waves | `cross_wave_cleanup.md` | Between /mission, /grid, /showoff, /batch |
| `dream` | Generate 3-5 divergent approaches before committing | `dream.md` | "dream" / ill-specified problem |
| `evolve_on_low_quality` | Suggest `cex_evolve` when artifact < 8.0 | `evolve_on_low_quality.md` | F7 score < 8.0 floor |
| `gdp_on_subjective` | Invoke `/guide` for subjective decisions | `gdp_on_subjective.md` | Tone / audience / style call |
| `intent_resolution` | Resolve input -> `{kind, pillar, nucleus, verb}` tuple | `intent_resolution.md` | Always — before any 8F |
| `mission_on_multi_artifact` | Promote `/build` to `/mission` | `mission_on_multi_artifact.md` | Plan needs >= 3 artifacts |
| `monitor` | Bash while-loop streams nucleus events | `monitor.md` | After dispatch — non-blocking |
| `new_nucleus_bootstrap` | Scaffold N08+ rule, agent card, boots, perms | `new_nucleus_bootstrap.md` | Adding a new nucleus / vertical |
| `podcast` | Voice-narrated episodes synced to Obsidian | `podcast.md` | User runs `/podcast` subcommands |
| `preflight_external_context` | Pre-compile MCP context for kinds that require it | `preflight_external_context.md` | `requires_external_context: true` in `kinds_meta.json` |
| `quota_aware_dispatch` | Probe Claude / Gemini / Codex / Ollama quotas | `quota_aware_dispatch.md` | Before any grid dispatch |
| `shared_file_proposal` | Use `.proposal` files instead of direct edits | `shared_file_proposal.md` | Concurrent edits to `CLAUDE.md`, `kinds_meta.json` |
| `simplify` | Review + fix changed code for quality | `simplify.md` | "simplify", "/simplify", "clean up" |
| `taxonomy_check_before_new_kind` | Run the 5-question composability test | `taxonomy_check_before_new_kind.md` | Anyone proposes a new kind |
| `verify` | (stub — file exists but unhydrated) | `verify.md` | NOT yet wired; BORIS_MERGE Wave D |

### N07 nucleus-scoped sub-skills

3 skills scoped to N07 only. Path = `.claude/skills/n07/<name>.md`.

| Name | What it does | Source |
|---|---|---|
| `consolidate` | Resource manager: processes + GPU + signals + verify | `consolidate.md` |
| `dispatch_monitor` | Non-blocking monitor — interleave checks with backlog | `dispatch_monitor.md` |
| `mentor_engine` | Orchestration logic for the `/mentor` engine | `mentor_engine.md` |

## Cross-runtime mirroring

`.claude/skills/` is the source of truth (Claude Code). `.cex/skills/`
is the mirror loaded by Codex, Gemini, and Ollama; `.cex/skills/index.json`
indexes it. Add a new skill = add its mirror, or it will not fire on
non-Claude runtimes. Slash commands are Claude-only and do not mirror.

## How to add a new one

- **Command**: create `.claude/commands/<name>.md` with `description:`
  frontmatter + body. Restart Claude Code to load it.
- **Skill**: create `.claude/skills/<name>.md` with `description:` (the
  auto-fire trigger — write it as *when to fire*, not *what it does*) +
  body. Mirror to `.cex/skills/` and update `index.json`.
- **Validate**: `python _tools/cex_doctor.py check` confirms wiring;
  add a row here so adopters discover it.

## Related Artifacts

| Artifact | Relationship | Score |
|---|---|---|
| [[skill_catalog_cex]] | sibling long-form catalog | 0.62 |
| [[p01_kc_agentskills_spec]] | skills protocol KC | 0.55 |
| [[n00_skill_manifest]] | manifest schema | 0.50 |
| [[spec_multi_runtime_features]] | cross-runtime constraints | 0.45 |
| [[kc_cex_distribution_model]] | OSS surface | 0.35 |
