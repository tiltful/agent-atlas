# Agent adapters

Adapters capture only the differences that matter when integrating a portable capability with a particular host. They are not separate catalogs and do not imply that every upstream component works on every platform.

## Shared context-file discovery

Before recommending or creating project instruction files, consult [project context discovery](../docs/project-context-discovery.md). It documents host-specific filenames, scoped rules, skills, agents, prompts, hooks, MCP configuration, and memory. Prefer the existing shared `AGENTS.md` where supported; add thin host-specific entry points only where the host requires them.

## Platform guides

- [Claude Code](claude-code/README.md)
- [OpenAI Codex](codex/README.md)
- [ChatGPT](chatgpt/README.md)
- [Grok Build (formerly Cursor)](cursor/README.md)
- [OpenCode](opencode/README.md)
- [Gemini CLI (legacy transition)](gemini-cli/README.md)
- [Google Antigravity](antigravity/README.md)
- [GitHub Copilot](github-copilot/README.md)
- [Aider](aider/README.md)
- [Cline](cline/README.md)
- [Goose](goose/README.md)

## Shared integration procedure

For the exact product surface and installed version:

1. Confirm official support and feature availability for that surface (CLI, IDE, desktop, cloud, SDK).
2. Confirm discovery paths, required metadata, and scope (project or user).
3. Inspect skill files, plugin manifests, scripts, hook commands, MCP transports, and dependencies.
4. Review filesystem, process, network, credential, and data permissions; preserve existing sandbox and approval settings.
5. Apply only the approved changes, preview diffs, and record exact versions or commits.
6. Verify that the host discovers the capability and run a harmless task-specific smoke test.
7. Document removal and any residual configuration or data.

## Evidence rules

Use official, feature-specific documentation. A file path in a guide is a documented convention, not proof that every feature or metadata field works on every version. If the surface, version, or behavior is unclear, record it as unknown and verify it before making changes.

Do not duplicate this checklist in each platform guide. Keep platform pages focused on actual paths, format differences, feature-specific caveats, and authoritative links.
