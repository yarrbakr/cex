"""Tests for audit_dead_code.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from audit_dead_code import (
    py_module_name, py_file_imports, has_main_guard,
    is_leaf_md, in_skip_dir, resolve_md_ref,
)


class TestPyModuleName:
    def test_simple(self):
        assert py_module_name("_tools/cex_doctor.py") == "_tools.cex_doctor"

    def test_nested(self):
        assert py_module_name("cex_sdk/core/engine.py") == "cex_sdk.core.engine"

    def test_no_py_suffix(self):
        result = py_module_name("_tools/cex_doctor")
        assert result == "_tools.cex_doctor"


class TestPyFileImports:
    def test_extracts_imports(self, tmp_path):
        f = tmp_path / "sample.py"
        f.write_text("import os\nfrom pathlib import Path\nimport json\n", encoding="utf-8")
        imports = py_file_imports(f)
        assert "os" in imports
        assert "pathlib" in imports
        assert "json" in imports

    def test_syntax_error_returns_empty(self, tmp_path):
        f = tmp_path / "bad.py"
        f.write_text("def broken(\n", encoding="utf-8")
        assert py_file_imports(f) == set()

    def test_nonexistent_returns_empty(self, tmp_path):
        assert py_file_imports(tmp_path / "nope.py") == set()


class TestHasMainGuard:
    def test_has_guard(self, tmp_path):
        f = tmp_path / "main.py"
        f.write_text('if __name__ == "__main__":\n    pass\n', encoding="utf-8")
        assert has_main_guard(f) is True

    def test_no_guard(self, tmp_path):
        f = tmp_path / "lib.py"
        f.write_text("def foo():\n    pass\n", encoding="utf-8")
        assert has_main_guard(f) is False


class TestIsLeafMd:
    def test_readme(self):
        assert is_leaf_md("some/path/readme.md") is True

    def test_builder_iso(self):
        assert is_leaf_md("archetypes/builders/agent-builder/bld_model_agent.md") is True

    def test_claude_rules(self):
        assert is_leaf_md(".claude/rules/my-rule.md") is True

    def test_random_md(self):
        assert is_leaf_md("random/dir/something.md") is False


class TestInSkipDir:
    def test_reports_skipped(self):
        assert in_skip_dir("_reports/audit/test.md") is True

    def test_compiled_skipped(self):
        assert in_skip_dir("compiled/thing.md") is True

    def test_normal_not_skipped(self):
        assert in_skip_dir("N01_intelligence/P01_knowledge/kc_test.md") is False


class TestResolveMdRef:
    def test_relative_ref(self):
        result = resolve_md_ref("N01/P01/file.md", "other.md")
        assert result == "N01/P01/other.md"

    def test_absolute_ref(self):
        result = resolve_md_ref("N01/file.md", "/docs/readme.md")
        assert result == "docs/readme.md"

    def test_http_returns_none(self):
        assert resolve_md_ref("file.md", "https://example.com") is None

    def test_anchor_returns_none(self):
        assert resolve_md_ref("file.md", "#section") is None

    def test_parent_traversal(self):
        result = resolve_md_ref("a/b/c.md", "../d.md")
        assert result == "a/d.md"
