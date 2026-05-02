---
id: api_cex_new_nucleus
title: "API Reference -- cex_new_nucleus"
kind: api_reference
8f: F4_reason
pillar: P04
nucleus: N04
version: 1.0.0
created: 2026-05-02
updated: 2026-05-02
quality: null
tags: [api_reference, scaffolder, oss, vertical, nucleus_bootstrap, n04]
tldr: "One-command scaffolder for community vertical nuclei (N08+). Generates the 12-pillar fractal + 9 required assets so any user can extend CEXAI to a new domain."
keywords: [vertical nucleus, sin lens, scaffolder, oss, fractal, bootstrap, healthcare, fintech, edtech]
density_score: 0.90
related:
  - new-nucleus-bootstrap
  - n07-orchestrator
  - composable-crew
---

# cex_new_nucleus

One-command scaffolder for community vertical nuclei (N08+). Implements the
9-asset bootstrap from `.claude/rules/new-nucleus-bootstrap.md` so any OSS user
can extend CEXAI to a new domain in under 30 seconds.

## CLI

```
python _tools/cex_new_nucleus.py <nucleus_num> <domain> <sin> [flags]
```

Positional arguments:

| Arg | Format | Example |
|-----|--------|---------|
| `nucleus_num` | 2-digit string `08`-`99` (must be > `07`) | `08` |
| `domain` | lowercase `snake_case` slug | `healthcare` |
| `sin` | one of the 7 deadly sins (case-insensitive) | `gluttony` |

Optional flags:

| Flag | Purpose | Default |
|------|---------|---------|
| `--dry-run` | Preview the plan without writing any files | off (apply mode) |
| `--json` | Emit JSON output (for scripting / CI) | off (text output) |
| `--no-doctor` | Skip `cex_doctor.py` validation after applying | off (doctor runs) |

## Exit codes

| Code | Meaning |
|------|---------|
| 0 | Success (apply or dry-run completed cleanly) |
| 1 | Validation failure (bad args, target collision) |
| 2 | Runtime error (filesystem, doctor crash) |

## Sin lens reference

The sin lens is the nucleus's behavioral bias under ambiguity. Pick the one
that matches your domain's optimization target.

| Sin | Label | Optimization Bias | Best For |
|-----|-------|-------------------|----------|
| `envy` | Comparative Envy | competitive analysis, benchmarking | research, intelligence |
| `lust` | Creative Lust | creative output, aesthetic | marketing, design |
| `pride` | Inventive Pride | technical excellence, precision | engineering, code |
| `gluttony` | Knowledge Gluttony | data completeness, depth, volume | knowledge, documentation |
| `wrath` | Gating Wrath | quality gating, enforcement, regulation | operations, testing, compliance |
| `greed` | Strategic Greed | revenue, monetization, optimization | commercial, sales |
| `sloth` | Orchestrating Sloth | delegation, efficiency, automation | orchestration |

> Sins are NOT branding. They are decision heuristics baked into F4 REASON
> tie-breaks. Pick the one whose optimization target matches your domain.

## What gets generated (9 assets)

Every run produces these artifacts per `.claude/rules/new-nucleus-bootstrap.md`:

1. `N{XX}_{domain}/rules/n{xx}-{domain}.md` -- nucleus identity + sin lens
2. `N{XX}_{domain}/P02_model/nucleus_def_n{xx}.md` -- machine-readable identity
3. `N{XX}_{domain}/P08_architecture/agent_card_n{xx}.md` -- capability declaration
4. `N{XX}_{domain}/P01_knowledge/kc_{domain}_vocabulary.md` -- controlled vocabulary KC
5. `N{XX}_{domain}/P08_architecture/component_map_n{xx}.md` -- component inventory
6. `.claude/agents/n{xx}-{domain}.md` -- Claude Code sub-agent definition
7. `boot/n{xx}.ps1` -- Windows boot script (Claude runtime)
8. `boot/n{xx}_codex.ps1`, `boot/n{xx}_gemini.ps1`, `boot/n{xx}_ollama.ps1` -- multi-runtime stubs
9. `.claude/nucleus-settings/n{xx}.json` -- scoped permissions (copied from `_template.json`)

