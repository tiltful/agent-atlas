# Scripts

- `atlas.py` — read-only CLI for listing, searching, inspecting, and generating review-only plans from the catalog.
- `validate_registry.py` — validates both third-party catalog and host-native platform capability registries, their schemas, evidence URLs, and repository consistency.

See [the CLI guide](../docs/cli.md) for command examples and safety boundaries.

The CLI intentionally does not execute third-party installers. A real installer requires version pinning, dependency resolution, provenance checks, reversible changes, and explicit approval.
