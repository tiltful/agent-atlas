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

Priority reflects potential impact and breadth of access, not a conclusion that a project is unsafe.

| Priority | Catalog record | Independent review focus | Required evidence |
| --- | --- | --- | --- |
| 1 | `firecrawl-mcp-server` | Remote browser interaction and target-site side effects; remote code execution tools; hosted versus local parsing; safe-mode boundaries; TLS-verification override; credential and URL egress. | Exact server release/commit, tool schemas and implementation, hosted/local configuration, auth and network behavior. |
| 2 | `sentry-mcp` | Destructive Sentry operations; token pass-through; telemetry defaults and captured content; self-hosted HTTP mode; actual scope of read-only claims. | Exact package/release, tool registration and handlers, telemetry implementation, auth/configuration docs. |
| 3 | `tech-leads-club-agent-skills` | Installer and MCP staging path confinement; scanner pinning and token exposure; exception policy; fork-PR and merge-queue conditions. | Exact workflow/installer commit, path handling implementation, CI workflow permissions and branch-protection assumptions. |
| 4 | `wshobson-agent-plugins` | Cross-harness permission semantics; missing-policy defaults; approval bypasses; integrity of approval logs; plugin license boundaries. | Exact plugin and adapter revisions, hook implementations, host configuration examples, per-plugin license files. |
| 5 | `microsoft-agent-skills` | Default telemetry collection and opt-out; plugin-specific data flows; breadth of Azure/Foundry operations; inventory/count drift. | Exact repository commit, telemetry hook code, environment opt-out behavior, tool schemas and marketplace inventories. |
| 6 | `agent-toolkit-aws` | Local versus remote execution surfaces; IAM scope; setup side effects; sandbox guarantees; secret-handling hook limitations. | Exact release/commit, tool implementation, IAM policy examples, setup scripts and hook code. |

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
