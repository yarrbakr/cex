#!/usr/bin/env python3
# -*- coding: ascii -*-
"""CEX New Nucleus Scaffold -- clone N00 archetype to create N08+ verticals.

The CEX theory says "N08+ are community verticals: clone N00, assign a sin,
populate 12 pillars". This tool turns that into a single command.

What it produces:
  - N{XX}_{domain}/ directory with all 12 P{01-12}_*/ pillar dirs
  - N{XX}_{domain}/rules/n{xx}-{domain}.md (per-nucleus rule + sin lens)
  - N{XX}_{domain}/P02_model/nucleus_def_n{xx}.md (machine-readable identity)
  - N{XX}_{domain}/P08_architecture/agent_card_n{xx}.md (capability declaration)
  - N{XX}_{domain}/P01_knowledge/kc_{domain}_vocabulary.md (controlled vocab stub)
  - N{XX}_{domain}/P08_architecture/component_map_n{xx}.md
  - boot/n{xx}.ps1, boot/n{xx}_codex.ps1, boot/n{xx}_gemini.ps1, boot/n{xx}_ollama.ps1
  - .claude/nucleus-settings/n{xx}.json (copied from _template.json)
  - .cex/config/nucleus_models.yaml entry appended

Usage:
  python _tools/cex_new_nucleus_scaffold.py \\
      --id n08 --domain healthcare --sin "Compassion Wrath" --apply
  python _tools/cex_new_nucleus_scaffold.py --id n09 --domain fintech \\
      --sin "Strategic Greed" --model sonnet --apply
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
PILLARS = [
    ("P01", "knowledge"),
    ("P02", "model"),
    ("P03", "prompt"),
    ("P04", "tools"),
    ("P05", "output"),
    ("P06", "schema"),
    ("P07", "evals"),
    ("P08", "architecture"),
    ("P09", "config"),
    ("P10", "memory"),
    ("P11", "feedback"),
    ("P12", "orchestration"),
]
NUCLEUS_ID_RE = re.compile(r"^n0[8-9]$|^n[1-9][0-9]$")
SIN_FAMILIES = {"envy", "lust", "pride", "gluttony", "wrath", "greed", "sloth"}
EXISTING_SINS = {
    "Analytical Envy", "Creative Lust", "Inventive Pride",
    "Knowledge Gluttony", "Gating Wrath", "Strategic Greed",
    "Orchestrating Sloth",
}


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def validate_inputs(nuc_id: str, domain: str, sin: str,
                    allow_duplicate_sin: bool = False) -> dict:
    errors: list[str] = []
    nuc_id = nuc_id.lower().strip()
    if not NUCLEUS_ID_RE.match(nuc_id):
        errors.append(f"id must match n08..n99 (got '{nuc_id}')")
    if not re.match(r"^[a-z][a-z0-9_-]{1,40}$", domain):
        errors.append(f"domain must be lowercase slug (got '{domain}')")
    if not sin.strip():
        errors.append("sin cannot be empty")
    family = sin.split()[-1].lower() if sin.strip() else ""
    if family and family not in SIN_FAMILIES:
        errors.append(f"sin must end in one of {sorted(SIN_FAMILIES)} "
                      f"(got family '{family}')")
    if not allow_duplicate_sin and sin in EXISTING_SINS:
        errors.append(f"sin '{sin}' already taken by an existing nucleus. "
                      f"Use --allow-duplicate-sin to override.")
    target_dir = ROOT / f"N{nuc_id[1:]}_{domain}"
    if target_dir.exists():
        errors.append(f"target directory already exists: {target_dir}")
    boot_ps1 = ROOT / "boot" / f"{nuc_id}.ps1"
    if boot_ps1.exists():
        errors.append(f"boot script already exists: {boot_ps1}")
    return {"errors": errors, "nuc_id": nuc_id, "domain": domain,
            "sin": sin, "target_dir": str(target_dir)}


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _nucleus_def(nuc_id: str, domain: str, sin: str, model: str,
                 context: int) -> str:
    sin_label = sin
    sin_family = sin.split()[-1].lower()
    return f"""---
