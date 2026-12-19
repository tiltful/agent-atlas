# Hugging Face Skills

> Hugging Face-maintained Agent Skills for Hub CLI operations and specialized AI/ML workflows, with separate local-skill and Skills-over-MCP distribution paths.

- **ID:** `huggingface-skills`
- **Type:** skill collection
- **Category:** ai-ml / machine-learning / data-science
- **Capabilities:** `ai-ml-development`, `data-science`
- **Status:** researching
- **Upstream:** https://github.com/huggingface/skills
- **Reviewed revision:** [`a36995947892`](https://github.com/huggingface/skills/commit/a36995947892afcd42e27f168c9d9962f54ff273)
- **License:** Apache-2.0 at repository root and plugin metadata
- **Last checked:** 2026-12-19

## What it provides

The upstream explicitly recommends starting with `hf-cli` for core Hub operations; it is generated from the installed CLI so its command reference can track the installed version. The pinned repository contains 17 top-level local skills covering Hub CLI, datasets, Gradio, papers, Spaces, Trackio, vision training, ZeroGPU, sentence-transformers, Transformers.js, TRL, memory estimation and AWS/SageMaker workflows. The root README recommends `hf-cli` as the bootstrap skill; additional skills are installed on demand.

A separate `mcp-skills/` tree publishes a curated subset for authenticated MCP clients through the Skills-over-MCP extension (SEP-2640). It is not the same collection as the local `skills/` directory: MCP skills assume remote execution, no local shell/filesystem, and are filtered by legacy/PTC profile, account capabilities and enabled tools.

## Compatibility and installation

The README documents these distinct paths:

- **Claude Code:** add the `huggingface/skills` marketplace, install `hf-cli`, then use `hf skills add <skill-name>` for additional skills.
- **Codex:** copy or symlink selected folders into a supported `.agents/skills` location. This is Agent Skills discovery, not a dedicated Codex plugin route.
- **Gemini CLI:** install the repository as a Gemini extension with explicit `--consent`; the generated `agentsmd/AGENTS.md` is a fallback.
- **Cursor:** plugin manifests expose `hf-cli`; additional workflow skills are installed through the CLI.
- **MCP clients:** `.mcp.json` points to `https://huggingface.co/mcp?login`; the separate MCP distribution is conditional on server profile, account capabilities and enabled tools.

The Claude and Cursor marketplace manifests intentionally expose only `hf-cli`; the full internal skill catalog is distributed separately. These are documented installation paths, not live compatibility tests.

## Security and data handling

**Concerns found — scoped static review.**

This collection can do materially more than read documentation:

- `hf-cli` documents authenticated Hub operations including uploads, repository/bucket changes, Jobs and Inference Endpoint lifecycle actions.
- The CLI skill recommends installing the CLI with a remote shell installer (`curl ... | bash`); inspect the installer and environment before running it.
- AWS/SageMaker skills inherit the active AWS credential chain. The IAM preflight includes role creation; production deployment helpers create endpoints, scaling policies and alarms, while teardown helpers delete resources.
- Training and deployment flows can transfer datasets, checkpoints and model artifacts to Hub storage, S3 and cloud services. Some workflows require Hub write-scoped credentials.
- The MCP path is a remote authenticated service with capability-filtered tools. The server implementation is outside this review.

No malicious behavior was established. This is not a full audit of all skills, scripts, dependencies, the external MCP server or live cloud behavior. No installer, script, MCP call, cloud operation or training job was executed. Review exact requested permissions and data destinations before enabling write-capable workflows.

## Licensing

The pinned repository root LICENSE and plugin metadata declare Apache-2.0. This does not establish the licenses of third-party dependencies, generated artifacts from external tools, or hosted services.

## Maintenance and provenance

- Main HEAD inspected: `a36995947892afcd42e27f168c9d9962f54ff273` (2026-12-17).
- GitHub reports the repository is not archived.
- No published GitHub releases were returned on 2026-12-19.
- The repository contains automated generation, distribution and bucket-sync workflows.

## Evidence

- [Pinned README](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/README.md)
- [Pinned hf-cli skill](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/hf-cli/SKILL.md)
- [Pinned SageMaker IAM preflight](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/hf-cloud-sagemaker-iam-preflight/SKILL.md)
- [Pinned SageMaker production deployment skill](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/hf-cloud-sagemaker-production-defaults/SKILL.md)
- [Pinned vision training skill](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/huggingface-vision-trainer/SKILL.md)
- [Pinned MCP distribution documentation](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/mcp-skills/README.md)
- [Pinned MCP manifest](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/mcp-skills/manifest.yaml)
- [Pinned skill distribution builder](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/scripts/build_skill_distribution.py)
- [Pinned MCP distribution builder](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/scripts/build_mcp_distribution.py)
- [Pinned bucket sync workflow](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/.github/workflows/sync-skills-to-bucket.yml)
- [Pinned LICENSE](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/LICENSE)

Last checked: 2026-12-19.
