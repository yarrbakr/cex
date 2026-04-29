"""Tests for translate_isos.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from translate_isos import (
    translate_text, translate_triggers_keywords,
    PHRASES, WORDS, process_file,
)


class TestTranslateText:
    def test_simple_phrase(self):
        result = translate_text("Produzir knowledge_card com frontmatter completo")
        assert "Produce knowledge_card with complete frontmatter" in result

    def test_word_translation(self):
        result = translate_text("artefatos de qualidade")
        assert "artifacts" in result
        assert "quality" in result

    def test_no_change_english(self):
        text = "This is already English text."
        assert translate_text(text) == text

    def test_pesquisar(self):
        result = translate_text("Pesquisar dominio")
        assert "Research" in result


class TestTranslateTriggersKeywords:
    def test_trigger_translation(self):
        text = 'trigger: "documenta conhecimento X"'
        result = translate_triggers_keywords(text)
        assert "document knowledge X" in result

    def test_keyword_in_list(self):
        text = '["fato", "densidade"]'
        result = translate_triggers_keywords(text)
        assert '"fact"' in result
        assert '"density"' in result


class TestProcessFile:
    def test_translates_md_file(self, tmp_path):
        f = tmp_path / "bld_test.md"
        f.write_text(
            "---\npurpose: Produzir artefatos\n---\n# Body\nPesquisar dominio\n",
            encoding="utf-8",
        )
        changed = process_file(str(f))
        assert changed is True
        content = f.read_text(encoding="utf-8")
        assert "Produce" in content or "Research" in content

    def test_english_file_unchanged(self, tmp_path):
        f = tmp_path / "bld_test.md"
        f.write_text(
            "---\npurpose: Produce artifacts\n---\n# Body\nEnglish content\n",
            encoding="utf-8",
        )
        changed = process_file(str(f))
        assert changed is False

    def test_nonexistent_file(self, tmp_path):
        import pytest
        with pytest.raises(FileNotFoundError):
            process_file(str(tmp_path / "missing.md"))


class TestPhrasesOrder:
    def test_longest_first_produzir(self):
        # Verify "Produzir knowledge_card..." appears before bare "Produzir"
        produzir_full_idx = None
        produzir_bare_idx = None
        for i, (pt, en) in enumerate(PHRASES):
            if pt == "Produzir knowledge_card com frontmatter completo":
                produzir_full_idx = i
            if pt == "Produzir" and en == "Produce":
                produzir_bare_idx = i
        if produzir_full_idx is not None and produzir_bare_idx is not None:
            assert produzir_full_idx < produzir_bare_idx
