# AWS Agent Toolkit — reviewer evidence packet

> **Status: AI-assisted supplemental source map, not an independent review.** This packet records selected source observations and questions for a second-person review. It does not establish that the project is safe or unsafe and must not be used to mark the catalog entry independently reviewed or verified.

## Review target and scope

- Main repository: [aws/agent-toolkit-for-aws](https://github.com/aws/agent-toolkit-for-aws)
- Pinned source revision: `2811a318fb6df2d47f7c39f0126e1937d3ed64ec` (GitHub reports a valid commit signature)
- [Pinned source tree](https://github.com/aws/agent-toolkit-for-aws/tree/2811a318fb6df2d47f7c39f0126e1937d3ed64ec)
- AWS MCP proxy: [aws/mcp-proxy-for-aws](https://github.com/aws/mcp-proxy-for-aws)
- Pinned proxy source revision: `3f655f0f5421b35fd3c2f0959996170d10286587` (GitHub reports a valid commit signature; version `2.0.0`)
- Selected plugin surfaces: `plugins/aws-core/` v`1.4.0` and `plugins/aws-agents-for-devsecops/`
- Remote Ops Agent endpoint: `https://connect.aidevops.us-east-1.api.aws/mcp`

The main repository is large. This packet focuses on the AWS Core MCP configuration and secret-safety hooks, the AWS MCP proxy implementation, the DevSecOps remote Ops Agent setup, and selected Security Agent setup/scan/pentest instructions. It does not audit every AWS skill, all plugin manifests, the full AWS MCP server, or the remote AWS Ops/Security Agent implementations.

## Source observations to verify

### 1. AWS Core MCP proxy is write-enabled by default

The AWS Core `.mcp.json` launches `uvx` from the pinned Git commit `3f655f0...`, runs the unsuffixed `mcp-proxy-for-aws` entrypoint, and connects to `https://aws-mcp.us-east-1.api.aws/mcp`. It passes `--skip-auth` and an `INSTALL_SOURCE=agent-toolkit-core` metadata value. It does **not** pass `--read-only`.

The proxy's `--read-only` flag defaults to false. When enabled, its tool-filtering middleware removes tools based on upstream MCP `readOnlyHint` annotations (including unknown annotations); it is not enabled by this plugin configuration. Without it, write-capable upstream tools are forwarded, subject to the AWS service's actual IAM authorization and the upstream endpoint's own policy.

**Question for the independent reviewer:** Enumerate the live tool inventory returned by the endpoint and map each operation to the IAM action/resource permissions it needs. Verify that write tools are visible and callable under a normal configured profile. Confirm whether the plugin should explicitly choose read-only mode or document that it grants the agent all operations allowed by the caller's AWS credentials. Do not treat tool descriptions or `readOnlyHint` as IAM enforcement.

### 2. `--skip-auth` sends unsigned requests when credentials are absent

The proxy CLI help defines `--skip-auth` as “skip request signing when AWS credentials are unavailable instead of failing.” The request hook resolves credentials through the normal AWS credential chain; if no credentials resolve and `skip_auth` is true, it sends the HTTP request without SigV4 headers. If credentials are available, it signs normally. This flag does not disable signing when credentials exist, but it does remove the local fail-closed behavior when they do not.

The proxy validates remote endpoints as HTTPS and disables HTTP redirects in its client. The plugin's configured endpoint is HTTPS.

**Question for the independent reviewer:** Test the exact upstream behavior for unsigned requests, missing/expired credentials, profile errors and credential-process failures. Establish whether the remote endpoint rejects every unsigned operation and whether an unsigned request can reach any public or partially authenticated surface. Decide whether this plugin should omit `--skip-auth` so missing credentials fail locally.

### 3. The plugin pins source code but not the proxy's dependency closure

The plugin uses `uvx --from git+https://github.com/aws/mcp-proxy-for-aws@<sha>` and the unsuffixed `mcp-proxy-for-aws` package. At the pinned source, the root `pyproject.toml` declares ranged dependencies such as `fastmcp>=4.0.3,<5`, `httpx2>=2.13.1,<3.0`, `boto3>=1.41.0`, and `botocore[crt]>=1.41.0`.

The proxy README explicitly recommends `mcp-proxy-for-aws-cli` for CLI/`uvx` use because that separate wrapper freezes the full transitive dependency closure to exact versions derived from `uv.lock`. The AWS Core plugin does not use that wrapper; it invokes the unsuffixed library distribution as an executable from Git. The source commit is pinned, but the dependency resolution path is not equivalent to the wrapper's frozen closure.

**Question for the independent reviewer:** Reproduce the actual `uvx --from git+...` resolver behavior and inspect the resulting installed dependency graph. Confirm whether any remote `uv.lock` is honored by this invocation. Compare it with the version-pinned CLI wrapper and decide whether the plugin should use the wrapper or add an explicit lock/integrity mechanism. Review Python/uv version selection and transitive package provenance.

### 4. Proxy identity, profile switching and client metadata

The proxy uses the standard AWS credential provider chain and supports explicit profiles. If `AWS_MCP_PROXY_PROFILES` or multiple `--profile` values are configured, it exposes an `aws_profile` argument on selected auth-requiring tools and routes each call through a separate signed session. Profile names are restricted to the configured allowlist. The AWS Core manifest does not set a profile list, so the effective identity depends on the user's inherited AWS environment/configuration.

Unless `--disable-telemetry` is passed, the proxy includes MCP client name/version in the HTTP User-Agent. This is client metadata, not a separate telemetry upload in the inspected code. The plugin also adds `INSTALL_SOURCE=agent-toolkit-core` to MCP request metadata.

**Question for the independent reviewer:** Verify the actual credential chain, role assumption, `credential_process`, SSO refresh and profile-switch behavior. Confirm that the agent cannot select an unconfigured profile, that concurrent profile sessions remain isolated, and that logs redact credentials and custom headers. Document what client metadata is sent to the remote endpoint and whether it is covered by the service privacy policy.

### 5. Secret-safety hook is a narrow pattern-based guard

AWS Core provides a generic Agent Plugins `hooks.json` PreToolUse hook and a Claude Code-specific hook. The shared rule targets direct AWS Secrets Manager `GetSecretValue` and `BatchGetSecretValue` calls through selected AWS CLI forms, structured `use_aws`/MCP operations, SDK method/constructor patterns, and the local Secrets Manager Agent endpoint on port 2773. It does not claim to block every way an agent can access secrets.

Several coverage boundaries require testing:

- The direct `run_script` branch checks SDK-call patterns but does not apply the AWS CLI command pattern or local Secrets Manager Agent URL pattern.
- The Bash inline-code check looks for inline interpreter execution; a command such as `python script.py` does not expose the script body to that check.
- The guard targets Secrets Manager value retrieval. It does not claim to block other secret stores or all SSM Parameter Store SecureString decryption paths.
- The generic adapter returns no opinion (exit 0 with no output) on malformed JSON; the checked-in test explicitly asserts this.
- The Claude Code hook matcher covers Bash and selected AWS MCP tool-name patterns. Host coverage depends on which manifest and hook format a client actually consumes.

The test suite covers Bash, structured AWS calls, MCP profiles, a Kiro `run_script` SDK example and malformed input. It does not test the direct `run_script` AWS CLI case or script-file execution.

**Question for the independent reviewer:** Test every supported host's actual PreToolUse payload and matcher behavior. Add adversarial cases for `run_script` shell commands, script-file execution, direct HTTP/SDK access, aliases/wrappers, SSM SecureString, alternate AWS MCP tool names and malformed events. Verify whether failures/timeouts deny or allow in each host. Treat the hook as a narrow guardrail, not a substitute for IAM least privilege or secret redaction.

### 6. Hook manifest compatibility differs by host

The AWS Core generic `plugin.json` is accompanied by a root `hooks.json` using the Agent Plugins 1.1 schema. The Claude-specific manifest points to `com.anthropic.claude-code/hooks/hooks.json`. The Codex manifest also points its `hooks` field at that Claude Code-specific file, while the Cursor and Devin manifests do not declare a hook path. The Claude-specific hook has a 5-second timeout and separate matchers; the generic hook uses a portable adapter with no explicit timeout in the manifest.

**Question for the independent reviewer:** Install the exact plugin package in Claude Code, Codex, Cursor, Devin and any other advertised host. Confirm which hook file each host actually loads, whether the Claude-specific schema is accepted by Codex, whether the generic root hook is auto-discovered, and whether missing/invalid hook execution is fail-open. Do not infer cross-harness secret protection from shared skills or manifests alone.

### 7. Ops Agent remote endpoint and bearer-token setup

The DevSecOps plugin's default `.mcp.json` points to the remote HTTPS Ops Agent endpoint in `us-east-1` and uses `Authorization: Bearer ${OPS_AGENT_TOKEN}`. The setup skill supports Bearer or SigV4, asks the user to choose the auth path, verifies connectivity, and asks for confirmation before writing a new MCP config. Bearer tokens are described as scoped to a single AgentSpace; the setup guidance requires `agent:read` and `agent:operate` for the relevant tools.

The bearer verification command expands the token into a curl `-H "Authorization: Bearer ..."` argument. That places the expanded token in the curl process argument vector while the request runs, where same-user process inspection or diagnostic capture may expose it. The skill does not ask the user to paste the token into chat and writes an environment-variable reference into the MCP config rather than embedding the token.

The remote tool inventory includes chat/investigation, agent-space management, recommendation updates, release testing, code-change risk analysis and access-token create/list/revoke/rotate operations. The remote service's implementation and exact per-tool authorization are not present in this repository.

**Question for the independent reviewer:** Verify the remote service's token scopes and per-tool authorization, token lifetime/rotation/revocation, environment expansion for every host, and whether the curl verification can use a safer stdin/config-file method. Confirm that no token appears in process lists, command logs, transcripts or debug output. Review the remote service separately from this local plugin.

### 8. Security Agent setup changes IAM and S3 state

The `setup-security-agent` skill can create an AgentSpace, create or update an IAM role trust policy, write an inline IAM policy, create/reuse an S3 bucket, apply a public-access block, and apply a 30-day lifecycle rule. It has useful safeguards: it requires `--expected-bucket-owner` for bucket operations, treats a foreign-owned predictable bucket as fatal, applies public access block, and includes an `aws:SourceAccount` trust-policy condition.

However, if the derived bucket already exists and is owned by the caller, the workflow treats it as safe to reuse and then unconditionally applies a lifecycle rule with an empty prefix (`Prefix: ""`) and `Expiration: 30 days`. That rule applies to **all objects in the bucket**, not only Security Agent upload keys. The setup does not first establish that an existing bucket is dedicated or empty. It also reapplies the public-access block and writes/replaces the named inline role policy.

**Question for the independent reviewer:** Test setup against an existing non-empty bucket and an existing role with unrelated inline policies. Verify whether the 30-day rule can delete unrelated objects and whether existing IAM policy/trust configuration is overwritten. Consider requiring a dedicated empty bucket or scoping lifecycle expiration to the `security-scans/` prefix, and require explicit confirmation before modifying existing IAM/S3 resources.

### 9. Code scans upload workspace archives; the shown command does not implement .gitignore

The code-scan skill says to honor `.gitignore`, then creates `/tmp/source.zip` using `zip -r .` plus a fixed list of `-x` patterns. The shown command does not parse `.gitignore`; it excludes only the listed patterns. It does not explicitly exclude common secret-bearing files/directories such as `.env`, `.aws/`, `.npmrc`, `.terraform/`, local credentials, or nested build/cache directories. The archive is then uploaded to the derived S3 bucket under a stable workspace key, and the skill does not remove `/tmp/source.zip` after upload.

The scan flow says to ask before running a scan. The pentest skill separately requires explicit user authorization to test a live target and domain verification before starting.

**Question for the independent reviewer:** Verify archive contents with a workspace containing ignored files, secrets, nested dependency/cache directories, symlinks and untracked files. Confirm whether the zip command should use an ignore-aware file list and an explicit secret denylist. Verify local archive cleanup, S3 encryption/retention/access, overwrite behavior and the managed service's data handling. Preserve the positive pentest authorization and domain-verification gates.

## Reviewer checklist

- [ ] Verify AWS Core live tool inventory, IAM permissions and default write capability.
- [ ] Test `--skip-auth` with absent/expired credentials and confirm unsigned requests are rejected upstream.
- [ ] Compare the plugin's root-library install with the proxy's frozen `mcp-proxy-for-aws-cli` distribution.
- [ ] Trace AWS credential chain, profile switching, logging and client metadata.
- [ ] Test secret-safety hook coverage for Bash, MCP, `run_script`, script files, SSM and malformed events.
- [ ] Verify which hook schema each host actually loads and its failure/timeout behavior.
- [ ] Review Ops Agent bearer token scopes, process-argument exposure, host variable expansion and remote authorization.
- [ ] Test Security Agent setup against existing buckets/roles; inspect lifecycle and IAM overwrite effects.
- [ ] Test scan archive contents against `.gitignore`, secrets, symlinks and nested paths; verify cleanup and remote retention.
- [ ] Confirm pentest authorization and target-domain verification gates.
- [ ] Record findings against individual claims and evidence dimensions; preserve unknowns and inaccessible surfaces.

## Scope boundary

This is a static source-navigation aid based on the pinned main repository and proxy revisions above. No AWS credentials, profiles, IAM roles, S3 buckets, AgentSpaces, remote MCP endpoints, Ops Agent tokens, scans or pentests were used. No hook or proxy was executed, no tool inventory was fetched live, and no workspace archive was created or uploaded. The remote AWS MCP, Ops Agent and Security Agent implementations were not inspected. This is not a vulnerability report, penetration test, independent review, or security certification.
