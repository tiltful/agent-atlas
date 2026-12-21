# Firecrawl MCP Server — reviewer evidence packet

> **Status: AI-assisted supplemental source map, not an independent review.** This document records source locations and questions to accelerate a second-person review. It does not establish that the project is safe or unsafe, does not replace source re-reading by the independent reviewer, and must not be used to mark the catalog entry independently reviewed or verified.

## Review target

- Upstream: [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server)
- First-pass pinned revision: `ea0bad168a7f42a89092c698315457594ab30beb`
- Package metadata at that revision: `firecrawl-mcp@3.46.0`
- Runtime requirement declared in package metadata: Node.js `>=22.18.0`
- License declared in package metadata: MIT
- Pinned source tree: https://github.com/firecrawl/firecrawl-mcp-server/tree/ea0bad168a7f42a89092c698315457594ab30beb

The pinned revision is the first-pass evidence revision, not a statement about current upstream HEAD or the latest published package. Before reaching a conclusion, independently check current releases, tags, package provenance, and security-relevant changes since this revision.

## Source observations to verify

### 1. Hosted mode, safe mode, and the interactive browser tool

At the pinned revision, the CLI entry point sets `safeMode: hosted`, `fileAccess: hosted ? 'upload' : 'local'`, and `requireCredential: hosted`. It selects the HTTP transport for hosted mode. See [src/index.ts, lines 26–49](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/index.ts#L26-L49).

The server describes safe mode as restricting browser actions and webhooks ([src/server.ts, lines 1188–1190](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/server.ts#L1188-L1190)). In the shared scrape schema, safe mode omits the `actions` field, but `skipTlsVerification` remains present outside that conditional ([src/server.ts, lines 1649–1674](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/server.ts#L1649-L1674)).

Separately, `firecrawl_interact` is registered with a schema that accepts a natural-language prompt or executable code, and the code language can be Bash, Python, or Node. Its description says it can click controls, fill and submit forms, and run browser code; it warns that form submission can affect the live target site. The registration is visible at [src/server.ts, lines 4329–4364](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/server.ts#L4329-L4364), and execution delegates to the Firecrawl client at [lines 4388–4424](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/server.ts#L4388-L4424).

**Question for the independent reviewer:** Does hosted `safeMode` intentionally leave `firecrawl_interact` available, and what server/API-side policy constrains it? Trace the remote execution environment, network egress, browser isolation, saved team profiles, form submission, and any restrictions applied after the MCP schema. Do not infer a local-machine shell from the Bash/Python/Node labels: establish where each runtime executes and what it can access.

### 2. TLS verification override

The shared scrape schema includes the optional `skipTlsVerification: boolean` field without conditioning it on `SAFE_MODE` ([src/server.ts, lines 1649–1674](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/server.ts#L1649-L1674)). The parse options schema also includes the same field ([src/server.ts, around line 1840](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/server.ts#L1828-L1848)).

**Question for the independent reviewer:** Confirm whether this option is accepted by the hosted API, what exact TLS connection it affects, whether it disables certificate verification for the target fetch or another hop, and whether hosted policy overrides or rejects it. The field's presence alone does not prove that TLS verification is actually disabled in every deployment.

### 3. Hosted versus local file parsing

The CLI configures hosted mode with `fileAccess: 'upload'` and local mode with `fileAccess: 'local'` ([src/index.ts, lines 34–43](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/index.ts#L34-L43)). The parse schema selects a hosted upload flow or local-file flow based on that setting ([src/server.ts, lines 1911–1914](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/server.ts#L1911-L1914)). Hosted parse describes `filePath` as a caller-side path used to produce upload instructions, not a path the hosted server reads or stats; the upload continuation uses a short-lived `uploadRef` ([src/server.ts, lines 1880–1908](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/server.ts#L1880-L1908)).

**Question for the independent reviewer:** Trace the full upload URL, headers/fields, expiry, size limits, storage lifetime, deletion behavior, and whether file bytes or metadata are sent to Firecrawl or other providers. Verify the local mode's path handling and whether any path can be read outside the intended user-selected scope.

### 4. Credential admission and tool gating

The service authentication layer extracts bearer credentials and distinguishes Firecrawl API keys from Firecrawl OAuth tokens ([src/service/auth.ts, lines 31–48](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/service/auth.ts#L31-L48)). The hosted tool guard changes the listed tool surface for sessions whose supplied credential is marked invalid, and rejects calls for those sessions ([src/service/tool-guard.ts, lines 8–42](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/src/service/tool-guard.ts#L8-L42)).

**Question for the independent reviewer:** Follow the complete credential lifecycle beyond these excerpts: OAuth introspection and cache behavior, API-key validation, environment fallback, per-request outbound credentials, token redaction in logs/errors, and which credential is sent to which Firecrawl endpoint. Distinguish the hosted service's own credentials from caller-supplied credentials and self-hosted API configuration.

### 5. Installation and supply-chain boundaries

At the pinned revision, package metadata declares `firecrawl-mcp@3.46.0`, a runtime floor of Node.js `>=22.18.0`, and dependencies including `firecrawl@4.61.0` and `@modelcontextprotocol/server@2.5.0` ([package.json](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/package.json)).

The README recommends `npx -y firecrawl-mcp@latest` for local installation, documents a hosted endpoint, and warns users not to put API keys in the server URL or agent chat ([README installation section](https://github.com/firecrawl/firecrawl-mcp-server/blob/ea0bad168a7f42a89092c698315457594ab30beb/README.md)). It also documents local HTTP host/origin restrictions and the security implications of binding beyond loopback.

**Question for the independent reviewer:** Verify the published npm artifact against the pinned source, inspect lockfile and build/publish workflow, dependency provenance, Docker image digest/tag behavior, and whether setup examples store secrets in protected client settings rather than project files or shell history. Check whether `latest` is used in the actual deployment path being assessed.

## Reviewer checklist

- [ ] Resolve the current release/tag and compare it with the first-pass SHA above.
- [ ] Verify the published package and container artifact correspond to the reviewed source.
- [ ] Trace all MCP tools, not only the README's advertised common tools.
- [ ] Establish the exact execution location and sandbox boundary for browser interaction and code execution.
- [ ] Verify target-site side effects, browser profile persistence, and session teardown.
- [ ] Verify `safeMode` behavior end-to-end, including interact, webhooks, actions, and API-side enforcement.
- [ ] Trace TLS verification behavior for scrape and parse.
- [ ] Trace local and hosted file parsing, upload data, retention, and deletion.
- [ ] Trace credentials, OAuth introspection, outbound requests, telemetry/logging, and redaction.
- [ ] Inspect Dockerfile, lockfile, CI/release workflows, permissions, and rollback path.
- [ ] Record findings against individual claims and evidence dimensions; preserve unknowns and inaccessible surfaces.

## Scope boundary

This packet is a source-navigation aid based on a static read of selected files at the pinned revision. No package was installed, no server was launched, no live target site was interacted with, no hosted account was exercised, and no dynamic network, sandbox, credential, or retention behavior was tested. It is not a vulnerability report, penetration test, independent review, or security certification.
