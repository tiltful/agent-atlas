# OpenMontage

> Open-source, instruction-driven media-production system for AI coding assistants, combining local tools and persistence with external image, video, audio, search and storage providers.

- **ID:** `openmontage`
- **Type:** tool
- **Category:** video / multimedia / image-generation / audio / motion-graphics / 3d / creative-automation
- **Capabilities:** `video-production`
- **Status:** researching
- **Upstream:** https://github.com/OpenMontageInc/OpenMontage
- **Reviewed revision:** [`4daa0566053b`](https://github.com/OpenMontageInc/OpenMontage/commit/4daa0566053be270ee6109dee0b0c940bcce7301)
- **License:** AGPL-3.0
- **Last checked:** 2026-12-19

## What it provides

OpenMontage is an instruction-driven video-production system. An external AI coding agent reads pipeline manifests and stage-director skills, discovers local Python tools through the registry, executes media workflows, records checkpoints and presents decisions to the user.

The upstream README advertises 100+ production tools and 60+ provider integrations across video, image, audio, motion graphics, 3D assets, web research and final rendering. The provider guide is actively refreshed; model identifiers, account entitlements and pricing must be rechecked before paid execution.

## Compatibility and installation

The README lists Claude Code, Cursor, Copilot, Windsurf and Codex. Integration is manual: clone the repository, give the agent access to the project, and have it follow `AGENT_GUIDE.md` and `PROJECT_CONTEXT.md`. No dedicated MCP/plugin adapter was found in the reviewed paths.

Prerequisites:

- Python 3.10+
- FFmpeg
- Patched Node.js 22.23.4+, 24.22.1+ or 26.12.1+
- npm and an AI coding assistant with repository/terminal access

Install:

```bash
git clone https://github.com/OpenMontageInc/OpenMontage.git
cd OpenMontage
make setup
```

Provider API keys are optional and are configured in a local `.env` file. The repository's `.gitignore` excludes `.env`, local credentials and generated media/project outputs.

## Security and privacy

**Concerns found — scoped static review.**

- The system can read/write local source/media files, pipeline state and outputs, and invoke Python, Node/npm, FFmpeg, Remotion and other subprocesses.
- Prompts, scripts, reference images, audio/video and generated assets may be sent to configured third-party providers. API keys and service-account credentials are loaded from local environment/.env files.
- Creative approvals are primarily orchestrator instructions: `AGENT_GUIDE.md` explicitly says the external agent owns orchestration and checkpoint policy. The Python tool registry has no central execution/approval wrapper.
- `CostTracker.reserve` does enforce the single-action approval threshold and first-paid-tool approval when invoked, but the default total-budget mode is `warn`, not a hard cap. Direct tool execution can bypass the tracker if the agent skips the documented flow.
- The network guard in `tests/conftest.py` blocks sockets only inside pytest. It is not a production network sandbox, and its documentation says subprocess calls are outside its reach.
- `BaseTool.run_command` uses argument arrays without `shell=True`, which is a positive control.
- The provider guide warns that an API key does not establish entitlement, unpriced calls must not be treated as free, and timed-out paid POSTs should not be blindly resubmitted.

This is a scoped static review, not a formal audit of all 100+ tools/providers. No setup, paid provider request, render or filesystem write was performed.

## License and maintenance

- **AGPL-3.0**. Review its network-copyleft obligations before offering a modified hosted service or redistributing modifications.
- Reviewed main commit: 2026-12-18.
- Repository is not archived; no GitHub release was found.
- Provider/model maps are time-sensitive and require fresh validation before paid execution.

## Evidence

- [Pinned upstream commit](https://github.com/OpenMontageInc/OpenMontage/commit/4daa0566053be270ee6109dee0b0c940bcce7301)
- [README and quick start](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/README.md)
- [AGENT_GUIDE](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/AGENT_GUIDE.md)
- [PROJECT_CONTEXT](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/PROJECT_CONTEXT.md)
- [Provider guide](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/docs/PROVIDERS.md)
- [Configuration](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/config.yaml)
- [Environment template](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/.env.example)
- [Git ignore rules](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/.gitignore)
- [Tool registry](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/tools/tool_registry.py)
- [BaseTool subprocess helper](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/tools/base_tool.py)
- [CostTracker](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/tools/cost_tracker.py)
- [Setup Makefile](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/Makefile)
- [Pytest network guard](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/tests/conftest.py)
- [Network guard tests](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/tests/test_network_guard.py)
- [AGPL-3.0 license](https://github.com/OpenMontageInc/OpenMontage/blob/4daa0566053be270ee6109dee0b0c940bcce7301/LICENSE)
