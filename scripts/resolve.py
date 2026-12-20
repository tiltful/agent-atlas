#!/usr/bin/env python3
"""Evidence-aware, project-aware Agent Atlas resolver and metadata lockfile tool.

This tool never installs, executes, or configures third-party components.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "entries.json"
PLATFORMS = ROOT / "platforms" / "capabilities.json"
CAPABILITIES = ROOT / "registry" / "capabilities.json"
PROJECT_INVENTORY_SCHEMA = ROOT / "schemas" / "project-inventory.schema.json"
STOP_WORDS = {
    "the", "and", "for", "with", "from", "into", "using", "need", "want",
    "для", "это", "как", "при", "над", "или", "что", "мой", "мне", "нужно", "хочу",
}
COMPATIBILITY_WEIGHT = {"native": 20, "adapter": 15, "mcp": 12, "manual": 6, "unknown": 0, "no": -100}
SECURITY_WEIGHT = {"reviewed": 8, "not-applicable": 6, "not-reviewed": -10, "concerns-found": -50}


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc


def write_json(path: Path, value: Any, force: bool = False) -> None:
    destination = path.expanduser().resolve()
    protected_roots = [ROOT / "registry", ROOT / "platforms", ROOT / "scripts", ROOT / "tests", ROOT / ".github"]
    protected_files = [ROOT / "atlas.manifest.json", ROOT / "atlas.schema.json"]
    if destination in {item.resolve() for item in protected_files} or any(root.resolve() in destination.parents for root in protected_roots):
        raise ValueError(f"refusing to write generated output into protected repository metadata: {destination}")
    path = destination
    if path.exists() and not force:
        raise ValueError(f"refusing to overwrite {path}; pass --force")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def normalize(value: str) -> str:
    return value.casefold().replace("_", "-").strip()


def resolve_platform(platforms: list[dict[str, Any]], requested: str) -> dict[str, Any] | None:
    key = normalize(requested)
    return next((p for p in platforms if key in {normalize(p["id"]), *(normalize(a) for a in p.get("aliases", []))}), None)


def tokens(value: str) -> set[str]:
    return {t for t in re.findall(r"[^\W_][\w+#.-]{1,}", value.casefold(), flags=re.UNICODE) if t not in STOP_WORDS}


def capability_index(data: dict[str, Any]) -> tuple[dict[str, dict[str, Any]], dict[str, str]]:
    records = {item["id"]: item for item in data.get("capabilities", [])}
    aliases: dict[str, str] = {}
    for item in records.values():
        for label in [item["id"], *item.get("aliases", [])]:
            key = normalize(label)
            previous = aliases.get(key)
            if previous is not None and previous != item["id"]:
                raise ValueError(f"ambiguous capability alias {label!r}: maps to both {previous} and {item['id']}")
            aliases[key] = item["id"]
    return records, aliases


def canonicalize_capabilities(values: list[str], aliases: dict[str, str], field: str) -> set[str]:
    canonical: set[str] = set()
    unknown: list[str] = []
    for value in values:
        resolved = aliases.get(normalize(value))
        if resolved is None:
            unknown.append(value)
        else:
            canonical.add(resolved)
    if unknown:
        raise ValueError(f"unknown {field} capability IDs or aliases: " + ", ".join(sorted(set(unknown))))
    return canonical


def registry_digest(value: Any) -> str:
    payload = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()



def derive_immutable_upstream_revision(entry: dict[str, Any]) -> str | None:
    """Return a Git commit pin only when every verified claim shares it and cites that repo."""
    upstream = entry.get("upstream")
    if not isinstance(upstream, str):
        return None
    parsed_upstream = urlparse(upstream)
    if parsed_upstream.scheme != "https" or parsed_upstream.hostname != "github.com":
        return None
    repo_parts = parsed_upstream.path.strip("/").removesuffix(".git").split("/")
    if len(repo_parts) != 2 or not all(repo_parts):
        return None
    owner, repository = repo_parts

    evidence = entry.get("claim_evidence")
    reviews = entry.get("claim_reviews")
    if not isinstance(evidence, list) or not evidence or not isinstance(reviews, list):
        return None
    review_by_claim = {
        item.get("claim", "").strip().casefold(): item
        for item in reviews
        if isinstance(item, dict) and isinstance(item.get("claim"), str)
    }
    revisions: set[str] = set()
    for record in evidence:
        if not isinstance(record, dict) or not isinstance(record.get("claim"), str):
            return None
        revision = record.get("reviewed_revision")
        if not isinstance(revision, str) or re.fullmatch(r"[a-f0-9]{40,64}", revision) is None:
            return None
        revisions.add(revision)
        review = review_by_claim.get(record["claim"].strip().casefold())
        if (
            review is None
            or review.get("assessment") != "confirmed"
            or review.get("reviewed_revision_kind") != "upstream-commit"
            or review.get("reviewed_revision") != revision
        ):
            return None
        sources = record.get("sources")
        if not isinstance(sources, list):
            return None
        matching_source = False
        for source in sources:
            if not isinstance(source, str):
                continue
            parsed_source = urlparse(source)
            segments = parsed_source.path.strip("/").split("/")
            if (
                parsed_source.scheme == "https"
                and parsed_source.hostname == "github.com"
                and len(segments) >= 3
                and segments[0] == owner
                and segments[1] == repository
                and revision in segments[2:]
            ):
                matching_source = True
                break
        if not matching_source:
            return None
    return next(iter(revisions)) if len(revisions) == 1 else None


def inventory_errors(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["inventory must be a JSON object"]
    if data.get("format") != "agent-atlas-project-inventory" or data.get("format_version") != 1:
        errors.append("format must be agent-atlas-project-inventory with format_version 1")
    project = data.get("project")
    host = data.get("host")
    task = data.get("task")
    existing = data.get("existing", {})
    if not isinstance(project, dict) or not isinstance(project.get("name"), str) or not project["name"].strip():
        errors.append("project.name is required")
    if not isinstance(host, dict) or not isinstance(host.get("id"), str) or not host["id"].strip():
        errors.append("host.id is required")
    if not isinstance(task, dict) or not isinstance(task.get("description"), str) or not task["description"].strip():
        errors.append("task.description is required")
    if not isinstance(task, dict) or not isinstance(task.get("required_capabilities"), list) or not task["required_capabilities"]:
        errors.append("task.required_capabilities must be a non-empty array of capability IDs or aliases")
    elif not all(isinstance(value, str) and value.strip() for value in task["required_capabilities"]):
        errors.append("task.required_capabilities must contain only non-empty strings")
    if isinstance(project, dict) and "stack" in project:
        if not isinstance(project["stack"], list) or not all(isinstance(value, str) and value.strip() for value in project["stack"]):
            errors.append("project.stack must be an array of non-empty strings")
    if isinstance(host, dict):
        for key in ("version", "surface"):
            if key in host and (not isinstance(host[key], str) or not host[key].strip()):
                errors.append(f"host.{key} must be a non-empty string when provided")
    if not isinstance(existing, dict):
        errors.append("existing must be an object")
    else:
        for key in ("native_capabilities", "installed_entries"):
            if key in existing and (not isinstance(existing[key], list) or not all(isinstance(x, str) and x.strip() for x in existing[key])):
                errors.append(f"existing.{key} must be an array of non-empty strings")
    # Keep the executable input contract aligned with the published JSON Schema.
    # The explicit checks above retain concise, stable diagnostics for common mistakes;
    # schema validation additionally enforces closed objects and uniqueness constraints.
    schema = read_json(PROJECT_INVENTORY_SCHEMA)
    validator = Draft202012Validator(schema)
    for error in validator.iter_errors(data):
        location = ".".join(str(part) for part in error.absolute_path)
        message = f"{location or 'inventory'}: {error.message}"
        if message not in errors:
            errors.append(message)
    return errors


def assess_candidate(
    entry: dict[str, Any],
    platform_id: str,
    required: set[str],
    query_tokens: set[str],
    today: date,
    host_surface: str | None = None,
    host_version: str | None = None,
) -> dict[str, Any]:
    compatibility = entry.get("compatibility", {}).get(platform_id) or {}
    level = compatibility.get("level", "unknown")
    declared_level = level
    surface_scoped = host_surface is None or any(normalize(item) == normalize(host_surface) for item in compatibility.get("surfaces", []))
    version_scoped = host_version is None or host_version in compatibility.get("tested_versions", [])
    if declared_level != "no":
        if host_surface is not None and not surface_scoped:
            level = "unknown"
        if host_version is not None and not version_scoped:
            level = "unknown"
    security = entry.get("security") or {}
    review = security.get("review_status", "not-reviewed")
    status = entry.get("status", "discovered")
    matched_caps = sorted(required.intersection(entry.get("capabilities", [])))
    text = " ".join([
        entry.get("name", ""), entry.get("summary", ""),
        " ".join(entry.get("tags", [])), " ".join(entry.get("category", [])),
    ])
    matched_terms = sorted(query_tokens.intersection(tokens(text)))
    score_parts = {
        "capability_coverage": 100 * len(matched_caps),
        "compatibility": COMPATIBILITY_WEIGHT.get(level, 0),
        "catalog_status": 15 if status == "verified" else (0 if status == "researching" else -5),
        "security_review": SECURITY_WEIGHT.get(review, -10),
        "text_relevance": min(20, 2 * len(matched_terms)),
    }
    cautions: list[str] = []
    checked = entry.get("last_checked")
    age_days = None
    try:
        age_days = (today - date.fromisoformat(checked)).days
    except (TypeError, ValueError):
        cautions.append("last_checked is missing or invalid")
    evidence_fresh = age_days is not None and 0 <= age_days <= 90
    if age_days is None:
        score_parts["freshness"] = -20
    elif age_days < 0:
        score_parts["freshness"] = -20
        cautions.append("last_checked is future-dated")
    elif age_days > 180:
        score_parts["freshness"] = -20
        cautions.append(f"catalog evidence is {age_days} days old")
    elif age_days > 90:
        score_parts["freshness"] = -10
        cautions.append(f"catalog evidence is {age_days} days old")
    else:
        score_parts["freshness"] = 0
    maintenance = entry.get("maintenance") or {}
    if maintenance.get("archived") is True:
        score_parts["maintenance"] = -100
        cautions.append("upstream is marked archived")
    elif maintenance.get("archived") is None:
        score_parts["maintenance"] = -2
        cautions.append("upstream maintenance state is unknown")
    else:
        score_parts["maintenance"] = 0
    permissions = security.get("permission_classes") or []
    if "unknown" in permissions:
        cautions.append("permission surface includes unknown")
    if "permission_classes" not in security:
        cautions.append("permission classes have not been assessed")
    elif not permissions:
        cautions.append("no permission classes are declared; confirm this is an explicit assessment")
    if "data_flows" not in security:
        cautions.append("data flows have not been assessed")
    elif not security["data_flows"]:
        cautions.append("no data flows are declared; confirm this is an explicit assessment")
    if entry.get("license") in (None, "", "NOASSERTION"):
        cautions.append("license is not established")
    if level == "unknown":
        cautions.append("host compatibility is unknown")
    if level == "no":
        cautions.append("the catalog explicitly marks this host as incompatible")
    if host_surface is not None and not surface_scoped:
        cautions.append(f"compatibility is not verified for the requested surface: {host_surface}")
    if host_version is not None and not version_scoped:
        cautions.append(f"compatibility is not verified for the exact host version: {host_version}")
    if status != "verified":
        cautions.append(f"catalog status is {status}; this is a research lead")
    security_review_fresh = review == "not-applicable"
    if review == "reviewed":
        reviewed_on = security.get("reviewed_on")
        try:
            review_age = (today - date.fromisoformat(reviewed_on)).days
            security_review_fresh = 0 <= review_age <= 90
        except (TypeError, ValueError):
            security_review_fresh = False
        if not security_review_fresh:
            score_parts["security_review_freshness"] = -20
            cautions.append("security review date is missing, future-dated, or older than 90 days")
        else:
            score_parts["security_review_freshness"] = 0
    if review == "concerns-found":
        cautions.append("security review found concerns; do not install routinely")

    score = sum(score_parts.values())
    permissions_assessed = "permission_classes" in security and "unknown" not in permissions
    data_flows_assessed = "data_flows" in security
    if not permissions_assessed:
        cautions.append("permission classes are missing or include unknown permissions")
    if not data_flows_assessed:
        cautions.append("data-flow assessment is missing")
    ready = (
        status == "verified"
        and level in {"native", "adapter", "mcp", "manual"}
        and (host_surface is None or surface_scoped)
        and (host_version is None or version_scoped)
        and review in {"reviewed", "not-applicable"}
        and evidence_fresh
        and security_review_fresh
        and permissions_assessed
        and data_flows_assessed
        and entry.get("license") not in (None, "", "NOASSERTION")
        and maintenance.get("archived") is False
    )
    return {
        "id": entry["id"],
        "name": entry.get("name"),
        "score": score,
        "score_breakdown": score_parts,
        "matched_capabilities": matched_caps,
        "matched_terms": matched_terms,
        "compatibility": {
            "level": level,
            "notes": compatibility.get("notes"),
            "surfaces": compatibility.get("surfaces"),
            "tested_versions": compatibility.get("tested_versions"),
        },
        "catalog_status": status,
        "security_review": review,
        "candidate_class": "eligible-for-human-review" if ready else "research-lead-only",
        "install_recommendation": False,
        "cautions": cautions,
        "upstream": entry.get("upstream"),
        "evidence": entry.get("evidence", []),
    }



def build_selection_plans(
    candidates: list[dict[str, Any]],
    gaps: list[str],
    installed_ids: set[str],
    max_states: int = 5000,
    max_plans: int = 5,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Find bounded, deterministic candidate sets that cover every remaining gap.

    This is metadata planning only. It never upgrades a research lead into an
    eligible candidate and never treats missing relationship metadata as proof
    of compatibility.
    """
    search_info = {
        "algorithm": "bounded-deterministic-depth-first",
        "state_limit": max_states,
        "explored_states": 0,
        "truncated": False,
    }
    if not gaps:
        return [], search_info

    by_id = {candidate["id"]: candidate for candidate in candidates}
    roots = [
        candidate for candidate in candidates
        if not candidate.get("dependency_only")
        and not candidate["candidate_class"].startswith("blocked-")
        and candidate.get("matched_capabilities")
    ]
    roots.sort(key=lambda item: (-item["score"], item["id"]))
    explored = 0
    truncated = False
    found: dict[tuple[str, ...], dict[str, Any]] = {}

    def dependency_closure(root_id: str) -> set[str] | None:
        selected: set[str] = set()
        pending = [root_id]
        while pending:
            entry_id = pending.pop()
            if entry_id in installed_ids or entry_id in selected:
                continue
            candidate = by_id.get(entry_id)
            if candidate is None or candidate["candidate_class"].startswith("blocked-"):
                return None
            if candidate.get("missing_dependencies") or candidate.get("conflicts_with_installed"):
                return None
            selected.add(entry_id)
            required = (candidate.get("relationships") or {}).get("requires", [])
            pending.extend(sorted(required, reverse=True))
        return selected

    def conflicts_with(selection: set[str]) -> bool:
        for entry_id in selection:
            candidate = by_id[entry_id]
            conflicts = set(candidate.get("conflicts_with_candidates", []))
            for other_id in selection:
                if other_id == entry_id:
                    continue
                other = by_id[other_id]
                if other_id in conflicts or entry_id in set(other.get("conflicts_with_candidates", [])):
                    return True
        return False

    def visit(selected_roots: frozenset[str], selected_entries: frozenset[str], covered: frozenset[str]) -> None:
        nonlocal explored, truncated
        if explored >= max_states:
            truncated = True
            return
        explored += 1
        if set(gaps).issubset(covered):
            entry_ids = tuple(sorted(selected_entries))
            root_ids = tuple(sorted(selected_roots))
            chosen = [by_id[entry_id] for entry_id in entry_ids]
            review_status = (
                "eligible-for-human-review"
                if all(item["candidate_class"] == "eligible-for-human-review" for item in chosen)
                else "research-lead-only"
            )
            found[root_ids] = {
                "root_entries": list(root_ids),
                "entries": list(entry_ids),
                "dependency_entries": sorted(set(entry_ids) - set(root_ids)),
                "covered_capabilities": sorted(covered.intersection(gaps)),
                "score": sum(item["score"] for item in chosen),
                "review_status": review_status,
                "explanation": (
                    "Covers every remaining capability gap; required dependencies are included. "
                    "This is a review plan, not an installation recommendation."
                ),
            }
            return

        remaining = set(gaps) - set(covered)
        options_by_capability = {
            capability: [
                candidate for candidate in roots
                if capability in candidate["matched_capabilities"]
                and candidate["id"] not in selected_roots
            ]
            for capability in remaining
        }
        next_capability = min(
            remaining,
            key=lambda capability: (len(options_by_capability[capability]), capability),
        )
        options = options_by_capability[next_capability]
        for index, candidate in enumerate(options):
            closure = dependency_closure(candidate["id"])
            if closure is None:
                continue
            combined = set(selected_entries) | closure
            if conflicts_with(combined):
                continue
            next_covered = set(covered) | set(candidate["matched_capabilities"])
            visit(
                selected_roots | {candidate["id"]},
                frozenset(combined),
                frozenset(next_covered),
            )
            if explored >= max_states:
                if index < len(options) - 1:
                    truncated = True
                break

    visit(frozenset(), frozenset(), frozenset())
    plans = sorted(
        found.values(),
        key=lambda plan: (-plan["score"], len(plan["entries"]), tuple(plan["entries"])),
    )[:max_plans]
    search_info.update({"explored_states": explored, "truncated": truncated})
    return plans, search_info


