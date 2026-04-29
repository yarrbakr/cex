"""Tests for cex_fractal_fill.py -- Gap audit for 8x12 nucleus/pillar matrix."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_fractal_fill import (
    NUCLEI,
    SIN,
    SIN_AFFINITY,
    EXCLUSIONS,
    PILLAR_SUBDIRS,
    parse_kind,
    scan_pillar,
    kinds_by_pillar,
)


class TestNuclei:
    @pytest.mark.unit
    def test_all_8_nuclei(self):
        assert len(NUCLEI) == 8

    @pytest.mark.unit
    def test_n00_first(self):
        assert NUCLEI[0] == "N00_genesis"

    @pytest.mark.unit
    def test_n07_last(self):
        assert NUCLEI[-1] == "N07_admin"


class TestSin:
    @pytest.mark.unit
    def test_all_nuclei_have_sin(self):
        for n in NUCLEI:
            assert n in SIN, f"{n} missing from SIN map"

    @pytest.mark.unit
    def test_known_sins(self):
        assert SIN["N01_intelligence"] == "Analytical Envy"
        assert SIN["N07_admin"] == "Orchestrating Sloth"


class TestSinAffinity:
    @pytest.mark.unit
    def test_n01_has_knowledge_card(self):
        assert "knowledge_card" in SIN_AFFINITY["N01_intelligence"]

    @pytest.mark.unit
    def test_n06_has_content_monetization(self):
        assert "content_monetization" in SIN_AFFINITY["N06_commercial"]

    @pytest.mark.unit
    def test_all_values_are_sets(self):
        for nucleus, kinds in SIN_AFFINITY.items():
            assert isinstance(kinds, set), f"{nucleus} affinity is not a set"


class TestExclusions:
    @pytest.mark.unit
    def test_all_nuclei_have_exclusions(self):
        for n in NUCLEI:
            assert n in EXCLUSIONS, f"{n} missing from EXCLUSIONS"

    @pytest.mark.unit
    def test_n00_genesis_no_exclusions(self):
        assert len(EXCLUSIONS["N00_genesis"]) == 0

    @pytest.mark.unit
    def test_exclusions_are_sets(self):
        for n, exc in EXCLUSIONS.items():
            assert isinstance(exc, set), f"{n} exclusions not a set"


class TestPillarSubdirs:
    @pytest.mark.unit
    def test_12_pillars(self):
        assert len(PILLAR_SUBDIRS) == 12

    @pytest.mark.unit
    def test_p01_knowledge(self):
        assert PILLAR_SUBDIRS[0] == ("knowledge", "P01")

    @pytest.mark.unit
    def test_p12_orchestration(self):
        assert PILLAR_SUBDIRS[-1] == ("orchestration", "P12")


class TestParseKind:
    @pytest.mark.unit
    def test_extracts_kind(self, tmp_path):
        f = tmp_path / "kc_test.md"
        f.write_text("---\nkind: knowledge_card\n---\n\n# Body", encoding="utf-8")
        assert parse_kind(f) == "knowledge_card"

    @pytest.mark.unit
    def test_no_frontmatter(self, tmp_path):
        f = tmp_path / "plain.md"
        f.write_text("# No frontmatter", encoding="utf-8")
        assert parse_kind(f) is None

    @pytest.mark.unit
    def test_no_kind_field(self, tmp_path):
        f = tmp_path / "partial.md"
        f.write_text("---\nid: test\ntitle: Test\n---\n\n# Body", encoding="utf-8")
        assert parse_kind(f) is None

    @pytest.mark.unit
    def test_nonexistent_file(self, tmp_path):
        assert parse_kind(tmp_path / "nope.md") is None


class TestScanPillar:
    @pytest.mark.unit
    def test_counts_kinds(self, tmp_path):
        ndir = tmp_path / "N01_test"
        pdir = ndir / "knowledge"
        pdir.mkdir(parents=True)
        for i in range(3):
            (pdir / f"kc_{i}.md").write_text(
                f"---\nkind: knowledge_card\n---\n\n# KC {i}", encoding="utf-8"
            )
        (pdir / "agent_test.md").write_text(
            "---\nkind: agent\n---\n\n# Agent", encoding="utf-8"
        )
        result = scan_pillar(ndir, "knowledge")
        assert result["knowledge_card"] == 3
        assert result["agent"] == 1

    @pytest.mark.unit
    def test_skips_readme(self, tmp_path):
        ndir = tmp_path / "N01_test"
        pdir = ndir / "knowledge"
        pdir.mkdir(parents=True)
        (pdir / "README.md").write_text(
            "---\nkind: knowledge_card\n---\n\n# Readme", encoding="utf-8"
        )
        result = scan_pillar(ndir, "knowledge")
        assert len(result) == 0

    @pytest.mark.unit
    def test_nonexistent_pillar(self, tmp_path):
        ndir = tmp_path / "N01_test"
        ndir.mkdir()
        result = scan_pillar(ndir, "nonexistent")
        assert result == {}


class TestKindsByPillar:
    @pytest.mark.unit
    def test_groups_correctly(self):
        meta = {
            "knowledge_card": {"pillar": "P01"},
            "agent": {"pillar": "P02"},
            "workflow": {"pillar": "P12"},
            "prompt_template": {"pillar": "P03"},
        }
        grouped = kinds_by_pillar(meta)
        assert "knowledge_card" in grouped["P01"]
        assert "agent" in grouped["P02"]
        assert "workflow" in grouped["P12"]

    @pytest.mark.unit
    def test_empty_meta(self):
        assert kinds_by_pillar({}) == {}
