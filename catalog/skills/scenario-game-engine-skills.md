# Scenario Game Engine Expert Skills

- **ID:** `scenario-game-engine-skills`
- **Type:** skill collection
- **Capabilities:** `game-development`, `game-asset-pipeline`
- **Status:** researching
- **Upstream:** https://github.com/scenario-labs/skills/tree/main/skills/game-engines
- **License:** MIT (repository license; inspect any bundled third-party material)
- **Parent repository release:** `skills-v0.64.0` (2026-12-14)
- **Last checked:** 2026-12-18

## What it covers

Engine-specific Agent Skills for four ecosystems:

| Engine | Main coverage | Upstream verification note |
| --- | --- | --- |
| Godot 4.7 | 2D/3D worlds, gameplay, architecture, animation, audio, multiplayer, shaders, rendering, UI, performance, export and automation | Family README reports live runs in Godot 4.7.2 across desktop, web, Android and iOS export workflows. |
| Unity 6.3 LTS | 2D, gameplay, architecture, animation, mobile, rendering, shaders, UI, VFX, world building, performance and pipeline automation | Family README reports live tests on Unity 6000.3.21f1 on macOS, with some platform/store workflows not tested. |
| Unreal Engine 5.8 | Gameplay, animation, cinematics, materials, lighting, VFX, world building, performance and pipeline automation | Important: the family README explicitly says the skills have not yet been run inside Unreal Engine; current checks are offline and use fake Unreal modules. |
| Roblox Studio | Luau, gameplay, networking, data, assets, animation, environment, UI, VFX/audio, monetization and performance | Family README reports live tests on Roblox Studio 0.743. |

This is a set of focused skills, not a game engine, plugin runtime, or replacement for each engine's official documentation.

## Installation and requirements

Use the selected engine family's README to install only the relevant skills. The skills CLI examples install named skill families; keep sibling skills together where their scripts share modules.

Requirements differ by engine. Install the matching engine/editor and verify the version stated in the selected family README. Do not treat the repository's newest release as proof that all skills target the same engine version.

## Compatibility

Upstream documents Agent Skills and direct use with Claude Code/Codex, and provides a Skills CLI path for additional hosts. Verify exact host support, filesystem path, engine version, and script execution permissions. The quality and validation evidence differs by engine; in particular, Unreal is not yet verified in-engine according to its own README.

## Security and data handling

**Atlas security review: not performed.**

Skills may include Python/tooling modules, scripts, editor automation, and instructions to modify project files or engine state. Inspect the selected family before running it, work on a backup or disposable branch, and approve writes/builds/exports. Never pre-approve shell execution solely because the package is distributed as a skill.

## Evidence

- [Game engine skills index](https://github.com/scenario-labs/skills/tree/main/skills/game-engines)
- [Godot family](https://github.com/scenario-labs/skills/blob/main/skills/game-engines/godot/README.md)
- [Unity family](https://github.com/scenario-labs/skills/blob/main/skills/game-engines/unity/README.md)
- [Unreal Engine family](https://github.com/scenario-labs/skills/blob/main/skills/game-engines/unreal/README.md)
- [Roblox Studio family](https://github.com/scenario-labs/skills/blob/main/skills/game-engines/roblox/README.md)
- [MIT license](https://github.com/scenario-labs/skills/blob/main/LICENSE)
- [Latest observed release](https://github.com/scenario-labs/skills/releases/tag/skills-v0.64.0)
- [Agent Skills specification](https://agentskills.io/specification)
