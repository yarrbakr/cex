#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CEX Doctor v3.0 -- 12-Pillar ISO Architecture + Density + Completeness.

Usage:
  python _tools/cex_doctor.py          # diagnose only
  python _tools/cex_doctor.py --fix    # diagnose + auto-fix naming issues
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
BUILDERS_DIR = ROOT / "archetypes" / "builders"
LIBRARY_DIR = ROOT / "N00_genesis" / "P01_knowledge" / "library"
FIX_MODE = "--fix" in sys.argv

# -- Constants ----------------------------------------------------------------

EXPECTED_KINDS = [
    "architecture",
    "config",
    "eval",
    "feedback",
    "knowledge",
    "memory",
    "model",
    "orchestration",
    "output",
    "prompt",
    "schema",
    "tools",
]
EXPECTED_COUNT = len(EXPECTED_KINDS)  # 12
# =============================================================================
# Size gate -- strategic limits aligned with multi-runtime token economy
# =============================================================================
#
# DECISION: 8 KiB regular / 10 KiB prompt ISOs
#
# Multi-runtime safety analysis:
#   Smallest practical runtime context = 32K tokens (Ollama mid-tier setups).
#   Fixed overhead (system prompt + .claude/rules + reasoning buffer) ~= 10K.
#   Available for ISO loading: ~22K tokens.
#   Typical 8F peak load: 6-8 ISOs simultaneously.
#
# At 8 KiB / ~2K tokens per ISO:
#   - 10 ISOs fit in 22K window (covers peak load with margin)
#   - Aligned with Anthropic/OpenAI ~2K-token system-prompt guidance
#   - User mods get ~1 KiB headroom over current 3.9 KiB avg
#
# Distribution context (3,647 ISOs, post-v1.0.0):
#   p50 = 3,536B | p95 = 6,180B | p99 = 6,778B | max = 7,941B
#
# 8 KiB limit catches only true outliers (>8KB) while accommodating
# natural growth as kinds are enriched and users extend artifacts.
#
# bld_prompt_*.md gets 10 KiB because reasoning_trace + workflow_primitive
# legitimately need more room for trace examples / chain-of-thought blocks.
#
# History: started at 6,144B (rigid, flagged 144 normal files); bumped to
# 7,168B during v1.0.0 self-eval; settled at 8,192B after multi-runtime
# token budget analysis.
# =============================================================================
MAX_BYTES = 8192          # 8 KiB regular ISOs (~2K tokens)
MAX_BYTES_PROMPT = 10240  # 10 KiB prompt ISOs (~2.5K tokens)

# Old ISO names that should no longer exist (migration residue check)
OLD_ISO_NAMES = [
    "manifest", "system_prompt", "instruction", "knowledge_card",
    "output_template", "quality_gate", "examples", "collaboration",
]
# Density floor calibrated against actual distribution (3,646 ISOs):
#   p5 = 0.803 | p10 = 0.815 | p50 = 0.882 | min = 0.773
# Floor 0.75 catches truly sparse files (>25% blank lines) while accommodating
# standard markdown style (blank lines before headers, around code blocks,
# before Related Artifacts table). At 0.75: zero files flagged, gate stays
# meaningful for future bloat detection.
MIN_DENSITY = 0.75
NAMING_RE = re.compile(r"^bld_[a-z][a-z0-9_]+_[a-z][a-z0-9_]+\.md$")

# -- Helpers ------------------------------------------------------------------


def get_frontmatter(path: Path) -> dict[str, Any] | None:
    """Return parsed YAML frontmatter dict, or None if missing/invalid."""
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
        if text.startswith("---"):
            end = text.index("---", 3)
            return yaml.safe_load(text[3:end])
    except Exception:
        pass
    return None


def calc_density(path: Path) -> float:
    """Return density ratio (0.0-1.0): content lines / total lines.

    Filler = empty lines, whitespace-only, bare separators (---).
    Frontmatter block is excluded from calculation.
    """
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return 0.0

    # Strip frontmatter
    body = text
    if text.startswith("---"):
        try:
            end = text.index("---", 3)
            body = text[end + 3 :].lstrip("\n")
        except ValueError:
            pass

    lines = body.splitlines()
    if not lines:
        return 0.0

    content = 0
    for line in lines:
        stripped = line.strip()
        if stripped and stripped != "---":
            content += 1

    return content / len(lines)


