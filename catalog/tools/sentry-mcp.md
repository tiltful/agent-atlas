# Sentry MCP

> Sentry-maintained remote and stdio MCP service for human-in-the-loop coding-agent workflows focused on Sentry issues, errors, traces, logs, and performance investigations.

- **ID:** `sentry-mcp`
- **Type:** integration
- **Category:** observability / debugging / mcp
- **Capabilities:** `observability`
- **Status:** researching
- **Upstream:** https://github.com/getsentry/toolkit
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

Sentry-maintained remote and stdio MCP service for human-in-the-loop coding-agent workflows focused on Sentry issues, errors, traces, logs, and performance investigations.

## When to use it

Use when debugging a project that already sends telemetry to Sentry and the agent needs scoped access to issues, errors, traces, logs, or performance data.

## When not to use it

Not needed when the project does not use Sentry or when existing observability connectors provide the required read-only context. AI-powered search tools may require a separate LLM provider.

## Compatibility

The current upstream toolkit documents a deployed remote MCP service and a stdio option for self-hosted Sentry; exact tools and authentication depend on deployment/client.

Do not infer that MCP protocol compatibility guarantees every tool works in every host. Check the target platform's current documentation and inspect the server's actual tool definitions.

## Requirements and installation

See the [official upstream instructions](https://github.com/getsentry/toolkit#sentry-mcp). Confirm current runtime, transport, authentication, and client configuration before installing.

## Security and privacy

Can expose sensitive production telemetry, stack traces, user metadata, and organization/project data. Use least-privilege Sentry access, scope to the required organization/project, review remote vs stdio behavior, and verify any additional LLM provider data flow.

Atlas has not performed an independent code/security review. Review the exact release, tool schemas, requested scopes, and data flows before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/getsentry/toolkit)
- [Official installation documentation](https://github.com/getsentry/toolkit#sentry-mcp)
