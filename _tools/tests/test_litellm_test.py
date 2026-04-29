"""Tests for cex_litellm_test.py -- LiteLLM testing functions."""

import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_litellm_test as lt


class TestModuleImport:
    def test_imports(self):
        assert hasattr(lt, "test_ollama_direct")
        assert hasattr(lt, "test_litellm_direct")
        assert hasattr(lt, "test_litellm_proxy")
        assert hasattr(lt, "test_proxy_health")

    def test_constants(self):
        assert lt.PROXY_URL == "http://localhost:4000"
        assert lt.OLLAMA_URL == "http://localhost:11434"
        assert len(lt.TEST_PROMPT) > 0


class TestProxyHealth:
    @patch("requests.get")
    def test_healthy(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_get.return_value = mock_resp
        assert lt.test_proxy_health() is True

    @patch("requests.get")
    def test_offline(self, mock_get):
        mock_get.side_effect = Exception("Connection refused")
        assert lt.test_proxy_health() is False


class TestOllamaDirect:
    @patch("requests.post")
    def test_success(self, mock_post):
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = {
            "choices": [{"message": {"content": "The 8F pipeline is a reasoning protocol."}}]
        }
        mock_post.return_value = mock_resp
        assert lt.test_ollama_direct() is True

    @patch("requests.post")
    def test_failure(self, mock_post):
        mock_resp = MagicMock()
        mock_resp.status_code = 500
        mock_resp.text = "Internal Server Error"
        mock_post.return_value = mock_resp
        assert lt.test_ollama_direct() is False

    @patch("requests.post")
    def test_connection_error(self, mock_post):
        mock_post.side_effect = Exception("Connection refused")
        assert lt.test_ollama_direct() is False


class TestLitellmProxy:
    @patch("requests.post")
    def test_success(self, mock_post):
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = {
            "choices": [{"message": {"content": "Test response"}}]
        }
        mock_post.return_value = mock_resp
        assert lt.test_litellm_proxy("cex-n03") is True

    @patch("requests.post")
    def test_failure(self, mock_post):
        mock_resp = MagicMock()
        mock_resp.status_code = 404
        mock_resp.text = "Not found"
        mock_post.return_value = mock_resp
        assert lt.test_litellm_proxy("cex-n99") is False
