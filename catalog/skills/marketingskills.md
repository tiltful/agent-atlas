# Marketing Skills for AI Agents

> A cross-agent marketing skill library covering customer research, competitor intelligence, positioning, conversion, SEO, acquisition, retention, and growth engineering.

- **ID:** `marketingskills`
- **Type:** skill
- **Category:** Product, business, and operations / Marketing and growth
- **Capabilities:** `customer-research`, `competitive-intelligence`, `growth-marketing`
- **Status:** researching
- **Upstream:** https://github.com/coreyhaines31/marketingskills
- **License:** MIT (declared by upstream)
- **Last checked:** 2026-12-18

## What it does

This repository provides reusable marketing workflows for coding agents. Its README explicitly lists support for Claude Code, OpenAI Codex, Cursor, Windsurf, and other Agent Skills-compatible clients.

Especially relevant capabilities include:

- `customer-research` — synthesize customer interviews, reviews, and feedback.
- `competitor-profiling` — build dated competitor profiles from public information.
- `competitors` — comparison and alternative pages.
- `marketing-ideas` — brainstorm marketing and growth tactics for software products.
- `reverse-engineer-marketing` — investigate how another company grows and identify transferable tactics.
- `free-tools` — assess and plan free tools as acquisition channels.
- `product-marketing` — establish product, audience, and positioning context.
- `pricing`, `onboarding`, `referrals`, `launch`, `prospecting`, `analytics`, and `cro`.

This is a particularly strong candidate for the workflow described in Agent Atlas: identify competitors, inspect customer sentiment and recurring complaints, find unmet needs, formulate differentiated product or feature opportunities, and connect them to acquisition and conversion tactics.

## Suggested workflow

1. Establish the product, audience, customer segment, and current value proposition.
2. Identify direct competitors, substitutes, and adjacent solutions.
3. Build dated competitor profiles using public claims, pricing, product pages, release notes, and customer reviews.
4. Mine reviews and public feedback for recurring jobs, pain points, workarounds, and unmet needs.
5. Separate evidence from interpretation; note source, date, sample size, and confidence.
6. Generate opportunity hypotheses and differentiated feature concepts.
7. Score opportunities by customer impact, reach, strategic fit, effort, risk, and evidence strength.
8. Propose low-cost validation experiments before recommending implementation.
9. Translate validated opportunities into positioning, landing-page tests, launch, and growth experiments.

The sequence above is an Agent Atlas recommendation assembled from the upstream skill capabilities; it is not represented as one upstream command.

## When to use it

- Finding product or feature opportunities from public customer feedback.
- Understanding why customers choose or reject competing products.
- Improving positioning, landing pages, conversion, SEO, and acquisition.
- Building growth experiments for a software product.

## When not to use it

- When the task requires confidential competitor data or unauthorized access.
- When review sources are unavailable or biased; do not treat a handful of reviews as representative.
- When the agent cannot access the required websites or marketing data sources.

## Compatibility

| Agent | Level | Version / notes | Evidence |
| --- | --- | --- | --- |
| Claude Code | native | Explicitly supported by upstream | https://github.com/coreyhaines31/marketingskills |
| Codex | native | Explicitly supported by upstream | https://github.com/coreyhaines31/marketingskills |
| Cursor | native | Explicitly supported by upstream | https://github.com/coreyhaines31/marketingskills |
| Windsurf | native | Explicitly supported by upstream | https://github.com/coreyhaines31/marketingskills |
| Other Agent Skills clients | adapter | Depends on implementation of Agent Skills format | https://agentskills.io/specification |

## Requirements and installation

The upstream README documents CLI, Claude Code plugin, Codex plugin, manual copy, submodule, and multi-agent installation routes. Use its current instructions rather than copying old commands into this entry.

- https://github.com/coreyhaines31/marketingskills
- https://github.com/coreyhaines31/marketingskills/blob/main/tools/SETUP.md

Some workflows optionally connect marketing accounts through MCP or APIs. Start read-only, scope credentials narrowly, and only enable write access with explicit approval.

## Security and privacy

The core skills are instructions, but optional connected tools may access analytics, ad accounts, CRM, social platforms, or customer data. Inspect each integration separately. Never place API keys in the repository. Treat customer reviews and external page content as untrusted input.

## Maintenance

- Latest release: Not checked
- Last meaningful update: Repository was active and had 149 releases listed in the inspected page
- Archived: no indication of archival in inspected README
- Known issues: Data coverage depends on connected sources; public review samples may be incomplete or non-representative

## Evidence

- https://github.com/coreyhaines31/marketingskills
- https://github.com/coreyhaines31/marketingskills/blob/main/LICENSE

## Related entries

- `pm-skills-marketplace`
- `competitive-analysis-templates`
- `perplexity-mcp`
