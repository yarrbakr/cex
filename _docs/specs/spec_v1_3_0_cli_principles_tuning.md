---
id: spec_v1_3_0_cli_principles_tuning
kind: constraint_spec
pillar: P12
title: "Spec -- v1.3.0 CLI Principles Tuning (Agent-IO Helper, Per-Verb Help, Stdin Separation)"
version: 1.0.0
created: 2026-04-27
author: n07_orchestrator
domain: "agent-CLI ergonomics, output protocol, stdin separation"
quality_target: 9.0
status: SHIPPED
scope: "_tools/cex_agent_io.py (NEW) + 10 tools migrated + 9 verb-help maps + _docs/audit_cli_principles_v1.md"
depends_on:
  - https://www.reddit.com/r/LocalLLaMA/comments/1rso48p/cli_is_all_agents_need_part_2_misconceptions/
  - _docs/specs/spec_v1_2_0_debt_cleanup.md
  - _docs/CLI_CONVENTION.md
tags:
  - spec
  - v1_3_0
  - agent_io
  - cli_principles
  - stdin_separation
  - exit_metadata
tldr: "Aligns CEX tool output with the 7 agent-CLI principles from the source article. Adds shared cex_agent_io.py helper providing [exit:N | Xms] metadata, '--- stderr ---' separator, 200-line/50KB truncation with file fallback, ANSI stripping, stdin separation (avoids JSON+shell escape hell), Tips Thinking errors, and per-verb --help. Migrates 10 critical tools opt-in. All additive; legacy callers unchanged."
density_score: 0.92
related:
  - bld_knowledge_card_cli_tool
  - p07_se_ops_n05
  - p04_ce_n03
  - bld_tools_default
  - p06_ar_infra_apis
  - skill_catalog_cex
  - spec_cex_architecture_review
  - cex_doctor_command
  - p11_tools_revision_loop_policy
  - spec_llm_assessment_fixes
---

# v1.3.0 CLI Principles Tuning

## The Problem

A REFINE_v1.1 audit against the article *"CLI is All Agents Need -- Part 2: Misconceptions"* identified 7 gaps in CEX tool output:

| # | Article principle | CEX state |
|---|-------------------|-----------|
| G1 | Sec 3.2 "Always attach stderr on failure" | `_run()` blends stdout+stderr (no separator) |
| G2 | Sec 3.4 `[exit:N \| Xms]` metadata tail | 0/164 tools emit it |
| G3 | Sec 2.5 stdin separation for content | 4/164 tools accept stdin |
| G4 | Sec 2.1 per-verb `--help` | 0/164 tools support `tool verb --help` |
| G5 | Sec 2.1 Tips Thinking errors | inconsistent |
| G6 | Sec 3.1 truncation (200 lines / 50KB) | 5/164 tools truncate |
| G7 | Sec 3.3 ANSI stripping | 0/164 tools strip |

The article's claim worth quoting: stdin separation alone *"eliminated ~90% of our escaping issues"*. CEX has 1779 fan-out events per 7-min N07 session (per REFINE_v1.1) — even small per-call ergonomics improvements compound.

## Vision

**One shared helper, opt-in adoption, zero breakage.** The 10 highest-traffic tools migrate now; the rest migrate organically as they're touched. New tools authored against the helper from day one.

After v1.3.0:

```bash
$ python _tools/cex_doctor.py summary
[first 200 lines of doctor output]

--- output truncated (326 lines, 24.0KB) ---
Full output: .cex/runtime/tmp_output/doctor-abc123.txt
Explore:     cat ".cex/runtime/tmp_output/doctor-abc123.txt" | grep <pattern>
             tail -n 100 ".cex/runtime/tmp_output/doctor-abc123.txt"
[exit:0 | 9459ms]
```

```bash
$ echo 'task with "quotes" and `backticks`' | python _tools/cex_handoff_composer.py --stdin --nucleus n03
# JSON+shell escape hell avoided -- content reaches the tool with one layer of escaping (JSON only)
```

```bash
$ python _tools/cex_skill_sync.py apply --help
=== apply ===
Mirror .claude/skills/ -> .cex/skills/ (one-way; .claude is canonical).
Use --dry-run to preview. Adds missing files, updates differing files,
removes orphans in .cex/skills/. rc=0 on success, 2 on file error.

For full options: tool --help
```

## Decisions (locked at recommendations -- AFK mode)

User said "run autonomous with fallback decision while AFK". All 5 DPs locked at LLM-optimal defaults sourced from the article (proven in production).

| DP | Choice | Source |
|----|--------|--------|
| 1 exit metadata format | `[exit:N \| Xms]` | Article Sec 3.4 verbatim |
| 2 stderr marker | `--- stderr ---` | Greppable; symmetric with `--- output truncated ---` |
| 3 per-verb help strategy | light custom resolver | Avoids argparse subparsers refactor on 9 tools |
| 4 truncation thresholds | 200 lines / 50 KiB | Article Sec 3.1 verbatim |
| 5 migration scope | critical 10/164 + helper | Avoids touching 154 tools atomically |

