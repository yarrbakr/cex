"""Tests for cex_handoff_composer.py -- auto-select builders/KCs for dispatch."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_handoff_composer import (
    KindContext,
    ComposedHandoff,
    compose_handoff,
    discover_kinds,
    resolve_kind_context,
    _normalize,
    _tokenize,
)


# ======================================================================
# Text normalization
# ======================================================================

class TestNormalize:
    def test_lowercase(self):
        assert _normalize("HELLO") == "hello"

    def test_accent_removal(self):
        assert "a" in _normalize("á")
        assert "c" in _normalize("ç")

    def test_underscore_to_space(self):
        assert "knowledge card" == _normalize("knowledge_card")

    def test_hyphen_to_space(self):
        assert "agent card" == _normalize("agent-card")


class TestTokenize:
    def test_removes_stop_words(self):
        tokens = _tokenize("create a new agent for the system")
        assert "a" not in tokens
        assert "the" not in tokens
        assert "create" not in tokens
        assert "agent" in tokens
        assert "system" in tokens

    def test_short_words_filtered(self):
        tokens = _tokenize("I am a b c long")
        assert "b" not in tokens
        assert "long" in tokens


# ======================================================================
# discover_kinds
# ======================================================================

class TestDiscoverKinds:
    def test_exact_kind_match(self):
        meta = {
            "agent": {"pillar": "P02", "description": "Agent definition"},
            "workflow": {"pillar": "P12", "description": "Workflow definition"},
        }
        kinds = discover_kinds("build an agent", meta)
        assert "agent" in kinds

    def test_description_overlap(self):
        meta = {
            "knowledge_card": {
                "pillar": "P01",
                "description": "Typed knowledge unit for storing domain facts",
                "boundary": "context",
            },
        }
        kinds = discover_kinds("store domain facts as knowledge", meta)
        assert "knowledge_card" in kinds

    def test_empty_meta(self):
        assert discover_kinds("build something", {}) == []

    def test_top_n_limit(self):
        meta = {f"kind_{i}": {"pillar": "P01", "description": f"kind {i}"}
                for i in range(20)}
        kinds = discover_kinds("kind", meta, top_n=3)
        assert len(kinds) <= 3


# ======================================================================
# KindContext
# ======================================================================

class TestKindContext:
    def test_to_dict(self):
        ctx = KindContext(kind="agent", pillar="P02", description="test")
        d = ctx.to_dict()
        assert d["kind"] == "agent"
        assert d["pillar"] == "P02"
        assert d["iso_count"] == 0

    def test_defaults(self):
        ctx = KindContext(kind="x")
        assert ctx.builder_dir is None
        assert ctx.kc_path is None
        assert ctx.example_paths == []
        assert ctx.iso_paths == []


# ======================================================================
# compose_handoff
# ======================================================================

class TestComposeHandoff:
    def test_basic_composition(self):
        meta = {
            "agent": {"pillar": "P02", "description": "Agent definition"},
        }
        handoff = compose_handoff(
            task="Build an agent for auth",
            nucleus="n03",
            kinds=["agent"],
            mission="TEST_MISSION",
            kinds_meta=meta,
        )
        assert handoff.nucleus == "n03"
        assert handoff.mission == "TEST_MISSION"
        assert "# Task for N03" in handoff.markdown
        assert "agent" in handoff.markdown.lower()

    def test_invalid_nucleus(self):
        import pytest
        with pytest.raises(ValueError, match="Invalid nucleus"):
            compose_handoff(task="x", nucleus="n99", kinds=["agent"],
                            kinds_meta={"agent": {}})

    def test_frontmatter_in_markdown(self):
        meta = {"workflow": {"pillar": "P12", "description": "Workflow"}}
        handoff = compose_handoff(
            task="Create workflow",
            nucleus="n03",
            kinds=["workflow"],
            kinds_meta=meta,
        )
        assert handoff.markdown.startswith("---\n")
        assert "task: dispatch" in handoff.markdown

    def test_write(self, tmp_path, monkeypatch):
        import cex_handoff_composer
        monkeypatch.setattr(cex_handoff_composer, "HANDOFF_DIR", tmp_path)
        meta = {"agent": {"pillar": "P02", "description": "Agent"}}
        handoff = compose_handoff(
            task="Build agent",
            nucleus="n03",
            kinds=["agent"],
            mission="M1",
            kinds_meta=meta,
        )
        path = handoff.write()
        assert path.exists()
        assert "M1_n03.md" in path.name

    def test_extra_instructions(self):
        meta = {"agent": {"pillar": "P02", "description": "Agent"}}
        handoff = compose_handoff(
            task="Build agent",
            nucleus="n03",
            kinds=["agent"],
            extra="Use DAG pattern",
            kinds_meta=meta,
        )
        assert "Use DAG pattern" in handoff.markdown
        assert "Additional Instructions" in handoff.markdown
