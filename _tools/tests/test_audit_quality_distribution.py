"""Tests for audit_quality_distribution.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from audit_quality_distribution import (
    bucket, pillar_of, nucleus_of, parse_frontmatter,
)


class TestBucket:
    def test_null(self):
        assert bucket(None) == "null"

    def test_low(self):
        assert bucket(1.5) == "0-2"

    def test_mid(self):
        assert bucket(7.5) == "7-8"

    def test_high(self):
        assert bucket(9.7) == "9.5-10"

    def test_boundary_8(self):
        assert bucket(8.0) == "8-8.5"

    def test_boundary_9(self):
        assert bucket(9.0) == "9-9.5"


class TestPillarOf:
    def test_p01(self):
        assert pillar_of("P01_knowledge/kc_test.md") == "P01"

    def test_p12(self):
        assert pillar_of("P12_orchestration/workflow.md") == "P12"

    def test_no_pillar(self):
        assert pillar_of("random/file.md") == "other"


class TestNucleusOf:
    def test_n03(self):
        assert nucleus_of("N03_engineering/artifact.md") == "N03"

    def test_no_nucleus(self):
        assert nucleus_of("_tools/test.py") == "other"


class TestParseFrontmatter:
    def test_valid_quality(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("---\nquality: 8.5\nkind: knowledge_card\n---\n# Body\n",
                      encoding="utf-8")
        quality, kind = parse_frontmatter(f)
        assert quality == 8.5
        assert kind == "knowledge_card"

    def test_null_quality(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("---\nquality: null\nkind: agent\n---\n# Body\n",
                      encoding="utf-8")
        quality, kind = parse_frontmatter(f)
        assert quality is None
        assert kind == "agent"

    def test_no_frontmatter(self, tmp_path):
        f = tmp_path / "test.md"
        f.write_text("# Just text\n", encoding="utf-8")
        quality, kind = parse_frontmatter(f)
        assert quality is None
        assert kind is None

    def test_nonexistent(self, tmp_path):
        quality, kind = parse_frontmatter(tmp_path / "missing.md")
        assert quality is None
        assert kind is None
