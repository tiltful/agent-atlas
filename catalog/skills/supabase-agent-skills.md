# Supabase Agent Skills

- **ID:** `supabase-agent-skills`
- **Type:** Skill collection and Claude Code plugin
- **Capabilities:** `database-engineering`, `backend-development`
- **Status:** Researching
- **Upstream:** https://github.com/supabase/agent-skills
- **Reviewed revision:** [`c9be0e931b79`](https://github.com/supabase/agent-skills/commit/c9be0e931b7930f7d02126d04774d904c381e7d7)
- **License:** MIT

## What it provides

Two official skills:

- `supabase` — Supabase products and workflows including Database, Auth, Edge Functions, Realtime, Storage, client libraries, SSR, CLI, MCP, migrations, RLS, security reviews, and debugging.
- `supabase-postgres-best-practices` — PostgreSQL guidance across query performance, connection management, schema design, security/RLS, concurrency, data access, monitoring, and advanced features. Its guidance is intended for Postgres beyond Supabase too.

The repository also includes a Claude Code marketplace manifest, a docs-only `.mcp.json`, and immutable per-skill release artifacts.

## Compatibility

The upstream README claims compatibility with 18+ AI agents and names Claude Code, GitHub Copilot, Cursor, and Cline. It documents installation through the Agent Skills CLI and a dedicated Claude Code plugin marketplace.

These are upstream-documented routes, not live compatibility tests. No host-specific minimum versions or behavior were independently reproduced.

## Installation

Use the [official Supabase AI Skills documentation](https://supabase.com/docs/guides/getting-started/ai-skills) for all-skill or per-skill installation. The repository also documents separate Claude Code plugins for the Supabase and Postgres skills.

The checked-in [`.mcp.json`](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/.mcp.json) configures only `features=docs`. This is not equivalent to enabling database or account access.

## Security review

**Concerns found — scoped review.**

Static review at revision `c9be0e931b7930f7d02126d04774d904c381e7d7` covered both skill manifests, the docs-only MCP configuration, Claude Code marketplace metadata, the security checklist, and selected Postgres RLS/privilege references. Current official Supabase MCP and PAT documentation was also consulted.

Findings and boundaries:

- The checked-in `.mcp.json` points to the remote Supabase MCP server with `features=docs`, limiting that configuration to documentation tools.
- The broader Supabase MCP server can expose tools for SQL execution and migrations, Edge Function deployment/secrets, project and branch management, Storage settings, and log queries. These capabilities require separate configuration and authorization.
- The main skill instructs agents to use `execute_sql` or `supabase db query` for direct database changes. These can mutate the connected database.
- Supabase warns about prompt injection from untrusted database content. Its destructive-SQL confirmation can miss operations or be unavailable/auto-answered by some clients; manual review remains necessary.
- A CLI command using `SUPABASE_DB_PASSWORD` or `--password` is not constrained by Management API PAT permission scopes. Prefer scoped PATs and project-scoped MCP access.

The skill itself contains useful security guidance, including avoiding service-role keys in public clients, RLS safeguards, and scoped tokens. The concerns are about the privileges of the broader integration and the limits of its confirmation mechanisms, not a finding that the checked-in docs-only MCP config grants database access.

This is not a full audit of every Postgres reference, the external MCP server implementation/dependencies, live OAuth/client behavior, or any database. No MCP or database action was executed.

## License

The root LICENSE and package.json declare MIT. The Postgres skill also declares MIT in its frontmatter.

## Maintenance and provenance

- Default-branch HEAD inspected: `c9be0e931b7930f7d02126d04774d904c381e7d7` (2026-10-02).
- Package version: `0.1.9`.
- Latest published release: [`v0.1.9`](https://github.com/supabase/agent-skills/releases/tag/v0.1.9) (2026-09-28), containing an index and two skill tarballs.
- Repository archived: no.

## Evidence

- [Pinned README](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/README.md)
- [Pinned AGENTS.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/AGENTS.md)
- [Pinned Claude Code marketplace manifest](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/.claude-plugin/marketplace.json)
- [Pinned Supabase skill](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase/SKILL.md)
- [Pinned Postgres best-practices skill](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/SKILL.md)
- [Pinned MCP configuration](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/.mcp.json)
- [Pinned root license](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/LICENSE)
- [Official Supabase MCP security documentation](https://supabase.com/docs/guides/getting-started/mcp)
- [Official Supabase PAT documentation](https://supabase.com/docs/guides/platform/personal-access-tokens)

Last checked: 2026-12-19.
