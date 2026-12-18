# Agent adapters

Adapters describe how a portable capability is represented, installed, configured, and validated for a specific agent.

Each adapter should document:
- Official agent documentation and supported versions
- Native file formats and directory conventions
- Skill / instruction discovery behavior
- MCP, plugins, hooks, commands, and subagent support
- Permissions, sandboxing, and approval behavior
- Installation and removal procedures
- Any conversion or portability limitations

## Available adapters
- [Claude Code](claude-code/README.md)
- [OpenAI Codex](codex/README.md)
- [Cursor](cursor/README.md)
- [OpenCode](opencode/README.md)
- [Gemini CLI](gemini-cli/README.md)
- [GitHub Copilot](github-copilot/README.md)

Do not claim a feature exists until it is supported by official documentation for the relevant version.
