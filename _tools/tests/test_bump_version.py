"""Tests for bump_version.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bump_version import bump


class TestBump:
    def test_patch(self):
        assert bump("1.0.0", "patch") == "1.0.1"

    def test_minor(self):
        assert bump("1.0.5", "minor") == "1.1.0"

    def test_major(self):
        assert bump("1.2.3", "major") == "2.0.0"

    def test_patch_rollover(self):
        assert bump("0.9.9", "patch") == "0.9.10"

    def test_minor_resets_patch(self):
        assert bump("2.3.7", "minor") == "2.4.0"

    def test_major_resets_all(self):
        assert bump("3.5.9", "major") == "4.0.0"
