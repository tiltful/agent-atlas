#!/usr/bin/env python3
"""Validate Agent Atlas registries and repository consistency."""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "entries.json"
SCHEMA = ROOT / "registry" / "schema.json"
PLATFORM_REGISTRY = ROOT / "platforms" / "capabilities.json"
PLATFORM_SCHEMA = ROOT / "platforms" / "schema.json"
CAPABILITY_REGISTRY = ROOT / "registry" / "capabilities.json"
CAPABILITY_SCHEMA = ROOT / "registry" / "capabilities.schema.json"
MANIFEST = ROOT / "atlas.manifest.json"
MANIFEST_SCHEMA = ROOT / "atlas.schema.json"
AGENT_ROLE_REGISTRY = ROOT / "agents" / "roles.json"
AGENT_ROLE_SCHEMA = ROOT / "schemas" / "agent-roles.schema.json"
AGENT_TEAM_REGISTRY = ROOT / "agents" / "teams.json"
AGENT_TEAM_SCHEMA = ROOT / "schemas" / "agent-teams.schema.json"
AGENT_TEAM_RECOMMENDATION_SCHEMA = ROOT / "schemas" / "agent-team-recommendation.schema.json"
AGENT_ADAPTER_REGISTRY = ROOT / "agents" / "adapters.json"
AGENT_ADAPTER_SCHEMA = ROOT / "schemas" / "agent-adapters.schema.json"
ERRORS: list[str] = []
WARNINGS: list[str] = []


def fail(message: str) -> None:
    ERRORS.append(message)


def valid_http_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def check_local_markdown_links(paths: list[Path]) -> None:
    link_pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    for path in paths:
        content = path.read_text(encoding="utf-8")
        for target in link_pattern.findall(content):
            target = target.strip().split("#", 1)[0].split("?", 1)[0]
            if not target or target.startswith(("https://", "http://", "mailto:", "tel:")):
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                fail(f"{path.relative_to(ROOT)}: broken local Markdown link: {target}")


def relationship_errors(entries: list[object]) -> list[str]:
    """Return catalog relationship graph errors without mutating validator state."""
    errors: list[str] = []
    by_id = {
        entry["id"]: entry for entry in entries
        if isinstance(entry, dict) and isinstance(entry.get("id"), str)
    }
    graph: dict[str, set[str]] = {}
    for entry_id, entry in by_id.items():
        relationships = entry.get("relationships")
        requires = relationships.get("requires", []) if isinstance(relationships, dict) else []
        graph[entry_id] = {item for item in requires if isinstance(item, str)} if isinstance(requires, list) else set()

    visiting: list[str] = []
    visited: set[str] = set()
    reported_cycles: set[tuple[str, ...]] = set()

    def visit(node: str) -> None:
        if node in visiting:
            cycle_start = visiting.index(node)
            cycle = tuple(visiting[cycle_start:] + [node])
            canonical = min(tuple(cycle[i:-1] + cycle[:i] + (cycle[i],)) for i in range(len(cycle) - 1))
            if canonical not in reported_cycles:
                errors.append("catalog dependency cycle: " + " -> ".join(cycle))
                reported_cycles.add(canonical)
            return
        if node in visited:
            return
        visiting.append(node)
        for dependency in sorted(graph.get(node, set())):
            if dependency in graph:
                visit(dependency)
        visiting.pop()
        visited.add(node)

    for entry_id in sorted(graph):
        visit(entry_id)

    for entry_id, entry in by_id.items():
        raw_relationships = entry.get("relationships")
        relationships = raw_relationships if isinstance(raw_relationships, dict) else {}
        for relation in ("requires", "conflicts", "overlaps"):
            related_ids = relationships.get(relation, [])
            if not isinstance(related_ids, list):
                continue
            for related_id in related_ids:
                if not isinstance(related_id, str):
                    continue
                if related_id not in by_id:
                    errors.append(f"{entry_id}.relationships.{relation}: unknown catalog ID {related_id}")
                if related_id == entry_id:
                    errors.append(f"{entry_id}.relationships.{relation}: an entry cannot reference itself")
        conflicts = relationships.get("conflicts", [])
        for related_id in conflicts if isinstance(conflicts, list) else []:
            other = by_id.get(related_id)
            other_relationships = other.get("relationships") if isinstance(other, dict) else None
            other_conflicts = other_relationships.get("conflicts", []) if isinstance(other_relationships, dict) else []
            if other is not None and entry_id not in other_conflicts:
                errors.append(f"{entry_id}.relationships.conflicts: conflict with {related_id} must be declared symmetrically")

        declared_edges: set[tuple[str, str]] = set()
        for relation in ("requires", "conflicts", "overlaps"):
            targets = relationships.get(relation, [])
            if isinstance(targets, list):
                declared_edges.update(
                    (relation, target) for target in targets if isinstance(target, str)
                )
        raw_evidence = entry.get("relationship_evidence", [])
        evidence_edges: set[tuple[str, str]] = set()
        if not isinstance(raw_evidence, list):
            errors.append(f"{entry_id}.relationship_evidence: must be an array")
            raw_evidence = []
        for index, record in enumerate(raw_evidence):
            if not isinstance(record, dict):
                errors.append(f"{entry_id}.relationship_evidence[{index}]: must be an object")
                continue
            relation, target = record.get("relationship"), record.get("target")
            if not isinstance(relation, str) or not isinstance(target, str):
                continue
            edge = (relation, target)
            if edge in evidence_edges:
                errors.append(f"{entry_id}.relationship_evidence: duplicate evidence record for {relation} -> {target}")
            evidence_edges.add(edge)
            if edge not in declared_edges:
                errors.append(f"{entry_id}.relationship_evidence: evidence for undeclared relationship {relation} -> {target}")
            sources = record.get("evidence")
            if not isinstance(sources, list) or not sources:
                errors.append(f"{entry_id}.relationship_evidence: {relation} -> {target} requires at least one source URL")
            elif any(not valid_http_url(source) for source in sources):
                errors.append(f"{entry_id}.relationship_evidence: {relation} -> {target} contains an invalid HTTP(S) source URL")

        for relation, target in sorted(declared_edges - evidence_edges):
            errors.append(f"{entry_id}.relationships.{relation}: {target} has no relationship_evidence record")
    return errors



