# Product backlog

This is the single prioritized execution backlog for Agent Atlas. The [roadmap](roadmap.md) describes the product areas and release gates; this file defines the order in which remaining gaps are closed and what "done" means.

## Product north star

Given an unfamiliar project, a concrete task, and any supported AI-agent product, an agent using Atlas should be able to prepare itself and the project for that task more reliably and with less effort than working without Atlas.

This is deliberately **agent-neutral**. Codex is one useful acceptance-test target, not the product's center. The same workflow must work, with host-specific adaptations, for coding agents, general-purpose assistants, IDE agents, terminal agents, and future products.

Atlas succeeds when it helps the executing agent:

1. Understand the task, project, constraints, and actual host environment.
2. Discover what the host can already do natively and what is already installed.
3. Identify only the capability gaps that materially affect the task.
4. Find and verify the smallest useful set of skills, agents, MCP servers, tools, hooks, instructions, plugins, scripts, or other mechanisms.
5. Adapt the setup to the exact host surface/version and the project's conventions.
6. Produce a concrete, reviewable change plan with permissions, data flows, risks, and rollback.
7. Make approved changes and verify that the resulting capabilities are genuinely usable.

Atlas must not require its CLI, a particular model, vendor, runtime, marketplace, or a prebuilt bundle. It must not install or modify anything without explicit approval.

## Prioritized backlog

Items are ordered by dependency and expected impact. Close them in order unless new evidence justifies changing priority. Split an item into smaller PRs when that improves reviewability, but preserve its acceptance criteria.

### P0 — Make catalog evidence trustworthy

