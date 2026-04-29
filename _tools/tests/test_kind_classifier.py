"""Tests for cex_kind_classifier.py -- Kind classification by context/tools."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_kind_classifier import list_kinds, load_meta, show_kind, summary


class TestImport:
    def test_module_loads(self):
        assert callable(load_meta)
        assert callable(summary)


class TestLoadMeta:
    def test_loads_dict(self):
        meta = load_meta()
        assert isinstance(meta, dict)
        assert len(meta) > 0

    def test_has_known_kind(self):
        meta = load_meta()
        assert "knowledge_card" in meta or "agent" in meta


class TestSummary:
    def test_runs(self, capsys):
        meta = load_meta()
        summary(meta)
        out = capsys.readouterr().out
        assert "Total kinds" in out


class TestListKinds:
    def test_ext_filter(self, capsys):
        meta = load_meta()
        list_kinds(meta, "ext")
        out = capsys.readouterr().out
        assert "requires_external_context" in out

    def test_live_filter(self, capsys):
        meta = load_meta()
        list_kinds(meta, "live")
        out = capsys.readouterr().out
        assert "requires_live_tools" in out

    def test_invalid_filter(self):
        meta = load_meta()
        with pytest.raises(SystemExit):
            list_kinds(meta, "invalid")


class TestShowKind:
    def test_known_kind(self, capsys):
        meta = load_meta()
        first_kind = next(iter(meta))
        show_kind(meta, first_kind)
        out = capsys.readouterr().out
        assert "Kind:" in out

    def test_unknown_kind(self):
        meta = load_meta()
        with pytest.raises(SystemExit):
            show_kind(meta, "nonexistent_kind_xyz")
