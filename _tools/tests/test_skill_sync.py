"""Tests for cex_skill_sync.py -- Sync skills across runtimes."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_skill_sync


class TestListSkills:
    @pytest.mark.unit
    def test_nonexistent_dir(self):
        result = cex_skill_sync._list_skills(Path("/nonexistent/dir"))
        assert result == set()

    @pytest.mark.unit
    def test_finds_md_files(self, tmp_path):
        (tmp_path / "skill_a.md").write_text("a", encoding="utf-8")
        (tmp_path / "skill_b.md").write_text("b", encoding="utf-8")
        (tmp_path / "not_md.txt").write_text("c", encoding="utf-8")
        result = cex_skill_sync._list_skills(tmp_path)
        assert result == {"skill_a.md", "skill_b.md"}


class TestStatus:
    @pytest.mark.unit
    def test_no_drift(self, tmp_path, monkeypatch):
        claude_dir = tmp_path / "claude_skills"
        cex_dir = tmp_path / "cex_skills"
        claude_dir.mkdir()
        cex_dir.mkdir()
        (claude_dir / "s1.md").write_text("same", encoding="utf-8")
        (cex_dir / "s1.md").write_text("same", encoding="utf-8")
        monkeypatch.setattr(cex_skill_sync, "CLAUDE_SKILLS", claude_dir)
        monkeypatch.setattr(cex_skill_sync, "CEX_SKILLS", cex_dir)
        monkeypatch.setattr(cex_skill_sync, "ROOT", tmp_path)
        rc = cex_skill_sync.status()
        assert rc == 0

    @pytest.mark.unit
    def test_drift_detected(self, tmp_path, monkeypatch):
        claude_dir = tmp_path / "claude_skills"
        cex_dir = tmp_path / "cex_skills"
        claude_dir.mkdir()
        cex_dir.mkdir()
        (claude_dir / "s1.md").write_text("version_a", encoding="utf-8")
        (cex_dir / "s1.md").write_text("version_b", encoding="utf-8")
        monkeypatch.setattr(cex_skill_sync, "CLAUDE_SKILLS", claude_dir)
        monkeypatch.setattr(cex_skill_sync, "CEX_SKILLS", cex_dir)
        monkeypatch.setattr(cex_skill_sync, "ROOT", tmp_path)
        rc = cex_skill_sync.status()
        assert rc == 1


class TestApply:
    @pytest.mark.unit
    def test_mirror_creates_missing(self, tmp_path, monkeypatch):
        claude_dir = tmp_path / "claude_skills"
        cex_dir = tmp_path / "cex_skills"
        claude_dir.mkdir()
        (claude_dir / "new_skill.md").write_text("content", encoding="utf-8")
        monkeypatch.setattr(cex_skill_sync, "CLAUDE_SKILLS", claude_dir)
        monkeypatch.setattr(cex_skill_sync, "CEX_SKILLS", cex_dir)
        monkeypatch.setattr(cex_skill_sync, "ROOT", tmp_path)
        rc = cex_skill_sync.apply()
        assert rc == 0
        assert (cex_dir / "new_skill.md").exists()
        assert (cex_dir / "new_skill.md").read_text(encoding="utf-8") == "content"

    @pytest.mark.unit
    def test_dry_run_does_not_write(self, tmp_path, monkeypatch):
        claude_dir = tmp_path / "claude_skills"
        cex_dir = tmp_path / "cex_skills"
        claude_dir.mkdir()
        cex_dir.mkdir()
        (claude_dir / "s.md").write_text("new", encoding="utf-8")
        monkeypatch.setattr(cex_skill_sync, "CLAUDE_SKILLS", claude_dir)
        monkeypatch.setattr(cex_skill_sync, "CEX_SKILLS", cex_dir)
        monkeypatch.setattr(cex_skill_sync, "ROOT", tmp_path)
        rc = cex_skill_sync.apply(dry_run=True)
        assert rc == 0
        assert not (cex_dir / "s.md").exists()

    @pytest.mark.unit
    def test_removes_orphans(self, tmp_path, monkeypatch):
        claude_dir = tmp_path / "claude_skills"
        cex_dir = tmp_path / "cex_skills"
        claude_dir.mkdir()
        cex_dir.mkdir()
        (cex_dir / "orphan.md").write_text("old", encoding="utf-8")
        monkeypatch.setattr(cex_skill_sync, "CLAUDE_SKILLS", claude_dir)
        monkeypatch.setattr(cex_skill_sync, "CEX_SKILLS", cex_dir)
        monkeypatch.setattr(cex_skill_sync, "ROOT", tmp_path)
        rc = cex_skill_sync.apply()
        assert rc == 0
        assert not (cex_dir / "orphan.md").exists()

    @pytest.mark.unit
    def test_missing_source(self, tmp_path, monkeypatch):
        monkeypatch.setattr(cex_skill_sync, "CLAUDE_SKILLS", tmp_path / "missing")
        rc = cex_skill_sync.apply()
        assert rc == 2
