---
id: roadmap
kind: knowledge_card
pillar: P12
nucleus: N04
title: "CEXAI Public Roadmap"
quality: null
density_score: null
created: "2026-05-02"
sin_lens: knowledge_gluttony
tags: [roadmap, public, governance, oss]
related:
  - spec_opensource_release_v1
  - spec_opensource_release_v2
  - kc_seeding_playbook
  - p01_faq_cex_common_questions
---

# CEXAI Roadmap

> Last updated: 2026-05-02 - Maintainer: [@GatoaoCubo](https://github.com/GatoaoCubo) - Pre-1.0 status: API surface stable, governance contracts may shift on minor bumps.

## Vision

CEXAI is a typed knowledge system for LLM agents -- a sovereign brain that runs on Claude, GPT, Gemini, or Ollama with knowledge living in your repo, not a vendor's database. The 18-month direction is to make 8F (think), 12P (organize), 301 kinds (typed artifacts), and 8 nuclei (operate) the default substrate for teams who want agents that compound their work into reusable assets instead of throwing tokens at every new prompt.

## Now (last 30 days, what shipped)

Reference: `CHANGELOG.md` v1.3.0 -> v1.5.0, `_docs/audits/`, 219 nucleus commits in the last 14 days.

| Feature | Shipped | Impact |
|---------|---------|--------|
| Per-cell worktrees (Waves 1-5) | 2026-05-02 | Eliminates the grid-git race that bit 3 of last 4 grid missions; structural fix verified by SUBSTRATE_TEST 5/5 race-free |
| Auto-mirror handoff into worktree | c8b1bb336 | spawn_grid.ps1 copies handoff into worktree before boot -- closes the plumbing gap surfaced during DEEP_HYDRATION |
| OSS-friendliness audit + 13 BLOCKER fixes | 2026-05-02 | Fresh-clone flow now works without author's absolute paths; 12 hooks + 1 permission allowlist hardcoded patterns removed |
| Competitive docs audit (vs 7 OSS frameworks) | 2026-05-02 | Identified 3 top discoverability gaps; gap-fills R5-R10 landed for FAQ, mental-model, integrations, skills index, case-studies, UPGRADING |
| 8F Decomposition (Mode A vs Mode B) | v1.5.0 (2026-04-28) | Cheap models (Haiku, Gemini Flash) can run F6 PRODUCE on prompt_packages pre-compiled by Opus -- typical cost 25-30% of solo Opus |
| Tier system in `nucleus_models.yaml` | v1.5.0 | `full_8f`, `f6_generation`, `preflight_aux`, `local_f6`, `unsupported` routes models by capability not by guess |
| STRESS_TEST baseline (16 commits) | v1.5.0 | Empirical compat matrix across Claude/Codex/Gemini/Ollama -- documents which kinds work on which tier |
| Agent-IO helper + 94 tools migrated | v1.3.0 -> v1.4.0 | All `_tools/cex_*.py` now honor `--agent-io` for 200-line/50KB truncation + `[exit:N \| Xms]` metadata tail |
| 8F enforcer wiring | v1.4.0 | `cex_8f_enforcer.py` markers reach production code paths via canonical builders |
| Cross-ref refresh propagation | 2026-05-01 | 82 wikilinks propagated across 5 nuclei; vocab_prop substrate test confirmed |
| Deep hydration sweep | 2026-05-02 | 30 artifacts authored across 6 nuclei x 3 roles via Agent-tool sub-agents |

## Next (next 90 days)

Five themes, prioritized. Honest scope -- only what is planned, not aspirational.

1. **v1.6.0 deferred work** (from `CHANGELOG.md` v1.5.0 footer):
   - Stage 2 `prompt_package` size optimization (current avg ~4 KB -> target ~2 KB)
   - Local-tier (Ollama fine-tuned) Mode B integration
   - Multi-Stage 2 fan-out (parallel cheap-model produce)
2. **`crew_runner` wired to `dispatch.sh decompose`** -- composable crews currently dispatch via `cex_crew.py run`; the next iteration routes through the same decompose pipeline so cheap-model F6 stages apply per role.
3. **Per-cell worktree consolidator follow-ups** (Wave 5+): conflict-aware merge ordering, partial-revert UX when one cell fails doctor, branch-cleanup automation.
4. **Docs site** (Mintlify or Docusaurus) -- the 65 integrations + 23 skills + 23 commands + 301 kinds index needs navigable surface area beyond `docs/`.
5. **N08+ vertical nuclei** -- healthcare (FHIR), fintech (PCI-DSS), legal (contracts), edtech (LMS/SCORM), govtech (public services). Bootstrap path already lives in `.claude/rules/new-nucleus-bootstrap.md` and `_tools/cex_new_nucleus.py`.

Adjacent but unscheduled (will move to Now when a sponsor or contributor commits): 5 video tutorials (8F walkthrough, /mission lifecycle, crew vs grid vs solo, per-cell worktrees, Ollama-only path).

## Later (6+ months, exploration)

Marked clearly as **exploration** -- not commitments.

- **Multi-tenant orchestration** -- a single N07 coordinating multiple repos / teams without cross-contamination. Today CEXAI assumes one repo per orchestrator session.
- **First-class fine-tuning loop** -- `.cex/finetune/` already captures every LLM call as JSONL; the loop that turns those traces into a per-nucleus LoRA on a schedule is sketched but not built.
- **Web playground** -- a hosted "try CEXAI in your browser" that runs against Ollama in a sandbox -- explicitly NOT a managed cloud (see Won't do).

## Won't do (anti-roadmap)

The most-trusted section. These are things the maintainer has decided NOT to pursue, even if asked:

- **Managed cloud SaaS.** CEXAI's value proposition is sovereignty -- knowledge in YOUR repo, model keys in YOUR shell. A hosted version inverts that. The web playground above is the only exception and it stays sandboxed/ephemeral.
- **No-code visual builder.** The 301-kind taxonomy + 8F pipeline rewards typed thinking. A drag-and-drop layer would dilute the contract and create a second-class authoring path. Use the markdown + frontmatter substrate.
- **Free tier with maintainer-hosted API keys.** No hosted Anthropic/OpenAI/Google keys. Bring your own; or run on Ollama. Sponsorship goes to maintainer time, not infra.
- **Vendor-locked plugins.** Every integration must work on at least 2 of the 4 supported runtimes (Claude/Codex/Gemini/Ollama). MCP-only or Claude-only features stay opt-in.
- **Backwards-compat shims past 2 minor versions.** Pre-1.0; deprecation cycle is 1 minor version with a `_docs/UPGRADING.md` entry. We won't carry zombie code.

## How to request a feature

File via `.github/ISSUE_TEMPLATE/feature_request.md`. Triaged within 1 week. Bias: features that compose with existing kinds rank higher than features that introduce new substrates.

## How to influence priority

Honest: maintainer time is the bottleneck. In order of acceleration:

1. **PR.** A working PR with a passing `python _tools/cex_doctor.py` ships faster than any issue.
2. **Sponsorship** via `.github/FUNDING.yml` (GitHub Sponsors, Ko-fi `cexai`, Polar `cexai`). Sponsors get priority triage on their feature requests + a badge on README.
3. **Discussion thread** with a use case + adoption signal (team size, deployment target). Concrete usage shifts roadmap weight more than abstract feature votes.
4. **Issue with reproduction.** Bugs with a minimal reproducer reach the top of the queue.
