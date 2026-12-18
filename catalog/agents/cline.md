# Cline

> Open-source coding-agent ecosystem with IDE extensions, CLI, Desktop, SDK, MCP, skills, rules, and surface-specific subagents.

- **ID:** `cline`
- **Type:** agent
- **Category:** Agent platforms / Coding agents
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://github.com/cline/cline
- **License:** Apache-2.0
- **Latest observed release:** v4.1.30 (2026-12-16)
- **Last checked:** 2026-12-18

## Native extension surfaces

| Capability | Status | Official documentation |
| --- | --- | --- |
| Skills | Native, progressive loading | https://docs.cline.bot/features/skills |
| Project rules | Native: .clinerules/, .cline/rules/, AGENTS.md | https://docs.cline.bot/customization/cline-rules |
| MCP client | Native: local STDIO and remote HTTP/SSE | https://docs.cline.bot/mcp/mcp-overview |
| Subagents | Native in CLI and Desktop only | https://docs.cline.bot/features/subagents |
| SDK plugins and hooks | Native SDK surface; not equivalent to IDE extension support | https://docs.cline.bot/sdk/plugins |
| SDK / automation | Native TypeScript SDK | https://docs.cline.bot/sdk/overview |

## Integration notes

Cline's feature set is surface-dependent. The VS Code and JetBrains extensions, CLI, Desktop, SDK, and Kanban surfaces do not have complete feature parity. In particular, subagents are documented for CLI and Desktop; plugin/hook authoring is documented through the SDK.

## Security notes

Cline can execute shell commands, modify files, and call MCP servers. Cline CLI documents auto-approval as enabled by default; SDK tool policies also default unlisted tools to enabled and auto-approved. Subagents do not receive MCP tools, but approving a spawn_agent call authorizes their subsequent tool calls and approval settings do not apply inside them. Set explicit policies for risky tools. Treat plugins and MCP servers as executable integrations.

## Evidence

- https://docs.cline.bot/
- https://docs.cline.bot/features/skills
- https://docs.cline.bot/features/subagents
- https://docs.cline.bot/mcp/mcp-overview
- https://docs.cline.bot/sdk/plugins
- https://docs.cline.bot/sdk/guides/permission-handling
- https://github.com/cline/cline/releases/tag/v4.1.30
