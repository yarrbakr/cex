"""Tests for cex_builder_linter.py -- Builder ISO linting."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_builder_linter import lint_builder, REQUIRED_ISOS, REQUIRED_FRONTMATTER_KEYS


class TestLintBuilder:
    @pytest.mark.unit
    def test_valid_builder_passes(self, tmp_path):
        bd = tmp_path / "test-builder"
        bd.mkdir()
        # Create 12 bld_ files with valid frontmatter
        isos = [
            "bld_model_test.md", "bld_prompt_test.md", "bld_schema_test.md",
            "bld_eval_test.md", "bld_knowledge_test.md", "bld_tools_test.md",
            "bld_output_test.md", "bld_config_test.md", "bld_memory_test.md",
            "bld_architecture_test.md", "bld_feedback_test.md",
            "bld_orchestration_test.md",
        ]
        fm = "---\nid: test\nkind: test\ntitle: Test\nversion: 1.0\n---\n\n# Heading\n\nBody content here."
        for iso in isos:
            (bd / iso).write_text(fm, encoding="utf-8")
        result = lint_builder(bd)
        assert result["pass"] is True
        assert result["isos"] == 12
        assert result["kind"] == "test"

    @pytest.mark.unit
    def test_missing_isos_fails(self, tmp_path):
        bd = tmp_path / "bad-builder"
        bd.mkdir()
        # Only 2 ISOs
        fm = "---\nid: x\nkind: x\ntitle: X\nversion: 1\n---\n\n# H\nBody"
        (bd / "bld_model_x.md").write_text(fm, encoding="utf-8")
        (bd / "bld_prompt_x.md").write_text(fm, encoding="utf-8")
        result = lint_builder(bd)
        assert result["pass"] is False
        assert result["isos"] == 2
        assert any("ISO count" in i for i in result["issues"])

    @pytest.mark.unit
    def test_missing_frontmatter_flagged(self, tmp_path):
        bd = tmp_path / "nofm-builder"
        bd.mkdir()
        (bd / "bld_model_x.md").write_text("# No frontmatter\nJust text.", encoding="utf-8")
        (bd / "bld_prompt_x.md").write_text("---\nid: x\nkind: x\ntitle: X\nversion: 1\n---\nOK", encoding="utf-8")
        result = lint_builder(bd)
        assert any("no frontmatter" in i for i in result["issues"])

    @pytest.mark.unit
    def test_missing_frontmatter_keys_flagged(self, tmp_path):
        bd = tmp_path / "partial-builder"
        bd.mkdir()
        # Frontmatter missing 'kind' and 'title'
        (bd / "bld_model_x.md").write_text("---\nid: x\nversion: 1\n---\nBody", encoding="utf-8")
        result = lint_builder(bd)
        assert any("kind" in i for i in result["issues"])
        assert any("title" in i for i in result["issues"])

    @pytest.mark.unit
    def test_strict_mode_checks_body_length(self, tmp_path):
        bd = tmp_path / "short-builder"
        bd.mkdir()
        (bd / "bld_model_x.md").write_text(
            "---\nid: x\nkind: x\ntitle: X\nversion: 1\n---\nShort", encoding="utf-8"
        )
        result = lint_builder(bd, strict=True)
        assert any("body too short" in i for i in result["issues"])

    @pytest.mark.unit
    def test_result_structure(self, tmp_path):
        bd = tmp_path / "struct-builder"
        bd.mkdir()
        result = lint_builder(bd)
        assert "builder" in result
        assert "kind" in result
        assert "files" in result
        assert "isos" in result
        assert "issues" in result
        assert "pass" in result
