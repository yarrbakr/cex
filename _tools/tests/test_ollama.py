"""Tests for cex_ollama.py -- Ollama provider client."""

import json
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_ollama as oll


class TestOllamaResponse:
    def test_defaults(self):
        resp = oll.OllamaResponse(content="hello", model="test:8b")
        assert resp.content == "hello"
        assert resp.model == "test:8b"
        assert resp.success is True
        assert resp.error == ""
        assert resp.duration_ms == 0.0
        assert resp.tokens_generated == 0

    def test_error_response(self):
        resp = oll.OllamaResponse(
            content="", model="test:8b",
            success=False, error="Connection refused"
        )
        assert resp.success is False
        assert "Connection refused" in resp.error


class TestOllamaClientHealth:
    @patch("cex_ollama.urllib.request.urlopen")
    def test_healthy(self, mock_urlopen):
        mock_resp = MagicMock()
        mock_resp.status = 200
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_resp
        client = oll.OllamaClient()
        assert client.health() is True

    @patch("cex_ollama.urllib.request.urlopen")
    def test_unhealthy(self, mock_urlopen):
        mock_urlopen.side_effect = Exception("Connection refused")
        client = oll.OllamaClient()
        assert client.health() is False


class TestOllamaClientListModels:
    @patch("cex_ollama.urllib.request.urlopen")
    def test_returns_models(self, mock_urlopen):
        models_data = {"models": [
            {"name": "qwen3:8b", "size": 5000000000},
            {"name": "llama3.1:8b", "size": 4500000000},
        ]}
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(models_data).encode("utf-8")
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_resp
        client = oll.OllamaClient()
        models = client.list_models()
        assert len(models) == 2

    @patch("cex_ollama.urllib.request.urlopen")
    def test_error_returns_empty(self, mock_urlopen):
        mock_urlopen.side_effect = Exception("Fail")
        client = oll.OllamaClient()
        models = client.list_models()
        assert models == []


class TestOllamaClientHasModel:
    @patch("cex_ollama.urllib.request.urlopen")
    def test_exact_match(self, mock_urlopen):
        models_data = {"models": [{"name": "qwen3:8b"}]}
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(models_data).encode("utf-8")
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_resp
        client = oll.OllamaClient()
        assert client.has_model("qwen3:8b") is True

    @patch("cex_ollama.urllib.request.urlopen")
    def test_not_found(self, mock_urlopen):
        models_data = {"models": [{"name": "qwen3:8b"}]}
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(models_data).encode("utf-8")
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_resp
        client = oll.OllamaClient()
        assert client.has_model("nonexistent:1b") is False


class TestOllamaClientGenerate:
    @patch("cex_ollama.urllib.request.urlopen")
    def test_success(self, mock_urlopen):
        response_data = {
            "response": "Generated text here",
            "eval_count": 50,
            "eval_duration": 1000000000,  # 1 second in nanoseconds
        }
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps(response_data).encode("utf-8")
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_resp
        client = oll.OllamaClient()
        result = client.generate("test:8b", "test prompt")
        assert result.success is True
        assert result.content == "Generated text here"
        assert result.tokens_generated == 50

    @patch("cex_ollama.urllib.request.urlopen")
    def test_connection_failure(self, mock_urlopen):
        import urllib.error
        mock_urlopen.side_effect = urllib.error.URLError("Connection refused")
        client = oll.OllamaClient()
        result = client.generate("test:8b", "test prompt")
        assert result.success is False
        assert "Connection" in result.error


class TestValidateArtifactOutput:
    def test_valid_artifact(self):
        content = '---\nid: test\nkind: agent\ntitle: Test\n---\n## Section\n| a | b |\n'
        client = oll.OllamaClient()
        result = client._validate_artifact_output(content)
        assert result["valid"] is True
        assert result["issues"] == []

    def test_no_frontmatter(self):
        content = "Just plain text without frontmatter"
        client = oll.OllamaClient()
        result = client._validate_artifact_output(content)
        assert result["valid"] is False
        assert "no_frontmatter" in result["issues"]

    def test_wrapped_in_codeblock(self):
        content = '```markdown\n---\nkind: agent\ntitle: T\n---\nBody\n```'
        client = oll.OllamaClient()
        result = client._validate_artifact_output(content)
        assert "wrapped_in_codeblock" in result["issues"]

    def test_missing_kind(self):
        content = '---\ntitle: Test\n---\n## Body\n'
        client = oll.OllamaClient()
        result = client._validate_artifact_output(content)
        assert "missing_kind" in result["issues"]


class TestStripThinking:
    def test_strips_think_tags(self):
        content = "<think>internal reasoning</think>\nActual output"
        client = oll.OllamaClient()
        result = client._strip_thinking(content)
        assert "<think>" not in result
        assert "Actual output" in result

    def test_no_think_tags(self):
        content = "Normal content without thinking"
        client = oll.OllamaClient()
        result = client._strip_thinking(content)
        assert result == content


class TestBuildCexSystemPrompt:
    def test_basic(self):
        prompt = oll.OllamaClient.build_cex_system_prompt()
        assert "CEX artifact builder" in prompt
        assert "frontmatter" in prompt

    def test_with_kind(self):
        prompt = oll.OllamaClient.build_cex_system_prompt(kind="agent")
        assert "agent" in prompt

    def test_with_nucleus(self):
        prompt = oll.OllamaClient.build_cex_system_prompt(nucleus="n03")
        assert "n03" in prompt

    def test_with_brand(self):
        prompt = oll.OllamaClient.build_cex_system_prompt(brand_name="TestCo")
        assert "TestCo" in prompt
