# Contributing to Agent Atlas

Thank you for helping make the agent ecosystem easier to navigate.

## Before adding an item

- Find the canonical upstream repository or official documentation.
- Search the catalog for duplicates and related alternatives.
- Confirm that the item is a real, accessible project.
- Check its license and whether redistribution is permitted.
- Prefer maintained upstream projects; document inactivity when relevant.

## Required entry information

Every entry must include:

- Canonical name and URL
- Capability type, taxonomy category, and one or more task-oriented capability IDs from `registry/capabilities.json`
- Short, factual description
- Use cases and non-use cases
- Supported agents and integration method
- Prerequisites and installation route
- License, when identifiable
- Security considerations
- Evidence links and last-checked date
- Catalog status

Use [the entry template](catalog/_templates/entry.md). Keep [the machine-readable manifest](atlas.manifest.json) and [agent-facing instructions](ATLAS.md) synchronized when repository structure or the consumer workflow changes. Respect the separate [code license](LICENSE) and [documentation/data license](LICENSE-DATA.md); upstream terms always take precedence for third-party material.

## Platform capability records

Host-native features do not belong in the third-party component catalog. Update `platforms/capabilities.json` instead, using one record per platform and one independently assessed cell per capability dimension. Keep `docs/agent-capability-matrix.md` synchronized with the JSON source of truth. Every positive or negative claim must have direct official evidence. Use `unknown` when evidence is insufficient. Track parallel execution separately from Git worktree isolation, and distinguish project instructions from persistent memory.

## Compatibility language

Use only these levels:

- **Native** — explicitly supported by the agent itself.
- **Adapter** — works through a documented adapter or conversion layer.
- **MCP** — connects through a compatible MCP client.
- **Manual** — can be used after manual setup, but there is no maintained adapter.
- **Unknown** — not verified.
- **No** — known not to work.

Do not mark an integration as Native merely because a format is technically readable.

## Security review

At minimum, inspect:

- Install and update scripts
- Shell or code execution
- Filesystem access and scope
- Network destinations and outbound requests
- Environment variables and secret handling
- Telemetry and data retention
- Known access/action classes in `security.permission_classes` and inbound, outbound, and local data flows in `security.data_flows`; omit either field when unassessed
- Permission model and sandbox assumptions
- Dependency provenance and release integrity

A security note is not a guarantee of safety. Follow [the security review model](docs/security-model.md), record the inspected version and installation route, and do not mark an item reviewed based only on its README or a marketplace badge.

## Portable handoff checklist

- [ ] A new AI agent can discover the entry point from the README and root `ATLAS.md`.
- [ ] The consumer workflow does not require the Atlas CLI or a specific model vendor.
- [ ] The agent is told to inspect the target project's actual stack and active host before recommending anything.
- [ ] The workflow prefers existing/native capabilities and selects a minimal set.
- [ ] Installation, credentials, hooks, and configuration writes require approval for concrete changes.
- [ ] Unknown compatibility, licensing, or security details remain explicitly unknown.

## Pull request checklist

- [ ] Canonical source is linked.
- [ ] No duplicate entry exists.
- [ ] Capability IDs accurately describe outcomes the item provides and exist in the controlled vocabulary.
- [ ] Claims are supported by evidence.
- [ ] Compatibility is accurately qualified.
- [ ] License is checked or marked unknown.
- [ ] Security considerations and the review scope are documented.
- [ ] If status is `reviewed` or `concerns-found`, the exact reviewed version, date, and scope are recorded.
- [ ] Known permission classes and data flows are recorded; missing metadata is not presented as evidence of no permissions or no external data transfer.
- [ ] Any compatibility claim has direct upstream evidence.
- [ ] Both registry schemas and repository consistency checks pass.
- [ ] Platform capability claims have official feature-level evidence.
- [ ] The CLI and test suite pass.
- [ ] Markdown and registry data agree.
- [ ] Last-checked date is current.
