# Blender Lab MCP Server

- **ID:** `blender-lab-mcp-server`
- **Type:** integration
- **Capabilities:** `3d-content-creation`
- **Status:** researching
- **Upstream:** https://projects.blender.org/lab/blender_mcp
- **License:** GPL-3.0-or-later (per-file SPDX headers and add-on manifest)
- **Latest observed stable release:** v1.0.3 (2026-09-11)
- **Reviewed release commit:** `2cea8d566dde07fbac28a61d698909d69724e853`
- **Last checked:** 2026-12-19

## What it does

Blender-maintained MCP integration with two components: a Blender add-on that runs inside Blender and a separate MCP server process launched by the client. The MCP server communicates with the add-on over a local TCP socket; the client communicates with the MCP server over stdio.

The v1.0.3 tool surface includes:
- Python execution in the active Blender process and in a background Blender process.
- Scene and data-block summaries, linked-library and missing-file inspection.
- Object summaries, screenshots, workspace/viewport navigation, and rendering to paths.
- Search of bundled Blender Python API and manual documentation.

## Requirements and installation

- Blender 5.1 or newer.
- Install and enable the Blender Lab MCP add-on.
- Separately install the MCP server using a client-supported MCP bundle or the documented source setup.
- Configure an MCP-capable LLM client and keep Blender running while using the interactive add-on.

The official Blender page describes drag-and-drop or Install from Disk for the add-on. Drag-and-drop may require two passes: first adding the Blender Lab repository, then installing the add-on. Background Blender mode rejects deferred tool results; deferred completion is supported only by the interactive add-on server.

## Compatibility

The add-on manifest sets `blender_version_min = "5.1.0"`. The official page describes MCP as compatible with a range of clients but does not guarantee identical transports, image handling, or configuration across all hosts. Verify the exact MCP client and bundle support.

## Security warning

<badge color="danger">High-impact local code execution</badge>

The `execute_blender_code` tool runs supplied Python with full `bpy` access inside Blender. The background variant opens a supplied `.blend` file and executes Python in a separate Blender process. Both are marked destructive in MCP tool annotations.

The add-on's `WeakSandboxForLLM` source explicitly says it is not a real sandbox. It blocks only a small set of operators and `sys.exit`; it does not prevent arbitrary file access, data deletion, or network transmission. The local TCP server defaults to `localhost:9876`; the reviewed server path did not establish an authentication layer.

Blender's official page independently warns that generated code can delete data or send it to a remote location.

- Use a disposable VM or a machine without sensitive data.
- Work on copies of `.blend` files and assets.
- Inspect generated code before execution.
- Restrict filesystem access at the OS/container level.
- Keep the add-on disabled when not needed.

Atlas reviewed selected source files at v1.0.3 but did not install the add-on, open a Blender project, or execute code. This is not a formal security audit.

## Evidence

- [Official Blender Lab MCP page and security warning](https://www.blender.org/lab/mcp-server/)
- [Pinned v1.0.3 repository README](https://projects.blender.org/lab/blender_mcp/src/commit/2cea8d566dde07fbac28a61d698909d69724e853/readme.md)
- [Pinned v1.0.3 tool inventory](https://projects.blender.org/lab/blender_mcp/src/commit/2cea8d566dde07fbac28a61d698909d69724e853/readme_tools.rst)
- [Add-on manifest and minimum Blender version](https://projects.blender.org/lab/blender_mcp/src/commit/2cea8d566dde07fbac28a61d698909d69724e853/addon/blender_mcp_addon/blender_manifest.toml)
- [Python execution tool](https://projects.blender.org/lab/blender_mcp/src/commit/2cea8d566dde07fbac28a61d698909d69724e853/mcp/blmcp/tools/execute_blender_code.py)
- [Weak sandbox implementation](https://projects.blender.org/lab/blender_mcp/src/commit/2cea8d566dde07fbac28a61d698909d69724e853/addon/blender_mcp_addon/weak_sandbox.py)
- [Local TCP server implementation](https://projects.blender.org/lab/blender_mcp/src/commit/2cea8d566dde07fbac28a61d698909d69724e853/addon/blender_mcp_addon/mcp_to_blender_server.py)
- [Official releases](https://projects.blender.org/lab/blender_mcp/releases)
