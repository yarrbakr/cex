"""Tests for ollama_nucleus.py (import + constants only, no network calls)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ollama_nucleus import NUCLEUS_ROLES, SYS_TEMPLATE, THINKING_MODELS


class TestNucleusRoles:
    def test_all_seven(self):
        for i in range(1, 8):
            key = f"N{i:02d}"
            assert key in NUCLEUS_ROLES, f"Missing {key}"

    def test_n01_is_intelligence(self):
        role, _ = NUCLEUS_ROLES["N01"]
        assert "Intelligence" in role

    def test_n05_is_operations(self):
        role, _ = NUCLEUS_ROLES["N05"]
        assert "Operations" in role


class TestSysTemplate:
    def test_has_nuc_id_placeholder(self):
        assert "{nuc_id}" in SYS_TEMPLATE

    def test_frontmatter_instructions(self):
        assert "frontmatter" in SYS_TEMPLATE.lower()

    def test_quality_null_instruction(self):
        assert "quality: null" in SYS_TEMPLATE


class TestThinkingModels:
    def test_qwen_included(self):
        assert "qwen3" in THINKING_MODELS or "qwen3:8b" in THINKING_MODELS

    def test_is_set(self):
        assert isinstance(THINKING_MODELS, set)
