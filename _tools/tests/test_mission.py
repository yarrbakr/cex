"""Tests for cex_mission.py -- Mission decomposition and execution."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_mission import (COMPLEXITY, EXTENDED_KINDS, SYSTEM_TEMPLATE,
                          decompose_mission)


# =============================================================================
# Import
# =============================================================================


class TestImport:
    @pytest.mark.unit
    def test_imports_without_error(self):
        import cex_mission
        assert hasattr(cex_mission, "decompose_mission")
        assert hasattr(cex_mission, "execute_task")
        assert hasattr(cex_mission, "run_mission")
        assert hasattr(cex_mission, "show_status")


# =============================================================================
# Constants
# =============================================================================


class TestConstants:
    @pytest.mark.unit
    def test_system_template_has_core_kinds(self):
        kinds = [k["kind"] for k in SYSTEM_TEMPLATE]
        assert "agent" in kinds
        assert "knowledge_card" in kinds
        assert "workflow" in kinds

    @pytest.mark.unit
    def test_complexity_levels_exist(self):
        assert "minimal" in COMPLEXITY
        assert "standard" in COMPLEXITY
        assert "full" in COMPLEXITY

    @pytest.mark.unit
    def test_minimal_subset_of_standard(self):
        minimal_kinds = {k["kind"] for k in COMPLEXITY["minimal"]}
        standard_kinds = {k["kind"] for k in COMPLEXITY["standard"]}
        assert minimal_kinds.issubset(standard_kinds)


# =============================================================================
# decompose_mission -- happy path
# =============================================================================


class TestDecomposeMission:
    @pytest.mark.unit
    def test_decompose_returns_task_list(self):
        tasks = decompose_mission("build a CRM system")
        assert isinstance(tasks, list)
        assert len(tasks) > 0

    @pytest.mark.unit
    def test_decompose_standard_count(self):
        tasks = decompose_mission("build analytics dashboard")
        assert len(tasks) == len(SYSTEM_TEMPLATE)

    @pytest.mark.unit
    def test_decompose_minimal_fewer_tasks(self):
        tasks = decompose_mission("simple project", complexity="minimal")
        assert len(tasks) == len(COMPLEXITY["minimal"])
        assert len(tasks) < len(SYSTEM_TEMPLATE)

    @pytest.mark.unit
    def test_decompose_full_more_tasks(self):
        tasks = decompose_mission("complex system", complexity="full")
        assert len(tasks) == len(SYSTEM_TEMPLATE) + len(EXTENDED_KINDS)

    @pytest.mark.unit
    def test_task_structure(self):
        tasks = decompose_mission("build chatbot")
        task = tasks[0]
        assert "step" in task
        assert "kind" in task
        assert "intent" in task
        assert "priority" in task

    @pytest.mark.unit
    def test_decompose_with_explicit_nucleus(self):
        tasks = decompose_mission("build agent", nucleus="N03")
        for task in tasks:
            assert task["nucleus"] == "N03"


# =============================================================================
# decompose_mission -- error / edge cases
# =============================================================================


class TestDecomposeEdgeCases:
    @pytest.mark.unit
    def test_decompose_empty_mission_still_returns_tasks(self):
        tasks = decompose_mission("")
        assert isinstance(tasks, list)
        assert len(tasks) > 0

    @pytest.mark.unit
    def test_decompose_invalid_complexity_falls_back(self):
        tasks = decompose_mission("test", complexity="nonexistent")
        assert len(tasks) == len(SYSTEM_TEMPLATE)
