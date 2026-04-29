---
id: p08_adr_mode_b_model_selection
kind: decision_record
pillar: P08
title: "ADR: Model Selection Strategy for Mode B Decomposed Pipeline"
status: accepted
context: "Summary: cheapening F6 generation while preserving F1-F4 quality requires splitting model tiers"
decision: "Summary: Use full_8f tier for Stage 1 (F1-F4), f6_generation tier for Stage 2 (F6)"
version: "1.0.0"
quality: null
tags: [decision_record, pipeline, mode_b, model_selection, architecture]
tldr: "Split the pipeline by cognitive load: keep high-reasoning models for F1-F4 and use a cheaper generation tier for F6."
density_score: 0.87
domain: "CEXAI stress test"
---

## Context

Mode B in the CEXAI stress test separates upstream reasoning from downstream artifact generation. The main pressure is economic: running a premium model across all 8F steps raises per-artifact cost without proportional benefit once F1-F4 has already fixed scope, constraints, and structure. A second pressure is latency, since monolithic execution keeps expensive reasoning active during largely templated F6 production. A third pressure is quality risk: over-cheapening the whole pipeline can damage framing accuracy, decision integrity, and builder discipline established by [[decision-record-builder]] and [[bld_schema_decision_record]].

## Options Considered

### Option A: Monolithic full_8f for all stages

**Pros:** highest consistency across stages; simplest routing and fewer handoff boundaries; lowest chance of stage-to-stage drift.  
**Cons:** highest cost profile; poor latency efficiency for F6-heavy workloads; wastes premium reasoning on repetitive generation.

### Option B: Decomposed full_8f for F1-F4, cheap tier for F6

**Pros:** preserves high-quality constraint and planning work where mistakes are expensive; reduces generation cost materially; improves throughput by matching model capability to task shape.  
**Cons:** introduces a stage boundary that must be governed; can create tone or detail drift between reasoning and generation; requires clearer contracts between pipeline phases.

### Option C: Fully local Ollama for all stages

**Pros:** strongest sovereignty and lowest marginal API cost; viable for offline or privacy-sensitive runs; operationally portable.  
**Cons:** lower reliability on nuanced F1-F4 reasoning; more variable output density and schema fidelity; slower iteration when local models need repeated correction.

## Decision

Choose Option B. The pipeline should spend premium reasoning where it compounds value, namely F1-F4, and switch to a cheaper `f6_generation` tier once the artifact contract is already constrained. This keeps architectural quality anchored upstream while converting F6 into a cost-optimized rendering step rather than a second reasoning pass.

## Consequences

Positive: per-artifact cost falls without degrading the most decision-critical stages.  
Positive: latency improves for stress-test batches dominated by generation volume.  
Neutral: pipeline orchestration becomes more explicit, with a clearer boundary between reasoning and rendering in [[n00_decision_record_manifest]].  
Negative: cross-stage drift becomes a real failure mode and must be managed with stricter handoff structure, summaries, and validation.