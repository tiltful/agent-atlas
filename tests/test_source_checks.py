"""Tests for bounded, source-aware freshness checks."""
import hashlib
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from unittest.mock import MagicMock, patch

from scripts import check_sources


class SourceCollectionTests(unittest.TestCase):
    def test_collect_sources_deduplicates_urls_and_preserves_claim_references(self):
        entries = [
            {
                "id": "alpha",
                "upstream": "https://example.com/project",
                "evidence": ["https://example.com/project", "https://example.com/docs"],
                "install": {"instructions": "https://example.com/install"},
                "claim_evidence": [
                    {"claim": "Capability claim", "sources": ["https://example.com/claim"]}
                ],
                "claim_reviews": [
                    {"claim": "Reviewed claim", "sources": ["https://example.com/review"]}
                ],
                "compatibility": {"host-a": {"evidence": ["https://example.com/docs"]}},
            },
            {
                "id": "beta",
                "upstream": "https://example.com/project",
                "relationship_evidence": [
                    {"relationship": "requires", "target": "alpha", "evidence": ["https://example.com/requires"]}
                ],
            },
        ]
        result = check_sources.collect_sources(entries)
        by_url = {item["url"]: item for item in result}
        self.assertEqual(len(result), 6)
        self.assertEqual(
            by_url["https://example.com/claim"]["references"],
            [{"entry_id": "alpha", "field": "claim_evidence[0].sources"}],
        )
        self.assertEqual(
            by_url["https://example.com/review"]["references"],
            [{"entry_id": "alpha", "field": "claim_reviews[0].sources"}],
        )
        self.assertEqual(
            by_url["https://example.com/project"]["references"],
            [
                {"entry_id": "alpha", "field": "evidence"},
                {"entry_id": "alpha", "field": "upstream"},
                {"entry_id": "beta", "field": "upstream"},
            ],
        )
        self.assertEqual(
            by_url["https://example.com/docs"]["references"],
            [
                {"entry_id": "alpha", "field": "compatibility.host-a.evidence"},
                {"entry_id": "alpha", "field": "evidence"},
            ],
        )


