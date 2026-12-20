# Scripts

- `benchmark.py` — creates paired control/Atlas run templates from the task corpus, validates completed records, and reports descriptive paired deltas; it never launches agents or mutates projects.
- `benchmark_snapshot.py` — creates commit-pinned Git archives, verifies their SHA-256 integrity, and creates fresh isolated workspaces without executing project code. It includes tracked files only, refuses symlinks/special files during extraction, and never overwrites an existing destination.
- `benchmark_exec.py` — previews or explicitly launches an operator-configured agent CLI as an argv process (never through a shell) inside a fresh snapshot workspace. Execution requires explicit confirmation, consumes the workspace once, and records stdout/stderr plus execution metadata.
- `atlas.py` — optional read-only CLI for catalog discovery, review-only plans, task-to-team recommendations, and evidence-backed host adapter discovery. The `teams` command does not spawn agents; the `adapters` command does not generate or install files.
- `resolve.py` — project-aware capability gap analysis and explicit-selection metadata lockfiles. It does not install, execute, or configure third-party components.
- `check_sources.py` — checks unique upstream URLs with bounded HTTP reads, records redirects/status and a sample SHA-256 fingerprint, and can compare a prior report. It never changes catalog statuses.
- `check_github_metadata.py` — audits repository-level GitHub license, archived state, latest release, and push activity; reports review candidates without changing catalog records.
- `render_role.py` — renders a selected portable role as a review-only Claude Code, OpenCode V2, Gemini CLI, GitHub Copilot CLI, or Codex custom-agent definition. It requires explicit observed tool/action inventories where the host format supports an allowlist, rejects unsupported grants (including tool allowlists for Codex, whose custom agents inherit parent permissions), refuses output overwrites, and never installs or activates the result.
- `validate_registry.py` — validates the catalog, task capability vocabulary, host-native platform capabilities, portable agent roles, task-team patterns, schemas, cross-registry references, and repository consistency.

See the [CLI guide](../docs/cli.md), [resolver guide](../docs/resolver.md), and [evidence model](../docs/evidence-and-verification.md).

All tooling is advisory and read-only with respect to third-party components. The metadata lockfile snapshots Atlas records; it is not a package-manager lockfile and does not pin or install upstream artifacts. A real installer requires immutable artifact pinning, dependency resolution, provenance checks, reversible changes, and explicit approval.

The resolver input/output contracts live in [schemas/](../schemas/). The source-check report contract is [schemas/source-check-report.schema.json](../schemas/source-check-report.schema.json); see [the source-check guide](../docs/source-checks.md). The GitHub metadata report contract is [schemas/github-metadata-report.schema.json](../schemas/github-metadata-report.schema.json); see [the metadata audit guide](../docs/github-metadata-audit.md). The test suite validates the example inventory and generated resolution, metadata-lock, and freshness documents against these JSON Schemas.
