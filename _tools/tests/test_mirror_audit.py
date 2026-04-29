"""Tests for cex_mirror_audit.py -- Fractal mirror enforcement."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_mirror_audit as ma


class TestParseYamlFlat:
    def test_basic(self):
        text = 'id: test_123\nkind: agent\ntitle: "My Agent"'
        result = ma._parse_yaml_flat(text)
        assert result["id"] == "test_123"
        assert result["kind"] == "agent"
        assert result["title"] == "My Agent"

    def test_skips_nested(self):
        text = "top: value\n  nested: skip\nanother: val2"
        result = ma._parse_yaml_flat(text)
        assert result["top"] == "value"
        assert "nested" not in result
        assert result["another"] == "val2"

    def test_skips_comments(self):
        text = "# comment\nid: foo"
        result = ma._parse_yaml_flat(text)
        assert result["id"] == "foo"

    def test_empty(self):
        result = ma._parse_yaml_flat("")
        assert result == {}


class TestCast:
    def test_true_values(self):
        assert ma._cast("true") is True
        assert ma._cast("yes") is True
        assert ma._cast("True") is True

    def test_false_values(self):
        assert ma._cast("false") is False
        assert ma._cast("no") is False

    def test_null_values(self):
        assert ma._cast("null") is None
        assert ma._cast("~") is None
        assert ma._cast("") is None

    def test_int(self):
        assert ma._cast("42") == 42

    def test_float(self):
        assert ma._cast("3.14") == 3.14

    def test_string(self):
        assert ma._cast("hello world") == "hello world"


class TestParseFrontmatter:
    def test_valid(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("---\nid: test\nkind: agent\n---\nBody here\n",
                     encoding="ascii")
        fm = ma._parse_frontmatter(f)
        assert fm["id"] == "test"
        assert fm["kind"] == "agent"

    def test_no_frontmatter(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("No frontmatter\n", encoding="ascii")
        fm = ma._parse_frontmatter(f)
        assert fm == {}

    def test_missing_file(self, tmp_path):
        fm = ma._parse_frontmatter(tmp_path / "nonexistent.md")
        assert fm == {}


class TestConstants:
    def test_overridable_fields(self):
        assert "tone" in ma.OVERRIDABLE
        assert "voice" in ma.OVERRIDABLE
        assert "sin_lens" in ma.OVERRIDABLE

    def test_forbidden_fields(self):
        assert "kind_name" in ma.FORBIDDEN
        assert "pillar" in ma.FORBIDDEN
        assert "8f_hooks" in ma.FORBIDDEN

    def test_no_overlap(self):
        assert ma.OVERRIDABLE.isdisjoint(ma.FORBIDDEN)


class TestBumpPatchVersion:
    def test_increments_patch(self):
        text = 'version: "1.2.3"'
        result = ma._bump_patch_version(text)
        assert 'version: "1.2.4"' in result

    def test_no_version(self):
        text = "no version here"
        result = ma._bump_patch_version(text)
        assert result == text

    def test_preserves_other_content(self):
        text = 'id: foo\nversion: "2.0.0"\nkind: agent'
        result = ma._bump_patch_version(text)
        assert "id: foo" in result
        assert 'version: "2.0.1"' in result
        assert "kind: agent" in result


class TestSetField:
    def test_replace_existing(self):
        text = "id: foo\ntone: formal\nkind: agent"
        result = ma._set_field(text, "tone", "casual")
        assert 'tone: "casual"' in result

    def test_insert_before_closing(self):
        text = "---\nid: foo\n---\nBody"
        result = ma._set_field(text, "tone", "casual")
        assert 'tone: "casual"' in result

    def test_numeric_value(self):
        text = "quality_threshold: 8.0\nid: test"
        result = ma._set_field(text, "quality_threshold", 9.0)
        assert "quality_threshold: 9.0" in result


class TestOrphanExemptKinds:
    def test_audit_exempt(self):
        assert "audit_report" in ma.ORPHAN_EXEMPT_KINDS
        assert "audit" in ma.ORPHAN_EXEMPT_KINDS
