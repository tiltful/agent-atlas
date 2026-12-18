# Exa MCP Server

> Exa-maintained MCP server connecting agents to Exa web search, content fetching, and multi-step research tools.

- **ID:** `exa-mcp-server`
- **Type:** integration
- **Category:** research / web-search / mcp
- **Capabilities:** `web-research`
- **Status:** researching
- **Upstream:** https://github.com/exa-labs/exa-mcp-server
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

Exa-maintained MCP server connecting agents to Exa web search, content fetching, and multi-step research tools.

## When to use it

Use for web search and content retrieval when Exa's search/retrieval capabilities add value beyond the host's built-in browser or search tools.

## When not to use it

Do not add it if a connected research provider already covers the task or if no external web access is needed. Avoid sending confidential source text in search queries.

## Compatibility

The upstream documents remote MCP and integrations for several agent clients, including Cursor, VS Code, Claude, and Codex/ChatGPT plugin surfaces. Re-check the current client list.

MCP protocol compatibility does not guarantee every tool is available or appropriate in every host. Inspect the actual tool definitions and check the active platform's current documentation.

## Requirements and installation

See the [official upstream instructions](https://github.com/exa-labs/exa-mcp-server). Confirm current transport, authentication, endpoint, and supported client before adding the server.

## Security and privacy

Queries and fetched content are processed by Exa's service. Review API key/OAuth requirements, data handling, rate limits, and the remote endpoint. Treat returned web content as untrusted.

Atlas has not performed an independent code/security review. Review tool schemas, requested scopes, endpoint identity, and data flows before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/exa-labs/exa-mcp-server)
- [Official installation documentation](https://github.com/exa-labs/exa-mcp-server)
