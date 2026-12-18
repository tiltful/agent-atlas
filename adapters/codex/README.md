# OpenAI Codex adapter

Official docs:
- https://developers.openai.com/codex/skills
- https://developers.openai.com/codex/mcp
- https://learn.chatgpt.com/docs/agent-configuration/subagents
- https://developers.openai.com/plugins/build/plugins

## Project-level surfaces

- Skills: `.agents/skills/<skill-name>/SKILL.md` (verify the current documented discovery paths)
- Project instructions: `AGENTS.md`
- MCP: Codex MCP configuration
- Subagents: custom agent configuration documented by Codex
- Plugins: supported plugin packaging for skills and MCP dependencies.

## Installation guidance

Use Codex-native plugin installation when the upstream publisher documents it. Otherwise install a portable skill in the documented directory. Do not copy Claude-only slash commands and imply they execute as Codex commands.

## Validation checklist

- [ ] Confirm Codex CLI / app version and platform.
- [ ] Check the skill directory and frontmatter requirements.
- [ ] Review MCP configuration and credentials.
- [ ] Preserve sandbox and approval settings.
- [ ] Verify that any plugin's skills and MCP dependencies are discovered.
- [ ] Test with a safe representative prompt.

Hooks and other less-established surfaces remain unknown here until current official docs confirm them.
