# Grok Build adapter (legacy directory: cursor)

Official documentation:
- [Terminal UI overview](https://docs.grok.com/build/overview)
- [Agents Window skills](https://docs.grok.com/build/agents-window/skills)
- [Terminal UI skills and plugins](https://docs.grok.com/build/features/skills-plugins-marketplaces)
- [Agents Window MCP](https://docs.grok.com/build/agents-window/mcp)
- [Terminal UI MCP](https://docs.grok.com/build/features/mcp-servers)
- [Agents Window hooks](https://docs.grok.com/build/agents-window/hooks)
- [Terminal UI hooks](https://docs.grok.com/build/features/hooks)
- [Subagents](https://docs.grok.com/build/agents-window/subagents)
- [Agent SDK](https://docs.grok.com/build/agents-window/agent-sdk)

Grok Build is the current name for the former Cursor coding product. The adapter directory and platform ID remain `cursor` for backward compatibility with existing catalog records and integration keys.

## Agents Window (desktop)

- Skills: `.agents/skills/<name>/SKILL.md` and `.cursor/skills/<name>/SKILL.md`.
- Subagents: `.cursor/agents/` and documented compatibility directories.
- MCP: `mcp.json`.
- Hooks: `hooks.json` in the documented project/user scope.
- Permissions: `.cursor/permissions.json` or the in-app Run Modes controls.
- Plugins and skills are managed through Customize / Marketplace.

## Terminal UI (`grok`)

- Skills: `.grok/skills/`, `.agents/skills/`, plugin skills, and extra paths in `~/.grok/config.toml`.
- MCP: `[mcp_servers]` in `~/.grok/config.toml`, `.grok/config.toml` for project scope, or `grok mcp add`.
- Hooks: `~/.grok/hooks/*.json` and project `.grok/hooks/*.json`; selected Claude and legacy Cursor hook files are also imported.
- Slash commands include built-in TUI commands and user-invocable skills.
- Run modes: Auto-review, Allowlist, and Run Everything. Run Everything removes approval prompts; Auto-review is best-effort, not a hard security boundary.
- The TUI can run interactively, headlessly, or through the Agent Client Protocol (ACP).

## Agent SDK

The Agent SDK defines agents as versioned Markdown/TypeScript projects, with tools, skills, subagents, MCP connections, hooks, channels, evals, and deployment. The published packages retain legacy names such as `@cursor/sdk` and `cursor-sdk`; verify the package documentation rather than inferring a package rename from the product rebrand.

## Compatibility notes

- The desktop Agents Window and TUI have different configuration roots and skill discovery paths.
- The `.agents/skills/` directory is shared by the two main local surfaces; other directories are not automatically interchangeable.
- Cloud Agents may require team-synced skills or worker-local paths. Local user skills are not automatically uploaded.
- TUI compatibility imports from `.cursor/mcp.json` and selected Claude files do not imply full configuration parity.
- Verify the exact surface, version, workspace/user scope, and permission mode before installing a plugin, skill, hook, or MCP server.
