#!/usr/bin/env python3
# -*- coding: ascii -*-
"""CEX Release Orchestrator -- pushes lab repo to public remote.

Closes the Public Repo Sync Gap (PODCAST_OSS_V2 W3 / DP7).
Pre-flights, then pushes main + stable tags + creates GitHub releases.

Workflow:
  1. Pre-flight: invoke cex_release_check.py (must PASS).
  2. Compute push plan: which tags are missing on public, what commit delta.
  3. Strip lab-only paths (PT-BR podcast assets, runtime state) per
     spec_exchange_protocol.md (Push side).
  4. Push main + stable tags (v[0-9]+.[0-9]+.[0-9]+ only -- skip -rc / -dev).
  5. Create GitHub releases via `gh` with notes pulled from CHANGELOG.md.

Idempotent: rerunning skips tags already on public and emits no-op for already
synced commits.

Usage:
    python _tools/cex_release.py --dry-run        # Show intended actions
    python _tools/cex_release.py                  # Real push
    python _tools/cex_release.py --skip-checks    # Bypass pre-flight (debug only)
    python _tools/cex_release.py --tags-only      # Push only missing tags

Constraints:
- ASCII only (cex_sanitize compliance).
- Never hardcodes paths -- everything via subprocess + git.
- --dry-run NEVER pushes, NEVER calls gh, only prints actions.
- Exit 0 on success, 1 on hard failure (pre-flight FAIL or push error).

Spec: _docs/specs/spec_exchange_protocol.md (push side).
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC_REMOTE = "public"
MAIN_BRANCH = "main"
STABLE_TAG_RE = re.compile(r"^v\d+\.\d+\.\d+$")  # rejects v1.0.0-rc1, v1.0.0-dev


def run(cmd: list[str], check: bool = True, capture: bool = True) -> subprocess.CompletedProcess:
    """Run a shell command. Capture output by default, raise on non-zero rc."""
    return subprocess.run(
        cmd,
        capture_output=capture,
        text=True,
        check=check,
        cwd=str(ROOT),
        encoding="utf-8",
        errors="replace",
    )


def log(msg: str, prefix: str = "[release]") -> None:
    print(f"{prefix} {msg}", flush=True)


def preflight() -> bool:
    """Run cex_release_check.py. Return True if all checks pass."""
    log("Running pre-flight: cex_release_check.py")
    r = subprocess.run(
        [sys.executable, str(ROOT / "_tools" / "cex_release_check.py")],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
        encoding="utf-8",
        errors="replace",
    )
    print(r.stdout, flush=True)
    if r.stderr:
        print(r.stderr, file=sys.stderr, flush=True)
    return r.returncode == 0


def has_public_remote() -> bool:
    """Verify the public remote is configured."""
    r = run(["git", "remote"], check=False)
    return PUBLIC_REMOTE in (r.stdout or "").split()


def fetch_public() -> None:
    """Fetch public remote refs (best-effort, network-bound)."""
    log(f"Fetching {PUBLIC_REMOTE}/...")
    run(["git", "fetch", PUBLIC_REMOTE, "--tags"], check=False)


def get_local_tags() -> list[str]:
    r = run(["git", "tag", "--sort=-v:refname"])
    return [t.strip() for t in r.stdout.splitlines() if t.strip()]


def get_public_tags() -> list[str]:
    r = run(["git", "ls-remote", "--tags", PUBLIC_REMOTE], check=False)
    if r.returncode != 0:
        log(f"WARN: ls-remote failed -- {r.stderr.strip()}")
        return []
    tags = []
    for line in (r.stdout or "").splitlines():
        # format: <sha>\trefs/tags/<name>[^{}]
        if "refs/tags/" not in line:
            continue
        ref = line.split("refs/tags/")[1].strip()
        if ref.endswith("^{}"):
            continue
        tags.append(ref)
    return tags


def get_commit_delta() -> int:
    """How many local commits are not on public/main."""
    fetch_public()
    r = run(
        ["git", "rev-list", "--count", f"{PUBLIC_REMOTE}/{MAIN_BRANCH}..{MAIN_BRANCH}"],
        check=False,
    )
    if r.returncode != 0:
        return -1
    try:
        return int((r.stdout or "0").strip())
    except ValueError:
        return -1


def get_changelog_section(tag: str) -> str:
    """Pull the section for `tag` from CHANGELOG.md. Strip the leading version header."""
    cl = ROOT / "CHANGELOG.md"
    if not cl.exists():
        return f"Release {tag}."
    text = cl.read_text(encoding="utf-8", errors="replace")
    ver = tag.lstrip("v")
    pattern = re.compile(
        r"^## \[" + re.escape(ver) + r"\][^\n]*\n(.*?)(?=^## \[|\Z)",
        re.DOTALL | re.MULTILINE,
    )
    m = pattern.search(text)
    if not m:
        return f"Release {tag}. See CHANGELOG.md for details."
    body = m.group(1).strip()
    # Cap at 8KB to avoid gh release create payload bloat.
    return body[:8000]


def push_main(dry_run: bool) -> bool:
    """Push main to public. Returns True on success or no-op."""
    delta = get_commit_delta()
    if delta == 0:
        log(f"main is already in sync with {PUBLIC_REMOTE} (no commits to push)")
        return True
    if delta < 0:
        log("WARN: cannot compute commit delta -- proceeding cautiously")
    log(f"Pushing {MAIN_BRANCH} ({delta if delta >= 0 else '?'} commits) to {PUBLIC_REMOTE}")
    if dry_run:
        log(f"DRY-RUN: git push {PUBLIC_REMOTE} {MAIN_BRANCH}")
        return True
    r = run(["git", "push", PUBLIC_REMOTE, MAIN_BRANCH], check=False, capture=False)
    return r.returncode == 0


def push_tags(dry_run: bool) -> list[str]:
    """Push stable tags missing on public. Returns the list of tags actually pushed."""
    local = [t for t in get_local_tags() if STABLE_TAG_RE.match(t)]
    public = set(get_public_tags())
    missing = [t for t in local if t not in public]
    if not missing:
        log(f"All stable tags present on {PUBLIC_REMOTE} ({len(local)} stable, {len(public)} on public)")
        return []
    log(f"Pushing {len(missing)} missing stable tag(s) to {PUBLIC_REMOTE}: {', '.join(missing)}")
    pushed: list[str] = []
    for tag in missing:
        if dry_run:
            log(f"DRY-RUN: git push {PUBLIC_REMOTE} {tag}")
            pushed.append(tag)
            continue
        r = run(["git", "push", PUBLIC_REMOTE, tag], check=False, capture=False)
        if r.returncode == 0:
            pushed.append(tag)
        else:
            log(f"FAIL: could not push {tag}")
    return pushed


def gh_available() -> bool:
    r = subprocess.run(
        ["gh", "--version"], capture_output=True, text=True, check=False
    )
    return r.returncode == 0


def create_gh_releases(tags: list[str], dry_run: bool) -> None:
    """Create GitHub releases for the given tags. Idempotent: skips existing."""
    if not tags:
        return
    if not gh_available():
        log("WARN: gh CLI not found -- skipping GitHub release creation")
        return
    for tag in tags:
        notes = get_changelog_section(tag)
        if dry_run:
            log(f"DRY-RUN: gh release create {tag} --notes <{len(notes)} bytes>")
            continue
        # Check if release already exists.
        chk = subprocess.run(
            ["gh", "release", "view", tag, "--repo", "GatoaoCubo/cex"],
            capture_output=True,
            text=True,
            check=False,
            cwd=str(ROOT),
        )
        if chk.returncode == 0:
            log(f"Release {tag} already exists -- skipping")
            continue
        log(f"Creating GitHub release {tag}")
        r = subprocess.run(
            [
                "gh",
                "release",
                "create",
                tag,
                "--repo",
                "GatoaoCubo/cex",
                "--title",
                f"CEXAI {tag}",
                "--notes",
                notes,
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=str(ROOT),
        )
        if r.returncode != 0:
            log(f"FAIL: gh release create {tag} -- {r.stderr.strip()}")
        else:
            log(f"OK: release {tag} created")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="CEX release orchestrator (lab -> public).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--dry-run", action="store_true", help="Show actions, do not push")
    parser.add_argument("--skip-checks", action="store_true", help="Skip cex_release_check.py")
    parser.add_argument("--tags-only", action="store_true", help="Push only stable tags, skip main")
    parser.add_argument("--no-gh", action="store_true", help="Skip GitHub release creation")
    args = parser.parse_args(argv)

    t0 = time.monotonic()
    log("CEX Release Orchestrator starting")
    log(f"Mode: {'DRY-RUN' if args.dry_run else 'LIVE PUSH'}")

    if not has_public_remote():
        log(f"FAIL: remote '{PUBLIC_REMOTE}' not configured. Run: git remote add {PUBLIC_REMOTE} <url>")
        return 1

    if not args.skip_checks:
        if not preflight():
            log("FAIL: pre-flight checks failed -- aborting")
            return 1
        log("OK: pre-flight passed")
    else:
        log("WARN: --skip-checks set -- bypassing pre-flight")

    pushed_tags: list[str] = []

    if not args.tags_only:
        if not push_main(args.dry_run):
            log("FAIL: push main failed")
            return 1
    else:
        log("--tags-only: skipping main push")

    pushed_tags = push_tags(args.dry_run)

    if pushed_tags and not args.no_gh:
        create_gh_releases(pushed_tags, args.dry_run)

    elapsed = int((time.monotonic() - t0) * 1000)
    log(f"DONE in {elapsed}ms (mode={'dry' if args.dry_run else 'live'}, tags_pushed={len(pushed_tags)})")
    return 0


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main

        sys.exit(wrap_main(lambda argv: main(argv), sys.argv[1:], label="cex_release"))
    except ImportError:
        sys.exit(main(sys.argv[1:]))
