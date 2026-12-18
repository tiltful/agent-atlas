# Cursor adapter

Official docs:
- https://cursor.com/docs/context/skills
- https://cursor.com/docs/context/rules
- https://cursor.com/docs/subagents
- https://cursor.com/docs/mcp
- https://cursor.com/docs/hooks

## Project-level surfaces

- Skills: `.cursor/skills/<skill-name>/SKILL.md`
- Rules: `.cursor/rules/`
- MCP: Cursor MCP configuration
- Subagents and hooks: follow the current official format and version requirements.

## Installation guidance

Prefer the shared Agent Skills format when supported. Keep Cursor-specific rules separate from portable skill content. Verify whether the task requires editor, CLI, or team features.

## Validation checklist

- [ ] Confirm Cursor version and editor/CLI surface.
- [ ] Check skill discovery and supported frontmatter.
- [ ] Review rule precedence and project/user scope.
- [ ] Inspect MCP server definitions and hook commands.
- [ ] Test skill activation and subagent delegation.
- [ ] Record any feature or version limitations.
