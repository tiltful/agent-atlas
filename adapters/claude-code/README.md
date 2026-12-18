# Claude Code adapter

Official documentation: https://code.claude.com/docs/en/features-overview

## Project-level surfaces

- Skills: `.claude/skills/<skill-name>/SKILL.md`
- Project instructions: `CLAUDE.md`
- Subagents: `.claude/agents/`
- MCP: `.mcp.json` or supported settings configuration
- Hooks and plugins: use the official settings and plugin formats.

## Integration notes

Prefer the upstream plugin marketplace when a publisher provides a Claude Code plugin. Otherwise use the documented skill directory for portable Agent Skills. A plugin may bundle executable hooks, MCP connections, or other privileged components; inspect the full package before installation.

Do not assume Codex or Cursor plugin bundles can be installed as Claude plugins without adaptation.
