# Synthetic environment inventory fixtures

These inventories are **synthetic contract fixtures**, not observations of real projects, installed tools, or live agent sessions. Their `observed: true` values describe facts inside the fictional fixture only.

- [Go backend service](backend-go.json)
- [TypeScript frontend application](frontend-web.json)
- [Python security-review target](security-python.json)

CI validates each fixture against `schemas/environment-inventory.schema.json` and runs all six host-neutral task briefs against all three inventories (18 combinations). The resulting plans are validated for capability accounting and approval/no-automatic-installation boundaries.

Do not copy these fixtures as if they describe a real project. Before using `scripts/prepare.py` operationally, create a fresh inventory from direct observations of the target project and active host session.
