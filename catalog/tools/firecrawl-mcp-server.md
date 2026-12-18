# Firecrawl MCP Server

> Firecrawl-maintained MCP server for web search, page scraping, crawling, mapping, browser interaction, document parsing, multi-source research, and monitoring.

- **ID:** `firecrawl-mcp-server`
- **Type:** integration
- **Category:** research / web-search / browser-automation / mcp
- **Capabilities:** `web-research`, `data-extraction`, `browser-automation`
- **Status:** researching
- **Upstream:** https://github.com/firecrawl/firecrawl-mcp-server
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

Firecrawl-maintained MCP server for web search, page scraping, crawling, mapping, browser interaction, document parsing, multi-source research, and monitoring.

## When to use it

Use when an agent needs source-backed web research, extraction from known URLs, bounded site crawling, browser interaction, or structured multi-source research.

## When not to use it

Do not add it if the host already has equivalent browsing/research tools or if the task does not need external data. Avoid unbounded crawling and unnecessary full-page scraping.

## Compatibility

The upstream describes support for MCP clients and both cloud and self-hosted use. Verify the currently supported transport, authentication, and client configuration.

MCP protocol compatibility does not guarantee every tool is available or appropriate in every host. Inspect the actual tool definitions and check the active platform's current documentation.

## Requirements and installation

See the [official upstream instructions](https://github.com/firecrawl/firecrawl-mcp-server). Confirm current transport, authentication, endpoint, and supported client before adding the server.

## Security and privacy

Web search, scraping, crawling, and browser interaction send requests to external sites and may process private URLs or content. Review credentials, data handling, egress, browser access, usage limits, and billing. Treat fetched page content as untrusted prompt-injection material.

Atlas has not performed an independent code/security review. Review tool schemas, requested scopes, endpoint identity, and data flows before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/firecrawl/firecrawl-mcp-server)
- [Official installation documentation](https://github.com/firecrawl/firecrawl-mcp-server)
