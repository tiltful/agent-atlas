# OpenCode adapter

Official docs:
- https://opencode.ai/docs/skills/
- https://opencode.ai/docs/agents/
- https://opencode.ai/docs/mcp/
- https://opencode.ai/docs/plugins/
- https://opencode.ai/docs/commands/

## Project-level surfaces

- Skills: `.opencode/skills/<skill-name>/SKILL.md` (verify current global and project paths)
- Agents: OpenCode agent configuration
- MCP: OpenCode MCP configuration
- Plugins and commands: use documented OpenCode-specific formats.

## Installation guidance

Use the OpenCode skill discovery conventions for portable skill directories. Treat plugin and command definitions as host-specific unless upstream explicitly provides OpenCode support.

## Validation checklist

- [ ] Confirm OpenCode version.
- [ ] Check project and global skill discovery paths.
- [ ] Inspect plugin code and MCP configuration.
- [ ] Confirm tool permissions and external commands.
- [ ] Test activation using a task matching the skill description.
- [ ] Document unsupported Claude Code or Codex-specific features.
