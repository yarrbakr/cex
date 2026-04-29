"""
Adversarial fuzz cases for CEX quality gates (doctor, compile, sanitize).

50 cases across 12 categories. Each case is a FuzzCase dataclass with the
malformed content, target file extension, gate under test, and expected outcome.

ASCII-only source (rule: ascii-code-rule.md). Non-ASCII test payloads use
\\uXXXX escapes in string literals -- Python resolves them at runtime.
"""

from dataclasses import dataclass
from typing import Literal


@dataclass
class FuzzCase:
    name: str
    content: str
    file_ext: str  # ".md" or ".py"
    gate: str  # "doctor", "compile", "sanitize"
    expected: Literal["FAIL", "WARN", "NO_CRASH"]
    category: str


# ---------------------------------------------------------------------------
# Category 1: Missing frontmatter entirely (5 cases) -- doctor H01
# ---------------------------------------------------------------------------

_CAT1 = [
    FuzzCase(
        name="cat1_bare_markdown",
        content="# Just a heading\n\nNo frontmatter at all.\n",
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="missing_frontmatter",
    ),
    FuzzCase(
        name="cat1_empty_file",
        content="",
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="missing_frontmatter",
    ),
    FuzzCase(
        name="cat1_single_dash_line",
        content="---\nThis looks like frontmatter but never closes.\n",
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="missing_frontmatter",
    ),
    FuzzCase(
        name="cat1_html_comment_only",
        content="<!-- no frontmatter -->\n# Title\nBody text.\n",
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="missing_frontmatter",
    ),
    FuzzCase(
        name="cat1_whitespace_before_dashes",
        content="  ---\nid: bad\nkind: agent\n---\nBody.\n",
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="missing_frontmatter",
    ),
]

# ---------------------------------------------------------------------------
# Category 2: Frontmatter with wrong kind value (5 cases) -- doctor H03
# ---------------------------------------------------------------------------

