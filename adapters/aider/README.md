# Aider adapter

Official documentation:
- [Coding conventions](https://aider.chat/docs/usage/conventions.html)
- [Configuration file](https://aider.chat/docs/config/aider_conf.html)
- [Options reference](https://aider.chat/docs/config/options.html)
- [In-chat commands](https://aider.chat/docs/usage/commands.html)

## Project context

- Aider does not assume that `AGENTS.md` or `CLAUDE.md` is automatically loaded as project context.
- Use `CONVENTIONS.md` or another project instruction file and add it as read-only context with `--read`, `/read`, or `read:` in `.aider.conf.yml`.
- Aider supports multiple read-only files in the config, so a repository can load shared instructions and a portable workflow explicitly.
- Built-in slash commands are not the same as user-defined skills or project commands.

## Atlas integration

The repository's `.aider.conf.yml` loads `AGENTS.md` and `ATLAS.md` as read-only context. This is explicit configuration, not native automatic AGENTS.md discovery.

## Safety

Read-only context files are not enforcement controls. Aider can edit repository files and run shell commands when asked; review command execution and diffs before accepting changes. Atlas has not established a native OS sandbox or granular permission system from the reviewed official docs.