id: nucleus_def_{nuc_id}
kind: nucleus_def
pillar: P02
nucleus: {nuc_id}
title: "{nuc_id.upper()} {domain.title()} Nucleus -- {sin_label}"
version: 1.0.0
created: "{datetime.now(timezone.utc).date().isoformat()}"
updated: "{datetime.now(timezone.utc).date().isoformat()}"
author: cex_new_nucleus_scaffold
quality: null
tags: [nucleus_def, {nuc_id}, {domain}, vertical]
tldr: "{nuc_id.upper()} community vertical for {domain}. Sin lens: {sin_label}."
---

## Identity

```yaml
nucleus_id: "{nuc_id}"
role_name: "{domain}"
sin_lens: "{sin_family}"
sin_label: "{sin_label}"
model_tier: "{model}"
context_window: {context}
```

## Domain Scope

{nuc_id.upper()} owns the {domain} vertical. It applies the {sin_family}
optimization bias to its 8F runs.

## Capabilities

- Builds artifacts in the {domain} domain.
- Inherits the universal 8F protocol from N00_genesis.
- Holds a controlled vocabulary KC at
  `N{nuc_id[1:]}_{domain}/P01_knowledge/kc_{domain}_vocabulary.md`.

## Boundaries

- Does NOT duplicate kinds already covered by N01-N06.
- Does NOT redefine canonical 8F or pillar terms.
- Operates under scoped permissions via
  `.claude/nucleus-settings/{nuc_id}.json`.

## 8F Customizations

The {sin_family} sin lens biases F4 REASON toward {sin_family}-flavored
trade-offs. Otherwise the pipeline is identical to N00_genesis.
"""


def _agent_card(nuc_id: str, domain: str, sin: str) -> str:
    return f"""---
id: agent_card_{nuc_id}
kind: agent_card
pillar: P08
nucleus: {nuc_id}
title: "Agent Card -- {nuc_id.upper()} {domain.title()}"
version: 1.0.0
quality: null
tags: [agent_card, {nuc_id}, {domain}]
tldr: "Capability declaration for {nuc_id.upper()} ({domain}, {sin})."
---

## Identity

I am {nuc_id.upper()}, the {domain} nucleus. My sin is "{sin}".

## Capabilities

- Runs the 8F pipeline for {domain} kinds.
- Reads from `N{nuc_id[1:]}_{domain}/`.
- Writes scoped artifacts only inside `N{nuc_id[1:]}_{domain}/`.

## Tools

Default _tools/cex_*.py allowlist. See
`.claude/nucleus-settings/{nuc_id}.json`.

## Handoff Format

`.cex/runtime/handoffs/{nuc_id}_task.md` -- mandatory frontmatter
(mission, nucleus, deliverables, quality_floor).
"""


def _rules_file(nuc_id: str, domain: str, sin: str) -> str:
    sin_family = sin.split()[-1].lower()
    return f"""# Rules for {nuc_id.upper()} ({domain})

## Identity

You are {nuc_id.upper()}, the {domain} nucleus.
Sin lens: **{sin}** ({sin_family} family).

## Mandatory protocols

1. 8F pipeline. F1->F8 every artifact. No exceptions.
2. GDP before any subjective decision (audience, tone, scope).
3. Quality floor 9.0. quality:null on draft -- peer review assigns.
4. Vocabulary loaded from
   `N{nuc_id[1:]}_{domain}/P01_knowledge/kc_{domain}_vocabulary.md`.

## Scope

I operate ONLY inside `N{nuc_id[1:]}_{domain}/`. I never modify N00-N07
nuclei or shared system files (`.claude/settings.json`, `.cex/kinds_meta.json`,
`CLAUDE.md`).

## Sin lens

The {sin_family} bias affects F4 REASON: trade-offs that favor
{sin_family}-aligned outcomes win ties.

## Vocabulary

Always load `kc_{domain}_vocabulary.md` at F2b SPEAK before producing
artifacts. Domain extensions go there; never redefine N00 canonical terms.
"""


def _vocab_stub(nuc_id: str, domain: str) -> str:
    return f"""---
id: kc_{domain}_vocabulary
kind: knowledge_card
pillar: P01
nucleus: {nuc_id}
domain: {domain}
type: controlled_vocabulary
version: 1.0.0
quality: null
tags: [knowledge_card, vocabulary, {domain}]
tldr: "Controlled vocabulary for {nuc_id.upper()} ({domain})."
---

## Canonical Terms

| Term | Definition | Domain Application | Anti-pattern |
|------|-----------|-------------------|-------------|
| _todo_ | _todo_ | _todo_ | _todo_ |

