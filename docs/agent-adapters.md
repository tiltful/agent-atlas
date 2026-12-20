# Host-specific agent adapters

The canonical role contracts in [roles.json](../agents/roles.json) and team blueprints in [teams.json](../agents/teams.json) are platform-neutral. They must not be copied verbatim into every host's custom-agent format: file locations, tool names, permission semantics, and delegation behavior differ.

The [adapter registry](../agents/adapters.json) records the current, source-backed mapping for hosts with documented mechanisms. It is intentionally separate from [platform capability support](../platforms/capabilities.json): a file format can exist without subagent spawning being available on every product surface.

## Adapter matrix

| Host | Definition mechanism | Location / format | Critical constraint |
| --- | --- | --- | --- |
| Claude Code | Native subagent definitions | `.claude/agents/*.md`; user-level `~/.claude/agents/*.md` | Always set an explicit `tools` allowlist; host permission rules further filter tools. |
| OpenCode | Native custom agents | `.opencode/agents/*.md`; user-level `~/.config/opencode/agents/*.md` | Use current V2 fields and explicit permission rules; V1 frontmatter is deprecated. |
| Gemini CLI | Native custom subagents | `.gemini/agents/*.md`; user-level `~/.gemini/agents/*.md` | Omitting `tools` inherits all parent tools; always emit an explicit allowlist. |
| GitHub Copilot | Custom agent profiles | `.github/agents/*.agent.md` | Omitting `tools` enables all available tools; profile behavior varies by surface. |
| Grok Build | Native subagent definitions | Agents Window: `.cursor/agents/*.md`; Terminal UI: `.grok/agents/*.md` | Discovery paths, built-ins, and home-directory behavior differ between surfaces. |
| Goose | Native custom-agent definitions | `.agents/agents/*.md`; user-level `~/.agents/agents/*.md` | Role files do not define a separate tool allowlist; recipes are a distinct workflow format. Subagent availability depends on delegation tools and permission mode. |
| OpenAI Codex | Native subagent workflows and TOML custom agents | `.codex/agents/*.toml`; user-level `~/.codex/agents/*.toml` | Subagents inherit parent sandbox/approval permissions; custom agent files are not a separate security boundary. |
| ChatGPT | Hosted subagent workflows | Runtime-only; no persistent custom-agent file format established | Availability depends on eligible account and model/intelligence level; hosted workers use parent-chat tools. |
| Cline | Runtime delegation | No persistent custom-subagent file format established | `spawn_agent` is available only in Cline CLI and Desktop; subagents do not receive MCP tools. |

The full definition fields, tool-access model, delegation scope, limitations, and canonical evidence URLs are in the machine-readable registry. Do not infer support for Aider or another host merely because it can read Markdown; add an adapter only after official documentation establishes the format and behavior.

## Rendering

Review-only renderers are available for Claude Code and OpenCode:

```sh
python scripts/render_role.py \
  --platform claude-code \
  --role code-reviewer \
  --available-tool Read \
  --available-tool Grep \
  --allow-tool Read \
  --allow-tool Grep
```

The renderer reads one canonical role, requires a non-empty explicit tool allowlist, and rejects any allowed tool that is not present in the caller-supplied observed host inventory. It emits a Claude Code Markdown subagent definition to stdout by default. To save a draft for review, pass an explicit `--output .claude/agents/code-reviewer.md` path. It refuses to overwrite an existing output file, and it does not install, activate, or validate the current host runtime. Review the generated file and preserve the host's existing permission and sandbox configuration before using it.

Claude Code uses an explicit tool-name allowlist. OpenCode uses its V2 ordered permission model, not a `tools` field: its renderer starts with deny-all and permits only scoped project-local `read`, `glob`, and `grep` rules. Other host formats remain unsupported; do not silently reuse either format or assume equivalent tool semantics on another host.

## Installation policy

The renderer is not an installer. It never writes host configuration unless the caller explicitly supplies an output path, and it never adds MCP servers, credentials, hooks, or extension permissions. Before using a generated definition, confirm:

1. Exact host product, surface, and version.
2. Current host-specific definition format and loading location.
3. Concrete tool names available in that session.
4. Effective permission semantics, including inherited tools and approval modes.
5. Whether the host supports isolated subagent execution on that surface.
6. Whether team patterns can be orchestrated or only invoked one role at a time.

A generated definition is a reviewable draft, not proof that the user's current installation discovers or safely executes it.

## Evidence maintenance

Every adapter links to official documentation. Re-check the page and exact product surface before generating files. A successful scrape or a documented feature does not prove that the user's current installation has that feature enabled. Record version and surface evidence in the platform registry separately.
