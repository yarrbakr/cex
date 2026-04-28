---
id: p11_bl_broken_imports
kind: bugloop
title: Broken Imports Bug Loop
version: 1.0.0
quality: null
tags: [bugloop, repair, imports]
---

## Overview

Automatically detects and fixes broken imports after refactoring.

## Detection

Run `python -m py_compile` on all .py files. Extract ModuleNotFoundError messages.

## Repair Steps

1. Parse error to get broken module path
2. Search codebase for module definition in new location
3. Replace import with correct path
4. Verify with `from X import Y`

## Verification

```bash
python -m pytest tests/ -v
python -m py_compile **/*.py
```

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[bugloop-builder]] | related | 0.40 |
