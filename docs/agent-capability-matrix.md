# Agent capability matrix

This matrix tracks host-native extension surfaces, not whether an agent can theoretically read a Markdown file. Evidence links are official documentation or upstream project documentation. Re-check version-sensitive features before installation.

## Current evidence snapshot

| Platform | Skills / instructions | Subagents | MCP client | Plugins / extensions | Hooks | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| Claude Code | Native skills and CLAUDE.md | Native subagents | Native | Native plugin system | Native lifecycle hooks | Official docs cover all listed surfaces |
| Codex | Skills and project instructions | Custom subagents documented | MCP configuration documented | Plugin packaging documented | Unknown in this matrix | Verify CLI version and plugin surface before each install |
| Cursor | Skills and rules | Native subagents | Native | Marketplace/extensions | Hooks documented | Changelog documents skills, subagents, MCP, and hook improvements |
| OpenCode | Agent skills documented | Agents documented | MCP documented | Plugins documented | Plugin/event system; verify exact hook semantics | Confirm against current docs before claiming parity |
| Gemini CLI | Skills and extensions documented | Unknown | MCP via extensions/configuration | Extensions | Hooks documented in recent CLI docs; verify version | Exact availability is version-sensitive |
| GitHub Copilot | Instructions and agent skills documented | Custom agents documented | MCP documented | Extensions | Hooks: unknown | Distinguish IDE, CLI, and GitHub.com behavior |
| Windsurf | Rules and workflows documented | Unknown | MCP documented | Extensions | Hooks: unknown | Verify current Cascade feature matrix |
| Cline | Rules and skills | Modes / subagents: verify | MCP documented | Marketplace | Hooks: verify | Do not assume Claude Code parity |
| Roo Code | Modes and rules | Orchestrator modes / subagents: verify | MCP documented | Marketplace | Hooks: verify | Verify exact release |
| Aider | CONVENTIONS and repo map | No native subagents claim | No native MCP claim in this matrix | No native plugin claim | No native hooks claim | Primarily CLI coding workflow |
| Goose | Recipes and extensions | Delegate extension: verify | MCP extensions | Extensions | Verify | Agent platform with extension model |
| OpenHands | Skills / microagents | Multi-agent features: verify | MCP support: verify | Microagents | Verify | Product and SDK surfaces may differ |

**Interpretation:** `Native` means the platform documents the feature. `Unknown` means this repository has not established it from a sufficiently authoritative source; it does not mean the feature is absent.

## Primary documentation

### Claude Code
- Feature overview: https://code.claude.com/docs/en/features-overview
- Skills: https://code.claude.com/docs/en/skills
- Subagents: https://code.claude.com/docs/en/sub-agents
- MCP: https://code.claude.com/docs/en/mcp
- Hooks: https://code.claude.com/docs/en/hooks-guide
- Plugins: https://code.claude.com/docs/en/plugins/overview

### OpenAI Codex
- Skills: https://developers.openai.com/codex/skills
- MCP: https://developers.openai.com/codex/mcp
- Subagents: https://learn.chatgpt.com/docs/agent-configuration/subagents
- Plugin packaging: https://developers.openai.com/plugins/build/plugins

### Cursor
- Agent best practices: https://cursor.com/blog/agent-best-practices
- Changelog (skills, subagents, MCP, hooks): https://cursor.com/changelog/2-4
- Docs: https://cursor.com/docs

### OpenCode
- Documentation: https://opencode.ai/docs/
- Agents: https://opencode.ai/docs/agents/
- Skills: https://opencode.ai/docs/skills/
- MCP: https://opencode.ai/docs/mcp/

### Gemini CLI
- Documentation: https://geminicli.com/docs/
- Extensions: https://geminicli.com/docs/extensions/
- Skills: https://geminicli.com/docs/cli/skills/

### GitHub Copilot
- Custom instructions: https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot
- Agent skills: https://docs.github.com/en/copilot/concepts/agents/about-agent-skills
- MCP: https://docs.github.com/en/copilot/customizing-copilot/extending-copilot-chat-with-mcp

### Windsurf
- Documentation: https://docs.windsurf.com/

## Rules for expanding this matrix

1. Record platform and product surface (CLI, IDE, cloud, SDK) separately.
2. Include version or release date for version-sensitive features.
3. Link every positive feature claim to official documentation.
4. Use `unknown` when evidence is missing; never infer support from a similarly named folder.
5. Distinguish MCP client support from a specific MCP server's compatibility.
6. Distinguish skills, rules, commands, subagents, hooks, and plugins; they are not interchangeable.
7. Add tested status only after an actual installation or runtime test.