## Cross-Nucleus Shared Terms (DO NOT REDEFINE)

See `.claude/rules/ubiquitous-language.md`. Inherited from N00_genesis:

- 8F pipeline (F1-F8)
- kind, pillar, nucleus
- quality_gate, signal

## Domain-Specific Extensions

Add domain terms here as the nucleus matures. Always cite the industry
standard in the third column.
"""


def _component_map(nuc_id: str, domain: str) -> str:
    return f"""---
id: component_map_{nuc_id}
kind: component_map
pillar: P08
nucleus: {nuc_id}
title: "Component Map -- {nuc_id.upper()}"
version: 1.0.0
quality: null
tags: [component_map, {nuc_id}, {domain}]
tldr: "What {nuc_id.upper()} builds and how the components relate."
---

## Components

- TODO: list kinds this nucleus produces.
- TODO: list dependencies on N00-N06 kinds.
- TODO: declare any new {domain}-specific kinds (must pass taxonomy hygiene).
"""


def _boot_ps1(nuc_id: str, domain: str, sin: str) -> str:
    sin_label = sin
    nuc_upper = nuc_id.upper()
    return f"""# CEX {nuc_upper} -- CEX-{nuc_upper}-{domain.upper()}
# Auto-generated by cex_new_nucleus_scaffold.py
# Sin: {sin_label}

. $PSScriptRoot/_shared/vt_enable.ps1
. $PSScriptRoot/_shared/fix_pathext.ps1
$cexRoot = Split-Path -Parent $PSScriptRoot
$nucleus = "{nuc_id}"
. $PSScriptRoot/_shared/theme.ps1

# Dynamic model resolution (reads nucleus_models.yaml at runtime)
. "$PSScriptRoot/_shared/resolve_model.ps1"
$resolved = Resolve-NucleusModel -Nucleus $nucleus -CexRoot $cexRoot

$env:CEX_NUCLEUS = "{nuc_upper}"
$env:CEX_ROOT = $cexRoot
$env:CLAUDE_CODE_USE_POWERSHELL_TOOL = "1"
Set-Location $env:CEX_ROOT

. "$PSScriptRoot/_shared/load_dotenv.ps1"

$sysPrompt = "You are driven by {sin_label}. 8F pipeline mandatory. " +
             "You are {nuc_upper} of CEX. Domain: {domain}. " +
             "Read CLAUDE.md, then N{nuc_id[1:]}_{domain}/rules/{nuc_id}-{domain}.md. " +
             "IF .cex/runtime/handoffs/{nuc_id}_task.md EXISTS, READ AND EXECUTE."

$initialMsg = "Read .cex/runtime/handoffs/{nuc_id}_task.md and execute. " +
              "If no handoff, report ready."

# Boot pipeline integration (yaml-driven model resolution)
$resolvedModel = $resolved.model
try {{
    $pipelineJson = python "$cexRoot/_tools/cex_boot_pipeline.py" --nucleus {nuc_id} --json 2>$null
    if ($LASTEXITCODE -eq 0 -and $pipelineJson) {{
        $pipeline = $pipelineJson | ConvertFrom-Json
        if ($pipeline.model) {{ $resolvedModel = $pipeline.model }}
    }}
}} catch {{ }}

$cliArgs = @(
    "--dangerously-skip-permissions",
    "--permission-mode", "bypassPermissions",
    "--no-chrome",
    "--model", $resolvedModel,
    "--name", "CEX-{nuc_upper}",
    "--append-system-prompt", $sysPrompt,
    "--settings", "$cexRoot/.claude/nucleus-settings/{nuc_id}.json",
    $initialMsg
)

& claude @cliArgs
exit 0
"""


def _boot_alt(nuc_id: str, domain: str, sin: str, runtime: str) -> str:
    """Stub boot for codex/gemini/ollama. Minimal viable launcher."""
    nuc_upper = nuc_id.upper()
    return f"""# CEX {nuc_upper} -- {runtime} runtime
# Auto-generated by cex_new_nucleus_scaffold.py

$cexRoot = Split-Path -Parent $PSScriptRoot
$env:CEX_NUCLEUS = "{nuc_upper}"
$env:CEX_ROOT = $cexRoot
Set-Location $env:CEX_ROOT

