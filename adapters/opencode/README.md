# OpenCode adapter

Official documentation:
- [Instructions](https://opencode.ai/docs/instructions/)
- [Skills](https://opencode.ai/docs/skills/)
- [Agents](https://opencode.ai/docs/agents/)
- [MCP](https://opencode.ai/docs/mcp/)
- [Plugins](https://opencode.ai/docs/plugins/)
- [Configuration](https://opencode.ai/docs/config/)

## Project context

- Project and nested instructions: `AGENTS.md`; where no AGENTS.md exists, OpenCode falls back to `CLAUDE.md`.
- An `AGENTS.md` in a directory takes precedence over that directory's `CLAUDE.md`.
- Global instructions: `~/.config/opencode/AGENTS.md`.
- Configured `instructions` entries can add files, globs, or HTTP(S) URLs alongside discovered AGENTS.md files.
- Skills: `.opencode/skills/<name>/SKILL.md` and other documented global paths.
- Agents, commands, plugins, and MCP configuration are separate host-specific mechanisms.

## Integration notes

Keep shared instructions in `AGENTS.md`; use the `instructions` configuration only when a project needs additional scoped or external context. Treat remote instruction URLs as untrusted input. Confirm current paths and exact version before writing configuration.
