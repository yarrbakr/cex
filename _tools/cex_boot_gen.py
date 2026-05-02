#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CEX Boot Generator -- SINGLE SOURCE OF TRUTH for boot/*.ps1 generation.

This tool emits boot scripts for the Claude/Gemini/Codex runtime stack
from configuration only -- no hardcoded sin names, no hardcoded model
IDs, no hardcoded session prefixes.

Inputs (read at generation time):
  - .cex/config/nucleus_models.yaml      cli, model, flags, context, mcps,
                                         settings (per nucleus)
  - .cex/config/nucleus_sins.yaml        sin label, color, prompt_injection
                                         (per nucleus). Optional -- the
                                         generator falls back to NUCLEUS_COLORS
                                         when the file is absent.
  - .cex/config/oss_defaults.yaml        session_prefix, nucleus_domains.
                                         The generated scripts also re-read
                                         this file at boot time so users can
                                         change session_prefix without
                                         regenerating.

Outputs (under boot/):
  - boot/n0{1-6}.ps1     Claude runtime, one per active nucleus
  - boot/n0{1-6}_codex.ps1   Codex CLI variant
  - boot/n0{1-6}_gemini.ps1  Gemini CLI variant
  - boot/cex.ps1         (intentionally NOT regenerated -- N07 hand-maintained)

Note on Ollama: boot/n0X_ollama.ps1 are intentionally hand-maintained.
They use a different control surface (ollama_nucleus.py) that does not
share the --append-system-prompt / --name CLI shape used here.

Usage:
  python _tools/cex_boot_gen.py              # generate all boot scripts
  python _tools/cex_boot_gen.py --dry-run    # show what would be generated
  python _tools/cex_boot_gen.py --nucleus n03  # generate one
  python _tools/cex_boot_gen.py --cli gemini # override CLI for the run
  python _tools/cex_boot_gen.py --show       # show current config table

Idempotency: the generator emits a header marking the script as
auto-generated and delineates a custom-block region between
`# >>> custom-block-start` and `# <<< custom-block-end`. Hand edits inside
that region are preserved across regenerations.
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / ".cex" / "config" / "nucleus_models.yaml"
SINS_CONFIG = ROOT / ".cex" / "config" / "nucleus_sins.yaml"
OSS_DEFAULTS = ROOT / ".cex" / "config" / "oss_defaults.yaml"
TEMPLATE = ROOT / ".cex" / "config" / "nucleus_models.template.yaml"
BOOT_DIR = ROOT / "boot"

# Custom-block markers -- preserved verbatim across regenerations.
CUSTOM_BLOCK_START = "# >>> custom-block-start"
CUSTOM_BLOCK_END = "# <<< custom-block-end"

# Default nucleus domains (used as last-resort fallback if oss_defaults.yaml
# is missing AND no --domain mapping is supplied). Architectural -- not a
# branding choice -- so safe to keep here.
DEFAULT_NUCLEUS_DOMAINS = {
    "n01": "RESEARCH",
    "n02": "MARKETING",
    "n03": "BUILDER",
    "n04": "KNOWLEDGE",
    "n05": "OPERATIONS",
    "n06": "COMMERCIAL",
    "n07": "ORCHESTRATOR",
}

# Default session prefix used only when oss_defaults.yaml is unreadable.
# The generated PS1 always re-reads oss_defaults.yaml at boot time, so this
# value is just a generation-time guard.
DEFAULT_SESSION_PREFIX = "CEX"


def _load_sins() -> dict:
    """Load nucleus_sins.yaml for sin-aware UX."""
    if SINS_CONFIG.exists():
        try:
            with open(SINS_CONFIG, "r", encoding="utf-8") as f:
                return yaml.safe_load(f) or {}
        except Exception:
            pass
    return {}


def _load_oss_defaults() -> dict:
    """Load oss_defaults.yaml. Returns empty dict on any error."""
    if OSS_DEFAULTS.exists():
        try:
            with open(OSS_DEFAULTS, "r", encoding="utf-8") as f:
                return yaml.safe_load(f) or {}
        except Exception:
            pass
    return {}


def _resolve_session_prefix(oss: dict) -> str:
    """Pull session_prefix from oss_defaults.brand. Fallback to DEFAULT."""
    brand = (oss or {}).get("brand") or {}
    return brand.get("session_prefix") or DEFAULT_SESSION_PREFIX


def _resolve_domain_label(nucleus: str, oss: dict) -> str:
    """Resolve the uppercase domain label (e.g. 'RESEARCH') for a nucleus.

    Priority: oss_defaults.nucleus_domains > DEFAULT_NUCLEUS_DOMAINS.
    """
    nd = (oss or {}).get("nucleus_domains") or {}
    label = nd.get(nucleus) or DEFAULT_NUCLEUS_DOMAINS.get(nucleus, "")
    return label.upper()


