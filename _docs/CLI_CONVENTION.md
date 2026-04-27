---
id: doc_cli_convention
kind: context_doc
pillar: P12
title: "CLI Convention -- Positional Subcommands as Canonical Form"
version: 1.0.0
created: 2026-04-27
author: n07_orchestrator
domain: "tooling, ergonomics, cli"
status: ACTIVE
tags:
  - cli
  - convention
  - tooling
  - v1_2_0
tldr: "v1.2.0 standardizes CEX tools on positional subcommands (`tool verb`) as the canonical form, with flags preserved as aliases. Aligns with git/gh/docker. Flags become unambiguous (only options, never verbs). Migration: deprecate flag form in v1.3.0, remove in v2.0.0."
density_score: 0.92
related:
  - p01_fse_n07_dispatch
  - p04_ct_fix_frontmatter
  - bld_tools_terminal_backend
  - p11_tools_revision_loop_policy
  - spec_full_coverage_plan
  - p06_ar_infra_apis
  - p04_cli_{{TOOL_SLUG}}
  - bld_tools_personality
  - p03_ins_prompt_compiler
  - p11_sil_n05_ops_reliability
---

# CLI Convention

## Why this exists

Two handoffs N07 wrote during the REFINE_v1.1 mission had wrong CLI syntax
that would have broken nucleus dispatch:

| Handoff to | Wrote | Should have been |
|------------|-------|------------------|
| N05 | `cex_evolve.py --quality-below 9.0 --dry-run` | `cex_evolve.py sweep --threshold 9.0 --dry-run` |
| N05 | `cex_hygiene.py --check-all` | `cex_hygiene.py scan` |

Cause: tools used inconsistent forms. `cex_evolve.py` and `cex_hygiene.py`
expected positional verbs; `cex_cost_tracker.py` and `cex_8f_enforcer.py`
expected flags. Authors had to remember which tool spoke which dialect.

## The rule

**Positional subcommands are the canonical form for verbs. Flags are options.**

```bash
# CANONICAL (v1.2.0+)
python _tools/cex_doctor.py check
python _tools/cex_evolve.py sweep --threshold 9.0
python _tools/cex_hygiene.py scan
python _tools/cex_skill_sync.py status

# ALSO ACCEPTED (v1.2.0; deprecated v1.3.0; removed v2.0.0)
python _tools/cex_doctor.py --check
python _tools/cex_8f_enforcer.py --report
python _tools/cex_quota_check.py --all
```

## Migration policy

| Version | Behavior |
|---------|----------|
| **v1.2.0** | Both forms work. Positional is canonical in docs. Flag form silent-OK. |
| **v1.3.0** | Flag form prints deprecation warning to stderr (still works). |
| **v2.0.0** | Flag form removed. Positional only. |

This gives users two minor releases to migrate before any breakage.

## Author guidance

When writing a new tool:

1. **Verbs** (actions like `run`, `check`, `sweep`, `report`) -> positional.
2. **Options** (config like `--threshold 9.0`, `--days 7`, `--json`) -> flags.
3. **Default** -> the most common verb. Tool with no args runs the default verb.

Skeleton:

```python
import argparse, sys

def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("verb", nargs="?", default="status",
                   choices=("status", "apply", "report"),
                   help="Subcommand (default: status)")
    p.add_argument("--days", type=int, default=7)
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)

    if args.verb == "apply":
        return apply(...)
    if args.verb == "report":
        return report(args.days, args.json)
    return status(args.days, args.json)

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

## Tools standardized in v1.2.0

| Tool | Verbs (positional) | Flag aliases (kept) |
|------|--------------------|---------------------|
| `cex_doctor.py` | `check`, `summary`, `fix` | `--fix` |
| `cex_8f_enforcer.py` | `check`, `mark`, `report`, `watch`, `parse` | `--check`, `--mark`, `--report`, `--watch`, `--parse` |
| `cex_cost_tracker.py` | `aggregate`, `record`, `report`, `session`, `mission` | `--aggregate-30d`, `--record`, `--session`, `--mission` |
| `cex_quota_check.py` | `check`, `cache`, `report` | `--all`, `--cache` |
| `cex_preflight.py` | `stats`, `clean`, `compile`, `phase0` | `--stats`, `--clean`, `--compress-boot`, `--phase0` |
| `cex_skill_sync.py` (NEW) | `status`, `apply`, `diff` | `--status`, `--apply`, `--diff` |
| `cex_runtime_health.py` (NEW) | `status`, `json`, `watch` | `--status`, `--json`, `--watch` |
| `cex_doc_gen.py` (NEW) | `generate`, `scan`, `check` | `--generate`, `--scan`, `--check` |
| `cex_compliance_dashboard.py` (NEW) | `build`, `open`, `stdout` | `--build`, `--open`, `--stdout` |

Already-positional (no v1.2.0 work needed):
- `cex_evolve.py` (`sweep`, `evolve`, etc.)
- `cex_hygiene.py` (`scan`, `quarantine`, etc.)
- `cex_taxonomy_scout.py` (`scout`, `report`, etc.)

## Anti-patterns

- **Flag-as-verb** (`--check`, `--apply`, `--sweep`) -- use positional verb instead.
- **Mixed in same tool** -- pick one canonical form per tool, keep aliases on the other side. Don't make the user guess.
- **Required positional + required flag** -- if `tool verb` always needs `--option X`, fold X into the verb (`tool verb-with-x`) or make X positional too.

## See also

- `CONTRIBUTING.md` -- builder workflow + Taxonomy Hygiene Test
- `docs/CLI_REFERENCE.md` -- auto-generated tool catalog (`cex_doc_gen.py generate`)
- `_docs/specs/spec_v1_2_0_debt_cleanup.md` -- the spec that defined this convention

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[p01_fse_n07_dispatch]] | upstream | 0.22 |
| [[p04_ct_fix_frontmatter]] | upstream | 0.21 |
| [[bld_tools_terminal_backend]] | upstream | 0.21 |
| [[p11_tools_revision_loop_policy]] | upstream | 0.20 |
| [[spec_full_coverage_plan]] | upstream | 0.20 |
| [[p06_ar_infra_apis]] | upstream | 0.18 |
| [[p04_cli_{{TOOL_SLUG}}]] | upstream | 0.18 |
| [[bld_tools_personality]] | upstream | 0.17 |
| [[p03_ins_prompt_compiler]] | upstream | 0.17 |
| [[p11_sil_n05_ops_reliability]] | upstream | 0.17 |
