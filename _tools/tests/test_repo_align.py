"""Tests for cex_repo_align.py -- Structural gap reporter."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_repo_align import (
    scan_nucleus,
    SEMANTIC_TO_PILLAR,
    NUCLEUS_DIRS,
)


class TestScanNucleus:
    @pytest.mark.unit
    def test_missing_dir_returns_skipped(self, tmp_path):
        result = scan_nucleus(tmp_path / "N99_nonexistent")
        assert result.get("skipped") is True

    @pytest.mark.unit
    def test_canonical_dirs_report_ok(self, tmp_path):
        ndir = tmp_path / "N01_test"
        ndir.mkdir()
        for canonical in SEMANTIC_TO_PILLAR.values():
            (ndir / canonical).mkdir()
        result = scan_nucleus(ndir)
        assert result["skipped"] is False
        assert len(result["wrong"]) == 0
        assert len(result["missing"]) == 0
        assert len(result["ok"]) == 12

    @pytest.mark.unit
    def test_semantic_dir_flagged_as_wrong(self, tmp_path):
        ndir = tmp_path / "N01_test"
        ndir.mkdir()
        (ndir / "knowledge").mkdir()  # semantic, not canonical P01_knowledge
        result = scan_nucleus(ndir)
        assert len(result["wrong"]) >= 1
        assert result["wrong"][0]["current"] == "knowledge"
        assert result["wrong"][0]["expected"] == "P01_knowledge"

    @pytest.mark.unit
    def test_missing_dirs_reported(self, tmp_path):
        ndir = tmp_path / "N01_test"
        ndir.mkdir()
        # Only create 3 out of 12
        for d in ["P01_knowledge", "P02_model", "P03_prompt"]:
            (ndir / d).mkdir()
        result = scan_nucleus(ndir)
        assert len(result["missing"]) == 9
        assert len(result["ok"]) == 3

    @pytest.mark.unit
    def test_empty_nucleus_all_missing(self, tmp_path):
        ndir = tmp_path / "N01_test"
        ndir.mkdir()
        result = scan_nucleus(ndir)
        assert len(result["missing"]) == 12


class TestSemanticToPillar:
    @pytest.mark.unit
    def test_all_12_mapped(self):
        assert len(SEMANTIC_TO_PILLAR) == 12

    @pytest.mark.unit
    def test_known_mappings(self):
        assert SEMANTIC_TO_PILLAR["knowledge"] == "P01_knowledge"
        assert SEMANTIC_TO_PILLAR["orchestration"] == "P12_orchestration"

    @pytest.mark.unit
    def test_all_values_start_with_p(self):
        for semantic, canonical in SEMANTIC_TO_PILLAR.items():
            assert canonical.startswith("P"), f"{semantic} -> {canonical}"


class TestNucleusDirs:
    @pytest.mark.unit
    def test_all_8_nuclei(self):
        assert len(NUCLEUS_DIRS) == 8

    @pytest.mark.unit
    def test_starts_with_n(self):
        for nd in NUCLEUS_DIRS:
            assert nd.startswith("N0")