**Status:** In progress. Semantic review outcomes, a verified-claim confirmation gate, a per-entry/per-evidence-class coverage report, and a repeatable [catalog review checklist](catalog-review-checklist.md) are implemented. The operational independent second-pass review queue is maintained in [independent-review-queue.md](independent-review-queue.md); it does not count as an independent review. The independent-review queue now has AI-assisted source-navigation packets for all ten candidates, linked from [independent-review-queue.md](independent-review-queue.md). They pin source revisions, record review questions and scope limitations, and are preparation aids only—not independent reviews, security audits, or certifications. All ten remain queued for a different reviewer. The coverage report now matches reviews by both exact claim text and evidence class, exposes orphaned/misclassified reviews separately, and excludes them from evidence-claim coverage and totals (report schema v2). The first manual batch records all seven evidence dimensions for Humanizer, Perplexity MCP, and Frontend Design; Perplexity remains `researching` with `concerns-found` security status. All 52 of 52 entries now have structured claim reviews, including Competitive Analysis Templates, Agent Toolkit for AWS, Exa MCP Server, Marketing Skills for AI Agents, Firecrawl MCP Server, PM Skills Marketplace, Redis Agent Skills, Ponytail, Frontend Design, Grok Build (the successor brand to Cursor), Cloudflare Skills, Vercel Agent Skills, Supabase Agent Skills, Expo Skills, Trail of Bits Skills, wshobson/agents, Microsoft Agent Skills, Hugging Face Skills, Sentry Skills, and Tech Leads Club Agent Skills, Tavily MCP Server, Sentry MCP. The Godot AI MCP review confirms separate rotating local HTTP/WebSocket capabilities, HMAC proof, loopback/Origin/Host controls and signed updates, while documenting powerful filesystem/editor/project operations, third-party custom-tool trust, default-on pseudonymous telemetry and a residual spent-token port-replacement race. The OpenMontage review distinguishes agent-instruction approval from enforceable tool permissions: CostTracker gates only when invoked, total budget mode defaults to warn, and the network guard exists only in pytest. It records local process/filesystem access, provider credentials and outbound media transfer. The Mind the Product review confirms the repository currently contains one Markdown-only `make-the-call` skill, not a broad PM skills library; it has no executable hooks, MCP server or credential/network configuration. Its prompt-level guardrails do not override higher-priority safety rules. The UI UX Pro Max review records the 20-versus-26 platform inventory discrepancy, 22-versus-23 stack count drift, separate skill/CLI versions, CLI token-in-argv exposure, force-overwrite behavior, safe-slug/atomic design-system writes and a dormant legacy ZIP extraction helper that interpolates paths into shell commands but is not exposed by the current CLI. The Sentry MCP review records the 89-tool/six-skill inventory, broader per-tool scopes than the README example, destructive Sentry operations, Sentry-Bearer pass-through, optional plain-HTTP self-hosting and default-on stdio telemetry that captures stored user identifiers plus Vercel AI inputs/outputs. It records the FSL-1.1 license and two-year future Apache grant. The Tavily MCP review records the API-key-in-URL setup path, optional end-user ID forwarding, local keyless tool restrictions, and error-log redaction; it also notes that MIT is declared in package metadata but a root license text was not found. The Exa MCP review records that API keys can be supplied in URL query strings, search queries and fetched URLs are written to stderr/runtime logs, and anonymous rate limiting can fail open if its Redis backend errors. It also distinguishes default search/fetch tools from authenticated Agent runs and optional third-party providers. The Marketing Skills review records the 71-CLI/70-indexed/67-claimed count mismatch, the 127-entry MCP registry and eight paid, disclosed partners. It distinguishes direct API writes and customer-data egress from the setup guide's least-scope/read-only-first safeguards, and notes that dry-run previews are not a universal approval gate. The AWS Toolkit review distinguishes the managed MCP server's documentation/skill tools from IAM-authenticated access to 300+ AWS services and sandboxed Python execution. Its follow-up packet records write-enabled proxy defaults, unsigned-request fallback, a dependency-resolution mismatch, narrow Secrets Manager hook coverage, a `.gitignore`/archive mismatch, and a bucket-wide 30-day lifecycle side effect. The Firecrawl MCP review distinguishes the hosted keyless/search-only surfaces from the full authenticated tool set, local file parsing from hosted upload parsing, and hosted safeMode from the still-available remote browser interaction tool. It records remote Bash/Python/Node execution, target-site form effects, credential and URL egress, and the still-exposed skipTlsVerification option. The PM Skills review distinguishes the 72/42 repository file counts from the 69 maintained skills and 37 maintained commands after excluding the moved AI Shipping redirect placeholders; it documents the optional AskOne hosted MCP integration, organization-admin access, host approval gates, audience-data egress and provider retention. The Ponytail review records the 36-row host matrix without treating instruction-only fallbacks as feature parity; it distinguishes local transcript-derived usage metrics from the opt-in HTTPS webhook, task-name opt-in, and user-approved GitHub writes in the task-to-PR workflow. Its published performance figures remain maintainer-run Claude Code benchmark results, not an Atlas reproduction or cross-host guarantee. The Tech Leads review records two conditional path-confinement gaps in the MCP staging and CLI installer, an inaccurate no-filesystem-access claim, mutable latest MCP/catalog versions, 45 non-expiring Snyk allowlist exceptions, an unpinned scanner running with SNYK_TOKEN, and fork-PR scan bypass unless merge queue is required. The Sentry review records a conflict between its read-only settings guidance and broad `gh api:*`/Git mutation allow rules, `enableAllProjectMcpServers=true`, and model-invocable PR automation that can commit/push/reply. It also distinguishes explicit approval gates for Sentry issue archival, production-browser access, Notion/GitHub data transfers, Warden's static scanner, limited evaluation coverage, and the per-skill CC-BY-SA-4.0 license. The Microsoft review records nine plugins with telemetry hooks that transmit session/skill/tool metadata and pseudonymous device identifiers to Microsoft-owned Application Insights by default (with an explicit environment opt-out), broad Azure/Foundry operations, and material internal inventory/test-count drift. The follow-up packet distinguishes telemetry allowlists from execution permissions, documents optional raw-hook debug logging, and verifies the reporter source subtree and release asset digests against the checked-in checksum manifest. It also distinguishes the 15-entry Claude marketplace, 16-entry GitHub marketplace, and 17 plugin directories. The wshobson review checks all six harness adapters and finds material permission-semantic differences: Codex collapses tool allowlists to sandbox modes, OpenCode can omit permission blocks for MCP-only allowlists, and Pi maps an empty tool list to read-only tools. It also records the missing-policy allow defaults and approval-flag bypass in the two governance-hook plugins (the flag bypasses all policy checks despite narrower README wording), the unsigned approval log, experimental/unvalidated PluginEval model scoring, and mixed plugin-level licensing. No full audit of the 92-plugin collection or end-to-end task-quality test is claimed. The Trail of Bits review is explicitly scoped to eight representative plugins; it records the unpinned Serena MCP source, authenticated GitHub access, gated GitHub writes, local code execution, Calcifier trust requirements, and a public/internal plugin availability mismatch. The Expo review separates 23 stable skills from two experimental skills and records the remote MCP, EAS, sandbox, simulator-tunnel, and build-archive permission/data-flow boundaries. The Supabase review distinguishes its checked-in docs-only MCP configuration from the broader remote MCP/CLI operations described in the skill and official docs; it records scoped concerns around SQL mutation, prompt injection, and confirmation limits. The Vercel review is pinned to commit `18e8440f8e9eebe072fe1617bf19af957e942a97`; it records credential disclosure from token-discovery commands, privileged deployment/optimization workflows, and a collection-wide license discrepancy (`NOASSERTION`). The Cloudflare Skills review is pinned to commit `632f781b4a1f889050af7dbf70e83375135ba1ad`; it documents multiple host installation paths and a scoped `concerns-found` security review of the bundled Turnstile scripts and remote MCP configuration. The other skill implementations and external MCP server implementation remain outside that review scope. The Grok Build review updates the canonical upstream and separates desktop, TUI and cloud behavior: TUI Auto permissions with sandbox off by default; desktop Read Access defaults to System; Auto-review uses a backend classifier; hook failures are fail-open unless configured otherwise. These findings remain unknown rather than confirmed because the official docs/changelog are mutable and have no immutable revision. Aider's project-config startup command path, Goose's Autonomous default/fail-open hooks, and Cline's maintenance-mode warning remain explicit. No live runtime tests were performed. The UI UX Pro Max follow-up review is now included in the coverage set and separates its local core from optional provider-backed design, shadcn, and MCP integrations; the entry remains research-only. The ChatGPT review updates the Chat/Work surface model, scopes cloud-browser and custom-MCP availability by plan and workspace, and records remote-session persistence, consequential-action confirmation boundaries, MCP write permissions, desktop local-file permissions, Skills/Plugins and Apps SDK status. It is documentation-only; hosted pages are pinned by content SHA-1 snapshots rather than upstream revisions, and no account or live task was exercised. The final five records—Blender Lab MCP, Scenario Blender Expert Skills, Scenario Game Engine Expert Skills, Unity MCP, and Unreal MCP—now each have claim-scoped reviews across all seven evidence dimensions. First-pass review coverage now spans all 52 catalog entries across all seven evidence dimensions. This is coverage of at least one reviewed claim per entry/dimension, not exhaustive review of every possible claim or independent peer review; partial coverage must not be mistaken for verified status.