def upstream_pin_errors(entry: object) -> list[str]:
    """Validate structured immutable upstream identity without implying artifact safety."""
    if not isinstance(entry, dict) or entry.get("upstream_pin") is None:
        return []
    pin = entry.get("upstream_pin")
    if not isinstance(pin, dict):
        return ["upstream_pin must be an object"]
    errors: list[str] = []
    kind = pin.get("kind")
    revision = pin.get("revision")
    version = pin.get("version")
    digest_algorithm = pin.get("digest_algorithm")
    digest = pin.get("digest")
    source = pin.get("source")
    evidence = pin.get("evidence")
    if not valid_http_url(source):
        errors.append("upstream_pin.source must be an HTTP(S) URL")
    if not isinstance(evidence, list) or not evidence or any(not valid_http_url(item) for item in evidence):
        errors.append("upstream_pin.evidence must contain at least one valid HTTP(S) URL")
        evidence = []
    if digest is None:
        if digest_algorithm is not None:
            errors.append("upstream_pin.digest_algorithm must be null when digest is null")
    elif digest_algorithm != "sha256" or not isinstance(digest, str) or re.fullmatch(r"[a-f0-9]{64}", digest) is None:
        errors.append("upstream_pin digest requires digest_algorithm=sha256 and a 64-character lowercase SHA-256 value")
    if kind == "git-commit":
        if not isinstance(revision, str) or re.fullmatch(r"[a-f0-9]{40,64}", revision) is None:
            errors.append("upstream_pin git-commit requires a 40-64 character lowercase hexadecimal revision")
        elif not any(revision in url for url in evidence):
            errors.append("upstream_pin git-commit evidence must identify the exact revision")
        if source != entry.get("upstream"):
            errors.append("upstream_pin git-commit source must match the catalog upstream repository")
    elif kind in {"release-tag", "package-version"}:
        if not isinstance(version, str) or not version.strip():
            errors.append(f"upstream_pin {kind} requires a non-empty version")
    elif kind == "container-digest":
        if digest_algorithm != "sha256" or not isinstance(digest, str):
            errors.append("upstream_pin container-digest requires a SHA-256 digest")
    elif kind in {"mutable-reference", "unknown"}:
        if revision is not None or digest is not None:
            errors.append(f"upstream_pin {kind} cannot claim an immutable revision or digest")
    else:
        errors.append("upstream_pin.kind must be a recognized identity kind")
    try:
        reviewed_on = date.fromisoformat(pin.get("reviewed_on"))
        checked_on = date.fromisoformat(entry.get("last_checked"))
        if reviewed_on > checked_on:
            errors.append("upstream_pin.reviewed_on is later than last_checked")
    except (TypeError, ValueError):
        errors.append("upstream_pin.reviewed_on and last_checked must be valid dates")
    if not isinstance(pin.get("limitations"), str) or not pin["limitations"].strip():
        errors.append("upstream_pin.limitations must explain scope and remaining gaps")
    return errors


