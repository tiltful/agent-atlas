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
- [x] Add focused editor MCP integrations for Godot, Unity, and Unreal, including version, permission, and telemetry caveats.
- [x] Catalog Epic's first-party Unreal MCP and Unreal Assistant integration from UE 5.9 documentation, preserving its experimental status and local-server security caveats.
- [x] Split project-instruction support from persistent-memory support in the host capability matrix.
- [x] Add a small federated source map so agents know where to search beyond Atlas without mirroring every marketplace.
- [x] Add an initial game-development, 3D creation, and game-asset-pipeline discovery vocabulary and source-backed candidate families.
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
- [ ] Publish a tagged release after all release gates are satisfied.
- [x] Define versioning and migration policy in `docs/release-process.md`.
- [x] Establish contributor/reviewer expectations in `CONTRIBUTING.md` and `docs/catalog-policy.md`.
- [x] Document support lifecycle and deprecation policy in `docs/release-process.md`.

## Release readiness gate

Agent Atlas is **not considered fully ready for broad use** until all of the following are true:

1. **Portable workflow tested:** run the handoff scenarios against at least three unrelated host products (including one general-purpose assistant and two coding-agent surfaces) and at least two real project types. Record product versions, surface, task, outcome, and limitations.
2. **Platform claims scoped:** every positive capability claim has official feature-level evidence; exact product surfaces and minimum versions are recorded where known. Unspecified surfaces remain explicitly unknown.
3. **Recommendation quality:** entries marked `researching` are never presented as verified install recommendations. Any item proposed for installation must be verified for the exact upstream version, license, installation route, permissions, data flows, and rollback.
4. **Versioned security reviews:** every `reviewed` or `concerns-found` record names the exact reviewed version, date, and scope. Missing permission/data-flow metadata is treated as unassessed.
5. **Freshness:** stale evidence is detected automatically and reviewed before a release; no outdated compatibility or version claim is silently presented as current.
6. **Approval and rollback:** acceptance tests confirm that no installer, credential grant, hook, service, or configuration write occurs before explicit approval, and that the proposed rollback is actionable.
7. **Maintainer quality:** schema validation and tests pass across the supported Python matrix, and a tagged release documents versioning and migration policy.

### Current readiness snapshot (2026-12-18)

- 52 catalog records, 39 task capabilities, and 10 host-platform records.
- 2 catalog records are verified; 50 remain research leads and are excluded from default install recommendations.
- Structured permission classes and data flows exist for a small set of high-value records; most catalog entries remain unassessed in those fields.
- Cross-agent acceptance scenarios are documented, but have not yet been executed across multiple real host products.
- Freshness automation, broad platform coverage, and a tagged release remain open.

Do not describe the repository as fully release-ready until every gate above is complete. A passing CI run validates repository consistency; it does not prove that every host integration works in a live environment.

## Non-goals

- Installing Atlas itself as a prerequisite.
- Forcing users to use Atlas CLI.
- Automatically installing every item or a prebuilt mega-bundle.
- Treating popularity, stars, or marketplace presence as evidence of safety.
- Running installers or changing configuration without explicit approval.
- Claiming universal compatibility or security certification.
