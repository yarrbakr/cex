"""Tests for wave_pipeline.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from wave_pipeline import (
    count_isos, wave_status, WAVES,
    WAVE1_KINDS, WAVE2_KINDS, WAVE3_KINDS,
)


class TestWaveDefinitions:
    def test_three_waves(self):
        assert "1" in WAVES
        assert "2" in WAVES
        assert "3" in WAVES

    def test_wave1_has_kinds(self):
        assert len(WAVE1_KINDS) > 0

    def test_wave2_has_kinds(self):
        assert len(WAVE2_KINDS) > 0

    def test_wave3_has_kinds(self):
        assert len(WAVE3_KINDS) > 0

    def test_no_overlap(self):
        all_kinds = WAVE1_KINDS + WAVE2_KINDS + WAVE3_KINDS
        assert len(all_kinds) == len(set(all_kinds)), "Duplicate kinds across waves"


class TestCountIsos:
    def test_nonexistent_builder(self):
        # A kind that definitely doesn't exist
        assert count_isos("zzz_nonexistent_kind_xyz") == 0


class TestWaveStatus:
    def test_returns_tuple(self):
        result = wave_status(1)
        assert isinstance(result, tuple)
        assert len(result) == 4
        complete, partial, missing, total = result
        assert total == len(WAVE1_KINDS)
        assert complete + partial + missing == total