def claim_evidence_errors(entry: object) -> list[str]:
    """Validate revision pinning and date consistency for verified claims."""
    if not isinstance(entry, dict) or entry.get("status") != "verified":
        return []
    errors: list[str] = []
    records = entry.get("claim_evidence")
    if not isinstance(records, list) or not records:
        return ["verified entries require at least one claim_evidence record"]
    checked_value = entry.get("last_checked")
    try:
        checked_date = date.fromisoformat(checked_value)
    except (TypeError, ValueError):
        checked_date = None
    seen_claims: set[str] = set()
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            errors.append(f"claim_evidence[{index}] must be an object")
            continue
        claim = record.get("claim")
        if isinstance(claim, str):
            normalized = claim.strip().casefold()
            if normalized in seen_claims:
                errors.append(f"claim_evidence[{index}] duplicates a claim")
            seen_claims.add(normalized)
        revision = record.get("reviewed_revision")
        sources = record.get("sources")
        if isinstance(revision, str) and isinstance(sources, list):
            if not any(isinstance(source, str) and revision in source for source in sources):
                errors.append(f"claim_evidence[{index}] has no source URL pinned to reviewed_revision")
        reviewed_on = record.get("reviewed_on")
        try:
            reviewed_date = date.fromisoformat(reviewed_on)
            if checked_date is not None and reviewed_date > checked_date:
                errors.append(f"claim_evidence[{index}].reviewed_on is later than last_checked")
        except (TypeError, ValueError):
            pass
    return errors


