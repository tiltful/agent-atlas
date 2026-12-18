# OpenCode adapter

Official documentation:
- Skills: https://opencode.ai/docs/skills/
- Agents: https://opencode.ai/docs/agents/
- MCP: https://opencode.ai/docs/mcp/
- Plugins: https://opencode.ai/docs/plugins/
- Commands: https://opencode.ai/docs/commands/

## Project-level surfaces

- Skills: `.opencode/skills/<skill-name>/SKILL.md` (confirm current global and project paths).
- Agents: OpenCode agent configuration.
- MCP: OpenCode MCP configuration.
- Plugins and commands: use documented OpenCode-specific formats.

## Integration notes

Use OpenCode skill discovery conventions for portable skill directories. Treat plugin and command definitions as host-specific unless upstream explicitly provides OpenCode support. Confirm the installed version and whether project or global scope is intended.
