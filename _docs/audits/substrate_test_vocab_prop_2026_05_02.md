---
id: substrate_test_vocab_prop_2026_05_02
kind: incident_report
pillar: P11
nucleus: N07
title: "Substrate Test -- MISSION_VOCAB_PROPAGATION (real grid + nested sub-agents)"
version: 1.0.0
quality: null
created: "2026-05-02"
audit_type: substrate_validation
mission: MISSION_VOCAB_PROPAGATION
predecessor: MISSION_NUCLEUS_CROSSREF_REFRESH (Agent-tool-only substrate)
outcome: substrate_validated_with_same_race_signature
related:
  - stresstest_deep_hydration_2026_05_02
  - p12_ct_self_hydration_v2_n01
  - p12_ct_cex_full_grid
  - feedback_grid_git_race_and_dispatch_stub
---

# Substrate Test -- MISSION_VOCAB_PROPAGATION

## Hypothesis

Real `dispatch.sh grid` (5 separate `claude.exe` windows, each with its own
1M context) + nested Agent sub-agents inside each nucleus would provide
better isolation than Agent-tool-only sub-agents (which all share N7's
parent context window).

Specifically: would the 2-level architecture eliminate the index-lock race
that plagued MISSION_DEEP_HYDRATION_GRID_OF_CREWS (Agent-tool sub-agents)?

## Substrate

| Layer | Mechanism | Process model |
|-------|-----------|---------------|
| L1 | `bash _spawn/dispatch.sh grid VOCAB_PROP` | 5 `powershell.exe` wrappers, each spawning `claude.exe` worker |
| L2 | Nucleus session uses Agent tool | 3 sub-agents per nucleus = 15 total sub-agents (sequential within nucleus) |

Process tree per nucleus: wrapper -> claude.exe -> 11-13 child processes
(node.exe MCP + claude workers).

## Mission scope (deliberately small to isolate substrate behavior)

Each of 5 nuclei (N01, N02, N03, N05, N06; N04 skipped, already self-scanned)
adds 3-5 of N04's 6 vocab terms (`wikilink_integrity`,
`cross_reference_density`, `xref_proposal`, `intent_resolution`,
`named_entity_recognition`, `topological_sort`) to its own `kc_*_vocabulary.md`.

Each nucleus runs a 3-step crew internally: relevance_scanner -> definer ->
committer.

## Result

**Substrate works.** All 5 nuclei booted, executed 3 sub-agents in sequence,
applied edits to their vocabulary KCs.

**Wall-clock**: 6 minutes per nucleus (vs 10-28 minutes for Agent-tool-only
sub-agents in deep_hydration). Real grid is significantly faster -- likely
because each nucleus has its own dedicated context with no parent-conversation
overhead, and sub-agents inside it run with fresh context too.

**Race**: SAME signature as predecessor mission. N03's commit `54fff1dad`
absorbed:
- N02's 4 lines added to `kc_marketing_vocabulary.md`
- N06's 10 lines added to `kc_commercial_vocabulary.md`

Files exist in HEAD with full content; only the commit attribution is wrong.
N02 and N06 sessions detected this (signal_without_deliverable warning fired
4x in `dispatch.sh status`) but did not auto-recover -- their sessions
proceeded to the signal step assuming the commit succeeded.

## Headline finding

**Real grid + nested sub-agents has the SAME index-lock race as Agent tool
sub-agents.** The 2-level architecture provided ZERO isolation benefit
because both architectures share `.git/index` at the repo level.

The race is a function of `git index` concurrency, not of process model.
Until per-cell physical worktrees ship, both substrates will exhibit the
same drift.

## Speed comparison vs Agent-tool-only

| Mission | Substrate | Wall-clock per nucleus | Race incidents |
|---------|-----------|------------------------|----------------|
| DEEP_HYDRATION_V2 | Agent-tool sub-agents | 10-28 min | 2 (N01<-N03; N04<-N06) |
| CROSSREF_REFRESH | Agent-tool sub-agents (single-commit) | 5-10 min | 0 |
| VOCAB_PROP | Real grid + nested Agent sub-agents | ~6 min | 1 (N03 absorbed N02+N06) |

**Real grid is faster than Agent-tool when context is dedicated** (1M per
nucleus vs shared with N7). But race surface is unchanged.

## Recommendations

1. **Adopt real grid for parallel work** -- it's faster on this Windows host
   when each nucleus needs deep context.

2. **Adopt single-commit pattern** -- CROSSREF_REFRESH had 0 races because
   each agent committed only ONCE at the end. The narrower commit window
   reduced collision odds.

3. **Ship per-cell physical worktrees** -- the only real fix for the index-lock
   race. Patch `_spawn/dispatch.sh` to create `git worktree add` for each
   nucleus before spawning, so each nucleus operates on its own private index.

4. **Add deliverable-verification before signal emission** -- have nuclei
   verify their own commit landed (`git log --author=... --since=...`)
   before writing the completion signal. Current behavior emits signal
   blindly, allowing race-absorbed work to flag green.

## Per-nucleus delivery

| Nucleus | Sin lens | Commit | Terms added (in HEAD) | Race |
|---------|----------|--------|----------------------|------|
| N01 | Analytical Envy | `025e70bfa` | 4 | NO |
| N02 | Creative Lust | (in N03's `54fff1dad`) | ~2 | YES (absorbed) |
| N03 | Inventive Pride | `54fff1dad` | 3 (own) + N02/N06 (absorbed) | yes (absorber) |
| N05 | Gating Wrath | `7b1f79319` | 4 | NO |
| N06 | Strategic Greed | (in N03's `54fff1dad`) | ~3 | YES (absorbed) |

Total: 5 nuclei delivered work; 3 commits with explicit `[vocab_prop]` prefix;
~15 vocab term entries added across 5 vocabulary KCs.

## Acceptance criteria scorecard

- [x] All 5 nuclei booted via real grid dispatch
- [x] Each nucleus internally spawned 3 sub-agents (relevance_scanner -> definer -> committer)
- [x] All 5 vocabulary KCs received new term entries (verified via grep)
- [~] 5 commits with `[N0X][vocab_prop]` prefix (only 3 due to race absorption)
- [x] Doctor: 0 FAIL (substrate did not break quality gates)
- [x] Wall-clock budget held (each nucleus completed in ~6 min)
- [x] Sin-lens evidence in commit messages

## Cost

- N7 dispatch: ~15k tokens (5 boot spawn calls)
- Each nucleus session boot: ~30k tokens x 5 = 150k
- Each nucleus's 3 sub-agents: ~25k each x 3 x 5 = 375k
- **Total estimate**: ~540k tokens for substrate test

vs CROSSREF_REFRESH (Agent-tool-only): ~200k for similar-sized work.
Real grid is ~2.7x more expensive in tokens, but ~30-50% faster in wall-clock.