def claim_review_errors(entry: object) -> list[str]:
    """Validate semantic review records and enforce confirmed reviews for verified claims."""
    if not isinstance(entry, dict):
        return []
    errors: list[str] = []
    records = entry.get("claim_reviews", [])
    if not isinstance(records, list):
        return ["claim_reviews must be an array"]
    checked_value = entry.get("last_checked")
    try:
        checked_date = date.fromisoformat(checked_value)
    except (TypeError, ValueError):
        checked_date = None
    by_claim: dict[str, dict] = {}
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            errors.append(f"claim_reviews[{index}] must be an object")
            continue
        claim = record.get("claim")
        if not isinstance(claim, str) or not claim.strip():
            continue
        normalized = claim.strip().casefold()
        if normalized in by_claim:
            errors.append(f"claim_reviews[{index}] duplicates a claim")
        by_claim[normalized] = record
        revision = record.get("reviewed_revision")
        revision_kind = record.get("reviewed_revision_kind")
        sources = record.get("sources")
        if revision_kind == "content-sha1":
            if not isinstance(revision, str) or re.fullmatch(r"[a-f0-9]{40}", revision) is None:
                errors.append(f"claim_reviews[{index}] content-sha1 reviewed_revision must be a 40-character lowercase SHA-1 digest")
            if not isinstance(sources, list) or not sources:
                errors.append(f"claim_reviews[{index}] content-sha1 review requires at least one source URL")
        elif revision_kind == "upstream-commit":
            if not isinstance(revision, str) or re.fullmatch(r"[a-f0-9]{40,64}", revision) is None:
                errors.append(f"claim_reviews[{index}] upstream-commit reviewed_revision must be a 40-64 character lowercase hexadecimal identifier")
            if isinstance(revision, str) and isinstance(sources, list):
                if not any(isinstance(source, str) and revision in source for source in sources):
                    errors.append(f"claim_reviews[{index}] has no source URL pinned to reviewed_revision")
        elif revision_kind == "upstream-tag":
            valid_tag = (
                isinstance(revision, str)
                and 1 <= len(revision) <= 128
                and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/+@-]*", revision) is not None
                and ".." not in revision
                and "//" not in revision
                and not revision.endswith(".lock")
            )
            if not valid_tag:
                errors.append(f"claim_reviews[{index}] upstream-tag reviewed_revision must be a valid, non-empty tag identifier of at most 128 characters")
            if isinstance(revision, str) and isinstance(sources, list):
                if not any(isinstance(source, str) and revision in source for source in sources):
                    errors.append(f"claim_reviews[{index}] has no source URL pinned to reviewed_revision")
        elif revision_kind == "unversioned-source":
            if revision is not None:
                errors.append(f"claim_reviews[{index}] unversioned-source must have reviewed_revision=null")
            if record.get("assessment") in {"confirmed", "contradicted"}:
                errors.append(f"claim_reviews[{index}] unversioned-source cannot confirm or contradict a claim")
            if not isinstance(sources, list) or not sources:
                errors.append(f"claim_reviews[{index}] unversioned-source requires at least one source URL")
        else:
            errors.append(f"claim_reviews[{index}] requires a recognized reviewed_revision_kind")
        try:
            reviewed_date = date.fromisoformat(record.get("reviewed_on"))
            if checked_date is not None and reviewed_date > checked_date:
                errors.append(f"claim_reviews[{index}].reviewed_on is later than last_checked")
        except (TypeError, ValueError):
            pass

    if entry.get("status") == "verified":
        evidence_records = entry.get("claim_evidence")
        if not isinstance(evidence_records, list) or not evidence_records:
            return errors + ["verified entries require claim_evidence before semantic review"]
        for index, evidence in enumerate(evidence_records):
            if not isinstance(evidence, dict) or not isinstance(evidence.get("claim"), str):
                continue
            review = by_claim.get(evidence["claim"].strip().casefold())
            if review is None:
                errors.append(f"verified claim_evidence[{index}] has no matching claim_reviews record")
                continue
            if review.get("assessment") != "confirmed":
                errors.append(f"verified claim_evidence[{index}] must have assessment=confirmed")
            if review.get("evidence_class") != evidence.get("evidence_class"):
                errors.append(f"verified claim_evidence[{index}] and claim_reviews evidence_class do not match")
            if review.get("reviewed_revision") != evidence.get("reviewed_revision"):
                errors.append(f"verified claim_evidence[{index}] and claim_reviews revision do not match")
            evidence_sources = evidence.get("sources", [])
            review_sources = review.get("sources", [])
            if (
                not isinstance(evidence_sources, list)
                or not isinstance(review_sources, list)
                or not all(isinstance(source, str) for source in evidence_sources + review_sources)
                or not set(evidence_sources).issubset(set(review_sources))
            ):
                errors.append(f"verified claim_evidence[{index}] sources are not covered by claim_reviews")
    return errors

def load_json(path: Path) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"cannot read {path.relative_to(ROOT)}: {exc}")
        return None


def validate_schema_document(schema: object, label: str) -> Draft202012Validator | None:
    if not isinstance(schema, dict):
        fail(f"{label} must be a JSON object")
        return None
    try:
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        fail(f"{label} is invalid: {exc}")
        return None
    return Draft202012Validator(schema, format_checker=FormatChecker())


