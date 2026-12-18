# wshobson/agents

- **ID:** `wshobson-agent-plugins`
- **Type:** Extension collection
- **Capabilities:** `skill-discovery`, `workflow-automation`, `code-quality`, `testing`, `security-review`
- **Status:** Researching
- **Upstream:** https://github.com/wshobson/agents
- **License:** MIT

## What it provides

A large collection of plugins, agents, skills, and commands for coding tools. The upstream describes a single Markdown source format with adapters that generate target-harness artifacts, map model aliases, and translate tool permissions where supported.

The README reported 94 plugins, 199 agents, 186 skills, and 103 commands at the time checked. Treat these as a dated upstream snapshot, not permanent counts.

## Supported harnesses

Upstream documents installation paths for Claude Code, OpenAI Codex CLI, Cursor, OpenCode, Antigravity CLI, GitHub Copilot, and Pi. Components and behavior differ by harness; generated commands may become skills or prompt templates, and Pi subagent use requires an extension.

## Best suited for

- Finding reusable code review, testing, infrastructure, security, and language-specific workflows.
- Comparing how a single source component is adapted across different agent harnesses.
- Discovering multi-agent/plugin patterns with explicit validation and evaluation workflows.

## Installation

Follow the [multi-harness installation guide](https://github.com/wshobson/agents#multi-harness-support) and [capability matrix](https://github.com/wshobson/agents/blob/main/docs/harnesses.md). Do not assume feature parity between harnesses.

## Security notes

This is a large third-party bundle. Inspect the selected plugin rather than installing everything. Review agents, skills, commands, hooks, MCP configuration, scripts, permissions, model mappings, and any external services. Generated permission translations require particular scrutiny.

## Evidence

- https://github.com/wshobson/agents
- https://github.com/wshobson/agents/blob/main/docs/harnesses.md
- https://github.com/wshobson/agents/blob/main/ARCHITECTURE.md

Last checked: 2026-12-18.
