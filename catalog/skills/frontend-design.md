# Frontend Design

> Anthropic's instruction skill for building distinctive, intentional frontend interfaces rather than generic template-like UI.

- **ID:** `frontend-design`
- **Type:** skill
- **Category:** Frontend, UI, and design engineering / Design systems and interface implementation
- **Capabilities:** `ui-design`, `frontend-engineering`
- **Status:** researching
- **Upstream:** https://github.com/anthropics/skills/tree/main/skills/frontend-design
- **License:** Apache-2.0 (the skill directory's `LICENSE.txt`)
- **Last checked:** 2026-12-19

## What it does

The skill guides an agent through deliberate visual direction, typography, color, layout, motion, interface copy, and critique. Its process asks the agent to create a compact design plan, review that plan against the actual brief, implement it, and critique the result. It also calls out responsive behavior, visible keyboard focus, reduced-motion preferences, and visual accessibility.

This is a design-oriented implementation skill, not a substitute for user research, accessibility testing, or independent visual QA.

## When to use it

- Creating a landing page or product interface from a concrete brief.
- Reworking an interface that looks generic or interchangeable.
- Establishing visual direction before implementation.
- Improving typography, hierarchy, layout, and purposeful motion.

## When not to use it

- For user research, competitor analysis, or market validation.
- As a substitute for accessibility audits, usability testing, or a real design review.
- When the product's brand system is fixed and the skill would override it.

## Compatibility

| Agent | Level | Version / notes | Evidence |
| --- | --- | --- | --- |
| Claude Code | native | Official marketplace documents the `example-skills` plugin containing `frontend-design`; runtime not tested | https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/README.md |
| Other Agent Skills-compatible clients | unknown | No general cross-client compatibility claim established by the reviewed upstream sources | https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md |

## Requirements and installation

The documented Claude Code route is:

```text
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

The marketplace manifest includes `./skills/frontend-design` in the `example-skills` plugin. Installation was not executed as part of this review.

- [Pinned upstream README](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/README.md)
- [Pinned marketplace manifest](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/.claude-plugin/marketplace.json)

## Security and privacy

Scoped static review of the pinned skill directory found only `SKILL.md` and `LICENSE.txt`; no scripts, binaries, hooks, MCP configuration, package lifecycle commands, or network endpoints are present. The skill itself grants no tools or permissions. It guides the host agent to inspect project context and implement frontend code, so any file access or screenshot tooling remains subject to the host's existing permissions and approval settings.

No outbound data flow is declared by the reviewed skill. This is not a host-runtime test or a formal security audit.

## Maintenance

- Latest GitHub release: None listed at review time
- Latest change to `SKILL.md`: 2026-09-03 ([commit](https://github.com/anthropics/skills/commit/41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f))
- Repository archived: no
- Known limitation: visual quality still depends on the model, brief, assets, and iteration; no independent output-quality benchmark was reviewed.

## Evidence

- [Pinned upstream README](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/README.md)
- [Pinned skill instructions](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md)
- [Pinned Apache-2.0 license](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/LICENSE.txt)
- [Pinned Claude Code marketplace manifest](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/.claude-plugin/marketplace.json)
- [Skill file history](https://api.github.com/repos/anthropics/skills/commits?path=skills/frontend-design/SKILL.md&per_page=10)
- [Repository metadata](https://api.github.com/repos/anthropics/skills)

## Related entries

- `ui-ux-pro-max`
- `marketingskills`
