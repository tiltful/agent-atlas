# GitHub Copilot adapter

Official documentation:
- [Customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)
- [Custom instructions](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
- [Agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)
- [Custom agents](https://docs.github.com/en/copilot/concepts/customizations/custom-agents)
- [Custom agent configuration reference](https://docs.github.com/en/copilot/reference/custom-agents-configuration)
- [Hooks](https://docs.github.com/en/copilot/concepts/agents/hooks)

## Project context and customizations

- Repository-wide instructions: `.github/copilot-instructions.md`.
- Path-specific instructions: `.github/instructions/*.instructions.md`.
- Custom agents: `.github/agents/*.agent.md` (Markdown YAML frontmatter).
- Prompt files: `.github/prompts/*.prompt.md`.
- Skills: `.github/skills/<name>/SKILL.md`, `.claude/skills/<name>/SKILL.md`, or `.agents/skills/<name>/SKILL.md`, depending on surface.
- Hooks: `.github/hooks/*.json`.
- MCP: host/IDE-specific `mcp.json` or GitHub-hosted settings.

## Safety and surface differences

Copilot's customization support varies across VS Code, Visual Studio, JetBrains, Eclipse, Xcode, GitHub.com, and Copilot CLI. Check the current feature matrix before relying on prompt files, hooks, subagents, or skills on a particular surface.

Treat hook commands and MCP definitions as executable configuration. Do not pre-approve shell/bash for an unreviewed skill. Respect enterprise policies and permission modes.

Atlas uses `.github/copilot-instructions.md` as a small entry point to its shared consumer and maintainer instructions.
