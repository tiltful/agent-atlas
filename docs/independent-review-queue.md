# Independent catalog review queue

This queue tracks second-person review of high-impact catalog claims and security boundaries. It is an operational queue, not evidence that any listed item has passed review.

## Review rules

- The reviewer must be a person other than the author of the existing first-pass review. An AI-assisted re-read by the same workflow does not count as independent review.
- Review the exact upstream artifact and installation/runtime path at a pinned commit, release, or package version. Record the exact revision and review date.
- Inspect source and configuration, not only README claims. Trace permissions, credentials, data flows, network access, execution, persistence, update behavior, and rollback.
- Record each material finding against the corresponding claim and evidence class in `registry/entries.json`. Use `confirmed`, `contradicted`, `changed-but-unassessed`, `inaccessible`, or `unknown` accurately. Do not silently overwrite the first-pass assessment.
- A concern is not automatically a vulnerability. State prerequisites, affected surface, exploitability limits, and evidence.
- Do not promote a record to `verified` solely because this second review is complete. All required claims and dimensions must still satisfy the catalog policy.

## Priority queue

Priority reflects potential impact and breadth of access, not a conclusion that a project is unsafe. The SHAs below are the revisions used by the current first-pass registry evidence; they are starting points for the second reviewer, not a claim that upstream HEAD is unchanged. Check whether each project has a newer release or security-relevant change before concluding.

