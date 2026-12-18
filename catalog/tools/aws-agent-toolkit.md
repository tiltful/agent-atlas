# Agent Toolkit for AWS

> AWS-supported toolkit bundling an AWS MCP server configuration, curated Agent Skills, plugins, and guardrails for coding agents building and operating AWS workloads.

- **ID:** `aws-agent-toolkit`
- **Type:** integration
- **Category:** Cloud infrastructure / DevOps / MCP
- **Capabilities:** `cloud-infrastructure`, `workflow-automation`
- **Status:** researching
- **Upstream:** https://github.com/aws/agent-toolkit-for-aws
- **License:** Apache-2.0 (upstream repository badge; verify the exact plugin/artifact license)
- **Last checked:** 2026-12-18

## What it does

The AWS-supported toolkit packages an AWS MCP server configuration with curated skills and agent plugins. The `aws-core` plugin covers service selection, infrastructure as code, serverless, containers, databases, storage, observability, billing, SDK usage, and deployment. Additional plugins cover AWS agents, data analytics, and DevSecOps workflows.

The upstream project identifies this toolkit as the successor to the older AWS Labs MCP server, skills, and plugin collection. Prefer the current toolkit for new integrations.

## When to use it

Use when the project is deployed on AWS or the task explicitly requires AWS architecture, infrastructure, deployment, observability, or service operations.

## When not to use it

Do not install it for unrelated cloud providers or local-only projects. Do not enable broad AWS access simply to provide an agent with general coding context.

## Compatibility

- **Claude Code:** official marketplace plugins.
- **Codex:** official plugin marketplace.
- **Cursor:** team marketplace.
- **Devin:** plugin install.
- **Kiro:** AWS Core power and direct MCP setup.
- **Other MCP clients:** configure the AWS MCP server directly and install compatible skills separately.

See [official plugin documentation](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/plugins.html) for current client support.

## Requirements and installation

- Use the [official repository](https://github.com/aws/agent-toolkit-for-aws) and current [AWS CLI integration guide](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/aws-cli.html).
- The repository documents `aws configure agent-toolkit` for AWS CLI setup.
- Select only the plugin needed for the task; `aws-core` is broad and may expose many AWS workflows.

## Security and privacy

The toolkit exposes AWS service operations through MCP. Before enabling it:

- Use a dedicated least-privilege IAM identity or role.
- Inspect the actual MCP tools, their parameters, and approval behavior.
- Do not use administrator credentials by default.
- Scope access to the target account, region, and resources where possible.
- Review CloudTrail/CloudWatch visibility and any data transmitted to external services.
- Require explicit approval for deployment, destructive changes, IAM modifications, or production operations.

Atlas has not performed an independent security review of the toolkit or its plugins.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: no (upstream repository currently active).
- The toolkit is the recommended successor to the AWS Labs MCP collection.

## Evidence

- [Official repository](https://github.com/aws/agent-toolkit-for-aws)
- [AWS plugin documentation](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/plugins.html)
- [AWS Labs predecessor notice](https://github.com/awslabs/mcp)
