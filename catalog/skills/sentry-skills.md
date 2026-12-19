# Sentry Skills

- **ID:** `sentry-skills`
- **Type:** Skill collection and Claude Code plugin
- **Capabilities:** `observability`, `code-quality`, `security-review`, `workflow-automation`
- **Status:** Researching
- **Upstream:** https://github.com/getsentry/skills
- **Reviewed revision:** [`c6bfe453920f`](https://github.com/getsentry/skills/commit/c6bfe453920f579a497019f3b03e8adbf182c32d)
- **License:** Apache-2.0 at repository root; `security-review` is separately CC-BY-SA-4.0

## What it provides

Sentry-maintained engineering skills for employees: code/security review, Django performance/access reviews, PR/commit workflows, Sentry issue triage, local product QA, prompt/skill authoring and internal engineering knowledge.

At the pinned revision the repository has **32 skills**, **two root subagents** and **ten Python helper scripts**. It is not the general Sentry customer setup/debugging toolkit: the README directs those use cases to the separate [sentry-for-ai](https://github.com/getsentry/sentry-for-ai) project.

## Compatibility and installation

- **Claude Code:** native marketplace plugin. Add with `claude plugin marketplace add getsentry/skills`, then install `sentry-skills@sentry-skills`.
- **Claude Code sparse checkout:** include `.claude-plugin`, `skills` and `agents`; the root plugin manifest loads the two repo-root directories.
- **Cursor, Cline, GitHub Copilot and other compatible hosts:** the README documents the generic `npx skills add getsentry/skills` route.
- **Codex:** only two skills have `agents/openai.yaml` metadata. The repository does not document full Codex plugin/subagent parity.

The generic skills installer should not be assumed to install the two Claude subagents, project settings, MCP connectors or all workflow integrations.

## Security and operational review

**Concerns found — scoped static review.**

### Project settings

The checked-in `.claude/settings.json` sets `enableAllProjectMcpServers: true` and allows broad command patterns including:

- `Bash(gh api:*)` — can issue write requests through the authenticated GitHub API.
- `Bash(git branch:*)`, `Bash(git remote:*)` and `Bash(git tag:*)` — can modify repository state.

This conflicts with the `claude-settings-audit` skill's own policy that only read-only commands should be allowed and that commands modifying state should be excluded. There is no `.mcp.json` in the inspected repository today, but the setting would auto-enable project MCP servers if one is added.

### Skills with side effects

- **`iterate-pr`:** model-invocable; uses the authenticated `gh` CLI to commit, push and reply to PR review threads. It does not merge, but the workflow does not pause for human approval gates before continuing code/PR iteration.
- **`triage-frontend-issues`:** can archive Sentry issues, but only in `sentry/javascript`, only as `ignored/untilEscalating`, and only after the user approves the exact displayed plan.
- **`browse-local-sentry`:** attaches to the user's signed-in Chrome. The dev UI can act on production sentry.io with the user's staff/superuser session; the skill forbids production writes without approval and forbids reading or interacting with existing tabs.
- **`sred-work-summary`:** reads a user's GitHub PRs, Notion documents and Linear tickets, then creates a private Notion summary.
- **`pr-screenshots`:** uploads real-product screenshots to GitHub; instructions require reviewing and blurring credentials, cookies, signed URLs and customer identifiers first.
- **`code-simplifier` agent:** describes itself as proactively editing recently changed code without requiring an explicit request.
- **`review-loop`:** can copy the current chat transcript and user-specific writing/context into reviewer prompts; its own documentation warns that repeated model review rounds can be expensive.

### Security tooling and validation

The `skill-scanner` is a static heuristic scanner for prompt-injection patterns, scripts, secrets, symlinks, hooks and permissions. Warden is configured to run it on PR open/synchronize and locally, failing on high findings and reporting medium findings. This is useful screening, not proof that a skill is safe.

The repository has no GitHub Actions workflows or full collection-wide runtime test harness. It includes a structural validator, one standalone security-model self-test and an AXIS evaluation file for `skill-writer`; `CONTRIBUTING.md` otherwise describes manual installation/invocation testing and says formal review is optional. Only 12 of 32 skills have SPEC.md, six have SOURCES.md and two have EVAL.md.

No malicious payload was established. This is a scoped review, not a formal audit of every skill or script. No plugin, script, browser session, GitHub write, Sentry mutation, Notion operation or model evaluation was executed.

## Licensing

The root license is Apache-2.0. The `security-review` skill carries a separate CC-BY-SA-4.0 license; do not assume the root license alone covers every vendored skill.

## Maintenance and provenance

- Default-branch HEAD inspected: `c6bfe453920f579a497019f3b03e8adbf182c32d` (2026-12-11).
- Repository last pushed: 2026-12-17.
- GitHub published releases: none returned on 2026-12-19.
- Repository archived: no.

## Evidence

- [Pinned README](https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/README.md)
- [Pinned AGENTS.md](https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/AGENTS.md)
- [Pinned Claude marketplace](https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/.claude-plugin/marketplace.json)
- [Pinned project settings](https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/.claude/settings.json)
- [Pinned Warden scan configuration](https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/warden.toml)
- [Pinned skill scanner](https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/skills/skill-scanner/scripts/scan_skill.py)
- [Pinned PR iteration workflow](https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/skills/iterate-pr/SKILL.md)
- [Pinned Sentry issue triage workflow](https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/skills/triage-frontend-issues/SKILL.md)
- [Pinned production browser workflow](https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/skills/browse-local-sentry/SKILL.md)
- [Pinned root license](https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/LICENSE)
- [Pinned security-review license](https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/skills/security-review/LICENSE)

Last checked: 2026-12-19.
