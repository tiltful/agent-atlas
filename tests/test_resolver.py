"""Tests for the project-aware resolver and metadata lockfile format."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from datetime import date

from jsonschema import Draft202012Validator, FormatChecker

from scripts import resolve as resolver
from scripts.resolve import assess_candidate, build_freshness_report, capability_index, registry_digest, resolve_inventory


class ResolverTests(unittest.TestCase):
    def validate_contract(self, schema_name, instance):
        root = Path(__file__).resolve().parents[1]
        schema = json.loads((root / "schemas" / schema_name).read_text(encoding="utf-8"))
        Draft202012Validator(schema, format_checker=FormatChecker()).validate(instance)

    def setUp(self):
        self.entries = [
            {
                "id": "native-skill", "name": "Native Skill", "status": "verified",
                "capabilities": ["backend-development"], "last_checked": "2099-01-01",
                "compatibility": {"codex": {"level": "native"}},
                "security": {"review_status": "not-applicable", "permission_classes": [], "data_flows": []},
                "license": "MIT", "maintenance": {"archived": False}, "evidence": ["https://example.test/docs"],
            },
            {
                "id": "research-lead", "name": "Research Lead", "status": "researching",
                "capabilities": ["database-engineering"], "last_checked": "2099-01-01",
                "compatibility": {"codex": {"level": "unknown"}},
                "security": {"review_status": "not-reviewed"}, "license": "NOASSERTION",
                "maintenance": {"archived": None}, "evidence": ["https://example.test/source"],
            },
        ]
        self.platforms = {"platforms": [{"id": "codex", "name": "Codex", "aliases": ["openai-codex"], "product_surfaces": ["CLI", "IDE"]}]}
        self.capabilities = {"capabilities": [
            {"id": "backend-development", "aliases": ["backend"]},
            {"id": "database-engineering", "aliases": ["database"]},
        ]}

    def snapshot(self, entries):
        return {
            "registry_sha256": registry_digest(entries),
            "platforms_sha256": registry_digest(resolver.read_json(resolver.PLATFORMS)),
            "capabilities_sha256": registry_digest(resolver.read_json(resolver.CAPABILITIES)),
        }

    def lock_resolution(self, entries, installed=None):
        platforms = resolver.read_json(resolver.PLATFORMS)
        capabilities = resolver.read_json(resolver.CAPABILITIES)
        inventory = {
            "format": "agent-atlas-project-inventory",
            "format_version": 1,
            "project": {"name": "lock-test"},
            "host": {"id": "codex"},
            "task": {"description": "Test a backend capability", "required_capabilities": ["backend-development"]},
            "existing": {"native_capabilities": [], "installed_entries": installed or []},
        }
        return resolve_inventory(inventory, entries, platforms, capabilities)

    def inventory(self, required, native=None, installed=None):
        return {
            "format": "agent-atlas-project-inventory",
            "format_version": 1,
            "project": {"name": "demo", "stack": ["Python"]},
            "host": {"id": "codex", "version": "1.0", "surface": "CLI"},
            "task": {"description": "Build a backend with database access", "required_capabilities": required},
            "existing": {"native_capabilities": native or [], "installed_entries": installed or []},
        }

    def test_project_inventory_example_matches_schema(self):
        root = Path(__file__).resolve().parents[1]
        inventory = json.loads((root / "examples" / "project-inventory.example.json").read_text(encoding="utf-8"))
        self.validate_contract("project-inventory.schema.json", inventory)

    def test_example_inventory_runs_against_real_catalog_and_output_contract(self):
        root = Path(__file__).resolve().parents[1]
        inventory = json.loads((root / "examples" / "project-inventory.example.json").read_text(encoding="utf-8"))
        entries = resolver.read_json(resolver.REGISTRY)
        platforms = resolver.read_json(resolver.PLATFORMS)
        capabilities = resolver.read_json(resolver.CAPABILITIES)
        report = resolve_inventory(inventory, entries, platforms, capabilities)
        self.validate_contract("resolution.schema.json", report)
        freshness = build_freshness_report(entries, 90, date.today())
        self.validate_contract("freshness-report.schema.json", freshness)
        self.assertEqual(report["catalog_snapshot"]["registry_sha256"], registry_digest(entries))

    def test_inventory_schema_rejects_unknown_fields_and_duplicate_values(self):
        inventory = self.inventory(["backend-development"])
        inventory["project"]["unexpected"] = "not part of format v1"
        with self.assertRaisesRegex(ValueError, "Additional properties are not allowed"):
            resolve_inventory(inventory, self.entries, self.platforms, self.capabilities)

        inventory = self.inventory(["backend-development", "backend-development"])
        with self.assertRaisesRegex(ValueError, "non-unique elements"):
            resolve_inventory(inventory, self.entries, self.platforms, self.capabilities)

    def test_capability_aliases_are_canonicalized(self):
        result = resolve_inventory(self.inventory(["backend", "database"], native=["backend"]), self.entries, self.platforms, self.capabilities)
        self.assertEqual(result["task"]["required_capabilities"], ["backend-development", "database-engineering"])
        self.assertEqual(result["coverage"]["covered_natively"], ["backend-development"])
        self.assertEqual(result["coverage"]["gaps"], ["database-engineering"])

    def test_ambiguous_capability_alias_is_rejected(self):
        data = {"capabilities": [
            {"id": "first-capability", "aliases": ["same_alias"]},
            {"id": "second-capability", "aliases": ["same-alias"]},
        ]}
        with self.assertRaisesRegex(ValueError, "ambiguous capability alias"):
            capability_index(data)

    def test_invalid_capability_input_is_reported_cleanly(self):
        inventory = self.inventory(["backend-development"])
        inventory["task"]["required_capabilities"] = ["backend-development", None]
        with self.assertRaisesRegex(ValueError, "required_capabilities must contain only non-empty strings"):
            resolve_inventory(inventory, self.entries, self.platforms, self.capabilities)

    def test_native_coverage_removes_gap(self):
        result = resolve_inventory(self.inventory(["backend-development"], native=["backend-development"]), self.entries, self.platforms, self.capabilities)
        self.assertEqual(result["coverage"]["gaps"], [])
        self.assertEqual(result["decision"], "no-additions-needed")
        self.assertEqual(result["candidates"], [])

    def test_installed_component_coverage_removes_gap(self):
        result = resolve_inventory(self.inventory(["backend-development"], installed=["native-skill"]), self.entries, self.platforms, self.capabilities)
        self.assertEqual(result["coverage"]["covered_by_installed_components"], ["backend-development"])
        self.assertEqual(result["coverage"]["gaps"], [])

    def test_gap_report_exposes_research_lead_without_endorsing_it(self):
        result = resolve_inventory(self.inventory(["database-engineering"]), self.entries, self.platforms, self.capabilities)
        self.assertEqual(result["coverage"]["gaps"], ["database-engineering"])
        self.assertEqual(result["decision"], "research-required")
        candidate = result["candidates"][0]
        self.assertEqual(candidate["id"], "research-lead")
        self.assertEqual(candidate["candidate_class"], "research-lead-only")
        self.assertFalse(candidate["install_recommendation"])
        self.assertIn("compatibility is unknown", " ".join(candidate["cautions"]))
        self.validate_contract("resolution.schema.json", result)

    def test_transitive_dependency_is_added_as_dependency_only_candidate(self):
        support = dict(self.entries[0])
        support["id"] = "support-tool"
        support["capabilities"] = ["backend-development"]
        support["relationships"] = {"requires": ["runtime-tool"]}
        runtime = dict(self.entries[0])
        runtime["id"] = "runtime-tool"
        runtime["capabilities"] = ["frontend-engineering"]
        parent = dict(self.entries[1])
        parent["relationships"] = {"requires": ["support-tool"]}
        result = resolve_inventory(
            self.inventory(["database-engineering"]),
            [support, runtime, parent], self.platforms, self.capabilities,
        )
        candidates = {item["id"]: item for item in result["candidates"]}
        support_candidate = candidates["support-tool"]
        runtime_candidate = candidates["runtime-tool"]
        parent_candidate = candidates["research-lead"]
        self.assertTrue(support_candidate["dependency_only"])
        self.assertTrue(runtime_candidate["dependency_only"])
        self.assertEqual(support_candidate["required_for"], ["research-lead"])
        self.assertEqual(runtime_candidate["required_for"], ["support-tool"])
        self.assertEqual(parent_candidate["required_candidates"], ["support-tool"])
        self.assertEqual(support_candidate["required_candidates"], ["runtime-tool"])
        self.assertEqual(parent_candidate["missing_dependencies"], [])
        self.assertEqual(support_candidate["missing_dependencies"], [])

    def test_selection_plan_combines_candidates_to_cover_all_gaps(self):
        first = dict(self.entries[0])
        first["id"] = "database-tool"
        first["capabilities"] = ["database-engineering"]
        first["last_checked"] = date.today().isoformat()
        first["compatibility"] = {"codex": {"level": "native", "surfaces": ["CLI"], "tested_versions": ["1.0"]}}
        second = dict(first)
        second["id"] = "backend-tool"
        second["capabilities"] = ["backend-development"]
        result = resolve_inventory(
            self.inventory(["database-engineering", "backend-development"]),
            [first, second], self.platforms, self.capabilities,
        )
        self.assertTrue(result["selection_plans"])
        plan = result["selection_plans"][0]
        self.assertEqual(plan["root_entries"], ["backend-tool", "database-tool"])
        self.assertEqual(plan["covered_capabilities"], ["backend-development", "database-engineering"])
        self.assertEqual(plan["review_status"], "eligible-for-human-review")
        self.assertFalse(result["selection_search"]["truncated"])
        self.validate_contract("resolution.schema.json", result)

    def test_selection_plan_includes_transitive_dependencies(self):
        runtime = dict(self.entries[0])
        runtime["id"] = "runtime-tool"
        runtime["capabilities"] = []
        support = dict(runtime)
        support["id"] = "support-tool"
        support["relationships"] = {"requires": ["runtime-tool"]}
        parent = dict(self.entries[1])
        parent["relationships"] = {"requires": ["support-tool"]}
        result = resolve_inventory(
            self.inventory(["database-engineering"]),
            [runtime, support, parent], self.platforms, self.capabilities,
        )
        plan = result["selection_plans"][0]
        self.assertEqual(plan["root_entries"], ["research-lead"])
        self.assertEqual(plan["dependency_entries"], ["runtime-tool", "support-tool"])
        self.assertEqual(plan["entries"], ["research-lead", "runtime-tool", "support-tool"])
        self.assertEqual(plan["review_status"], "research-lead-only")

    def test_selection_plan_never_combines_mutually_exclusive_candidates(self):
        first = dict(self.entries[0])
        first["id"] = "database-tool-a"
        first["capabilities"] = ["database-engineering"]
        first["last_checked"] = date.today().isoformat()
        first["compatibility"] = {"codex": {"level": "native", "surfaces": ["CLI"], "tested_versions": ["1.0"]}}
        first["relationships"] = {"conflicts": ["database-tool-b"]}
        second = dict(first)
        second["id"] = "database-tool-b"
        second["capabilities"] = ["backend-development"]
        second["relationships"] = {"conflicts": ["database-tool-a"]}
        result = resolve_inventory(
            self.inventory(["database-engineering", "backend-development"]),
            [first, second], self.platforms, self.capabilities,
        )
        self.assertEqual(result["selection_plans"], [])

    def test_selection_search_reports_truncation_at_state_limit(self):
        candidates = []
        for suffix in ("a", "b", "c"):
            candidates.append({
                "id": f"tool-{suffix}", "score": 1, "candidate_class": "research-lead-only",
                "dependency_only": False, "matched_capabilities": ["database-engineering"],
                "relationships": {}, "missing_dependencies": [], "conflicts_with_installed": [],
                "conflicts_with_candidates": [],
            })
        plans, search = resolver.build_selection_plans(candidates, ["database-engineering"], set(), max_states=1)
        self.assertEqual(search["explored_states"], 1)
        self.assertTrue(search["truncated"])
        self.assertEqual(plans, [])

    def test_candidate_relationships_are_visible_before_selection(self):
        first = dict(self.entries[0])
        first["id"] = "support-tool"
        first["capabilities"] = ["database-engineering"]
        first["relationships"] = {"conflicts": ["research-lead"]}
        second = dict(self.entries[1])
        second["relationships"] = {"conflicts": ["support-tool"], "requires": ["support-tool"]}
        result = resolve_inventory(self.inventory(["database-engineering"]), [first, second], self.platforms, self.capabilities)
        candidate = next(item for item in result["candidates"] if item["id"] == "research-lead")
        self.assertEqual(candidate["conflicts_with_candidates"], ["support-tool"])
        self.assertEqual(candidate["required_candidates"], ["support-tool"])

    def test_mutually_conflicting_candidates_are_exposed_as_selection_constraints(self):
        first = dict(self.entries[0])
        first["id"] = "database-tool-a"
        first["capabilities"] = ["database-engineering"]
        first["last_checked"] = date.today().isoformat()
        first["compatibility"] = {"codex": {"level": "native", "surfaces": ["CLI"], "tested_versions": ["1.0"]}}
        first["relationships"] = {"conflicts": ["database-tool-b"]}
        second = dict(first)
        second["id"] = "database-tool-b"
        second["relationships"] = {"conflicts": ["database-tool-a"]}

        result = resolve_inventory(
            self.inventory(["database-engineering"]),
            [first, second], self.platforms, self.capabilities,
        )
        candidates = {item["id"]: item for item in result["candidates"]}
        for candidate_id, other_id in (("database-tool-a", "database-tool-b"), ("database-tool-b", "database-tool-a")):
            candidate = candidates[candidate_id]
            self.assertEqual(candidate["candidate_class"], "eligible-for-human-review")
            self.assertEqual(candidate["conflicts_with_candidates"], [other_id])
            self.assertIn("cannot be selected together", " ".join(candidate["cautions"]))
        self.assertEqual(result["selection_constraints"], [
            {"type": "mutually-exclusive", "entries": ["database-tool-a", "database-tool-b"]}
        ])
        self.assertEqual(result["decision"], "research-required")
        self.validate_contract("resolution.schema.json", result)

    def test_one_sided_candidate_conflict_still_creates_selection_constraint(self):
        first = dict(self.entries[0])
        first["id"] = "database-tool-a"
        first["capabilities"] = ["database-engineering"]
        first["last_checked"] = date.today().isoformat()
        first["compatibility"] = {"codex": {"level": "native", "surfaces": ["CLI"], "tested_versions": ["1.0"]}}
        first["relationships"] = {"conflicts": ["database-tool-b"]}
        second = dict(first)
        second["id"] = "database-tool-b"
        second["relationships"] = {}

        result = resolve_inventory(
            self.inventory(["database-engineering"]),
            [first, second], self.platforms, self.capabilities,
        )
        self.assertEqual(result["selection_constraints"], [
            {"type": "mutually-exclusive", "entries": ["database-tool-a", "database-tool-b"]}
        ])

    def test_known_conflict_blocks_candidate(self):
        candidate = dict(self.entries[1])
        candidate["relationships"] = {"conflicts": ["native-skill"]}
        entries = [self.entries[0], candidate]
        result = resolve_inventory(self.inventory(["database-engineering"], installed=["native-skill"]), entries, self.platforms, self.capabilities)
        self.assertEqual(result["candidates"][0]["candidate_class"], "blocked-by-known-conflict")
        self.assertEqual(result["candidates"][0]["conflicts_with_installed"], ["native-skill"])

    def test_missing_dependency_is_reported(self):
        candidate = dict(self.entries[1])
        candidate["relationships"] = {"requires": ["native-skill"]}
        result = resolve_inventory(self.inventory(["database-engineering"]), [candidate], self.platforms, self.capabilities)
        self.assertEqual(result["candidates"][0]["candidate_class"], "blocked-by-missing-dependencies")
        self.assertEqual(result["candidates"][0]["missing_dependencies"], ["native-skill"])

    def test_surface_and_exact_version_scope_are_required_when_supplied(self):
        entry = dict(self.entries[0])
        entry["last_checked"] = "2026-12-18"
        entry["compatibility"] = {"codex": {
            "level": "native", "surfaces": ["CLI"], "tested_versions": ["1.0"]
        }}
        result = assess_candidate(entry, "codex", {"backend-development"}, set(), date(2026, 12, 18), "CLI", "1.0")
        self.assertEqual(result["candidate_class"], "eligible-for-human-review")
        self.assertFalse(any("have not been assessed" in item for item in result["cautions"]))
        unscoped = assess_candidate(entry, "codex", {"backend-development"}, set(), date(2026, 12, 18), "IDE", "1.1")
        self.assertEqual(unscoped["compatibility"]["level"], "unknown")
        self.assertEqual(unscoped["candidate_class"], "research-lead-only")
        self.assertTrue(any("exact host version" in item for item in unscoped["cautions"]))

    def test_stale_catalog_evidence_prevents_human_review_eligibility(self):
        entry = dict(self.entries[0])
        entry["last_checked"] = "2026-01-01"
        result = assess_candidate(entry, "codex", {"backend-development"}, set(), date(2026, 12, 18))
        self.assertEqual(result["candidate_class"], "research-lead-only")
        self.assertTrue(any("days old" in item for item in result["cautions"]))

    def test_stale_security_review_prevents_human_review_eligibility(self):
        entry = dict(self.entries[0])
        entry["last_checked"] = "2026-12-18"
        entry["security"] = {
            "review_status": "reviewed",
            "reviewed_version": "1.0",
            "reviewed_on": "2026-01-01",
            "review_scope": "source review",
            "permission_classes": [],
            "data_flows": [],
        }
        result = assess_candidate(entry, "codex", {"backend-development"}, set(), date(2026, 12, 18))
        self.assertEqual(result["candidate_class"], "research-lead-only")
        self.assertIn("security_review_freshness", result["score_breakdown"])

    def test_security_review_without_permission_and_data_flow_inventory_is_not_eligible(self):
        entry = dict(self.entries[0])
        entry["last_checked"] = "2026-12-18"
        entry["security"] = {
            "review_status": "reviewed",
            "reviewed_version": "1.0",
            "reviewed_on": "2026-12-18",
            "review_scope": "source review",
        }
        result = assess_candidate(entry, "codex", {"backend-development"}, set(), date(2026, 12, 18))
        self.assertEqual(result["candidate_class"], "research-lead-only")
        self.assertTrue(any("permission classes" in item for item in result["cautions"]))
        self.assertTrue(any("data-flow assessment" in item for item in result["cautions"]))

    def test_unknown_capability_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown required capability IDs"):
            resolve_inventory(self.inventory(["not-a-real-capability"]), self.entries, self.platforms, self.capabilities)

    def test_unknown_surface_is_rejected(self):
        inventory = self.inventory(["backend-development"])
        inventory["host"]["surface"] = "Mobile"
        with self.assertRaisesRegex(ValueError, "unknown surface"):
            resolve_inventory(inventory, self.entries, self.platforms, self.capabilities)

    def test_explicit_incompatibility_blocks_candidate(self):
        entry = dict(self.entries[1])
        entry["compatibility"] = {"codex": {"level": "no"}}
        result = resolve_inventory(self.inventory(["database-engineering"]), [self.entries[0], entry], self.platforms, self.capabilities)
        self.assertEqual(result["decision"], "all-candidates-blocked")
        self.assertEqual(result["candidates"][0]["candidate_class"], "blocked-by-incompatible-host")

    def test_unknown_maintenance_state_prevents_eligibility(self):
        entry = dict(self.entries[0])
        entry["maintenance"] = {"archived": None}
        result = assess_candidate(entry, "codex", {"backend-development"}, set(), date(2026, 12, 18))
        self.assertEqual(result["candidate_class"], "research-lead-only")

    def test_unknown_platform_is_rejected(self):
        inventory = self.inventory(["backend-development"])
        inventory["host"]["id"] = "unknown-host"
        with self.assertRaisesRegex(ValueError, "unknown host platform"):
            resolve_inventory(inventory, self.entries, self.platforms, self.capabilities)

    def test_freshness_report_separates_stale_and_unknown_dates(self):
        entries = [
            {"id": "fresh", "name": "Fresh", "status": "verified", "last_checked": "2026-12-01"},
            {"id": "stale", "name": "Stale", "status": "researching", "last_checked": "2026-01-01"},
            {"id": "unknown", "name": "Unknown", "status": "researching", "last_checked": None},
        ]
        report = build_freshness_report(entries, 90, date(2026, 12, 18))
        self.assertEqual(report["summary"]["fresh"], 1)
        self.assertEqual(report["summary"]["stale"], 1)
        self.assertEqual(report["summary"]["unknown_or_invalid"], 1)
        self.validate_contract("freshness-report.schema.json", report)

    def test_metadata_lock_is_not_an_installation_lock(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            registry_path = root / "entries.json"
            resolution_path = root / "resolution.json"
            output_path = root / "atlas.lock.json"
            entry = {
                "id": "research-lead", "name": "Research Lead", "upstream": "https://example.test",
                "status": "researching", "capabilities": ["backend-development"],
                "license": "NOASSERTION", "maintenance": {"latest_release": None},
                "compatibility": {"codex": {"level": "unknown"}}, "security": {"review_status": "not-reviewed"},
                "evidence": ["https://example.test/docs"],
            }
            report = self.lock_resolution([entry])
            registry_path.write_text(json.dumps([entry]), encoding="utf-8")
            resolution_path.write_text(json.dumps(report), encoding="utf-8")
            original_registry = resolver.REGISTRY
            resolver.REGISTRY = registry_path
            try:
                args = SimpleNamespace(resolution=str(resolution_path), select=["research-lead"], output=str(output_path), force=False)
                self.assertEqual(resolver.command_lock(args), 0)
            finally:
                resolver.REGISTRY = original_registry
            lock = json.loads(output_path.read_text(encoding="utf-8"))
            self.assertEqual(lock["format"], "agent-atlas-lock")
            self.assertFalse(lock["entries"][0]["installable"])
            self.assertIsNone(lock["entries"][0]["immutable_revision"])
            self.assertFalse(lock["entries"][0]["reproducible_upstream_pin"])
            self.validate_contract("metadata-lock.schema.json", lock)

    def test_lock_records_only_consistent_verified_upstream_commit_pins(self):
        root = Path(__file__).resolve().parents[1]
        catalog = resolver.read_json(root / "registry" / "entries.json")
        entry = next(item for item in catalog if item["id"] == "agent-skills-specification")
        entry = json.loads(json.dumps(entry))
        entry["capabilities"] = ["backend-development"]
        expected_revision = "83021e2be457a9b6679148719c1f6074f0ad975e"
        self.assertEqual(resolver.derive_immutable_upstream_revision(entry), expected_revision)

        with tempfile.TemporaryDirectory() as directory:
            temp_root = Path(directory)
            registry_path = temp_root / "entries.json"
            resolution_path = temp_root / "resolution.json"
            output_path = temp_root / "atlas.lock.json"
            report = self.lock_resolution([entry])
            registry_path.write_text(json.dumps([entry]), encoding="utf-8")
            resolution_path.write_text(json.dumps(report), encoding="utf-8")
            original_registry = resolver.REGISTRY
            resolver.REGISTRY = registry_path
            try:
                args = SimpleNamespace(
                    resolution=str(resolution_path),
                    select=["agent-skills-specification"],
                    output=str(output_path),
                    force=False,
                )
                self.assertEqual(resolver.command_lock(args), 0)
            finally:
                resolver.REGISTRY = original_registry

            lock = json.loads(output_path.read_text(encoding="utf-8"))
            pinned = lock["entries"][0]
            self.assertEqual(pinned["immutable_revision"], expected_revision)
            self.assertTrue(pinned["reproducible_upstream_pin"])
            self.assertFalse(pinned["installable"])
            self.validate_contract("metadata-lock.schema.json", lock)

        changed = json.loads(json.dumps(entry))
        changed["claim_evidence"][0]["reviewed_revision"] = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
        self.assertIsNone(resolver.derive_immutable_upstream_revision(changed))

    def test_lock_keeps_non_github_or_unpinned_upstreams_explicitly_unpinned(self):
        entry = {
            "id": "hosted-registry",
            "upstream": "https://registry.example.test/",
            "claim_evidence": [{
                "claim": "Hosted registry metadata exists",
                "reviewed_revision": "83021e2be457a9b6679148719c1f6074f0ad975e",
                "sources": ["https://github.com/example/registry/tree/83021e2be457a9b6679148719c1f6074f0ad975e"],
            }],
            "claim_reviews": [{
                "claim": "Hosted registry metadata exists",
                "assessment": "confirmed",
                "reviewed_revision": "83021e2be457a9b6679148719c1f6074f0ad975e",
                "reviewed_revision_kind": "upstream-commit",
            }],
        }
        self.assertIsNone(resolver.derive_immutable_upstream_revision(entry))

    def test_lock_rejects_unresolved_dependencies(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            registry_path = root / "entries.json"
            resolution_path = root / "resolution.json"
            entry = {
                "id": "research-lead", "name": "Research Lead", "upstream": "https://example.test",
                "status": "researching", "capabilities": ["backend-development"],
                "relationships": {"requires": ["native-skill"]},
            }
            report = self.lock_resolution([entry])
            registry_path.write_text(json.dumps([entry]), encoding="utf-8")
            resolution_path.write_text(json.dumps(report), encoding="utf-8")
            original_registry = resolver.REGISTRY
            resolver.REGISTRY = registry_path
            try:
                args = SimpleNamespace(resolution=str(resolution_path), select=["research-lead"], output=str(root / "lock.json"), force=False)
                with self.assertRaisesRegex(ValueError, "blocked by known conflicts or missing dependencies"):
                    resolver.command_lock(args)
            finally:
                resolver.REGISTRY = original_registry

    def test_lock_accepts_parent_and_dependency_only_candidate_together(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            registry_path = root / "entries.json"
            resolution_path = root / "resolution.json"
            output_path = root / "atlas.lock.json"
            dependency = {
                "id": "support-tool", "name": "Support Tool", "upstream": "https://example.test/support",
                "status": "researching", "capabilities": ["frontend-engineering"], "relationships": {},
            }
            parent = {
                "id": "research-lead", "name": "Research Lead", "upstream": "https://example.test/parent",
                "status": "researching", "capabilities": ["backend-development"],
                "relationships": {"requires": ["support-tool"]},
            }
            entries = [dependency, parent]
            report = self.lock_resolution(entries)
            registry_path.write_text(json.dumps(entries), encoding="utf-8")
            resolution_path.write_text(json.dumps(report), encoding="utf-8")
            original_registry = resolver.REGISTRY
            resolver.REGISTRY = registry_path
            try:
                args = SimpleNamespace(resolution=str(resolution_path), select=["research-lead", "support-tool"], output=str(output_path), force=False)
                self.assertEqual(resolver.command_lock(args), 0)
            finally:
                resolver.REGISTRY = original_registry
            lock = json.loads(output_path.read_text(encoding="utf-8"))
            support_lock = next(item for item in lock["entries"] if item["id"] == "support-tool")
            self.assertTrue(support_lock["dependency_only"])
            self.assertEqual(support_lock["required_for"], ["research-lead"])
            self.validate_contract("metadata-lock.schema.json", lock)

    def test_lock_rejects_forged_candidate_classification(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            registry_path = root / "entries.json"
            resolution_path = root / "resolution.json"
            entry = {
                "id": "research-lead", "name": "Research Lead", "upstream": "https://example.test",
                "status": "researching", "capabilities": ["backend-development"],
                "relationships": {"requires": ["missing-dependency"]},
            }
            report = self.lock_resolution([entry])
            report["candidates"][0]["candidate_class"] = "research-lead-only"
            registry_path.write_text(json.dumps([entry]), encoding="utf-8")
            resolution_path.write_text(json.dumps(report), encoding="utf-8")
            original_registry = resolver.REGISTRY
            resolver.REGISTRY = registry_path
            try:
                args = SimpleNamespace(resolution=str(resolution_path), select=["research-lead"], output=str(root / "lock.json"), force=False)
                with self.assertRaisesRegex(ValueError, "blocked by known conflicts or missing dependencies"):
                    resolver.command_lock(args)
            finally:
                resolver.REGISTRY = original_registry

    def test_lock_rejects_one_sided_conflict_with_installed_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            registry_path = root / "entries.json"
            resolution_path = root / "resolution.json"
            installed = {
                "id": "already-installed", "name": "Already Installed", "status": "verified",
                "capabilities": ["frontend-engineering"], "relationships": {"conflicts": ["research-lead"]},
            }
            candidate = {
                "id": "research-lead", "name": "Research Lead", "status": "researching",
                "capabilities": ["backend-development"], "relationships": {},
            }
            entries = [installed, candidate]
            report = self.lock_resolution(entries, installed=["already-installed"])
            registry_path.write_text(json.dumps(entries), encoding="utf-8")
            resolution_path.write_text(json.dumps(report), encoding="utf-8")
            original_registry = resolver.REGISTRY
            resolver.REGISTRY = registry_path
            try:
                args = SimpleNamespace(resolution=str(resolution_path), select=["research-lead"], output=str(root / "lock.json"), force=False)
                with self.assertRaisesRegex(ValueError, "conflicts with installed or selected entries"):
                    resolver.command_lock(args)
            finally:
                resolver.REGISTRY = original_registry

    def test_lock_rejects_resolution_from_changed_catalog(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            registry_path = root / "entries.json"
            resolution_path = root / "resolution.json"
            entry = {
                "id": "research-lead", "name": "Research Lead", "status": "researching",
                "capabilities": ["backend-development"], "relationships": {},
            }
            changed_entry = {**entry, "summary": "changed after resolution"}
            report = self.lock_resolution([entry])
            registry_path.write_text(json.dumps([changed_entry]), encoding="utf-8")
            resolution_path.write_text(json.dumps(report), encoding="utf-8")
            original_registry = resolver.REGISTRY
            resolver.REGISTRY = registry_path
            try:
                args = SimpleNamespace(resolution=str(resolution_path), select=["research-lead"], output=str(root / "lock.json"), force=False)
                with self.assertRaisesRegex(ValueError, "metadata has changed"):
                    resolver.command_lock(args)
            finally:
                resolver.REGISTRY = original_registry

    def test_candidate_score_has_explainable_factors(self):
        result = assess_candidate(self.entries[1], "codex", {"database-engineering"}, {"database", "access"}, __import__("datetime").date(2099, 1, 1))
        self.assertIn("capability_coverage", result["score_breakdown"])
        self.assertIn("compatibility", result["score_breakdown"])
        self.assertIn("security_review", result["score_breakdown"])
        self.assertGreater(result["score_breakdown"]["capability_coverage"], 0)


if __name__ == "__main__":
    unittest.main()
