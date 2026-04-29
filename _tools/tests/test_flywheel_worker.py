"""Tests for cex_flywheel_worker.py -- gap analysis and worker constants."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_flywheel_worker import (
    CORE_KINDS,
    L2_KINDS,
    NUCLEUS_DIRS,
    NUCLEUS_DOMAINS,
    gap_analysis,
)


# =============================================================================
# Constants
# =============================================================================


class TestConstants:
    @pytest.mark.unit
    def test_core_kinds_not_empty(self):
        assert len(CORE_KINDS) >= 5

    @pytest.mark.unit
    def test_all_nuclei_have_dirs(self):
        for nuc in ("N01", "N02", "N03", "N04", "N05", "N06", "N07"):
            assert nuc in NUCLEUS_DIRS

    @pytest.mark.unit
    def test_all_nuclei_have_domains(self):
        for nuc in ("N01", "N02", "N03", "N04", "N05", "N06", "N07"):
            assert nuc in NUCLEUS_DOMAINS

    @pytest.mark.unit
    def test_l2_kinds_per_nucleus(self):
        for nuc in ("N01", "N02", "N03", "N04", "N05", "N06", "N07"):
            assert nuc in L2_KINDS
            assert len(L2_KINDS[nuc]) >= 3


# =============================================================================
# gap_analysis
# =============================================================================


class TestGapAnalysis:
    @pytest.fixture
    def nucleus_dir(self, tmp_path, monkeypatch):
        """Create a minimal N03 nucleus directory."""
        ndir = tmp_path / "N03_engineering"
        for sub in ("P02_model", "P08_architecture", "P01_knowledge",
                     "P03_prompt", "P12_orchestration", "P11_feedback"):
            (ndir / sub).mkdir(parents=True)
        monkeypatch.setattr("cex_flywheel_worker.CEX_ROOT", tmp_path)
        return ndir

    @pytest.mark.unit
    def test_all_gaps_when_empty(self, nucleus_dir):
        result = gap_analysis("N03", level=1)
        assert len(result["gaps"]) == len(CORE_KINDS)
        assert len(result["have"]) == 0

    @pytest.mark.unit
    def test_finds_existing_artifact(self, nucleus_dir):
        ac = nucleus_dir / "P08_architecture" / "agent_card_n03.md"
        ac.write_text("---\nid: ac\nkind: agent_card\n---\n# Agent Card\n",
                       encoding="utf-8")
        result = gap_analysis("N03", level=1)
        assert "agent_card" in result["have"]

    @pytest.mark.unit
    def test_level2_expands_kinds(self, nucleus_dir):
        result_l1 = gap_analysis("N03", level=1)
        result_l2 = gap_analysis("N03", level=2)
        assert result_l2["total"] > result_l1["total"]

    @pytest.mark.unit
    def test_template_files_excluded(self, nucleus_dir):
        """Files with {{variables}} in the first 200 chars are templates, not artifacts."""
        tpl = nucleus_dir / "P08_architecture" / "agent_card_n03.md"
        tpl.write_text("{{AGENT_NAME}} placeholder template content",
                        encoding="utf-8")
        result = gap_analysis("N03", level=1)
        assert "agent_card" in result["gaps"]

    @pytest.mark.unit
    def test_agent_excludes_agent_card(self, nucleus_dir):
        """agent_card match should not count as 'agent' kind."""
        ac = nucleus_dir / "P02_model" / "agent_card_n03.md"
        ac.write_text("---\nid: ac\nkind: agent_card\n---\n# Card\n",
                       encoding="utf-8")
        result = gap_analysis("N03", level=1)
        # agent_card found, but 'agent' itself should still be a gap
        assert "agent_card" in result["have"]
        assert "agent" in result["gaps"]
