# Claude Code adapter

Official docs: https://code.claude.com/docs/en/features-overview

## Project-level surfaces

- Skills: `.claude/skills/<skill-name>/SKILL.md`
- Project instructions: `CLAUDE.md`
- Subagents: `.claude/agents/`
- MCP: `.mcp.json` or supported settings configuration
- Hooks and plugins: follow the official settings and plugin formats.

## Installation guidance

Prefer the upstream plugin marketplace when a project publishes a Claude Code plugin. For portable Agent Skills, use the documented skill directory and verify any unsupported metadata or required tools.

## Validation checklist

- [ ] Confirm Claude Code version and feature availability.
- [ ] Inspect skill files, scripts, hooks, and plugin manifests.
- [ ] Review MCP command, transport, environment variables, and permissions.
- [ ] Confirm whether the skill invokes tools or has side effects.
- [ ] Test discovery with a harmless representative prompt.
- [ ] Record the upstream version or commit.

Do not assume Codex or Cursor plugin bundles can be installed as Claude plugins without adaptation.
