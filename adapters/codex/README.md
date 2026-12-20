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

## Atlas role rendering

Generate a review-only Codex custom-agent TOML draft from a portable role:

```sh
python scripts/render_role.py --platform codex --role code-reviewer
```

The renderer emits the required `name`, `description`, and `developer_instructions` fields to stdout by default. Codex custom agents inherit the parent session's permissions, provider, and MCP servers; the TOML definition does not provide an independent tool allowlist or sandbox boundary. For that reason, the renderer rejects tool-allowlist arguments rather than implying it can enforce them. It does not modify Codex configuration, install or activate the file, or change sandbox/approval settings. Existing output files are never overwritten.

## Integration notes

Prefer the portable `AGENTS.md` source for shared repository instructions. Keep task-specific procedures in skills and avoid copying Claude-only commands or frontmatter into Codex configurations. Preserve sandbox and approval settings.
