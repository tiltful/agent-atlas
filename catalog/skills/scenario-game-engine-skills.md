# Scenario Game Engine Expert Skills

- **ID:** `scenario-game-engine-skills`
- **Type:** skill collection
- **Capabilities:** `game-development`, `game-asset-pipeline`
- **Status:** researching
- **Upstream:** https://github.com/scenario-labs/skills/tree/skills-v0.64.0/skills/game-engines
- **License:** MIT
- **Parent repository release:** `skills-v0.64.0` (2026-12-14)
- **Reviewed commit:** `ba5474f9524b504f77834029e88bc6eac863325d`
- **Last checked:** 2026-12-19

## What it covers

The pinned repository contains 52 Agent Skills across four engine families:

| Engine | Skills | Target / upstream evidence |
| --- | ---: | --- |
| Godot | 14 | Godot 4.7.2; upstream reports live testing across desktop, web, Android and iOS export workflows. |
| Unity | 14 | Unity 6.3 LTS / 6000.3.21f1; upstream reports 447 live tests on macOS, with some device/store workflows not run. |
| Unreal Engine | 10 | Unreal Engine 5.8; upstream explicitly says the engine was not installed and in-engine calls were not run. |
| Roblox Studio | 14 | Roblox Studio 0.743; upstream reports live tests on macOS. |

The skills cover gameplay, architecture, rendering, animation, UI, multiplayer, performance, asset pipelines, automation, and engine-specific workflows. They are instructions and local tooling, not game engines or editor plugins.

## Installation and requirements

Install only the selected engine family. Keep sibling specialists side by side because they import shared scripts from their lead skill. Use the engine family's README for exact prerequisites.

For repeatability, pin the Skills CLI and repository commit rather than installing mutable `main`:

```bash
npx skills@1.7.4 add scenario-labs/skills#ba5474f9524b504f77834029e88bc6eac863325d --skill <selected-engine-family-skills>
```

Engine requirements differ: Godot 4.7.2, Unity 6.3 LTS (including Unity Hub sign-in for Personal licensing), Unreal 5.8, or Roblox Studio 0.743. Optional tooling includes Python, export templates, test frameworks, and platform SDKs.

## Compatibility and validation limits

- Upstream test reports are not Atlas reproductions.
- Godot live suites are reported on macOS; Windows evidence is more limited.
- Unity live tests are reported on macOS; some device/store/signing flows are explicitly not run.
- Roblox live tests are reported on macOS only and used local places that were never published; publishing, Open Cloud, Marketplace/UGC uploads, and Windows were not tested.
- Unreal 5.8 is not verified in-engine according to its own README. Its Python runner and protocol checks are offline tests using fake Unreal modules; treat all in-engine paths as unverified until tested in the target engine.
- Do not infer equal quality or validation depth across the four families.

## Security and data handling

**Atlas review: concerns found; representative source inspection only.**

The skills include local Python/tooling modules and scripts that launch engine processes, inspect or modify projects, run tests/builds, and write logs or exports. The inspected runner modules use subprocess argument arrays; this is not an OS sandbox. Agent Skills instructions do not enforce tool permissions or approval gates.

Roblox Studio automation is a separate live process path. Upstream live tests used local places that were never published; Open Cloud, publishing, Marketplace/UGC uploads, and Windows were not tested. The Roblox lead skill explicitly states that adding files to a shipped game uploads them to Roblox and requires the user's approval. Review the selected family and scripts, use a project copy, and approve external publishing separately. The full 52-skill collection was not audited.

## Evidence

- [Pinned Godot family](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/game-engines/godot/README.md)
- [Pinned Unity family](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/game-engines/unity/README.md)
- [Pinned Unreal family](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/game-engines/unreal/README.md)
- [Pinned Roblox family](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/game-engines/roblox/README.md)
- [Godot runner](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/game-engines/godot/scenario-godot-expert/scripts/gd_run.py)
- [Unity runner](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/game-engines/unity/scenario-unity-expert/scripts/ut_run.py)
- [Unreal runner](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/game-engines/unreal/scenario-unreal-expert/scripts/ue_run.py)
- [Roblox runner](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/skills/game-engines/roblox/scenario-roblox-expert/scripts/rbx_run.py)
- [MIT license](https://raw.githubusercontent.com/scenario-labs/skills/ba5474f9524b504f77834029e88bc6eac863325d/LICENSE)
- [Reviewed release](https://github.com/scenario-labs/skills/releases/tag/skills-v0.64.0)
