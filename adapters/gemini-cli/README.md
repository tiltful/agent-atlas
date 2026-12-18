# Gemini CLI adapter

Official documentation:
- [GEMINI.md context files](https://geminicli.com/docs/cli/gemini-md/)
- [Memory files](https://geminicli.com/docs/tools/memory/)
- [Extensions](https://geminicli.com/docs/extensions/)
- [Skills](https://geminicli.com/docs/cli/skills/)

## Project context

- Default context filename: `GEMINI.md`.
- Context is hierarchical: global, workspace/parent, and just-in-time directory files.
- `context.fileName` in settings can configure one or more names, including `AGENTS.md`.
- `@path/to/file` imports are supported.
- Memory files include shared project instructions, private per-project notes, and global user preferences; these scopes must not be conflated.

## Integration notes

For a project already using `AGENTS.md`, either configure `context.fileName` to include it or keep a small `GEMINI.md` wrapper that imports it. Atlas uses the latter to load `ATLAS.md` and `AGENTS.md` from the default filename. Confirm actual loaded context with Gemini CLI's `/memory show`.

Extensions, MCP, skills, and memory are distinct mechanisms. Verify the exact CLI version and tool permissions before enabling them.
