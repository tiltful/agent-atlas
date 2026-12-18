# Claude Code

> Anthropic's agentic coding environment with native skills, subagents, MCP, hooks, and plugin packaging.

- **ID:** `claude-code`
- **Type:** agent
- **Category:** Agent platforms / Coding agents
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://code.claude.com/docs/en/overview
- **License:** Proprietary product
- **Last checked:** 2026-12-18

## Native extension surfaces

| Capability | Status | Official documentation |
| --- | --- | --- |
| Skills | Native | https://code.claude.com/docs/en/skills |
| Project/user instructions | Native | https://code.claude.com/docs/en/memory |
| Subagents | Native | https://code.claude.com/docs/en/sub-agents |
| MCP client | Native | https://code.claude.com/docs/en/mcp |
| Hooks | Native | https://code.claude.com/docs/en/hooks-guide |
| Plugins | Native | https://code.claude.com/docs/en/plugins/overview |
| Agent teams | Version-dependent | https://code.claude.com/docs/en/agent-teams |
| SDK / automation | Native surface; verify current SDK | https://code.claude.com/docs/en/headless |

## Integration notes

Claude Code has a rich extension model. Keep project context in `CLAUDE.md`, reusable procedures in skills, isolated work in subagents, external capabilities in MCP, deterministic lifecycle automation in hooks, and distributable bundles in plugins. These primitives are complementary, not interchangeable.

## Security notes

Review plugin contents, MCP server commands, hook scripts, subagent tool permissions, and filesystem/network access. A plugin installation may introduce executable hooks and external connections.

## Evidence

Use the linked official documentation as the source of truth. Feature flags, beta status, and exact CLI behavior may change by release.
