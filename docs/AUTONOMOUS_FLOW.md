---
id: doc_autonomous_flow
kind: context_doc
pillar: P12
title: "CEX Autonomous Flow -- What Fires Without You Asking"
version: 1.0.0
created: 2026-04-27
updated: 2026-04-27
author: n04_knowledge
quality: null
density_score: 0.92
domain: "autonomous orchestration, hooks, boot pipeline, user UX"
tldr: "Map of every tool, hook, and skill that fires automatically across the four CEX boot scenarios so you can trust the system, verify it, or disable it."
tags: [autonomous, hooks, boot, user_guide, autowire, context_doc]
related:
  - QUICKSTART
  - CLAUDE
  - spec_autonomous_tool_wiring
  - 8f-reasoning
  - n07-orchestrator
---

# CEX Autonomous Flow -- What Fires Without You Asking

> **What does this help you do?** Understand exactly what runs automatically when you use CEX, so you can trust the system, verify it works, or disable specific layers. You should never be surprised by a tool you did not invoke.

CEX wires 154 typed-knowledge tools across **6 layers** so you never need to remember tool names. You type intent. The 8F pipeline runs. Quality gates score the output. Signals propagate. The system measures itself.

This doc covers the four ways a human meets CEX -- and exactly which tools fire in each scenario.

---

## The 6 Layers (mental model)

| Layer | What | When | Examples |
|-------|------|------|----------|
| 1 -- SessionStart | Hooks at session boot | Once per Claude/Codex/Gemini session | bootstrap check, intent resolver warmup, capability index refresh |
| 2 -- Boot pipeline | Pre-LLM Python orchestration | Per nucleus boot | model resolution, preflight, router |
| 3 -- PreToolUse | Hooks before specific tool calls | Before Bash/Write/WebFetch | quota check, security audit, frontmatter validator |
| 4 -- PostToolUse | Hooks after specific tool calls | After Write/Edit | sanitize, compile, score, index, wikilink |
| 5 -- Stop / Cron | Hooks on session end + GitHub workflows | Session stop, weekly, nightly | evolve queue, hygiene scan, taxonomy scout |
| 6 -- Skills auto-fire | Conditional skills the LLM consults | When trigger phrases or scores match | intent resolution, council on high score, GDP on subjective |

---

## Scenario A -- Pure Claude (no nucleus boot)

```
You open VSCode with Claude Code in a CEX repo.
You type: "build me a knowledge card about prompt caching"
```

Sequence diagram:

```
You -> Claude session opens
       v
       Layer 1 SessionStart: cex_bootstrap --check + cex_intent_resolver --warmup
       (logs to .cex/runtime/hook_log.jsonl)
       v
       Layer 6 skill: intent-resolution fires
       -> python _tools/cex_intent_resolver.py --input "..."
       -> resolves: {kind=knowledge_card, pillar=P01, nucleus=N04}
       v
       Layer 6 skill: compress-on-huge-context (if ctx > 20K)
       -> python _tools/cex_compress.py
       v
       LLM follows F1->F8 (8F-enforcer logs the trace)
       v
       LLM calls Write to save the artifact
       v
       Layer 4 PostToolUse fan-out:
         -> cex_sanitize  (strip non-ASCII)
         -> cex_compile   (.md -> .yaml twin)
         -> cex_score     (apply quality)
         -> cex_index     (refresh TF-IDF)
         -> cex_wikilink  (rebuild graph)
         -> cex_doctor --partial (frontmatter, density)
       v
       Layer 6 skill: council-on-high-score (if score >= 9.5)
       -> python _tools/cex_council.py --auto
       v
       Layer 5 Stop hook: scans signals, queues cex_evolve for any < 9.0 next session
       v
You see the artifact land. You never typed `cex_*` once.
```

Manual invocations: zero.

---

## Scenario B -- Nucleus dispatch via boot scripts

```
PS> bash _spawn/dispatch.sh solo n07 "consolidate the wave-3 outputs"
```

Sequence diagram:

```
You -> dispatch.sh
       v
       Layer 3 PreToolUse on Bash: cex_quota_check (skill: quota-aware-dispatch)
       v
       boot/n07.ps1 starts
       v
       Layer 2 Boot pipeline: python _tools/cex_boot_pipeline.py --nucleus n07
         step 1: cex_intent_resolver (cached if last_intent fresh)
         step 2: cex_secretariat   (compress prior session if huge)
         step 3: cex_preflight_mcp (only if kind requires_external_context)
         step 4: cex_router_v2     (resolve provider + model from nucleus_models.yaml)
       v
       claude.exe launches with resolved CLI/model + compressed context
       v
       Layer 1 SessionStart fires inside the spawned session (same as Scenario A)
       v
       N07 reads .cex/runtime/handoffs/n07_task.md and runs 8F
       v
       Layer 4 + 6 hooks fire as in Scenario A
       v
       Layer 5 on Stop: signal_writer drops .cex/runtime/signals/signal_n07_complete_*.json
       v
       Layer 6 skill: consolidate-on-grid-complete fires when wave is complete
       -> bash _spawn/dispatch.sh stop  (kills MY session only)
       -> ollama stop <model>            (frees VRAM if Ollama in mix)
       -> cex_score --apply              (propagate scores to frontmatter)
       -> archive signals to .cex/runtime/archive/<mission>_<ts>/
```

