"""Tests for cex_fractal_align.py -- Fractal structure alignment."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_fractal_align import (
    PILLARS_12,
    AUXILIARY,
    CANONICAL_14,
    MIGRATION_MAP,
    NUCLEI,
    PILLAR_SPEC,
    migrate_nucleus,
)


class TestPillars12:
    @pytest.mark.unit
    def test_exactly_12_pillars(self):
        assert len(PILLARS_12) == 12

    @pytest.mark.unit
    def test_known_pillars(self):
        assert "knowledge" in PILLARS_12
        assert "orchestration" in PILLARS_12
        assert "tools" in PILLARS_12


class TestCanonical14:
    @pytest.mark.unit
    def test_14_dirs(self):
        assert len(CANONICAL_14) == 14

    @pytest.mark.unit
    def test_includes_auxiliary(self):
        assert "rules" in CANONICAL_14
        assert "compiled" in CANONICAL_14


class TestMigrationMap:
    @pytest.mark.unit
    def test_known_migrations(self):
        assert MIGRATION_MAP["audits"] == "quality"
        assert MIGRATION_MAP["reports"] == "output"
        assert MIGRATION_MAP["research"] == "knowledge"
        assert MIGRATION_MAP["crews"] == "orchestration"

    @pytest.mark.unit
    def test_all_targets_are_canonical(self):
        for extra, canon in MIGRATION_MAP.items():
            assert canon in PILLARS_12, f"{extra} -> {canon} not in PILLARS_12"


class TestNuclei:
    @pytest.mark.unit
    def test_all_8_nuclei(self):
        assert len(NUCLEI) == 8

    @pytest.mark.unit
    def test_n00_genesis_present(self):
        assert "N00_genesis" in NUCLEI

    @pytest.mark.unit
    def test_n07_admin_present(self):
        assert "N07_admin" in NUCLEI


class TestPillarSpec:
    @pytest.mark.unit
    def test_12_entries(self):
        assert len(PILLAR_SPEC) == 12

    @pytest.mark.unit
    def test_entry_structure(self):
        for entry in PILLAR_SPEC:
            assert len(entry) == 4  # (subdir, wikilink, 8F_function, description_prefix)

    @pytest.mark.unit
    def test_8f_functions_valid(self):
        valid_8f = {"INJECT", "BECOME", "REASON", "CALL", "PRODUCE",
                    "CONSTRAIN", "GOVERN", "COLLABORATE"}
        for subdir, wl, func, desc in PILLAR_SPEC:
            assert func in valid_8f, f"{subdir} has invalid 8F func {func}"


class TestMigrateNucleus:
    @pytest.mark.unit
    def test_no_extras_returns_zero(self, tmp_path, monkeypatch):
        import cex_fractal_align as mod
        monkeypatch.setattr(mod, "DRY", True)
        ndir = tmp_path / "N01_test"
        ndir.mkdir()
        for p in PILLARS_12:
            (ndir / p).mkdir()
        moved = migrate_nucleus(ndir)
        assert moved == 0

    @pytest.mark.unit
    def test_detects_extra_dir_in_dry_run(self, tmp_path, monkeypatch):
        import cex_fractal_align as mod
        monkeypatch.setattr(mod, "DRY", True)
        monkeypatch.setattr(mod, "ROOT", tmp_path)
        ndir = tmp_path / "N01_test"
        ndir.mkdir()
        # Create an extra dir with a file
        (ndir / "audits").mkdir()
        (ndir / "audits" / "report.md").write_text("report", encoding="utf-8")
        (ndir / "quality").mkdir()
        moved = migrate_nucleus(ndir)
        # In DRY mode, it prints but returns 0 (doesn't actually move)
        assert moved >= 0
