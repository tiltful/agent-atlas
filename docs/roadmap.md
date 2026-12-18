# Roadmap

Agent Atlas is being built in layers. A capability should not be marked ready merely because a repository or marketing page exists.

## Foundation — in progress

- [x] Separate third-party components from host-native platform capabilities.
- [x] Define JSON Schemas for both registries.
- [x] Keep evidence, compatibility, security review state, and check dates explicit.
- [x] Provide read-only catalog search and inspection.
- [x] Generate review-only installation plans with explicit uncertainty acknowledgements.
- [x] Validate registries and local documentation links in CI.
- [x] Test the CLI and registry structure across supported Python versions.
- [ ] Complete feature-level platform research beyond the initial five platforms.
- [ ] Expand the catalog across the taxonomy without sacrificing evidence quality.
- [ ] Independently review and runtime-test high-value catalog entries.

## Resolver

- [ ] Inspect a target repository's languages, frameworks, build tools, and deployment environment.
- [ ] Accept a task description and derive capability requirements.
- [ ] Rank the smallest useful set of catalog components and native platform features.
- [ ] Explain every recommendation, dependency, compatibility decision, and rejected alternative.
- [ ] Produce a reproducible plan with pinned versions and provenance.

## Safe integration

- [ ] Implement platform-specific adapters with explicit installation targets.
- [ ] Add dry-run, diff preview, approval gates, and rollback.
- [ ] Preserve existing user configuration and never overwrite silently.
- [ ] Require least-privilege permissions and isolate executable components where possible.
- [ ] Add a lockfile for selected component versions and integrity metadata.

## Release readiness

- [ ] Decide and add a repository license.
- [ ] Package the CLI for installation and publish versioned releases.
- [ ] Add release automation and migration policy for registry schema changes.
- [ ] Establish a recurring stale-entry review process.
- [ ] Publish a documented support matrix and security response process.

## Non-goals

- Installing every available skill or plugin.
- Treating popularity, stars, or marketplace presence as a security review.
- Claiming compatibility based only on shared file formats.
- Automatically executing upstream installers without an explicit user approval step.
