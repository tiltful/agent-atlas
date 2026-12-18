# OpenAI Codex adapter

Official documentation:
- [Project instructions (AGENTS.md)](https://developers.openai.com/codex/guides/agents-md)
- [Skills](https://developers.openai.com/codex/skills)
- [MCP](https://developers.openai.com/codex/mcp)
- [App Server](https://developers.openai.com/codex/app-server)
- [Plugins](https://developers.openai.com/plugins/build/plugins)

## Project context

- Project instructions: `AGENTS.md` at the repository root and nested directories.
- Skills: `.agents/skills/<skill-name>/SKILL.md`.
- MCP and other host settings: Codex configuration; inspect the active user/project scope.
- Subagents: Atlas currently records support as unknown for the exact Codex surfaces in scope. Do not generate persistent subagent definitions or infer orchestration from long-running tasks until official documentation establishes the supported format and behavior.
- Plugins: a separate packaging mechanism; do not treat plugins as subagent definitions.
- Do not infer persistent automatic memory from `AGENTS.md`.

## Integration notes

Prefer the portable `AGENTS.md` source for shared repository instructions. Keep task-specific procedures in skills and avoid copying Claude-only commands or frontmatter into Codex configurations. Preserve sandbox and approval settings.
