"""Tests for cex_score_python.py -- Python-native structural + rubric scoring."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cex_score_python import (needs_llm, run_gates, score_batch, score_fast)

CEX_ROOT = Path(__file__).resolve().parent.parent.parent


VALID_ARTIFACT = """\
---
id: kc_test_scoring
kind: knowledge_card
pillar: P01
title: "Test Knowledge Card"
version: 1.0.0
created: 2026-03-31
updated: 2026-03-31
author: test
domain: testing
quality: null
tags: [test, scoring]
tldr: "A test artifact used for scoring validation."
density_score: 0.85
---

# Test Knowledge Card

## Section One

This is test content with enough substance to pass structural validation.
It includes multiple paragraphs and covers various topics for density.

| Column A | Column B | Column C |
|----------|----------|----------|
| data 1   | data 2   | data 3   |
| data 4   | data 5   | data 6   |

## Section Two

More content to ensure density thresholds are met and the artifact
scores well on rubric dimensions.

- Item one with meaningful detail about the topic
- Item two with additional context and reference
- Item three wrapping up the key points

## Section Three

```python
def example():
    return "demonstration of code block density"
```

Final paragraph with enough content to bring the total size
above the minimum byte threshold for structural scoring.
"""

INVALID_NO_FRONTMATTER = """\
# Just a markdown file

No frontmatter here. This should score very low.
"""

MINIMAL_ARTIFACT = """\
---
id: kc_minimal
kind: knowledge_card
pillar: P01
quality: null
---

# Minimal

Short.
"""


class TestScoreFast:
    """score_fast returns L1+L2 scores without LLM calls."""

    @pytest.mark.unit
    def test_valid_artifact_scores_above_floor(self, tmp_path):
        f = tmp_path / "kc_test.md"
        f.write_text(VALID_ARTIFACT, encoding="utf-8")
        result = score_fast(str(f))
        assert isinstance(result, dict)
        assert result["score"] >= 7.0
        assert result["score"] <= 9.3
        assert "structural" in result
        assert "rubric" in result
        assert "gates_passed" in result

    @pytest.mark.unit
    def test_missing_file_returns_zero(self, tmp_path):
        result = score_fast(str(tmp_path / "nonexistent.md"))
        assert result["score"] == 0.0
        assert "MISSING" in result["gates_failed"]
        assert result["needs_llm"] is False

    @pytest.mark.unit
    def test_no_frontmatter_scores_low(self, tmp_path):
        f = tmp_path / "no_fm.md"
        f.write_text(INVALID_NO_FRONTMATTER, encoding="utf-8")
        result = score_fast(str(f))
        assert result["score"] < 8.0

    @pytest.mark.unit
    def test_result_contains_required_keys(self, tmp_path):
        f = tmp_path / "kc_keys.md"
        f.write_text(VALID_ARTIFACT, encoding="utf-8")
        result = score_fast(str(f))
        required_keys = [
            "path", "score", "structural", "rubric",
            "gates_passed", "gates_total", "gates_failed",
            "needs_llm", "notes",
        ]
        for key in required_keys:
            assert key in result, "Missing key: %s" % key


class TestRunGates:
    """run_gates checks H01-H07 hard gates."""

    @pytest.mark.unit
    def test_valid_artifact_passes_gates(self):
        fm_str = "id: kc_test\nkind: knowledge_card\npillar: P01\nquality: null"
        body = "# Content\n\n" + "x " * 100
        content = "---\n" + fm_str + "\n---\n" + body
        passed, total, failed = run_gates("kc_test.md", content, fm_str, body)
        assert total == 7
        assert passed >= 5  # at minimum H01, H02, H03, H05, H07 should pass

    @pytest.mark.unit
    def test_no_frontmatter_fails_h01(self):
        content = "# No frontmatter\n\nJust text."
        passed, total, failed = run_gates("test.md", content, None, content)
        assert "H01" in failed
        assert "H02" in failed

    @pytest.mark.unit
    def test_small_file_fails_h06(self):
        fm_str = "id: kc_tiny\nkind: knowledge_card\npillar: P01\nquality: null"
        body = "Short."
        content = "---\n" + fm_str + "\n---\n" + body
        passed, total, failed = run_gates("kc_tiny.md", content, fm_str, body)
        assert "H06" in failed  # < 200 bytes


class TestNeedsLlm:
    """needs_llm checks the flag in score results."""

    @pytest.mark.unit
    def test_needs_llm_false_by_default(self):
        assert needs_llm({"needs_llm": False}) is False

    @pytest.mark.unit
    def test_needs_llm_true_when_flagged(self):
        assert needs_llm({"needs_llm": True}) is True

    @pytest.mark.unit
    def test_needs_llm_missing_key_returns_false(self):
        assert needs_llm({}) is False


class TestScoreBatch:
    """score_batch scores multiple artifacts at once."""

    @pytest.mark.unit
    def test_batch_scores_multiple(self, tmp_path):
        for i in range(3):
            f = tmp_path / ("kc_batch_%d.md" % i)
            f.write_text(VALID_ARTIFACT, encoding="utf-8")
        paths = [str(tmp_path / ("kc_batch_%d.md" % i)) for i in range(3)]
        results = score_batch(paths)
        assert len(results) == 3
        for r in results:
            assert r["score"] >= 7.0

    @pytest.mark.unit
    def test_batch_skips_non_md(self, tmp_path):
        f = tmp_path / "not_md.txt"
        f.write_text("hello", encoding="utf-8")
        results = score_batch([str(f)])
        assert len(results) == 0
