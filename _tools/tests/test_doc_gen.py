"""Tests for cex_doc_gen.py -- CLI reference doc generation."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_doc_gen


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert hasattr(cex_doc_gen, "scan")
        assert hasattr(cex_doc_gen, "generate")
        assert hasattr(cex_doc_gen, "check")


class TestExtractSummary:
    @pytest.mark.unit
    def test_normal_help(self):
        text = "usage: tool [opts]\n\nThis tool does something cool.\n\noptions:\n"
        result = cex_doc_gen._extract_summary(text)
        assert "This tool does something cool" in result

    @pytest.mark.unit
    def test_empty_help(self):
        assert cex_doc_gen._extract_summary("") == ""

    @pytest.mark.unit
    def test_usage_only(self):
        assert cex_doc_gen._extract_summary("usage: tool\noptions:") == ""


class TestCategorize:
    @pytest.mark.unit
    def test_compile_category(self):
        assert "Compile" in cex_doc_gen._categorize("cex_compile.py")

    @pytest.mark.unit
    def test_router_category(self):
        assert "Routing" in cex_doc_gen._categorize("cex_router_v2.py")

    @pytest.mark.unit
    def test_unknown_category(self):
        assert cex_doc_gen._categorize("cex_unknown_tool.py") == "Other"


class TestListTools:
    @pytest.mark.unit
    def test_returns_list(self):
        tools = cex_doc_gen._list_tools()
        assert isinstance(tools, list)
        # Should find at least some tools in the actual repo
        assert len(tools) > 0

    @pytest.mark.unit
    def test_all_are_cex_prefixed(self):
        for t in cex_doc_gen._list_tools():
            assert t.name.startswith("cex_")


class TestGenerate:
    @pytest.mark.unit
    def test_generate_creates_file(self, tmp_path):
        output = tmp_path / "cli_ref.md"
        rc = cex_doc_gen.generate(output, verbose=False)
        assert rc == 0
        assert output.exists()
        content = output.read_text(encoding="utf-8")
        assert "# CEX CLI Reference" in content
        assert "Total tools:" in content
