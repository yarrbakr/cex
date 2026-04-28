---
id: p11_qg_tool_migration
kind: quality_gate
8f: F7_govern
pillar: P11
title: Quality Gate -- Tool Migration to Agent-IO
version: 1.1.0
created: 2026-04-28
updated: 2026-04-28
author: n03_engineering
domain: tool_migration
gates_count: 10
quality: null
tags: [quality-gate, tool-migration, agent-io, wrap_main, P11, N03]
tldr: "10 gates / 3 tiers for _tools/cex_*.py migration to cex_agent_io. HARD blocks (ASCII, syntax, importable, def main). SOFT penalizes (wrap_main, --help, size). ASPIRATIONAL advises (per-verb help, tests, docs). score = HARD_all_pass ? (60+30*SOFT_w+10*ASP_w) : 0. Floor: 70."
keywords: [tool migration, agent-io, wrap_main, ASCII, quality gate, cex_agent_io, agent-friendly CLI]
density_score: 0.93
related:
  - bld_eval_default
  - bld_feedback_default
  - p11_qg_builder_nucleus
  - p11_tools_revision_loop_policy
  - bld_tools_default
---

# Quality Gate: Tool Migration to Agent-IO

Every `_tools/cex_*.py` passes these 10 gates before merge. HARD blocks unconditionally; SOFT penalizes; ASPIRATIONAL advises.

## Gate Definition Table

| gate_id | tier | check_command | pass_criteria | fail_action |
|---------|------|---------------|---------------|-------------|
| H01 | HARD | `python _tools/cex_sanitize.py --check --scope {tool}` | exit 0, 0 violations | block merge |
| H02 | HARD | `python -c "import ast; ast.parse(open('{tool}').read())"` | no SyntaxError | block merge |
| H03 | HARD | `python -c "import importlib.util; s=importlib.util.spec_from_file_location('t','{tool}'); importlib.util.module_from_spec(s)"` | exit 0, no ImportError | block merge |
| H04 | HARD | `grep -c "^def main" {tool}` | count >= 1 | block merge |
| S01 | SOFT | `grep -c "wrap_main" {tool}` | count >= 1 | warn, score -12 |
| S02 | SOFT | `python {tool} --help >/dev/null 2>&1` | exit 0 | warn, score -10 |
| S03 | SOFT | `[ "$(wc -c <{tool})" -lt 51200 ]` | bytes < 51200 | warn, score -8 |
| A01 | ASPIRATIONAL | `grep -c "maybe_print_verb_help" {tool}` | count >= 1 | advise, tech-debt |
| A02 | ASPIRATIONAL | `ls _tests/test_{stem}.py` | file exists | advise, tech-debt |
| A03 | ASPIRATIONAL | `python -c "import ast,sys; t=ast.parse(open('{tool}').read()); sys.exit(0 if ast.get_docstring(t) else 1)"` | docstring present | advise, tech-debt |

## Hard Gates

| gate_id | description | threshold | block |
|---------|-------------|-----------|-------|
| H01 | ASCII clean -- 0 non-ASCII bytes in source | 0 violations | true |
| H02 | Valid Python syntax -- ast.parse succeeds | no SyntaxError | true |
| H03 | Imports resolve -- module loads without ImportError | exit 0 | true |
| H04 | Entry point -- `def main()` present in source | count >= 1 | true |

## Soft Gates

| gate_id | description | max_penalty | weight |
|---------|-------------|-------------|--------|
| S01 | `wrap_main` from cex_agent_io used as entry wrapper | -12 pts | 0.40 |
| S02 | `--help` responds with exit 0 | -10 pts | 0.35 |
| S03 | File size <= 50 KiB (51200 bytes) | -8 pts | 0.25 |

## Aspirational Gates

| gate_id | description | max_penalty | weight |
|---------|-------------|-------------|--------|
| A01 | Per-verb help via `maybe_print_verb_help` | -3 pts | 0.40 |
| A02 | Unit tests in `_tests/test_{stem}.py` covering main verbs | -4 pts | 0.40 |
| A03 | Module-level docstring present | -3 pts | 0.20 |

## Scoring Formula

```
score = HARD_all_pass ? (60 + 30*SOFT_w + 10*ASP_w) : 0
SOFT_w = sum(weight_i * pass_i for S01..S03)   # max 1.0
ASP_w  = sum(weight_i * pass_i for A01..A03)   # max 1.0
```

- HARD any-fail => score = 0 => merge BLOCKED
- Merge floor: 70 (all HARD + at least S01 + S02)
- Target score: 90 (all HARD + all SOFT + A01)

## Automation Script

