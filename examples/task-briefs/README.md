# Task-domain fixtures

These host-neutral task briefs are reusable inputs for Agent Atlas task preparation. They are intentionally concise and describe outcomes, capability needs, acceptance criteria, constraints, deliverables, and non-goals.

- [Backend API change](backend.json)
- [Frontend feature](frontend.json)
- [DevOps delivery pipeline hardening](devops.json)
- [Evidence-backed research](research.json)
- [Design-system refresh](design.json)
- [Application security review](security.json)

The fixtures are validated against `schemas/task-brief.schema.json`, and every required capability ID is checked against `registry/capabilities.json` in CI.

They are task briefs, not claims about a real project or agent environment. Pair each with a freshly observed environment inventory before running `scripts/prepare.py`. Do not reuse the example backend inventory for another task without replacing its project and host facts. No live agent-host handoff is implied by these fixtures.
