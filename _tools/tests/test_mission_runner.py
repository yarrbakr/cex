"""Tests for cex_mission_runner.py -- Autonomous wave/continuous orchestration."""

import json
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_mission_runner import (NUCLEUS_DOMAINS, clean_signals,
                                 find_signals_fallback, log,
                                 parse_waves_from_plan, pop_next_task,
                                 quality_gate, route_task_to_nucleus)


# =============================================================================
# Import
# =============================================================================


class TestImport:
    @pytest.mark.unit
    def test_imports_without_error(self):
        import cex_mission_runner
        assert hasattr(cex_mission_runner, "run_mission")
        assert hasattr(cex_mission_runner, "run_continuous")
        assert hasattr(cex_mission_runner, "parse_waves_from_plan")
        assert hasattr(cex_mission_runner, "quality_gate")


# =============================================================================
# parse_waves_from_plan
# =============================================================================


class TestParseWaves:
    @pytest.mark.unit
    def test_parse_waves_from_markdown(self, tmp_path):
        plan = tmp_path / "plan.md"
        plan.write_text(
            "# Mission Plan\n"
            "## Wave 1 -- Foundation\n"
            "| N01 | claude/sonnet | research | `N01_intel/output.md` |\n"
            "| N03 | claude/sonnet | build    | `N03_eng/output.md`   |\n"
            "## Wave 2 -- Deploy\n"
            "| N05 | claude/sonnet | deploy   | `N05_ops/output.md`   |\n",
            encoding="utf-8",
        )
        waves = parse_waves_from_plan(str(plan))
        assert len(waves) == 2
        assert waves[0]["wave"] == 1
        nuclei_w1 = [n["nucleus"] for n in waves[0]["nuclei"]]
        assert "n01" in nuclei_w1
        assert "n03" in nuclei_w1
        nuclei_w2 = [n["nucleus"] for n in waves[1]["nuclei"]]
        assert "n05" in nuclei_w2

    @pytest.mark.unit
    def test_parse_waves_no_waves(self, tmp_path):
        plan = tmp_path / "empty_plan.md"
        plan.write_text("# Plan\nNo waves here.\n", encoding="utf-8")
        waves = parse_waves_from_plan(str(plan))
        assert waves == []


# =============================================================================
# route_task_to_nucleus
# =============================================================================


class TestRouteTask:
    @pytest.mark.unit
    def test_route_research_to_n01(self):
        task = {"task": "research competitor pricing", "kind": ""}
        nuc = route_task_to_nucleus(task)
        assert nuc == "n01"

    @pytest.mark.unit
    def test_route_code_to_n05(self):
        task = {"task": "debug the test runner code", "kind": ""}
        nuc = route_task_to_nucleus(task)
        assert nuc == "n05"

    @pytest.mark.unit
    def test_route_default_is_n03(self):
        task = {"task": "something unrelated to any domain keyword", "kind": ""}
        nuc = route_task_to_nucleus(task)
        assert nuc == "n03"


# =============================================================================
# pop_next_task
# =============================================================================


class TestPopNextTask:
    @pytest.mark.unit
    def test_pop_returns_matching_task(self):
        tasks = [
            {"id": 0, "status": "pending", "nucleus": "n01", "priority": "normal", "task": "A"},
            {"id": 1, "status": "pending", "nucleus": "n03", "priority": "normal", "task": "B"},
        ]
        task = pop_next_task(tasks, "n01")
        assert task["id"] == 0
        assert task["status"] == "dispatched"

    @pytest.mark.unit
    def test_pop_critical_first(self):
        tasks = [
            {"id": 0, "status": "pending", "nucleus": "n01", "priority": "normal", "task": "A"},
            {"id": 1, "status": "pending", "nucleus": "n01", "priority": "critical", "task": "B"},
        ]
        task = pop_next_task(tasks, "n01")
        assert task["id"] == 1

    @pytest.mark.unit
    def test_pop_empty_when_all_done(self):
        tasks = [
            {"id": 0, "status": "complete", "nucleus": "n01", "priority": "normal", "task": "A"},
        ]
        task = pop_next_task(tasks, "n01")
        assert task == {}


# =============================================================================
# quality_gate
# =============================================================================


class TestQualityGate:
    @pytest.mark.unit
    def test_quality_pass(self):
        nuclei = [{"nucleus": "n01", "expected_output": ""}]
        watch = {"nuclei": {"n01": {"status": "complete", "quality": 9.0}}}
        gate = quality_gate(nuclei, watch, 8.0)
        assert gate["n01"]["passed"] is True
        assert gate["n01"]["quality"] == 9.0

    @pytest.mark.unit
    def test_quality_fail_below_floor(self):
        nuclei = [{"nucleus": "n03", "expected_output": ""}]
        watch = {"nuclei": {"n03": {"status": "complete", "quality": 6.5}}}
        gate = quality_gate(nuclei, watch, 8.0)
        assert gate["n03"]["passed"] is False

    @pytest.mark.unit
    def test_quality_null_passes(self):
        """quality: null (0) passes -- peer review assigns quality later."""
        nuclei = [{"nucleus": "n05", "expected_output": ""}]
        watch = {"nuclei": {"n05": {"status": "complete", "quality": 0}}}
        gate = quality_gate(nuclei, watch, 8.0)
        assert gate["n05"]["passed"] is True
