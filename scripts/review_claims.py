#!/usr/bin/env python3
"""Build claim-level semantic review and catalog coverage reports without guessing."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY = ROOT / "registry" / "entries.json"
EVIDENCE_CLASSES = ("identity", "capability", "compatibility", "installation", "security", "maintenance", "license")
ASSESSMENTS = ("confirmed", "contradicted", "changed-but-unassessed", "inaccessible", "unknown")


def _dimension_counts(entry: dict, evidence_class: str) -> dict:
    """Count only reviews that match evidence claims in this exact dimension."""
    reviews = [item for item in entry.get("claim_reviews", []) if isinstance(item, dict) and item.get("evidence_class") == evidence_class]
    evidence = [item for item in entry.get("claim_evidence", []) if isinstance(item, dict) and item.get("evidence_class") == evidence_class]
    evidence_claims = {item["claim"].strip().casefold() for item in evidence if isinstance(item.get("claim"), str)}
    matched_reviews = [item for item in reviews if isinstance(item.get("claim"), str) and item["claim"].strip().casefold() in evidence_claims]
    reviewed_claims = {item["claim"].strip().casefold() for item in matched_reviews}
    counts = Counter(item.get("assessment", "unknown") for item in matched_reviews)
    return {
        "evidence_class": evidence_class,
        "reviewed_claims": len(matched_reviews),
        "confirmed": counts["confirmed"],
        "contradicted": counts["contradicted"],
        "changed_but_unassessed": counts["changed-but-unassessed"],
        "inaccessible": counts["inaccessible"],
        "unknown": counts["unknown"],
        "unreviewed_evidence_claims": len(evidence_claims - reviewed_claims),
        "orphaned_reviews": len(reviews) - len(matched_reviews),
    }


def build_report(entries: list[dict], generated_on: str | None = None) -> dict:
    """Return evidence-backed claim rows and coverage without counting orphan reviews."""
    rows: dict[tuple[str, str, str], dict] = {}
    by_entry = []
    aggregate = {name: Counter() for name in EVIDENCE_CLASSES}
    entries_with_reviews = {name: set() for name in EVIDENCE_CLASSES}
    for entry in entries:
        entry_id = entry.get("id", "unknown")
        raw_reviews = entry.get("claim_reviews", [])
        reviews_list = raw_reviews if isinstance(raw_reviews, list) else []
        reviews = {
            (item.get("evidence_class", "unknown"), item["claim"].strip().casefold()): item
            for item in reviews_list
            if isinstance(item, dict) and isinstance(item.get("claim"), str)
        }
        evidence = entry.get("claim_evidence", [])
        evidence_list = evidence if isinstance(evidence, list) else []
        evidence_keys: set[tuple[str, str]] = set()
        for item in evidence_list:
            if not isinstance(item, dict) or not isinstance(item.get("claim"), str):
                continue
            claim = item["claim"]
            evidence_class = item.get("evidence_class", "unknown")
            claim_key = claim.strip().casefold()
            key = (evidence_class, claim_key)
            evidence_keys.add(key)
            review = reviews.get(key)
            assessment = review.get("assessment") if review else "unreviewed"
            rows[(entry_id, evidence_class, claim_key)] = {
                "entry_id": entry_id,
                "entry_status": entry.get("status", "unknown"),
                "claim": claim,
                "evidence_class": evidence_class,
                "assessment": assessment if assessment in (*ASSESSMENTS, "unreviewed") else "unknown",
                "evidence_present": True,
                "sources": (review or {}).get("sources", item.get("sources", [])),
                "reviewed_on": (review or {}).get("reviewed_on"),
                "reviewed_revision": (review or {}).get("reviewed_revision"),
                "reviewed_revision_kind": (review or {}).get("reviewed_revision_kind"),
                "reviewer": (review or {}).get("reviewer"),
                "scope": (review or {}).get("scope", item.get("scope")),
                "verification_method": (review or {}).get("verification_method", item.get("verification_method")),
                "notes": (review or {}).get("notes"),
            }
        for key, review in reviews.items():
            if key in evidence_keys:
                continue
            evidence_class, claim_key = key
            rows[(entry_id, evidence_class, claim_key)] = {
                "entry_id": entry_id,
                "entry_status": entry.get("status", "unknown"),
                "claim": review.get("claim", ""),
                "evidence_class": evidence_class,
                "assessment": review.get("assessment", "unknown"),
                "evidence_present": False,
                "sources": review.get("sources", []),
                "reviewed_on": review.get("reviewed_on"),
                "reviewed_revision": review.get("reviewed_revision"),
                "reviewed_revision_kind": review.get("reviewed_revision_kind"),
                "reviewer": review.get("reviewer"),
                "scope": review.get("scope"),
                "verification_method": review.get("verification_method"),
                "notes": review.get("notes"),
            }
        dimensions = []
        for evidence_class in EVIDENCE_CLASSES:
            counts = _dimension_counts(entry, evidence_class)
            dimensions.append(counts)
            for key, value in counts.items():
                if key != "evidence_class":
                    aggregate[evidence_class][key] += value
            if counts["reviewed_claims"]:
                entries_with_reviews[evidence_class].add(entry_id)
        by_entry.append({"entry_id": entry_id, "entry_status": entry.get("status", "unknown"), "dimensions": dimensions})
    claims = sorted(rows.values(), key=lambda row: (row["entry_id"], row["evidence_class"], row["claim"].casefold()))
    evidence_claims = [row for row in claims if row["evidence_present"]]
    claim_counts = Counter(row["assessment"] for row in evidence_claims)
    coverage_by_class = []
    for evidence_class in EVIDENCE_CLASSES:
        counts = aggregate[evidence_class]
        with_reviews = len(entries_with_reviews[evidence_class])
        coverage_by_class.append({
            "evidence_class": evidence_class,
            "reviewed_claims": counts["reviewed_claims"],
            "confirmed": counts["confirmed"],
            "contradicted": counts["contradicted"],
            "changed_but_unassessed": counts["changed_but_unassessed"],
            "inaccessible": counts["inaccessible"],
            "unknown": counts["unknown"],
            "unreviewed_evidence_claims": counts["unreviewed_evidence_claims"],
            "orphaned_reviews": counts["orphaned_reviews"],
            "entries_with_reviews": with_reviews,
            "entries_without_reviews": len(entries) - with_reviews,
        })
    return {
        "format_version": 2,
        "generated_on": generated_on or date.today().isoformat(),
        "totals": {
            "claims": len(evidence_claims),
            "orphaned_reviews": sum(1 for row in claims if not row["evidence_present"]),
            "confirmed": claim_counts["confirmed"],
            "contradicted": claim_counts["contradicted"],
            "changed_but_unassessed": claim_counts["changed-but-unassessed"],
            "inaccessible": claim_counts["inaccessible"],
            "unknown": claim_counts["unknown"],
            "unreviewed": claim_counts["unreviewed"],
        },
        "claims": claims,
        "coverage": {"entry_count": len(entries), "by_evidence_class": coverage_by_class, "by_entry": by_entry},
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
    rendered = json.dumps(build_report(entries), indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
