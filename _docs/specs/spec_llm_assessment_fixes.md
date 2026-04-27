---
id: spec_llm_assessment_fixes
kind: constraint_spec
pillar: P06
title: "Spec: LLM Assessment Fixes -- README restructure, docs depth, update workflow, SDK honesty"
version: 1.0.0
created: 2026-04-26
author: n07_orchestrator
domain: open-source-readiness
quality: null
status: SPEC
scope: cross-cutting
depends_on: [spec_opensource_release_v1, spec_secretariat_tier]
tags: [spec, readme, docs, sdk, update-workflow, open-source]
tldr: "Address 6 gaps found by LLM self-assessment: README restructure, docs depth, update workflow, delete workflow, SDK honesty, boot-tax disclosure."
density_score: 0.95
---

# Spec: LLM Assessment Fixes

## Problem

An honest LLM assessment of CEX from inside the running system found 6 structural gaps
between what the README claims and what an LLM actually experiences when CRUDing artifacts.

| # | Gap | Severity | Impact |
|---|-----|----------|--------|
| G1 | README leads with sins (branding) over 8F+12P (value prop) | medium | New users misjudge what CEX is |
| G2 | Docs are indexes not references (57 lines for 153 tools) | high | LLMs and humans can't find usage without reading source |
| G3 | UPDATE has no dedicated path (re-run 8F, hope it merges) | high | Most common production op is the weakest |
| G4 | DELETE has no typed workflow (manual 6-location cleanup) | medium | Removing a kind requires touching 6+ registries |
| G5 | SDK vs Tools confusion (two code surfaces, no explanation) | medium | Contributors don't know where to add code |
| G6 | Boot-tax undisclosed (~15K tokens loaded before any work) | low | Sonnet users lose 8% context silently |

## Vision

After this spec ships:
- README leads with the actual value proposition (8F + 12P), sins as memorable brand flavor
- `docs/` files are genuine references an LLM can consume for self-service
- `cex_8f_runner.py --update` surgically edits existing artifacts
- `cex_hygiene.py --delete-kind` removes a kind from all 6 registries atomically
- README and quickstart honestly explain SDK state, tools relationship, and boot cost

## Decisions

No GDP needed -- all fixes are factual corrections, not subjective choices.
The assessment itself is the decision manifest.

## Artifacts

### Wave 1: README Restructure (1 artifact, N02 or N07 in-session)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | README.md | output | ~450 lines | Reorder sections, add 3 new sections, fix SDK framing |

Changes:
1. **Reorder**: move "The 8-function pipeline" and "The 12 pillars" BEFORE "The Artificial Sins"
2. **Add section**: "What CEXAI is NOT" (after "Why CEX exists")
   - Not a chatbot, not an API wrapper, not a prompt library
   - It's a typed knowledge system where intelligence compounds through exchange
3. **Add section**: "Boot cost" (inside or after "Quickstart")
   - Claude Code loads ~15K tokens of rules (8F, GDP, routing) automatically
   - This gives you the full pipeline for free but costs ~8% of 200K Sonnet context
   - Opus (1M) users: ~1.5% -- negligible
4. **Reframe SDK**: Change `cex_sdk/` description from "100+ modules" to honest framing:
   - "Python SDK (early): 80 real modules + scaffold. The production runtime is `_tools/cex_*.py` (153 CLI tools). SDK is for embedding CEX in your own Python code."
5. **Move sins**: Keep "The Artificial Sins" section but after 8F + 12P. Trim from 40 lines to ~25 (table + 1-paragraph brand explanation)

### Wave 2: Documentation Depth (4 artifacts, N04)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | docs/cli-reference.md | api_reference | ~800 lines | 153 tools: name, one-liner, flags, example |
| REWRITE | docs/sdk-reference.md | api_reference | ~400 lines | Honest state, architecture, what's real vs scaffold |
| REWRITE | docs/concepts.md | context_doc | ~300 lines | 8F, 12P, GDP, kinds, builders -- LLM-consumable |
| REWRITE | docs/quickstart.md | quickstart_guide | ~200 lines | Boot-tax note, runtime options, first-build walkthrough |

cli-reference.md expansion approach:
```bash
# Generate tool inventory from source
python _tools/cex_stats_inject.py --check  # gets tool list
# For each tool: extract argparse help + docstring first line
for tool in _tools/cex_*.py; do python "$tool" --help 2>/dev/null | head -5; done
```

Target: 5 lines per tool (name, description, key flags, example, see-also).
57 lines -> ~800 lines. Still a reference, not a tutorial.

