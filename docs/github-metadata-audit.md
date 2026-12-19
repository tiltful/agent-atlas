# GitHub repository metadata audit

Atlas includes an opt-in/scheduled audit of GitHub repository metadata referenced by catalog entries. It is separate from the URL reachability checker and the date-based review report.

## Run locally

```bash
python scripts/check_github_metadata.py --output github-metadata-report.json
```

Set `GITHUB_TOKEN` to an appropriately scoped token to raise the GitHub REST API rate limit. The script sends it only to `api.github.com`. It reads public repository metadata and the latest published release endpoint; it does not clone repositories or fetch source archives.

## What it checks

For each unique GitHub `owner/repo` referenced by one or more entries, it records:

- Repository URL, default branch, archived state, and `pushed_at` timestamp.
- GitHub's detected SPDX license identifier and license name, when available.
- Latest published release tag and publication timestamp, when available.
- Which catalog entries reference that repository.
- Potential differences between the observed repository metadata and each catalog entry's license, archived state, release, and last meaningful update.

Subdirectory URLs are normalized to their parent repository and all referencing entry IDs are retained.

## Interpreting differences

A difference is a review candidate, not an instruction to rewrite the catalog:

- A detected SPDX identifier may not apply to a separately licensed subdirectory or bundled asset. Inspect the exact files and any nested license notices.
- GitHub's `pushed_at` is an activity signal, not proof of a meaningful code change. Review commits before updating `last_meaningful_update`.
- A missing latest release does not mean that a project is abandoned or unmaintained.
- `Other` or `NOASSERTION` license results remain ambiguous; do not infer a license from repository visibility.
- Repository-level metadata cannot establish security, compatibility, installation safety, or whether the upstream source still supports a catalog claim.

The checker accepts only canonical HTTPS GitHub repository URLs (default HTTPS port only), rejects redirects that change the API origin, and caps each API response at 2 MB. These bounds prevent malformed catalog URLs, cross-origin redirects, and unexpectedly large API responses from expanding the audit's network surface.

The report never modifies registry data, entry status, or human-readable pages. It is a weekly and manual GitHub Actions workflow; its artifact is intended for maintainer review. Network/API failures are recorded in the report rather than changing catalog state.

See [the evidence model](evidence-and-verification.md) and [the source reachability checker](source-checks.md).
