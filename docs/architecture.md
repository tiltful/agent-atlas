# Architecture

## Goals

Agent Atlas has four layers:

1. **Discovery layer** — human-readable catalog pages and searchable metadata.
2. **Knowledge layer** — normalized records describing capabilities, sources, compatibility, and evidence.
3. **Selection layer** — profiles and future tooling for matching capabilities to a project, agent, and task.
4. **Integration layer** — adapters and installation guidance for supported agents.

## Core distinction: capability vs. integration

A skill describes reusable instructions or expertise. A tool provides an executable capability. An MCP server exposes capabilities through the Model Context Protocol. An agent is an execution environment or autonomous worker. A plugin/extension packages functionality for a host. Memory systems preserve context or knowledge. Hooks and workflows connect lifecycle events and repeatable processes.

These concepts overlap in real projects. Each catalog record therefore has one primary type and may declare related types. Host-native features (skills discovery, hooks, permissions, SDKs, and product surfaces) are not third-party catalog entries; they are tracked independently in the platform capability registry.

## Portable consumption

The primary user journey does not require the CLI or a running Atlas service. Any AI agent can read the repository files directly:

1. Start at `ATLAS.md`.
2. Read `atlas.manifest.json` to locate authoritative data and policy.
3. Inspect the target project's own instructions and configuration.
4. Compare actual host capabilities with the platform registry.
5. Search catalog entries and verify candidates against current upstream sources.
6. Present a minimal plan and request approval before side effects.
7. Use the host's native tools to install and verify only approved items.

The detailed contract is [the agent-consumption protocol](agent-consumption-protocol.md).

## Source of truth

- `atlas.manifest.json` is the machine-readable repository map.
- `ATLAS.md` is the portable agent-facing entry point.
- Human-readable descriptions live in `catalog/`.
- Machine-readable metadata lives in `registry/`.
- JSON Schema defines the supported record shape.
- Profiles reference registry IDs; they do not duplicate catalog metadata.
- Agent-specific packaging belongs in `adapters/`.

## Selection pipeline (target design)

1. Inspect the target repository and identify stack, languages, tooling, architecture, constraints, and task.
2. Identify the target agent and its version/capabilities.
3. Convert the request into capability requirements.
4. Search the registry and rank candidates by relevance, compatibility, maintenance, evidence quality, security, and cost.
5. Resolve prerequisites and conflicts.
6. Present a proposed plan with reasons and risks.
7. Require explicit approval before installing or changing project configuration.
8. Install only selected items and verify the result.
9. Record the selected versions and configuration in a lockfile.

## Non-goals

- Automatically installing every catalog item.
- Claiming universal compatibility.
- Rehosting third-party projects without permission.
- Treating popularity or stars as proof of quality or safety.
- Replacing upstream documentation.
