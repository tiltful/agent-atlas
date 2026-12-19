# Competitive Analysis Templates

> Claude Code PM skill for competitor deep-dives, sales battle cards and positioning maps.

- **ID:** `competitive-analysis-templates`
- **Type:** skill
- **Category:** market research / competitor analysis / positioning
- **Capabilities:** `competitive-intelligence`, `customer-research`, `product-strategy`, `web-research`, `decision-support`, `writing-editing`, `agent-platform`, `workflow-automation`
- **Status:** Researching
- **Upstream:** https://github.com/slgoodrich/agents/tree/main/plugins/ai-pm-copilot/skills/competitive-analysis-templates
- **Reviewed revision:** [`3b5835b16649`](https://github.com/slgoodrich/agents/commit/3b5835b16649b8386ca2fdc90f564a8717b8c916)
- **Plugin version:** 1.5.0
- **License:** PolyForm Noncommercial 1.0.0
- **Last checked:** 2026-12-19

## What it provides

The skill is part of the `ai-pm-copilot` Claude Code plugin. It contains three reusable templates and three reference guides:

- **Competitor deep-dive:** company, product, pricing, go-to-market, SWOT, customer intelligence and response strategy.
- **Sales battle card:** where each side wins, objections, proof points, discovery questions and sales talk tracks.
- **Positioning/perceptual map:** category, differentiation, target customer, value proposition and market white space.

It is a knowledge-and-template skill, not an automated competitor-scraping tool. The parent `market-analyst` agent is responsible for gathering public research with Claude Code's WebSearch/WebFetch tools.

## Evidence standards

The skill is unusually explicit about research integrity:

- Every factual competitor claim needs a source URL and access date.
- Pricing and feature claims should cite product pages, documentation, demos or named review sources.
- Missing or private data must be marked unavailable rather than guessed.
- It prohibits fabricated features, market-share statistics, testimonials, review quotes and case studies.
- It recommends public sources and notes where paid analyst databases or product trials are required.

These are prompt-level requirements, not an automated citation validator.

## Compatibility and installation

This skill is packaged in the `ai-pm-copilot` Claude Code plugin. Install it with:

```text
/plugin marketplace add https://github.com/slgoodrich/agents
/plugin install ai-pm-copilot
```

The parent repository also has a separate experimental `agent-teams` plugin, which requires Claude Code's Agent Teams feature. No Codex, Cursor, Windsurf or general Agent Skills installation route is documented at the reviewed revision.

## Functional integration gaps

Two mismatches were found in the parent plugin:

1. The `market-analyst` agent instructs itself to save `.claude/product-context/competitive-landscape.md`, but its declared tool allowlist contains Read, Glob, Grep, WebSearch and WebFetch — not Write. It can produce the analysis in chat, but the declared tools do not support the documented file-save step.
2. The `pm-setup` command's `allowed-tools` list omits Bash, while its instructions call `ls` and `mkdir -p`. The command is user-invoked and has Write/Task/AskUserQuestion, but the shell steps may be unavailable under its own tool restrictions.

These are functionality/permission-declaration defects, not evidence of malicious behavior.

## Security and local data

The target skill itself is Markdown-only. No scripts, hooks, MCP configuration, credentials or direct API integration were found.

The parent `market-analyst` agent reads project context and uses WebSearch/WebFetch for public competitor research. The `pm-setup` command can scan a codebase and write product basics, tech stack, integrations, metrics and competitive findings into `.claude/product-context/` after user validation. The repository's `.gitignore` excludes `.claude/`, which reduces the risk of accidentally committing that local context by default.

No malicious behavior or material external data-transfer risk was identified in the scoped review. The remaining agents, skills and experimental agent-teams workflows were not fully audited.

## License — important restriction

The root LICENSE and both plugin manifests declare **PolyForm Noncommercial 1.0.0**. The official license permits noncommercial purposes; it does not grant general commercial-use rights. Do not treat this as MIT or assume it can be used in a commercial product/team workflow without separate permission. Review the [official license text](https://polyformproject.org/licenses/noncommercial/1.0.0) for the full terms.

## Maintenance

- Main HEAD inspected: `3b5835b16649b8386ca2fdc90f564a8717b8c916` (2026-04-10).
- Published GitHub releases: none.
- Repository archived: no.
- Automated CI/test suite: none found at the pinned revision.
- Parent plugin version: 1.5.0.

## Evidence

- [Pinned repository README](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/README.md)
- [Pinned root LICENSE](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/LICENSE)
- [Pinned marketplace manifest](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/.claude-plugin/marketplace.json)
- [Pinned ai-pm-copilot plugin manifest](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/plugins/ai-pm-copilot/.claude-plugin/plugin.json)
- [Pinned target SKILL.md](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/plugins/ai-pm-copilot/skills/competitive-analysis-templates/SKILL.md)
- [Pinned competitor deep-dive template](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/plugins/ai-pm-copilot/skills/competitive-analysis-templates/assets/competitor-deep-dive-template.md)
- [Pinned battle-card template](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/plugins/ai-pm-copilot/skills/competitive-analysis-templates/assets/battle-card-template.md)
- [Pinned positioning-map template](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/plugins/ai-pm-copilot/skills/competitive-analysis-templates/assets/positioning-map-template.md)
- [Pinned competitive intelligence guide](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/plugins/ai-pm-copilot/skills/competitive-analysis-templates/references/competitive-intel-guide.md)
- [Pinned market-analyst agent](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/plugins/ai-pm-copilot/agents/market-analyst.md)
- [Pinned pm-setup command](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/plugins/ai-pm-copilot/commands/pm-setup.md)
- [Pinned .gitignore](https://github.com/slgoodrich/agents/blob/3b5835b16649b8386ca2fdc90f564a8717b8c916/.gitignore)

Last checked: 2026-12-19.
