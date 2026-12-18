# Sentry Skills

> Sentry-maintained Agent Skills for engineering workflows such as code review, commits, pull requests, settings audits, and Sentry-specific development practices.

- **ID:** `sentry-skills`
- **Type:** skill
- **Category:** software-engineering / security / observability
- **Capabilities:** `observability`, `code-quality`
- **Status:** researching
- **Upstream:** https://github.com/getsentry/skills
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

Sentry-maintained Agent Skills for engineering workflows such as code review, commits, pull requests, settings audits, and Sentry-specific development practices.

## When to use it

Use for Sentry engineering conventions, code review, commit/PR workflows, and agent configuration audits. For setting up Sentry in a customer project or debugging production Sentry data, consult the separate sentry-for-ai/toolkit products.

## When not to use it

The repository describes skills for Sentry employees; do not assume every skill is a general-purpose Sentry integration or the right tool for customer production debugging.

## Compatibility

The upstream repository documents the following compatibility information:

The repository follows Agent Skills and documents skills CLI installation, plus a Claude Code plugin marketplace. Confirm exact skill and client compatibility.

Agent Skills format compatibility does not guarantee that every client discovers every skill or supports every optional frontmatter field. Check the target platform's current documentation.

## Requirements and installation

See the [official upstream instructions](https://github.com/getsentry/skills#installation). Select individual skills where supported instead of installing an entire collection by default.

## Security and privacy

Some skills may be organization-specific or assume internal workflows. Inspect the selected skill contents and scripts before use; do not expose customer telemetry or internal data without authorization.

Atlas has not performed an independent code/security review. Review the exact selected skill, its referenced files, scripts, and requested permissions before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/getsentry/skills)
- [Installation/documentation](https://github.com/getsentry/skills#installation)
