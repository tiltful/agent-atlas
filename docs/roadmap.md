# Roadmap

The product goal is a portable repository that any AI agent can read and use as a decision reference. Atlas should not require a specific model, vendor, CLI, or runtime. The executing agent inspects the user's actual environment and carries out approved integration work using its own available tools.

The prioritized execution order and acceptance criteria for all remaining gaps live in the [product backlog](backlog.md). The backlog is agent-neutral: Codex is one test target among many, not the product's center.

## Portable agent handoff

- [x] Add a root-level agent entry point (`ATLAS.md`) with assess → verify → propose → approve → install → verify workflow.
- [x] Add a machine-readable repository manifest and schema.
- [x] Define host-neutral task briefs and observed project/host inventories, and emit an approval-gated preparation plan that distinguishes native, project, local-script, and installed-integration coverage from true gaps.
- [x] Add thin host-specific entry points while retaining shared instructions as the canonical source.
- [x] Document cross-agent project instruction files, scoped rules, skills, agents, prompts, hooks, MCP configuration, and memory.
- [x] Define an opt-in workflow for identifying recurring capability gaps from prior conversations without storing private transcripts.
- [x] Separate consumer instructions from maintainer instructions.
- [x] Define explicit consent, least-privilege, prompt-injection, and rollback requirements.
- [x] Document the optional CLI; do not make it a prerequisite for using the knowledge base.
- [x] Write a repeatable cross-agent portability acceptance-test specification.
- [x] Define portable specialist role contracts and task-oriented team patterns, separate from concrete agent products.
- [x] Define bounded subagent delegation, host capability checks, independent review, and manual fallback when spawning is unavailable.
- [x] Add an evidence-backed host adapter registry for Claude Code, OpenCode, Gemini CLI, GitHub Copilot, Grok Build, Goose, Codex, ChatGPT, and Cline, with a discovery CLI and validation.
- [x] Build review-only host-specific role renderers for Claude Code, OpenCode, Gemini CLI, GitHub Copilot CLI, and Codex with host-specific permission semantics and explicit tool/action constraints where enforceable.
- [x] Parse generated YAML frontmatter and TOML with standard parsers in CI and assert host-specific fields and permission structures; this is syntax validation, not native runtime validation.
- [x] Require exact target host version and product surface plus an explicit operator confirmation of documentation review; record both values in generated drafts.
- [ ] Enforce source-backed compatibility bounds automatically and validate generated definitions in the corresponding native host runtimes.
- [x] Write live agent-team handoff acceptance scenarios.
- [ ] Execute agent-team handoff scenarios on hosts with documented subagent support.
- [x] Add a reusable acceptance-results record with product surface, exact version, project type, outcomes, and artifacts.
- [x] Define a paired Atlas-versus-no-Atlas efficiency benchmark with raw metrics, blind scoring guidance, safety limits, and an explicitly exploratory baseline.
- [x] Add paired benchmark record schema, task-matrix generation, record validation, and descriptive pair comparison; keep execution explicitly manual and evidence-backed.
- [x] Add commit-pinned benchmark project snapshots, SHA-256 integrity verification, and fresh isolated workspaces with safe extraction and no-overwrite behavior. This is a safe reset primitive, not an agent execution adapter.
- [x] Add source-backed vendor-specific execution adapter examples for Codex CLI, Gemini CLI, and Claude Code, including their documented non-interactive entry points and permission constraints. A generic explicit argv runner now exists; examples are not yet native-runtime validated.
- [ ] Validate the vendor-specific adapters in their native runtimes, then collect repeated paired runs and keep CLI/direct-entry conditions distinguishable.
- [ ] Execute the handoff tests against at least three unrelated agent products and two real project types.
- [ ] Add and execute concise task-specific examples for backend, frontend, DevOps, research, design, and security workflows.
- [x] Add a reusable Anti-Slop Design skill covering product-grounded visual direction, generic AI-design anti-patterns, restrained implementation, and responsive/accessibility verification; live cross-agent behavior remains untested.
- [x] Add a reusable ASD-STE100-inspired clear-communication skill with situational activation, a natural 80%-intensity default, and stricter procedural guidance when requested; formal standard compliance and live cross-agent behavior are not claimed.
- [x] Define contextual skill selection, conflict handling, proportional activation, and examples so optional skills are not applied as global mandates; live cross-agent behavior remains untested.

