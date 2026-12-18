# Agent roles and team patterns

This directory defines **what specialist agents should do** and **how to compose them for recurring task shapes**. It is separate from `catalog/agents/`, which catalogs concrete agent products and runtimes.

- [Role registry](roles.json) — portable role contracts with activation criteria, inputs, outputs, capability tags, and boundaries.
- [Team patterns](teams.json) — task-oriented compositions with required/optional roles and phase dependencies.
- [Recommendation output schema](../schemas/agent-team-recommendation.schema.json) — stable machine-readable output for `atlas.py teams`.
- [Host adapter registry](adapters.json) — evidence-backed mappings to native custom-agent and subagent formats.
- [Host adapter guide](../docs/agent-adapters.md) — tool permission defaults, delegation scope, and host-specific limitations.
- [Orchestration guide](../docs/agent-teams.md) — routing, delegation, safety, and host adaptation.
- [Host adapter guide](../docs/agent-adapters.md) — host-specific formats, tool permissions, and current limitations.
- [Role schema](../schemas/agent-roles.schema.json) and [team schema](../schemas/agent-teams.schema.json).

The current registry contains 25 portable role contracts and 9 task-team patterns. See [live host acceptance scenarios](../docs/agent-team-acceptance-tests.md) before treating delegation as tested.

Roles are blueprints, not executable subagents. A host must document and expose a real subagent/custom-agent mechanism before the orchestrator can spawn one. If it does not, the primary agent should execute the same role sequence itself, request a manual handoff, or explain the limitation.

Do not spawn a team by default. Choose the smallest pattern that materially improves quality, parallelism, or independent review. Most simple tasks need one agent.
