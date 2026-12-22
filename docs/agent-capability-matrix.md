# Agent capability matrix

This file is a human-readable view of `platforms/capabilities.json`. The JSON registry is the source of truth. Do not edit matrix claims independently of that file.

## How to read the matrix

- **Native** — the platform documents the capability.
- **Adapter / MCP / Manual** — the capability is available through the stated integration path, not necessarily as a built-in feature.
- **Unknown** — Agent Atlas has not established the claim from sufficient evidence. It does not mean unsupported.
- **No** — documented incompatibility; use only with direct evidence.

A positive claim must link to official documentation. A changelog or product page can establish that a feature exists, but does not automatically establish version coverage, availability on every surface, or parity across products. Exact versions are left unset until an explicit minimum version is documented.

## Snapshot (checked 2026-12-22)

| Platform | Skills | Subagents | MCP | Plugins / extensions | Hooks | Commands | Project instructions | Persistent memory | Sandbox / permissions | Parallel execution | Worktree isolation | SDK / programmatic | Configuration | Surfaces |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Aider | unknown | unknown | unknown | unknown | unknown | unknown | native | unknown | unknown | unknown | unknown | unknown | native | native |
| Cline | native | native | native | native | native | native | native | unknown | native | native | unknown | native | native | native |
| Claude Code | native | native | native | native | native | native | native | native | native | native | native | native | native | native |
| OpenAI Codex | native | native | native | native | native | unknown | native | unknown | native | native | native | native | native | native |
| Goose | native | native | native | native | native | native | native | native | native | native | unknown | unknown | native | native |
| OpenCode | native | native | native | native | unknown | native | native | unknown | native | native | unknown | native | native | native |
| Grok Build (legacy ID: cursor) | native | native | native | unknown | native | native | native | native* | native | native | unknown | native | native | native |
| Gemini CLI | native | native | native | native | native | native | native | native | native | native | native | native | native | native |
| GitHub Copilot | native | native | native | native | native | unknown | native | unknown | native | native | native | native | native | native |
| ChatGPT | native | native | native | native | native | unknown | native | native | native | native | unknown | unknown | native | native |

* Grok Build's persistent-memory claim is scoped to the Agent SDK in the machine-readable registry. The SDK's default journal is shared across sessions and users; review privacy implications before enabling it in multi-user deployments. Do not generalize this feature to the Agents Window or Terminal UI.

Codex subagents are now documented for the Codex app, CLI, and IDE extension, with custom TOML agents in project `.codex/agents/` and user `~/.codex/agents/`. They inherit parent sandbox/approval settings, so custom agent prompts do not create an independent permission boundary. ChatGPT documents hosted subagent workflows for eligible accounts; explicit delegation is required at most intelligence levels, while eligible Ultra sessions may delegate proactively. This does not establish a persistent ChatGPT custom-agent file format.

ChatGPT plugin hooks are a local/desktop runtime capability: hook scripts must exist in the execution environment and users must review and trust the current hook definition; installing a plugin on the web does not deploy its scripts. ChatGPT Skills are available to eligible Business, Enterprise, Healthcare, and Edu users, subject to workspace settings. See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), [plugin architecture](https://developers.openai.com/plugins/concepts/plugins), and [package your plugin](https://developers.openai.com/plugins/build/plugins).

Claude Code hooks can be defined in user, project, local, managed, plugin, skill, and subagent scopes, and configured hooks also run in subagents. Cloud sessions do not read the user's local `~/.claude/settings.json`; project/plugin hooks and runner/server-managed hooks apply according to cloud settings resolution. Browser and mobile are control surfaces for cloud sessions, not local hook execution environments. See [Hooks reference](https://code.claude.com/docs/en/hooks) and [Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web).

Codex hooks are stable and enabled by default, but trust and execution scope matter: project hooks load only in trusted projects, and non-managed hooks must be reviewed/trusted against their current hash. The CLI also exposes `--dangerously-bypass-hook-trust` for one-off automation that has independently vetted hook sources. Work Cloud orchestration supports only Global MCP hooks in eligible managed workspaces with local computer access; it does not run local/project/plugin command hooks, and hook errors/timeouts may allow the tool to proceed. See [Hooks](https://developers.openai.com/codex/hooks), [Config basics](https://developers.openai.com/codex/config-basic), and [Package your plugin](https://developers.openai.com/plugins/build/plugins).

Gemini CLI hooks are synchronous; malformed/non-JSON stdout defaults to Allow, exit code 2 blocks, and other nonzero codes warn but continue. Project hooks are fingerprinted and changed definitions prompt for trust. Core subagents are native, but extension-defined subagents are preview. Git worktrees are experimental and persist after exit. Sandboxing is disabled by default; macOS `permissive-open` still allows broad reads and network access. Extension install consent can be skipped with `--consent`, and extension environment variables are allowlisted. See [Gemini hooks](https://geminicli.com/docs/hooks/), [subagents](https://geminicli.com/docs/core/subagents/), [extensions](https://geminicli.com/docs/extensions/reference/), [sandboxing](https://geminicli.com/docs/cli/sandbox/), and [Git worktrees](https://geminicli.com/docs/cli/git-worktrees/).

Cline's subagent capability is limited to CLI and Desktop; subagents do not receive MCP tools, and approving spawn_agent authorizes their later tool calls. Cline CLI currently documents auto-approval as enabled by default. Its plugin and hook authoring surfaces are SDK-related, not equivalent to IDE extension support. Goose's permission modes include autonomous operation by default; neither platform's tool approval controls should be mistaken for OS-level sandboxing.

## Evidence and details

The exact evidence URLs, scope notes, feature-specific surface lists, limitations, and per-platform checked dates live in [the machine-readable registry](../platforms/capabilities.json). Treat each cell independently: support for one feature does not imply support for adjacent features. If a capability has no explicit surface list, its availability across product surfaces is not established.

## Maintenance rules

1. Keep platform-native capabilities separate from third-party catalog entries.
2. Record CLI, IDE, desktop, cloud, and SDK surfaces separately where behavior differs.
3. Link every positive claim to official, feature-specific documentation.
4. Use `unknown` when evidence is missing or ambiguous; never infer support from naming similarity.
5. Record a minimum version only when an official source states it.
6. Mark preview/beta status and plan/edition restrictions in the cell details.
7. Project instruction files and persistent memory are separate dimensions; never infer one from the other.
8. Do not equate custom agents with parallel subagent orchestration, MCP client support with server compatibility, or permissions with OS sandboxing.
9. Track parallel delegation and Git worktree isolation as separate capabilities.
