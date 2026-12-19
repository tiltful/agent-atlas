# Cloudflare Skills

- **ID:** `cloudflare-agent-skills`
- **Type:** Skill collection and agent plugin
- **Capabilities:** `cloudflare-development`, `cloud-infrastructure`, `backend-development`
- **Status:** Researching
- **Upstream:** https://github.com/cloudflare/skills
- **Reviewed revision:** [`632f781b4a1f`](https://github.com/cloudflare/skills/commit/632f781b4a1f889050af7dbf70e83375135ba1ad)
- **License:** Apache-2.0

## What it provides

Cloudflare-maintained Agent Skills for product discovery and development workflows across Workers, Agents SDK, Durable Objects, storage, frameworks on Workers, Cloudflare One, and related platform products. The repository also packages a remote Cloudflare API MCP server in its plugin configurations.

The README documents multiple skill families and host installation paths. Treat the catalog as a discovery lead: select the exact skill and inspect its own references, scripts, and requirements before use.

## Compatibility

The pinned upstream README documents:

- Native plugin marketplace routes for Codex and Claude Code.
- VS Code agent-plugin installation from source for GitHub Copilot.
- Cursor Marketplace and GitHub remote-rule installation.
- `npx skills` and GitHub CLI `gh skill` installation.
- Manual skill-directory copy paths for OpenCode and Pi.

These are documented installation routes, not live compatibility tests. No minimum versions or runtime behavior were independently reproduced.

## Installation

Use the [pinned upstream README](https://github.com/cloudflare/skills/blob/632f781b4a1f889050af7dbf70e83375135ba1ad/README.md) for the exact host-specific route. Plugin installation includes the remote Cloudflare MCP configuration; skills-only installation paths are also available.

Before connecting MCP, review the OAuth consent or API-token scopes. Cloudflare's [official MCP documentation](https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/) describes API access through the remote server, including account reads and writes according to granted permissions.

## Security review

**Concerns found — scoped review.**

Static review at revision `632f781b4a1f889050af7dbf70e83375135ba1ad` covered the root README and plugin/MCP manifests, the top-level product-selection skill, the Turnstile Spin skill, and all four scripts in its `scripts/` directory.

Findings:

- `widget-create.sh` returns the created widget's sitekey and **secret** in JSON on stdout. Agent transcripts or command logs may capture that output.
- `auth-probe.sh` sends an authenticated POST request to test Turnstile Edit permission. It attempts a DELETE cleanup if the API unexpectedly accepts the probe payload; cleanup failure remains possible.
- `persist-skill.sh` shallow-clones the moving default branch rather than an immutable revision, then copies the downloaded bundle into the project.
- The bundled remote MCP server can call Cloudflare APIs using the scopes granted through OAuth or a bearer API token. Its access is not limited to read-only documentation.

This is not a repository-wide audit. The remaining skill implementations, external MCP server implementation and dependencies, real client permission prompts, runtime behavior, and telemetry retention were not fully inspected. Do not treat the whole collection as a routine install recommendation. Review the exact selected skill and grant only the scopes required for the task.

## Maintenance and provenance

- Default-branch HEAD inspected: `632f781b4a1f889050af7dbf70e83375135ba1ad` (2026-12-17).
- GitHub published releases: none returned on 2026-12-19.
- Plugin manifest version: `1.0.4` (not a GitHub release).
- Repository archived: no.

## Evidence

- [Pinned upstream README](https://github.com/cloudflare/skills/blob/632f781b4a1f889050af7dbf70e83375135ba1ad/README.md)
- [Pinned top-level Cloudflare skill](https://github.com/cloudflare/skills/blob/632f781b4a1f889050af7dbf70e83375135ba1ad/skills/cloudflare/SKILL.md)
- [Pinned MCP configuration](https://github.com/cloudflare/skills/blob/632f781b4a1f889050af7dbf70e83375135ba1ad/mcp.json)
- [Pinned Turnstile Spin instructions](https://github.com/cloudflare/skills/blob/632f781b4a1f889050af7dbf70e83375135ba1ad/skills/turnstile-spin/SKILL.md)
- [Pinned Turnstile script: widget creation](https://github.com/cloudflare/skills/blob/632f781b4a1f889050af7dbf70e83375135ba1ad/skills/turnstile-spin/scripts/widget-create.sh)
- [Pinned root license](https://github.com/cloudflare/skills/blob/632f781b4a1f889050af7dbf70e83375135ba1ad/LICENSE)
- [Cloudflare MCP documentation](https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/)

Last checked: 2026-12-19.
