# Agent Atlas CLI

The optional CLI provides read-only catalog discovery and review-plan generation. It deliberately does not install third-party code or execute upstream commands. The primary portable workflow is documented in [ATLAS.md](../ATLAS.md).

## Requirements

- Python 3.10 or newer
- No runtime dependencies

## Commands

List entries:

    python scripts/atlas.py list
    python scripts/atlas.py list --type skill --status verified

Search by ID, name, summary, category, tag, or task capability ID:

    python scripts/atlas.py search "threat modeling"
    python scripts/atlas.py search "database-engineering"
    python scripts/atlas.py search "durable objects" --agent claude-code
    python scripts/atlas.py search "video" --type tool --json

Recommend candidates from a task description:

    python scripts/atlas.py recommend --agent claude-code --task "Postgres schema migration"
    python scripts/atlas.py recommend --agent claude-code --task "Нужны миграции базы данных PostgreSQL" --include-researching --allow-unknown-compatibility

Commands that take a platform ID or `--agent` accept stable platform IDs or product aliases (for example, `cursor` or `grok-build`). The recommendation command also maps ordinary English or Russian task language to aliases in [the capability vocabulary](../registry/capabilities.json), then combines those matches with keyword matches, catalog status, host compatibility, and security-review metadata. It returns matched capability IDs so the retrieval rationale is visible.

By default, recommendations exclude non-verified records and unknown compatibility. The opt-in flags include research leads or unknown compatibility in the results; they do not upgrade the record's status or prove suitability. The ranking is heuristic retrieval, not semantic reasoning, an endorsement, or a security assessment. The consuming agent must inspect the project, host, and current upstream sources.

Inspect a record:

    python scripts/atlas.py show cloudflare-agent-skills

Recommend a specialist team for a task (this does not spawn agents):

    python scripts/atlas.py teams --task "Research and implement a secure Postgres API"
    python scripts/atlas.py teams --task "Разобраться с производительностью интерфейса" --json
    python scripts/atlas.py teams --task "Custom workflow" --capability testing security-review

The command maps task language to the controlled capability vocabulary, ranks matching team patterns, and returns required/optional role briefs with phase dependencies. Its stable JSON contract is [agent-team-recommendation.schema.json](../schemas/agent-team-recommendation.schema.json). It is a transparent retrieval hint, not a planner or proof of host support. The executing agent must inspect the task and project, verify that the exact host surface supports subagents, and remove irrelevant optional roles. If subagent support is unavailable or unknown, execute the roles sequentially in the primary agent.

Inspect available host-specific custom-agent and subagent definition adapters:

    python scripts/atlas.py adapters
    python scripts/atlas.py adapters --platform claude-code --json

The output includes documented file locations, frontmatter fields, tool-permission defaults, delegation scope, limitations, and official evidence URLs. It does not generate or install files.

Inspect host platforms:

    python scripts/atlas.py platforms
    python scripts/atlas.py capabilities claude-code
    python scripts/atlas.py capabilities grok-build

Generate a review-only plan:

    python scripts/atlas.py plan --agent claude-code --allow-unverified --acknowledge-risk cloudflare-agent-skills

Plans are blocked by default when an entry is not verified, compatibility is unknown, or its security review is incomplete. Explicit flags acknowledge those conditions; they do not make an entry safe or verified.

## Plan format

A plan records:
- Target agent and selected catalog IDs
- Upstream source and installation documentation
- Declared compatibility level and evidence
- Security review state, notes, declared permissions, structured permission classes, and known data flows
- Warnings and an explicit approval requirement

The output is a review artifact, not a lockfile and not an installer. It does not pin upstream versions, copy skills, modify agent configuration, or run shell commands.

## Safety boundary

Do not treat a catalog entry as safe merely because it exists in the registry. Before installing anything:
1. Inspect the exact upstream version and license.
2. Review scripts, hooks, MCP tool schemas, permissions, network access, and credential handling.
3. Confirm compatibility with the exact agent product and version.
4. Approve the installation and resulting project changes.
5. Record the selected version and verify behavior after installation.

Future installer work must add version pinning, dependency/conflict resolution, reversible changes, provenance checks, and explicit approval before execution.


## Project-aware resolver

For a project-specific capability gap report, create an inventory from observed facts and run:

    python scripts/resolve.py resolve --inventory examples/project-inventory.example.json --output atlas-resolution.json

The report separates capabilities already covered by the host/project and installed entries from remaining gaps. Candidate rankings include an explicit score breakdown and cautions. The resolver is advisory; it does not install or execute anything. See the [resolver guide](resolver.md) for the inventory contract and scoring model.

After reviewing candidates, snapshot an explicit selection:

    python scripts/resolve.py lock --resolution atlas-resolution.json --select <entry-id> --output atlas.lock.json

This is a metadata-only lockfile. It records catalog and registry digests but does not guarantee an immutable upstream pin or authorize installation.

Generate a date-based stale-entry report:

    python scripts/resolve.py freshness --stale-after 90 --output freshness-report.json

The scheduled [catalog freshness workflow](../.github/workflows/freshness.yml) uploads the report weekly. Age-based checks flag records for human review; they do not fetch upstream sources or verify claim accuracy.
