# Gemini CLI adapter

Official docs:
- https://geminicli.com/docs/
- https://geminicli.com/docs/extensions/
- https://geminicli.com/docs/cli/skills/

## Project-level surfaces

- Skills: use the currently documented Gemini CLI skill directory and metadata.
- Extensions: Gemini CLI extension manifests and installation flow.
- MCP: supported configuration or extension-based MCP connections.
- Hooks: verify current version and supported lifecycle events.

## Installation guidance

Gemini CLI capabilities evolve quickly. Check current docs and CLI version before installing. Do not equate an MCP extension with a native skill or subagent.

## Validation checklist

- [ ] Confirm installed Gemini CLI version.
- [ ] Verify skill directory and supported metadata.
- [ ] Inspect extension manifest and commands.
- [ ] Review MCP server transport, endpoints, and credentials.
- [ ] Check hook availability and exact event semantics.
- [ ] Test the capability with a harmless task.
