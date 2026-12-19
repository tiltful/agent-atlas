# UI UX Pro Max

> Local design-intelligence database plus a multi-host installer and optional companion tools.

- **ID:** `ui-ux-pro-max`
- **Type:** skill collection
- **Category:** UI design / design systems / UX
- **Capabilities:** `ui-design`, `frontend-engineering`, `web-performance`, `mobile-development`, `workflow-automation`, `testing`, `browser-automation`, `skill-portability`, `agent-platform`
- **Status:** Researching
- **Upstream:** https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- **Reviewed revision:** [`8e8e3f932252`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/commit/8e8e3f93225267bf1e3fc11809c111a8e289f943)
- **Plugin version:** 2.15.0
- **CLI package version:** 2.5.0
- **Latest GitHub release:** v2.15.0 (2026-08-13)
- **License:** MIT
- **Last checked:** 2026-12-19

## What it provides

The repository has seven canonical skills: `ui-ux-pro-max`, `ui-styling`, `design-system`, `brand`, `design`, `slides` and `banner-design`. Six companion skills are mirrored into the CLI bundle; the core skill is generated separately from templates.

The core search engine reads bundled local CSV data and provides:

- 80 searchable UI styles (51 marked active).
- 194 palettes and 74 font pairings.
- 141 UX guidelines.
- 25 chart types and 23 stack guides.

There is a metadata mismatch: the plugin manifest says 23 stacks, while the marketplace description says 22.

## Compatibility

Claude Code has a native plugin/marketplace manifest. The `uipro` CLI also provides host-specific file layouts for Codex, Cursor, Windsurf, Antigravity, GitHub Copilot, Gemini CLI, Kiro, OpenCode, Roo Code, Qoder, Trae, Continue, CodeBuddy, Droid, KiloCode, Warp, Augment, CodeWhale, ZCode, Kimi, MiniMax, Amazon Q, OpenClaw and AutoClaw.

The CLI enum contains **25 named host IDs plus `universal` and `all`**. The CLI README documents only 12 host commands, so the remaining identifiers are code-level support declarations rather than individually documented or runtime-tested integrations.

## Installation

For Claude Code, use the marketplace documented in the [upstream README](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/README.md). For other hosts:

```bash
uipro init --ai <host>
```

- Use `uipro init --dry-run` before changing host files.
- `--force` overwrites existing bundled skill files; inspect the plan first.
- `uipro uninstall` asks for confirmation before removing installed files.
- `uipro update` updates the npm CLI package, then asks you to rerun `uipro init --force` to refresh skill files.

The plugin and CLI have separate version numbers: plugin 2.15.0, npm CLI 2.5.0.

## Security and data handling

**Concerns found — scoped static review.**

### Core design-intelligence skill

The core `ui-ux-pro-max` search engine reads local CSV data and runs with Python 3.x; it does not need a network connection or API credentials. The skill explicitly says not to include private project data in search queries or persisted output.

Design-system files are written only when the user passes `--persist` or `--preview` and selects an output directory. Existing `MASTER.md` files are skipped by default; `--force` is required to overwrite them.

### Optional companion skills

- **Logo and icon generation:** the `design` companion skill can send prompts/brand descriptors to Gemini, AtlasCloud, MuAPI or MartLLM. API keys are read from environment variables or local `.env` files. The logo generator validates public HTTPS redirects before downloading generated images.
- **shadcn component installation:** `ui-styling` invokes the shadcn CLI through `npx`, resolves a project version where available, and uses argument arrays rather than a shell string. It supports `--dry-run` and explicit `--overwrite`, but it can add files and dependencies.
- **Google Fonts refresh:** the maintainer-only catalog script uses the Google Fonts API in `--live` mode, requires `GOOGLE_FONTS_API_KEY`, validates the response and requires `--approve-changes` before accepting catalog changes.

### Optional website-design stack

The `stack/` directory is a separate example environment, not a prerequisite for the core skill. It adds Playwright MCP, Chrome DevTools MCP and shadcn MCP servers via `npx` with unpinned `@latest` versions. Its Claude settings set `enableAllProjectMcpServers: true` and grant `Read(//home/**)` plus those MCP tools. The setup script installs npm dependencies and Chromium.

The stack's `.gitignore` excludes `package-lock.json`, so its sample dependency install is not reproducible from a committed lockfile. Do not copy its MCP/settings configuration blindly; review each server and narrow filesystem permissions first.

### CLI installer

The installer supports `--dry-run`, explicit `--force` overwrite and confirmation before uninstall. It installs files into host-specific directories and can update the global npm CLI package. The GitHub token is optional for public releases; the CLI docs recommend `UI_PRO_MAX_GITHUB_TOKEN` and warn that the `GITHUB_TOKEN` fallback may be broader. Avoid passing tokens as command-line arguments where shell history/process listings may expose them.

No malicious behavior was established. The review did not install the CLI, connect MCP servers, authenticate with image providers, generate assets, run browser audits or modify a production project.

## Maintenance and CI

- Main HEAD inspected: `8e8e3f93225267bf1e3fc11809c111a8e289f943` (2026-12-19).
- Latest GitHub release: v2.15.0 (2026-08-13).
- Repository archived: no.
- Exact-HEAD smoke, asset-sync, pytest and Linux/Windows tarball checks passed.
- **Semantic release failed:** npm rejected `NPM_TOKEN` with E401. The failure handler then failed to create its GitHub issue because the `semantic-release` label was missing. This is a release-pipeline configuration problem, not a failure of the Python/search tests.
- The tree contains 115 test files and six GitHub Actions workflows.

## Evidence

- [Pinned README](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/README.md)
- [Pinned AGENTS.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/AGENTS.md)
- [Pinned CLAUDE.md](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/CLAUDE.md)
- [Pinned MIT LICENSE](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/LICENSE)
- [Pinned Claude plugin manifest](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/.claude-plugin/plugin.json)
- [Pinned Agent Skills marketplace](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/.agents/plugins/marketplace.json)
- [Pinned CLI README](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/cli/README.md)
- [Pinned CLI host type definitions](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/cli/src/types/index.ts)
- [Pinned core skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/.claude/skills/ui-ux-pro-max/SKILL.md)
- [Pinned design companion skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/.claude/skills/design/SKILL.md)
- [Pinned logo generator](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/.claude/skills/design/scripts/logo/generate.py)
- [Pinned icon generator](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/.claude/skills/design/scripts/icon/generate.py)
- [Pinned shadcn component installer](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/.claude/skills/ui-styling/scripts/shadcn_add.py)
- [Pinned optional stack MCP config](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/stack/.mcp.json)
- [Pinned optional stack permissions](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/stack/.claude/settings.json)
- [Pinned Google Fonts refresh script](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/8e8e3f93225267bf1e3fc11809c111a8e289f943/scripts/refresh-google-fonts.py)

Last checked: 2026-12-19.
