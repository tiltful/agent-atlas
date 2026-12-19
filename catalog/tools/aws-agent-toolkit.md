# Agent Toolkit for AWS

> AWS-supported toolkit combining an AWS MCP server configuration, curated Agent Skills, plugins and guardrails for coding agents building and operating AWS workloads.

- **ID:** `aws-agent-toolkit`
- **Type:** integration
- **Category:** cloud-infrastructure / devops / mcp / agent-platforms
- **Capabilities:** `cloud-infrastructure`, `workflow-automation`
- **Status:** researching
- **Upstream:** https://github.com/aws/agent-toolkit-for-aws
- **Reviewed revision:** [`2811a318fb6d`](https://github.com/aws/agent-toolkit-for-aws/commit/2811a318fb6df2d47f7c39f0126e1937d3ed64ec)
- **License:** Apache-2.0
- **Last checked:** 2026-12-19

## What it provides

The repository lists six plugins, a separate Agent Skills collection, project-level AWS rules and the managed AWS MCP Server. The AWS Core plugin covers service selection, infrastructure as code, serverless, containers, databases, storage, observability, billing, SDKs and deployment. Other plugins cover AWS agents, analytics, DevSecOps, security lifecycle workflows and startup architecture.

The managed MCP server separates several surfaces:

- Documentation search and skill discovery/retrieval, which the README says do not require AWS account credentials.
- Authenticated `call_aws` access to 300+ AWS services, bounded by the IAM identity and AWS-side authorization.
- Sandboxed Python execution for multi-step operations.

The repository describes the toolkit as the successor to the earlier AWS Labs MCP servers, skills and plugins.

## Compatibility and installation

The README documents plugin paths for Claude Code, Codex, Cursor and Devin; aws-core is also available as a Kiro power. Other MCP clients can configure the AWS MCP server directly and install skills separately. These are documented paths, not runtime compatibility tests.

Typical routes include:

- AWS CLI: `aws configure agent-toolkit`.
- Claude Code: official marketplace plugins such as `aws-core` and `aws-agents`.
- Codex: `codex plugin marketplace add aws/agent-toolkit-for-aws`.
- Cursor: import the repository as a team marketplace.
- Devin: install a plugin from the repository.
- Kiro: install the aws-core power or configure the MCP server directly.
- Other agents: configure the managed MCP server and install skills with `npx skills add aws/agent-toolkit-for-aws/skills`.

The aws-core plugin uses `uvx` with a pinned full Git commit of `mcp-proxy-for-aws`. The README lists `uv` and configured AWS credentials as prerequisites for authenticated API calls and script execution.

## Security and privacy

**Concerns found — scoped static review.**

- The AWS MCP server exposes broad account operations across 300+ services. The effective authority comes from the IAM identity and server-side controls; do not treat skills or prompts as permission boundaries.
- AWS Core's proxy configuration uses local AWS credentials for SigV4 requests. Its `--skip-auth` flag means the proxy may skip signing when credentials are unavailable; it does not grant authenticated AWS API permissions.
- The server also offers sandboxed Python execution. Treat generated scripts and tool output as untrusted until reviewed.
- The Secrets Manager skill explicitly describes its `asm-exec` pattern as best-effort, not a security boundary. The PreToolUse hook blocks selected direct secret-fetch patterns, but this is defense-in-depth and is not evidence that every route or every host is covered.
- The DevSecOps plugin connects to a remote MCP endpoint using a Bearer token. Its tools include investigations, AgentSpace/access-token management, release testing, code-change risk analysis and security/penetration-testing workflows.
- The DevSecOps README explicitly warns against automatically executing commands or code returned by Ops Agent responses and requires user approval before acting on them.
- Setup workflows may create or modify remote AgentSpace, role and bucket resources. Review each setup plan and IAM policy before approving it.

The review covers selected aws-core and DevSecOps surfaces only. It does not audit every plugin, the external AWS MCP server implementation, real-account IAM policies, external service retention or all dependencies. No AWS account operation, secret retrieval, plugin installation or live MCP call was performed.

## Maintenance

- The pinned main commit adds the `aws-systems-manager` skill.
- Sampled plugin versions: aws-core `1.4.0`; aws-agents-for-devsecops `2.1.0`.
- The repository does not expose a single toolkit-wide version in the reviewed README; versions are plugin-specific.
- The archived state was not rechecked during this review.

## Evidence

- [Pinned upstream commit](https://github.com/aws/agent-toolkit-for-aws/commit/2811a318fb6df2d47f7c39f0126e1937d3ed64ec)
- [README](https://github.com/aws/agent-toolkit-for-aws/blob/2811a318fb6df2d47f7c39f0126e1937d3ed64ec/README.md)
- [Root license](https://github.com/aws/agent-toolkit-for-aws/blob/2811a318fb6df2d47f7c39f0126e1937d3ed64ec/LICENSE)
- [AWS agent rules](https://github.com/aws/agent-toolkit-for-aws/blob/2811a318fb6df2d47f7c39f0126e1937d3ed64ec/rules/aws-agent-rules.md)
- [AWS Core MCP config](https://github.com/aws/agent-toolkit-for-aws/blob/2811a318fb6df2d47f7c39f0126e1937d3ed64ec/plugins/aws-core/.mcp.json)
- [AWS Core plugin manifests](https://github.com/aws/agent-toolkit-for-aws/tree/2811a318fb6df2d47f7c39f0126e1937d3ed64ec/plugins/aws-core)
- [Secret-safety hook](https://github.com/aws/agent-toolkit-for-aws/blob/2811a318fb6df2d47f7c39f0126e1937d3ed64ec/plugins/aws-core/com.anthropic.claude-code/hooks/secret-safety.py)
- [Secrets Manager skill](https://github.com/aws/agent-toolkit-for-aws/blob/2811a318fb6df2d47f7c39f0126e1937d3ed64ec/plugins/aws-core/skills/aws-secrets-manager/SKILL.md)
- [DevSecOps plugin README](https://github.com/aws/agent-toolkit-for-aws/blob/2811a318fb6df2d47f7c39f0126e1937d3ed64ec/plugins/aws-agents-for-devsecops/README.md)
- [DevSecOps MCP config](https://github.com/aws/agent-toolkit-for-aws/blob/2811a318fb6df2d47f7c39f0126e1937d3ed64ec/plugins/aws-agents-for-devsecops/.mcp.json)
- [MCP Proxy for AWS README](https://github.com/aws/mcp-proxy-for-aws/blob/3f655f0f5421b35fd3c2f0959996170d10286587/README.md)
