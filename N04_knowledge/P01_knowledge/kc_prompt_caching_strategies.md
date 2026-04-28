---
id: kc_prompt_caching_strategies
kind: knowledge_card
pillar: P01
nucleus: N04
title: Prompt Caching Strategies for LLM Applications
version: 1.0
quality: null
tags: [llm, caching, performance, cost-optimization]
---

## Overview

Prompt caching is a technique that caches frequently-used system prompts, instructions, and context tokens to reduce API costs and latency. Modern LLM providers (Claude, OpenAI, Gemini) support prompt caching via ephemeral cache keys and configurable TTLs. Strategic caching can reduce token costs by 10-50% and latency by 200-500ms per request.

## Cache Key Design

Cache keys are deterministic hashes of the prompt+system content. Design principles:

| Principle | Application | Trade-off |
|-----------|-------------|-----------|
| **Stability** | Version system prompts; include version in key | Invalidate rarely; cache misses on version bump |
| **Granularity** | Cache at the "role" level, not per-user | Larger cache hit ratio; shared context across users |
| **Entropy** | Exclude user-specific data (IDs, timestamps) | Manual cache invalidation; don't cache PII |
| **Determinism** | Sort instruction sets alphabetically; freeze JSON | Reproducible hashes; easier to debug collisions |

**Decision matrix:**

```
Is this content reused across 50+ requests/day?
  YES  -> Cache at role granularity (F1_code_review_agent)
  NO   -> No caching; cost savings < storage overhead

Is this content versioned (agent_card v1.2)?
  YES  -> Include version in key; pin to stable release
  NO   -> Hash entire content; cache expires on any change
```

## TTL Policies

Time-to-live controls when a cached prompt is considered stale. Recommended values:

| Content Type | Recommended TTL | Rationale |
|--------------|-----------------|-----------|
| System prompts (static) | 604800 (7 days) | Rarely change; stable foundation |
| Agent role descriptions | 86400 (1 day) | May tune persona; weekly refresh |
| Context libraries (RAG indices) | 3600 (1 hour) | User data may update; hourly sync |
| User-specific instructions | 300 (5 min) | Personalized; quick invalidation |
| Temporary templates (A/B test) | 60 (1 min) | Experimental; rapid iteration |

Set TTL too high and you cache stale instructions. Set it too low and you lose cost savings (no cache hits).

## Invalidation Triggers

When to manually clear the cache:

1. **Version upgrade** — Agent card v1.2 released; clear cache, new version gets new key
2. **Instruction refinement** — System prompt edited based on user feedback
3. **Security update** — New guardrails added; don't rely on old cached instructions
4. **Model change** — Switching from Claude 3.5 to 4.0; test instructions on new model first
5. **Persona shift** — Brand voice changed (formal to casual); flush all role caches

Automate via CI/CD: on `agent_card.md` commit, trigger `python _tools/cex_cache_invalidate.py --kind agent --nucleus N03`.

## Cost Savings Estimates

Baseline: 10,000 requests/day, avg 2,000 tokens per request, 0.003 $/1K input tokens.

| Scenario | Cached Tokens | Cache Hit Ratio | Daily Savings |
|----------|---------------|-----------------|---------------|
| No caching | 0 | 0% | $0 |
| Static system prompts (1200 tokens) | 1200 | 95% | $22.80/day |
| Agent roles + instructions (3000 tokens) | 3000 | 85% | $51.00/day |
| Full context stack (5000 tokens) | 5000 | 70% | $70.00/day |

At 70% hit ratio + 5000 cached tokens, you save **$2,100/month**. ROI on cache infrastructure is 3-4 weeks.

## When NOT to Cache

1. **User-specific context** — Never cache personal data (email, account ID, browsing history). PII goes in ephemeral context, not cache.
2. **Real-time market data** — Stock prices, weather, sports scores expire within seconds. Cache TTL mismatched to data freshness.
3. **Security credentials** — API keys, auth tokens, session IDs must NEVER be cached (even with TTL). Use secret management.
4. **Transient state** — Conversation history, temporary flags, debugging breadcrumbs. Don't pollute cache with per-session noise.
5. **Large dynamic embeddings** — RAG indices that update hourly. Cache overhead > freshness benefit.

Instead: use **prompt parameters** for dynamic content (passed fresh on each call) and **cache only the stable scaffold** (system prompt, role definition, guidelines).

## Implementation Checklist

- [ ] Identify cacheable content (system prompt, agent roles, instruction sets)
- [ ] Compute cache key: `sha256({content_version}_{content_hash})`
- [ ] Set TTL based on content freshness requirements (7 days for stable, 1 hour for dynamic)
- [ ] Test cache hit ratio in staging (target >= 85% for production cost savings)
- [ ] Monitor cache hit/miss via provider dashboard (Claude: Billing > Tokens; OpenAI: Usage)
- [ ] Automate invalidation on content updates (pre-commit hook or CI/CD)
- [ ] Measure latency reduction (P50 before/after, target 200-300ms improvement)
- [ ] Document cache policy per agent (cache_ttl, cache_key, invalidation event)

## Related Artifacts

[[p11_fb_prompt_cache]] -- Technical configuration for prompt_cache kind
[[agent_card_engineering_nucleus]] -- Example: N03 agent card (cacheable system prompt)
