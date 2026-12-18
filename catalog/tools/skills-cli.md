# Skills CLI

> Vercel's CLI for discovering and installing open agent skills into supported coding-agent targets.

- **ID:** `skills-cli`
- **Type:** tool
- **Category:** Skills, instructions, and portability / Skill discovery and package managers
- **Capabilities:** `skill-discovery`, `skill-portability`
- **Status:** researching
- **Upstream:** https://github.com/vercel-labs/skills
- **License:** MIT
- **Latest release:** v1.11.0 (2026-12-14)
- **Last meaningful update:** 2026-12-17
- **Last checked:** 2026-12-18

## What it does

The Skills CLI discovers skill packages from Git repositories, direct URLs, local paths, and the skills.sh directory. It can select specific skills and target agents, install at project or user scope, create lockfiles with content hashes, restore skills, check/update installed content, and sync skills bundled in npm dependencies.

The latest upstream mapping lists 79 agent IDs. This is a supported file-installation mapping, not proof of equal runtime behavior or feature parity.

## When to use it

- Discovering and selecting skills from a repository or skills.sh.
- Installing selected skills into documented agent-specific directories.
- Restoring or updating project skills through the lockfile workflow.
- Avoiding manual file copying across multiple agent hosts.

## When not to use it

- When the target agent or exact product surface is not in the current upstream mapping.
- When a skill relies on agent-specific tools, frontmatter, hooks, or runtime behavior the target does not implement.
- When the source skill has not been reviewed.
- When reproducibility is being mistaken for provenance or security assurance.

## Compatibility

Upstream explicitly lists 79 agent IDs and documents project/global paths in the [supported-agent matrix](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). The current matrix includes Claude Code, Codex, OpenCode, Cursor, Gemini CLI, GitHub Copilot, Windsurf, Cline, Roo Code, Goose, OpenHands, Pi, Kiro CLI, Qwen Code, Zed, Amp, Antigravity, and many others.

The upstream feature matrix separately documents differences in optional fields and hooks. A target mapping confirms that the CLI can place files; it does not confirm that the target executes every skill feature. Verify the exact target ID, path, scope, and runtime behavior.

## Requirements and installation

- Node.js >= 22.20.0.
- Install through `npx skills`; use the current [CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for exact syntax.
- Example: `npx skills add owner/repo --skill selected-skill --agent claude-code`.
- Prefer named skills and explicit agent targets over bulk installation.
- Review the resulting file and lockfile diffs before accepting them.

## Permission classes

`filesystem-write`, `network-egress`, `external-data-transfer`

## Data flows

| Direction | Data | Recipient / purpose |
| --- | --- | --- |
| Inbound | Selected skill files, optional scripts/assets, repository metadata | Written to the chosen project/user skill directory and lockfile |
| Outbound | Source ID, skill names, target agents, CLI version, sanitized public skill-file URLs | skills.sh anonymous telemetry; optional via documented opt-out |
| Outbound | Public repository ID and selected skill slugs | skills.sh security-audit lookup; optional via documented opt-out |

## Security and privacy

**Security review:** concerns found for v1.11.0, reviewed 2026-12-18. Scope: package metadata, official installation/agent-mapping docs, telemetry and audit request implementations, install/write behavior, and opt-out. This is not a full source, dependency, or runtime audit.

The CLI downloads third-party content and writes it into project- or user-level agent skill directories. A skill may contain executable scripts or instructions that influence agent behavior. Review the selected skill's files, scripts, external calls, and required permissions.

Upstream documents anonymous usage telemetry and security-audit requests. Telemetry may include source identifiers, skill names, target agents, and sanitized public skill-file URLs. The documented opt-out is `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1`; this also disables the security-audit requests. The CLI queries skills.sh for audit data sourced from Gen Agent Trust Hub, Socket, and Snyk.

The lockfile's content hashes support reproducibility and detection of local changes; they do not prove that the original skill is trustworthy or safe.

## Maintenance

- Latest published release: v1.11.0, published 2026-12-14.
- Latest observed main-branch commit: 2026-12-17.
- Archived: no.
- Package engine: Node.js >=22.20.0.

## Evidence

- [Canonical repository](https://github.com/vercel-labs/skills)
- [v1.11.0 release notes](https://github.com/vercel-labs/skills/releases/tag/v1.11.0)
- [Supported agent and feature matrix](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)
- [CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
- [Telemetry implementation](https://github.com/vercel-labs/skills/blob/main/src/utils/telemetry.ts)
- [Security-audit implementation](https://github.com/vercel-labs/skills/blob/main/src/security/audit.ts)
