"""Tests for cex_hooks_native.py -- native hook event handlers."""

import json
import os
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_hooks_native


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert hasattr(cex_hooks_native, "EVENTS")

    @pytest.mark.unit
    def test_events_registered(self):
        expected = {"pre-tool-use", "post-tool-use", "post-compact",
                    "session-start", "stop"}
        assert set(cex_hooks_native.EVENTS.keys()) == expected


class TestHasFrontmatter:
    @pytest.mark.unit
    def test_with_frontmatter(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("---\nid: x\n---\nbody", encoding="utf-8")
        assert cex_hooks_native._has_frontmatter(f) is True

    @pytest.mark.unit
    def test_without_frontmatter(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("# Just markdown\nNo frontmatter.", encoding="utf-8")
        assert cex_hooks_native._has_frontmatter(f) is False

    @pytest.mark.unit
    def test_nonexistent_file(self, tmp_path):
        assert cex_hooks_native._has_frontmatter(tmp_path / "nope.md") is False


class TestExtractKind:
    @pytest.mark.unit
    def test_extract(self):
        head = "---\nid: test\nkind: knowledge_card\npillar: P01\n---"
        assert cex_hooks_native._extract_kind(head) == "knowledge_card"

    @pytest.mark.unit
    def test_missing_kind(self):
        assert cex_hooks_native._extract_kind("---\nid: x\n---") == "unknown"


class TestToolExists:
    @pytest.mark.unit
    def test_existing_tool(self):
        assert cex_hooks_native._tool_exists("cex_hooks_native.py") is True

    @pytest.mark.unit
    def test_nonexistent_tool(self):
        assert cex_hooks_native._tool_exists("nonexistent_tool.py") is False


class TestTrack8fMarkers:
    @pytest.mark.unit
    def test_tracks_markers(self, tmp_path):
        with patch.object(cex_hooks_native, "_8F_STATE_DIR", tmp_path):
            text = "=== F1 CONSTRAIN ===\n=== F6 PRODUCE ==="
            cex_hooks_native._track_8f_markers(text, "test_session")
            sf = tmp_path / "test_session.json"
            assert sf.exists()
            data = json.loads(sf.read_text(encoding="utf-8"))
            assert data["stages"]["F1"] == 1
            assert data["stages"]["F6"] == 1

    @pytest.mark.unit
    def test_no_markers(self, tmp_path):
        with patch.object(cex_hooks_native, "_8F_STATE_DIR", tmp_path):
            cex_hooks_native._track_8f_markers("no markers here", "test")
            assert not (tmp_path / "test.json").exists()


class TestMain:
    @pytest.mark.unit
    def test_no_args_returns_zero(self):
        rc = cex_hooks_native.main(["prog"])
        assert rc == 0

    @pytest.mark.unit
    def test_unknown_event(self):
        rc = cex_hooks_native.main(["prog", "unknown-event"])
        assert rc == 0


class TestRotateHookLog:
    @pytest.mark.unit
    def test_rotation(self, tmp_path):
        log = tmp_path / "hook_log.jsonl"
        lines = [json.dumps({"i": i}) for i in range(500)]
        log.write_text("\n".join(lines), encoding="utf-8")
        with patch.object(cex_hooks_native, "HOOK_LOG", log):
            cex_hooks_native._rotate_hook_log(max_bytes=100, keep_lines=10)
        result_lines = log.read_text(encoding="utf-8").strip().splitlines()
        assert len(result_lines) == 10
