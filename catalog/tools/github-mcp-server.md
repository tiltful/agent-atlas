# GitHub MCP Server

> GitHub-maintained MCP server connecting AI agents to repositories, code, issues, pull requests, Actions, and selected security/workflow capabilities.

- **ID:** `github-mcp-server`
- **Type:** integration
- **Category:** developer-tools / version-control / mcp
- **Capabilities:** `github-automation`, `workflow-automation`
- **Status:** researching
- **Upstream:** https://github.com/github/github-mcp-server
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

GitHub-maintained MCP server connecting AI agents to repositories, code, issues, pull requests, Actions, and selected security/workflow capabilities.

## When to use it

Use when an agent needs structured GitHub API access for repository exploration, issues, pull requests, Actions, or supported code/security workflows.

## When not to use it

Do not add it if the host already has equivalent GitHub tools or a connected GitHub integration. Avoid granting write scopes when read-only work is sufficient.

## Compatibility

Official upstream documents remote MCP and local execution options. Actual tool availability and OAuth scopes depend on client and GitHub account policies.

Do not infer that MCP protocol compatibility guarantees every tool works in every host. Check the target platform's current documentation and inspect the server's actual tool definitions.

## Requirements and installation

See the [official upstream instructions](https://github.com/github/github-mcp-server#remote-github-mcp-server). Confirm current runtime, transport, authentication, and client configuration before installing.

## Security and privacy

Can expose repository contents and perform write operations depending on enabled toolsets and credentials. Review available tools, requested OAuth scopes, organization policies, and whether write-capable toolsets are enabled. Prefer read-only access where possible.

Atlas has not performed an independent code/security review. Review the exact release, tool schemas, requested scopes, and data flows before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/github/github-mcp-server)
- [Official installation documentation](https://github.com/github/github-mcp-server#remote-github-mcp-server)
