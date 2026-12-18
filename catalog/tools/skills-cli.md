# Skills CLI

> CLI for discovering and installing open agent skills into supported coding agents.

- **ID:** `skills-cli`
- **Type:** tool
- **Category:** Skills, instructions, and portability / Skill discovery and package managers
- **Status:** researching
- **Upstream:** https://github.com/vercel-labs/skills
- **License:** MIT (as stated by upstream repository metadata)
- **Last checked:** 2026-12-18

## What it does

The Skills CLI is a cross-agent skill discovery and installation tool. Its documented commands can list skills from a source repository, install selected skills, target specific agents, and restore installations from a lockfile. The CLI documents agent-specific installation targets, including examples for Claude Code and OpenCode.

It is an installer and distribution tool, not a guarantee that every skill behaves identically across all supported agents. Agent support and installation paths must be checked against the CLI's current supported-agent list.

## When to use it

- Discovering skills from a Git repository.
- Installing selected skills into one or more supported agents.
- Reproducibly restoring installed skills using the lockfile workflow.
- Avoiding manual copying into agent-specific skill directories.

## When not to use it

- When the target agent is not in the current supported-agent list.
- When a skill relies on agent-specific tools, frontmatter, hooks, or runtime behavior that the target agent does not implement.
- When a repository's skill contents have not been reviewed for safety.

## Compatibility

| Agent | Level | Version / notes | Evidence |
| --- | --- | --- | --- |
| Claude Code | native | Listed as a supported target; verify current CLI matrix | https://github.com/vercel-labs/skills/blob/main/docs/agents.md |
| Codex | native | Listed as a supported target; verify current CLI matrix | https://github.com/vercel-labs/skills/blob/main/docs/agents.md |
| OpenCode | native | Listed as a supported target; verify current CLI matrix | https://github.com/vercel-labs/skills/blob/main/docs/agents.md |
| Other agents | unknown | Check upstream supported-agent list | https://github.com/vercel-labs/skills/blob/main/docs/agents.md |

## Requirements and installation

The upstream project documents use through `npx skills`. Consult the current CLI reference for exact syntax and options:

- https://github.com/vercel-labs/skills
- https://github.com/vercel-labs/skills/blob/main/docs/commands.md
- https://github.com/vercel-labs/skills/blob/main/docs/agents.md

## Security and privacy

Installing a skill places third-party instructions and potentially executable files into agent-visible directories. Inspect the source before installation. Do not use `--all` blindly in security-sensitive repositories. Treat a lockfile as a reproducibility aid, not a security audit.

## Maintenance

- Latest release: Not checked
- Last meaningful update: Not checked
- Archived: unknown
- Known issues: Skill runtime behavior remains agent-dependent

## Evidence

- https://github.com/vercel-labs/skills
- https://github.com/vercel-labs/skills/blob/main/docs/commands.md
- https://github.com/vercel-labs/skills/blob/main/docs/agents.md
