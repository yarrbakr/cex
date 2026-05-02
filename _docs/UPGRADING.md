# Staying Updated

This guide covers how to keep your local CEXAI clone in sync with the upstream public repository, handle conflicts cleanly, and pin to specific versions when stability matters.

CEXAI ships frequently. The public repo at `github.com/GatoaoCubo/cex` receives stable releases (v1.x, v2.x). The lab repo at `github.com/GatoaoCubo/cex-lab` is the development line.

## Pull Model

CEXAI follows a **pull model**: you decide when to update. Nothing auto-updates. Every pull is a deliberate `git pull` followed by validation. This preserves sovereignty -- your brand, your knowledge, your timing.

| Strategy | When | Command |
|----------|------|---------|
| Latest stable | You want the most recent release | `git pull origin main` |
| Pin to a tag | You want a frozen reference for production | `git checkout v1.5.0` |
| Track dev line | You want to test unreleased features | Add lab remote (see below) |

## Strategy 1: Direct Clone (Latest Stable)

If you cloned directly from the public repo:

```bash
git pull origin main
```

This pulls all commits and tags from the public main branch.

After pulling, ALWAYS validate the system:

```bash
python _tools/cex_doctor.py
python _tools/cex_hooks.py validate-all
python _tools/cex_flywheel_audit.py audit
```

Expected: 0 FAIL on doctor, 0 errors on hooks, 100% WIRED on audit.

If a check fails, the pull introduced incompatibility with your local state. See the conflict section below.

## Strategy 2: Fork Workflow

If you forked the repo and added your own commits:

```bash
git remote add upstream https://github.com/GatoaoCubo/cex.git
git fetch upstream
git merge upstream/main         # or: git rebase upstream/main
```

`merge` preserves your commit history; `rebase` creates a linear history. Pick whichever fits your team's git policy.

After merge/rebase:

```bash
python _tools/cex_doctor.py
```

## Strategy 3: Tag Pinning (Production)

If you run CEXAI in production or need reproducibility, pin to a specific tag:

```bash
git fetch --tags
git checkout v1.5.0
```

You are now in a detached HEAD state at v1.5.0. To return to main:

```bash
git checkout main
```

To pin a long-running branch to a tag:

```bash
git checkout -b prod-v1.5 v1.5.0
```

## Conflict Handling

The most common conflicts after `git pull` are in user-customized files. CEXAI ships defaults; you customize them. When upstream changes the same file, git flags a conflict.

### Files that commonly conflict

| File | Reason | Resolution |
|------|--------|------------|
| `.cex/brand/brand_config.yaml` | Your brand identity | Keep yours (`git checkout --ours`) |
| `.cex/config/nucleus_models.yaml` | Your routing preferences | Merge manually -- new fields from upstream + your overrides |
| `.env` | Your API keys | Keep yours (already in `.gitignore`, should not conflict) |
| `CLAUDE.md` | Compiled from your brand | Re-run `python _tools/cex_compile.py --target claude-md` |
| `compiled/*.yaml` | Auto-generated | Delete and re-run `python _tools/cex_compile.py --all` |

### Standard conflict workflow

```bash
git pull origin main
# Conflicts reported

# For each conflicted file, decide:
# (a) Keep yours: git checkout --ours <file>
# (b) Take upstream: git checkout --theirs <file>
# (c) Merge manually: edit the file, resolve <<<< markers

# After resolving:
git add <files>
git commit -m "merge: upstream main into <branch>"
```

### Brand config conflict (most common)

Your `brand_config.yaml` is sacred -- it carries your identity. If upstream adds a new field:

```bash
# Option 1: Keep yours, then add the new field manually
git checkout --ours .cex/brand/brand_config.yaml
# Edit and add the new field from upstream

# Option 2: Re-run bootstrap (interactive)
python _tools/cex_bootstrap.py --update
```

### Compiled artifacts conflict

`compiled/*.yaml` files are auto-generated. Never resolve them manually:

```bash
# Drop both versions and rebuild
rm -rf compiled/
python _tools/cex_compile.py --all
```

## Migration Notes (Breaking Changes)

CEXAI follows SemVer. Major version bumps (v1.x -> v2.x) may include breaking changes.

| From | To | Breaking changes |
|------|-----|------------------|
| v1.5.0 | v1.6.x | None (planned: more stable releases on v1.x) |
| v1.x | v2.x | TBD -- will ship with migration script in `_tools/cex_migrate.py` |

When a major version bumps, read the corresponding section in `CHANGELOG.md` BEFORE pulling. Migration scripts, when needed, are documented and run with:

```bash
python _tools/cex_migrate.py --from v1.5.0 --to v2.0.0
```

## Validation Pipeline (always run after pull)

```bash
# 1. Structural integrity
python _tools/cex_doctor.py

# 2. Frontmatter compliance
python _tools/cex_hooks.py validate-all

# 3. Cross-wire integrity
python _tools/cex_flywheel_audit.py audit

# 4. Compile pipeline
python _tools/cex_compile.py --all

# 5. ASCII compliance for code
python _tools/cex_sanitize.py --check --scope _tools/

# 6. Optional: full system test (offline, no LLM cost)
python _tools/cex_system_test.py --quick
```

Any FAIL on these checks indicates a post-pull issue. Most are auto-fixable:

```bash
python _tools/cex_doctor.py --fix-suggestions
python _tools/cex_compile.py --all --rebuild
python _tools/cex_sanitize.py --fix --scope _tools/
```

## Updating SDK Dependencies

If `requirements.txt` changed upstream:

```bash
pip install -r requirements.txt --upgrade
pip install -r requirements-llm.txt --upgrade
```

Optional SDK extras:

```bash
pip install -e ".[sdk-all]"
```

## Rolling Back

If a pull broke your instance:

```bash
# Find the previous commit
git log --oneline -10

# Reset to the working commit
git reset --hard <previous_sha>

# Or roll back to the previous tag
git checkout v1.4.0
```

Always commit your local work before pulling so a rollback never loses changes.

## Update Notification

CEXAI does not phone home. To learn about new releases, watch the public repo:

```
https://github.com/GatoaoCubo/cex/releases
```

Or subscribe to the changelog via RSS:

```
https://github.com/GatoaoCubo/cex/releases.atom
```

## Frequently Asked

**Q: Will pulling overwrite my brand config?**
A: No. `brand_config.yaml` is in `.gitignore` for forks and merges respect your local copy via the conflict workflow above.

**Q: Will pulling overwrite my added kinds / nuclei?**
A: No. New artifacts you create live in your branches. `git pull` only touches files that exist in both lab and public.

**Q: Can I skip a release?**
A: Yes. CEXAI patches are non-cumulative -- you can jump from v1.3.0 directly to v1.5.0. Read the CHANGELOG for any in-between migration notes.

**Q: How often should I pull?**
A: Production: pin to a tag, pull only on planned upgrades. Active development: pull weekly. Experimental: track lab.

## Related

- `CHANGELOG.md` -- per-version change history
- `CONTRIBUTING.md` -- contributor sync flow
- `_docs/specs/spec_exchange_protocol.md` -- the exchange protocol that governs sync
- `README.md` -- project overview and entry points
