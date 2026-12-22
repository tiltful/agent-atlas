# Playwright CLI — reviewer evidence packet

> **Status: AI-assisted supplemental source map, not an independent review.** This packet records source locations and questions for a second-person review. It does not establish that the project is safe or unsafe, does not replace independent source inspection, and must not be used to mark the catalog entry independently reviewed or verified.

## Review target

- Upstream: [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli)
- npm package: `@playwright/cli 0.1.27`
- CLI wrapper source revision: `d699ce8a1bab86b75e25caf3c465b821b1ca24a1`
- Playwright Core dependency: `1.67.0-alpha-2026-12-17`
- Core source navigation pin: `01f7b427f20541664905092958f060bac97771ed`
- [CLI pinned source tree](https://github.com/microsoft/playwright-cli/tree/d699ce8a1bab86b75e25caf3c465b821b1ca24a1)
- [Core pinned source tree](https://github.com/microsoft/playwright/tree/01f7b427f20541664905092958f060bac97771ed)

The CLI commit's `package.json` declares version `0.1.27` and exact Playwright / Playwright Core alpha dependencies. Its lockfile records the dependency tarball URLs and SHA-512 integrity values. The package's own published tarball URL and integrity/provenance were not independently retrieved or compared in this pass. The Core SHA is a source-navigation pin for the matching dependency window, not proof that the published package embeds exactly this source tree. Verify the npm artifact before treating these pins as an exact artifact match.

## Source observations to verify

### 1. CLI entrypoint and update check

The package exposes `playwright-cli.js` as its sole `bin` entry. The wrapper parses arguments, performs a best-effort update check for `open`, `attach`, `list`, `install`, and `install-browser`, then dispatches into Playwright Core's CLI client. The update check is skipped when `NO_UPDATE_NOTIFIER` or `CI` is set and is cached for one day.

The update check invokes `npm view @playwright/cli version --json --no-update-notifier` through `child_process.spawn` with `shell: true`, captures stdout, and times out after 1.5 seconds. The package name comes from the installed package's own `package.json`, not directly from the user's command line. The package's visible `package.json` has no install lifecycle scripts; `scripts.update.js` is a repository maintenance script, not a package lifecycle hook.

**Question for the independent reviewer:** Verify the exact npm tarball metadata and all lifecycle behavior after installation. Check whether package metadata can be altered in supported install/update paths, how npm configuration and PATH are inherited, what outbound registry requests occur, and whether update-check behavior creates any meaningful command-execution or privacy concern. Do not label the fixed package-name shell invocation exploitable without a demonstrated attacker-controlled input path.

### 2. Arbitrary code execution and agent permissions

The CLI command registry maps `run-code` to `browser_run_code_unsafe`. At the pinned Core source, the handler compiles caller-supplied JavaScript with Node's `vm`, exposes the live Playwright page and globals including `fetch`, `Buffer`, and `crypto`, and executes the snippet in the Playwright server process. The Core tool description explicitly calls this RCE-equivalent. Supplying `--filename` reads code from a path resolved against the workspace root.

The bundled skill frontmatter grants `Bash(playwright-cli:*)`, so a host that installs and trusts this skill may allow the agent to invoke the unsafe command through that broad command pattern. This is not equivalent to a browser-page-only JavaScript evaluator: the code runs in the local Playwright server process.

**Question for the independent reviewer:** Verify whether `run-code` is available by default in the exact package and how each supported agent interprets the skill's `allowed-tools` field. Establish whether host approval or command allowlists can block this command, what OS permissions and secrets are inherited by the daemon, and whether any real isolation exists. Do not treat Node's `vm` context as an OS security boundary.

### 3. Browser attachment and user-session access

The CLI supports new browser sessions, CDP endpoints, remote-debugging channels, and extension attachment to an existing Chrome or Edge profile. The session-management documentation states that extension attachment can expose the user's tabs, logins, and cookies; users select tabs for the session, and the extension groups them. The registry also enumerates available browser profiles and may show profile names and account/email labels in `list --all`.

**Question for the independent reviewer:** Trace the exact extension approval flow, profile enumeration, tab selection, CDP endpoint handling, reconnect behavior, and session ownership. Verify whether tab scope remains enforced after daemon restart or reconnect, whether credentials/cookies can be exported through storage-state and cookie commands, and what a compromised agent can do with an attached everyday browser. Treat this as a powerful user-authorized capability, not an automatic vulnerability.

### 4. Local daemon IPC and process lifecycle

The CLI client stores session metadata under the user's cache directory and connects to a local socket. On Unix, the socket path is placed under `XDG_RUNTIME_DIR/playwright` when available, otherwise under a username-hash directory in the OS temp directory. The daemon accepts local socket messages for `run` and `stop`; it does not expose a TCP listener for ordinary CLI commands. Session metadata records the socket path, workspace and browser launch configuration.

The `kill-all` path scans process command lines for broad substrings such as `run-mcp-server`, `run-cli-server`, `cli-daemon`, `cliDaemon.js`, and `dashboardApp.js`, then force-kills matching processes. On Windows it uses PowerShell/CIM process enumeration; on Unix it parses `ps auxww`.

**Question for the independent reviewer:** Verify socket directory ownership and modes on Linux/macOS/Windows, race and stale-socket behavior, session-file permissions, and whether another local user/process can impersonate or interfere with a daemon. Review the process-name matching for false positives, cross-user effects and unintended termination. Confirm whether the broad kill behavior is limited to Playwright-owned processes in practice.

### 5. Dashboard network exposure

The dashboard uses an HTTP server with a random URL path prefix and a WebSocket endpoint. The server defaults to `localhost` when no host is supplied. When bound to loopback, it checks Host values and requires browser WebSocket Origin to match the request host. However, the source explicitly states that a random path is not a substitute for access control: anyone who can reach the server can learn the prefix from the root redirect. When the dashboard is bound to a non-loopback host (for example `--host=0.0.0.0`), the Host allowlist is disabled; WebSocket requests without an Origin header are accepted. No user authentication is visible in this dashboard HTTP/WebSocket path.

The dashboard can display and control browser sessions, including live screencast, tabs, navigation and input. Its README documents a foreground HTTP mode with `show --port=9223` and a public-bind example using `--host=0.0.0.0`.

**Question for the independent reviewer:** Test the default bind, explicit public bind, root redirect, random path handling, Host/Origin checks, proxy behavior, WebSocket access, and all dashboard actions. Establish whether an unauthenticated network peer can control sessions or view page content when the operator binds publicly. Document that a random path and same-origin browser check are not authentication; do not assume public binding is protected.

### 6. Filesystem, storage and data exposure

The CLI maps file upload/drop, storage-state load/save, snapshots, screenshots, PDFs, traces, video and other artifacts to Playwright Core tools. The pinned Core upload handler resolves client paths before use; storage-state load resolves the supplied path against the workspace root, while storage-state save writes an output file. The CLI's `run-code --filename` path is also resolved through the workspace resolver. The default CLI configuration and any explicit unrestricted-file-access setting need separate inspection.

**Question for the independent reviewer:** Inspect the exact Core file resolver and all tool handlers for path traversal, symlink handling, output-directory selection, absolute paths, downloads, traces, videos and browser profile storage. Verify whether the CLI's actual default roots match the skill's workspace assumptions and whether a caller can expand them through config. Trace cookies, local storage, screenshots, traces, request data and saved files into agent-visible outputs and persistent locations.

### 7. Skill installation and package contents

The package's `.npmignore` excludes files by default and re-includes `README.md`, `LICENSE`, `playwright-cli.js`, `skillCheck.js`, and `skills/**`. The package installs skill files through the Core CLI daemon. The skill's command allowlist includes the CLI and Playwright's npx command variants. The package lock pins Playwright dependencies to `1.67.0-alpha-2026-12-17` with SHA-512 integrity strings.

**Question for the independent reviewer:** Compare the actual npm tarball file list with `.npmignore` and the source revision. Verify skill-install destinations, overwrite behavior, symlink/path safety, global versus workspace installation, removal/upgrade cleanup, and how the skill's permissions are interpreted by each host. Check the full transitive dependency graph and any package lifecycle scripts in the published artifact.

### 8. Release workflow and provenance

The pinned repository's npm publish workflow runs on a published GitHub Release, uses Node 24, runs `npm ci`, and publishes with `id-token: write` for npm OIDC. Checkout and setup-node actions are pinned by commit SHA. The source repository declares Apache-2.0.

**Question for the independent reviewer:** Verify npm provenance/attestation, release tag protection and approval, workflow permissions, artifact reproducibility, tarball contents and digest, and whether the release tag points to the reviewed commit. Confirm that the published package's source and dependency graph match the claims above.

## Reviewer checklist

- [ ] Resolve the exact npm `0.1.27` tarball URL, integrity and provenance; compare its contents with the pinned source.
- [ ] Confirm the CLI source SHA and exact Playwright Core dependency source/artifact relationship.
- [ ] Inspect update-check behavior, shell invocation, environment inheritance and lifecycle scripts.
- [ ] Trace `run-code` / `browser_run_code_unsafe`, agent skill permissions and local process privileges.
- [ ] Verify CDP/extension attachment, profile enumeration, tab scoping, cookie and storage access.
- [ ] Verify daemon socket path/modes, session metadata permissions and process cleanup behavior.
- [ ] Test dashboard loopback and public-bind behavior, random path, redirect, Host/Origin checks, and authentication.
- [ ] Trace filesystem roots, symlinks, uploads, downloads, storage state, screenshots, traces and videos.
- [ ] Verify skill installation destinations, overwrite/removal behavior and host permission semantics.
- [ ] Inspect npm OIDC provenance, release workflow, tag-to-commit linkage and artifact digest.
- [ ] Record findings against individual claims and evidence dimensions; preserve unknowns and inaccessible surfaces.

## Scope boundary

This is a static source-navigation aid based on selected CLI and Playwright Core files pinned above. No npm tarball was downloaded or installed; no CLI, browser daemon, extension, dashboard, or browser profile was launched; no live dashboard was exposed; no local socket, filesystem boundary, package lifecycle, or host-specific skill permission was dynamically tested. The CLI source pin matches the version declared in its `package.json`, but the exact published tarball and embedded Core artifact relationship remain unverified. This is not a vulnerability report, penetration test, independent review, or security certification.
