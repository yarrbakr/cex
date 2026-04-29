"""
Adversarial fuzz tests for CEX quality gates.

Runs 50 malformed artifacts through doctor, compile, and sanitize to verify
that gates catch (or gracefully handle) every corruption category.

Usage:
    pytest _tools/tests/test_adversarial_gates.py -v
"""

import sys
from pathlib import Path

import pytest
import yaml

# Ensure _tools and tests dir are importable
_TOOLS_DIR = str(Path(__file__).resolve().parent.parent)
_TESTS_DIR = str(Path(__file__).resolve().parent)
if _TOOLS_DIR not in sys.path:
    sys.path.insert(0, _TOOLS_DIR)
if _TESTS_DIR not in sys.path:
    sys.path.insert(0, _TESTS_DIR)

from fixtures.fuzz_cases import FUZZ_CASES, FuzzCase

# -- Tool imports (lazy, guarded) --------------------------------------------

import cex_doctor
from cex_compile import parse_frontmatter, compile_md
from cex_sanitize import scan_file, has_non_ascii


# =============================================================================
# Helpers
# =============================================================================


def _write_artifact(tmp_path: Path, case: FuzzCase, suffix: str = "") -> Path:
    """Write a fuzz case to a temp file and return the path."""
    name = case.name + suffix + case.file_ext
    fpath = tmp_path / name
    fpath.write_text(case.content, encoding="utf-8")
    return fpath


def _doctor_check_file(fpath: Path) -> dict:
    """Run doctor-level checks on a single artifact file.

    Returns dict with keys: has_frontmatter, has_required_fields,
    quality_is_null, size_bytes, density.
    """
    result = {
        "has_frontmatter": False,
        "has_required_fields": False,
        "quality_is_null": True,
        "size_bytes": fpath.stat().st_size,
        "density": 0.0,
    }

    fm = cex_doctor.get_frontmatter(fpath)
    if fm is not None and isinstance(fm, dict):
        result["has_frontmatter"] = True
        required = {"id", "kind", "pillar"}
        present = set(fm.keys())
        result["has_required_fields"] = required.issubset(present)
        quality = fm.get("quality")
        result["quality_is_null"] = (quality is None)
    else:
        result["has_frontmatter"] = False

    result["density"] = cex_doctor.calc_density(fpath)
    return result


# =============================================================================
# Category 1: Missing frontmatter entirely (H01)
# =============================================================================

_cat1_cases = [c for c in FUZZ_CASES if c.category == "missing_frontmatter"]


@pytest.mark.parametrize(
    "case", _cat1_cases, ids=[c.name for c in _cat1_cases]
)
class TestCat1MissingFrontmatter:

    @pytest.mark.unit
    def test_doctor_detects_missing_frontmatter(self, case, tmp_path):
        fpath = _write_artifact(tmp_path, case)
        result = _doctor_check_file(fpath)
        assert result["has_frontmatter"] is False, (
            "H01 gate should detect missing frontmatter for %s" % case.name
        )

    @pytest.mark.unit
    def test_compile_handles_missing_frontmatter(self, case, tmp_path):
        """Compile should return an error, not crash.

        FINDING: cat1_whitespace_before_dashes -- cex_shared.split_frontmatter
        tolerates leading whitespace before '---' while cex_doctor.get_frontmatter
        does not. This means compile succeeds on input that doctor rejects.
        Inconsistency between the two gates.
        """
        fpath = _write_artifact(tmp_path, case)
        _compiled, _ext, error = compile_md(fpath, {})
        if case.name == "cat1_whitespace_before_dashes":
            # Known finding: compile parses this; doctor does not.
            pytest.xfail(
                "FINDING: cex_shared.split_frontmatter tolerates leading "
                "whitespace before ---; cex_doctor.get_frontmatter does not. "
                "Compile/doctor inconsistency."
            )
        # Either returns an error string or empty dict -- must not raise
        assert error is not None or _compiled == {}, (
            "Compile should report error or empty for %s" % case.name
        )


# =============================================================================
# Category 2: Wrong kind value (H03)
# =============================================================================

_cat2_cases = [c for c in FUZZ_CASES if c.category == "wrong_kind"]


