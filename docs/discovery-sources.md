# Federated capability discovery sources

Agent Atlas is not intended to mirror every skill, MCP server, plugin, agent, or asset in one repository. Its core job is to teach an agent **what to look for, where to search, how to verify the upstream, and when not to install anything**.

This index is a starting map, not an allow-list or endorsement. Discovery sources change; verify the current listing, publisher, package, version, license, permissions, and install route at the time of use.

## Source hierarchy

Use sources in this order where possible:

1. **The product's official documentation and official marketplace/registry.** Best for supported formats, native installation paths, compatibility, publisher identity, and current feature limitations.
2. **The upstream project's canonical repository and release artifacts.** Inspect the actual source, manifest, scripts, dependencies, license, release tags, and security policy.
3. **Specialized registries and package indexes.** Use them to discover and resolve versions, but do not confuse registry publication with quality or security review.
4. **Curated community lists, search engines, forums, and social discussions.** Useful for finding candidates and practical reports, never sufficient by themselves for installation decisions.

A candidate discovered in any directory still requires the same verification process in [the consumption protocol](agent-consumption-protocol.md). A registry or marketplace badge is not a security review.

## Agent skills and reusable instructions

| Source | What it helps discover | How to use it |
| --- | --- | --- |
| [AGENTS.md convention](https://agents.md/) | Shared project instruction-file convention for coding agents | Use as a portable naming/organization reference, but verify whether the active host reads it and how precedence works. A familiar filename is not a compatibility guarantee. |
| [Agent Skills specification](https://agentskills.io/specification) | Portable `SKILL.md` format and package structure | Use to validate format and required metadata. It is a specification, not a quality-controlled marketplace. |
| [skills.sh](https://skills.sh/) | Cross-agent skills indexed from public repositories, with activity and install signals | Treat rankings/install counts as discovery signals only. Follow each item to its canonical repository, inspect the exact skill folder, license, scripts, and target-host compatibility. |
| [GitHub search](https://github.com/search) | Skills, agents, hooks, rules, prompt files, MCP servers, templates, and domain-specific repositories | Search exact filenames such as `SKILL.md`, `AGENTS.md`, `CLAUDE.md`, plus task terms and the target host. Check the original owner and release history. |
| [GitHub Copilot customization guide](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) | Copilot instructions, prompt files, custom agents, skills, hooks, and MCP | Use for Copilot-native file paths and supported product surfaces; it is not a universal registry. |
| [Claude Code plugins](https://code.claude.com/docs/en/plugins) | Claude Code plugin marketplaces and packages containing skills, agents, hooks, MCP, and other components | Inspect marketplace source, plugin manifest, each component, and hook/MCP permissions. A Claude plugin may need an adapter for other hosts. |
| [Gemini CLI extension gallery](https://geminicli.com/extensions/browse/) | Gemini CLI extensions bundling prompts, MCP, commands, themes, hooks, subagents, and skills | Check extension source and the actual components bundled; verify current CLI version and permissions. |
| [OpenCode plugins](https://opencode.ai/docs/plugins/) | Published npm packages and local OpenCode plugins | Verify npm package identity, pinned version, plugin source, and code executed at load time. |
| [Everything Claude Code](https://github.com/affaan-m/everything-claude-code) | Community collection of Claude Code agents, skills, commands, rules, and hooks | Use as a curated discovery lead, not as the Atlas architecture or an automatically portable bundle. Resolve each item to its upstream and assess Claude-specific assumptions. |
| [Awesome Copilot](https://github.com/github/awesome-copilot) | Community-contributed Copilot instructions, agents, prompts, and skills | Treat contributions as leads; verify each file and its license independently. |

## MCP servers and external tools

| Source | What it helps discover | How to use it |
| --- | --- | --- |
| [Official MCP Registry](https://registry.modelcontextprotocol.io/) | Published MCP server metadata, package identifiers, transports, and remote endpoint declarations | Use for discovery and metadata resolution only. It does not certify server safety, scan server code, or necessarily verify control of remote URLs. Independently inspect the actual server. |
| [MCP documentation](https://modelcontextprotocol.io/docs) | Protocol concepts, transports, client/server behavior, and security guidance | Use to validate transport, authentication, authorization, tool schemas, and security boundaries. |
| [GitHub repositories and releases](https://github.com/search?q=MCP+server&type=repositories) | Canonical MCP server source and release artifacts | Prefer provider-maintained repositories and pin versions. Check whether a server is official, community-maintained, archived, or a fork. |
| [npm](https://www.npmjs.com/), [PyPI](https://pypi.org/), [crates.io](https://crates.io/), [Docker Hub](https://hub.docker.com/) | Packages and container images used by local tools and servers | These are artifact registries, not agent-capability marketplaces. Verify package ownership, provenance, dependencies, lifecycle scripts, image digests, and license. |

## Host-native extension ecosystems

| Host | Official discovery source | Typical components |
| --- | --- | --- |
| Claude Code | [Plugin documentation](https://code.claude.com/docs/en/plugins) and the in-product `/plugin` Discover view | Plugins, skills, agents, hooks, MCP servers |
| Gemini CLI | [Extension gallery](https://geminicli.com/extensions/browse/) | Extensions bundling prompts, MCP, commands, themes, hooks, subagents, skills |
| OpenCode | [Plugin documentation](https://opencode.ai/docs/plugins/) | npm and local plugins, tools, event handlers |
| Cline | [Cline customization and SDK docs](https://docs.cline.bot/) | Skills, rules, MCP servers, SDK plugins, tools, hooks, subagents (surface-dependent) |
| Aider | [Conventions](https://aider.chat/docs/usage/conventions.html) and [configuration](https://aider.chat/docs/config/aider_conf.html) | Explicitly loaded read-only context files and CLI configuration; no general extension marketplace is established here. |
| Goose | [Goose context engineering and extensions](https://goose-docs.ai/docs/guides/context-engineering/) | Skills, custom agents, plugins, MCP extensions, hooks, recipes, memory |
| GitHub Copilot | [Customization guide](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) | Instructions, prompts, custom agents, skills, hooks, MCP |
| Grok Build | [Build documentation](https://docs.grok.com/build/overview) | Rules, skills, plugins, MCP servers, subagents, hooks, Agent SDK components |
| VS Code | [Visual Studio Marketplace](https://marketplace.visualstudio.com/) | IDE extensions; review extension permissions, publisher, and update channel |
| JetBrains IDEs | [JetBrains Marketplace](https://plugins.jetbrains.com/) | IDE plugins; check compatibility with the exact IDE and version |

## Game development, 3D, and digital content creation

These sources are especially useful when the task involves a game engine, DCC application, editor plugin, asset import/export, rendering, animation, or game-ready assets.

| Source | What it lists | Important distinction |
| --- | --- | --- |
| [Blender Extensions](https://extensions.blender.org/) | Blender add-ons, assets, and themes | Add-ons can execute Python in Blender. Inspect the publisher, source, permissions, Blender version, and license. |
| [Godot Asset Library](https://godotengine.org/asset-library/asset) | Godot add-ons, scripts, tools, templates, and assets | Listings may target different Godot versions and licenses. Check source repository and project compatibility. |
| [Unity Asset Store](https://assetstore.unity.com/) | Unity assets, tools, templates, VFX, audio, SDKs, and plugins | Distinguish content assets from executable editor/runtime plugins; verify Unity version and Asset Store license terms. |
| [Fab](https://www.fab.com/) | Unreal, Unity, UEFN, MetaHuman, and 3D content | Primarily a content marketplace, not an AI-agent capability registry. Review content license and engine-specific import requirements. |
| [Roblox Creator Store](https://create.roblox.com/store) | Models, 3D assets, plugins, audio, and other creator resources | Some models include scripts. Inspect scripts and creator permissions before importing into a place. |
| [Unreal Engine documentation](https://dev.epicgames.com/documentation/en-us/unreal-engine) | Official engine APIs, plugins, tools, and workflows | Use as the compatibility source of truth; marketplace presence does not establish support for the project's engine version. |
| [Unreal MCP documentation](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor) | Epic's first-party MCP server, editor toolsets, and Unreal Assistant integration | The UE 5.9 documentation marks the feature Experimental. The embedded server has no authentication; verify toolset access modes, local exposure, and the exact engine version before connecting an agent. |
| [Godot documentation](https://docs.godotengine.org/) | Official engine APIs, editor scripting, and version-specific behavior | Use the docs matching the installed engine version. |
| [Unity documentation](https://docs.unity.com/) | Official Unity APIs, editor, packages, and workflows | Verify editor/package versions and platform restrictions. |
| [Roblox Creator documentation](https://create.roblox.com/docs) | Luau, Studio APIs, creator workflows, and platform rules | Verify API behavior and current creator policies against official docs. |

**Important:** an asset store listing is not automatically an agent capability. Catalog a game asset, plugin, skill, MCP server, or editor integration according to what it actually is. Do not label a model/texture pack as a skill simply because an agent can download it.

## Search patterns that work across ecosystems

Use the task outcome, host, project stack, and exact artifact type together. Examples:

- `"SKILL.md" Blender rigging export Godot`
- `site:github.com "SKILL.md" Unreal Engine gameplay`
- `site:registry.modelcontextprotocol.io blender`
- `Godot 4.7 editor plugin asset import export`
- `Unity 6.3 MCP server editor automation`
- `Claude Code plugin marketplace game development`
- `GEMINI.md project rules nested directories`
- `AGENTS.md monorepo Rust package instructions`

Search for both the capability and the integration form. A task may be solved by an engine CLI, editor API, plugin, skill, MCP server, or a small project-local script; do not assume it needs a new agent extension.

## Minimum verification before recommending a result

For every serious candidate:

1. Resolve the canonical upstream project and publisher; distinguish official, community, fork, and mirror.
2. Inspect the exact package/skill/plugin folder, release/tag/commit, manifest, scripts, dependencies, and license.
3. Confirm the target host, exact surface, runtime, engine/editor version, and installation scope.
4. Identify filesystem, process, network, browser, desktop, credential, and account permissions.
5. Record known data flows, telemetry, retention, and external services; missing evidence is unknown.
6. Check maintenance, open issues, release cadence, known incompatibilities, and removal steps.
7. Compare with native capabilities and already installed tools; avoid duplicate integrations.
8. Present the smallest viable set with explicit uncertainty and rollback; obtain approval before side effects.

Keep this source map small and maintained. Add a new source only when it unlocks a meaningful discovery ecosystem or a distinct class of capabilities; do not turn Atlas into a directory of every marketplace on the internet.