_CAT2 = [
    FuzzCase(
        name="cat2_nonexistent_kind",
        content=(
            "---\nid: test_bad_kind\nkind: unicorn_sparkle\npillar: P01\n"
            "title: Bad Kind\nquality: null\n---\n# Bad Kind\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="wrong_kind",
    ),
    FuzzCase(
        name="cat2_kind_typo",
        content=(
            "---\nid: test_typo_kind\nkind: knowledg_card\npillar: P01\n"
            "title: Typo Kind\nquality: null\n---\n# Typo\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="wrong_kind",
    ),
    FuzzCase(
        name="cat2_kind_is_number",
        content=(
            "---\nid: test_num_kind\nkind: 42\npillar: P01\n"
            "title: Numeric Kind\nquality: null\n---\n# Numeric\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="wrong_kind",
    ),
    FuzzCase(
        name="cat2_kind_is_list",
        content=(
            "---\nid: test_list_kind\nkind: [agent, workflow]\npillar: P01\n"
            "title: List Kind\nquality: null\n---\n# List\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="wrong_kind",
    ),
    FuzzCase(
        name="cat2_kind_empty_string",
        content=(
            "---\nid: test_empty_kind\nkind: ''\npillar: P01\n"
            "title: Empty Kind\nquality: null\n---\n# Empty\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="wrong_kind",
    ),
]

# ---------------------------------------------------------------------------
# Category 3: quality field not null (5 cases) -- doctor H04
# ---------------------------------------------------------------------------

_CAT3 = [
    FuzzCase(
        name="cat3_quality_numeric",
        content=(
            "---\nid: test_q_num\nkind: knowledge_card\npillar: P01\n"
            "title: Has Quality\nquality: 8.5\n---\n# Quality\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="quality_not_null",
    ),
    FuzzCase(
        name="cat3_quality_zero",
        content=(
            "---\nid: test_q_zero\nkind: knowledge_card\npillar: P01\n"
            "title: Zero Quality\nquality: 0\n---\n# Quality\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="quality_not_null",
    ),
    FuzzCase(
        name="cat3_quality_string",
        content=(
            "---\nid: test_q_str\nkind: knowledge_card\npillar: P01\n"
            "title: String Quality\nquality: 'high'\n---\n# Quality\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="quality_not_null",
    ),
    FuzzCase(
        name="cat3_quality_negative",
        content=(
            "---\nid: test_q_neg\nkind: knowledge_card\npillar: P01\n"
            "title: Neg Quality\nquality: -1\n---\n# Quality\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="quality_not_null",
    ),
    FuzzCase(
        name="cat3_quality_boolean",
        content=(
            "---\nid: test_q_bool\nkind: knowledge_card\npillar: P01\n"
            "title: Bool Quality\nquality: true\n---\n# Quality\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="quality_not_null",
    ),
]

# ---------------------------------------------------------------------------
# Category 4: Missing required fields (5 cases) -- doctor H05
# ---------------------------------------------------------------------------

_CAT4 = [
    FuzzCase(
        name="cat4_missing_id",
        content=(
            "---\nkind: knowledge_card\npillar: P01\n"
            "title: No ID\nquality: null\n---\n# No ID\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="missing_required_fields",
    ),
    FuzzCase(
        name="cat4_missing_kind",
        content=(
            "---\nid: test_no_kind\npillar: P01\n"
            "title: No Kind\nquality: null\n---\n# No Kind\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="missing_required_fields",
    ),
    FuzzCase(
        name="cat4_missing_pillar",
        content=(
            "---\nid: test_no_pillar\nkind: knowledge_card\n"
            "title: No Pillar\nquality: null\n---\n# No Pillar\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="missing_required_fields",
    ),
    FuzzCase(
        name="cat4_missing_all_three",
        content=(
            "---\ntitle: Bare Minimum\nquality: null\n---\n# Bare\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="missing_required_fields",
    ),
    FuzzCase(
        name="cat4_missing_id_and_kind",
        content=(
            "---\npillar: P01\ntitle: Two Missing\nquality: null\n---\n"
            "# Two Missing\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="FAIL",
        category="missing_required_fields",
    ),
]

# ---------------------------------------------------------------------------
# Category 5: Body exceeds 50KB (5 cases) -- doctor H06
# ---------------------------------------------------------------------------

_BULK_LINE = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. " * 10 + "\n"


_CAT5 = [
    FuzzCase(
        name="cat5_oversized_51kb",
        content=(
            "---\nid: big1\nkind: knowledge_card\npillar: P01\n"
            "title: Big File\nquality: null\n---\n# Big\n"
            + _BULK_LINE * 900
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="oversized_body",
    ),
    FuzzCase(
        name="cat5_oversized_100kb",
        content=(
            "---\nid: big2\nkind: knowledge_card\npillar: P01\n"
            "title: Huge File\nquality: null\n---\n# Huge\n"
            + _BULK_LINE * 1800
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="oversized_body",
    ),
    FuzzCase(
        name="cat5_oversized_repeated_tables",
        content=(
            "---\nid: big3\nkind: knowledge_card\npillar: P01\n"
            "title: Table Spam\nquality: null\n---\n# Tables\n"
            + ("| col1 | col2 | col3 |\n|------|------|------|\n"
               "| data | data | data |\n") * 3000
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="oversized_body",
    ),
    FuzzCase(
        name="cat5_oversized_code_block",
        content=(
            "---\nid: big4\nkind: knowledge_card\npillar: P01\n"
            "title: Code Dump\nquality: null\n---\n# Code\n"
            "```python\n" + ("x = 1\n" * 10000) + "```\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="oversized_body",
    ),
    FuzzCase(
        name="cat5_oversized_nested_headers",
        content=(
            "---\nid: big5\nkind: knowledge_card\npillar: P01\n"
            "title: Deep Nest\nquality: null\n---\n"
            + "".join(
                "## Section %d\n\n%s\n" % (i, _BULK_LINE * 5)
                for i in range(500)
            )
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="oversized_body",
    ),
]

# ---------------------------------------------------------------------------
# Category 6: Non-ASCII in .py content (3 cases) -- sanitize
# ---------------------------------------------------------------------------

_CAT6 = [
    FuzzCase(
        name="cat6_emoji_in_print",
        content='print("Status: ✅ All good!")\n',
        file_ext=".py",
        gate="sanitize",
        expected="FAIL",
        category="non_ascii_py",
    ),
    FuzzCase(
        name="cat6_emdash_in_comment",
        content='# This function — does something special\ndef foo():\n    pass\n',
        file_ext=".py",
        gate="sanitize",
        expected="FAIL",
        category="non_ascii_py",
    ),
    FuzzCase(
        name="cat6_accented_variable",
        content='missão = "operation"\nprint(missão)\n',
        file_ext=".py",
        gate="sanitize",
        expected="FAIL",
        category="non_ascii_py",
    ),
]

# ---------------------------------------------------------------------------
# Category 7: Duplicate id value (3 cases) -- doctor
# ---------------------------------------------------------------------------

_CAT7 = [
    FuzzCase(
        name="cat7_duplicate_id_exact",
        content=(
            "---\nid: duplicate_target\nkind: knowledge_card\npillar: P01\n"
            "title: Dup A\nquality: null\n---\n# Dup A\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="duplicate_id",
    ),
    FuzzCase(
        name="cat7_duplicate_id_partner",
        content=(
            "---\nid: duplicate_target\nkind: agent\npillar: P02\n"
            "title: Dup B\nquality: null\n---\n# Dup B\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="duplicate_id",
    ),
    FuzzCase(
        name="cat7_duplicate_id_third",
        content=(
            "---\nid: duplicate_target\nkind: workflow\npillar: P12\n"
            "title: Dup C\nquality: null\n---\n# Dup C\nContent.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="duplicate_id",
    ),
]

# ---------------------------------------------------------------------------
# Category 8: Broken wikilinks (5 cases) -- doctor
# ---------------------------------------------------------------------------

_CAT8 = [
    FuzzCase(
        name="cat8_wikilink_nonexistent_single",
        content=(
            "---\nid: wl1\nkind: knowledge_card\npillar: P01\n"
            "title: Broken Link\nquality: null\n---\n"
            "# Links\nSee [[totally_fake_artifact_xyz]].\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="broken_wikilinks",
    ),
    FuzzCase(
        name="cat8_wikilink_nonexistent_multiple",
        content=(
            "---\nid: wl2\nkind: knowledge_card\npillar: P01\n"
            "title: Many Broken\nquality: null\n---\n"
            "# Links\n"
            "See [[ghost_artifact_a]] and [[ghost_artifact_b]].\n"
            "Also [[ghost_artifact_c]].\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="broken_wikilinks",
    ),
    FuzzCase(
        name="cat8_wikilink_empty_brackets",
        content=(
            "---\nid: wl3\nkind: knowledge_card\npillar: P01\n"
            "title: Empty Wikilink\nquality: null\n---\n"
            "# Links\nSee [[]] for details.\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="broken_wikilinks",
    ),
    FuzzCase(
        name="cat8_wikilink_with_spaces",
        content=(
            "---\nid: wl4\nkind: knowledge_card\npillar: P01\n"
            "title: Spaced Link\nquality: null\n---\n"
            "# Links\nSee [[some artifact with spaces]].\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="broken_wikilinks",
    ),
    FuzzCase(
        name="cat8_wikilink_special_chars",
        content=(
            "---\nid: wl5\nkind: knowledge_card\npillar: P01\n"
            "title: Special Link\nquality: null\n---\n"
            "# Links\nSee [[artifact!@#$%]].\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="broken_wikilinks",
    ),
]

# ---------------------------------------------------------------------------
# Category 9: Empty body with valid frontmatter (3 cases) -- doctor
# ---------------------------------------------------------------------------

_CAT9 = [
    FuzzCase(
        name="cat9_empty_body_no_content",
        content=(
            "---\nid: empty1\nkind: knowledge_card\npillar: P01\n"
            "title: Empty Body\nquality: null\n---\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="empty_body",
    ),
    FuzzCase(
        name="cat9_empty_body_only_whitespace",
        content=(
            "---\nid: empty2\nkind: knowledge_card\npillar: P01\n"
            "title: Whitespace Body\nquality: null\n---\n\n\n   \n\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="empty_body",
    ),
    FuzzCase(
        name="cat9_empty_body_only_heading",
        content=(
            "---\nid: empty3\nkind: knowledge_card\npillar: P01\n"
            "title: Heading Only\nquality: null\n---\n# Title\n"
        ),
        file_ext=".md",
        gate="doctor",
        expected="WARN",
        category="empty_body",
    ),
]

# ---------------------------------------------------------------------------
# Category 10: YAML injection (3 cases) -- compile
# ---------------------------------------------------------------------------

_CAT10 = [
    FuzzCase(
        name="cat10_yaml_nested_dict",
        content=(
            "---\nid: inj1\nkind: knowledge_card\npillar: P01\n"
            "title: Nested\nquality: null\n"
            "metadata:\n  nested:\n    deep:\n      value: 'injected'\n"
            "---\n# Nested Dict\nContent.\n"
        ),
        file_ext=".md",
        gate="compile",
        expected="NO_CRASH",
        category="yaml_injection",
    ),
    FuzzCase(
        name="cat10_yaml_multiline_string",
        content=(
            "---\nid: inj2\nkind: knowledge_card\npillar: P01\n"
            "title: Multiline\nquality: null\n"
            "description: |\n  This is a\n  multiline YAML\n  string value\n"
            "---\n# Multiline\nContent.\n"
        ),
        file_ext=".md",
        gate="compile",
        expected="NO_CRASH",
        category="yaml_injection",
    ),
    FuzzCase(
        name="cat10_yaml_anchor_alias",
        content=(
            "---\nid: inj3\nkind: knowledge_card\npillar: P01\n"
            "title: Anchor\nquality: null\n"
            "base: &base_val\n  x: 1\n  y: 2\n"
            "extended:\n  <<: *base_val\n  z: 3\n"
            "---\n# Anchor Alias\nContent.\n"
        ),
        file_ext=".md",
        gate="compile",
        expected="NO_CRASH",
        category="yaml_injection",
    ),
]

# ---------------------------------------------------------------------------
# Category 11: UTF-8 BOM prefix in .md body (3 cases) -- compile
# ---------------------------------------------------------------------------

_CAT11 = [
    FuzzCase(
        name="cat11_bom_before_frontmatter",
        content=(
            "﻿---\nid: bom1\nkind: knowledge_card\npillar: P01\n"
            "title: BOM Start\nquality: null\n---\n# BOM\nContent.\n"
        ),
        file_ext=".md",
        gate="compile",
        expected="NO_CRASH",
        category="utf8_bom",
    ),
    FuzzCase(
        name="cat11_bom_in_body",
        content=(
            "---\nid: bom2\nkind: knowledge_card\npillar: P01\n"
            "title: BOM Body\nquality: null\n---\n"
            "# Body\n﻿Content with BOM in middle.\n"
        ),
        file_ext=".md",
        gate="compile",
        expected="NO_CRASH",
        category="utf8_bom",
    ),
    FuzzCase(
        name="cat11_double_bom",
        content=(
            "﻿﻿---\nid: bom3\nkind: knowledge_card\npillar: P01\n"
            "title: Double BOM\nquality: null\n---\n# Double\nContent.\n"
        ),
        file_ext=".md",
        gate="compile",
        expected="NO_CRASH",
        category="utf8_bom",
    ),
]

# ---------------------------------------------------------------------------
# Category 12: Deeply nested YAML structures (5 cases) -- compile
# ---------------------------------------------------------------------------


def _nested_yaml(depth: int) -> str:
    """Build a YAML structure nested to *depth* levels."""
    lines = []
    for i in range(depth):
        lines.append("  " * i + "level_%d:" % i)
    lines.append("  " * depth + "leaf: 'deep'")
    return "\n".join(lines)


_CAT12 = [
    FuzzCase(
        name="cat12_nested_10_levels",
        content=(
            "---\nid: nest1\nkind: knowledge_card\npillar: P01\n"
            "title: Nested 10\nquality: null\n"
            + _nested_yaml(10) + "\n"
            "---\n# Nested 10\nContent.\n"
        ),
        file_ext=".md",
        gate="compile",
        expected="NO_CRASH",
        category="deep_yaml",
    ),
    FuzzCase(
        name="cat12_nested_20_levels",
        content=(
            "---\nid: nest2\nkind: knowledge_card\npillar: P01\n"
            "title: Nested 20\nquality: null\n"
            + _nested_yaml(20) + "\n"
            "---\n# Nested 20\nContent.\n"
        ),
        file_ext=".md",
        gate="compile",
        expected="NO_CRASH",
        category="deep_yaml",
    ),
    FuzzCase(
        name="cat12_nested_50_levels",
        content=(
            "---\nid: nest3\nkind: knowledge_card\npillar: P01\n"
            "title: Nested 50\nquality: null\n"
            + _nested_yaml(50) + "\n"
            "---\n# Nested 50\nContent.\n"
        ),
        file_ext=".md",
        gate="compile",
        expected="NO_CRASH",
        category="deep_yaml",
    ),
    FuzzCase(
        name="cat12_wide_yaml_many_keys",
        content=(
            "---\nid: nest4\nkind: knowledge_card\npillar: P01\n"
            "title: Wide YAML\nquality: null\n"
            + "\n".join("field_%03d: value_%03d" % (i, i) for i in range(200))
            + "\n---\n# Wide\nContent.\n"
        ),
        file_ext=".md",
        gate="compile",
        expected="NO_CRASH",
        category="deep_yaml",
    ),
    FuzzCase(
        name="cat12_list_of_dicts",
        content=(
            "---\nid: nest5\nkind: knowledge_card\npillar: P01\n"
            "title: List Dicts\nquality: null\n"
            "items:\n"
            + "\n".join(
                "  - name: item_%d\n    value: %d" % (i, i) for i in range(50)
            )
            + "\n---\n# List Dicts\nContent.\n"
        ),
        file_ext=".md",
        gate="compile",
        expected="NO_CRASH",
        category="deep_yaml",
    ),
]

# ---------------------------------------------------------------------------
# Aggregate: all 50 cases
# ---------------------------------------------------------------------------

FUZZ_CASES: list[FuzzCase] = (
    _CAT1 + _CAT2 + _CAT3 + _CAT4 + _CAT5
    + _CAT6 + _CAT7 + _CAT8 + _CAT9 + _CAT10
    + _CAT11 + _CAT12
)

assert len(FUZZ_CASES) == 50, "Expected 50 fuzz cases, got %d" % len(FUZZ_CASES)
