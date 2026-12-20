#!/usr/bin/env python3
"""Compare claim-review snapshots and emit human-review tasks without inferring validity."""
from __future__ import annotations
import argparse, json, sys
from datetime import date
from pathlib import Path
from typing import Any

FIELDS = ("claim", "evidence_class", "assessment", "sources", "reviewed_revision", "reviewed_revision_kind", "scope", "verification_method")

def load_report(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or not isinstance(value.get("claims"), list) or any(not isinstance(x, dict) for x in value["claims"]):
        raise ValueError(f"{path}: expected report object with a claims array of objects")
    return value

def compare_reports(current: dict[str, Any], baseline: dict[str, Any], generated_on: str | None = None) -> dict[str, Any]:
    def indexed(report):
        return {(str(x.get("entry_id", "")), str(x.get("claim", "")).strip().casefold()): x for x in report.get("claims", [])}
    old, new = indexed(baseline), indexed(current)
    changes = []
    for key in sorted(set(old) | set(new)):
        before, after = old.get(key), new.get(key)
        if before is None:
            kind, fields = "claim-added", ["claim"]
            action = "Inspect the new claim and its cited sources; record a scoped semantic review."
        elif after is None:
            kind, fields = "claim-removed", ["claim"]
            action = "Confirm the claim was intentionally removed and check dependent documentation or recommendations."
        else:
            fields = [name for name in FIELDS if before.get(name) != after.get(name)]
            if not fields:
                continue
            kind = "claim-updated"
            if any(name in fields for name in ("sources", "reviewed_revision", "reviewed_revision_kind")):
                action = "Inspect the changed source at its recorded revision and reassess whether it supports this exact claim."
            elif "assessment" in fields:
                action = "Review the assessment transition against the cited source revision; the recorded change alone is not proof."
            else:
                action = "Inspect the changed claim metadata and source context, then update the semantic review if needed."
        row = after or before
        changes.append({"entry_id": key[0], "claim": row.get("claim", ""), "change_type": kind,
                        "changed_fields": fields, "previous": before, "current": after,
                        "review_required": True, "recommended_action": action})
    counts = {kind: sum(x["change_type"] == kind for x in changes) for kind in ("claim-added", "claim-updated", "claim-removed")}
    return {"format": "agent-atlas-claim-review-diff", "format_version": 1,
            "generated_on": generated_on or date.today().isoformat(),
            "baseline_generated_on": baseline.get("generated_on"), "current_generated_on": current.get("generated_on"),
            "summary": {"total": len(changes), **counts}, "changes": changes,
            "limitations": "Structural and recorded-review changes only. This report does not fetch sources, interpret semantic meaning, confirm or contradict claims, or modify catalog assessments. Every change is a human-review prompt."}

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--current", type=Path, required=True)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    try:
        report = compare_reports(load_report(args.current), load_report(args.baseline))
        rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered, encoding="utf-8")
        else:
            print(rendered, end="")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"claim review diff failed: {exc}", file=sys.stderr)
        return 2
    print(f"Claim review diff: {report['summary']['total']} review tasks.", file=sys.stderr)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
