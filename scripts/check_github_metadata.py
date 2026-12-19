#!/usr/bin/env python3
"""Audit repository-level GitHub metadata without mutating catalog records."""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY = ROOT / "registry" / "entries.json"
API_ROOT = "https://api.github.com"
USER_AGENT = "AgentAtlasMetadataAudit/1.0 (+https://github.com/tiltful/agent-atlas)"


class UnsafeRedirectError(ValueError):
    """Raised when the GitHub API attempts to redirect outside its API host."""


class ApiRedirectHandler(HTTPRedirectHandler):
    def redirect_request(self, req: Request, fp: Any, code: int, msg: str, headers: Any, newurl: str) -> Request | None:
        parsed = urlparse(newurl)
        if (
            parsed.scheme != "https"
            or parsed.hostname != "api.github.com"
            or parsed.port not in {None, 443}
            or parsed.username is not None
            or parsed.password is not None
        ):
            raise UnsafeRedirectError("GitHub API redirect left the canonical HTTPS api.github.com origin")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def extract_github_repo(value: str) -> str | None:
    """Return owner/repo for a GitHub repository or subdirectory URL."""
    parsed = urlparse(value)
    if (
        parsed.scheme != "https"
        or parsed.hostname not in {"github.com", "www.github.com"}
        or parsed.port not in {None, 443}
        or parsed.username is not None
        or parsed.password is not None
    ):
        return None
    parts = [part for part in parsed.path.split("/") if part]
    if len(parts) < 2:
        return None
    owner, name = parts[0], parts[1]
    if owner in {".", ".."} or name in {".", ".."}:
        return None
    if name.endswith(".git"):
        name = name[:-4]
    if not owner or not name or any(ch in owner + name for ch in "\\?#"):
        return None
    return f"{owner}/{name}"