def _read_existing_custom_block(path: Path) -> str:
    """Return the verbatim text inside the custom-block region of an
    existing script. Returns empty string when the markers are absent or
    the file does not exist.
    """
    if not path.exists():
        return ""
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return ""
    pattern = (
        re.escape(CUSTOM_BLOCK_START)
        + r"(?P<body>.*?)"
        + re.escape(CUSTOM_BLOCK_END)
    )
    m = re.search(pattern, text, flags=re.DOTALL)
    if not m:
        return ""
    return m.group("body")


# Nucleus metadata: prompts + agent_card + initial message.
#
# title is NOT stored here -- it is derived at generation time from
# {session_prefix}-{nucleus_upper}-{domain_label} so users can change
# their prefix in oss_defaults.yaml or brand_config.yaml without
# regenerating the boot scripts.
NUCLEUS_META = {
    "n07": {
        "var": "CEX_NUCLEUS=N07",
        "agent_card": "N07_admin/agent_card_n07.md",
        "prompt": "You are N07 Orchestrator of CEX. Dispatch nuclei, never build. Read CLAUDE.md e .claude/rules/n07-orchestrator.md.",
        "initial": "Ready. What do you need?",
    },
    "n01": {
        "var": "CEX_NUCLEUS=N01",
        "agent_card": "N01_intelligence/agent_card_n01.md",
        "prompt": "You are N01 Research Nucleus of CEX. Domain: research, analysis, papers, competitors. IF .cex/runtime/handoffs/n01_task.md EXISTS, READ AND EXECUTE IMMEDIATELY.",
        "initial": "Read .cex/runtime/handoffs/n01_task.md and execute. If no handoff, report ready.",
    },
    "n02": {
        "var": "CEX_NUCLEUS=N02",
        "agent_card": "N02_marketing/agent_card_n02.md",
        "prompt": "You are N02 Marketing Nucleus of CEX. Domain: copy, ads, campaigns, brand voice. IF .cex/runtime/handoffs/n02_task.md EXISTS, READ AND EXECUTE IMMEDIATELY.",
        "initial": "Read .cex/runtime/handoffs/n02_task.md and execute. If no handoff, report ready.",
    },
    "n03": {
        "var": "CEX_NUCLEUS=N03",
        "agent_card": "N03_engineering/agent_card_n03.md",
        "prompt": "You are N03 Builder Nucleus of CEX. 8F pipeline mandatory. Read .claude/rules/n03-8f-enforcement.md and N03_engineering/P02_model/agent_engineering.md. IF .cex/runtime/handoffs/n03_task.md EXISTS, READ AND EXECUTE IMMEDIATELY.",
        "initial": "Read .cex/runtime/handoffs/n03_task.md and execute. If no handoff, report ready.",
    },
    "n04": {
        "var": "CEX_NUCLEUS=N04",
        "agent_card": "N04_knowledge/agent_card_n04.md",
        "prompt": "You are N04 Knowledge Nucleus of CEX. Domain: RAG, indexing, knowledge cards, taxonomy. IF .cex/runtime/handoffs/n04_task.md EXISTS, READ AND EXECUTE IMMEDIATELY.",
        "initial": "Read .cex/runtime/handoffs/n04_task.md and execute. If no handoff, report ready.",
    },
    "n05": {
        "var": "CEX_NUCLEUS=N05",
        "agent_card": "N05_operations/agent_card_n05.md",
        "prompt": "You are N05 Operations Nucleus of CEX. Domain: code review, testing, CI/CD, deploy. IF .cex/runtime/handoffs/n05_task.md EXISTS, READ AND EXECUTE IMMEDIATELY.",
        "initial": "Read .cex/runtime/handoffs/n05_task.md and execute. If no handoff, report ready.",
    },
    "n06": {
        "var": "CEX_NUCLEUS=N06",
        "agent_card": "N06_commercial/agent_card_n06.md",
        "prompt": "You are N06 Commercial Nucleus of CEX. Domain: pricing, funnels, monetization, brand. IF .cex/runtime/handoffs/n06_task.md EXISTS, READ AND EXECUTE IMMEDIATELY.",
        "initial": "Read .cex/runtime/handoffs/n06_task.md and execute. If no handoff, report ready.",
    },
}


def _resolve_meta(nucleus: str, oss: dict) -> dict:
    """Return a fully-resolved meta dict for `nucleus`.

    Adds two derived keys:
      - title:        "{session_prefix}-{NUCLEUS}-{DOMAIN}" (no hardcoded prefix)
      - domain_label: uppercase domain label (e.g. "RESEARCH")
    """
    base = NUCLEUS_META.get(nucleus, {})
    if not base:
        return {}
    session_prefix = _resolve_session_prefix(oss)
    domain_label = _resolve_domain_label(nucleus, oss)
    nuc_upper = nucleus.upper()
    title_parts = [session_prefix, nuc_upper, domain_label]
    title = "-".join(p for p in title_parts if p)
    out = dict(base)
    out["title"] = title
    out["domain_label"] = domain_label
    return out

