# Marketing Skills for AI Agents

> A marketing skills collection with direct CLIs, remote MCP integrations and a curated tool registry.

- **ID:** `marketingskills`
- **Type:** skill collection
- **Category:** marketing / customer research / competitor intelligence / growth / acquisition
- **Capabilities:** `growth-marketing`, `competitive-intelligence`, `customer-research`, `web-research`, `data-extraction`, `decision-support`, `workflow-automation`, `writing-editing`, `data-science`, `database-engineering`, `agent-platform`, `skill-portability`, `testing`, `github-automation`, `mcp-discovery`, `observability`
- **Status:** Researching
- **Upstream:** https://github.com/coreyhaines31/marketingskills
- **Reviewed revision:** [`90606af73c08`](https://github.com/coreyhaines31/marketingskills/commit/90606af73c0848bc7d86e011a2e305c83961e0b3)
- **Latest release:** v2.14.64
- **License:** MIT
- **Last checked:** 2026-12-19

## What it provides

The pinned tree contains:

- **53 Agent Skills**, each with an evaluation file.
- **71 standalone Node.js CLI files** under `tools/clis/`.
- **127 MCP-enabled entries** in the tool registry.
- **153 integration guides**.
- **8 Verified Partners**.
- **170 CLI test files, many of which exercise request contracts with mocked fetch**.

There is an upstream inventory mismatch worth keeping visible: `AGENTS.md` says 67 CLI tools, `tools/clis/README.md` indexes 70, and the pinned tree contains 71 JavaScript files. The README index omits `goanyapi.js`. For this revision, the tree count is the actual file count; it does not prove that every CLI is equally maintained or tested.

The collection covers paid ads, SEO, analytics, customer research, email, social, CRO, conversion tracking, prospecting, CRM, webinars, product marketing and growth engineering. It is not just a collection of prompts: the tool layer can access and mutate live marketing accounts.

## Compatibility

- **Claude Code:** native plugin and marketplace metadata; skills and commands.
- **Codex:** native plugin metadata and Agent Skills; remote MCP tools are connected separately.
- **Cursor:** upstream lists Cursor as an Agent Skills host; no dedicated Cursor plugin manifest is present in the pinned tree. Remote MCP connections are separate.
- **Windsurf:** upstream lists support through the Agent Skills format; no dedicated Windsurf plugin manifest was inspected.
- **Other Agent Skills hosts:** skill-format compatibility depends on each host's implementation.
- **Remote MCP clients:** the registry documents many hosted and local MCP options; each requires its own setup and authorization.

Do not infer that a host supporting `SKILL.md` automatically receives the 71 local CLIs, 127 MCP integrations, or the same command/hook behavior.

## Installation and credentials

See the [upstream README](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/README.md) and [guided tool setup](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/SETUP.md).

The direct CLIs are single-file Node.js scripts (Node 18+, no npm install) and read credentials from environment variables. The setup guide has unusually strong safeguards:

- Connect only the tool the user selected, one at a time.
- Ask which account/property and sandbox or production environment to use.
- Request only the scopes required for the first operation.
- Never ask the user to paste tokens, refresh tokens, client secrets or private keys into chat.
- Use an existing secret manager or a private, ignored and untracked `.env.marketing`.
- Start with a read-only check and wait for user approval after OAuth, token creation, account selection or permission changes.

The optional Composio integration uses a browser OAuth Connect Link and exposes a 500+ tool catalog. Remote MCP services and partner connectors must be authorized separately.

## Security and data handling

**Concerns found — scoped static review.**

### Direct CLI writes

The CLI layer includes operations such as:

- Google Ads and Meta Ads campaign, budget, audience and creative changes.
- Resend/SendGrid email sends and campaign operations.
- OneSignal push notifications.
- Buffer social publishing.
- CRM/contact/list updates and resource creation/deletion.

The CLIs use environment variables and document `--dry-run` request previews with credentials masked. A preview is not a user-approval gate: direct write commands can still execute when invoked with valid credentials. Some request bodies and JSON output can contain customer addresses, lead data, campaign details or other sensitive business information even when authorization headers are masked.

The repository's setup guidance mitigates this with minimal scopes, read-only first calls and explicit user approval for sends, campaign edits, payments and budget changes. The product-marketing context can record what an agent may or may not do, but that context is user-maintained and is not a technical permission boundary inside every CLI.

### Higher-impact integrations

- **AdPlug:** cross-platform ad-account reporting and mutation. Writes use preview/execute tools and the guide requires a user yes before execution.
- **AISA:** paid SEO/search/social data. The guide requires a quote and authorization for scope/budget, but the current `batch_use` interface has no max-price argument; a quote is not a hard cap on final metered spend.
- **Converly:** sends lead name, email, phone, ad click IDs, IP address and user agent to ad/analytics destinations. Its guide describes Global Privacy Control and consent-platform checks; this is vendor documentation, not an independent privacy audit.
- **Ploy:** remote MCP can read/write workspace data and publish sites. Production is the CLI default unless `--target staging` is supplied; the guide explicitly warns to review before production publishing.
- **Omnia:** MCP can create/update Projects and prompts; it also supports destructive deletion of brands/prompts that can permanently remove history.
- **Livestorm:** can create events/sessions, register and remove attendees, read attendee data and create webhooks.
- **Manifold MCP:** largely read-only, with Search Console/Bing sitemap and URL submission as write exceptions; most tools consume credits.
- **AXL:** broad CRM, website, email, payments, webinar and automation surface. `invoke_operation` is the write tool; publishing, sending, calling, deleting and paid operations require clear approval.
- **Composio:** 500+ OAuth-backed tools include Gmail sending, Slack messages, CRM mutations and Google Sheets writes.

### Customer data and external services

The conversion-tracking workflow is especially sensitive: Converly documents sending names, email addresses, phone numbers, click IDs, IP addresses and user agents to connected ad platforms. It describes consent checks and stopping on Global Privacy Control, but the data still leaves the user's site and passes through an external service.

AISA, AdPlug, Ploy, Omnia, Livestorm, Manifold and AXL are hosted integrations. Their provider-side implementation, retention, OAuth scopes and infrastructure were not audited by this repository review. Treat their docs as vendor statements and authorize only the required account/workspace.

### Sponsorship and editorial neutrality

The repository lists **eight paid Verified Partners**: AdPlug (category partner) plus seven skill partners. The partner policy is explicit that sponsorship buys disclosed presence, not recommendations; it also discloses maintainer-owned house tools such as Truelist and Magister. The Ploy guide separately discloses that the maintainer authored several Ploybooks.

There are tool-awareness evaluations for AdPlug, Serpzilla and Magister. The evaluation README describes small prompt sets, three repeats and one model; these are useful regression checks, not proof of neutrality across all eight partners and 53 skills. Category-partner exclusivity applies to the paid sponsor slot, not to what skills may recommend, according to the policy.

No malicious payload was established. This review is scoped to representative skills, CLIs, partner integrations and governance docs; the remaining tools and external services were not fully audited. No account was connected and no campaign, email, post, payment or production publish was executed.

## Validation and maintenance

- Main HEAD inspected: `90606af73c0848bc7d86e011a2e305c83961e0b3` (2026-12-17).
- Latest release: `v2.14.64`.
- Repository archived: no.
- Exact HEAD CI: skill validation, regression checks, sync and release jobs all succeeded.
- The repository contains 170 CLI test files, many of which exercise request contracts with mocked fetch and 53 skill eval files; these do not constitute live API tests or full host-compatibility tests.

## Evidence

- [Pinned README](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/README.md)
- [Pinned AGENTS.md](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/AGENTS.md)
- [Pinned CLAUDE.md](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/CLAUDE.md)
- [Pinned root LICENSE](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/LICENSE)
- [Pinned tool setup/security workflow](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/SETUP.md)
- [Pinned tools registry](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/REGISTRY.md)
- [Pinned partner governance](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/PARTNERS.md)
- [Pinned CLI documentation](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/clis/README.md)
- [Pinned Composio integration](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/composio/README.md)
- [Pinned AdPlug guide](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/integrations/adplug.md)
- [Pinned Converly guide](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/integrations/converly.md)
- [Pinned AISA guide](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/integrations/aisa.md)
- [Pinned Ploy guide](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/integrations/ploy.md)
- [Pinned Omnia guide](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/integrations/omnia.md)
- [Pinned Livestorm guide](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/integrations/livestorm.md)
- [Pinned Manifold guide](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/integrations/manifold-mcp.md)
- [Pinned AXL guide](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/tools/integrations/axl.md)
- [Pinned conversion-tracking skill](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/skills/conversion-tracking/SKILL.md)
- [Pinned tool-awareness evaluation](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/evals/tool-awareness/README.md)

Last checked: 2026-12-19.
