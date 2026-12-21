# Optional examples

This directory contains specialized worked examples that demonstrate how an agent can combine Atlas capabilities for a particular workflow.

These examples are intentionally outside the core discovery path. They do not define Atlas's primary audience, prescribe a fixed bundle, or imply that the referenced components are verified. The consuming agent must re-evaluate the user's task, project, host, permissions, and current upstream evidence.

## Core preparation fixtures

These JSON files are schema examples for the primary task-to-agent handoff, not optional workflow bundles:

- [Host-neutral task brief](task-brief.example.json)
- [Observed project/host inventory](environment-inventory.example.json)
- [Illustrative preparation plan](preparation-plan.example.json)

Replace every host/project fact with current observations before using the planner. The examples contain no credentials or private project data.

## Task-domain fixtures

[Six host-neutral task briefs](task-briefs/README.md) cover backend, frontend, DevOps, research, design, and security work. They are schema-validated and map their requirements to the controlled capability vocabulary. They describe task outcomes and constraints only. CI also runs them through the planner with minimal synthetic host inventories and validates the resulting plans; this is a contract test, not an observed project inventory or live host-acceptance result.

## Reusable skills

- [Anti-Slop Design](skills/anti-slop-design/SKILL.md) — a portable design workflow for avoiding generic AI-generated UI patterns while preserving product context, brand intent, accessibility, and implementation constraints.
- [Clear Technical Communication](skills/clear-technical-communication/SKILL.md) — an ASD-STE100-inspired, context-aware writing method for procedures, team instructions, customer emails, and technical documentation. Uses a natural 80%-intensity default; it does not claim formal standard compliance.

## Specialized examples

- [Product opportunity research workflow](workflows/product-opportunity-research.md) — a focused workflow for customer/competitor research and product validation.
- [Founder / Product / Growth profile](profiles/founder-product-growth.yaml) — an experimental profile referencing current catalog IDs.

Use [the contextual skill selection guide](../docs/contextual-skill-selection.md) to decide when an optional skill is relevant. Do not apply every skill to every task.

Add examples only when they demonstrate a reusable pattern without narrowing the universal core.