def validate_entry_registry() -> int:
    schema = load_json(SCHEMA)
    entries = load_json(REGISTRY)
    capability_schema = load_json(CAPABILITY_SCHEMA)
    capability_data = load_json(CAPABILITY_REGISTRY)
    validator = validate_schema_document(schema, "registry/schema.json")
    capability_validator = validate_schema_document(capability_schema, "registry/capabilities.schema.json")
    if not isinstance(capability_data, dict):
        fail("registry/capabilities.json must contain a JSON object")
        known_capabilities: set[str] = set()
    else:
        if capability_validator is not None:
            for error in capability_validator.iter_errors(capability_data):
                location = ".".join(str(part) for part in error.absolute_path)
                fail(f"registry/capabilities.json{'.' + location if location else ''}: {error.message}")
        capability_items = capability_data.get("capabilities", [])
        capability_ids = [item.get("id") for item in capability_items if isinstance(item, dict)]
        if len(capability_ids) != len(set(capability_ids)):
            fail("registry/capabilities.json contains duplicate capability IDs")
        known_capabilities = set(capability_ids)
        alias_owners: dict[str, str] = {}
        for capability in capability_items:
            if not isinstance(capability, dict) or not isinstance(capability.get("id"), str):
                continue
            for label in [capability["id"], *capability.get("aliases", [])]:
                normalized = label.casefold().replace("_", "-").strip()
                previous = alias_owners.get(normalized)
                if previous is not None and previous != capability["id"]:
                    fail(f"registry/capabilities.json: ambiguous alias {label!r} maps to both {previous} and {capability['id']}")
                alias_owners[normalized] = capability["id"]
    if not isinstance(entries, list):
        fail("registry/entries.json must contain a JSON array")
        return 0
    if validator is None:
        return len(entries)
    catalog_files = [p for p in (ROOT / "catalog").rglob("*.md") if "_templates" not in p.parts]
    catalog_text = "\n".join(p.read_text(encoding="utf-8") for p in catalog_files)
    catalog_ids = [item.strip().strip("`") for item in re.findall(r"\*\*ID:\*\* (.+)", catalog_text)]
    catalog_capabilities: dict[str, list[str]] = {}
    for catalog_path in catalog_files:
        page = catalog_path.read_text(encoding="utf-8")
        page_id = re.search(r"\*\*ID:\*\*\s+`([a-z0-9-]+)`", page)
        if not page_id:
            continue
        page_capabilities = re.search(r"\*\*Capabilities:\*\*\s+(.+)", page)
        if not page_capabilities:
            fail(f"{catalog_path.relative_to(ROOT)}: missing task capability mapping")
            continue
        catalog_capabilities[page_id.group(1)] = re.findall(r"`([a-z0-9-]+)`", page_capabilities.group(1))
    ids: set[str] = set()
    today = date.today()

    for index, entry in enumerate(entries):
        prefix = f"entries[{index}]"
        if not isinstance(entry, dict):
            fail(f"{prefix} must be an object")
            continue
        for error in validator.iter_errors(entry):
            location = ".".join(str(part) for part in error.absolute_path)
            fail(f"{prefix}{'.' + location if location else ''}: {error.message}")
        entry_id = entry.get("id")
        for pin_error in upstream_pin_errors(entry):
            fail(f"{prefix}: {pin_error}")
        for evidence_error in claim_evidence_errors(entry):
            fail(f"{prefix}: {evidence_error}")
        for review_error in claim_review_errors(entry):
            fail(f"{prefix}: {review_error}")
        for capability_id in entry.get("capabilities", []) if isinstance(entry.get("capabilities"), list) else []:
            if capability_id not in known_capabilities:
                fail(f"{prefix}: unknown task capability ID: {capability_id}")
        if isinstance(entry_id, str):
            if entry_id in ids:
                fail(f"duplicate registry id: {entry_id}")
            ids.add(entry_id)
            if entry_id not in catalog_ids:
                fail(f"{prefix}: no catalog page declares ID {entry_id}")
            elif catalog_capabilities.get(entry_id) != entry.get("capabilities"):
                fail(f"{prefix}: catalog page capability mapping differs from registry")
        checked = entry.get("last_checked")
        try:
            checked_date = date.fromisoformat(checked)
            if checked_date > today:
                fail(f"{prefix}.last_checked is in the future: {checked}")
            elif (today - checked_date).days > 90:
                WARNINGS.append(f"{entry_id}: last checked {(today - checked_date).days} days ago")
        except (TypeError, ValueError):
            pass
        if not valid_http_url(entry.get("upstream")):
            fail(f"{prefix}.upstream must be an HTTP(S) URL")
        for url in entry.get("evidence", []) if isinstance(entry.get("evidence"), list) else []:
            if not valid_http_url(url):
                fail(f"{prefix}.evidence contains an invalid HTTP(S) URL: {url}")
        if entry.get("status") == "verified":
            security = entry.get("security") or {}
            if security.get("review_status") not in {"reviewed", "not-applicable"}:
                fail(f"{entry_id}: verified entries require a scoped security review or not-applicable status")
            for agent, item in (entry.get("compatibility") or {}).items():
                if item.get("level") not in {"unknown", "no"} and not item.get("evidence"):
                    fail(f"{entry_id}: verified compatibility claim for {agent} requires evidence")

    for relationship_error in relationship_errors(entries):
        fail(relationship_error)

    if len(catalog_ids) != len(set(catalog_ids)):
        duplicates = sorted({item for item in catalog_ids if catalog_ids.count(item) > 1})
        fail(f"duplicate catalog page IDs: {', '.join(duplicates)}")
    markdown_files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts and "_templates" not in p.parts]
    check_local_markdown_links(markdown_files)
    return len(entries)


