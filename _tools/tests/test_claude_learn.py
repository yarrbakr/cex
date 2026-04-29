"""Tests for cex_claude_learn.py -- PR-comment lesson appender."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_claude_learn import (
    SECTION_BODY_MARKER,
    SECTION_END_MARKER,
    SECTION_HEADER,
    append_lesson,
    ensure_section,
    extract_lesson,
    lesson_hash,
    main,
)


class TestExtractLesson:
    @pytest.mark.unit
    def test_strip_trigger(self):
        body = "@.claude learn always run doctor first"
        assert extract_lesson(body) == "always run doctor first"

    @pytest.mark.unit
    def test_preserves_non_trigger(self):
        body = "just a regular comment"
        assert extract_lesson(body) == "just a regular comment"

    @pytest.mark.unit
    def test_case_insensitive_trigger(self):
        body = "@.claude Learn validate before deploy"
        assert extract_lesson(body) == "validate before deploy"

    @pytest.mark.unit
    def test_empty_after_trigger(self):
        body = "@.claude learn"
        assert extract_lesson(body) == ""


class TestEnsureSection:
    @pytest.mark.unit
    def test_adds_section_when_missing(self):
        content = "# CLAUDE.md\nSome existing content."
        result = ensure_section(content)
        assert SECTION_BODY_MARKER in result
        assert SECTION_END_MARKER in result
        assert SECTION_HEADER in result

    @pytest.mark.unit
    def test_idempotent(self):
        content = "# CLAUDE.md\n" + SECTION_BODY_MARKER + "\n" + SECTION_END_MARKER
        result = ensure_section(content)
        assert result.count(SECTION_BODY_MARKER) == 1


class TestLessonHash:
    @pytest.mark.unit
    def test_deterministic(self):
        assert lesson_hash("test lesson") == lesson_hash("test lesson")

    @pytest.mark.unit
    def test_case_insensitive(self):
        assert lesson_hash("Test Lesson") == lesson_hash("test lesson")

    @pytest.mark.unit
    def test_length(self):
        h = lesson_hash("some lesson")
        assert len(h) == 10


class TestAppendLesson:
    @pytest.mark.unit
    def test_appends_to_section(self):
        content = f"# Doc\n\n{SECTION_HEADER}\n\n{SECTION_BODY_MARKER}\n{SECTION_END_MARKER}\n"
        updated, added = append_lesson(content, "run doctor", "jdoe", "42")
        assert added is True
        assert "run doctor" in updated
        assert "@jdoe" in updated
        assert "PR #42" in updated

    @pytest.mark.unit
    def test_dedup_same_lesson(self):
        content = f"# Doc\n\n{SECTION_HEADER}\n\n{SECTION_BODY_MARKER}\n{SECTION_END_MARKER}\n"
        updated, _ = append_lesson(content, "run doctor", "jdoe", "42")
        updated2, added2 = append_lesson(updated, "run doctor", "jdoe", "42")
        assert added2 is False


class TestMain:
    @pytest.mark.unit
    def test_missing_target(self, tmp_path):
        rc = main(["--comment-body", "learn X", "--author", "a", "--pr", "1",
                    "--target", str(tmp_path / "nonexist.md")])
        assert rc == 1

    @pytest.mark.unit
    def test_end_to_end(self, tmp_path):
        target = tmp_path / "CLAUDE.md"
        target.write_text("# My doc\n\nContent.", encoding="utf-8")
        rc = main(["--comment-body", "@.claude learn always test",
                    "--author", "tester", "--pr", "99",
                    "--target", str(target)])
        assert rc == 0
        text = target.read_text(encoding="utf-8")
        assert "always test" in text
