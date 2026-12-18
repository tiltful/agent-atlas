# Claude Code adapter

Official documentation:
- [Memory and project instructions](https://code.claude.com/docs/en/memory)
- [The .claude directory](https://code.claude.com/docs/en/claude-directory)
- [Skills](https://code.claude.com/docs/en/skills)

## Project context

- Project instructions: `CLAUDE.md` or `.claude/CLAUDE.md`.
- Shared instructions: Claude Code can use repository `AGENTS.md` as project instructions instead of `CLAUDE.md`.
- Local, personal project instructions: `CLAUDE.local.md` (normally add to `.gitignore`).
- Scoped rules: `.claude/rules/*.md`; rules may be scoped to paths.
- Imports: `@path/to/file` in a `CLAUDE.md` file.
- Subagents: `.claude/agents/*.md`.
- Auto memory is a separate host-managed store; do not commit private memory as project instructions.

## Atlas integration

Atlas keeps `AGENTS.md` as the shared instruction source and `ATLAS.md` as the consumer entry point. No root `CLAUDE.md` is necessary because Claude Code documents `AGENTS.md` support. Add a Claude-only wrapper or rule only when a real Claude-specific requirement exists.

## Security

CLAUDE.md and auto memory are context, not enforced controls. Use host permissions and hooks for enforcement, and inspect hooks/scripts before enabling them.
