"""Tests for cex_merge_pillars.py -- pillar directory merge."""

import os
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_merge_pillars


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert hasattr(cex_merge_pillars, "merge")
        assert hasattr(cex_merge_pillars, "verify")
        assert hasattr(cex_merge_pillars, "PILLARS")


class TestPillarsConfig:
    @pytest.mark.unit
    def test_has_12_entries(self):
        assert len(cex_merge_pillars.PILLARS) == 12

    @pytest.mark.unit
    def test_all_map_to_n00(self):
        for src, dst in cex_merge_pillars.PILLARS:
            assert dst.startswith("N00_genesis/P")


class TestRun:
    @pytest.mark.unit
    def test_dry_run_prints(self, capsys):
        with patch.object(cex_merge_pillars, "REPO_ROOT", "/fake"):
            cex_merge_pillars.run(["echo", "test"], dry=True)
        out = capsys.readouterr().out
        assert "[DRY]" in out


class TestMerge:
    @pytest.mark.unit
    def test_skip_missing_src(self, tmp_path, capsys):
        with patch.object(cex_merge_pillars, "REPO_ROOT", str(tmp_path)):
            cex_merge_pillars.merge(dry=True)
        out = capsys.readouterr().out
        assert "SKIP" in out or "not found" in out

    @pytest.mark.unit
    def test_conflict_detection(self, tmp_path, capsys):
        src = tmp_path / "P01_knowledge"
        dst = tmp_path / "N00_genesis" / "P01_knowledge"
        src.mkdir()
        dst.mkdir(parents=True)
        # Create same file in both
        (src / "kc_test.md").write_text("source", encoding="utf-8")
        (dst / "kc_test.md").write_text("dest", encoding="utf-8")
        pillars_override = [("P01_knowledge", "N00_genesis/P01_knowledge")]
        with patch.object(cex_merge_pillars, "REPO_ROOT", str(tmp_path)), \
             patch.object(cex_merge_pillars, "PILLARS", pillars_override):
            cex_merge_pillars.merge(dry=True)
        out = capsys.readouterr().out
        assert "CONFLICT" in out
