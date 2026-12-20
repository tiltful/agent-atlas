# Upstream source checks

Atlas has two different freshness mechanisms:

- `resolve.py freshness` checks the age of catalog review dates.
- `check_sources.py` performs bounded HTTP checks against URLs referenced by catalog entries.

Neither mechanism decides whether a source still supports a claim. That requires a human or agent to inspect the relevant current source and record a claim-specific review.

## Run locally

Install the development dependencies (the report validator uses `jsonschema`), then run:

```bash
python -m pip install -r requirements-dev.txt
python scripts/check_sources.py --output source-check-report.json
```

Useful options:

- `--timeout 12`: per-request timeout in seconds.
- `--max-bytes 65536`: maximum response bytes read for the fingerprint.
- `--workers 6`: maximum concurrent requests.
- `--baseline previous-source-check-report.json`: compare sample fingerprints with an earlier report.
- `--registry path/to/entries.json`: inspect another catalog JSON file.

The checker deduplicates URLs while retaining every catalog entry and field that references each URL. It includes upstream URLs, general evidence, claim-level evidence and review sources (including revision-pinned and review-time sources), installation instructions, compatibility evidence, and relationship evidence.

## Outcomes

| Outcome | Meaning |
| --- | --- |
| `reachable` | HTTP response in the 2xx/3xx range |
| `restricted` | Server responded with 401 or 403; reachability is established, content is not |
| `not_found` | Server responded with 404 or 410 |
| `http_error` | Other HTTP error response |
| `network_error` | DNS, connection, TLS, timeout, or other request failure |
| `unsafe_url` | URL or redirect was rejected because it was not a public HTTP(S) destination |

The checker follows redirects, records the final URL, sends a bounded Range request, and hashes at most the configured number of response bytes. It refuses localhost, private, loopback, link-local, reserved, and other non-global destinations, including redirect targets. URL credentials are rejected. This reduces the risk of a catalog URL turning the CI runner into a request proxy for internal services.

A server may ignore the Range header; the client still reads no more than `--max-bytes`. A 401/403 is not treated as a dead link. A 404/410 is recorded as a source issue, not as evidence that the catalog entry itself is invalid.

## Baseline comparison

When `--baseline` is supplied, each URL receives one of these states:

- `new`: URL did not exist in the baseline report.
- `unchanged`: the bounded sample hash matches.
- `sample-changed`: the bounded sample hash differs.
- `not-comparable`: one report has no sample hash.
- `redirect-changed`: the final destination differs from the baseline, even if the sampled bytes match.
- `not-compared`: no baseline was supplied.

A changed fingerprint only says that the sampled bytes differ. It does not say whether a technical claim changed, whether the change is important, or whether the source remains authoritative. Likewise, an unchanged sample does not prove that the rest of the page or a linked release artifact is unchanged.

## Automation and failure policy

The `Upstream source checks` workflow runs weekly and on manual dispatch. It downloads the most recent prior successful report when available, uploads the new report and review queue as a JSON artifact, and publishes a step summary. It does not run on pull requests, does not gate catalog merges, does not mutate catalog data, and does not automatically downgrade entry statuses. Transient third-party outages therefore cannot make ordinary pull requests flaky or silently change recommendations.

The workflow automatically downloads the latest prior successful source-check artifact from the main branch when it is still available, then compares the new report against it. The first run, or a run without a retained prior artifact, has no baseline. The workflow also builds `source-review-queue.json`. It queues inaccessible/unsafe sources, changed samples, changed redirect destinations, new URLs when a baseline is supplied, and sources whose samples cannot be compared. Each item retains the catalog entry/field references and a suggested manual next step. Queue priority is triage only; it is not a claim assessment.

Review the artifact after a failed or changed source check. Update a catalog record only after inspecting the relevant source and confirming the claim, artifact, license, install route, permissions, and data-flow implications.

## Known limitations

- The report is a reachability and bounded-byte observation, not a semantic diff.
- It does not query provider-specific release APIs, Git tags, package registries, or security advisories.
- It does not inspect linked files recursively or verify cryptographic signatures.
- Some sites block automation, require authentication, or return different content to automated clients.
- DNS and network conditions can change between checks; a transient error must be retried before treating a source as persistently unavailable.
- The fingerprint is not a reproducible artifact lock and must not be used as an installation integrity guarantee.

See [the evidence model](evidence-and-verification.md) for claim-specific verification and invalidation rules.
