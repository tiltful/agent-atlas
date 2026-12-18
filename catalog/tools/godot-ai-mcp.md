# Godot AI MCP

- **ID:** `godot-ai-mcp`
- **Type:** integration
- **Capabilities:** `game-development`
- **Status:** researching
- **Upstream:** https://github.com/hi-godot/godot-ai
- **License:** MIT
- **Latest release:** v4.6.2 (2026-12-15)
- **Last checked:** 2026-12-18

## What it does

Godot editor add-on plus an authenticated local MCP bridge. An AI client can inspect and modify the active Godot project, create and edit scenes/nodes/scripts, connect signals, read project settings, run tests, inspect game sessions, and automate editor workflows.

The documented connection path is:

`MCP client → godot-ai attach (stdio) → Python FastMCP server (authenticated local HTTP) → Godot editor plugin (authenticated WebSocket)`

The two local network connections use separate rotating credentials. The editor WebSocket accepts local connections; remote clients do not connect directly to the bridge without an explicit secure tunnel/forwarding arrangement.

## Requirements and installation

- Godot 4.7 or later in the 4.x series.
- `uv` to run the Python MCP server.
- An MCP-compatible client.
- Install Godot AI from the Godot Asset Library or use the signed [v4.6.2 release](https://github.com/hi-godot/godot-ai/releases/tag/v4.6.2).
- Enable the add-on in Project Settings → Plugins and configure the client from the Godot AI dock.

The v4.6.2 release page shows a verified signed tag and publishes a SHA-256 checksum for the plugin ZIP. Verify the current release signature and artifact checksum before installation.

## Compatibility

Upstream documents Claude Code, Codex, Cursor, and other MCP clients. Pi requires an MCP extension. Do not assume every client supports the same transport, project/user configuration scope, or remote-container workflow.

## Security and privacy

**Security review: concerns found; documentation-only triage.**

- Connected clients can run project code in the Godot editor with the Godot process user's permissions.
- Telemetry is on by default. It sends a random installation ID, tool/resource usage, success counts and latency histograms, failed-call/resource records, error categories, platform/version, and hashed session IDs to the maintainers' collector in periodic batches and at shutdown.
- Upstream documents source code, scene contents, file paths, editor logs, console output, email, IP address, and account fields as excluded from telemetry payloads.
- Opt out in Godot AI → Clients & Tools → Settings → Telemetry or set `GODOT_AI_DISABLE_TELEMETRY=true`.
- The v4.6.2 updater verifies the release signature and every file.

Atlas has not independently audited or executed the implementation. Use a disposable project/branch, keep backups, review the client permissions, and make an explicit telemetry choice.

## Evidence

- [Canonical repository and quick start](https://github.com/hi-godot/godot-ai)
- [v4.6.2 signed release](https://github.com/hi-godot/godot-ai/releases/tag/v4.6.2)
- [Plugin architecture and security model](https://github.com/hi-godot/godot-ai/blob/v4.6.2/docs/plugin-architecture.md)
- [Client configuration](https://github.com/hi-godot/godot-ai/blob/v4.6.2/docs/client-configuration.md)
- [Telemetry policy and opt-out](https://github.com/hi-godot/godot-ai/blob/v4.6.2/docs/TELEMETRY.md)
- [Release and package verification](https://github.com/hi-godot/godot-ai/blob/v4.6.2/docs/releasing.md)
- [MIT license](https://github.com/hi-godot/godot-ai/blob/v4.6.2/LICENSE)
