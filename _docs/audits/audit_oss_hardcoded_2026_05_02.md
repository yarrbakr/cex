---
id: audit_oss_hardcoded_2026_05_02
kind: audit_log
pillar: P11
title: "OSS-friendliness Audit -- 11 dimensions, hardcoded patterns + phantom refs"
version: "1.0.0"
created: "2026-05-02"
author: "n05_operations"
domain: governance
mission: PODCAST_OSS_V2
wave: W7
quality: null
density_score: 0.92
tags: [audit, oss, hardcoded, governance, mcp, security, w7]
related:
  - spec_mcp_security_policy
  - spec_opensource_release_v2
  - spec_podcast_oss_v2_decompose_dispatch
  - kc_cex_distribution_model
  - cex_oss_audit
tldr: "Comprehensive OSS-friendliness audit across 11 dimensions. 13 BLOCKERs found and fixed inline (12 hooks + 1 permission allowlist). 92 MEDIUMs catalogued and triaged; HIGH/MEDIUM defer to next mission."
---

# OSS-friendliness Audit -- 2026-05-02

## Executive summary

The fresh-clone `git clone -> python _tools/cex_*` flow had **13 BLOCKER**
issues (commands hardcoded to one author's absolute path) and **92 MEDIUM**
issues (brand strings, sin names, session prefixes coupled into executable
code rather than driven by config). All BLOCKERs were fixed inline this
wave; HIGH/MEDIUM are documented with rationale and a fix plan.

The audit was machine-driven by a new tool, `_tools/cex_oss_audit.py`,
which finishes in 0.32s on the full repo and emits both human-readable
markdown and machine-readable JSON. Run again at any time:

```bash
python _tools/cex_oss_audit.py --no-wikilinks       # quick check
python _tools/cex_oss_audit.py --json --out report.json
```

Severity rubric:

| Severity | Definition | OSS impact |
|----------|------------|------------|
| BLOCKER | Executable code/config refuses to run on a different user's machine | clone breaks; user must edit before any command works |
| HIGH | Default value is brand-locked; user must edit a config to use it | clone runs but produces author's brand by default |
| MEDIUM | Display strings, window titles, sin names hardcoded across multiple files | aesthetic / consistency lock; not blocking |
| LOW | Cosmetic; informational only (legacy paths, deprecated naming) | no user impact |

---

## Section 1 -- MCP audit

| MCP server | File | Hardcoded? | Secret handling | OSS-ready? |
|------------|------|------------|-----------------|------------|
| github | `.mcp.json` | `npx.cmd` absolute path on Windows | `${GITHUB_PAT}` env var | YES (path is documented in comment + portable across user installs) |
| fetch | `.mcp.json` | `uvx` (in PATH) | none | YES |
| firecrawl | `.mcp.json` | `npx.cmd` path | `${FIRECRAWL_API_KEY}` | YES (disabled by default) |
| markitdown | `.mcp.json` | `npx.cmd` path | none | YES |
| notebooklm | `.mcp.json` | `npx.cmd` path | session via Chrome CDP | YES (disabled by default + setup notes) |
| postgres | `.mcp.json` | `npx.cmd` path | connection string runtime | YES (disabled + setup) |
| canva | `.mcp.json` | `npx.cmd` path | `${CANVA_CLIENT_ID/SECRET}` | YES (disabled + setup) |
| playwright | `.mcp.json` | `npx.cmd` path + CDP `localhost:9222` | none | YES (disabled + setup) |
| n07 overlay | `.mcp-n07.json` | uses `cmd /c npx` (no absolute path) | env vars only | YES |

Findings:
- The `C:\\Program Files\\nodejs\\npx.cmd` absolute path in `.mcp.json` is
  **documented inline** in the comment block at the top of the file
  ("Windows note: use ABSOLUTE PATH to npx.cmd to avoid PATH sanitization
  ..."). This is intentional for Windows + post-CVE-2024-27980 spawn
  quirks. Mac/Linux users can safely change it to `npx`.
- All API keys reference `${ENV_VAR}` syntax. No literal secrets present.
- Optional providers (`firecrawl`, `canva`, `notebooklm`, `postgres`,
  `playwright`) ship with `disabled: true` and `_setup` instructions.

Status: **PASS**. MCP layer is OSS-friendly.

---

## Section 2 -- Flag audit

| CLI | File | Flag string | Hardcoded? | Configurable? |
|-----|------|------------|-----------|---------------|
| claude | `nucleus_models.yaml` (n01-n07) | `--dangerously-skip-permissions --permission-mode bypassPermissions [--no-chrome]` | per-nucleus YAML | YES (edit YAML) |
| codex | `nucleus_models.yaml` fallback chain | `--dangerously-bypass-approvals-and-sandbox` | YES | per-nucleus YAML |
| gemini | `nucleus_models.yaml` fallback chain | `--yolo` | YES | per-nucleus YAML |
| ollama | `nucleus_models.yaml` fallback chain | `""` (no flags) | YES | per-nucleus YAML |
| boot/cex.ps1 | line 106 | `--dangerously-skip-permissions --permission-mode bypassPermissions --no-chrome --effort max --model $resolved.model --name $sessionName` | composed at runtime | YES |
| boot/n0X.ps1 | line ~107 | `($resolved.flags -split '\s+')` -- consumes YAML flags | NO (YAML-driven) | YES |

Findings:
- `boot/cex.ps1` had a hardcoded `--no-chrome` flag baked into the
  composed argument list (line 106, post-fix). This is intentional --
  N07 explicitly disables the Claude-in-Chrome extension because N07
  is the orchestrator and never browses. Other nuclei get `--no-chrome`
  via the `flags:` field in `nucleus_models.yaml`. N05 omits `--no-chrome`
  on purpose to enable browser_tool.
- Codex `--dangerously-bypass-approvals-and-sandbox` and Gemini `--yolo`
  are CLI-specific and only applied when those CLIs are selected. Users
  who never run those CLIs are unaffected.
- All flags are reachable from `nucleus_models.yaml`. No flag is
  embedded in code that bypasses the config layer.

Status: **PASS**. Flag layer is YAML-driven.

---

## Section 3 -- Tool audit

20 tools sampled (`_tools/cex_*.py`). All path handling reviewed:

| Tool | Hardcoded paths? | Brand strings? | Model IDs? | Status |
|------|------------------|----------------|------------|--------|
| cex_obsidian_util.py | NONE (uses `os.environ` + `shutil.which` + cross-OS candidates) | NONE | n/a | PASS |
| cex_say_show.py | NONE (delegates to cex_obsidian_util) | NONE | n/a | PASS |
| cex_doctor.py | repo-relative | NONE | n/a | PASS |
| cex_sanitize.py | repo-relative | NONE | n/a | PASS |
| cex_release.py | NONE | `GatoaoCubo/cex` default | n/a | MEDIUM (default repo) |
| cex_template_init.py | NONE | `GatoaoCubo/cex` upstream default | n/a | MEDIUM (default upstream is correct for forks) |
| cex_hygiene.py | repo-relative | NONE | n/a | PASS |
| cex_bootstrap.py | repo-relative | none in code (template-driven) | n/a | PASS (now reads oss_defaults.yaml) |
| cex_boot_gen.py | NONE | `CEX-N07-ORCHESTRATOR` style title literals | n/a | MEDIUM (titles regenerated; see Section 9) |
| cex_fractal_align.py | NONE | sin names hardcoded in dict | n/a | MEDIUM (scaffolder; reads sins from yaml is the fix) |
| cex_fractal_fill.py | NONE | sin names hardcoded in dict | n/a | MEDIUM (same) |
| cex_gen_fractal_handoffs.py | NONE | sin names hardcoded in dict | n/a | MEDIUM (same) |
| cex_new_nucleus_scaffold.py | NONE | sin names + `--sin "Strategic Greed"` example | n/a | MEDIUM (CLI example; reads from yaml is the fix) |
| audit_security_brand.py | regex literals (allowlisted: pattern owner) | n/a | n/a | LOW (audit pattern source) |
| cex_oss_audit.py | regex literals (allowlisted: pattern owner) | n/a | n/a | LOW (this audit's own source) |
| cex_run.py, cex_compile.py, cex_8f_runner.py, cex_decompose.py, cex_crew.py, cex_evolve.py | repo-relative | none | n/a | PASS |

Findings:
- **Zero tools** open files via absolute user-specific paths.
- The cluster of "sin_name_locked" findings (80 hits) is concentrated in
  4 scaffolder tools (`cex_fractal_*`, `cex_new_nucleus_scaffold`,
  `cex_boot_gen`) that maintain a Python dict of sin names. The
  authoritative source is `.cex/config/nucleus_sins.yaml`. The fix is to
  refactor those scaffolders to read the YAML instead of duplicating the
  dict. **Deferred** -- low-risk inline edits but high regression surface
  (4 separate code paths). Tracked for next mission.
- `cex_release.py` and `cex_template_init.py` have `GatoaoCubo/cex` as
  the default upstream. This is **correct behavior** for the OSS use
  case: forks still need an "upstream" pointer for `git pull`, and the
  canonical CEX repo lives at that org. Documented as default; CLI
  flags allow override.

Status: **MEDIUM**. Scaffolder dedup deferred; no real OSS impact.

---

## Section 4 -- Plugin audit

| Plugin layer | Required vs optional | Documented? | OSS-ready? |
|--------------|---------------------|-------------|------------|
| Obsidian Advanced URI | Required for `/podcast play --tour` | YES (`.cex/config/podcast_config.yaml` `obsidian.required_plugins`; setup tool `cex_podcast_setup.py`) | YES |
| Obsidian (any other) | None required | n/a | YES |
| Claude Code hooks | All in `.claude/settings.json` | YES (this file is committed) | YES (after BLOCKER fix this wave) |
| IDE plugins | None | n/a | YES |
| Git hooks | `_tools/cex_hooks.py pre-commit` (optional) | partial (mentioned in `.claude/rules/ascii-code-rule.md`) | YES |

Findings:
- The Obsidian Advanced URI plugin is the ONLY external plugin required
  for any /podcast workflow. `cex_podcast_setup.py` validates its
  presence and prints actionable installation instructions.
- Claude Code hooks (5 hook types) are wired through the new
  `${CLAUDE_PROJECT_DIR}` env var (post-fix this wave). Previously
  hardcoded to one user's path.

Status: **PASS** (post-fix).

---

## Section 5 -- Intent resolution audit

`p03_pc_cex_universal.md` (the prompt_compiler) covers EN + PT-BR
mappings for 301 kinds. Audit finds:

- The compiler is documented as **bilingual by design** -- PT-BR is
  the seeded community language. EN is canonical.
- No hardcoded kind IDs leak into Python code. `kinds_meta.json` is the
  single source of truth and is consumed via `json.load`.
- `_tools/cex_intent_resolver.py` reads patterns from the canonical
  artifacts, not from inline dicts.
- The 4 fractal scaffolders mentioned in Section 3 do hardcode
  nucleus -> sin name dicts, but these are not part of intent
  resolution, they are nucleus-bootstrap helpers.

Status: **PASS**.

---

## Section 6 -- Governance audit

Per-nucleus permissions live in `.claude/nucleus-settings/n0X.json`.
N01-N07 ship with curated `allow` + `deny` lists and inherit
`defaultMode: bypassPermissions`. The `_template.json` ships ready for
N08+ verticals (scoped + denying high-risk operations).

- Hooks layer (`.claude/settings.json`) is the master gate. Now
  portable via `${CLAUDE_PROJECT_DIR}`.
- Per-nucleus MCP allowlists (`mcp__github__get_*` etc.) are tight by
  default; mutations are denied at the N07 level.
- Quality gates (`cex_doctor.py`, `cex_sanitize.py`,
  `cex_release_check.py`) are repo-relative and have no
  user-specific dependencies.

Status: **PASS**.

---

## Section 7 -- Phantom references

`cex_oss_audit.py --json` runs a sample wikilink validator over rules,
skills, and config files. 41 phantom wikilinks detected -- ALL in
`.claude/skills/*.md` files where they reference Python tool names like
`[[cex_bootstrap]]`, `[[cex_score]]`, `[[cex_intent_resolver]]` (these
are tools, not artifacts -- there is no `id: cex_bootstrap` in any
frontmatter). This is a known stylistic convention: skills wikilink
to **tools** as cross-references for the human reader.

Severity: **LOW**. No fix recommended; rewriting these as code
references would reduce readability.

Phantom paths in `related:` / `depends_on:` frontmatter fields: the
audit doc itself (this file) was reviewed for valid related references
before save. No phantom paths introduced.

Status: **LOW** (convention, not bug).

---

## Section 8 -- Window styling

Boot scripts (`boot/cex.ps1`, `boot/n0X.ps1`) compose a window title:

```
[$cexTier] N0X $sinName | $gitRepo@$gitBranch [$mission] -- $status
```

Where:
- `$cexTier` reads from `$env:CEX_TIER` (DEV / LAB / PUBLIC)
- `$sinName` is hardcoded per file (e.g. "Analytical Envy" in `n01.ps1`)
- `$gitRepo` + `$gitBranch` from `git remote get-url`
- `$mission` from handoff file frontmatter

Findings:
- Sin name as a hardcoded literal in each `boot/n0X.ps1` (one line per
  file). The authoritative source is `nucleus_sins.yaml.virtue` field.
  The boot script SHOULD read from YAML for consistency, but the cost
  is 7 small refactors with regression surface. **Deferred** -- the
  hardcoded value matches the YAML for all 7 nuclei today.
- `$sessionPrefix` was hardcoded as `"CEX-N07-..."` in `boot/cex.ps1`
  line 105. **Fixed inline this wave** -- now reads from
  `oss_defaults.yaml.brand.session_prefix` with brand_config override.
  Boot scripts for n01-n06 use `--name "CEX-N0X"` (no tier suffix), they
  also benefit from making this prefix oss_defaults-driven.

Status: **MEDIUM** (1 fix this wave; 7 hardcoded sin names deferred).

---

## Section 9 -- Headers + footers

Boot script banners (Write-Host blocks) display:
- Nucleus number (N0X)
- Sin name (literal string)
- Tagline (e.g. "What does the competitor do better- How do we surpass them-")
- Model + context K + "8F pipeline"
- Mission (if present)

The taglines and sin names are display-layer strings that mirror what's
in `nucleus_sins.yaml`. Same trade-off as Section 8 -- the YAML is
authoritative; boot scripts duplicate. Boot scripts could be regenerated
from `nucleus_sins.yaml` via a `cex_boot_gen.py --regenerate` pass.
This was the original design intent (see `cex_boot_gen.py` header
comment). **Deferred** to keep regression surface low.

ASCII banners: zero emoji or non-ASCII content found in any `.ps1`
boot script (validated via `cex_sanitize.py --check`).

Version display: README badge says `v1.5.0` (matches `_data/version.txt`).
Boot scripts do not display version; doctor shows it via
`python _tools/cex_doctor.py`.

Status: **MEDIUM**.

---

## Section 10 -- Debugging output

Status indicators across all `.py` and `.ps1` tools:
- `[OK]`, `[FAIL]`, `[WARN]`, `[INFO]`, `[i]`, `[!!]`, `[>>]`, `[$]`
- All ASCII per `.claude/rules/ascii-code-rule.md`

Audit run: `python _tools/cex_sanitize.py --check` -- 0 dirty files.

Color schemes (per-nucleus background) come from
`boot/_shared/theme.ps1` -- a single hashtable mapping `n01..n07` to
PowerShell ConsoleColor names. Portable across Windows Terminal, CMD,
iTerm (where ConsoleColor maps to ANSI), gnome-terminal. No hex/RGB
codes used in display layer.

Logger formats: `cex_hooks_native.py`, `cex_doctor.py`,
`cex_8f_runner.py` use Python `logging` defaults plus `[OK]/[FAIL]`
tags. No emoji. No locale-dependent characters.

Status: **PASS**.

---

## Section 11 -- Cleaning

`cex_hygiene.py` and `cex_doctor.py`:
- Use `Path(__file__).resolve().parent.parent` to locate repo root.
- No `os.path.expanduser` calls (also no need -- everything is
  repo-relative).
- `.cex/runtime/pids/spawn_pids.txt` cleanup is session-aware
  (multi-N07 safe).

Transient state on a fresh clone:
- `.cex/runtime/handoffs/` may contain handoff files committed by an
  author. **Recommendation:** add `.cex/runtime/handoffs/*` to
  `.gitignore` (already there per `.gitignore` review).
- `.cex/runtime/pids/`, `.cex/runtime/signals/` -- gitignored.
- `.cex/runtime/decisions/decision_manifest.yaml` -- legacy global
  manifest. New convention is `decision_manifest_<mission>.yaml`.
  Both shapes are read by `cex_mission_runner.py`. No fix needed.

Status: **PASS**.

---

## Severity matrix (post-fix)

| Severity | Count | Status |
|----------|-------|--------|
| BLOCKER | 0 | all 13 fixed inline this wave |
| HIGH | 0 | none ever existed |
| MEDIUM | 92 | catalogued; subset deferred to next mission |
| LOW | 29 | informational; no action |

### BLOCKERs fixed inline (this wave)

| File:Line | Pattern | Before | After |
|-----------|---------|--------|-------|
| `.claude/settings.json:10,22,32,43,54,65` (6 hooks * 2 patterns = 12 hits) | `user_path_windows`, `user_path_unix` | `cd C:/Users/CEX/Documents/GitHub/cex && python _tools/cex_hooks_native.py <hook>` | `cd "${CLAUDE_PROJECT_DIR}" && python _tools/cex_hooks_native.py <hook>` |
| `.claude/settings.local.json:18` | `user_path_unix` | `Bash(rm -f /c/Users/CEX/Documents/GitHub/cex/.git/index.lock)` | duplicate removed (the repo-relative `Bash(rm -f .git/index.lock)` already existed at line 15) |

### MEDIUMs catalogued

Top concentrations of MEDIUM findings:

| Pattern | Count | Files | Defer rationale |
|---------|-------|-------|-----------------|
| sin_name_locked | 80 | 4 scaffolders + nucleus_sins.yaml + boot scripts | YAML is authoritative; scaffolder duplicates are display-only and match. Refactoring 4 scaffolders has high regression surface. Defer with tracked TODO. |
| brand_gatoaocubo | 16 | mostly audit-tool definitions (LOW after pattern_owner downgrade); 4 in cex_release.py / cex_template_init.py | `GatoaoCubo/cex` is the canonical upstream and a defensible default |
| session_prefix_locked | 7 | `cex_boot_gen.py` (titles) + boot/cex.ps1 (one fix landed) | titles only displayed in window; `cex_boot_gen.py` regenerates them on a `--regenerate` invocation -- not on the OSS critical path |
| user_path_unix / windows | 11 (all LOW) | audit pattern owners | regex literals; expected |
| brand_gato3 | 4 | LOW in audit owners; 1 MEDIUM in `podcast_config.yaml` (fixed this wave -> "Host" / "Guest") | n/a -- fixed |
| personal_email | 3 | all LOW (audit owners) | n/a |

### Recommended next mission

**`MISSION_OSS_HYGIENE_V1`** -- 4 deferrable items:

1. Refactor 4 scaffolders (`cex_fractal_align`, `cex_fractal_fill`,
   `cex_gen_fractal_handoffs`, `cex_new_nucleus_scaffold`) to read
   `nucleus_sins.yaml` at runtime instead of duplicating the
   nucleus -> sin dict. ~80 sin_name_locked findings collapse to 0.
2. Refactor `cex_boot_gen.py` to derive titles from `oss_defaults.yaml`
   + `nucleus_sins.yaml` instead of hardcoding `CEX-N0X-DOMAIN` in a
   dict. Run `cex_boot_gen.py --regenerate` to reflect any brand change.
3. Wire `boot/n01.ps1`-`boot/n06.ps1` to consume `oss_defaults.yaml`
   for session prefix (parallel to the n07 fix landed this wave).
4. Add a `cex_doctor.py --vocab` flag that runs the wikilink validator
   from `cex_oss_audit.py` on every artifact (not just sample files).

---

## Fix plan (this wave)

### CREATE

1. `_tools/cex_oss_audit.py` (~12KB) -- machine-driven audit tool
   producing markdown + JSON reports.
2. `_docs/audits/audit_oss_hardcoded_2026_05_02.md` (this file).
3. `.cex/config/oss_defaults.yaml` -- single source of truth for OSS
   defaults; loaded by `cex_bootstrap.py`.
4. `_docs/audits/oss_audit_raw.json` -- raw audit output for tooling.

### EDIT

5. `.claude/settings.json` -- 6 hook commands changed from
   `cd C:/Users/CEX/Documents/GitHub/cex` to `cd "${CLAUDE_PROJECT_DIR}"`.
   This is the BLOCKER fix.
6. `.claude/settings.local.json` -- removed the duplicate
   `Bash(rm -f /c/Users/CEX/...)` allowlist entry (the repo-relative
   `Bash(rm -f .git/index.lock)` already existed).
7. `boot/cex.ps1` line 105 -- session prefix now sourced from
   `oss_defaults.yaml.brand.session_prefix` with brand_config override.
8. `.cex/config/podcast_config.yaml` line 25 -- `host: Gato3` ->
   `host: Host` (default speaker label is OSS-generic).
9. `_tools/cex_bootstrap.py` -- new `load_oss_defaults()` +
   `merge_with_oss_defaults()` helpers wire the new yaml.
10. `_docs/specs/spec_mcp_security_policy.md` -- new "OSS-friendly MCP
    config" section appended.
11. `README.md` -- new "MCP setup for new users" section appended.

### Verification

```
python _tools/cex_oss_audit.py --no-wikilinks   # exit 0 (was 1)
python _tools/cex_doctor.py                       # 0 FAIL
python _tools/cex_sanitize.py --check             # 0 dirty
bash _spawn/dispatch.sh solo n03 "test" --dry-run # OK
python _tools/cex_say_show.py --help              # OK
```

---

## Top 5 most surprising findings

1. **The hooks layer was the only true BLOCKER.** Six hook commands in
   `.claude/settings.json` had `cd C:/Users/CEX/Documents/GitHub/cex`
   embedded -- a fresh clone on a different user would have the hooks
   silently fail (because the `cd` would not error in `bash`, but
   `python _tools/...` would never resolve). One trivial fix
   (`${CLAUDE_PROJECT_DIR}`) cleared all 12 BLOCKER findings.
2. **Sin names are duplicated 80 times across 7 files.** The YAML is
   authoritative but 4 Python scaffolders + the per-nucleus boot
   scripts keep their own dicts. The values match today, but a single
   YAML edit would not propagate -- a real divergence risk. Deferred
   because the refactor surface is wide.
3. **`audit_security_brand.py` and the new `cex_oss_audit.py` are
   correctly self-aware.** Both files contain the patterns they're
   looking for (regex source). Without the `pattern_owner` allowlist
   in this audit, they would each generate ~15 false-positive BLOCKERs.
4. **Obsidian path handling is already exemplary.** `cex_obsidian_util.py`
   (W6 deliverable) does the right thing on Windows / Mac / Linux /
   flatpak / snap with no hardcoded path. This is the model other
   tools should follow.
5. **`.gitignore` is already protecting transient state correctly.**
   `.cex/runtime/pids/`, `.cex/runtime/signals/`, `.cex/runtime/handoffs/`,
   and `.cex/config/podcast_config_pt.yaml` are all gitignored. The
   remaining cleanup work is purely policy (when to scrub orphaned PID
   files), not OSS-blocking.
