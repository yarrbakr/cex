"""Tests for cex_boot_gen.py -- boot script generation."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_boot_gen


class TestNucleusMeta:
    @pytest.mark.unit
    def test_all_nuclei_have_meta(self):
        for n in ("n01", "n02", "n03", "n04", "n05", "n06", "n07"):
            assert n in cex_boot_gen.NUCLEUS_META

    @pytest.mark.unit
    def test_meta_has_required_keys(self):
        for n, meta in cex_boot_gen.NUCLEUS_META.items():
            assert "title" in meta
            assert "var" in meta
            assert "agent_card" in meta
            assert "prompt" in meta


class TestNucleusColors:
    @pytest.mark.unit
    def test_all_nuclei_have_colors(self):
        for n in ("n01", "n02", "n03", "n04", "n05", "n06", "n07"):
            assert n in cex_boot_gen.NUCLEUS_COLORS
            c = cex_boot_gen.NUCLEUS_COLORS[n]
            assert "bg" in c
            assert "fg" in c
            assert "label" in c


class TestAsciiClean:
    @pytest.mark.unit
    def test_em_dash_replaced(self):
        assert "--" in cex_boot_gen._ascii_clean("hello — world")

    @pytest.mark.unit
    def test_en_dash_replaced(self):
        assert "-" in cex_boot_gen._ascii_clean("a–b")

    @pytest.mark.unit
    def test_empty_string(self):
        assert cex_boot_gen._ascii_clean("") == ""

    @pytest.mark.unit
    def test_none(self):
        assert cex_boot_gen._ascii_clean(None) == ""

    @pytest.mark.unit
    def test_ascii_passthrough(self):
        assert cex_boot_gen._ascii_clean("hello world") == "hello world"


class TestLoadConfig:
    @pytest.mark.unit
    def test_load_from_yaml(self, tmp_path):
        cfg = tmp_path / "nucleus_models.yaml"
        cfg.write_text("n03:\n  model: sonnet\n  cli: claude\n", encoding="utf-8")
        with patch.object(cex_boot_gen, "CONFIG", cfg):
            result = cex_boot_gen.load_config()
        assert "n03" in result
        assert result["n03"]["model"] == "sonnet"

    @pytest.mark.unit
    def test_load_missing_exits(self, tmp_path):
        missing = tmp_path / "nope.yaml"
        with patch.object(cex_boot_gen, "CONFIG", missing), \
             patch.object(cex_boot_gen, "TEMPLATE", tmp_path / "also_nope.yaml"):
            with pytest.raises(SystemExit):
                cex_boot_gen.load_config()


class TestGenerate:
    @pytest.mark.unit
    def test_generate_dry_run(self, tmp_path, capsys):
        config = {"n03": {"model": "sonnet", "cli": "claude", "flags": "--no-chrome"}}
        with patch.object(cex_boot_gen, "BOOT_DIR", tmp_path):
            cex_boot_gen.generate(config, dry_run=True)
        out = capsys.readouterr().out
        assert "Would write" in out

    @pytest.mark.unit
    def test_generate_writes_file(self, tmp_path):
        config = {"n03": {"model": "sonnet", "cli": "claude", "flags": "--no-chrome"}}
        with patch.object(cex_boot_gen, "BOOT_DIR", tmp_path):
            cex_boot_gen.generate(config)
        assert (tmp_path / "n03.ps1").exists()

    @pytest.mark.unit
    def test_generate_skips_unknown(self, tmp_path, capsys):
        config = {"n99": {"model": "x"}}
        with patch.object(cex_boot_gen, "BOOT_DIR", tmp_path):
            cex_boot_gen.generate(config)
        out = capsys.readouterr().out
        assert "SKIP" in out


class TestShowTable:
    @pytest.mark.unit
    def test_show_table_prints(self, capsys):
        config = {"n07": {"cli": "claude", "model": "opus"}}
        cex_boot_gen.show_table(config)
        out = capsys.readouterr().out
        assert "N07" in out
