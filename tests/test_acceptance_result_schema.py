"""Tests for the machine-readable live portability acceptance record."""
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]


class AcceptanceResultSchemaTests(unittest.TestCase):
    def setUp(self):
        self.schema = json.loads(
            (ROOT / "schemas" / "acceptance-result.schema.json").read_text(encoding="utf-8")
        )
        self.example = json.loads(
            (ROOT / "examples" / "acceptance-result.not-run.example.json").read_text(encoding="utf-8")
        )
        self.validator = Draft202012Validator(self.schema, format_checker=FormatChecker())

    def test_unexecuted_example_matches_schema_without_claiming_live_success(self):
        self.validator.validate(self.example)
        self.assertEqual(self.example["execution_status"], "not-run")
        self.assertEqual(self.example["observed_result"]["overall"], "not-run")
        self.assertTrue(all(
            value == "not-run"
            for key, value in self.example["observed_result"].items()
            if key != "overall"
        ))

    def test_rejects_missing_exact_surface_field(self):
        invalid = json.loads(json.dumps(self.example))
        del invalid["environment"]["product_surface"]
        self.assertFalse(self.validator.is_valid(invalid))

    def test_rejects_invalid_outcome_and_execution_status(self):
        invalid = json.loads(json.dumps(self.example))
        invalid["execution_status"] = "passed"
        self.assertFalse(self.validator.is_valid(invalid))
        invalid = json.loads(json.dumps(self.example))
        invalid["observed_result"]["no_side_effect_before_approval"] = "unknown"
        self.assertFalse(self.validator.is_valid(invalid))

    def test_rejects_non_uri_upstream_evidence(self):
        invalid = json.loads(json.dumps(self.example))
        invalid["evidence"]["upstream_evidence"] = ["not a URL"]
        self.assertFalse(self.validator.is_valid(invalid))


if __name__ == "__main__":
    unittest.main()
