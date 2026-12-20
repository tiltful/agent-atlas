"""Tests for explicit, one-shot benchmark process execution."""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "benchmark_exec.py"


def run_cli(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=ROOT, text=True,
                          capture_output=True, check=False)


class BenchmarkExecutionTests(unittest.TestCase):
    def make_inputs(self, root):
        workspace = root / "workspace"
        workspace.mkdir()
        (workspace / ".atlas-benchmark-provenance.json").write_text(json.dumps({
            "snapshot_commit": "a" * 40,
            "snapshot_tree": "b" * 40,
            "snapshot_archive_sha256": "c" * 64,
            "workspace_sha256": hashlib.sha256().hexdigest(),
        }), encoding="utf-8")
        task = root / "task.json"
        task.write_text('{"task":"fixture"}', encoding="utf-8")
        adapter = root / "adapter.json"
        adapter.write_text(json.dumps({
            "format": "agent-atlas-benchmark-adapter",
            "format_version": 1,
            "adapter_id": "test.python",
            "agent_product": "Python test process",
            "command": [sys.executable, "-c", "print('adapter-ran')", "{task_brief}"],
            "environment_allowlist": [],
            "timeout_seconds": 10,
        }), encoding="utf-8")
        return workspace, task, adapter

    def arguments(self, workspace, task, adapter, output):
        return ("--adapter", str(adapter), "--workspace", str(workspace),
                "--task-brief", str(task), "--output-dir", str(output),
                "--run-id", "fixture-run", "--task-id", "fixture-task",
                "--condition", "control")

    def test_published_adapter_examples_validate_against_schema(self):
        schema = json.loads((ROOT / "schemas" / "benchmark-adapter.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        examples = sorted((ROOT / "examples" / "benchmark-adapters").glob("*.json"))
        self.assertGreaterEqual(len(examples), 3)
        supported_placeholders = {"workspace", "task_brief", "run_id", "task_id", "condition"}
        for path in examples:
            with self.subTest(adapter=path.name):
                adapter = json.loads(path.read_text(encoding="utf-8"))
                errors = list(validator.iter_errors(adapter))
                self.assertEqual(errors, [], "; ".join(error.message for error in errors))
                for token in adapter["command"]:
                    placeholders = set(re.findall(r"\{([^{}]+)\}", token))
                    self.assertLessEqual(placeholders, supported_placeholders)

    def test_preview_does_not_launch_or_consume_workspace(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            workspace, task, adapter = self.make_inputs(root)
            output = root / "evidence"
            result = run_cli(*self.arguments(workspace, task, adapter, output))
            self.assertEqual(result.returncode, 0, result.stderr)
            plan = json.loads(result.stdout)
            self.assertEqual(plan["execution"], "not-started")
            self.assertFalse(output.exists())
            self.assertFalse((workspace / ".atlas-benchmark-execution-started.json").exists())

    def test_explicit_execution_captures_logs_and_consumes_workspace(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            workspace, task, adapter = self.make_inputs(root)
            output = root / "evidence"
            result = run_cli(*self.arguments(workspace, task, adapter, output), "--execute", "--yes")
            self.assertEqual(result.returncode, 0, result.stderr)
            record = json.loads((output / "execution.json").read_text(encoding="utf-8"))
            self.assertEqual(record["execution"], "completed")
            self.assertEqual(record["return_code"], 0)
            self.assertIn("adapter-ran", (output / "stdout.log").read_text(encoding="utf-8"))
            self.assertTrue((workspace / ".atlas-benchmark-execution-started.json").is_file())
            again = run_cli(*self.arguments(workspace, task, adapter, root / "second"), "--execute", "--yes")
            self.assertEqual(again.returncode, 2)
            self.assertIn("already been used", again.stderr)

    def test_nonzero_agent_exit_is_recorded_as_failed(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            workspace, task, adapter = self.make_inputs(root)
            config = json.loads(adapter.read_text(encoding="utf-8"))
            config["command"] = [sys.executable, "-c", "raise SystemExit(7)"]
            adapter.write_text(json.dumps(config), encoding="utf-8")
            output = root / "evidence"
            result = run_cli(*self.arguments(workspace, task, adapter, output), "--execute", "--yes")
            self.assertEqual(result.returncode, 1)
            record = json.loads((output / "execution.json").read_text(encoding="utf-8"))
            self.assertEqual(record["execution"], "failed")
            self.assertEqual(record["return_code"], 7)
            self.assertFalse(record["timed_out"])

    def test_timeout_is_recorded_as_failed(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            workspace, task, adapter = self.make_inputs(root)
            config = json.loads(adapter.read_text(encoding="utf-8"))
            config["command"] = [sys.executable, "-c", "import time; time.sleep(3)"]
            config["timeout_seconds"] = 1
            adapter.write_text(json.dumps(config), encoding="utf-8")
            output = root / "evidence"
            result = run_cli(*self.arguments(workspace, task, adapter, output), "--execute", "--yes")
            self.assertEqual(result.returncode, 1)
            record = json.loads((output / "execution.json").read_text(encoding="utf-8"))
            self.assertEqual(record["execution"], "failed")
            self.assertTrue(record["timed_out"])
            self.assertIsNone(record["return_code"])

    def test_task_brief_can_be_passed_to_stdin_without_shell(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            workspace, task, adapter = self.make_inputs(root)
            config = json.loads(adapter.read_text(encoding="utf-8"))
            config["command"] = [sys.executable, "-c", "import sys; print(sys.stdin.read())"]
            config["stdin_task_brief"] = True
            adapter.write_text(json.dumps(config), encoding="utf-8")
            output = root / "evidence"
            result = run_cli(*self.arguments(workspace, task, adapter, output), "--execute", "--yes")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('{"task":"fixture"}', (output / "stdout.log").read_text(encoding="utf-8"))
            record = json.loads((output / "execution.json").read_text(encoding="utf-8"))
            self.assertTrue(record["stdin_task_brief"])

    def test_modified_workspace_is_rejected_before_launch(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            workspace, task, adapter = self.make_inputs(root)
            (workspace / "changed.txt").write_text("modified", encoding="utf-8")
            output = root / "evidence"
            result = run_cli(*self.arguments(workspace, task, adapter, output), "--execute", "--yes")
            self.assertEqual(result.returncode, 2)
            self.assertIn("differs from its pristine snapshot", result.stderr)
            self.assertFalse(output.exists())
            self.assertFalse((workspace / ".atlas-benchmark-execution-started.json").exists())

    def test_unknown_command_placeholder_is_rejected_without_execution(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            workspace, task, adapter = self.make_inputs(root)
            config = json.loads(adapter.read_text(encoding="utf-8"))
            config["command"] = [sys.executable, "-c", "print('no')", "{unknown}"]
            adapter.write_text(json.dumps(config), encoding="utf-8")
            result = run_cli(*self.arguments(workspace, task, adapter, root / "evidence"))
            self.assertEqual(result.returncode, 2)
            self.assertIn("unsupported command placeholder", result.stderr)
            self.assertFalse((workspace / ".atlas-benchmark-execution-started.json").exists())


if __name__ == "__main__":
    unittest.main()
