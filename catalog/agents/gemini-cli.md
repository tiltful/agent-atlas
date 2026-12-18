# Gemini CLI

> Google's open-source terminal agent with extensions, MCP integrations, and skills support.

- **ID:** `gemini-cli`
- **Type:** agent
- **Category:** Agent platforms / Terminal coding agents
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://geminicli.com/docs/
- **License:** Apache-2.0 for the open-source CLI; verify bundled components individually
- **Last checked:** 2026-12-18

## Native extension surfaces

| Capability | Status | Official documentation |
| --- | --- | --- |
| Skills | Documented; version-sensitive | https://geminicli.com/docs/cli/skills/ |
| Extensions | Native | https://geminicli.com/docs/extensions/ |
| MCP | Supported through configuration/extensions; verify current guide | https://geminicli.com/docs/ |
| Hooks | Version-sensitive; verify exact events | https://geminicli.com/docs/ |
| Custom subagents | Unknown in this matrix | Check current official documentation |

## Integration notes

Gemini CLI evolves quickly. Verify the installed version and official docs before recommending a feature. An extension that packages an MCP server is not automatically equivalent to a native skill or subagent.

## Security notes

Review extension manifests, executable commands, MCP server endpoints, environment variables, and filesystem access. Do not install untrusted extensions globally by default.

## Evidence

- https://geminicli.com/docs/
- https://github.com/google-gemini/gemini-cli