def extract_topic_from_dir(dirname: str) -> str:
    """Convert builder dir name to expected topic suffix.

    'agent-builder' -> 'agent'
    'knowledge-card-builder' -> 'knowledge_card'
    'agent-package-builder' -> 'agent_package'
    """
    name = dirname
    if name.endswith("-builder"):
        name = name[: -len("-builder")]
    elif name.endswith("_builder"):
        name = name[: -len("_builder")]
    return name.replace("-", "_")


def expected_filename(kind: str, topic: str) -> str:
    return f"bld_{kind}_{topic}.md"


def parse_bld_filename(filename: str) -> tuple[str, str] | None:
    """Parse bld_{kind}_{topic}.md -> (kind, topic) or None."""
    if not filename.startswith("bld_") or not filename.endswith(".md"):
        return None
    stem = filename[4:-3]  # strip bld_ and .md
    # Match against known kinds (longest first to handle multi-word kinds)
    for kind in sorted(EXPECTED_KINDS, key=len, reverse=True):
        if stem.startswith(kind + "_"):
            topic = stem[len(kind) + 1 :]
            return (kind, topic)
    return None


# -- Checks -------------------------------------------------------------------


class CheckResult:
    def __init__(self, builder_name: str) -> None:
        self.name = builder_name
        self.naming = "PASS"
        self.density = "PASS"
        self.max_bytes = "PASS"
        self.completeness = "PASS"
        self.frontmatter = "PASS"
        self.h_related = "PASS"
        self.details = []

    @property
    def overall(self) -> str:
        statuses = [self.naming, self.density, self.max_bytes, self.completeness, self.frontmatter, self.h_related]
        if "FAIL" in statuses:
            return "FAIL"
        warn_count = statuses.count("WARN")
        if warn_count >= 3:
            return "FAIL"
        if warn_count > 0:
            return "WARN"
        return "PASS"


def check_builder(builder_dir: Path) -> CheckResult:
    """Run all checks on a single builder directory."""
    r = CheckResult(builder_dir.name)
    topic = extract_topic_from_dir(builder_dir.name)

    # Gather all bld_*.md files
    bld_files = sorted(builder_dir.glob("bld_*.md"))
    bld_names = {f.name for f in bld_files}

    # -- CHECK 1: 13-file completeness ----------------------------------------
    expected = {expected_filename(k, topic) for k in EXPECTED_KINDS}
    missing = expected - bld_names
    extra = bld_names - expected

    if missing:
        r.completeness = "FAIL"
        r.details.append(
            f"  missing {len(missing)}: {', '.join(sorted(missing)[:3])}"
            + (f" +{len(missing) - 3}" if len(missing) > 3 else "")
        )
    if extra:
        # Extra files might be naming issues, not necessarily wrong
        pass

    actual_count = len(bld_files)
    if actual_count != EXPECTED_COUNT and not missing:
        r.completeness = "WARN"
        r.details.append(f"  has {actual_count} bld_*.md (expected {EXPECTED_COUNT})")

    # -- CHECK 2: Naming ------------------------------------------------------
    naming_issues = []
    fix_renames = []
    for f in bld_files:
        if not NAMING_RE.match(f.name):
            naming_issues.append(f.name)
            continue
        parsed = parse_bld_filename(f.name)
        if not parsed:
            naming_issues.append(f"{f.name} (unknown kind)")
        elif parsed[1] != topic:
            naming_issues.append(f"{f.name} (topic '{parsed[1]}' != '{topic}')")
            # Potential fix: rename to correct topic
            correct = expected_filename(parsed[0], topic)
            fix_renames.append((f, builder_dir / correct))

    if naming_issues:
        r.naming = "WARN"
        for ni in naming_issues[:3]:
            r.details.append(f"  naming: {ni}")

    if FIX_MODE and fix_renames:
        for src, dst in fix_renames:
            if not dst.exists():
                src.rename(dst)
                r.details.append(f"  FIXED: {src.name} -> {dst.name}")

    # -- CHECK 3: Density -----------------------------------------------------
    # Compare with 2-decimal rounding so files that DISPLAY as min-threshold
    # don't fail due to floating-point noise (e.g. 0.7796 displays as 0.78
    # but raw float < 0.78 fails the gate -- pure UX inconsistency).
    low_density = []
    for f in bld_files:
        d = calc_density(f)
        if round(d, 2) < MIN_DENSITY:
            low_density.append((f.name, d))

    if low_density:
        r.density = "WARN" if len(low_density) <= 3 else "FAIL"
        for fname, d in low_density[:3]:
            r.details.append(f"  density: {fname} = {d:.2f} (min {MIN_DENSITY})")

    # -- CHECK 4: Max bytes ---------------------------------------------------
    oversized = []
    for f in bld_files:
        size = f.stat().st_size
        limit = MAX_BYTES_PROMPT if f.name.startswith("bld_prompt_") else MAX_BYTES
        if size > limit:
            oversized.append((f.name, size, limit))

    if oversized:
        r.max_bytes = "WARN"
        for fname, sz, limit in oversized[:3]:
            r.details.append(f"  size: {fname} = {sz}B (max {limit})")

    # -- CHECK 5a: Old ISO residue (migration check) --------------------------
    old_residue = []
    for f in bld_files:
        parsed = parse_bld_filename(f.name)
        if parsed and parsed[0] in OLD_ISO_NAMES:
            old_residue.append(f.name)
    if old_residue:
        r.completeness = "FAIL"
        for of in old_residue[:3]:
            r.details.append(f"  old-iso: {of} (should be migrated)")

    # -- CHECK 6: Frontmatter -------------------------------------------------
    missing_fm = []
    for f in bld_files:
        fm = get_frontmatter(f)
        if fm is None:
            missing_fm.append(f.name)
        else:
            # Check required fields
            req = {"id", "kind", "pillar"}
            has = set(fm.keys()) if isinstance(fm, dict) else set()
            lacking = req - has
            if lacking:
                missing_fm.append(f"{f.name} (missing: {', '.join(lacking)})")

    if missing_fm:
        r.frontmatter = "FAIL" if len(missing_fm) > 3 else "WARN"
        for mf in missing_fm[:3]:
            r.details.append(f"  frontmatter: {mf}")

    # -- CHECK 7: Related cross-references ------------------------------------
    low_related = []
    for f in bld_files:
        fm = get_frontmatter(f)
        related = []
        if isinstance(fm, dict):
            raw = fm.get("related", [])
            if isinstance(raw, list):
                related = raw
        count = len(related)
        if count < 3:
            low_related.append((f.name, count))

    if low_related:
        r.h_related = "WARN"
        for fname, cnt in low_related[:3]:
            r.details.append(
                f"  h_related: {fname} has {cnt} related entries (min 3)"
            )
        if len(low_related) > 3:
            r.details.append(f"  h_related: +{len(low_related) - 3} more")

    return r