def validate_platform_registry() -> tuple[int, int]:
    schema = load_json(PLATFORM_SCHEMA)
    data = load_json(PLATFORM_REGISTRY)
    validator = validate_schema_document(schema, "platforms/schema.json")
    if not isinstance(data, dict):
        fail("platforms/capabilities.json must be a JSON object")
        return 0, 0
    if validator is None:
        return 0, 0
    for error in validator.iter_errors(data):
        location = ".".join(str(part) for part in error.absolute_path)
        fail(f"platforms/capabilities.json{'.' + location if location else ''}: {error.message}")

    dimensions = data.get("capability_dimensions", [])
    platforms = data.get("platforms", [])
    seen: set[str] = set()
    seen_aliases: dict[str, str] = {}
    today = date.today()
    for index, platform in enumerate(platforms):
        prefix = f"platforms[{index}]"
        if not isinstance(platform, dict):
            continue
        platform_id = platform.get("id")
        if platform_id in seen:
            fail(f"duplicate platform id: {platform_id}")
        seen.add(platform_id)
        for alias in [platform_id, *platform.get("aliases", [])]:
            if not isinstance(alias, str):
                continue
            normalized_alias = alias.casefold().replace("_", "-")
            previous = seen_aliases.get(normalized_alias)
            if previous is not None and previous != platform_id:
                fail(f"{prefix}: platform alias {alias!r} conflicts with {previous}")
            seen_aliases[normalized_alias] = platform_id
        checked = platform.get("checked_on")
        try:
            checked_date = date.fromisoformat(checked)
            if checked_date > today:
                fail(f"{prefix}.checked_on is in the future: {checked}")
            elif (today - checked_date).days > 90:
                WARNINGS.append(f"{platform_id}: platform capabilities checked {(today - checked_date).days} days ago")
        except (TypeError, ValueError):
            pass
        capabilities = platform.get("capabilities", {})
        missing = sorted(set(dimensions) - set(capabilities))
        extra = sorted(set(capabilities) - set(dimensions))
        if missing:
            fail(f"{platform_id}: missing capability dimensions: {', '.join(missing)}")
        if extra:
            fail(f"{platform_id}: unknown capability dimensions: {', '.join(extra)}")
        product_surfaces = set(platform.get("product_surfaces", []))
        for dimension, capability in capabilities.items():
            support = capability.get("support") if isinstance(capability, dict) else None
            evidence = capability.get("evidence", []) if isinstance(capability, dict) else []
            scoped_surfaces = capability.get("surfaces", []) if isinstance(capability, dict) else []
            unknown_surfaces = sorted(set(scoped_surfaces) - product_surfaces)
            if unknown_surfaces:
                fail(f"{platform_id}.{dimension}: surfaces not declared by platform: {', '.join(unknown_surfaces)}")
            if support in {"native", "adapter", "mcp", "manual", "no"} and not evidence:
                fail(f"{platform_id}.{dimension}: positive/negative support claim requires evidence")
            for url in evidence:
                if not valid_http_url(url):
                    fail(f"{platform_id}.{dimension}: invalid evidence URL: {url}")
    return len(platforms), len(dimensions)




