# ChatGPT adapter

ChatGPT's hosted subagent workflow is a runtime capability, not a repository-local custom-agent file format.

## Official documentation

- [ChatGPT agentic tools](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt)
- [ChatGPT Work and cloud browser](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)
- [Codex subagents documentation](https://developers.openai.com/codex/agent-configuration/subagents)

## What Atlas can represent

- ChatGPT may delegate work to hosted subagents when the account, selected model/intelligence level, and active surface support the feature.
- Delegated workers operate in the hosted ChatGPT environment and use tools available to the parent chat, subject to the permissions of those tools.
- This is not a persistent agent definition that Atlas can write into a project directory.
- The adapter registry describes the host capability; it does not spawn workers, grant tool access, or change account eligibility.

## Integration guidance

1. Confirm that the current account and selected ChatGPT experience expose subagent delegation.
2. Keep the task brief, expected outputs, and boundaries explicit when requesting delegation.
3. Treat connected apps and tools as separate permission boundaries; review write-capable actions before use.
4. Do not generate `AGENTS.md`, `.codex/agents/*.toml`, or another host's custom-agent file as a substitute for ChatGPT's hosted delegation.
5. If hosted delegation is unavailable, continue with the parent chat or use a separately supported coding-agent host.

## Limitations

- Availability is account-, model-, and surface-dependent.
- Atlas cannot determine the user's eligibility from repository metadata.
- Hosted delegation is not evidence of local filesystem access, Git worktree isolation, or an independently configurable OS sandbox.