$sysPrompt = "You are driven by {sin}. 8F mandatory. {nuc_upper} of CEX. Domain: {domain}."
$initialMsg = "Read .cex/runtime/handoffs/{nuc_id}_task.md and execute."

# Resolve model from yaml via boot pipeline (with fallback)
$model = "{'opus' if runtime == 'claude' else runtime}"
try {{
    $pipelineJson = python "$cexRoot/_tools/cex_boot_pipeline.py" --nucleus {nuc_id} --json 2>$null
    if ($LASTEXITCODE -eq 0 -and $pipelineJson) {{
        $pipeline = $pipelineJson | ConvertFrom-Json
        if ($pipeline.model) {{ $model = $pipeline.model }}
    }}
}} catch {{ }}

# Launch the chosen runtime CLI; user must have it installed
switch ("{runtime}") {{
    "codex"  {{ & codex --dangerously-bypass-approvals-and-sandbox -m $model "$sysPrompt $initialMsg" }}
    "gemini" {{ & gemini --yolo --model $model -p "$sysPrompt $initialMsg" }}
    "ollama" {{ & ollama run $model "$sysPrompt $initialMsg" }}
}}
exit 0
"""


def _yaml_block(nuc_id: str, domain: str, model: str, context: int) -> str:
    return f"""

# --- {nuc_id.upper()}: {domain.title()} Vertical (community-added) ---
{nuc_id}:
  cli: claude
  model: {model}
  flags: "--dangerously-skip-permissions --permission-mode bypassPermissions --no-chrome"
  context: {context}
  domain: {domain}
  mcps: ""
  settings: ".claude/nucleus-settings/{nuc_id}.json"
  fallback_chain:
    - {{cli: gemini, model: gemini-2.5-flash-lite, flags: "--yolo"}}
    - {{cli: codex,  model: gpt-5,             flags: "--dangerously-bypass-approvals-and-sandbox"}}
    - {{cli: ollama, model: qwen3:8b,         flags: ""}}
  fallback:
    cli: gemini
    model: gemini-2.5-flash-lite
    flags: "--yolo"
  fallback_local:
    cli: ollama
    model: qwen3:8b
  notes: "Auto-scaffolded community vertical. Adjust model/fallback to taste."
