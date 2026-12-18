# Grok Build (formerly Cursor)

> Coding-agent platform with a desktop Agents Window, terminal UI, web/cloud agents, and a programmatic Agent SDK.

- **ID:** `cursor`
- **Compatibility note:** stable Atlas ID retained for existing compatibility references
- **Type:** agent
- **Category:** Agent platforms / IDE coding agents
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://grok.com/news/cursor-is-now-grok-build
- **Documentation:** https://docs.grok.com/build/overview
- **License:** Proprietary product
- **Last checked:** 2026-12-18

## Current product surfaces

| Surface | Relevant capabilities |
| --- | --- |
| Desktop Agents Window | Skills, plugins/marketplace, subagents, MCP, hooks, modes, approvals, project context |
| Terminal UI (`grok`) | Skills, plugins/marketplace, subagents, MCP, hooks, slash commands, dynamic memory, headless/ACP |
| Web / Cloud Agents | Cloud agent sessions, shared Projects, remote execution, synced/team skills |
| Agent SDK | Define agents as code, tools, skills, subagents, MCP connections, hooks, evals, and deployment |
| Mobile remote control | Continue steering a running TUI session remotely |

The product was rebranded from Cursor to Grok Build on 2026-11-30. The original Cursor desktop product became the Grok Build desktop app; the Grok Build TUI is a separate companion terminal surface. The stable Atlas ID remains `cursor` to avoid breaking existing catalog compatibility references.

## Surface-specific configuration

- Desktop Agents Window skills: `.agents/skills/` and `.cursor/skills/`.
- Terminal UI skills: `.grok/skills/`, `.agents/skills/`, plugin skills, and extra paths in `~/.grok/config.toml`.
- Desktop MCP: `mcp.json`; TUI MCP: `[mcp_servers]` in `config.toml` or `grok mcp add`. TUI also reads selected legacy `.cursor/mcp.json` files.
- Desktop hooks use `hooks.json`; TUI hooks use `.grok/hooks/*.json` and `~/.grok/hooks/*.json`, with compatibility imports for selected Claude/Cursor hook files.
- Subagent locations and discovery differ between Agents Window, TUI, Cloud Agents, and Agent SDK. Consult the current docs before moving files between surfaces.
- Agent SDK packages retain legacy package names such as `@cursor/sdk` and `cursor-sdk`; do not rename dependencies based only on the product rebrand.

## Security notes

Review hook shell commands and HTTP endpoints, MCP server commands/URLs/credentials, plugin bundles, skill scripts, and SDK tools before enabling them. These components can access local files, invoke processes, or transmit data to external services.

The TUI documents Auto-review, Allowlist, and Run Everything modes. Run Everything removes approval prompts; Auto-review uses a classifier and sandboxing where available. Neither a natural-language allowlist nor a classifier should be treated as a hard security boundary. Keep permissions narrow and require approval for high-impact writes.

## Evidence

- [Official rebrand announcement](https://grok.com/news/cursor-is-now-grok-build)
- [Terminal UI overview](https://docs.grok.com/build/overview)
- [Agents Window skills](https://docs.grok.com/build/agents-window/skills)
- [Terminal UI skills and plugins](https://docs.grok.com/build/features/skills-plugins-marketplaces)
- [Agents Window MCP](https://docs.grok.com/build/agents-window/mcp)
- [Terminal UI MCP](https://docs.grok.com/build/features/mcp-servers)
- [Agents Window hooks](https://docs.grok.com/build/agents-window/hooks)
- [Terminal UI hooks](https://docs.grok.com/build/features/hooks)
- [Subagents](https://docs.grok.com/build/agents-window/subagents)
- [Agent SDK](https://docs.grok.com/build/agents-window/agent-sdk)
- [Run modes](https://docs.grok.com/build/agents-window/agent/security/run-modes)
