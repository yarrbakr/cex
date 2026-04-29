"""Tests for cex_init.py -- CEX project scaffolding."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_init import (
    ALL_NUCLEI,
    ALL_PILLARS,
    CORE_BUILDERS,
    DOMAIN_NUCLEI,
    PILLAR_DESCRIPTIONS,
    QUALITY_THRESHOLDS,
    VALID_DOMAINS,
    VALID_LLMS,
    VALID_QUALITIES,
    create_nuclei,
    generate_gitignore,
)


class TestConstants:
    @pytest.mark.unit
    def test_twelve_pillars(self):
        assert len(ALL_PILLARS) == 12

    @pytest.mark.unit
    def test_seven_nuclei(self):
        assert len(ALL_NUCLEI) == 7

    @pytest.mark.unit
    def test_pillar_descriptions_complete(self):
        for p in ALL_PILLARS:
            pid = p.split("/")[-1].split("_")[0]
            assert pid in PILLAR_DESCRIPTIONS

    @pytest.mark.unit
    def test_quality_thresholds(self):
        for level in VALID_QUALITIES:
            assert level in QUALITY_THRESHOLDS
            q = QUALITY_THRESHOLDS[level]
            assert "min" in q
            assert "density" in q

    @pytest.mark.unit
    def test_valid_domains(self):
        for domain in VALID_DOMAINS:
            assert domain in DOMAIN_NUCLEI


class TestCreateNuclei:
    @pytest.mark.unit
    def test_engineering_domain(self, tmp_path):
        nuclei = create_nuclei(tmp_path, "engineering")
        assert len(nuclei) == 2
        for n in nuclei:
            assert (tmp_path / n).is_dir()

    @pytest.mark.unit
    def test_custom_domain_all_nuclei(self, tmp_path):
        nuclei = create_nuclei(tmp_path, "custom")
        assert len(nuclei) == len(ALL_NUCLEI)


class TestGenerateGitignore:
    @pytest.mark.unit
    def test_creates_file(self, tmp_path):
        generate_gitignore(tmp_path)
        gi = tmp_path / ".gitignore"
        assert gi.exists()
        content = gi.read_text(encoding="utf-8")
        assert "__pycache__" in content
        assert ".env" in content


class TestCoreBuilders:
    @pytest.mark.unit
    def test_tier_1(self):
        assert len(CORE_BUILDERS[1]) == 1
        assert "agent-builder" in CORE_BUILDERS[1]

    @pytest.mark.unit
    def test_tier_3(self):
        assert len(CORE_BUILDERS[3]) == 3

    @pytest.mark.unit
    def test_tier_7(self):
        assert len(CORE_BUILDERS[7]) == 7