# -- KC Library Checks --------------------------------------------------------

# All 98 CEX kinds (12 pillars)
ALL_KINDS = [
    "action_prompt",
    "agent",
    "api_client",
    "audio_tool",
    "axiom",
    "benchmark",
    "boot_config",
    "knowledge_index",
    "browser_tool",
    "bugloop",
    "chain",
    "checkpoint",
    "chunk_strategy",
    "cli_tool",
    "code_executor",
    "component_map",
    "computer_use",
    "constraint_spec",
    "context_doc",
    "daemon",
    "dag",
    "db_connector",
    "decision_record",
    "diagram",
    "discovery_questions",
    "dispatch_rule",
    "document_loader",
    "e2e_eval",
    "embedding_config",
    "entity_memory",
    "enum_def",
    "env_config",
    "eval_dataset",
    "fallback_chain",
    "feature_flag",
    "few_shot_example",
    "formatter",
    "function_def",
    "glossary_entry",
    "golden_test",
    "guardrail",
    "handoff",
    "handoff_protocol",
    "hook",
    "input_schema",
    "instruction",
    "interface",
    "agent_package",
    "knowledge_card",
    "landing_page",
    "learning_record",
    "lens",
    "lifecycle_rule",
    "llm_judge",
    "mcp_server",
    "memory_scope",
    "memory_summary",
    "mental_model",
    "model_card",
    "naming_rule",
    "notifier",
    "optimizer",
    "output_validator",
    "parser",
    "path_config",
    "pattern",
    "permission",
    "plugin",
    "prompt_template",
    "prompt_version",
    "quality_gate",
    "rag_source",
    "rate_limit_config",
    "red_team_eval",
    "regression_check",
    "response_format",
    "retriever",
    "retriever_config",
    "reward_signal",
    "router",
    "runtime_rule",
    "runtime_state",
    "schedule",
    "scoring_rubric",
    "search_tool",
    "secret_config",
    "session_state",
    "signal",
    "smoke_eval",
    "spawn_config",
    "system_prompt",
    "type_def",
    "unit_eval",
    "validation_schema",
    "validator",
    "vision_tool",
    "webhook",
    "workflow",
]


