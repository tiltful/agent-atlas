# Firecrawl MCP Server

> Firecrawl-maintained MCP server for web search, page scraping, crawling, mapping, remote browser interaction, document parsing, multi-source research, monitoring and Alexandria data-provider tools.

- **ID:** `firecrawl-mcp-server`
- **Type:** integration
- **Category:** research / web-search / browser-automation / mcp
- **Capabilities:** `web-research`, `data-extraction`, `browser-automation`
- **Status:** researching
- **Upstream:** https://github.com/firecrawl/firecrawl-mcp-server
- **Reviewed revision:** [`ea0bad168a7f`](https://github.com/firecrawl/firecrawl-mcp-server/commit/ea0bad168a7f42a89092c698315457594ab30beb)
- **Package version:** `firecrawl-mcp@3.46.0`
- **License:** MIT
- **Last checked:** 2026-12-19

## What it provides

The server exposes MCP tools for search, scrape, map, crawl, live browser interaction, document parsing, multi-source research, monitoring, usage reporting and Alexandria provider discovery/execution. The available surface depends on deployment profile and credentials:

- The hosted keyless endpoint `https://mcp.firecrawl.dev/v2/mcp` exposes three rate-limited tools: scrape, search and parse.
- The hosted search-only endpoint `https://mcp.firecrawl.dev/v2/mcp-search` exposes a fixed twelve-tool research surface.
- The full authenticated profile registers 34 tools by default, including feedback tools; environment flags and local-keyless startup can reduce that count.

Do not assume the tool count or all features are available in every client or account.

## Compatibility and installation

The README documents MCP over stdio and Streamable HTTP, with setup examples for Claude Code, Cursor, Windsurf and VS Code. These are documented configuration paths, not runtime compatibility tests.

**Hosted remote MCP**

- Keyless limited endpoint: `https://mcp.firecrawl.dev/v2/mcp`.
- OAuth connection endpoint: `https://mcp.firecrawl.dev/v2/mcp-oauth`.
- API-key mode uses the regular MCP endpoint and an `Authorization: Bearer` secret/header configured in the client or secret manager.

**Local stdio**

```bash
FIRECRAWL_API_KEY=fc-YOUR_API_KEY npx -y firecrawl-mcp@3.46.0
```

The package requires Node.js `>=22.18.0`. Docker is also documented. Prefer an exact package version or image digest over mutable `latest` tags when reproducibility matters.

Never put an API key in the server URL or agent conversation. Configure it through the client's secret setting or a secret manager.

## Security and privacy

**Concerns found — scoped static review.**

- Local stdio mode runs a Node package on the host and defaults to local file access for `firecrawl_parse`; isolate the process and restrict the files available to it.
- Hosted mode requires a credential, enables safeMode and uses a two-phase upload flow for file parsing rather than reading the caller's local path.
- Hosted safeMode restricts selected scrape/crawl browser actions and removes crawl webhooks, but it is not a blanket read-only guarantee. `firecrawl_interact` remains available and can run Bash, Python or Node code in an isolated Firecrawl-hosted browser. Form submissions can affect target websites.
- The remote browser does not receive the end user's own browser cookies by default. Optional team-scoped saved browser profiles can reuse state from earlier sessions.
- `skipTlsVerification` remains an accepted scrape/parse option even in safeMode. Do not enable it for untrusted endpoints.
- Search, scraping, crawling, document parsing and remote interaction send requests or content to Firecrawl services and/or external sites. Operations may consume paid credits.

This is a pinned source/data-flow review, not a formal security audit. No package installation, live API call, browser execution or dependency audit was performed.

## Maintenance

- Package version at the reviewed revision: `3.46.0`.
- The changelog dates that release 2026-12-18; the inspected upstream commit is dated 2026-12-19.
- CI builds and tests the package. The publish workflow uses npm provenance and GitHub OIDC for publication to npm and the MCP Registry.
- GitHub archived state and dependency advisories were not independently verified.

## Evidence

- [Pinned upstream commit](https://github.com/firecrawl/firecrawl-mcp-server/commit/ea0bad168a7f42a89092c698315457594ab30beb)
- [README](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/README.md)
- [Package metadata](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/package.json)
- [License](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/LICENSE)
- [CLI entrypoint](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/index.ts)
- [Core MCP server and tool definitions](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/server.ts)
- [Hosted authentication](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/service/auth.ts)
- [Hosted tool guard](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/service/tool-guard.ts)
- [Dockerfile](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/Dockerfile)
- [CI workflow](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/.github/workflows/ci.yml)