**Problem:** The repository has strong evidence schemas and collection tooling, but only a small fraction of records are verified. Reachability, fingerprints, GitHub metadata, and revision-pinned references do not establish that a source actually supports a particular claim.

**Work:**
- Implement claim-aware semantic verification: map each material claim to its exact supporting source, revision, scope, and verification method.
- Distinguish confirmed, contradicted, changed-but-unassessed, inaccessible, and unknown outcomes. A network failure or changed fingerprint must never be treated as proof that a claim is false.
- Produce review queues for claims whose source changed, disappeared, moved, or no longer clearly supports the claim.
- Include claim-review source URLs in scheduled source reachability checks so review-time provenance links are not silently omitted.
- Generate a source review queue for unreachable, unsafe, moved, changed, new, and non-comparable sources; retain all affected catalog references and never auto-change claim assessments. **Implemented:** `diff_claim_reviews.py` compares saved claim-review reports and emits schema-validated human-review tasks for added, removed, and materially changed claims, sources, revisions, and assessments without auto-changing verdicts. The weekly `claim-review-diff.yml` workflow now generates the report, reuses the prior successful main-branch snapshot artifact when retained, validates the diff queue, and uploads both reports; a first run or expired baseline is explicitly initialized rather than treated as a historical no-change result.
- Persist and automatically reuse the last successful source-check baseline so scheduled runs detect changes and moved redirects without manual artifact handling. **Implemented:** the weekly workflow retrieves the latest prior successful main-branch artifact when retained and passes its report to `check_sources.py --baseline`. **Implemented:** `build_source_review_queue.py` emits a schema-validated queue and the weekly workflow uploads it with the source report. **Implemented:** `check_sources.py` now collects both `claim_evidence[].sources` and `claim_reviews[].sources`; a regression test verifies the reference path.
- Establish a repeatable manual review checklist for security, permissions, data flows, license, maintenance, compatibility, installation path, and rollback.
- Publish and maintain a prioritized independent second-pass queue for high-impact records, with exact artifact pins, review focus, and explicit sign-off criteria. **Tracked separately:** [independent-review-queue.md](independent-review-queue.md) owns the consolidated second-pass queue and its source-navigation packets; all entries remain awaiting a different reviewer.
- Track review coverage per record and per dimension. Keep unknowns visible and fail closed for install recommendations.
- Require complete permission and data-flow metadata for every completed security review, including `concerns-found`; empty arrays must be explicit. **Implemented:** the registry schema now enforces this for both completed outcomes, and the Firecrawl record includes its previously missing data-flow assessment.
- Independently review the highest-value candidates first; do not bulk-promote records to verified.

