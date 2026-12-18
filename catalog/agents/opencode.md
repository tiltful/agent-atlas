# OpenCode

> Open-source AI coding agent with configurable agents, skills, MCP, and plugin extensions.

- **ID:** `opencode`
- **Type:** agent
- **Category:** Agent platforms / Coding agents
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://opencode.ai/docs/
- **License:** See upstream repository and distribution terms
- **Last checked:** 2026-12-18

## Native extension surfaces

| Capability | Status | Official documentation |
| --- | --- | --- |
| Skills | Documented | https://opencode.ai/docs/skills/ |
| Agents | Documented | https://opencode.ai/docs/agents/ |
| MCP | Documented | https://opencode.ai/docs/mcp/ |
| Plugins | Documented | https://opencode.ai/docs/plugins/ |
| Commands | Documented | https://opencode.ai/docs/commands/ |
| Hooks | Verify exact event model | https://opencode.ai/docs/plugins/ |

## Integration notes

OpenCode exposes an extension model with skills, agent configuration, MCP, plugins, and commands. Do not assume that Claude Code plugin bundles or hook event semantics transfer unchanged.

## Security notes

Review plugin source, MCP command configuration, tool permissions, and any scripts executed by extensions. Prefer project-local configuration that can be reviewed in version control.

## Evidence

- https://opencode.ai/docs/
- https://github.com/anomalyco/opencode
