---
id: ctx_whitepaper_claude_cli_infra
kind: context_doc
pillar: P08
title: "Whitepaper Annex E: Claude CLI as Orchestration Infrastructure"
version: 1.0.0
quality: null
created: 2026-04-29
updated: 2026-04-29
author: n03_engineering
domain: cex_architecture
tags: [whitepaper, annex, claude-cli, mission, orchestration, multi-runtime]
tldr: "Why Claude Code CLI works as CEXAI's orchestration backbone. Walk through what /mission actually does, step by runnable step. Show how the same orchestration runs on Codex/Gemini/Ollama with zero code changes."
related:
  - ctx_whitepaper_technical_deepdive
  - kc_whitepaper_practical_solutions
  - p01_kc_orchestration_best_practices
  - rule_n07_orchestrator
  - skill_guided_decisions
  - p12_sc_admin_orchestrator
---
# Annex E: Claude CLI as Orchestration Infrastructure

> **Companion to `docs/WHITEPAPER.md`.** CEXAI does not invent an orchestration
> framework -- it reuses Claude Code CLI as the runtime and treats `.claude/`
> as the configuration surface. This annex documents why the CLI fits, walks
> the `/mission` pipeline end-to-end, and shows the same orchestration running
> on Codex / Gemini / Ollama.

## E.1 Why Claude Code CLI

CEXAI's orchestrator (N07) is a CLI session with rules, agents, and skills
loaded from disk. The CLI provides six properties an orchestrator needs, none
of which had to be built:

| CLI capability | CEXAI feature it powers | Concrete count |
|----------------|-------------------------|----------------|
| Sub-agent spawning | Per-kind builder agents | 302 in `.claude/agents/` |
| Rule injection | Auto-loaded behavioral contracts | 12 in `.claude/rules/` |
| Slash commands | Skill library entry points | 22 in `.claude/commands/` |
| Skills | Lazy-loaded behavior modules | 22 in `.claude/skills/` |
| Tool use (Bash, Read, Write, Edit, Glob, Grep) | Full filesystem + 156 `cex_*.py` tools | -- |
| 1M-token context (Opus) | Entire nucleus directory scannable per turn | 229 artifacts in N03 alone |
| Worktree isolation | Parallel grid builds without git conflicts | up to 6 nuclei in parallel |

The infrastructure is not a custom server. It is a CLI plus a directory
convention. CEXAI is configuration over code.

## E.2 The /mission Pipeline (Case Study)

A user types `/mission build a landing page for our SaaS`. Seven steps fire,
each one a real command against the running system.

### Step 1: Intent resolution (F1 CONSTRAIN)
```bash
python _tools/cex_intent_resolver.py "build a landing page for our SaaS"
# kind=landing_page  pillar=P05  nucleus=N02  verb=create
```
Token-free Python pre-filter. Maps any phrase (any language) to a canonical
tuple. The [[p03_pc_cex_universal|prompt_compiler]] at
`N00_genesis/P03_prompt/layers/p03_pc_cex_universal.md` is the source of truth.

### Step 2: Decomposition (N07 plans waves)
```bash
python _tools/cex_mission.py decompose "build a landing page for our SaaS"
```
N07 reads the resolved tuple, the brand config, and the kinds taxonomy. It
produces a wave plan: which nuclei, which kinds per nucleus, dependencies
between waves.

### Step 3: GDP (Guided Decisions)
For subjective choices (audience, tone, layout, CTA), N07 surfaces Decision
Points to the user before any nucleus boots:
```text
DP 1/4: Target Audience
  1. Technical (developers)
  2. Business (decision-makers)
  3. Beginners (consumer)
  Recommended: 2
DP 2/4: Layout style
  1. Hero + features grid
  2. Long-form scroll narrative
  3. Conversion-optimized split (testimonial + CTA above the fold)
```
Answers go to `.cex/runtime/decisions/decision_manifest.yaml`, `status:
locked`. From here the run is fully autonomous.

