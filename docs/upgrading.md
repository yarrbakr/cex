---
id: upgrading
kind: context_doc
pillar: P09
nucleus: N05
title: "CEXAI Upgrading Guide"
quality: null
density_score: null
created: "2026-05-02"
sin_lens: gating_wrath
mission: MISSION_GAPFILL_R5_R10
---

# CEXAI Upgrading Guide

CEXAI follows a **pull model**: you control when to update. Every upgrade is a deliberate `git pull` followed by mandatory validation. Public: `github.com/GatoaoCubo/cex`. Lab: `github.com/GatoaoCubo/cex-lab`.

## What changed per minor version

| Version | Breaking? | Migration steps | How to verify |
|---------|-----------|-----------------|---------------|
| v1.0.0 -> v1.5.0 | NO | `git pull origin main` + run validation pipeline | `cex_doctor.py` returns 0 FAIL |
| v1.5.x patches | NO | Pull-only; no schema changes | `cex_hooks.py validate-all` returns 0 errors |
| v1.5.x -> v1.6.x | NO (planned) | Pull + recompile artifacts | `cex_compile.py --all --rebuild` succeeds |
| v1.x -> v2.x | YES (TBD) | Run `cex_migrate.py --from <old> --to <new>` BEFORE first command | `cex_flywheel_audit.py audit` returns 100% WIRED |

For every major version bump, you MUST read `CHANGELOG.md` BEFORE pulling. Skipping this WILL cause silent state corruption.

## How to upgrade

### Strategy 1: Direct clone (latest stable)

```bash
git pull origin main
```

### Strategy 2: Fork workflow (your commits + upstream)

```bash
git remote add upstream https://github.com/GatoaoCubo/cex.git
git fetch upstream
git merge upstream/main          # OR: git rebase upstream/main
```

### Strategy 3: Tag pin (production)

```bash
git fetch --tags
git checkout v1.5.0              # Detached HEAD at the tag
git checkout -b prod-v1.5 v1.5.0 # OR: pin a long-running branch
```

### Mandatory post-pull validation

After ANY upgrade, you MUST run the full validation pipeline. The system WILL block at the first failed gate:

```bash
python _tools/cex_doctor.py                            # MUST: 0 FAIL
python _tools/cex_hooks.py validate-all                # MUST: 0 errors
python _tools/cex_flywheel_audit.py audit              # MUST: 100% WIRED
python _tools/cex_compile.py --all                     # MUST: succeed
python _tools/cex_sanitize.py --check --scope _tools/  # MUST: 0 violations
```

BLOCK if any gate fails: do NOT dispatch (`/grid`, `/mission`, `/build`) until every gate is green. Dispatching on a broken pull WILL corrupt artifacts and signals.

## Common upgrade issues

| Symptom | Cause | Fix (MUST run) |
|---------|-------|----------------|
| `brand_config.yaml` conflict | Upstream added a field; your customizations diverged | `git checkout --ours .cex/brand/brand_config.yaml` + merge new field manually |
| `nucleus_models.yaml` conflict | Upstream added a nucleus or fallback chain | Merge manually: preserve YOUR overrides + ADD upstream additions |
| `compiled/*.yaml` conflict | Auto-generated artifacts diverged | `rm -rf compiled/ && python _tools/cex_compile.py --all` |
| `CLAUDE.md` conflict | Compiled from your brand | `python _tools/cex_compile.py --target claude-md` |
| `cex_doctor.py` FAIL after pull | Schema or wiring drift | `python _tools/cex_doctor.py --fix-suggestions` then re-run |
| `cex_sanitize.py` FAIL | Non-ASCII in code files | `python _tools/cex_sanitize.py --fix --scope _tools/` |
| `ImportError` after pull | `requirements.txt` changed | `pip install -r requirements.txt --upgrade` MUST run before any tool |
| Detached HEAD on tag pin | Expected at `git checkout v1.x` | Return: `git checkout main`; OR pin: `git checkout -b prod-v1.5 v1.5.0` |

## Rollback procedure

If an upgrade breaks your instance, you MUST roll back BEFORE attempting any other operation. Every dispatch on a broken state WILL corrupt signals and quality scores.

### Step 1 (MUST): Stop all running dispatches

```bash
bash _spawn/dispatch.sh stop          # Kills MY session's nuclei only
bash _spawn/dispatch.sh status        # Verify 0 active
```

### Step 2 (MUST): Identify the last working commit

```bash
git log --oneline -10                 # Last 10 commits
git reflog                            # Local history including resets
```

### Step 3 (MUST): Reset to the working state

```bash
# Option A: reset to a commit (reflog preserves the discarded state)
git reset --hard <previous_sha>

# Option B: roll back to the previous tag
git checkout v1.4.0

# Option C: keep a recovery branch BEFORE reset
git branch recovery-pre-rollback HEAD && git reset --hard <previous_sha>
```

### Step 4 (MUST): Re-run the validation pipeline

```bash
python _tools/cex_doctor.py
python _tools/cex_hooks.py validate-all
python _tools/cex_flywheel_audit.py audit
```

BLOCK if any gate still FAILS: the corruption pre-dates the pull. Open an issue with the doctor output before retrying.

### Step 5 (MUST): Commit local work BEFORE the next pull attempt

```bash
git status                            # MUST show clean tree
git stash list                        # MUST be empty OR explicitly applied
```

A rollback WILL discard uncommitted changes. You MUST `git stash` or `git commit` local work BEFORE running `git reset --hard`.

## Updating SDK dependencies

If `requirements.txt` or `requirements-llm.txt` changed upstream:

```bash
pip install -r requirements.txt --upgrade
pip install -r requirements-llm.txt --upgrade
pip install -e ".[sdk-all]"            # Optional SDK extras
```

Skipping this step WILL produce `ImportError` at the next dispatch.

## Update notification

CEXAI does NOT phone home. Track releases via the public repo:

- Releases: `https://github.com/GatoaoCubo/cex/releases`
- RSS: `https://github.com/GatoaoCubo/cex/releases.atom`

## FAQ (hard answers)

- **Will pulling overwrite my brand config?** NO. `brand_config.yaml` is in `.gitignore` for forks; merges respect your local copy.
- **Will pulling overwrite my added kinds / nuclei?** NO. `git pull` only modifies files present in both local and upstream.
- **Can I skip a release?** YES. Patches are non-cumulative. You MAY jump v1.3.0 -> v1.5.0 directly. You MUST still read every intermediate `CHANGELOG.md` section.
- **How often MUST I pull?** Production: pin to a tag, pull on planned upgrades only. Active development: pull weekly. Experimental: track lab.

## Related

- `CHANGELOG.md` - per-version change history (read BEFORE every major bump)
- `CONTRIBUTING.md` - contributor sync flow
- `_docs/specs/spec_exchange_protocol.md` - the exchange protocol that governs sync
- `README.md` - project overview and entry points
