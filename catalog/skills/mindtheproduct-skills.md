# Mind the Product — Agent Skills

> Mind the Product's Agent Skills collection, currently containing one structured product-decision practice: Make the Call.

- **ID:** `mindtheproduct-skills`
- **Type:** skill
- **Category:** product-management / decision-making / product-discovery / product-strategy
- **Capabilities:** `decision-support`, `product-discovery`, `product-strategy`
- **Status:** researching
- **Upstream:** https://github.com/mindtheproduct/skills
- **Reviewed revision:** [`3fb3d46092c4`](https://github.com/mindtheproduct/skills/commit/3fb3d46092c4149d1653fc317aed77d63f2a98ca)
- **License:** MIT
- **Last checked:** 2026-12-19

## What it provides

The repository currently contains one skill: **make-the-call**. It guides an agent through three stages:

1. Translate stakeholder asks into the underlying problems.
2. Stress-test each candidate problem for evidence, alternative explanations and impact.
3. Help the user choose which surviving problem matters most, then produce a structured snapshot.

The README describes other practices (prioritisation, stakeholder management, OKRs and post-mortems) as planned work, not skills currently present in the repository.

## Compatibility and installation

The README says the Agent Skills CLI is intended for Claude, Cursor, Codex, ChatGPT, Gemini, Cline, Windsurf, Roo and other compatible agents. No platform-specific plugin manifests are present, so actual compatibility depends on the host's Agent Skills support.

Install all current skills:

```bash
npx skills add mindtheproduct/skills
```

Or install the single skill:

```bash
npx skills add mindtheproduct/skills/make-the-call
```

## Security and privacy

**Reviewed — no executable concerns found in the inspected scope.**

- The repository contains Markdown instructions and four progressive-disclosure reference files only.
- No executable scripts, hooks, MCP server, credential requests, network client or file-writing behavior was found.
- The skill asks the agent to work with user-provided product-decision context and produce a text snapshot in the conversation; no external data transfer is specified.
- Prompt-level persona/guardrails are not security controls and cannot override higher-priority system, developer, platform or safety instructions. In particular, instructions to stay on-script or engage with hard topics must remain subordinate to those policies.

This is a static content review, not a runtime compatibility or formal security audit.

## Maintenance

- The inspected skill was first committed on 2026-05-05.
- No published GitHub release was found.
- GitHub repository metadata last updated 2026-08-23; no later source commit was identified in the inspected history.
- The README says additional product-management practices are planned.

## Evidence

- [Pinned upstream commit](https://github.com/mindtheproduct/skills/commit/3fb3d46092c4149d1653fc317aed77d63f2a98ca)
- [README](https://github.com/mindtheproduct/skills/blob/3fb3d46092c4149d1653fc317aed77d63f2a98ca/README.md)
- [MIT license](https://github.com/mindtheproduct/skills/blob/3fb3d46092c4149d1653fc317aed77d63f2a98ca/LICENSE)
- [Make the Call skill](https://github.com/mindtheproduct/skills/blob/3fb3d46092c4149d1653fc317aed77d63f2a98ca/make-the-call/SKILL.md)
- [Stage 1](https://github.com/mindtheproduct/skills/blob/3fb3d46092c4149d1653fc317aed77d63f2a98ca/make-the-call/references/stage-1.md)
- [Stage 2](https://github.com/mindtheproduct/skills/blob/3fb3d46092c4149d1653fc317aed77d63f2a98ca/make-the-call/references/stage-2.md)
- [Stage 3](https://github.com/mindtheproduct/skills/blob/3fb3d46092c4149d1653fc317aed77d63f2a98ca/make-the-call/references/stage-3.md)
- [Snapshot template](https://github.com/mindtheproduct/skills/blob/3fb3d46092c4149d1653fc317aed77d63f2a98ca/make-the-call/references/snapshot-template.md)
