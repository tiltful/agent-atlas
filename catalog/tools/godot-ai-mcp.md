# Godot AI MCP

> Godot editor add-on plus authenticated local MCP bridge for scene, script, filesystem, game, project, test and editor automation.

- **ID:** `godot-ai-mcp`
- **Type:** integration
- **Capabilities:** `game-development`
- **Status:** researching
- **Upstream:** https://github.com/hi-godot/godot-ai
- **Reviewed revision:** [`1c6ebae2d8ac`](https://github.com/hi-godot/godot-ai/commit/1c6ebae2d8ac9c4b775002c944ab873349419a69)
- **Latest release:** v4.6.2 (2026-12-15)
- **License:** MIT
- **Last checked:** 2026-12-19

## What it does

Godot AI connects an MCP client to the active Godot editor through a local authenticated bridge. Its tool catalog covers filesystem read/write/move/rename/remove, scene and node edits, scripts, resources, shaders, game input, debugging, tests, profiling, project settings and custom addon tools.

The documented connection path is:

```text
MCP client
  → godot-ai attach (stdio)
  → Python server (authenticated local HTTP)
  → Godot editor plugin (authenticated WebSocket)
```

## Requirements and installation

- Godot 4.7 or later in the 4.x series.
- Python >=3.11 and <3.15.
- `uv` to run the Python MCP server.
- An MCP-compatible client.

Install the editor add-on from the Godot Asset Library or download the signed [v4.6.2 release](https://github.com/hi-godot/godot-ai/releases/tag/v4.6.2). Enable it in Project Settings → Plugins, then configure the MCP client from the Godot AI dock.

## Security and privacy

**Concerns found — scoped static review.**

- Connected agents can read/write/delete project files, edit scenes/scripts, run tests and projects, and execute GDScript through `game_eval` in the Godot editor with the Godot process user's permissions.
- Transport protections are substantial: HTTP binds loopback by default, WebSocket accepts local connections, HTTP requires a bearer capability, the editor channel uses a separate per-launch 32-byte capability and HMAC challenge proof, and Host/Origin/peer-IP checks apply. `--allow-host` is an explicit opt-in for named CIDRs.
- The architecture docs disclose a residual TOCTOU edge: proof authenticates the listener for the probe only; later lease/proxy requests open new connections and send the bearer. If the backend exits and another process takes the port, the next request can disclose the old bearer. Because capabilities are per-launch, this is a spent credential that authorizes nothing on the new backend.
- Same-user process compromise remains outside the boundary; Windows does not guarantee isolation from other local accounts.
- Third-party custom tool handlers receive unvalidated parameters and must validate them. `source_path` is a cooperative ownership policy, not a security boundary; users control per-tool enablement in the dock.
- `client_manage.configure` removes existing Godot AI entries across scopes and can modify a checked-in `.mcp.json`.
- Telemetry is on by default but excludes code, scene contents, paths, email, IP and account fields. It reports usage, errors, timing and pseudonymous installation/session identifiers. Opt out in the editor or with `GODOT_AI_DISABLE_TELEMETRY=true`.
- The updater verifies release signatures and every file before installation.

This is a scoped static review, not a formal security audit. No Godot editor, MCP endpoint, project or updater was run.

## Evidence

- [Pinned upstream commit](https://github.com/hi-godot/godot-ai/commit/1c6ebae2d8ac9c4b775002c944ab873349419a69)
- [Documentation and quick start](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/docs/README.md)
- [Tool catalog](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/docs/TOOLS.md)
- [Plugin architecture/security model](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/docs/plugin-architecture.md)
- [Client configuration](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/docs/client-configuration.md)
- [Telemetry policy](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/docs/TELEMETRY.md)
- [HTTP auth middleware](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/src/godot_ai/transport/security.py)
- [Origin guard](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/src/godot_ai/transport/origin_guard.py)
- [Capability lifecycle](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/src/godot_ai/transport/capability.py)
- [WebSocket transport](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/src/godot_ai/transport/websocket.py)
- [MCP server/tool registration](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/src/godot_ai/server.py)
- [Signed release verifier](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/src/godot_ai/release_verify.py)
- [Godot plugin](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/plugin/addons/godot_ai/plugin.gd)
- [Editor WebSocket connection](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/plugin/addons/godot_ai/connection.gd)
- [MIT license](https://github.com/hi-godot/godot-ai/blob/1c6ebae2d8ac9c4b775002c944ab873349419a69/LICENSE)
