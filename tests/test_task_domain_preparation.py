import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from scripts.prepare import build_preparation_plan


ROOT = Path(__file__).resolve().parents[1]
TASK_DIR = ROOT / "examples" / "task-briefs"
TASK_SCHEMA = ROOT / "schemas" / "task-brief.schema.json"
PLAN_SCHEMA = ROOT / "schemas" / "preparation-plan.schema.json"
REGISTRY = json.loads((ROOT / "registry" / "entries.json").read_text(encoding="utf-8"))
PLATFORMS = json.loads((ROOT / "platforms" / "capabilities.json").read_text(encoding="utf-8"))
CAPABILITIES = json.loads((ROOT / "registry" / "capabilities.json").read_text(encoding="utf-8"))


class TaskDomainPreparationTests(unittest.TestCase):
    HOSTS = {
        "backend": "codex",
        "frontend": "claude-code",
        "devops": "gemini-cli",
        "research": "chatgpt",
        "design": "opencode",
        "security": "cline",
    }

    def test_all_domain_briefs_produce_valid_approval_gated_plans(self):
        plan_validator = Draft202012Validator(
            json.loads(PLAN_SCHEMA.read_text(encoding="utf-8")),
            format_checker=FormatChecker(),
        )
        task_files = sorted(TASK_DIR.glob("*.json"))
        self.assertEqual({path.stem for path in task_files}, set(self.HOSTS))

        for task_path in task_files:
            with self.subTest(task=task_path.stem):
                task = json.loads(task_path.read_text(encoding="utf-8"))
                required = sorted(item["id"] for item in task["task"]["required_capabilities"])
                environment = {
                    "format": "agent-atlas-environment-inventory",
                    "format_version": 1,
                    "observed_at": "2026-12-20T00:00:00Z",
                    "project": {
                        "name": f"synthetic-{task_path.stem}-fixture",
                        "stack": [],
                    },
                    "host": {"id": self.HOSTS[task_path.stem]},
                }
                plan = build_preparation_plan(task, environment, REGISTRY, PLATFORMS, CAPABILITIES)
                errors = list(plan_validator.iter_errors(plan))
                self.assertEqual(errors, [], "\n".join(error.message for error in errors))
                self.assertEqual(plan["coverage"]["required"], required)
                self.assertEqual(plan["coverage"]["gaps"], required)
                self.assertIs(plan["safety"]["automatic_installation"], False)
                self.assertIs(plan["safety"]["approval_required"], True)
                self.assertIsNone(plan["host"]["version"])
                self.assertIsNone(plan["host"]["surface"])
                self.assertTrue(any("Host version was not supplied" in warning for warning in plan["warnings"]))
                self.assertTrue(any("Host product surface was not supplied" in warning for warning in plan["warnings"]))


if __name__ == "__main__":
    unittest.main()
