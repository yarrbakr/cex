---
id: kc_event_sourcing_patterns
kind: knowledge_card
title: Event Sourcing Patterns
version: 1.0.0
quality: null
tags: [event-sourcing, cqrs, ddd, architecture, patterns, persistence, eventual-consistency]
related:
  - bld_collaboration_event_schema
  - bld_collaboration_state_machine
  - p01_kc_signal
  - p01_kc_domain_event
  - bld_knowledge_card_event_stream
  - bld_manifest_process_manager
  - bld_kc_domain_event
  - bld_rules_domain_event
  - bld_architecture_process_manager
  - bld_architecture_domain_event
---

## Overview

*   Event sourcing: persists state changes as immutable events.
*   State derived by folding event log.
*   Refs: [[p01_kc_domain_event]] (shape), [[bld_collaboration_event_schema]] (schema).

## Core Components

| Component | Responsibility | Common Implementations |
|-----------|---------------|------------------------|
| event store | append-only log per aggregate | EventStoreDB, Kafka, Postgres + outbox |        
| event handlers | react to events, update read models | consumer groups, async workers |
| projections | derive queryable views | materialized views, denormalized tables |
| snapshot store | periodic cache for replay bound | Redis, S3, dedicated table |
| process manager | drive long-running workflows | sagas, state machines |

## Patterns

| Pattern | Use Case | Tradeoff |
|---------|----------|----------|
| pure event sourcing | full audit, replay, time travel | replay cost grows with log length |
| snapshot + events | bound replay window | snapshot invalidation on schema change |
| event sourcing + CQRS | independent scaling of read/write | added projection latency |
| outbox pattern | guarantee event publish with DB write | requires relay process |
| temporal queries | answer "state at time T" | only available with retained log |

## Anti-Patterns
*   Mutating historical events.
*   Using event log as query store.
*   Event payload coupled to current model (no versioning).
*   Skipping idempotency keys (replay side-effects).
*   Snapshots as source of truth (events are authoritative).

## When to Use
*   Audit/compliance, time travel, event sequence critical, microservice integration.

## When NOT to Use
*   CRUD apps (overhead), strong-consistency reads, teams lack replay/projection maturity.

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_collaboration_event_schema]] | related | 0.38 |
| [[bld_collaboration_state_machine]] | related | 0.31 |
| [[p01_kc_signal]] | sibling | 0.31 |
| [[p01_kc_domain_event]] | sibling | 0.29 |        
| [[bld_knowledge_card_event_stream]] | sibling | 0.28 |
| [[bld_manifest_process_manager]] | sibling | 0.27 |
| [[bld_kc_domain_event]] | sibling | 0.27 |        
| [[bld_rules_domain_event]] | related | 0.26 |     
| [[bld_architecture_process_manager]] | sibling | 0.23 |
| [[bld_architecture_domain_event]] | related | 0.23 |
