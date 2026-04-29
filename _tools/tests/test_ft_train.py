"""Tests for cex_ft_train.py -- Fine-tune training config (mock actual training)."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_ft_train as ftt


class TestCountPairs:
    def test_existing_file(self, tmp_path):
        f = tmp_path / "ft_n03.jsonl"
        f.write_text("line1\nline2\nline3\n", encoding="utf-8")
        assert ftt.count_pairs(f) == 3

    def test_missing_file(self, tmp_path):
        assert ftt.count_pairs(tmp_path / "nope.jsonl") == 0

    def test_empty_file(self, tmp_path):
        f = tmp_path / "empty.jsonl"
        f.write_text("", encoding="utf-8")
        assert ftt.count_pairs(f) == 0


class TestNucleusConfigs:
    def test_all_nuclei_have_config(self):
        for nuc in ["N01", "N02", "N03", "N04", "N05", "N06", "N07"]:
            assert nuc in ftt.NUCLEUS_CONFIGS
            cfg = ftt.NUCLEUS_CONFIGS[nuc]
            assert "r" in cfg
            assert "lora_alpha" in cfg
            assert "epochs" in cfg
            assert "lr" in cfg
            assert "max_seq_length" in cfg

    def test_n03_higher_rank(self):
        assert ftt.NUCLEUS_CONFIGS["N03"]["r"] >= 32

    def test_lr_positive(self):
        for cfg in ftt.NUCLEUS_CONFIGS.values():
            assert cfg["lr"] > 0


class TestBaseModels:
    def test_gemma4_present(self):
        assert "gemma4:26b" in ftt.BASE_MODELS

    def test_maps_to_hf(self):
        for name, hf_id in ftt.BASE_MODELS.items():
            assert "/" in hf_id, f"{name} should map to a HF model with org/name"


class TestGenerateModelfile:
    def test_creates_file(self, tmp_path, monkeypatch):
        monkeypatch.setattr(ftt, "ADAPTERS_DIR", tmp_path)
        path = ftt.generate_modelfile("N03", "gemma4:26b")
        assert path.exists()
        content = path.read_text(encoding="utf-8")
        assert "FROM gemma4:26b" in content
        assert "N03 Builder" in content
        assert "artifact construction" in content

    def test_nucleus_roles(self):
        for nuc in ["N01", "N02", "N03", "N04", "N05", "N06", "N07"]:
            assert nuc in ftt.NUCLEUS_ROLES
            name, role = ftt.NUCLEUS_ROLES[nuc]
            assert nuc in name
            assert len(role) > 0


class TestShowConfig:
    def test_returns_pair_count(self, tmp_path, monkeypatch):
        monkeypatch.setattr(ftt, "FT_DIR", tmp_path)
        f = tmp_path / "ft_n03.jsonl"
        f.write_text("line1\nline2\n", encoding="utf-8")
        config = ftt.NUCLEUS_CONFIGS["N03"].copy()
        count = ftt.show_config("N03", "gemma4:26b", config)
        assert count == 2


class TestTrainNucleus:
    def test_missing_dataset(self, tmp_path, monkeypatch):
        monkeypatch.setattr(ftt, "FT_DIR", tmp_path)
        config = ftt.NUCLEUS_CONFIGS["N03"].copy()
        result = ftt.train_nucleus("N03", "gemma4:26b", config)
        assert result is False

    def test_too_few_pairs(self, tmp_path, monkeypatch):
        monkeypatch.setattr(ftt, "FT_DIR", tmp_path)
        f = tmp_path / "ft_n03.jsonl"
        f.write_text("line1\nline2\n", encoding="utf-8")
        config = ftt.NUCLEUS_CONFIGS["N03"].copy()
        result = ftt.train_nucleus("N03", "gemma4:26b", config)
        assert result is False
