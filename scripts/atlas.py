#!/usr/bin/env python3
"""Read-only discovery and approval-plan CLI for Agent Atlas."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "entries.json"
PLATFORM_REGISTRY = ROOT / "platforms" / "capabilities.json"
CAPABILITY_REGISTRY = ROOT / "registry" / "capabilities.json"
AGENT_ROLE_REGISTRY = ROOT / "agents" / "roles.json"
AGENT_TEAM_REGISTRY = ROOT / "agents" / "teams.json"
AGENT_ADAPTER_REGISTRY = ROOT / "agents" / "adapters.json"
COMPATIBLE_LEVELS = {"native", "adapter", "mcp", "manual"}


def load_entries() -> list[dict[str, Any]]:
    try:
        data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"cannot load registry: {exc}") from exc
    if not isinstance(data, list):
        raise RuntimeError("registry must contain a JSON array")
    return data


def load_platforms() -> dict[str, Any]:
    try:
        data = json.loads(PLATFORM_REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"cannot load platform capabilities: {exc}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("platforms"), list):
        raise RuntimeError("platform capability registry must contain a platforms array")
    return data


def load_capabilities() -> dict[str, Any]:
    try:
        data = json.loads(CAPABILITY_REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"cannot load capability vocabulary: {exc}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("capabilities"), list):
        raise RuntimeError("capability vocabulary must contain a capabilities array")
    return data


def find_entry(entries: list[dict[str, Any]], entry_id: str) -> dict[str, Any] | None:
    return next((entry for entry in entries if entry.get("id") == entry_id), None)


def resolve_platform_id(platforms: list[dict[str, Any]], identifier: str) -> str | None:
    normalized = identifier.casefold().replace("_", "-")
    for platform in platforms:
        candidates = [platform.get("id", ""), *platform.get("aliases", [])]
        if normalized in {candidate.casefold().replace("_", "-") for candidate in candidates}:
            return platform.get("id")
    return None


def emit(data: Any, as_json: bool = False) -> None:
    if as_json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    elif isinstance(data, list):
        for entry in data:
            print(f"{entry['id']:<32} {entry['type']:<12} {entry['status']:<12} {entry['name']}")
    else:
        print(json.dumps(data, indent=2, ensure_ascii=False))


def command_list(args: argparse.Namespace) -> int:
    entries = load_entries()
    if args.type:
        entries = [item for item in entries if item.get("type") == args.type]
    if args.status:
        entries = [item for item in entries if item.get("status") == args.status]
    emit(entries if args.json else entries, args.json)
    if not args.json and not entries:
        print("No matching entries.")
    return 0


def command_search(args: argparse.Namespace) -> int:
    entries = load_entries()
    platform_id = None
    if args.agent:
        platform_id = resolve_platform_id(load_platforms()["platforms"], args.agent)
        if platform_id is None:
            print(f"Unknown platform ID or alias: {args.agent}", file=sys.stderr)
            return 2
    query = args.query.casefold()
    matches = []
    for entry in entries:
        searchable = " ".join([
            entry.get("id", ""), entry.get("name", ""), entry.get("summary", ""),
            " ".join(entry.get("tags", [])), " ".join(entry.get("category", [])), " ".join(entry.get("capabilities", [])),
        ]).casefold()
        if query not in searchable:
            continue
        if args.type and entry.get("type") != args.type:
            continue
        if args.status and entry.get("status") != args.status:
            continue
        if args.agent:
            level = (entry.get("compatibility", {}).get(platform_id) or {}).get("level", "unknown")
            if level not in COMPATIBLE_LEVELS:
                continue
        matches.append(entry)
    emit(matches, args.json)
    if not matches and not args.json:
        print("No matching entries.")
    return 0


def command_recommend(args: argparse.Namespace) -> int:
    platforms = load_platforms()["platforms"]
    platform_id = resolve_platform_id(platforms, args.agent)
    if platform_id is None:
        print(f"Unknown platform ID or alias: {args.agent}", file=sys.stderr)
        return 2
    platform_name = next(item["name"] for item in platforms if item["id"] == platform_id)
    if args.top < 1:
        print("--top must be greater than zero.", file=sys.stderr)
        return 2
    entries = load_entries()
    query_text = " ".join([args.task, *(args.stack or [])])
    tokens = {
        token for token in re.findall(r"[^\W_][\w+#.-]{1,}", query_text.casefold(), flags=re.UNICODE)
        if token not in {
            "the", "and", "for", "with", "from", "into", "using", "need", "want",
            "для", "это", "как", "при", "над", "или", "что", "мой", "мне", "нужно", "хочу",
        }
    }
    if not tokens:
        print("Task description must contain searchable terms.", file=sys.stderr)
        return 2

    capability_records = load_capabilities()["capabilities"]
    matched_capability_ids = {
        capability["id"]
        for capability in capability_records
        if any(alias.casefold() in query_text.casefold() for alias in capability.get("aliases", []))
    }

    ranked: list[dict[str, Any]] = []
    for entry in entries:
        status = entry.get("status", "discovered")
        if status in {"deprecated", "rejected"}:
            continue
        if status != "verified" and not args.include_researching:
            continue
        compatibility = entry.get("compatibility", {}).get(platform_id)
        level = compatibility.get("level", "unknown") if compatibility else "unknown"
        if level == "no":
            continue
        if level == "unknown" and not args.allow_unknown_compatibility:
            continue

        name = entry.get("name", "")
        summary = entry.get("summary", "")
        tags = entry.get("tags", [])
        categories = entry.get("category", [])
        fields = {
            "name": name.casefold(),
            "summary": summary.casefold(),
            "tags": " ".join(tags).casefold(),
            "category": " ".join(categories).casefold(),
            "capabilities": " ".join(entry.get("capabilities", [])).casefold(),
        }
        matched = sorted(token for token in tokens if any(token in value for value in fields.values()))
        capability_matches = sorted(matched_capability_ids.intersection(entry.get("capabilities", [])))
        if not matched and not capability_matches:
            continue

        score = 0
        for token in matched:
            if token in fields["name"]:
                score += 5
            if token in fields["tags"]:
                score += 3
            if token in fields["category"]:
                score += 2
            if token in fields["summary"]:
                score += 1
        score += 4 * len(capability_matches)
        score += {"native": 5, "adapter": 4, "mcp": 3, "manual": 2, "unknown": 0}.get(level, 0)
        if status == "verified":
            score += 2
        security = entry.get("security") or {}
        review = security.get("review_status", "not-reviewed")
        if review == "reviewed":
            score += 1
        elif review == "concerns-found":
            score -= 1

        ranked.append({
            "id": entry.get("id"),
            "name": name,
            "score": score,
            "status": status,
            "agent": platform_id,
            "agent_name": platform_name,
            "compatibility": {"level": level, "notes": compatibility.get("notes") if compatibility else None},
            "security_review": review,
            "matched_terms": matched,
            "matched_capabilities": capability_matches,
            "permission_classes": entry.get("security", {}).get("permission_classes"),
            "data_flows": entry.get("security", {}).get("data_flows"),
            "summary": summary,
            "upstream": entry.get("upstream"),
            "evidence": entry.get("evidence", []),
            "recommendation_note": "Heuristic keyword and capability-alias match only; this is not a compatibility or quality verdict. Review evidence, security, and upstream before selection.",
        })

    ranked.sort(key=lambda item: (-item["score"], item["id"]))
    ranked = ranked[:args.top]
    emit(ranked, args.json)
    if not ranked and not args.json:
        print("No candidates matched the task under the selected verification and compatibility filters.")
    return 0



def command_teams(args: argparse.Namespace) -> int:
    """Rank portable team patterns from task capability aliases."""
    try:
        vocabulary = load_capabilities()["capabilities"]
        role_data = json.loads(AGENT_ROLE_REGISTRY.read_text(encoding="utf-8"))
        team_data = json.loads(AGENT_TEAM_REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"cannot load agent team registries: {exc}") from exc

    query = args.task.casefold()
    known = {item["id"] for item in vocabulary}
    requested = set(args.capability or [])
    unknown = sorted(requested - known)
    if unknown:
        print("Unknown capability ID(s): " + ", ".join(unknown), file=sys.stderr)
        return 2
    matched = requested | {
        capability["id"]
        for capability in vocabulary
        if capability["id"].casefold() in query
        or any(alias.casefold() in query for alias in capability.get("aliases", []))
    }
    if args.top < 1:
        print("--top must be greater than zero.", file=sys.stderr)
        return 2
    if not matched:
        result = {
            "format": "agent-atlas-team-recommendation",
            "format_version": 1,
            "task": args.task,
            "matched_capabilities": [],
            "patterns": [],
            "execution": "plan-only",
            "notice": "No capability aliases matched. Rephrase the task or supply --capability explicitly. This command does not spawn agents.",
        }
        emit(result, args.json)
        return 0

    roles_by_id = {role["id"]: role for role in role_data["roles"]}
    ranked = []
    for pattern in team_data["patterns"]:
        overlap = sorted(matched.intersection(pattern["match_capabilities"]))
        if not overlap:
            continue
        required_roles = []
        optional_roles = []
        for assignment in pattern["roles"]:
            role = roles_by_id[assignment["role"]]
            summary = {
                "id": role["id"],
                "name": role["name"],
                "phase": assignment["phase"],
                "depends_on": assignment["depends_on"],
                "purpose": role["purpose"],
                "required": assignment["required"],
            }
            (required_roles if assignment["required"] else optional_roles).append(summary)
        ranked.append({
            "id": pattern["id"],
            "name": pattern["name"],
            "summary": pattern["summary"],
            "score": len(overlap),
            "matched_capabilities": overlap,
            "coverage": round(len(overlap) / len(pattern["match_capabilities"]), 3),
            "required_roles": required_roles,
            "optional_roles": optional_roles,
            "max_parallel_agents": pattern["max_parallel_agents"],
            "notes": pattern["notes"],
            "execution": "blueprint-only",
            "host_subagent_support_verified": False,
            "recommendation_note": "Task-to-team capability overlap is a retrieval hint, not proof of fit. Confirm host support and remove irrelevant optional roles before delegation.",
        })
    ranked.sort(key=lambda item: (-item["score"], -item["coverage"], item["id"]))
    result = {
        "format": "agent-atlas-team-recommendation",
        "format_version": 1,
        "task": args.task,
        "matched_capabilities": sorted(matched),
        "patterns": ranked[:args.top],
        "execution": "plan-only",
        "notice": "This command does not spawn agents, grant tools, or execute work.",
    }
    emit(result, args.json)
    return 0


def command_adapters(args: argparse.Namespace) -> int:
    """List evidence-backed host-specific agent definition adapters."""
    try:
        data = json.loads(AGENT_ADAPTER_REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"cannot load agent adapter registry: {exc}") from exc
    adapters = data.get("adapters", [])
    if args.platform:
        adapters = [item for item in adapters if item["id"] == args.platform]
        if not adapters:
            print(f"Unknown platform adapter: {args.platform}", file=sys.stderr)
            return 2
    result = {key: value for key, value in data.items() if key != "adapters"}
    result["adapters"] = adapters
    emit(result, args.json)
    return 0

def command_platforms(args: argparse.Namespace) -> int:
    data = load_platforms()
    platforms = data["platforms"]
    if args.json:
        emit(platforms, True)
    else:
        for platform in platforms:
            capabilities = platform.get("capabilities", {})
            native = sum(1 for item in capabilities.values() if item.get("support") == "native")
            unknown = sum(1 for item in capabilities.values() if item.get("support") == "unknown")
            print(f"{platform['id']:<20} {native:>2} native  {unknown:>2} unknown  {platform['name']}")
    return 0


def command_capabilities(args: argparse.Namespace) -> int:
    data = load_platforms()
    platform_id = resolve_platform_id(data["platforms"], args.platform_id)
    platform = next((item for item in data["platforms"] if item.get("id") == platform_id), None)
    if platform is None:
        print(f"Unknown platform ID or alias: {args.platform_id}", file=sys.stderr)
        return 2
    emit(platform if args.json else {
        "id": platform["id"],
        "name": platform["name"],
        "checked_on": platform["checked_on"],
        "product_surfaces": platform["product_surfaces"],
        "capabilities": platform["capabilities"],
    }, True)
    return 0


def command_show(args: argparse.Namespace) -> int:
    entry = find_entry(load_entries(), args.entry_id)
    if entry is None:
        print(f"Unknown catalog ID: {args.entry_id}", file=sys.stderr)
        return 2
    emit(entry, True)
    return 0


def build_plan(args: argparse.Namespace) -> dict[str, Any]:
    platforms = load_platforms()["platforms"]
    platform_id = resolve_platform_id(platforms, args.agent)
    if platform_id is None:
        raise ValueError(f"Unknown platform ID or alias: {args.agent}")
    platform_name = next(item["name"] for item in platforms if item["id"] == platform_id)
    entries = load_entries()
    selected: list[dict[str, Any]] = []
    warnings: list[str] = []
    errors: list[str] = []

    for entry_id in args.ids:
        entry = find_entry(entries, entry_id)
        if entry is None:
            errors.append(f"{entry_id}: unknown catalog ID")
            continue
        if entry_id in [item["id"] for item in selected]:
            errors.append(f"{entry_id}: duplicate selection")
            continue
        if entry.get("status") in {"deprecated", "rejected"}:
            errors.append(f"{entry_id}: status {entry.get('status')} cannot be included in a plan")
            continue

        compatibility = entry.get("compatibility", {}).get(platform_id)
        level = compatibility.get("level", "unknown") if compatibility else "unknown"
        if level == "no":
            errors.append(f"{entry_id}: upstream is marked incompatible with {args.agent}")
        elif level == "unknown" and not args.allow_unknown_compatibility:
            errors.append(f"{entry_id}: compatibility with {args.agent} is unknown; pass --allow-unknown-compatibility to acknowledge")
        elif level == "unknown":
            warnings.append(f"{entry_id}: compatibility with {args.agent} is unverified")

        if entry.get("status") != "verified":
            if not args.allow_unverified:
                errors.append(f"{entry_id}: status is {entry.get('status')}; pass --allow-unverified to include research leads")
            else:
                warnings.append(f"{entry_id}: catalog status is {entry.get('status')}")

        security = entry.get("security") or {}
        review_status = security.get("review_status", "not-reviewed")
        if review_status not in {"reviewed", "not-applicable"}:
            if not args.acknowledge_risk:
                errors.append(f"{entry_id}: security review is {review_status}; pass --acknowledge-risk to include it")
            else:
                warnings.append(f"{entry_id}: security review is {review_status}; inspect upstream before installation")

        selected.append({
            "id": entry_id,
            "name": entry.get("name"),
            "upstream": entry.get("upstream"),
            "status": entry.get("status"),
            "compatibility": {"agent": platform_id, "agent_name": platform_name, "level": level, "notes": compatibility.get("notes") if compatibility else None},
            "install": entry.get("install", {}),
            "security": {
                "review_status": review_status,
                "notes": security.get("notes"),
                "permissions": security.get("permissions", []),
                "permission_classes": security.get("permission_classes"),
                "data_flows": security.get("data_flows"),
            },
            "evidence": entry.get("evidence", []),
        })

    if errors:
        raise ValueError("\n".join(f"- {error}" for error in errors))

    return {
        "format": "agent-atlas-plan",
        "format_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "agent": platform_id,
        "agent_name": platform_name,
        "execution": "plan-only",
        "selected": selected,
        "warnings": warnings,
        "approval_required": True,
        "notice": "This file is a review plan, not an installer. Inspect upstream instructions and approve each change before installing anything.",
    }


def command_plan(args: argparse.Namespace) -> int:
    try:
        plan = build_plan(args)
    except (RuntimeError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2

    rendered = json.dumps(plan, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        destination = Path(args.output).expanduser()
        if destination.exists() and not args.force:
            print(f"Refusing to overwrite {destination}; pass --force to replace it.", file=sys.stderr)
            return 2
        try:
            destination.parent.mkdir(parents=False, exist_ok=True)
            destination.write_text(rendered, encoding="utf-8")
        except OSError as exc:
            print(f"cannot write plan: {exc}", file=sys.stderr)
            return 2
        print(f"Wrote review plan to {destination}")
    else:
        print(rendered, end="")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Discover Agent Atlas capabilities and build explicit, review-only installation plans.",
        epilog="This CLI does not install or execute third-party skills, plugins, scripts, or MCP servers.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    recommend = subparsers.add_parser("recommend", help="Rank catalog candidates using transparent keyword matching")
    recommend.add_argument("--agent", required=True, help="Platform ID or alias, e.g. claude-code or grok-build")
    recommend.add_argument("--task", required=True, help="Task description used for keyword matching")
    recommend.add_argument("--stack", nargs="*", default=[], help="Optional stack terms, e.g. go postgres grpc")
    recommend.add_argument("--top", type=int, default=10, help="Maximum number of candidates to return")
    recommend.add_argument("--include-researching", action="store_true", help="Include research leads; they are not verified recommendations")
    recommend.add_argument("--allow-unknown-compatibility", action="store_true", help="Include candidates with unknown compatibility")
    recommend.add_argument("--json", action="store_true")
    recommend.set_defaults(func=command_recommend)

    teams = subparsers.add_parser("teams", help="Recommend task-oriented specialist team patterns")
    teams.add_argument("--task", required=True, help="Task description used to match capability aliases")
    teams.add_argument("--capability", nargs="*", default=[], help="Explicit capability IDs to include in matching")
    teams.add_argument("--top", type=int, default=5, help="Maximum number of team patterns to return")
    teams.add_argument("--json", action="store_true")
    teams.set_defaults(func=command_teams)

    adapters = subparsers.add_parser("adapters", help="List host-specific agent definition formats and limits")
    adapters.add_argument("--platform", help="Filter by platform ID, for example claude-code")
    adapters.add_argument("--json", action="store_true")
    adapters.set_defaults(func=command_adapters)

    platforms = subparsers.add_parser("platforms", help="List agent platforms and capability coverage")
    platforms.add_argument("--json", action="store_true")
    platforms.set_defaults(func=command_platforms)

    capabilities = subparsers.add_parser("capabilities", help="Show native capabilities for an agent platform")
    capabilities.add_argument("platform_id")
    capabilities.add_argument("--json", action="store_true")
    capabilities.set_defaults(func=command_capabilities)

    listing = subparsers.add_parser("list", help="List catalog entries")
    listing.add_argument("--type", choices=["skill", "tool", "agent", "memory", "extension", "integration"])
    listing.add_argument("--status", choices=["discovered", "researching", "verified", "deprecated", "rejected"])
    listing.add_argument("--json", action="store_true")
    listing.set_defaults(func=command_list)

    search = subparsers.add_parser("search", help="Search names, summaries, tags, and categories")
    search.add_argument("query")
    search.add_argument("--type", choices=["skill", "tool", "agent", "memory", "extension", "integration"])
    search.add_argument("--status", choices=["discovered", "researching", "verified", "deprecated", "rejected"])
    search.add_argument("--agent", help="Filter to entries with a documented compatible integration level")
    search.add_argument("--json", action="store_true")
    search.set_defaults(func=command_search)

    show = subparsers.add_parser("show", help="Show a complete catalog record")
    show.add_argument("entry_id")
    show.set_defaults(func=command_show)

    plan = subparsers.add_parser("plan", help="Build a review-only plan; never installs anything")
    plan.add_argument("--agent", required=True, help="Platform ID or alias, e.g. claude-code or grok-build")
    plan.add_argument("--output", help="Write plan JSON to a file instead of stdout")
    plan.add_argument("--force", action="store_true", help="Allow replacing an existing output file")
    plan.add_argument("--allow-unverified", action="store_true", help="Include entries not yet verified by Agent Atlas")
    plan.add_argument("--allow-unknown-compatibility", action="store_true", help="Acknowledge unknown compatibility")
    plan.add_argument("--acknowledge-risk", action="store_true", help="Include entries without a completed security review")
    plan.add_argument("ids", nargs="+", help="One or more catalog IDs")
    plan.set_defaults(func=command_plan)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