def check_kc_library() -> dict[str, Any]:
    """Check KC Library health: sources, domains, kind KCs, feeds_kinds, origins."""
    sources_dir = LIBRARY_DIR / "sources"
    domain_dir = LIBRARY_DIR / "domain"

    sources = sorted(sources_dir.glob("src_*.md")) if sources_dir.exists() else []
    domains = sorted(domain_dir.glob("kc_*.md")) if domain_dir.exists() else []
    # Also check _reference/ for archived cluster KCs
    ref_dir = domain_dir / "_reference"
    if ref_dir.exists():
        domains = sorted(ref_dir.glob("kc_*.md"))
    # Check dedicated kind KCs
    kind_dir = LIBRARY_DIR / "kind"
    kind_kcs = sorted(kind_dir.glob("kc_*.md")) if kind_dir.exists() else []

    issues = []

    # Check each domain KC for feeds_kinds and origin
    covered_kinds = set()
    for kc_path in domains:
        fm = get_frontmatter(kc_path)
        if fm is None:
            issues.append(f"  {kc_path.name}: no frontmatter")
            continue

        feeds = fm.get("feeds_kinds", [])
        if not feeds:
            issues.append(f"  {kc_path.name}: feeds_kinds empty")
        else:
            for kind in feeds:
                # Only strip P##_ prefix, keep real kind names as-is
                if len(kind) > 3 and kind[0] == "P" and kind[1:3].isdigit() and kind[3] == "_":
                    clean = kind[4:]  # P04_tools -> tools
                else:
                    clean = kind
                covered_kinds.add(clean)

        origin = fm.get("origin")
        if origin:
            # Check origin source exists
            origin_file = sources_dir / f"{origin}.md"
            if origin == "manual":
                continue  # manual origin is valid (no source file needed)
            if not origin_file.exists():
                issues.append(f"  {kc_path.name}: origin '{origin}' not found")

    kind_coverage = len(covered_kinds & set(ALL_KINDS))

    return {
        "sources": len(sources),
        "domains": len(domains),
        "kinds_covered": kind_coverage,
        "kinds_total": len(ALL_KINDS),
        "issues": issues,
    }


# -- Shared Defaults Check ----------------------------------------------------

REQUIRED_SHARED_DEFAULTS = [
    "bld_tools_default.md",
    "bld_eval_default.md",
    "bld_config_default.md",
    "bld_memory_default.md",
    "bld_feedback_default.md",
    "bld_orchestration_default.md",
    "bld_architecture_default.md",
]


def check_podcast_manifests() -> list[str]:
    """Validate podcast tour manifests under _courses/video_series/manifests/.

    Returns a list of human-readable issue strings (empty = clean).
    No-op when the manifests directory is absent.
    """
    issues: list[str] = []
    manifests_dir = ROOT / "_courses" / "video_series" / "manifests"
    if not manifests_dir.is_dir():
        return issues
    schema_path = manifests_dir / "_schema.yaml"
    if not schema_path.exists():
        issues.append(f"manifests/: missing _schema.yaml")
    heading_re = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)

    def headings_in(p: Path) -> set[str]:
        try:
            return set(heading_re.findall(p.read_text(encoding="utf-8", errors="ignore")))
        except Exception:
            return set()

    for mf in sorted(manifests_dir.glob("manifest_ep*.yaml")):
        try:
            data = yaml.safe_load(mf.read_text(encoding="utf-8")) or {}
        except Exception as e:
            issues.append(f"manifests/{mf.name}: parse error: {e}")
            continue
        if not isinstance(data, dict):
            issues.append(f"manifests/{mf.name}: top-level is not a mapping")
            continue
        for k in ("id", "episode_id", "script", "anchors"):
            if k not in data:
                issues.append(f"manifests/{mf.name}: missing required key '{k}'")
        anchors = data.get("anchors") or []
        if len(anchors) < 3:
            issues.append(f"manifests/{mf.name}: needs at least 3 anchors (have {len(anchors)})")
        script = data.get("script")
        script_path = ROOT / script if script else None
        if script and (not script_path or not script_path.exists()):
            issues.append(f"manifests/{mf.name}: script path missing: {script}")
        script_headings = headings_in(script_path) if script_path and script_path.exists() else set()
        seen_files: set[str] = set()
        for a in anchors:
            sh = a.get("script_heading") if isinstance(a, dict) else None
            if sh and script_headings and sh not in script_headings:
                issues.append(f"manifests/{mf.name}: script_heading not found: '{sh}'")
            for c in (a.get("companion") or []) if isinstance(a, dict) else []:
                cf = c.get("file") if isinstance(c, dict) else None
                ch = c.get("heading") if isinstance(c, dict) else None
                if not cf:
                    issues.append(f"manifests/{mf.name}: companion missing 'file'")
                    continue
                seen_files.add(cf)
                cpath = ROOT / cf
                if not cpath.exists():
                    issues.append(f"manifests/{mf.name}: companion file missing: {cf}")
                elif ch and ch not in headings_in(cpath):
                    issues.append(f"manifests/{mf.name}: companion heading not found in {cf}: '{ch}'")
        if len(seen_files) < 2:
            issues.append(f"manifests/{mf.name}: needs at least 2 distinct companion files (have {len(seen_files)})")
    return issues


