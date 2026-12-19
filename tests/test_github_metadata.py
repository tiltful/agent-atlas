"""Tests for repository-level GitHub metadata audits."""
import json
import unittest
from unittest.mock import patch
from pathlib import Path
from urllib.request import Request

from jsonschema import Draft202012Validator, FormatChecker

from scripts import check_github_metadata


class GitHubMetadataTests(unittest.TestCase):
    def test_extracts_repository_from_root_and_subdirectory_urls(self):
        self.assertEqual(check_github_metadata.extract_github_repo("https://github.com/microsoft/playwright-mcp"), "microsoft/playwright-mcp")
        self.assertEqual(check_github_metadata.extract_github_repo("https://github.com/anthropics/skills/tree/main/skills/frontend-design"), "anthropics/skills")
        self.assertEqual(check_github_metadata.extract_github_repo("https://github.com/example/project.git"), "example/project")
        self.assertIsNone(check_github_metadata.extract_github_repo("https://example.com/project"))
        self.assertIsNone(check_github_metadata.extract_github_repo("http://github.com/example/project"))
        self.assertIsNone(check_github_metadata.extract_github_repo("https://github.com:444/example/project"))
        self.assertIsNone(check_github_metadata.extract_github_repo("https://user@github.com/example/project"))

    def test_api_redirects_must_stay_on_canonical_https_origin(self):
        handler = check_github_metadata.ApiRedirectHandler()
        request = Request("https://api.github.com/repos/example/project")
        for target in (
            "http://api.github.com/repos/example/project",
            "https://api.github.com:8443/repos/example/project",
            "https://user@api.github.com/repos/example/project",
            "https://example.com/repos/example/project",
        ):
            with self.subTest(target=target):
                with self.assertRaises(check_github_metadata.UnsafeRedirectError):
                    handler.redirect_request(request, None, 302, "Found", {}, target)

        redirected = handler.redirect_request(
            request, None, 301, "Moved", {}, "https://api.github.com/repos/example/renamed"
        )
        self.assertIsNotNone(redirected)
        self.assertEqual(redirected.full_url, "https://api.github.com/repos/example/renamed")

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


    @patch("scripts.check_github_metadata.fetch_json")
    def test_check_repository_records_repository_metadata_without_a_release(self, fetch):
        fetch.side_effect = [
            (200, {
                "html_url": "https://github.com/example/project",
                "default_branch": "main",
                "license": {"spdx_id": "MIT", "name": "MIT License"},
                "archived": False,
                "pushed_at": "2026-12-18T00:00:00Z",
                "updated_at": "2026-12-18T00:00:00Z",
            }, None),
            (404, None, "HTTP 404: Not Found"),
        ]
        result = check_github_metadata.check_repository(
            {"repository": "example/project", "entry_ids": ["example"]},
            token=None,
            timeout=2,
        )
        self.assertEqual(result["outcome"], "checked")
        self.assertEqual(result["observed"]["license_spdx_id"], "MIT")
        self.assertIsNone(result["observed"]["latest_release"])

    @patch("scripts.check_github_metadata.fetch_json", return_value=(403, None, "HTTP 403: rate limit"))
    def test_check_repository_records_rate_limit_without_failing_report(self, _fetch):
        result = check_github_metadata.check_repository(
            {"repository": "example/project", "entry_ids": ["example"]},
            token=None,
            timeout=2,
        )
        self.assertEqual(result["outcome"], "rate_limited")
        self.assertIsNone(result["observed"])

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
