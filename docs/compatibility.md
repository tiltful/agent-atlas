# Compatibility model

Compatibility is recorded per agent and, where possible, per supported version range.

## Levels

| Level | Meaning |
| --- | --- |
| `native` | The agent documents direct support for the capability or format |
| `adapter` | A maintained adapter or conversion layer provides integration |
| `mcp` | The capability is exposed through MCP and the agent has a compatible MCP client |
| `manual` | Possible with manual configuration; no maintained integration is claimed |
| `unknown` | Not verified |
| `no` | Known incompatibility |

## Important distinctions

- A markdown instruction file is not automatically a portable skill.
- Similar directory names do not prove format compatibility.
- MCP client support does not guarantee every MCP server tool works correctly.
- A skill may be portable in content but require an agent-specific installer or metadata wrapper.
- Version-sensitive features must include the tested/documented version range.
- If support is inferred rather than explicitly documented, use `manual` or `unknown` and explain the basis.

## Agent capability matrix

The long-term matrix should track, at minimum:

- Skills / instruction files
- Subagents and delegation
- MCP client support
- Plugins / extensions
- Hooks and lifecycle events
- Custom commands
- Persistent memory
- Project rules and user rules
- Sandboxing and approval controls
- Browser / computer use
- Worktrees and parallel execution
- Headless / SDK / automation interfaces

Do not fill matrix cells from assumptions. Link each non-unknown claim to official documentation and record the checked date.
