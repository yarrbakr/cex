"""Tests for cex_iso_hydrate.py -- ISO hydration logic."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_iso_hydrate


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert hasattr(cex_iso_hydrate, "generate_tldr")
        assert hasattr(cex_iso_hydrate, "extract_kind_from_path")
        assert hasattr(cex_iso_hydrate, "ISO_PILLAR")


class TestExtractKindFromPath:
    @pytest.mark.unit
    def test_agent_builder(self):
        assert cex_iso_hydrate.extract_kind_from_path(
            "archetypes/builders/agent-builder/bld_config_agent.md"
        ) == "agent"

    @pytest.mark.unit
    def test_multi_word(self):
        assert cex_iso_hydrate.extract_kind_from_path(
            "archetypes/builders/ab-test-config-builder/bld_config_ab_test_config.md"
        ) == "ab_test_config"

    @pytest.mark.unit
    def test_no_builder(self):
        assert cex_iso_hydrate.extract_kind_from_path("some/random/path.md") is None


class TestExtractIsoType:
    @pytest.mark.unit
    def test_config(self):
        assert cex_iso_hydrate.extract_iso_type("bld_config_agent.md") == "config"

    @pytest.mark.unit
    def test_eval(self):
        assert cex_iso_hydrate.extract_iso_type("bld_eval_knowledge_card.md") == "eval"

    @pytest.mark.unit
    def test_unknown(self):
        assert cex_iso_hydrate.extract_iso_type("random.md") is None


class TestGenerateTldr:
    @pytest.mark.unit
    def test_config_tldr(self):
        meta = {"description": "a test kind", "pillar": "P01", "max_bytes": 4096,
                "naming": "test_*", "boundary": "Test boundary."}
        result = cex_iso_hydrate.generate_tldr("config", "test_kind", meta)
        assert "test kind" in result.lower() or "test_kind" in result
        assert len(result) > 20

    @pytest.mark.unit
    def test_tools_tldr(self):
        meta = {"description": "a tool kind"}
        result = cex_iso_hydrate.generate_tldr("tools", "my_tool", meta)
        assert "tool" in result.lower()

    @pytest.mark.unit
    def test_unknown_type_fallback(self):
        meta = {"description": "fallback kind"}
        result = cex_iso_hydrate.generate_tldr("unknown_type", "my_kind", meta)
        assert "my kind" in result.lower() or "my_kind" in result


class TestParseFile:
    @pytest.mark.unit
    def test_with_frontmatter(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("---\nid: x\nkind: kc\n---\nBody here", encoding="utf-8")
        fm_raw, body, content = cex_iso_hydrate.parse_file(str(f))
        assert "id: x" in fm_raw
        assert "Body here" in body

    @pytest.mark.unit
    def test_without_frontmatter(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("# Just markdown", encoding="utf-8")
        fm_raw, body, content = cex_iso_hydrate.parse_file(str(f))
        assert fm_raw == ""


class TestGetSetFmField:
    @pytest.mark.unit
    def test_get_field(self):
        fm = 'id: test\nkind: kc\ntldr: "old value"'
        assert cex_iso_hydrate.get_fm_field(fm, "kind") == "kc"

    @pytest.mark.unit
    def test_get_missing(self):
        assert cex_iso_hydrate.get_fm_field("id: x", "nope") is None

    @pytest.mark.unit
    def test_set_field(self):
        fm = "id: test\nkind: kc"
        result = cex_iso_hydrate.set_fm_field(fm, "tldr", "new value")
        assert 'tldr: "new value"' in result
