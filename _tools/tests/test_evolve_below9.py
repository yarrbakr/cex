"""Tests for cex_evolve_below9.py -- targets already-scored artifacts below 9.0."""

import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_evolve_below9 import find_below9, SKIP_DIRS


# ======================================================================
# Constants
# ======================================================================

class TestConstants:
    def test_skip_dirs_has_git(self):
        assert '.git' in SKIP_DIRS

    def test_skip_dirs_has_compiled(self):
        assert 'compiled' in SKIP_DIRS

    def test_skip_dirs_is_set(self):
        assert isinstance(SKIP_DIRS, set)


# ======================================================================
# find_below9
# ======================================================================

class TestFindBelow9:
    def test_finds_low_quality(self, tmp_path, monkeypatch):
        import cex_evolve_below9
        monkeypatch.setattr(cex_evolve_below9, "CEX_ROOT", tmp_path)

        # Create a low-quality artifact
        md = tmp_path / "test.md"
        md.write_text("---\nquality: 7.5\nkind: agent\n---\n# Test",
                       encoding="utf-8")

        results = find_below9(9.0)
        found_paths = [str(p) for _, p in results]
        assert any("test.md" in fp for fp in found_paths)

    def test_ignores_above_target(self, tmp_path, monkeypatch):
        import cex_evolve_below9
        monkeypatch.setattr(cex_evolve_below9, "CEX_ROOT", tmp_path)

        md = tmp_path / "good.md"
        md.write_text("---\nquality: 9.5\n---\n# Good", encoding="utf-8")

        results = find_below9(9.0)
        found_paths = [str(p) for _, p in results]
        assert not any("good.md" in fp for fp in found_paths)

    def test_ignores_null_quality(self, tmp_path, monkeypatch):
        import cex_evolve_below9
        monkeypatch.setattr(cex_evolve_below9, "CEX_ROOT", tmp_path)

        md = tmp_path / "unscored.md"
        md.write_text("---\nquality: null\n---\n# Unscored", encoding="utf-8")

        results = find_below9(9.0)
        found_paths = [str(p) for _, p in results]
        assert not any("unscored.md" in fp for fp in found_paths)

    def test_sorted_lowest_first(self, tmp_path, monkeypatch):
        import cex_evolve_below9
        monkeypatch.setattr(cex_evolve_below9, "CEX_ROOT", tmp_path)

        (tmp_path / "high.md").write_text(
            "---\nquality: 8.5\n---\n# High", encoding="utf-8")
        (tmp_path / "low.md").write_text(
            "---\nquality: 6.0\n---\n# Low", encoding="utf-8")

        results = find_below9(9.0)
        if len(results) >= 2:
            assert results[0][0] <= results[1][0]

    def test_empty_dir(self, tmp_path, monkeypatch):
        import cex_evolve_below9
        monkeypatch.setattr(cex_evolve_below9, "CEX_ROOT", tmp_path)
        results = find_below9(9.0)
        assert results == []
