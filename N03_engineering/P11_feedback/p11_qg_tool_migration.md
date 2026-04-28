---
id: p11_qg_tool_migration
kind: quality_gate
8f: F7_govern
pillar: P11
title: Quality Gate -- Tool Migration to Agent-IO
version: 1.0.0
created: 2026-04-28
updated: 2026-04-28
author: n03_engineering
domain: tool_migration
gates_count: 9
quality: null
tags: [quality-gate, tool-migration, agent-io, wrap_main, P11, N03]
tldr: "9 gates / 3 tiers for tool migration to cex_agent_io. HARD blocks (ASCII, syntax, imports). SOFT penalizes (wrap_main, --help, size). ASPIRATIONAL advises (per-verb help, tests, docs). score = HARD_pass ? (60+30*SOFT+10*ASP) : 0."
keywords: [tool migration, agent-io, wrap_main, ASCII, quality gate]
density_score: 0.91
related:
  - bld_eval_default
  - bld_feedback_default
  - p11_qg_builder_nucleus
  - p11_tools_revision_loop_policy
  - bld_tools_default
---

# Quality Gate: Tool Migration to Agent-IO

Every `_tools/cex_*.py` passes these 9 gates before merge. HARD blocks; SOFT penalizes; ASPIRATIONAL advises.

## Hard Gates

| gate_id | description | threshold | block |
|---------|-------------|-----------|-------|
| H01 | ASCII clean (no non-ASCII bytes) | 0 violations | true |
| H02 | Valid Python syntax (ast.parse) | parse_ok | true |
| H03 | Imports resolve without error | exit=0 | true |

## Soft Gates

| gate_id | description | max_penalty | weight |
|---------|-------------|-------------|--------|
| S01 | Uses `wrap_main` from cex_agent_io | -10 | 0.40 |
| S02 | Responds to `--help` with exit 0 | -10 | 0.35 |
| S03 | File size <= 50 KiB | -5 | 0.25 |

## Aspirational Gates

| gate_id | description | max_penalty | weight |
|---------|-------------|-------------|--------|
| A01 | Per-verb help via `maybe_print_verb_help` | -3 | 0.40 |
| A02 | Unit tests in `_tests/` covering main verbs | -4 | 0.40 |
| A03 | Module docstring + per-function docstrings | -3 | 0.20 |

## Scoring Formula
```
score = HARD_all_pass ? (60 + 30*SOFT_w + 10*ASP_w) : 0
SOFT_w = sum(weight_i * pass_i for S01..S03)
ASP_w  = sum(weight_i * pass_i for A01..A03)
```
HARD any-fail => score=0 => merge BLOCKED. Merge floor: 70.

## Automation Script
```bash
#!/bin/bash
# HARD + SOFT gates. Exit 1 on HARD fail.
TOOL="${1:?usage: gate.sh _tools/cex_X.py}"
set -e
python _tools/cex_sanitize.py --check --scope "$TOOL"     # H01
python -c "import ast; ast.parse(open('$TOOL').read())"   # H02
python "$TOOL" --help >/dev/null 2>&1                     # H03 + S02
grep -q "wrap_main" "$TOOL" || echo "WARN: S01"
[ "$(wc -c <"$TOOL")" -lt 51200 ] || echo "WARN: S03"
```

## Migration Checklist
1. Import: `from cex_agent_io import wrap_main, maybe_print_verb_help`
2. Refactor entry: `def main(argv: list[str]) -> int:`
3. `if __name__=="__main__": sys.exit(wrap_main(main, sys.argv[1:], label="<tool>"))`
4. ASCII fix: `python _tools/cex_sanitize.py --fix --scope <tool>`
5. Verify `--help` and add per-verb help (A01)
6. Run automation script; fix any HARD failure before commit
7. Add `_tests/test_<tool>.py` for each verb (A02)

## Bypass Policy
- HARD: ONLY by N07 with `BYPASS-H0X: <reason>` in commit; auto-flagged for reverse-review
- SOFT: any nucleus may proceed with score >= 70; auto-logged
- ASPIRATIONAL: never blocks; `cex_doctor.py --warn` tracks as tech-debt

## Audit Trail
Each run appends to `.cex/runtime/signals/tool_migration_audit.jsonl`:
`{"ts":"<ISO8601>","tool":"<path>","actor":"<nucleus>","H":[1,1,1],"S":[1,0,1],"A":[0,0,1],"score":82,"decision":"PASS"}`
Retention: 90 days; rotated to `.cex/archive/tool_migration/YYYY-MM/`.

## Regression Prevention
1. Pre-commit hook blocks `_tools/cex_*.py` failing HARD gates
2. CI runs automation script on every changed tool
3. `cex_doctor.py --tool-migration` reports drift weekly
4. New tools auto-registered in `_tools/cex_agent_io_compliance.json`

## Related Artifacts

| Artifact | Relationship | Score |
|----------|--------------|-------|
| [[p11_qg_builder_nucleus]] | sibling | 0.55 |
| [[bld_eval_default]] | upstream | 0.45 |
| [[bld_feedback_default]] | upstream | 0.42 |
| [[p11_tools_revision_loop_policy]] | downstream | 0.40 |
| [[bld_tools_default]] | related | 0.35 |
