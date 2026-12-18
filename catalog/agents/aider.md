# Aider

> Open-source terminal-based AI pair programmer that edits a local codebase through repository-aware chat and configured read-only context files.

- **ID:** `aider`
- **Type:** agent
- **Category:** Agent platforms / Terminal coding agents
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://github.com/Aider-AI/aider
- **License:** Apache-2.0
- **Latest observed release:** v0.86.0 (2025-08-09)
- **Last repository push observed:** 2026-05-22
- **Last checked:** 2026-12-18

## Native context and configuration

| Capability | Status | Official documentation |
| --- | --- | --- |
| Read-only conventions/context file | Native when explicitly configured | https://aider.chat/docs/usage/conventions.html |
| Project/user configuration | Native YAML configuration | https://aider.chat/docs/config/aider_conf.html |
| CLI commands and chat modes | Native | https://aider.chat/docs/usage/commands.html |

Aider does not automatically discover AGENTS.md or CLAUDE.md. Load shared project instructions explicitly with the read-only configuration key, for example in .aider.conf.yml:

```yaml
read:
  - AGENTS.md
  - ATLAS.md
```

This is an explicit file-loading mechanism, not a universal project-instruction discovery standard.

## Integration notes

Aider is a useful host for portable instructions and skills that are explicitly loaded as context, but Atlas has not established native support for MCP, agent skills, plugins, hooks, subagents, or a persistent memory store in the Aider product represented here. Keep those matrix cells unknown.

## Maintenance and security notes

The latest GitHub release observed in this check is v0.86.0 from August 2025; the repository was last pushed in May 2026. Re-check maintenance and provider compatibility before adopting it for a new long-lived workflow.

Aider can read project files and execute code-editing workflows in the local repository. Review its configuration, command execution settings, model/provider data handling, and any loaded conventions files. Instructions are context, not a security boundary.

## Evidence

- https://aider.chat/docs/usage/conventions.html
- https://aider.chat/docs/config/aider_conf.html
- https://aider.chat/docs/usage/commands.html
- https://github.com/Aider-AI/aider
- https://github.com/Aider-AI/aider/releases/tag/v0.86.0
