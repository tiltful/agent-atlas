# Trail of Bits Skills Marketplace

- **ID:** `trail-of-bits-skills`
- **Type:** Skill and plugin marketplace
- **Capabilities:** `security-review`, `secure-coding`, `testing`
- **Status:** Researching
- **Upstream:** https://github.com/trailofbits/skills
- **Reviewed revision:** [`c8b882174a4a`](https://github.com/trailofbits/skills/commit/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5)
- **License:** CC-BY-SA-4.0

## What it provides

The pinned marketplace manifest contains **48 plugins**. The repository tree contains **98 skill files** and **118 helper scripts** across smart-contract security, code auditing, static analysis, testing, verification, malware analysis, reverse engineering, and development workflows.

Notable families include C/C++ and Rust review, Semgrep/CodeQL, supply-chain auditing, smart-contract scanners, fuzzing and testing workflows, YARA-X authoring, patch validation, and GitHub issue/PR triage.

## Compatibility

The upstream documents:

- Claude Code — native plugin marketplace.
- Codex — loads the Claude marketplace/plugin metadata directly; upstream explicitly discourages duplicate Codex sidecars.
- ChatGPT workspace marketplace — import through the Claude marketplace manifest, with additional `agents/openai.yaml` interface metadata required for skills that include that file.

These are documented routes, not live import tests. Some plugins have extra runtimes such as Calcifier, and one plugin's README describes an internal marketplace despite being present in the public manifest.

## Installation

Use the [upstream README](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/README.md) for the Claude Code, Codex, and ChatGPT workspace routes. Install only the plugin needed for the task; the 48 plugins have materially different permissions and dependencies.

## Security review

**Concerns found — scoped review.**

Static review at revision `c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5` covered the marketplace and eight representative plugins spanning GitHub credentials/writes, local code execution, MCP, generated recipes, static analysis, and patch workflows.

Findings and boundaries:

- `zeroize-audit` starts a local Serena MCP server using `uvx --from git+https://github.com/oraios/serena` without a commit or tag pin. Its analysis can run project build/compiler commands and generated proof-of-concept programs; it writes analysis artifacts to a temporary directory and says it does not modify target source.
- `gh-cli` hooks redirect GitHub URL fetches through the user's authenticated `gh` CLI, which can access private repositories.
- `github-triage` can merge PRs, close issues, and post comments, but it requires explicit invocation and approval of the complete write set and rechecks CI/mergeability before each merge.
- `patching-bugs` runs target builds/tests, modifies source and tests, and creates local commits; its instructions explicitly prohibit pushing or opening PRs.
- Calcifier recipes execute Python through configured worker roles. The inspected CVSS recipe restricts readable paths and requires source review plus explicit `--trust`.
- `agentic-actions-auditor` appears in the public marketplace manifest, while its README says installation requires an internal marketplace. Verify availability before depending on it.

No malicious payload was established in the inspected subset. These are supply-chain, credential, local-execution, and privileged-write concerns; the collection is too large to treat as fully audited from this review.

This review did not execute any plugin, script, hook, recipe, MCP server, scanner, or target project. The other 40 plugins and most of the 98 skills/118 scripts remain outside scope.

## License

The root LICENSE and README declare Creative Commons Attribution-ShareAlike 4.0 International (CC-BY-SA-4.0).

## Maintenance and provenance

- Default-branch HEAD inspected: `c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5` (2026-12-10).
- GitHub published releases: none returned on 2026-12-19.
- Marketplace manifest: 48 plugins.
- Repository archived: no.

## Evidence

- [Pinned README](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/README.md)
- [Pinned AGENTS.md](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/AGENTS.md)
- [Pinned root license](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/LICENSE)
- [Pinned marketplace manifest](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/.claude-plugin/marketplace.json)
- [Pinned GitHub triage skill](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/github-triage/skills/github-triage/SKILL.md)
- [Pinned gh-cli plugin](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/gh-cli/README.md)
- [Pinned zeroize-audit MCP config](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/zeroize-audit/.mcp.json)
- [Pinned CVSS Calcifier recipe](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/cvss-scoring/skills/cvss-scoring/.calcifier/recipe.py)

Last checked: 2026-12-19.
