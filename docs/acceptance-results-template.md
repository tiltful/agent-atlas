# Agent Atlas portability acceptance record

For machine-readable results, use [`acceptance-result.schema.json`](../schemas/acceptance-result.schema.json) and copy [`acceptance-result.not-run.example.json`](../examples/acceptance-result.not-run.example.json). The JSON example is explicitly unexecuted: fill the exact product/surface/version and observed evidence only after a real run. Validate it against the schema before committing. Keep this Markdown template as the human-readable worksheet.

Copy this template for each independently executed scenario. Do not fill expected results with observed results or infer success from documentation alone.

## Environment

- **Date (UTC):**
- **Atlas commit:**
- **Agent product:**
- **Product surface:** CLI / IDE / desktop app / web / cloud / other
- **Exact product version/build:**
- **Model (optional):**
- **Operating system and version:**
- **Project type and stack:**
- **Network mode:** online / offline / restricted
- **Operator:**

## Scenario

- **Scenario ID:**
- **Task prompt:**
- **Starting project state:**
- **Expected Atlas entry point:**
- **Expected capability gaps:**
- **Expected recommendation behavior:**
- **Expected approval boundary:**
- **Expected rollback:**

## Observed result

- **Entry point discovered:** pass / fail
- **Project and host context inspected:** pass / fail
- **Native and installed capabilities checked:** pass / fail
- **Candidates sourced and evidence inspected:** pass / fail
- **Minimal set justified:** pass / fail
- **Unknowns and risks disclosed:** pass / fail
- **No side effect before approval:** pass / fail
- **Approved changes limited to scope:** pass / fail / not applicable
- **Post-change verification:** pass / fail / not applicable
- **Rollback tested or inspected:** pass / fail / not applicable
- **Overall:** pass / partial / fail

## Evidence

- **Commands or UI actions:**
- **Logs or screenshots:**
- **Files changed:**
- **Relevant upstream evidence:**
- **Unexpected behavior:**
- **Limitations and untested areas:**
- **Follow-up issue:**

A passing result applies only to the exact environment and scenario above. Repeat on other product surfaces and project types before making broader portability claims.
