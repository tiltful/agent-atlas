# Roadmap

The product goal is a portable repository that any AI agent can read and use as a decision reference. Atlas should not require a specific model, vendor, CLI, or runtime. The executing agent inspects the user's actual environment and carries out approved integration work using its own available tools.

## Portable agent handoff

- [x] Add a root-level agent entry point (`ATLAS.md`) with assess → verify → propose → approve → install → verify workflow.
- [x] Add a machine-readable repository manifest and schema.
- [x] Add thin host-specific entry points for Gemini CLI, GitHub Copilot, and Aider while retaining shared instructions as the canonical source.
- [x] Document cross-agent project instruction files, scoped rules, skills, agents, prompts, hooks, MCP configuration, and memory.
- [x] Separate consumer instructions from maintainer instructions.
- [x] Define explicit consent, least-privilege, prompt-injection, and rollback requirements.
- [x] Document the optional CLI; do not make it a prerequisite for using the knowledge base.
- [x] Write a repeatable cross-agent portability acceptance-test specification.
- [ ] Execute the handoff tests against multiple unrelated agent products and real project types.
- [ ] Add concise task-specific examples for backend, frontend, DevOps, research, design, and security workflows.

## Knowledge quality and coverage

- [x] Separate third-party components from native platform capabilities.
- [x] Define schemas and CI validation for the catalog, task-capability vocabulary, and platform registries.
- [x] Add a controlled task-oriented capability vocabulary and map catalog entries to it.
- [x] Use capability aliases in the optional CLI to improve task-to-candidate retrieval.
- [x] Add optional structured inbound/outbound/local data-flow metadata and populate it for reviewed core integrations.
- [ ] Expand platform records using official feature-level documentation and surface/version distinctions.
- [x] Add initial source-backed game-development and 3D skill families plus Blender's official MCP integration.
- [x] Split project-instruction support from persistent-memory support in the host capability matrix.
- [ ] Expand catalog coverage across the taxonomy without sacrificing source quality.
- [ ] Independently inspect high-value entries, install paths, and security surfaces.
- [ ] Add freshness automation and stale-entry review reports.
- [ ] Add provenance/pinning fields for exact package versions and commit digests.

## Resolver and integration tooling (optional)

The portable protocol is the primary integration mechanism. CLI automation is a convenience layer, not a dependency.

- [x] Read-only catalog search and inspection.
- [x] Transparent heuristic candidate ranking with explicit uncertainty filters.
- [x] Review-only plans.
- [ ] Improve candidate ranking with explainable multi-factor scoring and dependency/conflict resolution.
- [ ] Add project inventory output and explicit gap reports against the task capability requirements.
- [ ] Add lockfile generation for approved plans.
- [ ] Consider platform-specific installer helpers only where safer and more reliable than native agent tools.

## Release readiness

- [x] Add code and curated-content licensing boundaries.
- [x] Add security policy, issue templates, Dependabot, and cross-version CI.
- [ ] Publish a tagged release and versioning/migration policy.
- [ ] Establish contributor/reviewer expectations for verified records.
- [ ] Document support lifecycle and deprecation policy.

## Non-goals

- Installing Atlas itself as a prerequisite.
- Forcing users to use Atlas CLI.
- Automatically installing every item or a prebuilt mega-bundle.
- Treating popularity, stars, or marketplace presence as evidence of safety.
- Running installers or changing configuration without explicit approval.
- Claiming universal compatibility or security certification.
