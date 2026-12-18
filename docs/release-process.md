# Release and maintenance policy

This document defines how Agent Atlas publishes compatible knowledge-base updates and how records move through their lifecycle. A release is a reviewed snapshot of the catalog, schemas, platform matrix, consumer protocol, and optional CLI; it is not a certification that every listed integration is safe or compatible with every host.

## Versioning

Agent Atlas uses Semantic Versioning for tagged repository releases: `vMAJOR.MINOR.PATCH`.

- **PATCH** — factual corrections, refreshed evidence dates, typo fixes, and non-semantic metadata improvements. Existing schemas and documented consumer behavior remain compatible.
- **MINOR** — additive catalog records, capability IDs, platform records, optional metadata fields, examples, and backward-compatible CLI features.
- **MAJOR** — breaking schema changes, removal or renaming of capability IDs, incompatible CLI behavior, or changes to the consumer protocol that require maintainers or downstream consumers to adapt.

The `format_version` fields in JSON documents version their individual data formats and are independent of the repository release number. Increment a format version only when its schema/semantics require it; document migration steps in the same change.

Before the first stable `v1.0.0`, releases may use `v0.MINOR.PATCH`; breaking changes may occur between minor releases and must be called out in release notes. Do not imply a stability guarantee for untagged commits.

## Release gate

A release candidate must satisfy all applicable items:

1. CI passes on every supported Python version, including schema validation, repository consistency checks, compilation, and unit tests.
2. Catalog counts, status totals, platform counts, manifest paths, and human-readable indexes agree with machine-readable sources.
3. Every `verified` entry has current upstream evidence, a clear license state, a concrete install route, scoped compatibility claims, and documented limitations.
4. Any `reviewed` or `concerns-found` security status is tied to an exact version, date, and review scope. Missing permission or data-flow metadata remains unassessed.
5. The consumer acceptance scenarios have been run on the host products and project types required by the [readiness gate](roadmap.md#release-readiness-gate), with product/surface/version, outcomes, and limitations recorded. Markdown readability alone is not a portability test.
6. Approval boundaries, least-privilege behavior, rollback guidance, and post-install verification have been exercised; no test performs real side effects without explicit authorization.
7. Release notes summarize added, changed, deprecated, and removed records; schema/CLI migrations; known limitations; and evidence freshness.

A passing CI run is necessary but not sufficient. If live host testing or security review is incomplete, publish only as an explicitly limited preview or defer the release; never mark the project fully release-ready by changing status text alone.

## Catalog lifecycle

- `discovered` and `researching` are discovery leads, not install recommendations.
- `verified` means the catalog's evidence threshold has been met for the documented scope. It is not a security certification or universal compatibility claim.
- `deprecated` means an entry is retained for migration/history but should not be newly selected by default. Record the reason and preferred successor where one exists.
- `rejected` means review found a concrete reason not to include or recommend it. Preserve a concise rationale to prevent repeated rediscovery.

When a project is renamed, transferred, archived, compromised, or materially changes its installation route, update the canonical identity and status promptly. Do not silently redirect an old record to an unrelated successor.

## Evidence freshness and re-review

Re-check volatile details immediately before a user-facing installation recommendation. At minimum, review verified records before each tagged release for upstream identity, supported versions/surfaces, installation instructions, license, release/activity signals, and security-relevant changes.

Trigger an earlier review when:
- the upstream project publishes a major release or changes its install mechanism;
- the agent host changes its extension, permission, or MCP model;
- a security advisory or credible supply-chain concern appears;
- permissions, credentials, data flows, telemetry, or retention behavior change;
- a user reports a broken link, incompatible version, or unsafe behavior.

If evidence cannot be refreshed, downgrade the record to `researching` or mark the specific claim unknown. Do not retain `verified` merely because it was once correct.

## Deprecation and removal

Deprecate rather than delete a record when users may have existing installations or workflows that depend on it. Include the reason, date, migration guidance, and successor when known. Remove a record only when it is a duplicate with no independent value, was never a valid project, or must be removed for legal/security reasons; preserve relevant history in release notes without retaining harmful instructions or material.

Capability IDs are stable discovery identifiers. Avoid renaming them. If a breaking rename is unavoidable, document old-to-new mappings and the release in which the old ID stops being accepted.

## Maintainer responsibilities

- Keep the README, manifest, schemas, catalog indexes, platform matrix, and roadmap synchronized.
- Require source links and last-checked dates for catalog claims.
- Keep host-specific instruction files as thin adapters to canonical guidance.
- Review contributions for duplicate scope, provenance, licensing, security boundaries, and task relevance.
- Use pull requests for changes to catalog data, schemas, platform claims, and consumer instructions.
- Delete merged or superseded topic branches after confirming their changes are present in the default branch; never delete the default branch or an unmerged branch with unique work.
- Use gitmoji + Conventional Commits for commit subjects.

## What a release does not mean

A release does not mean every record is verified, every host feature is enabled, every candidate has been security-audited, or every AI agent has passed portability tests. State the tested scope and remaining unknowns explicitly.