sdk-reference.md expansion approach:
- Section 1: "What the SDK is" (embedding CEX in Python apps)
- Section 2: "What the SDK is NOT" (not the CLI runtime -- that's _tools/)
- Section 3: Architecture (agent/, knowledge/, memory/, eval/, guardrails/, tools/)
- Section 4: Maturity matrix (which modules are real, which are scaffold)
- Section 5: "Contributing to the SDK" (how to promote a stub to real)

### Wave 3: Update Workflow (2 artifacts, N03)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | _tools/cex_8f_runner.py | cli_tool | +80 lines | Add --update flag with diff-aware merge |
| REWRITE | _tools/cex_hygiene.py | cli_tool | +120 lines | Add --delete-kind with 6-registry atomic cleanup |

#### cex_8f_runner.py --update design:

```
python _tools/cex_8f_runner.py --kind agent --update path/to/existing_agent.md
```

Behavior:
1. F1-F3: same as create (load builder, inject context)
2. F4 REASON: **read existing artifact first**, plan only WHAT CHANGED
3. F5 CALL: diff existing vs new plan
4. F6 PRODUCE: merge -- keep existing content, add/update only changed sections
5. F7-F8: same as create

Key: the --update flag makes F4 REASON read the existing file and produce a
**delta plan** instead of a full plan. This preserves human edits and scores.

Fallback: if diff is >60% changed, warn "this is effectively a rewrite, use --force to confirm"

#### cex_hygiene.py --delete-kind design:

```
python _tools/cex_hygiene.py --delete-kind circuit_breaker --dry-run
python _tools/cex_hygiene.py --delete-kind circuit_breaker --confirm
```

Removes from all 6 locations:
1. `.cex/kinds_meta.json` (kind entry)
2. `archetypes/builders/{kind}-builder/` (12 ISOs)
3. `N00_genesis/P01_knowledge/library/kind/kc_{kind}.md` (KC)
4. `.claude/agents/{kind}-builder.md` (sub-agent)
5. Any `N0X_*/` artifacts with `kind: {kind}` in frontmatter
6. References in compiled/ indexes

`--dry-run` shows what would be deleted. `--confirm` executes.
Atomic: either all succeed or none (git stash on failure).

### Wave 4: SDK README (1 artifact, N03 or N04)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| CREATE | cex_sdk/README.md | context_doc | ~100 lines | Honest state, architecture, relationship to _tools/ |

Content:
- What this is (Python SDK for embedding CEX)
- Architecture diagram (7 packages)
- Maturity: 80 real modules, 20 scaffolds (list which)
- Relationship to _tools/: SDK = library, tools = CLI
- How to contribute (promote a scaffold to real)

## Dependency Graph

```
Wave 1 (README) -----> independent, do first (unblocks public understanding)
Wave 2 (docs)   -----> depends on Wave 1 (README links to docs)
Wave 3 (update) -----> independent (tooling, no doc dependency)
Wave 4 (SDK)    -----> independent (internal docs)
```

## Parallel Groups

```
Group A: Wave 1 (N02/N07, sequential, do first)
Group B: Wave 2 + Wave 3 + Wave 4 (parallel after Wave 1)
  - Wave 2: N04 (knowledge)
  - Wave 3: N03 (engineering)
  - Wave 4: N03 or N04
```

## Estimated Effort

| Wave | Artifacts | Nucleus | Size | Est. Time |
|------|-----------|---------|------|-----------|
| W1 | 1 | N02/N07 | M | 15 min |
| W2 | 4 | N04 | L | 45 min |
| W3 | 2 | N03 | L | 60 min |
| W4 | 1 | N03/N04 | S | 10 min |
| **Total** | **8** | **2-3 nuclei** | | **~2 hours** |

## Done When

- [ ] README leads with 8F + 12P (sections reordered, sins after pillars)
- [ ] README has "What CEXAI is NOT" section
- [ ] README has boot-tax disclosure (~15K tokens, 8% Sonnet / 1.5% Opus)
- [ ] README honestly frames SDK state (80 real + 20 scaffold)
- [ ] `docs/cli-reference.md` has 5+ lines per tool (>750 lines total)
- [ ] `docs/sdk-reference.md` has maturity matrix + architecture
- [ ] `docs/concepts.md` is LLM-consumable (8F + 12P + GDP explained)
- [ ] `docs/quickstart.md` mentions boot cost and runtime options
- [ ] `python _tools/cex_8f_runner.py --update path/file.md` works (diff-aware merge)
- [ ] `python _tools/cex_hygiene.py --delete-kind X --dry-run` shows all 6 locations
- [ ] `cex_sdk/README.md` exists with honest architecture + maturity
- [ ] All docs pass `python _tools/cex_doctor.py`
- [ ] `python _tools/cex_stats_inject.py --check` shows 0 stale counts after changes
