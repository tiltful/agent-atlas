# Microsoft Playwright CLI

> Microsoft Playwright command-line browser automation tool with optional Agent Skills installation, designed for coding-agent workflows with lower context overhead than loading a large MCP tool surface.

- **ID:** `playwright-cli`
- **Type:** tool
- **Category:** browser-automation / testing / software-engineering
- **Capabilities:** `browser-automation`, `testing`
- **Status:** researching
- **Upstream:** https://github.com/microsoft/playwright-cli
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

Microsoft Playwright command-line browser automation tool with optional Agent Skills installation, designed for coding-agent workflows with lower context overhead than loading a large MCP tool surface.

## When to use it

Use for coding-agent browser testing, UI smoke tests, headed debugging, repeatable browser interactions, and projects that benefit from CLI commands plus skill instructions.

## When not to use it

Choose Playwright MCP instead when persistent MCP tool context, rich page introspection, or long-running MCP-native loops are specifically needed. Do not use persistent browser profiles for untrusted or shared workspaces.

## Compatibility

Official README documents Node.js 20+, CLI installation, and skills installation for Claude Code, GitHub Copilot, and other coding agents. It supports a skills-less workflow via CLI help.

Do not infer that MCP protocol compatibility guarantees every tool works in every host. Check the target platform's current documentation and inspect the server's actual tool definitions.

## Requirements and installation

- Node.js 20 or newer.
- Install the CLI using the [official instructions](https://github.com/microsoft/playwright-cli#installation).
- Install optional agent skills using the upstream `playwright-cli install --skills` command, selecting the correct target for the active agent.

## Security and privacy

Executes browser automation and can interact with authenticated websites. Browser sessions retain cookies/storage in memory during the session; the persistent option stores profile state on disk. Review target URLs, session handling, headed/dashboard exposure, and scripts before use.

Atlas has not performed an independent code/security review. Review the exact release, browser profile behavior, requested network destinations, and data flows before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/microsoft/playwright-cli)
- [Official installation documentation](https://github.com/microsoft/playwright-cli#installation)
