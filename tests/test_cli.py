"""Smoke tests for the Agent Atlas CLI."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts" / "atlas.py"


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )


class AtlasCliTests(unittest.TestCase):
    def test_list_json_returns_registry(self):
        result = run_cli("list", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertGreaterEqual(len(data), 24)

    def test_search_finds_cloudflare(self):
        result = run_cli("search", "durable objects", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(any(item["id"] == "cloudflare-agent-skills" for item in json.loads(result.stdout)))

    def test_show_unknown_id_fails(self):
        result = run_cli("show", "not-a-real-entry")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Unknown catalog ID", result.stderr)

    def test_plan_requires_explicit_unverified_acknowledgements(self):
        result = run_cli("plan", "--agent", "claude-code", "cloudflare-agent-skills")
        self.assertEqual(result.returncode, 2)
        self.assertIn("--allow-unverified", result.stderr)
        self.assertIn("--acknowledge-risk", result.stderr)

    def test_plan_can_emit_review_only_json_after_acknowledgement(self):
        result = run_cli(
            "plan", "--agent", "claude-code", "--allow-unverified",
            "--acknowledge-risk", "cloudflare-agent-skills",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = json.loads(result.stdout)
        self.assertEqual(plan["execution"], "plan-only")
        self.assertTrue(plan["approval_required"])
        self.assertEqual(plan["selected"][0]["id"], "cloudflare-agent-skills")


if __name__ == "__main__":
    unittest.main()
