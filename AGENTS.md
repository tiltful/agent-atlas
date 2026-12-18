# Instructions for AI agents working in this repository

## Mission

Maintain Agent Atlas as a source-backed, compatibility-aware catalog of capabilities for AI agents. Prefer accurate, verifiable information over a large but noisy list.

## Non-negotiable rules

1. Never invent a project, repository URL, feature, compatibility claim, version, license, install command, or maintenance status.
2. Every catalog entry must link to its canonical upstream source and include the date it was last checked.
3. Distinguish facts from interpretation. Cite documentation or source files for technical claims.
4. Do not equate "can be adapted" with "supported natively".
5. Do not recommend installing an item solely because it is popular.
6. Review installation scripts, permissions, network behavior, secrets access, telemetry, and data handling before assigning a positive security assessment.
7. Do not copy upstream skill files or documentation wholesale. Summarize, link, and respect licenses.
8. Keep human-readable catalog pages and machine-readable registry records consistent.
10. Run `python3 -m pip install -r requirements-dev.txt`, `python3 scripts/validate_registry.py (validates both catalog and platform registries)`, and `python3 -m unittest discover -s tests -v` after relevant changes; GitHub Actions runs these checks.
11. Profiles must reference existing registry IDs only.
12. Prefer a small task-specific profile over installing a large collection.
13. Mark uncertain or stale information explicitly; never silently upgrade a claim to verified.
14. Never execute upstream installers as part of catalog discovery. The current CLI is read-only and generates review plans only.
15. Follow `docs/security-model.md`; a registry listing or upstream security claim is not an independent review.

## Catalog workflow

1. Discover the canonical upstream project.
2. Confirm that it is relevant and not a duplicate.
3. Inspect its README, documentation, license, release/activity signals, and installation instructions.
4. Test or verify compatibility only where evidence is available.
5. Add a catalog entry using `catalog/_templates/entry.md`.
6. Add/update the corresponding registry record.
7. Record evidence, limitations, and the checked date.
8. For platform-native features, update `platforms/capabilities.json` and regenerate `docs/agent-capability-matrix.md` from it. Keep parallel execution and Git worktree isolation separate.\n9. Run validation before proposing a commit.

## Taxonomy

Use the categories and subcategories defined in `docs/taxonomy.md`. Avoid creating near-duplicate categories without updating the taxonomy.

## Writing style

- Use concise, technical English for repository content.
- Explain what a capability does, when it is useful, and when it is not.
- Include concrete limitations and prerequisites.
- Use canonical names and stable upstream URLs.
- Avoid marketing language and unsupported superlatives.

## Git conventions

Use gitmoji + Conventional Commits, for example:

- `✨ feat: add initial skill catalog`
- `♻️ refactor: normalize registry metadata`
- `📝 docs: clarify compatibility levels`
- `🔒 security: document installation risks`