## Knowledge quality and coverage

- [x] Separate third-party components from native platform capabilities.
- [x] Define schemas and CI validation for the catalog, task-capability vocabulary, and platform registries.
- [x] Add a controlled task-oriented capability vocabulary and map catalog entries to it.
- [x] Use capability aliases in the optional CLI to improve task-to-candidate retrieval.
- [x] Add optional structured inbound/outbound/local data-flow metadata.
- [x] Define claim-scoped evidence classes, verification states, invalidation triggers, and security-review boundaries.
- [x] Require explicit permission and data-flow assessments for both `reviewed` and `concerns-found` security outcomes.
- [x] Require revision-pinned, claim-level provenance records for catalog entries marked verified; keep unreviewed compatibility/security claims explicitly scoped.
- [x] Add a weekly date-based freshness report for catalog records and scoped security reviews.
- [x] Add scheduled source reachability checks with bounded content fingerprints, redirect visibility, safe-public-destination enforcement, and optional baseline comparison.
- [x] Add a GitHub-specific repository metadata audit for SPDX license signals, archived state, latest releases, and push activity; emit review candidates without mutating records.
- [ ] Extend provider-specific checks beyond GitHub and add claim-aware semantic diffs; repository metadata and byte fingerprints alone are not semantic verification.
- [ ] Expand platform records using official feature-level documentation and surface/version distinctions.
- [x] Add source-backed game-development and 3D skill families plus focused editor integrations for Blender, Godot, Unity, and Unreal.
- [x] Split project-instruction support from persistent-memory support in the host capability matrix.
- [x] Add a federated source map so agents know where to search beyond Atlas without mirroring every marketplace.
- [ ] Expand catalog coverage across the taxonomy without sacrificing source quality.
- [x] Prioritize independent second-pass review of high-impact catalog entries with exact artifact pins and reviewer sign-off criteria.
- [ ] Independently inspect high-value entries, install paths, and security surfaces.
- [ ] Record immutable upstream artifact pins and reproducible provenance for installation candidates.

## Resolver and integration tooling (optional)

The portable protocol is the primary integration mechanism. CLI automation is a convenience layer, not a dependency.

- [x] Read-only catalog search and inspection.
- [x] Transparent heuristic candidate ranking with explicit uncertainty filters.
- [x] Review-only plans.
- [x] Project inventory input and explicit gap reports against required task capabilities.
- [x] JSON Schemas for inventory, resolution reports, metadata lockfiles, and freshness reports; tests validate representative inputs and outputs.
- [x] Explainable multi-factor candidate scoring with visible cautions and confidence gates.
- [x] Metadata-only lockfile generation for explicit selections, including catalog-record and registry digests.
- [x] Optional dependency/conflict/overlap metadata with resolver gates for declared relationships.
- [x] Reject dependency cycles and validate relationship references and symmetric conflicts.
- [x] Revalidate metadata lock selections against a freshly recomputed resolution instead of trusting report classifications.
- [x] Require source-backed provenance for every dependency/conflict/overlap edge; keep unsupported relationships absent.
- [ ] Curate evidence-backed dependency/conflict edges and validate set-level optimization against real catalog relationships.
- [x] Add bounded deterministic set-level candidate plans with transitive dependency closure, conflict checks, explicit search limits, and truncation reporting.
- [ ] Immutable upstream artifact lockfiles with checksums/provenance where upstream distribution supports them.
- [ ] Consider platform-specific installer helpers only where safer and more reliable than native agent tools; installation must remain approval-gated.

## Release readiness

- [x] Add code and curated-content licensing boundaries.
- [x] Add security policy, issue templates, Dependabot, and cross-version CI.
- [x] Define versioning, migration, contributor, review, support, and deprecation policies.
- [ ] Publish a tagged release after all release gates are satisfied.

## Release readiness gate

