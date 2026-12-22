# Cloudflare Agent Skills — reviewer evidence packet

> **Status: AI-assisted supplemental source map, not an independent review.** This packet records selected source observations and questions for a second-person review. It does not establish that the project is safe or unsafe and must not be used to mark the catalog entry independently reviewed or verified.

## Review target and scope

- Upstream: [cloudflare/skills](https://github.com/cloudflare/skills)
- Pinned source revision: `632f781b4a1f889050af7dbf70e83375135ba1ad`
- [Pinned source tree](https://github.com/cloudflare/skills/tree/632f781b4a1f889050af7dbf70e83375135ba1ad)
- Selected first-pass review target: `skills/turnstile-spin/`
- Plugin manifests: `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `.antigravity-plugin/plugin.json`
- Remote MCP configuration: `.mcp.json`

The catalog's first-pass review scope was intentionally narrower than the full Cloudflare skill collection. This packet focuses on the Turnstile Spin wizard and its four helper scripts, selected test coverage, plugin manifests, and the repository-level MCP endpoint declaration. It does not claim a review of every skill, every host adapter, Cloudflare's remote MCP implementation, or the full platform API.

## Source observations to verify

### 1. Remote MCP endpoint and host manifests

The root `.mcp.json` declares a remote HTTP MCP server at `https://mcp.cloudflare.com/mcp`. The Claude and Codex plugin manifests both reference that configuration; the Codex manifest additionally advertises the bundled skills directory and broad platform capabilities. Cursor and Antigravity have their own plugin metadata.

The checked-in configuration does not itself specify a token, local command, account ID, or explicit OAuth flow. That is not evidence that the remote service is unauthenticated: the authentication and authorization behavior is implemented by the remote service and host integration, outside this repository snapshot.

**Question for the independent reviewer:** Verify how each supported host authenticates to the remote endpoint, how account identity and tenant selection are bound to requests, what scopes are requested, how credentials are stored and refreshed, and whether read/write tool capabilities are gated per action. Inspect the live remote server separately; do not infer its implementation from the endpoint URL or plugin description. Compare the manifests against current host schemas and confirm that their permission semantics are not materially different.

### 2. Turnstile auth and account-selection probe

`auth-probe.sh` reads `CLOUDFLARE_API_TOKEN`, copies it into a shell variable, then unsets the exported variable. When it needs account enumeration, it accepts only a canonical absolute executable path for `WRANGLER_BIN`, checks that the binary is outside `PROJECT_ROOT`, and requires an exact `WRANGLER_VERSION` match before invoking `whoami --json`. If the caller supplies `CLOUDFLARE_ACCOUNT_ID` without Wrangler, the script trusts that ID as the candidate account and still performs the API scope probe against it.

To distinguish `Account.Turnstile:Edit` from read-only access, the script sends a POST to the widget collection endpoint with an intentionally invalid empty-name/empty-domains payload. It treats HTTP 400/422 as evidence that the request passed authorization and reached validation, and 401/403 (or a specific 200 error code) as missing scope. If the API unexpectedly accepts the payload and creates a widget, the script detects the returned sitekey and attempts a DELETE cleanup.

The token is passed to curl using a config line on stdin rather than a command-line argument. Wrangler receives it in the child process environment. The script emits account IDs and account metadata to stdout for agent orchestration; it does not emit the token.

**Question for the independent reviewer:** Confirm the current API's authorization-versus-validation order and error semantics for the deliberately invalid POST. Test whether any API response shape can be misclassified as `scope_ok`, whether the safety-net DELETE is reliable and appropriately scoped, and what happens if cleanup fails. Verify environment inheritance, process-list/log exposure for Wrangler, and account-selection behavior across all supported shells and platforms. Treat the probe as a write-capability test with a defensive cleanup path, not as a guaranteed side-effect-free read.

### 3. Widget creation and secret handling

`widget-create.sh` validates required arguments and mode, builds a JSON request body, and sends a POST to the Turnstile widget endpoint. It reads the API token from the environment, unsets the exported variable, and passes the token to curl via stdin configuration. It parses the API response and emits a JSON object containing both the public sitekey and the widget secret on stdout.

The skill instructs the agent to capture the complete stdout in a shell variable, parse the credentials, unset the response variable, report only the sitekey, and store the secret only in the user's own secret store. It forbids printing the full response or writing the secret to disk as part of setup.

**Question for the independent reviewer:** Verify whether all supported agent hosts keep command stdout out of persistent logs, transcripts, telemetry, and tool traces when the skill follows this capture pattern. Check shell tracing, error paths, command failure output, terminal recording, and agent orchestration behavior. Confirm that the secret is never interpolated into a command argument or displayed in a diff. The helper itself necessarily returns the secret to its caller; safe handling depends partly on the invoking host and agent.

### 4. Validation helper and scope of its guarantee

`validate.sh` reads the widget secret from standard input, checks it is non-empty and contains no whitespace, fetches widget metadata using the API token, confirms sitekey/domains/clearance metadata, compares the returned API secret with the supplied secret, then sends a deliberately invalid dummy token to Siteverify. It succeeds only when Siteverify rejects the dummy token with `invalid-input-response` and does not report `invalid-input-secret`. It emits a short structured success result, not the secret.

This is a credential/metadata sanity check, not an end-to-end proof that the customer's real protected backend is correctly enforcing Turnstile. The skill separately requires the agent to exercise the actual backend with a fresh real token and verify replay rejection; if the backend cannot be run, the skill says to report that validation as pending.

**Question for the independent reviewer:** Verify the helper's behavior with malformed JSON, HTTP failures, multiple expected domains, unusual token values, and shell/platform differences. Confirm that the secret remains out of argv, environment after capture, logs, temporary files, and output. Check whether API-token handling and the secret stdin reader behave as intended under interruption and pipeline failure. Keep the helper's limited dummy-token guarantee distinct from actual backend validation.

### 5. Skill persistence and mutable upstream content

`persist-skill.sh` unsets several Cloudflare, Wrangler, GitHub, GitLab, and npm credential variables in its own process. It requires a target ending in `SKILL.md`, resolves the target directory, restricts it to the current project, and refuses a non-empty destination. It creates a temporary directory, clones `https://github.com/cloudflare/skills.git` with a shallow sparse checkout of `skills/turnstile-spin`, copies the bundle, and makes bundled shell scripts executable. The clone does not pin a tag or commit SHA; it installs the repository's remote default-branch state at execution time.

The checked-in offline tests replace Git with a local stub. They cover copying to new and empty directories, preserving non-empty destinations, and reporting a copy failure. They do not exercise a real clone, upstream revision pinning, network interception, symlink edge cases, or host-specific installation behavior.

**Question for the independent reviewer:** Treat the unpinned clone as a supply-chain and reproducibility boundary. Verify whether an agent can install content different from the reviewed commit, how users can inspect or pin the exact content, and whether redirects, repository compromise, or a changed default branch affect the copied bundle. Test target path handling with symlinks, unusual filesystem permissions, concurrent modification, interrupted copies, and all host-specific destination layouts. Confirm that an existing non-empty bundle is never overwritten.

### 6. Skill instructions and user approval gates

The Turnstile Spin skill explicitly asks for confirmation before account setup, domain registration, insertion-point selection, code edits, secret retrieval/storage, and skill persistence. It forbids asking the user to paste a secret into chat, forbids automatic Wrangler installation, disallows package-manager resolution for credential-bearing commands, requires a diff before overwriting code, and limits the feature to adding server-side Siteverify to an existing backend. It also says not to report end-to-end success when the actual backend cannot be tested.

These are agent instructions, not host-enforced authorization controls. Their effectiveness depends on the host's approval system, tool permissions, and the agent's adherence to the prompt.

**Question for the independent reviewer:** Verify each host's actual enforcement of shell execution, command allowlists, file writes, network access, and confirmation prompts. Test whether higher-priority instructions or host policy can override the skill's gates, and whether the skill's broad orchestration instructions create unexpected permission escalation. Distinguish prompt-level safeguards from enforceable controls.

### 7. Release and repository integrity

The selected source tree includes multiple host manifests and scripts, but this pass did not establish the exact published marketplace artifact contents or verify a signed release/provenance chain for every host package.

**Question for the independent reviewer:** Compare each published plugin/marketplace artifact with this pinned tree, verify release tags and commit linkage, inspect repository branch protections and CI coverage, and determine whether any host-specific package transformation changes the scripts or permissions. Check license and attribution at the artifact level.

## Reviewer checklist

- [ ] Verify the exact published artifacts for Claude, Codex, Cursor, Antigravity and any other supported host.
- [ ] Inspect each host's remote MCP authentication, tenant/account binding, scopes, credential storage and write approval behavior.
- [ ] Validate the auth-probe POST response semantics and cleanup behavior against the current Turnstile API.
- [ ] Trace API token handling through Wrangler, curl, shell environments, process metadata and host logs.
- [ ] Trace widget secret handling from API response through stdout, agent tool output, telemetry, storage and final report.
- [ ] Exercise `validate.sh` error paths and distinguish dummy-token validation from real backend enforcement.
- [ ] Verify `persist-skill.sh` destination safety, symlink handling, overwrite protection, and mutable clone supply-chain risk.
- [ ] Compare installed/published skill contents with the reviewed immutable source revision.
- [ ] Test approval and tool permission behavior separately for every supported agent host.
- [ ] Record findings against individual claims and evidence dimensions; preserve unknowns and inaccessible surfaces.

## Scope boundary

This is a static source-navigation aid based on selected files at the pinned Cloudflare Skills revision above. The scripts were inspected but not executed. No Cloudflare account, API token, widget, real backend, browser, remote MCP session, marketplace installation, or secret store was exercised. The remote MCP server implementation and authentication behavior were not inspected. The mutable clone in `persist-skill.sh` was not run. The offline tests were read, not executed in this review pass. This is not a vulnerability report, penetration test, independent review, or security certification.
