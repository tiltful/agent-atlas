# Google Antigravity adapter

Official documentation:
- [Custom subagents](https://antigravity.google/docs/subagents/)
- [Workspace trust](https://antigravity.google/docs/workspace-trust/)
- [Permissions and unattended runs](https://antigravity.google/docs/learn/permissions-and-unattended-runs/)

## Native definition format

Antigravity custom subagents use Markdown with YAML frontmatter.

- Project location: .agents/agents/<name>.md
- User location: ~/.gemini/config/agents/<name>.md
- The tools field is an explicit list of tool names.
- The renderer sets excludeDefaultComponents: false so the host's standard system prompt and auto-provisioned send_message tool remain available.
- The explicit tools list still limits task tools to the names approved for the role. Do not switch excludeDefaultComponents to true unless you intend to remove the standard prompt and send_message as well.
- mainAgent: false and subagent: true mark the definition as a child agent.
- commandExecutionPolicy: sandbox keeps shell execution under the host's sandbox policy.

## Atlas rendering

The renderer requires an exact observed inventory for all task tools. The host-provided send_message remains available because default components are preserved. It refuses wildcard names, duplicate tools, and unobserved task tools.

~~~sh
python scripts/render_role.py \
  --platform antigravity \
  --role code-reviewer \
  --host-version '<exact-installed-version>' \
  --host-surface 'Antigravity CLI' \
  --confirm-version-review \
  --available-tool read_file \
  --allow-tool read_file \
  --allow-tool send_message \
  --output .agents/agents/code-reviewer.md
~~~

The renderer writes a reviewable Markdown definition. It does not install or activate it. Existing output files are never overwritten. Inspect the generated diff before use.

## Security and compatibility boundaries

- A misspelled or unmapped tool name can cause a subagent to hang. Verify tool names against the actual host session.
- The explicit tool list is not an OS sandbox or IAM policy. The child inherits parent workspace trust, permission settings, approval rules, and sandbox behavior.
- The renderer sets commandExecutionPolicy: sandbox, but this does not create an independent sandbox. Do not grant run_command unless the task needs it and the parent sandbox/approval policy is appropriate.
- Project-level custom agents are blocked until the workspace is trusted.
- The renderer does not add MCP servers, credentials, hooks, skills, plugin permissions, or other executable customizations. Parent MCP/customization inheritance is not disabled by this workspace-file contract; verify it on the target host before assuming isolation.
- This is documentation-format validation only. No Antigravity runtime was launched, so discovery and execution still require a harmless host smoke test.

## Manual review

The adapter registry intentionally requires manual version review. Confirm the exact installed version and product surface against the official documentation before rendering. Antigravity surfaces differ: MCP Apps and sidecars are App-only, and local-only plugins do not automatically carry into Remote Agents.