def check_shared_defaults() -> list[str]:
    """Verify _shared/ has the 7 required default files."""
    shared_dir = BUILDERS_DIR / "_shared"
    issues = []
    if not shared_dir.exists():
        issues.append("_shared/ directory missing")
        return issues
    for fname in REQUIRED_SHARED_DEFAULTS:
        if not (shared_dir / fname).exists():
            issues.append(f"_shared/{fname} missing")
    return issues


# -- Signal-Without-Deliverable Gate ------------------------------------------


def check_signal_deliverables(signals_dir: str = None) -> list:
    """Check that every 'complete' signal has a corresponding artifact on disk.

    Returns list of violations: {'nucleus': ..., 'signal': ..., 'verdict': 'FAIL'}.
    This catches the 'signal without deliverable' pattern observed in
    STRESS_TEST (Haiku 4/6 signaled complete but wrote nothing).
    """
    if signals_dir is None:
        signals_dir = str(ROOT / ".cex" / "runtime" / "signals")

    violations = []
    signals_path = Path(signals_dir)
    if not signals_path.exists():
        return violations

    for sig_file in signals_path.glob("signal_*.json"):
        try:
            data = json.loads(sig_file.read_text(encoding='utf-8'))
        except Exception:
            continue

        if data.get('status') != 'complete':
            continue

        nucleus = data.get('nucleus', '')
        mission = data.get('mission', '')

        # Check git log for commits by this nucleus since signal
        try:
            nuc_upper = nucleus.upper()
            result = subprocess.run(
                ['git', 'log', '--oneline', '--since=30 minutes ago', '--all'],
                capture_output=True, text=True, timeout=10,
                cwd=str(ROOT)
            )
            commits = [l for l in result.stdout.strip().split('\n')
                       if f'[{nuc_upper}]' in l]
            has_commit = len(commits) > 0
        except Exception:
            has_commit = False

        if not has_commit:
            violations.append({
                'nucleus': nucleus,
                'signal': sig_file.name,
                'quality_score': data.get('quality_score', 'n/a'),
                'mission': mission,
                'verdict': 'FAIL',
                'reason': 'Signal complete but no git commit found',
            })

    return violations


# -- Vocabulary KC Check (--vocab) --------------------------------------------
#
# Per .claude/rules/ubiquitous-language.md, every nucleus N01-N07 MUST hold
# a controlled vocabulary KC at:
#     N0X_<domain>/P01_knowledge/kc_<domain>_vocabulary.md
#
# This check confirms each present nucleus directory has at least one
# vocabulary KC. It does NOT auto-create missing files -- the doctor only
# reports.
#
# N00_genesis is exempt (canonical taxonomy lives there; no domain vocab
# needed).


def _domain_for_nucleus_dir(nuc_dir: Path, oss: dict) -> str:
    """Return the canonical domain slug for a nucleus directory.

    Priority: oss_defaults.nucleus_domains[n0X] > directory suffix.
    e.g. 'N01_intelligence' -> 'intelligence' (from oss) or fallback to
    the directory suffix after the underscore.
    """
    name = nuc_dir.name
    nuc_id = name[:3].lower()  # 'n01'
    nucleus_domains = (oss or {}).get("nucleus_domains") or {}
    cfg_domain = nucleus_domains.get(nuc_id)
    if cfg_domain:
        return cfg_domain
    # Fallback: directory suffix after first underscore.
    if "_" in name:
        return name.split("_", 1)[1]
    return ""


