"""Tests for cex_kind_deps.py -- Kind dependency graph builder."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_kind_deps import (
    KNOWN_DEPS,
    _build_graph,
    _chain_len,
    _load_kinds,
    _scan_kc_for_refs,
)


class TestImport:
    def test_module_loads(self):
        assert callable(_load_kinds)
        assert callable(_build_graph)
        assert len(KNOWN_DEPS) > 0


class TestKnownDeps:
    def test_agent_has_deps(self):
        assert "agent" in KNOWN_DEPS
        assert "system_prompt" in KNOWN_DEPS["agent"]

    def test_crew_template_has_deps(self):
        assert "crew_template" in KNOWN_DEPS
        assert "role_assignment" in KNOWN_DEPS["crew_template"]


class TestBuildGraph:
    def test_builds_with_minimal_kinds(self):
        kinds = {
            "agent": {"pillar": "P02"},
            "system_prompt": {"pillar": "P03"},
            "boot_config": {"pillar": "P02"},
            "agent_card": {"pillar": "P08"},
        }
        graph = _build_graph(kinds)
        assert isinstance(graph, dict)
        assert "agent" in graph
        # agent depends on system_prompt, boot_config, agent_card
        assert "system_prompt" in graph["agent"]

    def test_respects_existing_depends_on(self):
        kinds = {
            "agent": {"pillar": "P02", "depends_on": ["boot_config"]},
            "boot_config": {"pillar": "P02"},
            "system_prompt": {"pillar": "P03"},
        }
        graph = _build_graph(kinds)
        # Should use meta's depends_on, not KNOWN_DEPS
        assert graph["agent"] == ["boot_config"]


class TestChainLen:
    def test_zero_for_leaf(self):
        graph = {"a": []}
        assert _chain_len("a", graph, set()) == 0

    def test_simple_chain(self):
        graph = {"a": ["b"], "b": ["c"], "c": []}
        assert _chain_len("a", graph, set()) == 2

    def test_handles_cycles(self):
        graph = {"a": ["b"], "b": ["a"]}
        # Should not infinite loop
        result = _chain_len("a", graph, set())
        assert result >= 0


class TestScanKcForRefs:
    def test_nonexistent_kind(self):
        refs = _scan_kc_for_refs("nonexistent_kind_xyz", {"agent", "workflow"})
        assert refs == []
