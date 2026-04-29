"""Tests for validate_builder.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from validate_builder import (
    extract_topic, expected_filename, calc_density,
    EXPECTED_KINDS, KIND_SPECS, validate_builder,
)


class TestExtractTopic:
    def test_simple(self):
        assert extract_topic("agent-builder") == "agent"

    def test_compound(self):
        assert extract_topic("knowledge-card-builder") == "knowledge_card"

    def test_underscore_variant(self):
        assert extract_topic("signal_builder") == "signal"


class TestExpectedFilename:
    def test_manifest(self):
        assert expected_filename("manifest", "agent") == "bld_manifest_agent.md"

    def test_schema(self):
        assert expected_filename("schema", "knowledge_card") == "bld_schema_knowledge_card.md"


class TestCalcDensity:
    def test_full_content(self):
        text = "---\nid: test\n---\nLine 1\nLine 2\nLine 3\n"
        d = calc_density(text)
        assert d >= 0.8

    def test_sparse_content(self):
        text = "---\nid: test\n---\n\n\n\n\nOne line\n\n\n\n"
        d = calc_density(text)
        assert d < 0.5

    def test_empty(self):
        assert calc_density("") == 0.0

    def test_no_frontmatter(self):
        text = "Line 1\nLine 2\nLine 3\n"
        d = calc_density(text)
        assert d == 1.0


class TestExpectedKinds:
    def test_has_13_kinds(self):
        assert len(EXPECTED_KINDS) == 13

    def test_manifest_present(self):
        assert "manifest" in EXPECTED_KINDS

    def test_schema_present(self):
        assert "schema" in EXPECTED_KINDS


class TestKindSpecs:
    def test_manifest_is_become(self):
        assert KIND_SPECS["manifest"] == ("P02", "BECOME")

    def test_schema_is_constrain(self):
        assert KIND_SPECS["schema"] == ("P06", "CONSTRAIN")


class TestValidateBuilder:
    def test_validates_minimal_builder(self, tmp_path):
        builder_dir = tmp_path / "archetypes" / "builders" / "test-builder"
        builder_dir.mkdir(parents=True)

        for kind in EXPECTED_KINDS:
            fname = f"bld_{kind}_test.md"
            fm = (
                "---\n"
                f"lp: P01\n"
                f"llm_function: PRODUCE\n"
                f"purpose: Test {kind}\n"
                "---\n"
                f"# {kind}\n"
                "Content for density check.\n"
                "More content to reach threshold.\n"
                "Even more content to hit density.\n"
                "And a fourth line of real content.\n"
                "Fifth line with actual information.\n"
            )
            (builder_dir / fname).write_text(fm, encoding="utf-8")

        result = validate_builder(builder_dir)
        assert result["builder"] == "test-builder"
        assert result["topic"] == "test"
        assert "checks" in result

    def test_empty_builder_dir(self, tmp_path):
        builder_dir = tmp_path / "empty-builder"
        builder_dir.mkdir()
        result = validate_builder(builder_dir)
        assert result["hard_gates"]["failed"] > 0
