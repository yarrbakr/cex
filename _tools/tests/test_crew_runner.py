"""Tests for cex_crew_runner.py -- CrewRunner DAG executor."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_crew_runner import (BuilderOutput, CrewRunner, RunState,
                              _parse_md_frontmatter, check_compaction_needed,
                              check_memory_extract_needed)


# =============================================================================
# Import
# =============================================================================


class TestImport:
    @pytest.mark.unit
    def test_imports_without_error(self):
        import cex_crew_runner
        assert hasattr(cex_crew_runner, "CrewRunner")
        assert hasattr(cex_crew_runner, "BuilderOutput")
        assert hasattr(cex_crew_runner, "RunState")
        assert hasattr(cex_crew_runner, "compose_prompt")


# =============================================================================
# _parse_md_frontmatter
# =============================================================================


class TestParseFrontmatter:
    @pytest.mark.unit
    def test_valid_frontmatter(self):
        text = "---\nid: test_001\nkind: crew_template\nprocess: sequential\n---\n# Body"
        fm = _parse_md_frontmatter(text)
        assert fm["id"] == "test_001"
        assert fm["kind"] == "crew_template"
        assert fm["process"] == "sequential"

    @pytest.mark.unit
    def test_no_frontmatter_returns_empty(self):
        fm = _parse_md_frontmatter("just text, no frontmatter")
        assert fm == {}

    @pytest.mark.unit
    def test_empty_string_returns_empty(self):
        fm = _parse_md_frontmatter("")
        assert fm == {}


# =============================================================================
# BuilderOutput dataclass
# =============================================================================


class TestBuilderOutput:
    @pytest.mark.unit
    def test_default_values(self):
        bo = BuilderOutput(builder_id="test-builder")
        assert bo.builder_id == "test-builder"
        assert bo.content == ""
        assert bo.quality_score == 0.0
        assert bo.status == "pending"
        assert isinstance(bo.metadata, dict)

    @pytest.mark.unit
    def test_complete_output(self):
        bo = BuilderOutput(
            builder_id="agent-builder",
            content="# Agent\nBody",
            quality_score=8.5,
            status="complete",
        )
        assert bo.quality_score == 8.5
        assert bo.status == "complete"


# =============================================================================
# RunState dataclass
# =============================================================================


class TestRunState:
    @pytest.mark.unit
    def test_default_state(self):
        s = RunState(intent="test intent", plan={})
        assert s.intent == "test intent"
        assert s.current_step == 0
        assert isinstance(s.outputs, dict)
        assert isinstance(s.retry_counts, dict)
        assert isinstance(s.warnings, list)

    @pytest.mark.unit
    def test_state_tracks_outputs(self):
        s = RunState(intent="test", plan={})
        bo = BuilderOutput(builder_id="b1", content="done", status="complete")
        s.outputs["b1"] = bo
        assert "b1" in s.outputs
        assert s.outputs["b1"].status == "complete"


# =============================================================================
# CrewRunner -- initialization and dry-run
# =============================================================================


class TestCrewRunnerInit:
    def _make_plan(self):
        return {
            "intent": "test crew",
            "parsed": {"verb": "create", "object": "test", "domain": "test", "quality": 9.0},
            "functions": [
                {
                    "name": "PRODUCE",
                    "position": 6,
                    "builders": [
                        {"id": "test-builder", "tier": "primary", "active": True},
                    ],
                    "parallel": False,
                }
            ],
        }

    @pytest.mark.unit
    def test_init_loads_plan(self):
        plan = self._make_plan()
        runner = CrewRunner(plan)
        assert runner.intent == "test crew"
        assert runner.quality_target == 9.0
        assert len(runner.functions) == 1

    @pytest.mark.unit
    def test_dry_run_produces_outputs(self, tmp_path):
        plan = self._make_plan()
        runner = CrewRunner(plan)
        state = runner.run(dry_run=True, output_dir=tmp_path)
        assert isinstance(state, RunState)
        assert len(state.outputs) == 1
        bo = list(state.outputs.values())[0]
        assert bo.status == "complete"
        assert "[DRY-RUN]" in bo.content

    @pytest.mark.unit
    def test_dry_run_writes_prompt_files(self, tmp_path):
        plan = self._make_plan()
        runner = CrewRunner(plan)
        runner.run(dry_run=True, output_dir=tmp_path)
        prompt_files = list(tmp_path.glob("*.prompt.md"))
        assert len(prompt_files) >= 1


# =============================================================================
# check_compaction_needed
# =============================================================================


class TestCompaction:
    @pytest.mark.unit
    def test_not_needed_for_short_prompt(self):
        result = check_compaction_needed("short prompt", max_tokens=8192)
        assert result["needed"] is False
        assert result["usage_ratio"] < 0.85

    @pytest.mark.unit
    def test_needed_for_long_prompt(self):
        # Approx 8000 "words" at ~1.3 tokens/word > 85% of 8192
        long_text = "word " * 8000
        result = check_compaction_needed(long_text, max_tokens=8192)
        assert result["needed"] is True
        assert result["usage_ratio"] >= 0.85