def validate_agent_team_registries() -> tuple[int, int]:
    """Validate portable role contracts and team-pattern references."""
    role_schema = load_json(AGENT_ROLE_SCHEMA)
    role_data = load_json(AGENT_ROLE_REGISTRY)
    team_schema = load_json(AGENT_TEAM_SCHEMA)
    recommendation_schema = load_json(AGENT_TEAM_RECOMMENDATION_SCHEMA)
    team_data = load_json(AGENT_TEAM_REGISTRY)
    role_validator = validate_schema_document(role_schema, "schemas/agent-roles.schema.json")
    team_validator = validate_schema_document(team_schema, "schemas/agent-teams.schema.json")
    recommendation_validator = validate_schema_document(recommendation_schema, "schemas/agent-team-recommendation.schema.json")

    if not isinstance(role_data, dict) or not isinstance(team_data, dict):
        fail("agent role and team registries must contain JSON objects")
        return 0, 0
    if role_validator is not None:
        for error in role_validator.iter_errors(role_data):
            location = ".".join(str(part) for part in error.absolute_path)
            fail(f"agents/roles.json{'.' + location if location else ''}: {error.message}")
    if team_validator is not None:
        for error in team_validator.iter_errors(team_data):
            location = ".".join(str(part) for part in error.absolute_path)
            fail(f"agents/teams.json{'.' + location if location else ''}: {error.message}")

    capabilities_data = load_json(CAPABILITY_REGISTRY)
    known_capabilities = {
        item.get("id") for item in capabilities_data.get("capabilities", [])
        if isinstance(item, dict)
    } if isinstance(capabilities_data, dict) else set()
    roles = role_data.get("roles", [])
    teams = team_data.get("patterns", [])
    role_ids = [item.get("id") for item in roles if isinstance(item, dict)]
    team_ids = [item.get("id") for item in teams if isinstance(item, dict)]
    if len(role_ids) != len(set(role_ids)):
        fail("agents/roles.json contains duplicate role IDs")
    if len(team_ids) != len(set(team_ids)):
        fail("agents/teams.json contains duplicate team pattern IDs")
    role_by_id = {
        item["id"]: item for item in roles
        if isinstance(item, dict) and isinstance(item.get("id"), str)
    }

    for role in roles:
        if not isinstance(role, dict):
            continue
        for capability in role.get("capabilities", []):
            if capability not in known_capabilities:
                fail(f"agent role {role.get('id')}: unknown capability ID {capability}")
        if role.get("may_delegate") is True:
            fail(f"agent role {role.get('id')}: nested delegation is disabled by the default depth limit")

    defaults = team_data.get("defaults", {})
    max_parallel_default = defaults.get("max_parallel_agents", 0) if isinstance(defaults, dict) else 0
    for team in teams:
        if not isinstance(team, dict):
            continue
        team_id = team.get("id", "<unknown>")
        if team.get("max_parallel_agents", 0) > max_parallel_default:
            fail(f"team {team_id}: max_parallel_agents exceeds the registry default")
        for capability in team.get("match_capabilities", []):
            if capability not in known_capabilities:
                fail(f"team {team_id}: unknown match capability ID {capability}")
        assignments = team.get("roles", [])
        assigned_ids = [item.get("role") for item in assignments if isinstance(item, dict)]
        if len(assigned_ids) != len(set(assigned_ids)):
            fail(f"team {team_id}: duplicate role assignment")
        if "task-planner" not in assigned_ids:
            fail(f"team {team_id}: task-planner role is required")
        phase_by_role = {
            item.get("role"): item.get("phase")
            for item in assignments if isinstance(item, dict)
        }
        for assignment in assignments:
            if not isinstance(assignment, dict):
                continue
            role_id = assignment.get("role")
            if role_id not in role_by_id:
                fail(f"team {team_id}: unknown role ID {role_id}")
            for dependency in assignment.get("depends_on", []):
                if dependency not in phase_by_role:
                    fail(f"team {team_id}.{role_id}: unknown dependency role {dependency}")
                elif dependency == role_id or phase_by_role[dependency] >= assignment.get("phase", 0):
                    fail(f"team {team_id}.{role_id}: dependencies must be other roles in an earlier phase")
        planner = next(
            (item for item in assignments if isinstance(item, dict) and item.get("role") == "task-planner"),
            None,
        )
        if planner is not None and (planner.get("required") is not True or planner.get("depends_on")):
            fail(f"team {team_id}: task-planner must be required and have no dependencies")

    return len(role_by_id), len(team_ids)


