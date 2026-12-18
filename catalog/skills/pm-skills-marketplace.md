# PM Skills Marketplace

> A large product-management skill and workflow library covering discovery, strategy, market research, execution, analytics, marketing, growth, and go-to-market.

- **ID:** `pm-skills-marketplace`
- **Type:** extension
- **Category:** Product, business, and operations / Product management and planning
- **Capabilities:** `product-discovery`, `product-strategy`, `growth-marketing`
- **Status:** researching
- **Upstream:** https://github.com/phuryn/pm-skills
- **License:** MIT (declared by upstream)
- **Last checked:** 2026-12-18

## What it does

PM Skills Marketplace packages product-management skills, commands, and plugins into domain-specific workflows. Its upstream README describes 72 skills and 42 chained workflows across nine plugins, spanning discovery, strategy, execution, market research, data analytics, marketing/growth, go-to-market, and product shipping.

The most relevant components for product opportunity work include:

- **Product discovery:** brainstorm ideas, identify and prioritize assumptions, design experiments, build Opportunity Solution Trees, analyze feature requests.
- **Market research:** competitor analysis, market sizing, personas, segmentation, customer journey mapping, sentiment analysis, survey design.
- **Strategy:** value propositions, product strategy, business models, pricing, SWOT, PESTLE, Porter's Five Forces, Ansoff Matrix.
- **Marketing and growth:** go-to-market planning, marketing growth, positioning, launch and acquisition workflows.
- **Execution:** PRDs, roadmaps, prioritization, OKRs, user stories, pre-mortems, and metrics.

This is a broad toolkit, not one magic skill. Choose the relevant plugin(s), then validate each workflow against the target agent and task.

## When to use it

- Evaluating a product idea before implementation.
- Researching competitors and customer needs.
- Finding feature gaps and prioritizing opportunities.
- Turning research into experiments, PRDs, roadmaps, and launch plans.
- Building a repeatable product-management workflow for a founder or small team.

## When not to use it

- When the user only needs a small code change.
- When market claims must be supported by primary customer data that is not available.
- When a workflow's Claude-specific command syntax is assumed to work unchanged in another agent.

## Compatibility

| Agent | Level | Version / notes | Evidence |
| --- | --- | --- | --- |
| Claude Code | native | Upstream documents plugin marketplace installation | https://github.com/phuryn/pm-skills |
| Codex | native | Upstream documents plugin marketplace installation; slash-command behavior differs | https://github.com/phuryn/pm-skills |
| Gemini CLI | manual | Upstream documents copying skill folders; commands are not included | https://github.com/phuryn/pm-skills |
| OpenCode | manual | Upstream documents copying skill folders; commands are not included | https://github.com/phuryn/pm-skills |
| Cursor | manual | Upstream documents copying skill folders; commands are not included | https://github.com/phuryn/pm-skills |

## Requirements and installation

Follow the current upstream README. It documents Claude Code and Codex plugin marketplace flows, plus copying universal-format skill folders for other assistants. Do not copy Claude-only commands and describe them as native slash commands in another host.

Upstream:
- https://github.com/phuryn/pm-skills
- https://github.com/phuryn/pm-skills/tree/main/plugins

## Security and privacy

Review skill instructions and any scripts before installation. Research workflows may access external websites and customer feedback; avoid sending private customer data to third-party services without authorization. Validate citations and distinguish observed customer evidence from generated hypotheses.

## Maintenance

- Latest release: Not checked
- Last meaningful update: Repository showed active releases and recent changes; exact release metadata not recorded
- Archived: no indication of archival in inspected README
- Known issues: Slash commands and plugin packaging differ across agents; Codex command support is not equivalent to Claude Code

## Evidence

- https://github.com/phuryn/pm-skills
- https://github.com/phuryn/pm-skills/blob/main/LICENSE

## Related entries

- `marketingskills`
- `competitive-analysis-templates`
- `frontend-design`
- `ui-ux-pro-max`
