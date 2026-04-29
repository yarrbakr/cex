---
id: p04_client_cexai_signals
kind: api_client
pillar: P04
title: "CEXAI Signals API Client"
version: "1.0.0"
quality: null
protocol: rest
base_url: "https://api.cexai.internal/v1"
auth_type: api_key
density_score: 0.87
domain: "CEXAI stress test"
tags: [api_client, rest, signals, cexai, stress_test]
tldr: "REST client spec for CEXAI internal signals API -- signal CRUD with api_key auth and backoff retry."
related:
  - [[api-client-builder]]
  - [[p01_kc_api_client]]
---

## Endpoints
- `list_signals` `GET /signals` -> `signal[]`
- `get_signal` `GET /signals/{signal_id}` -> `signal`
- `create_ack` `POST /signals/{signal_id}/acks` -> `ack`

## Auth
Type: `api_key`
Header: `X-API-Key`
Value: `$ENV_API_KEY`
Never hardcode secrets.

## Rate Limiting
Limit: `120 req/min`
On `429`: exponential backoff with jitter, start `500ms`, cap `8s`.

## Error Handling
| Class | Behavior |
|---|---|
| `4xx` | fail; surface validation/auth details |
| `429` | retry with backoff; honor `Retry-After` |
| `5xx` | retry_with_backoff; max 3 attempts |
| network/timeout | transient=retry; log request id |