"""


def scaffold(nuc_id: str, domain: str, sin: str, model: str = "sonnet",
             context: int = 200000, apply: bool = False,
             allow_duplicate_sin: bool = False) -> dict:
    validation = validate_inputs(nuc_id, domain, sin,
                                 allow_duplicate_sin=allow_duplicate_sin)
    if validation["errors"]:
        return {"status": "error", "errors": validation["errors"]}

    nuc_id = validation["nuc_id"]
    target = Path(validation["target_dir"])
    plan: list[dict] = []

    # 1. Pillar dirs + crews subdir
    for code, label in PILLARS:
        plan.append({"action": "mkdir", "path": str(target / f"{code}_{label}")})
    plan.append({"action": "mkdir", "path": str(target / "rules")})
    plan.append({"action": "mkdir", "path": str(target / "compiled")})
    plan.append({"action": "mkdir", "path": str(target / "P12_orchestration" / "crews")})

    # 2. Core artifacts
    plan.append({"action": "write",
                 "path": str(target / "P02_model" / f"nucleus_def_{nuc_id}.md"),
                 "content": _nucleus_def(nuc_id, domain, sin, model, context)})
    plan.append({"action": "write",
                 "path": str(target / "P08_architecture" / f"agent_card_{nuc_id}.md"),
                 "content": _agent_card(nuc_id, domain, sin)})
    plan.append({"action": "write",
                 "path": str(target / "rules" / f"{nuc_id}-{domain}.md"),
                 "content": _rules_file(nuc_id, domain, sin)})
    plan.append({"action": "write",
                 "path": str(target / "P01_knowledge" / f"kc_{domain}_vocabulary.md"),
                 "content": _vocab_stub(nuc_id, domain)})
    plan.append({"action": "write",
                 "path": str(target / "P08_architecture" / f"component_map_{nuc_id}.md"),
                 "content": _component_map(nuc_id, domain)})

    # 3. Boot scripts
    plan.append({"action": "write",
                 "path": str(ROOT / "boot" / f"{nuc_id}.ps1"),
                 "content": _boot_ps1(nuc_id, domain, sin)})
    for runtime in ("codex", "gemini", "ollama"):
        plan.append({"action": "write",
                     "path": str(ROOT / "boot" / f"{nuc_id}_{runtime}.ps1"),
                     "content": _boot_alt(nuc_id, domain, sin, runtime)})

    # 4. Permissions (copy template)
    template = ROOT / ".claude" / "nucleus-settings" / "_template.json"
    if template.exists():
        try:
            tpl = template.read_text(encoding="utf-8")
            customized = tpl.replace("N{XX}_*", f"N{nuc_id[1:]}_*")
            plan.append({"action": "write",
                         "path": str(ROOT / ".claude" / "nucleus-settings"
                                     / f"{nuc_id}.json"),
                         "content": customized})
        except Exception:
            pass

    # 5. nucleus_models.yaml append (special: append, not overwrite)
    yaml_block = _yaml_block(nuc_id, domain, model, context)
    plan.append({"action": "append",
                 "path": str(ROOT / ".cex" / "config" / "nucleus_models.yaml"),
                 "content": yaml_block})

    if not apply:
        return {"status": "preview", "nucleus": nuc_id, "domain": domain,
                "sin": sin, "actions": len(plan), "plan": plan}

    # Apply
    written: list[str] = []
    appended: list[str] = []
    mkdirs: list[str] = []
    for step in plan:
        path = Path(step["path"])
        if step["action"] == "mkdir":
            path.mkdir(parents=True, exist_ok=True)
            mkdirs.append(str(path))
        elif step["action"] == "write":
            _write(path, step["content"])
            written.append(str(path))
        elif step["action"] == "append":
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("a", encoding="utf-8") as f:
                f.write(step["content"])
            appended.append(str(path))

    return {"status": "applied", "nucleus": nuc_id, "domain": domain,
            "sin": sin, "model": model,
            "mkdirs": len(mkdirs), "written": len(written),
            "appended": len(appended),
            "summary": {
                "target_dir": str(target.relative_to(ROOT)),
                "files_written": [str(Path(p).relative_to(ROOT)) for p in written],
            }}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold a new community vertical nucleus (N08+).",
    )
    parser.add_argument("--id", required=True, help="Nucleus id (n08, n09, ...)")
    parser.add_argument("--domain", required=True,
                        help="Lowercase domain slug (healthcare, fintech, ...)")
    parser.add_argument("--sin", required=True,
                        help="Sin label (e.g. 'Compassion Wrath'). "
                             "Must end in envy/lust/pride/gluttony/wrath/greed/sloth.")
    parser.add_argument("--model", default="sonnet",
                        help="Model tier (default: sonnet)")
    parser.add_argument("--context", type=int, default=200000,
                        help="Context window (default: 200000)")
    parser.add_argument("--apply", action="store_true",
                        help="Write files (default: preview)")
    parser.add_argument("--allow-duplicate-sin", action="store_true",
                        help="Allow a sin label that already exists in N01-N07")
    parser.add_argument("--json", action="store_true",
                        help="JSON output")
    args = parser.parse_args()

    result = scaffold(args.id, args.domain, args.sin,
                      model=args.model, context=args.context,
                      apply=args.apply,
                      allow_duplicate_sin=args.allow_duplicate_sin)

    if args.json:
        print(json.dumps(result))
        return 0 if result.get("status") in ("preview", "applied") else 1

    if result["status"] == "error":
        for e in result["errors"]:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if result["status"] == "preview":
        print(f"=== Preview: scaffold {result['nucleus']} ({result['domain']}) ===")
        print(f"Sin: {result['sin']}")
        print(f"Total actions: {result['actions']}")
        print("Run again with --apply to execute.")
        return 0

    print(f"=== {result['nucleus'].upper()} scaffolded ===")
    print(f"Domain: {result['domain']}")
    print(f"Sin:    {result['sin']}")
    print(f"Mkdirs: {result['mkdirs']} | Written: {result['written']} | "
          f"Appended: {result['appended']}")
    print(f"Target: {result['summary']['target_dir']}")
    return 0


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main

        def _main_wrapper(argv):
            sys.argv = [sys.argv[0]] + argv
            return main()

        sys.exit(wrap_main(_main_wrapper, sys.argv[1:], label="cex_new_nucleus_scaffold"))
    except ImportError:
        sys.exit(main())
