---
id: p04_webhook_whatsapp_bridge
kind: webhook
8f: F5_call
name: whatsapp_bridge
protocol: REST
direction: bidirectional
auth: session
pillar: P04
version: 3.0.0
created: 2026-03-24
author: builder_agent
quality: 9.0
tags: [connector, whatsapp, bridge, messaging]
updated: "2026-04-07"
domain: "tool integration"
title: "Webhook Whatsapp Bridge"
density_score: 0.92
tldr: "Defines webhook for webhook whatsapp bridge, with validation gates and integration points."
related:
  - n00_webhook_manifest
  - db-connector-builder
  - bld_knowledge_card_connector
  - webhook-builder
  - bld_collaboration_webhook
---

# Connector: whatsapp_bridge

## Service Contract
1. Service: WhatsApp via whatsapp-web.js (Node.js, port 3847)
2. Mode: bidirectional (REST send + webhook receive)
3. Auth: QR code first run, LocalAuth session persistence after

## Data Mapping
| External Field | Internal Field | Rule |
|----------------|----------------|------|
| msg.body | text | UTF-8, max 4096 chars |
| msg.hasMedia | audio_path | Download OGG to data/ |
| msg.from | sender_id | number@c.us or group@g.us |

## Failure Handling
1. Retry: 3 attempts, exponential backoff
2. Fallback: Queue if disconnected, flush on reconnect
3. Rate limit: 20 msgs/min sliding window

## Metadata

```yaml
id: p04_webhook_whatsapp_bridge
pipeline: 8F
scoring: hybrid_3_layer
```

```bash
python _tools/cex_score.py --apply p04-webhook-whatsapp-bridge.md
```

## Properties

| Property | Value |
|----------|-------|
| Kind | `webhook` |
| Pillar | P04 |
| Domain |  |
| Pipeline | 8F (F1-F8) |
| Scorer | cex_score.py |
| Compiler | cex_compile.py |
| Retriever | cex_retriever.py |
| Quality target | 9.0+ |
| Density target | 0.85+ |

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[n00_webhook_manifest]] | related | 0.25 |
| [[db-connector-builder]] | related | 0.24 |
| [[bld_knowledge_card_connector]] | upstream | 0.23 |
| [[webhook-builder]] | related | 0.23 |
| [[bld_collaboration_webhook]] | related | 0.23 |
