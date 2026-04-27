---
id: audit_cli_principles_v1
kind: context_doc
pillar: P12
title: "Audit -- CEX vs CLI-Is-All-Agents-Need (Part 2) Principles"
version: 1.0.0
created: 2026-04-27
author: n07_orchestrator
domain: "audit, agent-CLI ergonomics"
status: ACTIVE
tags:
  - audit
  - cli
  - agent_io
  - reference
tldr: "Audit of all CEX 164 tools against the 7 agent-CLI principles in the source article. v1.3.0 fixes 7 gaps via cex_agent_io.py helper applied to 10 critical tools. Remaining 154 migrate organically as touched."
density_score: 0.90
related:
  - bld_collaboration_cli_tool
  - bld_knowledge_card_cli_tool
  - kc_pillar_brief_p04_tools_en
  - p04_cli_{{TOOL_SLUG}}
  - cli-tool-builder
  - p01_kc_cli_tool
  - p01_kc_agent
  - boot_config_n05
  - agent-builder
  - p10_lr_cli_tool_builder
---

# Audit -- CEX vs Agent-CLI Principles

Source: [CLI is All Agents Need -- Part 2: Misconceptions, Patterns, and Open Questions](https://www.reddit.com/r/LocalLLaMA/comments/1rso48p/cli_is_all_agents_need_part_2_misconceptions/) (LocalLLaMA, 2026)

The article distills lessons from the author's experience as a backend lead at Manus, building agent harnesses around CLI tools. The audit below maps every principle to CEX state at v1.2.0 ship and the v1.3.0 fix.

## 1. Article Principles (8 sections)

| # | Principle | Article quote |
|---|-----------|---------------|
| 1 | CLI != real shell | "CLI is an **interface protocol**: text command in -> text result out." |
| 2.1a | Unix-style help | "`tool --help` -> top commands; `tool <command> --help` -> specific params" |
| 2.1b | Tips Thinking | "Every response -- especially errors -- should include guidance that reduces unnecessary exploration." |
| 2.2 | Safe CLI design | Dry-run + push approval + 2FA. "The agent confirms with `--confirm`." |
| 2.3 | Large output -> file | "When results are large, tools should write the bulk to a file and return a short summary with a reference." |
| 2.4 | Schema design | "auto-generated from `--help`, function signature as constraint" |
| 2.5 | **stdin separation** | "Double-escaping is the biggest engineering tax of the CLI approach... Content only needs one layer of escaping (JSON). This eliminated ~90% of our escaping issues." |
| 3.1 | Output truncation | "200 lines or 50KB ... Truncate to first 200 lines (rune-safe, no broken UTF-8) ... Write the full output to a temp file" |
| 3.2 | Never drop stderr | "Always attach stderr on failure." |
| 3.3 | Output cleaning | "ANSI escape codes -> strip at the framework level. Interactive programs -> require `--batch` / `--json` / `--no-interactive` modes. **sed is a trap**." |
| 3.4 | Exit code + duration | "After seeing `[exit:N \| Xms]` dozens of times in a conversation, the agent internalizes the pattern" |
| 4 | Security model | "Define the agent's autonomy boundary ... You're not hoping the agent won't make mistakes. You're **designing a boundary**." |
| 5.1 | CLI = capability boundary | "the set of CLI commands you expose **defines the agent's action space**" |
| 5.2 | Desire path design | "Pave where people actually walk, not where you think they should walk." |

## 2. CEX Audit Matrix (v1.2.0 baseline)

| # | Principle | v1.2.0 state | Gap | Severity |
|---|-----------|--------------|-----|----------|
| 1 | CLI vs shell | All 164 tools are real CLIs (multi-runtime requirement: Claude/Codex/Gemini/Ollama). | n/a -- by design | n/a |
| 2.1a | Help discovery | 160/164 tools have `--help`. v1.2.0 added positional verbs. | Per-verb help missing (`tool verb --help` shows top-level only) | **G4 medium** |
| 2.1b | Tips Thinking errors | argparse defaults inconsistent | Sweep needed | **G5 medium** |
| 2.2 | Safe CLI | `cex_evolve.py --dry-run`, `cex_skill_sync.py --dry-run`. GDP for human authorization. | Some destructive tools lack dry-run (`dispatch.sh stop --all` is documented as DANGEROUS) | low |
| 2.3 | Large output -> file | 5/164 tools truncate (cex_8f_runner, cex_agentic_nucleus, cex_crew_runner, cex_forge, cex_iso_migrate). | Most don't | **G6 medium** |
| 2.4 | Schema | argparse provides `--help`. Validation messages vary. | Acceptable | n/a |
| 2.5 | **stdin separation** | 4/164 tools accept stdin (cex_batch, cex_hooks_native, cex_social_publisher, cex_token_budget) | Dispatch hot path lacks it | **G3 high** |
| 3.1 | Truncation | 5/164. cex_doctor dumps 301 PASS lines unconditionally. | 200/50KB policy missing | **G6 medium** |
| 3.2 | stderr separation | `_run()` in cex_hooks_native blends `stdout + stderr` | No `--- stderr ---` marker | **G1 high** |
| 3.3 | ANSI stripping | 0/164 tools strip ANSI before agent reads | Low impact (most tools print plain) | **G7 low** |
| 3.4 | `[exit:N \| Xms]` metadata | 0/164 tools emit it | Largest UX miss | **G2 high** |
| 4 | Security boundary | Per-nucleus permissions in `.claude/nucleus-settings/n0X.json`. GDP locks subjective decisions. | Aligned | n/a |
| 5.1 | Capability boundary | 164 typed tools = action space. CLI_REFERENCE.md auto-generated. | Aligned (v1.2.0) | n/a |
| 5.2 | Desire-path methodology | REFINE_v1.1 caught CLI inconsistency that broke 2 dispatches -> v1.2.0 standardization. | Aligned | n/a |

## 3. v1.3.0 Resolution

7 gaps -> shared `_tools/cex_agent_io.py` helper + opt-in adoption:

| Gap | Fix mechanism | Tools touched |
|-----|---------------|---------------|
| G1 stderr | `_run()` returns `stdout + '--- stderr ---' + stderr` on non-zero rc | 1 (`cex_hooks_native.py`) |
| G2 exit metadata | `agent_print()` + `wrap_main()` helper. `--agent-io` flag opt-in. | 5 (doctor + 4 v1.2.0 tools) |
| G3 stdin separation | `read_content()` helper supports `--stdin` flag, `-` literal, `@file` prefix | 2 (skill_log, handoff_composer) -- 4 -> 6 |
| G4 per-verb help | `maybe_print_verb_help()` resolver + `VERB_HELP` dict per tool | 9 (5 v1.2.0-standardized + 4 NEW) -- 22 verb endpoints |
| G5 Tips Thinking | `error_with_tip()` helper documented; sweep deferred | 0 (helper available, opt-in) |
| G6 truncation | `truncate_or_file()` (200/51200 default) + `wrap_main` | 5 (via wrap_main on agent-io flag) |
| G7 ANSI stripping | `strip_ansi()` invoked by `agent_print()` | 5 (transitive via wrap_main) |

Of 164 tools, **10 migrated** (the high-traffic dispatch + diagnostic surface). Remaining 154 migrate organically when next touched. Authoring contract for new tools: import `cex_agent_io`, use `wrap_main` and `read_content`.

## 4. What's NOT in scope

- The remaining 154 tools (organic adoption)
- PowerShell boot scripts (different output context)
- `dispatch.sh` shell wrapper (already short, no large output)
- ANSI in CI logs (CI strips its own)
- Article Sec 2.2's "push approval" pattern (CEX uses GDP at the LLM layer; equivalent semantics)

## 5. Verification

```bash
# Helper smoke
python -c "from cex_agent_io import agent_print, truncate_or_file, read_content, strip_ansi, wrap_main, maybe_print_verb_help; print('imports OK')"

# Doctor agent-io: truncates 326 lines, emits [exit:N | Xms]
python _tools/cex_doctor.py summary | tail -5

# stdin separation (no shell escape needed for special chars)
echo 'task with "quotes" and `backticks`' | \
  python _tools/cex_handoff_composer.py --stdin --nucleus n03 --discover-only --json | head

# Per-verb help (22 endpoints)
python _tools/cex_skill_sync.py apply --help

# Stderr separator (provoke a failure to see the marker)
python _tools/cex_hooks_native.py session-start  # 1+ steps log degraded:true with --- stderr --- in combined output
```

## 6. Compounding effect

REFINE_v1.1 reported 1779 PostToolUse fan-out events in 7 minutes (a 50x amplification of human actions). Even small per-call ergonomics improvements compound across that volume:

- `[exit:N | Xms]` saves an agent ~1 LLM round per tool call (no need to re-prompt for status)
- `--- stderr ---` saves the 10-retry stderr-suppression pattern documented in the article
- `--stdin` eliminates ~90% of escape errors (article's claim, validated in their production)
- 200-line truncation saves token budget on long-output diagnostics

Net: v1.3.0 is a small commit-count change but a high-leverage UX upgrade.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_cli_tool]] | related | 0.34 |
| [[bld_knowledge_card_cli_tool]] | upstream | 0.32 |
| [[kc_pillar_brief_p04_tools_en]] | upstream | 0.25 |
| [[p04_cli_{{TOOL_SLUG}}]] | upstream | 0.25 |
| [[cli-tool-builder]] | upstream | 0.24 |
| [[p01_kc_cli_tool]] | upstream | 0.23 |
| [[p01_kc_agent]] | upstream | 0.22 |
| [[boot_config_n05]] | upstream | 0.21 |
| [[agent-builder]] | upstream | 0.20 |
| [[p10_lr_cli_tool_builder]] | upstream | 0.20 |
