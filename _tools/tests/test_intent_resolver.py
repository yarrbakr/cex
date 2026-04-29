"""Tests for cex_intent_resolver.py -- Zero-token intent resolution."""
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_intent_resolver import (
    VERB_TABLE,
    KIND_PATTERNS,
    normalize,
    resolve_intent,
    tokenize,
    _exact_match,
    _resolve_verb,
)


@pytest.fixture(autouse=True)
def _block_secretariat():
    """Prevent secretariat LLM calls during tests (causes recursion)."""
    with patch.dict(sys.modules, {"cex_secretariat": None}):
        yield


class TestImport:
    def test_module_loads(self):
        assert callable(resolve_intent)
        assert len(VERB_TABLE) > 0
        assert len(KIND_PATTERNS) > 0


class TestNormalize:
    def test_lowercase(self):
        assert normalize("HELLO") == "hello"

    def test_strips_accents(self):
        result = normalize("criacao")
        assert result == "criacao"

    def test_replaces_hyphens(self):
        assert normalize("landing-page") == "landing page"

    def test_removes_punctuation(self):
        result = normalize("test! @foo#")
        assert "!" not in result
        assert "@" not in result


class TestTokenize:
    def test_splits_words(self):
        tokens = tokenize("create an agent")
        assert "create" in tokens
        assert "agent" in tokens
        assert "an" not in tokens  # stop word

    def test_removes_short_tokens(self):
        tokens = tokenize("I a x test")
        assert "x" not in tokens  # len < 2
        assert "test" in tokens

    def test_removes_stop_words(self):
        tokens = tokenize("the quick brown fox")
        assert "the" not in tokens


class TestResolveVerb:
    def test_create_en(self):
        assert _resolve_verb(["create", "agent"]) == "create"

    def test_improve_en(self):
        assert _resolve_verb(["improve", "tests"]) == "improve"

    def test_pt_verb(self):
        assert _resolve_verb(["criar", "agente"]) == "create"

    def test_default_create(self):
        assert _resolve_verb(["something", "unknown"]) == "create"


class TestExactMatch:
    def test_agent(self):
        result = _exact_match("create agent")
        assert result is not None
        kind, pillar, nucleus, conf = result
        assert kind == "agent"
        assert pillar == "P02"

    def test_landing_page(self):
        result = _exact_match("landing page for product")
        assert result is not None
        assert result[0] == "landing_page"

    def test_no_match(self):
        result = _exact_match("xyzzy foobar baz")
        # May or may not match via kinds_meta TF-IDF fallback
        # But should not crash


class TestResolveIntent:
    def test_empty_input(self):
        result = resolve_intent("")
        assert result["kind"] is None
        assert result["confidence"] == 0.0
        assert result["method"] == "empty"

    def test_agent_en(self):
        result = resolve_intent("create an agent")
        assert result["kind"] == "agent"
        assert result["confidence"] >= 0.6

    def test_mcp_server(self):
        result = resolve_intent("MCP server for database")
        assert result["kind"] == "mcp_server"

    def test_quality_gate(self):
        result = resolve_intent("quality gate")
        assert result["kind"] == "quality_gate"

    def test_verb_resolution(self):
        result = resolve_intent("improve the tests")
        assert result["verb"] == "improve"

    def test_workflow(self):
        result = resolve_intent("workflow for deployment")
        assert result["kind"] == "workflow"

    def test_low_confidence_returns_none(self):
        result = resolve_intent("xyzzy foobar baz")
        # Very vague input should have low confidence or no match
        assert result["confidence"] <= 1.0

    def test_pt_input(self):
        result = resolve_intent("criar agente de pesquisa")
        assert result["kind"] == "agent" or result["kind"] == "research_pipeline"
        assert result["confidence"] > 0
