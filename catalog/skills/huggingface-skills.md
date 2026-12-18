# Hugging Face Skills

> Hugging Face Agent Skills for Hub CLI operations, dataset/model workflows, training, evaluation, and related AI/ML development tasks.

- **ID:** `huggingface-skills`
- **Type:** skill
- **Category:** ai-ml / machine-learning / data-science
- **Capabilities:** `ai-ml-development`, `data-science`
- **Status:** researching
- **Upstream:** https://github.com/huggingface/skills
- **License:** NOASSERTION (not independently confirmed)
- **Last checked:** 2026-12-18

## What it does

Hugging Face Agent Skills for Hub CLI operations, dataset/model workflows, training, evaluation, and related AI/ML development tasks.

## When to use it

Use when working with Hugging Face Hub models, datasets, Spaces, buckets, jobs, training, or evaluation workflows; start with hf-cli for core Hub operations.

## When not to use it

Not needed for projects that do not use Hugging Face or ML assets. Do not grant Hub write access if the task only needs public model/dataset research.

## Compatibility

The upstream documents Claude Code, Codex, Gemini CLI, and Cursor installation paths, including plugin, Agent Skills, and extension mechanisms. Verify client-specific configuration.

Check the exact target platform, surface, and version. Do not infer universal compatibility from the Agent Skills file format or the existence of a plugin manifest.

## Requirements and installation

See the [official upstream installation instructions](https://github.com/huggingface/skills#installation). Select individual skills/plugins where possible and do not install the full collection by default.

## Security and privacy

Some workflows can upload/download artifacts, create jobs, or modify Hub resources. Review token scopes, repository visibility, data uploaded, generated scripts, and plugin/MCP manifests before enabling write-capable actions.

Atlas has not performed an independent code/security review. Review the exact selected skill, plugin, scripts, manifests, and requested permissions before installation.

## Maintenance

- Latest release: not checked.
- Last meaningful update: not checked.
- Archived: unknown.
- Maintenance state: re-check upstream before installation.

## Evidence

- [Canonical repository](https://github.com/huggingface/skills)
- [Official installation documentation](https://github.com/huggingface/skills#installation)
