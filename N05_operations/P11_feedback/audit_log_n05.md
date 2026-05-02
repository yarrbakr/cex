---
id: p11_al_n05_operations
kind: audit_log
8f: F8_collaborate
pillar: P11
title: "Audit Log Config -- N05 Operations"
version: "1.0.0"
created: "2026-04-17"
updated: "2026-04-17"
author: audit-log-builder
domain: operational-accountability
nucleus: N05
event_type: multi_category
log_level: info
quality: 9.1
tags: [audit_log, N05, compliance, dispatch]
tldr: "Immutable JSONL audit log for N05 -- 8 event types, 30-day retention, SOC2 CC6.1/CC7.1/CC11.2."
keywords: [event types, day retention, audit_log, compliance, dispatch, event catalog, entry schema, storage policy, compliance controls, sample entry]
density_score: 1.0
related:
  - p06_td_cex_types
  - sch_validator_n07
  - bld_schema_model_registry
  - p09_tc_nucleus_ipc
  - p06_evs_nucleus_signal
---

## Event Catalog

| event_type     | actor        | resource             | action           |
|----------------|--------------|----------------------|------------------|
| dispatch_event | N07/operator | nucleus + mission    | dispatch         |
| build_event    | nucleus      | file_path + kind     | create/modify    |
| signal_event   | nucleus      | signal_file          | signal_complete  |
| compile_event  | hook         | .md + .yaml          | compile          |
| quality_event  | cex_score   | artifact_path        | score/gate       |
| process_event  | dispatch.sh | PID + nucleus        | start/stop/crash |
| config_event   | operator     | config + field       | update           |
| git_event      | nucleus/N07 | repo + branch        | commit/push      |

## Entry Schema (JSONL)

Required fields per line (REJECTED if missing):

| field      | type   | notes                           | required |
|------------|--------|---------------------------------|----------|
| timestamp  | string | ISO 8601 ms UTC                 | true |
| event_type | string | enum from catalog               | true |
| actor      | string | nucleus_id or tool              | true |
| resource   | string | path, PID, or config key        | true |
| action     | string | dispatch/create/signal/score    | true |
| result     | string | success / fail / crash          | true |
| trace_id   | string | uuid4 links events in 8F run    | true |
| reproduction_evidence | string | command + git SHA + input hash to reproduce the event | true for fail/crash results |
| rollback_plan | string | command sequence to revert state OR "not_applicable: <reason>" | true for git_event/config_event/build_event with result=fail |
| approver | string | nucleus_id or user signature for high-risk actions | true for bypass/escalate events |

Optional: score, wave, session_id, exit_code, files_count, blast_radius_estimate.

## FAIL Conditions for Audit Log Entries

| FAIL trigger | Detection | Action |
|--------------|-----------|--------|
| Missing required field | `cex_doctor.py --audit-validate` | reject entry, halt nucleus, escalate to N07 |
| `result=fail` without reproduction_evidence | jsonl scan post-write | flag entry, queue for fix in next consolidate |
| `result=fail` without rollback_plan (for mutating event_type) | jsonl scan post-write | block next dispatch from same actor until added |
| Bypass/escalate event without approver | jsonl scan post-write | revoke bypass effect retroactively, alert user |
| Hash chain broken (SHA-256 footer mismatch) | daily integrity check | freeze writes, full audit by N07 |

## Storage Policy

| property    | value                                       |
|-------------|---------------------------------------------|
| format      | JSON Lines, UTF-8, append-only              |
| path        | .cex/runtime/audit/audit_{YYYY-MM-DD}.jsonl |
| rotation    | daily 00:00 UTC                             |
| retention   | 30 days local; then archive/                |
| immutability| append-only + SHA-256 footer per file       |

## Compliance Controls

| control  | implementation                           |
|----------|------------------------------------------|
| CC6.1    | process_event + config_event             |
| CC7.1    | quality_event fail + crash records       |
| CC11.2   | config_event with old/new values         |
| SOC2-INT | SHA-256 hash chain per file footer       |
| 8F-F8    | git_event via cex_hooks_native.py        |

## Sample Entry (dispatch_event)

```
{"timestamp":"2026-04-17T14:23:01.452Z","event_type":"dispatch_event","actor":"N07","resource":"N05","action":"dispatch","result":"success","trace_id":"a1b2c3d4","wave":"wave_1"}
```

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_td_cex_types]] | upstream | 0.28 |
| [[sch_validator_n07]] | upstream | 0.25 |
| [[bld_schema_model_registry]] | upstream | 0.25 |
| [[p09_tc_nucleus_ipc]] | upstream | 0.25 |
| [[p06_evs_nucleus_signal]] | upstream | 0.24 |
