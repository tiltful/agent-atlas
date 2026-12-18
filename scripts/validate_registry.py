#!/usr/bin/env python3
"""Validate Agent Atlas registry consistency using only the Python standard library."""

from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "entries.json"
SCHEMA = ROOT / "registry" / "schema.json"
VALID_TYPES = {"skill", "tool", "agent", "memory", "extension", "integration"}
VALID_STATUSES = {"discovered", "researching", "verified", "deprecated", "rejected"}
VALID_LEVELS = {"native", "adapter", "mcp", "manual", "unknown", "no"}
REQUIRED = {"id", "name", "type", "category", "summary", "upstream", "status", "last_checked", "compatibility", "evidence"}
ERRORS: list[str] = []


def fail(message: str) -> None:
    ERRORS.append(message)


def valid_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def main() -> int:
    try:
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        entries = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Cannot read registry/schema: {exc}", file=sys.stderr)
        return 2

    if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        fail("schema.json must declare JSON Schema draft 2020-12")
    if not isinstance(entries, list):
        fail("entries.json must contain a JSON array")
        entries = []

    ids: set[str] = set()
    catalog_text = "\n".join(
        path.read_text(encoding="utf-8")
        for path in (ROOT / "catalog").rglob("*.md")
        if "_templates" not in path.parts
    )

    for index, entry in enumerate(entries):
        prefix = f"entries[{index}]"
        if not isinstance(entry, dict):
            fail(f"{prefix} must be an object")
            continue
        missing = REQUIRED - entry.keys()
        if missing:
            fail(f"{prefix} missing required keys: {', '.join(sorted(missing))}")
            continue

        entry_id = entry["id"]
        if not isinstance(entry_id, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", entry_id):
            fail(f"{prefix}.id is not kebab-case")
        elif entry_id in ids:
            fail(f"duplicate id: {entry_id}")
        else:
            ids.add(entry_id)

        if entry.get("type") not in VALID_TYPES:
            fail(f"{prefix}.type is invalid")
        if entry.get("status") not in VALID_STATUSES:
            fail(f"{prefix}.status is invalid")
        if not isinstance(entry.get("name"), str) or not entry["name"].strip():
            fail(f"{prefix}.name must be a non-empty string")
        if not isinstance(entry.get("summary"), str) or not entry["summary"].strip():
            fail(f"{prefix}.summary must be a non-empty string")
        if not valid_url(entry.get("upstream")):
            fail(f"{prefix}.upstream must be an HTTP(S) URL")
        try:
            date.fromisoformat(entry.get("last_checked", ""))
        except (TypeError, ValueError):
            fail(f"{prefix}.last_checked must be an ISO date")
        if not isinstance(entry.get("category"), list) or not entry["category"]:
            fail(f"{prefix}.category must be a non-empty array")
        if not isinstance(entry.get("evidence"), list) or not entry["evidence"]:
            fail(f"{prefix}.evidence must be a non-empty array")
        elif any(not valid_url(url) for url in entry["evidence"]):
            fail(f"{prefix}.evidence contains a non-HTTP(S) URL")

        compatibility = entry.get("compatibility", {})
        if not isinstance(compatibility, dict):
            fail(f"{prefix}.compatibility must be an object")
        else:
            for agent, item in compatibility.items():
                if not isinstance(item, dict) or item.get("level") not in VALID_LEVELS:
                    fail(f"{prefix}.compatibility.{agent}.level is invalid")

        if isinstance(entry_id, str) and f"`{entry_id}`" not in catalog_text:
            fail(f"{prefix}: no matching catalog page contains ID {entry_id}")

    if ERRORS:
        print("Agent Atlas registry validation failed:")
        for error in ERRORS:
            print(f"- {error}")
        return 1

    print(f"Validated {len(entries)} registry entries.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
