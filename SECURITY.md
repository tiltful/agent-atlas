# Security Policy

## Scope

This policy covers vulnerabilities in Agent Atlas itself, including the read-only CLI, registry validator, schemas, repository automation, and documentation that could cause unsafe installation or compatibility decisions.

Third-party projects listed in the catalog are maintained by their respective upstream authors. Report vulnerabilities in those projects to their upstream maintainers as well; an Agent Atlas listing is not an endorsement or security certification.

## Supported versions

Until the project publishes tagged releases, only the latest state of the default `main` branch is considered supported.

## Reporting a vulnerability

Please do not publish exploitable details in a public issue or pull request.

Use GitHub's private vulnerability reporting flow for this repository (Security tab → Report a vulnerability) when it is available. If private reporting is unavailable, contact the repository maintainer privately through the maintainer's GitHub profile and request a secure reporting channel.

Include the affected commit or version, impact, reproduction steps, and any suggested mitigation. Avoid sending real secrets, personal data, or production credentials.

## Response expectations

There is currently no formal response-time SLA. The maintainer will assess reports as capacity allows and may request additional details. Do not assume a report is accepted as a vulnerability until the maintainer confirms it.
