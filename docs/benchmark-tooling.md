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