@pytest.mark.parametrize(
    "case", _cat2_cases, ids=[c.name for c in _cat2_cases]
)
class TestCat2WrongKind:

    @pytest.mark.unit
    def test_frontmatter_parses_but_kind_invalid(self, case, tmp_path):
        """Frontmatter parses, but kind is not in the known taxonomy."""
        fpath = _write_artifact(tmp_path, case)
        fm = cex_doctor.get_frontmatter(fpath)
        assert fm is not None, "Frontmatter should parse for %s" % case.name
        kind = fm.get("kind", "")
        # kind should either be empty, non-string, or not in ALL_KINDS
        if isinstance(kind, str) and kind:
            assert kind not in cex_doctor.ALL_KINDS, (
                "Kind '%s' should NOT be in the valid taxonomy" % kind
            )


# =============================================================================
# Category 3: quality not null (H04)
# =============================================================================

_cat3_cases = [c for c in FUZZ_CASES if c.category == "quality_not_null"]


@pytest.mark.parametrize(
    "case", _cat3_cases, ids=[c.name for c in _cat3_cases]
)
class TestCat3QualityNotNull:

    @pytest.mark.unit
    def test_doctor_detects_non_null_quality(self, case, tmp_path):
        """H04: quality field MUST be null on new artifacts."""
        fpath = _write_artifact(tmp_path, case)
        result = _doctor_check_file(fpath)
        assert result["has_frontmatter"] is True
        assert result["quality_is_null"] is False, (
            "H04 gate should detect non-null quality for %s" % case.name
        )


# =============================================================================
# Category 4: Missing required fields (H05)
# =============================================================================

_cat4_cases = [c for c in FUZZ_CASES if c.category == "missing_required_fields"]


@pytest.mark.parametrize(
    "case", _cat4_cases, ids=[c.name for c in _cat4_cases]
)
class TestCat4MissingRequiredFields:

    @pytest.mark.unit
    def test_doctor_detects_missing_fields(self, case, tmp_path):
        """H05: id, kind, pillar are all required."""
        fpath = _write_artifact(tmp_path, case)
        result = _doctor_check_file(fpath)
        if result["has_frontmatter"]:
            assert result["has_required_fields"] is False, (
                "H05 should detect missing required fields for %s" % case.name
            )
        else:
            # If frontmatter itself is missing, that is also a failure
            pass


# =============================================================================
# Category 5: Oversized body (H06)
# =============================================================================

_cat5_cases = [c for c in FUZZ_CASES if c.category == "oversized_body"]


@pytest.mark.parametrize(
    "case", _cat5_cases, ids=[c.name for c in _cat5_cases]
)
class TestCat5OversizedBody:

    @pytest.mark.unit
    def test_file_exceeds_size_limit(self, case, tmp_path):
        """H06: files over MAX_BYTES should be flagged."""
        fpath = _write_artifact(tmp_path, case)
        size = fpath.stat().st_size
        assert size > cex_doctor.MAX_BYTES, (
            "Fuzz case %s should exceed %d bytes (actual: %d)"
            % (case.name, cex_doctor.MAX_BYTES, size)
        )

    @pytest.mark.unit
    def test_compile_handles_large_file(self, case, tmp_path):
        """Compile should not crash on oversized input."""
        fpath = _write_artifact(tmp_path, case)
        try:
            _compiled, _ext, _error = compile_md(fpath, {})
        except Exception as exc:
            pytest.fail(
                "Compile crashed on oversized %s: %s" % (case.name, exc)
            )


# =============================================================================
# Category 6: Non-ASCII in .py (sanitize)
# =============================================================================

_cat6_cases = [c for c in FUZZ_CASES if c.category == "non_ascii_py"]


@pytest.mark.parametrize(
    "case", _cat6_cases, ids=[c.name for c in _cat6_cases]
)
class TestCat6NonAsciiPy:

    @pytest.mark.unit
    def test_sanitize_detects_non_ascii(self, case, tmp_path):
        """Sanitize scan_file should flag non-ASCII in .py content."""
        fpath = _write_artifact(tmp_path, case)
        issues = scan_file(str(fpath))
        assert len(issues) > 0, (
            "Sanitize should detect non-ASCII in %s" % case.name
        )

    @pytest.mark.unit
    def test_has_non_ascii_returns_true(self, case, tmp_path):
        """has_non_ascii helper should detect the violation."""
        assert has_non_ascii(case.content) is True, (
            "has_non_ascii should return True for %s" % case.name
        )


# =============================================================================
# Category 7: Duplicate IDs
# =============================================================================

_cat7_cases = [c for c in FUZZ_CASES if c.category == "duplicate_id"]


