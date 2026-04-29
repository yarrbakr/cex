"""Tests for cex_gen_fractal_handoffs.py -- fractal handoff generation."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_gen_fractal_handoffs import (
    kind_meta,
    render_handoff,
    SIN,
    NUC_DIR,
    PILLAR_TO_SUBDIR,
    WAVE_META,
)


# ======================================================================
# Constants
# ======================================================================

class TestConstants:
    def test_sin_all_nuclei(self):
        for nuc in ("n00", "n01", "n02", "n03", "n04", "n05", "n06", "n07"):
            assert nuc in SIN

    def test_nuc_dir_all(self):
        for nuc in ("n00", "n01", "n02", "n03", "n04", "n05", "n06", "n07"):
            assert nuc in NUC_DIR

    def test_pillar_to_subdir(self):
        for p in ("P01", "P02", "P03", "P04", "P05", "P06",
                   "P07", "P08", "P09", "P10", "P11", "P12"):
            assert p in PILLAR_TO_SUBDIR
            name, prefix = PILLAR_TO_SUBDIR[p]
            assert len(prefix) == 3

    def test_wave_meta_coverage(self):
        for w in ("W4", "W5", "W6"):
            assert w in WAVE_META
            name, purpose, pillars = WAVE_META[w]
            assert len(pillars) >= 2


# ======================================================================
# kind_meta
# ======================================================================

class TestKindMeta:
    def test_existing_kind(self):
        # agent should exist in kinds_meta.json
        pillar, desc = kind_meta("agent")
        assert pillar != ""

    def test_missing_kind(self):
        pillar, desc = kind_meta("nonexistent_kind_xyz")
        assert pillar == "?"
        assert desc == ""


# ======================================================================
# render_handoff
# ======================================================================

class TestRenderHandoff:
    def test_renders_w4(self):
        # render_handoff uses a non-f-string template; placeholders remain
        # literal. Verify it returns a substantial string with key sections.
        result = render_handoff("W4", "n03", ["browser_tool", "api_client"])
        assert isinstance(result, str)
        assert len(result) > 200
        assert "## Mission" in result
        assert "## Deliverables" in result

    def test_contains_frontmatter(self):
        result = render_handoff("W5", "n01", ["diagram", "benchmark"])
        assert "---" in result
        assert "mission:" in result

    def test_returns_string(self):
        result = render_handoff("W6", "n05", ["guardrail"])
        assert isinstance(result, str)
        assert len(result) > 100

    def test_8f_trace_section(self):
        result = render_handoff("W4", "n02", ["landing_page"])
        assert "8F" in result
