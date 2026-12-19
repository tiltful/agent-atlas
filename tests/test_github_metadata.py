"""Tests for repository-level GitHub metadata audits."""
import hashlib
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from scripts import check_github_metadata


class GitHubMetadataTests(unittest.TestCase):
    def test_extracts_repository_from_root_and_subdirectory_urls(self):
        self.assertEqual(check_github_metadata.extract_github_repo("https://github.com/microsoft/playwright-mcp"), "microsoft/playwright-mcp")
        self.assertEqual(check_github_metadata.extract_github_repo("https://github.com/anthropics/skills/tree/main/skills/frontend-design"), "anthropics/skills")
        self.assertEqual(check_github_metadata.extract_github_repo("https://github.com/example/project.git"), "example/project")
        self.assertIsNone(check_github_metadata.extract_github_repo("https://example.com/project"))
        self.assertIsNone(check_github_metadata.extract_github_repo("http://github.com/example/project"))

    def test_collects_unique_repositories_and_all_entry_ids(self):
        entries = [
            {"id": "one", "upstream": "https://github.com/example/project"},
            {"id": "two", "upstream": "https://github.com/example/project/tree/main/subdir"},
            {"id": "three", "upstream": "https://example.com/other"},
        ]
        self.assertEqual(
            check_github_metadata.collect_repositories(entries),
            [{"repository": "example/project", "entry_ids": ["one", "two"]}],
        )

    def test_reports_license_release_archive_and_activity_differences(self):
        entry = {
            "id": "example",
            "license": "NOASSERTION",
            "maintenance": {
                "archived": None,
                "latest_release": None,
                "last_meaningful_update": "2026-01-01",
            },
        }
        observed = {
            "license_spdx_id": "MIT",
            "archived": False,
            "latest_release": "v2.0.0",
            "pushed_at": "2026-12-01T10:00:00Z",
        }
        differences = check_github_metadata.compare_catalog_metadata(entry, observed)
        self.assertEqual({item["field"] for item in differences}, {"license", "archived", "latest_release", "last_meaningful_update"})
        self.assertTrue(all(item["entry_id"] == "example" for item in differences))

    def test_does_not_treat_missing_upstream_license_as_license_candidate(self):
        entry = {"id": "example", "license": "NOASSERTION", "maintenance": {}}
        observed = {"license_spdx_id": None, "archived": None, "latest_release": None, "pushed_at": None}
        self.assertEqual(check_github_metadata.compare_catalog_metadata(entry, observed), [])

    def test_generated_report_matches_schema(self):
        report = {
            "format": "agent-atlas-github-metadata-report",
            "format_version": 1,
            "generated_at": "2026-12-19T00:00:00+00:00",
            "policy": {
                "scope": "Repository-level metadata.",
                "limitations": "Triage only.",
                "authenticated": False,
            },
            "summary": {
                "total_repositories": 1,
                "checked": 1,
                "not_found": 0,
                "rate_limited": 0,
                "unavailable": 0,
                "metadata_differences": 1,
            },
            "repositories": [{
                "repository": "example/project",
                "entry_ids": ["example"],
                "checked_at": "2026-12-19T00:00:00+00:00",
                "outcome": "checked",
                "http_status": 200,
                "error": None,
                "observed": {
                    "html_url": "https://github.com/example/project",
                    "default_branch": "main",
                    "license_spdx_id": "MIT",
                    "license_name": "MIT License",
                    "archived": False,
                    "pushed_at": "2026-12-18T00:00:00Z",
                    "repository_updated_at": "2026-12-18T00:00:00Z",
                    "latest_release": "v1.0.0",
                    "latest_release_published_at": "2026-12-18T00:00:00Z",
                },
                "differences": [{
                    "entry_id": "example",
                    "field": "license",
                    "kind": "candidate-available",
                    "catalog_value": "NOASSERTION",
                    "upstream_value": "MIT",
                }],
            }],
            "differences": [{
                "entry_id": "example",
                "field": "license",
                "kind": "candidate-available",
                "catalog_value": "NOASSERTION",
                "upstream_value": "MIT",
            }],
        }
        schema_path = Path(__file__).resolve().parents[1] / "schemas/github-metadata-report.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(list(validator.iter_errors(report)), [])


if __name__ == "__main__":
    unittest.main()