def resolve_inventory(inventory: dict[str, Any], entries: list[dict[str, Any]], platforms_data: dict[str, Any], capabilities_data: dict[str, Any]) -> dict[str, Any]:
    errors = inventory_errors(inventory)
    if errors:
        raise ValueError("\n".join(errors))
    platforms = platforms_data.get("platforms", [])
    platform = resolve_platform(platforms, inventory["host"]["id"])
    if platform is None:
        raise ValueError(f"unknown host platform: {inventory['host']['id']}")
    requested_surface = inventory["host"].get("surface")
    if requested_surface is not None:
        known_surfaces = platform.get("product_surfaces", [])
        if not any(normalize(item) == normalize(requested_surface) for item in known_surfaces):
            raise ValueError(
                f"unknown surface {requested_surface!r} for {platform['id']}; "
                f"known surfaces: {', '.join(known_surfaces) or 'not recorded'}"
            )
    _, aliases = capability_index(capabilities_data)
    requested = inventory["task"]["required_capabilities"]
    required = canonicalize_capabilities(requested, aliases, "required")
    existing = inventory.get("existing", {})
    native = canonicalize_capabilities(existing.get("native_capabilities", []), aliases, "native")
    installed_ids = set(existing.get("installed_entries", []))
    unknown_installed = sorted(installed_ids - {e["id"] for e in entries})
    if unknown_installed:
        raise ValueError("unknown installed catalog IDs: " + ", ".join(unknown_installed))

    installed_caps = {
        cap for entry in entries if entry["id"] in installed_ids
        for cap in entry.get("capabilities", [])
    }
    covered_native = sorted(required.intersection(native))
    covered_installed = sorted(required.intersection(installed_caps))
    covered = set(covered_native) | set(covered_installed)
    gaps = sorted(required - covered)
    query = inventory["task"]["description"] + " " + " ".join(inventory["project"].get("stack", []))
    query_tokens = tokens(query)
    today = date.today()
    entries_by_id = {entry["id"]: entry for entry in entries}
    candidates_by_id: dict[str, dict[str, Any]] = {}
    for entry in entries:
        if entry.get("status") in {"deprecated", "rejected"} or entry["id"] in installed_ids:
            continue
        result = assess_candidate(
            entry, platform["id"], set(gaps), query_tokens, today,
            inventory["host"].get("surface"), inventory["host"].get("version"),
        )
        if result["matched_capabilities"]:
            result["dependency_only"] = False
            result["required_for"] = []
            if result["compatibility"]["level"] == "no":
                result["candidate_class"] = "blocked-by-incompatible-host"
            candidates_by_id[entry["id"]] = result

    # Include transitive prerequisites even when they do not directly match a task capability.
    pending_dependencies = [
        (dependency_id, candidate_id)
        for candidate_id, candidate in candidates_by_id.items()
        for dependency_id in (entries_by_id[candidate_id].get("relationships") or {}).get("requires", [])
    ]
    processed_edges: set[tuple[str, str]] = set()
    while pending_dependencies:
        dependency_id, parent_id = pending_dependencies.pop()
        edge = (dependency_id, parent_id)
        if edge in processed_edges or dependency_id in installed_ids:
            continue
        processed_edges.add(edge)
        dependency_entry = entries_by_id.get(dependency_id)
        if dependency_entry is None or dependency_entry.get("status") in {"deprecated", "rejected"}:
            continue
        if dependency_id not in candidates_by_id:
            dependency_candidate = assess_candidate(
                dependency_entry, platform["id"], set(), query_tokens, today,
                inventory["host"].get("surface"), inventory["host"].get("version"),
            )
            dependency_candidate["dependency_only"] = True
            dependency_candidate["required_for"] = []
            if dependency_candidate["compatibility"]["level"] == "no":
                dependency_candidate["candidate_class"] = "blocked-by-incompatible-host"
            candidates_by_id[dependency_id] = dependency_candidate
            for transitive_id in (dependency_entry.get("relationships") or {}).get("requires", []):
                pending_dependencies.append((transitive_id, dependency_id))
        if parent_id not in candidates_by_id[dependency_id]["required_for"]:
            candidates_by_id[dependency_id]["required_for"].append(parent_id)

    candidates = list(candidates_by_id.values())
    candidate_ids = set(candidates_by_id)
    for candidate in candidates:
        source = entries_by_id[candidate["id"]]
        relationships = source.get("relationships") or {}
        conflicts = sorted(set(relationships.get("conflicts", [])) & installed_ids)
        missing_dependencies = sorted(set(relationships.get("requires", [])) - installed_ids - candidate_ids)
        overlaps = sorted(set(relationships.get("overlaps", [])) & installed_ids)
        conflicts_with_candidates = sorted(set(relationships.get("conflicts", [])) & (candidate_ids - {candidate["id"]}))
        required_candidates = sorted(set(relationships.get("requires", [])) & candidate_ids)
        candidate["relationships"] = relationships
        candidate["conflicts_with_installed"] = conflicts
        candidate["conflicts_with_candidates"] = conflicts_with_candidates
        candidate["required_candidates"] = required_candidates
        candidate["missing_dependencies"] = missing_dependencies
        candidate["overlaps_with_installed"] = overlaps
        if conflicts:
            candidate["score_breakdown"]["known_conflicts"] = -100 * len(conflicts)
            candidate["score"] -= 100 * len(conflicts)
            candidate["candidate_class"] = "blocked-by-known-conflict"
            candidate["cautions"].append("conflicts with already-installed entries: " + ", ".join(conflicts))
        elif missing_dependencies:
            candidate["candidate_class"] = "blocked-by-missing-dependencies"
            candidate["cautions"].append("required entries are not installed or present as candidates: " + ", ".join(missing_dependencies))
        if conflicts_with_candidates:
            candidate["cautions"].append("cannot be selected together with these candidates: " + ", ".join(conflicts_with_candidates))
        if required_candidates:
            candidate["cautions"].append("requires selecting these candidate entries too: " + ", ".join(required_candidates))
        if overlaps:
            candidate["score_breakdown"]["overlap_with_installed"] = -25 * len(overlaps)
            candidate["score"] -= 25 * len(overlaps)
            candidate["cautions"].append("overlaps with already-installed entries: " + ", ".join(overlaps))
    candidates.sort(key=lambda item: (-item["score"], item["id"]))
    selection_constraints = sorted({
        tuple(sorted((candidate["id"], conflicting_id)))
        for candidate in candidates
        for conflicting_id in candidate["conflicts_with_candidates"]
        if conflicting_id in candidate_ids
    })
    selection_plans, selection_search = build_selection_plans(candidates, gaps, installed_ids)
    return {
        "format": "agent-atlas-resolution",
        "format_version": 2,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project": inventory["project"],
        "host": {"id": platform["id"], "name": platform["name"], "version": inventory["host"].get("version"), "surface": inventory["host"].get("surface")},
        "task": {**inventory["task"], "required_capabilities": sorted(required)},
        "catalog_snapshot": {
            "registry_sha256": registry_digest(entries),
            "platforms_sha256": registry_digest(platforms_data),
            "capabilities_sha256": registry_digest(capabilities_data),
        },
        "existing": {"native_capabilities": sorted(native), "installed_entries": sorted(installed_ids)},
        "coverage": {
            "required": sorted(required),
            "covered_natively": covered_native,
            "covered_by_installed_components": covered_installed,
            "gaps": gaps,
        },
        "candidates": candidates,
        "selection_constraints": [
            {"type": "mutually-exclusive", "entries": list(pair)}
            for pair in selection_constraints
        ],
        "selection_plans": selection_plans,
        "selection_search": selection_search,
        "decision": (
            "no-additions-needed" if not gaps
            else "research-required" if any(
                not item["candidate_class"].startswith("blocked-")
                for item in candidates if not item["dependency_only"]
            )
            else "all-candidates-blocked" if any(not item["dependency_only"] for item in candidates)
            else "no-catalog-candidate"
        ),
        "safety": {
            "automatic_installation": False,
            "approval_required": True,
            "note": "Scores rank discovery candidates; they are not quality, security, or compatibility certifications. Research beyond Atlas when coverage is incomplete.",
        },
    }


