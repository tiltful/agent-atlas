# Scenario Blender Expert Skills

- **ID:** `scenario-blender-expert-skills`
- **Type:** skill collection
- **Capabilities:** `3d-content-creation`, `game-asset-pipeline`
- **Status:** researching
- **Upstream:** https://github.com/scenario-labs/skills/tree/main/skills/dcc/blender
- **License:** MIT (repository license; inspect any bundled third-party material)
- **Parent repository release:** `skills-v0.64.0` (2026-12-14)
- **Last checked:** 2026-12-18

## What it covers

A family of 15 Agent Skills for Blender 5.2, including a lead expert/router skill and specialists for:

- Sculpting, retopology, UV baking, texturing and shading.
- Hair, rigging, animation, Geometry Nodes, Grease Pencil and hard-surface modeling.
- Lighting, rendering, previs/storyboarding, blockout and export.
- Scene audit, review, topology checks, asset validation, and game-ready export to FBX, GLB, USD and STL.

The family README reports headless test suites on Blender 5.2.1 for its main skills. It also documents limitations: some brush-driven work requires a live Blender window, and certain hair/Grease Pencil operations cannot be scripted.

## Installation and requirements

Use the family README for the current selected-skill command. The specialist folders must be installed side by side because they share scripts from the lead skill.

- Blender 5.2 LTS (family reports tests on 5.2.1).
- For headless tasks, use the documented Blender background execution path.
- Live sculpting/painting operations may require a running Blender window and an MCP bridge.

Install only the skills relevant to the task, not the whole Scenario repository. Pin a reviewed release or commit for repeatable use.

## Compatibility

The upstream uses the Agent Skills format and documents Claude Code/Codex use, plus installation through the Skills CLI. Verify the exact host's skill discovery and local script execution before relying on it; file-format compatibility does not guarantee equivalent runtime behavior.

## Security and data handling

**Atlas security review: not performed.**

The family includes Python scripts that execute through Blender and can alter scenes, render files, and exports. Review selected scripts and dependencies, use a copy of the source project, and approve destructive operations. The underlying Blender MCP integration carries the separate high-impact arbitrary-code warning documented in [Blender Lab MCP Server](../tools/blender-lab-mcp-server.md).

## Evidence

- [Blender family README](https://github.com/scenario-labs/skills/blob/main/skills/dcc/blender/README.md)
- [Canonical skills repository](https://github.com/scenario-labs/skills)
- [MIT license](https://github.com/scenario-labs/skills/blob/main/LICENSE)
- [Latest observed release](https://github.com/scenario-labs/skills/releases/tag/skills-v0.64.0)
- [Agent Skills specification](https://agentskills.io/specification)
