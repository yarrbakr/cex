"""Tests for cex_discovery.py -- Artifact discovery and improvement engine."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_discovery import discover_opportunities, load_kinds, scan_artifacts


class TestImport:
    def test_module_loads(self):
        assert callable(scan_artifacts)
        assert callable(discover_opportunities)


class TestLoadKinds:
    def test_returns_dict(self):
        kinds = load_kinds()
        assert isinstance(kinds, dict)
        assert len(kinds) > 0


class TestDiscoverOpportunities:
    def test_empty_input(self):
        opps = discover_opportunities([])
        assert opps == []

    def test_detects_missing_table(self):
        artifacts = [
            {"path": "test.md", "kind": "knowledge_card", "quality": "8.0",
             "version": "1.0.0", "lines": 50, "tables": 0,
             "cross_refs": [], "has_see_also": False,
             "has_boundary": True, "has_8": True, "content_hash": 0},
        ]
        opps = discover_opportunities(artifacts)
        assert len(opps) > 0
        actions = opps[0]["actions"]
        assert "add-table" in actions

    def test_detects_cross_pollination(self):
        artifacts = [
            {"path": "test.md", "kind": "agent", "quality": "7.0",
             "version": "1.0.0", "lines": 40, "tables": 2,
             "cross_refs": ["workflow", "prompt_template", "agent_card"],
             "has_see_also": False, "has_boundary": True, "has_8": True,
             "content_hash": 0},
        ]
        opps = discover_opportunities(artifacts)
        assert len(opps) > 0
        all_actions = []
        for o in opps:
            all_actions.extend(o["actions"])
        found = any(a.startswith("wire-crossref") for a in all_actions)
        assert found

    def test_detects_expand(self):
        artifacts = [
            {"path": "small.md", "kind": "agent", "quality": "7.5",
             "version": "1.0.0", "lines": 30, "tables": 1,
             "cross_refs": [], "has_see_also": True,
             "has_boundary": True, "has_8": True, "content_hash": 0},
        ]
        opps = discover_opportunities(artifacts)
        found = any("expand-content" in o["actions"] for o in opps)
        assert found

    def test_sorted_by_score(self):
        artifacts = [
            {"path": "a.md", "kind": "agent", "quality": "7.0",
             "version": "1.0.0", "lines": 20, "tables": 0,
             "cross_refs": ["x", "y", "z"], "has_see_also": False,
             "has_boundary": False, "has_8": False, "content_hash": 0},
            {"path": "b.md", "kind": "agent", "quality": "9.5",
             "version": "1.0.0", "lines": 100, "tables": 5,
             "cross_refs": [], "has_see_also": True,
             "has_boundary": True, "has_8": True, "content_hash": 0},
        ]
        opps = discover_opportunities(artifacts)
        if len(opps) >= 2:
            assert opps[0]["score"] >= opps[1]["score"]