Agent Atlas is **not considered fully ready for broad use** until all of the following are true:

1. **Portable workflow tested:** run the handoff scenarios against at least three unrelated host products (including one general-purpose assistant and two coding-agent surfaces) and at least two real project types. Record product versions, surface, task, outcome, and limitations.
2. **Platform claims scoped:** every positive capability claim has official feature-level evidence; exact product surfaces and minimum versions are recorded where known. Unspecified surfaces remain explicitly unknown.
3. **Recommendation quality:** entries marked `researching` are never presented as verified install recommendations. Any item proposed for installation must be verified for the exact upstream version, license, installation route, permissions, data flows, and rollback.
4. **Versioned security reviews:** every `reviewed` or `concerns-found` record names the exact reviewed version, date, and scope. Missing permission/data-flow metadata is treated as unassessed.
5. **Freshness:** date-based reports are generated automatically, and stale records are reviewed before a release. Semantic evidence freshness still requires source inspection.
6. **Approval and rollback:** acceptance tests confirm that no installer, credential grant, hook, service, or configuration write occurs before explicit approval, and that the proposed rollback is actionable.
7. **Maintainer quality:** schema validation and tests pass across the supported Python matrix, and a tagged release documents versioning and migration policy.

### Current readiness snapshot (2026-12-20)

- 52 catalog records, 39 task capabilities, and 10 host-platform records.
- 2 catalog records are marked verified; both now carry claim-level source records pinned to immutable upstream commits. The other 50 remain research leads and are excluded from default install recommendations.
- All 52 catalog records now have at least one structured claim-level review in each of the seven evidence dimensions. Review depth within dimensions remains uneven, and AI-assisted first-pass coverage is not independent peer review or a security certification.
- Structured permission classes and data flows exist for a limited set of high-value records; most catalog entries remain unassessed in those fields.
- The resolver supports project inventory, canonical capability aliases, native/installed capability coverage, surface/version-scoped compatibility, explicit security metadata gates, candidate dependency/conflict visibility, bounded set-level selection plans, and metadata-only selection snapshots bound to catalog/platform/capability input digests. Lock creation validates the report schema and recomputes candidate eligibility and relationship constraints against current inputs.
- The catalog currently declares no dependency, conflict, or overlap edges. Every future edge must carry relation-specific source URLs and pass validator checks; graph behavior remains covered by synthetic tests until real upstream evidence supports curated edges.
- A weekly workflow generates date-based catalog and security-review freshness reports. A separate weekly source-check workflow checks unique source URLs with bounded HTTP reads and fingerprints. Neither mechanism verifies semantic changes in upstream sources or whether a source still supports a claim.
- Cross-agent acceptance scenarios, portable agent-team blueprints, and a paired Atlas/no-Atlas benchmark protocol are documented. The first exploratory comparison improved environment awareness, security reasoning, and repeatability but regressed tool selection and operational simplicity; it is a single-evaluator result, not statistical evidence. Six task briefs are exercised in CI against minimal host profiles and three richer, explicitly synthetic project/host inventories; a strict acceptance-result schema is available for future live runs. No cross-agent acceptance scenario has yet been executed on multiple real host products.
- Team blueprints are role specifications, not executable subagents; actual delegation behavior still requires live acceptance testing on supported hosts.
- Review-only renderers now emit native role files for Claude Code, OpenCode V2, Gemini CLI, GitHub Copilot CLI delegated subagents, and Codex custom agents. They do not install or activate files. Target-version compatibility checks and live validation against the corresponding host runtimes remain open.
- Dependency/conflict optimization, immutable upstream pins, broad platform coverage, and a tagged release remain open.

Do not describe the repository as fully release-ready until every gate above is complete. A passing CI run validates repository consistency; it does not prove that every host integration works in a live environment.

## Non-goals

- Installing Atlas itself as a prerequisite.
- Forcing users to use Atlas CLI.
- Automatically installing every item or a prebuilt mega-bundle.
- Treating popularity, stars, or marketplace presence as evidence of safety.
- Running installers or changing configuration without explicit approval.
- Claiming universal compatibility or security certification.
