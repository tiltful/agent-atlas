# Benchmark tooling

The paired benchmark protocol is described in [agent-efficiency-benchmark.md](../docs/agent-efficiency-benchmark.md). This tooling creates and compares run records; it does not launch agents, reset projects, or claim that a benchmark was executed.

## Create a run matrix

```sh
python scripts/benchmark.py init --output-dir benchmark-runs
```

This creates control and Atlas templates for each task brief under `examples/task-briefs/`. Each record starts with `status: planned`; templates are not evidence. Use fresh sessions and identical project snapshots, follow the generated counterbalanced `planned_order` values (the six-task matrix assigns three control-first and three Atlas-first pairs), and fill the observed environment, metrics, rubric, safety flag, artifacts, and limitations after each run. Keep both records in a pair tied to the same task-brief digest and project commit.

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

The report contains descriptive Atlas-minus-control deltas, rubric means when all dimensions are scored, and precision/recall when denominators are available. Negative duration/tool-count deltas indicate fewer seconds/actions in the Atlas condition; they are not automatically proof of better outcomes. Safety violations are surfaced separately and must be treated as hard failures. Environment mismatches are flagged rather than silently normalized.

The comparator deliberately does not calculate significance, causal effects, or a single blended score. Small or incomplete samples remain descriptive only.
