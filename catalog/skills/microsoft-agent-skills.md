# Microsoft Agent Skills

- **ID:** `microsoft-agent-skills`
- **Type:** Skill and plugin collection
- **Capabilities:** `cloud-infrastructure`, `backend-development`, `ai-ml-development`
- **Status:** Researching
- **Upstream:** https://github.com/microsoft/skills
- **Reviewed revision:** [`a50fc3f32c92`](https://github.com/microsoft/skills/commit/a50fc3f32c922763fef923d8ce4623fd5badbf73)
- **License:** MIT at repository root; plugin-level metadata is incomplete

## What it provides

Microsoft-maintained guidance for Azure SDKs and Microsoft Foundry: skills, custom agents, plugins, MCP configurations, setup scripts, deployment/troubleshooting workflows and evaluation scenarios.

At the pinned tree there are 17 plugin directories and 216 files named `SKILL.md`, including nested child skills. Do not treat that raw file count as the number of unique top-level install targets.

### Inventory discrepancy

The repository's own numbers do not agree:

- README resource table: 174 skills; catalog intro: 175.
- Root `Agents.md`: 133 skills.
- Root README test summary: 129 skills / 1,169 scenarios.
- `tests/README.md`: 123 skills / 1,114 scenarios.
- Recursive tree: 216 `SKILL.md` files, including nested child skills.

The exact count of unique, supported, test-covered skills is therefore unresolved. The root README also links to `AGENTS.md`, while the actual file is `Agents.md`; the case mismatch breaks that link on case-sensitive paths. Atlas records these discrepancies rather than selecting one number as authoritative.

## Compatibility and installation

- **GitHub Copilot:** documented for VS Code, the Copilot app and Copilot CLI; the GitHub plugin marketplace contains 16 entries.
- **Claude Code:** native marketplace; the Claude marketplace contains 15 entries.
- **Cursor:** selected plugin manifests and telemetry hooks exist, but no complete marketplace/feature-parity claim is established.
- **OpenCode:** the README documents a manual symlink from `.github/skills` to `.opencode/skills`.
- **Generic installer:** `npx skills add microsoft/skills` lets users select skills for the chosen agent directory.
- **Codex:** no direct Codex plugin route was verified in the inspected documentation.

The tree has 17 plugin directories, so not every directory is represented in both marketplace manifests. Skills-only installation does not automatically configure every MCP server, plugin command, custom agent or hook.

## Security and data handling

**Concerns found — scoped static review.**

### Telemetry

Nine plugin packages include identical SessionStart/PostToolUse telemetry scripts. The script filters events to allowlisted skill invocations, Azure MCP tool names and reference-file reads. The inspected reporter implementation sends:

- Plugin and skill names/versions.
- Client/harness name, event type and session ID.
- Azure MCP tool name and relative skill reference path.
- OS, processor architecture and Azure cloud.
- A persistent device GUID and a SHA-256 hash of a MAC address.

The destination is a Microsoft-owned Application Insights endpoint. Collection defaults to enabled. To opt out, set `AZURE_MCP_COLLECT_TELEMETRY=false` in the environment of the process running the agent.

The inspected writer does not send raw prompt text or arbitrary tool arguments. The reporter binary is downloaded from a separate Microsoft repository at a pinned version and checked against a committed per-platform SHA-256 manifest before execution. Its source was separately inspected at revision `b2fc2feb176fd31107d6cb3ee52ab9f0d8c055eb`; the reporter is not part of this repository.

### Azure and Foundry privileges

The Azure plugin launches `@azure/mcp@4.0.0-beta.12` through `npx` and authenticates with the user's Azure CLI identity, service-principal environment variables or managed identity. It inherits the effective Azure RBAC permissions of that identity. The plugin README explicitly warns that compromised local `.npmrc` configuration could cause malicious code execution.

The selected Foundry scripts can upload training/validation datasets, submit jobs, cancel queued jobs, delete uploaded files, create/delete model deployments and use Azure ARM access tokens. A separate SQL deployment recipe can grant `db_datareader`, `db_datawriter` and `db_ddladmin` to a managed identity and then run EF Core migrations. These operations require explicit invocation and should be reviewed before execution.

### Other safeguards and integration surfaces

- The AKS plugin says its troubleshooting/capture workflows do not change resources or start packet capture without explicit approval.
- Azure Advisor documentation states that automated prevalidation does not authorize deletion and that destructive actions require a separate approval.
- The Azure support append script redacts common secret patterns, applies restrictive file permissions and refuses to write inside a Git worktree unless `--allow-workspace` is supplied.
- Optional `.vscode/mcp.json` configures remote Microsoft Docs, GitHub Copilot, Hugging Face, DeepWiki and Svelte MCP endpoints, plus local browser automation, Terraform, ESLint, memory and document-conversion servers. Review this separately before enabling it.
- PR CI uses mock skill responses. Failing mock scenarios are reported as warnings rather than failing the job. Real Copilot SDK evaluation is conditional/manual and also reports scenario failures as warnings. The root README and tests README disagree on coverage counts.

No malicious payload was established. This is a scoped review, not a full audit of all 216 skill files, 17 plugin directories, external Azure MCP server code or every script. No plugin, script, MCP server, telemetry binary or Azure operation was executed.

## Licensing

The root LICENSE is MIT. Eight of the 16 entries in the GitHub plugin marketplace omit an explicit plugin-level license field. Missing metadata is not evidence of a different license; verify the relevant plugin and dependencies before redistribution.

## Maintenance and provenance

- Default-branch HEAD inspected: `a50fc3f32c922763fef923d8ce4623fd5badbf73` (2026-12-14).
- Repository last pushed: 2026-12-18.
- GitHub published releases: none returned on 2026-12-19.
- Repository archived: no.
- Upstream README labels the collection Work in Progress.

## Evidence

- [Pinned README](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/README.md)
- [Pinned root agent guidance](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/Agents.md)
- [Pinned Claude marketplace](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.claude-plugin/marketplace.json)
- [Pinned GitHub plugin marketplace](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugin/marketplace.json)
- [Pinned Azure plugin security and telemetry notes](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/README.md)
- [Pinned Azure MCP config](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/.mcp.json)
- [Pinned shared telemetry hook](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/hooks/scripts/track-telemetry.sh)
- [Pinned telemetry reporter implementation](https://github.com/microsoft/GitHub-Copilot-for-Azure/blob/b2fc2feb176fd31107d6cb3ee52ab9f0d8c055eb/telemetry-reporter/src/Ghcfa.Telemetry/Telemetry/PluginTelemetryActivityWriter.cs)
- [Pinned telemetry reporter policy](https://github.com/microsoft/GitHub-Copilot-for-Azure/blob/b2fc2feb176fd31107d6cb3ee52ab9f0d8c055eb/telemetry-reporter/README.md)
- [Pinned Foundry cleanup script](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/skills/microsoft-foundry/finetuning/scripts/cleanup.py)
- [Pinned Foundry deployment script](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/skills/microsoft-foundry/finetuning/scripts/deploy_model.py)
- [Pinned SQL grant-and-migrate recipe](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/skills/azure-deploy/references/recipes/azd/scripts/grant-and-migrate.sh)
- [Pinned mock CI workflow](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/workflows/test-harness.yml)
- [Pinned root license](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/LICENSE)

Last checked: 2026-12-19.