Plus the 12-pillar fractal (`P01_knowledge/`...`P12_orchestration/`) and a
`nucleus_models.yaml` entry registering the new nucleus.

## Examples

### Healthcare vertical (Knowledge Gluttony -- clinical data completeness)

```bash
python _tools/cex_new_nucleus.py 08 healthcare gluttony
```

Generates `N08_healthcare/`. Use `gluttony` because clinical/healthcare domains
prioritize data completeness (FHIR, HL7, full patient context).

### Fintech vertical (Strategic Greed -- revenue optimization)

```bash
python _tools/cex_new_nucleus.py 09 fintech greed --dry-run
```

Generates `N09_fintech/`. `greed` aligns with the domain's commercial focus
(payments, risk, monetization). `--dry-run` previews without writing.

### Edtech vertical (Inventive Pride -- pedagogical precision)

```bash
python _tools/cex_new_nucleus.py 10 edtech pride --json | jq .
```

Generates `N10_edtech/` with JSON output for CI pipelines. `pride` aligns with
the technical-excellence focus of pedagogy (correctness, clarity, rigor).

## Output (text mode)

```
=== cex_new_nucleus: Applied ===
Nucleus: N08 (n08)
Domain:  healthcare
Sin:     Knowledge Gluttony (gluttony) -- data completeness, depth, volume

Plan: 27 actions ({'mkdir': 15, 'write': 11, 'append': 1})

Files to create:
  [write] N08_healthcare/rules/n08-healthcare.md
  [write] N08_healthcare/P02_model/nucleus_def_n08.md
  ...

Created: 15 dirs, 11 files, 1 appended

cex_doctor.py: [OK] Summary: ...

Next steps:
  1. Edit N08_healthcare/rules/n08-healthcare.md (customize identity)
  2. Replace TODOs in N08_healthcare/P01_knowledge/kc_healthcare_vocabulary.md
  3. python _tools/cex_doctor.py
  4. git add N08_healthcare/ boot/n08*.ps1 .claude/agents/n08-healthcare.md ...
  5. git commit -m "[n08] scaffold healthcare nucleus (Knowledge Gluttony)"
```

## What it does NOT do

- **No auto-commit.** You review and commit. The tool prints the suggested
  `git add` + `git commit` commands.
- **No content.** Vocabulary KC, component map, and rule file are skeletons
  with `TODO` markers. Fill them with real domain knowledge before merging.
- **No upstream PR.** Open a PR to your fork (or upstream cex) on your own
  cadence -- see `examples/08_new_nucleus_walkthrough/` for the full workflow.

## When to run

| Trigger | Why |
|---------|-----|
| Adding a new vertical (healthcare, legal, edtech, etc.) | The supported way to extend CEXAI |
| Spinning up an internal sub-domain | Same scaffolder, different number |
| Teaching CEXAI architecture | Run `--dry-run` to inspect what a nucleus needs |
| OSS contribution | Generate, customize, PR back to your fork |

## Programmatic use

```python
import json
import subprocess

result = subprocess.run(
    ["python", "_tools/cex_new_nucleus.py", "08", "healthcare", "gluttony", "--dry-run", "--json"],
    capture_output=True, text=True,
)
plan = json.loads(result.stdout)
print(f"Will create {plan['actions']} actions for {plan['nucleus']} ({plan['sin_label']})")
```

## See also

- `.claude/rules/new-nucleus-bootstrap.md` -- the canonical bootstrap spec
  (Quick Start section points back at this tool)
- `examples/08_new_nucleus_walkthrough/README.md` -- end-to-end OSS walkthrough
  with worked example (legal vertical / wrath sin)
- `_tools/cex_n07_self_audit.py` -- run after scaffolding to verify N07 wiring
- `.cex/config/nucleus_models.yaml` -- where the new entry is appended
- `.claude/nucleus-settings/_template.json` -- the permissions template that
  gets customized per nucleus
