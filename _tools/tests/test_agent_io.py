"""Tests for cex_agent_io.py -- Agent I/O helpers."""

import io
import sys
import tempfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_agent_io import (
    strip_ansi,
    _format_duration,
    truncate_or_file,
    agent_print,
    error_with_tip,
    read_content,
    DEFAULT_MAX_LINES,
    DEFAULT_MAX_BYTES,
)


class TestStripAnsi:
    @pytest.mark.unit
    def test_no_ansi(self):
        assert strip_ansi("hello world") == "hello world"

    @pytest.mark.unit
    def test_strips_color_codes(self):
        colored = "\x1b[31mERROR\x1b[0m: something"
        assert strip_ansi(colored) == "ERROR: something"

    @pytest.mark.unit
    def test_empty_string(self):
        assert strip_ansi("") == ""

    @pytest.mark.unit
    def test_none_passthrough(self):
        assert strip_ansi(None) is None

    @pytest.mark.unit
    def test_idempotent(self):
        text = "plain text"
        assert strip_ansi(strip_ansi(text)) == text


class TestFormatDuration:
    @pytest.mark.unit
    def test_milliseconds(self):
        assert _format_duration(0.5) == "500ms"
        assert _format_duration(0.001) == "1ms"

    @pytest.mark.unit
    def test_seconds(self):
        result = _format_duration(15.3)
        assert result == "15.3s"

    @pytest.mark.unit
    def test_minutes(self):
        result = _format_duration(720.0)
        assert "m" in result

    @pytest.mark.unit
    def test_zero(self):
        assert _format_duration(0) == "0ms"


class TestTruncateOrFile:
    @pytest.mark.unit
    def test_short_content_no_truncation(self):
        text = "line1\nline2\nline3"
        display, path = truncate_or_file(text)
        assert display == text
        assert path is None

    @pytest.mark.unit
    def test_long_content_truncated(self):
        lines = [f"line {i}" for i in range(300)]
        text = "\n".join(lines)
        display, path = truncate_or_file(text, max_lines=50)
        assert "truncated" in display
        assert path is not None
        assert path.exists()
        # cleanup
        path.unlink(missing_ok=True)

    @pytest.mark.unit
    def test_empty_content(self):
        display, path = truncate_or_file("")
        assert display == ""
        assert path is None

    @pytest.mark.unit
    def test_none_content(self):
        display, path = truncate_or_file(None)
        assert display == ""
        assert path is None


class TestAgentPrint:
    @pytest.mark.unit
    def test_basic_output(self):
        buf = io.StringIO()
        rc = agent_print("hello", exit_code=0, duration_seconds=0.1, out=buf)
        output = buf.getvalue()
        assert "hello" in output
        assert "[exit:0" in output
        assert rc == 0

    @pytest.mark.unit
    def test_stderr_on_failure(self):
        buf = io.StringIO()
        agent_print("out", stderr="err msg", exit_code=1,
                    duration_seconds=0.05, out=buf)
        output = buf.getvalue()
        assert "--- stderr ---" in output
        assert "err msg" in output

    @pytest.mark.unit
    def test_stderr_suppressed_on_success(self):
        buf = io.StringIO()
        agent_print("out", stderr="noise", exit_code=0,
                    duration_seconds=0.05, out=buf)
        output = buf.getvalue()
        assert "--- stderr ---" not in output

    @pytest.mark.unit
    def test_returns_exit_code(self):
        buf = io.StringIO()
        assert agent_print("x", exit_code=42, duration_seconds=0, out=buf) == 42


class TestErrorWithTip:
    @pytest.mark.unit
    def test_error_format(self):
        buf = io.StringIO()
        error_with_tip("bad input", hint="try X", usage="cmd <arg>", out=buf)
        output = buf.getvalue()
        assert "[error] bad input" in output
        assert "Hint: try X" in output
        assert "Usage: cmd <arg>" in output

    @pytest.mark.unit
    def test_empty_fields_skipped(self):
        buf = io.StringIO()
        error_with_tip("oops", out=buf)
        output = buf.getvalue()
        assert "Hint" not in output
        assert "Usage" not in output


class TestReadContent:
    @pytest.mark.unit
    def test_plain_string(self):
        assert read_content("hello") == "hello"

    @pytest.mark.unit
    def test_none_returns_empty(self):
        assert read_content(None) == ""

    @pytest.mark.unit
    def test_file_reference(self, tmp_path):
        f = tmp_path / "data.txt"
        f.write_text("file content", encoding="utf-8")
        result = read_content(f"@{f}")
        assert result == "file content"

    @pytest.mark.unit
    def test_file_reference_missing(self):
        result = read_content("@/nonexistent/path/xyz.txt")
        assert result == ""
