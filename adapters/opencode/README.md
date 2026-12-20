# OpenCode adapter

Official documentation:
- [Instructions](https://opencode.ai/docs/instructions/)
- [Skills](https://opencode.ai/docs/skills/)
- [Agents (V2)](https://opencode.ai/docs/agents/)
- [V1 to V2 migration](https://opencode.ai/docs/migrate-v1/)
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

## Atlas role rendering

Generate a review-only V2 subagent draft from a portable role. First inspect the active OpenCode permission actions and choose project-relative read scopes:

```sh
python scripts/render_role.py \\
  --platform opencode \\
  --role code-reviewer \\
  --available-action read \\
  --available-action grep \\
  --available-action glob \\
  --allow-permission 'read=src/**' \\
  --allow-permission 'grep=src/**' \\
  --allow-permission 'glob=tests/**'
```

The renderer uses V2 `mode: subagent` and ordered `permissions` rules: deny all first, then allow only explicitly supplied `read`, `glob`, or `grep` actions for project-relative resource patterns. It rejects shell/edit grants, wildcard-wide resources, absolute paths, home-directory paths, URL scopes, and traversal segments. OpenCode uses last-matching-rule-wins semantics, so inspect the generated definition and the global permission configuration before use. The parent agent's `subagent` permission separately controls which children it may launch. The renderer writes to stdout by default, refuses to overwrite an existing file, and never installs or activates the draft.

## Integration notes

Keep shared instructions in `AGENTS.md`; use the `instructions` configuration only when a project needs additional scoped or external context. Treat remote instruction URLs as untrusted input. Confirm current paths and exact version before writing configuration.
