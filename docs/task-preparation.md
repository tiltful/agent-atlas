# Task preparation contract

The task preparation flow separates **what the user wants** from **what the executing agent observes**. The task brief is host-neutral and reusable. The environment inventory is host-specific and contains only observed project/host facts.

## Inputs

### Host-neutral task brief

Use [`task-brief.schema.json`](../schemas/task-brief.schema.json) and [the example](../examples/task-brief.example.json).

It contains:
- The desired outcome.
- Required capability IDs, each with a reason, priority, optional acceptance criteria, and optional host-neutral preferred integration form.
- Constraints such as offline operation, allowed licenses, disallowed permission classes, privacy level, project scope, and budget.
- Deliverables and non-goals.

It must not contain a host ID, product version, or surface. The same task brief can be reused with different environment inventories.

### Observed environment inventory

Use [`environment-inventory.schema.json`](../schemas/environment-inventory.schema.json) and [the example](../examples/environment-inventory.example.json).

It records:
- Project name and stack.
- Observed root/nested instruction files and configuration files, with project paths and explicitly mapped capabilities.
- Local scripts, their mapped capabilities, and whether they were merely observed/inspected or actually executed successfully.
- Existing integrations, optional Atlas catalog IDs, versions, scope, mapped capabilities, and verification state.
- The active host product, exact version/surface/OS when known, native capabilities, and tools observed in the active session.

Every capability, tool, instruction/configuration file, local script, and integration assertion must be marked observed and include a source reference. The inventory is an operator/agent report, not a filesystem scanner. Never infer that a host feature is enabled from a product name or assume a script works because it exists. Do not include credentials, tokens, private file contents, or secret values.

## Generate a preparation plan

From the repository root:

```bash
python scripts/prepare.py \
  --task-brief examples/task-brief.example.json \
  --environment examples/environment-inventory.example.json \
  --output atlas-preparation-plan.json
```

The generated document follows [`preparation-plan.schema.json`](../schemas/preparation-plan.schema.json). It records:
- The same host-neutral task requirements plus the observed project and host.
- Coverage split across host-native tools, project instructions/configuration, local scripts, existing integrations, and installed Atlas entries.
- Unverified existing resources separately from true capability gaps.
- One decision per required capability, including its source and source status (usable, unverified, or blocked), action, target integration form, project scope, confidence, compatibility, candidate evidence, and cautions.
- A bounded candidate-set plan when the catalog contains viable candidates.
- Explicit safety fields: no automatic installation and approval required.

## Decision and action meanings

| Situation | Plan action | Meaning |
| --- | --- | --- |
| Observed native host capability already covers the requirement | `no-change` | Use what is already available. |
| Existing project instructions or configuration cover it | `reuse-existing` | Preserve and follow the current project setup. |
| A local script was executed successfully and covers it | `use-local-script` | Reuse the script; do not add a duplicate integration. |
| A local script or integration exists but is not verified | `review-existing` | Validate the existing resource before searching for a duplicate. |
| No existing resource covers it and a research lead exists | `research-candidate` | Verify the exact candidate and its risks; it is not eligible for an installation recommendation. |
| A verified candidate is eligible for human review | `add-on-demand-skill`, `add-agent`, or `configure-integration` | A proposed change only; verify the exact artifact and obtain approval before any side effect. |
| The task brief prefers a scoped project instruction or local helper | `add-project-instructions` or `create-local-script` | Draft the smallest project-scoped artifact and ask before writing or executing it. |
| No suitable candidate remains | `manual-fallback` | Search outside Atlas or use a manual/project-local approach. |

Confidence is evidence strength, not a probability:
- **High:** observed native tools or a local script/integration that was actually smoke-tested.
- **Medium:** observed project instructions/configuration or a candidate eligible for human review.
- **Low:** untested existing resources, research leads, or unknown compatibility.

The planner conservatively blocks catalog candidates that violate an offline constraint, allowed-license list, disallowed permission classes, or mandatory outbound-data restrictions under restricted/sensitive privacy constraints. Missing or unreviewed permission/data-flow metadata is also blocked when the task constraint depends on it. Existing scripts/integrations must provide permission, data-flow, and (when constrained) license metadata to be counted as verified under those constraints; missing metadata is surfaced as unverified. Budget is preserved in the plan for human assessment; Atlas does not infer or guarantee operational costs.

## Safety and limitations

- The command reads the supplied JSON and Atlas registries only. It does not inspect the user's filesystem, launch project scripts, query external services, install packages, change configuration, or grant permissions.
- An agent must build the environment inventory from real observations and must not invent facts to improve the plan.
- Existing integrations that are merely present but not smoke-tested are surfaced for review instead of being silently treated as verified.
- Capability mappings are explicit human/agent judgments; a label does not prove that the underlying tool satisfies every acceptance criterion.
- Candidate ranking is heuristic. The plan cites sources and compatibility metadata but does not independently verify upstream claims.
- The output always requires explicit approval before side effects. Re-check the exact upstream version, permissions, data flows, license, install path, and rollback immediately before any approved change.
- A zero-gap result is a valid outcome. If native/project capabilities already satisfy the task, the correct plan is `no-additions-needed`.

This preparation contract is optional. If the Python tooling is unavailable, an agent can follow [ATLAS.md](../ATLAS.md) and produce the same assessment manually.
