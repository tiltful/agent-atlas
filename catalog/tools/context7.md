# Context7

> Upstash's documentation retrieval service and MCP integration, providing current library/framework documentation and code examples to AI agents.

- **ID:** `context7`
- **Type:** integration
- **Category:** developer-tools / documentation / mcp
- **Capabilities:** `documentation-retrieval`
- **Status:** researching
- **Upstream:** https://github.com/upstash/context7
- **License:** MIT (MCP package)
- **Latest published release:** `@upstash/context7-mcp` 4.9.14 (2026-12-17)
- **Last meaningful update:** 2026-12-17
- **Last checked:** 2026-12-18

## What it does

Context7 resolves a library/project to a Context7 identifier and retrieves version-aware documentation and examples through MCP tools such as `resolve-library-id` and `query-docs`. Official setup supports hosted HTTP connections and a local Node.js MCP server.

The MCP server repository is public, but the API backend, parsing engine, and crawling engine are not part of the published open-source MCP package.

## When to use it

- Looking up current, version-specific framework or library APIs while implementing or debugging a project.
- Retrieving documentation and examples without relying solely on model training data.
- Giving an MCP-capable agent a focused documentation retrieval tool.

## When not to use it

- When the project's pinned dependency version or upstream changelog is unknown and the query is not scoped to the correct version.
- When the same capability is already available through a trusted native documentation connector.
- When the task requires private source ingestion without confirming the account plan, policy, and data handling.

## Compatibility

Official setup paths are documented for Claude Code, Codex, Cursor, VS Code, ChatGPT, and Devin Desktop. The hosted remote endpoint is `https://mcp.context7.com/mcp`; a local package can run over stdio with Node.js >=20.18.1.

| Host | Level | Evidence |
| --- | --- | --- |
| Claude Code | Adapter | Official plugin installation and OAuth/API-key setup |
| Codex | Adapter | Official Codex plugin marketplace installation |
| Cursor | Adapter | Official Marketplace and remote/local MCP setup |
| VS Code | Adapter | Official Marketplace installation; VS Code 1.101+ |
| ChatGPT | Adapter | Official connector/plugin installation path |
| Devin Desktop | Adapter | Official connector installation path |
| Other MCP clients | MCP | Remote HTTP and local stdio options; verify the exact client's transport and auth support |

See [official installation documentation](https://context7.com/docs/installation.mdx) for current client-specific setup.

## Requirements and installation

- Hosted connectors: Context7 sign-in/OAuth; no local Node.js runtime is needed for the remote endpoint.
- Local MCP package: Node.js >=20.18.1 and outbound network access.
- An API key is optional for higher rate limits and private repositories.
- Current setup command: `npx ctx7 setup`.
- Manual remote endpoint: `https://mcp.context7.com/mcp`.
- Local package: `npx -y @upstash/context7-mcp`.

Confirm the published package version before installation; the repository's main package manifest can be ahead of the latest npm release.

## Permission classes

`network-egress`, `credential-access`, `external-data-transfer`

## Data flows

| Direction | Data | Recipient / purpose |
| --- | --- | --- |
| Outbound | MCP-formulated query, library ID, optional API key, and client/session metadata | Context7 hosted API for documentation retrieval, authentication, and usage analytics |
| Outbound | Formulated query text | Context7's LLM reranking providers for result ranking |
| Inbound | Documentation snippets, code examples, and source metadata | Returned to the MCP client and agent context |

## Security and privacy

**Security review: not independently reviewed by Atlas.**

The official privacy documentation says the MCP client sends a formulated query and library identifier, not the original prompt, source code, or full conversation. However, the formulated query is sent to Context7, may be reranked by LLM providers, and is stored anonymously for benchmarking (Enterprise teamspace queries are excluded). Requests may also include client name/version, MCP session ID, conversation ID when provided, plugin name, server version, transport, and an API key if configured. Hosted HTTP requests use a short-lived client-IP assertion for rate limiting.

Do not include secrets, personal data, or proprietary code in the query. The server's tool descriptions instruct the agent to strip sensitive information, but that is not a substitute for reviewing the actual query. The MCP package is MIT-licensed; the supporting hosted backend, parser, and crawler are not included in the public source repository.

## Maintenance

- Latest published npm release observed: 4.9.14 (2026-12-17).
- Main branch package manifest observed: 4.9.15, not confirmed published at check time.
- Archived: no.
- Security reporting: GitHub private vulnerability reporting or security contact in the upstream policy.

## Evidence

- [Canonical repository](https://github.com/upstash/context7)
- [Published package manifest](https://github.com/upstash/context7/blob/master/packages/mcp/package.json)
- [MCP package license](https://github.com/upstash/context7/blob/master/packages/mcp/LICENSE)
- [Official installation documentation](https://context7.com/docs/installation.mdx)
- [Official data privacy documentation](https://context7.com/docs/security/data-privacy)
- [MCP tool definitions](https://github.com/upstash/context7/blob/master/packages/mcp/src/index.ts)
- [Security policy](https://github.com/upstash/context7/blob/master/SECURITY.md)
