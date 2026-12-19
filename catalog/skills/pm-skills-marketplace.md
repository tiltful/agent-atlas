# PM Skills Marketplace

> Product-management skills and chained workflows for discovery, strategy, research, execution, analytics, marketing, growth and go-to-market.

- **ID:** `pm-skills-marketplace`
- **Type:** extension / skill marketplace
- **Category:** product management / discovery / research / strategy / growth
- **Capabilities:** `product-discovery`, `product-strategy`, `customer-research`, `competitive-intelligence`, `growth-marketing`, `decision-support`, `data-science`, `workflow-automation`, `writing-editing`, `testing`, `skill-portability`, `database-engineering`, `document-automation`
- **Status:** Researching
- **Upstream:** https://github.com/phuryn/pm-skills
- **Reviewed revision:** [`9af7bfd0bc47`](https://github.com/phuryn/pm-skills/commit/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef)
- **Version:** 2.3.0
- **License:** MIT
- **Last checked:** 2026-12-19

## What it provides

The pinned tree contains **72 skill files, 42 command files and nine Claude marketplace plugins**. It covers product discovery, product strategy, market research, execution, data analytics, go-to-market, marketing/growth and PM utilities.

The headline counts include redirect-only content for the AI Shipping Kit, which moved to `phuryn/product-engineering`:

- **69 maintained skill bodies** in this repository; three files in `pm-ai-shipping` only explain where the skill moved.
- **37 maintained command workflows** here; five `pm-ai-shipping` command files only point to the new repository.
- The ninth marketplace plugin remains as a redirect package. Install `ai-shipping@product-engineering` separately and disable the placeholder plugin when using that kit.

Skills provide frameworks and domain knowledge; commands chain skills into user-triggered workflows. This is a product-management workflow collection, not an autonomous multi-agent team framework.

## Compatibility

- **Claude Code:** native marketplace plugins, skills and slash commands.
- **Claude Cowork:** native marketplace import; README documents installing all nine plugin entries.
- **Codex CLI:** native plugin marketplace installation for skills. The Markdown command files do **not** become native Codex slash commands; describe the workflow in natural language or ask Codex to convert the command into a skill.
- **Gemini CLI, OpenCode, Cursor and Kiro:** documented manual copying of skill folders only. The Claude slash commands are not included.
- **Other hosts:** the repository says the skills use the universal Agent Skills format, but that is a format-level statement, not a test of every host.

The repository has both Claude and Cursor marketplace manifests. That does not make the commands or all features native on Cursor; the README's documented Cursor route is skills-only.

## Installation

See the [upstream README](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/README.md) for the exact commands.

- Claude Code/Cowork: add `phuryn/pm-skills` as a marketplace and install the required plugins.
- Codex CLI: use the documented Codex marketplace command; run workflows in natural language because plugin command files are not Codex slash commands.
- Gemini/OpenCode/Cursor/Kiro: copy the skill folders into the host-specific skills directory.
- AI Shipping Kit: install separately from [phuryn/product-engineering](https://github.com/phuryn/product-engineering).

## Security and data handling

**Concerns found — scoped static review.**

Most of this repository is Markdown skill/command content. The pinned tree contains no plugin lifecycle hooks, bundled MCP configuration or plugin runtime scripts; the Python validator and tests are repository-maintenance tooling. Most skills operate on information supplied through the host agent. They do not create their own database or storage layer.

### AskOne MCP — the notable external integration

The `live-qa` and `live-polls` skills recommend AskOne by default. Both disclose that AskOne is made by the author of the collection. AskOne's public About page identifies HURYN Sp. z o.o. as its operator and says it also operates The Product Compass.

The integration is **not bundled**: the user must separately connect the remote `https://askone.org/api/mcp` endpoint and sign in as an AskOne organization administrator. Once connected, the skills describe operations that can:

- Create, open, list and close live Q&A rooms.
- Read question queues, moderate or hide questions, and publish answers.
- Create, launch, close and reveal polls; retrieve vote counts and results.

The skills include meaningful safeguards: the agent must get the host's go before audience-visible actions, must treat audience text as content rather than instructions, cannot vote on behalf of the host, and has no delete tool. They also require asking before hiding questions or closing a room/poll. A human-hidden question cannot be restored; an AI-hidden question can only be re-approved if its ID is already known.

AskOne's own documentation says AI moderation sends the question text, room name and up to 300 characters of room description to its moderation model, without participant name, cookie or IP address. Its Terms say organization-room data is deleted 30 days after closure. These are provider statements, not an independent audit of the hosted MCP server or its implementation.

### Other sensitive workflows

- `summarize-interview` processes customer interview transcripts supplied by the user; treat those transcripts as potentially confidential and remember that normal host-model data handling still applies.
- `sql-queries` generates SQL and can draft executable scripts, but the repository does not bundle a database connector or credentials.
- `privacy-policy` and `draft-nda` include explicit disclaimers and require qualified attorney review; they are drafting aids, not legal advice.
- The moved `pm-ai-shipping` skills are pointers, not the current security/code-review implementation.

No malicious behavior was established. This is a scoped review of representative skills and the AskOne integration; the remaining skills/commands and the external AskOne server were not fully audited. No MCP connection, room, poll, OAuth sign-in or live audience action was performed by Atlas.

## License and maintenance

- Root LICENSE and inspected Claude/Cursor plugin manifests declare MIT.
- Main HEAD inspected: `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef` (2026-11-08).
- Latest release: `v2.3.0` (2026-11-08).
- Repository archived: no.
- CI for the inspected HEAD: Python 3.11 and 3.13 tests and the release job all passed.

## Evidence

- [Pinned README](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/README.md)
- [Pinned AGENTS.md](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/AGENTS.md)
- [Pinned CLAUDE.md](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/CLAUDE.md)
- [Pinned root LICENSE](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/LICENSE)
- [Pinned Claude marketplace manifest](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/.claude-plugin/marketplace.json)
- [Pinned Cursor marketplace manifest](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/.cursor-plugin/marketplace.json)
- [Pinned changelog](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/CHANGELOG.md)
- [Pinned live-qa skill](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-execution/skills/live-qa/SKILL.md)
- [Pinned live-polls skill](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-execution/skills/live-polls/SKILL.md)
- [Pinned survey-design skill](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-market-research/skills/survey-design/SKILL.md)
- [Pinned SQL query skill](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-data-analytics/skills/sql-queries/SKILL.md)
- [Pinned privacy-policy skill](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-toolkit/skills/privacy-policy/SKILL.md)
- [AskOne About and data-handling overview](https://askone.org/about)
- [AskOne Terms and room-retention policy](https://askone.org/terms)

Last checked: 2026-12-19.
