"""Tests for cex_hook_compiler.py -- hook artifact compilation."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_hook_compiler import (
    EVENT_MAP,
    _parse_frontmatter,
    find_hook_artifacts,
    hook_to_settings_entry,
    merge_into_settings,
)


# =============================================================================
# Fixtures
# =============================================================================

VALID_HOOK_MD = """\
---
id: hook_pre_commit
kind: hook
trigger_event: post_tool_use
script_path: _tools/cex_hooks.py
timeout: 15000
conditions:
  - Write
blocking: true
---

# Pre-commit Hook

Validates artifacts on Write.
"""

HOOK_NO_TRIGGER = """\
---
id: hook_broken
kind: hook
script_path: _tools/something.py
---

# Missing trigger_event
"""

NOT_A_HOOK = """\
---
id: kc_test
kind: knowledge_card
pillar: P01
---

# Not a hook
"""


@pytest.fixture
def hook_dir(tmp_path):
    """Directory with hook artifacts."""
    d = tmp_path / "P04_tools"
    d.mkdir()
    (d / "p04_hook_precommit.md").write_text(VALID_HOOK_MD, encoding="utf-8")
    return d


# =============================================================================
# _parse_frontmatter
# =============================================================================


class TestParseFrontmatter:
    @pytest.mark.unit
    def test_valid(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text(VALID_HOOK_MD, encoding="utf-8")
        fm = _parse_frontmatter(f)
        assert fm is not None
        assert fm["kind"] == "hook"
        assert fm["trigger_event"] == "post_tool_use"

    @pytest.mark.unit
    def test_no_frontmatter(self, tmp_path):
        f = tmp_path / "bare.md"
        f.write_text("# No frontmatter\n", encoding="utf-8")
        assert _parse_frontmatter(f) is None

    @pytest.mark.unit
    def test_missing_file(self, tmp_path):
        assert _parse_frontmatter(tmp_path / "ghost.md") is None


# =============================================================================
# hook_to_settings_entry
# =============================================================================


class TestHookToSettingsEntry:
    @pytest.mark.unit
    def test_valid_hook(self):
        fm = {
            "trigger_event": "post_tool_use",
            "script_path": "_tools/cex_hooks.py",
            "timeout": 15000,
            "conditions": ["Write"],
            "id": "hook_test",
        }
        entry = hook_to_settings_entry(fm, source="test.md")
        assert entry is not None
        assert entry["event"] == "PostToolUse"
        assert entry["entry"]["matcher"] == "Write"
        assert entry["entry"]["hooks"][0]["timeout"] == 15

    @pytest.mark.unit
    def test_missing_trigger(self):
        fm = {"script_path": "_tools/something.py"}
        assert hook_to_settings_entry(fm, source="t.md") is None

    @pytest.mark.unit
    def test_missing_script(self):
        fm = {"trigger_event": "session_start"}
        assert hook_to_settings_entry(fm, source="t.md") is None

    @pytest.mark.unit
    def test_timeout_seconds(self):
        """When timeout < 1000, treat as seconds."""
        fm = {
            "trigger_event": "session_start",
            "script_path": "run.py",
            "timeout": 30,
            "id": "t",
        }
        entry = hook_to_settings_entry(fm, source="t.md")
        assert entry["entry"]["hooks"][0]["timeout"] == 30

    @pytest.mark.unit
    def test_auto_python_prefix(self):
        fm = {
            "trigger_event": "session_end",
            "script_path": "check.py",
            "id": "t",
        }
        entry = hook_to_settings_entry(fm, source="t.md")
        assert entry["entry"]["hooks"][0]["command"].startswith("python ")


# =============================================================================
# merge_into_settings
# =============================================================================


class TestMergeIntoSettings:
    @pytest.mark.unit
    def test_adds_new_entry(self):
        settings = {"hooks": {}}
        entry = {"hooks": [{"command": "python test.py"}]}
        added = merge_into_settings(settings, "PostToolUse", entry)
        assert added is True
        assert len(settings["hooks"]["PostToolUse"]) == 1

    @pytest.mark.unit
    def test_rejects_duplicate(self):
        settings = {"hooks": {"PostToolUse": [
            {"hooks": [{"command": "python test.py"}]}
        ]}}
        entry = {"hooks": [{"command": "python test.py"}]}
        added = merge_into_settings(settings, "PostToolUse", entry)
        assert added is False


# =============================================================================
# EVENT_MAP
# =============================================================================


class TestEventMap:
    @pytest.mark.unit
    def test_known_events(self):
        assert EVENT_MAP["post_tool_use"] == "PostToolUse"
        assert EVENT_MAP["session_start"] == "SessionStart"
        assert len(EVENT_MAP) >= 8
