"""Tests for cex_stats.py -- Auto-count repo stats."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_stats


class TestImport:
    @pytest.mark.unit
    def test_import(self):
        assert hasattr(cex_stats, "collect")
        assert hasattr(cex_stats, "count_builders")
        assert hasattr(cex_stats, "count_kinds")


class TestCountKinds:
    @pytest.mark.unit
    def test_reads_kinds_meta(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_stats, "ROOT", tmp_path)
        cex_dir = tmp_path / ".cex"
        cex_dir.mkdir()
        meta = {"kind_a": {}, "kind_b": {}, "kind_c": {}}
        (cex_dir / "kinds_meta.json").write_text(json.dumps(meta), encoding="utf-8")
        assert cex_stats.count_kinds() == 3

    @pytest.mark.unit
    def test_missing_file(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_stats, "ROOT", tmp_path)
        assert cex_stats.count_kinds() == 0


class TestCountTools:
    @pytest.mark.unit
    def test_counts_cex_py(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_stats, "ROOT", tmp_path)
        tools_dir = tmp_path / "_tools"
        tools_dir.mkdir()
        (tools_dir / "cex_alpha.py").write_text("pass", encoding="utf-8")
        (tools_dir / "cex_beta.py").write_text("pass", encoding="utf-8")
        (tools_dir / "helper.py").write_text("pass", encoding="utf-8")
        assert cex_stats.count_tools() == 2


class TestCountBuilders:
    @pytest.mark.unit
    def test_counts_builder_dirs(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_stats, "ROOT", tmp_path)
        builders = tmp_path / "archetypes" / "builders"
        (builders / "agent-builder").mkdir(parents=True)
        (builders / "kc-builder").mkdir()
        (builders / "_shared").mkdir()  # should not count
        (builders / "utils").mkdir()  # no -builder suffix, should not count
        assert cex_stats.count_builders() == 2


class TestCountNuclei:
    @pytest.mark.unit
    def test_counts_nucleus_dirs(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_stats, "ROOT", tmp_path)
        (tmp_path / "N01_intelligence").mkdir()
        (tmp_path / "N02_marketing").mkdir()
        (tmp_path / "P01_knowledge").mkdir()  # not a nucleus
        assert cex_stats.count_nuclei() == 2


class TestCollect:
    @pytest.mark.unit
    def test_returns_dict(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_stats, "ROOT", tmp_path)
        # Create minimal structure
        (tmp_path / ".cex").mkdir()
        (tmp_path / "_tools").mkdir()
        (tmp_path / "archetypes" / "builders").mkdir(parents=True)
        (tmp_path / "N00_genesis" / "P01_knowledge").mkdir(parents=True)
        (tmp_path / ".claude" / "agents").mkdir(parents=True)

        stats = cex_stats.collect()
        expected_keys = {"builders", "isos", "kinds", "knowledge_cards",
                         "sub_agents", "cli_tools", "pillars", "nuclei"}
        assert expected_keys.issubset(set(stats.keys()))
        for v in stats.values():
            assert isinstance(v, int)
