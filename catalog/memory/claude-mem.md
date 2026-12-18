# Claude-Mem

> Persistent memory and session context tooling for Claude Code and other supported coding agents.

- **ID:** `claude-mem`
- **Type:** memory
- **Category:** Memory and knowledge systems / Persistent agent memory
- **Capabilities:** `agent-memory`
- **Status:** researching
- **Upstream:** https://github.com/thedotmack/claude-mem
- **License:** NOASSERTION (verify upstream license)
- **Last checked:** 2026-12-18

## What it does

Claude-Mem captures observations from agent sessions, compresses them, and makes relevant context available in later sessions. Its documentation describes persistent memory, folder context files, MCP search tools, knowledge agents, a local web viewer, multilingual memory modes, and privacy controls.

The project documents support beyond Claude Code, but support differs by client: some clients can search memory without having their sessions recorded. Check the current compatibility matrix before recommending it.

## When to use it

- Preserving project history and decisions across coding sessions.
- Searching previous work instead of repeatedly rediscovering context.
- Teams or individuals who want an automatically maintained session memory layer.

## When not to use it

- Projects where session content must not be persisted.
- Environments without a clear local data-retention and deletion policy.
- When simple repository instructions and hand-maintained notes are sufficient.

## Compatibility

| Agent | Level | Version / notes | Evidence |
| --- | --- | --- | --- |
| Claude Code | native | Official plugin installation documented | https://docs.claude-mem.ai/introduction |
| Codex | adapter | Listed by upstream documentation; verify exact feature parity | https://docs.claude-mem.ai/introduction |
| Cursor | adapter | Listed by upstream documentation; verify exact feature parity | https://docs.claude-mem.ai/introduction |
| OpenCode | adapter | Listed by upstream documentation; verify exact feature parity | https://docs.claude-mem.ai/introduction |
| Other agents | unknown | Some clients may have search-only support | https://docs.claude-mem.ai/introduction |

## Requirements and installation

The documentation describes installation via `npx claude-mem install` and a Claude Code plugin marketplace route. Confirm the current release instructions, supported runtime, and storage configuration before use.

## Security and privacy

This system records agent observations and may capture sensitive code, project details, or conversation context. Review storage location, retention, redaction behavior, access controls, and deletion procedures. The upstream documentation describes manual private tags and automatic redaction options; verify their limits before relying on them.

## Maintenance

- Latest release: Not checked
- Last meaningful update: Not checked
- Archived: unknown
- Known issues: Feature parity differs across supported clients

## Evidence

- https://github.com/thedotmack/claude-mem
- https://docs.claude-mem.ai/introduction

## Related entries

- `graphiti`
- `agent-skills-specification`
