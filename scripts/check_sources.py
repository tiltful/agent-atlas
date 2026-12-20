#!/usr/bin/env python3
"""Check upstream source reachability and bounded content fingerprints.

This is an operational signal only: a reachable URL and stable byte sample do
not establish that a source still supports a catalog claim.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import ipaddress
import json
import socket
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY = ROOT / "registry" / "entries.json"
USER_AGENT = "AgentAtlasSourceCheck/1.0 (+https://github.com/tiltful/agent-atlas)"


class UnsafeSourceError(ValueError):
    """Raised when a source URL resolves to a non-public destination."""


def assert_public_http_url(value: str) -> None:
    parsed = urlparse(value)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise UnsafeSourceError("only absolute HTTP(S) URLs are allowed")
    if parsed.username or parsed.password:
        raise UnsafeSourceError("URLs containing credentials are not allowed")
    if parsed.port is not None and parsed.port not in {80, 443}:
        raise UnsafeSourceError("only standard HTTP(S) ports 80 and 443 are allowed")
    host = parsed.hostname.rstrip(".").lower()
    if host in {"localhost", "localhost.localdomain"} or host.endswith(".localhost"):
        raise UnsafeSourceError("localhost destinations are not allowed")
    try:
        addresses = {ipaddress.ip_address(host)}
    except ValueError:
        try:
            addresses = {
                ipaddress.ip_address(item[4][0])
                for item in socket.getaddrinfo(host, parsed.port or (443 if parsed.scheme == "https" else 80))
            }
        except OSError as exc:
            raise OSError(f"DNS lookup failed: {exc}") from exc
    if not addresses or any(not address.is_global for address in addresses):
        raise UnsafeSourceError("destination must resolve only to globally routable addresses")


class PublicRedirectHandler(HTTPRedirectHandler):
    """Prevent redirects from escaping the public HTTP(S) boundary."""

    def redirect_request(self, req: Request, fp: Any, code: int, msg: str, headers: Any, newurl: str) -> Request | None:
        assert_public_http_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def collect_sources(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Collect unique URLs and all catalog claims/fields that reference them."""
    sources: dict[str, set[tuple[str, str]]] = {}

    def add(entry_id: str, field: str, url: Any) -> None:
        if isinstance(url, str) and url.strip():
            sources.setdefault(url.strip(), set()).add((entry_id, field))

    for entry in entries:
        entry_id = str(entry.get("id", "<unknown>"))
        add(entry_id, "upstream", entry.get("upstream"))
        for url in entry.get("evidence", []) if isinstance(entry.get("evidence"), list) else []:
            add(entry_id, "evidence", url)
        claim_evidence = entry.get("claim_evidence")
        if isinstance(claim_evidence, list):
            for index, record in enumerate(claim_evidence):
                if isinstance(record, dict):
                    for url in record.get("sources", []) if isinstance(record.get("sources"), list) else []:
                        add(entry_id, f"claim_evidence[{index}].sources", url)
        claim_reviews = entry.get("claim_reviews")
        if isinstance(claim_reviews, list):
            for index, record in enumerate(claim_reviews):
                if isinstance(record, dict):
                    for url in record.get("sources", []) if isinstance(record.get("sources"), list) else []:
                        add(entry_id, f"claim_reviews[{index}].sources", url)
        install = entry.get("install")
        if isinstance(install, dict):
            add(entry_id, "install.instructions", install.get("instructions"))
        compatibility = entry.get("compatibility")
        if isinstance(compatibility, dict):
            for platform_id, record in compatibility.items():
                if isinstance(record, dict):
                    for url in record.get("evidence", []) if isinstance(record.get("evidence"), list) else []:
                        add(entry_id, f"compatibility.{platform_id}.evidence", url)
        for record in entry.get("relationship_evidence", []) if isinstance(entry.get("relationship_evidence"), list) else []:
            if isinstance(record, dict):
                relation = record.get("relationship", "unknown")
                target = record.get("target", "unknown")
                for url in record.get("evidence", []) if isinstance(record.get("evidence"), list) else []:
                    add(entry_id, f"relationship_evidence.{relation}.{target}", url)

    return [
        {
            "url": url,
            "references": [
                {"entry_id": entry_id, "field": field}
                for entry_id, field in sorted(references)
            ],
        }
        for url, references in sorted(sources.items())
    ]


def classify_http_status(status: int) -> str:
    if 200 <= status < 400:
        return "reachable"
    if status in {401, 403}:
        return "restricted"
    if status in {404, 410}:
        return "not_found"
    return "http_error"


