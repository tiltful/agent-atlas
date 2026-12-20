"""Tests for host-neutral task briefs and observed environment preparation plans."""
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from scripts.prepare import build_preparation_plan, validate_document


ROOT = Path(__file__).resolve().parents[1]


def load_json(path: str):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class PreparationPlanTests(unittest.TestCase):
    def setUp(self):
        self.entries = load_json("registry/entries.json")
        self.platforms = load_json("platforms/capabilities.json")
        self.capabilities = load_json("registry/capabilities.json")
        self.task = {
            "format": "agent-atlas-task-brief",
            "format_version": 1,
            "task": {
                "outcome": "Implement a tested backend change",
                "required_capabilities": [{
                    "id": "backend-development",
                    "reason": "The task changes backend behavior.",
                    "priority": "high",
                    "acceptance_criteria": ["Relevant tests pass"],
                }],
                "constraints": {"project_scope": "project"},
                "deliverables": ["Code and tests"],
                "non_goals": [],
            },
        }
        self.environment = {
            "format": "agent-atlas-environment-inventory",
            "format_version": 1,
            "observed_at": "2026-12-19T12:00:00Z",
            "project": {
                "name": "sample-service",
                "stack": ["Go"],
                "instruction_files": [],
                "configuration_files": [],
                "local_scripts": [],
                "integrations": [],
            },
            "host": {
                "id": "codex",
                "surface": "CLI",
                "native_capabilities": [],
                "available_tools": [],
            },
        }

    def build(self, task=None, environment=None, entries=None):
        return build_preparation_plan(
            task or self.task,
            environment or self.environment,
            self.entries if entries is None else entries,
            self.platforms,
            self.capabilities,
        )

    def validate_plan(self, plan):
        schema = load_json("schemas/preparation-plan.schema.json")
        Draft202012Validator(schema, format_checker=FormatChecker()).validate(plan)

    def test_examples_match_their_schemas(self):
        validate_document(load_json("examples/task-brief.example.json"), ROOT / "schemas" / "task-brief.schema.json", "task brief")
        validate_document(load_json("examples/environment-inventory.example.json"), ROOT / "schemas" / "environment-inventory.schema.json", "environment inventory")
        self.validate_plan(load_json("examples/preparation-plan.example.json"))

    def test_task_brief_is_host_neutral(self):
        invalid = json.loads(json.dumps(self.task))
        invalid["host"] = {"id": "codex"}
        with self.assertRaises(ValueError):
            validate_document(invalid, ROOT / "schemas" / "task-brief.schema.json", "task brief")

    def test_environment_rejects_unobserved_claims(self):
        invalid = json.loads(json.dumps(self.environment))
        invalid["host"]["native_capabilities"] = [{
            "id": "backend-development",
            "source": "guessed from product name",
            "observed": False,
        }]
        with self.assertRaises(ValueError):
            validate_document(invalid, ROOT / "schemas" / "environment-inventory.schema.json", "environment inventory")

    def test_native_coverage_produces_a_valid_no_additions_plan(self):
        environment = json.loads(json.dumps(self.environment))
        environment["host"]["native_capabilities"] = [{
            "id": "backend-development",
            "source": "Observed active host file and terminal tools",
            "observed": True,
        }]
        plan = self.build(environment=environment)
        self.validate_plan(plan)
        self.assertEqual(plan["decision"], "no-additions-needed")
        self.assertEqual(plan["coverage"]["gaps"], [])
        self.assertEqual(plan["capability_decisions"][0]["action"], "no-change")
        self.assertFalse(plan["safety"]["automatic_installation"])
        self.assertTrue(plan["safety"]["approval_required"])

    def test_same_host_neutral_brief_resolves_differently_for_two_hosts(self):
        codex_environment = json.loads(json.dumps(self.environment))
        codex_environment["host"]["native_capabilities"] = [{
            "id": "backend-development",
            "source": "Observed Codex CLI tools",
            "observed": True,
        }]
        claude_environment = json.loads(json.dumps(self.environment))
        claude_environment["host"]["id"] = "claude-code"
        codex_plan = self.build(environment=codex_environment)
        claude_plan = self.build(environment=claude_environment)
        self.assertEqual(codex_plan["task"], claude_plan["task"])
        self.assertEqual(codex_plan["coverage"]["gaps"], [])
        self.assertEqual(claude_plan["coverage"]["gaps"], ["backend-development"])
        self.assertEqual(codex_plan["host"]["id"], "codex")
        self.assertEqual(claude_plan["host"]["id"], "claude-code")

    def test_project_configuration_and_successful_local_script_are_not_duplicated(self):
        task = json.loads(json.dumps(self.task))
        task["task"]["required_capabilities"][0]["id"] = "database-engineering"
        environment = json.loads(json.dumps(self.environment))
        environment["project"]["configuration_files"] = [{
            "path": "migrations/",
            "kind": "project-manifest",
            "scope": "project",
            "capabilities": ["database-engineering"],
            "observed": True,
        }]
        environment["project"]["local_scripts"] = [{
            "path": "scripts/db/migrate.sh",
            "description": "Migration and rollback runner",
            "capabilities": ["database-engineering"],
            "verification": "executed-successfully",
            "observed": True,
        }]
        plan = self.build(task=task, environment=environment)
        self.assertEqual(plan["coverage"]["gaps"], [])
        self.assertEqual(plan["coverage"]["covered_by_project_configuration"], ["database-engineering"])
        self.assertEqual(plan["coverage"]["covered_by_local_scripts"], ["database-engineering"])
        self.assertEqual(plan["capability_decisions"][0]["action"], "use-local-script")
        self.assertEqual(plan["capability_decisions"][0]["candidates"], [])

    def test_unverified_local_script_requires_review_before_duplicate_search(self):
        task = json.loads(json.dumps(self.task))
        task["task"]["required_capabilities"][0]["id"] = "database-engineering"
        environment = json.loads(json.dumps(self.environment))
        environment["project"]["local_scripts"] = [{
            "path": "scripts/db/migrate.sh",
            "description": "Migration runner observed in the project",
            "capabilities": ["database-engineering"],
            "verification": "not-tested",
            "observed": True,
        }]
        plan = self.build(task=task, environment=environment)
        self.assertEqual(plan["coverage"]["gaps"], [])
        self.assertEqual(plan["coverage"]["unverified_existing"], ["database-engineering"])
        self.assertEqual(plan["decision"], "research-required")
        self.assertEqual(plan["capability_decisions"][0]["action"], "review-existing")
        self.assertEqual(plan["capability_decisions"][0]["sources"][0]["status"], "unverified")
        self.assertEqual(plan["capability_decisions"][0]["candidates"], [])

    def test_installed_atlas_integration_is_reused(self):
        entry = next(item for item in self.entries if item.get("capabilities"))
        task = json.loads(json.dumps(self.task))
        task["task"]["required_capabilities"][0]["id"] = entry["capabilities"][0]
        environment = json.loads(json.dumps(self.environment))
        environment["project"]["integrations"] = [{
            "name": entry["name"],
            "source": entry["upstream"],
            "scope": "project",
            "capabilities": entry["capabilities"],
            "catalog_entry_id": entry["id"],
            "version": "observed-version",
            "verification": "smoke-tested",
            "observed": True,
        }]
        plan = self.build(task=task, environment=environment)
        self.assertEqual(plan["coverage"]["gaps"], [])
        self.assertIn(entry["capabilities"][0], plan["coverage"]["covered_by_installed_atlas_entries"])
        self.assertEqual(plan["capability_decisions"][0]["action"], "reuse-existing")

    def test_failed_local_script_does_not_claim_coverage(self):
        task = json.loads(json.dumps(self.task))
        task["task"]["required_capabilities"][0]["id"] = "database-engineering"
        environment = json.loads(json.dumps(self.environment))
        environment["project"]["local_scripts"] = [{
            "path": "scripts/db/migrate.sh",
            "description": "Migration runner that failed its smoke test",
            "capabilities": ["database-engineering"],
            "verification": "failed",
            "observed": True,
        }]
        plan = self.build(task=task, environment=environment, entries=[])
        self.assertEqual(plan["coverage"]["gaps"], ["database-engineering"])
        self.assertEqual(plan["capability_decisions"][0]["action"], "manual-fallback")

    def test_offline_constraint_blocks_network_dependent_candidates(self):
        task = json.loads(json.dumps(self.task))
        task["task"]["constraints"] = {"offline": True}
        candidate = {
            "id": "network-backend-skill",
            "name": "Network Backend Skill",
            "type": "skill",
            "summary": "Backend helper",
            "status": "researching",
            "capabilities": ["backend-development"],
            "last_checked": "2026-12-19",
            "compatibility": {"codex": {"level": "adapter", "surfaces": ["CLI"]}},
            "security": {
                "review_status": "not-reviewed",
                "permission_classes": ["network-egress"],
                "data_flows": [{"direction": "outbound", "data": "requests", "recipient": "remote service", "purpose": "API access", "optional": False}],
            },
            "license": "MIT",
            "maintenance": {"archived": False},
            "upstream": "https://example.test/network-backend-skill",
            "evidence": ["https://example.test/network-backend-skill/docs"],
        }
        plan = self.build(task=task, entries=[candidate])
        decision = plan["capability_decisions"][0]
        self.assertEqual(plan["decision"], "all-candidates-blocked")
        self.assertEqual(decision["action"], "manual-fallback")
        self.assertTrue(decision["candidates"][0]["blocked_by_constraints"])
        self.assertTrue(any("offline" in note for note in decision["candidates"][0]["constraint_notes"]))
        self.assertEqual(plan["selection_plans"], [])

    def test_existing_integration_with_unknown_network_permissions_is_not_assumed_offline_safe(self):
        task = json.loads(json.dumps(self.task))
        task["task"]["constraints"] = {"offline": True}
        environment = json.loads(json.dumps(self.environment))
        environment["project"]["integrations"] = [{
            "name": "Existing remote helper",
            "source": "project/mcp.json",
            "scope": "project",
            "capabilities": ["backend-development"],
            "verification": "smoke-tested",
            "observed": True,
        }]
        plan = self.build(task=task, environment=environment, entries=[])
        self.assertEqual(plan["coverage"]["unverified_existing"], ["backend-development"])
        self.assertEqual(plan["capability_decisions"][0]["action"], "review-existing")
        self.assertEqual(plan["decision"], "research-required")
        self.assertTrue(any("permission metadata is missing" in warning for warning in plan["warnings"]))

    def test_security_constraints_block_unreviewed_empty_permission_and_flow_lists(self):
        candidate = {
            "id": "unreviewed-empty-metadata",
            "name": "Unreviewed Empty Metadata",
            "type": "skill",
            "summary": "A candidate whose empty security arrays have not been reviewed",
            "status": "researching",
            "capabilities": ["backend-development"],
            "last_checked": "2026-12-19",
            "compatibility": {"codex": {"level": "adapter", "surfaces": ["CLI"]}},
            "security": {
                "review_status": "not-reviewed",
                "permission_classes": [],
                "data_flows": [],
            },
            "license": "MIT",
            "maintenance": {"archived": False},
            "upstream": "https://example.test/unreviewed-empty-metadata",
            "evidence": ["https://example.test/unreviewed-empty-metadata/docs"],
        }
        for constraints in ({"offline": True}, {"privacy": "sensitive"}):
            with self.subTest(constraints=constraints):
                task = json.loads(json.dumps(self.task))
                task["task"]["constraints"] = constraints
                plan = self.build(task=task, entries=[candidate])
                result = plan["capability_decisions"][0]["candidates"][0]
                self.assertTrue(result["blocked_by_constraints"])
                self.assertTrue(any("security review is incomplete" in note for note in result["constraint_notes"]))

    def test_sensitive_privacy_blocks_candidates_with_unassessed_data_flows(self):
        task = json.loads(json.dumps(self.task))
        task["task"]["constraints"] = {"privacy": "sensitive"}
        candidate = {
            "id": "unassessed-skill",
            "name": "Unassessed Skill",
            "type": "skill",
            "summary": "A candidate with no data-flow review",
            "status": "researching",
            "capabilities": ["backend-development"],
            "last_checked": "2026-12-19",
            "compatibility": {"codex": {"level": "adapter", "surfaces": ["CLI"]}},
            "security": {"review_status": "not-reviewed", "permission_classes": []},
            "license": "MIT",
            "maintenance": {"archived": False},
            "upstream": "https://example.test/unassessed-skill",
            "evidence": ["https://example.test/unassessed-skill/docs"],
        }
        plan = self.build(task=task, entries=[candidate])
        candidate_result = plan["capability_decisions"][0]["candidates"][0]
        self.assertTrue(candidate_result["blocked_by_constraints"])
        self.assertTrue(any("data-flow metadata" in note for note in candidate_result["constraint_notes"]))
        self.assertEqual(plan["decision"], "all-candidates-blocked")

    def test_candidate_target_form_is_derived_from_component_type(self):
        candidate = {
            "id": "backend-skill",
            "name": "Backend Skill",
            "type": "skill",
            "summary": "Backend helper",
            "status": "researching",
            "capabilities": ["backend-development"],
            "last_checked": "2026-12-19",
            "compatibility": {"codex": {"level": "adapter", "surfaces": ["CLI"]}},
            "security": {"review_status": "not-reviewed", "permission_classes": [], "data_flows": []},
            "license": "MIT",
            "maintenance": {"archived": False},
            "upstream": "https://example.test/backend-skill",
            "evidence": ["https://example.test/backend-skill/docs"],
        }
        plan = self.build(entries=[candidate])
        decision = plan["capability_decisions"][0]
        self.assertEqual(decision["action"], "research-candidate")
        self.assertEqual(decision["target_integration_form"], "on-demand-skill")
        self.assertEqual(decision["candidates"][0]["target_integration_form"], "on-demand-skill")
        self.assertEqual(decision["confidence"], "low")

    def test_task_can_prefer_project_instructions_for_a_gap(self):
        task = json.loads(json.dumps(self.task))
        task["task"]["required_capabilities"][0]["preferred_integration_form"] = "project-instructions"
        plan = self.build(task=task, entries=[])
        decision = plan["capability_decisions"][0]
        self.assertEqual(decision["action"], "add-project-instructions")
        self.assertEqual(decision["target_integration_form"], "project-instructions")

    def test_verified_skill_candidate_can_be_proposed_as_on_demand_skill(self):
        candidate = {
            "id": "verified-backend-skill",
            "name": "Verified Backend Skill",
            "type": "skill",
            "summary": "A verified backend helper",
            "status": "verified",
            "capabilities": ["backend-development"],
            "last_checked": "2026-12-19",
            "compatibility": {"codex": {"level": "adapter", "surfaces": ["CLI"]}},
            "security": {
                "review_status": "reviewed",
                "reviewed_version": "v1.0.0",
                "reviewed_on": "2026-12-19",
                "review_scope": "Fixture-only test record",
                "permission_classes": [],
                "data_flows": [],
            },
            "license": "MIT",
            "maintenance": {"latest_release": "v1.0.0", "last_meaningful_update": "2026-12-19", "archived": False},
            "upstream": "https://example.test/verified-backend-skill",
            "evidence": ["https://example.test/verified-backend-skill/docs"],
        }
        plan = self.build(entries=[candidate])
        decision = plan["capability_decisions"][0]
        self.assertEqual(decision["action"], "add-on-demand-skill")
        self.assertEqual(decision["target_integration_form"], "on-demand-skill")
        self.assertTrue(plan["safety"]["approval_required"])
        self.assertFalse(plan["safety"]["automatic_installation"])

    def test_no_catalog_candidate_is_a_valid_manual_fallback(self):
        plan = self.build(entries=[])
        self.assertEqual(plan["decision"], "no-catalog-candidate")
        self.assertEqual(plan["capability_decisions"][0]["action"], "manual-fallback")
        self.assertEqual(plan["capability_decisions"][0]["target_integration_form"], "manual-fallback")


    def test_six_task_briefs_run_across_three_synthetic_host_profiles(self):
        """Contract matrix only: these inventories are fixtures, not live host observations."""
        task_paths = sorted((ROOT / "examples" / "task-briefs").glob("*.json"))
        self.assertEqual(
            {path.stem for path in task_paths},
            {"backend", "design", "devops", "frontend", "research", "security"},
        )
        host_profiles = (
            ("codex", "CLI"),
            ("claude-code", "CLI"),
            ("gemini-cli", "CLI"),
        )
        for task_path in task_paths:
            task = json.loads(task_path.read_text(encoding="utf-8"))
            for host_id, surface in host_profiles:
                with self.subTest(task=task_path.stem, host=host_id):
                    environment = {
                        "format": "agent-atlas-environment-inventory",
                        "format_version": 1,
                        "observed_at": "2026-12-19T12:00:00Z",
                        "project": {
                            "name": f"synthetic-{task_path.stem}-project",
                            "stack": ["synthetic fixture"],
                            "instruction_files": [],
                            "configuration_files": [],
                            "local_scripts": [],
                            "integrations": [],
                        },
                        "host": {
                            "id": host_id,
                            "surface": surface,
                            "native_capabilities": [],
                            "available_tools": [],
                        },
                    }
                    first = self.build(task=task, environment=environment)
                    second = self.build(task=task, environment=environment)
                    self.validate_plan(first)
                    first.pop("generated_at")
                    second.pop("generated_at")
                    self.assertEqual(first, second, "preparation plans must be deterministic apart from timestamps")
                    self.assertEqual(first["host"]["id"], host_id)
                    self.assertEqual(
                        {item["id"] for item in first["task"]["required_capabilities"]},
                        {item["id"] for item in task["task"]["required_capabilities"]},
                    )
                    self.assertFalse(first["safety"]["automatic_installation"])
                    self.assertTrue(first["safety"]["approval_required"])
                    self.assertTrue(first["capability_decisions"])
                    covered = set().union(*(
                        set(values)
                        for key, values in first["coverage"].items()
                        if key.startswith("covered_by_")
                    ))
                    accounted = covered | set(first["coverage"]["unverified_existing"]) | set(first["coverage"]["gaps"])
                    self.assertEqual(
                        accounted,
                        {item["id"] for item in task["task"]["required_capabilities"]},
                    )


    def test_richer_synthetic_environment_fixtures_match_schema_and_run_all_briefs(self):
        inventory_paths = sorted((ROOT / "examples" / "environment-inventories").glob("*.json"))
        self.assertEqual(
            {path.stem for path in inventory_paths},
            {"backend-go", "frontend-web", "security-python"},
        )
        task_paths = sorted((ROOT / "examples" / "task-briefs").glob("*.json"))
        for inventory_path in inventory_paths:
            environment = load_json(str(inventory_path.relative_to(ROOT)))
            validate_document(
                environment,
                ROOT / "schemas" / "environment-inventory.schema.json",
                "environment inventory",
            )
            self.assertIn("synthetic-", environment["project"]["name"])
            for task_path in task_paths:
                task = load_json(str(task_path.relative_to(ROOT)))
                with self.subTest(inventory=inventory_path.stem, task=task_path.stem):
                    plan = self.build(task=task, environment=environment)
                    self.validate_plan(plan)
                    required = {item["id"] for item in task["task"]["required_capabilities"]}
                    covered = set().union(*(
                        set(values)
                        for key, values in plan["coverage"].items()
                        if key.startswith("covered_by_")
                    ))
                    accounted = covered | set(plan["coverage"]["unverified_existing"]) | set(plan["coverage"]["gaps"])
                    self.assertEqual(accounted, required)
                    self.assertFalse(plan["safety"]["automatic_installation"])
                    self.assertTrue(plan["safety"]["approval_required"])


if __name__ == "__main__":
    unittest.main()
