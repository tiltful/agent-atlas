# Blender Lab MCP Server

- **ID:** `blender-lab-mcp-server`
- **Type:** integration
- **Capabilities:** `3d-content-creation`
- **Status:** researching
- **Upstream:** https://projects.blender.org/lab/blender_mcp
- **License:** NOASSERTION
- **Latest observed add-on release:** v1.0.3
- **Last checked:** 2026-12-18

## What it does

Blender-maintained MCP integration that exposes the Blender Python API and scene context to a compatible AI client. The official Blender page describes scene inspection and analysis, data-block changes, querying scene relationships, and other programmatic operations.

Blender itself does not include an LLM connection by default. The integration requires a Blender add-on, a separately installed MCP server, and an MCP-capable LLM client.

## Requirements

- Blender 5.1 or newer.
- Install and enable the Blender Lab MCP add-on.
- Install the MCP server using a method supported by the selected client (for example, an MCP bundle or documented source setup).
- Keep Blender running while the agent uses the integration.

## Compatibility

The official page describes MCP as compatible with a range of clients and provides a bundle for clients that support `.mcpb`. This is not a guarantee that every MCP host supports the same transport, image results, or configuration. Verify the exact client and transport.

## Security warning

<badge>High-impact local execution</badge>

Blender's own documentation explicitly warns that the server executes LLM-generated code inside Blender without guards that protect data from deletion or remote transmission. This is effectively arbitrary Python execution with the Blender process user's permissions.

- Use a disposable VM or a machine without sensitive data.
- Keep backups of `.blend` files and other assets.
- Inspect generated code before execution.
- Limit access to the relevant project directory.
- Enable the add-on only while needed.

Atlas has not independently audited the server implementation. This record is a discovery lead, not a safety endorsement.

## Evidence

- [Official Blender Lab MCP page and security warning](https://www.blender.org/lab/mcp-server/)
- [Official source repository](https://projects.blender.org/lab/blender_mcp)
- [Official releases](https://projects.blender.org/lab/blender_mcp/releases)
