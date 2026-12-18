# GitHub Copilot

- **ID:** `github-copilot`
- **Type:** agent
- **Category:** Agent platforms / Coding agents
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://docs.github.com/en/copilot/
- **License:** Proprietary
- **Last checked:** 2026-12-18

## Overview

GitHub Copilot is a multi-surface coding-agent ecosystem spanning the Copilot CLI, desktop app, GitHub.com cloud agent, and IDE integrations. The customization model includes Agent Skills, custom agents and subagents, MCP servers, hooks, plugins, extensions, project instructions, and a Copilot SDK.

These capabilities are not uniform across surfaces. The platform matrix records feature-specific evidence and surface limitations separately.

## Native capabilities

See the [machine-readable capability record](../../platforms/capabilities.json) and [human-readable matrix](../../docs/agent-capability-matrix.md).

## Security notes

- Copilot CLI permission and path settings are distinct from OS-level shell sandboxing.
- Hooks execute shell commands and must be reviewed as code.
- MCP servers and plugins can introduce external network access and credentials.
- The Copilot app can use isolated Git worktrees and local/cloud sandbox configurations.
- Organization and enterprise policies can restrict or override user-level settings.

## Evidence

- https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/overview
- https://docs.github.com/en/copilot/concepts/customizations/agent-skills
- https://docs.github.com/en/copilot/concepts/customizations/hooks
- https://docs.github.com/en/copilot/concepts/copilot-surfaces/github-copilot-app
- https://docs.github.com/en/copilot/how-tos/copilot-sdk/setup
