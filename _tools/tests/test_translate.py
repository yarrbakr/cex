"""Tests for cex_translate.py -- PT-BR to EN translation engine."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_translate


class TestImport:
    @pytest.mark.unit
    def test_importable(self):
        assert hasattr(cex_translate, "is_pt_line")
        assert hasattr(cex_translate, "should_skip_file")
        assert hasattr(cex_translate, "PT_WORDS")


class TestIsPtLine:
    @pytest.mark.unit
    def test_portuguese_line(self):
        assert cex_translate.is_pt_line("voce deve criar um arquivo") is True

    @pytest.mark.unit
    def test_english_line(self):
        assert cex_translate.is_pt_line("you should create a file") is False

    @pytest.mark.unit
    def test_suffix_detection(self):
        assert cex_translate.is_pt_line("a validacao precisa funcionar") is True

    @pytest.mark.unit
    def test_empty_line(self):
        assert cex_translate.is_pt_line("") is False


class TestShouldSkipFile:
    @pytest.mark.unit
    def test_skip_translate_itself(self):
        assert cex_translate.should_skip_file(Path("cex_translate.py")) is True

    @pytest.mark.unit
    def test_skip_intent_resolver(self):
        assert cex_translate.should_skip_file(Path("cex_intent_resolver.py")) is True

    @pytest.mark.unit
    def test_normal_file(self):
        assert cex_translate.should_skip_file(Path("cex_compile.py")) is False

    @pytest.mark.unit
    def test_skip_git_dir(self):
        assert cex_translate.should_skip_file(Path(".git/config")) is True


class TestGetSkipRange:
    @pytest.mark.unit
    def test_known_file(self):
        r = cex_translate.get_skip_range(Path("cex_8f_motor.py"))
        assert r is not None
        assert r[0] == 269

    @pytest.mark.unit
    def test_unknown_file(self):
        assert cex_translate.get_skip_range(Path("unknown.py")) is None


class TestExtractTranslatablePy:
    @pytest.mark.unit
    def test_comment_detected(self):
        lines = ["# voce deve criar", "x = 1"]
        results = cex_translate.extract_translatable_py(lines)
        assert len(results) == 1
        assert results[0][0] == 0

    @pytest.mark.unit
    def test_english_skipped(self):
        lines = ["# this is english", "x = 1"]
        results = cex_translate.extract_translatable_py(lines)
        assert len(results) == 0


class TestExtractTranslatableMd:
    @pytest.mark.unit
    def test_body_detected(self):
        lines = ["---", "id: x", "---", "voce deve criar o arquivo"]
        results = cex_translate.extract_translatable_md(lines)
        assert len(results) == 1

    @pytest.mark.unit
    def test_code_block_skipped(self):
        lines = ["```python", "voce = True", "```"]
        results = cex_translate.extract_translatable_md(lines)
        assert len(results) == 0

    @pytest.mark.unit
    def test_short_line_skipped(self):
        lines = ["voce"]
        results = cex_translate.extract_translatable_md(lines)
        assert len(results) == 0


class TestExtractTranslatablePs1:
    @pytest.mark.unit
    def test_comment_detected(self):
        lines = ["# voce deve usar este script"]
        results = cex_translate.extract_translatable_ps1(lines)
        assert len(results) == 1

    @pytest.mark.unit
    def test_english_skipped(self):
        lines = ["# this is a normal script"]
        results = cex_translate.extract_translatable_ps1(lines)
        assert len(results) == 0
