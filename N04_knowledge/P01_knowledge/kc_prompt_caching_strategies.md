---
id: kc_prompt_caching_strategies
kind: knowledge_card
8f: F3_inject
kc_type: domain_kc
pillar: P01
nucleus: n04
version: 1.0.0
created: "2026-04-28"
updated: "2026-04-28"
author: n04_knowledge
title: "Prompt Caching Strategies -- LLM Cost & Latency Reduction"
domain: prompt_caching
subdomain: llm_inference_optimization
tags: [prompt_caching, ttl, eviction, invalidation, cost_reduction, latency, inference]
tldr: "Prompt caching reuses cached completions for repeated prefixes or queries. Effective strategies require disciplined cache key design, TTL policy matched to content volatility, explicit invalidation triggers, and clear no-cache zones for dynamic or user-specific data."
keywords: [prompt caching, cache key, ttl, eviction, invalidation, hit rate, prefix cache, semantic cache, anthropic prompt caching, openai prompt caching]
density_score: null
quality: null
related:
  - p01_kc_prompt_cache
  - prompt-cache-builder
  - bld_knowledge_card_prompt_cache
  - p11_qg_prompt_cache
  - bld_orchestration_default
  - p05_cg_cex
  - p11_fb_prompt_cache
  - p11_fb_golden_test
  - p11_fb_ab_test_config
  - p11_fb_prompt_version
