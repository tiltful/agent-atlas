# Vercel Agent Skills

- **ID:** `vercel-agent-skills`
- **Type:** Skill collection
- **Capabilities:** `frontend-engineering`, `web-performance`, `ui-design`
- **Status:** Researching
- **Upstream:** https://github.com/vercel-labs/agent-skills
- **Reviewed revision:** [`18e8440f8e9e`](https://github.com/vercel-labs/agent-skills/commit/18e8440f8e9eebe072fe1617bf19af957e942a97)
- **License:** NOASSERTION

## What it provides

Vercel's official collection of skills for React/Next.js performance, React Native, composition patterns, web-design and writing reviews, deployment, and Vercel cost/performance optimization. The pinned repository contains nine skill directories; the README lists eight and omits `vercel-cli-with-tokens`.

The collection includes both static guidance and operational workflows. Treat each skill as a separate capability: installing the whole collection is not equivalent to granting every skill's permissions.

## Compatibility

The upstream README says the skills follow the Agent Skills format and documents installation through `npx skills add vercel-labs/agent-skills`. The repository's AGENTS.md also documents manual copying into Claude Code's user skill directory.

These are documented paths, not live compatibility tests. Host-specific behavior beyond those routes remains unknown.

## Installation

Use the [pinned upstream README](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/README.md) for the documented npx skills installation route. The upstream also publishes a [commit-specific discovery release](https://github.com/vercel-labs/agent-skills/releases/tag/agent-skills-18e8440f8e9eebe072fe1617bf19af957e942a97) containing an index and per-skill artifacts.

Prefer installing only the skill needed for the task. Avoid the token-management skill until its credential-discovery instructions are corrected, and inspect deployment permissions before running commands.

## Security review

**Concerns found — scoped review.**

Static review at revision `18e8440f8e9eebe072fe1617bf19af957e942a97` covered the root README and AGENTS.md, all nine skill frontmatter blocks, the complete deployment and token-management skill instructions, the Vercel Optimize workflow, and selected core collection/scan/deep-dive scripts.

Findings:

- `vercel-cli-with-tokens` instructs agents to run `printenv VERCEL_TOKEN` and `grep` commands against `.env` files. Those commands print credential values to stdout, where transcripts or logs may capture them.
- `deploy-to-vercel` and `vercel-cli-with-tokens` include project linking, deployment, git push, environment-variable changes, domain creation, and other account-level operations. These actions need explicit per-action approval.
- The no-auth deployment fallback invokes mutable `npx vercel@latest` and uploads project content for a temporary deployment.
- `vercel-optimize` uses authenticated Vercel CLI operations to collect project/account metrics and recursively reads project files for code scanning. It can also pass investigation briefs to sub-agents when the host supports them.

This is not a full audit of all 479 repository paths, every reference file or helper script, the npm dependency supply chain, or live Vercel services. Do not treat the collection as a blanket safe-to-run package. In particular, never print or paste Vercel tokens into agent output.

## License

The README declares MIT, but the pinned repository tree has no root LICENSE file and GitHub's repository metadata reports no detected license. Only four of the nine skill frontmatters explicitly declare MIT; the remaining five do not. The collection-level license therefore remains `NOASSERTION` until the scope is clarified.

## Maintenance and provenance

- Default-branch HEAD inspected: `18e8440f8e9eebe072fe1617bf19af957e942a97` (2026-12-11).
- Immutable discovery release: `agent-skills-18e8440f8e9eebe072fe1617bf19af957e942a97`, published 2026-12-11.
- Repository archived: no.

## Evidence

- [Pinned README](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/README.md)
- [Pinned AGENTS.md](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/AGENTS.md)
- [Pinned token-management skill](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/vercel-cli-with-tokens/SKILL.md)
- [Pinned deployment skill](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/deploy-to-vercel/SKILL.md)
- [Pinned optimization skill](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/vercel-optimize/SKILL.md)
- [Pinned repository tree](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97)
- [Immutable discovery release](https://github.com/vercel-labs/agent-skills/releases/tag/agent-skills-18e8440f8e9eebe072fe1617bf19af957e942a97)

Last checked: 2026-12-19.
