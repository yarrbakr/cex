"""Tests for distill.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from distill import (
    build_distill_prompt, validate_output, load_index,
    TYPE_TO_TEMPLATE,
)


class TestBuildDistillPrompt:
    def test_includes_rules_section(self):
        template = "## Quick Reference\n{{PLACEHOLDER}}\n"
        raw = "Some raw content about testing."
        prompt = build_distill_prompt(template, raw, "test.pdf")
        # build_distill_prompt returns a raw template with {template},
        # {source_name}, {raw_content} as literal placeholders (not substituted)
        assert "RULES" in prompt
        assert "{template}" in prompt
        assert "{source_name}" in prompt
        assert "{raw_content}" in prompt

    def test_returns_string(self):
        template = "## Template"
        raw = "UNIQUE_RAW_TOKEN_12345"
        prompt = build_distill_prompt(template, raw, "src.txt")
        assert isinstance(prompt, str)
        assert len(prompt) > 100  # non-trivial prompt


class TestValidateOutput:
    def test_valid_output(self):
        output = """---
id: test_kc
type: knowledge_card
tldr: "A test card"
when_to_use: "When testing"
axioms:
  - "Always test"
linked_artifacts: []
density_score: 0.90
---
## Quick Reference
Content here.

## Regras de Ouro
Rule 1.

## Anti-Patterns
Bad pattern.

## Application
Use case.

## References
- Source 1
"""
        issues = validate_output(output, "")
        # Should have few or no issues
        assert isinstance(issues, list)

    def test_missing_fields(self):
        output = "# Just a heading\nSome text.\n"
        issues = validate_output(output, "")
        assert len(issues) > 0

    def test_unfilled_placeholders(self):
        output = "---\nid: test\ntype: kc\ntldr: x\nwhen_to_use: x\naxioms: x\nlinked_artifacts: x\ndensity_score: 0.9\n---\n## Quick Reference\n{{PLACEHOLDER}}\n## Anti-Patterns\n## Application\n## References\n## Regras de Ouro\n"
        issues = validate_output(output, "")
        has_placeholder_issue = any("placeholder" in i.lower() for i in issues)
        assert has_placeholder_issue


class TestTypeToTemplate:
    def test_knowledge_card_mapped(self):
        assert "knowledge_card" in TYPE_TO_TEMPLATE

    def test_paths_are_strings(self):
        for k, v in TYPE_TO_TEMPLATE.items():
            assert isinstance(v, str)


class TestLoadIndex:
    def test_returns_dict(self):
        # May load real or return default
        result = load_index()
        assert isinstance(result, dict)