def validate_agent_adapter_registry() -> int:
    """Validate host adapter definitions against known platform IDs and evidence."""
    schema = load_json(AGENT_ADAPTER_SCHEMA)
    data = load_json(AGENT_ADAPTER_REGISTRY)
    validator = validate_schema_document(schema, "schemas/agent-adapters.schema.json")
    if not isinstance(data, dict):
        fail("agents/adapters.json must contain a JSON object")
        return 0
    if validator is not None:
        for error in validator.iter_errors(data):
            location = ".".join(str(part) for part in error.absolute_path)
            fail(f"agents/adapters.json{'.' + location if location else ''}: {error.message}")

    platform_data = load_json(PLATFORM_REGISTRY)
    known_platforms = {
        item.get("id") for item in platform_data.get("platforms", [])
        if isinstance(item, dict)
    } if isinstance(platform_data, dict) else set()
    adapters = data.get("adapters", [])
    ids = [item.get("id") for item in adapters if isinstance(item, dict)]
    if len(ids) != len(set(ids)):
        fail("agents/adapters.json contains duplicate platform adapter IDs")
    for adapter in adapters:
        if not isinstance(adapter, dict):
            continue
        adapter_id = adapter.get("id")
        if adapter_id not in known_platforms:
            fail(f"agent adapter {adapter_id}: unknown platform ID")
        for url in adapter.get("evidence", []):
            if not valid_http_url(url):
                fail(f"agent adapter {adapter_id}: invalid evidence URL {url}")
        file_format = adapter.get("file_format")
        if file_format == "runtime-delegation":
            if adapter.get("project_location") is not None or adapter.get("file_pattern") is not None:
                fail(f"agent adapter {adapter_id}: runtime-only adapter must not claim a persistent file location")
        elif file_format in {"markdown-yaml-frontmatter", "yaml-recipe", "toml-agent"}:
            if not adapter.get("project_location") or not adapter.get("file_pattern"):
                fail(f"agent adapter {adapter_id}: file-backed adapter requires a project location and file pattern")
        if file_format == "markdown-yaml-frontmatter" and not adapter.get("frontmatter_fields"):
            fail(f"agent adapter {adapter_id}: Markdown adapter requires documented frontmatter fields")
    return len(ids)

def validate_manifest() -> bool:
    schema = load_json(MANIFEST_SCHEMA)
    manifest = load_json(MANIFEST)
    validator = validate_schema_document(schema, "atlas.schema.json")
    if not isinstance(manifest, dict):
        fail("atlas.manifest.json must contain a JSON object")
        return False
    if validator is None:
        return False
    for error in validator.iter_errors(manifest):
        location = ".".join(str(part) for part in error.absolute_path)
        fail(f"atlas.manifest.json{'.' + location if location else ''}: {error.message}")

    paths = [
        manifest.get("entrypoint"),
        manifest.get("instructions"),
        manifest.get("protocol"),
        *manifest.get("catalog", {}).values(),
        *manifest.get("capabilities", {}).values(),
        *manifest.get("platforms", {}).values(),
        *manifest.get("policy", {}).values(),
        manifest.get("adapters"),
        manifest.get("examples"),
        manifest.get("context_discovery"),
        *manifest.get("agents", {}).values(),
        manifest.get("discovery_sources"),
        manifest.get("resolver"),
        manifest.get("resolver_guide"),
        manifest.get("evidence_policy"),
        manifest.get("catalog_review_checklist"),
        manifest.get("acceptance_results_template"),
        *manifest.get("resolver_schemas", {}).values(),
        *manifest.get("host_entrypoints", {}).values(),
        manifest.get("claim_review_ledger"),
        manifest.get("claim_review_report_schema"),
        manifest.get("claim_review_tool"),
        manifest.get("records", {}).get("platform_capability_dimensions"),
    ]
    for relative in paths:
        if not isinstance(relative, str) or not relative:
            fail(f"atlas.manifest.json contains an empty or invalid path: {relative!r}")
            continue
        target = (ROOT / relative).resolve()
        try:
            target.relative_to(ROOT)
        except ValueError:
            fail(f"atlas.manifest.json path escapes repository root: {relative}")
            continue
        if not target.exists():
            fail(f"atlas.manifest.json references missing path: {relative}")
    return True


def main() -> int:
    entry_count = validate_entry_registry()
    platform_count, dimension_count = validate_platform_registry()
    role_count, team_count = validate_agent_team_registries()
    adapter_count = validate_agent_adapter_registry()
    validate_manifest()
    if ERRORS:
        print("Agent Atlas validation failed:")
        for error in ERRORS:
            print(f"- {error}")
        return 1
    for warning in WARNINGS:
        print(f"WARNING: {warning}")
    print(
        f"Validated {entry_count} catalog entries, {platform_count} platforms "
        f"across {dimension_count} capability dimensions, {role_count} agent roles, {team_count} team patterns, {adapter_count} host adapters, manifest references, schemas, and local catalog links."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
