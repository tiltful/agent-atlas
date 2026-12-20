# Catalog review checklist

Use this checklist for every catalog entry before recommending it as a verified candidate. Review the exact artifact and installation route, not just the repository landing page. Record each material, decision-affecting statement as a separate `claim_reviews` item in [the registry](../registry/entries.json), with its evidence class, sources, revision, date, reviewer, scope, method, and concise findings.

This is a repeatable evidence review, not a formal security audit. An empty field, unavailable source, or uninspected surface is **unknown/unreviewed**, never evidence of safety or compatibility.

## 1. Identity and provenance

- [ ] Confirm the canonical upstream project and publisher.
- [ ] Confirm that the catalog URL points to the actual project, not a mirror, fork, marketplace wrapper, or similarly named package.
- [ ] Identify the distributable artifact: repository, package, release, skill directory, plugin, hosted service, or binary.
- [ ] Pin the exact commit, tag, package version, or artifact digest inspected.
- [ ] Check whether the project name, publisher, and artifact identity agree across official sources.

Record narrow claims under `identity`. A repository existing does not prove that a similarly named package or marketplace listing is official.

## 2. Capability and behavior

- [ ] Describe the concrete task outcome the component provides.
- [ ] Inspect the actual implementation, skill instructions, tool schema, or official feature documentation.
- [ ] Separate implemented behavior from roadmap items, marketing claims, examples, and community assumptions.
- [ ] Identify prerequisites, limitations, supported inputs, and failure modes.
- [ ] Map only demonstrated outcomes to Atlas capability IDs.

Record each material claim under `capability`. Do not turn broad marketing copy into a verified capability claim.

## 3. Host compatibility

- [ ] Name the exact host product and surface: CLI, IDE, desktop app, web app, API, or protocol client.
- [ ] Record tested/documented version, OS, plan, and relevant runtime constraints.
- [ ] Distinguish native support, adapter support, MCP transport support, manual use, explicit incompatibility, and unknown.
- [ ] Verify the actual discovery/configuration path for that surface.
- [ ] Do not generalize one host surface or version to every product with the same brand.

Record each compatibility claim under `compatibility`. Documentation-only support is not the same as a reproduced compatibility test; state the method and limits.

## 4. Installation and removal

- [ ] Locate the canonical installation instructions.
- [ ] Record exact command/configuration route and prerequisites.
- [ ] Identify package coordinates, version selectors, mutable refs, binary downloads, and lifecycle hooks.
- [ ] Check whether the route executes scripts, builds code, downloads secondary artifacts, or changes global/user-level configuration.
- [ ] Determine how to update, disable, uninstall, and remove persistent state.
- [ ] Record checksums/signatures/provenance when upstream publishes them; do not invent missing integrity metadata.

Record claims under `installation`. A README command is not enough if the command resolves mutable code or runs opaque installers; inspect what it actually does.

## 5. Security, permissions, and data flows

Follow [the security review model](security-model.md) and inspect the exact pinned artifact and route.

- [ ] Prompt/instruction injection: inspect instructions, referenced files, remote content, and tool outputs as untrusted inputs.
- [ ] Code execution: inspect scripts, package hooks, binaries, dynamic downloads, generated code, and subprocess behavior.
- [ ] Filesystem: identify read/write scope and whether paths escape the project.
- [ ] Process and shell: identify commands, arguments, privilege assumptions, and arbitrary execution surfaces.
- [ ] Network/MCP: identify destinations, arbitrary URL access, local services, internal networks, and remote tool calls.
- [ ] Credentials: identify API keys, OAuth scopes, environment variables, browser sessions, and secret storage.
- [ ] Data flows: identify prompts, source files, customer data, logs, telemetry, memory, retention, and recipients.
- [ ] Persistence: inspect hooks, daemons, scheduled jobs, startup changes, caches, and background workers.
- [ ] Supply chain: inspect dependencies, lockfiles, release provenance, signatures, and package ownership.
- [ ] Removal: determine whether uninstalling the component also removes hooks, credentials, data, and background processes.

For a completed `reviewed` or `concerns-found` security status, record `reviewed_version`, `reviewed_on`, `review_scope`, `permissions`, `permission_classes`, and `data_flows`. Empty arrays mean the scoped inspection found no items in that category. Use `unknown` when the access surface cannot be determined. Use `concerns-found` when material risks or unclear behavior remain. Use `not-applicable` only with a written rationale for genuinely non-executable metadata-only records.

Record supported security claims under `security`; do not label a component safe, audited, or low-risk merely because no issue was immediately visible.

## 6. License and redistribution

- [ ] Inspect the license for the exact artifact and relevant subdirectories.
- [ ] Check bundled assets, examples, model weights, templates, and third-party dependencies separately where relevant.
- [ ] Distinguish repository license metadata from package contents and redistribution rights.
- [ ] Use an SPDX identifier only when the inspected terms support it.
- [ ] Use `NOASSERTION` when absent or ambiguous; explain the unresolved scope.

Record claims under `license`. A GitHub detected license may not cover a subdirectory or bundled asset.

## 7. Maintenance and operational state

- [ ] Check latest release and its publication date.
- [ ] Check archived status and meaningful source activity.
- [ ] Inspect relevant changes rather than treating `pushed_at` as meaningful maintenance.
- [ ] Check open security advisories and known deprecation notices when applicable.
- [ ] Record whether the project is active, stable but quiet, in preview, deprecated, or abandoned, with evidence.
- [ ] Note whether the inspected version is still supported.

Record claims under `maintenance`. Missing releases or low activity alone do not prove abandonment.

## 8. Review outcomes and state transitions

Each `claim_reviews` record must use one of these outcomes:

| Outcome | Use when | What it does not mean |
| --- | --- | --- |
| `confirmed` | Inspected source directly supports the exact claim | It does not confirm adjacent claims or untested compatibility |
| `contradicted` | Reproducible inspection directly contradicts the exact claim | It is not a synonym for missing evidence |
| `changed-but-unassessed` | The relevant source/revision changed, but its semantic impact has not been assessed | It does not mean the claim is false |
| `inaccessible` | The relevant source cannot currently be inspected | It does not mean the source or project is malicious |
| `unknown` | Evidence is absent, ambiguous, or insufficient | It does not mean unsupported or not applicable |

- [ ] Use immutable upstream revisions for confirmed and contradicted outcomes whenever the source publishes them. For hosted documentation without an immutable revision, record a SHA-1 fingerprint of the exact retrieved content in `reviewed_revision`, set `reviewed_revision_kind` to `content-sha1`, and state that it is a retrieval snapshot rather than an upstream revision.
- [ ] Keep source reachability, fingerprint changes, and semantic claim validity as separate facts.
- [ ] Retry transient failures before recording persistent inaccessibility.
- [ ] If a verified claim is contradicted or no longer confirmed at its pinned revision, remove the verified status until re-reviewed.
- [ ] Do not promote a record just because every field is populated; review the actual source and artifact.
- [ ] Preserve limitations and untested areas in the review scope.

## 9. Final recommendation gate

Before a record can be recommended as verified, confirm that:

- [ ] All decision-affecting claims have matching semantic reviews and supporting evidence.
- [ ] Identity, capability, compatibility, installation, security, license, and maintenance are either reviewed or explicitly scoped as unknown/not applicable with rationale.
- [ ] The resolver can distinguish a research lead from an install-eligible recommendation.
- [ ] The exact proposed host/project integration and required permissions are understood.
- [ ] No installation, execution, credential grant, or configuration write is implied by the review itself.

When any material gate remains open, keep the record in `researching`. Report the gap instead of guessing.
