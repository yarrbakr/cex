"""Tests for cex_showoff.py -- 4-runtime smoke validation."""

import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_showoff


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert hasattr(cex_showoff, "handoff_body")
        assert hasattr(cex_showoff, "write_handoffs")
        assert hasattr(cex_showoff, "NUCLEI")


class TestNucleiConfig:
    @pytest.mark.unit
    def test_six_nuclei(self):
        assert len(cex_showoff.NUCLEI) == 6
        assert "n07" not in cex_showoff.NUCLEI


class TestHandoffBody:
    @pytest.mark.unit
    def test_contains_nucleus(self):
        body = cex_showoff.handoff_body(1, "n03", "claude", "opus")
        assert "n03" in body
        assert "SHOWOFF" in body

    @pytest.mark.unit
    def test_contains_runtime(self):
        body = cex_showoff.handoff_body(2, "n01", "gemini", "flash")
        assert "gemini" in body

    @pytest.mark.unit
    def test_contains_instructions(self):
        body = cex_showoff.handoff_body(1, "n05", "ollama", "llama3.1")
        assert "git add" in body
        assert "signal" in body.lower()


class TestWriteHandoffs:
    @pytest.mark.unit
    def test_writes_files(self, tmp_path):
        wave = {
            "n": 1,
            "mapping": {n: ("claude", "opus") for n in cex_showoff.NUCLEI},
        }
        with patch.object(cex_showoff, "HANDOFF_DIR", tmp_path):
            files = cex_showoff.write_handoffs(wave)
        assert len(files) == 6
        for f in files:
            assert f.exists()


class TestConsolidate:
    @pytest.mark.unit
    def test_no_dir(self, tmp_path):
        with patch.object(cex_showoff, "SHOWOFF_DIR", tmp_path / "nope"):
            result = cex_showoff.consolidate(1)
        assert result == []

    @pytest.mark.unit
    def test_finds_artifacts(self, tmp_path):
        wdir = tmp_path / "w1"
        wdir.mkdir()
        (wdir / "n01_claude.md").write_text("test", encoding="utf-8")
        (wdir / "n02_claude.md").write_text("test", encoding="utf-8")
        with patch.object(cex_showoff, "SHOWOFF_DIR", tmp_path):
            result = cex_showoff.consolidate(1)
        assert len(result) == 2


class TestPollSignals:
    @pytest.mark.unit
    def test_immediate_timeout(self, tmp_path):
        with patch.object(cex_showoff, "SIGNAL_DIR", tmp_path):
            found, elapsed = cex_showoff.poll_signals(99, cex_showoff.NUCLEI, timeout=0)
        assert len(found) == 0
