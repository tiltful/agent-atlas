# Catalog

Catalog entries are grouped by their primary component type. Each item should have one canonical entry page and a stable registry ID.

## Types

- `skills` — reusable instructions and domain workflows
- `tools` — CLIs, APIs, MCP servers, and executable capabilities
- `agents` — agent runtimes, coding agents, and specialized workers
- `memory` — memory stores, knowledge systems, and retrieval layers
- `extensions` — plugins, hooks, commands, IDE extensions, and adapters
- `integrations` — connections between agents and external services

The machine-readable [registry](../registry/entries.json) is the source of truth for task-oriented capability mappings, compatibility, evidence, and security metadata. Component type and taxonomy category answer different questions from capability IDs: type describes what an item is, category organizes the ecosystem, and capability describes what outcome the item may help deliver.

Use the [entry template](_templates/entry.md). Do not add unreviewed names directly to recommendation profiles.