# Nucleus color scheme (visually distinct per nucleus)
NUCLEUS_COLORS = {
    "n01": {"bg": "DarkBlue",    "fg": "White",  "accent": "Cyan",    "label": "RESEARCH"},
    "n02": {"bg": "DarkMagenta", "fg": "White",  "accent": "Magenta", "label": "MARKETING"},
    "n03": {"bg": "DarkGreen",   "fg": "White",  "accent": "Green",   "label": "BUILDER"},
    "n04": {"bg": "DarkCyan",    "fg": "White",  "accent": "Yellow",  "label": "KNOWLEDGE"},
    "n05": {"bg": "DarkGray",    "fg": "White",  "accent": "Gray",    "label": "OPERATIONS"},
    "n06": {"bg": "DarkRed",     "fg": "White",  "accent": "Red",     "label": "COMMERCIAL"},
    "n07": {"bg": "Black",       "fg": "White",  "accent": "White",   "label": "ORCHESTRATOR"},
}


# Auto-generation header. Same shape for every script. Hand-edits between
# the custom-block markers below this header are preserved across regens.
AUTOGEN_HEADER = (
    "# AUTOGENERATED -- regen via _tools/cex_boot_gen.py;\n"
    "# safe to overwrite, hand-edits between markers are preserved.\n"
    "# To customize: edit between the marker lines below this comment.\n"
)


def _emit_custom_block(prior_body: str) -> str:
    """Return the custom-block region (markers + preserved body)."""
    inner = prior_body if prior_body.strip() else "# (no custom hand-edits)\n"
    if not inner.startswith("\n"):
        inner = "\n" + inner
    if not inner.endswith("\n"):
        inner = inner + "\n"
    return f"{CUSTOM_BLOCK_START}{inner}{CUSTOM_BLOCK_END}\n"


# Runtime session_prefix block -- injected verbatim into every generated
# script so users can change session_prefix in oss_defaults.yaml or
# brand_config.yaml without regenerating boot scripts.
SESSION_PREFIX_BLOCK = (
    '# Session prefix sourced from oss_defaults.yaml '
    '(overridden by brand_config).\n'
    '$sessionPrefix = "{default_prefix}"\n'
    '$ossDefaults = "$cexRoot\\.cex\\config\\oss_defaults.yaml"\n'
    'if (Test-Path $ossDefaults) {{\n'
    '    $defLines = Get-Content $ossDefaults -Raw\n'
    "    if ($defLines -match '(?m)^\\s+session_prefix:\\s*\"?([A-Za-z0-9_-]+)\"?') {{\n"
    '        $sessionPrefix = $Matches[1]\n'
    '    }}\n'
    '}}\n'
    '$brandConfig = "$cexRoot\\.cex\\brand\\brand_config.yaml"\n'
    'if (Test-Path $brandConfig) {{\n'
    '    $brandLines = Get-Content $brandConfig -Raw -EA SilentlyContinue\n'
    "    if ($brandLines -match '(?m)^\\s+session_prefix:\\s*\"?([A-Za-z0-9_-]+)\"?') {{\n"
    '        $sessionPrefix = $Matches[1]\n'
    '    }}\n'
    '}}\n'
    '$cexTier = if ($env:CEX_TIER) {{ $env:CEX_TIER.ToUpper() }} else {{ "DEV" }}\n'
    '$sessionName = "$sessionPrefix-{nuc_upper}-$cexTier"\n'
)


