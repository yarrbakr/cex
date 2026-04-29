"""Tests for cex_kind_tool_map.py -- Kind-to-tool mapping scanner."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_kind_tool_map import (
    build_registry,
    extract_all_docstrings,
    extract_comments,
    extract_module_docstring,
    load_kinds_meta,
    scan_tool,
)


class TestImport:
    def test_module_loads(self):
        assert callable(scan_tool)
        assert callable(build_registry)


class TestExtractModuleDocstring:
    def test_simple(self):
        src = '"""Module docstring."""\nimport os'
        assert extract_module_docstring(src) == "Module docstring."

    def test_no_docstring(self):
        src = "import os\nx = 1"
        assert extract_module_docstring(src) == ""

    def test_syntax_error(self):
        src = "def foo( broken"
        assert extract_module_docstring(src) == ""


class TestExtractAllDocstrings:
    def test_finds_function_docs(self):
        src = '''"""Module doc."""
def foo():
    """Foo doc."""
    pass
'''
        docs = extract_all_docstrings(src)
        assert "Module doc." in docs
        assert "Foo doc." in docs

    def test_empty_source(self):
        assert extract_all_docstrings("") == []


class TestExtractComments:
    def test_finds_comments(self):
        src = "# comment 1\nx = 1\n# comment 2"
        comments = extract_comments(src)
        assert len(comments) == 2
        assert "# comment 1" in comments

    def test_no_comments(self):
        assert extract_comments("x = 1") == []


class TestScanTool:
    def test_scans_real_tool(self):
        tools_dir = Path(__file__).resolve().parent.parent
        tool_path = tools_dir / "cex_score.py"
        if tool_path.exists():
            result = scan_tool(tool_path, {"knowledge_card", "agent"})
            assert "file" in result
            assert "kinds_all" in result
            assert "pillars_all" in result


class TestBuildRegistry:
    def test_empty(self):
        reg = build_registry([])
        assert reg["tool_count"] == 0
        assert reg["kind_count"] == 0

    def test_aggregates(self):
        results = [
            {"file": "t1.py", "kinds_all": ["agent"], "pillars_all": ["P02"],
             "kinds_explicit": [], "kinds_heuristic": ["agent"],
             "pillars_explicit": [], "pillars_inferred": ["P02"],
             "module_doc": "test"},
            {"file": "t2.py", "kinds_all": ["agent", "workflow"], "pillars_all": ["P02", "P12"],
             "kinds_explicit": [], "kinds_heuristic": ["agent", "workflow"],
             "pillars_explicit": [], "pillars_inferred": ["P02", "P12"],
             "module_doc": "test"},
        ]
        reg = build_registry(results)
        assert reg["tool_count"] == 2
        assert "agent" in reg["kind_to_tools"]
        assert "t1.py" in reg["kind_to_tools"]["agent"]
        assert "t2.py" in reg["kind_to_tools"]["agent"]

    def test_inverted_index(self):
        results = [
            {"file": "t1.py", "kinds_all": ["a", "b"], "pillars_all": ["P01"],
             "kinds_explicit": [], "kinds_heuristic": ["a", "b"],
             "pillars_explicit": [], "pillars_inferred": ["P01"],
             "module_doc": ""},
        ]
        reg = build_registry(results)
        assert "t1.py" in reg["tool_to_kinds"]
        assert reg["tool_to_kinds"]["t1.py"] == ["a", "b"]