**Acceptance criteria:**
- Every verified record has claim-level evidence that was semantically inspected, not merely URL-checked.
- Reports separate source availability, source change, and claim validity.
- Review coverage is queryable and clearly distinguishes unreviewed, reviewed, concerns, and unknown.
- Research leads cannot silently become install recommendations.
- Tests cover contradictory evidence, stale revisions, moved sources, transient failures, and partial claims.

### P1 — Make task-to-agent preparation genuinely useful

**Status:** Implementation complete; live fresh-agent handoff remains unproven and is tracked under P4. Added separate host-neutral task brief and observed project/host inventory contracts, a machine-readable preparation plan, and a deterministic planner that distinguishes native/project-config/local-script/installed-integration coverage from catalog gaps. Fixture tests cover different hosts using the same task brief, existing-resource reuse, unverified local resources, offline/privacy/permission constraints, and no-additions/manual-fallback outcomes. Security constraints now fail closed when review metadata is unassessed, even if permission/data-flow arrays are empty. This completes the implementation portion of P1; do not claim the fresh-agent acceptance criterion until the live handoff exercise is recorded under P4.

**Problem:** Atlas documents a good protocol, but the end-to-end handoff still depends heavily on the agent manually interpreting several registries and documents. The core product outcome is not "find a plugin"; it is "prepare this agent and project for this task."

**Work:**
- Define a concise, host-neutral task brief and project/host inventory contract based on observed facts. **Implemented:** `schemas/task-brief.schema.json` and `schemas/environment-inventory.schema.json`.
- Make the discovery workflow explicitly compare task requirements with native host capabilities, existing project configuration, installed integrations, and local scripts before searching for additions. **Implemented:** the planner separates these coverage sources and suppresses duplicate candidate recommendations.
- Define a machine-readable preparation plan that explains each required capability, its source, target integration form, host compatibility, project scope, and confidence. **Implemented:** `preparation-plan.schema.json` validates the generated output.
- Ensure the plan can represent "use native feature", "reuse existing setup", "add project instructions", "add an on-demand skill", "configure an integration", "use a local script", "manual fallback", and "no change". **Implemented:** explicit action and target-form enums; additions remain approval-gated.
- Provide a concise agent-facing path so a capable agent can complete the workflow by reading one entry point and following targeted links, without having to read the entire repository. **Implemented:** `ATLAS.md` points to the contracts, planner, and focused guide.
- Keep host-specific facts separate from task requirements so the same task can be prepared for different agents. **Implemented:** strict separate schemas and a regression test that reuses the same task brief against Codex and Claude Code inventories.

