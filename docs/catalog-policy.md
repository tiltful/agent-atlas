# Catalog policy

## Entry lifecycle

| Status | Meaning |
| --- | --- |
| `discovered` | A potentially relevant project was found; not yet reviewed |
| `researching` | Source, license, behavior, or compatibility is being checked |
| `verified` | Required metadata and evidence have been reviewed |
| `deprecated` | Previously listed, but stale, superseded, or no longer recommended |
| `rejected` | Reviewed and excluded, with a reason recorded |

Only `verified` entries should normally appear in recommended profiles. Profiles may include other statuses only when explicitly marked experimental.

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

## Freshness

Every verified record must include `last_checked` in ISO 8601 date format. Re-check volatile facts such as supported agent versions, install commands, and release status before recommending installation.


## Security review model

Use [the security review model](security-model.md) for threat surfaces, review states, risk levels, and minimum review procedure. A `reviewed` status is scoped to the inspected version and installation route; it is not a formal security audit. Never infer low risk from missing evidence.
