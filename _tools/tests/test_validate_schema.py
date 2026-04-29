"""Tests for validate_schema.py."""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from validate_schema import load_schema, validate_schema, REQUIRED_TOP


class TestLoadSchema:
    def test_valid_yaml(self, tmp_path):
        f = tmp_path / "_schema.yaml"
        data = {"lp": "P01", "name": "Knowledge", "description": "test"}
        f.write_text(yaml.dump(data), encoding="utf-8")
        result = load_schema(f)
        assert result is not None
        assert result["lp"] == "P01"

    def test_invalid_yaml(self, tmp_path):
        f = tmp_path / "_schema.yaml"
        f.write_text("invalid: yaml: broken:\n  bad indent\n", encoding="utf-8")
        # load_schema prints error but should not crash
        result = load_schema(f)
        # May return dict or None depending on yaml tolerance
        assert result is None or isinstance(result, dict)

    def test_nonexistent(self, tmp_path):
        result = load_schema(tmp_path / "missing.yaml")
        assert result is None


class TestRequiredTop:
    def test_has_required_fields(self):
        assert "lp" in REQUIRED_TOP
        assert "name" in REQUIRED_TOP
        assert "description" in REQUIRED_TOP


class TestValidateSchema:
    def test_valid_schema(self, tmp_path):
        lp_dir = tmp_path / "P01_knowledge"
        lp_dir.mkdir()
        schema = {
            "lp": "P01",
            "pillar": "P01",
            "name": "Knowledge",
            "description": "Knowledge storage pillar",
            "kinds": {
                "knowledge_card": {
                    "description": "A typed knowledge unit for domain expertise",
                    "naming": "p01_kc_{{name}}",
                    "constraints": {"max_bytes": 5120},
                }
            },
        }
        (lp_dir / "_schema.yaml").write_text(yaml.dump(schema), encoding="utf-8")
        passes, fails = validate_schema(lp_dir)
        assert passes > 0

    def test_missing_schema_file(self, tmp_path):
        lp_dir = tmp_path / "P01_knowledge"
        lp_dir.mkdir()
        passes, fails = validate_schema(lp_dir)
        assert fails >= 1
        assert passes == 0

    def test_empty_kinds(self, tmp_path):
        lp_dir = tmp_path / "P01_knowledge"
        lp_dir.mkdir()
        schema = {
            "lp": "P01", "pillar": "P01",
            "name": "Knowledge", "description": "test",
            "kinds": {},
        }
        (lp_dir / "_schema.yaml").write_text(yaml.dump(schema), encoding="utf-8")
        passes, fails = validate_schema(lp_dir)
        assert fails >= 1  # empty kinds triggers fail