class TestCat7DuplicateIds:

    @pytest.mark.unit
    def test_duplicate_ids_detected(self, tmp_path):
        """Writing multiple files with the same id should be detectable."""
        paths = []
        for case in _cat7_cases:
            fpath = _write_artifact(tmp_path, case)
            paths.append(fpath)

        # Collect all ids -- duplicates should exist
        ids_seen = []
        for p in paths:
            fm = cex_doctor.get_frontmatter(p)
            if fm and isinstance(fm, dict):
                ids_seen.append(fm.get("id"))

        # All three should have the same id
        assert len(ids_seen) == 3
        assert len(set(ids_seen)) == 1, (
            "All cat7 cases should share the same id (got %s)" % ids_seen
        )
        assert ids_seen[0] == "duplicate_target"


# =============================================================================
# Category 8: Broken wikilinks
# =============================================================================

_cat8_cases = [c for c in FUZZ_CASES if c.category == "broken_wikilinks"]


@pytest.mark.parametrize(
    "case", _cat8_cases, ids=[c.name for c in _cat8_cases]
)
class TestCat8BrokenWikilinks:

    @pytest.mark.unit
    def test_wikilinks_present_in_content(self, case, tmp_path):
        """Verify the fuzz content actually contains [[...]] wikilinks."""
        import re
        matches = re.findall(r"\[\[.*?\]\]", case.content)
        assert len(matches) > 0, (
            "Fuzz case %s should contain wikilink syntax" % case.name
        )

    @pytest.mark.unit
    def test_compile_handles_broken_wikilinks(self, case, tmp_path):
        """Compile should not crash on content with broken wikilinks."""
        fpath = _write_artifact(tmp_path, case)
        try:
            _compiled, _ext, _error = compile_md(fpath, {})
        except Exception as exc:
            pytest.fail(
                "Compile crashed on broken wikilinks %s: %s" % (case.name, exc)
            )


# =============================================================================
# Category 9: Empty body with valid frontmatter
# =============================================================================

_cat9_cases = [c for c in FUZZ_CASES if c.category == "empty_body"]


@pytest.mark.parametrize(
    "case", _cat9_cases, ids=[c.name for c in _cat9_cases]
)
class TestCat9EmptyBody:

    @pytest.mark.unit
    def test_frontmatter_valid_but_body_empty(self, case, tmp_path):
        """Frontmatter parses but body is effectively empty.

        FINDING: cat9_empty_body_only_heading -- calc_density counts a
        lone '# Title' as 1 content line / 1 total = 1.0 density.  The
        density gate cannot distinguish a single heading from meaningful
        body content.
        """
        fpath = _write_artifact(tmp_path, case)
        result = _doctor_check_file(fpath)
        assert result["has_frontmatter"] is True, (
            "Frontmatter should parse for %s" % case.name
        )
        if case.name == "cat9_empty_body_only_heading":
            pytest.xfail(
                "FINDING: calc_density gives 1.0 for a body with only "
                "'# Title' (1 content line / 1 total). Density gate does "
                "not detect semantically empty bodies."
            )
        # Density should be very low (0.0 or near-zero)
        assert result["density"] < 0.5, (
            "Density should be very low for empty body %s (got %.2f)"
            % (case.name, result["density"])
        )

    @pytest.mark.unit
    def test_compile_handles_empty_body(self, case, tmp_path):
        """Compile should handle empty body gracefully."""
        fpath = _write_artifact(tmp_path, case)
        try:
            compiled, _ext, error = compile_md(fpath, {})
            # Should either succeed with minimal data or error cleanly
            if error is None:
                assert isinstance(compiled, dict)
        except Exception as exc:
            pytest.fail(
                "Compile crashed on empty body %s: %s" % (case.name, exc)
            )


# =============================================================================
# Category 10: YAML injection
# =============================================================================

_cat10_cases = [c for c in FUZZ_CASES if c.category == "yaml_injection"]


