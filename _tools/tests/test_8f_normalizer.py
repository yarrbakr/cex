"""Tests for cex_8f_normalizer.py -- llm_function value normalization."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_8f_normalizer import (CANONICAL, NORMALIZE_MAP, apply_normalization,
                                extract_frontmatter, scan_file)


class TestExtractFrontmatter:
    """extract_frontmatter parses YAML frontmatter boundaries."""

    @pytest.mark.unit
    def test_valid_frontmatter(self):
        text = "---\nid: test\nkind: agent\n---\n# Body"
        result = extract_frontmatter(text)
        assert result is not None
        fm_str, start, end = result
        assert "id: test" in fm_str
        assert "kind: agent" in fm_str

    @pytest.mark.unit
    def test_no_frontmatter(self):
        text = "# Just a heading\n\nNo frontmatter here."
        result = extract_frontmatter(text)
        assert result is None

    @pytest.mark.unit
    def test_empty_string(self):
        result = extract_frontmatter("")
        assert result is None


class TestScanFile:
    """scan_file categorizes llm_function values."""

    @pytest.mark.unit
    def test_canonical_value(self, tmp_path):
        f = tmp_path / "bld_model_test.md"
        f.write_text(
            "---\nid: sp\nkind: model\nllm_function: PRODUCE\n---\n# Body\n",
            encoding="utf-8",
        )
        result = scan_file(f)
        assert result["status"] == "canonical"
        assert result["value"] == "PRODUCE"

    @pytest.mark.unit
    def test_normalize_needed(self, tmp_path):
        f = tmp_path / "bld_model_test.md"
        f.write_text(
            "---\nid: sp\nkind: model\nllm_function: GENERATE\n---\n# Body\n",
            encoding="utf-8",
        )
        result = scan_file(f)
        assert result["status"] == "normalize"
        assert result["old"] == "GENERATE"
        assert result["new"] == "PRODUCE"

    @pytest.mark.unit
    def test_unknown_value(self, tmp_path):
        f = tmp_path / "bld_model_test.md"
        f.write_text(
            "---\nid: sp\nkind: model\nllm_function: BANANA\n---\n# Body\n",
            encoding="utf-8",
        )
        result = scan_file(f)
        assert result["status"] == "unknown"
        assert result["value"] == "BANANA"

    @pytest.mark.unit
    def test_no_llm_function(self, tmp_path):
        f = tmp_path / "bld_model_test.md"
        f.write_text(
            "---\nid: sp\nkind: model\n---\n# Body\n",
            encoding="utf-8",
        )
        result = scan_file(f)
        assert result["status"] == "skip_no_llm"

    @pytest.mark.unit
    def test_template_placeholder_skipped(self, tmp_path):
        f = tmp_path / "bld_model_test.md"
        f.write_text(
            "---\nid: sp\nkind: model\nllm_function: {{FUNCTION}}\n---\n# Body\n",
            encoding="utf-8",
        )
        result = scan_file(f)
        assert result["status"] == "skip_template"

    @pytest.mark.unit
    def test_no_frontmatter_skipped(self, tmp_path):
        f = tmp_path / "no_fm.md"
        f.write_text("# Just content\n\nNo frontmatter.\n", encoding="utf-8")
        result = scan_file(f)
        assert result["status"] == "skip_no_fm"


class TestApplyNormalization:
    """apply_normalization rewrites llm_function in frontmatter."""

    @pytest.mark.unit
    def test_apply_replaces_value(self, tmp_path):
        f = tmp_path / "bld_fix.md"
        f.write_text(
            "---\nid: sp\nkind: model\nllm_function: CONTEXT\n---\n# Body\nContent.\n",
            encoding="utf-8",
        )
        ok = apply_normalization(f, "CONTEXT", "INJECT")
        assert ok is True
        new_text = f.read_text(encoding="utf-8")
        assert "llm_function: INJECT" in new_text
        assert "CONTEXT" not in new_text.split("---")[1]  # not in frontmatter

    @pytest.mark.unit
    def test_apply_no_frontmatter_returns_false(self, tmp_path):
        f = tmp_path / "no_fm.md"
        f.write_text("# No frontmatter\n", encoding="utf-8")
        ok = apply_normalization(f, "CONTEXT", "INJECT")
        assert ok is False


class TestNormalizeMap:
    """NORMALIZE_MAP entries map to valid canonical values."""

    @pytest.mark.unit
    def test_all_targets_are_canonical(self):
        for source, target in NORMALIZE_MAP.items():
            assert target in CANONICAL, (
                "%s maps to %s which is not canonical" % (source, target)
            )
