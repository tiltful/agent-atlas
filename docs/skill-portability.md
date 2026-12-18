# Skill portability

Portability has several layers. Agent Atlas must record them separately rather than using a single "cross-agent" badge.

## Portability layers

1. **Content portability** — the instructions are plain text and can be read by another model.
2. **Format portability** — the target recognizes the skill's metadata and directory structure.
3. **Discovery portability** — the target automatically finds the skill in a supported location.
4. **Tool portability** — referenced tools, commands, MCP servers, and permissions exist in the target.
5. **Behavioral portability** — the workflow produces equivalent results in the target agent.
6. **Operational portability** — installation, updates, removal, and lockfile behavior are supported.

A skill can pass the first two layers and still fail at runtime because it depends on a host-specific tool or hook.

## Standards and tooling

- [Agent Skills Specification](https://agentskills.io/specification) defines a common directory format centered on `SKILL.md`.
- [Vercel Skills CLI](https://github.com/vercel-labs/skills) provides discovery and installation into documented agent targets.
- Agent-specific formats and conventions must be documented in the relevant adapter.

## Required compatibility reporting

For each skill, record:

- Format recognized by the target
- Discovery/install path
- Unsupported metadata fields
- Required tools and permissions
- External dependencies
- Hooks, commands, or agent-specific assumptions
- Whether behavior was tested or only inferred

## Conversion policy

Do not claim automatic conversion unless a maintained converter actually transforms the relevant format and semantics. Copying a `SKILL.md` file into another directory is installation, not necessarily conversion.

When adapting a skill:
- Preserve its license and attribution.
- Keep upstream provenance.
- Make agent-specific changes explicit.
- Avoid silently removing security constraints or tool requirements.
- Test the adapted skill on representative tasks.
