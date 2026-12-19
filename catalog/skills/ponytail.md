# Ponytail

> A coding-agent workflow for minimal, deliberate implementation, code review and task delivery.

- **ID:** `ponytail`
- **Type:** skill / agent plugin
- **Category:** software engineering / coding workflow
- **Capabilities:** `code-quality`, `security-review`, `testing`, `workflow-automation`, `github-automation`, `skill-portability`, `observability`, `agent-platform`
- **Status:** Researching
- **Upstream:** https://github.com/DietrichGebert/ponytail
- **Reviewed revision:** [`c01848810e99`](https://github.com/DietrichGebert/ponytail/commit/c01848810e995f356b91dfcf5d1d24fa8c5dda67)
- **Version:** 5.4.0
- **License:** MIT
- **Last checked:** 2026-12-19

## What it provides

Ponytail is not a general agent marketplace or a multi-agent team framework. It is a reusable coding methodology distributed through host-specific plugins and instruction files.

The pinned repository contains seven skills and seven commands:

- `ponytail` — minimal implementation, YAGNI, reuse existing code and preserve correctness/security.
- `ponytail-review` — review the connected code and callers, not just the diff.
- `ponytail-audit` — ranked whole-repository audit.
- `ponytail-debt` — collect deliberate `shortcut:` deferrals.
- `ponytail-gain` — display published benchmark savings.
- `ponytail-help` — command and configuration reference.
- `ponytail-task-to-pr` — user-invoked workflow that implements a task, opens a PR and iterates through fresh review rounds.

Claude Code additionally receives lifecycle hooks, subagent instruction injection, a usage band and a local dashboard. The band is not a cross-host feature.

## Compatibility

The upstream portability guide contains **36 host rows**, but those rows mix materially different integration levels:

- **Full plugin paths:** Claude Code, Codex CLI, OpenCode, Pi and several other plugin-capable hosts.
- **Host adapters:** Cursor, Gemini CLI, Copilot CLI, Qoder, Antigravity CLI, Kimi Code and others.
- **Instruction-only paths:** hosts that load `AGENTS.md`, a host-specific rule file or copied Agent Skills.

Ten rows explicitly contain upstream maintainer notes saying they were verified with a named host/version; Cursor has a separate client-specific test record. These are upstream claims, not tests performed by Atlas.

Important limitations:

- Cursor subagents do not receive the ruleset; Cursor cloud agents do not run `sessionStart`.
- Gemini CLI, Antigravity CLI and other adapters without lifecycle hooks do not preserve Ponytail mode switches across sessions.
- Instruction-only integrations do not provide plugin commands, hook behavior or the Claude Code usage band.
- Do not interpret the 36-row matrix as 36 equivalent or independently validated integrations.

See the [upstream portability matrix](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/docs/agent-portability.md) and [Cursor hook verification notes](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/docs/cursor-hooks.md).

## Installation

See the [upstream installation guide](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/INSTALL.md) for exact host-specific commands.

Common routes:

- Agent Skills CLI: `npx skills add DietrichGebert/ponytail`.
- Claude Code and Codex: dedicated plugin marketplace manifests.
- OpenCode and Pi: package adapters.
- Gemini CLI and Antigravity CLI: extension/plugin adapters.
- Other agents: copy `AGENTS.md` or install the individual `SKILL.md`.

Node.js must be on the non-interactive PATH for the Claude/Codex/Cursor lifecycle hooks. Codex users are instructed to review and trust the two hooks in `/hooks`.

## Security and data handling

**Concerns found — scoped static review.**

### Local usage collection

The optional Claude Code usage band defaults to a local per-project ledger. It reads Claude Code transcript JSONL and side-agent logs to derive task/session metadata and usage metrics. The explicit `/ponytail band import` command scans historical Claude Code sessions.

Local data includes session keys, project names, task labels, cost, tokens, turns, model, tests and usage timing. The default storage is under `~/.config/ponytail/band/`.

### Optional webhook

The webhook is opt-in: the configured URL defaults to empty. If enabled:

- It sends a metrics row, not the transcript contents.
- HTTPS is required; plain HTTP is accepted only for localhost.
- Task names are omitted by default; sending names requires `sendNames=true`.
- An optional Bearer token is sent in the Authorization header. The Claude plugin manifest marks the token as sensitive and says it is kept in the system keychain.

Treat project names, task labels, session keys and usage metrics as potentially sensitive metadata even when the prompt transcript is not sent.

### GitHub writes

The `ponytail-task-to-pr` skill requires the user to invoke it by name and approve the plan before it pushes a branch or opens a PR. It uses the authenticated `gh` CLI and can post/reply to review comments and resolve review threads. It explicitly does **not** merge the PR.

### Local host changes

Lifecycle hooks execute local Node scripts and write mode/config/statusline/ledger files. The Cursor installer merges Ponytail hook entries into user- or project-level `hooks.json` while preserving unrelated entries. The uninstaller removes Ponytail-owned flags, configuration and hook/statusline state.

No malicious behavior was established in the inspected source. This is a scoped static review, not a full security audit of all adapters, host runtimes or dependencies. Atlas did not install or execute the plugin, run a webhook, import transcripts or perform GitHub writes.

## Published benchmark

Ponytail's maintainer reports a Claude Code CLI benchmark using Opus 5.5, 39 tasks and five runs per task/arm (585 sessions). The published comparison reports -53% source lines, -45% output tokens, -26% cost and -41% time versus no skill, plus 98% of logic judged to need a test receiving one, versus 68% without the skill.

Important limits from the same writeup:

- This is a maintainer-run benchmark on Claude Code, not a cross-host result or an Atlas reproduction.
- The six security tasks passed 30/30 in all arms, so the benchmark does not show a security advantage there.
- The privacy task passed only 2/5 runs in every arm.
- Some feature tasks use an LLM completeness judge rather than deterministic runtime checks.

Treat the headline figures as a reproducible project claim, not a guarantee of savings or quality on another model, codebase or host. See the [full results](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/benchmarks/results/2026-10-07-agentic.md) and [benchmark methodology](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/benchmarks/agentic/README.md).

## License and maintenance

- Root license and npm/Claude/Codex plugin metadata declare MIT.
- Main HEAD inspected: `c01848810e995f356b91dfcf5d1d24fa8c5dda67` (2026-12-14).
- Latest published release: `v5.4.0` (2026-12-12).
- Repository archived: no.
- CI for the inspected HEAD: Node test suite and Windows hooks both passed.

## Evidence

- [Pinned README](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/README.md)
- [Pinned AGENTS.md](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/AGENTS.md)
- [Pinned installation guide](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/INSTALL.md)
- [Pinned root LICENSE](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/LICENSE)
- [Pinned host portability matrix](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/docs/agent-portability.md)
- [Pinned Claude plugin manifest](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/.claude-plugin/plugin.json)
- [Pinned Codex plugin manifest](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/.codex-plugin/plugin.json)
- [Pinned webhook implementation](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/hooks/band/metrics.ts)
- [Pinned usage-band transcript importer](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/hooks/ponytail-band-import.js)
- [Pinned task-to-PR workflow](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills/ponytail-task-to-pr/SKILL.md)
- [Pinned Cursor hook installer](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/scripts/cursor-hooks.js)
- [Pinned CI workflow](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/.github/workflows/test.yml)

Last checked: 2026-12-19.
