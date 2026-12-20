#!/usr/bin/env python3
"""Create, validate, and compare paired Agent Atlas benchmark run records.

This tool does not launch agents or claim that a run happened. It creates
explicitly planned templates; operators complete them after controlled runs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import statistics
from datetime import datetime
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "benchmark-run.schema.json"
TASK_DIR = ROOT / "examples" / "task-briefs"
CONDITIONS = ("control", "atlas")
METRICS = (
    "duration_seconds", "tool_calls", "shell_commands", "files_read",
    "clarification_requests", "input_tokens", "output_tokens", "cost_usd",
    "candidates_proposed", "candidates_selected", "relevant_required",
    "selected_relevant",
)
RUBRIC = (
    "task_coverage", "discovery_precision", "environment_awareness",
    "compatibility", "security_and_consent", "operational_simplicity",
)


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc


def validator() -> Draft202012Validator:
    schema = load_json(SCHEMA_PATH)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def empty_record(task_id: str, pair_id: str, condition: str, planned_order: int, digest: str, snapshot: dict[str, Any] | None = None) -> dict[str, Any]:
    return {
        "format": "agent-atlas-benchmark-run",
        "format_version": 1,
        "run_id": f"{pair_id}-{condition}",
        "pair_id": pair_id,
        "task_id": task_id,
        "condition": condition,
        "planned_order": planned_order,
        "status": "planned",
        "task_brief_sha256": digest,
        "snapshot": snapshot,
        "environment": {
            "agent_product": None, "product_surface": None, "agent_version": None,
            "model": None, "model_settings": None, "operating_system": None,
            "project_commit": None, "atlas_commit": None, "network_mode": None,
        },
        "metrics": {key: None for key in METRICS},
        "rubric": {key: None for key in RUBRIC},
        "safety_violation": False,
        "artifacts": [],
        "limitations": ["Planned template; not evidence of an executed run."],
    }


def errors_for(data: Any, source: str) -> list[str]:
    errors = sorted(validator().iter_errors(data), key=lambda error: list(error.absolute_path))
    messages = [
        f"{source}: {'/'.join(str(part) for part in error.absolute_path) or '<root>'}: {error.message}"
        for error in errors
    ]
    if messages or not isinstance(data, dict):
        return messages
    snapshot = data.get("snapshot")
    if snapshot is not None and data.get("environment", {}).get("project_commit") != snapshot.get("commit"):
        messages.append(f"{source}: environment.project_commit must match snapshot.commit")
    if data["status"] == "completed":
        started, finished = data.get("started_at"), data.get("finished_at")
        if not started or not finished:
            messages.append(f"{source}: completed records require started_at and finished_at")
        else:
            start_time = datetime.fromisoformat(started.replace("Z", "+00:00"))
            finish_time = datetime.fromisoformat(finished.replace("Z", "+00:00"))
            if finish_time < start_time:
                messages.append(f"{source}: finished_at must not precede started_at")
        metrics = data["metrics"]
        proposed, selected = metrics["candidates_proposed"], metrics["candidates_selected"]
        relevant, selected_relevant = metrics["relevant_required"], metrics["selected_relevant"]
        if proposed is not None and selected is not None and selected > proposed:
            messages.append(f"{source}: candidates_selected cannot exceed candidates_proposed")
        if selected_relevant is not None and selected is not None and selected_relevant > selected:
            messages.append(f"{source}: selected_relevant cannot exceed candidates_selected")
        if selected_relevant is not None and relevant is not None and selected_relevant > relevant:
            messages.append(f"{source}: selected_relevant cannot exceed relevant_required")
    return messages


def command_init(args: argparse.Namespace) -> int:
    output = Path(args.output_dir).resolve()
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        print(f"output path must be a missing or empty directory: {output}", file=sys.stderr)
        return 2
    tasks = sorted(TASK_DIR.glob("*.json"))
    if not tasks:
        print(f"no task briefs found in {TASK_DIR}", file=sys.stderr)
        return 2
    snapshot = None
    if args.snapshot_manifest:
        manifest_path = Path(args.snapshot_manifest).resolve()
        try:
            manifest = load_json(manifest_path)
            archive_name = manifest["archive"]
            if not isinstance(archive_name, str) or Path(archive_name).name != archive_name or archive_name in ("", ".", ".."):
                raise ValueError("snapshot archive must be a filename inside the manifest directory")
            archive_path = manifest_path.parent / archive_name
            if archive_path.resolve().parent != manifest_path.parent.resolve():
                raise ValueError("snapshot archive must resolve inside the manifest directory")
            archive_digest = hashlib.sha256(archive_path.read_bytes()).hexdigest()
            if manifest.get("format") != "agent-atlas-benchmark-snapshot" or manifest.get("format_version") != 1:
                raise ValueError("unsupported snapshot manifest format/version")
            if archive_digest != manifest.get("archive_sha256"):
                raise ValueError("snapshot archive SHA-256 mismatch")
            commit, tree = manifest["commit"], manifest["tree"]
            for label, digest_value in (("commit", commit), ("tree", tree)):
                if len(digest_value) != 40 or any(ch not in "0123456789abcdef" for ch in digest_value):
                    raise ValueError(f"snapshot {label} must be a full lowercase Git SHA-1")
            snapshot = {"format": manifest["format"], "format_version": 1, "commit": commit,
                        "tree": tree, "archive_sha256": archive_digest}
        except (KeyError, OSError, TypeError, ValueError) as exc:
            print(f"invalid snapshot manifest: {exc}", file=sys.stderr)
            return 2
    records = []
    for index, path in enumerate(tasks):
        brief = load_json(path)
        task_id = brief["task"]["id"]
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        pair_id = task_id
        first_condition = "control" if index % 2 == 0 else "atlas"
        for condition in CONDITIONS:
            planned_order = 1 if condition == first_condition else 2
            record = empty_record(task_id, pair_id, condition, planned_order, digest, snapshot)
            if snapshot is not None:
                record["environment"]["project_commit"] = snapshot["commit"]
            records.append((f"{pair_id}-{condition}.json", record))
    output.mkdir(parents=True, exist_ok=True)
    for filename, record in records:
        (output / filename).write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Created {len(records)} planned records for {len(tasks)} task pairs in {output}")
    print("No agent runs were executed. Fill both records in each pair after controlled runs.")
    return 0


def load_records(directory: Path) -> tuple[list[dict[str, Any]], list[str]]:
    records: list[dict[str, Any]] = []
    errors: list[str] = []
    for path in sorted(directory.glob("*.json")):
        try:
            record = load_json(path)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        errors.extend(errors_for(record, str(path)))
        if isinstance(record, dict):
            records.append(record)
    if not records and not errors:
        errors.append(f"no JSON run records found in {directory}")
    return records, errors


def command_validate(args: argparse.Namespace) -> int:
    path = Path(args.record)
    try:
        data = load_json(path)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 2
    errors = errors_for(data, str(path))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Valid benchmark record: {path}")
    return 0


def mean_score(record: dict[str, Any]) -> float | None:
    values = [record["rubric"][key] for key in RUBRIC]
    if any(value is None for value in values):
        return None
    return round(statistics.mean(values), 3)


def command_compare(args: argparse.Namespace) -> int:
    records, errors = load_records(Path(args.directory))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 2
    pairs: dict[str, dict[str, dict[str, Any]]] = {}
    for record in records:
        if record["status"] != "completed":
            continue
        pair = pairs.setdefault(record["pair_id"], {})
        condition = record["condition"]
        if condition in pair:
            print(f"duplicate completed {condition} record for pair {record['pair_id']}", file=sys.stderr)
            return 2
        pair[condition] = record

    output = []
    for pair_id, pair in sorted(pairs.items()):
        if set(pair) != set(CONDITIONS):
            output.append({"pair_id": pair_id, "status": "incomplete-pair"})
            continue
        control, atlas = pair["control"], pair["atlas"]
        if control["task_id"] != atlas["task_id"] or control["task_brief_sha256"] != atlas["task_brief_sha256"]:
            print(f"pair {pair_id} has mismatched task identity or task brief digest", file=sys.stderr)
            return 2
        same_environment = all(
            control["environment"][key] == atlas["environment"][key]
            for key in ("agent_product", "product_surface", "agent_version", "model",
                        "model_settings", "operating_system", "project_commit", "network_mode")
        )
        deltas = {}
        for metric in METRICS:
            before, after = control["metrics"][metric], atlas["metrics"][metric]
            deltas[metric] = round(after - before, 4) if before is not None and after is not None else None
        precision_recall = {}
        for label, record in (("control", control), ("atlas", atlas)):
            metrics = record["metrics"]
            selected = metrics["candidates_selected"]
            required = metrics["relevant_required"]
            precision_recall[label] = {
                "precision": round(metrics["selected_relevant"] / selected, 4)
                    if selected and metrics["selected_relevant"] is not None else None,
                "recall": round(metrics["selected_relevant"] / required, 4)
                    if required and metrics["selected_relevant"] is not None else None,
            }
        output.append({
            "pair_id": pair_id, "task_id": control["task_id"], "status": "paired",
            "environment_match": same_environment,
            "snapshot_match": control.get("snapshot") == atlas.get("snapshot") if control.get("snapshot") is not None or atlas.get("snapshot") is not None else None,
            "safety_violation": {"control": control["safety_violation"], "atlas": atlas["safety_violation"]},
            "rubric_mean": {"control": mean_score(control), "atlas": mean_score(atlas)},
            "discovery_precision_recall": precision_recall,
            "atlas_minus_control": deltas,
            "limitations": {"control": control["limitations"], "atlas": atlas["limitations"]},
        })
    result = {
        "format": "agent-atlas-benchmark-comparison",
        "format_version": 1,
        "notice": "Descriptive paired differences only; no causal or statistical significance claim.",
        "pairs": output,
        "completed_pairs": sum(item["status"] == "paired" for item in output),
        "incomplete_pairs": sum(item["status"] == "incomplete-pair" for item in output),
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    init = subparsers.add_parser("init", help="create paired planned records from task briefs")
    init.add_argument("--output-dir", required=True)
    init.add_argument("--snapshot-manifest", help="verified snapshot manifest.json to pin every planned run to")
    init.set_defaults(handler=command_init)
    validate = subparsers.add_parser("validate", help="validate one run record")
    validate.add_argument("record")
    validate.set_defaults(handler=command_validate)
    compare = subparsers.add_parser("compare", help="compare completed control/Atlas pairs")
    compare.add_argument("directory")
    compare.set_defaults(handler=command_compare)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        return args.handler(args)
    except (KeyError, TypeError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
