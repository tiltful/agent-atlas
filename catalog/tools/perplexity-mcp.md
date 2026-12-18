# Perplexity MCP Server

> Official MCP server for connecting agents to Perplexity's search and research APIs.

- **ID:** `perplexity-mcp`
- **Type:** integration
- **Category:** Research, data, and analytics / Web search and deep research
- **Capabilities:** `web-research`
- **Status:** researching
- **Upstream:** https://github.com/perplexityai/modelcontextprotocol
- **License:** NOASSERTION (verify upstream license)
- **Last checked:** 2026-12-18

## What it does

The official Perplexity API Platform MCP server exposes Perplexity capabilities to MCP-compatible clients. The upstream project describes access to real-time web search, reasoning, and research through the Agent API, Search API, and Context API.

This is an MCP integration, not merely a prompt skill. It depends on Perplexity API access and the server's currently supported API surface.

## When to use it

- Source-backed web research from an MCP-capable coding agent.
- Searching for current technical information while working in a repository.
- Research workflows that benefit from Perplexity's API models and search endpoints.

## When not to use it

- When the target agent cannot connect to MCP servers.
- When the user expects a free integration using an ordinary Perplexity consumer account; API authentication and billing requirements must be checked.
- When a native search tool already meets the task's needs and an additional service is unnecessary.

## Compatibility

| Agent | Level | Version / notes | Evidence |
| --- | --- | --- | --- |
| MCP-compatible clients | mcp | Confirm transport and configuration against current upstream docs | https://github.com/perplexityai/modelcontextprotocol |
| Specific coding agents | unknown | Per-agent setup not yet verified | https://github.com/perplexityai/modelcontextprotocol |

## Requirements and installation

Follow the official repository's current setup guide. Verify API credentials, supported transport, environment variable names, and billing before installation.

## Security and privacy

Requires handling API credentials. Store keys in the host's supported secret store or environment configuration; never commit them. Review outbound data sent to Perplexity and the service's current data-retention terms.

## Maintenance

- Latest release: Not checked
- Last meaningful update: Not checked
- Archived: unknown
- Known issues: API and transport requirements may change

## Evidence

- https://github.com/perplexityai/modelcontextprotocol
- https://docs.perplexity.ai/

## Related entries

- `agent-skills-specification`
- `firecrawl` (candidate; not yet cataloged)
