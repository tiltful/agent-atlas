"""Structural and consistency tests for Agent Atlas registries."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


def load_json(path: str):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class RegistryTests(unittest.TestCase):
    def test_catalog_registry_matches_schema(self):
        schema = load_json("registry/schema.json")
        entries = load_json("registry/entries.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        errors = [error for entry in entries for error in validator.iter_errors(entry)]
        self.assertEqual(errors, [])

    def test_capability_vocabulary_matches_schema(self):
        vocabulary = load_json("registry/capabilities.json")
        schema = load_json("registry/capabilities.schema.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(list(validator.iter_errors(vocabulary)), [])
        ids = [item["id"] for item in vocabulary["capabilities"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_catalog_entry_has_known_capabilities(self):
        entries = load_json("registry/entries.json")
        vocabulary = load_json("registry/capabilities.json")
        known = {item["id"] for item in vocabulary["capabilities"]}
        for entry in entries:
            self.assertTrue(entry["capabilities"], entry["id"])
            self.assertTrue(set(entry["capabilities"]).issubset(known), entry["id"])

    def test_platform_registry_matches_schema(self):
        schema = load_json("platforms/schema.json")
        registry = load_json("platforms/capabilities.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        errors = list(validator.iter_errors(registry))
        self.assertEqual(errors, [])

    def test_every_platform_covers_every_dimension(self):
        registry = load_json("platforms/capabilities.json")
        dimensions = set(registry["capability_dimensions"])
        ids = [platform["id"] for platform in registry["platforms"]]
        self.assertEqual(len(ids), len(set(ids)))
        for platform in registry["platforms"]:
            self.assertEqual(set(platform["capabilities"]), dimensions, platform["id"])

    def test_all_asserted_capabilities_have_evidence(self):
        registry = load_json("platforms/capabilities.json")
        for platform in registry["platforms"]:
            for dimension, capability in platform["capabilities"].items():
                if capability["support"] != "unknown":
                    self.assertTrue(
                        capability["evidence"],
                        f"{platform['id']}.{dimension} has no evidence",
                    )

    def test_manifest_matches_schema_and_references_existing_paths(self):
        manifest = load_json("atlas.manifest.json")
        schema = load_json("atlas.schema.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(list(validator.iter_errors(manifest)), [])
        references = [
            manifest["entrypoint"], manifest["instructions"], manifest["protocol"],
            *manifest["catalog"].values(), *manifest["capabilities"].values(), *manifest["platforms"].values(),
            *manifest["policy"].values(), manifest["adapters"], manifest["profiles"],
            manifest["records"]["platform_capability_dimensions"],
        ]
        for relative in references:
            resolved = (ROOT / relative).resolve()
            self.assertTrue(resolved.is_relative_to(ROOT), relative)
            self.assertTrue(resolved.exists(), relative)

    def test_validator_script_passes(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_registry.py")],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
