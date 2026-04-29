"""Tests for cex_grid_test.py -- multi-runtime wave orchestrator."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_grid_test import (
    count_nucleus_commits_since,
    list_output_files,
    log,
    parse_pid_file,
    resolve_output_dir,
    ts,
    write_matrix,
)


# ======================================================================
# Timestamp
# ======================================================================

class TestTimestamp:
    def test_format(self):
        result = ts()
        # ISO-8601 with Z suffix
        assert result.endswith("Z")
        assert "T" in result


# ======================================================================
# resolve_output_dir
# ======================================================================

class TestResolveOutputDir:
    def test_ollama_runtime(self):
        d = resolve_output_dir("leverage_map", "ollama-llama")
        assert "llama" in str(d)
        assert "ollama" not in str(d).rsplit("leverage_map_", 1)[-1]

    def test_claude_runtime(self):
        d = resolve_output_dir("leverage_map", "claude")
        assert "claude" in str(d)


# ======================================================================
# list_output_files
# ======================================================================

class TestListOutputFiles:
    def test_finds_matching(self, tmp_path):
        (tmp_path / "LEVERAGE_MAP_n01.md").write_text("x", encoding="utf-8")
        (tmp_path / "LEVERAGE_MAP_n02.md").write_text("y", encoding="utf-8")
        (tmp_path / "other.md").write_text("z", encoding="utf-8")
        result = list_output_files(tmp_path, "LEVERAGE_MAP")
        assert len(result) == 2

    def test_empty_dir(self, tmp_path):
        result = list_output_files(tmp_path, "NONEXIST")
        assert result == []

    def test_nonexistent_dir(self, tmp_path):
        result = list_output_files(tmp_path / "nope", "X")
        assert result == []


# ======================================================================
# parse_pid_file
# ======================================================================

class TestParsePidFile:
    def test_parses_pids(self, tmp_path):
        pf = tmp_path / "pids.txt"
        pf.write_text("123 worker_n01\n456 worker_n02\n", encoding="utf-8")
        pids = parse_pid_file(pf)
        assert pids == [123, 456]

    def test_skips_comments(self, tmp_path):
        pf = tmp_path / "pids.txt"
        pf.write_text("# comment\n789 w1\n", encoding="utf-8")
        pids = parse_pid_file(pf)
        assert pids == [789]

    def test_nonexistent_file(self, tmp_path):
        assert parse_pid_file(tmp_path / "nope.txt") == []

    def test_empty_file(self, tmp_path):
        pf = tmp_path / "empty.txt"
        pf.write_text("", encoding="utf-8")
        assert parse_pid_file(pf) == []


# ======================================================================
# write_matrix
# ======================================================================

class TestWriteMatrix:
    def test_generates_markdown(self, tmp_path):
        waves = [
            {
                "runtime": "claude", "landed": 6, "expected": 6,
                "usable": 6, "committed": 6, "timed_out": False,
                "elapsed_s": 120, "files": {
                    "n01": {"bytes": 1000},
                    "n02": {"bytes": 2000},
                },
            },
        ]
        matrix = write_matrix(tmp_path, waves)
        assert matrix.exists()
        content = matrix.read_text(encoding="utf-8")
        assert "Grid-Test Matrix" in content
        assert "claude" in content