def command_resolve(args: argparse.Namespace) -> int:
    inventory = read_json(Path(args.inventory).expanduser())
    report = resolve_inventory(inventory, read_json(REGISTRY), read_json(PLATFORMS), read_json(CAPABILITIES))
    write_json(Path(args.output).expanduser(), report, args.force)
    print(f"Wrote resolution report to {args.output}")
    return 0


def command_lock(args: argparse.Namespace) -> int:
    report = read_json(Path(args.resolution).expanduser())
    schema = read_json(ROOT / "schemas" / "resolution.schema.json")
    report_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(report))
    if report_errors:
        first = report_errors[0]
        location = ".".join(str(part) for part in first.absolute_path) or "resolution"
        raise ValueError(f"invalid resolution report at {location}: {first.message}")

    entries = read_json(REGISTRY)
    platforms_data = read_json(PLATFORMS)
    capabilities_data = read_json(CAPABILITIES)
    by_id = {entry["id"]: entry for entry in entries}
    selected_ids = list(dict.fromkeys(args.select))
    if not selected_ids:
        raise ValueError("select at least one catalog ID")
    unknown = sorted(set(selected_ids) - set(by_id))
    if unknown:
        raise ValueError("unknown catalog IDs: " + ", ".join(unknown))
    current_snapshot = {
        "registry_sha256": registry_digest(entries),
        "platforms_sha256": registry_digest(platforms_data),
        "capabilities_sha256": registry_digest(capabilities_data),
    }
    expected_snapshot = report.get("catalog_snapshot") or {}
    if any(expected_snapshot.get(key) != value for key, value in current_snapshot.items()):
        raise ValueError("resolution report is missing a valid Atlas snapshot digest or catalog/platform/capability metadata has changed; regenerate the report")

    # Rebuild the inventory and rerun discovery; never trust copied candidate classifications.
    host = {"id": report["host"]["id"]}
    for field in ("version", "surface"):
        if report["host"].get(field) is not None:
            host[field] = report["host"][field]
    inventory = {
        "format": "agent-atlas-project-inventory",
        "format_version": 1,
        "project": report["project"],
        "host": host,
        "task": {"description": report["task"]["description"], "required_capabilities": report["task"]["required_capabilities"]},
        "existing": {"native_capabilities": report["existing"]["native_capabilities"], "installed_entries": report["existing"]["installed_entries"]},
    }
    fresh_report = resolve_inventory(inventory, entries, platforms_data, capabilities_data)
    original_candidate_ids = {item["id"] for item in report["candidates"]}
    candidate_map = {item["id"]: item for item in fresh_report["candidates"]}
    installed_ids = set(fresh_report["existing"]["installed_entries"])
    selected_set = set(selected_ids)
    warnings: list[str] = []
    locked = []
    for entry_id in selected_ids:
        entry = by_id[entry_id]
        if entry_id not in original_candidate_ids or entry_id not in candidate_map:
            raise ValueError(f"{entry_id} was not a candidate in the supplied resolution report")
        if candidate_map[entry_id].get("candidate_class") in {
            "blocked-by-known-conflict", "blocked-by-missing-dependencies", "blocked-by-incompatible-host"
        }:
            raise ValueError(f"{entry_id} is blocked by known conflicts or missing dependencies")
        relationships = entry.get("relationships") or {}
        missing = sorted(set(relationships.get("requires", [])) - installed_ids - selected_set)
        selected_or_installed = installed_ids | selected_set
        conflicts = sorted((set(relationships.get("conflicts", [])) & selected_or_installed) | {other_id for other_id in selected_or_installed if entry_id in ((by_id.get(other_id, {}).get("relationships") or {}).get("conflicts", []))})
        conflicts = [conflict_id for conflict_id in conflicts if conflict_id != entry_id]
        overlaps = sorted(set(relationships.get("overlaps", [])) & selected_or_installed)
        if missing:
            raise ValueError(f"{entry_id} requires entries not installed or selected: {', '.join(missing)}")
        if conflicts:
            raise ValueError(f"{entry_id} conflicts with installed or selected entries: {', '.join(conflicts)}")
        if overlaps:
            warnings.append(f"{entry_id} overlaps with installed or selected entries: {', '.join(overlaps)}")
        maintenance = entry.get("maintenance") or {}
        locked.append({
            "id": entry_id,
            "name": entry.get("name"),
            "upstream": entry.get("upstream"),
            "catalog_status": entry.get("status"),
            "catalog_record_sha256": hashlib.sha256(json.dumps(entry, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
            "upstream_version": maintenance.get("latest_release"),
            "immutable_revision": derive_immutable_upstream_revision(entry),
            "reproducible_upstream_pin": derive_immutable_upstream_revision(entry) is not None,
            "license": entry.get("license", "NOASSERTION"),
            "compatibility": entry.get("compatibility", {}).get(report["host"]["id"], {"level": "unknown"}),
            "security_review": entry.get("security", {}).get("review_status", "not-reviewed"),
            "evidence": entry.get("evidence", []),
            "dependency_only": candidate_map[entry_id].get("dependency_only", False),
            "required_for": candidate_map[entry_id].get("required_for", []),
            "installable": False,
            "installable_reason": "Atlas lockfiles pin discovery metadata only; no immutable upstream artifact pin or installation authorization is implied.",
        })
    lock = {
        "format": "agent-atlas-lock",
        "format_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "atlas": {
            "repository": "https://github.com/tiltful/agent-atlas",
            "source_revision": None,
            **current_snapshot,
        },
        "host": report["host"],
        "project": report["project"],
        "selection_source": "explicit-human-selection",
        "entries": locked,
        "warnings": warnings,
        "notice": "This is a metadata snapshot, not a package-manager lockfile. immutable_revision is populated only when every claim_evidence record is confirmed at the same pinned GitHub commit in the canonical upstream repository. This pins a source tree, not a packaged release or its build dependencies; no artifact checksum or installation authorization is implied. Other upstream identities remain unpinned until separately verified.",
    }
    write_json(Path(args.output).expanduser(), lock, args.force)
    print(f"Wrote metadata lockfile to {args.output}")
    return 0



def build_freshness_report(entries: list[dict[str, Any]], stale_after: int, today: date | None = None) -> dict[str, Any]:
    if stale_after < 1:
        raise ValueError("--stale-after must be at least 1 day")
    today = today or date.today()
    fresh: list[dict[str, Any]] = []
    stale: list[dict[str, Any]] = []
    unknown: list[dict[str, Any]] = []
    security_stale: list[dict[str, Any]] = []
    for entry in entries:
        item = {"id": entry.get("id"), "name": entry.get("name"), "status": entry.get("status")}
        checked = entry.get("last_checked")
        try:
            checked_date = date.fromisoformat(checked)
            age = (today - checked_date).days
            item.update({"last_checked": checked, "age_days": age})
            if age < 0:
                item["reason"] = "last_checked is in the future"
                unknown.append(item)
            elif age > stale_after:
                item["reason"] = "catalog evidence exceeded the freshness threshold"
                stale.append(item)
            else:
                fresh.append(item)
        except (TypeError, ValueError):
            item["reason"] = "last_checked is missing or invalid"
            unknown.append(item)
        security = entry.get("security") or {}
        if security.get("review_status") in {"reviewed", "concerns-found"}:
            reviewed_on = security.get("reviewed_on")
            try:
                review_age = (today - date.fromisoformat(reviewed_on)).days
                if review_age < 0 or review_age > stale_after:
                    security_stale.append({
                        "id": entry.get("id"),
                        "reviewed_on": reviewed_on,
                        "age_days": review_age,
                        "reason": "security review date is future-dated or exceeded the freshness threshold",
                    })
            except (TypeError, ValueError):
                security_stale.append({
                    "id": entry.get("id"),
                    "reviewed_on": reviewed_on,
                    "reason": "security review date is missing or invalid",
                })
    return {
        "format": "agent-atlas-freshness-report",
        "format_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "policy": {
            "stale_after_days": stale_after,
            "checks": ["catalog last_checked date", "reviewed_on for scoped security reviews"],
            "limitations": "Date-based metadata triage only. This command does not fetch upstream sources or verify that evidence still supports a claim.",
        },
        "summary": {
            "total": len(entries),
            "fresh": len(fresh),
            "stale": len(stale),
            "unknown_or_invalid": len(unknown),
            "stale_security_reviews": len(security_stale),
        },
        "fresh_entries": fresh,
        "stale_entries": stale,
        "unknown_or_invalid_dates": unknown,
        "stale_security_reviews": security_stale,
    }


