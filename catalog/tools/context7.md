# Context7

> Upstash documentation retrieval service and MCP integration that supplies current, version-aware library/framework documentation and code examples to AI agents.

- **ID:** `context7`
- **Type:** integration
- **Category:** developer-tools / documentation / mcp
- **Capabilities:** `documentation-retrieval`
- **Status:** researching
- **Upstream:** https://github.com/upstash/context7
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

Upstash documentation retrieval service and MCP integration that supplies current, version-aware library/framework documentation and code examples to AI agents.

## When to use it

Use when implementing or debugging a specific library/framework and the agent needs current API documentation or version-specific examples rather than relying on model memory.

## When not to use it

Not a substitute for reading the project's pinned dependency version, official docs, changelog, or source code. Avoid adding it if an equivalent documentation connector is already available.

## Compatibility

The upstream project provides MCP and client integrations. Verify the currently supported remote/local setup, authentication requirements, and target client's MCP configuration.

Do not infer that MCP protocol compatibility guarantees every tool works in every host. Check the target platform's current documentation and inspect the server's actual tool definitions.

## Requirements and installation

See the [official upstream instructions](https://github.com/upstash/context7). Confirm current runtime, transport, authentication, and client configuration before installing.

## Security and privacy

Documentation queries are sent to the Context7 service. Review remote endpoint identity, API key handling, query content, rate limits, and any local package execution before enabling.

Atlas has not performed an independent code/security review. Review the exact release, tool schemas, requested scopes, and data flows before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/upstash/context7)
- [Official installation documentation](https://github.com/upstash/context7)
