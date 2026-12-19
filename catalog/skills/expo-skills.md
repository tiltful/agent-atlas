# Expo Skills

- **ID:** `expo-skills`
- **Type:** Skill collection and agent plugin
- **Capabilities:** `mobile-development`, `frontend-engineering`
- **Status:** Researching
- **Upstream:** https://github.com/expo/skills
- **Reviewed revision:** [`759923e0f388`](https://github.com/expo/skills/commit/759923e0f388dbdab41d014a47fbf87a74bf6621)
- **License:** MIT

## What it provides

The repository contains **23 main-plugin skills** and **2 separate experimental skills**.

- Framework skills cover Expo/React Native project structure, routing, native UI, animation, data fetching, native modules, brownfield integration, upgrades, and more.
- EAS service skills cover app-store submissions, hosting, workflows, OTA updates, Observe, and remote simulators. These services can incur plan or third-party costs.
- The separate `expo-experiments` plugin contains `expo-mascot` and `expo-migrate-module`; its README explicitly warns that experimental skills may be rewritten, renamed, or removed.

The main `expo` plugin also bundles a remote OAuth-authenticated Expo MCP server.

## Compatibility

Documented native/plugin routes:

- Claude Code — official plugin marketplace.
- Codex — OpenAI-curated marketplace and Agent Plugins manifest.
- Antigravity — dedicated plugin manifest and CLI installation.
- Grok Build — root Agent Plugins manifest.
- Cursor — documented marketplace path using the Claude manifest and MCP config.

The README documents skills CLI installation for Cursor, OpenCode, GitHub Copilot, Windsurf, Gemini, Cline, AMP, Factory Droid, Antigravity, Kiro CLI, and similar agents.

These are upstream-documented routes, not live compatibility tests. Host-specific manifest precedence and MCP configuration differ; see the pinned AGENTS.md before assuming that one manifest applies to every client.

## Installation

Use the [upstream README](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/README.md) for exact installation commands. Choose the stable `expo` plugin or install the separate `expo-experiments` plugin only when the experimental APIs are needed.

The main plugin registers the remote MCP endpoint `https://mcp.expo.dev/mcp` and uses OAuth. Review the [official Expo MCP documentation](https://docs.expo.dev/eas/ai/mcp/) before authenticating; the server provides more than documentation search.

## Security review

**Concerns found — scoped review.**

Static review at revision `759923e0f388dbdab41d014a47fbf87a74bf6621` covered the root manifests and MCP configurations plus the EAS App Stores, Hosting, Observe, Simulator, Workflows, and Update instructions, selected helper scripts, and the simulator tunnel reference.

Important boundaries:

- The remote MCP server can trigger/cancel builds and workflows, submit builds to app stores, inspect production metrics/crashes/Sentry issues, create billable sandboxes, execute shell commands in those sandboxes, and upload/download artifacts.
- The simulator workflow stores a session ID, daemon URL, and token in `.env.eas-simulator`; the skill warns that the file may not be gitignored automatically.
- A `--public-link` simulator session can be viewed by anyone and, on iOS, can allow control of the app and access to logs. The skill says not to pass that link to others casually.
- The local Metro tunnel URL is publicly reachable while active. The signed URL authenticates tunnel creation, not requests to the public URL; URL randomness is not access control.
- EAS Build uploads project archives. `.easignore` takes precedence over `.gitignore`, so secrets must be excluded from the build archive explicitly.
- EAS Hosting examples show secrets supplied as CLI arguments; avoid copying literal secret values into shell history or logs.

The collection also contains meaningful safeguards: explicit production-update approval, store-release target checks, private capture and redaction of EAS JSON/logs, simulator session cleanup, tunnel approval, and warnings about public links. The concerns are about the privilege and data-exposure surface of the integrated toolchain, not evidence of a malicious payload.

This is not a full audit of all 312 repository paths, every skill/reference, the external MCP server or expo-mcp implementation, live OAuth permissions, build archives, or actual EAS operations. No MCP login, build, deployment, store submission, sandbox, tunnel, or simulator session was executed.

## License

The root LICENSE and both plugin manifests declare MIT. Individual assets or third-party references may carry additional notices.

## Maintenance and provenance

- Default-branch HEAD inspected: `759923e0f388dbdab41d014a47fbf87a74bf6621` (2026-12-17).
- GitHub published releases: none returned on 2026-12-19.
- Main `expo` plugin version: `1.17.11`.
- Separate `expo-experiments` plugin version: `0.4.2`.
- Repository archived: no.

## Evidence

- [Pinned README](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/README.md)
- [Pinned AGENTS.md](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/AGENTS.md)
- [Pinned root license](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/LICENSE)
- [Pinned main plugin manifest](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/plugin.json)
- [Pinned main MCP config](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/mcp.json)
- [Pinned experimental plugin README](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo-experiments/README.md)
- [Pinned EAS Simulator skill](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/skills/eas-simulator/SKILL.md)
- [Pinned simulator tunnel exposure guidance](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/skills/eas-simulator/references/run-your-app.md)
- [Pinned App Stores skill](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/skills/eas-app-stores/SKILL.md)
- [Official Expo MCP documentation](https://docs.expo.dev/eas/ai/mcp/)

Last checked: 2026-12-19.
