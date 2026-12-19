# Scenario Blender Expert Skills

- **ID:** `scenario-blender-expert-skills`
- **Type:** skill collection
- **Capabilities:** `3d-content-creation`, `game-asset-pipeline`
- **Status:** researching
- **Upstream:** https://github.com/scenario-labs/skills/tree/skills-v0.64.0/skills/dcc/blender
- **License:** MIT
- **Parent repository release:** `skills-v0.64.0` (2026-12-14)
- **Reviewed commit:** `ba5474f9524b504f77834029e88bc6eac863325d`
- **Last checked:** 2026-12-19

## What it covers

A family of 15 Agent Skills for Blender 5.2: a lead expert/router plus specialists for sculpting, retopology, UV baking, texturing/shading, hair, rigging, animation, previs/storyboarding, Geometry Nodes, lighting/rendering, Grease Pencil, hard-surface modeling, blockout, and engine-ready export.

The family README reports 12 headless test suites passing on Blender 5.2.1. It separately describes live validation for blockout and export. The README's blind-graded scenario results and test figures are upstream maintainer claims, not Atlas reproductions.

## Installation and requirements

Install only the skills relevant to the task. The family README supplies the complete named-skill command; sibling folders must be installed side by side because specialists import shared scripts from the lead skill.

- Blender 5.2 LTS (upstream reports tests on 5.2.1).
- Headless Blender for batch checks and automation.
- A live Blender window for real sculpt/paint brushes and other GUI-only operations.
- An MCP bridge may be required for live GUI workflows; the Scenario Blender Plugin uses its own local MCP server and is not the same integration as Blender Lab MCP.

For reproducible installation, pin both Skills CLI 1.7.4 and the reviewed commit:

```bash
npx skills@1.7.4 add scenario-labs/skills#ba5474f9524b504f77834029e88bc6eac863325d --skill scenario-blender-expert scenario-blender-animation scenario-blender-blockout scenario-blender-export scenario-blender-geometry-nodes scenario-blender-grease-pencil scenario-blender-hair scenario-blender-hard-surface scenario-blender-lighting-rendering scenario-blender-previs-storyboard scenario-blender-retopology scenario-blender-rigging scenario-blender-sculpting scenario-blender-texturing-shading scenario-blender-uv-baking
```

## Compatibility and limitations

- The family targets Blender 5.2 LTS and reports tests on 5.2.1.
- Some operations need a live GUI session; headless mode is not feature parity.
- The upstream README says hair-curve and Grease Pencil draw strokes cannot be scripted, and procedural retopology still needs human review on the finest face loops.
- Keep the lead skill and sibling specialists together because their scripts are shared.

## Security and data handling

**Atlas review: concerns found; representative source inspection only.**

These are Agent Skills plus local Python scripts, not a sandbox or permission broker. Selected scripts run in Blender, modify scene data, render and write files, and can launch a background Blender process for export round-trip checks. The inspected `bx_export.py` subprocess call uses an argv list rather than `shell=True`, but this does not constrain the Python code executed inside Blender.

Review selected scripts and dependencies, use a copy of the project, and approve writes/builds/exports. The full 15-skill family was not audited.

## Evidence

- [Pinned Blender family README](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/dcc/blender/README.md)
- [Pinned lead skill](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/dcc/blender/scenario-blender-expert/SKILL.md)
- [Scene audit module](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/dcc/blender/scenario-blender-expert/scripts/bx_audit.py)
- [Review module](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/dcc/blender/scenario-blender-expert/scripts/bx_review.py)
- [Export module](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/dcc/blender/scenario-blender-export/scripts/bx_export.py)
- [MIT license](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/LICENSE)
- [Reviewed release](https://github.com/scenario-labs/skills/releases/tag/skills-v0.64.0)
- [Agent Skills specification](https://agentskills.io/specification)
