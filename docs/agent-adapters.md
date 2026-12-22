# Host-specific agent adapters

The canonical role contracts in [roles.json](../agents/roles.json) and team blueprints in [teams.json](../agents/teams.json) are platform-neutral. They must not be copied verbatim into every host's custom-agent format: file locations, tool names, permission semantics, and delegation behavior differ.

The [adapter registry](../agents/adapters.json) records the current, source-backed mapping for hosts with documented mechanisms. It is intentionally separate from [platform capability support](../platforms/capabilities.json): a file format can exist without subagent spawning being available on every product surface.

## Adapter matrix

| Host | Definition mechanism | Location / format | Critical constraint |
| --- | --- | --- | --- |
| Claude Code | Native subagent definitions | `.claude/agents/*.md`; user-level `~/.claude/agents/*.md` | Always set an explicit `tools` allowlist; host permission rules further filter tools. |
| OpenCode | Native custom agents | `.opencode/agents/*.md`; user-level `~/.config/opencode/agents/*.md` | Use current V2 fields and explicit permission rules; V1 frontmatter is deprecated. |
| Gemini CLI (legacy transition) | Native custom subagents | `.gemini/agents/*.md`; user-level `~/.gemini/agents/*.md` | Legacy reference during migration to Antigravity; omitting `tools` inherits all parent tools. |
| Google Antigravity | Native custom subagents | `.agents/agents/*.md`; user-level `~/.gemini/config/agents/*.md` | Set `excludeDefaultComponents: false` to preserve the host prompt and auto-provisioned `send_message`; provide an explicit task-tool list and preserve the parent sandbox policy. |
| GitHub Copilot | Custom agent profiles | `.github/agents/*.agent.md` | Omitting `tools` enables all available tools; Copilot CLI delegated subagents need `strict-tools-list: true` to suppress default tool additions. |
| Grok Build | Native subagent definitions | Agents Window: `.cursor/agents/*.md`; Terminal UI: `.grok/agents/*.md` | Discovery paths, built-ins, and home-directory behavior differ between surfaces. |
| Goose | Native custom-agent definitions | `.agents/agents/*.md`; user-level `~/.agents/agents/*.md` | Role files do not define a separate tool allowlist; recipes are a distinct workflow format. Subagent availability depends on delegation tools and permission mode. |
| OpenAI Codex | Native subagent workflows and TOML custom agents | `.codex/agents/*.toml`; user-level `~/.codex/agents/*.toml` | Subagents inherit parent sandbox/approval permissions; custom agent files are not a separate security boundary. |
| ChatGPT | Hosted subagent workflows | Runtime-only; no persistent custom-agent file format established | Availability depends on eligible account and model/intelligence level; hosted workers use parent-chat tools. |
| Cline | Runtime delegation | No persistent custom-subagent file format established | `spawn_agent` is available only in Cline CLI and Desktop; subagents do not receive MCP tools. |

The full definition fields, tool-access model, delegation scope, limitations, and canonical evidence URLs are in the machine-readable registry. Do not infer support for Aider or another host merely because it can read Markdown; add an adapter only after official documentation establishes the format and behavior.

## Rendering

Review-only renderers are available for Google Antigravity, Claude Code, OpenCode, Gemini CLI (legacy), GitHub Copilot CLI, and Codex:

```sh
python scripts/render_role.py \
  --platform claude-code \
  --role code-reviewer \
  --host-version '<exact-installed-version>' \
  --host-surface '<exact-product-surface>' \
  --confirm-version-review \
  --available-tool Read \
  --available-tool Grep \
  --allow-tool Read \
  --allow-tool Grep

# OpenCode V2: scope permissions to project-relative paths
python scripts/render_role.py \
  --platform opencode \
  --role code-reviewer \
  --host-version '<exact-installed-version>' \
  --host-surface '<exact-product-surface>' \
  --confirm-version-review \
  --available-action read \
  --available-action grep \
  --allow-permission 'read=src/**' \
  --allow-permission 'grep=src/**'

# Gemini CLI: use an explicit observed tool allowlist
python scripts/render_role.py \
  --platform gemini-cli \
  --role code-reviewer \
  --host-version '<exact-installed-version>' \
  --host-surface '<exact-product-surface>' \
  --confirm-version-review \
  --available-tool read_file \
  --available-tool grep_search \
  --allow-tool read_file \
  --allow-tool grep_search

# Antigravity: explicit tools only; include send_message for parent result delivery
python scripts/render_role.py \
  --platform antigravity \
  --role code-reviewer \
  --host-version '<exact-installed-version>' \
  --host-surface 'Antigravity CLI' \
  --confirm-version-review \
  --available-tool read_file \
  --allow-tool read_file \
  --allow-tool send_message

# GitHub Copilot CLI: strict delegated-subagent tool list
python scripts/render_role.py \
  --platform github-copilot-cli \
  --role code-reviewer \
  --host-version '<exact-installed-version>' \
  --host-surface '<exact-product-surface>' \
  --confirm-version-review \
  --available-tool read \
  --available-tool search \
  --allow-tool read \
  --allow-tool search
# Codex: native TOML custom agent (inherits parent permissions)
python scripts/render_role.py \
  --platform codex \
  --role code-reviewer \
  --host-version '<exact-installed-version>' \
  --host-surface '<exact-product-surface>' \
  --confirm-version-review
```


Every renderer invocation now requires `--host-version`, `--host-surface`, and `--confirm-version-review`. The adapter registry deliberately records `manual-review-required` with no fabricated minimum/maximum: official feature docs do not establish stable version bounds for these contracts. Before confirming, inspect the linked official documentation for the exact installed version **and product surface**. The generated file records the supplied version and surface and explicitly says this is an operator-confirmed documentation review, not runtime validation. This gate prevents accidental omission of version review; it does not prove runtime compatibility.

Antigravity, Claude Code, Gemini CLI, and GitHub Copilot CLI use explicit tool-name allowlists. Antigravity output sets excludeDefaultComponents: false, mainAgent: false, subagent: true, model: inherit, and commandExecutionPolicy: sandbox; the host's standard system prompt and auto-provisioned send_message remain available while task tools are explicitly allowlisted. GitHub Copilot support is limited to CLI delegated subagents and emits `strict-tools-list: true`. OpenCode uses V2 ordered permission rules: deny all, then allow only explicitly scoped `read`, `glob`, and `grep` actions for project-relative paths. Codex emits native TOML with `name`, `description`, and `developer_instructions`; custom agents inherit parent permissions and do not have an independent tool allowlist. All formats write to stdout by default, refuse to overwrite existing output files, and do not install or activate the result. Review generated definitions and preserve host and enterprise permission settings before use.

Antigravity, Claude Code, OpenCode, Gemini CLI (legacy), GitHub Copilot CLI, and Codex renderers are implemented. Other host formats remain unsupported; do not silently reuse these formats or assume equivalent tool semantics on another host.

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