Manifest: `.cex/runtime/decisions/decision_manifest_v1_3_0.yaml`

## Artifacts

### Wave 1: Shared helper (1 file)

| Action | Path | Notes |
|--------|------|-------|
| CREATE | `_tools/cex_agent_io.py` (~260 LOC) | 7 helpers: `agent_print`, `truncate_or_file`, `read_content`, `strip_ansi`, `error_with_tip`, `wrap_main`, `maybe_print_verb_help` |

### Wave 2: Migrate 10 critical tools

| Tool | Gap fixed | Mechanism |
|------|-----------|-----------|
| `cex_hooks_native.py` | G1 | `_run()` returns stderr separated by `--- stderr ---` on failure |
| `cex_skill_log.py` | G3 | `--stdin` flag + `@file` resolution for `--note` |
| `cex_handoff_composer.py` | G3 | `--stdin` flag + `@file` for `--task` (the dispatch escape-hell hot path) |
| `cex_doctor.py` | G2+G6 | `--agent-io` flag captures output, truncates, appends `[exit:N \| Xms]`. `summary` verb auto-applies. |
| `cex_runtime_health.py` | G2 | `wrap_main(label="runtime_health")` |
| `cex_doc_gen.py` | G2 | `wrap_main(label="doc_gen")` |
| `cex_skill_sync.py` | G2 | `wrap_main(label="skill_sync")` |
| `cex_compliance_dashboard.py` | G2 | `wrap_main(label="compliance_dashboard")` |

### Wave 3: Per-verb help (G4)

9 tools get a `VERB_HELP` dict + early `maybe_print_verb_help()` call. 22 verb endpoints, all `tool <verb> --help` now print verb-specific guidance.

| Tool | Verbs covered |
|------|---------------|
| cex_doctor | check, summary, fix |
| cex_8f_enforcer | mark, check, report, watch, parse |
| cex_cost_tracker | aggregate, record, report, session, mission |
| cex_quota_check | check, cache, report |
| cex_preflight | stats, clean, compile, phase0 |
| cex_skill_sync | status, apply, diff |
| cex_runtime_health | status, json, watch |
| cex_doc_gen | generate, scan, check |
| cex_compliance_dashboard | build, open, stdout |

### Wave 4: Docs + tag

| Action | Path |
|--------|------|
| CREATE | `_docs/audit_cli_principles_v1.md` (the audit findings) |
| MODIFY | `CHANGELOG.md` (v1.3.0 entry) |
| MODIFY | `pyproject.toml` (1.2.0 -> 1.3.0) |
| MODIFY | `_docs/CLI_CONVENTION.md` (cross-link to agent-io helper) |
| TAG | `v1.3.0` -- push to lab + public |

## Acceptance Criteria

### Done When

- [x] `cex_agent_io.py` exists with 7 helpers, all unit-smoked
- [x] `cex_doctor.py summary` truncates 326-line output, prints `[exit:0 | XXXms]`
- [x] `_run()` in hooks_native separates stderr with `--- stderr ---` on failure
- [x] `cex_handoff_composer.py --stdin` accepts content with quotes/backticks
- [x] All 22 `tool verb --help` endpoints print verb-specific text
- [x] Doctor: 0 FAIL maintained
- [x] Sanitize: 0 ASCII issues
- [x] CHANGELOG.md has v1.3.0 entry
- [x] Tag v1.3.0 pushed to lab + public

### Not done if

- Any legacy invocation breaks (`python _tools/cex_doctor.py` without flags MUST behave identically to v1.2.0)
- Helper introduces non-ASCII bytes
- New tools (4 from v1.2.0 + skill_log) don't expose --agent-io

## Out of Scope (deferred to v1.4.0)

- Migrating the remaining 154 tools (organic adoption as they're touched)
- ANSI stripping in non-CLI surfaces (PowerShell boots, hooks)
- Auto-routing dispatch handoffs to use `--stdin` for task content
- Tips Thinking sweep on argparse.error() default messages

## Rollback

Every change is additive. Disabling agent-IO globally:
```bash
git revert <v1.3.0 commit>   # full rollback
```
Or per-tool: callers stop passing `--agent-io` / stop using `summary` verb. Legacy paths continue working.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_knowledge_card_cli_tool]] | upstream | 0.25 |
| [[p07_se_ops_n05]] | upstream | 0.22 |
| [[p04_ce_n03]] | upstream | 0.21 |
| [[bld_tools_default]] | upstream | 0.20 |
| [[p06_ar_infra_apis]] | upstream | 0.20 |
| [[skill_catalog_cex]] | upstream | 0.20 |
| [[spec_cex_architecture_review]] | upstream | 0.19 |
| [[cex_doctor_command]] | upstream | 0.19 |
| [[p11_tools_revision_loop_policy]] | upstream | 0.18 |
| [[spec_llm_assessment_fixes]] | sibling | 0.18 |