# CLI-specific boot templates -- PowerShell format (rich UX: colors, sizing, Unicode)
def build_claude_ps1(nucleus: str, cfg: dict, meta: dict, prior_custom: str = "") -> str:
    try:
        from cex_model_resolver import resolve_model
        _default_model = resolve_model(nucleus)["model"]
    except Exception:
        # Sentinel only -- the generated script ALWAYS calls Resolve-NucleusModel
        # at boot time. This value is never written into the generated PS1.
        _default_model = "(resolved-at-runtime)"
    model = cfg.get("model", _default_model)
    flags = cfg.get("flags", "--dangerously-skip-permissions --permission-mode bypassPermissions --no-chrome")
    mcps = cfg.get("mcps", "")
    settings = cfg.get("settings", "")
    ctx = cfg.get("context", 200000)

    # Sin-aware colors (from nucleus_sins.yaml, fallback to legacy NUCLEUS_COLORS)
    sins = _load_sins()
    sin_data = sins.get(nucleus, {})
    sin_color = sin_data.get("color", {})
    legacy_colors = NUCLEUS_COLORS.get(nucleus, NUCLEUS_COLORS["n03"])

    bg = sin_color.get("ps_bg", legacy_colors["bg"])
    fg = sin_color.get("ps_fg", legacy_colors["fg"])
    accent = sin_color.get("ps_accent", legacy_colors["accent"])
    label = legacy_colors["label"]

    # Sin identity
    icon_raw = sin_data.get("icon", "")
    virtue = sin_data.get("virtue", "")
    virtue_en = sin_data.get("virtue_en", "")
    tagline = sin_data.get("tagline", "")
    sin_injection = sin_data.get("prompt_injection", "").strip()

    # ASCII-safe icon (PS1 must be ASCII-only per ascii-code-rule.md)
    icon = icon_raw if icon_raw.isascii() else "[*]"
    # ASCII-safe tagline and virtue
    def _ascii_safe(s):
        return s.encode('ascii', 'replace').decode('ascii').replace('?', '-') if s else ""
    tagline = _ascii_safe(tagline)
    virtue_display = _ascii_safe(virtue)
    virtue_en_display = _ascii_safe(virtue_en)

    # Build the sin-injected prompt (sin lens BEFORE the domain prompt)
    full_prompt = meta["prompt"]
    if sin_injection:
        # Clean for PS here-string (no special escaping needed inside @'...'@)
        safe_injection = sin_injection.replace('\n', ' ').strip()
        full_prompt = f"{safe_injection} --- {full_prompt}"
    # Replace any non-ASCII in prompt (em-dashes, accents, etc.)
    full_prompt = full_prompt.replace('\u2014', '--').replace('\u2013', '-')
    full_prompt = full_prompt.encode('ascii', 'replace').decode('ascii').replace('?', '-')

    # Build PS argument array items (each flag as separate quoted string)
    flag_parts = flags.split() if flags else []
    flags_array = ", ".join(f'"{f}"' for f in flag_parts)

    # MCP and settings as conditional argument additions.
    # Per-nucleus overlay (.mcp-n0X.json) wins when present; otherwise fall back
    # to root .mcp.json. Avoids "MCP config file not found" when the overlay is
    # missing for public users (BORIS_MERGE A6: overlays are optional).
    #
    # Two emission modes:
    # - HARDCODED (cex.ps1, n07.ps1): bake the overlay path into the script.
    #   Used when the script is for ONE specific nucleus and overlay is fixed.
    # - RESOLVER ($resolved.mcps): read overlay path from nucleus_models.yaml at
    #   boot time. Used when YAML drives behavior (n01-n06.ps1). Lets users
    #   change YAML without regenerating .ps1.
    #
    # We default to RESOLVER -- it's strictly more flexible. The hardcoded
    # variant lives in the cex.ps1 / n07.ps1 templates that are not regenerated
    # by this generator (they were hand-written for the orchestrator).
    if mcps:
        mcp_line = (
            'if ($resolved.mcps) {\n'
            '    $mcpOverlay = "$cexRoot\\$($resolved.mcps)"\n'
            '    $mcpRoot = "$cexRoot\\.mcp.json"\n'
            '    if (Test-Path $mcpOverlay) { $cliArgs += "--mcp-config", $mcpOverlay }\n'
            '    elseif (Test-Path $mcpRoot) { $cliArgs += "--mcp-config", $mcpRoot }\n'
            '} elseif (Test-Path "$cexRoot\\.mcp.json") {\n'
            '    # No overlay declared in YAML; default to root .mcp.json if present\n'
            '    $cliArgs += "--mcp-config", "$cexRoot\\.mcp.json"\n'
            '}'
        )
    else:
        mcp_line = "# no MCP config"
    # Settings precedence: $resolved.settings (read at boot from YAML) -> per-nucleus
    # allowlist stub -> none. We always emit the resolver branch so the
    # generated script picks up YAML edits without regeneration; if the
    # nucleus has no `settings:` in YAML, $resolved.settings is empty and
    # the stub fallback runs.
    settings_line = (
        'if ($resolved.settings) { $cliArgs += "--settings", "$cexRoot\\$($resolved.settings)" }\n'
        f'else {{\n'
        f'    $stubPath = Join-Path $cexRoot ".claude/nucleus-settings/{nucleus}.json"\n'
        '    if (Test-Path $stubPath) { $cliArgs += "--settings", $stubPath }\n'
        '}'
    )

    nuc_upper = nucleus.upper()
    ctx_k = ctx // 1000
    var_name = meta["var"].split("=")[0]
    var_val = meta["var"].split("=")[1]
    agent_card = meta.get("agent_card", "")
    initial = meta.get("initial", "Ready.")

    # Pre-extracted compound expressions: .format() cannot evaluate them inline.
    title = meta["title"]
    equals_50 = "=" * 50
    flags_array_part = (flags_array + ", ") if flags_array else ""

    # Resolve session prefix at generation time for the autogen header,
    # then emit the runtime block so users can override at boot.
    oss = _load_oss_defaults()
    default_prefix = _resolve_session_prefix(oss)
    session_prefix_block = SESSION_PREFIX_BLOCK.format(
        default_prefix=default_prefix, nuc_upper=nuc_upper,
    )
    autogen_header = AUTOGEN_HEADER
    custom_block = _emit_custom_block(prior_custom)

    return '''# CEX {nuc_upper} -- {title}
{autogen_header}# Generated by cex_boot_gen.py from .cex/config/nucleus_models.yaml + nucleus_sins.yaml + oss_defaults.yaml
# CLI: claude | Model: resolved at runtime via resolve_model.ps1 | Context: {ctx}
# Sin: {virtue_display} ({virtue_en_display})
# isolation: worktree
# permissions: .claude/nucleus-settings/{nucleus}.json (auto-loaded if present)
# flags: {flags}
{custom_block}

# --- UX: Window title with mission + sin + status ---
# Auto-detect root from script location (worktree-agnostic)
. $PSScriptRoot/_shared/vt_enable.ps1  # Enable ANSI/VT for TUI (claude/gemini/codex/ollama)
. $PSScriptRoot/_shared/fix_pathext.ps1  # Guard: .PS1 before .CMD breaks npx-based MCP servers
$cexRoot = Split-Path -Parent $PSScriptRoot
$nucleus = "{nucleus}"
. $PSScriptRoot/_shared/theme.ps1  # Per-nucleus theme (bg color, scrollback)

# Dynamic model resolution (pipeline-first, falls back to YAML regex parse).
# Runtime read of nucleus_models.yaml -- no hardcoded model in boot script.
. "$PSScriptRoot\\_shared\\resolve_model.ps1"
$resolved = Resolve-NucleusModel -Nucleus $nucleus -CexRoot $cexRoot

$sinName = "{virtue_en_display}"
$modelShort = $resolved.model -replace "claude-", ""

# Detect mission from handoff file
$mission = ""
$handoff = "$cexRoot\\.cex\\runtime\\handoffs\\${{nucleus}}_task.md"
if (Test-Path $handoff) {{
    $content = Get-Content $handoff -Head 10 -EA SilentlyContinue
    foreach ($line in $content) {{
        if ($line -match "^mission:\\s*(.+)$") {{
            $mission = $Matches[1].Trim()
            break
        }}
    }}
}}

# Detect git repo name + branch
$gitBranch = ""
$gitRepo = ""
try {{
    $gitBranch = (git rev-parse --abbrev-ref HEAD 2>$null)
    $gitRemote = (git remote get-url origin 2>$null)
    if ($gitRemote -match "[/:]([^/]+?)(?:\\.git)?$") {{ $gitRepo = $Matches[1] }}
}} catch {{}}

# Build title: N0X Sin | repo@branch [mission] -- STATUS
function Set-CexTitle($status) {{
    $t = "{nuc_upper} $sinName"
    if ($gitRepo) {{ $t += " | $gitRepo" }}
    if ($gitBranch) {{ $t += "@$gitBranch" }}
    if ($mission) {{ $t += " [$mission]" }}
    $t += " -- $status"
    $Host.UI.RawUI.WindowTitle = $t
}}

Set-CexTitle "BOOTING"

try {{
    $Host.UI.RawUI.BackgroundColor = "{bg}"
    $Host.UI.RawUI.ForegroundColor = "{fg}"
    if (-not $env:CEX_GRID) {{
        # Solo mode: set buffer + window size. Grid mode: spawn_grid controls sizing.
        $bufSize = $Host.UI.RawUI.BufferSize
        $bufSize.Width = 160; $bufSize.Height = 9999
        $Host.UI.RawUI.BufferSize = $bufSize
        $winSize = $Host.UI.RawUI.WindowSize
        $winSize.Width = [Math]::Min(160, $Host.UI.RawUI.MaxWindowSize.Width)
        $winSize.Height = [Math]::Min(40, $Host.UI.RawUI.MaxWindowSize.Height)
        $Host.UI.RawUI.WindowSize = $winSize
    }}
    Clear-Host
}} catch {{}}

Write-Host ""
Write-Host "  {icon} {nuc_upper} {virtue_display} - {virtue_en_display}" -ForegroundColor {accent}
Write-Host "  {equals_50}" -ForegroundColor DarkGray
Write-Host "  {tagline}" -ForegroundColor DarkGray
Write-Host "  {model}  |  {ctx_k}K context  |  8F pipeline" -ForegroundColor DarkGray
if ($mission) {{ Write-Host "  Mission: $mission" -ForegroundColor {accent} }}
Write-Host ""

# --- Environment ---
$env:CLAUDECODE = ""
$env:{var_name} = "{var_val}"
$env:CEX_ROOT = $cexRoot
$env:CLAUDE_CODE_USE_POWERSHELL_TOOL = "1"
Set-Location $env:CEX_ROOT

# Load .env (secrets for MCP servers, LLM providers). System env wins.
. "$PSScriptRoot\\_shared\\load_dotenv.ps1"
. "$PSScriptRoot\\_shared\\check_mcp_env.ps1"  # Pre-flight: warn if MCP env vars are missing

# --- Launch CLI ---
# System prompt (sin identity + domain role) injected via --append-system-prompt
$sysPrompt = @'
{full_prompt}
'@

# Initial message (what the nucleus does on startup)
$initialMsg = @'
{initial}
'@

# Build argument list (avoids PowerShell parsing -- flags as operators)
# Model comes from $resolved (pipeline-first, YAML fallback) -- never hardcoded.
{session_prefix_block}
$cliArgs = @()
foreach ($f in ($resolved.flags -split '\\s+')) {{ if ($f) {{ $cliArgs += $f }} }}
$cliArgs += "--effort", "max", "--model", $resolved.model, "--name", $sessionName
$cliArgs += "--append-system-prompt", "{agent_card}"
$cliArgs += "--append-system-prompt", ".cex/P09_config/context_self_select.md"
$cliArgs += "--append-system-prompt", $sysPrompt
{mcp_line}
{settings_line}
$cliArgs += $initialMsg

Set-CexTitle "RUNNING"
& claude @cliArgs
Set-CexTitle "DONE"

exit 0  # auto-close window after task complete (was lingering with -NoExit)
'''.format(**locals())


