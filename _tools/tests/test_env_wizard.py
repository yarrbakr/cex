"""Tests for cex_env_wizard.py -- API key setup wizard."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_env_wizard


class TestIsSecret:
    @pytest.mark.unit
    def test_api_key(self):
        assert cex_env_wizard.is_secret("ANTHROPIC_API_KEY") is True

    @pytest.mark.unit
    def test_token(self):
        assert cex_env_wizard.is_secret("GITHUB_PAT_TOKEN") is True

    @pytest.mark.unit
    def test_non_secret(self):
        assert cex_env_wizard.is_secret("DATABASE_URL") is False


class TestMaskValue:
    @pytest.mark.unit
    def test_empty(self):
        assert cex_env_wizard.mask_value("") == "(empty)"

    @pytest.mark.unit
    def test_short(self):
        assert cex_env_wizard.mask_value("abc") == "***"

    @pytest.mark.unit
    def test_long(self):
        masked = cex_env_wizard.mask_value("sk-1234567890abcdef")
        assert masked.startswith("sk-1")
        assert masked.endswith("cdef")
        assert "*" in masked


class TestParseEnvExample:
    @pytest.mark.unit
    def test_parses_keys(self, tmp_path, monkeypatch):
        env_example = tmp_path / ".env.example"
        env_example.write_text(
            "# Section\nANTHROPIC_API_KEY=\n# Another\nDATABASE_URL=\n",
            encoding="utf-8",
        )
        monkeypatch.setattr(cex_env_wizard, "ENV_EXAMPLE", env_example)
        result = cex_env_wizard.parse_env_example()
        assert "ANTHROPIC_API_KEY" in result
        assert "DATABASE_URL" in result

    @pytest.mark.unit
    def test_missing_file(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_env_wizard, "ENV_EXAMPLE", tmp_path / "nope")
        assert cex_env_wizard.parse_env_example() == {}


class TestLoadCurrentEnv:
    @pytest.mark.unit
    def test_loads_existing(self, tmp_path, monkeypatch):
        env_file = tmp_path / ".env"
        env_file.write_text("KEY1=val1\nKEY2=val2\n", encoding="utf-8")
        monkeypatch.setattr(cex_env_wizard, "ENV_FILE", env_file)
        result = cex_env_wizard.load_current_env()
        assert result["KEY1"] == "val1"
        assert result["KEY2"] == "val2"

    @pytest.mark.unit
    def test_missing_file(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_env_wizard, "ENV_FILE", tmp_path / "missing")
        assert cex_env_wizard.load_current_env() == {}

    @pytest.mark.unit
    def test_skips_comments(self, tmp_path, monkeypatch):
        env_file = tmp_path / ".env"
        env_file.write_text("# comment\nKEY=val\n", encoding="utf-8")
        monkeypatch.setattr(cex_env_wizard, "ENV_FILE", env_file)
        result = cex_env_wizard.load_current_env()
        assert len(result) == 1


class TestSaveEnv:
    @pytest.mark.unit
    def test_writes_new_keys(self, tmp_path, monkeypatch):
        env_file = tmp_path / ".env"
        monkeypatch.setattr(cex_env_wizard, "ENV_FILE", env_file)
        count = cex_env_wizard.save_env({}, {"A": "1", "B": "2"})
        assert count == 2
        content = env_file.read_text(encoding="utf-8")
        assert "A=1" in content
        assert "B=2" in content

    @pytest.mark.unit
    def test_merge_preserves_existing(self, tmp_path, monkeypatch):
        env_file = tmp_path / ".env"
        monkeypatch.setattr(cex_env_wizard, "ENV_FILE", env_file)
        cex_env_wizard.save_env({"OLD": "keep"}, {"NEW": "add"})
        content = env_file.read_text(encoding="utf-8")
        assert "OLD=keep" in content
        assert "NEW=add" in content


class TestNucleusGroups:
    @pytest.mark.unit
    def test_all_nuclei_covered(self):
        for n in ["n01", "n02", "n03", "n04", "n05", "n06", "n07"]:
            assert n in cex_env_wizard.NUCLEUS_GROUPS
            # Every nucleus needs at least group 0 (critical)
            assert 0 in cex_env_wizard.NUCLEUS_GROUPS[n]
