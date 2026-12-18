# OpenAI Codex

> OpenAI's coding agent available through Codex CLI, IDE integrations, and hosted ChatGPT experiences.

- **ID:** `codex`
- **Type:** agent
- **Category:** Agent platforms / Coding agents
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://developers.openai.com/codex/
- **License:** Proprietary product
- **Last checked:** 2026-12-18

## Native extension surfaces

| Capability | Status | Official documentation |
| --- | --- | --- |
| Skills | Native | https://developers.openai.com/codex/skills |
| Project instructions | Native | https://developers.openai.com/codex/guides/agents-md |
| Subagents | Native | https://learn.chatgpt.com/docs/agent-configuration/subagents |
| MCP client | Native | https://developers.openai.com/codex/mcp |
| Plugins | Native packaging documented | https://developers.openai.com/plugins/build/plugins |
| Hooks | Unknown in this matrix | Verify current Codex CLI documentation |
| App Server / SDK | Version-dependent | https://developers.openai.com/codex/app-server |

## Integration notes

Codex supports reusable skills and project instructions, MCP connections, and custom subagent configuration. Plugin packaging can bundle skills and MCP dependencies. Do not assume every Claude Code plugin command or hook has equivalent runtime behavior in Codex.

## Security notes

Respect sandbox and approval settings. Inspect MCP server commands and plugin dependencies. Never weaken project sandboxing simply to make a third-party skill work.

## Evidence

- https://developers.openai.com/codex/
- https://developers.openai.com/plugins/build/plugins