def _load_oss_defaults() -> dict:
    """Lazy load .cex/config/oss_defaults.yaml. Empty dict on any error."""
    path = ROOT / ".cex" / "config" / "oss_defaults.yaml"
    if not path.exists():
        return {}
    try:
        with path.open("r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except Exception:
        return {}


def check_vocab_kcs() -> tuple[list[dict], int, int]:
    """Verify each N01-N07 nucleus has a vocabulary KC.

    Returns (results, ok_count, fail_count) where each result dict has:
        nucleus, dir, expected_path, status ('OK'|'FAIL'), found_path|None
    """
    oss = _load_oss_defaults()
    results: list[dict] = []
    ok = 0
    fail = 0

    # Find N01_*..N07_* directories. N00 is intentionally exempt.
    nucleus_dirs = []
    for child in sorted(ROOT.iterdir()):
        if not child.is_dir():
            continue
        if not re.match(r"^N0[1-7]_[a-z]", child.name):
            continue
        nucleus_dirs.append(child)

    if not nucleus_dirs:
        return ([{
            "nucleus": "?",
            "dir": "(none found)",
            "expected_path": "",
            "status": "FAIL",
            "found_path": None,
            "reason": "no N01_*..N07_* nucleus directories detected at repo root",
        }], 0, 1)

    for nuc_dir in nucleus_dirs:
        nuc_id = nuc_dir.name[:3].upper()
        domain = _domain_for_nucleus_dir(nuc_dir, oss)
        kb_dir = nuc_dir / "P01_knowledge"
        expected_basename = f"kc_{domain}_vocabulary.md" if domain else "kc_<domain>_vocabulary.md"
        expected_path = kb_dir / expected_basename if domain else None

        # Acceptance: the expected path exists, OR any kc_*_vocabulary.md
        # file exists in P01_knowledge/ (e.g. N07 has both
        # kc_admin_vocabulary.md and kc_orchestration_vocabulary.md and
        # either is acceptable).
        found_path: Path | None = None
        if expected_path is not None and expected_path.exists():
            found_path = expected_path
        elif kb_dir.exists():
            candidates = sorted(kb_dir.glob("kc_*_vocabulary.md"))
            if candidates:
                found_path = candidates[0]

        if found_path is not None:
            results.append({
                "nucleus": nuc_id,
                "dir": nuc_dir.name,
                "expected_path": (
                    str(expected_path.relative_to(ROOT))
                    if expected_path is not None else ""
                ),
                "status": "OK",
                "found_path": str(found_path.relative_to(ROOT)),
            })
            ok += 1
        else:
            results.append({
                "nucleus": nuc_id,
                "dir": nuc_dir.name,
                "expected_path": (
                    str(expected_path.relative_to(ROOT))
                    if expected_path is not None else ""
                ),
                "status": "FAIL",
                "found_path": None,
            })
            fail += 1

    return (results, ok, fail)


def print_vocab_report(results: list[dict], ok: int, fail: int) -> None:
    """Render the --vocab report to stdout."""
    print("=" * 72)
    print("CEX Doctor -- Vocabulary KC Check (.claude/rules/ubiquitous-language.md)")
    print(f"Root: {ROOT}")
    print("=" * 72)
    print()
    for r in results:
        tag = "[OK]" if r["status"] == "OK" else "[FAIL]"
        nuc = r["nucleus"]
        nuc_dir = r["dir"]
        if r["status"] == "OK":
            found = r.get("found_path") or "(found)"
            base = Path(found).name
            print(f"  {tag} {nuc_dir} -- {base} exists")
        else:
            expected = r.get("expected_path") or "(unknown)"
            base = Path(expected).name if expected else "kc_<domain>_vocabulary.md"
            print(f"  {tag} {nuc_dir} -- {base} MISSING")
    print()
    print(f"Vocabulary: {ok} OK / {fail} FAIL")
    print("=" * 72)


# -- Main ---------------------------------------------------------------------


def main() -> None:
    print("=" * 72)
    print("CEX Doctor v3.0 -- 12-Pillar ISO Architecture + Density + Completeness")
    print(f"Root: {ROOT}")
    print(f"Mode: {'DIAGNOSE + FIX' if FIX_MODE else 'DIAGNOSE ONLY'}")
    print("=" * 72)
    print()

    # Discover builder dirs
    builder_dirs = sorted(
        d
        for d in BUILDERS_DIR.iterdir()
        if d.is_dir() and not d.name.startswith("_") and not d.name.startswith(".") and d.name != "compiled"
    )

    if not builder_dirs:
        print("ERROR: No builder directories found in archetypes/builders/")
        sys.exit(1)

    print(f"Found {len(builder_dirs)} builder directories\n")

    results = []
    for bd in builder_dirs:
        results.append(check_builder(bd))

    # -- Summary Table --------------------------------------------------------
    pass_count = sum(1 for r in results if r.overall == "PASS")
    warn_count = sum(1 for r in results if r.overall == "WARN")
    fail_count = sum(1 for r in results if r.overall == "FAIL")

    # Column headers
    hdr = f"{'Builder':<35} {'Name':>5} {'Dens':>5} {'Size':>5} {'12ok':>5} {'YAML':>5} {'Rel':>5} {'ALL':>5}"
    print(hdr)
    print("-" * len(hdr))

    for r in results:

        def sym(s: str) -> str:
            return {"PASS": "ok", "WARN": "~~", "FAIL": "XX"}[s]

        line = (
            f"{r.name:<35} {sym(r.naming):>5} {sym(r.density):>5} "
            f"{sym(r.max_bytes):>5} {sym(r.completeness):>5} "
            f"{sym(r.frontmatter):>5} {sym(r.h_related):>5} {sym(r.overall):>5}"
        )
        print(line)

    print("-" * len(hdr))
    print(f"{'TOTAL':<35} {pass_count:>3} ok  {warn_count:>3} ~~  {fail_count:>3} XX")
    print()

    # -- Detail section (only non-PASS) ---------------------------------------
    failures = [r for r in results if r.overall != "PASS"]
    if failures:
        print("DETAILS (non-PASS builders):")
        print()
        for r in failures:
            print(f"[{r.overall}] {r.name}:")
            for d in r.details:
                print(d)
            print()

    # -- Aggregate stats ------------------------------------------------------
    print("=" * 72)
    total_files = sum(len(list(bd.glob("bld_*.md"))) for bd in builder_dirs)
    total_bytes = sum(f.stat().st_size for bd in builder_dirs for f in bd.glob("bld_*.md"))
    densities = []
    for bd in builder_dirs:
        for f in bd.glob("bld_*.md"):
            densities.append(calc_density(f))
    avg_density = sum(densities) / len(densities) if densities else 0

    oversized_total = sum(
        1
        for bd in builder_dirs
        for f in bd.glob("bld_*.md")
        if f.stat().st_size
        > (MAX_BYTES_PROMPT if f.name.startswith("bld_prompt_") else MAX_BYTES)
    )
    fm_missing_total = sum(
        1 for bd in builder_dirs for f in bd.glob("bld_*.md") if get_frontmatter(f) is None
    )

    print(f"Builders:       {len(builder_dirs)}")
    print(f"Total files:    {total_files} (expected {len(builder_dirs) * EXPECTED_COUNT})")
    print(f"Total size:     {total_bytes / 1024:.1f} KB")
    print(f"Avg density:    {avg_density:.2f}")
    print(
        f"Oversized:      {oversized_total} files (>{MAX_BYTES}B std, >{MAX_BYTES_PROMPT}B prompts)"
    )
    print(f"No frontmatter: {fm_missing_total} files")
    print(f"Result:         {pass_count} PASS | {warn_count} WARN | {fail_count} FAIL")
    print("=" * 72)

    # -- KC Library Health ----------------------------------------------------
    print()
    kc = check_kc_library()
    print(
        f"KC Library: {kc['sources']} sources, {kc['domains']} domains, "
        f"{kc['kinds_covered']}/{kc['kinds_total']} kinds covered"
    )
    if kc["issues"]:
        print(f"KC Issues ({len(kc['issues'])}):")
        for issue in kc["issues"][:10]:
            print(issue)
    print("=" * 72)

    # -- Shared Defaults Check ------------------------------------------------
    shared_issues = check_shared_defaults()
    if shared_issues:
        print()
        print(f"Shared Defaults ({len(shared_issues)} issues):")
        for si in shared_issues:
            print(f"  [WARN] {si}")
        print("=" * 72)

    # -- Podcast Manifests Check ----------------------------------------------
    manifest_issues = check_podcast_manifests()
    if manifest_issues:
        print()
        print(f"Podcast Manifests ({len(manifest_issues)} issues):")
        for mi in manifest_issues:
            print(f"  [FAIL] {mi}")
        print("=" * 72)
        fail_count += len(manifest_issues)
    elif (ROOT / "_courses" / "video_series" / "manifests").is_dir():
        print()
        print("Podcast Manifests: all manifests valid")
        print("=" * 72)

    sys.exit(1 if fail_count > 0 else 0)


def _doctor_cli():
    """CLI entry point with verb help and agent-io support."""
    # Article Sec 2.1: per-verb help.
    VERB_HELP = {
        "check":   "Read-only diagnostic across all builders. Verifies naming, "
                   "density, size, frontmatter, 12P completeness, related links. "
                   "rc=0 if all PASS, 1 if any FAIL. Default verb.",
        "summary": "Same diagnostic as `check` but with --agent-io applied "
                   "automatically: output captured, truncated to 200 lines, "
                   "[exit:N | Xms] tail emitted. Use this from agent contexts.",
        "fix":     "Diagnostic + auto-fix naming issues (renames misspelled files "
                   "to canonical form). DESTRUCTIVE: makes git-trackable changes. "
                   "Review the diff before committing.",
    }
    try:
        from cex_agent_io import maybe_print_verb_help
        if maybe_print_verb_help(sys.argv[1:], VERB_HELP):
            sys.exit(0)
    except ImportError:
        pass

    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    # Positional verb (v1.2.0+ canonical form): check (default, read-only),
    # summary (alias for check), fix (sets --fix). Flag --fix preserved.
    parser.add_argument("verb", nargs="?", default="check",
                        choices=("check", "summary", "fix"),
                        help="Subcommand (default: check). Try `tool <verb> --help`.")
    parser.add_argument("--fix", action="store_true", help="Diagnose and auto-fix naming issues.")
    parser.add_argument("--signals", action="store_true",
                        help="Check that every 'complete' signal has a matching deliverable. "
                             "Catches signal-without-deliverable pattern (Haiku failure mode).")
    parser.add_argument("--vocab", action="store_true",
                        help="Validate per-nucleus vocabulary KC presence "
                             "(.claude/rules/ubiquitous-language.md). "
                             "Standalone check: exits 0 if all 7 nuclei N01-N07 "
                             "have a kc_<domain>_vocabulary.md, else 1. "
                             "Does NOT run the full builder doctor when set.")
    parser.add_argument("--agent-io", action="store_true",
                        help="Capture output, truncate to 200 lines / 50 KiB, "
                             "append [exit:N | Xms] metadata. v1.3.0+ agent-friendly mode.")
    args, _ = parser.parse_known_args()

    # --signals: standalone check, does not run full doctor
    if args.signals:
        violations = check_signal_deliverables()
        if not violations:
            print("[OK] No signal-without-deliverable violations found.")
            sys.exit(0)
        else:
            print("[FAIL] %d signal(s) without deliverable:" % len(violations))
            for v in violations:
                print("  %s: %s (%s) -- %s" % (
                    v['nucleus'], v['signal'], v['quality_score'], v['reason']))
            sys.exit(1)

    # --vocab: standalone check, does not run full doctor
    if args.vocab:
        results, ok, fail = check_vocab_kcs()
        print_vocab_report(results, ok, fail)
        sys.exit(0 if fail == 0 else 1)

    # Positional verb -> set fix mode if needed.
    global FIX_MODE
    FIX_MODE = args.fix or (args.verb == "fix")

    # `summary` verb implies --agent-io (read-only short-form output).
    use_agent_io = args.agent_io or (args.verb == "summary")

    if use_agent_io:
        # Article Sec 3.1 + 3.4: capture output, truncate, append metadata.
        import io as _io
        import time as _time
        try:
            from cex_agent_io import agent_print, truncate_or_file
        except Exception:
            agent_print = truncate_or_file = None

        if agent_print is not None:
            buf = _io.StringIO()
            old_stdout, sys.stdout = sys.stdout, buf
            t0 = _time.time()
            rc = 0
            try:
                main()
            except SystemExit as e:
                rc = e.code if isinstance(e.code, int) else 0
            finally:
                sys.stdout = old_stdout
            captured = buf.getvalue()
            display, _full = truncate_or_file(captured, label="doctor")
            agent_print(stdout=display, exit_code=rc, started_at=t0)
            sys.exit(rc)

    main()


if __name__ == "__main__":
    try:
        from cex_agent_io import wrap_main

        def _main_wrapper(argv):
            sys.argv = [sys.argv[0]] + argv
            _doctor_cli()
            return 0

        sys.exit(wrap_main(_main_wrapper, sys.argv[1:], label="cex_doctor"))
    except ImportError:
        _doctor_cli()
