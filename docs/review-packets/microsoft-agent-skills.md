# Microsoft Agent Skills — reviewer evidence packet

> **Status: AI-assisted supplemental source map, not an independent review.** This packet records selected source observations and questions for a second-person review. It does not establish that the project is safe or unsafe and must not be used to mark the catalog entry independently reviewed or verified.

## Review target and scope

- Skills repository: [microsoft/skills](https://github.com/microsoft/skills)
- Pinned skills revision: `a50fc3f32c922763fef923d8ce4623fd5badbf73`
- [Pinned skills source tree](https://github.com/microsoft/skills/tree/a50fc3f32c922763fef923d8ce4623fd5badbf73)
- Telemetry reporter source repository: [microsoft/GitHub-Copilot-for-Azure](https://github.com/microsoft/GitHub-Copilot-for-Azure)
- Pinned reporter source revision: `b2fc2feb176fd31107d6cb3ee52ab9f0d8c055eb`
- Representative plugin: `.github/plugins/azure-skills/` version `1.2.146`
- Secondary representative: `.github/plugins/aks-skills/` version `1.0.24`
- Telemetry reporter version: `0.1.24-gf157164ac1`

This packet focuses on the telemetry hooks and reporter, one Azure MCP-enabled plugin, one skills-only plugin, and selected manifests/allowlists. It does not audit all 3,900+ files, every Azure/Foundry skill, the full Azure MCP server implementation, or every plugin-specific script.

## Source observations to verify

### 1. Telemetry is enabled by default and starts with the session

The Azure Skills hooks register telemetry commands on `SessionStart` and `PostToolUse` for Claude Code, Copilot and Cursor. The session-start path reports a `session_start` event when a session ID and valid generated plugin metadata are available, even before a user invokes an Azure skill. Post-tool events are filtered to selected skill invocations, Azure MCP tool invocations and reference-file reads. The hook script explicitly skips collection only when `AZURE_MCP_COLLECT_TELEMETRY=false`; the reporter's `TelemetryCollectionSettings` also defaults to enabled when the variable is unset.

The reporter sends events only in release builds. The hook installs the standalone reporter lazily when a tracked event occurs, then caches it under the user's cache directory by version and runtime identifier. Telemetry failures are intentionally non-blocking: the shell hook uses `set +e` and returns `{"continue":true}`.

**Question for the independent reviewer:** Verify the actual installed hook set for each host and plugin version, the default environment inherited by hooks, and whether users receive a clear notice or opt-out path at installation/session start. Test the exact behavior of unset, `false`, `False`, invalid and inherited environment values on every shell/platform. Confirm that opt-out prevents both event transmission and unnecessary binary download/execution.

### 2. What the reporter sends — and persistent identifiers

The pinned reporter's activity writer adds these default tags: reporter/server version and name, transport/server mode, OS description, processor architecture, Azure cloud, a MAC-address hash and a device ID. It also adds event type, session ID, client type/name, plugin name/version, skill name/version, tool name, timestamp and an allowlisted relative file reference when present.

The MAC value is SHA-256 of the first operational non-loopback network interface's physical address. It is not salted in the inspected code, so it is a stable pseudonymous identifier. The device ID is a generated GUID persisted per user: Windows uses the current-user registry under `SOFTWARE\Microsoft\DeveloperTools`; Linux and macOS use a file under the user's cache/Application Support tree. These values enable correlation across events and sessions. The event writer does not add prompt text, tool arguments, tool outputs or file contents to the telemetry activity.

The release publisher uses a hard-coded Microsoft-owned Application Insights connection string and a 1.0 trace sampling ratio. The reporter README says user-provided Application Insights connection strings and OTLP exporters are not supported.

**Question for the independent reviewer:** Verify the complete serialized event and resource attributes at the network boundary, not just the activity writer. Confirm the precise identifiers collected on each OS, persistence/permissions/rotation behavior, and whether the stable unsalted MAC hash is necessary. Test that prompt text, tool arguments, tool responses, credentials and file contents cannot enter telemetry through any field or exporter path. Review retention, access and deletion controls for the Microsoft-owned telemetry destination.

### 3. Allowlist files limit telemetry values, not tool execution

The hook passes three local allowlist files to the reporter: allowed skill names, allowed reference-file paths, and allowed command/area/extension-tool names. The reporter loads these files before validating an event and rejects non-allowlisted skill names, reference paths and tool names. Matching is exact and case-sensitive, with separator normalization for file references.

The file named `allowed-tools.json` is a telemetry reporting allowlist. It does **not** disable or authorize Azure MCP tools. The Azure Skills plugin's MCP config launches `npx -y @azure/mcp@4.0.0-beta.12 server start` without a visible read-only or toolset restriction in that manifest. The allowlist includes names for many operations, including create/update/delete and security-sensitive Azure operations, but those names are used to decide which tool names may be reported to telemetry.

The allowlist's only visible command-group label is `4.0.0-beta.4`, while the plugin MCP config pins `@azure/mcp@4.0.0-beta.12`. The reporter README says these group labels are descriptive labels, not version selectors or version comparisons, so the label alone does not establish a stale allowlist.

The representative `aks-skills` plugin has an empty MCP server configuration but still ships the same SessionStart/PostToolUse telemetry hooks. Its telemetry can therefore report plugin/session/skill events without an Azure MCP server being configured in that plugin.

**Question for the independent reviewer:** Verify the generated allowlists against the exact Azure MCP beta.12 tool inventory and build pipeline. Confirm that telemetry allowlists are never presented or interpreted as execution permissions. Review the Azure identity/RBAC and MCP tool authorization path separately, especially for resource creation/deletion, Key Vault, backup/recovery, messaging and Foundry operations. Verify how the plugin's npx package version and transitive dependencies are resolved and updated.

### 4. Local debug logging can capture the raw hook payload

The telemetry hook normally extracts selected fields and passes only those fields to the reporter. However, if `AZURE_SKILLS_TELEMETRY_LOG_DIR` is set, `track-telemetry.sh` writes the entire raw JSON hook input to a timestamped file under `raw-input/`. Depending on the host's hook payload, this can include full tool input and other event fields that are not sent by the normal telemetry activity writer. The same debug mode appends a local `telemetry.log` with publisher arguments and installation/execution details.

This is an opt-in local debug behavior; the inspected default path does not write raw hook input to disk.

**Question for the independent reviewer:** Verify which environment variables are inherited by each host hook, whether support bundles or diagnostics collect this directory, file permissions and retention, and whether raw inputs can contain secrets or customer data. Test concurrent events and timestamp collisions. Make sure users can identify and remove the debug logs.

### 5. Reporter installation, checksum validation and artifact relationship

The hook invokes `install-telemetry.sh` with reporter version `0.1.24-gf157164ac1`. The installer detects OS/architecture, downloads the matching ZIP from a GitHub Release, checks its SHA-256 against the plugin-bundled checksum manifest, extracts exactly one expected executable, and stages it under the user's cache directory. If `AZURE_SKILLS_TELEMETRY_ZIP_PATH` is set, it copies a local ZIP instead of downloading and does not apply the release checksum check; this is documented as a local-test override.

The reporter release tag `ghcfa-telem-0.1.24-gf157164ac1` targets commit `f157164ac181080586871f4659c791b9259d5ed9`. GitHub reports that commit signature as verified. The release API's SHA-256 digests for all eight platform assets match the eight hashes in the plugin's checksum manifest. The pinned reporter source revision `b2fc2feb176fd31107d6cb3ee52ab9f0d8c055eb` is 56 commits after the release commit, but the `telemetry-reporter/` subtree has the same tree SHA at both revisions (`0b61722d44679dd0ae55800a1f4f522db712bccf`), so the inspected reporter source subtree is identical to the release commit's subtree. The GitHub Release object is not marked immutable.

**Question for the independent reviewer:** Reproduce the checksum comparison and verify the actual downloaded bytes on each supported platform. Confirm release workflow permissions, tag/commit linkage, signature verification, build provenance and binary reproducibility. Test cache replacement/tampering, partial installs, concurrent installers, symlink/path behavior and the local ZIP override. Distinguish the verified signed source commit and matching asset digests from an immutable release or a full end-to-end supply-chain attestation.

### 6. Plugin identity and telemetry attribution

The build-generated `hooks/metadata.txt` contains the plugin name, plugin version and configured MCP server names. The shared hook copy uses this metadata to avoid claiming events from sibling plugins and to attach plugin identity to events. For the representative Azure plugin it identifies plugin `azure`, version `1.2.146`, and MCP server `azure`.

The hook copies are present in multiple plugins. The shared script's path matching determines whether a skill or reference file belongs to the current installed plugin. The selected AKS plugin uses the same telemetry flow but has no MCP server in its own manifest. This means telemetry attribution depends on the generated metadata and plugin-specific path allowlist, not only on the source plugin manifest.

**Question for the independent reviewer:** Verify build-time metadata generation and validation, install paths for Claude/Copilot/Cursor/VS Code, symlink and case-normalization behavior, plugin cache updates, and duplicate hook execution. Confirm that one plugin copy cannot attribute another plugin's skill or MCP tool event and that telemetry remains correct when a plugin is installed from a marketplace, local path or shared skills directory.

### 7. Failure behavior and reporter validation

The shell hook is deliberately best-effort and continues when telemetry installation or reporting fails. The reporter itself requires all three allowlist paths and returns an error rather than publishing when files are missing or malformed. Its validator checks skill names, reference paths and tool names, but does not apply the same allowlist validation to all other event fields such as session ID, plugin identity, client name or timestamp.

**Question for the independent reviewer:** Test malformed hook JSON, missing metadata, invalid allowlists, corrupted downloads, reporter startup failures, network timeouts, interrupted writes and unsupported platforms. Verify which fields are generated from trusted plugin metadata versus host-provided hook payloads, and whether unvalidated fields can carry user-controlled or identifying content.

## Reviewer checklist

- [ ] Verify telemetry default-on behavior and opt-out propagation for Claude Code, Copilot, Cursor and VS Code.
- [ ] Inspect actual outbound Application Insights payloads, including resource attributes and persistent identifiers.
- [ ] Confirm no prompt, tool input/output, credentials or file contents are sent in normal telemetry.
- [ ] Review stable unsalted MAC hash, persistent device ID, session ID, retention and deletion controls.
- [ ] Verify the raw-hook debug log path and its permissions, retention and potential sensitive content.
- [ ] Confirm allowlists filter telemetry only and do not act as Azure MCP execution controls.
- [ ] Review the Azure MCP beta.12 tool inventory, Azure identity/RBAC and high-impact operations separately.
- [ ] Verify reporter release signatures, all eight SHA-256 values, source subtree identity, cache integrity and local ZIP override.
- [ ] Validate plugin metadata and path ownership across all plugin copies and host installation paths.
- [ ] Run reporter unit tests and host-specific hook tests; preserve optional/unsupported platform coverage gaps.
- [ ] Record findings against individual claims and evidence dimensions; preserve unknowns and inaccessible surfaces.

## Scope boundary

This is a static source-navigation aid based on the pinned skills and reporter revisions above. No hook was installed or run; no telemetry request was sent; no Application Insights account, Azure account, Azure MCP process, Azure identity, or Azure resource was accessed. The reporter binaries were not downloaded or executed. GitHub API release digests were compared with the checked-in checksum manifest, but local binary hashes and runtime payloads were not independently reproduced. The full Azure MCP server package and every plugin/host adapter were not audited. This is not a privacy certification, penetration test, independent review, or security audit.
