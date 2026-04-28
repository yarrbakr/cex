---
id: kc_event_sourcing_patterns
kind: knowledge_card
pillar: P08
title: Event Sourcing Patterns
version: 1.0.0
quality: null
tags: [architecture, event-sourcing, cqrs, ddd, distributed-systems]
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
Event sourcing is a pattern where state changes are stored as a sequence
of immutable events. Instead of storing only the current state, you store
every event that produced it. The current state is derived by replaying
events; any past state can be reconstructed by replaying up to a point in
time. This trades storage for auditability, temporal queries, and the
ability to evolve read models without losing history.
## Core Components
| Component | Responsibility | Typical implementation |
|-----------|----------------|------------------------|
| Event store | Append-only durable log of events | EventStoreDB, Kafka, PostgreSQL append table |
| Aggregate | Validates commands, emits events | Domain object loaded by replaying its event stream |
| Projection | Builds read model from events | Materialized view, search index, denormalized table |
| Snapshot | Periodic state cache to bound replay cost | Stored every N events per aggregate |
| Process manager | Reacts to events, issues new commands | Orchestrates long-running flows ([[bld_manifest_process_manager]]) |
The write side appends events; the read side ([[p01_kc_domain_event]] +
projections) consumes them asynchronously, so reads are eventually
consistent with writes.
## Patterns and Trade-offs
| Pattern | When to use | Caution |
|---------|-------------|---------|
| Pure event sourcing | Audit-critical, temporal queries, reversible history | Steep learning curve, replay performance, schema evolution |
| Snapshot + events | Aggregates with long histories | Snapshots add storage and consistency complexity |
| CQRS over events | Different shapes for read vs write | Two models to keep in sync, eventual consistency |
| Event-carried state | Loose coupling between services | Larger events, denormalization in transit |
| Outbox pattern | Atomic publish + write | Requires polling or change-data-capture |
The most common failure mode is treating events as messages instead of
facts: events are immutable historical record. Renaming or deleting an
event after publish is not allowed; you version (V1, V2) and upcast
during read. [[bld_collaboration_event_schema]] captures schema-evolution
rules and [[bld_collaboration_state_machine]] documents the state
transitions an aggregate can express through its events.
## Operational Concerns
| Concern | Mitigation |
|---------|------------|
| Replay cost grows with history | Snapshots every N events, or per-aggregate checkpointing |
| Schema evolution | Versioned event types + upcasters at read time |
| Cross-aggregate consistency | Process managers + sagas, never a single transaction |
| Privacy / GDPR | Crypto-shredding (encrypt sensitive payload, drop key to "delete") |
| Observability | [[p01_kc_signal]] events feed metrics + tracing alongside domain events |
## When NOT to Use
Event sourcing is not free. Avoid it when current state is the only thing
that matters, when audit history is satisfied by a transaction log, when
the team has no DDD experience, or when read models are simple and
frequently change schema. CRUD plus an audit table is often the right
answer.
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