Manual invocations: one (`dispatch.sh solo`). Everything else is wired.

---

## Scenario C -- Generic CEX boot via boot/cex.ps1

```
PS> .\boot\cex.ps1
```

The generic boot is sin-aware: zero questions if `.cex/runtime/last_intent.json` is fresh, otherwise one question.

Sequence:

```
You -> boot/cex.ps1
       v
       reads .cex/runtime/last_intent.json (TTL 1h)
       v
       if stale: ask user one question ("what do you want to do?")
       v
       Layer 2 Boot pipeline runs intent_resolver on the answer
       -> resolves nucleus
       v
       hands off to boot/n0X.ps1 (where X = resolved nucleus)
       v
       continues identical to Scenario B
```

Manual invocations: zero or one (depending on intent cache).

---

## Scenario D -- No CEX repo, just Claude Code

```
You open Claude Code in any random repo and type: "what is an 8F pipeline?"
```

No CEX tools fire (none are present). The LLM answers from its trained knowledge of the CEX vocabulary if it has loaded that vocabulary. Skills mention CEX patterns when keywords appear, suggesting `gh repo clone GatoaoCubo/cex` or a Template-Repository fork.

Manual invocations: zero. There is no CEX runtime to run.

---

## Disabling autowire

You can opt out at any level via env vars. Set in your shell or `.env`:

| Var | Effect |
|-----|--------|
| `CEX_AUTOWIRE=0` | Disable all autowire layers (back to manual invocation only) |
| `CEX_AUTOWIRE_PREFLIGHT=0` | Disable Layer 2 preflight + cex-student integration |
| `CEX_AUTOWIRE_POST=0` | Disable Layer 4 PostToolUse fan-out (sanitize, compile, score, index, wikilink) |
| `CEX_AUTOWIRE_PRE=0` | Disable Layer 3 PreToolUse (quota check, security audit) |
| `CEX_AUTOWIRE_SKILLS=0` | Disable Layer 6 skill auto-fire |
| `CEX_AUTOWIRE_CRON=0` | Skip the GitHub Actions cron workflows on PRs (no impact on the local clock) |
| `CEX_AUTO_ACCEPT=1` | Authorize nuclei to apply `* Recommended` defaults instead of blocking on uncovered GDP gaps |

Example:

```bash
# Run a build with no Layer 4 fan-out (good for benchmarking raw F6 cost)
CEX_AUTOWIRE_POST=0 bash _spawn/dispatch.sh solo n03 "test prompt"
```

---

## Verifying autowire works

CEX writes a structured JSONL log every time a hook fires.

**Log location**: `.cex/runtime/hook_log.jsonl`

**Sample line**:

```json
{"ts":"2026-04-27T16:21:08Z","event":"post-tool-use","tool":"cex_sanitize","artifact":"P01_knowledge/kc_x.md","duration_ms":124,"exit":0}
```

**Useful queries** (Python one-liners):

```bash
# Count session-start fan-outs in the last 24h
python -c "import json; from pathlib import Path; lines=[json.loads(l) for l in Path('.cex/runtime/hook_log.jsonl').read_text().splitlines()]; print(sum(1 for l in lines if l['event']=='session-start'))"

# Distinct tools called via PostToolUse
python -c "import json; from pathlib import Path; lines=[json.loads(l) for l in Path('.cex/runtime/hook_log.jsonl').read_text().splitlines()]; print(sorted(set(l['tool'] for l in lines if l['event']=='post-tool-use')))"

# 8F compliance log (per session, target >= 80% sessions hit all F1-F8 markers)
python -c "import json; log=json.load(open('.cex/runtime/8f_compliance.log')); print(sum(1 for s in log if s.get('compliance_pct')==100)/len(log))"
```

**Run the smoke test**:

```bash
python -m pytest tests/test_autonomous_flow.py -v
```

If any assertion fails, re-read the relevant scenario above to identify the missing layer and fix the wiring (config in `.claude/settings.json` for hooks, `.cex/config/nucleus_models.yaml` for the boot pipeline).

---

## What this gives you

| Before autowire | After autowire |
|------------------|----------------|
| You memorize tool names | You type intent |
| 84/154 tools sit unused | All 154 tools have an autofire layer |
| Boot hardcodes a model | Boot reads `nucleus_models.yaml` per nucleus |
| 8F is a rule the LLM may skip | 8F is a tracked metric you can audit |
| 4 skills auto-fire | 16 skills auto-fire (4 existing + 12 new) |
| Quality gate fires sometimes | Quality gate fires on every Write |

Use this doc the first time something fires that surprises you. Use it again the first time something fails to fire that should have. The autowire is mechanical -- if it does not run, the wiring is broken; check `.cex/runtime/hook_log.jsonl` first.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[QUICKSTART]] | sibling | 0.85 |
| [[CLAUDE]] | upstream | 0.80 |
| [[spec_autonomous_tool_wiring]] | upstream | 0.95 |
| [[8f-reasoning]] | upstream | 0.85 |
| [[n07-orchestrator]] | sibling | 0.75 |
