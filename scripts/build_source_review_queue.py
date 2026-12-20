#!/usr/bin/env python3
"""Build a human review queue from source reachability and baseline observations."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def build_review_queue(report: dict[str, Any], generated_at: str | None = None) -> dict[str, Any]:
    if report.get("format") != "agent-atlas-source-check-report" or report.get("format_version") != 1:
        raise ValueError("unsupported source-check report format")
    items = []
    for source in report.get("sources", []):
        if not isinstance(source, dict):
            continue
        outcome = source.get("outcome", "network_error")
        baseline = source.get("baseline_state", "not-compared")
        reasons = []
        if outcome != "reachable":
            reasons.append(f"source-{outcome.replace('_', '-')}")
        if baseline in {"new", "sample-changed", "redirect-changed", "not-comparable"}:
            reasons.append(baseline)
        if not reasons:
            continue
        if outcome in {"unsafe_url", "not_found"}:
            priority = "high"
        elif outcome in {"restricted", "http_error", "network_error"} or baseline in {"sample-changed", "redirect-changed"}:
            priority = "medium"
        else:
            priority = "low"
        if outcome == "unsafe_url":
            action = "Inspect the URL and redirect chain; remove or replace non-public destinations before retrying."
        elif outcome == "not_found":
            action = "Check whether the source moved; locate its canonical replacement and re-review affected claims."
        elif outcome in {"restricted", "http_error", "network_error"}:
            action = "Retry from a trusted environment and inspect the source manually; do not infer that claims are false."
        elif baseline == "redirect-changed":
            action = "Inspect the new redirect destination and confirm publisher identity and canonical path."
        elif baseline == "sample-changed":
            action = "Inspect current source content and reassess each referenced claim at the new revision."
        elif baseline == "new":
            action = "Confirm source relevance, authority, and provenance for each referenced catalog field."
        else:
            action = "Obtain comparable content samples before drawing any freshness conclusion."
        items.append({
            "url": source.get("url"),
            "final_url": source.get("final_url"),
            "outcome": outcome,
            "status_code": source.get("status_code"),
            "baseline_state": baseline,
            "priority": priority,
            "reasons": reasons,
            "review_required": True,
            "recommended_action": action,
            "references": source.get("references", []),
        })
    items.sort(key=lambda item: ({"high": 0, "medium": 1, "low": 2}[item["priority"]], item["url"] or ""))
    counts = {priority: sum(item["priority"] == priority for item in items) for priority in ("high", "medium", "low")}
    return {
        "format": "agent-atlas-source-review-queue",
        "format_version": 1,
        "generated_at": generated_at or datetime.now(timezone.utc).isoformat(),
        "source_report_generated_at": report.get("generated_at"),
        "summary": {"total": len(items), **counts},
        "items": items,
        "limitations": "Queue entries are review prompts only. Reachability, redirects, and bounded fingerprints do not determine claim validity and never change catalog assessments or statuses.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True, help="source-check report JSON")
    parser.add_argument("--output", type=Path, required=True, help="review queue JSON output")
    args = parser.parse_args(argv)
    try:
        report = json.loads(args.report.read_text(encoding="utf-8"))
        if not isinstance(report, dict):
            raise ValueError("source-check report must be a JSON object")
        queue = build_review_queue(report)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(queue, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"source review queue failed: {exc}", file=sys.stderr)
        return 2
    print(f"Review queue: {queue['summary']['total']} sources ({queue['summary']['high']} high, {queue['summary']['medium']} medium, {queue['summary']['low']} low).")
    print("Report: " + str(args.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
