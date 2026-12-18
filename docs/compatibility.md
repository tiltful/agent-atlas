# Compatibility model

Compatibility is recorded independently for each capability and target platform. A single platform-level label is too coarse: an agent may natively support skills, use MCP for external tools, and have no verified hook support.

## Capability support values

| Value | Meaning |
| --- | --- |
| `native` | The platform documents direct support for the capability |
| `adapter` | A maintained adapter or conversion layer provides integration |
| `mcp` | The capability is exposed through MCP and the platform has a compatible MCP client |
| `manual` | Possible with manual configuration; no maintained integration is claimed |
| `unknown` | Not verified; this is not equivalent to `no` |
| `no` | Known incompatibility supported by direct evidence |

## Important distinctions

- A markdown instruction file is not automatically a portable skill.
- Similar directory names do not prove format compatibility.
- MCP client support does not guarantee every MCP server tool works correctly.
- A skill may be portable in content but require an agent-specific installer or metadata wrapper.
- Version-sensitive features must include a documented or tested version range; otherwise leave the version unknown.
- Product surfaces (CLI, IDE, desktop, cloud, SDK) are separate compatibility targets.
- Project instructions, automatic memory, session history, and checkpointing are distinct capabilities.

## Source of truth

- Third-party integrations and reusable components: `registry/entries.json`.
- Host-native platform capabilities: `platforms/capabilities.json`.
- Schemas: `registry/schema.json` and `platforms/schema.json`.
- Human-readable snapshot: [agent capability matrix](agent-capability-matrix.md).

Do not duplicate a platform capability as a catalog entry unless it is independently distributable or installable.
