"""Structural and consistency tests for Agent Atlas registries."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from scripts.validate_registry import claim_evidence_errors, claim_review_errors, relationship_errors

ROOT = Path(__file__).resolve().parents[1]


def load_json(path: str):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class RegistryTests(unittest.TestCase):
    def test_every_catalog_entry_has_first_pass_claim_reviews(self):
        entries = load_json("registry/entries.json")
        missing = [entry["id"] for entry in entries if not entry.get("claim_reviews")]
        self.assertEqual(missing, [])

    def test_final_catalog_review_batch_covers_all_seven_dimensions(self):
        entries = load_json("registry/entries.json")
        reviewed_ids = {
            "blender-lab-mcp-server",
            "scenario-blender-expert-skills",
            "scenario-game-engine-skills",
            "unity-mcp",
            "unreal-mcp",
        }
        required = {"identity", "capability", "compatibility", "installation", "security", "license", "maintenance"}
        for entry in entries:
            if entry["id"] in reviewed_ids:
                actual = {review["evidence_class"] for review in entry.get("claim_reviews", [])}
                self.assertEqual(actual, required, entry["id"])

    def test_catalog_registry_matches_schema(self):
        schema = load_json("registry/schema.json")
        entries = load_json("registry/entries.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        errors = [error for entry in entries for error in validator.iter_errors(entry)]
        self.assertEqual(errors, [])

    def test_claim_review_validator_accepts_content_snapshot_fingerprints(self):
        entries = load_json("registry/entries.json")
        chatgpt = next(item for item in entries if item["id"] == "chatgpt")
        self.assertEqual(claim_review_errors(chatgpt), [])

        invalid = dict(chatgpt)
        invalid["claim_reviews"] = [
            dict(chatgpt["claim_reviews"][0], reviewed_revision="not-a-sha1")
        ]
        errors = claim_review_errors(invalid)
        self.assertTrue(any("content-sha1 reviewed_revision" in error for error in errors))

    def test_claim_review_requires_explicit_revision_kind_and_keeps_unversioned_sources_unconfirmed(self):
        entries = load_json("registry/entries.json")
        cursor = next(item for item in entries if item["id"] == "cursor")
        record = dict(cursor["claim_reviews"][0], reviewed_revision=None, reviewed_revision_kind="unversioned-source", assessment="unknown")
        valid = {**cursor, "claim_reviews": [record]}
        self.assertEqual(claim_review_errors(valid), [])
        confirmed = {**valid, "claim_reviews": [dict(record, assessment="confirmed")]}
        self.assertTrue(any("cannot confirm or contradict" in error for error in claim_review_errors(confirmed)))
        missing_kind = {**valid, "claim_reviews": [{key: value for key, value in record.items() if key != "reviewed_revision_kind"}]}
        self.assertTrue(any("recognized reviewed_revision_kind" in error for error in claim_review_errors(missing_kind)))

    def test_claim_review_accepts_semver_upstream_tags_and_rejects_invalid_tags(self):
        entries = load_json("registry/entries.json")
        cursor = next(item for item in entries if item["id"] == "cursor")
        record = dict(
            cursor["claim_reviews"][0],
            reviewed_revision="v1.2.3",
            reviewed_revision_kind="upstream-tag",
            sources=["https://github.com/example/project/tree/v1.2.3"],
            assessment="unknown",
        )
        valid = {**cursor, "claim_reviews": [record]}
        self.assertEqual(claim_review_errors(valid), [])
        invalid = {**valid, "claim_reviews": [dict(record, reviewed_revision="bad tag")]}
        self.assertTrue(any("valid, non-empty tag identifier" in error for error in claim_review_errors(invalid)))

    def test_claim_review_accepts_content_snapshot_revision_kind(self):
        schema = load_json("registry/schema.json")
        entries = load_json("registry/entries.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        entry = next(item for item in entries if item["id"] == "chatgpt")
        self.assertTrue(entry["claim_reviews"])
        self.assertEqual(list(validator.iter_errors(entry)), [])

        invalid = dict(entry)
        invalid["claim_reviews"] = [dict(entry["claim_reviews"][0], reviewed_revision_kind="invented")]
        errors = list(validator.iter_errors(invalid))
        self.assertTrue(any("reviewed_revision_kind" in error.absolute_path for error in errors))

    def test_claim_evidence_validator_requires_revision_pinned_sources(self):
        entries = load_json("registry/entries.json")
        verified = next(item for item in entries if item["status"] == "verified")
        self.assertEqual(claim_evidence_errors(verified), [])

        invalid = dict(verified)
        invalid["claim_evidence"] = [dict(verified["claim_evidence"][0], sources=["https://example.com/unpinned"])]
        errors = claim_evidence_errors(invalid)
        self.assertTrue(any("no source URL pinned" in error for error in errors))

    def test_claim_evidence_validator_rejects_duplicate_claims_and_future_reviews(self):
        entries = load_json("registry/entries.json")
        verified = next(item for item in entries if item["status"] == "verified")
        first = verified["claim_evidence"][0]
        duplicate = dict(first, reviewed_on="2026-12-20")
        invalid = dict(verified, claim_evidence=[first, duplicate])
        errors = claim_evidence_errors(invalid)
        self.assertTrue(any("duplicates a claim" in error for error in errors))
        self.assertTrue(any("later than last_checked" in error for error in errors))

    def test_verified_entries_require_claim_level_evidence(self):
        schema = load_json("registry/schema.json")
        entries = load_json("registry/entries.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        verified = [entry for entry in entries if entry["status"] == "verified"]
        self.assertTrue(verified)
        for entry in verified:
            self.assertTrue(entry["claim_evidence"], entry["id"])
            self.assertEqual(list(validator.iter_errors(entry)), [], entry["id"])
            missing = dict(entry)
            missing.pop("claim_evidence")
            errors = list(validator.iter_errors(missing))
            self.assertTrue(
                any("claim_evidence" in error.message for error in errors),
                entry["id"],
            )

    def test_claim_evidence_requires_a_pinned_revision_and_scope(self):
        schema = load_json("registry/schema.json")
        entries = load_json("registry/entries.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        entry = next(item for item in entries if item["status"] == "verified")
        invalid = dict(entry)
        invalid["claim_evidence"] = [dict(entry["claim_evidence"][0], reviewed_revision="main", scope="")]
        errors = list(validator.iter_errors(invalid))
        self.assertTrue(any("reviewed_revision" in error.absolute_path for error in errors))
        self.assertTrue(any("scope" in error.absolute_path for error in errors))

    def test_verified_claims_require_semantic_confirmation(self):
        entries = load_json("registry/entries.json")
        verified = next(item for item in entries if item["status"] == "verified")
        self.assertEqual(claim_review_errors(verified), [])
        missing = {**verified, "claim_reviews": []}
        self.assertTrue(any("no matching claim_reviews" in error for error in claim_review_errors(missing)))
        contradicted = {**verified, "claim_reviews": [dict(verified["claim_reviews"][0], assessment="contradicted"), *verified["claim_reviews"][1:]]}
        self.assertTrue(any("assessment=confirmed" in error for error in claim_review_errors(contradicted)))

    def test_claim_review_report_distinguishes_unreviewed_and_changed_sources(self):
        from scripts.review_claims import build_report
        entries = load_json("registry/entries.json")
        verified = next(item for item in entries if item["status"] == "verified")
        verified["claim_reviews"] = [dict(verified["claim_reviews"][0], assessment="changed-but-unassessed")]
        report = build_report(entries, generated_on="2026-12-19")
        states = {item["claim"]: item["assessment"] for item in report["claims"]}
        self.assertEqual(states[verified["claim_evidence"][0]["claim"]], "changed-but-unassessed")
        verified["claim_reviews"] = []
        report = build_report(entries, generated_on="2026-12-19")
        states = {item["claim"]: item["assessment"] for item in report["claims"]}
        self.assertEqual(states[verified["claim_evidence"][0]["claim"]], "unreviewed")

    def test_claim_review_coverage_is_reported_per_entry_and_dimension(self):
        from scripts.review_claims import build_report
        entries = load_json("registry/entries.json")
        report = build_report(entries, generated_on="2026-12-19")
        self.assertEqual(report["coverage"]["entry_count"], len(entries))
        by_class = {item["evidence_class"]: item for item in report["coverage"]["by_evidence_class"]}
        for evidence_class, summary in by_class.items():
            expected_reviews = sum(
                1
                for entry in entries
                for review in entry.get("claim_reviews", [])
                if review["evidence_class"] == evidence_class
                and any(
                    evidence["evidence_class"] == evidence_class
                    and evidence["claim"].strip().casefold() == review["claim"].strip().casefold()
                    for evidence in entry.get("claim_evidence", [])
                )
            )
            expected_unreviewed = sum(
                1
                for entry in entries
                if not any(
                    review["evidence_class"] == evidence_class
                    and any(
                        evidence["evidence_class"] == evidence_class
                        and evidence["claim"].strip().casefold() == review["claim"].strip().casefold()
                        for evidence in entry.get("claim_evidence", [])
                    )
                    for review in entry.get("claim_reviews", [])
                )
            )
            self.assertEqual(summary["reviewed_claims"], expected_reviews)
            self.assertEqual(summary["entries_without_reviews"], expected_unreviewed)
        self.assertEqual(len(report["coverage"]["by_entry"]), len(entries))
        self.assertEqual(len(report["coverage"]["by_entry"][0]["dimensions"]), 7)

    def test_claim_review_report_preserves_revision_provenance_kind(self):
        from scripts.review_claims import build_report
        report = build_report(load_json("registry/entries.json"), generated_on="2026-12-19")
        kinds = {item["reviewed_revision_kind"] for item in report["claims"]}
        self.assertTrue({"upstream-commit", "content-sha1", "unversioned-source"}.issubset(kinds))
        unreviewed = build_report([{
            "id": "unreviewed-entry",
            "status": "researching",
            "claim_evidence": [{"claim": "not yet reviewed", "evidence_class": "capability", "sources": []}],
        }])
        self.assertIsNone(unreviewed["claims"][0]["reviewed_revision_kind"])

    def test_partial_claim_reviews_keep_unreviewed_claims_visible(self):
        from scripts.review_claims import build_report
        report = build_report([{
            "id": "partial-entry",
            "status": "researching",
            "claim_evidence": [
                {"claim": "confirmed feature", "evidence_class": "capability", "sources": ["https://example.com/confirmed"]},
                {"claim": "unreviewed feature", "evidence_class": "capability", "sources": ["https://example.com/unreviewed"]},
            ],
            "claim_reviews": [{
                "claim": "confirmed feature",
                "evidence_class": "capability",
                "assessment": "confirmed",
                "sources": ["https://example.com/confirmed"],
                "reviewed_revision": "a" * 40,
                "reviewed_revision_kind": "upstream-commit",
            }],
        }], generated_on="2026-12-20")
        self.assertEqual(report["totals"]["confirmed"], 1)
        self.assertEqual(report["totals"]["unreviewed"], 1)
        capability = next(item for item in report["coverage"]["by_evidence_class"] if item["evidence_class"] == "capability")
        self.assertEqual(capability["reviewed_claims"], 1)
        self.assertEqual(capability["unreviewed_evidence_claims"], 1)
        self.assertEqual({item["assessment"] for item in report["claims"]}, {"confirmed", "unreviewed"})


    def test_orphaned_or_wrong_dimension_reviews_do_not_inflate_coverage(self):
        from scripts.review_claims import build_report

        entry = {
            "id": "partial-entry",
            "status": "researching",
            "claim_evidence": [
                {"claim": "browser automation", "evidence_class": "capability", "sources": ["https://example.com/capability"]}
            ],
            "claim_reviews": [
                {
                    "claim": "browser automation",
                    "evidence_class": "security",
                    "assessment": "confirmed",
                    "sources": ["https://example.com/security"],
                    "reviewed_revision": "a" * 40,
                    "reviewed_revision_kind": "upstream-commit",
                }
            ],
        }
        report = build_report([entry], generated_on="2026-12-20")
        by_class = {item["evidence_class"]: item for item in report["coverage"]["by_evidence_class"]}
        self.assertEqual(by_class["capability"]["reviewed_claims"], 0)
        self.assertEqual(by_class["capability"]["unreviewed_evidence_claims"], 1)
        self.assertEqual(by_class["capability"]["orphaned_reviews"], 0)
        self.assertEqual(by_class["security"]["reviewed_claims"], 0)
        self.assertEqual(by_class["security"]["orphaned_reviews"], 1)
        self.assertEqual(report["totals"]["claims"], 1)
        self.assertEqual(report["totals"]["confirmed"], 0)
        self.assertEqual(report["totals"]["orphaned_reviews"], 1)
        orphan = next(item for item in report["claims"] if not item["evidence_present"])
        self.assertEqual(orphan["evidence_class"], "security")
        self.assertEqual(orphan["assessment"], "confirmed")

    def test_claim_review_report_matches_schema(self):
        from scripts.review_claims import build_report
        report = build_report(load_json("registry/entries.json"), generated_on="2026-12-19")
        schema = load_json("schemas/claim-review-report.schema.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(report["format_version"], 2)
        self.assertEqual(list(validator.iter_errors(report)), [])

    def test_catalog_evidence_urls_are_unique_per_entry(self):
        entries = load_json("registry/entries.json")
        for entry in entries:
            evidence = entry.get("evidence", [])
            self.assertEqual(len(evidence), len(set(evidence)), entry["id"])

    def test_completed_security_reviews_require_explicit_permission_and_data_flow_assessment(self):
        schema = load_json("registry/schema.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        entry = next(item for item in load_json("registry/entries.json") if item["security"]["review_status"] == "not-reviewed")

        for status in ("reviewed", "concerns-found"):
            with self.subTest(review_status=status):
                candidate = {
                    **entry,
                    "security": {
                        "review_status": status,
                        "reviewed_version": "v1.2.3",
                        "reviewed_on": "2026-12-19",
                        "review_scope": "Inspected the pinned release, install scripts, runtime permissions, and documented data handling.",
                    },
                }
                errors = list(validator.iter_errors(candidate))
                for field in ("notes", "permissions", "permission_classes", "data_flows"):
                    self.assertTrue(any(field in error.message for error in errors), field)

                candidate["security"].update({
                    "notes": "Scoped review found no additional permissions or data flows.",
                    "permissions": [],
                    "permission_classes": [],
                    "data_flows": [],
                })
                self.assertEqual(list(validator.iter_errors(candidate)), [])

                candidate["security"]["permission_classes"] = ["unknown"]
                self.assertEqual(list(validator.iter_errors(candidate)), [])

    def test_not_applicable_security_review_requires_a_nonempty_rationale(self):
        schema = load_json("registry/schema.json")
        entries = load_json("registry/entries.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        entry = next(item for item in entries if item["security"]["review_status"] == "not-applicable")

        missing_rationale = {**entry, "security": {"review_status": "not-applicable"}}
        errors = list(validator.iter_errors(missing_rationale))
        self.assertTrue(any("'notes' is a required property" in error.message for error in errors))

        empty_rationale = {**entry, "security": {"review_status": "not-applicable", "notes": ""}}
        errors = list(validator.iter_errors(empty_rationale))
        self.assertTrue(any("should be non-empty" in error.message or "is too short" in error.message for error in errors))

        self.assertEqual(list(validator.iter_errors(entry)), [])

    def test_capability_vocabulary_matches_schema(self):
        vocabulary = load_json("registry/capabilities.json")
        schema = load_json("registry/capabilities.schema.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(list(validator.iter_errors(vocabulary)), [])
        ids = [item["id"] for item in vocabulary["capabilities"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_catalog_entry_has_known_capabilities(self):
        entries = load_json("registry/entries.json")
        vocabulary = load_json("registry/capabilities.json")
        known = {item["id"] for item in vocabulary["capabilities"]}
        for entry in entries:
            self.assertTrue(entry["capabilities"], entry["id"])
            self.assertTrue(set(entry["capabilities"]).issubset(known), entry["id"])

    def test_platform_registry_matches_schema(self):
        schema = load_json("platforms/schema.json")
        registry = load_json("platforms/capabilities.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        errors = list(validator.iter_errors(registry))
        self.assertEqual(errors, [])

    def test_every_platform_covers_every_dimension(self):
        registry = load_json("platforms/capabilities.json")
        dimensions = set(registry["capability_dimensions"])
        ids = [platform["id"] for platform in registry["platforms"]]
        self.assertEqual(len(ids), len(set(ids)))
        for platform in registry["platforms"]:
            self.assertEqual(set(platform["capabilities"]), dimensions, platform["id"])

    def test_all_asserted_capabilities_have_evidence(self):
        registry = load_json("platforms/capabilities.json")
        for platform in registry["platforms"]:
            for dimension, capability in platform["capabilities"].items():
                if capability["support"] != "unknown":
                    self.assertTrue(
                        capability["evidence"],
                        f"{platform['id']}.{dimension} has no evidence",
                    )

    def test_manifest_matches_schema_and_references_existing_paths(self):
        manifest = load_json("atlas.manifest.json")
        schema = load_json("atlas.schema.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(list(validator.iter_errors(manifest)), [])
        references = [
            manifest["entrypoint"], manifest["instructions"], manifest["protocol"],
            *manifest["catalog"].values(), *manifest["capabilities"].values(), *manifest["platforms"].values(),
            *manifest["agents"].values(),
            *manifest["policy"].values(), manifest["adapters"], manifest["examples"],
            manifest["discovery_sources"], manifest["source_checks"], manifest["source_check_guide"],
            manifest["github_metadata_audit"], manifest["github_metadata_guide"],
            manifest["resolver_schemas"]["source_check_report"], manifest["resolver_schemas"]["github_metadata_report"],
            manifest["context_discovery"], *manifest["host_entrypoints"].values(),
            manifest["records"]["platform_capability_dimensions"],
        ]
        for relative in references:
            resolved = (ROOT / relative).resolve()
            self.assertTrue(resolved.is_relative_to(ROOT), relative)
            self.assertTrue(resolved.exists(), relative)


    def test_project_instructions_and_persistent_memory_are_separate(self):
        registry = load_json("platforms/capabilities.json")
        dimensions = set(registry["capability_dimensions"])
        self.assertIn("project_instructions", dimensions)
        self.assertIn("persistent_memory", dimensions)
        self.assertNotIn("project_context_memory", dimensions)
        for platform in registry["platforms"]:
            self.assertIn("project_instructions", platform["capabilities"])
            self.assertIn("persistent_memory", platform["capabilities"])

    def test_host_instruction_entrypoints_exist(self):
        manifest = load_json("atlas.manifest.json")
        for host, path in manifest["host_entrypoints"].items():
            self.assertTrue((ROOT / path).is_file(), f"{host}: {path}")
        self.assertTrue((ROOT / manifest["context_discovery"]).is_file())

    def test_game_development_and_3d_records_are_indexed(self):
        entries = load_json("registry/entries.json")
        by_id = {entry["id"]: entry for entry in entries}
        for entry_id in (
            "blender-lab-mcp-server",
            "scenario-blender-expert-skills",
            "scenario-game-engine-skills",
            "godot-ai-mcp",
            "unity-mcp",
        ):
            self.assertIn(entry_id, by_id)
        vocabulary = load_json("registry/capabilities.json")
        capability_ids = {item["id"] for item in vocabulary["capabilities"]}
        self.assertTrue({"game-development", "3d-content-creation", "game-asset-pipeline"} <= capability_ids)


    def test_cline_and_goose_are_catalogued_and_have_platform_records(self):
        entries = load_json("registry/entries.json")
        agents = {entry["id"]: entry for entry in entries if entry["type"] == "agent"}
        self.assertIn("aider", agents)
        self.assertIn("cline", agents)
        self.assertIn("goose", agents)

        platforms = load_json("platforms/capabilities.json")
        platform_ids = {platform["id"] for platform in platforms["platforms"]}
        self.assertTrue({"cline", "goose"} <= platform_ids)

        manifest = load_json("atlas.manifest.json")
        self.assertEqual(manifest["host_entrypoints"]["cline"], "AGENTS.md")
        self.assertEqual(manifest["host_entrypoints"]["goose"], ".goosehints")



    def test_agent_adapter_registry_matches_schema_and_platforms(self):
        adapters = load_json("agents/adapters.json")
        schema = load_json("schemas/agent-adapters.schema.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(list(validator.iter_errors(adapters)), [])
        platform_ids = {item["id"] for item in load_json("platforms/capabilities.json")["platforms"]}
        adapter_ids = [item["id"] for item in adapters["adapters"]]
        self.assertEqual(len(adapter_ids), len(set(adapter_ids)))
        self.assertTrue(set(adapter_ids).issubset(platform_ids))
        cline = next(item for item in adapters["adapters"] if item["id"] == "cline")
        self.assertEqual(cline["file_format"], "runtime-delegation")
        self.assertIsNone(cline["project_location"])
        gemini = next(item for item in adapters["adapters"] if item["id"] == "gemini-cli")
        self.assertIn("tools", gemini["frontmatter_fields"])
        self.assertIn("inherits all tools", gemini["tool_defaults"])
        goose = next(item for item in adapters["adapters"] if item["id"] == "goose")
        self.assertEqual(goose["file_format"], "markdown-yaml-frontmatter")
        self.assertEqual(goose["project_location"], ".agents/agents/")
        self.assertIn("cursor", adapter_ids)
        codex = next(item for item in adapters["adapters"] if item["id"] == "codex")
        self.assertEqual(codex["file_format"], "toml-agent")
        self.assertIn("developer_instructions", codex["config_fields"])
        chatgpt = next(item for item in adapters["adapters"] if item["id"] == "chatgpt")
        self.assertEqual(chatgpt["file_format"], "runtime-delegation")
        self.assertIsNone(chatgpt["project_location"])

    def test_agent_role_registry_matches_schema_and_capability_vocabulary(self):
        roles = load_json("agents/roles.json")
        schema = load_json("schemas/agent-roles.schema.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(list(validator.iter_errors(roles)), [])
        capability_ids = {item["id"] for item in load_json("registry/capabilities.json")["capabilities"]}
        role_ids = [item["id"] for item in roles["roles"]]
        self.assertEqual(len(role_ids), len(set(role_ids)))
        for role in roles["roles"]:
            self.assertTrue(set(role["capabilities"]).issubset(capability_ids), role["id"])
            self.assertFalse(role["may_delegate"], role["id"])

    def test_team_patterns_reference_known_roles_and_form_acyclic_phase_dependencies(self):
        teams = load_json("agents/teams.json")
        schema = load_json("schemas/agent-teams.schema.json")
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(list(validator.iter_errors(teams)), [])
        role_ids = {item["id"] for item in load_json("agents/roles.json")["roles"]}
        capability_ids = {item["id"] for item in load_json("registry/capabilities.json")["capabilities"]}
        team_ids = [item["id"] for item in teams["patterns"]]
        self.assertEqual(len(team_ids), len(set(team_ids)))
        for team in teams["patterns"]:
            assignments = {item["role"]: item for item in team["roles"]}
            self.assertIn("task-planner", assignments)
            self.assertTrue(assignments["task-planner"]["required"])
            self.assertTrue(set(team["match_capabilities"]).issubset(capability_ids))
            for assignment in team["roles"]:
                self.assertIn(assignment["role"], role_ids)
                for dependency in assignment["depends_on"]:
                    self.assertIn(dependency, assignments)
                    self.assertLess(assignments[dependency]["phase"], assignment["phase"])
            self.assertLessEqual(team["max_parallel_agents"], teams["defaults"]["max_parallel_agents"])

    def test_relationship_graph_accepts_transitive_acyclic_dependencies(self):
        entries = [
            {"id": "application", "relationships": {"requires": ["adapter"]}, "relationship_evidence": [{"relationship": "requires", "target": "adapter", "evidence": ["https://example.com/application-adapter"]}]},
            {"id": "adapter", "relationships": {"requires": ["runtime"]}, "relationship_evidence": [{"relationship": "requires", "target": "runtime", "evidence": ["https://example.com/adapter-runtime"]}]},
            {"id": "runtime", "relationships": {}},
        ]
        self.assertEqual(relationship_errors(entries), [])

    def test_relationship_graph_rejects_dependency_cycles(self):
        entries = [
            {"id": "alpha", "relationships": {"requires": ["beta"]}, "relationship_evidence": [{"relationship": "requires", "target": "beta", "evidence": ["https://example.com/alpha-beta"]}]},
            {"id": "beta", "relationships": {"requires": ["gamma"]}, "relationship_evidence": [{"relationship": "requires", "target": "gamma", "evidence": ["https://example.com/beta-gamma"]}]},
            {"id": "gamma", "relationships": {"requires": ["alpha"]}, "relationship_evidence": [{"relationship": "requires", "target": "alpha", "evidence": ["https://example.com/gamma-alpha"]}]},
        ]
        errors = relationship_errors(entries)
        self.assertEqual(len(errors), 1)
        self.assertIn("catalog dependency cycle", errors[0])
        self.assertIn("alpha", errors[0])
        self.assertIn("beta", errors[0])
        self.assertIn("gamma", errors[0])

    def test_relationship_graph_requires_symmetric_conflict_declarations(self):
        entries = [
            {"id": "database-a", "relationships": {"conflicts": ["database-b"]}, "relationship_evidence": [{"relationship": "conflicts", "target": "database-b", "evidence": ["https://example.com/database-conflict"]}]},
            {"id": "database-b", "relationships": {}},
        ]
        errors = relationship_errors(entries)
        self.assertEqual(len(errors), 1)
        self.assertIn("must be declared symmetrically", errors[0])

    def test_relationship_evidence_schema_requires_relation_target_and_source(self):
        schema = load_json("registry/schema.json")
        entry = next(item for item in load_json("registry/entries.json") if item["id"] == "skills-cli")
        entry = {
            **entry,
            "relationships": {"requires": ["provider"]},
            "relationship_evidence": [{"relationship": "requires", "target": "provider", "evidence": ["https://example.com/provider-docs"]}],
        }
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        self.assertEqual(list(validator.iter_errors(entry)), [])
        malformed = {**entry, "relationship_evidence": [{"relationship": "unknown", "target": "provider", "evidence": []}]}
        self.assertTrue(list(validator.iter_errors(malformed)))

    def test_relationship_graph_handles_malformed_relationship_arrays(self):
        entries = [
            {"id": "component", "relationships": {"requires": "not-an-array"}},
        ]
        errors = relationship_errors(entries)
        self.assertEqual(errors, [])

    def test_relationship_graph_requires_source_evidence_for_every_edge(self):
        entries = [
            {"id": "consumer", "relationships": {"requires": ["provider"]}},
            {"id": "provider", "relationships": {}},
        ]
        errors = relationship_errors(entries)
        self.assertTrue(any("has no relationship_evidence record" in error for error in errors))

    def test_relationship_graph_rejects_orphan_duplicate_and_invalid_evidence(self):
        entries = [
            {
                "id": "consumer",
                "relationships": {"requires": ["provider"]},
                "relationship_evidence": [
                    {"relationship": "requires", "target": "provider", "evidence": ["https://example.com/spec"]},
                    {"relationship": "requires", "target": "provider", "evidence": ["https://example.com/duplicate"]},
                    {"relationship": "overlaps", "target": "other", "evidence": ["https://example.com/orphan"]},
                    {"relationship": "conflicts", "target": "provider", "evidence": ["file:///etc/passwd"]},
                ],
            },
            {"id": "provider", "relationships": {}},
        ]
        errors = relationship_errors(entries)
        self.assertTrue(any("duplicate evidence record" in error for error in errors))
        self.assertTrue(any("undeclared relationship" in error for error in errors))
        self.assertTrue(any("invalid HTTP(S)" in error for error in errors))

    def test_relationship_graph_rejects_unknown_and_self_references(self):
        entries = [
            {"id": "component-a", "relationships": {"requires": ["missing"], "overlaps": ["component-a"]}, "relationship_evidence": [{"relationship": "requires", "target": "missing", "evidence": ["https://example.com/missing"]}, {"relationship": "overlaps", "target": "component-a", "evidence": ["https://example.com/self"]}]},
        ]
        errors = relationship_errors(entries)
        self.assertTrue(any("unknown catalog ID missing" in error for error in errors))
        self.assertTrue(any("cannot reference itself" in error for error in errors))

    def test_validator_script_passes(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_registry.py")],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
