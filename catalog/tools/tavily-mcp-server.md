# Tavily MCP Server

> Tavily-maintained MCP server exposing web search, extraction, site mapping, and crawling tools to MCP clients.

- **ID:** `tavily-mcp-server`
- **Type:** integration
- **Category:** research / web-search / mcp
- **Capabilities:** `web-research`, `data-extraction`
- **Status:** researching
- **Upstream:** https://github.com/tavily-ai/tavily-mcp
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

Tavily-maintained MCP server exposing web search, extraction, site mapping, and crawling tools to MCP clients.

## When to use it

Use when a task needs web search plus extraction, mapping, or bounded crawling through Tavily's API.

## When not to use it

Do not add it if the active host already has suitable research tools or the task is fully local. Avoid placing API keys in URLs where client logs or configuration history may expose them; prefer supported OAuth or authorization headers.

## Compatibility

The upstream documents a remote MCP endpoint and client-specific setup, including Claude Code and Cursor. Confirm whether the active host supports the documented authentication flow.

MCP protocol compatibility does not guarantee every tool is available or appropriate in every host. Inspect the actual tool definitions and check the active platform's current documentation.

## Requirements and installation

See the [official upstream instructions](https://github.com/tavily-ai/tavily-mcp). Confirm current transport, authentication, endpoint, and supported client before adding the server.

## Security and privacy

Requires Tavily API access. The upstream documents API-key-in-URL and authorization-header/OAuth options; avoid URL-based secrets when a safer supported method exists. Review query data, remote endpoint identity, billing, and permissions.

Atlas has not performed an independent code/security review. Review tool schemas, requested scopes, endpoint identity, and data flows before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/tavily-ai/tavily-mcp)
- [Official installation documentation](https://github.com/tavily-ai/tavily-mcp)
