---
quality: 8.0
quality: 7.6
id: n00_user_model_manifest
kind: knowledge_card
8f: F3_inject
pillar: P10
nucleus: n00
title: "User Model -- Canonical Manifest"
version: 1.0.0
tags: [manifest, user_model, p10, n00, archetype, template, honcho, dialectic]
density_score: 0.92
updated: "2026-04-22"
related:
 - bld_schema_user_model
 - user-model-builder
 - kc_user_model
 - bld_collaboration_user_model
 - bld_architecture_user_model
---

<!-- 8F: F1=knowledge_card P10 F2=user-model-builder F3=kc_kind_origin+honcho F4=plan F5=scan F6=produce F7=gate F8=save -->

## Purpose
A user_model stores a cross-session dialectic representation of a single human peer --
their preferences, working style, inferred intent, and accumulated context. It implements
the Honcho dialectic pattern (plastic-labs/honcho): per-turn insight generation written
back to a durable Collection so agents can query the user's mental model via NL at any time.

## Pillar
P10 -- memory

## Schema (key fields)
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | string | yes | Unique peer identifier (`um_{{peer_id}}`) |
| kind | string | yes | Always `user_model` |
| pillar | string | yes | Always `P10` |
| title | string | yes | Human-readable peer name |
| peer_id | string | yes | Canonical peer identifier (workspace-scoped) |
| workspace | string | yes | Tenant namespace for multi-tenancy isolation |
| storage.primary | enum | yes | `sqlite` (default), `pgvector`, `turbopuffer`, `lancedb` |
| storage.fallback_chain | list | yes | Ordered fallback: [sqlite, turbopuffer, lancedb] |
| dialectic.pre_response_insight | bool | yes | Query user model before generating response |
| dialectic.post_response_derive | bool | yes | Write derived conclusions back after response |
| dialectic.compaction_cadence_turns | int | yes | How many turns between Collection compaction |
| collections | list | yes | Named fact groups: preferences, working_style, context_history |
| retention.messages_ttl_days | int | yes | Message retention in days (default 365) |
| retention.derived_facts_ttl_days | int\|null | yes | null = keep derived facts forever |
| version | semver | yes | Artifact version |
| quality | float\|null | yes | null until peer-reviewed |

## When to use
- When an agent must adapt its behavior across sessions based on learned user preferences
- When building personalized copilots that remember working style, communication preferences, and domain context
- When implementing the Honcho dialectic loop: pre-response insight injection + post-response fact derivation

## Builder
`archetypes/builders/user-model-builder/`

Run: `python _tools/cex_8f_runner.py "your intent" --kind user_model --execute`

## Template variables (open for instantiation)
- `{{peer_id}}` -- unique identifier for this user/peer
- `{{workspace_id}}` -- tenant namespace
- `{{NUCLEUS_ROLE}}` -- which nucleus owns this peer record
- `{{SIN_LENS}}` -- cultural DNA driving adaptation behavior

## Example (minimal)
```yaml
---
id: um_alice_main
kind: user_model
pillar: P10
peer_id: alice
workspace: cex_default
storage:
 primary: sqlite
 fallback_chain: [sqlite, turbopuffer, lancedb]
 pgvector_enabled: false
dialectic:
 pre_response_insight: true
 post_response_derive: true
 compaction_cadence_turns: 50
collections:
 - name: preferences
 - name: working_style
 - name: context_history
retention:
 messages_ttl_days: 365
 derived_facts_ttl_days: null
version: 1.0.0
quality: null
tags: [user_model, honcho, dialectic, P10]
---
```

## Related kinds
- `entity_memory` (P10) -- any named entity; user_model is THE HUMAN specifically
- `session_state` (P10) -- single session snapshot; user_model is cross-session
- `memory_architecture` (P10) -- the whole memory stack; user_model is one layer
- `agent_profile` (P08) -- describes the AI agent; user_model describes the HUMAN
- `episodic_memory` (P10) -- event log; user_model is derived facts about the person

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bld_schema_user_model]] | related | 0.70 |
| [[user-model-builder]] | related | 0.57 |
| [[kc_user_model]] | sibling | 0.52 |
| [[bld_collaboration_user_model]] | downstream | 0.52 |
| [[bld_architecture_user_model]] | upstream | 0.51 |
