---
id: ex_dag_content_factory
kind: dag
8f: F8_collaborate
pillar: P12
title: "Example DAG: Content Factory"
version: 1.0.0
created: 2026-04-16
updated: 2026-04-16
author: n02_marketing
domain: content_factory_pipeline
quality: 8.7
brand_placeholders:
  - BRAND_VOICE
  - BRAND_AUDIENCE
  - BRAND_CONTENT_THEMES
tags: [dag, content-factory, orchestration, n02]
tldr: "Directed graph for parallelizable content operations across research, copy, media, QA, and publishing."
density_score: 0.91
related:
  - workflow-node-builder
  - bld_collaboration_workflow_node
  - p11_fb_workflow_node
  - ex_quality_gate_content_factory
  - p12_dag_builder_8f
---

# Node Graph

```yaml
nodes:
  - intake_brief
  - select_angle
  - draft_copy
  - draft_media
  - validate_copy
  - validate_html
  - schedule_publish
  - publish
  - capture_feedback
edges:
  - intake_brief -> select_angle
  - select_angle -> draft_copy
  - select_angle -> draft_media
  - draft_copy -> validate_copy
  - draft_media -> validate_html
  - validate_copy -> schedule_publish
  - validate_html -> schedule_publish
  - schedule_publish -> publish
  - publish -> capture_feedback
```

## Routing Notes

- `select_angle` chooses the strongest audience/content-theme fit.
- `draft_copy` and `draft_media` can run in parallel.
- Publishing is blocked until both validation branches pass.

## Related Artifacts
| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[workflow-node-builder]] | related | 0.22 |
| [[bld_collaboration_workflow_node]] | related | 0.21 |
| [[p11_fb_workflow_node]] | upstream | 0.19 |
| [[ex_quality_gate_content_factory]] | upstream | 0.18 |
| [[p12_dag_builder_8f]] | sibling | 0.17 |
