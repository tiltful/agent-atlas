# Sentry MCP

> Sentry-maintained remote and stdio MCP service for human-in-the-loop developer workflows, exposing issue/event/trace/log inspection, Seer analysis, triage, project/team administration, alerts and snapshot workflows.

- **ID:** `sentry-mcp`
- **Type:** integration
- **Category:** observability / debugging / mcp
- **Capabilities:** `observability`
- **Status:** researching
- **Upstream:** https://github.com/getsentry/toolkit
- **Reviewed revision:** [`9ca76bebe639`](https://github.com/getsentry/toolkit/commit/9ca76bebe6393c6b350db32eeec9d635cfed8eca)
- **Published MCP version:** `0.40.0`
- **License:** FSL-1.1-Apache-2.0
- **Last checked:** 2026-12-19

## What it provides

The repository contains 89 tool definitions grouped into six skill packs:

| Skill | Tools | Default |
|---|---:|---|
| Inspect Issues & Events | 54 | Yes |
| Seer | 20 | Yes* |
| Documentation | 7 | No |
| Triage Issues | 30 | No |
| Manage Projects & Teams | 30 | No |
| Approve Snapshots | 7 | No |

*Self-hosted configurations drop Seer by default because it is not part of self-hosted Sentry.

The server focuses on coding-agent workflows: inspect issues, events, traces, logs, replays and releases; perform Seer root-cause analysis; triage issues; manage projects, teams, alerts and monitors; and approve visual snapshots.

## Compatibility and installation

- **Remote MCP:** `https://mcp.sentry.dev/mcp` over Streamable HTTP.
- **Local stdio:** `sentry mcp` through the Sentry CLI (recommended).
- **Legacy npm package:** `npx -y @sentry/mcp-server@0.40.0`.
- **Claude Code:** official `sentry-mcp` plugin marketplace and automatic subagent delegation.
- **Self-hosted Sentry:** supported through the local stdio CLI path with `SENTRY_HOST`/`SENTRY_URL`.

The published MCP Registry manifest reports version `0.40.0`. The legacy npm package requires Node.js `>=22.15`.

## Security and privacy

**Concerns found — scoped static review.**

- The 89 tools include write and destructive operations: issue updates, alert/monitor deletion, team/project changes, and snapshot approval. Their descriptions specify intended user requests, but this review did not establish a universal host-enforced confirmation gate.
- The generated tool definitions require scopes including `alerts:write`, `saved_query:read/write` and `event:read`, which go beyond the narrower scope list shown in the README. Use each tool's actual `requiredScopes` and grant only what is needed.
- Remote `Sentry-Bearer` mode forwards the upstream token through Sentry API calls without storing, validating, exchanging or refreshing it in the worker; the client/provider remains responsible for token lifetime.
- Local stdio uses stored CLI credentials or `SENTRY_AUTH_TOKEN`, with host-scoping and account-routing protections. The docs also allow plain HTTP for isolated self-hosted deployments; never use that across an untrusted network.
- In the stdio implementation, MCP telemetry is enabled by default unless opted out. The stdio implementation attaches stored user ID/email and enables Vercel AI SDK input/output recording; telemetry is sent to Sentry's telemetry project. Credential redaction removes selected token patterns, but does not scrub arbitrary issue content or email fields.
- Opt out with `SENTRY_CLI_NO_TELEMETRY=1`, `DO_NOT_TRACK=1`, or the CLI telemetry preference.
- AI-powered natural-language search tools can send search inputs to the configured OpenAI, Azure OpenAI, Anthropic or OpenRouter provider.

No malicious behavior was established. This review does not audit the remote Cloudflare worker implementation, all tool handlers, Sentry's backend, external provider retention or live runtime behavior.

## License and maintenance

The repository is licensed under Functional Source License 1.1 with a future Apache 2.0 grant on the second anniversary of each covered release. Current terms prohibit Competing Use; it is **not Apache-2.0 today**.

The MCP Registry manifest reports published version `0.40.0` and lists both stdio npm and remote Streamable HTTP transports. Internal workspace package versions are development versions and should not be mistaken for the published MCP version.

## Evidence

- [Pinned upstream commit](https://github.com/getsentry/toolkit/commit/9ca76bebe6393c6b350db32eeec9d635cfed8eca)
- [README](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/README.md)
- [FSL license](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/LICENSE.md)
- [MCP Registry manifest](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/server.json)
- [Published stdio package README](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/mcp-server/README.md)
- [Tool definitions](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/mcp-core/src/toolDefinitions.json)
- [Skill definitions](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/mcp-core/src/skillDefinitions.json)
- [Stdio authentication](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/docs/operations/stdio-auth.md)
- [Credential routing](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/cli/src/lib/mcp.ts)
- [MCP telemetry initialization](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/cli/src/lib/mcp/server.ts)
- [Telemetry opt-out and context](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/cli/src/lib/telemetry.ts)
- [Telemetry credential redaction](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/cli/src/lib/telemetry/credential-redaction.ts)
- [MCP telemetry scrubber](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/mcp-core/src/telem/sentry.ts)
- [Embedded LLM provider configuration](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/mcp-core/src/internal/agents/provider-factory.ts)
