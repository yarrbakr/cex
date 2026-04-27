---
id: spec_v1_2_0_debt_cleanup
kind: constraint_spec
pillar: P12
title: "Spec -- v1.2.0 Debt Cleanup (8F Telemetry, Tier-3 Tools, CLI Standardization)"
version: 1.0.0
created: 2026-04-27
author: n07_orchestrator
domain: "8F telemetry, tool ergonomics, generator hygiene, repo cleanliness"
quality_target: 9.0
status: SPEC
scope: "_tools/ + boot/ + .claude/skills/ + .gitignore + 4 new tools + ~12 builder ISOs"
depends_on:
  - _docs/REFINE_V1_1_REPORT.md
  - _docs/specs/spec_autonomous_tool_wiring.md
  - CHANGELOG.md
tags:
  - spec
  - v1_2_0
  - debt_cleanup
  - 8f_telemetry
  - cli_standardization
  - tier_3_tools
tldr: "Resolve the 11 open items from REFINE_v1.1 (3 known issues + 8 backlog) plus 3 drift items found in v1.1.0 ship. Wires real F1-F8 marker chains, adds skill-fire telemetry, ships 4 Tier-3 dashboards, fixes the cex_boot_gen.py template substitution bug, standardizes CLI conventions, and cleans uncommitted local files. Output: v1.2.0 with autowire fully observable end-to-end."
density_score: 0.92
related:
  - n00_skill_manifest
  - bld_collaboration_skill
  - bld_memory_skill
  - skill_catalog_cex
  - bld_architecture_skill
  - skill-builder
  - bld_knowledge_card_procedural_memory
  - p11_qg_skill
  - skill_n05
  - procedural-memory-builder
---

# v1.2.0 Debt Cleanup -- 8F Telemetry, Tier-3 Tools, CLI Standardization

## The Problem

v1.1.0 shipped autowire with three known-good escapes documented in CHANGELOG and
eight items deferred from the REFINE_v1.1 report. None of these are blockers
on their own, but their combined effect is a system that **logs less than it
claims to enforce**.

### Pillar 1: 8F is wired but invisible

`cex_8f_enforcer.py --report` shows **0% F1-F8 compliance** because no production
code path calls `--mark Fx` during normal builds. The marker chain is ready
(verified via `--mark F1 --session test_n07`) but builders/sub-agents never
emit phase markers. Result: the canonical "follow 8F" rule cannot be measured.

### Pillar 2: Skill auto-fire is a black box

22 skills are present in `.claude/skills/` (including the 12 added by autowire).
Skills fire at the LLM layer (not the harness layer), so `hook_log.jsonl` sees
zero skill invocations. We cannot tell whether `intent_resolution.md`,
`council_on_high_score.md`, etc. actually triggered in the wild.

### Pillar 3: Tier-3 tools are paper

`spec_autonomous_tool_wiring.md` reserved 3 Tier-3 tools (`cex_runtime_health`,
`cex_doc_gen`, `cex_skill_sync`) plus a fourth (`cex_compliance_dashboard`)
flagged in N05 handoff feedback. None exist yet. Without them, an operator
must grep `hook_log.jsonl + boot_log.jsonl + 8f_state/*` manually to know
whether autowire is healthy.

### Pillar 4: Generator drift

`_tools/cex_boot_gen.py` template uses `{nuc_upper}`, `{model}`, `{meta["title"]}`
literals that never get substituted (no `.format()` or f-string call wraps the
return). Live boot scripts are correct only because they were generated before
the regression and have been hand-edited since. Regenerating today produces
broken scripts.

### Pillar 5: CLI convention is mixed

Two handoffs N07 wrote during REFINE_v1.1 had wrong CLI syntax (would have
broken N03/N05 dispatch). Cause: `cex_evolve.py` and `cex_hygiene.py` use
positional subcommands (`sweep`, `scan`); `cex_cost_tracker.py` and
`cex_8f_enforcer.py` use flags (`--aggregate-30d`, `--mark`); `cex_doctor.py`
takes neither. Authoring handoffs is a footgun.

