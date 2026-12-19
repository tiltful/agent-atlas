# Agent Skills Specification

> Public format specification for packaging reusable agent instructions, scripts, references, and assets.

- **ID:** `agent-skills-specification`
- **Type:** integration
- **Category:** Skills, instructions, and portability / Skill formats and standards
- **Capabilities:** `skill-portability`
- **Status:** verified
- **Upstream:** https://agentskills.io/specification
- **License:** Apache-2.0 (upstream specification repository)
- **Last checked:** 2026-12-19

## What it defines

A skill is a directory containing a required `SKILL.md` file with YAML frontmatter and Markdown instructions. Optional directories can contain scripts, references, and assets. The specification defines metadata fields and constraints, including the required `name` and `description`.

This record verifies the existence and published contents of the format specification. It does not certify any agent implementation or any skill package.

## When to use it

- Creating reusable, version-controlled skill packages.
- Sharing task instructions and supporting resources across compatible agents.
- Building catalog and installer tooling around a documented skill structure.

## Important limitations

- The format does not guarantee identical runtime behavior across agents.
- Optional metadata and features such as `allowed-tools` may be implemented differently or remain experimental.
- Client-specific discovery paths and installation methods vary.
- The specification is unversioned in the source reviewed; pin the actual client and skill versions separately.

## Compatibility

The format itself is not an agent runtime. Compatibility must be recorded for each agent implementation in the platform registry or in the individual skill's catalog entry. Do not assign a generic Native compatibility claim to every agent that can read Markdown.

## Security and privacy

The specification is documentation and is not executable; no independent runtime security review applies to the specification itself. Individual skill packages may contain executable scripts, network access, and instructions to use agent tools. Review every package and its permissions before installation. The experimental `allowed-tools` field is not a universal sandbox.

## Maintenance

- Latest release: Unversioned specification
- Last meaningful update: 2026-11-04 (inspected main commit `83021e2be457a9b6679148719c1f6074f0ad975e`)
- Archived: No evidence of archival
- Known issues: Implementations may differ in supported metadata, discovery behavior, and optional features

## Claim-level evidence

| Claim | Class | Pinned evidence |
| --- | --- | --- |
| A skill directory requires `SKILL.md`; scripts, references, and assets are optional. | Capability | [Specification](https://agentskills.io/specification), [inspected repository revision](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e) |
| `name` and `description` are required frontmatter fields; `allowed-tools` is experimental. | Capability | [Specification](https://agentskills.io/specification) |
| The canonical repository contains an Apache License 2.0 LICENSE file. | License | [Pinned LICENSE](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/LICENSE) |

Review scope: documentation and repository-license inspection only. No host-specific discovery, runtime behavior, or individual skill package was tested.

## Evidence

- [Specification](https://agentskills.io/specification)
- [Repository at inspected revision](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e)
- [LICENSE at inspected revision](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/LICENSE)

## Related entries

- `humanizer`
- `ponytail`
