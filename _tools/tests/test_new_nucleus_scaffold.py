"""Tests for cex_new_nucleus_scaffold.py -- scaffold new community verticals (N08+)."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_new_nucleus_scaffold import (
    NUCLEUS_ID_RE,
    PILLARS,
    SIN_FAMILIES,
    scaffold,
    validate_inputs,
)


# ======================================================================
# Input validation
# ======================================================================


class TestValidateInputs:
    """validate_inputs enforces id, domain, and sin constraints."""

    def test_valid_n08_healthcare(self, tmp_path, monkeypatch):
        monkeypatch.setattr(
            "cex_new_nucleus_scaffold.ROOT", tmp_path
        )
        result = validate_inputs("n08", "healthcare", "Compassion Wrath")
        assert result["errors"] == []
        assert result["nuc_id"] == "n08"
        assert result["domain"] == "healthcare"

    def test_invalid_id_n01(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = validate_inputs("n01", "test", "Test Envy")
        assert any("n08..n99" in e for e in result["errors"])

    def test_invalid_id_n00(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = validate_inputs("n00", "test", "Test Pride")
        assert len(result["errors"]) > 0

    def test_invalid_domain_uppercase(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = validate_inputs("n08", "HealthCare", "Test Wrath")
        assert any("lowercase" in e for e in result["errors"])

    def test_invalid_domain_too_short(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = validate_inputs("n08", "x", "Test Wrath")
        assert any("lowercase" in e for e in result["errors"])

    def test_invalid_sin_empty(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = validate_inputs("n08", "healthcare", "")
        assert any("empty" in e for e in result["errors"])

    def test_invalid_sin_family(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = validate_inputs("n08", "healthcare", "Compassion Happiness")
        assert any("sin must end" in e for e in result["errors"])

    def test_duplicate_sin_blocked(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = validate_inputs("n08", "healthcare", "Analytical Envy")
        assert any("already taken" in e for e in result["errors"])

    def test_duplicate_sin_allowed_with_flag(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = validate_inputs(
            "n08", "healthcare", "Analytical Envy",
            allow_duplicate_sin=True,
        )
        # Should not have the duplicate error
        dup_errors = [e for e in result["errors"] if "already taken" in e]
        assert dup_errors == []

    def test_existing_target_dir_blocked(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        (tmp_path / "N08_healthcare").mkdir()
        result = validate_inputs("n08", "healthcare", "Compassion Wrath")
        assert any("already exists" in e for e in result["errors"])


# ======================================================================
# Nucleus ID regex
# ======================================================================


class TestNucleusIdRegex:
    def test_n08_valid(self):
        assert NUCLEUS_ID_RE.match("n08")

    def test_n09_valid(self):
        assert NUCLEUS_ID_RE.match("n09")

    def test_n10_valid(self):
        assert NUCLEUS_ID_RE.match("n10")

    def test_n99_valid(self):
        assert NUCLEUS_ID_RE.match("n99")

    def test_n07_invalid(self):
        assert NUCLEUS_ID_RE.match("n07") is None

    def test_n00_invalid(self):
        assert NUCLEUS_ID_RE.match("n00") is None


# ======================================================================
# Scaffold preview (dry-run)
# ======================================================================


class TestScaffoldPreview:
    def test_preview_returns_plan(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = scaffold("n08", "healthcare", "Compassion Wrath", apply=False)
        assert result["status"] == "preview"
        assert result["nucleus"] == "n08"
        assert result["domain"] == "healthcare"
        assert result["actions"] > 0
        assert isinstance(result["plan"], list)

    def test_preview_does_not_create_dirs(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        scaffold("n08", "healthcare", "Compassion Wrath", apply=False)
        assert not (tmp_path / "N08_healthcare").exists()

    def test_preview_plan_has_mkdir_actions(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = scaffold("n08", "healthcare", "Compassion Wrath", apply=False)
        mkdir_actions = [a for a in result["plan"] if a["action"] == "mkdir"]
        # 12 pillars + rules + compiled + crews = 15
        assert len(mkdir_actions) >= 14

    def test_preview_plan_has_write_actions(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = scaffold("n08", "healthcare", "Compassion Wrath", apply=False)
        write_actions = [a for a in result["plan"] if a["action"] == "write"]
        # nucleus_def + agent_card + rules + vocab + component_map + 4 boot scripts
        assert len(write_actions) >= 9


# ======================================================================
# Scaffold apply
# ======================================================================


class TestScaffoldApply:
    def test_apply_creates_pillar_dirs(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        (tmp_path / ".cex" / "config").mkdir(parents=True)
        (tmp_path / "boot").mkdir()
        result = scaffold(
            "n08", "healthcare", "Compassion Wrath",
            apply=True,
        )
        assert result["status"] == "applied"
        target = tmp_path / "N08_healthcare"
        assert target.is_dir()
        for code, label in PILLARS:
            assert (target / f"{code}_{label}").is_dir()

    def test_apply_creates_nucleus_def(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        (tmp_path / ".cex" / "config").mkdir(parents=True)
        (tmp_path / "boot").mkdir()
        scaffold("n08", "healthcare", "Compassion Wrath", apply=True)
        nd = tmp_path / "N08_healthcare" / "P02_model" / "nucleus_def_n08.md"
        assert nd.exists()
        content = nd.read_text(encoding="utf-8")
        assert "nucleus_def" in content
        assert "healthcare" in content

    def test_apply_creates_boot_scripts(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        (tmp_path / ".cex" / "config").mkdir(parents=True)
        (tmp_path / "boot").mkdir()
        scaffold("n08", "healthcare", "Compassion Wrath", apply=True)
        assert (tmp_path / "boot" / "n08.ps1").exists()
        assert (tmp_path / "boot" / "n08_codex.ps1").exists()
        assert (tmp_path / "boot" / "n08_gemini.ps1").exists()
        assert (tmp_path / "boot" / "n08_ollama.ps1").exists()

    def test_apply_appends_yaml_config(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        cfg_dir = tmp_path / ".cex" / "config"
        cfg_dir.mkdir(parents=True)
        yaml_file = cfg_dir / "nucleus_models.yaml"
        yaml_file.write_text("# existing config\n", encoding="utf-8")
        (tmp_path / "boot").mkdir()
        scaffold("n08", "healthcare", "Compassion Wrath", apply=True)
        content = yaml_file.read_text(encoding="utf-8")
        assert "n08:" in content
        assert "healthcare" in content.lower()
        # Original content preserved
        assert "# existing config" in content

    def test_validation_error_returns_errors(self, tmp_path, monkeypatch):
        monkeypatch.setattr("cex_new_nucleus_scaffold.ROOT", tmp_path)
        result = scaffold("n01", "bad", "Bad Sin", apply=True)
        assert result["status"] == "error"
        assert len(result["errors"]) > 0


# ======================================================================
# Constants
# ======================================================================


class TestConstants:
    def test_pillars_count(self):
        assert len(PILLARS) == 12

    def test_sin_families_complete(self):
        expected = {"envy", "lust", "pride", "gluttony", "wrath", "greed", "sloth"}
        assert SIN_FAMILIES == expected
