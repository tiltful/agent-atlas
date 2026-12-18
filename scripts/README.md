# Scripts

- `atlas.py` — optional read-only CLI for catalog discovery, review-only plans, task-to-team recommendations, and evidence-backed host adapter discovery. The `teams` command does not spawn agents; the `adapters` command does not generate or install files.
- `resolve.py` — project-aware capability gap analysis and explicit-selection metadata lockfiles. It does not install, execute, or configure third-party components.
- `validate_registry.py` — validates the catalog, task capability vocabulary, host-native platform capabilities, portable agent roles, task-team patterns, schemas, cross-registry references, and repository consistency.

See the [CLI guide](../docs/cli.md), [resolver guide](../docs/resolver.md), and [evidence model](../docs/evidence-and-verification.md).

All tooling is advisory and read-only with respect to third-party components. The metadata lockfile snapshots Atlas records; it is not a package-manager lockfile and does not pin or install upstream artifacts. A real installer requires immutable artifact pinning, dependency resolution, provenance checks, reversible changes, and explicit approval.

The resolver input/output contracts live in [schemas/](../schemas/). The test suite validates the example inventory and generated resolution, metadata-lock, and freshness documents against these JSON Schemas.
