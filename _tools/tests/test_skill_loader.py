"""Tests for cex_skill_loader.py -- Multi-source builder ISO registry."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_skill_loader import (
    BuilderISO,
    F_STAGE_ALIASES,
    ISO_PATTERNS,
    SOURCE_PRIORITY,
    STAGE_ISO_MAP,
    SkillLoader,
    get_skill_loader,
    parse_frontmatter,
)


class TestSourcePriority:
    @pytest.mark.unit
    def test_priority_order(self):
        assert SOURCE_PRIORITY["genesis"] < SOURCE_PRIORITY["builder"]
        assert SOURCE_PRIORITY["builder"] < SOURCE_PRIORITY["brand"]

    @pytest.mark.unit
    def test_all_five_sources(self):
        assert len(SOURCE_PRIORITY) == 5


class TestISOPatterns:
    @pytest.mark.unit
    def test_twelve_patterns(self):
        assert len(ISO_PATTERNS) == 12

    @pytest.mark.unit
    def test_all_start_with_bld(self):
        for p in ISO_PATTERNS:
            assert p.startswith("bld_")


class TestParseFrontmatter:
    @pytest.mark.unit
    def test_valid(self):
        raw = "---\nid: test\npillar: P02\n---\n\n# Content"
        fm, body = parse_frontmatter(raw)
        assert fm["id"] == "test"
        assert "# Content" in body

    @pytest.mark.unit
    def test_no_frontmatter(self):
        fm, body = parse_frontmatter("# Just markdown")
        assert fm == {}
        assert "# Just markdown" in body

    @pytest.mark.unit
    def test_broken_yaml(self):
        raw = "---\n: invalid: yaml: :\n---\nBody"
        fm, body = parse_frontmatter(raw)
        # Should not crash, may return empty fm
        assert isinstance(fm, dict)


class TestBuilderISO:
    @pytest.mark.unit
    def test_priority(self):
        iso = BuilderISO(
            name="bld_model_agent", kind="agent", source="builder",
            path=Path("test"), content="body", frontmatter={},
        )
        assert iso.priority == SOURCE_PRIORITY["builder"]

    @pytest.mark.unit
    def test_get_prompt_substitution(self):
        iso = BuilderISO(
            name="test", kind="agent", source="builder",
            path=Path("test"), content="Build a {{KIND}} agent",
            frontmatter={},
        )
        result = iso.get_prompt(KIND="sales")
        assert result == "Build a sales agent"

    @pytest.mark.unit
    def test_is_conditional(self):
        iso = BuilderISO(
            name="test", kind="agent", source="builder",
            path=Path("test"), content="", frontmatter={},
            conditional_paths=["*.test.py"],
        )
        assert iso.is_conditional is True

        iso2 = BuilderISO(
            name="test", kind="agent", source="builder",
            path=Path("test"), content="", frontmatter={},
        )
        assert iso2.is_conditional is False


class TestSkillLoader:
    @pytest.mark.unit
    def test_clear_cache(self):
        loader = SkillLoader()
        loader._cache["test"] = []
        loader.clear_cache()
        assert "test" not in loader._cache

    @pytest.mark.unit
    def test_list_kinds_returns_list(self):
        loader = SkillLoader()
        kinds = loader.list_kinds()
        assert isinstance(kinds, list)

    @pytest.mark.unit
    def test_get_iso_by_name_miss(self):
        loader = SkillLoader()
        loader._cache["test_kind"] = []
        result = loader.get_iso_by_name("test_kind", "nonexistent")
        assert result is None


class TestStageISOMap:
    @pytest.mark.unit
    def test_f_stage_aliases_exist(self):
        for alias in ["F1", "F2", "F3", "F6", "F7"]:
            assert alias in F_STAGE_ALIASES

    @pytest.mark.unit
    def test_stage_map_keys(self):
        expected = {"model", "constraint", "prompt", "memory", "knowledge"}
        assert expected.issubset(set(STAGE_ISO_MAP.keys()))
