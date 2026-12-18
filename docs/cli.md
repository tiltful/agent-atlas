# Agent Atlas CLI

The current CLI provides read-only catalog discovery and review-plan generation. It deliberately does not install third-party code or execute upstream commands.

## Requirements

- Python 3.10 or newer
- No runtime dependencies

## Commands

List all entries:

```bash
python scripts/atlas.py list
python scripts/atlas.py list --type skill --status verified
```

Search by ID, name, summary, category, or tag:

```bash
python scripts/atlas.py search "threat modeling"
python scripts/atlas.py search "durable objects" --agent claude-code
python scripts/atlas.py search "video" --type tool --json
```

Inspect a record:

```bash
python scripts/atlas.py show cloudflare-agent-skills
```

Generate a review-only plan:

```bash
python scripts/atlas.py plan \
  --agent claude-code \
  --allow-unverified \
  --acknowledge-risk \
  --output .agent-atlas-plan.json \
  cloudflare-agent-skills humanizer
```

Plans are blocked by default when an entry is not verified, compatibility is unknown, or its security review is incomplete. Explicit flags acknowledge those conditions; they do not make an entry safe or verified.

## Plan format

A plan records:
- Target agent and selected catalog IDs
- Upstream source and installation documentation
- Declared compatibility level and evidence
- Security review state, notes, and declared permissions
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
