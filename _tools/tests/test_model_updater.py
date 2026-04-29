"""Tests for cex_model_updater.py -- Model staleness detection and update."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_model_updater import (
    FAMILIES,
    ModelFamily,
    _match_family,
    apply_updates,
    build_replacement_map,
    check_staleness,
)


class TestImport:
    def test_module_loads(self):
        assert len(FAMILIES) > 0

    def test_model_family_dataclass(self):
        fam = ModelFamily(
            provider="test", prefix="test-", tier="test",
            api_env="TEST_KEY", discover_url="http://test",
            known_versions=["test-v2", "test-v1"],
        )
        assert fam.provider == "test"
        assert fam.known_versions[0] == "test-v2"


class TestMatchFamily:
    def test_matches_claude_opus(self):
        fam = _match_family("claude-opus-4-6")
        assert fam is not None
        assert fam.provider == "anthropic"

    def test_matches_gemini(self):
        fam = _match_family("gemini-2.5-pro")
        assert fam is not None
        assert fam.provider == "google"

    def test_no_match_ollama(self):
        fam = _match_family("qwen3:14b")
        assert fam is None

    def test_no_match_unknown(self):
        fam = _match_family("totally-unknown-model")
        assert fam is None


class TestBuildReplacementMap:
    def test_builds_map(self):
        rmap = build_replacement_map()
        assert isinstance(rmap, dict)
        # Older versions should map to newer
        for old, new in rmap.items():
            assert old != new

    def test_no_self_replacement(self):
        rmap = build_replacement_map()
        for old, new in rmap.items():
            assert old != new


class TestApplyUpdates:
    def test_no_stale(self, tmp_path, capsys):
        apply_updates([], dry_run=True)
        out = capsys.readouterr().out
        assert "current" in out.lower() or "nothing" in out.lower()

    def test_applies_dry_run(self, tmp_path):
        stale = [{"current": "old-model", "latest": "new-model",
                  "nucleus": "n03", "provider": "test", "tier": "test"}]
        # Need the actual file to exist for apply_updates
        from cex_model_updater import NUCLEUS_MODELS
        if NUCLEUS_MODELS.exists():
            result = apply_updates(stale, dry_run=True)
            assert isinstance(result, int)
