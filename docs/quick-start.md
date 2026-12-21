# Agent Atlas quick start

This is the shortest useful path for an agent handling a concrete task in an unfamiliar project. The full reference remains in [ATLAS.md](../ATLAS.md); do not read the entire repository by default.

## The six-step path

1. **Frame the task.** Extract the requested outcome, constraints, privacy boundary, deadline, budget, and what the user has authorized. Ask only for a missing fact that blocks progress.
2. **Inspect what exists.** Read the relevant project instructions and a small set of task-relevant files. Identify the actual agent product/surface/version and currently available tools from observed runtime evidence. Reuse existing scripts, project configuration, and native host capabilities.
3. **Name the gaps.** Express the task as concrete outcomes. Check only the relevant capability labels in [the vocabulary](../registry/capabilities.json); do not browse every catalog category.
4. **Discover selectively.** Search the relevant [catalog index](../catalog/README.md), then search canonical upstream and official host sources for any gap not covered. Treat Atlas records as leads, not endorsements. Stop when the smallest adequate solution is found.
5. **Verify and plan.** For each serious candidate, verify canonical identity, current version, exact host surface, license, maintenance, permissions, data flows, compatibility, cost, conflicts, and rollback. State unknowns. Prefer no change when existing capabilities suffice.
6. **Ask, then act.** Show exact changes and side effects and obtain approval before installation, execution, credential/scope changes, persistent configuration writes, or data transfer. After approval, make the smallest change, inspect the diff, test it, and verify actual availability.

## Optional automation

Use the Python planner only when an observed inventory and structured plan materially reduce work:

```sh
python scripts/prepare.py --task-brief examples/task-brief.example.json --environment examples/environment-inventory.example.json --output atlas-preparation-plan.json
python scripts/resolve.py resolve --inventory examples/project-inventory.example.json --output atlas-resolution.json
```

These examples are templates, not observations of the current project. Replace them with facts collected from the actual task environment. Do not run every CLI command by habit. The CLI is optional and its ranking is heuristic.

## Minimal output contract

Return only what helps the user decide:

- **Task and observed context:** concise facts, with unknowns called out.
- **Already covered:** native/project/installed capabilities worth reusing.
- **Actual gaps:** task outcomes not currently covered.
- **Smallest viable plan:** selected candidate(s), evidence, compatibility, and rejected alternatives.
- **Risk and approval:** permissions, data flows, side effects, rollback, and the exact approval needed.

A zero-addition plan is a successful result. Never optimize for catalog usage, number of tools, or installation count.

## When to consult deeper references

- Need a structured task/environment contract: [task preparation](task-preparation.md).
- Need detailed candidate ranking or dependency analysis: [resolver](resolver.md).
- Need exact host-specific config semantics: [adapters](../adapters/README.md) and [platform capabilities](../platforms/README.md).
- Need to evaluate security, provenance, or claims: [evidence model](evidence-and-verification.md) and [security model](security-model.md).
- Need delegation: [agent teams](agent-teams.md), only when parallel independent work materially helps.
- Need a repeatable product evaluation: [agent-efficiency benchmark](agent-efficiency-benchmark.md).
