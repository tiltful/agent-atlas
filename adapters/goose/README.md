# Goose adapter

Official documentation:
- [Context engineering](https://goose-docs.ai/docs/guides/context-engineering/)
- [Project hints](https://goose-docs.ai/docs/guides/context-engineering/using-goosehints)
- [Skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills/)
- [Custom agents](https://goose-docs.ai/docs/guides/context-engineering/custom-agents)
- [Plugins](https://goose-docs.ai/docs/guides/context-engineering/plugins)
- [Hooks](https://goose-docs.ai/docs/guides/context-engineering/hooks)
- [MCP extensions](https://goose-docs.ai/docs/getting-started/using-extensions)
- [Memory extension](https://goose-docs.ai/docs/mcp/memory-mcp)
- [Recipes and slash commands](https://goose-docs.ai/docs/guides/recipes/)
- [Permission modes](https://goose-docs.ai/docs/guides/managing-tools/goose-permissions)

## Project context and component paths

- Project hints: .goosehints at the project root and nested directories.
- Global hints: ~/.config/goose/.goosehints.
- Cross-agent instruction files such as AGENTS.md can be included through the CONTEXT_FILE_NAMES environment variable; do not assume they are loaded unless configured.
- Skills: .agents/skills/<name>/SKILL.md; legacy .goose/skills/ and selected Claude skill paths are also discovered.
- Custom agents: `.agents/agents/<name>.md` and `~/.agents/agents/<name>.md`; these are reusable role definitions that can be delegated to when delegation tools are available.
- Recipes: separate YAML workflow packages for repeatable steps, parameters, and extension configuration. Include the `summon` platform extension in an explicit extension list when a recipe needs delegation.
- Plugins: project .agents/plugins/<name>/ or user ~/.agents/plugins/<name>/.
- Plugin hooks: hooks/hooks.json; hook commands execute locally.
- Memory extension: project .goose/memory/ or global ~/.config/goose/memory/.
- Recipes can be invoked with custom slash commands.

The Developer extension must be enabled for .goosehints context loading. Keep hints concise; nested hints are added as Goose enters directories.

## Safety

Goose's default permission mode is Completely Autonomous. In that mode it can modify and delete files and use extensions without approval. Prefer Manual Approval or Smart Approval for untrusted projects, configure granular tool permissions, and inspect plugin hooks before enabling them. MCP extensions and plugins are distinct mechanisms.
