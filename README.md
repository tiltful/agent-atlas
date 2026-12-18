# Agent Atlas

> The universal knowledge base for AI agent capabilities.

**Discover. Compare. Verify. Integrate.**

Agent Atlas is a curated, source-backed catalog of skills, tools, MCP servers, plugins, agents, memory systems, hooks, workflows, and integrations for AI coding and general-purpose agents.

It is designed to answer two questions:

1. **What can this agent do, and what can it learn or connect to?**
2. **Given a repository and a task, which capabilities should be selected, configured, and installed?**

Agent Atlas is not another giant bundle of instructions. It is a discovery and compatibility layer that helps people and agents assemble a small, relevant, maintainable capability set.

## What belongs here?

| Catalog | What it covers |
| --- | --- |
| [Skills](catalog/skills/README.md) | Reusable instructions, procedures, domain expertise, and workflows |
| Tools & MCP | External capabilities, MCP servers, APIs, CLIs, and integrations |
| Agents | Coding agents, subagents, specialized and autonomous agents |
| Memory | Persistent memory, knowledge bases, Graph RAG, temporal graphs |
| Extensions | Plugins, hooks, commands, rules, IDE extensions, and adapters |
| Profiles | Curated capability sets for roles, stacks, and tasks |
| Adapters | Agent-specific installation and configuration formats |

## Design principles

- **Agent-agnostic first:** keep reusable knowledge separate from agent-specific packaging.
- **Source-backed:** every catalog entry points to its canonical upstream source.
- **Compatibility-aware:** distinguish native support, adapter-based support, and unsupported features.
- **Security-conscious:** review permissions, execution behavior, network access, and data handling before recommending installation.
- **Minimal by default:** recommend the smallest useful set, not every available extension.
- **Transparent status:** research leads are not presented as verified recommendations.
- **Respect upstream:** do not mirror third-party code or content unless its license explicitly permits it.

## Repository map

- `catalog/` — human-readable entries grouped by capability type
- `registry/` — machine-readable catalog and schemas
- `profiles/` — curated bundles for common roles and tasks
- `adapters/` — agent-specific format and installation guidance
- `docs/` — architecture, taxonomy, compatibility, security, and contribution policy
- `scripts/` — validation, indexing, and maintenance tooling

## Catalog status

Entries use explicit evidence states: `discovered`, `researching`, `verified`, `deprecated`, or `rejected`. A listing is not an endorsement. See [the catalog policy](docs/catalog-policy.md).

## Contributing

Start with [CONTRIBUTING.md](CONTRIBUTING.md), use the [entry template](catalog/_templates/entry.md), and validate registry records against [the JSON Schema](registry/schema.json).

## Scope

The catalog spans software engineering, frontend and design, security, DevOps, research, writing, data, browser automation, multimedia, 3D, business workflows, and other domains where agents can gain useful capabilities.

Agent Atlas aims to be broad, but it does not claim that every item works with every agent or that every upstream project has been security-audited.
