"""Tests for cex_wikilink.py -- Wikilink sweep and relationship classification."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_wikilink import (
    _classify_relationship,
    collect_md_files,
    parse_file,
    SKIP_DIRS,
    FRONTMATTER_RE,
    DEFAULT_MIN_SCORE,
)


class TestClassifyRelationship:
    @pytest.mark.unit
    def test_sibling_same_kind(self):
        rel = _classify_relationship("agent", "agent", "P02", "P02")
        assert rel == "sibling"

    @pytest.mark.unit
    def test_upstream(self):
        # Source P03, target P01 -> P01 is lower, so it is upstream
        rel = _classify_relationship("prompt_template", "knowledge_card", "P01", "P03")
        assert rel == "upstream"

    @pytest.mark.unit
    def test_downstream(self):
        # Source P01, target P03 -> P03 is higher, so it is downstream
        rel = _classify_relationship("knowledge_card", "prompt_template", "P03", "P01")
        assert rel == "downstream"

    @pytest.mark.unit
    def test_related_fallback(self):
        rel = _classify_relationship("agent", "workflow", "", "")
        assert rel == "related"

    @pytest.mark.unit
    def test_empty_pillars(self):
        rel = _classify_relationship("", "", "", "")
        assert rel == "related"


class TestCollectMdFiles:
    @pytest.mark.unit
    def test_collects_frontmatter_files(self, tmp_path):
        f1 = tmp_path / "good.md"
        f1.write_text("---\nid: x\n---\n\n# Body", encoding="utf-8")
        f2 = tmp_path / "plain.md"
        f2.write_text("# No frontmatter", encoding="utf-8")
        result = collect_md_files(tmp_path)
        names = [p.name for p in result]
        assert "good.md" in names
        assert "plain.md" not in names

    @pytest.mark.unit
    def test_skips_skip_dirs(self, tmp_path):
        skip = tmp_path / "compiled"
        skip.mkdir()
        f = skip / "artifact.md"
        f.write_text("---\nid: x\n---\nBody", encoding="utf-8")
        result = collect_md_files(tmp_path)
        assert len(result) == 0

    @pytest.mark.unit
    def test_empty_dir(self, tmp_path):
        result = collect_md_files(tmp_path)
        assert result == []


class TestParseFile:
    @pytest.mark.unit
    def test_valid_artifact(self, tmp_path):
        f = tmp_path / "kc.md"
        f.write_text("---\nid: kc_x\nkind: knowledge_card\n---\n\n# Title\nBody", encoding="utf-8")
        result = parse_file(f)
        assert result is not None
        meta, body = result
        assert meta["id"] == "kc_x"
        assert "Body" in body

    @pytest.mark.unit
    def test_invalid_yaml(self, tmp_path):
        f = tmp_path / "bad.md"
        f.write_text("---\n: :\n  - [\n---\nBody", encoding="utf-8")
        result = parse_file(f)
        assert result is None

    @pytest.mark.unit
    def test_no_frontmatter(self, tmp_path):
        f = tmp_path / "nofm.md"
        f.write_text("# Just text", encoding="utf-8")
        result = parse_file(f)
        assert result is None


class TestFrontmatterRegex:
    @pytest.mark.unit
    def test_matches_standard(self):
        text = "---\nid: test\n---\n\nBody here"
        m = FRONTMATTER_RE.match(text)
        assert m is not None
        assert "id: test" in m.group(1)

    @pytest.mark.unit
    def test_no_match_without_delimiters(self):
        text = "No frontmatter here"
        assert FRONTMATTER_RE.match(text) is None


class TestConstants:
    @pytest.mark.unit
    def test_skip_dirs_has_expected(self):
        assert "compiled" in SKIP_DIRS
        assert ".git" in SKIP_DIRS
        assert ".cex" in SKIP_DIRS

    @pytest.mark.unit
    def test_default_min_score(self):
        assert 0 < DEFAULT_MIN_SCORE < 1
