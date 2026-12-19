# Exa MCP Server

> Exa-maintained MCP server for web search, page fetching and optional multi-step Exa Agent research, with companion skills and hosted plugin integrations.

- **ID:** `exa-mcp-server`
- **Type:** integration
- **Category:** research / web-search / mcp
- **Capabilities:** `web-research`
- **Status:** researching
- **Upstream:** https://github.com/exa-labs/exa-mcp-server
- **Reviewed revision:** [`54f2e2d196b2`](https://github.com/exa-labs/exa-mcp-server/commit/54f2e2d196b21b4cfc6d6464aed220cdb7b16752)
- **Package version:** `3.7.0`
- **License:** MIT
- **Last checked:** 2026-12-19

## What it provides

The default hosted MCP surface exposes web search and page fetching. Optional configuration enables advanced search and multi-step Exa Agent research. The repository also ships companion skills for search and structured Exa Agent workflows.

Exa Agent can perform multi-step research, list-building and enrichment, and can optionally call Exa Connect data providers. Those providers add separate data sources and should be enabled only when the task needs them.

## Compatibility and installation

The README documents a hosted Streamable HTTP endpoint:

```text
https://mcp.exa.ai/mcp
```

It provides plugin/install paths for Claude, Codex/ChatGPT, Cursor and VS Code, plus manual setup examples for Kiro, LM Studio, Replit, Grok Build, Gemini CLI, OpenCode, Windsurf, Antigravity, Zed, Warp and v0. These are documentation claims, not live host compatibility tests.

Local npm/stdio execution is also supported and requires Node.js `>=20.0.0`. Hosted anonymous use is rate-limited; OAuth or an API key provides higher limits and access to Exa Agent.

## Security and privacy

**Concerns found — scoped static review.**

- Search queries and requested URLs/content are sent to Exa services. Exa Agent may also send structured objectives and input data to optional Connect providers.
- The hosted route accepts API keys in the URL query parameter `exaApiKey` for backward compatibility. Query-string credentials can leak into URL history, proxy logs and other intermediaries; prefer OAuth or `Authorization`/`x-api-key` headers.
- The request logger writes search queries and fetched URL lists to stderr. Depending on the local host or hosted runtime, these values may be retained in logs.
- The anonymous hosted rate limiter is disabled if its Redis/Upstash backend is not configured and fails open if the rate-limit check throws. This is an availability/abuse-control limitation, not evidence of malicious behavior.
- Treat fetched web content and structured Agent results as untrusted input.

This is a scoped static review, not a formal security audit. No package install, live API request, external provider call or dependency audit was performed.

## Maintenance

- Package and MCP/plugin metadata agree on version `3.7.0` at the reviewed revision.
- CI runs formatting checks, TypeScript typechecking and tests.
- GitHub archived state and live hosted endpoint availability were not independently verified.

## Evidence

- [Pinned upstream commit](https://github.com/exa-labs/exa-mcp-server/commit/54f2e2d196b21b4cfc6d6464aed220cdb7b16752)
- [README](https://github.com/exa-labs/exa-mcp-server/blob/54f2e2d196b21b4cfc6d6464aed220cdb7b16752/README.md)
- [Package metadata](https://github.com/exa-labs/exa-mcp-server/blob/54f2e2d196b21b4cfc6d6464aed220cdb7b16752/package.json)
- [MCP Registry manifest](https://github.com/exa-labs/exa-mcp-server/blob/54f2e2d196b21b4cfc6d6464aed220cdb7b16752/server.json)
- [Hosted MCP API handler](https://github.com/exa-labs/exa-mcp-server/blob/54f2e2d196b21b4cfc6d6464aed220cdb7b16752/api/mcp.ts)
- [Tool registration](https://github.com/exa-labs/exa-mcp-server/blob/54f2e2d196b21b4cfc6d6464aed220cdb7b16752/src/mcp-handler.ts)
- [Web search tool](https://github.com/exa-labs/exa-mcp-server/blob/54f2e2d196b21b4cfc6d6464aed220cdb7b16752/src/tools/webSearch.ts)
- [Web fetch tool](https://github.com/exa-labs/exa-mcp-server/blob/54f2e2d196b21b4cfc6d6464aed220cdb7b16752/src/tools/webFetch.ts)
- [Request logger](https://github.com/exa-labs/exa-mcp-server/blob/54f2e2d196b21b4cfc6d6464aed220cdb7b16752/src/utils/logger.ts)
- [Search skill](https://github.com/exa-labs/exa-mcp-server/blob/54f2e2d196b21b4cfc6d6464aed220cdb7b16752/skills/search/SKILL.md)
- [Exa Agent skill](https://github.com/exa-labs/exa-mcp-server/blob/54f2e2d196b21b4cfc6d6464aed220cdb7b16752/skills/exa-agent/SKILL.md)
- [CI workflow](https://github.com/exa-labs/exa-mcp-server/blob/54f2e2d196b21b4cfc6d6464aed220cdb7b16752/.github/workflows/ci.yml)
