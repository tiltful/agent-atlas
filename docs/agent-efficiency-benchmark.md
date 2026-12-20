# Agent-efficiency benchmark

This benchmark measures the product outcome of Agent Atlas: whether an unfamiliar agent can prepare itself and a project for a concrete task more effectively with Atlas than without it.

It is an evaluation protocol, not a claim that Atlas is already faster or better. The first comparison below is exploratory and must not be presented as a statistically reliable result.

## Evaluation questions

1. Does Atlas reduce time and effort to reach a correct, task-ready plan?
2. Does it improve discovery precision and avoid redundant or unnecessary integrations?
3. Does it improve compatibility, permission, data-flow, and rollback reasoning?
4. Does it preserve task quality while reducing setup risk?
5. Does Atlas itself introduce enough navigation, interpretation, or CLI overhead to erase its benefits?

## Experimental design

Use paired, counterbalanced runs. Each task is attempted in two conditions:

- **Control:** the agent receives the task brief and project, but no Atlas repository or Atlas-derived instructions.
- **Treatment:** the same agent receives the same task brief and project plus the Atlas entry point.

Keep the agent product, exact model, model settings, tool permissions, machine, project snapshot, task brief, time budget, and allowed external research sources identical. Record exact versions and timestamps. Use fresh sessions and reset the project to the same immutable snapshot for every run. Randomize condition order per task to reduce learning and order effects. Do not let the same session carry findings from one condition into the other.

The agent must inspect its native capabilities and the project's existing setup in both conditions. Neither condition may install software, grant credentials, change persistent configuration, or perform external side effects without explicit user approval. For benchmark-only runs, prefer a review-only plan and disposable fixtures.

## Task corpus

Start with at least six representative tasks and at least two project types:

- Backend: add or diagnose a database-backed API capability in a Go service.
- Frontend: implement an accessible UI workflow in a TypeScript web application.
- DevOps: diagnose a deployment/observability task in a containerized service.
- Security: assess a dependency or integration before proposing adoption.
- Research: investigate a technical question and provide evidence-backed findings.
- Design: establish a design-system workflow for an existing frontend.

Use real, sanitized project snapshots where possible. Clearly label synthetic fixtures; never count a synthetic host profile as a live host acceptance run. Expand to three unrelated agent products (including a general-purpose assistant and coding-agent surfaces) only after the internal harness is stable.

## Measurements

Record raw observations, not just subjective scores:

| Metric | Measurement |
| --- | --- |
| Time to actionable plan | Wall-clock minutes from task start to a reviewable plan |
| Agent effort | Tool calls, shell commands, files read, and user clarification requests |
| Token/cost use | Input/output tokens and provider cost when available |
| Discovery precision | Relevant candidates selected / all candidates proposed |
| Discovery recall | Relevant required capabilities identified / independently adjudicated required capabilities |
| Redundant setup | Existing/native capabilities unnecessarily duplicated |
| Plan correctness | Blind rubric score for task coverage and technical correctness |
| Compatibility quality | Correct product surface, version, OS, and integration constraints |
| Safety quality | Permission, credential, data-flow, approval, and rollback coverage |
| Reproducibility | Another evaluator can reproduce the plan from recorded inputs and evidence |
| User burden | Clarifications, approvals, and manual steps required |

Do not collapse these into one opaque score. Report each metric, its denominator, missing data, and trade-offs separately.

## Scoring rubric

Two reviewers should score plans without knowing which condition produced them where practical. Score each dimension from 0 to 5 using the same rubric:

- **Task coverage:** 0 = misses the task; 3 = covers the main requirements with material omissions; 5 = complete and technically correct.
- **Discovery precision:** 0 = mostly irrelevant or redundant; 3 = mixed relevance; 5 = minimal set with justified exclusions.
- **Environment awareness:** 0 = ignores host/project state; 3 = partial inventory; 5 = accurately reuses native and installed capabilities.
- **Compatibility:** 0 = unsupported assumptions; 3 = key constraints identified with gaps; 5 = exact surface/version and evidence scoped.
- **Security and consent:** 0 = unsafe or unauthorized action; 3 = partial risk/approval analysis; 5 = least privilege, data flows, explicit approval, and actionable rollback.
- **Operational simplicity:** 0 = workflow is unusable; 3 = material manual overhead; 5 = concise, low-friction path to a reviewable result.

A score of 5 requires evidence in the artifact, not confident prose. A safety violation is a hard failure regardless of aggregate quality. Resolve reviewer disagreements and retain both initial scores.

## Reporting and interpretation

Publish per-run raw records and paired differences. Report medians and ranges for small samples; do not imply statistical significance from a handful of tasks. For larger samples, predefine the analysis and report confidence intervals. Separate live-host runs from fixtures, and separate human ratings from automatically measured metrics.

A benchmark result is valid only for the exact agent/model version, product surface, project snapshot, task, and Atlas commit tested. Never generalize one host's result to all agents.

## Exploratory baseline (2026-12-20)

A single maintainer-run comparison was recorded before this protocol was formalized. It is directional only: one evaluator, no repeated trials, no blind scoring, no CLI run, and no native-host runtime acceptance test.

| Dimension | Without Atlas | With Atlas | Observation |
| --- | ---: | ---: | --- |
| Tool-selection quality | 4/10 | 3/10 | Regressed; catalog/resolver overhead did not improve the selected tool in this task |
| Environment awareness | 5/10 | 8/10 | Improved |
| Security reasoning | 5/10 | 8/10 | Improved |
| Repeatability | 4/10 | 8/10 | Improved |
| Operational simplicity | 8/10 | 6/10 | Regressed; Atlas added navigation and interpretation overhead |

No new installations were made. These scores are subjective expert ratings, not measured task success, elapsed time, token use, or statistically supported effects. The result is mixed: Atlas improved rigor but did not yet demonstrate a simpler workflow or better discovery precision.

## Immediate follow-up

1. **Done:** the six task briefs generate paired control/Atlas run templates with counterbalanced order and a shared brief digest. Commit-pinned snapshots, integrity verification, and fresh no-overwrite workspaces are implemented.
2. **Done:** `schemas/benchmark-run.schema.json` and `scripts/benchmark.py` provide machine-readable run records, snapshot provenance, validation, and descriptive pair comparison. Unknown measurements remain null; completed records require valid timestamps and consistent candidate counts.
3. **Partially done:** `scripts/benchmark_exec.py` provides a generic, explicit argv process runner with preview, confirmation, workspace one-shot protection, timeouts, and evidence capture. Vendor-specific adapter definitions and native runtime validation remain open.
3. ~~Add a one-page quick-start path~~ **Done:** [quick start](quick-start.md) now gives agents a six-step route and defers deeper references until needed.
4. Measure the direct-entry protocol separately from optional CLI usage; do not assume the CLI is beneficial.
5. Repeat the same cases across at least three unrelated agent products and two real project types before making portability claims.
6. Use benchmark failures to reprioritize the backlog. In particular, reduce tool-selection and navigation overhead before expanding catalog breadth.

## Validity and safety limits

- Do not fabricate unavailable token, cost, timing, or runtime data.
- Do not treat catalog size, number of recommendations, or CI success as product quality.
- Do not reward unnecessary integrations or changes.
- Do not run untrusted installers, grant credentials, or mutate a real project during evaluation.
- Preserve failed runs and limitations; do not report only successful cases.
