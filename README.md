# Agent Atlas

[![Validate](https://github.com/tiltful/agent-atlas/actions/workflows/validate.yml/badge.svg)](https://github.com/tiltful/agent-atlas/actions/workflows/validate.yml)

> The universal knowledge base for AI agent capabilities.

**Discover. Compare. Verify. Integrate.**

Agent Atlas is a curated, source-backed catalog of skills, tools, MCP servers, plugins, agents, memory systems, hooks, workflows, and integrations for AI coding and general-purpose agents.

It is designed to answer two questions:

1. **What can this agent do, and what can it learn or connect to?**
2. **Given a repository and a task, which capabilities should be selected, configured, and installed?**

Agent Atlas is not another giant bundle of instructions. It is a discovery and compatibility layer that helps people and agents assemble a small, relevant, maintainable capability set.

## Using Agent Atlas with any AI agent

Give the agent this repository (clone it, attach it, or provide its files) and ask it to assess the current project and task. It should start with [`ATLAS.md`](ATLAS.md), then follow the [consumption protocol](docs/agent-consumption-protocol.md).

**Suggested request:**

> Inspect this project and your current agent environment using Agent Atlas. Identify capabilities that are genuinely missing for my task, compare them with what is already available, verify candidates against current upstream documentation, and propose the smallest useful set. Do not install anything or change configuration until you show me the exact plan, permissions, data exposure, and rollback steps and I approve.

Atlas is a portable knowledge base, not a required runtime or installer. The executing AI agent performs environment inspection and, after approval, uses the installation mechanisms available in its own host.

## Project status

Atlas is a portable knowledge base and decision protocol; it does not require a dedicated service or installer. An AI agent can use its own host tools to perform approved integrations. The bundled CLI is optional and read-only: it searches the catalog and generates review plans, but does not install third-party code or modify agent configuration. See the [roadmap](docs/roadmap.md) for remaining work.

## Start here

| Need | Start with |
| --- | --- |
| Find and install cross-agent skills | [Skills CLI](catalog/tools/skills-cli.md) |
| Browse broad coding-agent plugin collections | [wshobson/agents](catalog/skills/wshobson-agent-plugins.md) |
| Supabase projects, Auth, migrations, and Postgres/RLS | [Supabase Agent Skills](catalog/skills/supabase-agent-skills.md) |
| Expo and React Native application development | [Expo Skills](catalog/skills/expo-skills.md) |
| React/Next.js performance and web design reviews | [Vercel Agent Skills](catalog/skills/vercel-agent-skills.md) |
| Redis data modeling, search, caching, and security | [Redis Agent Skills](catalog/skills/redis-agent-skills.md) |
| Sentry engineering review and PR workflows | [Sentry Skills](catalog/skills/sentry-skills.md) |
| Azure SDK and Microsoft AI Foundry development | [Microsoft Agent Skills](catalog/skills/microsoft-agent-skills.md) |
| Hugging Face models, datasets, and ML workflows | [Hugging Face Skills](catalog/skills/huggingface-skills.md) |
| Authorized security code audits and smart-contract reviews | [Trail of Bits Skills](catalog/skills/trail-of-bits-skills.md) |
| AWS infrastructure, deployment, and service operations | [Agent Toolkit for AWS](catalog/tools/aws-agent-toolkit.md) |
| Cloudflare Workers, Agents SDK, and Durable Objects | [Cloudflare Skills](catalog/skills/cloudflare-agent-skills.md) |
| Research competitors, customer reviews, feature gaps, and growth ideas | [Marketing Skills](catalog/skills/marketingskills.md) |
| Product discovery, strategy, prioritization, and PRDs | [PM Skills Marketplace](catalog/skills/pm-skills-marketplace.md) |
| Make a difficult product decision | [Mind the Product skills](catalog/skills/mindtheproduct-skills.md) |
| Create videos with an agentic media pipeline | [OpenMontage](catalog/tools/openmontage.md) |
| Connect GitHub repositories, issues, PRs, and Actions | [GitHub MCP Server](catalog/tools/github-mcp-server.md) |
| Search, scrape, and crawl the web | [Firecrawl MCP Server](catalog/tools/firecrawl-mcp-server.md) |
| Search and retrieve web content with Exa | [Exa MCP Server](catalog/tools/exa-mcp-server.md) |
| Search, extract, map, and crawl with Tavily | [Tavily MCP Server](catalog/tools/tavily-mcp-server.md) |
| Retrieve current library documentation | [Context7](catalog/tools/context7.md) |
| Automate browser tests and UI checks | [Playwright CLI](catalog/tools/playwright-cli.md) |
| Inspect browser sessions through MCP | [Playwright MCP](catalog/tools/playwright-mcp.md) |
| Investigate Sentry errors and traces | [Sentry MCP](catalog/tools/sentry-mcp.md) |
| Find MCP servers from the primary registry | [Official MCP Registry](catalog/tools/official-mcp-registry.md) |
| Threat-model a repository and review web security | [Tech Leads Club skills](catalog/skills/tech-leads-agent-skills.md) |
| Follow a repeatable product opportunity research process | [Product opportunity research workflow](docs/product-opportunity-research.md) |
| Build distinctive interfaces | [Frontend Design](catalog/skills/frontend-design.md) |
| Explore design systems, palettes, and UI styles | [UI UX Pro Max](catalog/skills/ui-ux-pro-max.md) |
| Persistent and graph-based agent memory | [Memory catalog](catalog/memory/README.md) |
| Compare agent-native capabilities | [Agent capability matrix](docs/agent-capability-matrix.md) |

## What belongs here?

| Catalog | What it covers |
| --- | --- |
| [Skills](catalog/skills/README.md) | Reusable instructions, procedures, domain expertise, and workflows |
| [Tools & MCP](catalog/tools/README.md) | External capabilities, APIs, CLIs, registries, and integrations |
| [Agents](catalog/agents/README.md) | Coding agents and their native extension surfaces |
| [Platform capabilities](platforms/README.md) | Native features and integration surfaces per agent platform |
| [Memory](catalog/memory/README.md) | Persistent memory, knowledge bases, Graph RAG, temporal graphs |
| [Profiles](profiles/README.md) | Curated bundles for common roles, stacks, and tasks |
| [Adapters](adapters/README.md) | Agent-specific installation and configuration guidance |

## Contributing and security

- [Contribution guide](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Agent instructions](AGENTS.md)
- [Cross-agent portability acceptance tests](docs/agent-acceptance-tests.md)

## Design principles

- **Agent-agnostic first:** keep reusable knowledge separate from agent-specific packaging.
- **Source-backed:** every catalog entry points to its canonical upstream source.
- **Compatibility-aware:** distinguish native support, adapter-based support, and unsupported features.
- **Security-conscious:** review permissions, execution behavior, network access, and data handling before recommending installation.
- **Minimal by default:** recommend the smallest useful set, not every available extension.
- **Transparent status:** research leads are not presented as verified recommendations.
- **Respect upstream:** do not mirror third-party projects or content unless their licenses explicitly permit it.

## Repository map

- `catalog/` — human-readable entries grouped by capability type
- `registry/` — machine-readable catalog and JSON Schema
- `platforms/` — machine-readable native capability matrix and JSON Schema
- `profiles/` — curated bundles for common roles and tasks
- `adapters/` — agent-specific installation and configuration guidance
- `ATLAS.md` and `atlas.manifest.json` — portable agent entry point and machine-readable map
- `docs/` — architecture, taxonomy, compatibility, security, and agent-consumption protocol
- `scripts/` — validation, indexing, and maintenance tooling

## Catalog status

The catalog registry currently contains **42 entries** (1 verified, 41 researching). Platform capabilities for **6 agent platforms** are tracked separately in `platforms/capabilities.json`. Catalog entries use explicit evidence states: `discovered`, `researching`, `verified`, `deprecated`, or `rejected`. A listing is not an endorsement. See [the catalog policy](docs/catalog-policy.md).

## CLI

The CLI is optional maintenance/discovery tooling. An AI agent can use the repository directly without installing it. Use the read-only CLI to search the catalog, inspect entries, and generate an explicit review plan. It does not install or execute third-party code. See [the CLI guide](docs/cli.md).

```bash
python scripts/atlas.py search "threat modeling"
python scripts/atlas.py recommend --agent claude-code --task "threat modeling web security" --include-researching
python scripts/atlas.py show cloudflare-agent-skills
```

## Validation

Install the development dependency and validate the registry:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_registry.py
```

GitHub Actions runs the same checks on pushes and pull requests. Structural validation does not replace upstream verification, runtime tests, or a scoped security review.

## Licensing

- Code: [MIT License](LICENSE).
- Original documentation and original curated metadata: [CC BY 4.0](LICENSE-DATA.md).
- Third-party projects, trademarks, assets, and copied material remain subject to their own upstream terms. See [catalog policy](docs/catalog-policy.md).

## Contributing

Start with [CONTRIBUTING.md](CONTRIBUTING.md), use the [entry template](catalog/_templates/entry.md), and validate registry records against [the JSON Schema](registry/schema.json).

## Scope

The catalog spans software engineering, frontend and design, security, DevOps, research, writing, data, browser automation, multimedia, 3D, product management, marketing, business workflows, and other domains where agents can gain useful capabilities.

Agent Atlas aims to be broad, but it does not claim that every item works with every agent or that every upstream project has been security-audited.
