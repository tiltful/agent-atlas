# Cloudflare Skills

- **ID:** `cloudflare-agent-skills`
- **Type:** Skill collection
- **Capabilities:** `cloudflare-development`, `cloud-infrastructure`, `backend-development`
- **Status:** Researching
- **Upstream:** https://github.com/cloudflare/skills
- **License:** Apache-2.0

## What it provides

First-party Agent Skills for building on Cloudflare, including Workers, Agents SDK, Durable Objects, frameworks on Workers, storage, and platform-specific workflows. The repository also documents installation routes that can configure the Cloudflare MCP server alongside the skills.

## Compatibility

The upstream documents native plugin routes for Claude Code and Codex, a VS Code/GitHub Copilot plugin route, and Cursor Marketplace/remote-rule installation. It also documents standard skill-directory copy paths for OpenCode and Pi.

## Installation

Use the [official installation guide](https://github.com/cloudflare/skills#installing).

## Security notes

Official first-party content does not mean every action is read-only. When the plugin configures MCP, review OAuth/API scopes, account access, and which Cloudflare resources the agent can change. Use least-privilege credentials.

## Evidence

- https://github.com/cloudflare/skills
- https://github.com/cloudflare/skills#skills

Last checked: 2026-12-18.
