# Cursor adapter

Official documentation:
- Skills: https://cursor.com/docs/context/skills
- Rules: https://cursor.com/docs/context/rules
- Subagents: https://cursor.com/docs/subagents
- MCP: https://cursor.com/docs/mcp
- Hooks: https://cursor.com/docs/hooks

## Project-level surfaces

- Skills: `.cursor/skills/<skill-name>/SKILL.md`.
- Rules: `.cursor/rules/`.
- MCP: Cursor MCP configuration.
- Subagents and hooks: use the current official format and version requirements.

## Integration notes

Prefer the shared Agent Skills format when supported. Keep Cursor-specific rules separate from portable skill content. Verify whether the task requires editor, CLI, or team features; do not assume that all product surfaces share the same capabilities or policies.
