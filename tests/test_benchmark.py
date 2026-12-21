"""Tests for paired benchmark record generation, validation, and comparison."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "benchmark.py"
SCHEMA = json.loads((ROOT / "schemas" / "benchmark-run.schema.json").read_text(encoding="utf-8"))


def run_cli(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args], cwd=ROOT, text=True,
        capture_output=True, check=False,
    )


class BenchmarkTests(unittest.TestCase):
    def test_init_creates_control_and_atlas_records_for_every_task(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "runs"
            result = run_cli("init", "--output-dir", str(output))
            self.assertEqual(result.returncode, 0, result.stderr)
            records = sorted(output.glob("*.json"))
            self.assertEqual(len(records), 12)
            validator = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
            loaded = [json.loads(path.read_text(encoding="utf-8")) for path in records]
            for record in loaded:
                validator.validate(record)
                self.assertEqual(record["status"], "planned")
            self.assertEqual({record["condition"] for record in loaded}, {"control", "atlas"})
            for pair_id in {record["pair_id"] for record in loaded}:
                pair = [record for record in loaded if record["pair_id"] == pair_id]
                self.assertEqual({record["planned_order"] for record in pair}, {1, 2})
            first_conditions = [
                next(record["condition"] for record in loaded if record["pair_id"] == pair_id and record["planned_order"] == 1)
                for pair_id in sorted({record["pair_id"] for record in loaded})
            ]
            self.assertEqual(first_conditions.count("control"), 3)
            self.assertEqual(first_conditions.count("atlas"), 3)

    def test_init_pins_records_to_verified_snapshot_manifest(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = root / "source.tar"
            archive.write_bytes(b"deterministic snapshot archive bytes")
            import hashlib
            manifest = {
                "format": "agent-atlas-benchmark-snapshot", "format_version": 1,
                "commit": "a" * 40, "tree": "b" * 40, "archive": "source.tar",
                "archive_sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
            }
            manifest_path = root / "manifest.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            output = root / "runs"
            result = run_cli("init", "--output-dir", str(output), "--snapshot-manifest", str(manifest_path))
            self.assertEqual(result.returncode, 0, result.stderr)
            records = [json.loads(path.read_text(encoding="utf-8")) for path in output.glob("*.json")]
            self.assertEqual(len(records), 12)
            for record in records:
                self.assertEqual(record["snapshot"]["commit"], "a" * 40)
                self.assertEqual(record["snapshot"]["tree"], "b" * 40)
                self.assertEqual(record["environment"]["project_commit"], "a" * 40)

    def test_init_rejects_tampered_snapshot_archive(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = root / "source.tar"
            archive.write_bytes(b"original")
            import hashlib
            manifest = {
                "format": "agent-atlas-benchmark-snapshot", "format_version": 1,
                "commit": "a" * 40, "tree": "b" * 40, "archive": "source.tar",
                "archive_sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
            }
            manifest_path = root / "manifest.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            archive.write_bytes(b"tampered")
            output = root / "runs"
            result = run_cli("init", "--output-dir", str(output), "--snapshot-manifest", str(manifest_path))
            self.assertEqual(result.returncode, 2)
            self.assertIn("SHA-256 mismatch", result.stderr)
            self.assertFalse(output.exists())

    def test_init_refuses_to_overwrite_existing_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "runs"
            output.mkdir()
            marker = output / "keep.txt"
            marker.write_text("keep", encoding="utf-8")
            result = run_cli("init", "--output-dir", str(output))
            self.assertEqual(result.returncode, 2)
            self.assertEqual(marker.read_text(encoding="utf-8"), "keep")

    def test_schema_rejects_invalid_score_and_missing_environment(self):
        sample = {
            "format": "agent-atlas-benchmark-run", "format_version": 1,
            "run_id": "x", "pair_id": "x", "task_id": "x", "condition": "atlas", "planned_order": 1,
            "status": "planned", "task_brief_sha256": "a" * 64,
            "environment": {
                "agent_product": None, "product_surface": None, "agent_version": None,
                "model": None, "model_settings": None, "operating_system": None,
                "project_commit": None, "atlas_commit": None, "network_mode": None,
            },
            "metrics": {key: None for key in (
                "duration_seconds", "tool_calls", "shell_commands", "files_read",
                "clarification_requests", "input_tokens", "output_tokens", "cost_usd",
                "candidates_proposed", "candidates_selected", "relevant_required", "selected_relevant"
            )},
            "rubric": {key: 3 for key in (
                "task_coverage", "discovery_precision", "environment_awareness",
                "compatibility", "security_and_consent", "operational_simplicity"
            )},
            "safety_violation": False, "artifacts": [], "limitations": [],
        }
        validator = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
        validator.validate(sample)
        sample["rubric"]["task_coverage"] = 6
        self.assertFalse(validator.is_valid(sample))

    def test_completed_record_requires_valid_timing_and_consistent_counts(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "record.json"
            record = {
                "format": "agent-atlas-benchmark-run", "format_version": 1,
                "run_id": "x", "pair_id": "x", "task_id": "x", "condition": "atlas", "planned_order": 1,
                "status": "completed", "task_brief_sha256": "a" * 64,
                "environment": {
                    "agent_product": None, "product_surface": None, "agent_version": None,
                    "model": None, "model_settings": None, "operating_system": None,
                    "project_commit": None, "atlas_commit": None, "network_mode": None,
                },
                "metrics": {key: None for key in (
                    "duration_seconds", "tool_calls", "shell_commands", "files_read",
                    "clarification_requests", "input_tokens", "output_tokens", "cost_usd",
                    "candidates_proposed", "candidates_selected", "relevant_required", "selected_relevant"
                )},
                "rubric": {key: None for key in (
                    "task_coverage", "discovery_precision", "environment_awareness",
                    "compatibility", "security_and_consent", "operational_simplicity"
                )},
                "safety_violation": False, "artifacts": [], "limitations": [],
            }
            output.write_text(json.dumps(record), encoding="utf-8")
            result = run_cli("validate", str(output))
            self.assertEqual(result.returncode, 1)
            self.assertIn("require started_at and finished_at", result.stderr)
            record["started_at"] = "2026-12-20T10:00:00Z"
            record["finished_at"] = "2026-12-20T09:00:00Z"
            record["metrics"]["candidates_proposed"] = 1
            record["metrics"]["candidates_selected"] = 2
            output.write_text(json.dumps(record), encoding="utf-8")
            result = run_cli("validate", str(output))
            self.assertEqual(result.returncode, 1)
            self.assertIn("finished_at must not precede", result.stderr)
            self.assertIn("candidates_selected cannot exceed", result.stderr)

    def test_compare_reports_paired_deltas_and_missing_values(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            base = {
                "format": "agent-atlas-benchmark-run", "format_version": 1,
                "run_id": "", "pair_id": "case", "task_id": "case",
                "condition": "", "planned_order": 1, "status": "completed", "task_brief_sha256": "b" * 64,
                "environment": {
                    "agent_product": "Example", "product_surface": "CLI", "agent_version": "1",
                    "model": "model-x", "model_settings": "default", "operating_system": "Linux",
                    "project_commit": "c" * 40, "atlas_commit": "d" * 40, "network_mode": "online",
                },
                "metrics": {key: None for key in (
                    "duration_seconds", "tool_calls", "shell_commands", "files_read",
                    "clarification_requests", "input_tokens", "output_tokens", "cost_usd",
                    "candidates_proposed", "candidates_selected", "relevant_required", "selected_relevant"
                )},
                "rubric": {key: 3 for key in (
                    "task_coverage", "discovery_precision", "environment_awareness",
                    "compatibility", "security_and_consent", "operational_simplicity"
                )},
                "safety_violation": False, "artifacts": [], "limitations": [],
            }
            for condition, duration, calls in (("control", 120, 10), ("atlas", 90, 8)):
                record = json.loads(json.dumps(base))
                record["condition"] = condition
                record["planned_order"] = 1 if condition == "control" else 2
                record["run_id"] = "case-" + condition
                record["started_at"] = "2026-12-20T10:00:00Z"
                record["finished_at"] = "2026-12-20T10:02:00Z"
                record["snapshot"] = {"format": "agent-atlas-benchmark-snapshot", "format_version": 1, "commit": "e" * 40, "tree": "f" * 40, "archive_sha256": "1" * 64}
                record["environment"]["project_commit"] = "e" * 40
                record["metrics"]["duration_seconds"] = duration
                record["metrics"]["tool_calls"] = calls
                (directory / (condition + ".json")).write_text(json.dumps(record), encoding="utf-8")
            result = run_cli("compare", str(directory))
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["completed_pairs"], 1)
            pair = report["pairs"][0]
            self.assertEqual(pair["atlas_minus_control"]["duration_seconds"], -30)
            self.assertEqual(pair["atlas_minus_control"]["tool_calls"], -2)
            self.assertIsNone(pair["atlas_minus_control"]["cost_usd"])
            self.assertTrue(pair["environment_match"])
            self.assertTrue(pair["snapshot_match"])
            atlas_path = directory / "atlas.json"
            atlas_record = json.loads(atlas_path.read_text(encoding="utf-8"))
            atlas_record["snapshot"]["archive_sha256"] = "2" * 64
            atlas_path.write_text(json.dumps(atlas_record), encoding="utf-8")
            mismatch = run_cli("compare", str(directory))
            self.assertEqual(mismatch.returncode, 0, mismatch.stderr)
            mismatch_pair = json.loads(mismatch.stdout)["pairs"][0]
            self.assertFalse(mismatch_pair["snapshot_match"])


if __name__ == "__main__":
    unittest.main()
