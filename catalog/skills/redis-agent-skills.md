# Redis Agent Skills

> Redis-maintained Agent Skills for Redis application development and Redis Iris integrations, distributed as standalone skills or host-specific plugins.

- **ID:** `redis-agent-skills`
- **Type:** skill collection
- **Category:** backend / databases / software-engineering
- **Capabilities:** `database-engineering`, `backend-development`, `observability`
- **Status:** researching
- **Upstream:** https://github.com/redis/agent-skills
- **Reviewed revision:** [`74708dab4b3f`](https://github.com/redis/agent-skills/commit/74708dab4b3f81a9845803c3f642a4f7d443af69)
- **License:** MIT
- **Last checked:** 2026-12-19

## What it provides

The pinned README lists 14 skills spanning Redis data modeling, connections, Search/vector retrieval, semantic caching, clustering, security, observability, Redis documentation, and Redis Iris products for agent memory, playbooks, context gateways, intent routing and tracing.

The ordinary skills are mostly instructional. The Iris integrations go further: they guide the developer through provisioning hosted services, configuring credentials, wiring an agent's turn lifecycle and persisting memory or tool results.

## Compatibility and installation

The README documents several distinct distribution routes:

- **Agent Skills CLI:** `npx skills add redis/agent-skills`. This installs skill instructions, not the MCP server.
- **Claude Code:** a dedicated Redis development plugin.
- **Codex / ChatGPT:** a distributable plugin directory with Codex manifest and bundled skills; the README describes submitting the package through the OpenAI plugin portal.
- **Cursor:** a dedicated plugin manifest and `/add-plugin redis` route.
- **Redis Docs MCP:** the host-specific plugin packages include `https://redis.io/mcp`; the Agent Skills CLI route does not.

The manifests bundle a read-only documentation MCP endpoint alongside the skill files. These are documented packaging paths, not live compatibility tests or proof that a plugin is currently listed in every marketplace.

## Security and data handling

**Concerns found — scoped static review.**

- The core Redis skills are predominantly guidance, but the Iris product skills can provision hosted services and configure access to Redis databases and upstream MCP servers.
- Agent Memory explicitly says exclusion prompts are guidance, not a guarantee: conversation content still reaches the model provider, and direct `remember()` writes bypass exclusions. The documented default TTLs are 30 days for short-term and 365 days for long-term memory.
- The memory provisioning workflow writes a `service.yaml` and environment file. It warns agents not to print generated keys to stdout/transcripts and recommends dry-run plus explicit credential handoff.
- Context Gateway can forward MCP requests and credentials to upstream servers, cache tool results, and store large-result handles in Redis. Review upstream trust, key scopes, cache policy and retention before enabling it.
- The Redis Docs MCP endpoint is described as public, read-only and credential-free, but the agent's query text is sent to redis.io. The README documents disabling it if that conflicts with data policy.

No malicious behavior was established. This is a scoped static permission/data-flow review, not a full audit of all 14 skills, the Iris service implementation, dependencies or the hosted MCP server. No plugin, provisioning command or MCP request was executed.

## Licensing

The repository root and the Claude, Codex and Cursor plugin manifests declare MIT. This does not independently establish the licenses of dependencies or hosted third-party services.

## Maintenance and provenance

- Main HEAD inspected: `74708dab4b3f81a9845803c3f642a4f7d443af69` (2026-11-05).
- GitHub reports the repository is not archived.
- No published GitHub releases were returned on 2026-12-19.
- CI validates plugin manifests, synchronized skill copies, skill structure and evaluation baselines.

## Evidence

- [Pinned README](https://github.com/redis/agent-skills/blob/74708dab4b3f81a9845803c3f642a4f7d443af69/README.md)
- [Pinned Redis security skill](https://github.com/redis/agent-skills/blob/74708dab4b3f81a9845803c3f642a4f7d443af69/skills/redis-security/SKILL.md)
- [Pinned Redis Docs MCP skill](https://github.com/redis/agent-skills/blob/74708dab4b3f81a9845803c3f642a4f7d443af69/skills/redis-docs-mcp/SKILL.md)
- [Pinned Agent Memory skill](https://github.com/redis/agent-skills/blob/74708dab4b3f81a9845803c3f642a4f7d443af69/skills/add-agent-memory/SKILL.md)
- [Pinned Context Gateway skill](https://github.com/redis/agent-skills/blob/74708dab4b3f81a9845803c3f642a4f7d443af69/skills/add-context-gateway/SKILL.md)
- [Pinned Codex plugin manifest](https://github.com/redis/agent-skills/blob/74708dab4b3f81a9845803c3f642a4f7d443af69/plugins/redis-development/.codex-plugin/plugin.json)
- [Pinned MCP configuration](https://github.com/redis/agent-skills/blob/74708dab4b3f81a9845803c3f642a4f7d443af69/plugins/redis-development/.mcp.json)
- [Pinned LICENSE](https://github.com/redis/agent-skills/blob/74708dab4b3f81a9845803c3f642a4f7d443af69/LICENSE)

Last checked: 2026-12-19.
