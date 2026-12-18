# GitHub Copilot adapter

This adapter documents Agent Atlas integration assumptions for GitHub Copilot surfaces.

## Supported configuration surfaces

- CLI: `~/.copilot` and repository configuration, including skills, agents, hooks, MCP, and settings.
- Repository skills: `.github/skills/<skill>/SKILL.md` (plus documented compatibility locations).
- Repository agents: `.github/agents/<agent>.md`.
- Repository hooks: `.github/hooks/*.json`.
- Copilot app and cloud agent: some settings are shared with CLI, but execution context and supported events differ.
- SDK: programmatic sessions connect to the Copilot CLI runtime over JSON-RPC.

## Safety rules

1. Do not assume CLI settings or hooks behave identically in the desktop app, IDE, and cloud agent.
2. Treat hook commands and MCP server definitions as executable/trusted configuration.
3. Preserve existing settings and preview diffs before writing any configuration.
4. Respect enterprise policies and permission modes.
5. Prefer the least-privilege permission configuration and avoid `--yolo` / allow-all modes unless explicitly requested.

## Sources

- https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/overview
- https://docs.github.com/en/copilot/reference/customization-cheat-sheet
- https://docs.github.com/en/copilot/concepts/customizations/hooks
- https://docs.github.com/en/copilot/how-tos/copilot-sdk/setup
