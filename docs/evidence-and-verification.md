# Evidence and verification model

Atlas must distinguish discovery from claims that have actually been verified. A populated catalog is not proof of quality, and a successful schema check is not proof that an integration works.

## Evidence classes

Use the narrowest class that supports the claim:

| Class | What it proves | Examples |
| --- | --- | --- |
| \`identity\` | The canonical upstream project or publisher exists | Official repository, publisher page |
| \`capability\` | A specific feature exists | Official feature documentation, source implementation |
| \`compatibility\` | A specific host, surface, and version can use the feature | Official host docs plus a reproducible acceptance test |
| \`installation\` | The documented install route and artifact identity are known | Official install guide, release/package metadata |
| \`security\` | A scoped review inspected the stated artifact and behavior | Version-pinned source review, dependency and data-flow inspection |
| \`maintenance\` | Current project/release state was checked | Releases, commits, archived status, security advisories |
| \`license\` | Terms for the exact distributed artifact are known | Root and subdirectory license files, package metadata |

A single URL may support one claim but not another. A README can support project identity and a broad capability summary; it does not, by itself, prove host compatibility or safe installation.

## Verification record

The registry stores machine-readable `claim_evidence` records for verified claims and separate `claim_reviews` records for semantic outcomes. A review records whether the cited source confirms, contradicts, has changed without reassessment, is inaccessible, or remains unknown. Confirmed and contradicted outcomes require an immutable upstream revision whenever one is published; every verified claim must have a matching `confirmed` review at the same revision. For hosted documentation without an upstream revision, a SHA-1 fingerprint of the exact retrieved content may be used with `reviewed_revision_kind: content-sha1`. This is a reproducible retrieval-snapshot identifier, not an upstream release or commit. Review notes must state this limitation and identify the inspected statement. A source URL or fingerprint alone is never a semantic verdict.

For each claim promoted to verified, maintainers should be able to answer:

- What exact claim is being made?
- Which artifact, release, tag, commit, or specification revision was inspected?
- Which host product, product surface, and version were tested, if compatibility is claimed?
- Which primary sources support the claim?
- What test was run, with what input and expected/observed result?
- What was not tested?
- Who reviewed it and on what date?
- What event invalidates the evidence (new release, changed installer, changed permissions, host update, or source movement)?

When an upstream format is intentionally unversioned, pin the inspected source commit and clearly state that the upstream does not publish a semantic version. Never invent a version. If a hosted documentation source has no immutable revision, preserve its URL and record a SHA-1 fingerprint of the exact retrieved content with `reviewed_revision_kind: content-sha1`. This allows later retrievals to detect an identical snapshot without pretending the upstream published a revision; reassess the claim whenever the retrieved content changes. A snapshot fingerprint does not replace source inspection or a reproducible test.

## Confidence is claim-specific

Do not assign one vague trust score to an entire project. A component can have verified identity, partially documented capability, unknown host compatibility, and unassessed security simultaneously.

Recommended states:

- \`verified\`: the exact claim has direct, current evidence and the required test/review for that claim.
- \`partial\`: some evidence exists, but a material part of the claim remains untested or scoped out.
- \`unknown\`: evidence is missing, ambiguous, or stale.
- \`failed\`: a reproducible test or source inspection contradicts the claim.
- \`not-applicable\`: the claim does not apply; explain why.

The existing catalog-level \`status\` remains a coarse discovery lifecycle field. Do not treat it as a substitute for claim-level evidence or a security certification.

## Freshness and invalidation

Freshness is claim-specific. A project page may remain accurate while a release, installation command, dependency, permission request, or host adapter has changed.

- Recheck high-risk install paths and compatibility evidence before every release.
- Mark evidence stale when its review window expires or its pinned artifact changes.
- A changed upstream revision invalidates source-review evidence unless the review explicitly covers the new revision.
- A changed host product surface or minimum version invalidates the corresponding compatibility claim.
- A stale record must be downgraded or excluded from install eligibility until rechecked.
- Network reachability checks alone do not prove that the linked content still supports the claim.

The CI validator checks review-record structure and prevents a verified claim from lacking a matching semantic confirmation. Generate a review and coverage report with `python scripts/review_claims.py --output claim-review-report.json`. It reports claim outcomes and coverage by evidence class and catalog entry. A review counts toward coverage only when both its claim text and evidence class match a `claim_evidence` record. Orphaned or misclassified reviews remain visible as separate rows and counts, but are excluded from evidence-claim coverage and totals; the report schema is version 2. An evidence claim without a matching review is shown as `unreviewed`, not as reviewed, not applicable, or free of risk. The command does not fetch sources or infer semantic outcomes. Reviewers must inspect the claim and source content before recording an outcome. Generate a structural change queue by comparing saved reports with `python scripts/diff_claim_reviews.py --baseline previous-claim-review-report.json --current claim-review-report.json --output claim-review-diff.json`. It detects added, removed, and changed claim rows, source lists, revisions, and assessments. The diff is deliberately non-semantic: it cannot decide whether a source supports a claim, and every detected change requires human review. It never mutates the registry. A changed fingerprint should create a review task, not an automatic contradiction or downgrade. The scheduled [claim review snapshot diff workflow](../.github/workflows/claim-review-diff.yml) generates a current report weekly and on updates to `main`, retrieves the prior successful main-branch snapshot when its artifact is retained, and uploads a schema-validated structural diff queue. On the first run or when the prior artifact has expired, it initializes a baseline from the current snapshot and reports no historical comparison; it does not pretend that missing history means no changes. The workflow never changes catalog assessments. Review tasks must be triaged by a maintainer against the cited source content.

## Security review boundary

A scoped security review is not a formal audit and must not be presented as one. Follow [the security model](security-model.md), inspect the actual files and dependencies for the pinned artifact, and record permissions, network destinations, credentials, data handling, persistence, supply chain, and removal behavior. Missing data means unassessed.

## Acceptance evidence

Record each portability run using [the acceptance-results template](acceptance-results-template.md). Include the agent product, surface, exact version, operating system, project type, Atlas revision, scenario, expected result, observed result, artifacts/logs, and limitations. A test on one surface does not prove support on every surface of the same product.
