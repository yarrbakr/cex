"""Tests for cex_memory_types.py -- Memory type enums, decay rates, save guards."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_memory_types import (
    BODY_STRUCTURE,
    DECAY_RATES,
    MemoryFrontmatter,
    MemoryType,
    parse_memory_type,
    should_save,
)


class TestMemoryTypeEnum:
    @pytest.mark.unit
    def test_all_four_types(self):
        assert MemoryType.USER.value == "user"
        assert MemoryType.FEEDBACK.value == "feedback"
        assert MemoryType.PROJECT.value == "project"
        assert MemoryType.REFERENCE.value == "reference"

    @pytest.mark.unit
    def test_enum_count(self):
        assert len(MemoryType) == 4


class TestDecayRates:
    @pytest.mark.unit
    def test_feedback_permanent(self):
        assert DECAY_RATES[MemoryType.FEEDBACK] == 0.00

    @pytest.mark.unit
    def test_project_fastest(self):
        assert DECAY_RATES[MemoryType.PROJECT] > DECAY_RATES[MemoryType.USER]

    @pytest.mark.unit
    def test_all_types_have_rates(self):
        for mt in MemoryType:
            assert mt in DECAY_RATES


class TestShouldSave:
    @pytest.mark.unit
    def test_valid_observation(self):
        ok, reason = should_save("User prefers concise output in all responses")
        assert ok is True
        assert reason == "OK"

    @pytest.mark.unit
    def test_reject_code_pattern(self):
        ok, reason = should_save("code pattern for error handling")
        assert ok is False
        assert "code pattern" in reason

    @pytest.mark.unit
    def test_reject_git_history(self):
        ok, reason = should_save("git history shows recent changes to main")
        assert ok is False

    @pytest.mark.unit
    def test_reject_too_short(self):
        ok, reason = should_save("hi")
        assert ok is False
        assert "too short" in reason

    @pytest.mark.unit
    def test_reject_duplicate_in_docs(self):
        ok, reason = should_save("exact text here", existing_docs="exact text here")
        assert ok is False
        assert "already documented" in reason


class TestParseMemoryType:
    @pytest.mark.unit
    def test_valid_types(self):
        assert parse_memory_type("user") == MemoryType.USER
        assert parse_memory_type("feedback") == MemoryType.FEEDBACK
        assert parse_memory_type("project") == MemoryType.PROJECT
        assert parse_memory_type("reference") == MemoryType.REFERENCE

    @pytest.mark.unit
    def test_case_insensitive(self):
        assert parse_memory_type("USER") == MemoryType.USER

    @pytest.mark.unit
    def test_unknown_defaults_project(self):
        assert parse_memory_type("unknown_type") == MemoryType.PROJECT


class TestMemoryFrontmatter:
    @pytest.mark.unit
    def test_to_yaml(self):
        fm = MemoryFrontmatter(name="test-mem", description="A test", type=MemoryType.FEEDBACK)
        yaml_str = fm.to_yaml()
        assert "---" in yaml_str
        assert "name: test-mem" in yaml_str
        assert "type: feedback" in yaml_str

    @pytest.mark.unit
    def test_body_structure_exists_for_all(self):
        for mt in MemoryType:
            assert mt in BODY_STRUCTURE
