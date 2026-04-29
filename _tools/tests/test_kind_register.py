"""Tests for cex_kind_register.py -- Kind registration into taxonomy."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_kind_register import VALID_FNS, VALID_PILLARS, load_json, reg_meta, save_json


class TestImport:
    def test_module_loads(self):
        assert callable(reg_meta)
        assert callable(load_json)
        assert len(VALID_PILLARS) == 12
        assert "PRODUCE" in VALID_FNS


class TestValidConstants:
    def test_pillars(self):
        assert "P01" in VALID_PILLARS
        assert "P12" in VALID_PILLARS
        assert len(VALID_PILLARS) == 12

    def test_functions(self):
        assert "BECOME" in VALID_FNS
        assert "GOVERN" in VALID_FNS


class TestJsonIO:
    def test_load_and_save(self, tmp_path):
        f = tmp_path / "test.json"
        data = {"alpha": {"pillar": "P01"}, "beta": {"pillar": "P02"}}
        save_json(f, data)
        loaded = load_json(f)
        assert "alpha" in loaded
        assert "beta" in loaded

    def test_sorted_keys(self, tmp_path):
        f = tmp_path / "sorted.json"
        data = {"zzz": 1, "aaa": 2}
        save_json(f, data)
        text = f.read_text(encoding="utf-8")
        assert text.index("aaa") < text.index("zzz")


class TestRegMeta:
    def test_adds_new_kind(self, tmp_path, capsys):
        meta_file = tmp_path / "kinds_meta.json"
        meta_file.write_text('{"existing": {"pillar": "P01"}}', encoding="utf-8")
        with patch("cex_kind_register.KINDS_META", meta_file):
            result = reg_meta("new_kind", "P03", "PRODUCE", "A test kind", 4096, "test boundary", dry=False)
        assert result is True
        data = json.loads(meta_file.read_text(encoding="utf-8"))
        assert "new_kind" in data

    def test_skips_existing(self, tmp_path, capsys):
        meta_file = tmp_path / "kinds_meta.json"
        meta_file.write_text('{"existing_kind": {"pillar": "P01"}}', encoding="utf-8")
        with patch("cex_kind_register.KINDS_META", meta_file):
            result = reg_meta("existing_kind", "P03", "PRODUCE", "desc", 4096, "b", dry=False)
        assert result is False

    def test_dry_run(self, tmp_path, capsys):
        meta_file = tmp_path / "kinds_meta.json"
        meta_file.write_text('{}', encoding="utf-8")
        with patch("cex_kind_register.KINDS_META", meta_file):
            result = reg_meta("dry_kind", "P01", "INJECT", "desc", 4096, "b", dry=True)
        assert result is True
        data = json.loads(meta_file.read_text(encoding="utf-8"))
        assert "dry_kind" not in data
