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

Planned adapter directories include Codex, Claude Code, OpenCode, Cursor, Gemini CLI, GitHub Copilot, Windsurf, Cline, Roo Code, Aider, Goose, OpenHands, Kiro, Amp, Zed, Pi, Qwen Code, Kimi Code CLI, Mistral Vibe, and other relevant platforms.

Do not claim a feature exists until it is supported by official documentation for the relevant version.
