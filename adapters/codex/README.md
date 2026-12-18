# OpenAI Codex adapter

Official documentation:
- Skills: https://developers.openai.com/codex/skills
- MCP: https://developers.openai.com/codex/mcp
- Project instructions: https://developers.openai.com/codex/guides/agents-md
- App Server: https://developers.openai.com/codex/app-server
- Plugins: https://developers.openai.com/plugins/build/plugins

## Project-level surfaces

- Skills: `.agents/skills/<skill-name>/SKILL.md` (confirm current documented discovery paths).
- Project instructions: `AGENTS.md`.
- MCP: Codex MCP configuration.
- Subagents: custom agent configuration documented by Codex.
- Plugins: supported packaging can bundle skills and MCP dependencies.

## Integration notes

Use Codex-native plugin installation when the publisher documents it; otherwise install a portable skill in the documented directory. Do not copy Claude-only slash commands and imply they execute as Codex commands. Preserve sandbox and approval settings.

Hooks and other less-established surfaces should remain unknown unless current official Codex documentation confirms them. CLI, IDE, app, and hosted ChatGPT surfaces must not be assumed to have identical behavior.