---
# Prompt Caching Strategies
> Cache the deterministic prefix; never cache the user-specific tail. Match TTL to content volatility, not gut feeling. Treat invalidation as a data lineage problem, not an afterthought.
## What Prompt Caching Is
Prompt caching stores LLM completions keyed on the input prompt (or a prefix of it) so that repeated or near-identical requests skip re-tokenization and forward-pass compute. Two layers exist in production:
- **Provider-native** (OpenAI, Anthropic, vLLM prefix caching, SGLang RadixAttention) -- automatic or breakpoint-driven, bills at a discount.
- **Application-level** (Redis, SQLite, in-memory) -- full prompt+completion pairs, controlled by your code.
Both layers solve the same cost equation: amortize tokenization + KV-cache build over many hits. They fail for different reasons.
## Cache Key Design
The cache key is the contract. Get it wrong and you either thrash (no hits) or serve stale answers (bad hits).
| Method | How | Hit profile | Failure mode |
|--------|-----|-------------|--------------|
| `hash_full(prompt)` | SHA256 of full prompt string | Only exact repeats hit | Tiny variations (whitespace, timestamp) miss |
| `hash_prefix(system_prompt + tools + few_shot)` | Hash up to a stable prefix | High hit rate on shared prefixes | Tail differences invisible -- careful what you cache |
| `semantic(embedding(prompt), threshold=0.95)` | Vector similarity match | Hits near-paraphrases | False hits when intent differs but wording rhymes |
| `composite(prefix_hash, user_id, role)` | Namespaced prefix | Per-tenant isolation | Larger key space, more memory |
Rules of thumb:
- Strip non-semantic noise (timestamps, request IDs, trailing whitespace) before hashing.
- Namespace by `model_id` + `tools_hash` + `system_prompt_version`. A model upgrade should not poison the cache.
- For multi-tenant apps, always include `tenant_id` -- never share completions across customers.
## TTL Policy
TTL must match the volatility of the underlying content, not engineering convenience.
| Content type | Recommended TTL | Why |
|--------------|-----------------|-----|
| System prompts, tool schemas | 1 hour - 24 hours | Stable across deploys; invalidate on version change |
| Few-shot examples, RAG context | 5 - 60 minutes | Knowledge base updates; bound staleness |
| Code snippets, doc lookups | 1 - 5 minutes | High repeat rate, moderate freshness need |
| User-personalized completions | Do not cache | Cross-user leakage risk |
| Real-time data lookups | Do not cache | Defeats freshness contract |
Tiered TTL pattern: short TTL for tail content (user query), long TTL for prefix (system + tools). Provider caches like Anthropic naturally enforce this -- only the prefix earns the discount.
## Invalidation Triggers
| Trigger | When it fires | Effect |
|---------|---------------|--------|
| TTL expiry | Clock-based | Entry evicted; next call recomputes |
| Content version bump | Knowledge artifact updated, version field incremented | All entries keyed on that version namespace evicted |
| Schema change | Tool definition or output schema changes | Namespace bump invalidates all prefix-cached entries |
| Manual flush | Operator runs cache flush | Used for incident response or after silent corruption |
| Dependency change | RAG source re-indexed | Targeted eviction by source_id |
Invalidation done wrong is the most expensive bug in caching. Best practice: tie cache key namespace to the version of every artifact the prompt depends on. When any of those bumps, the cache entry naturally becomes unreachable -- no explicit eviction needed.
## Cost Savings Estimation
Anthropic and OpenAI publish discount rates; below is the back-of-envelope math.
| Provider | Cache write cost | Cache read cost | Break-even hits |
|----------|------------------|-----------------|-----------------|
| Anthropic prompt caching | 1.25x base input | 0.10x base input | 2 hits within 5min TTL |
| OpenAI prompt caching | Free (automatic) | 0.50x base input | 1 hit (auto, no write penalty) |
| Application Redis cache | Storage + roundtrip | Storage + roundtrip | Depends on prompt size; >2KB usually wins |
Realistic savings for an agent with stable system prompt (~3000 tokens) and 100 calls/min:
- Without cache: 3000 * 100 * 60 * 24 = 432M input tokens/day on prefix.
- With Anthropic cache (90% hit rate): 432M * 0.10 + 43M = ~86M billed equivalent. ~80% input cost reduction.
Latency wins are similar magnitude: ~30-50% reduction on first-token time when prefix is large.
## When NOT to Cache
| Scenario | Why caching fails |
|----------|-------------------|
| User-specific personalization in the prompt | Cross-user leakage; PII risk |
| Time-sensitive data (stock price, weather, news) | Stale answer is worse than slow answer |
| Adversarial input (red team, security testing) | Cached responses leak prior probes |
| Streaming with tool calls mid-stream | Cache layer must support partial-prompt resume; most do not |
| Single-use prompts (one-off audits, migrations) | Cache write cost > zero hits = pure overhead |
| Highly variable prompts (new sessions, free-form chat tail) | Hit rate too low to amortize storage |
| Compliance-restricted data (HIPAA, GDPR-restricted) | Audit trail and right-to-erasure obligations |
The honest test: if the same input would not be issued at least twice within the TTL window, do not cache it.
## Decision Tree
- IF prefix is stable (system + tools + few_shot) AND >100 calls/day THEN enable provider-native prefix caching.
- IF cross-instance reuse needed THEN backend=redis with namespace per `tenant_id`+`model_version`.
- IF freshness SLA <60s THEN do not cache; profile reveals caching saves <5% in this regime.
- IF content involves PII or per-user state THEN never cache; document the no-cache zone in `prompt_template`.
- IF query volume <10/hour AND prompt size <500 tokens THEN cache write cost likely exceeds savings; skip.
- DEFAULT: provider-native prefix caching for stable prefix; no application cache; TTL=300s; invalidation tied to artifact version.
## Operational Anti-Patterns
| Anti-Pattern | Why it fails | Fix |
|--------------|--------------|-----|
| Cache everything reflexively | Unique queries pollute cache, low hit rate, wasted memory | Cache only when expected_repeats >= 2 within TTL |
| No version namespace | Model upgrade or prompt rev silently serves stale completions | Namespace key with `model_id` + `prompt_version` + `tools_hash` |
| TTL = forever | Drift accumulates; quality degrades undetected | Cap TTL at 24h even for "stable" content; force periodic refresh |
| Hit rate not monitored | Silent regression when key design breaks | Emit `cache_hit_rate` metric per prompt_template; alert on >20% drop |
| Test fixtures in same cache as prod | CI runs poison or warm prod cache | Separate namespace by environment |
## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_prompt_cache]] | upstream | 0.62 |
| [[prompt-cache-builder]] | sibling | 0.55 |
| [[bld_knowledge_card_prompt_cache]] | sibling | 0.50 |
| [[p11_qg_prompt_cache]] | downstream | 0.48 |
| [[bld_orchestration_default]] | related | 0.27 |
| [[p05_cg_cex]] | related | 0.27 |
| [[p11_fb_prompt_cache]] | related | 0.25 |
| [[p11_fb_golden_test]] | related | 0.25 |
| [[p11_fb_ab_test_config]] | related | 0.25 |
| [[p11_fb_prompt_version]] | related | 0.24 |
