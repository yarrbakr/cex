"""Tests for cex_finetune_export.py -- Fine-tune data export."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_finetune_export as fte


class TestEstimateTokens:
    def test_empty_string(self):
        assert fte.estimate_tokens("") == 0

    def test_short_string(self):
        result = fte.estimate_tokens("hello world")
        assert result == len("hello world") // 4

    def test_longer_string(self):
        text = "a" * 400
        assert fte.estimate_tokens(text) == 100


class TestExtractKindFromBuilderName:
    def test_simple(self):
        assert fte.extract_kind_from_builder_name("agent-builder") == "agent"

    def test_hyphenated(self):
        assert fte.extract_kind_from_builder_name("knowledge-card-builder") == "knowledge_card"

    def test_single_word(self):
        assert fte.extract_kind_from_builder_name("workflow-builder") == "workflow"


class TestBuildInput:
    def test_basic_fields(self):
        meta = {
            "pillar": "P01",
            "description": "Test kind",
            "llm_function": "PRODUCE",
            "max_bytes": 4096,
            "naming": "kc_{name}",
            "core": True,
            "boundary": "context",
        }
        result = fte.build_input("test_kind", meta)
        assert "Kind: test_kind" in result
        assert "Pillar: P01" in result
        assert "Max Bytes: 4096" in result

    def test_missing_fields(self):
        result = fte.build_input("empty_kind", {})
        assert "Kind: empty_kind" in result
        assert "unknown" in result


class TestBuildOutput:
    def test_existing_file(self, tmp_path):
        builder_dir = tmp_path / "test-builder"
        builder_dir.mkdir()
        inst = builder_dir / "bld_prompt_test.md"
        inst.write_text("# Instructions\nBuild test.", encoding="utf-8")
        result = fte.build_output(builder_dir, "test")
        assert result is not None
        assert "Instructions" in result

    def test_missing_file(self, tmp_path):
        builder_dir = tmp_path / "empty-builder"
        builder_dir.mkdir()
        result = fte.build_output(builder_dir, "nonexistent")
        assert result is None

    def test_glob_fallback(self, tmp_path):
        builder_dir = tmp_path / "fallback-builder"
        builder_dir.mkdir()
        alt = builder_dir / "bld_prompt_alt_name.md"
        alt.write_text("# Alt\nFallback content.", encoding="utf-8")
        result = fte.build_output(builder_dir, "other_name")
        assert result is not None


class TestFindBuilderDirs:
    def test_filters_correctly(self, tmp_path, monkeypatch):
        (tmp_path / "agent-builder").mkdir()
        (tmp_path / "_shared").mkdir()
        (tmp_path / "regular-dir").mkdir()  # no -builder suffix -> excluded
        monkeypatch.setattr(fte, "BUILDERS_DIR", tmp_path)
        dirs = fte.find_builder_dirs()
        names = [d.name for d in dirs]
        assert "agent-builder" in names
        assert "_shared" not in names
        assert "regular-dir" not in names
