# ChatGPT

> General-purpose AI assistant platform with agentic Work tasks, Projects, connected apps, custom MCP integrations, and an Apps SDK.

- **ID:** `chatgpt`
- **Type:** agent
- **Category:** Agent platforms / General-purpose assistants
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://chatgpt.com
- **License:** Proprietary product
- **Last checked:** 2026-12-18

## Product surfaces

- Web and mobile ChatGPT.
- Desktop app for Windows and macOS.
- Work tasks with a cloud browser on web/mobile and local file/desktop-app access on desktop when granted.
- Plugins / Apps directory and connected apps.
- Apps SDK for developers (preview).
- Codex is a separate desktop view and is documented as its own platform in Atlas.

## Native capabilities

| Capability | Current behavior |
| --- | --- |
| Projects and context | Projects group chats, files, and instructions; connected app sources can be used as context subject to permissions. |
| Work | Multi-step research, analysis, document creation, and supported web tasks in the same conversation. |
| Cloud browser | Remote browser with separate cookies and signed-in sessions; supported paid plans and workspace policies apply. |
| Apps / Plugins | First-party and third-party apps, app templates, and connected services; availability varies by plan and surface. |
| Custom MCP | Custom MCP servers can expose tools and interactive app UIs. Business admins/owners and Enterprise/Edu roles control testing and publishing. |
| Skills | Skills are available through Plugins for Enterprise and Edu users; do not assume availability on every plan. |
| Apps SDK | Open-source preview for building ChatGPT apps using MCP plus a UI and developer-owned backend. |

## Important limitations

- Feature availability is plan-, region-, surface-, and workspace-dependent.
- Custom MCP servers may expose write/modify actions. Review tool schemas and permissions before publishing or using them.
- Cloud browser sessions are separate from the user's local browser profile.
- Desktop Work may access local files and desktop apps only with permission; task context may still be stored in the cloud.
- Work's agentic task execution is not evidence of a general subagent API, user-configurable parallel worker system, or Git worktree isolation.

## Permission classes

`network-egress`, `account-read`, `account-write`, `browser-control`, `desktop-control`, `filesystem-read`, `filesystem-write`, `external-data-transfer`, `background-execution`

## Data flows

| Direction | Data | Recipient / purpose |
| --- | --- | --- |
| Outbound | Prompts, project context, selected files, and task instructions | OpenAI services for model inference and Work execution |
| Outbound | Tool arguments and authorized records/actions | Connected app providers or custom MCP endpoints |
| Inbound | Website content, app/MCP results, and downloaded files | Conversation and agent context; treat as untrusted input |

## Security notes

**Security review: not independently reviewed by Atlas.**

Check the plan and workspace policy before assuming a feature is available. Review every connected app/MCP server's identity, tools, data access, and write permissions. Admin publishing controls do not make a third-party server trustworthy. Website content, app results, and MCP outputs are untrusted data and may contain prompt-injection attempts.

## Evidence

- [ChatGPT and Work](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt)
- [Agentic tools in ChatGPT](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt)
- [Cloud browser](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)
- [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- [Custom MCP servers](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)
- [Apps SDK](https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk)
- [ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