class SourceCheckTests(unittest.TestCase):

    def test_generated_report_matches_schema(self):
        report = {
            "format": "agent-atlas-source-check-report",
            "format_version": 1,
            "generated_at": "2026-12-19T00:00:00+00:00",
            "policy": {
                "timeout_seconds": 12,
                "max_sample_bytes": 65536,
                "workers": 6,
                "method": "bounded GET",
                "limitations": "Reachability is not semantic verification.",
            },
            "summary": {
                "total": 1,
                "reachable": 1,
                "restricted": 0,
                "not_found": 0,
                "http_error": 0,
                "network_error": 0,
                "unsafe_url": 0,
            },
            "sources": [{
                "url": "https://example.com/",
                "outcome": "reachable",
                "checked_at": "2026-12-19T00:00:00+00:00",
                "status_code": 200,
                "final_url": "https://example.com/",
                "content_type": "text/html",
                "sample_bytes": 4,
                "sample_sha256": hashlib.sha256(b"test").hexdigest(),
                "error": None,
                "references": [{"entry_id": "alpha", "field": "evidence"}],
                "baseline_state": "not-compared",
            }],
        }
        schema = json.loads((Path(__file__).resolve().parents[1] / "schemas/source-check-report.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(list(validator.iter_errors(report)), [])


    def test_rejects_nonstandard_ports_before_dns_lookup(self):
        with self.assertRaises(check_sources.UnsafeSourceError):
            check_sources.assert_public_http_url("https://example.com:8443/source")

    def test_rejects_loopback_and_embedded_credentials(self):
        with self.assertRaises(check_sources.UnsafeSourceError):
            check_sources.assert_public_http_url("http://127.0.0.1/admin")
        with self.assertRaises(check_sources.UnsafeSourceError):
            check_sources.assert_public_http_url("https://user:pass@example.com/")

    def test_classifies_http_statuses(self):
        self.assertEqual(check_sources.classify_http_status(200), "reachable")
        self.assertEqual(check_sources.classify_http_status(302), "reachable")
        self.assertEqual(check_sources.classify_http_status(401), "restricted")
        self.assertEqual(check_sources.classify_http_status(403), "restricted")
        self.assertEqual(check_sources.classify_http_status(404), "not_found")
        self.assertEqual(check_sources.classify_http_status(503), "http_error")

    @patch("scripts.check_sources.assert_public_http_url")
    @patch("scripts.check_sources.build_opener")
    def test_reads_only_bounded_sample_and_fingerprints_it(self, build_opener, assert_public):
        response = MagicMock()
        response.status = 206
        response.headers = {"Content-Type": "text/plain"}
        response.geturl.return_value = "https://example.com/source"
        response.read.return_value = b"bounded sample"
        response.__enter__.return_value = response
        opener = MagicMock()
        opener.open.return_value = response
        build_opener.return_value = opener

        result = check_sources.check_one(
            {"url": "https://example.com/source", "references": []},
            timeout=3,
            max_bytes=32,
        )
        self.assertEqual(result["outcome"], "reachable")
        self.assertEqual(result["sample_bytes"], len(b"bounded sample"))
        self.assertEqual(result["sample_sha256"], hashlib.sha256(b"bounded sample").hexdigest())
        request = opener.open.call_args.args[0]
        self.assertEqual(request.get_header("Range"), "bytes=0-31")
        self.assertEqual(opener.open.call_args.kwargs["timeout"], 3)

    @patch("scripts.check_sources.assert_public_http_url")
    @patch("scripts.check_sources.build_opener", side_effect=check_sources.URLError("temporary DNS failure"))
    def test_transient_network_failure_is_not_treated_as_claim_contradiction(self, _build_opener, _assert_public):
        result = check_sources.check_one(
            {"url": "https://example.com/source", "references": [{"entry_id": "alpha", "field": "claim_reviews[0].sources"}]},
            timeout=1,
            max_bytes=64,
        )
        self.assertEqual(result["outcome"], "network_error")
        self.assertIn("temporary DNS failure", result["error"])
        self.assertEqual(result["sample_sha256"], None)

    @patch("scripts.check_sources.assert_public_http_url", side_effect=check_sources.UnsafeSourceError("private destination"))
    def test_rejects_unsafe_destination_without_opening_it(self, _assert_public):
        result = check_sources.check_one(
            {"url": "http://127.0.0.1/admin", "references": []},
            timeout=1,
            max_bytes=64,
        )
        self.assertEqual(result["outcome"], "unsafe_url")
        self.assertIn("private destination", result["error"])

    def test_baseline_comparison_detects_redirect_changes(self):
        results = [{
            "url": "https://example.com/old",
            "final_url": "https://example.com/new",
            "sample_sha256": "same",
        }]
        baseline = {"sources": [{
            "url": "https://example.com/old",
            "final_url": "https://example.com/old",
            "sample_sha256": "same",
        }]}
        check_sources.compare_baseline(results, baseline)
        self.assertEqual(results[0]["baseline_state"], "redirect-changed")

    def test_source_review_queue_flags_only_sources_needing_attention(self):
        from scripts.build_source_review_queue import build_review_queue
        report = {
            "format": "agent-atlas-source-check-report",
            "format_version": 1,
            "generated_at": "2026-12-20T00:00:00+00:00",
            "sources": [
                {"url": "https://example.com/ok", "final_url": "https://example.com/ok", "outcome": "reachable", "status_code": 200, "baseline_state": "unchanged", "references": [{"entry_id": "alpha", "field": "claim_reviews[0].sources"}]},
                {"url": "https://example.com/changed", "final_url": "https://example.com/changed", "outcome": "reachable", "status_code": 200, "baseline_state": "sample-changed", "references": [{"entry_id": "beta", "field": "claim_evidence[0].sources"}]},
                {"url": "https://example.com/moved", "final_url": "https://example.com/new", "outcome": "reachable", "status_code": 200, "baseline_state": "redirect-changed", "references": [{"entry_id": "gamma", "field": "upstream"}]},
                {"url": "https://example.com/missing", "final_url": "https://example.com/missing", "outcome": "not_found", "status_code": 404, "baseline_state": "not-compared", "references": [{"entry_id": "delta", "field": "evidence"}]},
                {"url": "https://example.com/unsafe", "final_url": None, "outcome": "unsafe_url", "status_code": None, "baseline_state": "not-compared", "references": [{"entry_id": "epsilon", "field": "install.instructions"}]},
            ],
        }
        queue = build_review_queue(report, generated_at="2026-12-20T00:01:00+00:00")
        self.assertEqual(queue["summary"], {"total": 4, "high": 2, "medium": 2, "low": 0})
        self.assertEqual({item["url"] for item in queue["items"]}, {
            "https://example.com/changed", "https://example.com/moved",
            "https://example.com/missing", "https://example.com/unsafe",
        })
        self.assertTrue(all(item["review_required"] for item in queue["items"]))
        self.assertTrue(all("assessment" not in item for item in queue["items"]))
        schema = json.loads((Path(__file__).resolve().parents[1] / "schemas/source-review-queue.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(list(validator.iter_errors(queue)), [])

    def test_baseline_comparison_marks_new_unchanged_changed_and_unknown(self):
        results = [
            {"url": "https://example.com/a", "final_url": "https://example.com/a", "sample_sha256": "same"},
            {"url": "https://example.com/b", "final_url": "https://example.com/b", "sample_sha256": "new"},
            {"url": "https://example.com/c", "final_url": "https://example.com/c", "sample_sha256": None},
        ]
        baseline = {
            "sources": [
                {"url": "https://example.com/a", "final_url": "https://example.com/a", "sample_sha256": "same"},
                {"url": "https://example.com/b", "final_url": "https://example.com/b", "sample_sha256": "old"},
                {"url": "https://example.com/c", "final_url": "https://example.com/c", "sample_sha256": "old"},
            ]
        }
        check_sources.compare_baseline(results, baseline)
        self.assertEqual([item["baseline_state"] for item in results], ["unchanged", "sample-changed", "not-comparable"])

        new = [{"url": "https://example.com/new", "sample_sha256": "fresh"}]
        check_sources.compare_baseline(new, baseline)
        self.assertEqual(new[0]["baseline_state"], "new")


if __name__ == "__main__":
    unittest.main()
