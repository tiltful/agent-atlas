# Skills CLI

> CLI for discovering and installing open agent skills into supported coding agents.

- **ID:** `skills-cli`
- **Type:** tool
- **Category:** Skills, instructions, and portability / Skill discovery and package managers
- **Capabilities:** `skill-discovery`, `skill-portability`
- **Status:** researching
- **Upstream:** https://github.com/vercel-labs/skills
- **License:** MIT
- **Last checked:** 2026-12-18

## What it does

The Skills CLI discovers and installs skill folders from Git repositories, URLs, and local paths. It can target supported agents, restore project skills from a lockfile, check for updates, and manage installed skills.

Upstream documents a large and actively maintained agent-target mapping. The mapping establishes where the CLI writes files; it does not prove that every target implements every optional Agent Skills feature or that runtime behavior is identical.

## When to use it

- Discovering skills from a Git repository.
- Installing selected skills into one or more documented agent targets.
- Reproducibly restoring installed skills using the lockfile workflow.
- Avoiding manual copying into agent-specific skill directories.

## When not to use it

- When the target agent is not in the current supported-agent list.
- When a skill relies on agent-specific tools, frontmatter, hooks, or runtime behavior that the target agent does not implement.
- When a repository's skill contents have not been reviewed for safety.
- When the user expects a lockfile to provide a security audit; it provides reproducibility and content-integrity checks, not a trust assessment.

## Compatibility

The upstream supported-agent mapping includes Claude Code, Codex, OpenCode, Cursor, Gemini CLI, GitHub Copilot, Windsurf, Cline, Roo Code, Goose, OpenHands, Pi, Qwen Code, Kimi Code CLI, Kiro CLI, Mistral Vibe, Zed, Amp, Antigravity, and additional targets.

| Agent | Level | Notes |
| --- | --- | --- |
| Claude Code, Codex, OpenCode, Cursor, Gemini CLI | Adapter | Explicit target mappings; file placement support only |
| GitHub Copilot, Windsurf, Cline, Roo Code, Goose, OpenHands, Pi | Adapter | Explicit target mappings; file placement support only |
| Qwen Code, Kimi Code CLI, Kiro CLI, Mistral Vibe, Zed, Amp, Antigravity | Adapter | Explicit target mappings; file placement support only |

See the complete [upstream supported-agent matrix](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) for target IDs and project/global paths.

## Requirements and installation

- Node.js 22.20 or newer, according to the current upstream README.
- Use `npx skills` and consult the current [CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for exact syntax.
- Prefer targeting only the required skill and agent instead of bulk-installing all skills.

## Security and privacy

**Security review: concerns identified.**

Upstream documents anonymous usage telemetry and security-audit requests. Set `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` to disable those requests.

The CLI downloads third-party skill content and writes it into project- or user-level agent skill directories. Skills may contain executable scripts. Review source, scripts, network behavior, and requested permissions before installation. A content hash and lockfile improve reproducibility but do not certify the source as trustworthy.

## Maintenance

- Latest release: Not pinned in this record
- Last meaningful update: Not pinned
- Archived: No evidence of archival
- Known issues: Runtime behavior remains agent-dependent; supported-target mapping can change upstream

## Evidence

- https://github.com/vercel-labs/skills
- https://github.com/vercel-labs/skills/blob/main/docs/commands.md
- https://github.com/vercel-labs/skills/blob/main/docs/agents.md
- https://github.com/vercel-labs/skills#telemetry
