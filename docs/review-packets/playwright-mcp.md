# Playwright MCP — reviewer evidence packet

> **Status: AI-assisted supplemental source map, not an independent review.** This packet records source locations and questions for a second-person review. It does not establish that the project is safe or unsafe, does not replace independent source inspection, and must not be used to mark the catalog entry independently reviewed or verified.

## Review target

- Upstream package: [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
- Package version: `@playwright/mcp 0.0.88`
- MCP wrapper source revision: `8725bb0ab6791d126c60561ba9c78b2782fe7779`
- Playwright dependency: `1.67.0-alpha-2026-12-17`
- Playwright core source revision inspected for that dependency window: `01f7b427f20541664905092958f060bac97771ed`
- Package tree: https://github.com/microsoft/playwright-mcp/tree/8725bb0ab6791d126c60561ba9c78b2782fe7779
- Core source tree: https://github.com/microsoft/playwright/tree/01f7b427f20541664905092958f060bac97771ed

The wrapper and core revisions are separate repositories. The package lock pins the Playwright dependency to the dated alpha version, while the core SHA above is a source-navigation pin found in the matching release window. Verify the npm tarball's embedded dependency and provenance before treating these source trees as an exact artifact match. Do not silently substitute current main for either pin.

## Source observations to verify

### 1. HTTP transport: host validation is not client authentication

At the pinned Playwright core revision, `startMcpHttpServer` installs an HTTP request handler that checks the request Host against `allowedHosts` unless `*` is configured. The code comment describes this as DNS-rebinding protection. It then dispatches requests to SSE or Streamable HTTP handlers. No authentication check appears in this request path. The SSE GET path creates a session and connects an MCP server; the Streamable HTTP path creates a session on POST. See [http.ts](https://github.com/microsoft/playwright/blob/01f7b427f20541664905092958f060bac97771ed/packages/playwright-core/src/tools/utils/mcp/http.ts).

The CLI exposes `--host` (including `0.0.0.0`) and `--allowed-hosts`; the latter is documented as a host allowlist and accepts `*` to disable the check. The same CLI exposes `--port` for HTTP/SSE transport. See [program.ts](https://github.com/microsoft/playwright/blob/01f7b427f20541664905092958f060bac97771ed/packages/playwright-core/src/tools/mcp/program.ts).

**Question for the independent reviewer:** Confirm the effective network exposure for each supported transport and deployment. Establish whether an external reverse proxy, network policy, or other deployment layer supplies authentication. Test missing/forged Host headers, DNS rebinding, cross-origin browser requests, session identifiers, and bind-address combinations. Do not describe the Host allowlist as authentication.

### 2. Arbitrary JavaScript execution is explicitly RCE-equivalent

The core tool registry includes `browser_run_code_unsafe`. Its handler compiles and executes caller-supplied JavaScript in a Node-side VM context, exposes globals including `fetch`, `Buffer`, `crypto`, and web APIs, and passes the live Playwright page. It can also read a supplied file resolved against the workspace root. See [runCode.ts](https://github.com/microsoft/playwright/blob/01f7b427f20541664905092958f060bac97771ed/packages/playwright-core/src/tools/backend/runCode.ts).

The official Playwright MCP guide explicitly states that this tool executes arbitrary JavaScript in the Playwright server process and is RCE-equivalent, and says to enable it only for trusted MCP clients: [official documentation](https://playwright.dev/docs/getting-started-mcp#running-playwright-code).

**Question for the independent reviewer:** Verify whether the unsafe tool is exposed by default in the exact package/configuration, whether capability filtering can disable it, and what process permissions, environment variables, filesystem access, network access, and OS/container isolation apply. A VM context must not be assumed to be a security sandbox. Check whether a client can invoke the tool without a separate approval boundary.

### 3. Filesystem scope and browser profile persistence

The CLI provides `--allow-unrestricted-file-access`; its description says this permits access outside workspace roots and file URLs. The default description says access is restricted to workspace roots (or the current working directory if no roots are configured), and file URLs are blocked. The file-upload handler resolves supplied paths through the client-filename resolver before passing them to Playwright. See [program.ts](https://github.com/microsoft/playwright/blob/01f7b427f20541664905092958f060bac97771ed/packages/playwright-core/src/tools/mcp/program.ts) and [files.ts](https://github.com/microsoft/playwright/blob/01f7b427f20541664905092958f060bac97771ed/packages/playwright-core/src/tools/backend/files.ts).

The official guide says the default profile is persistent and preserves login state and cookies; `--isolated` starts a fresh profile. The extension mode can attach to selected tabs in the user's existing browser profile after a user approval step. See [profile and extension documentation](https://playwright.dev/docs/getting-started-mcp#user-profile).

**Question for the independent reviewer:** Trace root discovery, symlink resolution, explicit output paths, uploads/downloads, traces, video, storage-state files, and profile directories. Determine whether workspace roots are trusted and whether an untrusted MCP client can request paths outside them. Verify exactly what extension approval grants and whether tab selection remains enforced after reconnect/resume.

### 4. Browser capabilities, page-controlled tool descriptions, and data exposure

The core tool registry includes navigation, page evaluation, network inspection/routing, cookies/storage, file upload, screenshots, traces, and other browser operations. Optional capability groups are added by configuration. WebMCP can expose tools registered by the current page; the official documentation warns that tool names, descriptions, schemas, and results originate from the page and must be treated as untrusted input. See [tools.ts](https://github.com/microsoft/playwright/blob/01f7b427f20541664905092958f060bac97771ed/packages/playwright-core/src/tools/backend/tools.ts) and [official WebMCP documentation](https://playwright.dev/docs/getting-started-mcp#webmcp).

**Question for the independent reviewer:** Inventory the default and opt-in tool surfaces separately. Inspect whether page-controlled WebMCP definitions can induce privileged actions or confuse the client, and trace cookies, storage state, network request/response bodies, screenshots, traces, and downloads into tool results and output files. Confirm what is retained after session disposal.

### 5. Packaging, Docker, and release workflow

At the pinned wrapper revision, `package.json` declares Apache-2.0, Node.js >=20, and exact Playwright/Playwright Core alpha dependencies. `package-lock.json` pins package tarball URLs and integrity digests. The Dockerfile runs the server as an unprivileged `node` user but starts Chromium with `--no-sandbox`; it also exposes the HTTP service through the image entrypoint. See [package.json](https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/package.json), [package-lock.json](https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/package-lock.json), and [Dockerfile](https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/Dockerfile).

The npm publish workflow uses GitHub Actions OIDC for npm publishing and pins checkout/setup-node actions by commit SHA. The Docker publish pipeline uses Azure DevOps and publishes to Microsoft Container Registry. See [publish.yml](https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/.github/workflows/publish.yml) and [publish-docker.yml](https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/.azure-pipelines/publish-docker.yml).

**Question for the independent reviewer:** Verify npm provenance/attestation and published tarball contents against the source revision, inspect all lifecycle scripts and transitive dependencies, confirm Docker image digest and build provenance, and assess the implications of Chromium `--no-sandbox` in the actual deployment. Determine whether the public HTTP listener is bound only to loopback by default and whether published run instructions make that clear.

## Reviewer checklist

- [ ] Resolve the current npm release and compare it with `0.0.88`; record the exact tarball URL and integrity/provenance.
- [ ] Confirm the wrapper source SHA and exact Playwright dependency source/artifact relationship.
- [ ] Inspect all default and opt-in MCP tools, including `browser_run_code_unsafe`.
- [ ] Trace HTTP/SSE authentication, Host/Origin checks, bind addresses, session lifecycle, and reverse-proxy assumptions.
- [ ] Verify workspace-root enforcement, symlinks, file upload/download, output paths, and unrestricted-file-access behavior.
- [ ] Verify persistent profile, cookies, storage-state, extension tab approval, and session teardown.
- [ ] Trace browser network, storage, screenshots, traces, and WebMCP data into client responses and retained files.
- [ ] Inspect Docker runtime user, Chromium sandbox settings, image digest, build provenance, and release permissions.
- [ ] Record findings against individual claims and evidence dimensions; preserve unknowns and inaccessible surfaces.

## Scope boundary

This packet is a static source-navigation aid based on selected wrapper/core files and official documentation. No npm package was installed, no MCP server or browser was launched, no live HTTP exposure was tested, no client was connected, and no dynamic filesystem, browser-profile, credential, or network behavior was exercised. The source pin relationship between the wrapper and alpha Playwright dependency still needs artifact-level confirmation. This is not a vulnerability report, penetration test, independent review, or security certification.
