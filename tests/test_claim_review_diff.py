import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from scripts.diff_claim_reviews import compare_reports

ROOT = Path(__file__).resolve().parents[1]

class ClaimReviewDiffTests(unittest.TestCase):
    def test_detects_added_updated_removed_and_unchanged(self):
        old = {"generated_on":"2026-12-19","claims":[
            {"entry_id":"a","claim":"Stable","assessment":"confirmed","sources":["https://x.test/a"]},
            {"entry_id":"a","claim":"Changed","assessment":"unknown","sources":["https://x.test/b"]},
            {"entry_id":"b","claim":"Removed","assessment":"unknown","sources":[]}]}
        new = {"generated_on":"2026-12-20","claims":[
            {"entry_id":"a","claim":"Stable","assessment":"confirmed","sources":["https://x.test/a"]},
            {"entry_id":"a","claim":"Changed","assessment":"confirmed","sources":["https://x.test/c"]},
            {"entry_id":"c","claim":"Added","assessment":"unreviewed","sources":[]}]}
        result = compare_reports(new, old, "2026-12-20")
        self.assertEqual(result["summary"], {"total":3,"claim-added":1,"claim-updated":1,"claim-removed":1})
        update = next(x for x in result["changes"] if x["change_type"] == "claim-updated")
        self.assertEqual(update["changed_fields"], ["assessment","sources"])
        self.assertTrue(all(x["review_required"] for x in result["changes"]))
        self.assertIn("does not fetch sources", result["limitations"])

    def test_assessment_change_is_not_auto_verified(self):
        result = compare_reports({"claims":[{"entry_id":"a","claim":"X","assessment":"confirmed"}]},
                                 {"claims":[{"entry_id":"a","claim":"X","assessment":"unknown"}]})
        self.assertTrue(result["changes"][0]["review_required"])
        self.assertIn("not proof", result["changes"][0]["recommended_action"])

    def test_output_matches_schema(self):
        result = compare_reports({"generated_on":"2026-12-20","claims":[{"entry_id":"a","claim":"X"}]},
                                 {"generated_on":"2026-12-19","claims":[]}, "2026-12-20")
        schema = json.loads((ROOT / "schemas/claim-review-diff.schema.json").read_text())
        self.assertEqual(list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(result)), [])

if __name__ == "__main__":
    unittest.main()
