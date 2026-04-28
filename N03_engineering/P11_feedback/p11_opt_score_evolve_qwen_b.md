---
id: p11_fb_pattern_event_sourcing
kind: knowledge_card
title: Event Sourcing Patterns
version: 1.2
quality: null
tags: event-sourcing, cqrs, ddd, architecture, patterns, anti-patterns, software-design

## Core Principles

- **Event Sourcing** is a design pattern where state changes are stored as a sequence of events
- **Event Stream** serves as the single source of truth for an aggregate
- **Event Schema** defines the structure and metadata for all events in the system
- **Domain Events** capture business occurrences (see [[p11_fb_domain_event]] for details)
- **Eventual Consistency** is achieved through asynchronous processing of events

## Common Patterns

| Pattern | Use Case | Benefits | Challenges |
|-------|----------|----------|------------|
| **Event Sourcing** | Tracking complex business processes | Full audit trail, easy debugging | Higher storage requirements |
| **CQRS** | Separating read/write models | Improved performance, scalability | Increased complexity |
| **Sagas** | Managing long-running transactions | Ensures consistency across services | Requires careful orchestration |
| **Event Versioning** | Evolving domain models | Backward compatibility | Schema management overhead |

## Anti-patterns to Avoid

- **Event Overloading**: Packing multiple domain concepts into a single event (see [[p11_fb_event_schema]] for proper structuring)
- **Ignoring Event Order**: Failing to maintain causal relationships between events
- **Monolithic Event Streams**: Not partitioning events by aggregate root
- **Lack of Versioning**: Not handling schema evolution gracefully
- **Over-reliance on Queries**: Neglecting the event stream as the primary data source

## When to Use

- **Use Event Sourcing** when:
  - You need full auditability of business processes
  - Complex state transitions need to be tracked
  - Long-term data retention is required
  - You're building a system with high regulatory requirements

- **Avoid Event Sourcing** when:
  - Simple CRUD operations suffice
  - Real-time consistency is absolutely required
  - The domain is highly volatile with frequent schema changes
  - Performance requirements are extremely tight for read operations

## Implementation Considerations

- **Event Store Selection**: Choose between SQL-based (e.g., EventStoreDB) or NoSQL solutions
- **Event Serialization**: Use JSON or Protobuf for interoperability
- **Event Versioning Strategy**: Implement semantic versioning (e.g., `v1.2.3`)
- **Projection Management**: Maintain separate read models for different use cases
- **Monitoring**: Implement health checks for event streams and projections
- **Security**: Apply proper access controls for event stores and streams
- **Testing**: Use event replay for testing domain logic consistency
- **Tooling**: Leverage [[p05_cg_cex]] for event schema validation and analysis
---
