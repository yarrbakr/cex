---
id: kc_event_sourcing_patterns
kind: knowledge_card
pillar: P01
nucleus: N04
title: Event Sourcing Patterns
version: 1.0
quality: null
tags: [architecture, event-sourcing, cqrs, domain-driven-design]
---

## Overview

Event sourcing is a pattern where state changes are stored as an immutable sequence of events. Instead of storing just the current state, you store all the events that led to that state. This allows you to reconstruct any past state by replaying events up to that point in time.

**Key insight:** The source of truth is the event log, not a mutable data store.

## Architecture Components

| Component | Responsibility | Example |
|-----------|-----------------|---------|
| **Event Store** | Persists all events in order (immutable log) | PostgreSQL append-only table |
| **Event Handlers** | React to events and update projections | Subscribe to EventPublished events |
| **Projections** | Denormalized views derived from events | User summary (name + account balance) |
| **Snapshots** | Cached state at a point in time | Save every 1000 events to avoid replay overhead |
| **Process Manager** | Coordinates workflows across multiple aggregates | Order placed → check inventory → reserve stock |

## CQRS Pattern (Write-Read Separation)

Event sourcing pairs naturally with CQRS (Command Query Responsibility Segregation):

- **Write side:** Accept commands, validate, emit events, persist to event store
- **Read side:** Subscribe to events, update projections asynchronously
- **Consistency model:** Eventually consistent between write and read

This separation enables:
- Independent scaling of write/read operations
- Different storage technologies per side (e.g., PostgreSQL writes, Elasticsearch reads)
- Rich query models without complex joins

**Tradeoff:** Eventually consistent data; must handle stale reads in UI.

## Snapshots and Optimization

Replaying 10,000 events to get current state is inefficient. Use snapshots:

```
State at t=0
  + 1000 events
  = Snapshot at t=1000
    + 500 new events
    = Current state at t=1500
```

**Snapshot strategy:**
- Take snapshot every N events (e.g., 1000)
- Store snapshot version + timestamp
- During replay: load latest snapshot, then replay events since snapshot
- Delete old snapshots (keep only recent 2-3)

## Challenges and Solutions

| Challenge | Impact | Solution |
|-----------|--------|----------|
| **Event versioning** | Old events may have outdated schemas | Version event types; use upcasters to transform old events |
| **Storage growth** | Event log grows unbounded | Archive old events; use event compaction |
| **Stale reads** | Client sees old projection data | Explicit refresh; display "last updated" timestamp |
| **Distributed tracing** | Hard to debug multi-aggregate workflows | Include correlation_id in every event |
| **Compliance/audit** | Long retention requirements | Keep full event log; separate from projections |

## When to Use Event Sourcing

**Good fit:**
- Complex domain logic (e.g., order fulfillment, insurance claims)
- Need full audit trail (regulatory requirement)
- Multiple aggregates coordinating via events
- Historical analysis (e.g., "show me all state changes for this account")

**Poor fit:**
- Simple CRUD operations (overengineering)
- Real-time strong consistency required (e.g., financial transfers)
- Massive data volumes without careful archival strategy

## Related Artifacts

[[p01_kc_domain_event]] -- Definition of domain events
[[bld_collaboration_event_schema]] -- Event schema design patterns
[[p01_kc_signal]] -- Signal semantics in CEX (related concept)
