# Unity MCP

- **ID:** `unity-mcp`
- **Type:** integration
- **Capabilities:** `game-development`
- **Status:** researching
- **Upstream:** https://docs.unity3d.com/Packages/com.unity.ai.assistant@2.9/manual/integration/unity-mcp-overview.html
- **License:** NOASSERTION (no standalone SPDX license identified in the reviewed documentation)
- **Documentation track:** AI Assistant package 2.9
- **Last checked:** 2026-12-19

## What it does

Unity-maintained MCP bridge and local relay that expose Unity Editor tools to external AI clients. Built-in and custom tools can manage scenes, assets, scripts, and console output, and automate in-editor workflows.

The local connection path is:

`AI client → MCP over stdio → Unity relay (~/.unity/relay/) → local IPC → Unity Editor MCP bridge`

The relay is installed automatically when Unity starts with the AI Assistant package. IPC uses named pipes on Windows and Unix sockets on macOS/Linux.

## Requirements and installation

- Unity 6 (6000.0) or later.
- Install `com.unity.ai.assistant` through Unity Package Manager.
- Open the project in Unity; the bridge starts automatically and installs a platform-specific relay.
- Configure the MCP client from Project Settings → AI → Unity MCP, or add the relay executable to the client's MCP configuration with the required `--mcp` argument.
- Approve direct client connections in Project Settings before the client can invoke tools.

The official documentation is currently published under package documentation track 2.9. Resolve the exact installed package version and stable/preview status in Unity Package Manager before use.

## Compatibility

The official setup guide names Claude Code and Cursor and describes integration settings for supported clients. The relay uses local stdio MCP. Confirm the exact OS path, client, and installed package version.

## Security and operational caveats

**Security review: concerns found; documentation-only review.**

- Direct external MCP client connections require approval and are remembered.
- AI Gateway connections are automatically approved.
- Unity's configuration reference exposes an **Auto-approve in Batch Mode** setting that approves all incoming MCP connections while Unity runs in batch mode. Do not enable this broadly in untrusted environments.
- Review enabled tools and connected clients; they can read or modify project scenes, assets, scripts, and editor state. Custom tools are discovered and registered by the editor.
- Unity's troubleshooting documentation reports that `get_components` on some UI components (including Canvas-related objects) can freeze or crash the editor.

Atlas has not independently audited the package or executed the integration. No telemetry or retention claim is made here because the reviewed MCP documentation did not establish one.

## Evidence

- [AI client integration overview](https://docs.unity3d.com/Packages/com.unity.ai.assistant@2.9/manual/integration/unity-mcp-overview.html)
- [Official setup guide](https://docs.unity3d.com/Packages/com.unity.ai.assistant@2.9/manual/integration/unity-mcp-get-started.html)
- [Unity MCP settings reference](https://docs.unity3d.com/Packages/com.unity.ai.assistant@2.9/manual/reference/unity-mcp-reference.html)
- [Troubleshooting and known editor stability issue](https://docs.unity3d.com/Packages/com.unity.ai.assistant@2.9/manual/troubleshoot/unity-mcp-troubleshooting.html)
