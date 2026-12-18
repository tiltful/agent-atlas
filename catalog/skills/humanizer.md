# Humanizer

> A portable writing skill that rewrites English prose to sound more natural and closer to the writer's voice.

- **ID:** `humanizer`
- **Type:** skill
- **Category:** Writing, documents, and communication / Humanization and natural writing
- **Capabilities:** `writing-editing`
- **Status:** researching
- **Upstream:** https://github.com/blader/humanizer
- **License:** NOASSERTION (verify from upstream license files before recommendation)
- **Last checked:** 2026-12-18

## What it does

Humanizer is an agent skill focused on removing common AI-writing patterns while preserving the original meaning. The upstream project provides a `SKILL.md` and describes itself as a reusable skill rather than a standalone text-generation service.

## When to use it

- Editing AI-assisted drafts that sound generic or formulaic.
- Reviewing prose for repetitive structures, inflated claims, filler, and unnatural phrasing.
- Rewriting text while preserving its facts and intent.

## When not to use it

- As a substitute for factual review or source verification.
- When the task requires a strict legal, scientific, or editorial style without first checking the skill's behavior.
- For Russian-language editing until Russian-specific quality has been tested. Do not assume English-language heuristics transfer cleanly.

## Compatibility

| Agent | Level | Version / notes | Evidence |
| --- | --- | --- | --- |
| Skills-compatible agents | adapter | Distributed as an Agent Skill; exact client support depends on the installer and host | https://github.com/blader/humanizer |
| Other agents | unknown | Verify skill discovery and frontmatter support | https://agentskills.io/specification |

## Requirements and installation

See the upstream README for current installation instructions. The project currently documents installation through the Skills CLI and GitHub CLI. Verify the command and target agent before running it.

## Security and privacy

The skill is primarily instruction content. Review any scripts or additional files in the selected upstream revision before installation. Do not provide private writing samples unless the user intends to share them with the agent.

## Maintenance

- Latest release: Not checked
- Last meaningful update: Upstream repository shows active updates; exact release metadata not checked
- Archived: unknown
- Known issues: Russian-language behavior not verified

## Evidence

- https://github.com/blader/humanizer
- https://github.com/blader/humanizer/blob/main/SKILL.md

## Related entries

- `agent-skills-specification`
- `ponytail`
