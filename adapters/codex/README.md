# OpenAI Codex adapter

Official documentation:
- [Project instructions (AGENTS.md)](https://developers.openai.com/codex/guides/agents-md)
- [Skills](https://developers.openai.com/codex/skills)
- [MCP](https://developers.openai.com/codex/mcp)
- [App Server](https://developers.openai.com/codex/app-server)
- [Plugins](https://developers.openai.com/plugins/build/plugins)
- [Subagents and custom agents](https://developers.openai.com/codex/agent-configuration/subagents)
- [Sample configuration](https://developers.openai.com/codex/config-sample)

## Project context

- Project instructions: `AGENTS.md` at the repository root and nested directories.
- Skills: `.agents/skills/<skill-name>/SKILL.md`.
- MCP and other host settings: Codex configuration; inspect the active user/project scope.
- Subagents: native workflows are documented in the Codex app, CLI, and IDE extension.
- Custom agent definitions: project `.codex/agents/*.toml`; personal `~/.codex/agents/*.toml`. Each TOML file requires `name`, `description`, and `developer_instructions`.
- Custom agents inherit parent permissions, provider, and MCP servers; they cannot override sandbox or approval settings. Treat prompt instructions as guidance, not a separate security boundary.
- Plugins: a separate packaging mechanism; do not treat plugins as subagent definitions.
- Do not infer persistent automatic memory from `AGENTS.md`.

## Integration notes

Prefer the portable `AGENTS.md` source for shared repository instructions. Keep task-specific procedures in skills and avoid copying Claude-only commands or frontmatter into Codex configurations. Preserve sandbox and approval settings.
