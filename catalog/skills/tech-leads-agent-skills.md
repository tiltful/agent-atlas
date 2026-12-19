# Tech Leads Club Agent Skills

- **ID:** `tech-leads-agent-skills`
- **Type:** Skill registry, npm installer and MCP server
- **Capabilities:** `security-review`, `secure-coding`, `code-quality`, `testing`, `skill-discovery`, `workflow-automation`
- **Status:** Researching
- **Upstream:** https://github.com/tech-leads-club/agent-skills
- **Reviewed revision:** [`790fa0e270b0`](https://github.com/tech-leads-club/agent-skills/commit/790fa0e270b08398d381de1d759c1883d7daf810)
- **License:** MIT for the software engine; CC-BY-4.0 for first-party skills; third-party skills retain original licenses

## What it provides

A registry of **97 skills across 15 categories**, a CLI installer for **19 documented agent targets**, and a separate MCP server with progressive-disclosure tools: `search_skills`, `read_skill`, `fetch_skill_files` and `prepare_skill_files`.

The catalog includes architecture, secure coding, cloud, development, GTM, performance, browser automation, Jira/GitHub workflows and security threat modeling.

## Compatibility and installation

- **CLI:** `npx @tech-leads-club/agent-skills`; select agents and local/global scope. Copy mode is recommended; symlink mode is optional.
- **MCP:** `@tech-leads-club/agent-skills-mcp`, available to MCP-compatible clients.
- **Claude Code marketplace:** one plugin, `agent-skills-mcp`.
- **Cursor marketplace:** one plugin, `agent-skills`.
- The CLI documents 19 agent targets, including Codex, Claude Code, Cursor, Cline, GitHub Copilot, OpenCode and Gemini CLI.

The checked-in MCP example uses `@latest`. The catalog also resolves npm's `latest` tag and refreshes it periodically. For reproducible behavior, pin the MCP package version and set `SKILLS_CDN_REF` to an explicit catalog version.

## Security review

<badge color="danger">High-risk static findings</badge>

**Two path-confinement gaps require attention. Neither was dynamically exploited.**

### 1. MCP skill-name path traversal

The MCP registry schema validates `name` as a string but does not enforce the same slug pattern used by the catalog generator. `prepare_skill_files` passes that registry name to `getSkillStagingDir()`, which joins it into the cache path. `pruneSupersededRevisions()` uses the same name as a cleanup root and recursively removes stale child directories.

The file-path validator rejects traversal in `file_paths`, but it does not validate the skill name. The content hash covers sorted file paths and bytes, not the skill name or registry metadata.

**Impact:** if a compromised/malicious catalog package supplies a traversal name, MCP staging can write outside `~/.cache/agent-skills-mcp`, and the cleanup step can remove stale subdirectories under the escaped location. Current published names are slug-safe; this is a conditional supply-chain risk, not an observed malicious catalog entry.

### 2. CLI ancestor-symlink escape

The CLI's `isPathSafe()` uses `path.resolve()`, which normalizes path strings but does not resolve filesystem symlinks. The installer checks the destination lexically, then copy mode removes/creates/copies through the parent path. It checks the final destination link but does not establish that ancestor directories such as a project-local `.agents/skills` are not symlinks to an external location.

**Impact:** a project-controlled symlink in an agent target directory could redirect installation/removal outside the project. Existing tests cover lexical traversal and final symlink cases, but not symlinked ancestors.

### Other security observations

- `SECURITY.md` says the MCP server never reads or writes local files. That is inaccurate: `prepare_skill_files` writes verified files to `~/.cache/agent-skills-mcp` and the server prunes stale cache revisions. The tool correctly declares `readOnlyHint: false`, but `destructiveHint: false` does not describe the cleanup side effect.
- `SECURITY.md` also says `resolve()` eliminates symlinks; it does not. A separate symlink guard exists, but it does not validate ancestor symlinks.
- The Snyk allowlist has **45 entries and no expiry dates**. Exceptions match only `skill + code`, so a new instance of the same rule in that skill can remain suppressed.
- CI runs `uvx --refresh snyk-agent-scan@latest` with `SNYK_TOKEN` in the child environment. The scanner version is not pinned.
- Fork PRs skip the normal Snyk scan. The project documents a Merge Queue requirement for scanning fork PRs, but repository branch-protection settings were not verified.
- The release workflow declares `contents: write`, `id-token: write`, `issues: write` and `pull-requests: write` at workflow scope.
- MCP defaults to mutable npm `latest` for both server and catalog; `SKILLS_CDN_REF` is an optional pin. Content hashes verify skill file bytes against the fetched registry, not the authenticity of registry metadata.

### Positive controls

- The CLI has a lockfile, content hashes, an audit log and a `--force` removal path that is audit-logged.
- MCP validates declared file paths, verifies file bytes before staging, writes files mode `0600` without the executable bit, and keeps old revisions for a grace period.
- The registry generator slugifies current skill names; all 97 names in the inspected published registry match the slug pattern.
- `skill-scripts.yml` runs every discovered `selftest.py` on Ubuntu, macOS and Windows.
- The release workflow runs structural validation and Snyk scanning when secrets are available; release publication is gated through a `publish` environment.

No malicious skill payload was established. This is a static, scoped review; no installer, MCP server, Snyk scanner, skill script or path traversal scenario was executed.

## Licensing

- Software engine (CLI, scripts, tools): MIT.
- Maintainer-authored skills: CC-BY-4.0 unless otherwise stated.
- Third-party skills: original licenses and attribution are retained.

Do not infer a single license for every skill from the root LICENSE.

## Maintenance and provenance

- Default-branch HEAD inspected: `790fa0e270b08398d381de1d759c1883d7daf810` (2026-12-14).
- Repository archived: no.
- GitHub published releases: none returned on 2026-12-19.
- Pinned package versions: CLI 1.6.3, catalog 0.17.28, MCP 0.1.12.

## Evidence

- [Pinned README](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/README.md)
- [Pinned security model](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/SECURITY.md)
- [Pinned MCP registry schema](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/mcp/src/registry.ts)
- [Pinned MCP staging implementation](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/mcp/src/staging.ts)
- [Pinned MCP prepare tool](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/mcp/src/tools/prepare-tool.ts)
- [Pinned CLI installer](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/libs/core/src/lib/services/installer.service.ts)
- [Pinned CLI path utilities](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/libs/core/src/lib/utils.ts)
- [Pinned Snyk scanner](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/skills-catalog/src/scan-skills.ts)
- [Pinned scanner allowlist](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/skills-catalog/security-scan-allowlist.yaml)
- [Pinned CI/CD workflow](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/.github/workflows/release.yml)
- [Pinned root license](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/LICENSE)

Last checked: 2026-12-19.
