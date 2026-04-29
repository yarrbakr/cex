"""Tests for bench_nucleus_models.py."""
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bench_nucleus_models import (
    score_output, PROMPTS, dispatch_call,
)


class TestScoreOutput:
    def test_research_with_sections(self):
        output = "## Claim\nSome text\n## Evidence\nData\n## Verdict\nValid"
        score = score_output("n01_research", output)
        assert score["sections"] == 3
        assert score["adherence"] is True

    def test_builder_with_frontmatter(self):
        output = "---\nid: test\nkind: decision_record\n---\n# Body"
        score = score_output("n03_build", output)
        assert score["has_frontmatter"] is True
        assert score["adherence"] is True

    def test_commercial_with_table(self):
        output = "| Tier | Price |\n|------|-------|\n| Free | $0 |"
        score = score_output("n06_commercial", output)
        assert score["has_table"] is True
        assert score["adherence"] is True

    def test_orchestrate_with_waves(self):
        output = "Wave 1: N01 research\nWave 2: N03 build\nWave 3: N05 deploy"
        score = score_output("n07_orchestrate", output)
        assert score["adherence"] is True

    def test_empty_output(self):
        score = score_output("n01_research", "")
        assert score["sections"] == 0
        assert score["adherence"] is False


class TestPrompts:
    def test_all_nuclei_have_prompts(self):
        expected = ["n01_research", "n02_marketing", "n03_build",
                    "n04_knowledge", "n05_ops", "n06_commercial",
                    "n07_orchestrate"]
        for nuc in expected:
            assert nuc in PROMPTS, f"Missing prompt for {nuc}"
            assert "user" in PROMPTS[nuc]
            assert "desc" in PROMPTS[nuc]

    def test_prompts_ascii_only(self):
        for nuc, data in PROMPTS.items():
            text = data["user"]
            for ch in text:
                assert ord(ch) < 128, f"Non-ASCII in {nuc}: {repr(ch)}"


class TestDispatchCall:
    @patch("bench_nucleus_models.call_ollama")
    def test_routes_ollama(self, mock_ollama):
        mock_ollama.return_value = {"ok": True}
        dispatch_call("llama3.1:8b", "test prompt")
        mock_ollama.assert_called_once()

    @patch("bench_nucleus_models.call_claude_cli")
    def test_routes_claude(self, mock_claude):
        mock_claude.return_value = {"ok": True}
        dispatch_call("claude-3-opus", "test prompt")
        mock_claude.assert_called_once()

    @patch("bench_nucleus_models.call_claude_cli")
    def test_routes_sonnet(self, mock_claude):
        mock_claude.return_value = {"ok": True}
        dispatch_call("sonnet-4-6", "test prompt")
        mock_claude.assert_called_once()
