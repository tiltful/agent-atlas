#!/usr/bin/env python3
"""Run one explicitly approved agent command in a fresh benchmark workspace.

This is a generic process adapter, not a universal agent protocol. The operator
supplies an exact argv adapter for the chosen agent CLI. No shell is used.
"""
from __future__ import annotations

import argparse
from contextlib import nullcontext
import hashlib
import json
import os
import re
import signal
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "benchmark-adapter.schema.json"
PROVENANCE_NAME = ".atlas-benchmark-provenance.json"
CONSUMED_NAME = ".atlas-benchmark-execution-started.json"
PLACEHOLDERS = {"workspace", "task_brief", "run_id", "task_id", "condition"}
PLACEHOLDER_RE = re.compile(r"\{([^{}]+)\}")


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc


def load_adapter(path: Path) -> tuple[dict[str, Any], str]:
    adapter = read_json(path)
    schema = read_json(SCHEMA_PATH)
    errors = sorted(Draft202012Validator(schema).iter_errors(adapter), key=lambda item: list(item.absolute_path))
    if errors:
        raise ValueError("invalid adapter: " + "; ".join(error.message for error in errors))
    return adapter, digest(path.read_bytes())


def build_command(adapter: dict[str, Any], values: dict[str, str]) -> list[str]:
    command = []
    for token in adapter["command"]:
        unknown = set(PLACEHOLDER_RE.findall(token)) - PLACEHOLDERS
        if unknown:
            raise ValueError(f"unsupported command placeholder(s): {', '.join(sorted(unknown))}")
        for key, value in values.items():
            token = token.replace("{" + key + "}", value)
        command.append(token)
    if not command[0].strip():
        raise ValueError("adapter command executable must not be empty")
    return command



def workspace_digest(root: Path) -> str:
    hasher = hashlib.sha256()
    excluded = {PROVENANCE_NAME, CONSUMED_NAME}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"workspace contains an unexpected symlink: {path}")
        if path.is_dir():
            continue
        if not path.is_file():
            raise ValueError(f"workspace contains an unsupported file: {path}")
        relative = path.relative_to(root).as_posix()
        if relative in excluded:
            continue
        entries = (
            relative.encode("utf-8"),
            f"{path.stat().st_mode & 0o777:o}".encode("ascii"),
            path.read_bytes(),
        )
        for entry in entries:
            hasher.update(len(entry).to_bytes(8, "big"))
            hasher.update(entry)
    return hasher.hexdigest()

def validate_workspace(workspace: Path) -> dict[str, Any]:
    if not workspace.is_dir():
        raise ValueError(f"workspace does not exist: {workspace}")
    marker = workspace / PROVENANCE_NAME
    if marker.is_symlink() or not marker.is_file():
        raise ValueError("workspace has no safe Atlas snapshot provenance; create it with benchmark_snapshot.py")
    provenance = read_json(marker)
    if not isinstance(provenance, dict):
        raise ValueError("workspace provenance must be a JSON object")
    if not re.fullmatch(r"[0-9a-f]{40}", str(provenance.get("snapshot_commit", ""))):
        raise ValueError("workspace provenance has an invalid snapshot commit")
    if not re.fullmatch(r"[0-9a-f]{40}", str(provenance.get("snapshot_tree", ""))):
        raise ValueError("workspace provenance has an invalid snapshot tree")
    if not re.fullmatch(r"[0-9a-f]{64}", str(provenance.get("snapshot_archive_sha256", ""))):
        raise ValueError("workspace provenance has an invalid archive digest")
    expected_workspace_digest = provenance.get("workspace_sha256")
    if not re.fullmatch(r"[0-9a-f]{64}", str(expected_workspace_digest or "")):
        raise ValueError("workspace provenance has an invalid workspace digest")
    if workspace_digest(workspace) != expected_workspace_digest:
        raise ValueError("workspace content differs from its pristine snapshot; create a fresh workspace")
    if (workspace / CONSUMED_NAME).exists():
        raise ValueError("workspace has already been used for an execution; create a fresh workspace")
    return provenance


