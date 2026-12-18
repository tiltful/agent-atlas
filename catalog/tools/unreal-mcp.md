# Unreal MCP

- **ID:** `unreal-mcp`
- **Type:** integration
- **Capabilities:** `game-development`
- **Status:** researching
- **Upstream:** https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor
- **License:** Unreal Engine EULA (bundled engine plugin; no standalone SPDX license identified)
- **Documentation track:** Unreal Engine 5.9
- **Feature status:** Experimental
- **Last checked:** 2026-12-18

## What it does

Epic Games' first-party Unreal MCP embeds an MCP server in the Unreal Editor process. MCP-compatible agents can discover and call registered editor toolsets for operations such as:

- Spawning and editing actors, levels, and scene content.
- Creating and editing Blueprints and Widget Blueprints.
- Authoring materials, MetaSounds, PCG, Niagara, and Sequencer content.
- Inspecting editor UI, profiling, and running automation tests.
- Extending the available tools with custom C++ or Python toolsets registered through the Toolset Registry.

The default tool-search workflow exposes discovery meta-tools first; agents request toolset descriptions and full schemas when needed. This is relevant to Atlas's discovery-first model: clients should discover only the toolsets required for the current task rather than loading every editor tool up front.

## Integration surfaces

### External MCP client

The embedded server is available over local HTTP. The documented default endpoint is `http://127.0.0.1:8000/mcp`; the port and path are configurable. Epic's documentation names Claude Code, Codex, Cursor, Gemini CLI, VS Code with GitHub Copilot, and MCP Inspector as example clients.

### Unreal Assistant panel

The Unreal Assistant panel can instead launch an external agent through Agent Client Protocol (ACP), then connect it to the editor's Unreal MCP server. Epic documents Claude Code, Codex, Cursor, OpenCode, and custom ACP agents for this panel. The panel is an optional agent-hosting surface, not a requirement for using Unreal MCP from another client.

The editor prompts for approval the first time an external agent command is run for a project. Approval is stored per user, project, and command line. Do not put credentials in the custom command or arguments; use the agent's own environment variables or configuration.

## Requirements and installation

- Use the documentation matching the installed Unreal Engine version. This record is scoped to the Unreal Engine 5.9 documentation; earlier versions are not confirmed here.
- Enable the **Unreal MCP** plugin and either **All Toolsets** or only the specific toolset plugins needed. The Toolset Registry dependency is enabled automatically.
- Confirm the server is running in Editor Preferences → Agentic Workflows → Model Context Protocol.
- Connect an MCP client using the generated client configuration, or use the Unreal Assistant panel with a supported ACP agent.
- Review the enabled toolsets and their access modes before allowing an agent to call them.

See Epic's [official setup guide](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor).

## Compatibility

| Surface | Documented support | Notes |
| --- | --- | --- |
| External MCP clients | Claude Code, Codex, Cursor, Gemini CLI, VS Code with GitHub Copilot, MCP Inspector (examples) | The server accepts MCP-compatible clients; exact transport/configuration support varies by client. |
| Unreal Assistant external-agent panel | Claude Code, Codex, Cursor, OpenCode, custom ACP agents | Requires the corresponding CLI/ACP adapter to be installed and approved for the project. |

## Security and operational caveats

**Security review: concerns found; documentation-only triage.**

- Unreal MCP is explicitly **Experimental**. APIs and data formats may change.
- The embedded server has **no authentication** and is designed for local use. By default it binds to loopback, but any local process can call it. Browser pages served from allowed loopback origins can also call the tools; adding origins widens that exposure. Do not expose the endpoint through a public interface or an untrusted tunnel.
- Review the enabled toolsets. Their access modes include **READ**, **WRITE**, and **EXECUTE**. The Python scripting toolset includes an EXECUTE-mode runner that runs Python inside the editor process.
- Prefer enabling only the toolsets required for the task. Disable auto-start when it is not needed, and avoid overlapping concurrent calls because tool execution is serialized on the game thread.
- The optional Unreal Assistant panel launches a local external agent process. Approve only the intended executable and command line; never place secrets in visible command arguments or editor logs.
- The external agent's provider and account determine whether prompts or project context are sent to a remote service. That data transfer is separate from the local Unreal MCP server and must be assessed under the chosen agent's policy.

Atlas reviewed official documentation only. No plugin source audit, package audit, or live execution was performed. This entry is therefore a research lead, not a verified installation recommendation.

## Data flows

- Local MCP client ↔ Unreal Editor over the loopback HTTP endpoint.
- Optional local ACP agent process ↔ Unreal Assistant panel; the panel connects that agent to Unreal MCP.
- Any outbound transfer by the external agent depends on that agent and its provider; it is not attributed to the Unreal MCP server.

## Maintenance

- Latest release: bundled with Unreal Engine; no separate release identified.
- Last meaningful update: not established.
- Archived: no.
- Known issue: Experimental feature; re-check the version-specific Epic documentation before use.

## Evidence

- [Epic Games: Unreal MCP in Unreal Editor (UE 5.9)](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor)
- [Epic Games: Run External AI Agents in the Unreal Assistant Panel](https://dev.epicgames.com/documentation/unreal-engine/run-external-ai-agents-in-the-unreal-assistant-panel-in-unreal-engine)
- [Epic Games: Using Python with AI Agents](https://dev.epicgames.com/documentation/unreal-engine/using-python-with-ai-agents-in-unreal-engine)

## Related entries

- [Scenario Game Engine Expert Skills](../skills/scenario-game-engine-skills.md)
- [Godot AI MCP](godot-ai-mcp.md)
- [Unity MCP](unity-mcp.md)
