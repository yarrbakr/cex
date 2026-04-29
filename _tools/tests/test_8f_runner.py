"""Tests for cex_8f_runner.py -- 8F pipeline runner."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_8f_runner import EightFRunner, RunState, load_pillar_schema

CEX_ROOT = Path(__file__).resolve().parent.parent.parent


class TestRunStateDataclass:
    """RunState initializes with empty defaults."""

    @pytest.mark.unit
    def test_runstate_defaults(self):
        s = RunState()
        assert s.intent == ""
        assert s.kind == ""
        assert s.pillar == ""
        assert s.artifact == ""
        assert isinstance(s.constraints, dict)
        assert isinstance(s.errors, list)
        assert isinstance(s.timings, dict)

    @pytest.mark.unit
    def test_runstate_custom_intent(self):
        s = RunState(intent="build a knowledge card")
        assert s.intent == "build a knowledge card"
        assert s.kind == ""


class TestEightFRunnerInstantiation:
    """EightFRunner can be created with basic intent strings."""

    @pytest.mark.unit
    def test_basic_instantiation(self):
        runner = EightFRunner("create a knowledge card", dry_run=True)
        assert runner.state.intent == "create a knowledge card"
        assert runner.dry_run is True
        assert runner.mode in ("A", "B")

    @pytest.mark.unit
    def test_explicit_kind(self):
        runner = EightFRunner("create test", kind="knowledge_card", dry_run=True)
        assert runner.state.kind == "knowledge_card"
        assert runner.state.pillar == "P01"

    @pytest.mark.unit
    def test_mode_defaults_to_a(self):
        runner = EightFRunner("test intent", dry_run=True)
        assert runner.mode == "A"


class TestF1Constrain:
    """F1 CONSTRAIN loads schema constraints for known kinds."""

    @pytest.mark.unit
    def test_f1_loads_constraints(self):
        runner = EightFRunner("create a knowledge card", kind="knowledge_card", dry_run=True)
        runner.f1_constrain()
        c = runner.state.constraints
        assert isinstance(c, dict)
        # Should have at least the basic constraint keys set during F1
        assert "frontmatter_required" in c

    @pytest.mark.unit
    def test_f1_unknown_kind_still_works(self):
        runner = EightFRunner("create something", kind="nonexistent_kind_xyz", dry_run=True)
        runner.f1_constrain()
        # Should not crash; constraints may be sparse
        assert isinstance(runner.state.constraints, dict)


class TestF7GovernGates:
    """F7 GOVERN validates artifacts against hard gates."""

    @pytest.mark.unit
    def test_f7_fails_missing_frontmatter(self):
        runner = EightFRunner("test", kind="knowledge_card", dry_run=True)
        runner.f1_constrain()
        # Set artifact with NO frontmatter
        runner.state.artifact = "# Just a body\n\nNo frontmatter here."
        runner.f7_govern()
        v = runner.state.verdict
        assert v["passed"] is False
        gate_names = [g["gate"] for g in v["hard_gates"] if not g["passed"]]
        assert "H01" in gate_names

    @pytest.mark.unit
    def test_f7_fails_quality_not_null(self):
        runner = EightFRunner("test", kind="knowledge_card", dry_run=True)
        runner.f1_constrain()
        # Clear constraints that would cause other gates to fail and trigger retries
        runner.state.constraints = {}
        # Artifact with quality set to a number (should be null)
        runner.state.artifact = (
            "---\n"
            "id: kc_test\n"
            "kind: knowledge_card\n"
            "pillar: P01\n"
            "quality: 8.5\n"
            "---\n"
            "# Body\n\nContent\n"
        )
        # Mock f6_produce to prevent retries from clobbering the artifact
        runner.f6_produce = lambda retry_feedback=None: None
        runner.f7_govern()
        v = runner.state.verdict
        gate_h04 = [g for g in v["hard_gates"] if g["gate"] == "H04"]
        assert len(gate_h04) == 1
        assert gate_h04[0]["passed"] is False


class TestDryRunMode:
    """Dry-run pipeline should not write files."""

    @pytest.mark.unit
    def test_dry_run_stop_at_step_1(self):
        runner = EightFRunner("create a test card", kind="knowledge_card", dry_run=True)
        state = runner.run(stop_at=1)
        assert isinstance(state, RunState)
        assert "F1" in state.timings
        assert "F6" not in state.timings