def _ascii_clean(s: str) -> str:
    """ASCII-only sanitizer for prompt strings baked into PS1 here-strings."""
    if not s:
        return ""
    s = s.replace('\u2014', '--').replace('\u2013', '-')
    return s.encode('ascii', 'replace').decode('ascii').replace('?', '-')


def _simple_ps1(nucleus: str, cfg: dict, meta: dict, cli: str,
                default_model: str, default_flags: str, launch_cmd: str,
                task_suffix: str, prior_custom: str = "") -> str:
    """
    Generic simplified PS1 builder for non-claude CLIs (gemini/codex).
    No sin-aware UX, no --append-system-prompt (CLIs do not support it).
    System context is injected into the initial prompt as a here-string.
    """
    model = cfg.get("model", default_model)
    flags = cfg.get("flags", default_flags)
    legacy_colors = NUCLEUS_COLORS.get(nucleus, NUCLEUS_COLORS["n03"])
    bg = legacy_colors["bg"]
    fg = legacy_colors["fg"]
    accent = legacy_colors["accent"]
    label = meta.get("domain_label") or legacy_colors["label"]

    nuc_upper = nucleus.upper()
    var_name = meta["var"].split("=")[0]
    var_val = meta["var"].split("=")[1]
    agent_card = meta.get("agent_card", "")
    domain_prompt = _ascii_clean(meta["prompt"])

    flag_parts = flags.split() if flags else []
    flags_array = ", ".join(f'"{f}"' for f in flag_parts)
    flags_prefix = (flags_array + ", ") if flags_array else ""

    handoff_name = f"${{nucleus}}_task{task_suffix}.md"

    # Pre-extracted compound expressions: .format() cannot evaluate them inline.
    title = meta["title"]
    cli_upper = cli.upper()
    task_suffix_display = task_suffix or "(default)"
    # handoff_name has literal "${nucleus}" -- resolve to actual nucleus name
    handoff_resolved = handoff_name.replace("${nucleus}", nucleus)

    autogen_header = AUTOGEN_HEADER
    custom_block = _emit_custom_block(prior_custom)

    return '''# CEX {nuc_upper} -- {title} ({cli_upper})
{autogen_header}# Generated by cex_boot_gen.py -- CLI override: {cli}
# Model: {model} | Handoff suffix: {task_suffix_display}
{custom_block}

. $PSScriptRoot/_shared/vt_enable.ps1  # Enable ANSI/VT for TUI
. $PSScriptRoot/_shared/fix_pathext.ps1  # Guard: .PS1 before .CMD breaks npx-based MCP servers
$cexRoot = Split-Path -Parent $PSScriptRoot
$nucleus = "{nucleus}"
. $PSScriptRoot/_shared/theme.ps1  # Per-nucleus theme

# Detect mission from handoff file
$mission = ""
$handoff = "$cexRoot\\.cex\\runtime\\handoffs\\{handoff_name}"
if (Test-Path $handoff) {{
    $content = Get-Content $handoff -Head 10 -EA SilentlyContinue
    foreach ($line in $content) {{
        if ($line -match "^mission:\\s*(.+)$") {{
            $mission = $Matches[1].Trim()
            break
        }}
    }}
}}

function Set-CexTitle($status) {{
    $t = "{nuc_upper} {label} [{cli}]"
    if ($mission) {{ $t += " [$mission]" }}
    $t += " -- $status"
    $Host.UI.RawUI.WindowTitle = $t
}}

Set-CexTitle "BOOTING"

try {{
    $Host.UI.RawUI.BackgroundColor = "{bg}"
    $Host.UI.RawUI.ForegroundColor = "{fg}"
    if (-not $env:CEX_GRID) {{
        $bufSize = $Host.UI.RawUI.BufferSize
        $bufSize.Width = 160; $bufSize.Height = 9999
        $Host.UI.RawUI.BufferSize = $bufSize
        $winSize = $Host.UI.RawUI.WindowSize
        $winSize.Width = [Math]::Min(160, $Host.UI.RawUI.MaxWindowSize.Width)
        $winSize.Height = [Math]::Min(40, $Host.UI.RawUI.MaxWindowSize.Height)
        $Host.UI.RawUI.WindowSize = $winSize
    }}
    Clear-Host
}} catch {{}}

Write-Host ""
Write-Host "  [*] {nuc_upper} {label} via {cli_upper}" -ForegroundColor {accent}
Write-Host "  ==================================================" -ForegroundColor DarkGray
Write-Host "  {model}  |  8F pipeline  |  handoff: {handoff_name}" -ForegroundColor DarkGray
if ($mission) {{ Write-Host "  Mission: $mission" -ForegroundColor {accent} }}
Write-Host ""

$env:{var_name} = "{var_val}"
$env:CEX_ROOT = $cexRoot
$env:CEX_CLI = "{cli}"
Set-Location $env:CEX_ROOT

# Load .env (secrets for MCP servers, LLM providers). System env wins.
. "$PSScriptRoot\\_shared\\load_dotenv.ps1"
. "$PSScriptRoot\\_shared\\check_mcp_env.ps1"  # Pre-flight: warn if MCP env vars are missing

# System context baked into prompt (no --append-system-prompt on {cli})
$sysPrompt = @'
{domain_prompt}

You are running via {cli_upper} CLI in CEX multi-CLI test mode.
Read the handoff at .cex/runtime/handoffs/{handoff_resolved} and execute.
Rules loaded from:
  - .claude/rules/n07-orchestrator.md
  - .claude/rules/{nucleus}-*.md
  - .claude/rules/8f-reasoning.md
  - .claude/rules/ascii-code-rule.md
Your agent card: {agent_card}
Follow 8F pipeline F1->F8. Save output, compile, commit, signal on complete.
'@

# Read handoff inline (bypasses CLI gitignore policy -- gemini respects .gitignore,
# codex does not; this path works for both).
$handoffPath = Join-Path $cexRoot ".cex/runtime/handoffs/{handoff_resolved}"
if (Test-Path $handoffPath) {{
    $handoffBody = Get-Content -Raw -LiteralPath $handoffPath
}} else {{
    $handoffBody = "(no handoff at $handoffPath -- report ready and exit)"
}}

$initialMsg = @"
Execute the task described in the handoff BELOW (embedded verbatim -- do NOT try to re-read the path).
Follow its frontmatter (mission, kind, output path) exactly.
Follow the 8F pipeline. Signal on complete.

=== HANDOFF BEGIN ===
$handoffBody
=== HANDOFF END ===

SYSTEM CONTEXT:
$sysPrompt
"@

$cliArgs = @({flags_prefix}"--model", "{model}")
{{extra_args}}

Set-CexTitle "RUNNING"
& {launch_cmd} @cliArgs $initialMsg
Set-CexTitle "DONE"
'''.format(**locals())


