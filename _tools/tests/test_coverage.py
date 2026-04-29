"""Tests for cex_coverage.py -- Artifact coverage by pillar/kind."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_coverage import load_kinds, find_artifacts_for_kind


class TestLoadKinds:
    @pytest.mark.unit
    def test_loads_from_repo(self):
        kinds = load_kinds()
        # Should load from the real repo
        assert isinstance(kinds, dict)

    @pytest.mark.unit
    def test_missing_file_returns_empty(self, tmp_path, monkeypatch):
        import cex_coverage as mod
        monkeypatch.setattr(mod, "KINDS_META", tmp_path / "nonexistent.json")
        result = load_kinds()
        assert result == {}

    @pytest.mark.unit
    def test_valid_structure(self):
        kinds = load_kinds()
        if kinds:
            sample = next(iter(kinds.values()))
            assert "pillar" in sample


class TestFindArtifactsForKind:
    @pytest.mark.unit
    def test_finds_knowledge_cards(self):
        hits = find_artifacts_for_kind("knowledge_card", "kc_{name}")
        # In the real repo, there should be some KC files
        assert isinstance(hits, list)

    @pytest.mark.unit
    def test_nonexistent_kind_returns_empty(self):
        hits = find_artifacts_for_kind("xyzzy_nonexistent_kind_999", "xyzzy_{name}")
        assert hits == []

    @pytest.mark.unit
    def test_skips_runtime_and_archetypes(self):
        hits = find_artifacts_for_kind("knowledge_card", "kc_{name}")
        for h in hits:
            posix = h.as_posix()
            assert ".cex/runtime" not in posix
            assert "/archetypes/" not in posix
