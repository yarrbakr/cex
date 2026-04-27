---
id: p10_out_trend_report
kind: output
8f: F6_produce
pillar: P10
title: "Output: Trend Report"
version: 1.0.0
created: 2026-03-31
author: n07_orchestrator
domain: research-intelligence
quality: 9.0
tags: [output, n01, trend, report, momentum]
tldr: "Trend analysis: 3-5 trends with momentum, confidence, evidence, and 'so what?' per finding."
keywords: [trend detection, confidence scoring, evidence count, source diversity, quantified metrics, qualitative signals, projected state, probability, data type]
density_score: 0.91
related:
  - p06_schema_trend_detection
  - trend_detector_n01
  - action_prompt_n01
  - p02_ra_brief_writer.md
  - p01_kc_confidence_scoring
---

# Output: Trend Report

## Template
```markdown
# Trend Report: {{DOMAIN}}
**Period**: {{TIMEFRAME}} | **Sources**: {{COUNT}} | **Date**: {{DATE}}

## Trends Detected

### 1. {{TREND_NAME}} {{📈|📊|📉}}
- **Momentum**: {{rising|stable|declining}} ({{%_change}} over {{period}})
- **Confidence**: {{0.1-1.0}} ({{evidence_count}} data points, {{source_diversity}} sources)
- **Impact**: {{high|medium|low}} (affects {{audience_size}} {{audience_type}})
- **Evidence**: {{quantified_metrics}} + {{qualitative_signals}}
- **So what?**: {{specific_action}} by {{timeframe}} or {{risk/opportunity}}

### 2. {{TREND_NAME}} {{📈|📊|📉}}
- **Momentum**: {{rising|stable|declining}} ({{%_change}} over {{period}})
- **Confidence**: {{0.1-1.0}} ({{evidence_count}} data points, {{source_diversity}} sources)
- **Impact**: {{high|medium|low}} (affects {{audience_size}} {{audience_type}})
- **Evidence**: {{quantified_metrics}} + {{qualitative_signals}}
- **So what?**: {{specific_action}} by {{timeframe}} or {{risk/opportunity}}

## Trend Matrix

| Trend | Momentum | Confidence | Impact | Action Required |
|-------|----------|-----------|--------|-----------------|
| {{NAME}} | 📈/📊/📉 {{%}} | {{0.1-1.0}} | H/M/L | {{verb}} {{target}} by {{date}} |
| {{NAME}} | 📈/📊/📉 {{%}} | {{0.1-1.0}} | H/M/L | {{verb}} {{target}} by {{date}} |

## Projections (6-12 months)
- **{{trend_1}}**: {{current_state}} → {{projected_state}} ({{probability}}%)
- **{{trend_2}}**: {{current_state}} → {{projected_state}} ({{probability}}%)
- **Wildcards**: {{low_probability_high_impact_scenarios}}

## Sources
{{CITATION_FORMAT}}: [Title](URL) - {{data_type}}, {{sample_size}}, {{date}}
```

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p06_schema_trend_detection]] | upstream | 0.49 |
| [[trend_detector_n01]] | upstream | 0.22 |
| [[action_prompt_n01]] | upstream | 0.21 |
| [[p02_ra_brief_writer.md]] | upstream | 0.21 |
| [[p01_kc_confidence_scoring]] | upstream | 0.19 |
