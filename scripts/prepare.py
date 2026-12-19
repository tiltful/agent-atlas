#!/usr/bin/env python3
"""Build a host-aware, approval-gated Agent Atlas preparation plan.

The task brief is host-neutral. The environment inventory contains only facts
observed by the executing agent/operator. This tool performs metadata planning;
it never scans a filesystem, installs, executes, or configures third-party code.
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

if __package__:
    from .resolve import (
        ROOT,
        build_selection_plans,
        canonicalize_capabilities,
        capability_index,
        read_json,
        resolve_inventory,
        resolve_platform,
        write_json,
    )
else:  # Running as: python scripts/prepare.py
    from resolve import (
        ROOT,
        build_selection_plans,
        canonicalize_capabilities,
        capability_index,
        read_json,
        resolve_inventory,
        resolve_platform,
        write_json,
    )

REGISTRY = ROOT / "registry" / "entries.json"
PLATFORMS = ROOT / "platforms" / "capabilities.json"
CAPABILITIES = ROOT / "registry" / "capabilities.json"
TASK_SCHEMA = ROOT / "schemas" / "task-brief.schema.json"
ENVIRONMENT_SCHEMA = ROOT / "schemas" / "environment-inventory.schema.json"


def validate_document(data: Any, schema_path: Path, label: str) -> None:
    schema = read_json(schema_path)
    errors = sorted(
        Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(data),
        key=lambda error: (list(error.absolute_path), error.message),
    )
    if errors:
        first = errors[0]
        location = ".".join(str(part) for part in first.absolute_path) or label
        raise ValueError(f"invalid {label} at {location}: {first.message}")


def integration_form(entry_type: str) -> str:
    return {
        "skill": "on-demand-skill",
        "agent": "agent",
        "integration": "configure-integration",
        "tool": "configure-integration",
        "extension": "plugin",
        "memory": "memory",
    }.get(entry_type, "unknown")


def source_form(source_kind: str) -> str:
    return {
        "host-native": "native",
        "host-tool": "native",
        "project-instruction": "project-instructions",
        "project-configuration": "project-configuration",
        "local-script": "local-script",
        "existing-integration": "configure-integration",
        "installed-atlas-entry": "configure-integration",
    }.get(source_kind, "unknown")


def constraint_notes(entry: dict[str, Any], constraints: dict[str, Any]) -> list[str]:
    notes: list[str] = []
    security = entry.get("security") or {}
    raw_permissions = security.get("permission_classes")
    permissions = set(raw_permissions or [])
    allowed_licenses = set(constraints.get("allowed_licenses") or [])
    disallowed_permissions = set(constraints.get("disallowed_permission_classes") or [])
    security_constrained = bool(
        constraints.get("offline")
        or constraints.get("disallowed_permission_classes")
        or constraints.get("privacy") in {"restricted", "sensitive"}
    )
    if security_constrained and security.get("review_status") not in {"reviewed", "concerns-found", "not-applicable"}:
        notes.append("unknown: security review is incomplete for the task's permission/data-flow constraints")
    if constraints.get("offline"):
        if raw_permissions is None or "unknown" in permissions:
            notes.append("unknown: permission metadata is missing for the offline constraint")
        elif permissions.intersection({"network-egress", "external-data-transfer"}):
            notes.append("blocked: offline task constraint conflicts with declared network/external-data-transfer permissions")
    if allowed_licenses and entry.get("license") not in allowed_licenses:
        notes.append(f"blocked: license {entry.get('license') or 'unknown'} is not in the allowed license set")
    if disallowed_permissions:
        if raw_permissions is None or "unknown" in permissions:
            notes.append("unknown: permission metadata is missing for disallowed permission classes")
        else:
            conflicts = sorted(permissions.intersection(disallowed_permissions))
            if conflicts:
                notes.append("blocked: disallowed permission classes: " + ", ".join(conflicts))
    if constraints.get("privacy") in {"restricted", "sensitive"}:
        flows = security.get("data_flows")
        if flows is None:
            notes.append("unknown: data-flow metadata is missing for the task privacy constraint")
        else:
            required_outbound = [
                flow for flow in flows
                if flow.get("direction") == "outbound" and flow.get("optional") is False
            ]
            if required_outbound:
                notes.append("blocked: required outbound data flow conflicts with the task privacy constraint")
    return notes


def observed_resource_constraint_state(
    resource: dict[str, Any],
    constraints: dict[str, Any],
    *,
    require_license: bool = False,
) -> tuple[str | None, list[str]]:
    """Return a blocking/unverified reason for observed executable resources."""
    notes: list[str] = []
    permissions = resource.get("permission_classes")
    flows = resource.get("data_flows")
    allowed_licenses = set(constraints.get("allowed_licenses") or [])
    disallowed = set(constraints.get("disallowed_permission_classes") or [])
    security_constrained = bool(constraints.get("offline") or disallowed or constraints.get("privacy") in {"restricted", "sensitive"})
    if security_constrained and resource.get("security_review") == "not-reviewed":
        notes.append("unknown: catalog security review is not complete for the task constraints")

    if constraints.get("offline"):
        if permissions is None:
            notes.append("unknown: permission metadata is missing for the offline constraint")
        elif set(permissions).intersection({"network-egress", "external-data-transfer"}):
            notes.append("blocked: resource declares network-egress or external-data-transfer under an offline constraint")
    if disallowed:
        if permissions is None:
            notes.append("unknown: permission metadata is missing for disallowed permission classes")
        else:
            conflicts = sorted(set(permissions).intersection(disallowed))
            if conflicts:
                notes.append("blocked: resource declares disallowed permission classes: " + ", ".join(conflicts))
    if require_license and allowed_licenses:
        license_id = resource.get("license")
        if not license_id:
            notes.append("unknown: resource license is not identified")
        elif license_id not in allowed_licenses:
            notes.append(f"blocked: resource license {license_id} is not in the allowed license set")
    if constraints.get("privacy") in {"restricted", "sensitive"}:
        if flows is None:
            notes.append("unknown: data-flow metadata is missing for the task privacy constraint")
        else:
            required_outbound = [
                flow for flow in flows
                if flow.get("direction") == "outbound" and flow.get("optional") is False
            ]
            if required_outbound:
                notes.append("blocked: required outbound data flow conflicts with restricted/sensitive privacy")
    if any(note.startswith("blocked:") for note in notes):
        return "blocked", notes
    if notes:
        return "unverified", notes
    return None, notes


def build_preparation_plan(
    task_brief: dict[str, Any],
    environment: dict[str, Any],
    entries: list[dict[str, Any]],
    platforms_data: dict[str, Any],
    capabilities_data: dict[str, Any],
) -> dict[str, Any]:
    """Build a deterministic preparation plan from two explicitly supplied contracts."""
    validate_document(task_brief, TASK_SCHEMA, "task brief")
    validate_document(environment, ENVIRONMENT_SCHEMA, "environment inventory")

    platform = resolve_platform(platforms_data.get("platforms", []), environment["host"]["id"])
    if platform is None:
        raise ValueError(f"unknown host platform: {environment['host']['id']}")

    _, aliases = capability_index(capabilities_data)
    requirements: list[dict[str, Any]] = []
    required_ids: list[str] = []
    for item in task_brief["task"]["required_capabilities"]:
        canonical = next(iter(canonicalize_capabilities([item["id"]], aliases, "task")))
        if canonical in required_ids:
            raise ValueError(f"duplicate required capability after alias normalization: {canonical}")
        required_ids.append(canonical)
        requirements.append({
            "id": canonical,
            "reason": item["reason"],
            "priority": item["priority"],
            "acceptance_criteria": item.get("acceptance_criteria", []),
            **({"preferred_integration_form": item["preferred_integration_form"]} if item.get("preferred_integration_form") else {}),
        })
    required_set = set(required_ids)

    sources_by_capability: dict[str, list[dict[str, Any]]] = {capability: [] for capability in required_ids}
    usable_by_capability: dict[str, list[dict[str, Any]]] = {capability: [] for capability in required_ids}
    unverified_by_capability: dict[str, list[dict[str, Any]]] = {capability: [] for capability in required_ids}
    resolver_native: set[str] = set()
    installed_ids: set[str] = set()
    entries_by_id = {entry["id"]: entry for entry in entries}
    warnings: list[str] = []

    def add_resource(
        raw_capabilities: list[str],
        kind: str,
        reference: str,
        description: str,
        verification: str,
        state: str,
        confidence: str,
        *,
        atlas_installed: bool = False,
    ) -> None:
        canonical_caps = canonicalize_capabilities(raw_capabilities, aliases, f"{kind} capability")
        for capability in canonical_caps:
            if capability not in required_set:
                continue
            source = {
                "kind": kind,
                "reference": reference,
                "description": description,
                "confidence": confidence,
                "verification": verification,
                "status": {"usable": "usable", "unverified": "unverified", "failed": "blocked"}.get(state, "unverified"),
            }
            sources_by_capability[capability].append(source)
            if state == "usable":
                usable_by_capability[capability].append(source)
            elif state == "unverified":
                unverified_by_capability[capability].append(source)
            if state in {"usable", "unverified"} and not atlas_installed:
                resolver_native.add(capability)

    task = task_brief["task"]
    constraints = {
        "offline": False,
        "allowed_licenses": [],
        "disallowed_permission_classes": [],
        "project_scope": "project",
        "privacy": "normal",
        **task.get("constraints", {}),
    }

    host = environment["host"]
    for item in host.get("native_capabilities", []):
        add_resource([item["id"]], "host-native", item["source"], "Observed native host capability", "observed", "usable", "high")
    for item in host.get("available_tools", []):
        constraint_state, constraint_warnings = observed_resource_constraint_state(item, constraints, require_license=False)
        state = "failed" if constraint_state == "blocked" else "unverified" if constraint_state == "unverified" else "usable"
        for note in constraint_warnings:
            warnings.append(f"Host tool {item['name']}: {note}")
        add_resource(item["capabilities"], "host-tool", item["source"], f"Observed host tool: {item['name']}", "observed", state, "high" if state == "usable" else "low")

    project = environment["project"]
    for item in project.get("instruction_files", []):
        add_resource(item.get("capabilities", []), "project-instruction", item["path"], f"Observed {item['kind']} ({item['scope']} scope)", "observed", "usable", "medium")
    for item in project.get("configuration_files", []):
        add_resource(item.get("capabilities", []), "project-configuration", item["path"], f"Observed {item['kind']} configuration ({item['scope']} scope)", "observed", "usable", "medium")
    for item in project.get("local_scripts", []):
        verification = item["verification"]
        state = "usable" if verification == "executed-successfully" else "failed" if verification == "failed" else "unverified"
        constraint_state, constraint_warnings = observed_resource_constraint_state(item, constraints, require_license=True)
        if constraint_state == "blocked":
            state = "failed"
        elif constraint_state == "unverified" and state == "usable":
            state = "unverified"
        for note in constraint_warnings:
            warnings.append(f"Local script {item['path']}: {note}")
        confidence = "high" if state == "usable" else "low"
        add_resource(item["capabilities"], "local-script", item["path"], item["description"], verification, state, confidence)
        if state == "unverified":
            warnings.append(f"Local script {item['path']} is present but has not been verified successfully against task constraints; validate it before adding a duplicate.")
        elif state == "failed":
            warnings.append(f"Local script {item['path']} was observed but failed or conflicts with task constraints; it does not count as capability coverage.")

    for item in project.get("integrations", []):
        verification = item["verification"]
        state = "usable" if verification == "smoke-tested" else "failed" if verification == "failed" else "unverified"
        reference = item.get("source") or item["name"]
        capabilities = list(item["capabilities"])
        atlas_id = item.get("catalog_entry_id")
        resource_for_constraints = dict(item)
        if atlas_id:
            if atlas_id not in entries_by_id:
                raise ValueError(f"unknown installed Atlas catalog entry: {atlas_id}")
            catalog_entry = entries_by_id[atlas_id]
            if not capabilities:
                capabilities = list(catalog_entry.get("capabilities", []))
            catalog_security = catalog_entry.get("security") or {}
            resource_for_constraints["security_review"] = catalog_security.get("review_status", "not-reviewed")
            resource_for_constraints.setdefault("permission_classes", catalog_security.get("permission_classes"))
            resource_for_constraints.setdefault("data_flows", catalog_security.get("data_flows"))
            resource_for_constraints.setdefault("license", catalog_entry.get("license"))
        constraint_state, constraint_warnings = observed_resource_constraint_state(resource_for_constraints, constraints, require_license=True)
        if constraint_state == "blocked":
            state = "failed"
        elif constraint_state == "unverified" and state == "usable":
            state = "unverified"
        for note in constraint_warnings:
            warnings.append(f"Integration {item['name']}: {note}")
        confidence = "high" if state == "usable" else "low"
        if atlas_id:
            if state != "failed":
                installed_ids.add(atlas_id)
            add_resource(capabilities, "installed-atlas-entry", reference, f"Installed Atlas entry: {item['name']} ({item['scope']} scope)", verification, state, confidence, atlas_installed=True)
        else:
            add_resource(capabilities, "existing-integration", reference, f"Existing project integration: {item['name']} ({item['scope']} scope)", verification, state, confidence)
        if state == "unverified":
            warnings.append(f"Integration {item['name']} is present but not fully verified against task constraints; validate it before proposing a duplicate.")
        elif state == "failed":
            warnings.append(f"Integration {item['name']} was observed but failed or conflicts with task constraints; it does not count as capability coverage.")
    normalized_inventory = {
        "format": "agent-atlas-project-inventory",
        "format_version": 1,
        "project": {"name": project["name"], "stack": project.get("stack", [])},
        "host": {
            "id": host["id"],
            **({"version": host["version"]} if host.get("version") else {}),
            **({"surface": host["surface"]} if host.get("surface") else {}),
        },
        "task": {"description": task["outcome"], "required_capabilities": required_ids},
        "existing": {
            "native_capabilities": sorted(resolver_native),
            "installed_entries": sorted(installed_ids),
        },
    }
    resolution = resolve_inventory(normalized_inventory, entries, platforms_data, capabilities_data)
    candidates_by_capability: dict[str, list[dict[str, Any]]] = {capability: [] for capability in required_ids}
    viable_resolution_candidates: list[dict[str, Any]] = []

    for candidate in resolution["candidates"]:
        entry = entries_by_id[candidate["id"]]
        notes = constraint_notes(entry, constraints)
        blocked = bool(notes)
        form = integration_form(entry.get("type", ""))
        summary = {
            "id": candidate["id"],
            "name": candidate.get("name"),
            "type": entry.get("type", "unknown"),
            "upstream": candidate.get("upstream"),
            "compatibility_level": candidate["compatibility"]["level"],
            "compatibility_notes": candidate["compatibility"].get("notes"),
            "candidate_class": candidate["candidate_class"],
            "license": entry.get("license"),
            "security_review": candidate["security_review"],
            "permission_classes": (entry.get("security") or {}).get("permission_classes", []),
            "evidence": candidate.get("evidence", []),
            "target_integration_form": form,
            "confidence": "medium" if candidate["candidate_class"] == "eligible-for-human-review" else "low",
            "blocked_by_constraints": blocked,
            "constraint_notes": notes,
            "cautions": candidate.get("cautions", []),
        }
        for capability in candidate["matched_capabilities"]:
            if capability in candidates_by_capability:
                candidates_by_capability[capability].append(summary)
        if not blocked:
            viable_resolution_candidates.append(candidate)

    # Recompute set plans after task constraints have excluded unsafe candidates.
    gaps = sorted(resolution["coverage"]["gaps"])
    selection_plans, selection_search = build_selection_plans(
        viable_resolution_candidates, gaps, installed_ids
    )

    coverage = {
        "required": sorted(required_set),
        "covered_by_host_native": sorted(
            cap for cap in required_set
            if any(source["kind"] in {"host-native", "host-tool"} for source in usable_by_capability[cap])
        ),
        "covered_by_project_instructions": sorted(
            cap for cap in required_set
            if any(source["kind"] == "project-instruction" for source in usable_by_capability[cap])
        ),
        "covered_by_project_configuration": sorted(
            cap for cap in required_set
            if any(source["kind"] == "project-configuration" for source in usable_by_capability[cap])
        ),
        "covered_by_local_scripts": sorted(
            cap for cap in required_set
            if any(source["kind"] == "local-script" for source in usable_by_capability[cap])
        ),
        "covered_by_existing_integrations": sorted(
            cap for cap in required_set
            if any(source["kind"] == "existing-integration" for source in usable_by_capability[cap])
        ),
        "covered_by_installed_atlas_entries": sorted(
            cap for cap in required_set
            if any(source["kind"] == "installed-atlas-entry" for source in usable_by_capability[cap])
        ),
        "unverified_existing": sorted(
            cap for cap in required_set
            if unverified_by_capability[cap] and not usable_by_capability[cap]
        ),
        "gaps": gaps,
    }

    priority_order = {
        "host-native": 0, "host-tool": 1, "local-script": 2,
        "existing-integration": 3, "installed-atlas-entry": 4,
        "project-configuration": 5, "project-instruction": 6,
    }
    decisions: list[dict[str, Any]] = []
    for requirement in requirements:
        capability = requirement["id"]
        usable_sources = sorted(usable_by_capability[capability], key=lambda item: priority_order[item["kind"]])
        unverified_sources = unverified_by_capability[capability]
        candidates = sorted(
            candidates_by_capability[capability],
            key=lambda item: (item["blocked_by_constraints"], item["confidence"] != "medium", item["id"]),
        )
        if usable_sources:
            primary = usable_sources[0]
            status_by_kind = {
                "host-native": "covered-by-host-native", "host-tool": "covered-by-host-native",
                "project-instruction": "covered-by-project-instructions",
                "project-configuration": "covered-by-project-configuration",
                "local-script": "covered-by-local-script",
                "existing-integration": "covered-by-existing-integration",
                "installed-atlas-entry": "covered-by-installed-atlas-entry",
            }
            coverage_status = status_by_kind[primary["kind"]]
            action_by_kind = {
                "host-native": "no-change", "host-tool": "no-change",
                "project-instruction": "reuse-existing", "project-configuration": "reuse-existing",
                "local-script": "use-local-script", "existing-integration": "reuse-existing",
                "installed-atlas-entry": "reuse-existing",
            }
            action = action_by_kind[primary["kind"]]
            target_form = source_form(primary["kind"])
            confidence = primary["confidence"]
            explanation = f"Reuse observed {primary['kind']} source {primary['reference']}; no duplicate component is needed."
        elif unverified_sources:
            primary = unverified_sources[0]
            coverage_status = "present-but-unverified"
            action = "review-existing"
            target_form = source_form(primary["kind"])
            confidence = "low"
            explanation = f"An existing source is present at {primary['reference']}, but it has not been verified successfully. Validate it before considering a duplicate."
        else:
            coverage_status = "gap"
            preferred_form = requirement.get("preferred_integration_form")
            viable = [candidate for candidate in candidates if not candidate["blocked_by_constraints"] and not candidate["candidate_class"].startswith("blocked-")]
            if preferred_form == "project-instructions":
                action = "add-project-instructions"
                target_form = "project-instructions"
                confidence = "medium"
                explanation = "The task brief prefers a scoped project instruction for this gap. Draft the smallest relevant instruction and ask for review before writing it."
            elif preferred_form == "local-script":
                action = "create-local-script"
                target_form = "local-script"
                confidence = "medium"
                explanation = "The task brief prefers a project-local script. Design a deterministic, reviewable script and obtain approval before creating or executing it."
            elif preferred_form == "manual-fallback":
                action = "manual-fallback"
                target_form = "manual-fallback"
                confidence = "low"
                explanation = "The task brief prefers a manual or project-local fallback; do not add an external component."
            elif viable:
                primary_candidate = viable[0]
                target_form = preferred_form or primary_candidate["target_integration_form"]
                confidence = primary_candidate["confidence"]
                if primary_candidate["candidate_class"] == "eligible-for-human-review":
                    action = {
                        "on-demand-skill": "add-on-demand-skill",
                        "agent": "add-agent",
                        "configure-integration": "configure-integration",
                        "plugin": "configure-integration",
                        "memory": "configure-integration",
                    }.get(target_form, "research-candidate")
                    explanation = f"Propose {primary_candidate['id']} as a {target_form} addition. Verify the exact upstream artifact, permissions, data flows, license, and rollback, then obtain approval; nothing is installed by this plan."
                else:
                    action = "research-candidate"
                    explanation = f"No existing source covers this capability. Research {primary_candidate['id']} as a {target_form} candidate against current upstream documentation; it is not eligible for an installation recommendation."
            else:
                action = "manual-fallback"
                target_form = preferred_form if preferred_form == "manual-fallback" else "manual-fallback"
                confidence = "low"
                explanation = "No unblocked Atlas candidate is available. Search authoritative sources or use a manual/project-local fallback."
        decisions.append({
            "capability": capability,
            "reason": requirement["reason"],
            "priority": requirement["priority"],
            "acceptance_criteria": requirement["acceptance_criteria"],
            "coverage_status": coverage_status,
            "action": action,
            "target_integration_form": target_form,
            "project_scope": constraints["project_scope"],
            "confidence": confidence,
            "sources": sources_by_capability[capability],
            "candidates": candidates,
            "explanation": explanation,
        })

    if not gaps and not coverage["unverified_existing"]:
        decision = "no-additions-needed"
    elif any(
        item["coverage_status"] == "gap" and any(
            not candidate["blocked_by_constraints"] and not candidate["candidate_class"].startswith("blocked-")
            for candidate in item["candidates"]
        )
        for item in decisions
    ) or coverage["unverified_existing"]:
        decision = "research-required"
    elif any(item["candidates"] for item in decisions):
        decision = "all-candidates-blocked"
    else:
        decision = "no-catalog-candidate"

    if not host.get("version"):
        warnings.append("Host version was not supplied; version-scoped compatibility remains unknown.")
    if not host.get("surface"):
        warnings.append("Host product surface was not supplied; surface-scoped compatibility remains unknown.")
    if environment.get("observed_at"):
        warnings.append(f"Environment facts were reported as observed at {environment['observed_at']}; re-check volatile state before approval.")
    if constraints.get("offline"):
        warnings.append("Offline constraint blocks candidates declaring network-egress or external-data-transfer permissions.")
    if constraints.get("allowed_licenses"):
        warnings.append("Only exact license-string matches are allowed; NOASSERTION and unknown licenses are blocked.")

    return {
        "format": "agent-atlas-preparation-plan",
        "format_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "task": {
            "outcome": task["outcome"],
            "required_capabilities": requirements,
            "constraints": constraints,
            "deliverables": task.get("deliverables", []),
            "non_goals": task.get("non_goals", []),
        },
        "project": {
            "name": project["name"],
            "stack": project.get("stack", []),
            "scope": constraints["project_scope"],
        },
        "host": {
            "id": platform["id"],
            "name": platform["name"],
            "version": host.get("version"),
            "surface": host.get("surface"),
            "os": host.get("os"),
        },
        "catalog_snapshot": resolution["catalog_snapshot"],
        "coverage": coverage,
        "capability_decisions": decisions,
        "selection_plans": selection_plans,
        "selection_search": selection_search,
        "decision": decision,
        "warnings": warnings,
        "safety": {
            "automatic_installation": False,
            "approval_required": True,
            "note": "This plan compares observed capabilities and research leads only. It never installs, executes, configures, grants scopes, or authorizes data transfer. Verify exact upstream details and obtain approval before side effects.",
        },
    }


def command_prepare(args: argparse.Namespace) -> int:
    task_brief = read_json(Path(args.task_brief).expanduser())
    environment = read_json(Path(args.environment).expanduser())
    plan = build_preparation_plan(
        task_brief,
        environment,
        read_json(REGISTRY),
        read_json(PLATFORMS),
        read_json(CAPABILITIES),
    )
    write_json(Path(args.output).expanduser(), plan, args.force)
    print(f"Wrote preparation plan to {args.output}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task-brief", required=True, help="host-neutral task brief JSON")
    parser.add_argument("--environment", required=True, help="observed project/host inventory JSON")
    parser.add_argument("--output", required=True, help="preparation plan output path")
    parser.add_argument("--force", action="store_true", help="overwrite an existing output file")
    args = parser.parse_args(argv)
    try:
        return command_prepare(args)
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
