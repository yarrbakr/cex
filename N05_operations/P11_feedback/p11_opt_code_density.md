---
id: p11_opt_code_density
kind: optimizer
title: Code Density Optimizer
version: 1.0.0
quality: null
tags: [optimizer, code-density, refactor]
---

## Overview

Improves code density by removing dead code, eliminating repetition, and refactoring for clarity.

## Checks

1. **Unused variables**: Find assigned but never used
2. **Duplicate code**: Identify similar blocks for extraction
3. **Long functions**: Flag >50 LOC for modularity
4. **Single-use imports**: Remove never-reused imports

## Optimizations

- Extract function from repeated code
- Remove unused assignments
- Inline single-use helpers
- Consolidate similar conditionals
- Combine duplicate logic paths

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[optimizer-builder]] | related | 0.40 |
