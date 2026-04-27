---
id: spec_secretariat_tier
kind: constraint_spec
pillar: P06
title: "Spec: Secretariat Tier -- Configurable Pre-flight Intelligence + Repo Cleanup"
version: 1.0.0
created: 2026-04-26
author: n07_orchestrator
domain: preflight
quality: null
status: SPEC
scope: cross-cutting
depends_on: [plan_secretariat_tier, decision_manifest_student_assimilation]
tags: [spec, secretariat, preflight, routing, cex-student, cleanup]
tldr: "Upgrade preflight to a tiered secretariat with fallback chain (student > qwen > haiku > flash > regex). Clean repo for open source."
density_score: 0.95
---

# Spec: Secretariat Tier

## Problem

1. Intent resolution (`cex_intent_resolver.py`) is regex-only, ~60% accuracy.
   When confidence is low, there is no LLM fallback -- the system guesses or asks the user.

2. ISO ranking uses stage-based filtering or TF-IDF. Neither understands CEX
   semantics. A kind like `circuit_breaker` loads all 12 ISOs when only 5 matter.

3. Context selection is keyword cosine similarity. It cannot distinguish
   "agent (LLM)" from "agent (real estate)" -- no domain awareness.

4. The preflight config has `model + fallback_model` (2 entries), not a proper
   fallback chain. No way to express "try student, then qwen, then Haiku, then Flash."

5. The repo contains personal files, personal references, and orphan artifacts
   that block clean open-source distribution.

## Vision

A configurable **secretariat tier** that runs before every nucleus dispatch.
Any cheap model fills the role. The config surface is YAML. The code reads
the fallback chain and probes providers. Global users with no Ollama get
Haiku or Flash. Users with nothing get regex (degraded but functional).

## Decisions (from user)

See: `.cex/runtime/decisions/decision_manifest_student_assimilation.yaml`

- DP1: Weights on HuggingFace + ollama.com (both)
- DP2: Warn once + silent fallback when model absent
- DP3: 5-sample smoke in CI + full eval manual trigger
- DP4: Pre-flight VRAM check + cloud training alternative

## Artifacts

### Wave 1: Foundation (3 artifacts, N07 in-session)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | .cex/config/nucleus_models.yaml | config | +40 lines | Add secretariat: section with fallback_chain |
| CREATE | _tools/cex_secretariat.py | tool | ~400 lines | Provider resolver + 3 functions |
| REWRITE | _tools/cex_router_v2.py | tool | ~20 lines | Import secretariat for model resolution |

### Wave 2: Secretariat Functions (3 functions in cex_secretariat.py, N07 in-session)

| Action | Function | Input | Output | Fallback |
|--------|----------|-------|--------|----------|
| CREATE | classify_intent(text) | user text | {kind, pillar, nucleus, verb, confidence} | cex_intent_resolver.py regex |
| CREATE | rank_isos(kind, task) | kind + task text | List[{iso, relevance}] top 5 | stage-based filter |
| CREATE | select_context(kind, task) | kind + task text | List[{path, relevance}] top 3 KCs | TF-IDF retriever |

### Wave 3: Integration Wiring (5 artifacts, parallel)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | _tools/cex_preflight.py | tool | ~30 lines | Delegate to secretariat.resolve_provider() |
| REWRITE | _tools/cex_intent_resolver.py | tool | ~20 lines | Add LLM fallback path via secretariat |
| REWRITE | _tools/cex_8f_runner.py | tool | ~15 lines | F1: use secretariat.classify_intent() |
| REWRITE | _tools/cex_skill_loader.py | tool | ~20 lines | F3: use secretariat.rank_isos() optional |
| CREATE | _tests/test_secretariat.py | test | ~150 lines | Unit tests: all providers, fallback chain |

### Wave 4: /plan and /mission Wiring (2 artifacts)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| REWRITE | _tools/cex_mission.py | tool | ~20 lines | decompose() calls classify_intent per sub-task |
| REWRITE | _tools/cex_crew_runner.py | tool | ~15 lines | Prompt composer uses select_context() |

### Wave 5: CI + Distribution (3 artifacts)

| Action | Path | Kind | Est. Size | Notes |
|--------|------|------|-----------|-------|
| CREATE | .github/workflows/eval_student.yml | workflow | ~60 lines | 5-sample smoke on ft/ PRs + manual full |
| REWRITE | _data/ft/train_v2.py | tool | ~15 lines | VRAM pre-flight check at startup |
| REWRITE | README.md | docs | ~30 lines | Student model section + secretariat overview |

### Wave 6: Repo Cleanup for Open Source (DELETE/REWRITE)