def build_gemini_ps1(nucleus: str, cfg: dict, meta: dict, prior_custom: str = "") -> str:
    try:
        from cex_model_resolver import resolve_model
        _gemini_default = resolve_model(nucleus).get("model", "gemini-2.5-flash-lite")
        # If the resolved model is not a gemini model, use fallback
        if not _gemini_default.startswith("gemini"):
            _gemini_default = "gemini-2.5-flash-lite"
    except Exception:
        _gemini_default = "gemini-2.5-flash-lite"
    tpl = _simple_ps1(
        nucleus, cfg, meta,
        cli="gemini",
        default_model=_gemini_default,
        default_flags="--yolo",
        launch_cmd="gemini",
        task_suffix="_gemini",
        prior_custom=prior_custom,
    )
    return tpl.replace("{extra_args}", '$cliArgs += "--include-directories", $cexRoot')


def build_codex_ps1(nucleus: str, cfg: dict, meta: dict, prior_custom: str = "") -> str:
    tpl = _simple_ps1(
        nucleus, cfg, meta,
        cli="codex",
        default_model="default",
        default_flags="--dangerously-bypass-approvals-and-sandbox -c model_reasoning_effort=high",
        launch_cmd="codex exec",
        task_suffix="_codex",
        prior_custom=prior_custom,
    )
    # Codex CLI on ChatGPT-plus auth rejects explicit --model
    tpl = tpl.replace(', "--model", "default"', '')
    # Pipe prompt via stdin to avoid Windows cmd-line length limits on long handoffs
    tpl = tpl.replace(
        '& codex exec @cliArgs $initialMsg',
        '$initialMsg | & codex exec @cliArgs -'
    )
    return tpl.replace("{extra_args}", '$cliArgs += "-C", $cexRoot')