### Pillar 6: Repo hygiene drift

`git status` at v1.1.0 ship: 6 landing PNGs, `customgpt_instructions.json`,
`docs_full_page.png`, `public_page.jpg`, `.obsidian/publish.json` uncommitted.
None of them are content the user wants in OSS. They are local generation
artifacts that should be `.gitignore`'d (or moved to a documented `_assets/`
location).

## Vision

**v1.2.0 makes autowire observable end-to-end.** Every claim the spec
makes ("F1-F8 ran", "skill fired", "all tools converge") is backed by a log
line a human or a workflow can grep. No new architecture; just instrumentation
+ ergonomics + drift cleanup.

Concretely, after v1.2.0 ships:

```
$ python _tools/cex_runtime_health.py
=== CEX Runtime Health ===
Hook layer:       7-day = 12,401 events  (PostToolUse 8.7K, PreToolUse 1.9K, ...)
Boot pipeline:    7-day = 47 resolves    (cache_hit 31, cold 16, errors 0)
8F compliance:    7-day = 89% (target 80%)  -- last 100 sessions
Skill auto-fire:  7-day = 312 invocations (intent_resolution 187, ...)
Cost tracking:    30-day = $0.42 / 14 calls / 23% reduction vs baseline

>>> All 4 telemetry layers green. <<<
```

A user can answer "is my CEX install actually doing the autowire?" in one
command. Today they cannot.

## Decisions (DPs to confirm before /grid)

These are subjective. Defaults shown; flag any you want changed.

### DP1 -- Skill auto-fire telemetry layer

**Question:** Where does skill-fire instrumentation live?

| # | Option | Cost | Fidelity |
|---|--------|------|----------|
| 1 | **Hook proxy** -- skills emit a tiny `cex_skill_log.py` call as their first action | low (touch 22 skills) | high (every fire captured) |
| 2 | **LLM-side parse** -- harness watches for "Skill" tool calls, emits log | medium (fork harness) | high (no skill changes) |
| 3 | **Best-effort grep** -- `cex_runtime_health` greps recent transcripts for skill invocations | none | low (post-hoc, lossy) |

**Recommended:** Option 1. 22 skills is bounded, the change is one line each
(`Bash` call to `cex_skill_log.py {skill_id}`), and we get a real `skill_log.jsonl`
that aligns with `hook_log.jsonl`.

### DP2 -- CLI convention

**Question:** Which form is canonical going forward?

| # | Option | Examples today | New tools follow |
|---|--------|----------------|------------------|
| 1 | **Positional subcommands** | `cex_evolve.py sweep`, `cex_hygiene.py scan` | `cex_runtime_health.py status` |
| 2 | **Flag-based** | `cex_cost_tracker.py --aggregate-30d`, `cex_8f_enforcer.py --mark F1` | `cex_runtime_health.py --status` |
| 3 | **Hybrid** -- positional for verbs, flags for options | both, contextually | per-tool judgment |

**Recommended:** Option 1 (positional subcommands). Aligns with `git`, `gh`,
`docker`. Flags become unambiguous (only options, never verbs). Forces tool
authors to think about verbs as a first-class concept.

**Migration:** add positional aliases to the flag-based tools without
breaking flags. Deprecate flags in 1.3.0, remove in 2.0.0.

### DP3 -- Tier-3 scope

**Question:** Ship all 4 Tier-3 tools in v1.2.0 or split?

