# Project-aware capability resolver

The optional resolver turns Atlas from a searchable catalog into a repeatable gap-analysis workflow. It compares a declared task with the project's known native capabilities and already-installed Atlas components before ranking external candidates.

It is deliberately advisory. It does not inspect a filesystem on its own, infer facts that were not supplied, install packages, execute upstream code, or claim that a candidate is safe.

## Task preparation plan

For an end-to-end handoff, prefer the host-neutral [task preparation contract](task-preparation.md). It separates task requirements from observed project/host facts, then emits per-capability decisions and a no-additions-needed result when existing resources are sufficient:

```bash
python scripts/prepare.py --task-brief task-brief.json --environment environment-inventory.json --output preparation-plan.json
```

The planner uses the resolver internally but does not scan files or install anything. Use it when the task and environment need to be recorded separately or when project instructions, local scripts, and non-Atlas integrations must be distinguished from native host features. The lower-level resolver input below remains useful for simple, already-normalized project inventories.

## Input contract

Start from [the inventory example](../examples/project-inventory.example.json). The format is \`agent-atlas-project-inventory\`, version 1:

- \`project.name\` is required; \`project.stack\` is optional descriptive context.
- \`host.id\` must match a platform ID or alias in \`platforms/capabilities.json\`. Record \`version\` and \`surface\` when known.
- \`task.description\` explains the outcome; \`task.required_capabilities\` contains capability IDs from \`registry/capabilities.json\`.
- \`existing.native_capabilities\` lists capabilities already supplied by the host or project.
- \`existing.installed_entries\` lists Atlas IDs already installed and confirmed by the operator.

The inventory is an explicit statement from the operator or the agent after inspection. It is not a scanner result. Do not list a capability as present merely because a product might support it; verify the exact host surface and version first. If a host surface is supplied, it must match a surface declared for that platform. Compatibility candidates are treated as unknown for a supplied surface or exact host version unless the catalog record explicitly lists that surface in `compatibility.<platform>.surfaces` and that exact version in `tested_versions`.

## Run

    python scripts/resolve.py resolve --inventory examples/project-inventory.example.json --output atlas-resolution.json

The output is defined by [the resolution schema](../schemas/resolution.schema.json). Version 2 adds set-level plans; consumers of the former version 1 report should regenerate reports before using this resolver. The metadata-only lockfile and freshness report are defined by the [lock schema](../schemas/metadata-lock.schema.json) and [freshness schema](../schemas/freshness-report.schema.json).

The output contains:

1. Required capabilities.
2. Coverage supplied by native host/project features.
3. Coverage supplied by already-installed Atlas components.
4. Remaining capability gaps.
5. Ranked candidates for those gaps, including score breakdown, matched capabilities, compatibility, security review, evidence, and cautions.
6. Up to five bounded, deterministic candidate-set plans that cover every remaining gap, include transitive dependencies, and reject known conflicts within the set or against installed entries. The report states the search limit and whether exploration was truncated.

A zero-gap result is a valid outcome: no new component should be added. If Atlas has no suitable candidate, continue research using [the federated discovery sources](discovery-sources.md); catalog absence is not evidence that no solution exists.

## Ranking model

The resolver uses deterministic, explainable heuristic factors:

| Factor | Current weight |
| --- | ---: |
| Each exact required-capability match | +100 |
| Host compatibility: native / adapter / MCP / manual | +20 / +15 / +12 / +6 |
| Verified catalog status | +15 |
| Security review: reviewed / not-applicable / not-reviewed / concerns-found | +8 / +6 / -10 / -50 |
| Text relevance | +2 per matched term, capped at +20 |
| Catalog evidence older than 90 / 180 days; missing or future-dated | -10 / -20 / -20 |
| Scoped security review older than 90 days, missing, or future-dated | -20 |
| Upstream marked archived | -100 |
| Each declared conflict with an installed entry | -100 |
| Each declared overlap with an installed entry | -25 |
| Unknown maintenance state | -2 |
| Missing or unassessed permission/data-flow metadata | candidate is ineligible for human review |
| Catalog evidence older than 90 days, missing, or future-dated | candidate is ineligible for human review |
| Scoped security review older than 90 days, missing, or future-dated | candidate is ineligible for human review |
| Unscoped requested host surface or exact version | compatibility becomes unknown |
| Explicitly incompatible host | candidate is blocked |

These weights order candidates; they are not probabilities, quality scores, security grades, or proof of compatibility. Exact capability coverage dominates keyword similarity. The output shows each factor so a human can challenge the result.

The resolver intentionally does not silently convert missing metadata into positive evidence. A candidate explicitly marked incompatible with the selected host is blocked; stale or future-dated catalog/security evidence prevents human-review eligibility. Unknown compatibility, missing permission/data-flow assessments, unclear licensing, stale evidence, and research status appear as cautions.

Catalog records may declare optional `relationships.requires`, `relationships.conflicts`, and `relationships.overlaps` arrays. The resolver surfaces missing dependencies, blocks candidates that conflict with already-installed entries, and penalizes overlap with installed components. The metadata lock command rejects selections with unresolved dependencies or known conflicts and warns about overlap. Conflict declarations must be symmetric and all relationship IDs must exist. Unrecorded relationships remain unknown; absence is not proof of compatibility.

The registry validator also rejects dependency cycles. Multi-hop dependency closure and cycle detection are covered by synthetic tests. As of 2026-12-19, none of the 52 catalog records declares a `requires`, `conflicts`, or `overlaps` relationship, so graph behavior has not yet been exercised against real catalog relationships. Treat this as a catalog-data coverage gap, not evidence that the components are mutually compatible.

## Candidate classes

- \`eligible-for-human-review\`: the record is verified, compatibility is documented, security review is \`reviewed\` or \`not-applicable\`, license is identified, and upstream is not marked archived. This is eligibility for further review, not an install recommendation.
- \`research-lead-only\`: one or more gates are not met. Use it to decide what to investigate next, not what to install.

The output always sets \`install_recommendation\` to false. An agent must still inspect the exact upstream artifact, install route, permissions, data flows, license, and rollback plan, then obtain explicit approval.

## Metadata lockfile

After reviewing a resolution report, an operator can snapshot an explicit selection:

    python scripts/resolve.py lock --resolution atlas-resolution.json --select context7 cloudflare-agent-skills --output atlas.lock.json

This produces an **Atlas metadata lockfile**, not a package-manager lockfile. It records the selected catalog IDs, catalog-record digests, upstream URLs, digests of the catalog, platform matrix, and capability vocabulary, known release labels, evidence, and review metadata. `immutable_revision` is populated only when the entry's canonical upstream is a GitHub repository and every `claim_evidence` record has a matching `confirmed` semantic review at the same `upstream-commit`, with a source URL pinned to that exact commit in the same repository. In that narrow case `reproducible_upstream_pin` is true and identifies an immutable source-tree revision. It does not imply a packaged release, pinned build dependencies, or an artifact checksum. If any condition is missing, the pin remains null and `reproducible_upstream_pin` remains false.

Pairwise candidate conflicts are also emitted as structured `selection_constraints`. A conflict means the alternatives cannot be selected together; it does not make either candidate unusable on its own. The metadata lock command independently rejects a selection that contains both sides of a conflict.

### Set-level selection plans

Resolution format version 2 adds `selection_plans`. Each plan names the task-matching root entries, the full selected entry set, dependency-only entries, covered capability gaps, aggregate heuristic score, and whether every item is eligible for human review or the set remains research-lead-only. Plans are review aids, not installation recommendations. A candidate marked blocked, a missing dependency, a conflict with an installed entry, or a conflict inside the proposed set prevents that set from being emitted. Dependencies already present in the declared installed inventory are not repeated.

The resolver uses bounded deterministic depth-first search (5,000 states, at most five returned plans). It chooses the uncovered capability with the fewest remaining candidate options first, then explores candidates by descending score and stable ID. `selection_search.truncated` is true if the state budget prevents complete exploration; when true, returned plans are the best found so far, not a proven global optimum. Scores are additive candidate-ranking heuristics, not probabilities or safety assessments. The algorithm does not infer undeclared relationships; unknown relationships remain unknown.

The lock command validates the resolution-report schema, verifies that the catalog, platform matrix, and capability vocabulary have not changed, then reconstructs the original inventory and reruns the resolver against current data. It does not trust candidate classifications or dependency summaries copied into the report. It also checks conflicts in either direction against both selected and already-installed entries. If any resolver input has changed, regenerate the report before locking. The lock command does not install anything and does not imply user approval to install. It refuses IDs that were not candidates in the supplied report and are no longer candidates after recomputation. Before any real installation, separately verify and pin the exact upstream artifact and use the host's supported installation mechanism.

## Freshness report

Run a date-based report over catalog records and scoped security reviews:

    python scripts/resolve.py freshness --stale-after 90 --output freshness-report.json

The weekly [freshness workflow](../.github/workflows/freshness.yml) uploads this report as an artifact. It separates fresh, stale, and unknown/invalid dates and flags old security reviews. This is a triage signal only: it does not contact upstream sources, detect semantic changes, or automatically downgrade records.

## Limitations

- Inventory quality determines gap-analysis quality. An incomplete inventory can create false gaps or false coverage.
- Capability mappings are curated and may be broad; inspect the candidate's actual feature set.
- Dependency/conflict handling is only as complete as the optional relationship metadata maintained in the catalog; it does not infer undeclared relationships or guarantee that candidates are mutually compatible.
- It does not crawl upstream sources, run compatibility tests, or perform security audits.
- It does not search the entire internet. Agents must search beyond Atlas when coverage is incomplete.
- The scoring model is versioned by source code, not a learned ranking model. Review changes to weights through tests and maintainer review.


### Relationship evidence

The registry validator requires every declared dependency, conflict, and overlap edge to have one `relationship_evidence` record containing the relation type, target ID, and at least one HTTP(S) source URL. Evidence must support that specific edge; URLs are not automatically re-fetched by CI and must be rechecked before a live recommendation. The resolver consumes only relationships that pass registry validation. Missing evidence is a validation failure, not a reason to guess.
