# Catalog policy

## Entry lifecycle

| Status | Meaning |
| --- | --- |
| `discovered` | A potentially relevant project was found; not yet reviewed |
| `researching` | Source, license, behavior, or compatibility is being checked |
| `verified` | Required metadata and evidence have been reviewed |
| `deprecated` | Previously listed, but stale, superseded, or no longer recommended |
| `rejected` | Reviewed and excluded, with a reason recorded |

Only `verified` entries should normally appear in recommended profiles. Profiles may include other statuses only when explicitly marked experimental. Discovery may surface `discovered` or `researching` entries as leads, but must label their status and unresolved checks.

## Capability mapping

Every entry must map to one or more IDs in [the controlled capability vocabulary](../registry/capabilities.json). Assign only outcomes the upstream project actually provides; do not map every adjacent use case or copy taxonomy categories into the capability field. Prefer the smallest accurate set. Keep the same IDs in the human-readable catalog page and machine-readable registry. Add a new vocabulary ID only when no existing definition fits, and include ordinary-language aliases that help an agent map task descriptions to it.

Capability mapping improves retrieval. It does not establish compatibility, quality, maintenance, or security.

## Evidence quality

Prefer evidence in this order:

1. Official documentation and canonical source repository
2. Maintainer-authored release notes and issue discussions
3. Reproducible tests or direct compatibility checks
4. Trusted independent technical documentation
5. Community reports, clearly labeled as anecdotal

A GitHub star count, search result snippet, or third-party list is not sufficient evidence for technical claims.

## Maintenance signals

Record the latest release, last meaningful commit, archived state, and known maintenance concerns where available. Do not use a single inactivity threshold as an automatic rejection rule; explain the context.

## Licensing

Record the SPDX identifier when confidently known. If licensing is absent or ambiguous, use `NOASSERTION` and explain the uncertainty. Do not assume that public source code permits redistribution.

## Security

Use descriptive risk notes rather than a simplistic "safe/unsafe" label. A review is scoped to the inspected version and evidence. Never claim an item is audited unless a real audit exists and its scope is linked.

## Verification threshold

Before setting an entry to `verified`, inspect the canonical source and relevant official documentation, confirm the actual distribution/package identity and license, document a concrete install route and prerequisites, support every positive compatibility claim with feature-specific evidence, inspect the relevant code/scripts/permissions/data flows for the intended installation route, and record maintenance signals and unresolved limitations. Every material claim used to justify the verified status must have a `claim_evidence` record containing its exact wording, evidence class, source URLs, review date, immutable upstream revision, review scope, and verification method. The schema enforces at least one claim record for verified entries; reviewers remain responsible for ensuring that all decision-affecting claims are represented and accurately worded. If the review is incomplete, keep the entry `researching`. This status is a metadata/evidence threshold, not a security certification or proof of runtime success on every host.

## Freshness

Every verified record must include `last_checked` in ISO 8601 date format. Re-check volatile facts such as supported agent versions, install commands, and release status before recommending installation.


## Security review model

Use [the security review model](security-model.md) for threat surfaces, review states, risk levels, and minimum review procedure. A `reviewed` status is scoped to the inspected version and installation route; it is not a formal security audit. Never infer low risk from missing evidence.


## Relationship provenance

Catalog relationships are decision-affecting metadata, not informal suggestions. Every declared `requires`, `conflicts`, or `overlaps` edge must have exactly one matching `relationship_evidence` record on the declaring entry. Each record identifies the relation type, target catalog ID, and one or more HTTP(S) source URLs that directly support that specific edge.

- Prefer canonical upstream documentation, package manifests, official integration guides, or source configuration over third-party summaries.
- Cite evidence for the exact relationship, not merely a page showing that both projects exist.
- Do not infer a dependency from co-installation examples, ecosystem popularity, naming similarity, or a tutorial's arbitrary stack choice.
- A `requires` edge means the target is needed for the documented function or installation path; optional integrations belong in `overlaps` or prose, not `requires`.
- A `conflicts` edge must be declared symmetrically and supported by evidence for the incompatibility.
- Keep an edge absent when evidence is ambiguous. An empty graph is more useful than a fabricated one.
- Evidence URLs are provenance pointers, not proof that the source remains current; re-open them before making a live installation recommendation.
