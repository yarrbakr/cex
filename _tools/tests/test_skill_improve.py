"""Tests for cex_skill_improve.py -- Skill patching from execution traces."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_skill_improve import (
    SkillDiff,
    _bump_improvement_count,
    _patch_body,
    compute_diff,
    extract_error_recovery_paths,
    extract_procedure_tools,
    extract_successful_events,
    has_section,
    load_trace,
    parse_frontmatter,
    serialize_frontmatter,
)


class TestParseFrontmatter:
    @pytest.mark.unit
    def test_valid(self):
        content = "---\nid: test\nkind: skill\n---\n\n# Body"
        fields, body = parse_frontmatter(content)
        assert fields["id"] == "test"
        assert fields["kind"] == "skill"
        assert "# Body" in body

    @pytest.mark.unit
    def test_no_frontmatter(self):
        fields, body = parse_frontmatter("# Just markdown")
        assert fields == {}


class TestSerializeFrontmatter:
    @pytest.mark.unit
    def test_roundtrip(self):
        fields = {"id": "test", "kind": "skill"}
        result = serialize_frontmatter(fields)
        assert result.startswith("---")
        assert result.endswith("---")
        assert "id: test" in result


class TestExtractProcedureTools:
    @pytest.mark.unit
    def test_extracts_bold_tools(self):
        body = "## Procedure\n\n1. **Read** args: file\n2. **Write** args: out\n\n## Notes"
        tools = extract_procedure_tools(body)
        assert "Read" in tools
        assert "Write" in tools

    @pytest.mark.unit
    def test_empty_procedure(self):
        body = "## Procedure\n\n## Notes"
        assert extract_procedure_tools(body) == set()


class TestHasSection:
    @pytest.mark.unit
    def test_exists(self):
        assert has_section("## Edge cases\n\nstuff", "Edge cases") is True

    @pytest.mark.unit
    def test_not_exists(self):
        assert has_section("## Procedure\n\nstuff", "Edge cases") is False


class TestSkillDiff:
    @pytest.mark.unit
    def test_empty(self):
        d = SkillDiff()
        assert d.is_empty() is True
        assert d.summary() == "no divergence"

    @pytest.mark.unit
    def test_with_new_tools(self):
        d = SkillDiff(new_tools=["Bash", "Grep"])
        assert d.is_empty() is False
        assert "new_tools(2)" in d.summary()


class TestExtractErrorRecoveryPaths:
    @pytest.mark.unit
    def test_recovery_detected(self):
        events = [
            {"tool": "Write", "status": "error"},
            {"tool": "Write", "status": "success"},
        ]
        paths = extract_error_recovery_paths(events)
        assert len(paths) == 1
        assert "Write" in paths[0]
        assert "recovery" in paths[0]

    @pytest.mark.unit
    def test_no_recovery(self):
        events = [
            {"tool": "Write", "status": "error"},
            {"tool": "Read", "status": "success"},
        ]
        assert extract_error_recovery_paths(events) == []


class TestBumpImprovementCount:
    @pytest.mark.unit
    def test_increment(self):
        fields = {"improvement_count": "2"}
        _bump_improvement_count(fields)
        assert fields["improvement_count"] == "3"
        assert "updated" in fields

    @pytest.mark.unit
    def test_missing_starts_at_zero(self):
        fields = {}
        _bump_improvement_count(fields)
        assert fields["improvement_count"] == "1"


class TestPatchBody:
    @pytest.mark.unit
    def test_adds_new_tools_to_procedure(self):
        body = "## Procedure\n\n1. **Read**\n\n## Notes\nEnd."
        diff = SkillDiff(new_tools=["Bash"])
        patched = _patch_body(body, diff)
        assert "**Bash**" in patched

    @pytest.mark.unit
    def test_creates_edge_cases_section(self):
        body = "## Procedure\n\n1. **Read**"
        diff = SkillDiff(new_error_paths=["Write (error -> recovery)"])
        patched = _patch_body(body, diff)
        assert "## Edge cases" in patched
        assert "Write (error -> recovery)" in patched
