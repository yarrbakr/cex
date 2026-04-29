"""Tests for cex_ft_dataset.py -- Fine-tune dataset generation."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cex_ft_dataset as ftd


class TestParseFrontmatter:
    def test_valid(self):
        content = "---\nid: test\nkind: knowledge_card\n---\n# Body"
        fm, body = ftd.parse_frontmatter(content)
        assert fm["id"] == "test"
        assert fm["kind"] == "knowledge_card"
        assert "# Body" in body

    def test_no_frontmatter(self):
        fm, body = ftd.parse_frontmatter("# Just body")
        assert fm is None
        assert "# Just body" in body

    def test_list_field(self):
        content = '---\ntags: ["a", "b"]\n---\nbody'
        fm, body = ftd.parse_frontmatter(content)
        assert isinstance(fm["tags"], list)


class TestHasPtbr:
    def test_english(self):
        assert not ftd.has_ptbr("Create a knowledge card")

    def test_portuguese(self):
        assert ftd.has_ptbr("voce precisa configurar")

    def test_mixed(self):
        assert ftd.has_ptbr("This function also funcao works")


class TestHashPair:
    def test_deterministic(self):
        h1 = ftd.hash_pair("inst", "out")
        h2 = ftd.hash_pair("inst", "out")
        assert h1 == h2

    def test_different(self):
        h1 = ftd.hash_pair("inst_a", "out_a")
        h2 = ftd.hash_pair("inst_b", "out_b")
        assert h1 != h2

    def test_length(self):
        h = ftd.hash_pair("x", "y")
        assert len(h) == 16


class TestCorruptFrontmatter:
    def test_missing_field(self):
        fm = {"id": "t", "kind": "kc", "pillar": "P01", "version": "1.0", "title": "T"}
        corrupted, issue = ftd._corrupt_frontmatter(fm, "missing_required_field")
        assert issue is not None
        assert "Missing required field" in issue

    def test_wrong_type(self):
        fm = {"version": "1.0.0"}
        corrupted, issue = ftd._corrupt_frontmatter(fm, "wrong_type")
        assert corrupted["version"] == 123
        assert "Wrong type" in issue

    def test_invalid_enum(self):
        fm = {"pillar": "P01"}
        corrupted, issue = ftd._corrupt_frontmatter(fm, "invalid_enum_value")
        assert corrupted["pillar"] == "P99"


class TestFmToYamlStr:
    def test_basic(self):
        result = ftd._fm_to_yaml_str({"id": "test", "kind": "kc"})
        assert result.startswith("---")
        assert result.endswith("---")
        assert 'id: "test"' in result

    def test_list_value(self):
        result = ftd._fm_to_yaml_str({"tags": ["a", "b"]})
        assert "tags: [a, b]" in result


class TestDedupPairs:
    def test_removes_duplicates(self):
        pairs = [
            {"instruction": "inst", "output": "out", "kind": "kc"},
            {"instruction": "inst", "output": "out", "kind": "kc"},
        ]
        result = ftd.dedup_pairs(pairs)
        assert len(result) == 1

    def test_keeps_unique(self):
        pairs = [
            {"instruction": "a", "output": "b", "kind": "kc"},
            {"instruction": "c", "output": "d", "kind": "kc"},
        ]
        result = ftd.dedup_pairs(pairs)
        assert len(result) == 2


class TestToAlpaca:
    def test_basic(self):
        pair = {
            "instruction": "Do X",
            "input": "context",
            "output": "result",
            "task_type": "test",
            "kind": "kc",
            "pillar": "P01",
            "source": "repo",
        }
        rec = ftd.to_alpaca(pair)
        assert rec["instruction"] == "Do X"
        assert rec["input"] == "context"
        assert rec["output"] == "result"
        assert rec["task_type"] == "test"


class TestWriteJsonl:
    def test_writes_file(self, tmp_path):
        pairs = [
            {"instruction": "a", "input": "b", "output": "c", "kind": "kc"},
        ]
        out = tmp_path / "test.jsonl"
        ftd.write_jsonl(pairs, out)
        assert out.exists()
        lines = out.read_text(encoding="utf-8").strip().split("\n")
        assert len(lines) == 1
        data = json.loads(lines[0])
        assert data["instruction"] == "a"


class TestValidateDataset:
    def test_valid_file(self, tmp_path):
        f = tmp_path / "valid.jsonl"
        rec = {"instruction": "Do X", "input": "ctx", "output": "x" * 100}
        f.write_text(json.dumps(rec) + "\n", encoding="utf-8")
        assert ftd.validate_dataset(str(f)) == 0

    def test_missing_file(self, tmp_path):
        assert ftd.validate_dataset(str(tmp_path / "nope.jsonl")) == 1

    def test_short_output(self, tmp_path):
        f = tmp_path / "short.jsonl"
        rec = {"instruction": "X", "input": "Y", "output": "Z"}
        f.write_text(json.dumps(rec) + "\n", encoding="utf-8")
        assert ftd.validate_dataset(str(f)) == 1