| Priority | Catalog record and pinned first-pass revision | Independent review focus | Start with these source paths |
| --- | --- | --- | --- |
| 1 | `playwright-mcp` — `@playwright/mcp 0.0.88`; Playwright Core `1.67.0-alpha-2026-12-17` ([upstream](https://github.com/microsoft/playwright-mcp)) | Browser control, process execution, filesystem access and network egress; distinguish browser-only actions from arbitrary code execution and verify HTTP exposure/authentication, origin/network restrictions, browser profile/session access, file transfer and container boundaries. | Resolve the exact published package contents and runtime entrypoints for the pinned package versions; inspect tool schemas, process launch, browser/session, file-transfer and transport/auth code. |
| 2 | `playwright-cli` — `@playwright/cli 0.1.27`; Playwright Core `1.67.0-alpha-2026-12-17` ([upstream](https://github.com/microsoft/playwright-cli)) | Separate distributable and install route; inspect CLI commands, package lifecycle, browser/session handling, filesystem/process permissions, network behavior, update and removal paths. Do not copy conclusions from the MCP server review. | Resolve the exact published package contents and runtime entrypoints for the pinned package versions; inspect command registration, process launch, browser/session, install/update and removal code. |
| 3 | `firecrawl-mcp-server` — `ea0bad168a7f42a89092c698315457594ab30beb` | Remote browser interaction and target-site side effects; remote code execution tools; hosted versus local parsing; safe-mode boundaries; TLS-verification override; credential and URL egress. | `src/server.ts`, `src/service/auth.ts`, `src/service/tool-guard.ts`, `src/index.ts`, `Dockerfile`, `README.md`, `package.json`. [Pinned tree](https://github.com/firecrawl/firecrawl-mcp-server/tree/ea0bad168a7f42a89092c698315457594ab30beb). [AI-assisted reviewer evidence packet](review-packets/firecrawl-mcp-server.md) (navigation aid only; not an independent review). |
| 4 | `sentry-mcp` — `9ca76bebe6393c6b350db32eeec9d635cfed8eca` | Destructive Sentry operations; token pass-through; telemetry defaults and captured content; self-hosted HTTP mode; actual scope of read-only claims. | `packages/mcp-core/src/toolDefinitions.json`, `packages/cli/src/lib/mcp/server.ts`, `packages/cli/src/lib/telemetry.ts`, `packages/mcp-core/src/telem/sentry.ts`, `docs/operations/stdio-auth.md`, `README.md`. [Pinned tree](https://github.com/getsentry/toolkit/tree/9ca76bebe6393c6b350db32eeec9d635cfed8eca). [AI-assisted reviewer evidence packet](review-packets/sentry-mcp.md) (navigation aid only; not an independent review). |
| 5 | `tech-leads-agent-skills` — `790fa0e270b08398d381de1d759c1883d7daf810` | Installer and MCP staging path confinement; scanner pinning and token exposure; exception policy; fork-PR and merge-queue conditions. | `packages/mcp/src/staging.ts`, `packages/mcp/src/tools/core/staging.ts`, `packages/mcp/src/integrity.ts`, `libs/core/src/lib/services/installer.service.ts`, `packages/mcp/src/__tests__/staging.test.ts`, workflows under `.github/workflows/`. [Pinned tree](https://github.com/tech-leads-club/agent-skills/tree/790fa0e270b08398d381de1d759c1883d7daf810). [AI-assisted reviewer evidence packet](review-packets/tech-leads-agent-skills.md) (navigation aid only; not an independent review). |
| 6 | `cloudflare-agent-skills` — `632f781b4a1f889050af7dbf70e83375135ba1ad` | Cloud-account write scopes and bundled scripts that can create resources, handle secrets and persist files. Inspect all scripts in the selected skill, stdout/log handling for secrets, API method side effects, scope probes/cleanup, mutable clone refs, remote MCP scope and unreviewed skill boundaries. | Enumerate the selected skill manifests, scripts, remote MCP configuration and installation instructions from the pinned tree before review. [Pinned tree](https://github.com/cloudflare/skills/tree/632f781b4a1f889050af7dbf70e83375135ba1ad). |
| 7 | `github-mcp-server` — `v2.4.1`; commit `f93e28a5369e3519df8a5edbad0cb7e1df10a76b` | Account/repository read-write access, credentials and external data transfer can affect source code and repository state. Verify OAuth scopes and per-tool write behavior, approval boundaries, repository/organization scope, token handling, logging, transport exposure and destructive operations. | Resolve the release artifact and pinned source tree; map tool definitions to handlers, authorization middleware, transport configuration, release workflow and package/container contents before review. [Pinned tree](https://github.com/github/github-mcp-server/tree/f93e28a5369e3519df8a5edbad0cb7e1df10a76b). |
| 8 | `wshobson-agent-plugins` — `ec7a90c03fcb6a453bf79e14de611b23d04c1c53` | Cross-harness permission semantics; missing-policy defaults; approval bypasses; integrity of approval logs; plugin license boundaries. | `tools/adapters/capabilities.py`, host adapters under `tools/adapters/`, `docs/harnesses.md`, governance hook implementations, plugin-specific `LICENSE` files. [Pinned tree](https://github.com/wshobson/agents/tree/ec7a90c03fcb6a453bf79e14de611b23d04c1c53). |
| 9 | `microsoft-agent-skills` — `a50fc3f32c922763fef923d8ce4623fd5badbf73` (plus telemetry reporter revision `b2fc2feb176fd31107d6cb3ee52ab9f0d8c055eb`) | Default telemetry collection and opt-out; plugin-specific data flows; breadth of Azure/Foundry operations; inventory/count drift. | `.github/plugins/azure-skills/hooks/claude-hooks.json`, telemetry scripts, `telemetry-reporter/src/Ghcfa.Telemetry/Telemetry/`, plugin `.mcp.json` files, marketplace manifests. [Pinned tree](https://github.com/microsoft/skills/tree/a50fc3f32c922763fef923d8ce4623fd5badbf73). |
| 10 | `aws-agent-toolkit` — `2811a318fb6df2d47f7c39f0126e1937d3ed64ec` (plus remote DevSecOps README revision `3f655f0f5421b35fd3c2f0959996170d10286587`) | Local versus remote execution surfaces; IAM scope; setup side effects; sandbox guarantees; secret-handling hook limitations. | `plugins/aws-core/.mcp.json`, `plugins/aws-core/com.anthropic.claude-code/hooks/secret-safety.py`, `plugins/aws-agents-for-devsecops/.mcp.json`, plugin manifests, setup instructions. [Pinned tree](https://github.com/aws/agent-toolkit-for-aws/tree/2811a318fb6df2d47f7c39f0126e1937d3ed64ec). |

## Status

All entries above are **queued — not independently reviewed**. The existing claim-review records are first-pass evidence and should be treated as review inputs, not as the independent result.

When a reviewer completes an item, record:
- reviewer identity or stable reviewer handle;
- exact artifact revision and review date;
- claims and evidence dimensions inspected;
- findings, limitations, and unresolved questions;
- links to the resulting claim-review records and review artifacts.

Do not mark an item complete if any material surface could not be inspected. Move it to `inaccessible` or `unknown` as appropriate and preserve the limitation.

## Exit criteria

A queue item is complete only when an independent reviewer has inspected the exact revision, recorded claim-scoped findings, checked permission and data-flow boundaries, and resolved or explicitly retained every material discrepancy. The review must not be represented as a formal security audit or certification.
