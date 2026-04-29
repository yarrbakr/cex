"""Tests for cex_auto.py -- autonomous CEX flywheel."""

import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_auto import execute_step, generate_plan


# ======================================================================
# generate_plan
# ======================================================================

class TestGeneratePlan:
    def test_sorts_by_priority(self):
        scan = {
            "gaps": [
                {"type": "low_quality", "priority": "low", "action": "fix L"},
                {"type": "doctor_fail", "priority": "critical", "action": "fix C"},
                {"type": "quality_null", "priority": "medium", "action": "fix M"},
            ],
            "stats": {},
            "timestamp": "2026-01-01",
        }
        plan = generate_plan(scan)
        assert plan[0]["priority"] == "critical"
        assert plan[1]["priority"] == "medium"
        assert plan[2]["priority"] == "low"

    def test_step_numbers(self):
        scan = {
            "gaps": [
                {"type": "a", "priority": "high", "action": "x"},
                {"type": "b", "priority": "low", "action": "y"},
            ],
            "stats": {},
            "timestamp": "2026-01-01",
        }
        plan = generate_plan(scan)
        assert plan[0]["step"] == 1
        assert plan[1]["step"] == 2

    def test_empty_gaps(self):
        scan = {"gaps": [], "stats": {}, "timestamp": "2026-01-01"}
        plan = generate_plan(scan)
        assert plan == []

    def test_preserves_path(self):
        scan = {
            "gaps": [{"type": "quality_null", "priority": "medium",
                       "action": "fix", "path": "/some/path.md"}],
            "stats": {},
            "timestamp": "2026-01-01",
        }
        plan = generate_plan(scan)
        assert plan[0]["path"] == "/some/path.md"


# ======================================================================
# execute_step
# ======================================================================

class TestExecuteStep:
    def test_dry_run(self):
        step = {"step": 1, "type": "quality_null", "action": "score it",
                "path": "x.md"}
        result = execute_step(step, dry_run=True)
        assert result["success"] is True
        assert "DRY-RUN" in result["note"]

    def test_doctor_needs_manual(self):
        step = {"step": 1, "type": "doctor_fail", "action": "fix fails"}
        result = execute_step(step, dry_run=False)
        assert result["success"] is False
        assert "manual" in result["note"].lower()

    def test_hook_errors_needs_manual(self):
        step = {"step": 1, "type": "hook_errors", "action": "fix hooks"}
        result = execute_step(step, dry_run=False)
        assert result["success"] is False

    def test_unhandled_type(self):
        step = {"step": 1, "type": "unknown_type_xyz", "action": "?"}
        result = execute_step(step, dry_run=False)
        assert "Unhandled" in result.get("note", "")
