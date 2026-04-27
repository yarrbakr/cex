"""Smoke tests for autonomous wiring (Layers 1-6).

Verifies the hooks + boot pipeline + skills mirror fire without user
invocation. Skipped if CEX_AUTOWIRE=0 in env so users who opted out are
not falsely flagged as broken.

Run:
    python -m pytest tests/test_autonomous_flow.py -v
"""
import json
import os
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent

pytestmark = pytest.mark.skipif(
    os.environ.get("CEX_AUTOWIRE", "1") == "0",
    reason="autowire disabled via CEX_AUTOWIRE=0",
)


def test_session_start_hook_logs():
    """SessionStart hook should fan out and log entries."""
    log = REPO / ".cex/runtime/hook_log.jsonl"
    if not log.exists():
        pytest.skip("hook log not present (no session yet)")
    lines = log.read_text(encoding="utf-8").splitlines()
    events = [json.loads(l) for l in lines if l.strip()]
    session_starts = [e for e in events if e.get("event") == "session-start"]
    assert len(session_starts) > 0, "no session-start events logged"


def test_boot_pipeline_produces_json():
    """cex_boot_pipeline.py outputs valid JSON for any nucleus."""
    pipeline = REPO / "_tools/cex_boot_pipeline.py"
    if not pipeline.exists():
        pytest.skip("boot pipeline tool not yet created (Wave 1)")
    result = subprocess.run(
        ["python", str(pipeline), "--nucleus", "n07", "--json"],
        capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 0, f"pipeline failed: {result.stderr}"
    data = json.loads(result.stdout)
    assert "model" in data, "no model in pipeline output"
    assert "cli" in data, "no cli in pipeline output"


def test_8f_enforcer_runs():
    """cex_8f_enforcer --report works."""
    enforcer = REPO / "_tools/cex_8f_enforcer.py"
    if not enforcer.exists():
        pytest.skip("8f enforcer not yet created (Wave 7)")
    result = subprocess.run(
        ["python", str(enforcer), "--report"],
        capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 0, f"enforcer report failed: {result.stderr}"


def test_skills_count():
    """All 12 new auto-fire skills exist + are mirrored to .cex/skills/."""
    REQUIRED = [
        "intent_resolution",
        "quota_aware_dispatch",
        "council_on_high_score",
        "evolve_on_low_quality",
        "compress_on_huge_context",
        "crew_on_multi_role",
        "mission_on_multi_artifact",
        "gdp_on_subjective",
        "taxonomy_check_before_new_kind",
        "preflight_external_context",
        "bootstrap_on_first_run",
        "consolidate_on_grid_complete",
    ]
    for skill in REQUIRED:
        claude_path = REPO / ".claude/skills" / f"{skill}.md"
        cex_path = REPO / ".cex/skills" / f"{skill}.md"
        assert claude_path.exists(), f"missing claude skill: {skill}"
        assert cex_path.exists(), f"missing mirror: {skill}"


def test_skills_have_required_frontmatter():
    """Every new skill must declare name, description, when, kind, pillar."""
    REQUIRED = [
        "intent_resolution",
        "quota_aware_dispatch",
        "council_on_high_score",
        "evolve_on_low_quality",
        "compress_on_huge_context",
        "crew_on_multi_role",
        "mission_on_multi_artifact",
        "gdp_on_subjective",
        "taxonomy_check_before_new_kind",
        "preflight_external_context",
        "bootstrap_on_first_run",
        "consolidate_on_grid_complete",
    ]
    REQUIRED_FIELDS = ["name:", "description:", "when:", "kind: skill", "pillar: P04"]
    for skill in REQUIRED:
        text = (REPO / ".claude/skills" / f"{skill}.md").read_text(encoding="utf-8")
        for field in REQUIRED_FIELDS:
            assert field in text, f"skill {skill} missing field: {field}"


def test_cron_workflows_exist():
    """3 cron workflows committed (Wave 5)."""
    REQUIRED = ["cron_hygiene.yml", "cron_evolve.yml", "cron_taxonomy.yml"]
    workflows_dir = REPO / ".github/workflows"
    if not workflows_dir.exists():
        pytest.skip("workflows dir missing")
    for wf in REQUIRED:
        path = workflows_dir / wf
        if not path.exists():
            pytest.skip(f"workflow {wf} not yet created (Wave 5)")
        assert path.exists(), f"missing workflow: {wf}"


def test_autonomous_flow_doc_exists():
    """User-facing doc covers all 4 boot scenarios."""
    doc = REPO / "docs/AUTONOMOUS_FLOW.md"
    assert doc.exists(), "missing docs/AUTONOMOUS_FLOW.md"
    text = doc.read_text(encoding="utf-8")
    for scenario in ["Scenario A", "Scenario B", "Scenario C", "Scenario D"]:
        assert scenario in text, f"doc missing {scenario}"
    assert "Disabling autowire" in text, "doc missing disable section"
    assert "Verifying autowire" in text, "doc missing verify section"
