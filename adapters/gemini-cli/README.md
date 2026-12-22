# Gemini CLI adapter

> **Legacy transition:** Google states that Gemini CLI is being replaced by Antigravity. Keep this adapter for existing Enterprise Code Assist and paid API-key environments during the transition; new Google-agent integrations should use the [Antigravity adapter](../antigravity/README.md).

Official documentation:
- [GEMINI.md context files](https://geminicli.com/docs/cli/gemini-md/)
- [Memory files](https://geminicli.com/docs/tools/memory/)
- [Extensions](https://geminicli.com/docs/extensions/)
- [Skills](https://geminicli.com/docs/cli/skills/)
- [Subagents](https://geminicli.com/docs/core/subagents/)

## Project context

- Default context filename: `GEMINI.md`.
- Context is hierarchical: global, workspace/parent, and just-in-time directory files.
- `context.fileName` in settings can configure one or more names, including `AGENTS.md`.
- `@path/to/file` imports are supported.
- Memory files include shared project instructions, private per-project notes, and global user preferences; these scopes must not be conflated.

## Atlas role rendering

Generate a review-only local subagent definition from a portable role. Supply the tool names observed in the active Gemini CLI session and grant only the required tools:

```sh
python scripts/render_role.py \\
  --platform gemini-cli \\
  --role code-reviewer \\
  --available-tool read_file \\
  --available-tool grep_search \\
  --allow-tool read_file \\
  --allow-tool grep_search
```

The renderer emits `name`, `description`, `kind: local`, and a non-empty explicit `tools` list. It rejects wildcard grants and tools absent from the caller-supplied inventory. Omitting `tools` would inherit the parent tool set, so the renderer never omits it. It does not configure `mcpServers`, change Policy Engine rules, install, or activate the file. Output goes to stdout unless an explicit `--output` path is supplied; existing files are never overwritten.

## Integration notes

For a project already using `AGENTS.md`, either configure `context.fileName` to include it or keep a small `GEMINI.md` wrapper that imports it. Atlas uses the latter to load `ATLAS.md` and `AGENTS.md` from the default filename. Confirm actual loaded context with Gemini CLI's `/memory show`.

Extensions, MCP, skills, and memory are distinct mechanisms. Verify the exact CLI version and tool permissions before enabling them.
