#!/usr/bin/env python3
"""Validate Agent Atlas registry schema and repository consistency."""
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

def main() -> int:
    try:
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        entries = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Cannot read registry/schema: {exc}", file=sys.stderr)
        return 2
    try:
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        fail(f"schema.json is invalid: {exc}")
        print(f"Agent Atlas validation failed:\n- {ERRORS[0]}", file=sys.stderr)
        return 1
    if not isinstance(entries, list):
        fail("entries.json must contain a JSON array")
        entries = []

    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    catalog_files = [p for p in (ROOT / "catalog").rglob("*.md") if "_templates" not in p.parts]
    catalog_text = "\n".join(p.read_text(encoding="utf-8") for p in catalog_files)
    catalog_ids = [item.strip().strip("`") for item in re.findall(r"\*\*ID:\*\* (.+)", catalog_text)]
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
        if isinstance(entry_id, str):
            if entry_id in ids:
                fail(f"duplicate registry id: {entry_id}")
            ids.add(entry_id)
            if entry_id not in catalog_ids:
                fail(f"{prefix}: no catalog page declares ID {entry_id}")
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

    if len(catalog_ids) != len(set(catalog_ids)):
        duplicates = sorted({item for item in catalog_ids if catalog_ids.count(item) > 1})
        fail(f"duplicate catalog page IDs: {', '.join(duplicates)}")
    check_local_markdown_links(catalog_files)
    if ERRORS:
        print("Agent Atlas validation failed:")
        for error in ERRORS:
            print(f"- {error}")
        return 1
    for warning in WARNINGS:
        print(f"WARNING: {warning}")
    print(f"Validated {len(entries)} registry entries, {len(catalog_ids)} catalog pages, JSON Schema, and local catalog links.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
