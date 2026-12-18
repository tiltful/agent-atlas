# Cursor

> AI-first code editor with agent workflows, skills, rules, subagents, MCP, and lifecycle hooks.

- **ID:** `cursor`
- **Type:** agent
- **Category:** Agent platforms / IDE coding agents
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://cursor.com/docs
- **License:** Proprietary product
- **Last checked:** 2026-12-18

## Native extension surfaces

| Capability | Status | Official documentation |
| --- | --- | --- |
| Skills | Native | https://cursor.com/docs/context/skills |
| Rules | Native | https://cursor.com/docs/context/rules |
| Subagents | Native | https://cursor.com/docs/subagents |
| MCP | Native | https://cursor.com/docs/mcp |
| Hooks | Native | https://cursor.com/docs/hooks |
| Extensions / marketplace | Native | https://cursor.com/marketplace |

## Integration notes

Cursor's current agent feature set includes skills, custom subagents, MCP configuration, and hooks. Exact feature availability can differ between editor and CLI releases; verify the target surface before installing.

## Security notes

Review MCP server definitions, hook commands, workspace trust, and agent execution permissions. Treat project-level configuration as executable or authority-bearing content where applicable.

## Evidence

- https://cursor.com/changelog/2-4
- https://cursor.com/blog/agent-best-practices
- https://cursor.com/docs
