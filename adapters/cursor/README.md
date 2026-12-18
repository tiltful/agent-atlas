# Grok Build adapter (legacy directory and platform ID: cursor)

Official documentation:
- [Agents Window rules](https://docs.grok.com/build/agents-window/rules)
- [Terminal UI project rules](https://docs.grok.com/build/features/project-rules)
- [Agents Window skills](https://docs.grok.com/build/agents-window/skills)
- [Terminal UI skills and plugins](https://docs.grok.com/build/features/skills-plugins-marketplaces)
- [MCP](https://docs.grok.com/build/agents-window/mcp)
- [Hooks](https://docs.grok.com/build/agents-window/hooks)
- [Subagents](https://docs.grok.com/build/agents-window/subagents)
- [Agent SDK](https://docs.grok.com/build/agents-window/agent-sdk)

Grok Build is the current name for the former Cursor coding product. The adapter directory and platform ID remain `cursor` for backward compatibility with existing catalog records and integration keys.

## Project context

- Shared instructions: root or nested `AGENTS.md` works across Agents Window and Terminal UI. The Terminal UI also reads `AGENT.md`, `CLAUDE.md`, and `CLAUDE.local.md` in the directory hierarchy.
- Agents Window project rules: `.cursor/rules/*.mdc`, with frontmatter such as `description`, `globs`, and `alwaysApply`.
- Terminal UI rules: `.grok/rules/*.md`; selected legacy `.cursor/rules/*.md` and `.claude/rules/*.md` files are also read there.
- A plain `.md` in `.cursor/rules` is ignored by the Agents Window; an Agents Window `.mdc` is not read as a TUI rule.
- Desktop subagents: `.cursor/agents/`.
- Skills: surface-specific discovery paths; see the skill docs.

## Integration notes

Do not generate both rule formats automatically. Prefer `AGENTS.md` for simple shared guidance; use surface-specific rules only when scoped loading is needed. The Agents Window and TUI have different configuration roots, discovery paths, and permission modes. Verify exact version, scope, and active surface.