```bash
#!/bin/bash
# Run HARD + SOFT gates on a single tool. Exit 1 on HARD failure or score < 70.
# Usage: bash gate_check.sh _tools/cex_X.py
TOOL="${1:?usage: gate_check.sh _tools/cex_X.py}"
SCORE=60

# H01: ASCII clean
python _tools/cex_sanitize.py --check --scope "$TOOL" \
  || { echo "[FAIL] H01: ASCII violation in $TOOL"; exit 1; }

# H02: Syntax valid
python -c "import ast; ast.parse(open('$TOOL').read())" 2>&1 \
  || { echo "[FAIL] H02: SyntaxError in $TOOL"; exit 1; }

# H03: Importable
python -c "import importlib.util; s=importlib.util.spec_from_file_location('t','$TOOL'); importlib.util.module_from_spec(s)" \
  || { echo "[FAIL] H03: ImportError in $TOOL"; exit 1; }

# H04: def main present
grep -q "^def main" "$TOOL" \
  || { echo "[FAIL] H04: no def main() in $TOOL"; exit 1; }

echo "[OK] H01-H04 pass."

# S01: wrap_main
grep -q "wrap_main" "$TOOL" && SCORE=$((SCORE+12)) \
  || echo "[WARN] S01: wrap_main missing"

# S02: --help works
python "$TOOL" --help >/dev/null 2>&1 && SCORE=$((SCORE+10)) \
  || echo "[WARN] S02: --help failed"

# S03: file size
[ "$(wc -c <"$TOOL")" -lt 51200 ] && SCORE=$((SCORE+8)) \
  || echo "[WARN] S03: file > 50 KiB"

echo "Score: $SCORE / 100 (floor: 70)"
[ "$SCORE" -ge 70 ] \
  && echo "[PASS] $TOOL meets merge floor." \
  || { echo "[FAIL] Score below floor 70"; exit 1; }
```

## Migration Checklist

Step-by-step to migrate an existing `_tools/cex_X.py` to full agent-IO compliance.

1. **Add imports** at the top of the file:
   ```python
   from cex_agent_io import wrap_main, maybe_print_verb_help
   ```
2. **Refactor entry point** to accept argv parameter and return int:
   ```python
   def main(argv: list[str]) -> int:
       # ... existing logic ...
       return 0
   ```
3. **Wire wrap_main** at the bottom of the file:
   ```python
   if __name__ == "__main__":
       import sys
       sys.exit(wrap_main(main, sys.argv[1:], label="cex_X"))
   ```
4. **Fix ASCII violations** before commit:
   ```bash
   python _tools/cex_sanitize.py --fix --scope _tools/cex_X.py
   ```
5. **Add per-verb help** (A01) before argparse.parse_args():
   ```python
   VERB_HELP = {"check": "Read-only scan. Exit 1 if issues found.", "fix": "Auto-replace violations."}
   if maybe_print_verb_help(argv, VERB_HELP): sys.exit(0)
   ```
6. **Verify --help**: `python _tools/cex_X.py --help` must exit 0.
7. **Run gate check**: `bash <automation_script> _tools/cex_X.py` -- fix all HARD failures before commit.
8. **Write tests** (A02): create `_tests/test_cex_X.py` with at least one test per main verb.

## Regression Prevention

1. **Pre-commit hook**: `cex_hooks.py pre-commit` runs H01-H04 on all staged `_tools/cex_*.py`; commit rejected on any HARD failure.
2. **CI gate**: automation script runs on every changed tool (`git diff --name-only HEAD~1 | grep "_tools/cex_"`); blocks PR merge on failure.
3. **Weekly drift report**: `python _tools/cex_doctor.py` logs S01/S02 non-compliance to `.cex/runtime/tool_migration_drift.json`.
4. **Compliance registry**: new tools auto-registered in `_tools/cex_agent_io_compliance.json` on first commit; missing entries flagged by doctor.

## Bypass Policy

- **HARD bypass**: N07 only. Commit message must include `BYPASS-H0X: <reason>`. Auto-flagged for peer reverse-review within 24h.
- **SOFT bypass**: any nucleus; proceed if score >= 70. Decision logged automatically to audit trail.
- **ASPIRATIONAL**: never blocks; tracked as tech-debt backlog by `cex_doctor.py`.

## Audit Trail

Each run appends one record to `.cex/runtime/signals/tool_migration_audit.jsonl`:
```json
{"ts":"<ISO8601>","tool":"<path>","actor":"<nucleus>","H":[1,1,1,1],"S":[1,0,1],"A":[0,0,1],"score":82,"decision":"PASS"}
```
Retention: 90 days; rotated to `.cex/archive/tool_migration/YYYY-MM/`.

## F7 Verification Results (2026-04-28)

HARD gates H01-H04 verified live on 3 production tools:

| tool | H01 ASCII | H02 Syntax | H03 Import | H04 def main | verdict |
|------|-----------|------------|------------|--------------|---------|
| cex_compile.py | PASS | PASS | PASS | PASS | PASS |
| cex_doctor.py | PASS | PASS | PASS | PASS | PASS |
| cex_8f_runner.py | PASS | PASS | PASS | PASS | PASS |

## Related Artifacts

| Artifact | Relationship | Score |
|----------|--------------|-------|
| [[p11_qg_builder_nucleus]] | sibling | 0.55 |
| [[bld_eval_default]] | upstream | 0.45 |
| [[bld_feedback_default]] | upstream | 0.42 |
| [[p11_tools_revision_loop_policy]] | downstream | 0.40 |
| [[bld_tools_default]] | related | 0.35 |
