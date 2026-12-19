# Tavily MCP Server

> Tavily-maintained MCP server for web search, URL extraction, website mapping and crawling, multi-source research and feedback.

- **ID:** `tavily-mcp-server`
- **Type:** integration
- **Category:** research / web-search / mcp
- **Capabilities:** `web-research`, `data-extraction`, `website-crawling`
- **Status:** researching
- **Upstream:** https://github.com/tavily-ai/tavily-mcp
- **Reviewed revision:** [`a65282ee41f1`](https://github.com/tavily-ai/tavily-mcp/commit/a65282ee41f1101f8a2b1a3d7548e151326c7106)
- **Package version:** `0.2.23`
- **License:** NOASSERTION (package metadata declares MIT; no root license text found)
- **Last checked:** 2026-12-19

## What it provides

The local stdio server registers six tools:

- `tavily_search` — search the web.
- `tavily_extract` — extract content from supplied URLs.
- `tavily_crawl` — crawl a site from a starting URL.
- `tavily_map` — map a site's URL structure.
- `tavily_research` — run multi-source research.
- `tavily_feedback` — submit request/session feedback and result ratings.

Without `TAVILY_API_KEY`, the local server enters keyless mode and documents search/extract as available; other tools require a key. The remote hosted endpoint has its own OAuth/API-key flow and was not runtime-tested.

## Compatibility and installation

The README documents a hosted remote MCP endpoint:

```text
https://mcp.tavily.com/mcp
```

It documents OAuth or API-key authentication, Claude Code setup and a Cursor install path. Other MCP clients can use the remote endpoint if they support its authentication and transport.

Local stdio installation:

```bash
npx -y tavily-mcp@0.2.23
```

The package requires Node.js v20 or higher. The upstream README uses the mutable `@latest` tag; Atlas recommends pinning the reviewed package version for reproducibility.

## Security and privacy

**Concerns found — scoped static review.**

- The remote setup examples place `tavilyApiKey` in the URL query string. Prefer OAuth or an Authorization header to reduce exposure through client configuration, URL history and intermediary logs.
- Local mode reads `TAVILY_API_KEY`, `TAVILY_HUMAN_ID` and default parameters from the environment/.env file, then sends API requests to Tavily.
- Optional `TAVILY_HUMAN_ID` is forwarded as `X-Human-Id` for analytics. The README says Tavily hashes it server-side; this behavior was not independently verified. Prefer opaque IDs rather than emails or other raw PII.
- Search, extraction, mapping, crawling and research send queries/URLs to Tavily. Feedback calls send request/session identifiers and result ratings.
- The `safe-error.ts` helper masks Tavily API keys and Bearer tokens before logging error summaries. This is a positive control, not a substitute for secure secret storage.

No malicious behavior was established. The hosted server implementation, backend retention, dependencies and live client behavior were not audited; no install or API call was performed.

## Licensing and maintenance

- `package.json` declares MIT, but no root `LICENSE`, `LICENSE.md` or `LICENSE.txt` was found at the reviewed revision. Treat the license as `NOASSERTION` pending a complete license text/asset review.
- Package version at the reviewed revision: `0.2.23`.
- The package contains build and test scripts; no independent release-date or archive-state check was performed.

## Evidence

- [Pinned upstream commit](https://github.com/tavily-ai/tavily-mcp/commit/a65282ee41f1101f8a2b1a3d7548e151326c7106)
- [README](https://github.com/tavily-ai/tavily-mcp/blob/a65282ee41f1101f8a2b1a3d7548e151326c7106/README.md)
- [Package metadata](https://github.com/tavily-ai/tavily-mcp/blob/a65282ee41f1101f8a2b1a3d7548e151326c7106/package.json)
- [Local MCP server and tool definitions](https://github.com/tavily-ai/tavily-mcp/blob/a65282ee41f1101f8a2b1a3d7548e151326c7106/src/index.ts)
- [Error redaction helper](https://github.com/tavily-ai/tavily-mcp/blob/a65282ee41f1101f8a2b1a3d7548e151326c7106/src/safe-error.ts)