| # | Option | Effort | Risk |
|---|--------|--------|------|
| 1 | **All 4 in v1.2.0** -- runtime_health + doc_gen + skill_sync + compliance_dashboard | M (3-4 hours of focused build) | low (tools are independent) |
| 2 | **Only `cex_runtime_health`** + defer the rest to v1.3.0 | S (45 min) | none (smallest viable |
| 3 | **runtime_health + skill_sync** (cross-runtime parity gain), defer doc_gen + dashboard | M (2 hours) | medium |

**Recommended:** Option 1. The 4 tools share a common base (read JSONL logs,
aggregate, print). Building them together saves duplication.

### DP4 -- 144 oversized ISOs

**Question:** What to do with the 144 ISOs over 6144B soft cap?

| # | Option | Effort | Outcome |
|---|--------|--------|---------|
| 1 | **Defer** -- mark as cosmetic (already documented in v1.0.0 caveats), no action in v1.2.0 | none | technical debt persists |
| 2 | **Calibrate cap** -- raise soft cap to 8192B in `cex_doctor.py` (matches v1.1.0 hook_cap calibration) | S (1 file) | clean WARN list, no content change |
| 3 | **Sweep** -- shrink each ISO via density pass | L (~6 hours) | every ISO under cap |

**Recommended:** Option 2. v1.1.0 already calibrated `MAX_BYTES=8192` for the
hook context. Applying the same cap to ISOs aligns the rules. Content sweep
(Option 3) is a v1.3.0 quality pass if anyone cares about strict 6144B.

### DP5 -- Drift sweep

**Question:** Local PNGs + JSONs uncommitted. Action?

| # | Option | Outcome |
|---|--------|---------|
| 1 | **`.gitignore`** -- add the 9 paths to `.gitignore` so they stop showing in `git status` | local-only artifacts stay local |
| 2 | **Commit to `_assets/`** -- move PNGs to a documented assets dir, commit | landing screenshots become part of the repo |
| 3 | **Mixed** -- gitignore `.obsidian/publish.json`, commit landing PNGs to `docs/_assets/` | reasonable middle |

**Recommended:** Option 3. Landing PNGs are useful for `docs/` references;
Obsidian state and `customgpt_instructions.json` are personal.

## Artifacts

### Wave 1 -- Telemetry (5 artifacts)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| MODIFY | `archetypes/builders/_shared/bld_orchestration.md` | builder ISO | +200B | Inject `cex_8f_enforcer --mark F1` ... `--mark F8` into canonical 8-stage flow |
| MODIFY | `_tools/cex_8f_enforcer.py` | python | +30 lines | Add `--nucleus N0X` flag (overrides env var) |
| CREATE | `_tools/cex_skill_log.py` | python | ~80 lines | Append `{ts, skill_id, session, args}` to `.cex/runtime/skill_log.jsonl` |
| MODIFY | 22 skill files in `.claude/skills/` and `.cex/skills/` | skill | +1 line each | Insert `Bash: python _tools/cex_skill_log.py {id}` as first action |
| MODIFY | `_tools/cex_8f_runner.py` (if exists) | python | +15 lines | Wrap each F-stage to call `--mark Fx` |

### Wave 2 -- Tier-3 dashboards (4 new tools)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| CREATE | `_tools/cex_runtime_health.py` | python | ~250 lines | Aggregates hook_log + boot_log + 8f_state + skill_log + cost_log into one report |
| CREATE | `_tools/cex_doc_gen.py` | python | ~180 lines | Generates per-tool README from `--help` + frontmatter; outputs `docs/CLI_REFERENCE.md` |
| CREATE | `_tools/cex_skill_sync.py` | python | ~120 lines | Mirrors `.claude/skills/` -> `.cex/skills/` for non-Claude runtimes; reports drift |
| CREATE | `_tools/cex_compliance_dashboard.py` | python | ~200 lines | Web UI (single HTML file) rolling 8F + cost + council data; opens in browser |

### Wave 3 -- Generator hygiene (1 file)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| MODIFY | `_tools/cex_boot_gen.py` | python | ~50 lines | Wrap template return in `.format(**locals)` or convert to f-string. Add unit-test asserting placeholders are substituted. |

### Wave 4 -- CLI standardization (~6 tools)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| MODIFY | `_tools/cex_cost_tracker.py` | python | +20 lines | Add positional `aggregate` / `record` / `report` subcommands (keep flags as aliases) |
| MODIFY | `_tools/cex_8f_enforcer.py` | python | +20 lines | Add positional `mark` / `report` subcommands |
| MODIFY | `_tools/cex_doctor.py` | python | +20 lines | Add positional `check` / `summary` subcommands |
| MODIFY | `_tools/cex_quota_check.py` | python | +20 lines | Add positional `check` / `cache` subcommands |
| MODIFY | `_tools/cex_preflight.py` | python | +20 lines | Add positional `stats` / `clean` / `compile` subcommands (keep flags) |
| CREATE | `_docs/CLI_CONVENTION.md` | doc | ~80 lines | Document the convention; reference in CONTRIBUTING.md |

### Wave 5 -- Drift + ISO calibration

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| MODIFY | `.gitignore` | gitignore | +5 lines | Add `.obsidian/publish.json`, `customgpt_instructions.json` |
| MOVE | 6 landing PNGs + `docs_full_page.png` + `public_page.jpg` | png | -- | Move to `docs/_assets/landing/` |
| MODIFY | `_tools/cex_doctor.py` | python | 1 constant | `MAX_ISO_BYTES = 8192` (was 6144) |
| MODIFY | `AUTONOMOUS_FLOW.md` | doc | +30 lines | Add empirical numbers from REFINE_v1.1 (1779 events / 7 min, etc.) |

### Wave 6 -- Verify + tag

| Action | Path | Notes |
|--------|------|-------|
| RUN | `python _tools/cex_doctor.py` | Must be 0 FAIL, ideally 0 WARN after ISO recalibration |
| RUN | `python _tools/cex_sanitize.py --check --scope _tools/` | 0 issues |
| RUN | `python _tools/cex_runtime_health.py` | Must show non-zero values in all 5 layers |
| RUN | `python _tools/cex_8f_enforcer.py --report` | Compliance >= 80% on last 10 sessions (smoke-test by running an actual build) |
| MODIFY | `CHANGELOG.md` | Add v1.2.0 entry |
| MODIFY | `pyproject.toml` | 1.1.0 -> 1.2.0 |
| GIT | commit + tag v1.2.0 + push to `lab` and `public` | -- |

## Wave Order + Dependencies

```
Wave 1 (telemetry)  ----+
                        |
Wave 2 (Tier-3 tools) <-+   (runtime_health needs skill_log.jsonl + 8f_state to read)
                        |
Wave 3 (generator)   ---+   (independent; can run anytime)
                        |
Wave 4 (CLI)         ---+   (depends on Wave 1 & 2 tools being complete to migrate them)
                        |
Wave 5 (drift)       ---+   (independent)
                        |
                        v
Wave 6 (verify + tag) <-+
```

**Parallelizable:** Wave 1 + Wave 3 + Wave 5 can run in parallel.
Wave 2 depends on Wave 1 (telemetry surfaces).
Wave 4 depends on Wave 1 + Wave 2 (covers the new tools too).
Wave 6 depends on all.

## Nucleus assignment

| Wave | Owner | Why |
|------|-------|-----|
| 1 | N05 (operations) | tool changes, hook plumbing, builder ISO updates |
| 2 | N03 (engineering) | new Python tools, fresh code |
| 3 | N03 (engineering) | template/generator surgery |
| 4 | N05 (operations) | tool ergonomics, migration |
| 5 | N05 (operations) | gitignore + asset moves + doctor calibration |
| 6 | N07 (this) | consolidate + tag |

## Acceptance Criteria

### Done When

- [ ] `cex_8f_enforcer.py --report` shows >= 80% compliance on last 10 builds
- [ ] `cex_runtime_health.py` exists and prints all 5 telemetry layers with non-zero values
- [ ] `cex_doc_gen.py` produces a `docs/CLI_REFERENCE.md` with all 154+ tools
- [ ] `cex_skill_sync.py` reports zero drift between `.claude/skills/` and `.cex/skills/`
- [ ] `cex_compliance_dashboard.py` opens an HTML page with at least 4 charts
- [ ] `cex_boot_gen.py --dry-run` produces output WITHOUT literal `{nuc_upper}` placeholders
- [ ] All 6 standardized tools accept BOTH positional + flag form (no breaking change)
- [ ] `_docs/CLI_CONVENTION.md` exists and is referenced from `CONTRIBUTING.md`
- [ ] Doctor: 0 FAIL, 0 WARN (after MAX_ISO_BYTES = 8192 calibration)
- [ ] Sanitize: 0 issues across all touched files
- [ ] `git status` clean (no uncommitted PNGs or JSONs)
- [ ] CHANGELOG.md has v1.2.0 entry
- [ ] Tag `v1.2.0` exists locally and on both `lab` + `public` remotes

### Not done if

- 8F compliance still <50% (means marker integration didn't reach builders)
- Skill auto-fire log exists but has 0 entries (instrumentation didn't take)
- Any new tool has no `--help` (doc_gen would fail)
- CLI standardization breaks existing handoff syntax (must be additive)

## Effort Summary

| Wave | Files touched | New code | Refactor | Est. time (focused) |
|------|---------------|----------|----------|---------------------|
| 1 | ~25 (skills + ISOs + 2 tools) | 80 LOC | +200 | 60 min |
| 2 | 4 new tools | ~750 LOC | 0 | 90 min |
| 3 | 1 (generator) | 0 | ~50 LOC | 30 min |
| 4 | ~6 (tool CLI) | ~100 LOC | +120 | 60 min |
| 5 | 9 paths + 2 files | 0 | 5 LOC | 20 min |
| 6 | CHANGELOG + pyproject + tag | -- | -- | 15 min |
| **Total** | ~46 | ~930 LOC | ~375 LOC | **~4.5 hours focused** |

## Source Trace

Items in this spec are sourced from:

1. **CHANGELOG.md "Known Issues" (v1.1.0)** -- 3 items: 8F compliance, skill telemetry, generator template
2. **REFINE_V1_1_REPORT.md "v1.2.0 Backlog" (8 items)** -- skill telemetry, --nucleus flag, AUTONOMOUS_FLOW empirical refresh, runtime_health, doc_gen, skill_sync, compliance_dashboard, CLI standardization
3. **v1.1.0 ship drift** -- 3 items found while shipping: bootstrap_check rc=1 normalization, 144 oversized ISOs, uncommitted local files

Total: **14 items** consolidated into 5 waves.

## Out of Scope (NOT in v1.2.0)

- New 8F phases or pipeline architecture changes (v2.0)
- New nuclei (N08+ verticals)
- Brand/marketing work (N06 owned, separate spec)
- Breaking CLI changes (preserve all flag forms)
- Council infrastructure changes (already shipped via composition)
- Cross-runtime hooks for Codex/Gemini/Ollama (v1.3.0 candidate)

## Rollback

Every wave is independently revertable:

| Wave | Rollback |
|------|----------|
| 1 | revert builder ISO + skill changes; `cex_8f_enforcer.py` reverts to env-var-only |
| 2 | delete the 4 new tools; nothing depends on them |
| 3 | revert single file |
| 4 | tools keep flag form; positional subcommands silently ignored if rolled back |
| 5 | restore from git; PNGs come back |
| 6 | `git tag -d v1.2.0 && git push --delete public v1.2.0` (within minutes of push) |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[n00_skill_manifest]] | upstream | 0.29 |
| [[bld_collaboration_skill]] | related | 0.29 |
| [[bld_memory_skill]] | upstream | 0.28 |
| [[skill_catalog_cex]] | upstream | 0.28 |
| [[bld_architecture_skill]] | upstream | 0.27 |
| [[skill-builder]] | upstream | 0.27 |
| [[bld_knowledge_card_procedural_memory]] | upstream | 0.25 |
| [[p11_qg_skill]] | upstream | 0.25 |
| [[skill_n05]] | upstream | 0.25 |
| [[procedural-memory-builder]] | upstream | 0.24 |
