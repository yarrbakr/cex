"""Tests for cex_batch.py -- batch artifact production via 8F pipeline."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_batch import parse_intents


# ======================================================================
# parse_intents
# ======================================================================

class TestParseIntents:
    def test_basic_file(self, tmp_path):
        f = tmp_path / "intents.txt"
        f.write_text(
            "create a knowledge card about RAG\n"
            "create a workflow for CI/CD\n",
            encoding="utf-8",
        )
        intents = parse_intents(str(f))
        assert len(intents) == 2
        assert intents[0]["text"] == "create a knowledge card about RAG"
        assert intents[0]["kind"] is None

    def test_kind_prefix(self, tmp_path):
        f = tmp_path / "intents.txt"
        f.write_text(
            "kind:agent | create agent for sales\n"
            "kind:workflow | build deployment workflow\n",
            encoding="utf-8",
        )
        intents = parse_intents(str(f))
        assert len(intents) == 2
        assert intents[0]["kind"] == "agent"
        assert intents[0]["text"] == "create agent for sales"
        assert intents[1]["kind"] == "workflow"

    def test_skips_comments(self, tmp_path):
        f = tmp_path / "intents.txt"
        f.write_text(
            "# This is a comment\n"
            "create something\n"
            "# Another comment\n",
            encoding="utf-8",
        )
        intents = parse_intents(str(f))
        assert len(intents) == 1
        assert intents[0]["text"] == "create something"

    def test_skips_blank_lines(self, tmp_path):
        f = tmp_path / "intents.txt"
        f.write_text(
            "\n"
            "create agent\n"
            "\n"
            "create workflow\n"
            "\n",
            encoding="utf-8",
        )
        intents = parse_intents(str(f))
        assert len(intents) == 2

    def test_empty_file(self, tmp_path):
        f = tmp_path / "empty.txt"
        f.write_text("", encoding="utf-8")
        intents = parse_intents(str(f))
        assert intents == []
