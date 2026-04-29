"""Tests for cex_agentic_nucleus.py -- minimal ReAct loop for agentic nuclei."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_agentic_nucleus import (
    execute_tool,
    parse_text_tool_call,
    safe_path,
    tool_grep,
    tool_list_dir,
    tool_read_file,
    ROOT,
)


# ======================================================================
# safe_path
# ======================================================================

class TestSafePath:
    def test_relative_path(self):
        p = safe_path("_tools")
        assert p.is_absolute()
        assert str(p).endswith("_tools")

    def test_escape_blocked(self):
        import pytest
        with pytest.raises(ValueError, match="path escape"):
            safe_path("../../etc/passwd")


# ======================================================================
# tool_list_dir
# ======================================================================

class TestToolListDir:
    def test_list_existing_dir(self, tmp_path, monkeypatch):
        import cex_agentic_nucleus
        monkeypatch.setattr(cex_agentic_nucleus, "ROOT", tmp_path)
        (tmp_path / "subdir").mkdir()
        (tmp_path / "file.txt").write_text("x", encoding="utf-8")
        result = tool_list_dir(".")
        parsed = json.loads(result)
        names = [e.split(" ", 1)[-1] if " " in e else e for e in parsed]
        assert "file.txt" in names

    def test_nonexistent_dir(self, tmp_path, monkeypatch):
        import cex_agentic_nucleus
        monkeypatch.setattr(cex_agentic_nucleus, "ROOT", tmp_path)
        result = tool_list_dir("nonexistent_subdir")
        assert "ERROR" in result

    def test_not_a_directory(self, tmp_path, monkeypatch):
        import cex_agentic_nucleus
        monkeypatch.setattr(cex_agentic_nucleus, "ROOT", tmp_path)
        f = tmp_path / "file.md"
        f.write_text("hi", encoding="utf-8")
        result = tool_list_dir("file.md")
        assert "ERROR" in result


# ======================================================================
# tool_read_file
# ======================================================================

class TestToolReadFile:
    def test_read_small_file(self, tmp_path, monkeypatch):
        import cex_agentic_nucleus
        monkeypatch.setattr(cex_agentic_nucleus, "ROOT", tmp_path)
        f = tmp_path / "test.md"
        f.write_text("hello world", encoding="utf-8")
        result = tool_read_file("test.md")
        assert result == "hello world"

    def test_truncation(self, tmp_path, monkeypatch):
        import cex_agentic_nucleus
        monkeypatch.setattr(cex_agentic_nucleus, "ROOT", tmp_path)
        f = tmp_path / "big.txt"
        f.write_text("x" * 20000, encoding="utf-8")
        result = tool_read_file("big.txt")
        assert "truncated" in result

    def test_nonexistent_file(self, tmp_path, monkeypatch):
        import cex_agentic_nucleus
        monkeypatch.setattr(cex_agentic_nucleus, "ROOT", tmp_path)
        result = tool_read_file("nope.md")
        assert "ERROR" in result


# ======================================================================
# tool_grep
# ======================================================================

class TestToolGrep:
    def test_grep_finds_match(self, tmp_path, monkeypatch):
        import cex_agentic_nucleus
        monkeypatch.setattr(cex_agentic_nucleus, "ROOT", tmp_path)
        f = tmp_path / "data.md"
        f.write_text("line1\nfoobar\nline3", encoding="utf-8")
        result = tool_grep("foobar", "data.md")
        assert "foobar" in result

    def test_grep_no_match(self, tmp_path, monkeypatch):
        import cex_agentic_nucleus
        monkeypatch.setattr(cex_agentic_nucleus, "ROOT", tmp_path)
        f = tmp_path / "data.md"
        f.write_text("nothing here", encoding="utf-8")
        result = tool_grep("zzz_not_here", "data.md")
        assert result == "NO_MATCHES"

    def test_grep_bad_regex(self, tmp_path, monkeypatch):
        import cex_agentic_nucleus
        monkeypatch.setattr(cex_agentic_nucleus, "ROOT", tmp_path)
        f = tmp_path / "data.md"
        f.write_text("test", encoding="utf-8")
        result = tool_grep("[invalid", "data.md")
        assert "ERROR" in result


# ======================================================================
# execute_tool
# ======================================================================

class TestExecuteTool:
    def test_unknown_tool(self):
        result = execute_tool("nonexistent_tool", {})
        assert "ERROR" in result
        assert "unknown" in result.lower()


# ======================================================================
# parse_text_tool_call
# ======================================================================

class TestParseTextToolCall:
    def test_parses_json_tool_call(self):
        content = 'Some text {"name": "list_dir", "arguments": {"path": "_tools"}} more text'
        result = parse_text_tool_call(content)
        assert result is not None
        assert result[0]["function"]["name"] == "list_dir"
        assert result[0]["function"]["arguments"]["path"] == "_tools"

    def test_no_tool_call(self):
        result = parse_text_tool_call("just plain text")
        assert result is None

    def test_parameters_variant(self):
        content = '{"name": "read_file", "parameters": {"path": "test.md"}}'
        result = parse_text_tool_call(content)
        assert result is not None
        assert result[0]["function"]["name"] == "read_file"