**Acceptance criteria:**
- A fresh agent can follow the entry point to produce a correct task/project/host assessment without maintainer assistance.
- The same task brief can be resolved differently for two hosts without changing its task requirements.
- Existing native and installed capabilities are not duplicated.
- The output is actionable and cites the evidence behind every external recommendation.
- "No additional setup needed" is a valid, tested outcome.

### P2 — Complete agent-neutral host capability and adapter coverage

**Status:** In progress. First feature-level audit completed for ChatGPT on 2026-12-22: Skills availability is scoped to eligible Business, Enterprise, Healthcare, and Edu users; plugin lifecycle hooks are native only in the local/desktop runtime when scripts are present and the user trusts the hook definition. Remote MCP connections and local MCP apps have different surfaces. This is one host update, not a complete platform audit; remaining host records still need feature-level surface review. Second feature-level audit completed for Claude Code hooks: hooks can be defined across settings, plugin, skill and subagent scopes; cloud sessions do not inherit local user settings, and only project/plugin/runner-managed hooks reach the cloud runtime. This is still a partial host audit; other capability dimensions and host records remain open. Third feature-level audit completed for Codex hooks: local project hooks require trusted projects, non-managed hooks require hash-bound trust, the CLI has an explicit one-off trust bypass, and Work Cloud orchestration is limited to Global MCP hooks with local computer access; error/timeout paths may not block tools. This is still a partial host audit; other capability dimensions and host records remain open. Google now identifies Antigravity as the successor to Gemini CLI, so the registry adds Antigravity as an active platform and retains Gemini CLI as a legacy transition record. The Antigravity record distinguishes App/CLI/IDE/remote surfaces, App-only sidecars/MCP Apps, fail-open user hooks, default-off terminal sandboxing, and the alpha Python SDK. A review-only Antigravity role renderer now emits native .agents/agents/*.md subagent YAML with an explicit observed task-tool allowlist, excludeDefaultComponents: false to preserve the host system prompt and auto-provisioned send_message, mainAgent: false, subagent: true, and commandExecutionPolicy: sandbox. YAML parsing and trust-boundary behavior are covered by tests; send_message remains available from the host defaults; parent MCP/customization inheritance remains unverified for workspace subagents. Parent MCP/customization inheritance remains unverified for workspace subagents, and a native host runtime smoke test remains unperformed.

**Problem:** The adapter registry describes several hosts, but feature-level evidence, exact product surfaces, version boundaries, and rendered configuration support remain incomplete.

**Work:**
- Audit each host record against official feature-level documentation; distinguish product, surface, plan, OS, and version where relevant.
- Represent unknown separately from unsupported and unavailable.
- Add or update adapters only when their format and behavior are supported by evidence.
- Implement safe role/config renderers only for formats whose schema, tool allowlists, and version constraints are understood. **Partially implemented:** `scripts/render_role.py` emits review-only definitions for Claude Code, OpenCode V2, Gemini CLI, and GitHub Copilot CLI delegated subagents. Claude Code, Gemini CLI, and Copilot CLI require explicit tool allowlists contained in a caller-supplied observed host inventory; OpenCode defaults to deny-all and permits only scoped project-local `read`, `glob`, and `grep` rules. All five renderers refuse output overwrites and do not install or activate files. **Implemented:** generated Markdown frontmatter is parsed with PyYAML and Codex output with a TOML parser in CI, validating that the emitted drafts are syntactically consumable by standard parsers; this is format validation, not native-host runtime validation. Codex intentionally emits no tool allowlist because custom agents inherit the parent session's permissions, provider, and MCP servers. **Partially improved:** every renderer now requires the exact installed host version plus an explicit operator confirmation that the version and product surface were checked against official adapter evidence. The supplied version is embedded in the generated draft, and the registry/schema distinguish manual-review-required from bounded compatibility. Official sources do not publish stable version bounds for these contracts, so this is a fail-closed review gate, not machine-enforced semver compatibility or runtime validation. **Still open:** source-backed version bounds where available, and validation by executing generated files in corresponding native host runtimes. Other host formats remain unsupported.
- Keep a portable role contract as the source of intent; render host-specific files as derived artifacts.
- Support graceful manual handoff where native delegation, hooks, or another mechanism is unavailable.
- Maintain an extension path for new and future hosts without requiring changes to the portable core.

**Acceptance criteria:**
- Every positive host capability claim has official feature-level evidence and a defined scope.
- Renderers reject unknown targets, unsupported fields, and unsafe tool grants. **Partially implemented:** exact host version and explicit version-review acknowledgement are mandatory; machine-enforced compatibility bounds and native runtime validation remain open.
- Generated files are deterministic, scoped, documented, and covered by fixtures.
- No renderer installs, enables, or grants permissions by itself.
- At least one host-specific output is validated against the real host's documented format before being called supported.

### P3 — Make candidate selection reproducible and relationship-aware

**Status:** Resolver and metadata lockfiles are substantially improved. A narrow source-tree pin is now derived when every claim-evidence record for a canonical GitHub upstream is confirmed at the same immutable commit and cites that exact repository revision; the verified Agent Skills specification record exercises this path. This is not a packaged-artifact checksum or an installation lock. The catalog still has no evidence-backed real relationship edges, and other entries remain unpinned unless they satisfy the strict provenance rule.

**Problem:** Resolver and metadata lockfiles are substantially improved, but the catalog currently has no evidence-backed real relationship edges, and selected catalog metadata is not the same as a reproducible upstream artifact.

**Work:**
- Add real dependency/conflict/overlap relationships only when relation-specific evidence exists.
- Keep unsupported relationships absent; never manufacture graph density to make optimization appear useful.
- Extend selection snapshots toward immutable upstream artifact identity, version/commit, checksums, and provenance when the upstream distribution supports them. **Partially implemented:** metadata locks derive a source-tree commit pin only when all verified claim-evidence rows share one confirmed upstream commit and cite it in the canonical GitHub repository. Packaged release checksums and other distribution-specific pins remain open.
- Make unavailable integrity metadata explicit rather than inventing checksums or treating mutable refs as immutable.
- Validate resolver behavior against curated real relationships once evidence exists.

**Acceptance criteria:**
- Every relationship has source-backed provenance and passes graph validation.
- Resolver output explains transitive dependencies, conflicts, exclusions, and bounded-search truncation.
- Artifact pins are immutable where upstream supports immutability; otherwise the limitation is explicit.
- A lock can be revalidated and reports exactly which upstream identities are no longer reproducible.

### P4 — Prove the workflow with repeatable evaluations

**Status:** The reusable Markdown acceptance worksheet now has a strict machine-readable JSON Schema and an explicitly unexecuted example; synthetic contract tests are in place. An initial one-evaluator Atlas/no-Atlas comparison (2026-12-20) found better environment awareness, security reasoning, and repeatability with Atlas, but worse tool selection and operational simplicity. This is exploratory, not statistically reliable. A reproducible paired benchmark protocol is now defined in [agent-efficiency-benchmark.md](agent-efficiency-benchmark.md); no live multi-host acceptance result is claimed. Six schema-validated host-neutral task briefs cover backend, frontend, DevOps, research, design, and security workflows. CI runs them against three richer synthetic project/host inventories (Go backend, TypeScript frontend, and Python security review), in addition to the minimal host-profile matrix, and validates plan schemas, full capability accounting, and approval boundaries. The synthetic fixtures are clearly labeled and are not real project or host observations. Freshly observed inventories and live execution remain open; real cross-agent portability and project handoff have not been executed. This remains a release gate, not a claim that can be satisfied by CI alone.

**Problem:** Specifications and synthetic tests exist, but real cross-agent portability and project handoff have not been executed. This remains a release gate, not a claim that can be satisfied by CI alone.

**Work:**
- Build task fixtures for backend, frontend, DevOps, research, design, and security workflows. **Partially implemented:** six host-neutral task briefs are checked in under `examples/task-briefs/` and CI validates each brief against the schema and controlled capability IDs; synthetic planner contract tests are now implemented; richer project/host inventory fixtures and live end-to-end execution remain open.
- Add automated contract tests for discovery, plan generation, evidence gates, approval boundaries, and rollback reporting.
- Add reusable, task-specific skills where they materially improve outcomes. **Two optional skills added:** [Anti-Slop Design](../examples/skills/anti-slop-design/SKILL.md) audits generic AI-design patterns (including default purple gradients, glow effects, generic hero/card layouts, and fabricated product proof) and guides a product-grounded, accessible implementation; [Clear Technical Communication](../examples/skills/clear-technical-communication/SKILL.md) applies ASD-STE100-inspired plain-language principles to procedures, team guidance, customer/vendor emails, handoffs, and technical documentation, with a natural 80%-intensity default and a stricter mode when needed. Both are task-scoped portable examples; live cross-agent selection behavior and rendered UI quality still require acceptance testing.
- Record acceptance results with host product, exact surface/version, project type, task, expected outcome, observed outcome, artifacts, and limitations. **Implemented:** `schemas/acceptance-result.schema.json` validates structured records; the checked-in example is explicitly `not-run` and must not be presented as live evidence.
- Formalize paired Atlas/no-Atlas evaluation with identical task/project snapshots, counterbalanced order, raw effort/cost measurements, blind plan scoring, and explicit safety hard-fail criteria. **Protocol added:** [agent-efficiency-benchmark.md](agent-efficiency-benchmark.md). **Implemented:** `scripts/benchmark.py` creates paired control/Atlas templates for all six task briefs, validates run records against `schemas/benchmark-run.schema.json`, and compares completed pairs without implying statistical significance. **Snapshot foundation implemented:** `scripts/benchmark_snapshot.py` archives tracked content from a fixed Git commit, records commit/tree/archive digests, verifies integrity before use, and creates fresh workspaces without overwriting existing destinations. `scripts/benchmark.py init --snapshot-manifest` now pins all paired run records to that verified snapshot; the schema records provenance and the comparator reports whether both sides used the identical commit/tree/archive digest. Extraction refuses symlinks and special files; project code is never executed. **Generic execution primitive implemented:** `scripts/benchmark_exec.py` validates an operator-authored argv adapter, previews without side effects, and launches only after explicit confirmation inside a fresh snapshot workspace. It uses no shell, limits inherited environment variables, verifies the pristine workspace fingerprint, captures an immutable task-brief copy plus logs/metadata, enforces a timeout, and consumes each workspace once. **Reviewed CLI examples added:** Codex CLI, Gemini CLI, and Claude Code, with source-backed invocation modes and documented permission limitations. **Still open:** native live-runtime validation and repeated paired runs; submodule contents are not included by `git archive`, and repositories containing symlinks cannot currently be materialized as workspaces.
- Reduce Atlas navigation and tool-selection overhead in response to the exploratory benchmark regressions before expanding catalog breadth. **First friction reduction implemented:** [quick start](quick-start.md) is the default entry path.
- After the internal harness is stable, execute the documented live handoff scenarios across at least three unrelated agent products and at least two unrelated project types, including both a general-purpose assistant and coding-agent surfaces.
- Keep live external tests explicitly separate from simulated or fixture-based tests.

**Acceptance criteria:**
- Tests prove both positive and negative paths, including no-op recommendations and blocked/unknown candidates.
- No side effect occurs before approval in tested workflows.
- Live results are reproducible enough for another maintainer to understand and repeat.
- CI status is never presented as proof of live host compatibility.
- Do not mark this item complete until live tests have actually been run and recorded.

### P5 — Expand useful catalog coverage without lowering quality

**Problem:** Broad taxonomy coverage is useful only when records are trustworthy and discoverable. Adding many weakly researched entries would make Atlas worse.

**Work:**
- Prioritize gaps revealed by real task evaluations and common project workflows.
- Search authoritative sources and federated registries; avoid mirroring entire marketplaces.
- Add candidates with clear integration form, capability mapping, canonical upstream identity, and evidence.
- Keep records in research status until all required verification gates are met.
- Remove or deprecate stale, duplicate, abandoned, or low-value records when evidence supports doing so.

**Acceptance criteria:**
- Every new record solves a demonstrated discovery gap or adds meaningful coverage.
- No record is promoted based on popularity, stars, or presence in a marketplace.
- Catalog growth does not reduce verified-review coverage or resolver precision.
- Duplicate and superseded entries are identified and handled transparently.

### P6 — Release and maintain the product

**Problem:** Release policy and CI exist, but broad release should follow evidence quality and live portability validation, not precede them.

**Work:**
- Resolve all blocking release gates in the roadmap.
- Publish a tagged release with a clear migration and compatibility statement.
- Document support boundaries, known limitations, and the difference between verified metadata and security certification.
- Establish a recurring maintenance process for evidence, adapters, and host-version changes.

**Acceptance criteria:**
- Every release gate is met or explicitly documented as a scoped exception approved by maintainers.
- Release artifacts and metadata are reproducible.
- The published documentation accurately reflects tested hosts and remaining unknowns.

## Cross-cutting reusable examples

Two optional skills are available under `examples/skills/`:

- `anti-slop-design` helps agents audit and improve interfaces without defaulting to generic AI-generated visual patterns.
- `clear-technical-communication` applies ASD-STE100-inspired plain-language principles when the task involves procedures, team instructions, customer/vendor emails, handoffs, or technical documentation. Its default is a natural, approximately 80%-intensity style; it is not a claim of formal ASD-STE100 compliance.

`docs/contextual-skill-selection.md` defines how agents select optional skills by task fit, material benefit, and scope. It prevents skill instructions from becoming global mandates and defines conflict handling. Live cross-agent selection behavior remains untested.

These examples do not change the universal core or apply to every task. Agents should activate them only when the task context benefits from them. Live cross-agent behavior remains to be evaluated.

## Execution rules

- Work top-down. A later item may be split or researched early, but do not use it to bypass a blocker in an earlier item.
- Every implementation slice gets a focused PR, relevant tests, CI, review of the diff, and post-merge verification.
- Update this backlog and the roadmap when scope or status changes. Do not leave contradictory checklists.
- A checkbox means the acceptance criteria are met, not merely that code was written.
- Never fabricate evidence, compatibility, licenses, versions, security findings, relationships, or test results.
- Keep real external host testing deferred until the internal workflow and fixtures are ready; it remains a required release gate.
- Prefer the smallest implementation that improves the end-to-end agent workflow. Do not add abstractions, adapters, or catalog entries without a demonstrated use case.

## Current baseline

As of 2026-12-20, the repository has a portable consumption protocol, task-oriented capability vocabulary, project-aware resolver, host adapter registry, claim-level evidence schema, source reachability/fingerprint checks, GitHub metadata audit, and CI across Python 3.10–3.13. Only two catalog records are marked verified; all 52 catalog records now have at least one claim-level review, while per-evidence-class depth remains uneven. Live cross-agent acceptance scenarios have not been executed. The first exploratory Atlas/no-Atlas comparison was mixed; see [the benchmark protocol and baseline](agent-efficiency-benchmark.md). The current baseline and detailed release gates are maintained in [the roadmap](roadmap.md).