### Step 4: Spec generation
```bash
python _tools/cex_spec.py from-plan
```
The plan + manifest produce the exact artifact list per nucleus, with target
paths and dependencies. The spec is the contract between N07 and N01-N06.

### Step 5: Grid dispatch (parallel boots)
```bash
bash _spawn/dispatch.sh grid LANDING_PAGE_MISSION
```
Up to six nuclei boot in parallel. Each receives a handoff at
`.cex/runtime/handoffs/<MISSION>_n0X.md` with the canonical task format
(`task: dispatch` frontmatter + `# Task for N0X` heading). Boot scripts read
the handoff -- task is never passed as a CLI argument (avoids nested-quote
hell on Windows).

### Step 6: Monitoring (signals + git log)
```bash
bash _spawn/dispatch.sh status
git log --since="3 minutes ago" --oneline
ls .cex/runtime/signals/signal_n0*_*.json
```
Three independent signals (PID alive, commit landed, signal file written).
N07 keeps working between checks (writing the next wave's handoffs, auditing
prior artifacts). It is never blocked.

### Step 7: Consolidation
```bash
bash _spawn/dispatch.sh stop                    # MY session only, not all N07s
python _tools/cex_compile.py --all              # .md -> typed .yaml
python _tools/cex_evolve.py sweep --target 8.5  # auto-improve below threshold
python _tools/cex_doctor.py                     # final health check
git add -A ; git commit -m "[N07] consolidate: LANDING_PAGE_MISSION complete"
```
Doctor reports: `301 PASS | 0 WARN | 0 FAIL`. Mission complete. Artifacts
produced are typed, indexed, addressable -- ready to feed the next mission.

## E.3 Multi-Runtime Freedom

The same /mission pipeline runs on four CLI runtimes. Boot scripts are the
abstraction layer:
```bash
ls boot/n03*.ps1
# n03.ps1          (Claude  -- Anthropic Max)
# n03_codex.ps1    (Codex   -- OpenAI GPT)
# n03_gemini.ps1   (Gemini  -- Google)
# n03_ollama.ps1   (Ollama  -- local, free)
# n03_litellm.ps1  (LiteLLM -- proxy to anything)
```
35 boot scripts total (5 runtimes x 7 nuclei). Routing is data:
```yaml
# .cex/config/nucleus_models.yaml
n03:
  cli: claude
  model: opus
  fallback_chain:
    - {cli: gemini, model: gemini-2.5-flash-lite, tier: f6_generation}
    - {cli: codex,  model: gpt-5,                 tier: preflight_aux}
    - {cli: ollama, model: gemma4:26b,            tier: unsupported}
```
Primary fails (quota, missing key, offline) -- next entry is tried. Handoff
format is identical, artifact output is identical. SMOKE_GRID proved 6/6
Ollama-only nuclei produce clean artifacts; FREE_GRID proved end-to-end runs
without a single proprietary key.
Adding a fifth runtime = one new YAML entry + one new boot script template.
No code changes in `cex_router_v2.py`, no migration of artifacts, no rewrite
of skills.

## E.4 Why This Matters

The whitepaper's "vendor lock-in" failure mode is solved by treating the CLI
as infrastructure rather than as a product. The CEX repo is the source of
truth; the CLI is the runtime that hydrates it. A user can switch from Claude
to Ollama mid-mission and the artifacts produced before and after are
indistinguishable -- same kinds, same frontmatter, same quality gates.
This is what the X in CEXAI means in practice: every artifact that enters the
system is exchangeable across runtimes. The orchestrator is not a service you
depend on; it is a CLI session you can reproduce.

## Related Artifacts

| Artifact | Relationship |
|----------|--------------|
| [[ctx_whitepaper_technical_deepdive]] | upstream (Annex C) |
| [[kc_whitepaper_practical_solutions]] | sibling (Annex D) |
| [[p01_kc_orchestration_best_practices]] | upstream |
| [[rule_n07_orchestrator]] | related |
| [[skill_guided_decisions]] | related |