| Action | Path | Reason |
|--------|------|--------|
| DELETE | gato3.ps1 | Personal shortcut, not for global users |
| DELETE | cex-main.ps1 | Personal shortcut, not for global users |
| DELETE | archetypes/builders/Sem titulo.md | Orphan file with PT-BR name |
| REWRITE | .gitignore | Add: .coverage, publish.css, *.ps1 personal shortcuts |
| REWRITE | .obsidian/\* | Gitignore plugin data.json files (instance-specific) |
| SCRUB | 20 files with gato3/gatoaocubo refs | Replace with generic `your-org` or `cex-maintainer` |

#### Scrub rules for personal references

| File category | Action |
|---------------|--------|
| TRADEMARK.md, CODE_OF_CONDUCT.md | KEEP: legitimate author attribution |
| Marketing demos, outreach templates | REPLACE: `gato3` -> `your-brand`, `gatoaocubo` -> `your-org` |
| Specs, tools, config | REPLACE: hardcoded names -> `{{BRAND_AUTHOR}}` or generic |
| .cex/runtime/\* | SKIP: gitignored runtime state |

## Config Surface

```yaml
# nucleus_models.yaml -- NEW section (replaces preflight.local/cloud with unified chain)
secretariat:
  enabled: true
  timeout_seconds: 30
  intent_confidence_threshold: 0.60
  fallback_chain:
    - provider: ollama
      model: cex-student
      cost: free
      capabilities: [intent, iso_ranking, context_selection]
    - provider: ollama
      model: qwen3:8b
      cost: free
      capabilities: [intent, iso_ranking, context_selection]
    - provider: anthropic
      model: claude-haiku-4-5-20251001
      cost: low
      requires_key: ANTHROPIC_API_KEY
      capabilities: [intent, iso_ranking, context_selection]
    - provider: google
      model: gemini-2.5-flash
      cost: free
      requires_key: GEMINI_API_KEY
      capabilities: [intent, iso_ranking, context_selection]
    - provider: local
      model: cex_intent_resolver
      cost: zero
      capabilities: [intent]
  targets:
    max_isos_per_build: 5
    max_kcs_per_build: 3
    max_context_tokens: 15000
```

## cex_secretariat.py API

```python
# Public API -- all functions return structured dicts, never raise on provider failure

def probe_providers() -> List[Dict]:
    """Return available providers with health status. CLI: --probe"""

def resolve_provider(capability: str = "intent") -> Dict:
    """Pick best available provider from fallback chain for given capability."""

def classify_intent(text: str) -> Dict:
    """Resolve user text to {kind, pillar, nucleus, verb, confidence, provider}.
    Tries regex first. If confidence < threshold, escalates to LLM provider."""

def rank_isos(kind: str, task_text: str) -> List[Dict]:
    """Return top-N ISOs ranked by relevance to task. Fallback: stage filter."""

def select_context(kind: str, task_text: str) -> List[Dict]:
    """Return top-N KCs/examples ranked by relevance. Fallback: TF-IDF."""
```

## Provider Communication Protocol

Every provider gets the SAME prompt format. Output is parsed into the same schema.

```
# Intent classification prompt (sent to any provider):
Classify this user request into CEX taxonomy.
Request: "{text}"
Return JSON: {"kind": "...", "pillar": "P0X", "nucleus": "N0X", "verb": "..."}
Only use kinds from the 300-kind registry. If unsure, return {"kind": null}.
```

Provider-specific adapters:
- Ollama: HTTP POST to /api/chat, parse JSON from response
- Anthropic: Messages API, parse JSON from content
- Google: GenerateContent, parse JSON from response
- Local: call resolve_intent() directly, wrap in same schema

## Graceful Degradation (DP2)

```python
# In resolve_provider():
for entry in fallback_chain:
    if _probe(entry):
        return entry
    if first_miss and entry["model"] == student_model:
        log.warning("[secretariat] cex-student not available, falling back to %s", next_model)
        first_miss = False
# All providers down:
return {"provider": "local", "model": "cex_intent_resolver", "degraded": True}
```

System ALWAYS works. Quality degrades gracefully: fine-tuned > generic LLM > regex.

## Done When

- [ ] `python _tools/cex_secretariat.py --probe` shows available providers
- [ ] `python _tools/cex_secretariat.py --classify "build a landing page"` returns correct tuple
- [ ] `python _tools/cex_secretariat.py --rank-isos circuit_breaker "payment timeout"` returns top 5
- [ ] Works with ONLY regex (no Ollama, no API keys)
- [ ] Works with ONLY Haiku (cloud-only user)
- [ ] Works with ONLY cex-student (local-only user)
- [ ] /plan uses classify_intent() for sub-task classification
- [ ] /mission uses rank_isos() + select_context() for handoff optimization
- [ ] 5-sample CI eval passes on _data/ft/ PR changes
- [ ] gato3.ps1, cex-main.ps1, orphan file deleted
- [ ] Personal refs scrubbed from 20 files (TRADEMARK/COC excluded)
- [ ] README documents secretariat tier + student model
- [ ] All tests pass: `python -m pytest _tests/test_secretariat.py`
