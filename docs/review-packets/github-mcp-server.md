# GitHub MCP Server — reviewer evidence packet

> **Status: AI-assisted supplemental source map, not an independent review.** This packet records selected source observations and questions for a second-person review. It does not establish that the project is safe or unsafe, and must not be used to mark the catalog entry independently reviewed or verified.

## Review target

- Upstream: [github/github-mcp-server](https://github.com/github/github-mcp-server)
- Release: `v2.4.1`, published 2026-12-17 and marked immutable by GitHub
- Annotated tag object `bb22a46b3b3734ba99571b463b4f9a89d290cf92` points to the pinned source commit below; GitHub's tag verification reports `verified: false`, reason `unsigned`. Release immutability is not a cryptographic tag signature.
- Pinned source commit: `f93e28a5369e3519df8a5edbad0cb7e1df10a76b`
- [Pinned source tree](https://github.com/github/github-mcp-server/tree/f93e28a5369e3519df8a5edbad0cb7e1df10a76b)
- Relevant local entrypoints: `cmd/github-mcp-server/main.go`, `internal/ghmcp/server.go`, `pkg/http/server.go`, `pkg/http/handler.go`
- Release artifacts include per-platform archives and a SHA-256 checksum file. This pass did not download artifacts, verify their checksums, or inspect an attestation bundle.

## Deployment boundary: local versus hosted

The source repository implements local `stdio` and self-hosted `http` commands. Its `docs/remote-server.md` describes GitHub's hosted service at `https://api.githubcopilot.com/mcp/` as built using this repository as a library and an internal repository, with additional hosted-only tools. The hosted service's internal implementation, identity middleware, tenant routing, and deployment configuration are not present in this source tree.

Do not infer that the hosted endpoint has exactly the same tool inventory, authentication, rate limiting, data retention, or runtime controls as this local release. Review hosted service claims separately against hosted documentation and deployment evidence.

## Source observations to verify

### 1. Authentication modes and token authority

The local `stdio` command supports three mutually exclusive authentication paths:

- Personal access token from `GITHUB_PERSONAL_ACCESS_TOKEN`.
- Interactive OAuth login using PKCE with a loopback callback, with device-code fallback where needed. Official builds can use a baked-in public-client identifier/secret on github.com; the documentation explicitly states that a distributed client secret is not confidential and that PKCE is the protection for the authorization code.
- GitHub App installation-token auth using an App ID, installation ID, and RSA private key. The server signs short-lived JWTs and exchanges them for installation tokens; the provider caches and refreshes tokens before expiry. The key can be read from a configured path or supplied through an environment variable. There is deliberately no private-key command-line flag.

The local `http` command is different: clients supply their own `Authorization: Bearer` token on each request. The server parses the header and uses the supplied token for GitHub API calls; it does not use the stdio OAuth login manager. The HTTP listener defaults to all interfaces when `--listen-host` is empty.

**Question for the independent reviewer:** Verify token classification, expiry/revocation behavior, refresh handling, and all host-specific authentication paths. For GitHub App auth, inspect private-key file permissions and lifetime, installation scope, repository selection, token refresh, and secret exposure in process environments/logs. For OAuth, inspect state/PKCE, callback binding, device flow, client registration, token lifetime, and persistence. For HTTP, verify every route rejects missing/invalid credentials as intended and that deployments bind to loopback or use a correctly configured trusted proxy and TLS.

### 2. HTTP bearer authentication, CORS and network exposure

The HTTP router installs CORS middleware globally and advertises `Access-Control-Allow-Origin: *`. The source comments justify this on the basis that authentication uses explicit bearer headers rather than ambient cookies. MCP routes pass through request-body size limits, bearer-header extraction, request configuration, MCP method parsing, and PAT scope handling. Missing Authorization headers receive a 401 with a protected-resource metadata challenge; malformed or unsupported authorization formats receive a 400. The local HTTP listener defaults to `:8082` and binds all interfaces unless `--listen-host` is set.

The MCP handler intentionally leaves the SDK's cross-origin protection unset because the server uses bearer tokens rather than cookie authentication. This design assumes browser clients do not have ambient credentials to attach; a leaked bearer token remains sufficient to authorize requests from any origin.

**Question for the independent reviewer:** Verify that no route or alternate transport bypasses bearer extraction, and that every operation is tied to the same token context. Test browser-based MCP clients, preflight behavior, proxy and base-path handling, TLS termination, token leakage through browser extensions or logs, and invalid-token behavior. Confirm that wildcard CORS is acceptable for the actual bearer-token threat model and does not become an ambient-credential path through a proxy or host integration. Treat an all-interface bind as a deployment exposure that requires network controls, not as authentication.

### 3. OAuth scopes, PAT filtering and fail-open visibility

The OAuth scope definitions include broad scopes such as `repo`, `project`, `gist`, and `write:packages` in the default set. High-risk `delete_repo`, `workflow`, `codespace`, and organization/enterprise admin scopes are not in the default set. The stdio OAuth configuration requests the default set unless the operator supplies `--oauth-scopes`; the requested set also filters tools. OAuth scope challenges are available in HTTP mode only when `--scope-challenge` is enabled (the flag defaults to false).

For classic PATs, the HTTP middleware fetches `X-OAuth-Scopes` from GitHub and filters tools based on those scopes. If that fetch fails, it logs a warning and continues without the scope context. Fine-grained PATs do not expose the classic scope header and are not filtered by this mechanism. OAuth scope-challenge middleware likewise continues to the handler if scope fetching fails. GitHub's API remains the final authority and can reject operations that the token cannot perform; tool visibility/filtering should not be mistaken for an independent authorization boundary.

**Question for the independent reviewer:** Verify the full scope map against each tool's actual REST/GraphQL operation and GitHub permission model. Test classic and fine-grained PATs, OAuth tokens, GitHub App installation tokens, scope-fetch outages, empty scope headers, and public/private repository paths. Confirm that fail-open behavior only affects discovery/challenge UX and cannot result in a successful operation outside the token's actual GitHub permissions.

### 4. Default tool surface and write capabilities

The server-configuration guide documents the default toolsets as `context`, `repos`, `issues`, `pull_requests`, and `users`. However, the pinned source also marks `ToolsetMetadataCopilot` with `Default: true`, and the inventory builder expands every toolset carrying that metadata flag. This is a source/documentation discrepancy that must be resolved against the effective runtime inventory; do not assume the documented five-toolset list is complete. Read-only mode is false by default. The default repository, issue, pull-request and Copilot toolsets include write-capable operations such as creating/updating repository files, creating repositories, pushing files, issue/comment writes, pull-request creation and updates, review writes, pull-request merges, and Copilot assignment/automation operations where enabled. Many write tools carry `ReadOnlyHint: false`, but MCP annotations are hints to the client and are not themselves a server-side user-approval gate.

The server provides explicit `--read-only`, toolset, per-tool, and exclusion controls. In HTTP mode, per-request headers can narrow within the server's static tool universe; static server-side read-only and exclusions act as upper bounds. The docs describe lockdown mode as a best-effort content filter to reduce prompt-injection risk, not an authorization boundary.

**Question for the independent reviewer:** Build an exhaustive mapping from tool name to operation, required scope, toolset, read-only annotation, and any confirmation gate. Verify default tool inventory against the documentation and remote toolset descriptions. Test whether HTTP request headers can ever widen server-configured tool access or disable a server-side read-only bound. Confirm that clients do not treat `ReadOnlyHint`, tool descriptions, or lockdown mode as enforceable authorization.

### 5. Destructive operations and multi-round-trip confirmation

Repository deletion is explicitly marked destructive and requires the `delete_repo` and `repo` scopes. Its handler first resolves and records the repository ID, seals a short-lived request state, and asks the user to type the exact `owner/repo` name through form elicitation. On the follow-up call it validates the sealed state, target identity, expiry, user acceptance, and exact typed name before deleting. It requires the multi-round-trip protocol version and form elicitation capability.

The HTTP server disables repository deletion and automation deletion when `GITHUB_MCP_SERVER_MRTR_STATE_KEY` is not configured. With the key configured, the state is protected by the request-state sealer. Other write tools, including pull-request merge and issue/comment writes, are not universally wrapped in the same confirmation flow; their authorization relies on tool configuration, the client/operator approval model, and GitHub permissions.

**Question for the independent reviewer:** Trace every destructive or high-impact tool, including repository/automation deletion, merge, branch/file writes, workflow actions, issue and review mutations, and Copilot automation management. Verify that confirmation state is authenticated, expires, binds to the intended target, cannot be replayed or substituted, and is correctly handled by clients. Check what happens when clients lack elicitation support, the request-state key is missing/rotated, or the server runs behind multiple replicas. Distinguish tool-level confirmation from host approval and GitHub-side permission checks.

### 6. GitHub API credential forwarding and redirect handling

The local server builds REST, GraphQL and raw-content clients with a bearer-auth transport. It restricts token attachment to the configured GitHub REST, upload, GraphQL and raw-content hosts. The transport applies the token on each request hop, so the explicit host allowlist is important: it prevents a redirect to an off-host URL from receiving the credential. An empty allowlist would preserve older behavior and attach the token to all hosts, so verify all construction paths use the restricted list.

**Question for the independent reviewer:** Inspect all REST, GraphQL, raw-content, upload, OAuth and App-token HTTP clients. Test same-host and off-host redirects, alternate ports, GHES URL normalization, proxy behavior, custom API hosts, and any request path that bypasses the shared bearer transport. Verify that secrets, raw response bodies and authorization headers are not emitted through command logging, debug logs, error responses, or telemetry.

### 7. OAuth callback and container networking

Native PKCE callbacks bind to `127.0.0.1` and use a random port by default. The callback validates a cryptographically random state value before exchanging the authorization code. A fixed callback port that cannot bind is fatal rather than silently switching flows. Inside a container the callback binds to all interfaces so Docker port forwarding can reach it; the docs warn to publish it only on host loopback (for example `127.0.0.1:8085:8085`). Device-code flow is used where a host browser cannot reach the callback.

**Question for the independent reviewer:** Verify callback state handling, port-race behavior, timeout/cancellation, device-flow polling, and the exact behavior when a container port is published on a public interface. Test the callback behind proxies and on shared hosts. Confirm that OAuth authorization URLs and device codes are kept out of model context when URL elicitation is available, and understand the fallback when the client cannot support it.

### 8. Release, build and container provenance

Release `v2.4.1` is marked immutable and publishes platform archives plus a checksum file. The GoReleaser workflow is tag-triggered, uses pinned action commit SHAs, has `contents: write`, `id-token: write`, and `attestations: write` permissions, and generates build provenance attestations for the output archives. GoReleaser builds static binaries with `CGO_ENABLED=0`; the Dockerfile pins Node, Go and distroless base images by digest and builds the runtime binary into a distroless image.

The GoReleaser config invokes `go mod tidy` and `go generate ./...` before building and uses a semver range for the GoReleaser tool version. The Dockerfile injects the OAuth client ID/secret as BuildKit secrets and passes them to Go linker flags; the source docs state these distributed-client values are public/non-confidential. This is not equivalent to injecting a private GitHub App key.

**Question for the independent reviewer:** Verify the release tag-to-commit linkage, archive checksums, provenance attestations, workflow permissions, tag protection, build reproducibility, Docker image digest, and exact generated artifacts. Inspect whether build-time OAuth client values are treated as public and whether any sensitive values can enter build logs or layers. Review the mutable toolchain range and all transitive dependencies.

## Reviewer checklist

- [ ] Verify immutable release tag and source commit; download and verify platform archive checksums and provenance.
- [ ] Map PAT, OAuth, GitHub App, and HTTP bearer authentication end to end.
- [ ] Test HTTP listener binding, CORS, token parsing, protected-resource metadata, and proxy/base-path behavior.
- [ ] Map each tool to scopes, toolset, actual GitHub permissions, and write/destructive behavior.
- [ ] Verify classic/fine-grained PAT scope filtering and fail-open error paths.
- [ ] Verify the default tool inventory and the server-side read-only/exclusion upper bounds.
- [ ] Trace deletion confirmation, encrypted request state, expiry, replay resistance and multi-replica behavior.
- [ ] Test token redirect restrictions across REST, GraphQL, raw-content, upload and custom-host paths.
- [ ] Inspect OAuth callback PKCE/state, device flow, container bind and fixed-port behavior.
- [ ] Inspect release workflow, build secrets, dependency graph, Docker image and artifact provenance.
- [ ] Review hosted GitHub MCP separately; do not infer hosted behavior from this local source tree.
- [ ] Record findings against individual claims and evidence dimensions; preserve unknowns and inaccessible surfaces.

## Scope boundary

This is a static source-navigation aid based on selected files at the pinned local release source revision. No local server was built or launched; no PAT, OAuth login, GitHub App, GitHub account, HTTP endpoint, MCP client, repository mutation, remote hosted service, or Docker container was exercised. Release assets and attestations were listed but not downloaded or verified. The hosted GitHub MCP server uses additional internal code that is not available in this repository. This is not a vulnerability report, penetration test, independent review, or security certification.