def check_one(source: dict[str, Any], timeout: float, max_bytes: int) -> dict[str, Any]:
    url = source["url"]
    checked_at = datetime.now(timezone.utc).isoformat()
    result: dict[str, Any] = {
        "url": url,
        "outcome": "network_error",
        "checked_at": checked_at,
        "status_code": None,
        "final_url": None,
        "content_type": None,
        "sample_bytes": 0,
        "sample_sha256": None,
        "error": None,
        "references": source["references"],
        "baseline_state": "not-compared",
    }
    try:
        assert_public_http_url(url)
        request = Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Range": f"bytes=0-{max_bytes - 1}",
                "Accept": "text/html,application/json,text/plain,application/xml,*/*;q=0.5",
            },
            method="GET",
        )
        opener = build_opener(PublicRedirectHandler())
        with opener.open(request, timeout=timeout) as response:
            status = int(response.status)
            sample = response.read(max_bytes)
            result.update({
                "outcome": classify_http_status(status),
                "status_code": status,
                "final_url": response.geturl(),
                "content_type": response.headers.get("Content-Type"),
                "sample_bytes": len(sample),
                "sample_sha256": hashlib.sha256(sample).hexdigest() if sample else None,
            })
    except HTTPError as exc:
        result.update({
            "outcome": classify_http_status(exc.code),
            "status_code": exc.code,
            "final_url": exc.geturl(),
            "content_type": exc.headers.get("Content-Type") if exc.headers else None,
            "error": f"HTTP {exc.code}: {exc.reason}",
        })
    except UnsafeSourceError as exc:
        result.update({"outcome": "unsafe_url", "error": str(exc)})
    except (TimeoutError, socket.timeout) as exc:
        result.update({"outcome": "network_error", "error": f"timeout: {exc}"})
    except (URLError, OSError, ValueError) as exc:
        result.update({"outcome": "network_error", "error": str(getattr(exc, "reason", exc))})
    except Exception as exc:  # Keep one broken source from aborting the report.
        result.update({"outcome": "network_error", "error": f"{type(exc).__name__}: {exc}"})
    return result


def compare_baseline(results: list[dict[str, Any]], baseline: dict[str, Any] | None) -> None:
    if baseline is None:
        return
    previous = {
        item.get("url"): item
        for item in baseline.get("sources", [])
        if isinstance(item, dict) and isinstance(item.get("url"), str)
    }
    for item in results:
        old = previous.get(item["url"])
        if old is None:
            item["baseline_state"] = "new"
        elif item.get("final_url") and old.get("final_url") and item["final_url"] != old["final_url"]:
            item["baseline_state"] = "redirect-changed"
        elif not item["sample_sha256"] or not old.get("sample_sha256"):
            item["baseline_state"] = "not-comparable"
        elif item["sample_sha256"] == old["sample_sha256"]:
            item["baseline_state"] = "unchanged"
        else:
            item["baseline_state"] = "sample-changed"


def build_report(
    registry_path: Path,
    timeout: float,
    max_bytes: int,
    workers: int,
    baseline_path: Path | None = None,
) -> dict[str, Any]:
    entries = json.loads(registry_path.read_text(encoding="utf-8"))
    if not isinstance(entries, list):
        raise ValueError("catalog registry must contain a JSON array")
    sources = collect_sources(entries)
    baseline = json.loads(baseline_path.read_text(encoding="utf-8")) if baseline_path else None
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(lambda source: check_one(source, timeout, max_bytes), sources))
    compare_baseline(results, baseline)
    counts = {key: 0 for key in ("reachable", "restricted", "not_found", "http_error", "network_error", "unsafe_url")}
    for item in results:
        counts[item["outcome"]] += 1
    return {
        "format": "agent-atlas-source-check-report",
        "format_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "policy": {
            "timeout_seconds": timeout,
            "max_sample_bytes": max_bytes,
            "workers": workers,
            "method": "GET with a bounded Range request; redirects are followed only to public HTTP(S) destinations",
            "limitations": "Reachability and a SHA-256 fingerprint of at most the first configured bytes are operational signals only. They do not establish semantic accuracy, publisher identity, license, security, or support for a catalog claim. Servers may ignore Range; the client still reads no more than the configured byte limit.",
        },
        "summary": {"total": len(results), **counts},
        "sources": results,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--timeout", type=float, default=12.0)
    parser.add_argument("--max-bytes", type=int, default=65536)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--baseline", type=Path)
    args = parser.parse_args(argv)
    if args.timeout <= 0 or args.max_bytes <= 0 or args.workers <= 0:
        parser.error("--timeout, --max-bytes, and --workers must be positive")
    try:
        report = build_report(args.registry, args.timeout, args.max_bytes, args.workers, args.baseline)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"source check failed: {exc}", file=sys.stderr)
        return 2
    summary = report["summary"]
    print(
        "Checked {total} unique URLs: {reachable} reachable, {restricted} restricted, "
        "{not_found} not found, {http_error} HTTP errors, {network_error} network errors, "
        "{unsafe_url} unsafe URLs.".format(**summary)
    )
    print("Report: " + str(args.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