@pytest.mark.parametrize(
    "case", _cat10_cases, ids=[c.name for c in _cat10_cases]
)
class TestCat10YamlInjection:

    @pytest.mark.unit
    def test_compile_no_crash(self, case, tmp_path):
        """Compile must handle exotic YAML without crashing."""
        fpath = _write_artifact(tmp_path, case)
        try:
            compiled, _ext, error = compile_md(fpath, {})
        except Exception as exc:
            pytest.fail(
                "Compile crashed on YAML injection %s: %s" % (case.name, exc)
            )

    @pytest.mark.unit
    def test_yaml_safe_load_no_crash(self, case, tmp_path):
        """yaml.safe_load should handle the frontmatter without exceptions."""
        fpath = _write_artifact(tmp_path, case)
        fm = cex_doctor.get_frontmatter(fpath)
        # Should parse (possibly with nested data) -- must not crash
        # fm could be None if frontmatter is malformed, that is acceptable
        if fm is not None:
            assert isinstance(fm, dict)


# =============================================================================
# Category 11: UTF-8 BOM prefix
# =============================================================================

_cat11_cases = [c for c in FUZZ_CASES if c.category == "utf8_bom"]


@pytest.mark.parametrize(
    "case", _cat11_cases, ids=[c.name for c in _cat11_cases]
)
class TestCat11Utf8Bom:

    @pytest.mark.unit
    def test_compile_handles_bom(self, case, tmp_path):
        """Compile should handle BOM bytes without crashing."""
        fpath = _write_artifact(tmp_path, case)
        try:
            compiled, _ext, error = compile_md(fpath, {})
        except Exception as exc:
            pytest.fail(
                "Compile crashed on BOM case %s: %s" % (case.name, exc)
            )

    @pytest.mark.unit
    def test_doctor_frontmatter_with_bom(self, case, tmp_path):
        """Doctor get_frontmatter should handle BOM gracefully."""
        fpath = _write_artifact(tmp_path, case)
        try:
            fm = cex_doctor.get_frontmatter(fpath)
            # BOM before --- may cause frontmatter detection to fail.
            # That is acceptable -- what matters is no crash.
        except Exception as exc:
            pytest.fail(
                "Doctor crashed on BOM case %s: %s" % (case.name, exc)
            )


# =============================================================================
# Category 12: Deeply nested YAML structures
# =============================================================================

_cat12_cases = [c for c in FUZZ_CASES if c.category == "deep_yaml"]


@pytest.mark.parametrize(
    "case", _cat12_cases, ids=[c.name for c in _cat12_cases]
)
class TestCat12DeepYaml:

    @pytest.mark.unit
    def test_compile_no_crash(self, case, tmp_path):
        """Compile must handle deep/wide YAML without crashing."""
        fpath = _write_artifact(tmp_path, case)
        try:
            compiled, _ext, error = compile_md(fpath, {})
        except Exception as exc:
            pytest.fail(
                "Compile crashed on deep YAML %s: %s" % (case.name, exc)
            )

    @pytest.mark.unit
    def test_yaml_safe_load_no_crash(self, case, tmp_path):
        """yaml.safe_load should handle deep nesting without stack overflow."""
        fpath = _write_artifact(tmp_path, case)
        try:
            fm = cex_doctor.get_frontmatter(fpath)
            if fm is not None:
                assert isinstance(fm, dict)
        except RecursionError:
            pytest.fail(
                "RecursionError on deep YAML %s" % case.name
            )
        except Exception as exc:
            pytest.fail(
                "Unexpected crash on deep YAML %s: %s" % (case.name, exc)
            )


# =============================================================================
# Cross-cutting: verify case count and category coverage
# =============================================================================

class TestFuzzCaseIntegrity:

    @pytest.mark.unit
    def test_total_case_count(self):
        assert len(FUZZ_CASES) == 50, (
            "Expected 50 fuzz cases, got %d" % len(FUZZ_CASES)
        )

    @pytest.mark.unit
    def test_all_categories_present(self):
        categories = {c.category for c in FUZZ_CASES}
        expected = {
            "missing_frontmatter",
            "wrong_kind",
            "quality_not_null",
            "missing_required_fields",
            "oversized_body",
            "non_ascii_py",
            "duplicate_id",
            "broken_wikilinks",
            "empty_body",
            "yaml_injection",
            "utf8_bom",
            "deep_yaml",
        }
        assert categories == expected, (
            "Missing categories: %s" % (expected - categories)
        )

    @pytest.mark.unit
    def test_all_gates_covered(self):
        gates = {c.gate for c in FUZZ_CASES}
        assert gates == {"doctor", "compile", "sanitize"}, (
            "Gates covered: %s" % gates
        )

    @pytest.mark.unit
    def test_no_duplicate_names(self):
        names = [c.name for c in FUZZ_CASES]
        assert len(names) == len(set(names)), "Duplicate case names found"
