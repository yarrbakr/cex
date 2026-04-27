---
name: consolidate-on-grid-complete
description: Run dispatch.sh stop and cex_score apply when all wave nuclei have signaled completion so VRAM frees and quality scores propagate without manual prodding.
when:
  - All nuclei in the active wave have written a `complete` signal to `.cex/runtime/signals/`.
  - The mission runner reaches the gate between waves.
  - User asks for /consolidate or implies "we are done with this wave".
kind: skill
pillar: P04
nucleus: n04
quality: null
version: 1.0.0
created: 2026-04-27
updated: 2026-04-27
multi_runtime: true
runtimes: [claude, codex, gemini, ollama]
density_score: 0.87
tags: [skill, autofire, consolidate, gpu, scoring, autowire, layer5]
related:
  - cross_wave_cleanup
  - cex_score
  - signal_writer
  - n07-orchestrator
  - feedback_consolidate_gpu_memory
---

# Consolidate on Grid Complete

## When this fires
- Every nucleus in the active wave dropped a signal_*_complete_*.json file in `.cex/runtime/signals/`.
- A mission runner gate threshold is met (e.g. all dependencies satisfied for the next wave).
- The user types /consolidate or says "wrap this wave up".

## What to do
1. Verify deliverables exist on disk (file count, frontmatter present, no zero-byte writes).
2. Run `python _tools/cex_doctor.py` to confirm 0 FAIL across the wave's outputs.
3. Run `bash _spawn/dispatch.sh stop` to terminate this session's nuclei (kills MY session, not other N07s; the helper handles taskkill /F /T tree-kill correctly).
4. For Ollama-backed work, also free GPU memory: `ollama stop <model>` per the consolidate-gpu-memory feedback rule. /consolidate is incomplete without VRAM release.
5. Run `python _tools/cex_score.py --apply --since-last-archive` to propagate per-artifact scores into frontmatter.
6. Archive signals to `.cex/runtime/archive/<mission>_<ts>/` and remove them from the active runtime dir.
7. Commit Gemini and Codex outputs (those CLIs do not auto-commit) with `git add <nucleus_dir>/ && git commit -m "[Nxx] <wave>: <summary>"`.
8. Emit a one-line consolidation report: `wave=<n> nuclei=<n> artifacts=<n> avg_score=<x.x> elapsed=<m>min`.

## Example
- Wave 6 of AUTOWIRE finishes; 5 signals land in the runtime dir. Skill verifies deliverables, runs doctor (0 FAIL), stops the session, scores artifacts, commits Gemini/Codex outputs, archives signals. N07 immediately dispatches Wave 7 against the cleaned runtime state.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[cross_wave_cleanup]] | sibling | 0.90 |
| [[cex_score]] | downstream | 0.80 |
| [[signal_writer]] | downstream | 0.70 |
| [[n07-orchestrator]] | upstream | 0.65 |
| [[feedback_consolidate_gpu_memory]] | upstream | 0.55 |
