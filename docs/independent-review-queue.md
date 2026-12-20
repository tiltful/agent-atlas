# Independent catalog review queue

This queue turns the P0 requirement to independently inspect high-value catalog entries into concrete maintainer work. It is intentionally separate from the AI-assisted first-pass claim reviews already stored in `registry/entries.json`.

**Important:** every item below is still awaiting an independent second reviewer. The existing AI-assisted review is a preparation packet, not an approval. Do not change a catalog entry to `verified`, reduce its security concerns, or describe it as independently reviewed until a different reviewer has inspected the pinned artifact and recorded their own findings.

## Review order

The order reflects the potential impact of the documented permissions and data flows, the breadth of the integration, and the risk of a mistaken recommendation. It is a triage order, not a safety ranking.

| Order | Catalog ID | Pinned artifact currently recorded | Why this gets priority | Independent review focus |
| --- | --- | --- | --- | --- |
| 1 | `playwright-mcp` | `@playwright/mcp 0.0.88`; Playwright Core `1.67.0-alpha-2026-12-17` | Browser control, process execution, filesystem access and network egress; the current review records an unsafe code-execution surface and deployment-boundary concerns. | Re-check tool schemas and execution paths; distinguish browser-only actions from arbitrary code execution; inspect HTTP exposure/authentication, origin/network restrictions, browser profile/session access, file transfer and container boundaries. |
| 2 | `playwright-cli` | `@playwright/cli 0.1.27`; Playwright Core `1.67.0-alpha-2026-12-17` | Similar high-impact browser and local execution surface, but a separate distributable and install route. | Independently inspect CLI commands, package lifecycle, browser/session handling, filesystem/process permissions, network behavior, update and removal paths. Do not copy conclusions from the MCP server review. |
| 3 | `firecrawl-mcp-server` | `3.46.0`; commit `ea0bad168a7f42a89092c698315457594ab30beb` | Local process/filesystem access, credentials, external data transfer and remote browser interaction including code execution and target-site form actions. | Verify local vs hosted boundaries, safeMode scope, `firecrawl_interact`, saved browser profiles, `skipTlsVerification`, file parsing, credentials and billing/data egress. |
| 4 | `sentry-mcp` | `0.40.0`; commit `9ca76bebe6393c6b350db32eeec9d635cfed8eca` | Broad account read/write access, destructive operations, credential forwarding and default-on telemetry. | Re-check per-tool scopes against actual handlers, confirmation/authorization behavior, token routing, telemetry fields/redaction/opt-out, self-hosted HTTP mode and remote-worker scope. |
| 5 | `cloudflare-agent-skills` | commit `632f781b4a1f889050af7dbf70e83375135ba1ad` | Cloud-account write scopes and bundled scripts that can create resources, handle secrets and persist files. | Inspect all scripts in the selected skill, stdout/log handling for secrets, API method side effects, scope probes/cleanup, mutable clone refs, remote MCP scope and unreviewed skill boundaries. |
| 6 | `github-mcp-server` | `v2.4.1`; commit `f93e28a5369e3519df8a5edbad0cb7e1df10a76b` | Account/repository read-write access, credentials and external data transfer can affect source code and repository state. | Verify OAuth scopes and per-tool write behavior, approval boundaries, repository/organization scope, token handling, logging, transport exposure and destructive operations. |
| 7 | `microsoft-agent-skills` | commit `a50fc3f32c922763fef923d8ce4623fd5badbf73` | Broad collection with shell/process, account, browser, database and background execution surfaces plus telemetry. | Validate the representative review scope, telemetry defaults/opt-out, plugin inventory and permission semantics; select high-impact plugins for source-level sampling and document exclusions. |
| 8 | `tech-leads-agent-skills` | commit `790fa0e270b08398d381de1d759c1883d7daf810` | Current first pass records installer path-confinement concerns, mutable versions, scanner exceptions and CI policy bypass conditions. | Reproduce or independently verify path handling and shell interpolation, inspect CI trust boundaries and Snyk policy, check whether fixes or upstream changes have landed. |

## Required second-pass procedure

For each item:

1. Fetch the exact upstream artifact listed above. If the current upstream has moved, preserve the listed revision and separately inspect the current revision; never silently replace the reviewed artifact.
2. Read the primary implementation, package metadata, install path, relevant tests and CI/publish workflow. Follow referenced code paths far enough to verify the material claims.
3. Reassess every material first-pass claim independently. Record confirmed, contradicted, changed-but-unassessed, inaccessible or unknown. Do not infer safety from the absence of a discovered issue.
4. Check permissions and data flows against actual code paths. Separate local execution from hosted execution, optional features from defaults, and documented approval from an enforceable runtime gate.
5. Inspect the exact license and distributable boundary. Record unreviewed dependencies, bundled assets, external services and omitted code explicitly.
6. Record the second reviewer, date, exact artifact revision, method, scope, findings and any follow-up required in `claim_reviews`. Use a reviewer identity distinct from `AI-assisted source review`; do not impersonate a person or label an AI pass as a human review.
7. Update the coarse security status only when the checklist's criteria are met. Preserve `concerns-found` when material risks remain. A completed second pass does not automatically make an entry `verified`.
8. Run registry validation and claim-review reporting. Confirm that each new review matches its claim and evidence class and that no orphaned review inflates coverage.

## Completion tracking

- [ ] Playwright MCP second pass
- [ ] Playwright CLI second pass
- [ ] Firecrawl MCP second pass
- [ ] Sentry MCP second pass
- [ ] Cloudflare Skills second pass
- [ ] GitHub MCP Server second pass
- [ ] Microsoft Agent Skills second pass
- [ ] Tech Leads Club Agent Skills second pass

This queue is not complete until each checked item has a recorded independent review. The queue itself does not satisfy the independent-review release gate.
