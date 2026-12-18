# Goose

> Open-source model-agnostic agent with skills, custom agents, MCP-based extensions, plugins, hooks, recipes, and persistent memory.

- **ID:** `goose`
- **Type:** agent
- **Category:** Agent platforms / Terminal and desktop agents
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://goose-docs.ai/docs/
- **License:** NOASSERTION
- **Last checked:** 2026-12-18

## Native extension surfaces

| Capability | Status | Official documentation |
| --- | --- | --- |
| Project context | Native .goosehints; other filenames via CONTEXT_FILE_NAMES | https://goose-docs.ai/docs/guides/context-engineering/using-goosehints |
| Skills | Native Agent Skills with progressive loading | https://goose-docs.ai/docs/guides/context-engineering/using-skills/ |
| Custom agents and subagents | Native, with sequential and parallel delegation | https://goose-docs.ai/docs/guides/context-engineering/custom-agents |
| MCP extensions | Native MCP-based extension system | https://goose-docs.ai/docs/getting-started/using-extensions |
| Plugins and hooks | Native plugin packages; hooks execute local commands | https://goose-docs.ai/docs/guides/context-engineering/plugins |
| Recipes and slash commands | Native reusable workflows | https://goose-docs.ai/docs/guides/recipes/ |

## Integration notes

Goose separates instructions, skills, custom agents, plugins, MCP extensions, hooks, recipes, and memory. Prefer .agents/ paths for portable skills, agents, and plugins. Do not assume AGENTS.md is loaded unless the context filename configuration includes it.

## Security notes

Completely Autonomous mode is the default and allows file modification/deletion and extension use without approval. Manual Approval and Smart Approval modes are available. Plugins may execute local hook commands, and MCP extensions expose external tools; review both before enabling.

## Evidence

- https://goose-docs.ai/docs/guides/context-engineering/
- https://goose-docs.ai/docs/guides/context-engineering/using-goosehints
- https://goose-docs.ai/docs/guides/context-engineering/using-skills/
- https://goose-docs.ai/docs/guides/context-engineering/custom-agents
- https://goose-docs.ai/docs/guides/context-engineering/plugins
- https://goose-docs.ai/docs/guides/context-engineering/hooks
- https://goose-docs.ai/docs/getting-started/using-extensions
- https://goose-docs.ai/docs/mcp/memory-mcp
- https://goose-docs.ai/docs/guides/managing-tools/goose-permissions
