# tech-leads-agent-skills — reviewer evidence packet

> **Status: AI-assisted supplemental source map, not an independent review.** This packet records observations from one pinned source revision to help a second reviewer. It is not a security audit, does not prove exploitability, and does not qualify the catalog entry as independently reviewed or verified.

## Review target

- Upstream: [tech-leads-club/agent-skills](https://github.com/tech-leads-club/agent-skills)
- First-pass pinned revision: `790fa0e270b08398d381de1d759c1883d7daf810`
- Pinned tree: https://github.com/tech-leads-club/agent-skills/tree/790fa0e270b08398d381de1d759c1883d7daf810
- Scope: MCP skill staging, CLI installation, integrity verification, scanner execution, and GitHub Actions trust boundaries.

The pinned revision is the first-pass evidence revision, not a claim about current upstream HEAD or the currently published package. Check later releases and security-relevant changes before drawing conclusions.

## Source observations and questions

### 1. MCP staging validates relative paths, but filesystem containment is lexical

Relevant sources:
- [prepare-tool.ts](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/mcp/src/tools/prepare-tool.ts)
- [core/staging.ts](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/mcp/src/tools/core/staging.ts)
- [staging.ts](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/mcp/src/staging.ts)
- [staging tests](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/mcp/src/__tests__/staging.test.ts)

The prepare tool checks that requested paths are listed in the catalog and rejects absolute paths, drive prefixes, backslashes, NUL, empty segments, dot segments, and parent traversal. `stageSkillFiles` then resolves each destination and checks that its resolved string remains under the revision directory. Files are written with mode `0600`; tests cover traversal rejection, binary preservation, idempotency, and non-executable mode.

**Unresolved boundary:** the containment check is lexical. The write path uses recursive `mkdir` and `writeFile`, which follow existing filesystem symlinks. The inspected tests do not appear to exercise a pre-planted symlink inside the staging tree pointing outside it. A local process able to modify the user's staging cache may therefore be able to redirect a later write; establish the actual attacker prerequisites and whether the cache directory is protected from other local principals. Consider realpath/no-follow or directory-handle-based safeguards and a regression test. This is a review concern, not a demonstrated exploit.

Also verify whether `skill_name` is constrained to a canonical registry name before it is passed to `getSkillStagingDir`: that helper joins the supplied name directly into the staging root. The prepare tool does a catalog lookup first, but the inspected snippet uses the original input string for the directory path. Trace catalog aliases, normalization, and accepted names end-to-end before classifying this as a path issue.

### 2. Integrity verification covers file bytes, not the registry's trustworthiness

Relevant source:
- [integrity.ts](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/mcp/src/integrity.ts)

The downloader fetches all registry-listed paths, computes a SHA-256 over sorted path names and bytes, and rejects a mismatch against the registry's `contentHash`. This is a useful integrity check against CDN/file-content drift when the expected registry hash is trusted.

**Questions:** establish how the registry itself is authenticated, how its revision is selected and updated, whether duplicate/ambiguous paths can enter the file map, and whether the catalog path list and skill name receive equivalent validation. A checksum supplied by the same compromised registry/CDN channel is not an independent signature or provenance guarantee.

### 3. Installer path checks and destructive replacement need boundary tests

Relevant source:
- [installer.service.ts](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/libs/core/src/lib/services/installer.service.ts)

Local install destinations are checked with `isPathSafe`; global installs return early from `validatePath`. Skill names are sanitized before joining. Copy installation removes an existing destination recursively before copying; symlink setup inspects and may remove an existing destination.

**Questions:** inspect `sanitizeName`, `isPathSafe`, agent configuration directories, and filesystem adapter semantics. Determine whether global directories are always trusted canonical paths, whether an attacker can redirect them with symlinks, and whether validation remains valid across the remove/copy operation (TOCTOU). Test malicious names, symlinked parents, and pre-existing symlink/directory destinations. No exploit is established from the inspected excerpt alone.

### 4. CI security scan has a high-impact merge-queue trust boundary

Relevant sources:
- [release.yml](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/.github/workflows/release.yml)
- [security-scan action](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/.github/actions/security-scan/action.yml)
- [scan-skills.ts](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/skills-catalog/src/scan-skills.ts)
- [skills-catalog project target](https://github.com/tech-leads-club/agent-skills/blob/790fa0e270b08398d381de1d759c1883d7daf810/packages/skills-catalog/project.json)

The release workflow declares broad workflow-level permissions, including `contents: write`, `id-token: write`, `issues: write`, and `pull-requests: write`. Its `merge_group` job checks out the merge commit, runs the repository-local setup action, and invokes the repository-local security-scan composite action with `secrets.SNYK_TOKEN`. Unlike the normal PR CI job, this merge-queue job has no visible fork-origin condition or separate trusted scanner checkout.

The scan action runs the repository's `scan-skills.ts` through Nx. That script launches `uvx snyk-agent-scan@latest` with `env: process.env`, explicitly passing `SNYK_TOKEN` to the child process. The workflow comment says the merge-queue job is intended to scan fork PRs with base-repository secrets.

**High-priority question:** can a fork PR modify `scan-skills.ts`, the Nx target, the composite action, or dependency/install scripts and have that modified code execute in the merge-queue job while `SNYK_TOKEN` is present? The source wiring makes this a credible secret-exposure path that needs immediate maintainer validation. Confirm GitHub merge-queue event semantics, required checks, checkout SHA, token availability, and whether any protected-branch or environment control prevents attacker-controlled changes from reaching this job. Do not treat the normal `pull_request` fork restriction as covering `merge_group`.

The top-level write permissions should also be reviewed for least privilege and moved to individual jobs where possible. Confirm the effective token permissions for fork-origin merge groups rather than assuming the workflow-level declaration is harmless.

### 5. Scanner pinning and allowlist policy

The scan action installs uv and invokes `uvx --refresh snyk-agent-scan@latest`; the child process is therefore not pinned to an immutable scanner version or digest in this revision. This creates a mutable toolchain dependency, and the scanner receives `SNYK_TOKEN`. Verify package publisher identity, provenance, release integrity, and whether a tested fixed version can be pinned.

The scanner cache keys results by skill content hash and applies allowlist entries by skill and issue code, with optional expiry. Review who can change the allowlist, whether entries require a non-empty reason/approver/date, how stale or orphan entries are surfaced, and whether critical/high findings can be suppressed indefinitely. The visible code warns about expired and orphan entries but does not by itself establish the repository's approval policy.

## Evidence limits

- This packet is static source review at the pinned revision only.
- No workflow was executed, no fork PR was submitted, and no GitHub secret exposure was tested.
- No symlink exploit or installer race was reproduced.
- No package was installed and no live Snyk account/token was used.
- Current upstream releases, repository settings, required checks, branch protections, and actual merge-queue behavior were not independently verified.

## Required independent follow-up

1. Reproduce the merge-queue trust-boundary analysis with a harmless canary in a controlled fork/test repository; never use a real secret for the test.
2. Confirm whether untrusted PR-controlled code can execute before/during the Snyk scan with `SNYK_TOKEN` in its environment; if yes, move scanning to a trusted pinned workflow/action and keep secrets out of untrusted code.
3. Add staging symlink-escape tests and verify canonical skill-name validation.
4. Test installer symlink/TOCTOU cases across supported platforms and agent directory configurations.
5. Pin the scanner version and document/update the allowlist governance.
6. Record claim-scoped findings in the catalog review system; retain `unknown` or `inaccessible` where evidence is unavailable.

Do not mark this queue item independently reviewed or complete based on this packet.
