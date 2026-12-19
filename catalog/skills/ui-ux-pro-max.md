# UI/UX Pro Max

> NextLevelBuilder's UI/UX design intelligence skill with local searchable design data, design-system generation and CLI adapters for multiple AI coding assistants.

- **ID:** `ui-ux-pro-max`
- **Type:** skill
- **Category:** ui-design / design-systems / ux
- **Capabilities:** `ui-design`
- **Status:** researching
- **Upstream:** https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- **Reviewed revision:** [`8e8e3f932252`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/commit/8e8e3f93225267bf1e3fc11809c111a8e289f943)
- **Skill/plugin version:** `2.15.0`
- **CLI package version:** `2.5.0`
- **License:** MIT
- **Last checked:** 2026-12-19

## What it provides

The repository bundles searchable design intelligence for UI styles, color palettes, typography, UX/accessibility guidelines, charts and technology stacks. It includes a Python search/design-system generator and an npm CLI that installs assistant-specific skill files, data and scripts.

The upstream metadata advertises 80 UI styles, 194 color palettes, 74 font pairings, 141 UX guidelines and 25 chart types. There is inventory drift: the Python `STACK_CONFIG` contains 23 stacks, while the README/release/skill.json describe 22; the plugin manifest and AGENTS.md describe 23. The skill.json lists 20 platforms, while the CLI supports 26 concrete platform types.

## Compatibility and installation

- **Claude Code:** official plugin marketplace and bundled skills.
- **Codex, Cursor, Windsurf, Copilot, Kiro, Gemini CLI, OpenCode and others:** CLI-generated adapters.
- **CLI install:** `npx ui-ux-pro-max-cli init --ai <platform>`.
- **Global install:** `npm install -g ui-ux-pro-max-cli`, then `uipro init --ai <platform> --global`.

Node/npm is required for the CLI; Python 3 is required for the bundled search/design-system scripts. The default installer uses assets bundled in the npm package and does not require a GitHub PAT. A PAT is optional for higher public GitHub API rate limits.

The skill/plugin release is `2.15.0`; the npm CLI has its own version `2.5.0`. These are separate release tracks.

## Security and privacy

**Concerns found — scoped static review.**

- The CLI accepts an optional GitHub PAT as `--token` for versions/update (and init, where the default bundled-template path does not use it). Passing a token on the command line exposes it to shell history or process-argument inspection. Prefer `UI_PRO_MAX_GITHUB_TOKEN` in the environment. The CLI also falls back to `GITHUB_TOKEN`; upstream warns that CI may inject a broadly privileged token.
- `uipro init --force` overwrites generated skill files. Use the supported `--dry-run` preview first when installing into an existing project.
- `uipro uninstall` removes the generated platform directories/files it recognizes. Review the target and platform before running it.
- The legacy ZIP extraction helper interpolates paths into shell/PowerShell command strings. Its `legacy` option is not exposed by the current public CLI entrypoint, so this path is not reachable through documented commands; it should be hardened before being re-exposed.
- Design-system persistence sanitizes project/page names with `safe_slug` and writes files atomically. Default persistence does not overwrite an existing MASTER.md; explicit `--force` does.
- `uipro update` validates the release version and invokes npm with an explicit argument array; on Windows it uses the shell only to launch `npm.cmd`.

The default skill search reads bundled local data. No external MCP server, remote LLM call or design-query upload was found in the reviewed paths. This is a scoped static review, not a formal security audit.

## Maintenance

- Latest GitHub skill/plugin release: `v2.15.0`, published 2026-08-13.
- Reviewed main commit: 2026-12-19.
- CLI package version: `2.5.0`.
- Upstream CI validates CSV/semantic data, runs Python tests and relevance evaluation, performs domain/stack smoke tests, checks asset synchronization, typechecks and builds.

## Evidence

- [Pinned upstream commit](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/commit/8e8e3f93225267bf1e3fc11809c111a8e289f943)
- [README](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/README.md)
- [MIT license](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/LICENSE)
- [Skill metadata](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/skill.json)
- [Claude plugin manifest](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/.claude-plugin/plugin.json)
- [CLI package metadata](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/cli/package.json)
- [CLI entrypoint](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/cli/src/index.ts)
- [CLI init command](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/cli/src/commands/init.ts)
- [CLI update command](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/cli/src/commands/update.ts)
- [Platform template installer](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/cli/src/utils/template.ts)
- [Legacy ZIP extraction helper](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/cli/src/utils/extract.ts)
- [GitHub release/token helper](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/cli/src/utils/github.ts)
- [Uninstall command](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/cli/src/commands/uninstall.ts)
- [Local search script](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/src/ui-ux-pro-max/scripts/search.py)
- [Design-system persistence](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/src/ui-ux-pro-max/scripts/design_system.py)
- [Stack configuration](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/src/ui-ux-pro-max/scripts/core.py)
- [Security policy](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/SECURITY.md)
- [Upstream CI](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/.github/workflows/tests.yml)
