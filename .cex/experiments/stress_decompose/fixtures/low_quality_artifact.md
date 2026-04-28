---
id: kc_event_sourcing_patterns
kind: knowledge_card
pillar: P01
title: Event Sourcing Patterns
version: 1.0.0
quality: null
tags: [event-sourcing, cqrs, ddd, architecture, patterns, persistence, eventual-consistency, replay, projections, snapshots]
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
* Event sourcing persists state changes as immutable events.
* State is derived by folding the event log rather than mutating a current-state row.
* Core references: [[p01_kc_domain_event]] for event shape and [[bld_collaboration_event_schema]] for schema design.
## Core Components
| Component | Responsibility | Common Implementations |
|-----------|---------------|------------------------|
| event store | append-only log per aggregate | EventStoreDB, Kafka, Postgres + outbox |
| event handlers | react to events and update read models | consumer groups, async workers |
| projections | derive queryable views from the stream | materialized views, denormalized tables |
| snapshot store | bound replay cost for long-lived aggregates | Redis, S3, dedicated table |
| process manager | drive long-running workflows across services | sagas, state machines |
## Patterns
| Pattern | Use Case | Tradeoff |
|---------|----------|----------|
| pure event sourcing | full audit trail, replay, time travel | replay cost grows with log length |
| snapshot + events | bound replay window | snapshot invalidation on schema change |
| event sourcing + CQRS | independent scaling of read and write paths | added projection latency |
| outbox pattern | guarantee publish with DB write | requires relay process |
| temporal queries | answer "state at time T" | only available with retained log |
## Anti-Patterns
* Mutating historical events.
* Using the event log as the query store.
* Coupling payloads to the current domain model with no versioning.
* Skipping idempotency keys for replayed side effects.
* Treating snapshots as the source of truth when events are authoritative.
## When to Use
* Audit or compliance requirements need a durable history.
* Time-travel debugging or replay is operationally valuable.
* Business logic depends on exact event sequence.
* Integration across bounded contexts benefits from emitted domain events.
## When Not to Use
* CRUD-heavy apps do not justify the operational overhead.
* Read paths require strict consistency with no projection lag.
* Teams lack maturity around replay, projection repair, and event versioning.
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
