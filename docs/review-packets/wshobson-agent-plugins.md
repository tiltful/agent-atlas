# wshobson/agents — reviewer evidence packet

> **Status: AI-assisted supplemental source map, not an independent review.** This packet records selected source observations and questions for a second-person review. It does not establish that the project is safe or unsafe and must not be used to mark the catalog entry independently reviewed or verified.

## Review target and scope

- Upstream: [wshobson/agents](https://github.com/wshobson/agents)
- Pinned source revision: `ec7a90c03fcb6a453bf79e14de611b23d04c1c53`
- [Pinned source tree](https://github.com/wshobson/agents/tree/ec7a90c03fcb6a453bf79e14de611b23d04c1c53)
- Selected plugin: `plugins/review-agent-governance/` version `0.2.1`
- Capability source: `tools/adapters/capabilities.py`
- Harness documentation: `docs/harnesses.md`
- Selected policy: `plugins/review-agent-governance/policies/review-agent-governance.cedar`
- Hook scripts: `hooks/evaluate.sh`, `hooks/sign.sh`, and `hooks/hooks.json`

The catalog entry asks for cross-harness permission semantics, missing-policy defaults, approval bypasses, approval-log integrity and plugin license boundaries. This packet focuses on the governance plugin and the shared harness capability matrix. It does not audit all 2,000+ files or all plugins in the repository.

## Source observations to verify

### 1. Enforcement is not cross-harness by default

The selected plugin has Claude Code and Codex manifests. Its actual `hooks/hooks.json` declares Claude Code `PreToolUse` and `PostToolUse` command hooks. The Codex manifest exposes the plugin's skills directory but does not declare equivalent hook enforcement.

The shared capability matrix says Codex, Cursor and Copilot do not support lifecycle hooks in the adapter's model; OpenCode, Antigravity and Pi have hook/extension mechanisms, but this selected plugin does not include corresponding host-specific enforcement hooks or adapters. A manifest or skill being installable on a harness does not mean the Cedar policy is enforced there.

**Question for the independent reviewer:** Verify the installed behavior of each harness and each manifest version. Establish exactly which hosts execute the governance PreToolUse policy, which merely receive skills/agents/commands, and whether any external plugin or extension adds equivalent enforcement. Do not describe the plugin as cross-harness enforcement unless the policy is actually installed and invoked on that host.

### 2. Missing-policy default is fail-open

`evaluate.sh` first checks the approval flag. If the policy path is explicitly set but missing, it exits 2 and denies. However, if `REVIEW_GOVERNANCE_POLICY` is unset and the default `./review-governance.cedar` file is absent, it prints a warning and exits 0: every tool call is allowed.

The README's recommended setup copies the default policy into the project. The test script explicitly tests both cases: named-but-missing policy denies, while the unset default with no policy file allows and warns.

**Question for the independent reviewer:** Verify all installation paths, current working directory, environment-variable propagation and generated plugin layouts. Determine whether a fresh install can appear enabled while silently allowing all calls. Confirm whether the policy copy step is mandatory and whether the host exposes a visible, machine-enforced status when no policy is loaded. Treat the warning as insufficient protection against a misconfigured deployment.

### 3. Approval flag bypasses the entire policy, not only review actions

At the top of `evaluate.sh`, existence of `REVIEW_APPROVAL_FLAG` (default `./.review-approved`) causes an immediate exit 0 before the policy is read or evaluated. The hook does not inspect the file contents, owner, reason, timestamp, or intended action. The flag remains effective until removed.

The command documentation describes an approval window and tells the user to remove the flag after the action. The plugin README says the window bypasses review-surface rules while everything else continues through the policy. That description conflicts with the hook implementation: while the flag exists, **all tool calls matched by this hook skip the Cedar policy**, not just review-surface calls. The plugin's own test confirms that the approval flag short-circuits before the policy is read.

The flag has no enforced expiry. Any process or agent able to create the file in the project directory can activate the bypass; the hook does not cryptographically authenticate that a human created it.

**Question for the independent reviewer:** Resolve the documentation/implementation discrepancy. Test whether any host can create or preserve the flag without an actual human approval action, whether a stale flag survives session restarts or shared workspaces, and whether the bypass should be narrowed to the exact approved operation and expire automatically. Verify permissions and symlink behavior for the flag path.

### 4. Policy coverage is string matching, not command or API authorization

The default Cedar policy uses `context.input.command like ...` substring patterns for selected Bash commands and path patterns for Write/Edit tools. It targets GitHub CLI and GitLab CLI review operations, selected `gh api` writes, pushes to named protected branches, force/delete pushes, and writes to selected CI/CD paths.

The README explicitly lists known gaps, including shell aliases, `curl` direct API calls, bare `git push` (the upstream branch is not visible), Bash redirects into workflow files, case-sensitive path matching on case-insensitive filesystems, and some reworded command patterns. The default policy does not prove that every protected branch or every organization's CI path is covered. The policy author agent mentions Bitbucket and notification/webhook surfaces, but those are not automatically enforced by the checked-in default policy.

The policy ends with a permit for everything else. This is intentionally a focused review-surface policy, not a general deny-by-default tool firewall.

**Question for the independent reviewer:** Test all real write paths available in each host: direct GitHub/GitLab MCP tools, API clients, `curl`, aliases, scripts, alternate shell syntax, filesystem writes, CI/CD path variants, webhooks and other review platforms. Confirm which are intentionally out of scope. Do not treat string matching as a semantic authorization boundary.

### 5. Direct MCP tool calls may not be covered

The Cedar schema receives a tool name and a small input object with optional `command`, `file_path` and `url` fields. The default policy's concrete rules target the `Bash`, `Write` and `Edit` tool resources. It does not contain explicit rules for GitHub MCP tool names such as merge, review, issue-comment or repository-write tools. A client with a direct GitHub MCP integration may therefore use a different tool surface from the `gh` CLI commands that the policy matches.

**Question for the independent reviewer:** Verify the actual tool names and event payloads emitted by every supported MCP host. Test direct GitHub/GitLab MCP calls, including merge, review, comment, issue and CI file writes. Add explicit tool-name rules or document the boundary if these calls are not covered. A generic MCP action type does not imply that every MCP tool is denied.

### 6. Signed receipts do not prove the exact action or approval state

The PostToolUse hook calls `npx --yes protect-mcp@0.32.5 sign` and checks that a signed receipt exists. The script reads only the tool name from the hook payload; it does not pass the command, arguments, file path, output, or transcript to the signer.

The plugin README says receipts contain the tool name, `decision: allow`, and `policy_digest: none`. They do not record whether the approval flag was present, what human reason was given, or which exact command/input ran. Denied calls produce no receipt. `/list-pending` reads the current Claude Code session, so it is not a durable denial log. The approval JSON under `review-receipts/approvals/` is explicitly unsigned and can be edited after the fact.

The signing hook runs after the tool call. If signing or receipt persistence fails, the action has already run; a PostToolUse failure cannot roll it back.

**Question for the independent reviewer:** Verify receipt canonicalization, key generation/storage, append atomicity, chain verification, concurrency and crash behavior. Determine whether receipts can be correlated with the actual tool arguments and approval window, and whether denied attempts need a durable audit record. Treat the current signed receipt as limited evidence of a tool-name event, not proof of the specific authorized action or human approval.

### 7. External evaluator dependency and fail-closed behavior

Both hooks invoke the exact npm version `protect-mcp@0.32.5` through `npx`. The PreToolUse hook maps evaluator errors other than its documented allow/deny exit codes to exit 2, which Claude Code treats as blocking. The PostToolUse signer uses the same package after execution; a failure there reports missing signed receipt but cannot undo the tool call.

The repository does not include an npm lockfile or integrity digest for this runtime invocation. A fixed version string limits version drift but does not by itself establish artifact provenance or protect against registry/package compromise.

**Question for the independent reviewer:** Verify the exact npm artifact, integrity, provenance, dependency graph, cache behavior, network access and package execution semantics. Test evaluator timeout, oversized input, npm outage, malformed JSON, package failure and receipt-write failure. Confirm that PreToolUse failures deny and that PostToolUse failures are surfaced as audit failures without implying that the already-completed action was blocked.

### 8. Test coverage and licensing

The plugin test script has three parts: grep-based policy checks always run; Cedar CLI validation runs only when `cedar` is installed; hook integration tests run only when Node, npx and Python are present. The integration cases exercise a useful set of command rewrites and policy failure paths, but they do not prove semantic coverage of all command/API routes or cross-harness behavior.

Both plugin manifests declare MIT. The repository has a root LICENSE; this pass did not inspect every plugin's licensing or every external dependency's license.

**Question for the independent reviewer:** Run all tests with the Cedar CLI and actual supported host versions installed, and add adversarial tests for bypasses, direct MCP tools, stale approval flags, all-tool bypass, signed-receipt correlation and multi-harness enforcement. Verify that every plugin's manifest, source, vendored assets and dependencies are compatible with the intended license and distribution model.

## Reviewer checklist

- [ ] Verify which hosts actually execute the governance hooks; distinguish manifest/skill availability from enforcement.
- [ ] Confirm missing-policy behavior from clean installs and alternate working directories.
- [ ] Resolve the all-tool approval-flag bypass versus the README's narrower description.
- [ ] Test stale, agent-created, symlinked and shared-workspace approval flags; verify whether any TTL exists.
- [ ] Test direct GitHub/GitLab MCP tools and all non-CLI review/write surfaces.
- [ ] Test command aliases, `curl`, scripts, alternate shell syntax, bare pushes and CI path variants.
- [ ] Verify what signed receipts do and do not bind; verify denial and approval audit completeness.
- [ ] Verify npm package integrity/provenance and evaluator/signing failure modes.
- [ ] Run Cedar validation and hook integration tests on supported hosts; add missing adversarial cases.
- [ ] Check plugin-specific and transitive dependency license boundaries.
- [ ] Record findings against individual claims and evidence dimensions; preserve unknowns and inaccessible surfaces.

## Scope boundary

This is a static source-navigation aid based on selected files at the pinned repository revision. No Claude Code, Codex, Cursor, OpenCode, Antigravity, Copilot or Pi host was launched; no hook was installed in a real project; no Cedar evaluator, npm package, signing key, approval flag or receipt log was executed or verified in this pass. The checked-in test script was read, not run. No other plugin in the repository was comprehensively audited. This is not a vulnerability report, penetration test, independent review, or security certification.
