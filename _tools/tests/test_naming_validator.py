"""Tests for cex_naming_validator.py -- File naming convention checks."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_naming_validator import (
    _classify,
    CANONICAL_RE,
    PARTIAL_PILLAR_RE,
    PARTIAL_NUCLEUS_RE,
    LEGACY_PREFIXES,
    SKIP_FILENAMES,
)


class TestClassify:
    @pytest.mark.unit
    def test_canonical_ok(self):
        status, reason = _classify("p01_knowledge_card_testing_n01.md")
        assert status == "OK"

    @pytest.mark.unit
    def test_canonical_yaml(self):
        status, reason = _classify("p09_env_config_production_n05.yaml")
        assert status == "OK"

    @pytest.mark.unit
    def test_legacy_prefix_warns(self):
        status, reason = _classify("kc_testing.md")
        assert status == "WARN"
        assert "legacy prefix" in reason

    @pytest.mark.unit
    def test_no_structure_fails(self):
        status, reason = _classify("random_file.md")
        assert status == "FAIL"
        assert "no pillar prefix" in reason

    @pytest.mark.unit
    def test_readme_classified(self):
        # _classify lowercases the filename; SKIP_FILENAMES has mixed-case "README.md"
        # so "readme.md" does not match. The higher-level _should_skip_path
        # handles the skip logic separately. _classify sees it as no pillar prefix.
        status, reason = _classify("README.md")
        assert status == "FAIL"  # _classify does not skip; _should_skip_path does

    @pytest.mark.unit
    def test_skip_schema(self):
        status, reason = _classify("_schema.yaml")
        assert status == "SKIP"

    @pytest.mark.unit
    def test_partial_pillar_no_nucleus(self):
        status, reason = _classify("p03_prompt_template_greeting.md")
        assert status == "WARN"
        assert "nucleus suffix" in reason

    @pytest.mark.unit
    def test_partial_nucleus_no_pillar(self):
        status, reason = _classify("agent_card_n03.md")
        assert status == "WARN"
        assert "pillar prefix" in reason

    @pytest.mark.unit
    def test_kind_manifest_skipped(self):
        status, reason = _classify("kind_manifest_n00.md")
        assert status == "SKIP"


class TestCanonicalRegex:
    @pytest.mark.unit
    def test_matches_valid(self):
        assert CANONICAL_RE.match("p01_kc_test_desc_n01.md")
        assert CANONICAL_RE.match("p12_wf_pipeline_deploy_n07.yaml")

    @pytest.mark.unit
    def test_rejects_invalid(self):
        assert not CANONICAL_RE.match("P01_kc_test.md")  # uppercase
        assert not CANONICAL_RE.match("kc_test_n01.md")  # no pillar
        assert not CANONICAL_RE.match("p01_x_n01.md")  # body too short (single segment)


class TestLegacyPrefixes:
    @pytest.mark.unit
    def test_known_prefixes(self):
        assert "kc_" in LEGACY_PREFIXES
        assert "bld_" in LEGACY_PREFIXES
        assert "tpl_" in LEGACY_PREFIXES

    @pytest.mark.unit
    def test_all_are_strings(self):
        for p in LEGACY_PREFIXES:
            assert isinstance(p, str)
            assert p.endswith("_")