def collect_repositories(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    repositories: dict[str, set[str]] = {}
    for entry in entries:
        repo = extract_github_repo(str(entry.get("upstream", "")))
        if repo:
            repositories.setdefault(repo, set()).add(str(entry.get("id", "<unknown>")))
    return [
        {"repository": repo, "entry_ids": sorted(entry_ids)}
        for repo, entry_ids in sorted(repositories.items())
    ]


def fetch_json(path: str, token: str | None, timeout: float) -> tuple[int, dict[str, Any] | None, str | None]:
    url = f"{API_ROOT}{path}"
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": USER_AGENT,
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request(url, headers=headers, method="GET")
    opener = build_opener(ApiRedirectHandler())
    try:
        with opener.open(request, timeout=timeout) as response:
            raw_payload = response.read(2_000_001)
            if len(raw_payload) > 2_000_000:
                return int(response.status), None, "GitHub API response exceeded the 2 MB safety limit"
            payload = json.loads(raw_payload.decode("utf-8"))
            if not isinstance(payload, dict):
                return int(response.status), None, "GitHub API response was not a JSON object"
            return int(response.status), payload, None
    except HTTPError as exc:
        return exc.code, None, f"HTTP {exc.code}: {exc.reason}"
    except UnsafeRedirectError as exc:
        return 0, None, str(exc)
    except (URLError, OSError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
        return 0, None, str(getattr(exc, "reason", exc))


def catalog_snapshot(entry: dict[str, Any]) -> dict[str, Any]:
    maintenance = entry.get("maintenance") if isinstance(entry.get("maintenance"), dict) else {}
    return {
        "id": entry.get("id"),
        "upstream": entry.get("upstream"),
        "license": entry.get("license"),
        "archived": maintenance.get("archived"),
        "latest_release": maintenance.get("latest_release"),
        "last_meaningful_update": maintenance.get("last_meaningful_update"),
    }


def compare_catalog_metadata(entry: dict[str, Any], observed: dict[str, Any]) -> list[dict[str, str]]:
    """Report review candidates; never rewrite or automatically normalize catalog fields."""
    differences: list[dict[str, str]] = []
    entry_id = str(entry.get("id", "<unknown>"))
    catalog = catalog_snapshot(entry)
    upstream_license = observed.get("license_spdx_id")
    if upstream_license and upstream_license not in {"NOASSERTION", "Other"}:
        if catalog["license"] in {None, "", "NOASSERTION"}:
            differences.append({"entry_id": entry_id, "field": "license", "kind": "candidate-available", "catalog_value": str(catalog["license"]), "upstream_value": str(upstream_license)})
        elif catalog["license"] != upstream_license:
            differences.append({"entry_id": entry_id, "field": "license", "kind": "mismatch", "catalog_value": str(catalog["license"]), "upstream_value": str(upstream_license)})
    elif upstream_license in {"Other", "NOASSERTION"}:
        differences.append({"entry_id": entry_id, "field": "license", "kind": "ambiguous-upstream-license", "catalog_value": str(catalog["license"]), "upstream_value": str(upstream_license)})

    upstream_archived = observed.get("archived")
    if isinstance(upstream_archived, bool):
        if catalog["archived"] is None:
            differences.append({"entry_id": entry_id, "field": "archived", "kind": "candidate-available", "catalog_value": "unknown", "upstream_value": str(upstream_archived).lower()})
        elif catalog["archived"] != upstream_archived:
            differences.append({"entry_id": entry_id, "field": "archived", "kind": "mismatch", "catalog_value": str(catalog["archived"]).lower(), "upstream_value": str(upstream_archived).lower()})

    upstream_release = observed.get("latest_release")
    if upstream_release:
        if catalog["latest_release"] in {None, ""}:
            differences.append({"entry_id": entry_id, "field": "latest_release", "kind": "candidate-available", "catalog_value": "unknown", "upstream_value": str(upstream_release)})
        elif catalog["latest_release"] != upstream_release:
            differences.append({"entry_id": entry_id, "field": "latest_release", "kind": "mismatch", "catalog_value": str(catalog["latest_release"]), "upstream_value": str(upstream_release)})

    pushed_at = observed.get("pushed_at")
    if isinstance(pushed_at, str) and pushed_at:
        pushed_date = pushed_at[:10]
        catalog_date = catalog["last_meaningful_update"]
        if not catalog_date:
            differences.append({"entry_id": entry_id, "field": "last_meaningful_update", "kind": "activity-signal-unrecorded", "catalog_value": "unknown", "upstream_value": pushed_date})
        elif pushed_date > catalog_date:
            differences.append({"entry_id": entry_id, "field": "last_meaningful_update", "kind": "newer-repository-activity", "catalog_value": str(catalog_date), "upstream_value": pushed_date})
    return differences


def check_repository(item: dict[str, Any], token: str | None, timeout: float) -> dict[str, Any]:
    repo = item["repository"]
    encoded = "/".join(quote(part, safe="") for part in repo.split("/", 1))
    checked_at = datetime.now(timezone.utc).isoformat()
    status, metadata, error = fetch_json(f"/repos/{encoded}", token, timeout)
    result: dict[str, Any] = {
        "repository": repo,
        "entry_ids": item["entry_ids"],
        "checked_at": checked_at,
        "outcome": "unavailable",
        "http_status": status or None,
        "error": error,
        "observed": None,
        "differences": [],
    }
    if metadata is None:
        result["outcome"] = "not_found" if status == 404 else "rate_limited" if status == 403 else "unavailable"
        return result

    license_data = metadata.get("license") if isinstance(metadata.get("license"), dict) else {}
    observed: dict[str, Any] = {
        "html_url": metadata.get("html_url"),
        "default_branch": metadata.get("default_branch"),
        "license_spdx_id": license_data.get("spdx_id"),
        "license_name": license_data.get("name"),
        "archived": metadata.get("archived"),
        "pushed_at": metadata.get("pushed_at"),
        "repository_updated_at": metadata.get("updated_at"),
        "latest_release": None,
        "latest_release_published_at": None,
    }
    release_status, release, release_error = fetch_json(f"/repos/{encoded}/releases/latest", token, timeout)
    if release is not None:
        observed["latest_release"] = release.get("tag_name")
        observed["latest_release_published_at"] = release.get("published_at")
    elif release_status not in {404}:
        observed["release_lookup_error"] = release_error or f"HTTP {release_status}"
    result.update({
        "outcome": "checked",
        "http_status": status,
        "error": None,
        "observed": observed,
    })
    return result


def build_report(registry_path: Path, timeout: float, workers: int, token: str | None) -> dict[str, Any]:
    entries = json.loads(registry_path.read_text(encoding="utf-8"))
    if not isinstance(entries, list):
        raise ValueError("catalog registry must contain a JSON array")
    by_id = {
        str(entry.get("id")): entry for entry in entries
        if isinstance(entry, dict) and isinstance(entry.get("id"), str)
    }
    repositories = collect_repositories(entries)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(lambda item: check_repository(item, token, timeout), repositories))
    differences = []
    for result in results:
        observed = result.get("observed")
        if not isinstance(observed, dict):
            continue
        repository_differences: list[dict[str, str]] = []
        for entry_id in result["entry_ids"]:
            entry = by_id.get(entry_id)
            if entry:
                repository_differences.extend(compare_catalog_metadata(entry, observed))
        result["differences"] = repository_differences
        differences.extend(repository_differences)
    counts = {
        "total_repositories": len(results),
        "checked": sum(item["outcome"] == "checked" for item in results),
        "not_found": sum(item["outcome"] == "not_found" for item in results),
        "rate_limited": sum(item["outcome"] == "rate_limited" for item in results),
        "unavailable": sum(item["outcome"] == "unavailable" for item in results),
        "metadata_differences": len(differences),
    }
    return {
        "format": "agent-atlas-github-metadata-report",
        "format_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "policy": {
            "scope": "Repository-level GitHub metadata only. For catalog entries pointing to a subdirectory, the repository license may not describe separately licensed files in that subdirectory.",
            "limitations": "GitHub metadata is a triage signal, not a legal determination or semantic maintenance review. A newer pushed_at timestamp may reflect non-release activity. Missing releases do not imply abandonment. This tool never mutates catalog records or promotes status.",
            "authenticated": bool(token),
        },
        "summary": counts,
        "repositories": results,
        "differences": differences,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args(argv)
    if args.timeout <= 0 or args.workers <= 0:
        parser.error("--timeout and --workers must be positive")
    token = os.environ.get("GITHUB_TOKEN")
    try:
        report = build_report(args.registry, args.timeout, args.workers, token)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"GitHub metadata audit failed: {exc}", file=sys.stderr)
        return 2
    summary = report["summary"]
    print(
        f"Audited {summary['total_repositories']} repositories: {summary['checked']} checked, "
        f"{summary['not_found']} not found, {summary['rate_limited']} rate-limited, "
        f"{summary['unavailable']} unavailable; {summary['metadata_differences']} review candidates."
    )
    print("Report: " + str(args.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