# Builders registry -- multi-CLI stack
BUILDERS = {
    "claude": build_claude_ps1,
    "gemini": build_gemini_ps1,
    "codex":  build_codex_ps1,
}


def load_config() -> dict:
    if CONFIG.exists():
        with open(CONFIG, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    elif TEMPLATE.exists():
        print(f"[WARN] No {CONFIG.name} found. Using template.")
        with open(TEMPLATE, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    else:
        print("[ERROR] No nucleus_models.yaml or template found.")
        sys.exit(1)


def generate(config: dict, only: str = None, dry_run: bool = False, cli_override: str = None,
             include_n07: bool = False):
    """Generate boot scripts.

    Notes on boot/cex.ps1 (the N07 Claude entrypoint): this file is
    intentionally hand-maintained. It diverges from the generated
    template (TIER-based banner color, CEX_REMOTE fallback, etc.). The
    generator skips it by default; pass include_n07=True only when you
    explicitly want to overwrite it.
    """
    BOOT_DIR.mkdir(exist_ok=True)
    oss = _load_oss_defaults()
    generated = []

    for nucleus, cfg in config.items():
        if only and nucleus != only:
            continue
        if nucleus not in NUCLEUS_META:
            print(f"[SKIP] Unknown nucleus: {nucleus}")
            continue

        meta = _resolve_meta(nucleus, oss)
        cli = cli_override if cli_override else cfg.get("cli", "claude")
        builder = BUILDERS.get(cli)

        if not builder:
            print(f"[ERROR] Unknown CLI '{cli}' for {nucleus} -- supported: {list(BUILDERS.keys())}")
            continue

        # Skip the N07/cex.ps1 Claude entrypoint by default -- it is
        # hand-maintained and the generator template does not capture all
        # of its features (tier banner, remote fallback, etc.). Use
        # include_n07=True to override.
        if nucleus == "n07" and cli == "claude" and not include_n07:
            print("[SKIP] boot/cex.ps1 (N07 hand-maintained -- use --include-n07 to regenerate)")
            continue

        # When --cli override is set, ignore cfg model/flags (they are claude-specific)
        # and let the builder fall back to its defaults.
        if cli_override:
            cfg_effective = {k: v for k, v in cfg.items() if k not in ("model", "flags")}
        else:
            cfg_effective = cfg

        # Filename: claude keeps legacy names (n0X.ps1 / cex.ps1), others suffix with _cli
        if cli == "claude":
            if nucleus == "n07":
                path = BOOT_DIR / "cex.ps1"
            else:
                path = BOOT_DIR / f"{nucleus}.ps1"
        else:
            if nucleus == "n07":
                path = BOOT_DIR / f"cex_{cli}.ps1"
            else:
                path = BOOT_DIR / f"{nucleus}_{cli}.ps1"

        # Preserve hand-edits between custom-block markers in the existing
        # script, if any.
        prior_custom = _read_existing_custom_block(path)
        content = builder(nucleus, cfg_effective, meta, prior_custom=prior_custom)

        if dry_run:
            print(f"\n{'='*60}")
            print(f"  Would write: {path}")
            print(f"  CLI: {cli} | Model: {cfg.get('model','?')}")
            print(f"{'='*60}")
            print(content)
        else:
            path.write_text(content, encoding="utf-8")
            generated.append((path.name, cli, cfg.get('model','?')))

    if not dry_run and generated:
        print(f"[BOOT-GEN] Generated {len(generated)} scripts:")
        for name, cli, model in generated:
            print(f"  OK boot/{name} ({cli} {model})")


def show_table(config: dict):
    print(f"\n{'Nucleus':<10} {'CLI':<10} {'Model':<35} {'Fallback':<20}")
    print("-" * 80)
    for nucleus in ["n07", "n01", "n02", "n03", "n04", "n05", "n06"]:
        cfg = config.get(nucleus, {})
        cli = cfg.get("cli", "?")
        model = cfg.get("model", "?")
        fb = cfg.get("fallback", {})
        fb_str = f"{fb.get('cli','')}/{fb.get('model','')}" if fb else "-"
        print(f"{nucleus.upper():<10} {cli:<10} {model:<35} {fb_str:<20}")
    print()


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--dry-run", action="store_true", help="Show generated scripts without writing them.")
    parser.add_argument("--nucleus", help="Generate only the specified nucleus.")
    parser.add_argument("--show", action="store_true", help="Show the current config table.")
    parser.add_argument("--cli", help="Override the configured CLI for generation.")
    parser.add_argument("--include-n07", action="store_true",
                        help="Also regenerate boot/cex.ps1 (the N07 hand-maintained "
                             "entrypoint). Default skips it to preserve hand edits.")
    args, _ = parser.parse_known_args()
    config = load_config()

    cli_override = args.cli

    if args.show:
        show_table(config)
    elif args.dry_run:
        generate(config, only=args.nucleus, dry_run=True, cli_override=cli_override,
                 include_n07=args.include_n07)
    else:
        generate(config, only=args.nucleus, cli_override=cli_override,
                 include_n07=args.include_n07)


if __name__ == "__main__":
    def _main_wrapper(argv=None):
        import sys
        if argv:
            sys.argv = [sys.argv[0]] + argv
        main()
        return 0
    try:
        from cex_agent_io import wrap_main
        sys.exit(wrap_main(_main_wrapper, sys.argv[1:], label="cex_boot_gen"))
    except ImportError:
        main()
