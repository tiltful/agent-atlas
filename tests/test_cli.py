"""Smoke tests for the Agent Atlas CLI."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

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



    def test_adapters_lists_documented_host_formats(self):
        result = run_cli("adapters", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["format"], "agent-atlas-agent-adapters")
        self.assertIn("claude-code", [item["id"] for item in data["adapters"]])
        self.assertIn("cline", [item["id"] for item in data["adapters"]])

    def test_adapters_filters_by_platform(self):
        result = run_cli("adapters", "--platform", "gemini-cli", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual([item["id"] for item in data["adapters"]], ["gemini-cli"])

    def test_adapters_rejects_unknown_platform(self):
        result = run_cli("adapters", "--platform", "not-a-platform", "--json")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Unknown platform adapter", result.stderr)

    def test_teams_no_match_returns_stable_schema_valid_output(self):
        result = run_cli("teams", "--task", "a task with no capability aliases", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        output_schema = json.loads((ROOT / "schemas" / "agent-team-recommendation.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(list(Draft202012Validator(output_schema).iter_errors(data)), [])
        self.assertEqual(data["patterns"], [])
        self.assertEqual(data["execution"], "plan-only")

    def test_teams_recommends_backend_pattern_from_task_aliases(self):
        result = run_cli("teams", "--task", "Research and implement a Postgres backend API", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertIn("database-engineering", data["matched_capabilities"])
        self.assertIn("backend-development", data["matched_capabilities"])
        self.assertEqual(data["execution"], "plan-only")
        output_schema = json.loads((ROOT / "schemas" / "agent-team-recommendation.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(list(Draft202012Validator(output_schema).iter_errors(data)), [])
        self.assertFalse(data["patterns"][0]["host_subagent_support_verified"])
        self.assertTrue(any(item["id"] == "backend-platform" for item in data["patterns"]))

    def test_teams_accepts_explicit_capabilities(self):
        result = run_cli("teams", "--task", "custom task", "--capability", "security-review", "secure-coding", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["matched_capabilities"], ["secure-coding", "security-review"])
        output_schema = json.loads((ROOT / "schemas" / "agent-team-recommendation.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(list(Draft202012Validator(output_schema).iter_errors(data)), [])
        self.assertEqual(data["patterns"][0]["id"], "security-assessment")

    def test_teams_rejects_unknown_capability(self):
        result = run_cli("teams", "--task", "custom task", "--capability", "not-a-capability", "--json")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Unknown capability ID", result.stderr)

    def test_teams_rejects_non_positive_top(self):
        result = run_cli("teams", "--task", "backend", "--top", "0", "--json")
        self.assertEqual(result.returncode, 2)
        self.assertIn("--top must be greater than zero", result.stderr)

    def test_list_json_returns_registry(self):
        result = run_cli("list", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertGreaterEqual(len(data), 24)

    def test_recommend_finds_cloudflare_skill_with_explicit_research_opt_in(self):
        result = run_cli(
            "recommend", "--agent", "claude-code", "--task", "Cloudflare Workers",
            "--include-researching", "--json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertTrue(any(item["id"] == "cloudflare-agent-skills" for item in data))
        self.assertTrue(all("matched_terms" in item for item in data))

    def test_search_matches_capability_ids(self):
        result = run_cli("search", "database-engineering", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(any(item["id"] == "supabase-agent-skills" for item in json.loads(result.stdout)))

    def test_recommend_maps_task_language_to_capabilities(self):
        result = run_cli(
            "recommend", "--agent", "claude-code", "--task", "Postgres schema and database migration",
            "--include-researching", "--allow-unknown-compatibility", "--json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertTrue(any("database-engineering" in item["matched_capabilities"] for item in data))

    def test_recommend_maps_russian_task_language_to_capabilities(self):
        result = run_cli(
            "recommend", "--agent", "claude-code", "--task", "Нужны миграции базы данных PostgreSQL",
            "--include-researching", "--allow-unknown-compatibility", "--json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertTrue(any("database-engineering" in item["matched_capabilities"] for item in data))

    def test_recommend_excludes_unverified_by_default(self):
        result = run_cli("recommend", "--agent", "claude-code", "--task", "Cloudflare Workers", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), [])

    def test_recommend_excludes_unknown_compatibility_by_default(self):
        result = run_cli(
            "recommend", "--agent", "codex", "--task", "temporal knowledge graph",
            "--include-researching", "--json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), [])

    def test_recommend_rejects_unknown_platform(self):
        result = run_cli("recommend", "--agent", "not-a-platform", "--task", "cloudflare", "--json")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Unknown platform ID", result.stderr)

    def test_plan_includes_structured_security_metadata(self):
        result = run_cli(
            "plan", "--agent", "claude-code", "--allow-unverified", "--allow-unknown-compatibility", "--acknowledge-risk", "skills-cli",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = json.loads(result.stdout)
        selected = next(item for item in plan["selected"] if item["id"] == "skills-cli")
        self.assertIn("filesystem-write", selected["security"]["permission_classes"])
        self.assertTrue(selected["security"]["data_flows"])

    def test_recommend_exposes_structured_security_metadata(self):
        result = run_cli(
            "recommend", "--agent", "claude-code", "--task", "install skills",
            "--include-researching", "--allow-unknown-compatibility", "--json",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        item = next(item for item in data if item["id"] == "skills-cli")
        self.assertIn("filesystem-write", item["permission_classes"])
        self.assertTrue(item["data_flows"])

    def test_plan_rejects_unknown_platform(self):
        result = run_cli(
            "plan", "--agent", "not-a-platform", "--allow-unverified",
            "--allow-unknown-compatibility", "--acknowledge-risk", "cloudflare-agent-skills",
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("Unknown platform ID", result.stderr)

    def test_recommend_rejects_non_positive_top(self):
        result = run_cli("recommend", "--agent", "claude-code", "--task", "cloudflare", "--top", "0")
        self.assertEqual(result.returncode, 2)
        self.assertIn("--top must be greater than zero", result.stderr)

    def test_platforms_lists_native_platforms(self):
        result = run_cli("platforms", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertGreaterEqual(len(data), 5)
        self.assertTrue(any(item["id"] == "claude-code" for item in data))

    def test_search_accepts_grok_build_alias(self):
        result = run_cli("search", "skills", "--agent", "grok-build", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(any(item["id"] == "skills-cli" for item in json.loads(result.stdout)))

    def test_platform_alias_resolves_grok_build(self):
        result = run_cli("capabilities", "grok-build", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["id"], "cursor")
        self.assertEqual(data["name"], "Grok Build (formerly Cursor)")

    def test_capabilities_show_known_and_unknown_cells(self):
        result = run_cli("capabilities", "gemini-cli", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["id"], "gemini-cli")
        self.assertEqual(data["capabilities"]["skills"]["support"], "native")
        self.assertEqual(data["capabilities"]["worktree_isolation"]["support"], "unknown")

    def test_unknown_platform_fails(self):
        result = run_cli("capabilities", "not-a-platform")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Unknown platform ID", result.stderr)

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

    def test_plan_rejects_duplicate_ids(self):
        result = run_cli(
            "plan", "--agent", "claude-code", "--allow-unverified",
            "--acknowledge-risk", "cloudflare-agent-skills", "cloudflare-agent-skills",
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("duplicate selection", result.stderr)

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
