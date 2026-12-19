# wshobson/agents

- **ID:** `wshobson-agent-plugins`
- **Type:** Extension collection
- **Capabilities:** `skill-discovery`, `workflow-automation`, `code-quality`, `testing`, `security-review`
- **Status:** Researching
- **Upstream:** https://github.com/wshobson/agents
- **Reviewed revision:** [`ec7a90c03fcb`](https://github.com/wshobson/agents/commit/ec7a90c03fcb6a453bf79e14de611b23d04c1c53)
- **License:** MIT at repository root; plugin-level exceptions exist

## What it provides

A multi-harness marketplace with **94 entries**: 92 local plugins and two external entries. At the pinned revision, the local source contains **199 agents, 186 skills and 103 commands**. Contributors maintain shared Markdown sources; adapters generate formats for Codex, Cursor, OpenCode, Antigravity CLI, GitHub Copilot and Pi.

This is useful as a reference architecture for a single source of agent instructions and harness-specific adapters, not merely as a library of prompts.

## Compatibility and real verification

The upstream documents seven coding-tool harnesses:

- **Claude Code:** native marketplace and source format.
- **Codex CLI:** native marketplace exposes source skills; generated TOML agents and command-derived skills use a separate route.
- **Cursor:** native marketplace points at source files; no CLI round-trip is documented.
- **OpenCode:** generated agents, skills and commands with translated permissions.
- **Antigravity CLI:** generated self-contained plugins.
- **GitHub Copilot:** generated agent profiles and skills; commands become invocable skills.
- **Pi:** generated skills, prompt templates and subagents; subagents require the reference `subagent` extension or a compatible extension.

The project also documents `gh skill` and `npx skills` for skills-only installation. These do not install agents, commands or hooks.

CI regenerates all harness artifacts and validates them. It runs real-CLI smoke tests for OpenCode, Antigravity CLI and Pi, plus skills-installer checks. Codex and Copilot are primarily structurally validated in the documented round-trip matrix; Cursor's route is manual. These are smoke/format checks, not proof that a model completes a real task correctly on every host.

## Permission and security review

**Concerns found — scoped static review.** The most important portability issue is that source tool permissions do not retain identical semantics across adapters:

- Codex maps the source tool list to a coarse `read-only` or `workspace-write` sandbox heuristic; it does not preserve a per-tool allowlist.
- OpenCode translates known tools to permission keys, but a source allowlist containing only MCP/unmapped tools omits the permission block. The target host's defaults then apply.
- Pi maps an explicitly empty source `tools: []` list to a read-only tool set because the reference subagent extension interprets an empty list as inheriting all tools. This is safer than inheritance but is not equivalent to a zero-tool lock.

Two plugins bundle lifecycle hooks:

- `protect-mcp` runs Cedar evaluation before tool calls and signs receipts afterward. If the policy file is missing and `PROTECT_MCP_POLICY` is unset, the hook warns and allows every call. The signer records tool-level metadata, not full command inputs/outputs, and runs an external `protect-mcp@0.32.5` npm package.
- `review-agent-governance` has the same missing-policy allow behavior. Its approval flag bypasses Cedar until manually removed; its approval log is unsigned. Its README explicitly documents best-effort shell-string matching and that bare `git push` is allowed.

Agent Teams gives its lead/implementers broad shell, file-write and delegation tools. File ownership and optional `--plan-first` approval are procedural instructions, not an operating-system sandbox.

PluginEval's LLM judge and Monte Carlo layers are explicitly experimental and unvalidated against human labels. They may send skill text and prompts to the configured Claude model and incur API usage. Their scores must not be interpreted as measured task-success rates.

The CI workflow is read-only for repository contents and disables persisted checkout credentials, but it downloads and executes the Antigravity installer from a mutable URL and trusts the pinned OpenCode npm package's install script.

No malicious payload was established. This is not a full audit of all 92 local plugins or either external plugin.

## Licensing

The repository root is MIT. Marketplace metadata declares exceptions: `conductor` and `superself` are Apache-2.0, and the external `pensyve` entry is Apache-2.0. Do not infer the license of every plugin from the root license alone.

## Maintenance and provenance

- Default-branch HEAD inspected: `ec7a90c03fcb6a453bf79e14de611b23d04c1c53` (2026-12-14).
- GitHub published releases: none returned on 2026-12-19.
- Repository archived: no.
- Marketplace entries: 94 (92 local, two external).

## Evidence

- [Pinned README](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/README.md)
- [Pinned AGENTS.md](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/AGENTS.md)
- [Pinned harness capability matrix](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/docs/harnesses.md)
- [Pinned round-trip results](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/docs/round-trip-results.md)
- [Pinned adapter capability map](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/tools/adapters/capabilities.py)
- [Pinned Codex adapter](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/tools/adapters/codex.py)
- [Pinned OpenCode adapter](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/tools/adapters/opencode.py)
- [Pinned Pi adapter](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/tools/adapters/pi.py)
- [Pinned protect-mcp hook](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/plugins/protect-mcp/hooks/evaluate.sh)
- [Pinned review-agent-governance policy hook](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/plugins/review-agent-governance/hooks/evaluate.sh)
- [Pinned CI validation workflow](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/.github/workflows/validate.yml)
- [Pinned root license](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/LICENSE)

Last checked: 2026-12-19.
