---
package_type: f6_prompt_package
task_id: T01
target_kind: knowledge_card
target_pillar: P01
target_nucleus: N04
target_path: N04_knowledge/P01_knowledge/kc_prompt_caching_strategies.md
builder_isos_loaded: 12
context_sources: 3
density_target: 0.85
max_bytes: 8192
related:
  - p01_kc_caching
  - p01_kc_prompt_cache
  - prompt-cache-builder
  - bld_collaboration_prompt_cache
  - ex_knowledge_card_prompt_caching
  - bld_knowledge_card_prompt_cache
  - n00_prompt_cache_manifest
  - p10_lr_prompt_cache_builder
  - p11_qg_citation
  - p11_qg_golden_test
---

## IDENTITY (from F2 BECOME)

You are a knowledge-card-builder. Your role is to produce a structured knowledge
artifact that captures expertise in a searchable, referenceable format.
Sin lens: Knowledge Gluttony -- completeness over brevity. Every fact matters.

Builder contract: frontmatter with id/kind/title/version/quality:null/tags,
body with >= 4 sections, at least 1 table, at least 2 wikilinks, density >= 0.85.

## CONTEXT (from F3 INJECT)

### Domain knowledge:
- Prompt caching is a technique to avoid redundant LLM API calls for identical/similar prompts
- Anthropic's prompt caching: cache_control breakpoints, 5-min TTL, ~90% cost reduction on cache hits
- OpenAI caching: automatic for identical prefixes, no explicit control
- Key decisions: cache key granularity, TTL strategy, invalidation policy, cost accounting

### Related artifacts in this codebase:
- [[p11_fb_prompt_cache]] -- feedback artifact on prompt caching
- [[p10_lr_chain_builder]] -- learning record about chain building
- [[p03_pc_cex_universal]] -- prompt compiler (uses caching internally)

## PLAN (from F4 REASON)

Sections: [Overview, Cache Key Design, TTL Policies, Invalidation Triggers,
           Cost Savings, When NOT to Cache, Related Artifacts]
Approach: fresh (no high-match template found)
Density target: 0.88
Estimated output: ~2500 bytes, 7 sections

## TEMPLATE (generate this artifact)

```markdown
---
id: kc_prompt_caching_strategies
kind: knowledge_card
title: Prompt Caching Strategies for LLM Applications
version: 1.0.0
quality: null
tags: [prompt-caching, optimization, cost-reduction, llm, infrastructure]
---

## Overview

[FILL: 2-3 sentences defining prompt caching and why it matters.
Include: what problem it solves, typical cost reduction range.]

## Cache Key Design

[FILL: Table with columns: Strategy | Key Components | Pros | Cons
Include at least 4 strategies: exact-match, prefix-match, semantic-hash, template-based]

## TTL Policies

[FILL: Table with columns: Policy | TTL Range | Best For | Risk
Include: aggressive (1-5min), moderate (5-30min), conservative (1h+), adaptive]

## Invalidation Triggers

[FILL: Bullet list of 5+ triggers that should invalidate cached prompts.
Include: schema change, context update, model version change, user feedback, drift detection]

## Cost Savings Estimates

[FILL: Table with columns: Provider | Cache Hit Rate | Cost Reduction | Implementation Effort
Include: Anthropic, OpenAI, self-hosted (Redis/Memcached)]

## When NOT to Cache

[FILL: Bullet list of 4+ scenarios where caching is harmful.
Include: dynamic user context, real-time data, personalized responses, low-repetition workloads]


## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_kc_caching]] | related | 0.43 |
| [[p01_kc_prompt_cache]] | related | 0.40 |
| [[prompt-cache-builder]] | related | 0.38 |
| [[bld_collaboration_prompt_cache]] | related | 0.38 |
| [[ex_knowledge_card_prompt_caching]] | related | 0.38 |
| [[bld_knowledge_card_prompt_cache]] | related | 0.37 |
| [[n00_prompt_cache_manifest]] | related | 0.31 |
| [[p10_lr_prompt_cache_builder]] | related | 0.29 |
| [[p11_qg_citation]] | related | 0.28 |
| [[p11_qg_golden_test]] | related | 0.28 |

## INSTRUCTIONS FOR GENERATOR

1. Fill every [FILL] section with concrete, factual content
2. Tables MUST have >= 3 data rows (header + 3+ rows)
3. Do NOT add sections beyond the template
4. Do NOT change frontmatter fields
5. Maintain density >= 0.85 (structured data > prose)
6. Total output should be 2000-4000 bytes
7. After generating, run: `python _tools/cex_compile.py {output_path}`
