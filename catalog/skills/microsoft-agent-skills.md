# Microsoft Agent Skills

> Microsoft-maintained skills, custom agents, AGENTS.md templates, plugins, and MCP configurations for Azure SDKs and Microsoft AI Foundry development.

- **ID:** `microsoft-agent-skills`
- **Type:** skill
- **Category:** software-engineering / cloud-infrastructure / agent-platforms
- **Capabilities:** `cloud-infrastructure`, `backend-development`, `ai-ml-development`
- **Status:** researching
- **Upstream:** https://github.com/microsoft/skills
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

Microsoft-maintained skills, custom agents, AGENTS.md templates, plugins, and MCP configurations for Azure SDKs and Microsoft AI Foundry development.

## When to use it

Use for Azure SDK and Microsoft AI Foundry development, including the specific services and SDKs covered by the repository's skills.

## When not to use it

The upstream explicitly labels the repository work in progress. Do not treat it as a complete Microsoft documentation source or install all skills; select only the relevant service/SDK.

## Compatibility

The repository documents skills CLI installation and agent-specific directories such as .github/skills. Verify current host discovery and the exact skill's maturity.

Check the exact target platform, surface, and version. Do not infer universal compatibility from the Agent Skills file format or the existence of a plugin manifest.

## Requirements and installation

See the [official upstream installation instructions](https://github.com/microsoft/skills#quick-start). Select individual skills/plugins where possible and do not install the full collection by default.

## Security and privacy

The repository includes skills, custom agents, plugins, and MCP configurations. Review each component separately; MCP configuration may expose remote services or credentials. Prefer only the narrow skill needed for the task.

Atlas has not performed an independent code/security review. Review the exact selected skill, plugin, scripts, manifests, and requested permissions before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/microsoft/skills)
- [Official installation documentation](https://github.com/microsoft/skills#quick-start)
