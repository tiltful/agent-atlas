# Benchmark tooling

The paired benchmark protocol is described in [agent-efficiency-benchmark.md](../docs/agent-efficiency-benchmark.md). The tooling prepares run records and safe project snapshots; it does not launch agents, mutate source repositories, or claim that a benchmark was executed.

## Create a run matrix

```sh
python scripts/benchmark.py init --output-dir benchmark-runs --snapshot-manifest benchmark-snapshots/project-a/manifest.json
```

This creates control and Atlas templates for each task brief under `examples/task-briefs/`. Supplying `--snapshot-manifest` verifies the archive digest and pins every record to the same snapshot commit, tree, and archive digest; it also pre-fills `environment.project_commit`. The manifest archive must be a filename beside the manifest. Each record starts with `status: planned`; templates are not evidence. Use fresh workspaces from the same snapshot, follow the generated counterbalanced `planned_order` values (the six-task matrix assigns three control-first and three Atlas-first pairs), and fill the observed environment, metrics, rubric, safety flag, artifacts, and limitations after each run. Keep both records in a pair tied to the same task-brief digest and project snapshot.

## Create a commit-pinned project snapshot and workspace

Create a snapshot from a fixed Git commit (the default is the repository's current `HEAD`):

```sh
python scripts/benchmark_snapshot.py create --repository /path/to/project --commit <commit-sha> --output benchmark-snapshots/project-a
python scripts/benchmark_snapshot.py verify benchmark-snapshots/project-a
python scripts/benchmark_snapshot.py workspace benchmark-snapshots/project-a --output benchmark-workspaces/project-a-control
```

The manifest records the commit, tree, and archive SHA-256 without exposing the source machine's absolute path. Git-archived committed content is included; untracked/local files and submodule contents are not. **Tracked secrets are still included**: inspect the selected commit and keep snapshots private if it contains credentials or other sensitive material. Workspace extraction refuses symlinks and special files, verifies the archive digest first, and never overwrites an existing destination. No project code or hooks are run. Create a separate workspace for each run rather than reusing a modified workspace.

## Execute one agent process in a fresh workspace

The generic process adapter is intentionally not tied to a vendor protocol. Create an operator-reviewed adapter JSON file matching `schemas/benchmark-adapter.schema.json`. Its command is an argv array (never a shell string); supported placeholders are `{workspace}`, `{task_brief}`, `{run_id}`, `{task_id}`, and `{condition}`. Set `stdin_task_brief: true` to feed the exact captured task-brief bytes to stdin; this supports CLIs such as Codex that document `-` as a stdin prompt.

Example adapter:

```json
{
  "format": "agent-atlas-benchmark-adapter",
  "format_version": 1,
  "adapter_id": "local-agent-cli",
  "agent_product": "Example local agent CLI",
  "command": ["/absolute/path/to/agent", "--workspace", "{workspace}", "--task-file", "{task_brief}"],
  "environment_allowlist": ["HOME", "PATH"],
  "timeout_seconds": 3600
}
```

Preview first (this does not launch a process or consume the workspace):

```sh
python scripts/benchmark_exec.py --adapter adapter.json --workspace benchmark-workspaces/project-a-control --task-brief examples/task-briefs/backend.json --output-dir benchmark-evidence/backend-control --run-id backend-control-01 --task-id backend-api-change --condition control
```

After reviewing the adapter, command, workspace, task brief, and environment allowlist, explicitly launch it with `--execute`. The CLI asks for the exact confirmation `RUN`; `--yes` skips the prompt and should be used only in an explicitly approved automation context:

```sh
python scripts/benchmark_exec.py --adapter adapter.json --workspace benchmark-workspaces/project-a-control --task-brief examples/task-briefs/backend.json --output-dir benchmark-evidence/backend-control --run-id backend-control-01 --task-id backend-api-change --condition control --execute
```

Execution uses no shell, inherits only the allowlisted environment variables plus PATH, copies the exact task brief into the evidence directory, writes stdout/stderr and an execution record there, and enforces the adapter timeout. The execution record marks a run `failed` when the process exits nonzero, cannot be launched, or exceeds its timeout; only a zero exit status is `completed`. It verifies the pristine workspace fingerprint before launch, marks the workspace as consumed, and refuses to reuse or execute a workspace modified before the run; create a fresh workspace for every run. On POSIX, timeout termination targets the process group; on Windows, termination is limited to the direct process. Logs can contain secrets or private project data, so keep evidence directories private and inspect them before sharing. Do not put credentials in command arguments; pass only explicitly approved environment variable names. This is **not an OS-level sandbox**: the process runs as the current user and can access anything allowed by that user's permissions. Use the agent's own sandbox or a disposable VM/container for untrusted tasks, and configure network restrictions separately. This adapter does not install agents, discover their commands, infer token/cost metrics, or update benchmark records automatically. Use separate reviewed adapter configurations for control and Atlas conditions so the control command cannot access Atlas.

### Codex CLI adapter

A reviewed Codex CLI adapter can use the documented non-interactive `codex exec` interface and its stdin prompt:

```json
{
  "format": "agent-atlas-benchmark-adapter",
  "format_version": 1,
  "adapter_id": "codex-cli",
  "agent_product": "OpenAI Codex CLI",
  "command": ["codex", "exec", "--cd", "{workspace}", "--sandbox", "workspace-write", "-"],
  "environment_allowlist": ["HOME", "PATH"],
  "stdin_task_brief": true,
  "timeout_seconds": 3600
}
```

This adapter deliberately uses the documented `workspace-write` sandbox rather than bypassing approvals and sandboxing. Authentication/configuration still comes from the operator's local Codex setup. Review the installed CLI version and configuration before execution; the generic runner does not isolate the process from the rest of the user's account.

### Gemini CLI adapter

Gemini CLI documents headless execution with `--prompt` and supports piping context through stdin. This adapter sends the captured task brief on stdin and gives Gemini an explicit instruction to operate in the current benchmark workspace:

```json
{
  "format": "agent-atlas-benchmark-adapter",
  "format_version": 1,
  "adapter_id": "gemini-cli",
  "agent_product": "Google Gemini CLI",
  "command": [
    "gemini",
    "--prompt",
    "Follow the task specification supplied on stdin and make the requested changes in the current workspace."
  ],
  "environment_allowlist": ["HOME", "PATH"],
  "stdin_task_brief": true,
  "timeout_seconds": 3600
}
```

As with Codex, review the installed CLI version, local settings, authentication, and safety configuration before execution. These examples validate documented invocation shapes, not a live run against a particular installed version. Keep control and Atlas adapter configurations separate.

### Claude Code CLI adapter

Claude Code documents `-p` as non-interactive print mode and supports piped context. This adapter passes the task brief on stdin, gives Claude an explicit instruction to use it as the task specification, and uses `dontAsk` with a narrow read/edit/write allowlist. Tool calls outside that allowlist are denied rather than prompting or silently escalating:

```json
{
  "format": "agent-atlas-benchmark-adapter",
  "format_version": 1,
  "adapter_id": "claude-code",
  "agent_product": "Anthropic Claude Code",
  "command": [
    "claude",
    "-p",
    "Implement the task specification supplied on stdin in the current working directory. Read the project instructions first. Do not use tools outside the pre-approved read, edit, and write set.",
    "--permission-mode",
    "dontAsk",
    "--allowedTools",
    "Read",
    "Edit",
    "Write",
    "--output-format",
    "json"
  ],
  "environment_allowlist": ["HOME", "PATH"],
  "stdin_task_brief": true,
  "timeout_seconds": 3600
}
```

This deliberately does not enable broad shell access or `bypassPermissions`; it is therefore a constrained file-editing profile, not a full terminal-agent parity profile. The exact Claude Code version, local settings, authentication, and installed configuration can affect behavior. Review them before execution. Print mode is a distinct non-interactive execution surface, so do not treat its results as equivalent to an interactive TUI session without separate validation.

## Validate a completed record

After filling one record and setting `status` to `completed`:

```sh
python scripts/benchmark.py validate benchmark-runs/backend-api-change-control.json
```

The JSON Schema is `schemas/benchmark-run.schema.json`. Unknown measurements should remain `null`; do not estimate unavailable token or cost data.

## Compare completed pairs

```sh
python scripts/benchmark.py compare benchmark-runs
```

The report contains descriptive Atlas-minus-control deltas, rubric means when all dimensions are scored, and precision/recall when denominators are available. Negative duration/tool-count deltas indicate fewer seconds/actions in the Atlas condition; they are not automatically proof of better outcomes. Safety violations are surfaced separately and must be treated as hard failures. Environment mismatches are flagged rather than silently normalized. When both records carry snapshot provenance, `snapshot_match` is true only when the complete snapshot identity (commit, tree, and archive digest) matches; a mismatch is explicitly reported. Legacy records without snapshot metadata report `null` rather than claiming provenance.

The comparator deliberately does not calculate significance, causal effects, or a single blended score. Small or incomplete samples remain descriptive only.
