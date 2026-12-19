#!/usr/bin/env python3
"""Build a semantic claim review report without inferring verdicts from network checks."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY = ROOT / "registry" / "entries.json"
ASSESSMENTS = {"confirmed", "contradicted", "changed-but-unassessed", "inaccessible", "unknown", "unreviewed"}


def build_report(entries: list[dict], generated_on: str | None = None) -> dict:
    """Return one row per claim-evidence or explicit claim-review record."""
    rows: dict[tuple[str, str], dict] = {}
    for entry in entries:
        entry_id = entry.get("id", "unknown")
        reviews = {
            item.get("claim", "").strip().casefold(): item
            for item in entry.get("claim_reviews", [])
            if isinstance(item, dict) and isinstance(item.get("claim"), str)
        }
        evidence = entry.get("claim_evidence", [])
        for item in evidence if isinstance(evidence, list) else []:
            if not isinstance(item, dict) or not isinstance(item.get("claim"), str):
                continue
            claim = item["claim"]
            review = reviews.get(claim.strip().casefold())
            assessment = review.get("assessment") if review else "unreviewed"
            rows[(entry_id, claim.strip().casefold())] = {
                "entry_id": entry_id,
                "entry_status": entry.get("status", "unknown"),
                "claim": claim,
                "evidence_class": item.get("evidence_class", "unknown"),
                "assessment": assessment if assessment in ASSESSMENTS else "unknown",
                "sources": (review or {}).get("sources", item.get("sources", [])),
                "reviewed_on": (review or {}).get("reviewed_on"),
                "reviewed_revision": (review or {}).get("reviewed_revision"),
                "reviewer": (review or {}).get("reviewer"),
                "scope": (review or {}).get("scope", item.get("scope")),
                "verification_method": (review or {}).get("verification_method", item.get("verification_method")),
                "notes": (review or {}).get("notes"),
            }
        for claim_key, review in reviews.items():
            key = (entry_id, claim_key)
            if key not in rows:
                rows[key] = {
                    "entry_id": entry_id,
                    "entry_status": entry.get("status", "unknown"),
                    "claim": review.get("claim", ""),
                    "evidence_class": review.get("evidence_class", "unknown"),
                    "assessment": review.get("assessment", "unknown"),
                    "sources": review.get("sources", []),
                    "reviewed_on": review.get("reviewed_on"),
                    "reviewed_revision": review.get("reviewed_revision"),
                    "reviewer": review.get("reviewer"),
                    "scope": review.get("scope"),
                    "verification_method": review.get("verification_method"),
                    "notes": review.get("notes"),
                }
    claims = sorted(rows.values(), key=lambda row: (row["entry_id"], row["claim"].casefold()))
    counts = Counter(row["assessment"] for row in claims)
    return {
        "format_version": 1,
        "generated_on": generated_on or date.today().isoformat(),
        "totals": {
            "claims": len(claims),
            "confirmed": counts["confirmed"],
            "contradicted": counts["contradicted"],
            "changed_but_unassessed": counts["changed-but-unassessed"],
            "inaccessible": counts["inaccessible"],
            "unknown": counts["unknown"],
            "unreviewed": counts["unreviewed"],
        },
        "claims": claims,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY, help="catalog JSON path")
    parser.add_argument("--output", type=Path, help="write report to this path instead of stdout")
    args = parser.parse_args()
    try:
        entries = json.loads(args.registry.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(f"cannot read registry: {exc}")
    if not isinstance(entries, list):
        parser.error("registry must contain a JSON array")
    report = build_report(entries)
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
