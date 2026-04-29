"""Tests for cex_crew.py -- Crew discovery, resolution, and CLI commands."""

import sys
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cex_crew import _count_roles, find_crews, resolve_crew


# =============================================================================
# Import
# =============================================================================


class TestImport:
    @pytest.mark.unit
    def test_imports_without_error(self):
        import cex_crew
        assert hasattr(cex_crew, "find_crews")
        assert hasattr(cex_crew, "resolve_crew")
        assert hasattr(cex_crew, "cmd_list")
        assert hasattr(cex_crew, "cmd_show")
        assert hasattr(cex_crew, "cmd_run")


# =============================================================================
# find_crews -- discovers crew templates from repo
# =============================================================================


class TestFindCrews:
    @pytest.mark.unit
    def test_find_crews_returns_list(self):
        crews = find_crews()
        assert isinstance(crews, list)

    @pytest.mark.unit
    def test_find_crews_entries_have_required_keys(self):
        crews = find_crews()
        if crews:
            c = crews[0]
            assert "name" in c
            assert "path" in c
            assert "process" in c
            assert "roles" in c

    @pytest.mark.unit
    def test_find_crews_sorted_by_name(self):
        crews = find_crews()
        if len(crews) > 1:
            names = [c["name"] for c in crews]
            assert names == sorted(names)


# =============================================================================
# resolve_crew
# =============================================================================


class TestResolveCrew:
    @pytest.mark.unit
    def test_resolve_nonexistent_crew_raises(self):
        with pytest.raises(FileNotFoundError, match="No crew_template found"):
            resolve_crew("nonexistent_crew_xyz_999")

    @pytest.mark.unit
    def test_resolve_direct_path(self, tmp_path):
        crew_file = tmp_path / "test_crew.md"
        crew_file.write_text("---\nkind: crew_template\n---\n# Test", encoding="utf-8")
        result = resolve_crew(str(crew_file))
        assert result == crew_file


# =============================================================================
# _count_roles -- helper that parses Roles table
# =============================================================================


class TestCountRoles:
    @pytest.mark.unit
    def test_count_roles_with_valid_table(self):
        text = (
            "## Roles\n"
            "| Role | Assignment | Reason |\n"
            "| --- | --- | --- |\n"
            "| Researcher | p02_ra_researcher.md | data |\n"
            "| Writer | p02_ra_writer.md | copy |\n"
        )
        assert _count_roles(text) == 2

    @pytest.mark.unit
    def test_count_roles_no_roles_section(self):
        text = "## Overview\nNo roles here.\n"
        assert _count_roles(text) == 0

    @pytest.mark.unit
    def test_count_roles_skips_header_and_separator(self):
        text = (
            "## Roles\n"
            "| Role | Assignment | Reason |\n"
            "| :--- | :--- | :--- |\n"
            "| Builder | p02_ra_builder.md | build |\n"
        )
        assert _count_roles(text) == 1
