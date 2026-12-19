# ChatGPT

> General-purpose AI assistant platform with unified Chat and Work experiences, Projects, connected apps, custom MCP integrations, and an Apps SDK.

- **ID:** `chatgpt`
- **Type:** agent
- **Category:** Agent platforms / General-purpose assistants
- **Capabilities:** `agent-platform`
- **Status:** researching
- **Upstream:** https://chatgpt.com
- **License:** Proprietary hosted product; the Apps SDK is a separate open-source developer toolkit
- **Last checked:** 2026-12-19

## Product surfaces

- ChatGPT on web and mobile, plus desktop apps.
- Chat and Work are being unified in the main ChatGPT experience. Availability is rolling out by plan; eligible Enterprise workspaces can opt into a beta and control access by role.
- Codex remains a separate experience/view in the ChatGPT desktop app; do not conflate ChatGPT Work with Codex or the OpenAI API.
- Work tasks run in the cloud on web and mobile. On desktop, Work may use local files and desktop apps when the user grants permission and workspace policy allows it.
- The Plugin Directory packages skills, apps, and app templates for supported ChatGPT surfaces, including Work and Codex. Availability varies by plan, region, account, surface, and workspace settings.
- Skills began as a beta for Enterprise and Edu workspaces with administrator-managed access. Later plugin and app surfaces can expose skills; do not assume one universal plan entitlement.
- Custom MCP server connections and full MCP support are documented for Business and Enterprise/Edu workspaces on ChatGPT web. Creation, testing, publishing, and access are controlled by workspace roles and policies.
- Apps SDK is an open-source preview for developers building ChatGPT apps with MCP-backed tools and an interactive UI.

## Native capabilities

| Capability | Current behavior |
| --- | --- |
| Projects and context | Projects group chats, files, project instructions, and supported app sources. Project context can inform future chats. Shared projects use project-only memory and expose shared chats/files/instructions according to member permissions. |
| Work | Agentic multi-step research, analysis, cloud file creation/editing, and supported web tasks in the same conversation. Available tools depend on plan, workspace permissions, and project settings. |
| Cloud browser | Remote browser on a separate computer with its own cookies and signed-in sessions. It can access supported public and signed-in websites, pause for input/sign-in/confirmation, and continue a task in the background. |
| Connected apps / Plugins | First-party and third-party integrations can retrieve data and, where their tools allow, perform write/modify actions. App availability and action controls are scoped by plan, region, account, provider authorization, and workspace policy. |
| Custom MCP | Custom MCP servers expose tools to ChatGPT; MCP apps can add an interactive UI. Business and Enterprise/Edu workspace admins control creation/publishing and may restrict available tools and users. |
| Skills | Reusable workflow instructions. Enterprise/Edu Skills began in beta with admin controls; plugins can package skills alongside apps and templates on supported surfaces. |
| Apps SDK | Open-source preview for building app logic and UI on top of MCP. The SDK is separate from the proprietary hosted ChatGPT service. |

## Important limitations

- Feature availability is plan-, region-, account-, surface-, rollout-, and workspace-dependent. A feature documented for one surface must not be generalized to all ChatGPT clients.
- Chat and Work availability is rolling out: Pro and eligible self-serve Business workspaces are documented; Plus rollout and Enterprise beta access are subject to account/workspace eligibility.
- Cloud browser access is limited to supported paid plans and eligible regions; Free and Go do not include it. Websites can block automated browser access, and some tasks require user input or a final user-completed step.
- Cloud browser sessions are separate from the user's local browser profile. Sign-ins must be performed separately; saved cloud-browser sessions may persist until expiry or manual clearing.
- Website access permission is separate from approval for consequential actions. ChatGPT is designed to request confirmation before important actions, but stopping a task does not undo actions already completed.
- Custom MCP servers and connected apps may expose write/modify actions. Confirmation is context-dependent, not a substitute for reviewing tool schemas, scopes, server identity, provider authorization, and workspace controls.
- Desktop Work may access local files and desktop apps only with user permission; workspace settings can further restrict local-file access.
- Apps SDK is a preview and its developer guidelines and submission requirements may change. The SDK's open-source status does not make the hosted ChatGPT service open source.
- Work's agentic task execution is not evidence of a general subagent API, user-configurable parallel worker system, or Git worktree isolation; those capabilities were not established by this documentation review.

## Permission classes

`network-egress`, `account-read`, `account-write`, `browser-control`, `desktop-control`, `filesystem-read`, `filesystem-write`, `external-data-transfer`, `background-execution`

These are feature-dependent permission classes, not a claim that every ChatGPT session receives all permissions.

## Data flows

| Direction | Data | Recipient / purpose |
| --- | --- | --- |
| Outbound | Prompts, project context, selected files, and task instructions | OpenAI services for model inference and Work execution |
| Outbound | Tool arguments, selected records, and authorized read/write actions | Connected app providers or custom MCP server endpoints |
| Outbound | Credentials entered through the cloud browser's secure sign-in form | Remote browser session for website authentication; official documentation says credentials entered there are not visible to the model |
| Local | User-selected local files and desktop-app context, when permission is granted | ChatGPT desktop app / Work for user-authorized local task execution |
| Inbound | Website content, app/MCP results, and downloaded files | Conversation and agent context; treat retrieved content as untrusted input |

## Security notes

**Security review: concerns found in a documentation-only review; not a formal security audit.**

Work and the cloud browser can act on websites and, where enabled, connected apps can expose account read/write operations. The cloud browser has a separate remote session and persistent cookies; site-access permission does not replace confirmation for consequential actions. Custom MCP tool permissions and write actions depend on the server schema and workspace controls, and confirmation prompts are context-dependent. Desktop local-file and app access requires user permission and may be restricted by workspace policy. Treat website content, app results, and MCP outputs as untrusted input and review prompt-injection risks.

No ChatGPT account, connected app, custom MCP server, local project, or live Work task was configured or exercised during this review. No source-code audit or penetration test was performed.

## Evidence

- [ChatGPT product](https://chatgpt.com/)
- [Bringing Chat and Work together](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt)
- [Agentic tools in ChatGPT](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt)
- [Cloud browser](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)
- [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- [Custom MCP servers](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)
- [Apps SDK](https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk)
- [ChatGPT Enterprise and Edu release notes](https://help.openai.com/en/articles/10128477-chatgpt-enterprise-and-edu-release-notes)
- [Terms of Use (outside the EEA, UK, and Switzerland)](https://openai.com/policies/row-terms-of-use/)
- [Europe Terms of Use](https://openai.com/policies/terms-of-use/)
- [Business Terms](https://openai.com/policies/business-terms/)
