---
id: p11_qg_wikilink_validity
kind: quality_gate
title: Wikilink Validity Gate
version: 1.0.0
quality: null
tags: [quality-gate, wikilink, audit]
---

## Overview

Validates that all wikilinks `[[target]]` in artifacts point to indexed, compiled files.

## Check

1. Extract all `[[identifier]]` patterns from markdown
2. Query artifact index for matching file
3. Verify file exists and has matching kind/pillar
4. Confirm YAML compilation passed

## Pass Criteria

- 100% of wikilinks resolve to existing files
- All targets have correct kind in metadata
- No broken or circular references

## Fail Criteria

- Any wikilink to non-existent file
- Missing kind in target frontmatter

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[quality-gate-builder]] | related | 0.40 |
