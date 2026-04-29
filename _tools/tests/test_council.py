"""Tests for cex_council.py -- cross-provider judging council wrapper."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_council import (
    parse_frontmatter,
    should_invoke,
    compute_consensus,
    parse_crew_output,
    SYCOPHANCY_THRESHOLD,
    DIVERGENCE_THRESHOLD,
)


# ======================================================================
# parse_frontmatter
# ======================================================================

class TestParseFrontmatter:
    def test_basic_frontmatter(self, tmp_path):
        md = tmp_path / "test.md"
        md.write_text("---\nkind: agent\nquality: 8.5\n---\n# Body",
                       encoding="utf-8")
        fm = parse_frontmatter(str(md))
        assert fm["kind"] == "agent"
        assert fm["quality"] == "8.5"

    def test_no_frontmatter(self, tmp_path):
        md = tmp_path / "plain.md"
        md.write_text("# Just markdown", encoding="utf-8")
        fm = parse_frontmatter(str(md))
        assert fm == {}

    def test_requires_council_field(self, tmp_path):
        md = tmp_path / "council.md"
        md.write_text("---\nrequires_council: true\nquality: 9.0\n---\n# Test",
                       encoding="utf-8")
        fm = parse_frontmatter(str(md))
        assert fm["requires_council"] == "true"


# ======================================================================
# should_invoke
# ======================================================================

class TestShouldInvoke:
    def test_requires_council_true(self, tmp_path):
        md = tmp_path / "council.md"
        md.write_text("---\nrequires_council: true\nquality: 7.0\n---\n# Test",
                       encoding="utf-8")
        assert should_invoke(str(md)) is True

    def test_high_quality_triggers(self, tmp_path):
        md = tmp_path / "high.md"
        md.write_text("---\nquality: 9.8\n---\n# Test", encoding="utf-8")
        assert should_invoke(str(md)) is True

    def test_normal_quality_no_trigger(self, tmp_path):
        md = tmp_path / "normal.md"
        md.write_text("---\nquality: 8.5\n---\n# Test", encoding="utf-8")
        assert should_invoke(str(md)) is False

    def test_null_quality_no_trigger(self, tmp_path):
        md = tmp_path / "null.md"
        md.write_text("---\nquality: null\n---\n# Test", encoding="utf-8")
        assert should_invoke(str(md)) is False

    def test_no_frontmatter_no_trigger(self, tmp_path):
        md = tmp_path / "bare.md"
        md.write_text("# No frontmatter", encoding="utf-8")
        assert should_invoke(str(md)) is False


# ======================================================================
# compute_consensus
# ======================================================================

class TestComputeConsensus:
    def test_unanimous(self):
        mean, stddev = compute_consensus([8.0, 8.0, 8.0])
        assert mean == 8.0
        assert stddev == 0.0

    def test_divergent(self):
        mean, stddev = compute_consensus([7.0, 8.0, 9.0])
        assert mean == 8.0
        assert stddev > 0

    def test_empty(self):
        mean, stddev = compute_consensus([])
        assert mean == 0.0
        assert stddev == 0.0

    def test_single_score(self):
        mean, stddev = compute_consensus([9.0])
        assert mean == 9.0
        assert stddev == 0.0


# ======================================================================
# parse_crew_output
# ======================================================================

class TestParseCrewOutput:
    def test_parses_judge_lines(self):
        output = (
            "JUDGE:claude:SCORE:8.5:RATIONALE:Good structure\n"
            "JUDGE:gemini:SCORE:7.0:RATIONALE:Needs more tables\n"
            "JUDGE:ollama:SCORE:8.0:RATIONALE:Solid work\n"
        )
        judges = parse_crew_output(output)
        assert len(judges) == 3
        assert judges[0]["provider"] == "claude"
        assert judges[0]["score"] == 8.5
        assert "structure" in judges[0]["rationale"]

    def test_empty_output(self):
        assert parse_crew_output("") == []
        assert parse_crew_output(None) == []

    def test_no_matching_lines(self):
        output = "Some random output\nNo judge lines here\n"
        judges = parse_crew_output(output)
        assert judges == []

    def test_mixed_output(self):
        output = (
            "[council] Starting...\n"
            "JUDGE:claude:SCORE:9.0:RATIONALE:Excellent\n"
            "[council] Done.\n"
        )
        judges = parse_crew_output(output)
        assert len(judges) == 1
        assert judges[0]["score"] == 9.0


# ======================================================================
# Constants
# ======================================================================

class TestConstants:
    def test_sycophancy_threshold(self):
        assert SYCOPHANCY_THRESHOLD == 9.5

    def test_divergence_threshold(self):
        assert DIVERGENCE_THRESHOLD == 0.3