def selected_environment(names: list[str]) -> dict[str, str]:
    allowed = set(names)
    if os.name == "nt":
        allowed_lower = {name.lower() for name in allowed}
        safe_system = {"path", "systemroot", "windir", "comspec", "pathext", "temp", "tmp"}
        return {key: value for key, value in os.environ.items()
                if key.lower() in allowed_lower or key.lower() in safe_system}
    allowed.add("PATH")
    return {key: value for key, value in os.environ.items() if key in allowed}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adapter", required=True, help="operator-authored JSON argv adapter")
    parser.add_argument("--workspace", required=True, help="fresh workspace from benchmark_snapshot.py")
    parser.add_argument("--task-brief", required=True, help="task brief file passed to the agent")
    parser.add_argument("--output-dir", required=True, help="new directory for execution logs and metadata")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--task-id", required=True)
    parser.add_argument("--condition", choices=("control", "atlas"), required=True)
    parser.add_argument("--execute", action="store_true", help="actually launch the configured process")
    parser.add_argument("--yes", action="store_true", help="confirm execution non-interactively")
    args = parser.parse_args()

    try:
        if args.yes and not args.execute:
            raise ValueError("--yes requires --execute")
        adapter_path = Path(args.adapter).resolve()
        workspace = Path(args.workspace).resolve()
        task_brief = Path(args.task_brief).resolve()
        output = Path(args.output_dir).resolve()
        if not task_brief.is_file():
            raise ValueError(f"task brief does not exist: {task_brief}")
        if task_brief == workspace or workspace in task_brief.parents:
            raise ValueError("task brief must be outside the mutable benchmark workspace")
        if output == workspace or workspace in output.parents:
            raise ValueError("execution evidence must be stored outside the mutable benchmark workspace")
        if output.exists():
            raise ValueError(f"output directory already exists; refusing overwrite: {output}")
        provenance = validate_workspace(workspace)
        adapter, adapter_sha256 = load_adapter(adapter_path)
        task_brief_bytes = task_brief.read_bytes()
        task_brief_sha256 = digest(task_brief_bytes)
        captured_task_brief = output / "task-brief.json"
        values = {
            "workspace": str(workspace),
            "task_brief": str(captured_task_brief),
            "run_id": args.run_id,
            "task_id": args.task_id,
            "condition": args.condition,
        }
        command = build_command(adapter, values)
        plan = {
            "adapter_id": adapter["adapter_id"],
            "adapter_sha256": adapter_sha256,
            "agent_product": adapter["agent_product"],
            "condition": args.condition,
            "workspace": str(workspace),
            "snapshot_commit": provenance["snapshot_commit"],
            "task_brief_sha256": task_brief_sha256,
            "task_brief_copy": "task-brief.json",
            "command_executable": Path(command[0]).name,
            "argument_count": len(command) - 1,
            "command_sha256": digest(json.dumps(command, ensure_ascii=False).encode("utf-8")),
            "timeout_seconds": adapter["timeout_seconds"],
            "stdin_task_brief": adapter.get("stdin_task_brief", False),
            "environment_variable_names": sorted(adapter["environment_allowlist"]),
            "execution": "not-started",
        }
        if not args.execute:
            print(json.dumps(plan, indent=2, ensure_ascii=False))
            print("Preview only. Add --execute and confirm the prompt to launch the agent.", file=sys.stderr)
            return 0
        if not args.yes:
            print("This will run the configured agent process in the workspace. It may modify workspace files and use inherited credentials.")
            print("Logs may contain sensitive content. The workspace will be marked consumed and cannot be reused.")
            answer = input("Type RUN to continue: ")
            if answer != "RUN":
                print("Execution cancelled.")
                return 0

        output.parent.mkdir(parents=True, exist_ok=True)
        workspace_marker = workspace / CONSUMED_NAME
        with workspace_marker.open("x", encoding="utf-8") as marker_file:
            marker_file.write(json.dumps({"run_id": args.run_id, "started_at": now()}, indent=2) + "\n")
        output.mkdir()
        captured_task_brief.write_bytes(task_brief_bytes)
        started_at = now()
        timed_out = False
        return_code = None
        launch_error = None
        env = selected_environment(adapter["environment_allowlist"])
        creationflags = subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0
        stdin_context = captured_task_brief.open("rb") if adapter.get("stdin_task_brief", False) else nullcontext(None)
        with (output / "stdout.log").open("wb") as stdout_file, (output / "stderr.log").open("wb") as stderr_file, stdin_context as stdin_file:
            try:
                process = subprocess.Popen(
                    command, cwd=workspace, env=env, stdin=stdin_file,
                    stdout=stdout_file, stderr=stderr_file, shell=False,
                    start_new_session=(os.name != "nt"), creationflags=creationflags,
                )
                try:
                    return_code = process.wait(timeout=adapter["timeout_seconds"])
                except subprocess.TimeoutExpired:
                    timed_out = True
                    if os.name == "nt":
                        process.kill()
                    else:
                        try:
                            os.killpg(process.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                    process.wait()
            except OSError as exc:
                launch_error = str(exc)
        finished_at = now()
        result = {
            **plan,
            "execution": "completed" if not timed_out and launch_error is None and return_code == 0 else "failed",
            "started_at": started_at,
            "finished_at": finished_at,
            "return_code": return_code,
            "timed_out": timed_out,
            "launch_error": launch_error,
            "stdout": "stdout.log",
            "stderr": "stderr.log",
        }
        (output / "execution.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 1 if timed_out or launch_error is not None or return_code != 0 else 0
    except (KeyError, OSError, TypeError, ValueError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
