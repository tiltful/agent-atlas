# Agent Skills Specification

> An open format for packaging reusable agent instructions, scripts, references, and assets.

- **ID:** `agent-skills-specification`
- **Type:** integration
- **Category:** Skills, instructions, and portability / Skill formats and standards
- **Status:** researching
- **Upstream:** https://github.com/agentskills/agentskills
- **License:** See upstream repository; documentation and code may have different terms
- **Last checked:** 2026-12-18

## What it defines

The Agent Skills format describes a skill as a directory containing a required `SKILL.md` file with YAML frontmatter and Markdown instructions. Optional directories can contain scripts, references, and assets. The specification defines metadata fields and constraints, including the required `name` and `description`.

The format was originally developed by Anthropic and published as an open standard. Current stewardship and governance should be checked against the upstream project.

## When to use it

- Creating reusable, version-controlled skill packages.
- Sharing task instructions and supporting resources across compatible agents.
- Building catalog and installer tooling around a documented skill structure.

## When not to use it

- Assuming every agent implements every optional field.
- Assuming identical runtime behavior across agents merely because they accept the same directory format.
- Packaging executable scripts without reviewing their permissions and behavior.

## Compatibility

| Agent | Level | Version / notes | Evidence |
| --- | --- | --- | --- |
| Agent Skills-compatible clients | native | Client showcase and implementation details must be checked per agent | https://agentskills.io/specification |
| Other agents | unknown | File-format readability does not prove runtime support | https://agentskills.io/specification |

## Requirements and installation

The standard defines a directory format, not a universal installer. Client-specific discovery paths and installation methods vary.

## Security and privacy

Skills can contain executable scripts and references. Review all bundled files and tool permissions. The experimental `allowed-tools` field should not be treated as a universal sandbox or security boundary.

## Maintenance

- Latest release: Unversioned specification; check upstream for current text
- Last meaningful update: Not checked
- Archived: unknown
- Known issues: Implementations may differ in supported metadata and discovery behavior

## Evidence

- https://agentskills.io/specification
- https://github.com/agentskills/agentskills

## Related entries

- `humanizer`
- `ponytail`
