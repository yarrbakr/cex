#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cex_oss_audit -- audit hardcoded user/brand patterns + phantom references.

OSS-friendliness gate: scans the repo for patterns that would break a fresh
clone for any user other than the original author. Designed to finish in
<60 s by using simple regex over a curated file glob (no AST, no recursion
into .git/.cex/cache).

Severity rubric:
    BLOCKER  -- OSS user can't run as-is (executable code with hardcoded
                user-specific path or credential).
    HIGH     -- user must edit a config to use it (default value points at
                the original author's brand or vault).
    MEDIUM   -- noisy warnings or aesthetic locks (window titles, sin
                strings in display layer).
    LOW      -- cosmetic; informational only (legacy paths, deprecated
                naming).

Outputs:
    Markdown summary (default, stdout).
    JSON report when --json is passed (machine-readable, used by the
    audit doc generator).

Exit codes:
    0 -- no BLOCKERs found.
    1 -- BLOCKERs found.

ASCII-only per .claude/rules/ascii-code-rule.md.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent

# --- Hardcoded patterns ------------------------------------------------------
# Each tuple: (pattern_name, regex, severity, description)
HARDCODED_PATTERNS: List[Tuple[str, re.Pattern, str, str]] = [
    (
        "user_path_windows",
        re.compile(r"C:\\\\Users\\\\CEX|C:/Users/CEX", re.IGNORECASE),
        "BLOCKER",
        "Hardcoded Windows user path (C:\\Users\\CEX)",
    ),
    (
        "user_path_unix",
        re.compile(r"/Users/cex(?:/|\b)|/home/cex(?:/|\b)", re.IGNORECASE),
        "BLOCKER",
        "Hardcoded Unix user path (/Users/cex or /home/cex)",
    ),
    (
        "brand_gato3",
        re.compile(r"\bGato3\b|\bGATO3\b", re.IGNORECASE),
        "MEDIUM",
        "Hardcoded brand identifier 'Gato3' (should be configurable)",
    ),
    (
        "brand_gatoaocubo",
        re.compile(r"gatoaocubo3?\.com|GatoaoCubo", re.IGNORECASE),
        "MEDIUM",
        "Hardcoded brand domain or org",
    ),
    (
        "personal_email",
        re.compile(r"financeiro@gatoaocubo\d?", re.IGNORECASE),
        "HIGH",
        "Hardcoded personal email address",
    ),
    (
        "session_prefix_locked",
        re.compile(r'"CEX-N0\d+-'),
        "MEDIUM",
        "Hardcoded session prefix CEX-N0X (should derive from oss_defaults)",
    ),
    (
        "sin_name_locked",
        re.compile(
            r'"(Orchestrating Sloth|Analytical Envy|Creative Lust|Inventive Pride|'
            r'Knowledge Gluttony|Gating Wrath|Strategic Greed)"'
        ),
        "MEDIUM",
        "Hardcoded sin name (should source from nucleus_sins.yaml)",
    ),
]

# --- File globs ---------------------------------------------------------------
# Files to scan, by category. Restricted to executable + config layers; we
# skip pure documentation (markdown is allowed to mention paths/brands).
SCAN_GLOBS = {
    "tools": ["_tools/*.py"],
    "boot": ["boot/*.ps1", "boot/*.sh", "boot/_shared/*.ps1"],
    "spawn": ["_spawn/*.sh", "_spawn/*.ps1"],
    "configs_yaml": [
        ".cex/config/*.yaml",
        ".cex/config/*.yml",
    ],
    "configs_json": [
        ".mcp.json",
        ".mcp-n*.json",
        ".claude/settings.json",
        ".claude/settings.local.json",
        ".claude/nucleus-settings/*.json",
    ],
}

# Skip: vendored code, generated reports, transient state, audits themselves.
SKIP_PARTS = {
    ".git",
    ".venv",
    ".venv_litellm",
    "node_modules",
    "__pycache__",
    "_reports",
    ".cex/runtime",
    ".cex/cache",
    ".cex/archive",
    ".cex/learning_records",
    ".cex/experiments",
    ".cex/temp",
    ".aider.tags.cache.v4",
}

# Files that are EXPECTED to contain brand strings (they ARE brand surface).
BRAND_OWNERS = {
    ".cex/brand/brand_config.yaml",
    ".cex/brand/brand_config_template.yaml",
    ".cex/brand/brand_config_schema.yaml",
    ".cex/instance/instance.yaml",
    ".cex/config/oss_defaults.yaml",
    ".cex/config/nucleus_sins.yaml",
    "CLAUDE.md",
    "_tools/audit_security_brand.py",
    "_tools/cex_oss_audit.py",  # this file
    "_tools/brand_audit.py",
    "_tools/brand_validate.py",
}

# Files that contain pattern definitions (regex literals + descriptions).
# Their findings are ALL downgraded to LOW since the patterns are by design.
PATTERN_OWNERS = {
    "_tools/audit_security_brand.py",
    "_tools/cex_oss_audit.py",
    "_tools/tests/test_audit_security_brand.py",
}


def should_skip(path: Path) -> bool:
    """True if path is in a skipped area."""
    rel = path.relative_to(ROOT) if path.is_absolute() else path
    parts = set(rel.as_posix().split("/"))
    if parts & SKIP_PARTS:
        return True
    rel_str = rel.as_posix()
    for skip in SKIP_PARTS:
        if rel_str.startswith(skip + "/"):
            return True
    return False


def is_brand_owner(path: Path) -> bool:
    """True if path is allowed to contain brand strings."""
    rel = path.relative_to(ROOT) if path.is_absolute() else path
    rel_str = rel.as_posix()
    return rel_str in BRAND_OWNERS


def is_pattern_owner(path: Path) -> bool:
    """True if path defines audit patterns (downgrade all to LOW)."""
    rel = path.relative_to(ROOT) if path.is_absolute() else path
    rel_str = rel.as_posix()
    return rel_str in PATTERN_OWNERS


def collect_files() -> Dict[str, List[Path]]:
    """Resolve globs to file lists."""
    out: Dict[str, List[Path]] = {}
    for cat, globs in SCAN_GLOBS.items():
        files: List[Path] = []
        for g in globs:
            for p in ROOT.glob(g):
                if p.is_file() and not should_skip(p):
                    files.append(p)
        out[cat] = sorted(set(files))
    return out


def scan_file(path: Path) -> List[Dict]:
    """Run all patterns over one file, return findings."""
    findings: List[Dict] = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        return [{"error": f"read_failed: {e}"}]

    rel = path.relative_to(ROOT).as_posix()
    brand_owner = is_brand_owner(path)
    pattern_owner = is_pattern_owner(path)
    lines = text.splitlines()

    for name, regex, severity, desc in HARDCODED_PATTERNS:
        # Pattern owners (audit tool source files): all findings downgraded.
        if pattern_owner:
            eff_sev = "LOW"
        else:
            # Brand owners get brand findings downgraded to LOW.
            eff_sev = severity
            if brand_owner and name.startswith("brand_"):
                eff_sev = "LOW"
            # Personal email outside brand owners is HIGH; inside brand is LOW.
            if brand_owner and name == "personal_email":
                eff_sev = "LOW"

        for i, line in enumerate(lines, start=1):
            # Skip commented-out documentation in shell + py
            stripped = line.lstrip()
            if name.startswith("brand_") and (
                stripped.startswith("#") or stripped.startswith("//")
            ):
                continue
            for m in regex.finditer(line):
                findings.append(
                    {
                        "file": rel,
                        "line": i,
                        "pattern": name,
                        "severity": eff_sev,
                        "description": desc,
                        "snippet": line.strip()[:200],
                    }
                )
    return findings


def scan_wikilinks(path: Path, known_ids: set) -> List[Dict]:
    """Find [[wikilink]] tokens that don't resolve to an artifact id."""
    findings: List[Dict] = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return findings

    rel = path.relative_to(ROOT).as_posix()
    pattern = re.compile(r"\[\[([a-zA-Z0-9_\-./]+)\]\]")
    seen_in_file: set = set()
    for m in pattern.finditer(text):
        target = m.group(1)
        if target in seen_in_file:
            continue
        seen_in_file.add(target)
        # Strip path-style or alias
        bare = target.split("/")[-1].split("|")[0]
        if bare not in known_ids and target not in known_ids:
            findings.append(
                {
                    "file": rel,
                    "wikilink": target,
                    "severity": "LOW",
                    "description": "Phantom wikilink (no matching artifact id)",
                }
            )
    return findings


def collect_known_ids() -> set:
    """Build the set of artifact ids by scanning frontmatter id: fields."""
    ids: set = set()
    # Limit to artifact-bearing dirs for speed.
    artifact_dirs = [
        "N00_genesis",
        "N01_intelligence",
        "N02_marketing",
        "N03_engineering",
        "N04_knowledge",
        "N05_operations",
        "N06_commercial",
        "N07_admin",
        "archetypes",
        "_docs",
        ".claude",
    ]
    id_re = re.compile(r"^id:\s+([a-zA-Z0-9_\-]+)\s*$", re.MULTILINE)
    for d in artifact_dirs:
        dpath = ROOT / d
        if not dpath.exists():
            continue
        for md in dpath.rglob("*.md"):
            if should_skip(md):
                continue
            try:
                head = md.read_text(encoding="utf-8", errors="replace")[:2000]
                m = id_re.search(head)
                if m:
                    ids.add(m.group(1))
            except Exception:
                continue
    # Also accept rule file basenames (often wikilinked)
    rules_dir = ROOT / ".claude" / "rules"
    if rules_dir.exists():
        for md in rules_dir.glob("*.md"):
            ids.add(md.stem)
    # Skill basenames
    skills_dir = ROOT / ".claude" / "skills"
    if skills_dir.exists():
        for md in skills_dir.glob("*.md"):
            ids.add(md.stem)
    return ids


def aggregate(findings: List[Dict]) -> Dict:
    """Group findings into severity buckets + by-pattern + by-category."""
    by_sev: Dict[str, int] = {"BLOCKER": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    by_pattern: Dict[str, int] = {}
    by_file: Dict[str, int] = {}
    for f in findings:
        sev = f.get("severity", "LOW")
        by_sev[sev] = by_sev.get(sev, 0) + 1
        pat = f.get("pattern", f.get("wikilink", "wikilink_phantom"))
        by_pattern[pat] = by_pattern.get(pat, 0) + 1
        fp = f.get("file", "?")
        by_file[fp] = by_file.get(fp, 0) + 1
    return {
        "by_severity": by_sev,
        "by_pattern": by_pattern,
        "top_files": dict(
            sorted(by_file.items(), key=lambda kv: kv[1], reverse=True)[:15]
        ),
    }


def render_markdown(findings: List[Dict], summary: Dict, dur: float) -> str:
    out: List[str] = []
    out.append("# CEX OSS Audit Report")
    out.append("")
    out.append(f"Scanned in {dur:.2f}s. {len(findings)} findings total.")
    out.append("")
    out.append("## Severity")
    out.append("")
    out.append("| Severity | Count |")
    out.append("|----------|-------|")
    for sev in ("BLOCKER", "HIGH", "MEDIUM", "LOW"):
        out.append(f"| {sev} | {summary['by_severity'].get(sev, 0)} |")
    out.append("")
    out.append("## By pattern")
    out.append("")
    out.append("| Pattern | Count |")
    out.append("|---------|-------|")
    for pat, cnt in sorted(
        summary["by_pattern"].items(), key=lambda kv: kv[1], reverse=True
    ):
        out.append(f"| {pat} | {cnt} |")
    out.append("")
    out.append("## Top offending files")
    out.append("")
    out.append("| File | Findings |")
    out.append("|------|----------|")
    for fp, cnt in summary["top_files"].items():
        out.append(f"| {fp} | {cnt} |")
    out.append("")
    out.append("## BLOCKER details (if any)")
    out.append("")
    blockers = [f for f in findings if f.get("severity") == "BLOCKER"]
    if not blockers:
        out.append("(none)")
    else:
        out.append("| File:Line | Pattern | Snippet |")
        out.append("|-----------|---------|---------|")
        for f in blockers[:50]:
            sn = f.get("snippet", "").replace("|", "\\|")
            out.append(f"| {f['file']}:{f.get('line','?')} | {f['pattern']} | `{sn}` |")
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="OSS-friendliness audit for hardcoded patterns + phantom refs."
    )
    parser.add_argument("--json", action="store_true", help="emit JSON to stdout")
    parser.add_argument(
        "--out", type=str, default="", help="write report to file instead of stdout"
    )
    parser.add_argument(
        "--no-wikilinks",
        action="store_true",
        help="skip phantom wikilink scan (faster)",
    )
    parser.add_argument(
        "--max-files",
        type=int,
        default=2000,
        help="cap total files scanned (default 2000)",
    )
    args = parser.parse_args()

    t0 = time.time()
    findings: List[Dict] = []

    # --- Pass 1: hardcoded patterns over executable + config layers ---
    files_by_cat = collect_files()
    total_scanned = 0
    for cat, files in files_by_cat.items():
        for f in files:
            if total_scanned >= args.max_files:
                break
            findings.extend(scan_file(f))
            total_scanned += 1

    # --- Pass 2: phantom wikilinks (sample, not exhaustive) ---
    if not args.no_wikilinks:
        ids = collect_known_ids()
        # Sample from each category to keep wall-time low.
        sample_files: List[Path] = []
        for cat in ("configs_yaml", "configs_json"):
            sample_files.extend(files_by_cat.get(cat, [])[:50])
        # Plus rules and skills (likely to wikilink)
        for sub in (".claude/rules", ".claude/skills"):
            d = ROOT / sub
            if d.exists():
                sample_files.extend(list(d.glob("*.md"))[:30])
        for f in sample_files:
            findings.extend(scan_wikilinks(f, ids))

    summary = aggregate(findings)
    dur = time.time() - t0
    blockers = summary["by_severity"].get("BLOCKER", 0)

    if args.json:
        out = {
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "duration_seconds": round(dur, 3),
            "files_scanned": total_scanned,
            "findings_total": len(findings),
            "summary": summary,
            "findings": findings,
        }
        text = json.dumps(out, indent=2, ensure_ascii=True)
    else:
        text = render_markdown(findings, summary, dur)

    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        print(text)

    return 1 if blockers > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