def command_freshness(args: argparse.Namespace) -> int:
    entries = read_json(REGISTRY)
    report = build_freshness_report(entries, args.stale_after)
    write_json(Path(args.output).expanduser(), report, args.force)
    summary = report["summary"]
    print(
        f"Freshness report: {summary['fresh']} fresh, {summary['stale']} stale, "
        f"{summary['unknown_or_invalid']} unknown/invalid, "
        f"{summary['stale_security_reviews']} stale security reviews."
    )
    print(f"Wrote freshness report to {args.output}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Resolve project capability gaps and snapshot explicit selections. No installers are executed.")
    commands = parser.add_subparsers(dest="command", required=True)
    resolve = commands.add_parser("resolve", help="Compare task requirements with project-native and installed capabilities")
    resolve.add_argument("--inventory", required=True, help="Path to a project inventory JSON file")
    resolve.add_argument("--output", required=True, help="Path for the resolution report")
    resolve.add_argument("--force", action="store_true")
    resolve.set_defaults(func=command_resolve)
    lock = commands.add_parser("lock", help="Create a metadata-only lockfile from explicitly selected resolution candidates")
    lock.add_argument("--resolution", required=True)
    lock.add_argument("--select", nargs="+", required=True, metavar="ENTRY_ID")
    lock.add_argument("--output", required=True)
    lock.add_argument("--force", action="store_true")
    lock.set_defaults(func=command_lock)
    freshness = commands.add_parser("freshness", help="Generate a date-based stale-entry and security-review report")
    freshness.add_argument("--stale-after", type=int, default=90, help="Age in days after which metadata is reported stale")
    freshness.add_argument("--output", required=True)
    freshness.add_argument("--force", action="store_true")
    freshness.set_defaults(func=command_freshness)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
