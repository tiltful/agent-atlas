# Cline adapter

Official documentation:
- [Rules](https://docs.cline.bot/customization/cline-rules)
- [Skills](https://docs.cline.bot/features/skills)
- [Subagents](https://docs.cline.bot/features/subagents)
- [MCP](https://docs.cline.bot/mcp/mcp-overview)
- [Cline SDK](https://docs.cline.bot/sdk/overview)
- [SDK plugins and hooks](https://docs.cline.bot/sdk/plugins)
- [Permission handling](https://docs.cline.bot/sdk/guides/permission-handling)
- [CLI](https://docs.cline.bot/usage/cli-overview)

## Project context

- Workspace rules: .clinerules/ or .cline/rules/.
- Shared rules: AGENTS.md and global ~/.agents/AGENTS.md.
- Cline also recognizes selected legacy .cursorrules and .windsurfrules formats.
- Skills are modular SKILL.md packages with progressive loading; use the Skills UI and verify exact discovery paths for the installed surface.
- MCP settings for CLI default to ~/.cline/data/settings/cline_mcp_settings.json; CLINE_MCP_SETTINGS_PATH can override it. IDE extensions expose their MCP settings through the UI.
- SDK plugins can register tools, commands, hooks, rules, providers, and events.

## Surface limitations

- Subagents are documented for Cline CLI and Cline Desktop, not VS Code or JetBrains extensions.
- Plugin/hook authoring is an SDK/CLI/Kanban surface; do not assume IDE parity.
- Cline SDK tool policies default unlisted tools to enabled and auto-approved. Configure explicit policies, especially for shell and write tools.
- Cline CLI documents --auto-approve as defaulting to true. Treat the default as autonomous execution and set it explicitly to false when approval is required.
- Cline subagents do not receive MCP tools, but approving spawn_agent authorizes their subsequent tool calls; approval settings do not apply inside the subagent.
- Do not treat Plan mode as a complete sandbox.

## Safety

MCP servers, SDK plugins, and hooks can execute code or access external services. Inspect package sources and tool schemas, use least privilege, and preserve explicit approval for shell execution and writes.
