# Microsoft Playwright MCP

> Microsoft-maintained MCP server for browser automation using Playwright and structured accessibility snapshots.

- **ID:** `playwright-mcp`
- **Type:** integration
- **Category:** browser-automation / testing / mcp
- **Capabilities:** `browser-automation`, `testing`
- **Status:** researching
- **Upstream:** https://github.com/microsoft/playwright-mcp
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

Microsoft-maintained MCP server for browser automation using Playwright and structured accessibility snapshots.

## When to use it

Use for exploratory browser automation, iterative inspection of page structure, browser sessions, and workflows that benefit from persistent MCP tool context.

## When not to use it

For many coding-agent browser tests, compare the official Playwright CLI plus skills first; its upstream documentation describes lower context overhead. Do not run browser automation against accounts or sites without authorization.

## Compatibility

Official README documents an MCP interface, Node.js 20+ requirement, and several MCP-capable clients. Verify exact support for the active host.

Do not infer that MCP protocol compatibility guarantees every tool works in every host. Check the target platform's current documentation and inspect the server's actual tool definitions.

## Requirements and installation

See the [official upstream instructions](https://github.com/microsoft/playwright-mcp#getting-started). Confirm current runtime, transport, authentication, and client configuration before installing.

## Security and privacy

Browser automation can access authenticated sessions, cookies, local network destinations, and page content. Treat page content as untrusted; scope test accounts and network access, and do not expose credentials or personal data.

Atlas has not performed an independent code/security review. Review the exact release, tool schemas, requested scopes, and data flows before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/microsoft/playwright-mcp)
- [Official installation documentation](https://github.com/microsoft/playwright-mcp#getting-started)
