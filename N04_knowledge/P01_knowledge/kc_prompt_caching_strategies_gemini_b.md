---
id: kc_prompt_caching_strategies
kind: knowledge_card
title: Prompt Caching Strategies for LLM Applications
version: 1.0.0
quality: null
tags: [prompt-caching, optimization, cost-reduction, llm, infrastructure]
---

## Overview

Prompt caching is a critical optimization technique for LLM applications, designed to prevent redundant API calls by storing and reusing responses to identical or semantically similar prompts. This strategy is essential for managing operational costs and improving application responsiveness, often achieving typical cost reductions of 50-90% on cache hits.

## Cache Key Design

| Strategy        | Key Components                                           | Pros                                                | Cons                                                        |
| :-------------- | :------------------------------------------------------- | :-------------------------------------------------- | :---------------------------------------------------------- |
| Exact Match     | Full prompt string, user ID, model version               | Simple, guaranteed accuracy                         | Low hit rate for minor variations or parameter changes      |
| Prefix Match    | Fixed prompt prefix, variable suffix, model parameters | Higher hit rate than exact match for structured inputs | Still sensitive to suffix changes, may miss semantic matches |
| Semantic Hash   | Prompt embeddings, context embeddings, model parameters  | Captures semantic similarity, high hit rate         | Computationally intensive, requires embedding models, tuning |
| Template-Based  | Prompt template structure, key-value pairs for slots     | Robust for structured prompts, good for dynamic data  | Requires careful template design, struggles with unstructured |

## TTL Policies

| Policy      | TTL Range     | Best For                                        | Risk                                                                  |
| :---------- | :------------ | :---------------------------------------------- | :-------------------------------------------------------------------- |
| Aggressive  | 1-5 minutes   | Rapidly changing data, short-lived user sessions | Cache misses for slightly older but still valid information           |
| Moderate    | 5-30 minutes  | Frequently accessed but not real-time data      | Stale data if underlying facts change within the TTL period           |
| Conservative| 1 hour+       | Stable, infrequently changing factual data      | High risk of stale data, potentially infrequent cache hits            |
| Adaptive    | Dynamic       | Complex scenarios, varying data freshness needs | Complex to implement and tune correctly, potential for misconfiguration |

## Invalidation Triggers

*   Updates to underlying data sources (e.g., database records, document corpus changes).
*   Changes in the LLM model version, parameters, or system configuration.
*   User explicitly requests a fresh response or provides feedback indicating staleness.
*   Significant shifts in the user's session context or conversational history.
*   Detection of data drift, degradation, or inconsistencies in cached content.
*   Scheduled cache refreshes for specific data types or categories.
*   Schema changes in structured prompts, templates, or expected output formats.

## Cost Savings Estimates

| Provider                 | Cache Hit Rate                                 | Cost Reduction | Implementation Effort |
| :----------------------- | :--------------------------------------------- | :------------- | :-------------------- |
| Anthropic (with `cache_control`) | ~90%                                           | ~90%           | Moderate              |
| OpenAI                   | High (for identical prefixes)                  | Variable       | Low (automatic)       |
| Self-hosted (Redis/Memcached) | High (customizable via key strategy)           | High           | High (infra management) |

## When NOT to Cache

*   Prompts requiring highly dynamic, real-time, or user-specific contextual data.
*   Requests for information that changes by the second (e.g., live stock prices, breaking news, current sensor readings).
*   Personalized recommendations, tailored responses, or user-generated content where uniqueness is paramount.
*   Workloads with very low prompt repetition, or where queries are primarily unique and one-off.
*   When the computational cost of generating the prompt is negligible compared to cache lookup overhead and maintenance.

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
