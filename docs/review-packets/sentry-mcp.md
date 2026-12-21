# Sentry MCP — reviewer evidence packet

> **Status: AI-assisted supplemental source map, not an independent review.** This packet identifies source locations and questions for a second-person review. It does not establish safety or insecurity, replace independent source inspection, or qualify the catalog entry as independently reviewed or verified.

## Review target

- Upstream: [getsentry/toolkit](https://github.com/getsentry/toolkit)
- First-pass pinned revision: `9ca76bebe6393c6b350db32eeec9d635cfed8eca`
- Package/repository context: Sentry CLI, MCP server, and shared packages in one repository.
- Pinned source tree: https://github.com/getsentry/toolkit/tree/9ca76bebe6393c6b350db32eeec9d635cfed8eca

This SHA is the first-pass evidence revision, not a claim about current upstream HEAD or the currently published package. Before concluding, check current releases, package provenance, deployment revision, and security-relevant changes since this commit.

## Source observations to verify

### 1. Tool surface includes writes and destructive operations

The pinned `packages/mcp-core/src/toolDefinitions.json` declares 89 tool definitions. The surface includes read/search tools as well as direct mutation tools. Examples include:
- `update_issue` (resolve, ignore/archive, reopen, assign, change priority);
- `add_issue_note`, `link_issue`, and `unlink_issue`;
- `create_project`, `update_project`, `create_team`, `add_team_to_project`, `remove_team_from_project`;
- alert and monitor create/update/delete operations;
- dashboard create/update/delete;
- DSN create/update;
- `approve_snapshot`.

Several delete descriptions explicitly state that the operation is permanent or irreversible. The tool definitions attach `requiredScopes` metadata, but the presence of a scope label is not by itself proof that every endpoint's effective authorization is least-privilege or that the scope is enforced consistently.

**Question for the independent reviewer:** Build a complete inventory of all 89 definitions, classify each as read, write, destructive, externally notifying, or sensitive-data export, and compare every declared scope with the actual Sentry API endpoint permission and server-side authorization. Pay particular attention to destructive tools whose declared scopes look broad or unusual (for example dashboard delete/create definitions using `org:read` in the tool metadata). Determine whether API authorization adds protections and whether the MCP server adds confirmation gates beyond natural-language descriptions.

Source: [toolDefinitions.json at pinned revision](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/mcp-core/src/toolDefinitions.json).

### 2. Stdio credentials, account routing, and self-hosted HTTP

The stdio auth guide says `SENTRY_AUTH_TOKEN` (or legacy `SENTRY_TOKEN`) takes precedence over a stored login; stored credentials are refreshed through the CLI credential flow. Organization tokens carry a Sentry host claim and are refused when sent to a different host ([stdio-auth.md, lines 11–47](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/docs/operations/stdio-auth.md#L11-L47)).

The same guide documents self-hosted `SENTRY_HOST`/`SENTRY_URL`, including plain `http://` deployments ([lines 73–108](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/docs/operations/stdio-auth.md#L73-L108)). It describes per-call routing across stored accounts for organizations, while static tokens disable account routing ([lines 110–140](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/docs/operations/stdio-auth.md#L110-L140)). The README also documents remote `Sentry-Bearer` forwarding and states that the worker does not store, validate, exchange, or refresh that upstream token.

**Question for the independent reviewer:** Trace the full credential path for stored OAuth accounts, environment tokens, deprecated aliases, and remote `Sentry-Bearer`. Verify host binding at every outbound request, redirect behavior, account selection and cache invalidation, token refresh, logs/errors, and whether any user-controlled region URL can redirect credentials to an unintended host. For self-hosted plain HTTP, determine precisely which credentials and data cross the network without TLS and what operator warnings/mitigations exist. Do not equate documented host checks with tested enforcement.

Sources: [stdio-auth.md](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/docs/operations/stdio-auth.md), [README](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/README.md).

### 3. Telemetry defaults and data captured

At the pinned revision, telemetry is enabled by default unless disabled by `SENTRY_CLI_NO_TELEMETRY`, `DO_NOT_TRACK`, or a persistent CLI preference; if the preference database cannot be read, the code falls through to enabled ([telemetry.ts, lines 117–172](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/cli/src/lib/telemetry.ts#L117-L172)).

MCP stdio startup initializes telemetry with Sentry's own DSN, includes server version/distribution, transport, upstream host and MCP URL, and may attach the stored user's ID/email. The configuration sets `tracesSampleRate: 1` and enables the Vercel AI integration with `recordInputs: true` and `recordOutputs: true`. Failed envelopes may be stored and retried; opting out clears stored envelopes ([server.ts, lines 286–350](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db7d10e89bb83769489/src/lib/mcp/server.ts) — verify this link against the pinned source path and line range).

The MCP scrubber recursively traverses event values and, in the visible pattern list, targets OpenAI-style keys, generic Bearer tokens, and Sentry org tokens ([telem/sentry.ts, lines 9–27 and 32–90](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/mcp-core/src/telem/sentry.ts#L9-L90)). A separate helper redacts email addresses from free-form log text, while the code explicitly preserves `user.email` in event context ([lines 210–225](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/mcp-core/src/telem/sentry.ts#L210-L225)).

**Question for the independent reviewer:** Establish exactly which events, span attributes, prompts, model inputs/outputs, tool arguments/results, error messages, user identifiers, and endpoint metadata are emitted for real MCP calls. Verify whether Vercel AI integration input/output recording captures user or customer content in this code path, what Sentry-side retention/access controls apply, and whether redaction covers every credential format and nested payload. Test adversarial formats (URL credentials, query params, cookies, custom headers, multiline values, encoded tokens, secrets split across fields). Do not treat a three-pattern scrubber or the comment “No PII” as proof that no personal or customer data is transmitted.

Sources: [server.ts](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/cli/src/lib/mcp/server.ts), [telemetry.ts](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/cli/src/lib/telemetry.ts), [telem/sentry.ts](https://github.com/getsentry/toolkit/blob/9ca76bebe6393c6b350db32eeec9d635cfed8eca/packages/mcp-core/src/telem/sentry.ts).

### 4. Remote versus stdio deployment boundaries

The README describes the remote service as middleware to the upstream Sentry API and offers direct remote auth with a user-supplied Sentry token. It separately documents a stdio mode using the local CLI credential store. These are distinct trust boundaries and should not be assessed as if they were one deployment.

**Question for the independent reviewer:** Identify the deployed remote worker revision, authentication middleware, OAuth/token forwarding behavior, request isolation, rate limits, logging, and secret storage. For stdio, inspect local process permissions, credential-store protection, MCP client environment inheritance, and whether untrusted workspace configuration can influence the executable, arguments, or environment. Verify behavior for the exact deployment and client configuration under review.

## Reviewer checklist

- [ ] Check current upstream release/tag and deployed revision against the pinned SHA.
- [ ] Inventory all 89 tool definitions and classify read/write/destructive/export/notification behavior.
- [ ] Validate every `requiredScopes` entry against endpoint authorization; explain unusual scope mappings.
- [ ] Trace destructive operation confirmation and recovery/rollback behavior.
- [ ] Trace stored login, env token, remote `Sentry-Bearer`, host scope, redirects, and account routing.
- [ ] Assess plain-HTTP self-hosted configuration and credential exposure.
- [ ] Inspect telemetry initialization, opt-out precedence, queued/offline envelopes, retry, and deletion.
- [ ] Determine actual prompt/input/output capture and Sentry-side retention/access controls.
- [ ] Test redaction across token formats, nested payloads, URLs, headers, errors, and AI provider telemetry.
- [ ] Inspect remote worker deployment, OAuth middleware, and stdio local process/configuration boundary.
- [ ] Record findings per claim/evidence class; retain unknowns and inaccessible surfaces.

## Scope boundary

This packet is a static source-navigation aid based on selected files at the pinned revision. No npm artifact was installed, no MCP server or Cloudflare worker was launched, no live Sentry account was exercised, no API calls were made, and no dynamic telemetry or retention behavior was tested. It is not a vulnerability report, penetration test, independent review, or security certification.
