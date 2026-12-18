# Graphiti

> An open-source framework for building and querying temporal context graphs for AI agents.

- **ID:** `graphiti`
- **Type:** memory
- **Category:** Memory and knowledge systems / Temporal knowledge graphs
- **Capabilities:** `agent-memory`, `knowledge-graphs`
- **Status:** researching
- **Upstream:** https://github.com/getzep/graphiti
- **License:** NOASSERTION (verify upstream license)
- **Last checked:** 2026-12-18

## What it does

Graphiti builds and queries evolving context graphs. Unlike a static document index, it models entities and relationships over time, supports incremental updates, and preserves temporal information and provenance. It can be used as a foundation for agent memory and context retrieval.

Graphiti is a framework/library, not a ready-made memory plugin for every coding agent. An agent integration may require an MCP server, API layer, or custom application code.

## When to use it

- Applications that need durable, structured memory across interactions.
- Tracking changing facts and relationships over time.
- Combining semantic, keyword, and graph-based retrieval.
- Building domain-specific or multi-agent knowledge systems.

## When not to use it

- A small coding project that only needs a concise `AGENTS.md` or project notes.
- A workflow where a simple vector store or file-based memory is sufficient.
- When the team cannot operate the required graph database and supporting services.

## Compatibility

| Agent | Level | Version / notes | Evidence |
| --- | --- | --- | --- |
| Custom applications | manual | Python framework; integrate through its APIs | https://github.com/getzep/graphiti |
| MCP-capable agents | unknown | Verify a maintained MCP bridge separately | https://github.com/getzep/graphiti |
| Coding agents | unknown | No direct native plugin claim | https://github.com/getzep/graphiti |

## Requirements and installation

Consult upstream documentation for supported Python versions, graph database backends, and setup. Do not assume a one-command agent installation.

## Security and privacy

Graph memory may retain sensitive user, project, or organizational facts. Define retention, deletion, access controls, tenant isolation, and provenance policies before storing production data. Review database credentials and network exposure.

## Maintenance

- Latest release: Not checked
- Last meaningful update: Not checked
- Archived: unknown
- Known issues: Operational requirements depend on the selected backend and deployment

## Evidence

- https://github.com/getzep/graphiti
- https://arxiv.org/abs/2501.13956

## Related entries

- `claude-mem`
- `agent-skills-specification`
